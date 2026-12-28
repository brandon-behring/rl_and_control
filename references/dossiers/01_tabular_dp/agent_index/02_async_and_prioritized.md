# Tabular DP — Asynchronous & Prioritized Variants

Mirror of dossier file `02_async_and_prioritized.md`. Synthesis entries
preserve the dossier's anchor scheme (B1./B2.) — file 02 uses the B
prefix per the per-file letter-prefix convention.

## B1. Prioritized sweeping

- **Prioritized Sweeping: Reinforcement Learning with Less Data and Less Time** — Moore & Atkeson (*Machine Learning* 13(1), 103-130, 1993).
  - **Source:** https://doi.org/10.1007/BF00993104
  - **Code:** —
  - **Mechanism:** Maintains a priority queue of states. When the value of a state changes, each predecessor gets a priority from the size of that change times the transition probability, and the states with the highest priority are updated first, instead of sweeping the whole state space.
  - **Result:** Compares the method with other learning schemes by the number of observations and by real time; it solves large real-time problems with which the other methods have difficulty (abstract). Influential template for later work on focused or efficient DP-style updates.
  - **Status:** Verified; (no widely-known repo).

## B2. Real-time dynamic programming

- **Learning to Act Using Real-Time Dynamic Programming** — Barto, Bradtke & Singh (*Artificial Intelligence* 72(1-2), 81-138, 1995).
  - **Source:** https://doi.org/10.1016/0004-3702%2894%2900011-O
  - **Code:** —
  - **Mechanism:** Generalizes Korf's Learning-Real-Time-A* to stochastic MDPs. Updates state values online during action selection, concentrating updates on states reachable along greedy trajectories. Treats Q-learning as the variant for an unknown model.
  - **Result:** Proves for stochastic shortest-path problems with positive costs that trial-based RTDP converges with probability one on the relevant states, if some policy reaches the goal from every state and the starting costs do not overestimate the optimal ones; the other states need not be updated infinitely often. The framing that lets later DP-with-models work treat partial sweeps as principled rather than heuristic.
  - **Status:** Verified; (no widely-known repo).
