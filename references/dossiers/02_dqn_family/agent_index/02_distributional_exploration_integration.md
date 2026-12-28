# DQN Family — Distributional Returns, Exploration & Rainbow Integration

5 entries. The distributional thread (C51, QR-DQN, IQN), the
parameter-space exploration thread (NoisyNet), and the integration paper
(Rainbow) that combined six DQN extensions and ablated each.

## B1. Distributional return learning

- **A Distributional Perspective on Reinforcement Learning** — Bellemare, Dabney & Munos (ICML 2017).
  - **Source:** https://arxiv.org/abs/1707.06887
  - **Code:** — (no widely-known canonical repo; implemented in Dopamine as the C51 agent)
  - **Mechanism:** Models the return as a categorical distribution Z(s,a) supported on 51 atoms in a fixed range [V_min, V_max]. Trains the distribution by projecting the distributional Bellman target back onto the categorical support and minimizing the cross-entropy.
  - **Result:** Outperforms scalar DQN on Atari despite using only the expectation at decision time, suggesting that the distributional signal acts as a regularizer / auxiliary task. Introduces the term "C51" from the 51-atom support; opens the distributional RL line of work.
  - **Status:** Unverified.

- **Distributional Reinforcement Learning with Quantile Regression** — Dabney, Rowland, Bellemare & Munos (AAAI 2018).
  - **Source:** https://arxiv.org/abs/1710.10044
  - **Code:** — (no widely-known canonical repo; implemented in Dopamine)
  - **Mechanism:** Replaces C51's fixed categorical support with a set of learned quantile locations, trained by minimizing the quantile-regression Huber loss against the distributional Bellman target. Removes the dependence on a hand-chosen [V_min, V_max] range.
  - **Result:** Matches or exceeds C51 on the Atari-57 benchmark while simplifying hyperparameter selection. Establishes QR-DQN as the second canonical distributional method.
  - **Status:** Unverified.

- **Implicit Quantile Networks for Distributional Reinforcement Learning** — Dabney, Ostrovski, Silver & Munos (ICML 2018).
  - **Source:** https://arxiv.org/abs/1806.06923
  - **Code:** — (no widely-known canonical repo; implemented in Dopamine as the IQN agent)
  - **Mechanism:** Conditions the Q-network on a sampled quantile fraction tau ∈ U[0,1] via cosine-feature embedding. The resulting network expresses arbitrary quantile values at evaluation time rather than a fixed quantile set.
  - **Result:** Outperforms QR-DQN and nearly matches Rainbow on Atari-57 (median 218% of the human score against 230% with no-op starts; 162% against 153% with human starts), without Rainbow's other extensions. Same expressivity advantage as QR-DQN with smaller parameter count and arbitrary-resolution support. Enables risk-sensitive control via distortion-risk-measure decoders.
  - **Status:** Unverified.

## B2. Parameter-space exploration — NoisyNet

- **Noisy Networks for Exploration** — Fortunato et al. (ICLR 2018).
  - **Source:** https://arxiv.org/abs/1706.10295
  - **Code:** — (no widely-known canonical repo; implemented in Dopamine and Stable-Baselines3 contrib)
  - **Mechanism:** Adds learnable Gaussian noise to each weight of the network's fully-connected layers: W = mu + sigma * epsilon where mu, sigma are learned and epsilon is sampled per forward pass. Both factorized (per-row + per-column noise) and independent variants.
  - **Result:** Provides state-dependent exploration that adapts automatically across training, removing the need for an epsilon-greedy schedule. Gives higher scores than ε-greedy (DQN, Dueling) and the entropy bonus (A3C) on a wide range of the 57 Atari games, but not on hard-exploration games: on Venture the scores fall (DQN 319 to 97, Dueling 1433 to 815), and on Montezuma's Revenge every agent stays below 60 (human 4753).
  - **Status:** Unverified.

## B3. Rainbow — integration of six extensions

- **Rainbow: Combining Improvements in Deep Reinforcement Learning** — Hessel et al. (AAAI 2018).
  - **Source:** https://arxiv.org/abs/1710.02298
  - **Code:** — (no widely-known canonical author repo; integrated reference in Dopamine)
  - **Mechanism:** Integrates six independent DQN extensions into a single agent: (1) Double DQN, (2) Dueling networks, (3) Prioritized Experience Replay, (4) multi-step (n-step) bootstrap returns, (5) C51 distributional value learning, (6) NoisyNet exploration. Trains with the C51 distributional loss and the dueling architecture.
  - **Result:** Establishes Rainbow as the dominant DQN-family Atari baseline of the late 2010s. Per-component ablation isolates each extension's contribution to median human-normalized score; prioritized replay and multi-step removal cause the largest performance drops.
  - **Status:** Verified.
