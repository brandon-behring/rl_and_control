# figure_data.jl — export the ch15 closed-loop MPC trajectory + terminal region.
#
# Emits a tiny line-oriented text format on stdout (no JSON dependency added to the
# Julia env). Consumed by experiments/python/week15/make_fig.py, which renders the
# committed figure. Data is Julia-authored so the figure cannot drift from the
# companion's tested dynamics.
#
# Usage:
#     julia --project=experiments/julia experiments/julia/week15/figure_data.jl

using LinearAlgebra

module Week13base
include("../week13/lqr.jl")
end

module Week15
include("mpc.jl")
end

const A_D = [1.0 1.0; 0.0 1.0]
const B_D = reshape([0.5, 1.0], 2, 1)
const Q_D = Matrix{Float64}(I, 2, 2)
const R_D = reshape([1.0], 1, 1)

P, K = Week13base.dare_gain(A_D, B_D, Q_D, R_D)
u_max = 1.0
c = Week15.terminal_region(P, K, u_max)

x0 = [5.0, 2.0]                                # the first four inputs are at the bound
N, steps = 20, 40
sim = Week15.receding_horizon(A_D, B_D, Q_D, R_D, P, x0, steps, N; u_max=u_max)

println("P ", P[1, 1], " ", P[1, 2], " ", P[2, 1], " ", P[2, 2])
println("c ", c)
println("V ", join(sim.V, " "))                # V[t] is the MPC value at the state X[:, t]
println("U ", join(sim.U, " "))
for t in 1:size(sim.X, 2)
    x = sim.X[:, t]
    println("X ", t - 1, " ", x[1], " ", x[2], " ", dot(x, P * x))
end
