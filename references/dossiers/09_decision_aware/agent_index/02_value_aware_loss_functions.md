# Value-Aware Loss Functions — VAML lineage and VaGraM

Methods that replace or reweight the MLE transition-model loss with a
*value-aware* loss, so the model concentrates capacity on transitions
whose error matters for the value function. The Farahmand 2017 → 2018
→ Voelcker 2022 → Voelcker 2024 evolution.

## B1. Value-aware loss (VAML, IterVAML)

- **VAML** — Farahmand, Barreto & Nikovski (AISTATS 2017).
  - **Source:** https://proceedings.mlr.press/v54/farahmand17a.html
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Replaces MLE transition-model loss with one that penalizes prediction errors weighted by their effect on the Bellman backup of a chosen value-function class.
  - **Result:** Defines the first value-aware loss of this line (Joseph et al., ICRA 2013, 939-946, doi:10.1109/icra.2013.6630686, had already chosen models by the return they give); provides a finite-sample bound on the value-aware loss itself, not on the policy. For a policy bound the authors point to Ávila Pires and Szepesvári (2016). For the iterative variant, Theorem 2 of IterVAML (2018) bounds the loss of the learned policy by the model errors, and Theorem 3 turns this into a finite-sample bound.
  - **Status:** Unverified.

- **Iterative VAML (IterVAML)** — Farahmand (NeurIPS 2018).
  - **Source:** https://papers.nips.cc/paper/2018/hash/7a2347d96752880e3d58d72e9813cc14-Abstract.html
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Couples VAML to approximate value iteration: at iteration k, fit the model so that its expected next value under V_{k-1} matches the data (squared error of (P̂ − P)V_{k-1}), then re-plan to get V_k; eliminates VAML's sup over the value-function class.
  - **Result:** Simplifies the VAML optimization problem while preserving the decision-aware property; provides convergence and sample-complexity analysis for the iterated procedure.
  - **Status:** Unverified.

## B2. Value-gradient-weighted loss (VaGraM, λ-models)

- **VaGraM** — Voelcker, Liao, Garg & Farahmand (ICLR 2022).
  - **Source:** https://arxiv.org/abs/2204.01464
  - **Code:** https://github.com/pairlab/vagram
  - **Mechanism:** Weights each state dimension's squared prediction error by the squared partial derivative of the current value function in that dimension; assumes near-deterministic dynamics; avoids querying the value function at meaningless out-of-distribution model predictions.
  - **Result:** Brings VAML to deep continuous control as a drop-in for MBPO's MLE model. It helps with small networks and with distracting state dimensions, where the MLE model degrades quickly; in the revised runs it is on par with MBPO on HalfCheetah and Walker2d and unstable on Ant.
  - **Status:** Unverified.

- **λ-models** — Voelcker, Ahmadian, Abachi, Gilitschenski & Farahmand (2024).
  - **Source:** https://arxiv.org/abs/2306.17366
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Empirical-design study of decision-aware MBRL on continuous control; explores combinations of latent-vs-observation models, value-aware vs MLE loss, and MuZero-style joint losses to identify the load-bearing ingredients.
  - **Result:** Establishes that a latent (MuZero-style) model is essential to make decision-aware MBRL work in continuous control; characterizes a bias in MuZero's loss for stochastic environments with practical performance consequences.
  - **Status:** Unverified.
