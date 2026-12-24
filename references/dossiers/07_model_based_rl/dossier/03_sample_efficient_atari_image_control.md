# Model-Based RL — Sample-Efficient Atari & Image-Based Control

Methods that target the low-data regime of pixel-based RL: the Atari 100k
benchmark (100k agent steps, that is 400k frames or about 2 hours of
play) and the pixel observations of the DeepMind Control Suite. The two
canonical entries here both use learned models in fundamentally different
ways: SimPLe uses a video-prediction model for full Dyna-style rollouts;
EfficientZero embeds MuZero's value-equivalent model inside MCTS with
self-supervised consistency losses.

## C1. Video-prediction model rollouts (SimPLe)

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Model-Based Reinforcement Learning for Atari | Kaiser, Babaeizadeh, Milos, Osinski, Campbell, Czechowski, Erhan, Finn, Kozakowski, Levine, Mohiuddin, Sepassi, Tucker & Michalewski (2020) | ICLR 2020 | arXiv:1903.00374 | — | Trains a stochastic video-prediction model conditioned on action embeddings to roll out future Atari frames, then trains PPO on the simulated rollouts; iterates the dataset-aggregation loop. | First model-based agent to outperform Rainbow at the Atari 100k budget, establishing the 100k benchmark as the reference low-data regime for MBRL. |

## C2. MuZero-derived sample efficiency (EfficientZero)

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Mastering Atari Games with Limited Data | Ye, Liu, Kurutach, Abbeel & Gao (2021) | NeurIPS 2021 | arXiv:2111.00210 | YeWR/EfficientZero | Adds three modifications to MuZero: self-supervised SimSiam consistency loss between latent states and observation embeddings, end-to-end value-prefix prediction to limit compounding error, and learned-model-based off-policy correction of TD targets. | First algorithm to achieve super-human mean and median performance on Atari 100k (~194% / 109% human-normalized), with model-based MCTS and self-supervised latent consistency. BBF (arXiv:2305.19452) and EfficientZero V2 (arXiv:2403.00564) later reached higher mean scores. |

## C3. Benchmark referenced across A3/A4 image-based work

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| DeepMind Control Suite | Tassa, Doron, Muldal, Erez, Li, de Las Casas, Budden, Abdolmaleki, Merel, Lefrancq, Lillicrap & Riedmiller (2018) | arXiv preprint / DeepMind technical report | arXiv:1801.00690 | deepmind/dm_control | MuJoCo-backed Python suite of continuous-control tasks with standardised observations, action ranges in [-1, 1], and interpretable bounded rewards in [0, 1]. | Becomes the canonical pixel-and-state continuous-control benchmark referenced by PlaNet, Dreamer v1/v2/v3, TD-MPC, and most subsequent latent-world-model papers. |
