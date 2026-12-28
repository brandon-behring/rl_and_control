# MPC+RL Hybrids — Safe RL via MPC Backstop and Safety Filters

Mirror of dossier file `04_safe_rl_via_mpc.md`. File 04 uses the `D`
anchor prefix per the per-file letter-prefix convention.

## D1. Robust MPC as a safe-learning backbone

- **Safe Reinforcement Learning Using Robust MPC** — Zanon & Gros (IEEE Transactions on Automatic Control 66(8), 3638-3652, 2021).
  - **Source:** https://arxiv.org/abs/1906.04005
  - **Code:** —
  - **Mechanism:** Combines robust MPC with Q-learning: the MPC scheme is parameterized and tuned via RL while its robust constraints guarantee state and input safety under bounded uncertainty.
  - **Result:** Theorem 2: if the RL scheme converges and all new disturbance data stay in the estimated uncertainty set, robust linear MPC keeps the closed loop inside the constraints with probability at least η(D). Here η(D) is the probability, given the data D, that the estimated set covers every transition of the real system; it cannot be 1 without further assumptions on that system. Convergence of the RL scheme is assumed, not proved, and "optimal" in the theorem refers to compressing the data into the uncertainty set, not to the policy.
  - **Status:** Unverified; (no widely-known repo).

## D2. Predictive safety filters as policy projection

- **A predictive safety filter for learning-based control of constrained nonlinear dynamical systems** — Wabersich & Zeilinger (Automatica 129, 109597, 2021; first version arXiv:1812.05506v1, 2018). Their CDC 2018 paper, "Linear Model Predictive Safety Certification for Learning-Based Control" (7130-7135), is a different paper.
  - **Source:** https://arxiv.org/abs/1812.05506
  - **Code:** —
  - **Mechanism:** Solves an MPC problem at each step that finds the closest safe action to the RL policy's proposed action, subject to a terminal safe set. If the problem is infeasible it is solved again with a shortened horizon, and in the end the terminal safety controller takes over.
  - **Result:** Defines the predictive safety filter as a policy-agnostic projection layer that lets any black-box RL algorithm run on a safety-critical system "out of the box," provided a probabilistic model and a verified safe set.
  - **Status:** Unverified; (no widely-known repo).
