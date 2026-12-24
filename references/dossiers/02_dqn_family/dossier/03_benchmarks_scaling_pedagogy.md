# DQN Family — Benchmarks, Distributed Scaling & Pedagogy

The evaluation substrate on which the DQN family was developed (Arcade
Learning Environment), the distributed-systems extensions that scaled
DQN to orders of magnitude more environment interactions, and the
canonical reference implementations + pedagogical treatments that the
community uses to teach and reproduce the methods.

## C1. The Arcade Learning Environment benchmark substrate

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| The Arcade Learning Environment: An Evaluation Platform for General Agents | Bellemare, Naddaf, Veness & Bowling (2013) | Journal of Artificial Intelligence Research 47, 253-279 | arXiv:1207.4708 | — | Defines a uniform RL interface over hundreds of Atari 2600 games via the Stella emulator, supporting reward, observation, action, and lives-remaining signals. | Becomes the canonical discrete-action deep-RL benchmark substrate; nearly every DQN-family paper reports results on subsets of its ~57-game suite. |
| Revisiting the Arcade Learning Environment: Evaluation Protocols and Open Problems for General Agents | Machado, Bellemare, Talvitie, Veness, Hausknecht & Bowling (2018) | Journal of Artificial Intelligence Research 61, 523-562 | arXiv:1709.06009 | — | Reviews how researchers have been using ALE, identifies methodological inconsistencies, and proposes stochastic-action protocols (sticky actions, 25% probability of action repeat). | Introduces the sticky-actions stochasticity convention that prevents memorization-based exploits; updates the best-practice evaluation protocol for later work (Rainbow still used no-op starts and human starts). |

## C2. Distributed-systems scaling — Ape-X and R2D2

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Distributed Prioritized Experience Replay | Horgan, Quan, Budden, Barth-Maron, Hessel, van Hasselt & Silver (2018) | ICLR 2018 | arXiv:1803.00933 | — | Decouples a single learner from many parallel actor processes that each generate experience and compute TD-error priorities online; experience flows through a shared prioritized replay buffer. | Establishes the Ape-X architecture template (actor/learner separation + distributed prioritized replay) reused throughout subsequent distributed deep-RL work. |
| Recurrent Experience Replay in Distributed Reinforcement Learning | Kapturowski, Ostrovski, Quan, Munos & Dabney (2019) | ICLR 2019 | (no arXiv) | — | Combines Ape-X's distributed architecture with an LSTM-recurrent Q-network, addressing the staleness of recurrent hidden states stored in replay through a burn-in warmup pass. | Introduces R2D2 — first agent to exceed human-level on 52 of 57 Atari games — and quantifies how recurrent-state staleness interacts with off-policy replay-buffer staleness. |

## C3. Reproducibility & pedagogical reference

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Deep Reinforcement Learning that Matters | Henderson, Islam, Bachman, Pineau, Precup & Meger (2018) | AAAI 2018 | arXiv:1709.06560 | — | Empirically investigates how variation in random seeds, hyperparameters, environment versions, and codebase choices affect reported deep-RL scores. | Documents the high variance and codebase-dependence of deep-RL results; recommends reporting confidence intervals over many seeds as a baseline reproducibility standard. |
| Dopamine: A Research Framework for Deep Reinforcement Learning | Castro, Moitra, Gelada, Kumar & Bellemare (2018) | arXiv preprint | arXiv:1812.06110 | google/dopamine | Compact TensorFlow research framework supporting DQN, C51, Rainbow, and IQN with standardized Atari evaluation; first release was ~12 Python files focused on reproducibility. | Provides the canonical reference implementation against which subsequent DQN-family work is benchmarked; emphasizes reproducibility over feature breadth. |
| Stable-Baselines3: Reliable Reinforcement Learning Implementations | Raffin, Hill, Gleave, Kanervisto, Ernestus & Dormann (2021) | Journal of Machine Learning Research 22(268), 1-8 | DLR-RM/stable-baselines3 | DLR-RM/stable-baselines3 | PyTorch reimplementation of the Stable Baselines library with unit-test coverage and benchmarked reference scores for A2C, PPO, DDPG, SAC, TD3, HER, and DQN. | The most widely-used PyTorch reference DQN implementation in the practitioner community as of 2025; provides a stable baseline against which research variants are compared. |
| Reinforcement Learning: An Introduction (2nd Edition) | Sutton & Barto (2018) | MIT Press | (no arXiv) | — | The canonical RL textbook; Chapter 9 covers value-function approximation theory, Chapter 11 covers off-policy methods + deadly triad, Section 16.5 walks through DQN as a case study. | Provides the unified pedagogical framing of DQN as deep value-function approximation with off-policy data, situating it within the broader prediction/control taxonomy. |
