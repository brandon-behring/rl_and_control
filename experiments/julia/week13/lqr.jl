# lqr.jl — Linear-quadratic regulation (LQR) and the LQG separation principle (Week 13).
#
# ControlSystems.jl mirror of the Python companion experiments/python/week13/lqr.py
# and a Track-2 backfill unit (B1) for Julia's control-theory lane (W11-18): every
# function matches the Python original name-for-name, and the test suite
# (week13/runtests.jl) pins the SAME literal constants the Python suite pins, so the
# two implementations are parity-locked without runtime cross-calls (STYLE.md §8).
# LQR is exact dynamic programming: the finite-horizon backward Riccati recursion is
# Chapter 1's value iteration on a quadratic value function, and the infinite-horizon
# gain solves an algebraic Riccati equation (`are`, ControlSystems). The module also
# reproduces Doyle's 1978 example: LQG forfeits LQR's guaranteed gain margin.
#
# References: Lewis, Vrabie & Syrmos, *Optimal Control*, 3rd ed.; Bertsekas, *Dynamic
# Programming and Optimal Control*, Vol. I; Doyle (1978), "Guaranteed Margins for LQG
# Regulators." Ported from experiments/python/week13/lqr.py.

using ControlSystems
using LinearAlgebra

# --- finite-horizon Riccati recursion -------------------------------------------

"""
    riccati_recursion(A, B, Q, R, QN, N) -> (P_list, K_list)

Backward finite-horizon Riccati recursion (Theorem 13.1). Returns `(P_list, K_list)`
with `P_list[k]` the cost-to-go matrix at step `k` (length `N+1`, `P_list[end] = QN`)
and `K_list[k]` the gain in `u_k = -K_list[k] x_k` (length `N`). Indices are 1-based,
so `P_list[1]` / `K_list[1]` are the first step (the Python `P_list[0]` / `K_list[0]`).
"""
function riccati_recursion(A::AbstractMatrix,
                           B::AbstractMatrix,
                           Q::AbstractMatrix,
                           R::AbstractMatrix,
                           QN::AbstractMatrix,
                           N::Int)
    n, m = size(A, 1), size(B, 2)
    P_list = [zeros(n, n) for _ in 0:N]
    K_list = [zeros(m, n) for _ in 1:N]
    P_list[N + 1] = Matrix{Float64}(QN)
    for k in N:-1:1
        P_next = P_list[k + 1]
        gain = (R + B' * P_next * B) \ (B' * P_next * A)
        P_list[k] = Q + A' * P_next * A - A' * P_next * B * gain
        K_list[k] = gain
    end
    return P_list, K_list
end

"""
    dare_gain(A, B, Q, R) -> (P, K)

Infinite-horizon discrete LQR: solve the DARE, return `(P, K)` (Theorem 13.2).
`K = (R + B^T P B)^{-1} B^T P A` and the closed loop `A - B K` is Schur.
"""
function dare_gain(A::AbstractMatrix,
                   B::AbstractMatrix,
                   Q::AbstractMatrix,
                   R::AbstractMatrix)
    P = are(Discrete, A, B, Q, R)
    K = (R + B' * P * B) \ (B' * P * A)
    return P, K
end

"""
    care_gain(A, B, Q, R) -> (P, K)

Infinite-horizon continuous LQR: solve the CARE, return `(P, K)`.
`K = R^{-1} B^T P` and the closed loop `A - B K` is Hurwitz.
"""
function care_gain(A::AbstractMatrix,
                   B::AbstractMatrix,
                   Q::AbstractMatrix,
                   R::AbstractMatrix)
    P = are(Continuous, A, B, Q, R)
    K = R \ (B' * P)
    return P, K
end

"""
    closed_loop_cost(A, B, Q, R, K, x0, steps) -> Float64

Total discrete LQR stage cost of the loop `u = -K x` from `x0` over `steps` steps.
For the infinite-horizon optimal `K` and large `steps` this converges to `x0^T P x0`
(the optimal cost-to-go) — the check of Theorem 13.1 / Exercise 3.
"""
function closed_loop_cost(A::AbstractMatrix,
                          B::AbstractMatrix,
                          Q::AbstractMatrix,
                          R::AbstractMatrix,
                          K::AbstractMatrix,
                          x0,
                          steps::Int)
    x = reshape(Float64.(collect(x0)), :, 1)
    A_cl = A - B * K
    total = 0.0
    for _ in 1:steps
        u = -K * x
        total += (x' * Q * x + u' * R * u)[1]
        x = A_cl * x
    end
    return total
end

"""
    spectral_abscissa(M) -> Float64

Max real part of `eig(M)` — continuous-time stability iff < 0 (Hurwitz).
"""
spectral_abscissa(M::AbstractMatrix) = maximum(real(eigvals(M)))

"""
    spectral_radius(M) -> Float64

Max modulus of `eig(M)` — discrete-time stability iff < 1 (Schur).
"""
spectral_radius(M::AbstractMatrix) = maximum(abs.(eigvals(M)))

# --- Doyle (1978): LQG has no guaranteed margins --------------------------------

"""
    doyle_plant() -> (A, B, C)

Doyle's 1978 continuous-time example plant `(A, B, C)`.
"""
function doyle_plant()
    A = [1.0 1.0; 0.0 1.0]
    B = reshape([0.0, 1.0], 2, 1)
    C = [1.0 0.0]
    return A, B, C
end

"""
    doyle_gains(q=1e6, sigma=1e6) -> (K, L)

LQR gain `K` and Kalman gain `L` for Doyle's example. Cost `Q = q [[1,1],[1,1]]`,
`R = 1`; process noise `W = sigma [[1,1],[1,1]]`, measurement noise `V = 1`. Large
`q` / `sigma` drive the LQG gain margin to zero, while the LQR loop keeps its
guaranteed `[1/2, inf)` margin (Prop. 13.1).
"""
function doyle_gains(q::Float64=1e6, sigma::Float64=1e6)
    A, B, C = doyle_plant()
    M = [1.0 1.0; 1.0 1.0]
    one_ = reshape([1.0], 1, 1)
    _, K = care_gain(A, B, q * M, one_)
    # Dual ARE for the steady-state Kalman filter: Sigma solves the CARE on
    # (A^T, C^T, W, V).
    Sigma = are(Continuous, Matrix(A'), Matrix(C'), sigma * M, one_)
    L = Sigma * C'          # measurement noise V = 1
    return K, L
end

"""
    lqg_closed_loop(beta, K, L) -> Matrix

Continuous LQG closed loop with input-gain perturbation `beta` (state `[x; xhat]`).
A gain error `beta` sits between the controller and the plant, so the *plant* sees
`-beta B K xhat` while the Kalman filter is driven by the *commanded* control
`-K xhat` (what the controller knows it sent). Hence `beta` multiplies only the
top-right block; the observer block stays `A - B K - L C`. At `beta = 1` the system
is similar to `blockdiag(A - B K, A - L C)` — the separation principle — so both
spectra are Hurwitz; the off-diagonal coupling for `beta != 1` is what can destabilize.
"""
function lqg_closed_loop(beta::Float64, K::AbstractMatrix, L::AbstractMatrix)
    A, B, C = doyle_plant()
    top = hcat(A, -beta * B * K)
    bot = hcat(L * C, A - B * K - L * C)
    return vcat(top, bot)
end

"""
    gain_margin_scan(betas) -> Vector

For each `beta`, the `(beta, lqr_abscissa, lqg_abscissa)` triple — the spectral
abscissa of the LQR and LQG loops (Hurwitz iff < 0).
"""
function gain_margin_scan(betas)
    A, B, _ = doyle_plant()
    K, L = doyle_gains()
    return [(beta,
             spectral_abscissa(A - beta * B * K),
             spectral_abscissa(lqg_closed_loop(beta, K, L))) for beta in betas]
end
