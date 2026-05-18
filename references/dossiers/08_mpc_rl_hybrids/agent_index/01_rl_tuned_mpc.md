# RL-Tuned Parametric MPC (Gros-Zanon line)

Methods that treat the MPC scheme as a parametric policy whose cost, model,
and constraint parameters are tuned by RL signals (Q-learning, policy
gradient, backpropagation through closed-loop performance).

## A1. Foundational RL-tuned MPC

- **Data-Driven Economic NMPC Using Reinforcement Learning** — Gros & Zanon (IEEE TAC 2020).
  - **Source:** https://arxiv.org/abs/1904.04152
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Treats an economic NMPC scheme as a parametric policy π_θ(s); tunes the parameters θ (model parameters, cost weights, constraint bounds) using RL with the parametric NLP solved at each step. (Specific algorithm classes — Q-learning vs policy gradient — discussed in §IV of paper; abstract refers generically to RL as a function approximator. (unverified body claim.))
  - **Result:** Proves the EMPC scheme can deliver the optimal closed-loop policy of the real system even when its dynamics model is structurally wrong, provided the parameters are tuned by RL. (The Bellman-error-minimization characterization of the tuning criterion is body-level. (unverified body claim.)) Foundational reference for the entire RL-tuned-MPC literature.
  - **Status:** Unverified.

- **Equivalence of Optimality Criteria for Markov Decision Process and Model Predictive Control** — Kordabad, Zanon & Gros (IEEE TAC 2024).
  - **Source:** https://arxiv.org/abs/2210.04302
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Shows that the optimal policy and value function of an MDP (discounted or not) can be captured by a finite-horizon undiscounted OCP if the stage cost and terminal cost are chosen appropriately, and proves this remains true when the OCP uses an inexact deterministic model.
  - **Result:** Formal MDP-OCP equivalence under regularity assumptions; closes the theoretical loop opened by Gros & Zanon 2020 — the prior result was about achieving optimality despite a wrong model; this paper shows the wrong-model OCP is structurally equivalent to the real MDP under the right cost choice.
  - **Status:** Unverified.

## A2. Closed-loop policy optimization through MPC

- **BP-MPC: Optimizing the Closed-Loop Performance of MPC using BackPropagation** — Zuliani, Balta & Lygeros (arXiv 2023; IEEE TAC acceptance not confirmed on arXiv landing — `(unverified body claim)`).
  - **Source:** https://arxiv.org/abs/2312.15521
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Treats MPC as a differentiable policy and unrolls closed-loop trajectories under nonlinear dynamics; linearizes the system around the rollout and backpropagates through both the linearized dynamics and the parametric MPC to obtain gradients of closed-loop performance with respect to MPC parameters.
  - **Result:** Provides convergence guarantees (unlike most prior MPC-tuning methods) and an extension for feasibility failures during training; unifies Gros-Zanon-style cost tuning with end-to-end gradient descent through the optimization. (unverified body claim) IEEE TAC 2025 publication of arXiv:2312.15521.
  - **Status:** Unverified.

## A3. Recent architectural integrations

- **MPCritic: A plug-and-play MPC architecture for reinforcement learning** — Lawrence, Banker & Mesbah (CDC 2025).
  - **Source:** https://arxiv.org/abs/2504.01086
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Uses a "fictitious controller" inside an MPC structure to define a critic network; the critic approximates the parametric-MPC value function. RL training updates MPC parameters via a soft-optimization loss landscape over batched training steps, avoiding online NLP solves at each gradient step.
  - **Result:** Side-steps the dominant computational bottleneck of RL-tuned MPC (online NLP at every training step). (unverified body claim) reports 20-30% improvement over baseline actor-critic methods on standard benchmarks per paper body.
  - **Status:** Unverified.
