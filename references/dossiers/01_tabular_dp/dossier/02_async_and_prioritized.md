# Tabular DP — Asynchronous & Prioritized Variants

Variants that drop the uniform full-state sweep of standard VI/PI in
favor of state-by-state updates ordered by where the work matters most.
Both retain the tabular, exact-model regime but extend its practical
reach to larger state spaces and online settings.

## B1. Prioritized sweeping

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Prioritized Sweeping: Reinforcement Learning with Less Data and Less Time | Moore & Atkeson (1993) | Machine Learning 13(1), 103-130 | doi:10.1007/BF00993104 | — | Maintains a priority queue of states: when the value of a state changes, each predecessor gets a priority from the size of that change times the transition probability. | Compares the method with other learning schemes by the number of observations and by real time; it solves large real-time problems with which the other methods have difficulty. |

## B2. Real-time dynamic programming

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Learning to Act Using Real-Time Dynamic Programming | Barto, Bradtke & Singh (1995) | Artificial Intelligence 72(1-2), 81-138 | doi:10.1016/0004-3702%2894%2900011-O | — | Generalizes Korf's Learning-Real-Time-A* to stochastic MDPs: updates state values online during action selection, focused on states reachable along greedy trajectories. | Proves for stochastic shortest-path problems with positive costs that trial-based RTDP converges on the relevant states if the starting costs do not overestimate the optimal ones, and treats Q-learning as the variant for an unknown model. |
