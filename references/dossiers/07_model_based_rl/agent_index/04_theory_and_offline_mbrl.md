# Model-Based RL — Theory, Offline MBRL, and Survey

Mirror of dossier file `04_theory_and_offline_mbrl.md`. File 04 uses the
`D` anchor prefix per the per-file letter-prefix convention.

## D1. Branched-rollout policy optimization theory

- **When to Trust Your Model: Model-Based Policy Optimization** — Janner, Fu, Zhang & Levine (NeurIPS 2019).
  - **Source:** https://arxiv.org/abs/1906.08253
  - **Code:** https://github.com/jannerm/mbpo
  - **Mechanism:** Mixes short k-step model rollouts that branch from states in the real replay buffer with longer-horizon SAC updates; analyzes how the rollout length k trades off model bias against the on-policy mismatch of the off-policy critic.
  - **Result:** Provides a monotonic-improvement bound that scales linearly with k rather than quadratically with the effective horizon, justifying the branched-rollout heuristic and giving "when to trust your model" a formal handle.
  - **Status:** Unverified.

## D2. Offline model-based RL

- **MOPO: Model-based Offline Policy Optimization** — Yu, Thomas, Yu, Ermon, Zou, Levine, Finn & Ma (NeurIPS 2020).
  - **Source:** https://arxiv.org/abs/2005.13239
  - **Code:** https://github.com/tianheyu927/mopo
  - **Mechanism:** Trains an ensemble dynamics model on the offline dataset, then runs SAC on imagined rollouts whose rewards are penalised by an estimate of model uncertainty (ensemble disagreement) at each transition.
  - **Result:** Establishes the "soft uncertainty penalty" template for offline MBRL: a policy is allowed to take a few risky actions through uncertain regions provided the penalised return remains favourable.
  - **Status:** Unverified.

- **MOReL: Model-Based Offline Reinforcement Learning** — Kidambi, Rajeswaran, Netrapalli & Joachims (NeurIPS 2020).
  - **Source:** https://arxiv.org/abs/2005.05951
  - **Code:** —
  - **Mechanism:** Constructs a Pessimistic MDP (P-MDP) by terminating into a low-reward absorbing state whenever the learned model's uncertainty exceeds a hard threshold, then runs a planning algorithm inside the P-MDP.
  - **Result:** Proves the P-MDP lower-bounds the true MDP return for every policy, giving a minimax-optimal (up to log factors) offline-RL guarantee and motivating hard-threshold uncertainty handling as an alternative to MOPO's soft penalty.
  - **Status:** Unverified; (no widely-known repo).

## D3. Survey

- **Model-based Reinforcement Learning: A Survey** — Moerland, Broekens, Plaat & Jonker (Foundations and Trends in Machine Learning 16(1), 1-118, 2023).
  - **Source:** https://arxiv.org/abs/2006.16712
  - **Code:** —
  - **Mechanism:** A 118-page integrative survey covering dynamics-model learning (stochasticity, uncertainty, partial observability, temporal abstraction) and planning-learning integration (where to start planning, budget allocation, planning style).
  - **Result:** Provides the canonical decomposition of MBRL design choices used by subsequent papers to position their contributions; reference point for "what is MBRL" in the modern literature.
  - **Status:** Unverified; (no widely-known repo).
