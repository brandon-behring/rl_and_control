# Policy Gradient & Actor-Critic — Foundations

The theoretical origin of policy-gradient and actor-critic methods: the
score-function REINFORCE estimator (Williams 1992), the policy gradient
theorem with function approximation (Sutton et al. 2000), the convergence
analysis of two-time-scale actor-critic (Konda & Tsitsiklis 2000), and the
natural-gradient reformulations that bridge to modern trust-region methods.

## A1. The REINFORCE / score-function estimator

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Simple Statistical Gradient-Following Algorithms for Connectionist Reinforcement Learning | Williams (1992) | Machine Learning 8(3-4), 229-256 | doi:10.1007/BF00992696 | — | Introduces a general class of associative reinforcement-learning algorithms for stochastic-unit networks that adjust weights along the gradient of expected reinforcement. | Defines the REINFORCE class of score-function estimators and proves they follow the gradient of expected return without explicit gradient estimation or trajectory storage. |

## A2. Policy gradient theorem & actor-critic formalism

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Policy Gradient Methods for Reinforcement Learning with Function Approximation | Sutton, McAllester, Singh & Mansour (2000) | NIPS 1999 (Advances in Neural Information Processing Systems 12) | (no arXiv) | — | Parameterizes the policy directly with a function approximator and derives an unbiased gradient of expected return that uses an approximate action-value or advantage function. | States and proves the policy gradient theorem; establishes the compatibility condition under which a critic preserves the unbiased gradient direction. |
| Actor-Critic Algorithms | Konda & Tsitsiklis (2000) | NIPS 1999 (Advances in Neural Information Processing Systems 12) | (no arXiv) | — | Analyzes a two-time-scale actor-critic in which the critic does TD-style policy evaluation while the actor adjusts policy parameters along the projected policy gradient. | Asymptotic result for the average cost of a finite MDP: with a linear TD(1) critic whose features contain the components of ∇θ log πθ(a\|s), and a slower actor, liminf of the gradient norm is 0 with probability one. |

## A3. Natural policy gradient

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| A Natural Policy Gradient | Kakade (2001) | NIPS 2001 (Advances in Neural Information Processing Systems 14) | (no arXiv) | — | Replaces the Euclidean policy-parameter gradient with the natural gradient — preconditioned by the Fisher information matrix of the policy distribution. | Shows the natural policy gradient direction is independent of policy parameterization and moves toward the greedy-improvement direction of approximate policy iteration. |
| Natural Actor-Critic | Peters & Schaal (2008) | Neurocomputing 71(7-9), 1180-1190 | doi:10.1016/j.neucom.2007.11.026 | — | Combines Kakade's natural policy gradient with a compatible-features critic, learning both via least-squares TD on the same set of basis functions. | Shows that the original Actor-Critic and Bradtke's Linear Quadratic Q-Learning are natural actor-critic algorithms, and applies the method to an anthropomorphic robot arm. |

## A4. Deterministic policy gradient

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Deterministic Policy Gradient Algorithms | Silver, Lever, Heess, Degris, Wierstra & Riedmiller (2014) | ICML 2014 | (no arXiv) | — | Derives the policy gradient for a deterministic policy as the expected gradient of the action-value function, contrasted with the stochastic-policy score-function gradient. | Establishes the deterministic-policy-gradient theorem and shows it can be estimated more sample-efficiently than the stochastic counterpart, especially in high-dimensional action spaces; off-policy actor-critic variant introduced. |
