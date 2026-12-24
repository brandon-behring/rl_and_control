# structural.jl — Structural properties of linear state-space models (Week 12).
#
# ControlSystems.jl / LinearAlgebra mirror of the Python companion
# experiments/python/week12/structural.py and a Track-2 backfill unit (B1) for
# Julia's control-theory lane (W11-18): every function matches the Python original
# name-for-name, and the test suite (week12/runtests.jl) pins the SAME literal
# constants the Python suite pins, so the two implementations are parity-locked
# without runtime cross-calls (STYLE.md §8). The Lyapunov solves use ControlSystems'
# `lyap`, which solves `M X + X M' = -N`; the tests cross-check ctrb / obsv / gram
# against ControlSystems' own routines.
#
# References: Sontag, *Mathematical Control Theory*, 2nd ed.; Åström & Murray,
# *Feedback Systems*, 2nd ed. Ported from experiments/python/week12/structural.py.

using ControlSystems
using LinearAlgebra

# --- stability ------------------------------------------------------------------

"""
    is_hurwitz(A; tol=1e-12) -> Bool

Return `true` if every eigenvalue of `A` has strictly negative real part — exactly
the condition for the continuous-time flow `x' = A x` to be asymptotically stable
(Theorem 12.1).
"""
is_hurwitz(A::AbstractMatrix; tol::Float64=1e-12) = maximum(real(eigvals(A))) < -tol

"""
    is_schur(A; tol=1e-12) -> Bool

Return `true` if every eigenvalue of `A` lies strictly inside the unit disk (spectral
radius < 1) — the discrete-time asymptotic-stability condition for `x_{k+1} = A x_k`
(Theorem 12.1).
"""
is_schur(A::AbstractMatrix; tol::Float64=1e-12) = maximum(abs.(eigvals(A))) < 1.0 - tol

"""
    lyapunov_solve(A, Q) -> Matrix

Solve the continuous Lyapunov equation `A^T P + P A = -Q` for `P`. ControlSystems'
`lyap(M, N)` solves `M X + X M^T = -N`, so `lyap(A^T, Q)` is exactly this equation.
For Hurwitz `A` and `Q > 0` the unique solution `P` is symmetric positive definite
(Theorem 12.2).

Throws an `ArgumentError` if two eigenvalues of `A` sum to zero, because the solution is
then not unique or does not exist. Rounding can hide such a pair, above all when `A` is
defective, so the result is checked too: a `P` that misses the equation by more than 1e-6
relative to `Q` is rejected. If LAPACK finds the pair during the solve, the exception is a
`LAPACKException`.
"""
function lyapunov_solve(A::AbstractMatrix, Q::AbstractMatrix)
    eigenvalues = eigvals(A)
    smallest_sum = minimum(abs.(eigenvalues .+ transpose(eigenvalues)))
    if smallest_sum <= 1e-14 * maximum(abs.(eigenvalues))
        throw(ArgumentError("two eigenvalues of A sum to zero: no unique solution"))
    end
    P = lyap(Matrix(A'), Q)
    if norm(A' * P + P * A + Q) > 1e-6 * norm(Q)
        throw(ArgumentError("no accurate solution: the equation is (nearly) singular"))
    end
    return P
end

"""
    is_positive_definite(P; tol=1e-9) -> Bool

Return `true` if `P` is symmetric positive definite. Symmetrizes `P` (guarding against
round-off asymmetry) and checks that its smallest eigenvalue exceeds `tol` times its
largest absolute eigenvalue. The threshold is relative, so rescaling `P` does not change
the verdict.
"""
function is_positive_definite(P::AbstractMatrix; tol::Float64=1e-9)
    eigenvalues = eigvals(Symmetric(0.5 * (P + P')))
    return minimum(eigenvalues) > tol * maximum(abs.(eigenvalues))
end

# --- controllability / observability --------------------------------------------

"""
    controllability_matrix(A, B) -> Matrix

Kalman controllability matrix `[B, AB, A^2 B, ..., A^{n-1} B]` (Theorem 12.3).
"""
function controllability_matrix(A::AbstractMatrix, B::AbstractMatrix)
    n = size(A, 1)
    return reduce(hcat, [A^i * B for i in 0:(n - 1)])
end

"""
    observability_matrix(A, C) -> Matrix

Observability matrix `[C; CA; CA^2; ...; CA^{n-1}]` (Theorem 12.4).
"""
function observability_matrix(A::AbstractMatrix, C::AbstractMatrix)
    n = size(A, 1)
    return reduce(vcat, [C * A^i for i in 0:(n - 1)])
end

"""
    is_controllable(A, B) -> Bool

Return `true` iff `(A, B)` is controllable (controllability matrix has rank `n`). The rank
uses Julia's default tolerance. For a nearly rank-deficient matrix rounding can turn the
verdict either way, so look at its singular values too (Exercise 6).
"""
function is_controllable(A::AbstractMatrix, B::AbstractMatrix)
    return rank(controllability_matrix(A, B)) == size(A, 1)
end

"""
    is_observable(A, C) -> Bool

Return `true` iff `(A, C)` is observable (observability matrix has rank `n`). The caution
about rounding in `is_controllable` applies here too.
"""
function is_observable(A::AbstractMatrix, C::AbstractMatrix)
    return rank(observability_matrix(A, C)) == size(A, 1)
end

"""
    controllability_gramian(A, B) -> Matrix

Infinite-horizon controllability Gramian `W_c` for Hurwitz `A`, solving the Lyapunov
equation `A W_c + W_c A^T = -B B^T` (via `lyap(A, B B^T)`). `W_c` is positive definite
iff `(A, B)` is controllable. Throws `ArgumentError` for non-Hurwitz `A`, where the
infinite-horizon integral does not converge.
"""
function controllability_gramian(A::AbstractMatrix, B::AbstractMatrix)
    if !is_hurwitz(A)
        throw(ArgumentError("controllability_gramian requires a Hurwitz (stable) A."))
    end
    return lyap(A, B * B')
end

# --- canonical examples ---------------------------------------------------------

"""
    damped_oscillator(m=1.0, c=0.4, k=2.0) -> (A, B, C)

Mass-spring-damper `(A, B, C)` — Hurwitz, controllable, and observable. Shares the
Week-11 plant: state `(q, q')`, force input, position output.
"""
function damped_oscillator(m::Float64=1.0, c::Float64=0.4, k::Float64=2.0)
    A = [0.0 1.0; -k/m -c/m]
    B = reshape([0.0, 1.0 / m], 2, 1)
    C = [1.0 0.0]
    return A, B, C
end

"""
    uncontrollable_pair() -> (A, B)

A stable diagonal `(A, B)` whose second mode has no input coupling (rank C = 1).
"""
function uncontrollable_pair()
    A = [-1.0 0.0; 0.0 -2.0]
    B = reshape([1.0, 0.0], 2, 1)
    return A, B
end

"""
    unobservable_pair() -> (A, C)

Transpose-dual of `uncontrollable_pair`: a stable `(A, C)` with rank O = 1.
"""
function unobservable_pair()
    A = [-1.0 0.0; 0.0 -2.0]
    C = [1.0 0.0]
    return A, C
end

"""
    unstable_system() -> Matrix

A non-Hurwitz `A` (eigenvalues 1, 2); its Lyapunov `P` is negative definite.
"""
unstable_system() = [1.0 0.0; 0.0 2.0]
