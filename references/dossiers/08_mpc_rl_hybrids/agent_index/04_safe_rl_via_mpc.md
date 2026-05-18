# MPC+RL Hybrids — Safe RL via MPC Backstop and Safety Filters

Mirror of dossier file `04_safe_rl_via_mpc.md`. File 04 uses the `D`
anchor prefix per the per-file letter-prefix convention.

## D1. Robust MPC as a safe-learning backbone

- **Safe Reinforcement Learning Using Robust MPC** — Zanon & Gros (IEEE Transactions on Automatic Control 66(8), 3638-3652, 2021).
  - **Source:** https://arxiv.org/abs/1906.04005
  - **Code:** —
  - **Mechanism:** Combines robust MPC with Q-learning: the MPC scheme is parameterized and tuned via RL while its robust constraints guarantee state and input safety under bounded uncertainty.
  - **Result:** Provides the first integration with formal stability and safety guarantees: the closed-loop system stays within a robust positively invariant set throughout learning, while the policy converges to optimality under the RL-tuned parameters.
  - **Status:** Unverified; (no widely-known repo).

## D2. Predictive safety filters as policy projection

- **A predictive safety filter for learning-based control of constrained nonlinear dynamical systems** — Wabersich & Zeilinger (Automatica 129, 109597, 2021; arXiv 2018, CDC 2018 conference version).
  - **Source:** https://arxiv.org/abs/1812.05506
  - **Code:** —
  - **Mechanism:** Solves an MPC problem at each step that finds the closest safe action to the RL policy's proposed action, subject to a recursively feasible terminal safe set; if no safe trajectory exists, the proposed action is filtered.
  - **Result:** Defines the predictive safety filter as a policy-agnostic projection layer that lets any black-box RL algorithm run on a safety-critical system "out of the box," provided a probabilistic model and a verified safe set.
  - **Status:** Unverified; (no widely-known repo).
