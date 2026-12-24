# Tabular DP — Complexity & Sample-Complexity Bounds

Theoretical results on how many iterations or samples tabular DP
algorithms need to reach an ε-optimal policy. Two strands: (1) worst-case
iteration counts for VI / PI on a fully known MDP; (2) sample complexity
in the generative-model setting where the transition kernel is accessed
through a sampling oracle rather than known in closed form.

## C1. Computational complexity of VI and PI

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Solving h-horizon, stationary Markov decision problems in time proportional to log(h) | Tseng (1990) | Operations Research Letters 9(5), 287-297 | doi:10.1016/0167-6377%2890%2990022-W | — | For a discounted problem with H stages, gives an ε-approximation algorithm whose time is proportional to log(1/ε), log(H) and 1/(1-γ). | Logarithmic in the number of stages, linear in the effective horizon 1/(1-γ). |
| Improved and Generalized Upper Bounds on the Complexity of Policy Iteration | Scherrer (2013) | NeurIPS 2013 | arXiv:1306.0386 | — | Tightens the worst-case iteration count of two variants of policy iteration on discounted MDPs, Howard's PI and Simplex-PI. | Howard's PI ends after at most O(m/(1-γ) · log(1/(1-γ))) iterations (m: total number of actions), a factor O(log n) better than Hansen et al.; bounds for Howard's PI and Simplex-PI that do not depend on γ hold under structural assumptions. |
| On the Complexity of Value Iteration | Balaji et al. (2018) | arXiv preprint (later ICALP 2019) | arXiv:1807.04920 | — | Studies the decision problem behind value iteration: given an MDP and a horizon n written in binary, compute an optimal policy. | Shows that this problem is EXP-complete, which settles a question open since Papadimitriou and Tsitsiklis (1987). |

## C2. Sample complexity in the generative-model setting

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Minimax PAC bounds on the sample complexity of reinforcement learning with a generative model | Azar, Munos & Kappen (2013) | Machine Learning 91(3), 325-349 | doi:10.1007/s10994-013-5368-1 (ICML 2012 version: arXiv:1206.6461) | — | Analyzes how many samples from a generative model are needed for model-based VI to return an ε-optimal action-value function. | First matching upper and lower bounds on sample complexity in the discounted MDP generative-model setting, scaling as Õ(N(1-γ)⁻³ε⁻²) for N state-action pairs. |
| Near-Optimal Time and Sample Complexities for Solving Discounted Markov Decision Process with a Generative Model | Sidford, Wang, Wu, Yang & Ye (2018) | NeurIPS 2018 | arXiv:1806.01492 | — | Provides an algorithm whose time and sample complexity match the known lower bounds up to log factors for discounted MDPs with a generative model. | Closes the (1-γ)⁻¹ gap in the previous best bound; uses variance-reduction techniques on top of value iteration. |
