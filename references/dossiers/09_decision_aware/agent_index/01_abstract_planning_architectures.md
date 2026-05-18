# Abstract Planning Architectures — VPN, Predictron, TreeQN

Pre-MuZero work that builds the planning loop *into* the value network
as an inductive bias: the forward pass is a differentiable k-step
rollout over a learned abstract latent transition, with outputs that
are values and rewards rather than observation reconstructions.

## A1. Value-prediction along simulated rollouts

- **Value Prediction Network (VPN)** — Oh, Singh & Lee (NeurIPS 2017).
  - **Source:** https://arxiv.org/abs/1707.03497
  - **Code:** —
  - **Mechanism:** Network whose forward pass simulates k-step rollouts in a learned abstract latent state, producing reward and value predictions at each step; no observation-prediction loss.
  - **Result:** First demonstration that an end-to-end value-prediction architecture (no observation reconstruction) can outperform model-free baselines on stochastic and partially-observed environments.
  - **Status:** Unverified.

- **The Predictron** — Silver, van Hasselt, Hessel, Schaul et al. (ICML 2017).
  - **Source:** https://arxiv.org/abs/1612.08810
  - **Code:** —
  - **Mechanism:** Defines a fully abstract latent Markov reward process unrolled for k planning steps; trains end-to-end so that the accumulated value at any depth approximates the true value function.
  - **Result:** Introduces the "fully abstract model" idea — the latent transition has no obligation to match real observations, only to make multi-depth value estimates consistent.
  - **Status:** Unverified.

## A2. Differentiable tree-structured planning

- **TreeQN / ATreeC** — Farquhar, Rocktäschel, Igl & Whiteson (ICLR 2018).
  - **Source:** https://arxiv.org/abs/1710.11417
  - **Code:** —
  - **Mechanism:** Embeds a differentiable lookahead tree inside the Q-network: the network internally rolls out depth-d planning over a learned abstract transition and aggregates leaf values via the Bellman backup.
  - **Result:** Demonstrates that planning structure can be built into a value network as architectural inductive bias; TreeQN is a Q-network that internally behaves like tree search.
  - **Status:** Unverified.
