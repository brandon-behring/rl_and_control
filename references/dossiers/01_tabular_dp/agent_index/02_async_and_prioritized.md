# Tabular DP — Asynchronous & Prioritized Variants

Mirror of dossier file `02_async_and_prioritized.md`. Synthesis entries
preserve the dossier's anchor scheme (B1./B2.) — file 02 uses the B
prefix per the per-file letter-prefix convention.

## B1. Prioritized sweeping

- **Prioritized Sweeping: Reinforcement Learning with Less Data and Less Time** — Moore & Atkeson (*Machine Learning* 13(1), 103-130, 1993).
  - **Source:** https://doi.org/10.1007/BF00993104
  - **Code:** —
  - **Mechanism:** Maintains a priority queue of states whose value estimates have the largest residual under the Bellman operator. Updates only those states (and their predecessors) rather than sweeping the full state space uniformly.
  - **Result:** Establishes that ordering DP updates by Bellman-residual magnitude can yield order-of-magnitude reductions in updates needed to converge on large MDPs. Influential template for later work on focused or efficient DP-style updates.
  - **Status:** Unverified; (no widely-known repo).

## B2. Real-time dynamic programming

- **Learning to Act Using Real-Time Dynamic Programming** — Barto, Bradtke & Singh (*Artificial Intelligence* 72(1-2), 81-138, 1995).
  - **Source:** https://doi.org/10.1016/0004-3702%2894%2900011-O
  - **Code:** —
  - **Mechanism:** Generalizes Korf's Learning-Real-Time-A* to stochastic MDPs. Updates state values online during action selection, concentrating updates on states reachable along greedy trajectories. Treats Q-learning as a Monte-Carlo cousin of asynchronous DP.
  - **Result:** Proves that asynchronous updates concentrated on relevant states still converge to optimal under standard conditions. The framing that lets later DP-with-models work treat partial sweeps as principled rather than heuristic.
  - **Status:** Unverified; (no widely-known repo).
