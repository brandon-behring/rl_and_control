# MuZero Family — Search + Learned Latent Model

MCTS over a *learned* latent dynamics model jointly trained on reward,
value, and policy targets. The empirical apex of the decision-aware
research line.

## D1. The MuZero algorithm

- **MuZero** — Schrittwieser, Antonoglou, Hubert et al. (Nature 2020).
  - **Source:** https://arxiv.org/abs/1911.08265
  - **Code:** —
  - **Mechanism:** Combines AlphaZero-style MCTS with a learned latent dynamics model trained end-to-end on reward, value, and policy targets; no observation reconstruction. The model represents an MDP only through what's needed for value-based planning.
  - **Result:** Matches AlphaZero on Go, chess, shogi without the true simulator and achieves state-of-the-art performance on Atari. Establishes the joint reward+value+policy MCTS paradigm.
  - **Status:** Unverified.

## D2. Extensions for action spaces, stochasticity, and offline data

- **EfficientZero** — Ye, Liu, Kurutach, Abbeel & Gao (NeurIPS 2021).
  - **Source:** https://arxiv.org/abs/2111.00210
  - **Code:** —
  - **Mechanism:** MuZero variant with three key extensions: self-supervised consistency loss on latent representations (SimSiam-style), value-prefix prediction, and off-policy reanalyse with limited interactions.
  - **Result:** First model-based agent to exceed human-level Atari performance with only 100K interaction frames (approximately 2 hours of gameplay), per the paper's headline claim.
  - **Status:** Unverified.

- **Sampled MuZero** — Hubert, Schrittwieser, Antonoglou, Barekatain, Schmitt & Silver (ICML 2021).
  - **Source:** https://arxiv.org/abs/2104.06303
  - **Code:** —
  - **Mechanism:** Replaces full-action enumeration in MCTS with k policy-sampled actions; uses an importance-corrected empirical distribution at each search node.
  - **Result:** Extends MuZero to high-dimensional discrete and continuous action spaces (DeepMind Control humanoid, from state and pixels) without changing the rest of the MuZero architecture.
  - **Status:** Unverified.

- **Stochastic MuZero** — Antonoglou, Schrittwieser, Ozair, Hubert & Silver (ICLR 2022).
  - **Source:** https://openreview.net/forum?id=X6D9bAHhBQ1
  - **Code:** —
  - **Mechanism:** Factors transitions through afterstates: the latent model transitions deterministically from state to afterstate, then branches stochastically from afterstate to next state. Both arms trained to be value-equivalent.
  - **Result:** First value-equivalent learned-model planner that handles inherently stochastic dynamics. Matches MuZero on Go while exceeding state-of-the-art on 2048 and backgammon (where stochasticity matters), per the paper's reported results.
  - **Status:** Unverified.

- **MuZero Unplugged** — Schrittwieser, Hubert, Mandhane, Barekatain, Antonoglou & Silver (NeurIPS 2021).
  - **Source:** https://arxiv.org/abs/2104.06294
  - **Code:** —
  - **Mechanism:** Unifies online MuZero with Reanalyse — a model-based policy/value improvement operator that recomputes training targets on stored data using the current learned model. Same algorithm spans offline-only to fully online.
  - **Result:** Establishes one MuZero algorithm that handles data budgets across orders of magnitude; sets state-of-the-art on the RL Unplugged offline benchmark and on Atari at the standard 200M-frame setting, per the paper.
  - **Status:** Unverified.
