# Tabular DP — Complexity & Sample-Complexity Bounds

Mirror of dossier file `03_complexity_and_sample_bounds.md`. Synthesis
entries preserve the dossier's anchor scheme (C1./C2.) — file 03 uses
the C prefix per the per-file letter-prefix convention.

## C1. Computational complexity of value iteration and policy iteration

- **Solving h-horizon, stationary Markov decision problems in time proportional to log(h)** — Tseng (*Operations Research Letters* 9(5), 287-297, 1990).
  - **Source:** https://doi.org/10.1016/0167-6377%2890%2990022-W
  - **Code:** —
  - **Mechanism:** Analyzes value iteration as a contraction for a stationary discounted MDP with H stages.
  - **Result:** For a discounted problem with H stages, gives an ε-approximation algorithm whose time is proportional to log(1/ε), log(H) and 1/(1-γ): logarithmic in the number of stages, linear in the effective horizon 1/(1-γ).
  - **Status:** Verified; (no widely-known repo).

- **Improved and Generalized Upper Bounds on the Complexity of Policy Iteration** — Scherrer (*NeurIPS 2013*).
  - **Source:** https://arxiv.org/abs/1306.0386
  - **Code:** —
  - **Mechanism:** Improves the worst-case iteration count of Howard's policy iteration (and the related Simplex-PI variant) for discounted MDPs.
  - **Result:** Establishes an improved O(m/(1-γ) · log(1/(1-γ))) bound on Howard's PI iterations (m: total number of actions) and parallel results for Simplex-PI. Bounds that do not depend on γ hold under structural assumptions.
  - **Status:** Unverified; (no widely-known repo).

- **On the Complexity of Value Iteration** — Balaji, Kiefer, Novotný, Pérez & Shirmohammadi (arXiv preprint, later ICALP 2019).
  - **Source:** https://arxiv.org/abs/1807.04920
  - **Code:** —
  - **Mechanism:** Studies the decision problem behind value iteration: given an MDP and a horizon n written in binary, compute an optimal policy.
  - **Result:** Computing an optimal policy for a horizon n written in binary is EXP-complete, which settles a question open since Papadimitriou and Tsitsiklis (1987).
  - **Status:** Unverified; (no widely-known repo).

## C2. Sample complexity in the generative-model setting

- **Minimax PAC bounds on the sample complexity of reinforcement learning with a generative model** — Azar, Munos & Kappen (*Machine Learning* 91(3), 325-349, 2013).
  - **Source:** https://doi.org/10.1007/s10994-013-5368-1 (ICML 2012 version, under another title: https://arxiv.org/abs/1206.6461)
  - **Code:** —
  - **Mechanism:** Analyzes how many transition samples from a generative model are needed for model-based value iteration to return an ε-optimal action-value function. Provides both upper and matching lower bounds.
  - **Result:** First matching upper and lower bounds on sample complexity in the discounted MDP generative-model setting, scaling as Õ(N(1-γ)⁻³ε⁻²) for N state-action pairs. Establishes the canonical sample-complexity baseline.
  - **Status:** Verified; (no widely-known repo).

- **Near-Optimal Time and Sample Complexities for Solving Discounted Markov Decision Process with a Generative Model** — Sidford, Wang, Wu, Yang & Ye (*NeurIPS 2018*).
  - **Source:** https://arxiv.org/abs/1806.01492
  - **Code:** —
  - **Mechanism:** Combines value iteration with variance-reduction techniques on samples from a generative model. Provides an algorithm whose time and sample complexity both meet the Azar et al. lower bounds up to log factors.
  - **Result:** Closes the (1-γ)⁻¹ gap in the previous best bound: for fixed ε, time and sample complexity both bounded by Õ(|S||A|(1-γ)⁻³ε⁻²). The standard reference for "tight" sample complexity of discounted MDPs.
  - **Status:** Verified; (no widely-known repo).
