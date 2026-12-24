# state_space.jl — Linear state-space models and transfer functions (Week 11).
#
# ControlSystems.jl mirror of the Python companion
# experiments/python/week11/state_space.py and the Track-2 backfill exemplar for
# Julia's control-theory lane (W11-18): every function matches the Python original
# name-for-name, and the test suite (week11/runtests.jl) pins the SAME literal
# constants the Python suite pins, so the two implementations are parity-locked
# without runtime cross-calls (STYLE.md §8).
#
# Reference: Åström & Murray, *Feedback Systems*, 2nd ed. (fbsbook.org).
# Ported from experiments/python/week11/state_space.py (this repo).

using ControlSystems
using LinearAlgebra

"""
    mass_spring_damper(m=1.0, c=0.4, k=2.0) -> StateSpace

State-space model of `m q'' + c q' + k q = u` with state `(q, q')`.
Output is position `q`, so the transfer function is `1 / (m s^2 + c s + k)`.
"""
function mass_spring_damper(m::Float64=1.0, c::Float64=0.4, k::Float64=2.0)
    A = [0.0 1.0; -k/m -c/m]
    B = reshape([0.0, 1.0 / m], 2, 1)
    C = [1.0 0.0]
    D = zeros(1, 1)
    return ss(A, B, C, D)
end

"""
    transfer_function(sys) -> TransferFunction

Convert a state-space model to its transfer function `C(sI-A)^{-1}B + D`.
"""
transfer_function(sys::StateSpace) = tf(sys)

"""
    freq_response(sys, w) -> ComplexF64

Evaluate the (SISO) transfer function at `s = j w` as a complex scalar.
"""
freq_response(sys, w::Float64) = evalfr(sys, im * w)[1, 1]

"""
    discretize_zoh(A, dt) -> Matrix

Exact zero-order-hold state-transition matrix `A_d = exp(A * dt)`.
"""
discretize_zoh(A::AbstractMatrix, dt::Float64) = exp(A * dt)

"""
    zoh_pair(A, B, dt) -> (A_d, B_d)

Exact zero-order-hold pair for an input held constant over `dt`: `A_d = exp(A dt)` and
`B_d = (int_0^dt exp(A tau) dtau) B`, the top blocks of one matrix exponential,
`exp([A B; 0 0] dt) = [A_d B_d; 0 I]`. No inverse of `A` is needed, so `A` may be singular.
"""
function zoh_pair(A::AbstractMatrix, B::AbstractMatrix, dt::Float64)
    n, m = size(B)
    top = exp([A B; zeros(m, n + m)] * dt)[1:n, :]
    return top[:, 1:n], top[:, (n + 1):end]
end

"""
    discretize_euler(A, dt) -> Matrix

Forward-Euler state-transition matrix `A_d ≈ I + A * dt` (first-order ZOH).
"""
discretize_euler(A::AbstractMatrix, dt::Float64) = I(size(A, 1)) + A * dt
