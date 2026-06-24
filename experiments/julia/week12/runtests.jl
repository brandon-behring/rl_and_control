# runtests.jl — Week-12 Julia companion test suite.
#
# Pins the SAME literal constants as the Python suite
# (experiments/python/week12/test_structural.py), so the ControlSystems.jl and
# scipy/python-control implementations are parity-locked without runtime cross-calls
# (STYLE.md §8 testing bar):
#   * Hurwitz / Schur verdicts agree with the eigenvalues of the pinned matrices;
#   * the Lyapunov P is symmetric positive definite for Hurwitz A (residual < 1e-10)
#     and not PD for the unstable system (eigenvalues 1, 2);
#   * the Kalman rank conditions classify the controllable plant and the rank-1
#     deficient (un)controllable / (un)observable pairs;
#   * controllability is the transpose-dual of observability (Prop. 12.1), pinned with
#     FIXED literal 3x3 / 3x2 matrices — the Python suite seeds an RNG, but cross-
#     language RNG streams do not match, so the Julia mirror uses explicit literals
#     (same mathematical claim, documented deviation);
#   * the controllability Gramian solves its Lyapunov equation, is PD iff controllable,
#     and rejects non-Hurwitz A;
#   * the numerical rank verdict depends on the tolerance convention (Exercise 6);
#   * cross-check vs ControlSystems ctrb / obsv / gram (cross-library < 1e-9).
#
# Module-isolation wrapper so includes do not collide when the aggregator runs every
# week's suite in one process.
#
# Usage:
#     julia --project=experiments/julia experiments/julia/week12/runtests.jl

using Test
using LinearAlgebra

module Week12
include("structural.jl")
end

using ControlSystems: ctrb, obsv, gram, ss

@testset "week12 structural" begin
    @testset "Hurwitz / Schur match the eigenvalues" begin
        A_stable = [-1.0 2.0; 0.0 -3.0]                     # eigenvalues -1, -3
        @test Week12.is_hurwitz(A_stable)                   # both Re < 0 -> stable flow
        @test !Week12.is_schur(A_stable)                    # |-3| > 1 -> unstable map
        A_schur = [0.5 0.1; 0.0 -0.3]                       # |eig| = 0.5, 0.3 < 1
        @test Week12.is_schur(A_schur)
        @test Week12.is_hurwitz(diagm([-0.5, -0.3]))
        @test !Week12.is_hurwitz(Week12.unstable_system())  # eigenvalues 1, 2
    end

    @testset "Lyapunov certifies Hurwitz" begin
        A, _, _ = Week12.damped_oscillator()
        Q = Matrix{Float64}(I, 2, 2)
        P = Week12.lyapunov_solve(A, Q)
        @test isapprox(P, P'; atol=1e-12)                   # symmetric
        @test Week12.is_positive_definite(P)                # Hurwitz -> P > 0
        @test isapprox(A' * P + P * A, -Q; atol=1e-10)      # residual zero
    end

    @testset "Lyapunov fails for the unstable system" begin
        A = Week12.unstable_system()                        # eigs 1, 2 (P unique)
        Q = Matrix{Float64}(I, 2, 2)
        P = Week12.lyapunov_solve(A, Q)
        @test isapprox(A' * P + P * A, -Q; atol=1e-10)      # still solves it
        @test !Week12.is_positive_definite(P)               # P not PD -> A not Hurwitz
    end

    @testset "controllability rank conditions" begin
        A, B, _ = Week12.damped_oscillator()
        @test Week12.is_controllable(A, B)
        @test rank(Week12.controllability_matrix(A, B)) == 2
        A_u, B_u = Week12.uncontrollable_pair()
        @test !Week12.is_controllable(A_u, B_u)
        @test rank(Week12.controllability_matrix(A_u, B_u)) == 1
    end

    @testset "observability rank conditions" begin
        A, _, C = Week12.damped_oscillator()
        @test Week12.is_observable(A, C)
        @test rank(Week12.observability_matrix(A, C)) == 2
        A_o, C_o = Week12.unobservable_pair()
        @test !Week12.is_observable(A_o, C_o)
        @test rank(Week12.observability_matrix(A_o, C_o)) == 1
    end

    @testset "observability is the transpose-dual of controllability (Prop 12.1)" begin
        # Fixed literal matrices (see header): the identity O(A^T, B^T) = C(A, B)^T is
        # exact for any A, B; these pins make (A, B) controllable so the verdicts agree.
        A = [1.0 2.0 0.0; 0.0 -1.0 1.0; 1.0 0.0 -2.0]
        B = [1.0 0.0; 0.0 1.0; 1.0 1.0]
        @test isapprox(Week12.observability_matrix(Matrix(A'), Matrix(B')),
                       Matrix(Week12.controllability_matrix(A, B)');
                       atol=1e-12)
        @test Week12.is_controllable(A, B) == Week12.is_observable(Matrix(A'), Matrix(B'))
    end

    @testset "Gramian solves its Lyapunov equation and tracks controllability" begin
        A, B, _ = Week12.damped_oscillator()
        W_c = Week12.controllability_gramian(A, B)
        @test isapprox(A * W_c + W_c * A', -B * B'; atol=1e-10)
        @test Week12.is_positive_definite(W_c)              # controllable -> W_c > 0
        A_u, B_u = Week12.uncontrollable_pair()             # stable but uncontrollable
        W_u = Week12.controllability_gramian(A_u, B_u)
        @test isapprox(A_u * W_u + W_u * A_u', -B_u * B_u'; atol=1e-10)
        @test !Week12.is_positive_definite(W_u)             # singular Gramian
    end

    @testset "Gramian rejects the unstable system" begin
        @test_throws ArgumentError Week12.controllability_gramian(Week12.unstable_system(),
                                                                  reshape([1.0, 1.0], 2, 1))
    end

    @testset "numerical rank depends on the tolerance convention (Exercise 6)" begin
        # (A, eps*B) is controllable for every eps > 0. Julia's default `rank` uses a
        # RELATIVE tolerance (scale-invariant), so it reports full rank at every eps; a
        # FIXED absolute tolerance reads the down-scaled matrix as rank-deficient.
        A = [0.0 1.0; -2.0 -0.4]
        big = Week12.controllability_matrix(A, reshape([0.0, 1.0], 2, 1))
        tiny = Week12.controllability_matrix(A, reshape([0.0, 1e-12], 2, 1))
        @test rank(big) == 2
        @test rank(tiny) == 2                  # relative default: scale-invariant
        @test rank(tiny; atol=1e-9) < 2        # absolute threshold flips
    end

    @testset "cross-check vs ControlSystems ctrb / obsv / gram (< 1e-9)" begin
        A, B, C = Week12.damped_oscillator()
        @test isapprox(Week12.controllability_matrix(A, B), ctrb(A, B); atol=1e-12)
        @test isapprox(Week12.observability_matrix(A, C), obsv(A, C); atol=1e-12)
        # gram needs a StateSpace; the controllability Gramian depends only on (A, B).
        sys = ss(A, B, C, zeros(1, 1))
        @test isapprox(Week12.controllability_gramian(A, B), gram(sys, :c); atol=1e-9)
        A_u, B_u = Week12.uncontrollable_pair()
        lib_controllable = rank(ctrb(A_u, B_u)) == 2
        @test lib_controllable == Week12.is_controllable(A_u, B_u)  # both "uncontrollable"
    end
end
