# DQN Family — Origin & Variance/Bias Corrections

5 entries. Founding DQN papers plus the first wave of refinements that
fixed maximization bias, advantage entanglement, and uniform-sampling
inefficiency.

## A1. Origin DQN

- **Playing Atari with Deep Reinforcement Learning** — Mnih et al. (NIPS Deep Learning Workshop 2013).
  - **Source:** https://arxiv.org/abs/1312.5602
  - **Code:** — (no widely-known canonical repo from this preprint; community reimplementations exist)
  - **Mechanism:** Trains a CNN Q-network on 84×84 grayscale Atari frames using off-policy Q-learning with experience replay. It has no separate target network; that came with the 2015 paper. Uses a single set of hyperparameters across seven Atari 2600 games.
  - **Result:** Demonstrates that deep neural networks can stably approximate Q on raw pixel inputs when paired with experience replay, despite the deadly triad. Outperforms a human expert on three of seven games.
  - **Status:** Verified.

- **Human-level control through deep reinforcement learning** — Mnih et al. (Nature 2015).
  - **Source:** https://www.nature.com/articles/nature14236
  - **Code:** — (Nature publication; community reimplementations from the published architecture)
  - **Mechanism:** Scales the 2013 DQN architecture to 49 Atari games with identical hyperparameters per game. Keeps the reward clipping (-1/0/+1) and the frame skipping of the 2013 paper and adds the separate target network, updated every 10,000 gradient steps.
  - **Result:** Reaches more than 75% of a professional human tester's score on 29 of 49 games using a single architecture and hyperparameter set. Establishes the canonical Atari evaluation suite.
  - **Status:** Verified.

## A2. Maximization-bias correction — Double DQN

- **Deep Reinforcement Learning with Double Q-Learning** — van Hasselt, Guez & Silver (AAAI 2016).
  - **Source:** https://arxiv.org/abs/1509.06461
  - **Code:** — (no widely-known canonical repo)
  - **Mechanism:** Modifies the DQN target by decoupling action selection from action evaluation: y = r + γ * Q_target(s', argmax_a Q_online(s', a)). Selection uses the online network; evaluation uses the target network.
  - **Result:** Shows vanilla DQN systematically overestimates action values across Atari due to the max operator's positive bias on noisy estimates. Double DQN reduces overestimation and improves final scores across the suite without architectural changes.
  - **Status:** Verified.

## A3. Architecture refinement — Dueling networks

- **Dueling Network Architectures for Deep Reinforcement Learning** — Wang et al. (ICML 2016).
  - **Source:** https://arxiv.org/abs/1511.06581
  - **Code:** — (no widely-known canonical repo from the paper)
  - **Mechanism:** Splits the Q-network into two streams after a shared CNN trunk: a scalar state-value V(s) and a per-action advantage A(s,a). Recombines via Q(s,a) = V(s) + (A(s,a) - mean_a A(s,a)) for identifiability.
  - **Result:** Scores higher than the single-stream Double DQN of van Hasselt et al. on 46 of 57 Atari games. Particularly helpful in states where action choice has small effect on outcome (sparse reward / many similar actions).
  - **Status:** Verified.

## A4. Replay-sampling refinement — Prioritized Experience Replay

- **Prioritized Experience Replay** — Schaul, Quan, Antonoglou & Silver (ICLR 2016).
  - **Source:** https://arxiv.org/abs/1511.05952
  - **Code:** — (no widely-known canonical repo from the paper; implemented in Dopamine and Stable-Baselines3)
  - **Mechanism:** Replaces uniform replay sampling by sampling with probability proportional to |TD error|^α. Two variants: proportional (using TD-error directly with a sum-tree data structure) and rank-based (using rank in a sorted heap). Importance-sampling weights w_i ∝ (1/(N · P(i)))^β correct the resulting gradient bias.
  - **Result:** Achieves state-of-the-art on the Atari suite at the time. Demonstrates that sampling transitions where the agent is most wrong learns faster than uniform sampling. Establishes the prioritized replay subroutine reused in Rainbow and Ape-X.
  - **Status:** Verified.
