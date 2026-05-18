# DQN Family — Origin & Variance/Bias Corrections

The founding DQN papers and the first wave of algorithmic refinements
that fixed known issues in vanilla DQN: maximization bias in the bootstrap
target, advantage entanglement in the network architecture, and
inefficient uniform sampling from the replay buffer.

## A1. Origin DQN — deep value approximation on Atari pixels

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Playing Atari with Deep Reinforcement Learning | Mnih, Kavukcuoglu, Silver, Graves, Antonoglou, Wierstra & Riedmiller (2013) | NIPS Deep Learning Workshop 2013 / arXiv preprint | arXiv:1312.5602 | — | First demonstration of deep Q-learning from raw pixel observations on seven Atari 2600 games using a CNN to approximate the action-value function. | Introduces the experience replay buffer (decorrelates updates) and the target network (stabilizes bootstrap target) as the two key tricks that make off-policy deep value learning work. |
| Human-level control through deep reinforcement learning | Mnih et al. (2015) | Nature 518(7540), 529-533 | doi:10.1038/nature14236 | — | Scales the 2013 DQN architecture to 49 Atari 2600 games and demonstrates super-human performance on the majority, using identical hyperparameters across all games. | Establishes the 49-game Atari benchmark as the canonical eval suite for deep value-based RL; quantifies stability gains from periodic target-network updates. |

## A2. Maximization-bias correction — Double DQN

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Deep Reinforcement Learning with Double Q-Learning | van Hasselt, Guez & Silver (2016) | AAAI 2016 | arXiv:1509.06461 | — | Decouples action selection from action evaluation in the DQN target: the online network selects the argmax action, the target network evaluates its Q-value. | Shows that vanilla DQN systematically overestimates action values due to the max operator's positive bias, and that decoupled targets significantly reduce both overestimation and final performance gap. |

## A3. Architecture refinement — Dueling networks

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Dueling Network Architectures for Deep Reinforcement Learning | Wang, Schaul, Hessel, van Hasselt, Lanctot & de Freitas (2016) | ICML 2016 | arXiv:1511.06581 | — | Factors the Q-network into two streams that estimate state-value V(s) and advantage A(s,a) separately, then recombines them with an identifiability constraint. | Improves credit assignment in states where the choice of action has little effect on the outcome; competitive or better than DQN on 46 of 57 Atari games. |

## A4. Replay-sampling refinement — Prioritized Experience Replay

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Prioritized Experience Replay | Schaul, Quan, Antonoglou & Silver (2016) | ICLR 2016 | arXiv:1511.05952 | — | Replaces uniform sampling from the replay buffer with importance sampling weighted by absolute TD error, biasing learning toward transitions where the agent's value estimates are most wrong. | Demonstrates state-of-the-art on Atari with proportional and rank-based prioritization variants; introduces importance-sampling corrections to avoid biased gradient estimates. |
