# runtests.jl — Week-11 Julia companion test suite.
#
# Pins the SAME literal constants as the Python suite
# (experiments/python/week11/test_state_space.py), so the ControlSystems.jl and
# python-control implementations are parity-locked without runtime cross-calls
# (STYLE.md §8 testing bar):
#   * H(jw) = 1/(m (jw)^2 + c jw + k) at w in {0.1, 0.5, 1.0, 3.0}, atol 1e-9, for
#     (m, c, k) = (1, 0.4, 2) and (2, 0.3, 5) (m != 1 exposes a lost factor 1/m);
#   * DC gain H(0) = 1/k, atol 1e-9;
#   * poles(ss) == eigvals(A) == -0.2 +/- 1.4i, modulus sqrt(k/m), < 1e-12;
#   * a hidden growing mode leaves H = 1/(s+1) unchanged (< 1e-12);
#   * exact ZOH pair == closed forms (< 1e-12) and c2d(:zoh) agrees (atol 1e-9);
#   * forward Euler is the first-order truncation: matches ZOH at dt=1e-3 (atol 1e-5),
#     diverges from it at dt=0.5 (atol 1e-2), and halving dt divides its error by 4;
#   * Euler is stable only for dt < c/k = 0.2, ZOH at every step.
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
        for (m, c, k) in ((M_, C_, K_), (2.0, 0.3, 5.0)), w in (0.1, 0.5, 1.0, 3.0)
            plant = Week11.mass_spring_damper(m, c, k)
            s = im * w
            analytic = 1.0 / (m * s^2 + c * s + k)
            @test isapprox(Week11.freq_response(plant, w), analytic; atol=1e-9)
            H = Week11.transfer_function(plant)
            @test isapprox(Week11.freq_response(H, w), analytic; atol=1e-9)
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

    @testset "poles equal eigvals(A) = -0.2 +/- 1.4i (< 1e-12)" begin
        lam = sort(poles(sys); by=imag)
        @test isapprox(lam, sort(eigvals(A); by=imag); atol=1e-12)
        @test isapprox(lam, [-0.2 - 1.4im, -0.2 + 1.4im]; atol=1e-12)
        @test isapprox(abs.(lam), fill(sqrt(K_ / M_), 2); atol=1e-12)  # natural frequency
    end

    @testset "a hidden growing mode leaves no trace in H" begin
        # Two realizations of 1/(s+1); the second contains the unexcited mode e^{2t}.
        one_state = ss([-1.0;;], [1.0;;], [1.0;;], [0.0;;])
        two_state = ss([-1.0 0.0; 0.0 2.0], [1.0; 0.0;;], [1.0 1.0], [0.0;;])
        for w in (0.1, 1.0, 5.0)
            H = 1.0 / (im * w + 1.0)
            @test isapprox(Week11.freq_response(one_state, w), H; atol=1e-12)
            @test isapprox(Week11.freq_response(two_state, w), H; atol=1e-12)
        end
        @test maximum(real(poles(two_state))) == 2.0
    end

    @testset "exact ZOH pair matches the closed forms and c2d" begin
        a, w = 0.2, 1.4  # poles -a +/- iw
        for dt in (0.05, 0.5)
            Ad = exp(-a * dt) * (cos(w * dt) * I + sin(w * dt) / w * (A + a * I))
            Bd = A \ ((Ad - I) * sys.B)  # the integral, for invertible A
            Ad_c, Bd_c = Week11.zoh_pair(A, sys.B, dt)
            @test isapprox(Week11.discretize_zoh(A, dt), Ad; atol=1e-12)
            @test isapprox(Ad_c, Ad; atol=1e-12)
            @test isapprox(Bd_c, Bd; atol=1e-12)
            dsys = c2d(sys, dt, :zoh)  # ControlSystems' ZOH must agree
            @test isapprox(dsys.A, Ad_c; atol=1e-9)
            @test isapprox(dsys.B, Bd_c; atol=1e-9)
        end
        # Singular A: at dt = 1 the double integrator is the plant of Weeks 13 and 15.
        Ad_i, Bd_i = Week11.zoh_pair([0.0 1.0; 0.0 0.0], [0.0; 1.0;;], 1.0)
        @test isapprox(Ad_i, [1.0 1.0; 0.0 1.0]; atol=1e-12)
        @test isapprox(Bd_i, [0.5; 1.0;;]; atol=1e-12)
    end

    @testset "Euler is the first-order truncation of ZOH" begin
        @test isapprox(Week11.discretize_euler(A, 1e-3), Week11.discretize_zoh(A, 1e-3);
                       atol=1e-5)
        @test !isapprox(Week11.discretize_euler(A, 0.5), Week11.discretize_zoh(A, 0.5);
                        atol=1e-2)
        # Halving the step from 0.01 to 0.005 divides the per-step error by 4 (3.9994).
        err(dt) = norm(Week11.discretize_euler(A, dt) - Week11.discretize_zoh(A, dt))
        @test isapprox(err(0.01) / err(0.005), 4.0; atol=1e-2)
    end

    @testset "Euler is stable only for dt < c/k, ZOH at every step" begin
        rho(M) = maximum(abs.(eigvals(M)))
        for dt in (0.05, 0.19, 0.2, 0.21, 0.5, 5.0)
            closed_form = sqrt(1.0 - (C_ / M_) * dt + (K_ / M_) * dt^2)
            @test isapprox(rho(Week11.discretize_euler(A, dt)), closed_form; atol=1e-12)
            @test isapprox(rho(Week11.discretize_zoh(A, dt)), exp(-0.2 * dt); atol=1e-12)
        end
        limit = C_ / K_
        @test rho(Week11.discretize_euler(A, 0.95 * limit)) < 1.0
        @test rho(Week11.discretize_euler(A, 1.05 * limit)) > 1.0
    end

    @testset "A matrix matches the Python literal [0 1; -k/m -c/m]" begin
        @test A == [0.0 1.0; -K_/M_ -C_/M_]
    end
end
