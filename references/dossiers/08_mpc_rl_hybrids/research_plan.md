# Research Plan: MPC + RL Hybrids

Build a curated, primary-source-grounded dossier covering the methodological
intersection of model predictive control and reinforcement learning — methods
that combine online optimization (MPC) with learned components (value
functions, dynamics, policies, costs). Target: ~12-18 entries across 5 sub-
areas, intended to feed worksheet 8 of `evidence_matrix.md` and ground the
MPC+RL synthesis material in `notes/rl_mpc_synthesis.md`.

## Sub-areas

- A1. RL-tuned parametric MPC (Gros–Zanon line)
  - Source types: journal (IEEE TAC), arXiv preprint, conference (L4DC, CDC)
  - Notes: Treat MPC as a parametric policy whose cost / model / constraint
    parameters are tuned by RL (Q-learning, policy gradient). The key
    theoretical result is an existence theorem: for any model there are stage
    and terminal costs, built from Q* and V*, for which the scheme returns the
    optimal policy; learning is not guaranteed to find them. Anchored on Gros & Zanon
    2020 IEEE TAC, extended for safety in Zanon & Gros 2021 and the MPC-
    MDP equivalence in Kordabad/Zanon/Gros 2024.

- A2. TD-MPC family (planning + learned value combined)
  - Source types: conference (ICML, ICLR), arXiv preprint, GitHub
  - Notes: Joint training of a task-oriented latent dynamics model, reward,
    value, and policy, with MPPI / CEM trajectory optimization at inference
    using the learned value as terminal reward. TD-MPC (Hansen et al.,
    ICML 2022) and TD-MPC2 (ICLR 2024) anchor; LOOP (Sikchi et al.,
    CoRL 2021) is a closely related predecessor.

- A3. Differentiable MPC and end-to-end policy learning
  - Source types: conference (NeurIPS, ICML), arXiv preprint, GitHub
  - Notes: Treat the MPC optimization itself as a differentiable layer in a
    larger network and backpropagate through it to learn costs/dynamics
    from demonstrations or task rewards. Amos et al. 2018 NeurIPS anchors;
    OptNet (Amos & Kolter 2017), cvxpylayers (Agrawal et al. 2019), and
    BP-MPC (Zuliani et al. 2023) extend the technical pipeline.

- A4. Safe RL via MPC backstop and safety filters
  - Source types: journal (IEEE TAC, Automatica), arXiv preprint
  - Notes: Use a (robust) MPC to project an RL policy's actions onto a
    safety set; the constraint guarantees hold only while the uncertainty set
    contains every real transition. Zanon & Gros 2021 (robust MPC as
    safe Q-learning) and Wabersich & Zeilinger predictive safety filters
    (2018-2022) anchor this area.

- A5. Theoretical bridges (Bertsekas Newton method, MPC↔MDP equivalence)
  - Source types: textbook, journal (IFAC, IEEE TAC), survey
  - Notes: Connecting tissue: one-step lookahead as a Newton step on the
    Bellman equation (Bertsekas 2022, 2024 IFAC), an existence
    result for undiscounted finite-horizon problems (Kordabad et al. 2024), the Reiter et
    al. 2025 synthesis survey, and Negenborn et al. 2005's older bridge
    work. Pedagogical material that frames how the two communities map
    onto each other.

## Out-of-scope

- **Pure model-free RL** — DQN, PPO, SAC, REINFORCE without any explicit
  planning or MPC component. Covered in `02_dqn_family/` and
  `03_policy_gradient_ac/`. Methods that simply *use a simulator* but
  don't run online optimization at decision time are NOT MPC+RL hybrids.

- **Pure online MPC with no learning** — Standard linear / nonlinear MPC,
  QP/NLP solvers (OSQP, qpOASES, HPIPM, acados, IPOPT), economic MPC
  theory. Covered in `04_linear_mpc/` and `05_nonlinear_mpc/`. The
  dividing line: this dossier requires a *learned* component (value,
  cost, model) integrated with online optimization.

- **Pure model-based RL without MPC-style online planning** — Dyna,
  MBPO, Dreamer. Covered in `07_model_based_rl/`. Methods that learn a
  model and use it for *simulated rollouts during training* but execute
  via a stateless policy at inference do NOT qualify as MPC+RL.
  TD-MPC is the marginal case admitted here because it explicitly runs
  MPPI at every control step.

- **Decision-aware model learning theory** — MuZero, VAML, VaGraM, value-
  equivalence principle. Covered in `09_decision_aware/`. Cited here for
  context (TD-MPC is a decision-aware method) but the formal value-
  equivalence literature lives there.

- **Adaptive control** — MRAC, self-tuning regulators, dual control.
  Covered in `10_adaptive_control/`. Cross-references only.

- **General offline RL** — CQL, IQL, Decision Transformer. Offline RL
  with an MPC-style policy at inference (e.g., LOOP) is in scope; pure
  Q-function offline RL is not.

## Claim family taxonomy

- `rl_tuned_mpc` — Tune MPC parameters (cost weights, model parameters,
  constraint bounds) via RL signals. Gros–Zanon family.
- `td_mpc` — Joint value+model+policy training with MPC-style planning at
  inference. TD-MPC, LOOP, related.
- `diff_mpc` — Differentiable-optimization MPC; backprop through KKT
  conditions or the optimization solve.
- `safe_rl_mpc` — Use MPC as a safety filter / projection layer for an
  RL policy; constraint-guaranteed exploration and deployment.
- `theory_bridge` — Theoretical and pedagogical work explicitly relating
  MPC and RL (Bertsekas Newton method, MPC-MDP equivalence, surveys).

## Known landmark papers

- `gros2020data` — Gros & Zanon 2020 IEEE TAC. Proves that an
  MPC scheme with a wrong model still has the optimal policy of the real system if
  its stage and terminal costs are built from V* and Q*, on the states where its
  condition (9) holds; RL then searches for such
  costs, without a guarantee of finding them.
  Foundational `rl_tuned_mpc` result.
- `zanon2021safe` — Zanon & Gros 2021 IEEE TAC. Robust MPC as a safety
  filter for Q-learning; the canonical `safe_rl_mpc` paper.
- `hansen2022tdmpc` — Hansen, Wang & Su, ICML 2022. The TD-MPC algorithm
  that defined the `td_mpc` family.
- `hansen2024tdmpc2` — Hansen, Su & Wang, ICLR 2024. TD-MPC2 scales to
  104 continuous-control tasks with a single hyperparameter set.
- `amos2018differentiable` — Amos, Rodriguez, Sacks, Boots & Kolter,
  NeurIPS 2018. The foundational `diff_mpc` paper: backprop through MPC
  for imitation and end-to-end policy learning.
- `negenborn2005learning` — Negenborn, De Schutter, Wiering &
  Hellendoorn, 2005. An early `theory_bridge` paper framing learning-
  based MPC for MDPs before the deep-RL era.
- `bertsekas2022newton` — Bertsekas 2022 monograph "Lessons from
  AlphaZero...". Formalizes one-step lookahead as a Newton step on the
  Bellman equation; the load-bearing `theory_bridge` reference.
