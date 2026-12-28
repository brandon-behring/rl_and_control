# DQN Family — Benchmarks, Distributed Scaling & Pedagogy

8 entries. ALE evaluation substrate (C1), distributed Ape-X / R2D2
scaling architectures (C2), reproducibility critique + canonical
reference implementations + textbook (C3).

## C1. The Arcade Learning Environment

- **The Arcade Learning Environment: An Evaluation Platform for General Agents** — Bellemare, Naddaf, Veness & Bowling (JAIR 2013).
  - **Source:** https://arxiv.org/abs/1207.4708
  - **Code:** https://github.com/Farama-Foundation/Arcade-Learning-Environment
  - **Mechanism:** Stella-emulator-based RL interface that exposes reward, observation (RAM or 210×160 RGB frame), legal actions, and lives-remaining for hundreds of Atari 2600 games. Single API across all games.
  - **Result:** Becomes the canonical discrete-action deep-RL benchmark substrate. Every DQN-family paper reports results on subsets of its ~57-game suite ("Atari-57").
  - **Status:** Verified.

- **Revisiting the Arcade Learning Environment: Evaluation Protocols and Open Problems for General Agents** — Machado, Bellemare, Talvitie, Veness, Hausknecht & Bowling (JAIR 2018).
  - **Source:** https://arxiv.org/abs/1709.06009
  - **Code:** https://github.com/Farama-Foundation/Arcade-Learning-Environment
  - **Mechanism:** Reviews methodological inconsistencies across published ALE evaluations and proposes a stochasticity mechanism: sticky actions (25% probability of repeating the previous action) that prevents agents from memorizing deterministic action sequences.
  - **Result:** Introduces the sticky-actions convention for later evaluations (Rainbow used no-op starts and human starts, not sticky actions). Identifies open problems (multi-mode evaluation, generalization across games) that motivate later benchmarks.
  - **Status:** Unverified.

## C2. Distributed-systems scaling

- **Distributed Prioritized Experience Replay** — Horgan et al. (ICLR 2018).
  - **Source:** https://arxiv.org/abs/1803.00933
  - **Code:** — (no widely-known canonical repo from the paper authors)
  - **Mechanism:** Architecture with N parallel actor processes (each running an environment + local Q-network copy) and 1 learner process. Actors compute TD-error-based priorities online and push transitions to a shared prioritized replay buffer. Learner samples from the buffer and updates the central network; actor copies are periodically refreshed.
  - **Result:** Achieves state-of-the-art Atari training throughput and wall-clock scores. Establishes the "Ape-X architecture" template (actor/learner separation + distributed prioritized replay) reused throughout subsequent distributed deep-RL work.
  - **Status:** Unverified.

- **Recurrent Experience Replay in Distributed Reinforcement Learning** — Kapturowski, Ostrovski, Quan, Munos & Dabney (ICLR 2019).
  - **Source:** https://openreview.net/forum?id=r1lyTjAqYX
  - **Code:** — (no widely-known canonical repo from the paper authors; community PyTorch reimplementations exist)
  - **Mechanism:** Adds an LSTM-recurrent Q-network to the Ape-X architecture. Stores partial sequences in the replay buffer with associated hidden states. Addresses recurrent-state staleness via a burn-in step: replay a prefix of the stored sequence to "warm up" the LSTM hidden state before computing TD targets.
  - **Result:** First agent to exceed human-level performance on 52 of 57 Atari games (unverified body claim — verify per-game numbers during audit). Quantifies how recurrent-state staleness interacts with off-policy replay staleness.
  - **Status:** Unverified.

## C3. Reproducibility & pedagogy

- **Deep Reinforcement Learning that Matters** — Henderson, Islam, Bachman, Pineau, Precup & Meger (AAAI 2018).
  - **Source:** https://arxiv.org/abs/1709.06560
  - **Code:** — (no widely-known canonical repo)
  - **Mechanism:** Empirically measures the variance in published deep-RL scores across random seeds, hyperparameter choices, codebase implementations, and environment versions. Re-runs canonical comparisons (TRPO vs PPO vs DDPG) with controlled randomness.
  - **Result:** Documents that single-seed reported scores cannot reliably distinguish between published methods; the same algorithm in different codebases can show statistically different performance. Recommends multi-seed reporting with confidence intervals as a community standard.
  - **Status:** Unverified.

- **Dopamine: A Research Framework for Deep Reinforcement Learning** — Castro, Moitra, Gelada, Kumar & Bellemare (arXiv 2018).
  - **Source:** https://arxiv.org/abs/1812.06110
  - **Code:** https://github.com/google/dopamine
  - **Mechanism:** Compact TensorFlow (later JAX) research framework implementing DQN, C51, Rainbow, IQN, and (later) SAC with reproducible Atari evaluation harness. First release was ~12 Python files focused on minimal core, easy modification.
  - **Result:** Provides the canonical reference implementation against which subsequent DQN-family Atari work is benchmarked. Pairs each agent with verified score curves from Google's compute environment.
  - **Status:** Unverified.

- **Stable-Baselines3: Reliable Reinforcement Learning Implementations** — Raffin, Hill, Gleave, Kanervisto, Ernestus & Dormann (JMLR 2021).
  - **Source:** https://jmlr.org/papers/v22/20-1364.html
  - **Code:** https://github.com/DLR-RM/stable-baselines3
  - **Mechanism:** PyTorch reimplementation of the Stable Baselines library. Implements A2C, PPO, DDPG, SAC, TD3, HER, and DQN with shared infrastructure and unit-test coverage. Benchmarked against published reference scores per algorithm.
  - **Result:** The most widely-used PyTorch reference DQN implementation in the practitioner community as of 2025. Default choice for "I want a working DQN baseline" outside research-framework contexts.
  - **Status:** Verified.

- **Reinforcement Learning: An Introduction (2nd Edition)** — Sutton & Barto (MIT Press 2018).
  - **Source:** http://incompleteideas.net/book/the-book-2nd.html
  - **Code:** — (textbook; reference implementations are part of the book's companion site)
  - **Mechanism:** Comprehensive RL textbook structured around prediction (value estimation) and control (policy improvement). Chapter 9 covers on-policy prediction with function approximation. Chapter 11 covers off-policy methods and the deadly triad. §16.5 presents DQN as a case study.
  - **Result:** The canonical RL pedagogical reference. Situates DQN within the broader prediction/control + on/off-policy + tabular/FA taxonomy, providing the conceptual scaffolding for the DQN-family literature.
  - **Status:** Unverified.
