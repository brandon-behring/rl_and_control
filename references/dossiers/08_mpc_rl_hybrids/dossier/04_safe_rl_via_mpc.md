# MPC+RL Hybrids — Safe RL via MPC Backstop and Safety Filters

Two ways to use MPC for safety. In Zanon & Gros a robust MPC is itself the
policy, and RL (Q-learning) tunes its parameters. In the predictive safety
filter of Wabersich & Zeilinger any RL agent proposes an action, and an MPC
replaces it by the closest action from which a safe backup trajectory exists.
The constraint guarantees hold under the conditions stated in each entry.

## D1. Robust MPC as a safe-learning backbone

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Safe Reinforcement Learning Using Robust MPC | Zanon & Gros (2021) | IEEE Transactions on Automatic Control 66(8), 3638-3652 | arXiv:1906.04005 | — | Combines robust MPC with Q-learning: the MPC scheme is parameterized and tuned via RL while its robust constraints guarantee state and input safety under bounded uncertainty. | Theorem 2: if the RL scheme converges and all new disturbance data stay in the estimated uncertainty set, robust linear MPC keeps the closed loop inside the constraints with probability at least η(D). Here η(D) is the probability, given the data D, that the estimated set covers every transition of the real system; it cannot be 1 without further assumptions on that system. Convergence of the RL scheme is assumed, not proved, and "optimal" in the theorem refers to compressing the data into the uncertainty set, not to the policy. |

## D2. Predictive safety filters as policy projection

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| A predictive safety filter for learning-based control of constrained nonlinear dynamical systems | Wabersich & Zeilinger (2021) | Automatica 129, 109597 (first version arXiv 2018) | arXiv:1812.05506 | — | Solves an MPC problem at each step that finds the closest safe action to the RL policy's proposed action, subject to a terminal safe set. If the problem is infeasible it is solved again with a shortened horizon, and in the end the terminal safety controller takes over. | Defines the predictive safety filter as a policy-agnostic projection layer that lets any black-box RL algorithm run on a safety-critical system "out of the box," provided a probabilistic model and a verified safe set. |
