# Policy Gradient & Actor-Critic — Off-Policy Continuous-Action Methods

The DDPG / TD3 / SAC family. Off-policy actor-critic methods designed for
continuous-action control: experience replay + target networks + a learned
Q-critic that drives policy updates. Includes the overestimation-bias and
exploration fixes (TD3, SAC, REDQ) and the distributed/distributional
extension (D4PG).

## C1. DDPG — deep deterministic policy gradient

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Continuous Control with Deep Reinforcement Learning | Lillicrap, Hunt, Pritzel, Heess, Erez, Tassa, Silver & Wierstra (2016) | ICLR 2016 | arXiv:1509.02971 | — | Combines the deterministic policy gradient (Silver et al. 2014) with deep-Q-style infrastructure — replay buffer, target networks, batch normalization — to learn continuous-action policies end-to-end from low-dimensional or pixel observations. | Defines DDPG: the first widely-adopted off-policy deep-RL algorithm for continuous control; established the actor + Q-critic + target-networks template that TD3, SAC, and D4PG all inherit. |

## C2. TD3 — addressing overestimation bias

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Addressing Function Approximation Error in Actor-Critic Methods | Fujimoto, van Hoof & Meger (2018) | ICML 2018 | arXiv:1802.09477 | — | Introduces three modifications to DDPG: clipped double-Q learning (take the minimum of two critics, which share the replay buffer and the target), delayed policy updates, and target-policy smoothing via noise added at the bootstrap target. | Defines TD3; demonstrates that DDPG's known instabilities stem largely from Q-function overestimation and shows that the three fixes yield large performance gains across MuJoCo continuous-control benchmarks. |

## C3. SAC — maximum-entropy actor-critic

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Soft Actor-Critic: Off-Policy Maximum Entropy Deep Reinforcement Learning with a Stochastic Actor | Haarnoja, Zhou, Abbeel & Levine (2018) | ICML 2018 | arXiv:1801.01290 | — | Optimizes a maximum-entropy objective — expected return plus a temperature-weighted policy-entropy bonus — using off-policy actor-critic updates with twin soft-Q critics and a stochastic Gaussian policy. | Defines SAC; combines maximum-entropy RL with off-policy actor-critic to deliver high sample efficiency on continuous control without the brittleness of DDPG/TD3 hyperparameter tuning. |
| Soft Actor-Critic Algorithms and Applications | Haarnoja, Zhou, Hartikainen, Tucker, Ha, Tan, Kumar, Zhu, Gupta, Abbeel & Levine (2018) | arXiv preprint | arXiv:1812.05905 | — | Extends SAC with automatic temperature tuning via a constrained-entropy formulation that adjusts the entropy weight to track a target entropy, and evaluates on real-robot locomotion and dexterous manipulation tasks. | Removes SAC's single sensitive hyperparameter (the entropy coefficient α) via the dual-variable update; trains on real robots, as soft Q-learning (arXiv:1803.06773) had done before. |

## C4. Distributed / distributional extensions

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Distributed Distributional Deterministic Policy Gradients | Barth-Maron, Hoffman, Budden, Dabney, Horgan, TB, Muldal, Heess & Lillicrap (2018) | ICLR 2018 | arXiv:1804.08617 | — | Replaces the scalar critic in DDPG with a distributional critic (categorical or quantile-distribution head), combines with N-step returns and prioritized replay, and trains in a distributed actor-learner architecture. | Defines D4PG; reports state-of-the-art continuous-control results across simple control, manipulation, and parkour-style locomotion at the time of publication. |
| Randomized Ensembled Double Q-Learning: Learning Fast Without a Model | Chen, Wang, Zhou & Ross (2021) | ICLR 2021 | arXiv:2101.05982 | — | Combines a high update-to-data ratio with an ensemble of Q-critics and an in-target minimization step across a random subset of ensemble members; pairs with a SAC-style stochastic actor. | Defines REDQ; demonstrates that this simple model-free recipe matches model-based methods such as MBPO in sample efficiency on MuJoCo continuous control. |
