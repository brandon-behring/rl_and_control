# LQR/LQG — LQR as RL Benchmark (Recht / Dean / Fazel)

The 2017-2022 wave of papers reframing LQR with unknown dynamics as the
canonical benchmark for reinforcement learning, sample complexity, and
policy gradient. The unifying claim: LQR is simple enough to admit
closed-form optimal control, and it still shows several difficulties of
learning to control: model error, stability of the true closed loop, and a
cost that is not convex in the gain. Exploration is easier than in general
reinforcement learning, because the dynamics can be learned from anywhere in
the state space (Dean et al.).

## C1. Survey and framing

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| A Tour of Reinforcement Learning: The View from Continuous Control | Recht (2019) | Annual Review of Control, Robotics, and Autonomous Systems 2, 253-279 | arXiv:1806.09460 | — | Survey of RL from the continuous-control optimization perspective; uses LQR with unknown dynamics as the recurring case study to compare model-based, policy-search, and approximate-DP methods. | Establishes LQR as the canonical RL benchmark for continuous control and frames competing solution paradigms in a single optimization-theoretic vocabulary. |

## C2. Sample complexity of model-based LQR

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| On the Sample Complexity of the Linear Quadratic Regulator | Dean, Mania, Matni, Recht & Tu (2020) | Foundations of Computational Mathematics 20, 633-679 | arXiv:1710.01688 | — | Coarse-ID control: estimate dynamics by least-squares system identification, characterize the error via random-matrix tools, then design a robust controller via system level synthesis. | Finite-sample suboptimality bound for LQR with unknown dynamics from independent rollouts; provides the architectural template for sample-complexity analyses of learning-to-control. |
| Certainty Equivalence is Efficient for Linear Quadratic Control | Mania, Tu & Recht (2019) | NeurIPS 2019 | arXiv:1902.07826 | — | Analyzes the certainty-equivalent controller (plug an LSE-fit model into LQR) on the true system and proves the suboptimality gap scales as the square of the parameter error. | Demonstrates that certainty equivalence achieves a fast rate: the cost gap is quadratic in the model error, against linear for the robust design of Dean et al., which tolerates larger model errors. |

## C3. Policy gradient on LQR

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Global Convergence of Policy Gradient Methods for the Linear Quadratic Regulator | Fazel, Ge, Kakade & Mesbahi (2018) | ICML 2018 (PMLR 80, 1467-1476) | arXiv:1801.05039 | — | Analyzes gradient, natural-gradient, and Gauss-Newton policy iteration on the (non-convex) LQR cost landscape parameterized by the static feedback gain K. | Proves the LQR cost satisfies a gradient-domination property; policy gradient converges globally to the optimal stabilizing K at a linear rate despite the non-convex objective. |
| Least-Squares Temporal Difference Learning for the Linear Quadratic Regulator | Tu & Recht (2018) | ICML 2018 (PMLR 80, 5005-5014) | arXiv:1712.08642 | — | Finite-time analysis of LSTD value-function estimation under a fixed linear policy on LQR. | First non-asymptotic sample-complexity result for policy evaluation in the LQR / continuous-state setting; isolates the role of mixing in policy-evaluation rates. |

## C4. Lower bounds — when LQR is provably hard

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Learning to Control Linear Systems can be Hard | Tsiamis, Ziemann, Morari, Matni & Pappas (2022) | COLT 2022 (PMLR 178, 3820-3857) | arXiv:2205.14035 | — | Minimax lower bounds for learning to stabilize and learning the LQR; constructs classes of linear systems with sample complexity exponential in the state dimension. | Counterpoint to the upper-bound papers — there exist non-trivial linear-system classes (under-actuated, weakly coupled) where the sample-complexity of stabilization and LQR regret blows up exponentially in n. |
