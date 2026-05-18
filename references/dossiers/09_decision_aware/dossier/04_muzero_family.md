# Decision-Aware — MuZero Family (search + learned latent model)

MuZero and its descendants: agents that perform MCTS over a *learned*
latent dynamics model trained jointly to predict policy, value, and
reward targets (but not observations). The empirical apex of the
decision-aware research line and the dominant model-based deep-RL
substrate after 2020.

## D1. The MuZero algorithm

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model | Schrittwieser, Antonoglou, Hubert, Simonyan, Sifre, Schmitt, Guez, Lockhart, Hassabis, Graepel, Lillicrap & Silver (2020) | Nature 588, 604-609 | arXiv:1911.08265 | — | Combines AlphaZero-style MCTS with a learned latent dynamics model trained end-to-end on reward, value, and policy targets — no observation reconstruction. | Establishes the MuZero algorithm: a single agent matches AlphaZero on Go/chess/shogi (without the true simulator) and achieves state-of-the-art performance on Atari. |

## D2. Extensions for action spaces, stochasticity, and offline data

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Mastering Atari Games with Limited Data | Ye, Liu, Kurutach, Abbeel & Gao (2021) | NeurIPS 2021 | arXiv:2111.00210 | — | EfficientZero: a MuZero variant that adds self-supervised consistency on the latent representation, value-prefix prediction, and off-policy reanalyse with limited interactions. | First model-based agent to exceed human Atari performance with only 100K interaction frames (≈2 hours of gameplay). |
| Learning and Planning in Complex Action Spaces | Hubert, Schrittwieser, Antonoglou, Barekatain, Schmitt & Silver (2021) | ICML 2021 | arXiv:2104.06303 | — | Sampled MuZero: replaces full-action enumeration in MCTS with policy-sampled actions; uses an importance-corrected empirical distribution at each search node. | Extends MuZero to high-dimensional discrete and continuous action spaces (humanoid from state and pixels) without changing the rest of the architecture. |
| Planning in Stochastic Environments with a Learned Model | Antonoglou, Schrittwieser, Ozair, Hubert & Silver (2022) | ICLR 2022 | (no arXiv) | — | Stochastic MuZero: factors transitions through afterstates, so the latent model first transitions deterministically to an afterstate then branches stochastically — both branches trained to be value-equivalent. | First value-equivalent learned-model planner that handles inherently stochastic dynamics; matches MuZero on Go while exceeding state of the art on 2048 and backgammon. |
| Online and Offline Reinforcement Learning by Planning with a Learned Model | Schrittwieser, Hubert, Mandhane, Barekatain, Antonoglou & Silver (2021) | NeurIPS 2021 | arXiv:2104.06294 | — | MuZero Unplugged: unifies online MuZero with Reanalyse, a model-based policy/value improvement operator that recomputes training targets on stored data. | Establishes one MuZero algorithm that scales across data budgets from offline-only to fully online; sets state of the art on the RL Unplugged offline benchmark and Atari 200M. |
