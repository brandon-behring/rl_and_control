# MPC+RL Hybrids — RL-Tuned Parametric MPC (Gros-Zanon line)

Methods that treat the MPC scheme (its cost function, model parameters,
and constraint bounds) as a parametric policy whose parameters are tuned
by reinforcement learning signals. The foundational result of this line:
optimal closed-loop policy is achievable even when the dynamics model
inside the MPC is wrong, provided cost/model parameters are tuned to
minimize Bellman error.

## A1. Foundational RL-tuned MPC

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Data-Driven Economic NMPC Using Reinforcement Learning | Gros & Zanon (2020) | IEEE Transactions on Automatic Control 65(2), 636-648 | arXiv:1904.04152 | — | Treats an economic NMPC scheme as a parametric policy whose cost-function and model parameters are tuned by Q-learning / policy gradient to minimize Bellman residual on real-system trajectories. | Proves the EMPC scheme can deliver the optimal policy of the real system even when its dynamics model is wrong, by absorbing model mismatch into tuned cost and constraint parameters. |
| Equivalence of Optimality Criteria for Markov Decision Process and Model Predictive Control | Kordabad, Zanon & Gros (2024) | IEEE Transactions on Automatic Control 69(2), 1149-1156 | arXiv:2210.04302 | — | Establishes when the optimal policy and value function of a (possibly discounted) MDP can be captured by a finite-horizon undiscounted optimal-control problem with appropriately chosen stage and terminal costs. | Formal MDP-OCP equivalence under regularity, even when the OCP uses an inexact deterministic model — closes the theoretical loop opened by Gros & Zanon 2020. |

## A2. Closed-loop policy optimization through MPC

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| BP-MPC: Optimizing the Closed-Loop Performance of MPC using BackPropagation | Zuliani, Balta & Lygeros (2023) | IEEE Transactions on Automatic Control (2025; arXiv preprint 2023) | arXiv:2312.15521 | — | Treats MPC as a differentiable policy and backpropagates through closed-loop trajectories to tune cost/constraint parameters for maximum closed-loop performance under nonlinear dynamics. | Provides convergence guarantees and a feasibility-handling extension; unifies Gros-Zanon style cost-tuning with end-to-end gradient descent through the optimization. |

## A3. Recent architectural integrations

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| MPCritic: A plug-and-play MPC architecture for reinforcement learning | Lawrence, Banker & Mesbah (2025) | AAMAS 2025 | arXiv:2504.01086 | — | Uses a "fictitious controller" within an MPC structure to define a critic network, then trains the MPC parameters via standard RL losses without solving the parametric NLP at each training step. | Avoids the dominant computational bottleneck of RL-tuned MPC (online NLP solve at every gradient step) by using a soft-optimization loss landscape over batched training steps. |
