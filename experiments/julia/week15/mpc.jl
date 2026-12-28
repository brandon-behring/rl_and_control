# mpc.jl — Linear model predictive control: the constrained finite-horizon LQ
# problem as a quadratic program (Week 15).
#
# JuMP + OSQP companion for ch15. MPC is online approximate dynamic programming:
# at each state the controller solves an N-step optimal-control problem, applies the
# first move, and re-solves at the next state (receding horizon). With the terminal
# cost set to the DARE solution `P` from week13 (`dare_gain`) and no active
# inequality constraints, the MPC first move equals the LQR law `u = -K x` exactly
# (Proposition 15.1) — the finite horizon recovers the infinite-horizon optimum
# because the terminal cost IS the optimal cost-to-go.
#
# Two parity rails (STYLE.md §8; ch15 D5):
#   * `kkt_solve_unconstrained` solves the equality-constrained (no-inequality) QP in
#     closed form by a single dense linear solve — the <1e-9 analytic rail;
#   * `build_mpc_qp` / `solve_mpc` solve the same problem with OSQP (first-order ADMM).
#     When its final polishing step succeeds the result is accurate to rounding, but
#     polishing can fail, so the tests ask only for ~1e-6 on this rail.
#
# The terminal region `Ω = {x : x'P x ≤ c}` is the Lyapunov sublevel set on which the
# local LQR law respects the constraints (`terminal_region`). It is quadratic, so it is
# a verified invariant in the test suite — NOT an imposed solver constraint (OSQP solves
# QPs, not QCQPs). Two linear terminal sets can be imposed instead: a polytope
# `|H_f x_N| ≤ 1` and a box `|x_N| ≤ xN_max`. With `H_f = [K; K (A - B K)] / u_max` the
# polytope is admissible for the double integrator of the tests (Definition 15.2); the
# box is only control invariant, which is enough for recursive feasibility (Theorem 15.2).
#
# References: Rawlings, Mayne & Diehl, *Model Predictive Control: Theory, Computation,
# and Design*, 2nd ed.; Mayne, Rawlings, Rao & Scokaert (2000), "Constrained model
# predictive control: Stability and optimality," Automatica; Stellato et al. (2020),
# "OSQP: an operator splitting solver for quadratic programs."

using LinearAlgebra
using JuMP
using OSQP

# --- terminal ingredients -------------------------------------------------------

"""
    terminal_region(P, K, u_max; x_max=nothing) -> c

Largest `c` such that the LQR law `u = -K x` (and, if `x_max` is given, the state)
respects the box constraints everywhere on the sublevel set `Ω = {x : x'P x ≤ c}`. `P`
must be positive definite, which holds for `Q ≻ 0`.

For a single input, `max_{x'P x ≤ c} (K x)^2 = c · (K P^{-1} K^T)`, so the input
constraint `|K x| ≤ u_max` gives `c = u_max^2 / (K P^{-1} K^T)`. With a symmetric
state box `|x_i| ≤ x_max`, `max_{x'P x ≤ c} x_i^2 = c · (P^{-1})_{ii}`, giving
`c ≤ x_max^2 / (P^{-1})_{ii}`; the returned `c` is the binding (smallest) value.
`Ω` is positively invariant for `A - B K` because `P` is its Lyapunov matrix.
"""
function terminal_region(P::AbstractMatrix, K::AbstractMatrix, u_max::Real;
                         x_max::Union{Real, Nothing}=nothing)
    Pinv = inv(P)
    c = u_max^2 / (K * Pinv * K')[1]
    if x_max !== nothing
        c = min(c, minimum(x_max^2 / Pinv[i, i] for i in 1:size(P, 1)))
    end
    return c
end

# --- condensed QP: the analytic <1e-9 rail --------------------------------------

"""
    kkt_solve_unconstrained(A, B, Q, R, P_f, x0, N) -> (U, u0, X)

Closed-form solution of the *equality-constrained* (no inequalities) finite-horizon
LQ problem, by eliminating the states (the condensed/dense QP) and solving the
resulting normal equations with a single dense linear solve.

With stacked predicted states `X = Sx x0 + Su U` (`U = [u_0; …; u_{N-1}]`), the cost
is `U'(Su' Q̄ Su + R̄) U + 2 U' Su' Q̄ Sx x0 + const`, where `Q̄ = blkdiag(Q,…,Q,P_f)`
and `R̄ = blkdiag(R,…,R)`. The minimiser is `U = -(Su' Q̄ Su + R̄) \\ (Su' Q̄ Sx x0)`.
Returns the input sequence `U` (`m × N`), the first move `u0`, and the predicted
state trajectory `X` (`n × (N+1)`). This is exact to machine precision — the rail
against which the OSQP solve is checked (Proposition 15.1; STYLE.md §8 D5).
"""
function kkt_solve_unconstrained(A::AbstractMatrix,
                                 B::AbstractMatrix,
                                 Q::AbstractMatrix,
                                 R::AbstractMatrix,
                                 P_f::AbstractMatrix,
                                 x0,
                                 N::Int)
    n, m = size(A, 1), size(B, 2)
    x0v = Float64.(collect(x0))
    Sx = zeros(n * N, n)
    Su = zeros(n * N, m * N)
    for k in 1:N
        Sx[((k - 1) * n + 1):(k * n), :] = A^k
        for j in 0:(k - 1)
            Su[((k - 1) * n + 1):(k * n), (j * m + 1):((j + 1) * m)] = A^(k - 1 - j) * B
        end
    end
    Qbar = zeros(n * N, n * N)
    for k in 1:(N - 1)
        Qbar[((k - 1) * n + 1):(k * n), ((k - 1) * n + 1):(k * n)] = Q
    end
    Qbar[((N - 1) * n + 1):(N * n), ((N - 1) * n + 1):(N * n)] = P_f
    Rbar = zeros(m * N, m * N)
    for k in 1:N
        Rbar[((k - 1) * m + 1):(k * m), ((k - 1) * m + 1):(k * m)] = R
    end
    H = Su' * Qbar * Su + Rbar
    g = Su' * Qbar * Sx * x0v
    Uvec = -(H \ g)
    U = reshape(Uvec, m, N)
    Xstack = Sx * x0v + Su * Uvec
    X = hcat(x0v, reshape(Xstack, n, N))
    return U, U[:, 1], X
end

# --- JuMP QP: the OSQP rail (and the constrained solver) ------------------------

"""
    build_mpc_qp(A, B, Q, R, P_f, x0, N; u_max=nothing, x_max=nothing, xN_max=nothing,
                 H_f=nothing, eps_abs=1e-8, eps_rel=1e-8, max_iter=20000)
        -> (; model, x, u)

Build (but do not solve) the finite-horizon constrained-LQ QP over JuMP with the OSQP
backend. Decision variables are the predicted states `x[1:n, 1:N+1]` and inputs
`u[1:m, 1:N]`; the dynamics `x_{k+1} = A x_k + B u_k` are equality constraints and the
initial state `x_1 = x0` is fixed. Optional symmetric box constraints `|u| ≤ u_max`
(all stages), `|x_i| ≤ x_max` (predicted stages `2..N+1`, leaving the fixed `x0`
free), a terminal box `|x_{N+1}| ≤ xN_max` and a terminal polytope `|H_f x_{N+1}| ≤ 1`
(row by row) are linear, so the problem stays a QP. A tight terminal set is reachable
only for a long enough horizon — the lever for the recursive-feasibility
demonstration. The objective is the terminal-cost LQ form
`Σ_{k=1}^{N} (x_k'Q x_k + u_k'R u_k) + x_{N+1}'P_f x_{N+1}`.

Returns the model plus variable handles. Solving is `solve_mpc` (R12: build once,
re-solve per state — the receding-horizon pattern).
"""
function build_mpc_qp(A::AbstractMatrix,
                      B::AbstractMatrix,
                      Q::AbstractMatrix,
                      R::AbstractMatrix,
                      P_f::AbstractMatrix,
                      x0,
                      N::Int;
                      u_max::Union{Real, Nothing}=nothing,
                      x_max::Union{Real, Nothing}=nothing,
                      xN_max::Union{Real, Nothing}=nothing,
                      H_f::Union{AbstractMatrix, Nothing}=nothing,
                      eps_abs::Float64=1e-8,
                      eps_rel::Float64=1e-8,
                      max_iter::Int=20000)
    n, m = size(A, 1), size(B, 2)
    x0v = Float64.(collect(x0))
    model = Model(OSQP.Optimizer)
    set_silent(model)
    set_optimizer_attribute(model, "polish", true)
    set_optimizer_attribute(model, "eps_abs", eps_abs)
    set_optimizer_attribute(model, "eps_rel", eps_rel)
    set_optimizer_attribute(model, "max_iter", max_iter)
    @variable(model, x[1:n, 1:(N + 1)])
    @variable(model, u[1:m, 1:N])
    @constraint(model, x[:, 1] .== x0v)
    for k in 1:N
        @constraint(model, x[:, k + 1] .== A * x[:, k] + B * u[:, k])
    end
    if u_max !== nothing
        @constraint(model, -u_max .<= u .<= u_max)
    end
    if x_max !== nothing
        @constraint(model, -x_max .<= x[:, 2:(N + 1)] .<= x_max)
    end
    if xN_max !== nothing
        @constraint(model, -xN_max .<= x[:, N + 1] .<= xN_max)
    end
    if H_f !== nothing
        @constraint(model, -1 .<= H_f * x[:, N + 1] .<= 1)
    end
    @objective(model, Min,
               sum(x[:, k]' * Q * x[:, k] + u[:, k]' * R * u[:, k] for k in 1:N) +
               x[:, N + 1]' * P_f * x[:, N + 1])
    return (; model, x, u)
end

"""
    solve_mpc(prob) -> (; u_traj, x_traj, u0, value)

Solve a problem built by [`build_mpc_qp`](@ref). **Raises** on any non-optimal
termination (infeasible, iteration limit, …) — MPC must never silently apply the
output of a failed solve. Returns the optimal input trajectory `u_traj` (`m × N`),
predicted state trajectory `x_traj` (`n × (N+1)`), the applied first move `u0`, and
the optimal MPC value `V_N(x0)` (`value`).
"""
function solve_mpc(prob)
    optimize!(prob.model)
    if !is_solved_and_feasible(prob.model)
        error("MPC QP did not solve to optimality: termination_status = ",
              termination_status(prob.model))
    end
    u_traj = value.(prob.u)
    x_traj = value.(prob.x)
    return (; u_traj, x_traj, u0=u_traj[:, 1], value=objective_value(prob.model))
end

"""
    receding_horizon(A, B, Q, R, P_f, x0, steps, N; u_max=nothing, x_max=nothing,
                     xN_max=nothing, H_f=nothing) -> (; X, U, V)

Closed-loop receding-horizon simulation: at each step build and solve the MPC QP from
the current state, apply the first move `u0`, propagate `x_{t+1} = A x_t + B u0`, and
record the realised state trajectory `X` (`n × (steps+1)`), applied inputs `U`
(`m × steps`), and the sequence of MPC values `V` (length `steps`), where `V[t]` is the
value at the state `X[:, t]`. The constraints are those of [`build_mpc_qp`](@ref).
[`solve_mpc`](@ref) raises on an infeasible problem, so a run that returns is a run that
stayed feasible at every step (Theorem 15.2). Under admissible terminal ingredients `V`
falls by at least the stage cost per step and the state converges to the origin
(Lemma 15.1 and Theorem 15.1, executed and sampled in the test suite).
"""
function receding_horizon(A::AbstractMatrix,
                          B::AbstractMatrix,
                          Q::AbstractMatrix,
                          R::AbstractMatrix,
                          P_f::AbstractMatrix,
                          x0,
                          steps::Int,
                          N::Int;
                          u_max::Union{Real, Nothing}=nothing,
                          x_max::Union{Real, Nothing}=nothing,
                          xN_max::Union{Real, Nothing}=nothing,
                          H_f::Union{AbstractMatrix, Nothing}=nothing)
    n, m = size(A, 1), size(B, 2)
    X = zeros(n, steps + 1)
    U = zeros(m, steps)
    V = zeros(steps)
    X[:, 1] = Float64.(collect(x0))
    for t in 1:steps
        prob = build_mpc_qp(A, B, Q, R, P_f, X[:, t], N; u_max=u_max, x_max=x_max,
                            xN_max=xN_max, H_f=H_f)
        res = solve_mpc(prob)
        U[:, t] = res.u0
        V[t] = res.value
        X[:, t + 1] = A * X[:, t] + B * res.u0
    end
    return (; X, U, V)
end
