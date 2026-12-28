# Off-Policy Continuous-Action Methods — DDPG / TD3 / SAC / D4PG / REDQ

The DDPG / TD3 / SAC family. Off-policy actor-critic methods for
continuous-action control: experience replay + target networks + Q-critic
that drives policy updates. Each paper here addresses a specific failure
mode of its predecessor.

## C1. DDPG — deep deterministic policy gradient

- **DDPG (Deep Deterministic Policy Gradient)** — Lillicrap, Hunt, Pritzel, Heess, Erez, Tassa, Silver & Wierstra (ICLR 2016).
  - **Source:** https://arxiv.org/abs/1509.02971
  - **Code:** — (no widely-known canonical repo distinct from rllab/baselines)
  - **Mechanism:** Combines the deterministic policy gradient (Silver et al. 2014) with DQN-style infrastructure: replay buffer for off-policy learning, target networks for the actor and critic, batch normalization, and OU/Gaussian exploration noise added to the deterministic policy at action-selection time.
  - **Result:** First widely-adopted off-policy deep-RL algorithm for continuous control; trains end-to-end from pixel or low-dimensional observations and establishes the actor + Q-critic + target-networks template that TD3, SAC, and D4PG inherit.
  - **Status:** Verified.

## C2. TD3 — addressing overestimation bias

- **TD3 (Twin Delayed DDPG)** — Fujimoto, van Hoof & Meger (ICML 2018).
  - **Source:** https://arxiv.org/abs/1802.09477
  - **Code:** — (no widely-known canonical repo distinct from author's reference)
  - **Mechanism:** Three modifications to DDPG: (1) twin Q-critics with the target value computed as `min(Q1, Q2)`, mitigating maximization bias; (2) delayed actor updates — actor (and target networks) are updated less frequently than the critics; (3) target-policy smoothing — Gaussian noise is added to the target action before computing the Q-target, regularizing sharp Q-function peaks.
  - **Result:** Defines TD3; demonstrates DDPG's known instabilities stem largely from Q-function overestimation; shows the three fixes yield consistent performance gains across MuJoCo continuous-control benchmarks.
  - **Status:** Verified.

## C3. SAC — maximum-entropy off-policy actor-critic

- **SAC (Soft Actor-Critic)** — Haarnoja, Zhou, Abbeel & Levine (ICML 2018).
  - **Source:** https://arxiv.org/abs/1801.01290
  - **Code:** — (no widely-known canonical repo distinct from author's reference)
  - **Mechanism:** Optimizes the maximum-entropy objective `E[Σ_t r_t + α H(π(·|s_t))]` via off-policy actor-critic with two soft Q-critics, a Gaussian stochastic policy, and a separate value network (later removed in 2018b applications version). Includes the soft-Bellman backup `Q(s,a) ← r + γ E_{s'}[V(s')]` with `V(s') = E_{a'∼π}[Q(s',a') − α log π(a'|s')]`.
  - **Result:** Defines SAC; combines maximum-entropy RL with off-policy actor-critic to deliver high sample efficiency on continuous control without the brittle hyperparameter sensitivity of DDPG/TD3.
  - **Status:** Verified.

- **SAC Algorithms and Applications** — Haarnoja, Zhou, Hartikainen, Tucker, Ha, Tan, Kumar, Zhu, Gupta, Abbeel & Levine (arXiv 2018b).
  - **Source:** https://arxiv.org/abs/1812.05905
  - **Code:** — (no widely-known canonical repo distinct from author's reference)
  - **Mechanism:** Extends SAC with automatic temperature tuning — α is learned by minimizing `J(α) = E[−α log π(a|s) − α H̄]` against a target entropy H̄, casting the entropy weight as a Lagrange multiplier on an entropy-floor constraint. Also evaluates on real-robot quadruped locomotion and dexterous-manipulation tasks.
  - **Result:** Removes SAC's single sensitive hyperparameter (α); trains on real robots (quadruped locomotion, a dexterous hand); soft Q-learning, also off-policy and maximum-entropy, had been used on a real robot before (arXiv:1803.06773).
  - **Status:** Verified.

## C4. Distributed & ensemble extensions

- **D4PG (Distributed Distributional Deterministic Policy Gradients)** — Barth-Maron, Hoffman, Budden, Dabney, Horgan, TB, Muldal, Heess & Lillicrap (ICLR 2018).
  - **Source:** https://arxiv.org/abs/1804.08617
  - **Code:** — (no widely-known canonical repo)
  - **Mechanism:** Augments DDPG with (1) a distributional critic that learns the full return distribution (categorical or quantile parameterization), (2) N-step returns to reduce bias of the bootstrap target, (3) prioritized experience replay, and (4) a distributed actor-learner architecture similar to Ape-X/IMPALA.
  - **Result:** Defines D4PG; reports state-of-the-art performance at publication time across simple-control, manipulation, and parkour-style locomotion benchmarks.
  - **Status:** Unverified.

- **REDQ (Randomized Ensembled Double Q-Learning)** — Chen, Wang, Zhou & Ross (ICLR 2021).
  - **Source:** https://arxiv.org/abs/2101.05982
  - **Code:** — (no widely-known canonical repo)
  - **Mechanism:** Three ingredients: (i) update-to-data ratio G >> 1 (typically 20 critic-gradient steps per environment step); (ii) an ensemble of N Q-functions (typically N=10); (iii) compute the target as the min over a random subset of M < N ensemble members. Pairs with a SAC-style stochastic actor.
  - **Result:** Defines REDQ; demonstrates a simple model-free recipe matches model-based MBPO in sample efficiency on MuJoCo benchmarks while using fewer parameters and less wall-clock time.
  - **Status:** Unverified.
