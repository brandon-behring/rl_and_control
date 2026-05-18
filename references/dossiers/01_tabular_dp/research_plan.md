# Research Plan: Tabular Dynamic Programming for Reinforcement Learning

Build a curated, primary-source-grounded dossier covering tabular DP — the
exact-MDP, finite-state-and-action foundations on which all of RL builds.
Scope: ~20-30 papers/textbook chapters across 6 sub-areas, intended to
feed the Tabular DP worksheet in `evidence_matrix.md` and ground Weeks 1-2
of the curriculum.

## Sub-areas

- A1. Bellman foundations & the optimality principle
  - Source types: textbook, journal (early 20th-c.), foundational essay
  - Notes: Bellman's 1957 origin, the Bellman equation, the principle of
    optimality, original treatment of discrete MDPs. Predates the term
    "MDP".

- A2. Policy iteration and generalized policy iteration
  - Source types: textbook, conference proceedings, journal
  - Notes: Howard 1960, the GPI framework (Sutton & Barto's framing),
    policy evaluation as fixed-point iteration, modified policy iteration
    (Puterman & Shin 1978).

- A3. Value iteration and convergence theory
  - Source types: textbook, journal (early SIAM / OR Letters), arXiv
  - Notes: VI as iterated Bellman optimality operator. Contraction-mapping
    convergence proofs (Banach fixed-point). Discounted vs total-reward.
    Includes async VI / Gauss-Seidel sweep.

- A4. Asynchronous & prioritized DP
  - Source types: textbook chapter, conference proceedings
  - Notes: Bertsekas async DP results, prioritized sweeping (Moore &
    Atkeson 1993), real-time DP (Barto, Bradtke, Singh 1995). Variants
    that don't visit states uniformly.

- A5. Computational complexity & sample complexity of tabular DP
  - Source types: theory papers, OR / FOCS proceedings
  - Notes: Polynomial bounds on VI/PI iterations; Tseng's analysis of PI
    iteration count; lower bounds. Sample-complexity in the
    generative-model setting (Azar et al., Sidford et al.).

- A6. Pedagogical treatments & implementations
  - Source types: textbook chapters, lecture notes, course repos
  - Notes: Sutton & Barto Ch 4 (canonical), Bertsekas DP&OC Vol I Ch 1-2,
    Puterman Ch 6, Silver UCL lectures, well-known reference
    implementations (gridworld, frozen lake).

## Out-of-scope

- **Function approximation in any form** — Linear FA, neural Q-learning,
  DQN family. Covered in `02_dqn_family/` and elsewhere. Tabular means
  finite states stored explicitly.
- **Model-free methods** — MC, TD, SARSA, Q-learning rely on samples
  rather than a known transition kernel. Different methodology family.
- **Continuous-state stochastic optimal control & LQR/LQG** — Closed-form
  DP solutions on linear-Gaussian dynamics. Covered in `06_lqr_lqg/`.
- **POMDPs / partial observability** — Belief-state DP is a distinct
  literature (Cassandra, Kaelbling, Littman); deserves its own plan.
- **Multi-agent & decentralized DP** — Dec-POMDPs and team-MDP work; out.
- **Approximate DP / Neuro-Dynamic Programming** — Bertsekas & Tsitsiklis
  1996 NDP and its descendants overlap with function approximation and
  Model-Based RL (`07_model_based_rl/`). Cited for context only, not
  primary scope here.
- **Average-cost & undiscounted formulations** — Theoretically distinct
  (no contraction); narrow specialization deferred.

## Claim family taxonomy

- `foundation` — Foundational origin papers and textbooks (Bellman 1957,
  Howard 1960, Puterman 1994). Establishes the formalism.
- `algorithm` — A specific algorithm: VI, PI, modified PI, async VI,
  prioritized sweeping, RTDP.
- `convergence` — Convergence proofs, contraction analysis, iteration
  bounds, complexity results.
- `pedagogy` — Textbook chapters, lecture notes, course materials,
  reference implementations. Not novel research; teaches the canon.
- `extension` — Variants that broaden tabular DP slightly (async,
  prioritized, real-time) but stay within finite-state exact-model
  regime.

## Known landmark papers

- `bellman1957dp` — Bellman "Dynamic Programming" (Princeton, 1957). The
  origin of the Bellman equation and the principle of optimality.
- `howard1960dp` — Howard "Dynamic Programming and Markov Processes"
  (MIT Press, 1960). Introduces policy iteration; defines the MDP-as-we-
  know-it.
- `puterman1994mdp` — Puterman "Markov Decision Processes: Discrete
  Stochastic Dynamic Programming" (Wiley, 1994). Canonical theoretical
  reference; modified PI proofs.
- `bertsekas2017dpvol1` — Bertsekas "Dynamic Programming and Optimal
  Control, Vol. I" (Athena Scientific, 4th ed. 2017). Standard graduate
  treatment; async DP results.
- `sutton2018rl` — Sutton & Barto "Reinforcement Learning: An
  Introduction" 2nd ed. (MIT Press, 2018). Chapter 4 = canonical RL-
  flavored DP exposition; the GPI diagram.
- `moore1993prioritized` — Moore & Atkeson "Prioritized sweeping:
  reinforcement learning with less data and less time" (Machine Learning
  1993). Defines prioritized sweeping.
- `barto1995rtdp` — Barto, Bradtke & Singh "Learning to act using real-
  time dynamic programming" (AIJ 1995). Online async DP with greedy
  action selection.
