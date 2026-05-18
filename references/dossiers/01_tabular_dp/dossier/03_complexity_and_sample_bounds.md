# Tabular DP — Complexity & Sample-Complexity Bounds

Theoretical results on how many iterations or samples tabular DP
algorithms need to reach an ε-optimal policy. Two strands: (1) worst-case
iteration counts for VI / PI on a fully known MDP; (2) sample complexity
in the generative-model setting where the transition kernel is accessed
through a sampling oracle rather than known in closed form.

## C1. Computational complexity of VI and PI

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Solving h-horizon, stationary Markov decision problems in time proportional to log(h) | Tseng (1990) | Operations Research Letters 9(5), 287-297 | doi:10.1016/0167-6377%2890%2990022-W | — | Establishes that for discounted-reward MDPs, value iteration reaches an ε-optimal policy in time that grows only with log of the effective horizon, not horizon itself. | Foundational weak-polynomial bound on VI iterations as a function of the discount factor and ε. |
| Improved and Generalized Upper Bounds on the Complexity of Policy Iteration | Scherrer (2013) | NeurIPS 2013 | arXiv:1306.0386 | — | Tightens the worst-case iteration count for PI on discounted MDPs and extends the result to broader operator classes including modified PI. | Improves the best-known PI upper bound and unifies prior complexity proofs under a contraction-mapping framework. |
| On the Complexity of Value Iteration | Balaji et al. (2018) | arXiv preprint (later ICALP 2019) | arXiv:1807.04920 | — | Investigates the decidability and complexity of approximate VI on different MDP classes, including non-discounted and concurrent variants. | Establishes lower and upper bounds on VI's reachability problem; shows hardness for some non-discounted variants. |

## C2. Sample complexity in the generative-model setting

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| On the Sample Complexity of Reinforcement Learning with a Generative Model | Azar, Munos & Kappen (2013) | Machine Learning 91(3), 325-349 | arXiv:1206.6461 | — | Analyzes how many samples from a generative model are needed for model-based VI to return an ε-optimal action-value function. | First matching upper and lower bounds on sample complexity in the discounted MDP generative-model setting, scaling as Õ(N(1-γ)⁻³ε⁻²). |
| Near-Optimal Time and Sample Complexities for Solving Discounted Markov Decision Process with a Generative Model | Sidford, Wang, Wu, Yang & Ye (2018) | NeurIPS 2018 | arXiv:1806.01492 | — | Provides an algorithm whose time and sample complexity match the known lower bounds up to log factors for discounted MDPs with a generative model. | Closes the (1-γ)⁻¹ gap in the previous best bound; uses variance-reduction techniques on top of value iteration. |
