# DQN Family — Distributional Returns, Exploration & Rainbow Integration

Two parallel research threads that came out of the DQN-family work plus
the integration paper that combined six DQN extensions into a single
agent and ablated each individually. The distributional thread learns
the full return distribution rather than its scalar expectation; the
exploration thread replaces epsilon-greedy with learned parameter-space
noise.

## B1. Distributional return learning

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| A Distributional Perspective on Reinforcement Learning | Bellemare, Dabney & Munos (2017) | ICML 2017 | arXiv:1707.06887 | — | Reformulates Q-learning to predict a categorical distribution Z(s,a) over returns rather than a scalar expectation E[Z(s,a)]; the algorithm is widely known as C51 from its 51-atom support. | Introduces the distributional Bellman operator and shows that learning the full distribution outperforms scalar Q-learning on Atari even when only the expectation is used at decision time. |
| Distributional Reinforcement Learning with Quantile Regression | Dabney, Rowland, Bellemare & Munos (2018) | AAAI 2018 | arXiv:1710.10044 | — | Replaces the fixed categorical support of C51 with a set of learned quantiles, trained via the Wasserstein-minimizing quantile-regression loss; published as QR-DQN. | Removes C51's dependence on a hand-chosen value-support range, simplifying hyperparameter selection while matching or exceeding C51 on the Atari-57 benchmark. |
| Implicit Quantile Networks for Distributional Reinforcement Learning | Dabney, Ostrovski, Silver & Munos (2018) | ICML 2018 | arXiv:1806.06923 | — | Replaces the finite quantile set of QR-DQN with an implicit network conditioned on a sampled quantile fraction tau ∈ U[0,1], enabling arbitrary-resolution return distributions. | Nearly matches Rainbow on Atari-57 without its other extensions, and shows how a single network can express distributions that decompose risk-sensitive control policies. |

## B2. Parameter-space exploration

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Noisy Networks for Exploration | Fortunato, Azar, Piot, Menick, Osband, Graves, Mnih, Munos, Hassabis, Pietquin, Blundell & Legg (2018) | ICLR 2018 | arXiv:1706.10295 | — | Adds learned Gaussian noise parameters to each weight of the Q-network's fully-connected layers; the perturbation strength is itself learned via standard gradient descent. | Provides state-dependent exploration that adapts automatically across training, removing the need for an epsilon schedule; scores rise on many Atari games, but not on the hard-exploration ones. |

## B3. Rainbow — integration of six extensions

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Rainbow: Combining Improvements in Deep Reinforcement Learning | Hessel, Modayil, van Hasselt, Schaul, Ostrovski, Dabney, Horgan, Piot, Azar & Silver (2018) | AAAI 2018 | arXiv:1710.02298 | — | Integrates six DQN extensions — Double DQN, Dueling, Prioritized Replay, multi-step returns, C51 distributional, and NoisyNet — into a single agent and ablates each component. | Establishes Rainbow as the dominant value-based Atari baseline of the late 2010s; the per-component ablation isolates each extension's marginal contribution to median human-normalized score. |
