# Tabular DP — Foundations & Canonical Theory

The origin and canonical theoretical treatment of tabular dynamic
programming for sequential decision-making under uncertainty. Covers
Bellman's 1957 founding, Howard's introduction of policy iteration, the
modern MDP formalism (Puterman), the graduate-text treatment (Bertsekas),
and pedagogical canon (Sutton & Barto, Silver).

## A1. Bellman & the principle of optimality

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Dynamic Programming | Bellman (1957) | Princeton University Press | (no arXiv) | — | The founding monograph defining dynamic programming as a method for sequential decision optimization. | States the Bellman equation and the principle of optimality; coins the term "dynamic programming". |

## A2. Markov-decision-process formalism & policy iteration

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Dynamic Programming and Markov Processes | Howard (1960) | MIT Press | (no arXiv) | — | Combines Bellman's DP with the Markov-process formalism to define controlled stochastic decision processes. | Introduces policy iteration: alternate exact policy evaluation with greedy policy improvement until convergence. |
| Markov Decision Processes: Discrete Stochastic Dynamic Programming | Puterman (1994) | Wiley-Interscience | (no arXiv) | — | The standard rigorous reference on finite-state, discrete-time MDPs and their solution methods. | Unifies value iteration, policy iteration, and modified policy iteration with full convergence proofs; canonical notation used by later texts. |

## A3. Graduate text & modern theoretical treatment

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Dynamic Programming and Optimal Control, Vol. I (4th Edition) | Bertsekas (2017) | Athena Scientific | (no arXiv) | — | Graduate text on modelling and finite-horizon DP, with an introduction to infinite-horizon problems. | The DP algorithm, linear-quadratic problems, imperfect state information, rollout and model predictive control. The analysis with contraction mappings and the asynchronous algorithms are in Vol. II (4th edition, 2012), Chapters 1 and 2. |

## A4. Pedagogical canon — textbook & lecture series

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Reinforcement Learning: An Introduction (2nd Edition) | Sutton & Barto (2018) | MIT Press | (no arXiv) | — | The canonical RL textbook; Chapter 4 covers tabular DP including value iteration, policy iteration, and generalized policy iteration. | Frames DP as one corner of a unified RL design space (along with MC and TD); introduces the GPI diagram. |
| UCL Course on Reinforcement Learning | Silver (2015) | UCL lecture notes & video series | (no arXiv) | — | A 10-lecture introduction to RL widely used as a self-study reference, covering DP in Lectures 2-3. | Pairs Sutton & Barto's text with whiteboard-style derivations; the most-cited online RL course of the deep-RL era. |
