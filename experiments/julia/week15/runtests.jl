# runtests.jl — Week-15 Julia companion test suite (linear MPC).
#
# Graded tests of the constrained finite-horizon LQ-MPC companion, pinning the SAME
# discrete double-integrator literals as the week13 LQR suite so the MPC results are
# parity-locked to the already-tested LQR/DARE base (STYLE.md §8 testing bar). The
# terminal cost is week13's `dare_gain` P (imported, not re-derived):
#   * MPC ≡ LQR identity (Proposition 15.w): with terminal cost = DARE P and no active
#     inequalities, the first move equals -K x0 for every horizon N and state x0 — on
#     two rails, the analytic condensed-QP solve (atol 1e-9) and OSQP (atol 1e-6;
#     OSQP is first-order ADMM, so 1e-9 is not claimed — ch15 D5);
#   * constraints bind: with |u| ≤ u_max active the trajectory respects the bound and
#     the optimal MPC cost is ≤ the saturated-LQR rollout cost (constrained optimality
#     beats clipping);
#   * closed-loop stability (Theorem 15.y, executed): under the terminal ingredients
#     the receding-horizon state → 0, the MPC value V_N is non-increasing, the Lyapunov
#     function x'P x strictly decreases, and the sublevel set Ω = {x : x'P x ≤ c} is
#     invariant (once entered, never left);
#   * recursive feasibility (Theorem 15.z): a tight terminal box is infeasible for a
#     short horizon (solve_mpc raises) and feasible once the horizon is long enough.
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

    @testset "week15 mpc" begin
        @testset "MPC ≡ LQR identity, two rails (Proposition 15.w)" begin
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

        @testset "closed-loop stability + Ω invariance (Theorem 15.y)" begin
            x0, N, steps = [3.0, -2.0], 20, 60
            sim = Week15.receding_horizon(A_D, B_D, Q_D, R_D, P, x0, steps, N)
            @test norm(sim.X[:, end]) < 1e-3                       # state → 0
            @test all(diff(sim.V) .<= 1e-6)                        # V_N non-increasing
            lyap = [dot(sim.X[:, t], P * sim.X[:, t]) for t in 1:(steps + 1)]
            @test all(diff(lyap) .<= 1e-9)                         # x'P x decreases
            c = Week15.terminal_region(P, K, 10.0)                 # generous Ω
            entered = findfirst(<=(c), lyap)
            @test entered !== nothing
            @test all(lyap[entered:end] .<= c + 1e-9)              # Ω invariant
        end

        @testset "ch15 figure run, as figure_data.jl: x0 = (-4, 2), |u| ≤ 1" begin
            # Pins every claim in the ch15 trajectory caption for the plotted run itself.
            u_max = 1.0
            c = Week15.terminal_region(P, K, u_max)
            sim = Week15.receding_horizon(A_D, B_D, Q_D, R_D, P, [-4.0, 2.0], 40, 20;
                                          u_max=u_max)
            @test all(abs.(sim.U) .<= u_max + 1e-6)                # input bound honored
            @test norm(sim.X[:, end]) < 1e-3                       # converges to the origin
            @test all(diff(sim.V) .<= 1e-6)                        # V_N non-increasing
            lyap = [dot(sim.X[:, t], P * sim.X[:, t]) for t in 1:41]
            @test all(diff(lyap) .<= 1e-9)                         # x'P x decreases
            entered = findfirst(<=(c), lyap)
            @test entered !== nothing                              # enters Ω
            @test all(lyap[entered:end] .<= c + 1e-9)              # and never leaves
        end

        @testset "recursive feasibility: short N infeasible, long N feasible (Thm 15.z)" begin
            x0, u_max, xN = [10.0, 0.0], 1.0, 0.5
            @test_throws ErrorException Week15.solve_mpc(Week15.build_mpc_qp(A_D, B_D, Q_D,
                                                                             R_D, P, x0, 5;
                                                                             u_max=u_max,
                                                                             xN_max=xN))
            res = Week15.solve_mpc(Week15.build_mpc_qp(A_D, B_D, Q_D, R_D, P, x0, 40;
                                                       u_max=u_max, xN_max=xN))
            @test all(abs.(res.x_traj[:, end]) .<= xN + 1e-5)     # terminal box met
            @test all(abs.(res.u_traj) .<= u_max + 1e-6)         # input box met
        end
    end
end
