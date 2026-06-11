# runtests.jl — Week-11 Julia companion test suite.
#
# Pins the SAME literal constants as the Python suite
# (experiments/python/week11/test_state_space.py), so the ControlSystems.jl and
# python-control implementations are parity-locked without runtime cross-calls
# (STYLE.md §8 testing bar):
#   * H(jw) = 1/(m (jw)^2 + c jw + k) at w in {0.1, 0.5, 1.0, 3.0}, atol 1e-9;
#   * DC gain H(0) = 1/k, atol 1e-9;
#   * poles(ss) == eigvals(A), < 1e-12;
#   * exact ZOH == exp(A*dt) (< 1e-12) and c2d(:zoh) agrees (atol 1e-9);
#   * forward Euler is the first-order truncation: matches ZOH at dt=1e-3
#     (atol 1e-5), diverges from it at dt=0.5 (atol 1e-2).
#
# Module-isolation wrapper (ssm-foundations runtests convention) so includes do
# not collide when the aggregator runs every week's suite in one process.
#
# Usage:
#     julia --project=experiments/julia experiments/julia/week11/runtests.jl

using Test
using LinearAlgebra

module Week11
include("state_space.jl")
end

using ControlSystems: ss, dcgain, c2d, poles

# The same plant constants the Python suite uses (M, C, K = 1.0, 0.4, 2.0).
const M_, C_, K_ = 1.0, 0.4, 2.0

@testset "week11 state_space" begin
    sys = Week11.mass_spring_damper(M_, C_, K_)
    A = sys.A

    @testset "transfer function matches analytic 1/(ms^2+cs+k)" begin
        for w in (0.1, 0.5, 1.0, 3.0)
            s = im * w
            analytic = 1.0 / (M_ * s^2 + C_ * s + K_)
            @test isapprox(Week11.freq_response(sys, w), analytic; atol=1e-9)
        end
    end

    @testset "ss -> tf round-trip preserves the frequency response" begin
        sys2 = ss(Week11.transfer_function(sys))
        for w in (0.1, 1.0, 5.0)
            @test isapprox(Week11.freq_response(sys, w), Week11.freq_response(sys2, w);
                           atol=1e-8)
        end
    end

    @testset "DC gain is 1/k" begin
        @test isapprox(dcgain(sys)[1], 1.0 / K_; atol=1e-9)
    end

    @testset "poles equal eigvals(A) (< 1e-12)" begin
        @test isapprox(sort(poles(sys); by=imag), sort(eigvals(A); by=imag); atol=1e-12)
    end

    @testset "exact ZOH equals the matrix exponential" begin
        dt = 0.05
        @test isapprox(Week11.discretize_zoh(A, dt), exp(A * dt); atol=1e-12)
        dsys = c2d(sys, dt, :zoh)  # ControlSystems' ZOH must agree
        @test isapprox(dsys.A, exp(A * dt); atol=1e-9)
    end

    @testset "Euler is the first-order truncation of ZOH" begin
        @test isapprox(Week11.discretize_euler(A, 1e-3), Week11.discretize_zoh(A, 1e-3);
                       atol=1e-5)
        @test !isapprox(Week11.discretize_euler(A, 0.5), Week11.discretize_zoh(A, 0.5);
                        atol=1e-2)
    end

    @testset "A matrix matches the Python literal [0 1; -k/m -c/m]" begin
        @test A == [0.0 1.0; -K_/M_ -C_/M_]
    end
end
