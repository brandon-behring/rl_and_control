# runtests.jl — Week-15 Julia companion test suite (linear MPC).
#
# Graded tests of the constrained finite-horizon LQ-MPC companion, pinning the SAME
# discrete double-integrator literals as the week13 LQR suite so the MPC results are
# parity-locked to the already-tested LQR/DARE base (STYLE.md §8 testing bar). The
# terminal cost is week13's `dare_gain` P (imported, not re-derived):
#   * MPC ≡ LQR identity (Proposition 15.1): with terminal cost = DARE P and no active
#     inequalities, the first move equals -K x0 and the value equals x0'P x0 for every
#     horizon N and state x0 — on two rails, the analytic condensed-QP solve (atol 1e-9)
#     and OSQP (atol 1e-6, because its polishing step can fail — ch15 D5);
#   * constraints bind: with |u| ≤ u_max active the trajectory respects the bound and
#     the optimal MPC cost is ≤ the saturated-LQR rollout cost (constrained optimality
#     beats clipping);
#   * terminal ingredients (Definition 15.2): Ω = {x : x'P x ≤ c} is the largest sublevel
#     set that respects the bounds; the polytope |K x| ≤ 1, |K(A - BK)x| ≤ 1 is admissible;
#     the box |x_i| ≤ 0.5 is only control invariant, and Lemma 15.1 fails for it;
#   * closed-loop stability (Lemma 15.1, Theorem 15.1, executed): the receding-horizon
#     state → 0, the MPC value V_N falls by at least the stage cost, and Ω is invariant
#     (once entered, never left). x'P x can rise while the input is saturated;
#   * recursive feasibility (Theorem 15.2): a tight terminal set is infeasible for a short
#     horizon (solve_mpc raises), feasible once the horizon is long enough, and then
#     every later closed-loop problem is feasible as well;
#   * the horizon (Exercise 6): with F = x'P x the value is exact from a finite horizon on;
#     with another F the error of the first move is not monotone in the horizon.
#
# Module-isolation wrapper so includes do not collide when the aggregator runs every
# week's suite in one process; week13/lqr.jl is included for `dare_gain`. The test
# literals live in a `let` block so they do not leak into `Main` (the week13 suite
# already defines `A_D` etc. there).
#
# Usage:
#     julia --project=experiments/julia experiments/julia/week15/runtests.jl

using Test
using LinearAlgebra

module Week13base
include("../week13/lqr.jl")
end

module Week15
include("mpc.jl")
end

let
    # discrete double integrator — identical literals to week13/runtests.jl
    A_D = [1.0 1.0; 0.0 1.0]
    B_D = reshape([0.5, 1.0], 2, 1)
    Q_D = Matrix{Float64}(I, 2, 2)
    R_D = reshape([1.0], 1, 1)

    P, K = Week13base.dare_gain(A_D, B_D, Q_D, R_D)

    # saturated-LQR rollout cost (the finite-horizon MPC objective under clipped LQR)
    saturated_cost(x0, N, u_max) = begin
        x = Float64.(collect(x0))
        total = 0.0
        for _ in 1:N
            u = clamp.(-K * x, -u_max, u_max)
            total += dot(x, Q_D * x) + dot(u, R_D * u)
            x = A_D * x + B_D * u
        end
        total + dot(x, P * x)
    end

    A_K = A_D - B_D * K                                            # LQR closed loop
    H_f = [K; K * A_K]                                             # |H_f x| ≤ 1: polytope
    solve(x0, N; F=P, kw...) = Week15.solve_mpc(Week15.build_mpc_qp(A_D, B_D, Q_D, R_D, F,
                                                                    x0, N; kw...))
    simulate(x0, steps, N; kw...) = Week15.receding_horizon(A_D, B_D, Q_D, R_D, P, x0,
                                                            steps, N; kw...)
    quadratic(X) = [dot(x, P * x) for x in eachcol(X)]             # x'P x along a run
    stage(sim) = [dot(sim.X[:, t], Q_D * sim.X[:, t]) + dot(sim.U[:, t], R_D * sim.U[:, t])
                  for t in 1:size(sim.U, 2)]
    # V_N(x_{t+1}) - V_N(x_t) + ℓ(x_t, u_t): ≤ 0 by Lemma 15.1
    descent_gap(sim) = diff(sim.V) .+ stage(sim)[1:(end - 1)]

    @testset "week15 mpc" begin
        @testset "MPC ≡ LQR identity, two rails (Proposition 15.1)" begin
            for N in (1, 2, 3, 5, 10, 25)
                for x0 in ([1.0, 0.0], [1.0, -1.0], [-2.0, 3.0], [0.5, 0.25])
                    target = -K * x0                               # the LQR first move
                    _, u0_kkt,
                    _ = Week15.kkt_solve_unconstrained(A_D, B_D, Q_D, R_D, P,
                                                       x0, N)
                    @test isapprox(u0_kkt, target; atol=1e-9)      # analytic rail
                    res = Week15.solve_mpc(Week15.build_mpc_qp(A_D, B_D, Q_D, R_D, P, x0,
                                                               N))
                    @test isapprox(res.u0, target; atol=1e-6)      # OSQP rail (ADMM)
                    @test isapprox(res.value, dot(x0, P * x0); rtol=1e-6)  # V_N = x'P x
                end
            end
        end

        @testset "condensed QP matches its own first state and cost" begin
            x0, N = [3.0, -1.0], 8
            U, u0, X = Week15.kkt_solve_unconstrained(A_D, B_D, Q_D, R_D, P, x0, N)
            @test isapprox(X[:, 1], x0; atol=1e-12)                # x_1 = x0
            @test isapprox(X[:, 2], A_D * x0 + B_D * u0; atol=1e-12)   # one step
            res = Week15.solve_mpc(Week15.build_mpc_qp(A_D, B_D, Q_D, R_D, P, x0, N))
            @test isapprox(res.u_traj, U; atol=1e-6)               # full sequence agrees
        end

        @testset "constraints bind: bound respected, cost ≤ saturated LQR" begin
            x0, N, u_max = [5.0, 0.0], 15, 0.5
            @test abs((-K * x0)[1]) > u_max                        # the bound truly binds
            res = Week15.solve_mpc(Week15.build_mpc_qp(A_D, B_D, Q_D, R_D, P, x0, N;
                                                       u_max=u_max))
            @test all(abs.(res.u_traj) .<= u_max + 1e-6)          # feasible everywhere
            @test res.value <= saturated_cost(x0, N, u_max) + 1e-5    # optimal ≤ clipped
        end

        @testset "state box holds at the last predicted stage" begin
            res = solve([1.0, 0.0], 1; x_max=0.7)                  # LQR would reach 0.783
            @test isapprox(res.x_traj[:, 2], [0.7, -0.6]; atol=1e-5)
        end

        @testset "state box holds along the closed loop" begin
            sim = simulate([1.0, 0.0], 5, 5; x_max=0.7)            # LQR would reach 0.783
            @test isapprox(maximum(abs, sim.X[:, 2:end]), 0.7; atol=1e-5)
        end

        @testset "terminal_region is the largest admissible Ω (Exercise 3)" begin
            # sample the boundary of {x : x'P x ≤ c} without using the formula for c
            half = inv(cholesky(P).U)
            boundary(c) = [sqrt(c) * half * [cos(t), sin(t)] for t in range(0, 2pi, 20001)]
            c = Week15.terminal_region(P, K, 1.0)
            @test isapprox(maximum(abs((K * x)[1]) for x in boundary(c)), 1.0; atol=1e-6)
            c = Week15.terminal_region(P, K, 1.0; x_max=0.5)       # now the state box binds
            @test isapprox(maximum(maximum(abs, x) for x in boundary(c)), 0.5; atol=1e-6)
            @test maximum(abs((K * x)[1]) for x in boundary(c)) < 1.0
        end

        @testset "polytope admissible, box only control invariant (Definition 15.2)" begin
            # (iii): ℓ(x, u) + F(x⁺) - F(x) = (u + Kx)'(R + B'P B)(u + Kx), so (iii) forces
            # u = -K x, and holds with equality there
            S = (R_D + B_D' * P * B_D)[1]
            for (x, u) in (([0.3, -1.2], 0.4), ([-2.0, 0.7], -1.0), ([1.0, 1.0], 0.0))
                x_next = A_D * x + vec(B_D) * u
                gap = dot(x, x) + u^2 + dot(x_next, P * x_next) - dot(x, P * x)
                @test isapprox(gap, S * (u + (K * x)[1])^2; atol=1e-9)
            end
            # polytope: |K x| ≤ 1 and |K A_K x| ≤ 1 imply |K A_K^2 x| ≤ 1, so A_K keeps it
            @test isapprox(sum(abs, K * A_K^2 / H_f), 0.943; atol=1e-3)
            # box |x_i| ≤ 0.5: the LQR law leaves it from the corner (0.5, 0.5) ...
            corner = [0.5, 0.5]
            @test isapprox(A_K * corner, [0.634, -0.231]; atol=1e-3)
            # ... but u = -(x1 + 3 x2)/2 respects |u| ≤ 1 and keeps it: control invariant.
            # Both are linear, so the four corners are enough.
            for x in ([0.5, 0.5], [0.5, -0.5], [-0.5, 0.5], [-0.5, -0.5])
                u = -(x[1] + 3 * x[2]) / 2
                @test abs(u) <= 1.0
                @test maximum(abs, A_D * x + vec(B_D) * u) <= 0.5
            end
            # Lemma 15.1 fails with the box as terminal set
            x = [-0.5, 1.5]
            now = solve(x, 1; u_max=1.0, xN_max=0.5)
            next = solve(A_D * x + B_D * now.u0, 1; u_max=1.0, xN_max=0.5)
            bound = now.value - dot(x, x) - now.u0[1]^2            # V_N(x) - ℓ(x, u0)
            @test isapprox(bound, 1.798; atol=1e-3)
            @test isapprox(next.value, 2.180; atol=1e-3)
        end

        @testset "closed-loop stability + Ω invariance, no active bound (Thm 15.1)" begin
            sim = simulate([3.0, -2.0], 60, 20)
            @test norm(sim.X[:, end]) < 1e-3                       # state → 0
            lyap = quadratic(sim.X)
            @test isapprox(sim.V, lyap[1:60]; atol=1e-6)           # V_N = x'P x here
            @test all(abs.(descent_gap(sim)) .<= 1e-6)             # falls by the stage cost
            c = Week15.terminal_region(P, K, 1.0)
            entered = findfirst(<=(c), lyap)
            @test entered !== nothing && entered > 1               # enters Ω from outside
            @test all(lyap[entered:end] .<= c + 1e-9)              # Ω invariant
        end

        @testset "ch15 figure run, as figure_data.jl: x0 = (5, 2), |u| ≤ 1" begin
            # Pins every claim in the ch15 trajectory caption for the plotted run itself.
            u_max, x0 = 1.0, [5.0, 2.0]
            c = Week15.terminal_region(P, K, u_max)
            sim = simulate(x0, 40, 20; u_max=u_max)
            @test all(abs.(sim.U) .<= u_max + 1e-6)                # input bound honored
            @test findall(abs.(vec(sim.U)) .>= u_max - 1e-6) == 1:4    # active 4 steps
            @test isapprox(sim.X[:, 3], [7.0, 0.0]; atol=1e-5)     # where it turns back
            @test norm(sim.X[:, end]) < 1e-3                       # converges to the origin
            @test all(abs.(descent_gap(sim)) .<= 1e-6 * sim.V[1])  # V_N falls by ℓ exactly
            lyap = quadratic(sim.X)
            @test findall(>(1e-9), diff(lyap)) == [1]              # x'P x rises, once
            @test isapprox(lyap[1:2], [91.9, 117.1]; atol=0.1)
            @test isapprox(sim.V[1], 215.7; atol=0.1)
            @test all(sim.V[1:4] .> lyap[1:4] .+ 1.0)              # V_N = x'P x only from
            @test isapprox(sim.V[5:end], lyap[5:40]; atol=1e-6)    # step 4 on
            @test findfirst(<=(c), lyap) == 8                      # enters Ω at step 7
            @test all(lyap[8:end] .<= c + 1e-9)                    # and never leaves
            x_N = solve(x0, 20; u_max=u_max).x_traj[:, end]        # lands in Ω unforced,
            @test dot(x_N, P * x_N) <= c                           # so V_20 = V*
        end

        @testset "feasible set grows with N (Theorem 15.2)" begin
            x0, u_max = [10.0, 0.0], 1.0
            for (N, terminal) in ((5, (; xN_max=0.5)), (2, (; H_f=H_f)))
                @test_throws ErrorException solve(x0, N; u_max=u_max, terminal...)
                for longer in (N + 1, N + 2, 40)
                    res = solve(x0, longer; u_max=u_max, terminal...)
                    x_N = res.x_traj[:, end]
                    if haskey(terminal, :xN_max)
                        @test maximum(abs, x_N) <= 0.5 + 1e-5      # terminal box met
                    else
                        @test maximum(abs, H_f * x_N) <= 1 + 1e-5  # polytope met
                    end
                    @test all(abs.(res.u_traj) .<= u_max + 1e-6)   # input box met
                end
            end
        end

        @testset "recursive feasibility along the closed loop (Theorem 15.2)" begin
            # `receding_horizon` raises at the first infeasible problem, so a run that
            # returns was feasible at all 30 steps. N = 6 (box) and N = 3 (polytope) are the
            # shortest feasible horizons from (10, 0); one step less raises at once.
            for (N, terminal) in ((5, (; xN_max=0.5)), (2, (; H_f=H_f)))
                @test_throws ErrorException simulate([10.0, 0.0], 30, N; u_max=1.0,
                                                     terminal...)
            end
            sim = simulate([10.0, 0.0], 30, 6; u_max=1.0, xN_max=0.5)
            @test norm(sim.X[:, end]) < 1e-3
            # the polytope satisfies all of Definition 15.2, so Lemma 15.1 holds as well
            sim = simulate([10.0, 0.0], 30, 3; u_max=1.0, H_f=H_f)
            @test norm(sim.X[:, end]) < 1e-3
            @test maximum(descent_gap(sim)) <= 1e-6 * sim.V[1]
            @test minimum(descent_gap(sim)) < -1.0                 # a strict inequality
        end

        @testset "no horizon helps a state the input cannot bring back" begin
            # x⁺ = 2x + u, |u| ≤ 1: |x| ≥ 1 cannot be reduced
            a, one_ = fill(2.0, 1, 1), fill(1.0, 1, 1)
            p, _ = Week13base.dare_gain(a, one_, one_, one_)
            for N in (1, 5, 20)
                prob = Week15.build_mpc_qp(a, one_, one_, one_, p, [1.5], N; u_max=1.0,
                                           xN_max=0.5)
                @test_throws ErrorException Week15.solve_mpc(prob)
            end
            # without the terminal set the program is feasible and the loop diverges
            sim = Week15.receding_horizon(a, one_, one_, one_, p, [1.5], 5, 5; u_max=1.0)
            @test isapprox(vec(sim.X), [1.5, 2.0, 3.0, 5.0, 9.0, 17.0]; atol=1e-5)
        end

        @testset "F = x'P x is exact from a finite horizon on (Exercise 6)" begin
            runs = [solve([10.0, 0.0], N; u_max=1.0) for N in (1, 2, 3, 4, 5, 6, 20)]
            values = [res.value for res in runs]
            @test isapprox(values, [295.98, 319.32, 320.25, 320.25, 320.28, 320.28, 320.28];
                           atol=0.01)
            @test values[4] < values[5] - 0.03                     # not yet exact at N = 4
            @test isapprox(values[5], values[7]; rtol=1e-8)        # exact at N = 5
            @test all(isapprox(res.u0[1], -1.0; atol=1e-6) for res in runs)
            # the reason: from the predicted x_N the LQR law respects |u| ≤ 1 for ever at
            # N = 5, and not at N = 4
            largest_input(x) = maximum(abs((K * A_K^j * x)[1]) for j in 0:60)
            @test largest_input(runs[4].x_traj[:, end]) > 1.0
            @test largest_input(runs[5].x_traj[:, end]) <= 1.0
            # from (10, -4) the first move is wrong at N = 1, although no bound is active
            first_moves = [solve([10.0, -4.0], N; u_max=1.0).u0[1]
                           for N in (1, 2, 3, 4, 20)]
            @test isapprox(first_moves[1], -0.23; atol=0.005)
            @test isapprox(first_moves[1], -(K * [10.0, -4.0])[1]; atol=1e-6)
            @test abs(first_moves[3] - first_moves[5]) > 1e-3
            @test isapprox(first_moves[4:5], [0.438164, 0.438164]; atol=1e-5)
        end

        @testset "another terminal cost: error not monotone in N (Exercise 6)" begin
            x0, F = [1.0, 0.5], P + Q_D                            # F = x'(P + I)x
            errors = map(1:6) do N
                _, u0, _ = Week15.kkt_solve_unconstrained(A_D, B_D, Q_D, R_D, F, x0, N)
                abs(u0[1] + (K * x0)[1])
            end
            @test all(isapprox.(errors[1:4], [0.0098, 0.1019, 0.0355, 0.0066]; atol=5e-5))
            @test errors[6] < 1e-5
        end
    end
end
