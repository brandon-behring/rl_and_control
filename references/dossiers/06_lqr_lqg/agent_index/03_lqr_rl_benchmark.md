# LQR as the Reinforcement Learning Benchmark (Recht / Dean / Fazel)

The 2017-2022 wave reframing LQR with unknown dynamics as the canonical
RL benchmark for continuous control. The papers here establish upper
bounds (sample complexity of model-based and policy-gradient methods),
the surprising efficiency of certainty equivalence, and matching lower
bounds showing where LQR is provably hard.

## C1. Survey and framing

- **A Tour of Reinforcement Learning: The View from Continuous Control** — Recht (Annual Review of Control, Robotics, and Autonomous Systems 2019).
  - **Source:** https://arxiv.org/abs/1806.09460
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Survey of RL through the optimization-and-control lens, with LQR as the recurring case study against which model-based, policy-search, and approximate-DP methods are compared.
  - **Result:** Establishes LQR with unknown dynamics as the canonical RL benchmark for continuous control; frames competing paradigms in a single optimization-theoretic vocabulary.
  - **Status:** Unverified.

## C2. Sample complexity — model-based LQR

- **On the Sample Complexity of the Linear Quadratic Regulator** — Dean, Mania, Matni, Recht & Tu (FoCM 2020).
  - **Source:** https://arxiv.org/abs/1710.01688
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Coarse-ID control template — (1) estimate (A, B) by least-squares system identification from independent rollouts; (2) bound the model error via random-matrix tools; (3) design a robust controller via system level synthesis using both the model and its error bound.
  - **Result:** Finite-sample suboptimality bound for LQR with unknown dynamics, from N independent rollouts of which the analysis uses one data point each. Fiechter (COLT 1997) had shown that discounted LQR is PAC-learnable, under a stronger assumption (contractive closed loop); the architectural template later sample-complexity papers refine.
  - **Status:** Unverified.

- **Certainty Equivalence is Efficient for Linear Quadratic Control** — Mania, Tu & Recht (NeurIPS 2019).
  - **Source:** https://arxiv.org/abs/1902.07826
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Analyze the certainty-equivalent controller — fit (A, B) by least squares, then plug into LQR as if the model were exact — on the true system; perturbation analysis of the Riccati solution under model error.
  - **Result:** The sub-optimality gap between the certainty-equivalent controller and the optimal LQR controller scales as the square of the parameter estimation error (fully and partially observed settings); the gap of the robust design of Dean et al. is linear in the error.
  - **Status:** Unverified.

## C3. Policy gradient and policy evaluation on LQR

- **Global Convergence of Policy Gradient Methods for the Linear Quadratic Regulator** — Fazel, Ge, Kakade & Mesbahi (ICML 2018).
  - **Source:** https://arxiv.org/abs/1801.05039
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Treat the LQR cost J(K) as a function of the static feedback gain K (a non-convex landscape); analyze gradient, natural-gradient, and Gauss-Newton policy iteration directly on J(K).
  - **Result:** The LQR cost satisfies a gradient-domination (Polyak-Łojasiewicz-type) condition over the set of stabilizing K; policy gradient converges globally to the optimal K with polynomial sample complexity in the problem-dependent quantities (abstract claim). Linear rate of convergence (Theorem 7). First global-convergence proof for a policy-search method on a non-convex continuous-control problem.
  - **Status:** Unverified.

- **Least-Squares Temporal Difference Learning for the Linear Quadratic Regulator** — Tu & Recht (ICML 2018).
  - **Source:** https://arxiv.org/abs/1712.08642
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Finite-time analysis of the LSTD estimator for policy evaluation under a fixed linear feedback K on LQR; characterizes concentration of the empirical covariance matrix along a fast-mixing trajectory.
  - **Result:** First non-asymptotic sample-complexity result for policy evaluation in the continuous-state LQR setting; isolates the role of mixing time in policy-evaluation rates.
  - **Status:** Unverified.

## C4. Lower bounds — when LQR is provably hard

- **Learning to Control Linear Systems can be Hard** — Tsiamis, Ziemann, Morari, Matni & Pappas (COLT 2022).
  - **Source:** https://arxiv.org/abs/2205.14035
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Minimax lower-bound construction (via Fano / Le Cam) for two LQR learning benchmarks — sample complexity of stabilization and regret of online LQR; constructs adversarial classes of under-actuated or weakly-coupled linear systems.
  - **Result:** There exist non-trivial classes of linear systems for which the sample complexity of stabilization and the regret of online LQR scale exponentially with the state dimension n, independent of the learning algorithm. The counterpoint to the polynomial upper bounds in C2/C3.
  - **Status:** Unverified.
