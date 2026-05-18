# MPC+RL Hybrids — Safe RL via MPC Backstop and Safety Filters

Methods that use a (robust) MPC as a safety projection layer for an RL
policy: the RL agent proposes an action, the MPC verifies safety against
constraints and a recursively feasible terminal set, and either accepts
the action or minimally modifies it. Provides closed-loop constraint
satisfaction guarantees while allowing arbitrary RL algorithms to handle
performance and exploration.

## D1. Robust MPC as a safe-learning backbone

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Safe Reinforcement Learning Using Robust MPC | Zanon & Gros (2021) | IEEE Transactions on Automatic Control 66(8), 3638-3652 | arXiv:1906.04005 | — | Combines robust MPC with Q-learning: the MPC scheme is parameterized and tuned via RL while its robust constraints guarantee state and input safety under bounded uncertainty. | Provides the first integration with formal stability and safety guarantees: the closed-loop system stays within a robust positively invariant set throughout learning, while the policy converges to optimality under the RL-tuned parameters. |

## D2. Predictive safety filters as policy projection

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| A predictive safety filter for learning-based control of constrained nonlinear dynamical systems | Wabersich & Zeilinger (2021) | Automatica 129, 109597 (originally arXiv 2018, CDC 2018 conference version) | arXiv:1812.05506 | — | Solves an MPC problem at each step that finds the closest safe action to the RL policy's proposed action, subject to a recursively feasible terminal safe set; if no safe trajectory exists, the proposed action is filtered. | Defines the predictive safety filter as a policy-agnostic projection layer that lets any black-box RL algorithm run on a safety-critical system "out of the box," provided a probabilistic model and a verified safe set. |
