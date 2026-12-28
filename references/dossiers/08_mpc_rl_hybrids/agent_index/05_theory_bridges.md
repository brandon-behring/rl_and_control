# MPC+RL Hybrids — Theoretical Bridges Between MPC and RL

Mirror of dossier file `05_theory_bridges.md`. File 05 uses the `E`
anchor prefix per the per-file letter-prefix convention.

## E1. Bertsekas Newton-method interpretation

- **Lessons from AlphaZero for Optimal, Model Predictive, and Adaptive Control** — Bertsekas (Athena Scientific 2022; arXiv:2108.10315v1 is an earlier short version).
  - **Source:** https://arxiv.org/abs/2108.10315 (arXiv version withdrawn in favor of the 2022 book)
  - **Code:** —
  - **Mechanism:** Frames AlphaZero, TD-Gammon, and MPC as instances of a single off-line training + on-line play architecture, with on-line play interpreted as a Newton step toward the Bellman fixed point.
  - **Result:** Articulates the "Newton step" interpretation of one-step lookahead and proves superlinear convergence for the one-dimensional linear-quadratic problem (Section 4.4) and a local quadratic rate for finitely many states and controls (Appendix A); matrix versions of the linear-quadratic result are Hewer (IEEE TAC 16(4), 382-384, 1971, doi:10.1109/TAC.1971.1099755) and Li, Karapetyan, Lygeros, Johansson & Mårtensson (IFAC-PapersOnLine 56(2), 8464-8469, 2023, doi:10.1016/j.ifacol.2023.10.1133); foundational reference for the DP unification thesis between MPC and RL.
  - **Status:** Unverified; (no widely-known repo).

- **Model Predictive Control and Reinforcement Learning: A Unified Framework Based on Dynamic Programming** — Bertsekas (IFAC-PapersOnLine 58(18), 363-383, NMPC 2024).
  - **Source:** https://arxiv.org/abs/2406.00592
  - **Code:** —
  - **Mechanism:** Conference-length version of the AlphaZero monograph framing: one-step lookahead = Newton step, ℓ-step lookahead = Newton step preceded by (ℓ-1) successive over-relaxation iterations.
  - **Result:** Compact statement of the unified framework: positions MPC, RL rollout, certainty equivalence, and adaptive control as variations on the same off-line/on-line Newton synergy.
  - **Status:** Unverified; (no widely-known repo).

- **Reinforcement Learning and Optimal Control** — Bertsekas (Athena Scientific, 2019).
  - **Source:** http://athenasc.com/rlbook_athena.html
  - **Code:** —
  - **Mechanism:** Graduate-text treatment of approximate dynamic programming, neuro-dynamic programming, and reinforcement learning as connected approaches to large-scale Bellman-equation solution.
  - **Result:** Establishes the vocabulary that the 2022/2024 monographs build on: approximate value iteration, rollout, certainty-equivalent control, and the cost-to-go view of RL.
  - **Status:** Unverified; (no widely-known repo); (uncertain venue) — Athena Scientific book; arXiv has no preprint.

## E2. Modern surveys and pre-deep-RL bridge work

- **Synthesis of Model Predictive Control and Reinforcement Learning: Survey and Classification** — Reiter, Hoffmann, Reinhardt, Messerer, Baumgärtner, Sawant, Boedecker, Diehl & Gros (Annual Reviews in Control 2026; arXiv 2025).
  - **Source:** https://arxiv.org/abs/2502.02133
  - **Code:** —
  - **Mechanism:** Systematic survey of MPC-RL combinations, classified by the part of an actor-critic method in which MPC is used: (1) MPC as an expert actor, (2) MPC within the deployed policy (as part of the actor, as a filter after it, or as a generator of references), (3) MPC as part of the critic.
  - **Result:** Provides the most current MPC+RL taxonomy and an extensive literature overview; canonical reference-of-references for the methodology family.
  - **Status:** Unverified; (no widely-known repo).

- **Learning-Based Model Predictive Control for Markov Decision Processes** — Negenborn, De Schutter, Wiering & Hellendoorn (IFAC Proceedings 38(1), 354-359, 2005).
  - **Source:** https://doi.org/10.3182/20050703-6-CZ-1902.00280
  - **Code:** —
  - **Mechanism:** Proposes using a learned value function as the terminal cost of a one-step MPC for MDPs, so prediction horizon can be reduced as the value function improves through online experience.
  - **Result:** Pre-deep-RL bridge paper that anticipates the TD-MPC architecture by ~17 years: terminal value learned by RL, planning horizon shrinks toward 1 as the value improves.
  - **Status:** Unverified; (no widely-known repo).
