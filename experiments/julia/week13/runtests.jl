# runtests.jl — Week-13 Julia companion test suite.
#
# Pins the SAME literal constants as the Python suite
# (experiments/python/week13/test_lqr.py), so the ControlSystems.jl and
# scipy/python-control implementations are parity-locked without runtime cross-calls
# (STYLE.md §8 testing bar):
#   * the DARE / CARE residuals are zero (atol 1e-9) and K matches its definition;
#   * the finite-horizon policy costs x0^T P_0 x0, the minimum over all input sequences
#     (rtol 1e-12), and the backward recursion converges to the ARE gain (atol 1e-8);
#   * from P = 0 the iterates increase to the ARE solution, below the cost of any
#     stabilizing feedback; the Riccati map itself is not a contraction in any norm;
#   * the simulated optimal closed-loop cost equals x0^T P x0 (rtol 1e-6);
#   * the optimal closed loop is Schur (discrete) / Hurwitz (continuous);
#   * the Riccati iterates are symmetric positive semidefinite;
#   * the margins of Prop 13.1: (1/2, inf) for full-state LQR in continuous time, a
#     bounded plant-dependent interval in discrete time, and for Doyle's 1978 LQG loop a
#     stable interval around beta = 1 that shrinks as the weights grow (beta multiplies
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

    @testset "finite-horizon policy attains the minimum cost (Theorem 13.1)" begin
        # QN != Q at finite N. `residual` stacks the cost of an input sequence into a vector
        # (Q = I, R = 1), so dense least squares gives the minimum without any Riccati step.
        N, QN = 4, [7.0 1.0; 1.0 3.0]
        P_list, K_list = Week13.riccati_recursion(A_D, B_D, Q_D, R_D, QN, N)
        half = cholesky(QN).U
        function residual(x0, inputs)
            x, parts = x0, Float64[]
            for u in inputs
                append!(parts, x, u)
                x = A_D * x + vec(B_D) * u
            end
            return append!(parts, half * x)
        end
        for x0 in ([1.0, 0.0], [1.0, -1.0], [-2.0, 3.0])
            x, inputs = x0, Float64[]
            for k in 1:N
                push!(inputs, -(K_list[k] * x)[1])
                x = A_D * x + vec(B_D) * inputs[end]
            end
            free = residual(x0, zeros(N))
            jac = reduce(hcat, [residual(x0, Float64.(1:N .== j)) - free for j in 1:N])
            value = dot(x0, P_list[1] * x0)
            @test isapprox(sum(abs2, residual(x0, inputs)), value; rtol=1e-12)
            @test isapprox(sum(abs2, residual(x0, -(jac \ free))), value; rtol=1e-12)
        end
    end

    @testset "Riccati iterates increase to the DARE solution (Theorem 13.2)" begin
        P_inf, K = Week13.dare_gain(A_D, B_D, Q_D, R_D)
        P_list, _ = Week13.riccati_recursion(A_D, B_D, Q_D, R_D, zeros(2, 2), 40)
        smallest(M) = minimum(eigvals(Symmetric(0.5 * (M + M'))))
        @test all(smallest(P_list[k] - P_list[k + 1]) > -1e-12 for k in 1:40)
        K_other = 1.5 * K                                  # stabilizing but not optimal
        A_other = A_D - B_D * K_other
        @test Week13.spectral_radius(A_other) < 1.0
        stage = Q_D + K_other' * R_D * K_other
        bound = sum((A_other')^k * stage * A_other^k for k in 0:400)
        @test all(smallest(bound - P) > -1e-12 for P in P_list)
        @test isapprox(P_list[1], P_inf; atol=1e-12)
        above, _ = Week13.riccati_recursion(A_D, B_D, Q_D, R_D, 1e3 * Q_D, 40)
        @test isapprox(above[1], P_inf; atol=1e-12)
    end

    @testset "the Riccati map is not a contraction in any norm" begin
        # near P = 0 the map acts as D -> A^T D A, which fixes E = diag(0, 1)
        E = [0.0 0.0; 0.0 1.0]
        @test A_D' * E * A_D == E
        riccati_map(P) = Week13.riccati_recursion(A_D, B_D, Q_D, R_D, P, 1)[1][1]
        for eps in (1.0, 1e-1, 1e-2, 1e-3)
            image = riccati_map(eps * E) - riccati_map(zeros(2, 2))
            @test isapprox(image, eps / (1 + eps) * E; atol=1e-12)
        end
    end

    @testset "detectability selects the stabilizing solution" begin
        # x+ = 2x + u with q = 0: p = 0 and p = 3 both solve the DARE; p = 0 leaves pole 2
        a, b, q, r = fill(2.0, 1, 1), fill(1.0, 1, 1), fill(0.0, 1, 1), fill(1.0, 1, 1)
        for (p, pole) in ((0.0, 2.0), (3.0, 0.5))
            P_list, K_list = Week13.riccati_recursion(a, b, q, r, fill(p, 1, 1), 1)
            @test isapprox(P_list[1][1], p; atol=1e-12)
            @test isapprox((a - b * K_list[1])[1], pole; atol=1e-12)
        end
        @test Week13.riccati_recursion(a, b, q, r, q, 50)[1][1][1] == 0.0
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

    @testset "cost-to-go falls by the stage cost (Exercise 3)" begin
        P, K = Week13.dare_gain(A_D, B_D, Q_D, R_D)
        @test minimum(eigvals(Symmetric(P))) > 1.0         # Q > 0, so P > 0
        x = [-2.0, 3.0]
        for _ in 1:10
            u = -K * x
            x_next = A_D * x + B_D * u
            stage = dot(x, Q_D * x) + dot(u, R_D * u)
            @test isapprox(dot(x, P * x) - dot(x_next, P * x_next), stage; atol=1e-12)
            x = x_next
        end
        # detectable but not observable: the stable mode that Q does not see costs nothing
        P_singular, _ = Week13.dare_gain([0.5 0.0; 0.0 2.0], reshape([0.0, 1.0], 2, 1),
                                         [0.0 0.0; 0.0 1.0], R_D)
        @test isapprox(P_singular, [0.0 0.0; 0.0 2 + sqrt(5)]; atol=1e-9)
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

    @testset "LQR keeps its (1/2, inf) margin in continuous time (Prop 13.1(i))" begin
        A, B, _ = Week13.doyle_plant()
        K, _ = Week13.doyle_gains()
        for beta in (0.5, 1.0, 2.0, 5.0)
            @test Week13.spectral_abscissa(A - beta * B * K) < 0.0
        end
        for degrees in (-60.0, -30.0, 30.0, 60.0)
            @test Week13.spectral_abscissa(A - cis(deg2rad(degrees)) * B * K) < 0.0
        end
        # beta = 1/2 needs Q > 0: with Q = diag(0, 7) the gain is [4, 3] and halving it
        # leaves the eigenvalues 0 and -5/2
        A2, B2 = [0.0 1.0; 2.0 -1.0], reshape([0.0, 1.0], 2, 1)
        _, K2 = Week13.care_gain(A2, B2, [0.0 0.0; 0.0 7.0], R_D)
        @test isapprox(K2, [4.0 3.0]; atol=1e-9)
        @test isapprox(Week13.spectral_abscissa(A2 - 0.5 * B2 * K2), 0.0; atol=1e-9)
        @test Week13.spectral_abscissa(A2 - 0.51 * B2 * K2) < -1e-3
        _, K3 = Week13.care_gain(A2, B2, [1.0 0.0; 0.0 7.0], R_D)
        @test Week13.spectral_abscissa(A2 - 0.5 * B2 * K3) < -1e-3
    end

    @testset "discrete LQR margins are bounded (Prop 13.1(ii))" begin
        P, K = Week13.dare_gain(A_D, B_D, Q_D, R_D)
        beta_lo, beta_hi, phase = Week13.discrete_lqr_margins(B_D, R_D, P)
        @test isapprox(beta_lo, 0.697115149; atol=1e-9)
        @test isapprox(beta_hi, 1.768294198; atol=1e-9)
        @test isapprox(rad2deg(phase), 25.0941; atol=1e-4)
        radius(beta) = Week13.spectral_radius(A_D - beta * B_D * K)
        @test all(radius(beta) < 1.0 for beta in range(beta_lo, beta_hi; length=25))
        @test all(radius(cis(theta)) < 1.0 for theta in range(-phase, phase; length=25))
        @test radius(1e-3) < 1.0                           # exact gain margin (0, 1.9446)
        @test radius(1.9446) < 1.0 < radius(1.9447)
        @test isapprox(radius(2.0), 1.0720372859950; atol=1e-12)
        @test radius(cis(deg2rad(39.06))) < 1.0 < radius(cis(deg2rad(39.07)))
        # with R = 1/4 the guarantee is narrower; the loop is stable up to beta = 1.6632
        r = fill(0.25, 1, 1)
        P4, K4 = Week13.dare_gain(A_D, B_D, Q_D, r)
        lo4, hi4, _ = Week13.discrete_lqr_margins(B_D, r, P4)
        @test isapprox(lo4, 0.780048433; atol=1e-9)
        @test isapprox(hi4, 1.392702728; atol=1e-9)
        radius4(beta) = Week13.spectral_radius(A_D - beta * B_D * K4)
        @test radius4(1.6632) < 1.0 < radius4(1.6633)
        two = Matrix{Float64}(I, 2, 2)                     # the bound is for one input
        @test_throws ArgumentError Week13.discrete_lqr_margins(two, two, two)
        # x+ = 2x + u with q = r = 1 is unstable at beta = 1/2 and at beta = 2
        a, one_ = fill(2.0, 1, 1), fill(1.0, 1, 1)
        P1, K1 = Week13.dare_gain(a, one_, one_, one_)
        golden = (1 + sqrt(5)) / 2
        @test isapprox(K1[1], golden; atol=1e-12)
        @test isapprox(abs(2 - 0.5 * K1[1]), 1.1909830056; atol=1e-9)
        @test abs(2 - 2.0 * K1[1]) > 1.0
        lo1, hi1, _ = Week13.discrete_lqr_margins(one_, one_, P1)
        @test 1 / golden < lo1 < hi1 < 3 / golden
    end

    @testset "LQG loses the gain margin (Doyle 1978)" begin
        K, L = Week13.doyle_gains()
        @test Week13.spectral_abscissa(Week13.lqg_closed_loop(1.0, K, L)) < 0.0  # nominal
        @test Week13.spectral_abscissa(Week13.lqg_closed_loop(0.9, K, L)) > 0.0  # -10%
        @test Week13.spectral_abscissa(Week13.lqg_closed_loop(1.1, K, L)) > 0.0  # +10%
        # Prop 13.1(iii), Exercise 5: a stable interval that shrinks as the weights grow
        for (weight, lo, hi, stable, unstable) in
            ((1.0, 0.920844087, 1.055728090, (0.921, 0.93, 1.05),
              (0.91, 0.92, 1.056, 1.06)),
             (1e6, 0.999004986, 1.000000996, (0.99901, 0.9995, 1.0000009),
              (0.998, 0.999, 1.0000011, 1.0001)))
            Kw, Lw = Week13.doyle_gains(weight, weight)
            entry = 2 + sqrt(4 + weight)
            @test all(isapprox.(Kw, entry; rtol=1e-9))
            @test all(isapprox.(Lw, entry; rtol=1e-9))
            beta_lo, beta_hi = Week13.lqg_gain_interval(Kw, Lw)
            @test isapprox(beta_lo, lo; atol=1e-9)
            @test isapprox(beta_hi, hi; atol=1e-9)
            abscissa(beta) = Week13.spectral_abscissa(Week13.lqg_closed_loop(beta, Kw, Lw))
            @test all(abscissa(beta) < 0.0 for beta in stable)
            @test all(abscissa(beta) > 0.0 for beta in unstable)
        end
        # the constant term of the characteristic polynomial is 1 + (1 - beta) d f
        K15, L15 = Week13.doyle_gains(1.0, 5.0)
        for beta in (0.9, 1.0, 1.1)
            @test isapprox(det(Week13.lqg_closed_loop(beta, K15, L15)),
                           1 + (1 - beta) * L15[1] * K15[1]; atol=1e-9)
        end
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
