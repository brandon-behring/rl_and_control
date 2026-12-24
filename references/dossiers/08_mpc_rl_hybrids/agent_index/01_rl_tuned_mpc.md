# RL-Tuned Parametric MPC (Gros-Zanon line)

Methods that treat the MPC scheme as a parametric policy whose cost, model,
and constraint parameters are tuned by RL signals (Q-learning, policy
gradient, backpropagation through closed-loop performance).

## A1. Foundational RL-tuned MPC

- **Data-Driven Economic NMPC Using Reinforcement Learning** — Gros & Zanon (IEEE TAC 2020).
  - **Source:** https://arxiv.org/abs/1904.04152
  - **Code:** no author code; a community re-implementation of the paper's linear example is in https://github.com/FilippoAiraldi/mpc-reinforcement-learning (`examples/gradient-based-onpolicy/q_learning.py`)
  - **Mechanism:** Treats an economic NMPC scheme as a parametric policy π_θ(s); tunes the parameters θ (model parameters, cost weights, constraint bounds) by Q-learning or policy gradient, with the parametric NLP solved at each step.
  - **Result:** An existence theorem: for any model, wrong or not, there are a stage cost, Q* − γE_model[V*], and a terminal cost for which the scheme returns the optimal policy and value functions of the real system. The identities hold on the set of states from which the model, driven by the optimal policy, keeps the expected value of V* finite at every step (condition (9) of the paper). Learning is not part of the theorem: RL approaches this scheme within a limited parametrization, and the paper states that such methods "yield no guarantee to find the global optimum of the parameters". Foundational reference for the RL-tuned-MPC literature.
  - **Status:** Unverified.

- **Equivalence of Optimality Criteria for Markov Decision Process and Model Predictive Control** — Kordabad, Zanon & Gros (IEEE TAC 2024).
  - **Source:** https://arxiv.org/abs/2210.04302
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Shows that the optimal policy and value function of an MDP (discounted or not) can be captured by a finite-horizon undiscounted OCP if the stage cost and terminal cost are chosen appropriately, and proves this remains true when the OCP uses an inexact deterministic model.
  - **Result:** Extends the 2020 existence result, which already covers a wrong model, to an undiscounted finite-horizon problem. Its infinite-horizon Theorem 2 (arXiv v2) needs the minimum to be taken only over policies for which E[V*(ŝ_N)] tends to the same limit under the model as for the optimal policy; without this restriction a policy that destabilizes the model can make the cost −∞.
  - **Status:** Unverified.

## A2. Closed-loop policy optimization through MPC

- **BP-MPC: Optimizing the Closed-Loop Performance of MPC using BackPropagation** — Zuliani, Balta & Lygeros (IEEE TAC 70(9), 5690-5704, 2025; arXiv 2023).
  - **Source:** https://arxiv.org/abs/2312.15521 (journal: https://doi.org/10.1109/tac.2025.3545767)
  - **Code:** https://github.com/RiccardoZuliani98/bpmpc
  - **Mechanism:** Treats MPC as a differentiable policy and unrolls closed-loop trajectories under nonlinear dynamics; linearizes the system around the rollout and backpropagates through both the linearized dynamics and the parametric MPC to obtain gradients of closed-loop performance with respect to MPC parameters.
  - **Result:** Provides convergence guarantees (unlike most prior MPC-tuning methods) and an extension for feasibility failures during training; unifies Gros-Zanon-style cost tuning with end-to-end gradient descent through the optimization.
  - **Status:** Unverified.

## A3. Recent architectural integrations

- **MPCritic: A plug-and-play MPC architecture for reinforcement learning** — Lawrence, Banker & Mesbah (CDC 2025).
  - **Source:** https://arxiv.org/abs/2504.01086
  - **Code:** https://github.com/tbanker/MPCritic (no license file)
  - **Mechanism:** Uses a "fictitious controller" inside an MPC structure to define a critic network; the critic approximates the parametric-MPC value function. RL training updates MPC parameters via a soft-optimization loss landscape over batched training steps, avoiding online NLP solves at each gradient step.
  - **Result:** Avoids an online NLP solve at every training step, the main computational cost of RL-tuned MPC. On a constrained linear-quadratic problem with 4 states and 4 inputs, the mean cumulative reward over the final 10 episodes and 10 seeds is −64.74 (SD 13.87), against −135.85 (SD 147.38) for a deep RL agent, with at most 3 state-constraint violations against 49.
  - **Status:** Unverified.
