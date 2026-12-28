# Foundations — REINFORCE, PG theorem, actor-critic, natural & deterministic PG

The mathematical origin of policy-gradient and actor-critic methods.
Modern deep-RL papers assume these results without re-deriving them.

## A1. The REINFORCE / score-function estimator

- **REINFORCE** — Williams (Machine Learning 1992).
  - **Source:** https://doi.org/10.1007/BF00992696
  - **Code:** — (no widely-known canonical repo)
  - **Mechanism:** For a stochastic-output network, adjust each parameter in the direction of `(R − b) · ∇θ log p(a; θ)`, where R is the realized return and b is an optional baseline. This is shown to be an unbiased estimator of the gradient of expected reinforcement.
  - **Result:** Defines the score-function ("likelihood-ratio") estimator that underlies all on-policy PG methods; introduces the baseline-subtraction variance-reduction trick.
  - **Status:** Verified.

## A2. Policy gradient theorem & actor-critic formalism

- **Policy Gradient Methods for Reinforcement Learning with Function Approximation** — Sutton, McAllester, Singh & Mansour (NIPS 1999, published 2000).
  - **Source:** https://papers.nips.cc/paper/1713-policy-gradient-methods-for-reinforcement-learning-with-function-approximation
  - **Code:** — (no widely-known canonical repo)
  - **Mechanism:** Parameterizes π_θ(a|s) directly, derives `∇θ J(θ) = E_{s∼d^π, a∼π}[∇θ log π(a|s) · Q^π(s,a)]`, and proves that a critic Q̂_w(s,a) preserves the unbiased gradient direction provided the critic's parameterization is "compatible" with the policy's (its gradient matches `∇θ log π`).
  - **Result:** Establishes the policy gradient theorem and the compatibility condition; foundational result every actor-critic paper builds on.
  - **Status:** Verified.

- **Actor-Critic Algorithms** — Konda & Tsitsiklis (NIPS 1999, published 2000).
  - **Source:** https://papers.nips.cc/paper/1786-actor-critic-algorithms
  - **Code:** — (no widely-known canonical repo)
  - **Mechanism:** Two-time-scale stochastic approximation: a fast TD-learning critic estimates the action-value function under the current policy while a slower actor adjusts policy parameters along the projected policy gradient.
  - **Result:** Asymptotic result for the average cost of a finite MDP: with a linear TD(1) critic whose features contain the components of ∇θ log πθ(a|s), and a slower actor, liminf of the gradient norm is 0 with probability one (Theorem 2); for a TD(α) critic, the liminf is at most ε, for every ε > 0, once α is close enough to 1 (Theorem 3).
  - **Status:** Verified.

## A3. Natural policy gradient

- **A Natural Policy Gradient** — Kakade (NIPS 2001).
  - **Source:** https://papers.nips.cc/paper/2073-a-natural-policy-gradient
  - **Code:** — (no widely-known canonical repo)
  - **Mechanism:** Preconditions the policy-gradient update by the inverse Fisher information matrix of the policy distribution, yielding a search direction invariant to policy reparameterization.
  - **Result:** Shows the natural PG direction is independent of policy parameterization and aligns with the greedy-improvement direction of approximate policy iteration; demonstrates large gains on simple MDPs and Tetris.
  - **Status:** Unverified.

- **Natural Actor-Critic** — Peters & Schaal (Neurocomputing 2008).
  - **Source:** https://doi.org/10.1016/j.neucom.2007.11.026
  - **Code:** — (no widely-known canonical repo)
  - **Mechanism:** Computes Kakade's natural policy gradient online by fitting a compatible-features critic via LSTD-Q; the critic returns both the value function and the natural policy gradient in a single regression.
  - **Result:** Shows that the original Actor-Critic and Bradtke's Linear Quadratic Q-Learning are natural actor-critic algorithms; compares with earlier methods and applies the method to an anthropomorphic robot arm.
  - **Status:** Unverified.

## A4. Deterministic policy gradient

- **Deterministic Policy Gradient Algorithms** — Silver, Lever, Heess, Degris, Wierstra & Riedmiller (ICML 2014).
  - **Source:** https://proceedings.mlr.press/v32/silver14.html
  - **Code:** — (no widely-known canonical repo)
  - **Mechanism:** For deterministic policies µ_θ(s), shows `∇θ J(θ) = E_{s∼d^µ}[∇θ µ(s) · ∇_a Q^µ(s,a)|_{a=µ(s)}]` — the gradient is the expected gradient of the Q-function w.r.t. the action, evaluated at the policy's action choice. Introduces an off-policy actor-critic that learns a deterministic target policy from an exploratory behavior policy.
  - **Result:** Defines the deterministic policy gradient theorem; shows DPG is the limit of the stochastic policy gradient as policy variance → 0 and that it can be estimated more sample-efficiently in high-dimensional action spaces (reported as outperforming stochastic counterparts on several benchmarks).
  - **Status:** Verified.
