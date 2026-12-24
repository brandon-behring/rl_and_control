# runtests.jl — Week-12 Julia companion test suite.
#
# Pins the SAME literal constants as the Python suite
# (experiments/python/week12/test_structural.py), so the ControlSystems.jl and
# scipy/python-control implementations are parity-locked without runtime cross-calls
# (STYLE.md §8 testing bar):
#   * Hurwitz / Schur verdicts agree with the eigenvalues of the pinned matrices, also
#     for complex eigenvalues and on the stability boundary;
#   * a defective boundary eigenvalue (double integrator) grows like k;
#   * the Lyapunov P is symmetric positive definite for Hurwitz A (residual < 1e-10),
#     negative definite for eigenvalues 1, 2 and indefinite for 1, -3; the solver throws if
#     two eigenvalues sum to zero, also where rounding hides the pair;
#   * the Kalman rank conditions classify the controllable plant and the rank-1
#     deficient (un)controllable / (un)observable pairs;
#   * controllability is the transpose-dual of observability (Prop. 12.1), pinned with
#     FIXED literal 3x3 / 3x2 matrices — the Python suite seeds an RNG, but cross-
#     language RNG streams do not match, so the Julia mirror uses explicit literals
#     (same mathematical claim, documented deviation). For the same reason the
#     random-matrix "iff" tests of the Python suite have no Julia counterpart, and the
#     policy-evaluation, input-energy and Chapter-10 checks are Python only too;
#   * the controllability Gramian solves its Lyapunov equation, is PD iff controllable
#     at every input scale, and rejects non-Hurwitz A;
#   * sampling the oscillator every half period destroys both properties;
#   * the numerical rank verdict depends on the tolerance convention (Exercise 6);
#   * the Riccati recursion leaves an unstable mode alone that the cost does not see;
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

    @testset "complex and boundary eigenvalues" begin
        rotation = [0.0 -1.0; 1.0 0.0]                      # eigenvalues +/- i
        @test Week12.is_schur(0.9 * rotation)
        @test !Week12.is_schur(1.1 * rotation)              # |eig| = 1.1, Re(eig) = 0
        @test !Week12.is_schur(rotation)                    # on the unit circle
        @test !Week12.is_hurwitz([0.0 1.0; -2.0 0.0])       # undamped: on the axis
        double_integrator = [1.0 1.0; 0.0 1.0]              # defective eigenvalue 1
        for k in (10, 100, 1000)
            growth = opnorm(double_integrator^k)
            @test isapprox(growth, (k + sqrt(k^2 + 4.0)) / 2.0; atol=1e-9)
            @test k < growth < 1.01 * k
            @test isapprox(opnorm(rotation^k), 1.0; atol=1e-12)
        end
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
        @test isapprox(P, diagm([-0.5, -0.25]); atol=1e-12) # negative definite
        @test !Week12.is_positive_definite(P)               # so A is not Hurwitz
        # Mixing a stable and an unstable mode is what makes P indefinite.
        P_mixed = Week12.lyapunov_solve(diagm([1.0, -3.0]), Q)
        @test isapprox(P_mixed, diagm([-0.5, 1.0 / 6.0]); atol=1e-12)
        @test !Week12.is_positive_definite(P_mixed)
        # Eigenvalues that sum to zero: no unique solution, so the solver must not return.
        # The last two matrices are defective: 0 three times and +/- i twice. Their computed
        # eigenvalues hide the pair, and the residual shows it.
        nilpotent = [1.0 1.0 3.0; 5.0 2.0 6.0; -2.0 -1.0 -3.0]
        double_pair = [0.0 1.0 1.0 0.0; -1.0 1.0 0.0 1.0;
                       0.0 1.0 0.0 1.0; 1.0 -1.0 -1.0 -1.0]
        @test iszero(nilpotent^3) && iszero((double_pair^2 + I)^2)
        for A_zero_sum in ([0.0 1.0; -2.0 0.0], diagm([1.0, -1.0]), nilpotent, double_pair)
            Q_n = Matrix{Float64}(I, size(A_zero_sum))
            @test_throws Union{ArgumentError, LAPACKException} Week12.lyapunov_solve(
                A_zero_sum, Q_n)
        end
        # Eigenvalues -1 and -1e13: the sum -2 is small next to 1e13, but it is not zero.
        P_stiff = Week12.lyapunov_solve(diagm([-1.0, -1e13]), Q)
        @test isapprox(P_stiff .* [1.0 1e13], 0.5 * Q; atol=1e-12)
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

    @testset "the hidden mode of Chapter 11 is uncontrollable" begin
        A = [-1.0 0.0; 0.0 2.0]                             # two-state form of 1/(s+1)
        @test Week12.is_observable(A, [1.0 1.0])
        @test !Week12.is_controllable(A, [1.0; 0.0;;])
    end

    @testset "sampling every half period destroys both properties" begin
        A, B, C = Week12.damped_oscillator()
        dt = pi / 1.4
        A_d = exp(A * dt)
        B_d = A \ ((A_d - I) * B)
        @test isapprox(A_d, -exp(-0.2 * dt) * I(2); atol=1e-12)
        @test isapprox(A_d[1, 1], -0.638; atol=5e-4)
        # The tolerance is explicit because rounding leaves a tiny singular value instead of
        # 0, and the default tolerance can miss it (numpy's does; see the Python suite).
        @test rank(Week12.controllability_matrix(A_d, B_d); atol=1e-9) == 1
        @test rank(Week12.observability_matrix(A_d, C); atol=1e-9) == 1
        # At the rounded step 2.244 both ranks are 2, but the singular values reveal the
        # problem.
        A_r = exp(A * 2.244)
        B_r = A \ ((A_r - I) * B)
        for M in (Week12.controllability_matrix(A_r, B_r),
                  Week12.observability_matrix(A_r, C))
            @test rank(M) == 2
            @test 1e-6 < minimum(svdvals(M)) / maximum(svdvals(M)) < 1e-5
        end
    end

    @testset "two position readings resolve the velocity" begin
        A, _, C = Week12.damped_oscillator()
        A_d = exp(A * 0.5)
        x, z = [1.0, 2.0], [1.0, -2.0]                      # same position reading
        @test isapprox((C * A_d * x)[1], 1.608; atol=5e-4)
        @test isapprox((C * A_d * z)[1], -0.057; atol=5e-4)
        readings = [(C * x)[1], (C * A_d * x)[1]]
        @test isapprox(Week12.observability_matrix(A_d, C) \ readings, x; atol=1e-12)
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
        # W_c(A, eps B) = eps^2 diag(0.625, 1.25): the verdict must not depend on eps.
        for eps in (1.0, 1e-3, 1e-5, 1e-6)
            W = Week12.controllability_gramian(A, eps * B)
            @test isapprox(W / eps^2, diagm([0.625, 1.25]); atol=1e-9)
            @test Week12.is_controllable(A, eps * B)
            @test Week12.is_positive_definite(W)
        end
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
        absolute = Int[]
        for eps in (1.0, 1e-3, 1e-6, 1e-9, 1e-12)
            ctrb_eps = Week12.controllability_matrix(A, [0.0; eps;;])
            @test rank(ctrb_eps) == 2          # relative default: scale-invariant
            push!(absolute, rank(ctrb_eps; atol=1e-9))
        end
        @test absolute == [2, 2, 2, 1, 0]      # absolute threshold: 2, then 1, then 0
        # Even the relative default misjudges diag(-1, ..., -n) with a column of ones, a
        # controllable pair for every n, from n = 12 on.
        for (n, reported) in ((11, 11), (12, 11))
            A_n = -diagm(collect(1.0:n))
            @test rank(Week12.controllability_matrix(A_n, ones(n, 1))) == reported
        end
    end

    @testset "the cost must see the unstable mode" begin
        # Riccati recursion from P = 0: the limit is the optimal cost x'Px.
        function value_iteration(A, B, Q, R; sweeps=100)
            P, K = zero(A), zeros(size(B, 2), size(A, 1))
            for _ in 1:sweeps
                K = (R + B' * P * B) \ (B' * P * A)
                P = Q + A' * P * (A - B * K)
            end
            return P, K
        end
        # x+ = 2x + u, observed exactly, cost u^2 only: the optimal policy does nothing.
        P, K = value_iteration([2.0;;], [1.0;;], [0.0;;], [1.0;;])
        @test P == [0.0;;] && K == [0.0;;]
        # The Riccati equation p = 4p - 4p^2 / (1 + p) has the solutions 0 and 3.
        for p in (0.0, 3.0)
            @test isapprox(4.0 * p - 4.0 * p^2 / (1.0 + p), p; atol=1e-12)
        end
        # Observing the mode is not enough either: (A, C) is observable, (A, Q) is not.
        A, B = [1.1 0.0; 0.0 0.5], [1.0; 1.0;;]
        Q = [0.0 0.0; 0.0 1.0]
        @test Week12.is_controllable(A, B) && Week12.is_observable(A, [1.0 1.0])
        @test !Week12.is_observable(A, Q)
        P, K = value_iteration(A, B, Q, [1.0;;])
        @test isapprox(P, diagm([0.0, 1.13278]); atol=1e-5)
        @test isapprox(sort(real(eigvals(A - B * K))), [0.23444, 1.1]; atol=1e-5)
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
