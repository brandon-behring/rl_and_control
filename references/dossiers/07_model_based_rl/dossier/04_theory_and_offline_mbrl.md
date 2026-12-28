# Model-Based RL — Theory, Offline MBRL, and Survey

Theoretical results that bound how much an MBRL agent can trust its learned
model (MBPO branched rollouts), the application of the same model-error
machinery to the offline setting where exploration is forbidden (MOPO,
MOReL), and the canonical survey that organizes the broader MBRL
landscape.

## D1. Branched-rollout policy optimization theory

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| When to Trust Your Model: Model-Based Policy Optimization | Janner, Fu, Zhang & Levine (2019) | NeurIPS 2019 | arXiv:1906.08253 | jannerm/mbpo | Mixes short k-step model rollouts that branch from states in the real replay buffer with longer-horizon SAC updates; analyzes how the rollout length k trades off model bias against the on-policy mismatch of the off-policy critic. | Gives lower bounds on the true return in terms of model error and policy shift; each keeps a 1/(1-γ)² term. With worst-case constants the best k is 0, and a second bound, with the error measured under the current policy, has its best k above 0 when that error is small enough. The branched-rollout heuristic rests on measured model generalization, not on the bound. |

## D2. Offline model-based RL

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| MOPO: Model-based Offline Policy Optimization | Yu, Thomas, Yu, Ermon, Zou, Levine, Finn & Ma (2020) | NeurIPS 2020 | arXiv:2005.13239 | tianheyu927/mopo | Trains an ensemble dynamics model on the offline dataset, then runs SAC on imagined rollouts whose rewards are penalised by an estimate of model uncertainty (ensemble disagreement) at each transition. | Establishes the "soft uncertainty penalty" template for offline MBRL: a policy is allowed to take a few risky actions through uncertain regions provided the penalised return remains favourable. |
| MOReL: Model-Based Offline Reinforcement Learning | Kidambi, Rajeswaran, Netrapalli & Joachims (2020) | NeurIPS 2020 | arXiv:2005.05951 | — | Constructs a Pessimistic MDP (P-MDP) by terminating into a low-reward absorbing state whenever the learned model's uncertainty exceeds a hard threshold, then runs a planning algorithm inside the P-MDP. | Proves that the return in the P-MDP is approximately a lower bound of the return in the real environment, for every policy, giving a minimax-optimal (up to log factors) offline-RL guarantee and motivating hard-threshold uncertainty handling as an alternative to MOPO's soft penalty. |

## D3. Survey

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Model-based Reinforcement Learning: A Survey | Moerland, Broekens, Plaat & Jonker (2023) | Foundations and Trends in Machine Learning 16(1), 1-118 | arXiv:2006.16712 | — | A 118-page integrative survey covering dynamics-model learning (stochasticity, uncertainty, partial observability, temporal abstraction) and planning-learning integration (where to start planning, budget allocation, planning style). | Provides the canonical decomposition of MBRL design choices used by subsequent papers to position their contributions; reference point for "what is MBRL" in the modern literature. |
