# runtests.jl — Week-13 Julia companion test suite.
#
# Pins the SAME literal constants as the Python suite
# (experiments/python/week13/test_lqr.py), so the ControlSystems.jl and
# scipy/python-control implementations are parity-locked without runtime cross-calls
# (STYLE.md §8 testing bar):
#   * the DARE / CARE residuals are zero (atol 1e-9) and K matches its definition;
#   * the backward finite-horizon recursion converges to the ARE gain (atol 1e-8);
#   * the simulated optimal closed-loop cost equals x0^T P x0 (rtol 1e-6);
#   * the optimal closed loop is Schur (discrete) / Hurwitz (continuous);
#   * the Riccati iterates are symmetric positive semidefinite;
#   * Doyle 1978: full-state LQR keeps a [1/2, inf) gain margin while the LQG output-
#     feedback loop is destabilized by a +-10% input-gain perturbation (beta multiplies
#     only the plant-input block — the hard-won W13 detail);
#   * cross-check vs ControlSystems lqr / are (atol 1e-7).
#
# Module-isolation wrapper so includes do not collide when the aggregator runs every
# week's suite in one process.
#
# Usage:
#     julia --project=experiments/julia experiments/julia/week13/runtests.jl

using Test
using LinearAlgebra

module Week13
include("lqr.jl")
end

using ControlSystems: lqr, are, Discrete, Continuous

# discrete double integrator (controllable; Q = I detectable -> DARE well-posed)
const A_D = [1.0 1.0; 0.0 1.0]
const B_D = reshape([0.5, 1.0], 2, 1)
const Q_D = Matrix{Float64}(I, 2, 2)
const R_D = reshape([1.0], 1, 1)

# continuous double integrator for the CARE checks
const A_C = [0.0 1.0; 0.0 0.0]
const B_C = reshape([0.0, 1.0], 2, 1)

@testset "week13 lqr" begin
    @testset "DARE residual is zero (Theorem 13.2)" begin
        P, K = Week13.dare_gain(A_D, B_D, Q_D, R_D)
        rhs = Q_D + A_D' * P * A_D -
              A_D' * P * B_D * ((R_D + B_D' * P * B_D) \ (B_D' * P * A_D))
        @test isapprox(P, rhs; atol=1e-9)                  # P solves the DARE
        @test isapprox(P, P'; atol=1e-12)
        @test isapprox(K, (R_D + B_D' * P * B_D) \ (B_D' * P * A_D); atol=1e-12)
    end

    @testset "CARE residual is zero and K = R^{-1} B^T P" begin
        Q = Matrix{Float64}(I, 2, 2)
        P, K = Week13.care_gain(A_C, B_C, Q, R_D)
        residual = A_C' * P + P * A_C - P * B_C * (R_D \ (B_C' * P)) + Q
        @test isapprox(residual, zeros(2, 2); atol=1e-9)
        @test isapprox(K, R_D \ (B_C' * P); atol=1e-12)    # K = R^{-1} B^T P
    end

    @testset "finite-horizon recursion converges to the ARE" begin
        P_inf, K_inf = Week13.dare_gain(A_D, B_D, Q_D, R_D)
        P_list, K_list = Week13.riccati_recursion(A_D, B_D, Q_D, R_D, Q_D, 100)
        @test isapprox(P_list[1], P_inf; atol=1e-8)        # backward recursion -> ARE
        @test isapprox(K_list[1], K_inf; atol=1e-8)        # stationary gain
    end

    @testset "optimal cost equals the value function x0^T P x0" begin
        P, K = Week13.dare_gain(A_D, B_D, Q_D, R_D)
        for x0 in ([1.0, 0.0], [1.0, -1.0], [-2.0, 3.0])
            sim = Week13.closed_loop_cost(A_D, B_D, Q_D, R_D, K, x0, 600)
            val = dot(x0, P * x0)
            @test isapprox(sim, val; rtol=1e-6)            # optimal cost = x0^T P x0
        end
    end

    @testset "optimal closed loop is stable" begin
        _, K_d = Week13.dare_gain(A_D, B_D, Q_D, R_D)
        @test Week13.spectral_radius(A_D - B_D * K_d) < 1.0      # discrete: Schur
        _, K_c = Week13.care_gain(A_C, B_C, Matrix{Float64}(I, 2, 2), R_D)
        @test Week13.spectral_abscissa(A_C - B_C * K_c) < 0.0    # continuous: Hurwitz
    end

    @testset "Riccati iterates are symmetric PSD" begin
        P_list, _ = Week13.riccati_recursion(A_D, B_D, Q_D, R_D, Q_D, 40)
        for P in P_list
            @test isapprox(P, P'; atol=1e-12)
            @test minimum(eigvals(Symmetric(0.5 * (P + P')))) > -1e-9  # PSD cost-to-go
        end
    end

    @testset "LQR keeps its [1/2, inf) gain margin (Prop 13.1)" begin
        A, B, _ = Week13.doyle_plant()
        K, _ = Week13.doyle_gains()
        for beta in (0.5, 1.0, 2.0, 5.0)
            @test Week13.spectral_abscissa(A - beta * B * K) < 0.0
        end
    end

    @testset "LQG loses the gain margin (Doyle 1978)" begin
        K, L = Week13.doyle_gains()
        @test Week13.spectral_abscissa(Week13.lqg_closed_loop(1.0, K, L)) < 0.0  # nominal
        @test Week13.spectral_abscissa(Week13.lqg_closed_loop(0.9, K, L)) > 0.0  # -10%
        @test Week13.spectral_abscissa(Week13.lqg_closed_loop(1.1, K, L)) > 0.0  # +10%
    end

    @testset "gains match ControlSystems lqr / are (atol 1e-7)" begin
        Q = Matrix{Float64}(I, 2, 2)
        P_d, K_d = Week13.dare_gain(A_D, B_D, Q_D, R_D)
        @test isapprox(K_d, lqr(Discrete, A_D, B_D, Q_D, R_D); atol=1e-7)
        @test isapprox(P_d, are(Discrete, A_D, B_D, Q_D, R_D); atol=1e-7)
        P_c, K_c = Week13.care_gain(A_C, B_C, Q, R_D)
        @test isapprox(K_c, lqr(Continuous, A_C, B_C, Q, R_D); atol=1e-7)
        @test isapprox(P_c, are(Continuous, A_C, B_C, Q, R_D); atol=1e-7)
    end
end
