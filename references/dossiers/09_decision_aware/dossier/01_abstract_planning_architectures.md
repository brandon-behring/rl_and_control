# Decision-Aware — Abstract Planning Architectures (VPN, Predictron, TreeQN)

The pre-MuZero line of work that trains neural networks shaped as
differentiable planning rollouts over a learned *abstract* latent
transition, with outputs that are values and rewards rather than full
next-state observations. The conceptual predecessors of MuZero.

## A1. Predicting values along simulated rollouts

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Value Prediction Network | Oh, Singh & Lee (2017) | NeurIPS 2017 | arXiv:1707.03497 | — | Trains a network whose forward pass simulates k-step rollouts in an abstract latent state, with per-step outputs for reward and bootstrapped value rather than observation reconstruction. | First demonstration that an end-to-end value-prediction architecture (no observation-prediction loss) can outperform model-free baselines on stochastic and partially observable domains. |
| The Predictron: End-To-End Learning and Planning | Silver, van Hasselt, Hessel, Schaul, Guez, Harley, Dulac-Arnold, Reichert, Rabinowitz, Barreto & Degris (2017) | ICML 2017 | arXiv:1612.08810 | — | Defines a fully abstract latent Markov reward process unrolled for k planning steps; trains the rolled-out value accumulator end-to-end to approximate the true value function. | Introduces the concept of a "fully abstract model" — the latent transition has no obligation to predict observations or even resemble the real dynamics, only to make planning at multiple depths produce consistent value estimates. |

## A2. Differentiable tree-structured planning

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| TreeQN and ATreeC: Differentiable Tree-Structured Models for Deep Reinforcement Learning | Farquhar, Rocktäschel, Igl & Whiteson (2018) | ICLR 2018 | arXiv:1710.11417 | — | Embeds a differentiable lookahead tree inside the Q-network; the network internally simulates depth-d rollouts over a learned abstract transition and aggregates leaf values via the Bellman backup. | Demonstrates that planning structure can be *built into* a value network as inductive bias: TreeQN is a Q-network architecturally constrained to behave like a tree-search policy, ATreeC is its actor-critic counterpart. |
