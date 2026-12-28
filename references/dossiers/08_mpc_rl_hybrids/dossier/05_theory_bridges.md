# MPC+RL Hybrids — Theoretical Bridges Between MPC and RL

Theoretical and pedagogical work that explicitly relates MPC and RL as
two specializations of dynamic programming. Bertsekas's monographs and
the recent unified-framework paper interpret one-step lookahead as a
Newton step on the Bellman equation; the Reiter et al. 2025 survey
provides the latest systematic categorization; Negenborn et al. 2005
predates the deep-RL era as an early bridge paper.

## E1. Bertsekas Newton-method interpretation

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Lessons from AlphaZero for Optimal, Model Predictive, and Adaptive Control | Bertsekas (2022) | Athena Scientific (book; arXiv:2108.10315v1 is an earlier short version, withdrawn in 2023 in favor of the book) | arXiv:2108.10315 | — | Frames AlphaZero, TD-Gammon, and MPC as instances of a single off-line training + on-line play architecture, with on-line play interpreted as a Newton step toward the Bellman fixed point. | Articulates the "Newton step" interpretation of one-step lookahead and proves superlinear convergence for the one-dimensional linear-quadratic problem (Section 4.4) and a local quadratic rate for finitely many states and controls (Appendix A); matrix versions of the linear-quadratic result are Hewer (IEEE TAC 16(4), 382-384, 1971, doi:10.1109/TAC.1971.1099755) and Li, Karapetyan, Lygeros, Johansson & Mårtensson (IFAC-PapersOnLine 56(2), 8464-8469, 2023, doi:10.1016/j.ifacol.2023.10.1133); foundational reference for the DP unification thesis between MPC and RL. |
| Model Predictive Control and Reinforcement Learning: A Unified Framework Based on Dynamic Programming | Bertsekas (2024) | IFAC-PapersOnLine 58(18), 363-383 (NMPC 2024) | arXiv:2406.00592 | — | Conference-length version of the AlphaZero monograph framing: one-step lookahead = Newton step, ℓ-step lookahead = Newton step preceded by (ℓ-1) successive over-relaxation iterations. | Compact statement of the unified framework: positions MPC, RL rollout, certainty equivalence, and adaptive control as variations on the same off-line/on-line Newton synergy. |
| Reinforcement Learning and Optimal Control | Bertsekas (2019) | Athena Scientific | (no arXiv) | — | Graduate-text treatment of approximate dynamic programming, neuro-dynamic programming, and reinforcement learning as connected approaches to large-scale Bellman-equation solution. | Establishes the vocabulary that the 2022/2024 monographs build on: approximate value iteration, rollout, certainty-equivalent control, and the cost-to-go view of RL. |

## E2. Modern surveys and pre-deep-RL bridge work

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Synthesis of Model Predictive Control and Reinforcement Learning: Survey and Classification | Reiter, Hoffmann, Reinhardt, Messerer, Baumgärtner, Sawant, Boedecker, Diehl & Gros (2025) | Annual Reviews in Control 61, 101045 (2026); arXiv 2025 | arXiv:2502.02133 | — | Systematic survey of MPC-RL combinations, classified by the part of an actor-critic method in which MPC is used: (1) MPC as an expert actor, (2) MPC within the deployed policy (as part of the actor, as a filter after it, or as a generator of references), (3) MPC as part of the critic. | Provides the most current MPC+RL taxonomy and an extensive literature overview; canonical reference-of-references for the methodology family. |
| Learning-Based Model Predictive Control for Markov Decision Processes | Negenborn, De Schutter, Wiering & Hellendoorn (2005) | IFAC Proceedings (16th IFAC World Congress, Prague) 38(1), 354-359 | (no arXiv) | — | Proposes using a learned value function as the terminal cost of a one-step MPC for MDPs, so prediction horizon can be reduced as the value function improves through online experience. | Pre-deep-RL bridge paper that anticipates the TD-MPC architecture by ~17 years: terminal value learned by RL, planning horizon shrinks toward 1 as the value improves. |
