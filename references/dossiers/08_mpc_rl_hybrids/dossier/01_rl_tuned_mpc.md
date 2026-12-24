# MPC+RL Hybrids — RL-Tuned Parametric MPC (Gros-Zanon line)

Methods that treat the MPC scheme (its cost function, model parameters,
and constraint bounds) as a parametric policy whose parameters are tuned
by reinforcement learning signals. The foundational result of this line
is an existence theorem: for any model, wrong or not, there are a stage
cost and a terminal cost for which the MPC scheme returns the true optimal
policy and value functions, on the states from which the model keeps the
expected V* finite under the optimal policy. That stage cost is Q* − γE_model[V*], so it is
built from the solution of the real problem. Learning enters afterwards, to
get close within a limited parametrization, and the authors state that it
carries no guarantee of finding the best parameters.

## A1. Foundational RL-tuned MPC

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Data-Driven Economic NMPC Using Reinforcement Learning | Gros & Zanon (2020) | IEEE Transactions on Automatic Control 65(2), 636-648 | arXiv:1904.04152 | — | Treats an economic NMPC scheme as a parametric policy whose cost, model and constraint parameters are tuned by Q-learning or policy gradient on real-system data. | Proves that for any model there are stage and terminal costs for which the scheme returns the true optimal policy, value and action-value functions, on the states from which the model keeps the expected V* finite under the optimal policy. This is an existence result: the costs are built from Q* and V*, and the paper gives no guarantee that learning finds them. |
| Equivalence of Optimality Criteria for Markov Decision Process and Model Predictive Control | Kordabad, Zanon & Gros (2024) | IEEE Transactions on Automatic Control 69(2), 1149-1156 | arXiv:2210.04302 | — | Establishes when the optimal policy and value function of a (possibly discounted) MDP can be captured by a finite-horizon undiscounted optimal-control problem with appropriately chosen stage and terminal costs. | Extends the 2020 existence result from a discounted to an undiscounted finite-horizon problem. Its infinite-horizon Theorem 2 (arXiv v2) needs the minimum to be taken only over policies for which E[V*(ŝ_N)] tends to the same limit under the model as for the optimal policy; without this restriction a policy that destabilizes the model can make the cost −∞. |

## A2. Closed-loop policy optimization through MPC

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| BP-MPC: Optimizing the Closed-Loop Performance of MPC using BackPropagation | Zuliani, Balta & Lygeros (2025) | IEEE Transactions on Automatic Control 70(9), 5690-5704 (arXiv preprint 2023) | arXiv:2312.15521 | RiccardoZuliani98/bpmpc | Treats MPC as a differentiable policy and backpropagates through closed-loop trajectories to tune cost/constraint parameters for maximum closed-loop performance under nonlinear dynamics. | Provides convergence guarantees and a feasibility-handling extension; unifies Gros-Zanon style cost-tuning with end-to-end gradient descent through the optimization. |

## A3. Recent architectural integrations

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| MPCritic: A plug-and-play MPC architecture for reinforcement learning | Lawrence, Banker & Mesbah (2025) | IEEE CDC 2025, 1048-1054 | arXiv:2504.01086 | tbanker/MPCritic | Uses a "fictitious controller" within an MPC structure to define a critic network, then trains the MPC parameters via standard RL losses without solving the parametric NLP at each training step. | Avoids the dominant computational bottleneck of RL-tuned MPC (online NLP solve at every gradient step) by using a soft-optimization loss landscape over batched training steps. |
