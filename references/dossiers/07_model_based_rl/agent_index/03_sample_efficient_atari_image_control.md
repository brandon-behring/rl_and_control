# Model-Based RL — Sample-Efficient Atari & Image-Based Control

Mirror of dossier file `03_sample_efficient_atari_image_control.md`. File
03 uses the `C` anchor prefix per the per-file letter-prefix convention.

## C1. Video-prediction model rollouts (SimPLe)

- **Model-Based Reinforcement Learning for Atari** — Kaiser et al. (ICLR 2020).
  - **Source:** https://arxiv.org/abs/1903.00374
  - **Code:** —
  - **Mechanism:** Trains a stochastic video-prediction model conditioned on action embeddings to roll out future Atari frames, then trains PPO on the simulated rollouts; iterates the dataset-aggregation loop.
  - **Result:** First model-based agent to outperform Rainbow at the Atari 100k budget, establishing the 100k benchmark as the reference low-data regime for MBRL.
  - **Status:** Unverified; (no widely-known repo).

## C2. MuZero-derived sample efficiency (EfficientZero)

- **Mastering Atari Games with Limited Data** — Ye, Liu, Kurutach, Abbeel & Gao (NeurIPS 2021).
  - **Source:** https://arxiv.org/abs/2111.00210
  - **Code:** https://github.com/YeWR/EfficientZero
  - **Mechanism:** Adds three modifications to MuZero: self-supervised SimSiam consistency loss between latent states and observation embeddings, end-to-end value-prefix prediction to limit compounding error, and learned-model-based off-policy correction of TD targets.
  - **Result:** First algorithm to achieve super-human mean and median performance on Atari 100k (~194% / 109% human-normalized), with model-based MCTS and self-supervised latent consistency. BBF (arXiv:2305.19452) and EfficientZero V2 (arXiv:2403.00564) later reached higher mean scores.
  - **Status:** Unverified.

## C3. Benchmark referenced across image-based work

- **DeepMind Control Suite** — Tassa et al. (arXiv 2018 / DeepMind technical report).
  - **Source:** https://arxiv.org/abs/1801.00690
  - **Code:** https://github.com/google-deepmind/dm_control
  - **Mechanism:** MuJoCo-backed Python suite of continuous-control tasks with standardised observations, action ranges in [-1, 1], and interpretable bounded rewards in [0, 1].
  - **Result:** Becomes the canonical pixel-and-state continuous-control benchmark referenced by PlaNet, Dreamer v1/v2/v3, TD-MPC, and most subsequent latent-world-model papers.
  - **Status:** Unverified.
