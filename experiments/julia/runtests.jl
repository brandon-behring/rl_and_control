# runtests.jl — aggregator for every week's Julia companion suite.
#
# Each weekNN/runtests.jl is self-contained (module-isolation wrapper), so this
# simply includes them all in one process under the shared project env.
#
# Usage:
#     julia --project=experiments/julia experiments/julia/runtests.jl   # via make test-julia

using Test

const HERE = @__DIR__

week_dirs = filter(d -> startswith(d, "week") && isdir(joinpath(HERE, d)), readdir(HERE))

if isempty(week_dirs)
    error("no week*/ directories with Julia companions found under $(HERE)")
end

@testset "experiments/julia" begin
    for wk in sort(week_dirs)
        suite = joinpath(HERE, wk, "runtests.jl")
        isfile(suite) || error("$(wk)/ exists but has no runtests.jl — every Julia " *
                               "companion week ships a real test suite (STYLE.md §8)")
        include(suite)
    end
end
