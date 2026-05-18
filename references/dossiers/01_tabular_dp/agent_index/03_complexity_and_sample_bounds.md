# Tabular DP — Complexity & Sample-Complexity Bounds

Mirror of dossier file `03_complexity_and_sample_bounds.md`. Synthesis
entries preserve the dossier's anchor scheme (C1./C2.) — file 03 uses
the C prefix per the per-file letter-prefix convention.

## C1. Computational complexity of value iteration and policy iteration

- **Solving h-horizon, stationary Markov decision problems in time proportional to log(h)** — Tseng (*Operations Research Letters* 9(5), 287-297, 1990).
  - **Source:** https://doi.org/10.1016/0167-6377%2890%2990022-W
  - **Code:** —
  - **Mechanism:** Analyzes value iteration on discounted-reward MDPs as a contraction-mapping iteration. Bounds the number of iterations needed to reach an ε-optimal value function as a function of the discount factor γ and ε.
  - **Result:** Foundational weak-polynomial result: VI reaches an ε-optimal policy in time that grows only with log of the effective horizon, not horizon itself. Establishes that VI is computationally tractable for discounted MDPs.
  - **Status:** Unverified; (no widely-known repo).

- **Improved and Generalized Upper Bounds on the Complexity of Policy Iteration** — Scherrer (*NeurIPS 2013*).
  - **Source:** https://arxiv.org/abs/1306.0386
  - **Code:** —
  - **Mechanism:** Improves the worst-case iteration count of Howard's policy iteration (and the related Simplex-PI variant) for discounted MDPs. (Note: scope is PI / Simplex-PI per abstract — broader-operator-class extensions are body-level.)
  - **Result:** Establishes an improved O(m/(1-γ) · log(1/(1-γ))) bound on Howard's PI iterations and parallel results for Simplex-PI. Unifies prior PI complexity proofs.
  - **Status:** Unverified; (no widely-known repo).

- **On the Complexity of Value Iteration** — Balaji, Kiefer, Novotný, Pérez & Shirmohammadi (arXiv preprint, later ICALP 2019).
  - **Source:** https://arxiv.org/abs/1807.04920
  - **Code:** —
  - **Mechanism:** Investigates the decidability and complexity of approximate VI on different MDP classes, including non-discounted and concurrent variants. Treats VI as a reachability problem on the value lattice.
  - **Result:** Establishes lower and upper bounds on VI's reachability problem; shows hardness for some non-discounted variants. Sharpens the formal understanding of where VI is tractable.
  - **Status:** Unverified; (no widely-known repo).

## C2. Sample complexity in the generative-model setting

- **On the Sample Complexity of Reinforcement Learning with a Generative Model** — Azar, Munos & Kappen (*Machine Learning* 91(3), 325-349, 2013).
  - **Source:** https://arxiv.org/abs/1206.6461
  - **Code:** —
  - **Mechanism:** Analyzes how many transition samples from a generative model are needed for model-based value iteration to return an ε-optimal action-value function. Provides both upper and matching lower bounds.
  - **Result:** First matching upper and lower bounds on sample complexity in the discounted MDP generative-model setting, scaling as Õ(N(1-γ)⁻³ε⁻²) for N state-action pairs. Establishes the canonical sample-complexity baseline.
  - **Status:** Unverified; (no widely-known repo).

- **Near-Optimal Time and Sample Complexities for Solving Discounted Markov Decision Process with a Generative Model** — Sidford, Wang, Wu, Yang & Ye (*NeurIPS 2018*).
  - **Source:** https://arxiv.org/abs/1806.01492
  - **Code:** —
  - **Mechanism:** Combines value iteration with variance-reduction techniques on samples from a generative model. Provides an algorithm whose time and sample complexity both meet the Azar et al. lower bounds up to log factors.
  - **Result:** Closes the (1-γ)⁻¹ gap in the previous best bound: for fixed ε, time and sample complexity both bounded by Õ(|S||A|(1-γ)⁻³ε⁻²). The standard reference for "tight" sample complexity of discounted MDPs.
  - **Status:** Unverified; (no widely-known repo).
