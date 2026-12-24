# Decision-Aware — Value-Aware Loss Functions (VAML, IterVAML, VaGraM, λ-models)

Methods that replace or reweight the standard maximum-likelihood
transition-model loss with a *value-aware* loss so the learned model
concentrates capacity on transitions whose error matters for the value
function. The VAML lineage, from the original AISTATS 2017 paper through
its deep-RL descendant VaGraM and the latent-model λ-models follow-up.

## B1. Value-aware loss (VAML, IterVAML)

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Value-Aware Loss Function for Model-based Reinforcement Learning | Farahmand, Barreto & Nikovski (2017) | AISTATS 2017 | (no arXiv) | — | Replaces the MLE transition-model loss with one that penalizes prediction errors weighted by their effect on the Bellman backup of a chosen value-function class. | Defines VAML, the first value-aware loss of this line (Joseph et al., ICRA 2013, doi:10.1109/icra.2013.6630686, had already chosen models by the return they give), and proves a finite-sample bound on the value-aware loss itself, not on the policy. For a policy bound the authors point to Ávila Pires and Szepesvári (2016). For the iterative variant, Theorem 2 of IterVAML (2018) bounds the loss of the learned policy by the model errors, and Theorem 3 turns this into a finite-sample bound. |
| Iterative Value-Aware Model Learning | Farahmand (2018) | NeurIPS 2018 | (no arXiv) | — | Couples VAML to approximate value iteration: at each iteration, fit the model so that its expected next value under the previous value estimate matches the data (squared error of (P̂ − P)V_{k−1}), then re-plan. | Derives IterVAML, replacing VAML's sup over a value-function class with a single value function at each iteration — yields a simpler optimization while preserving the decision-aware property. |

## B2. Value-gradient-weighted loss (VaGraM, λ-models)

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Value Gradient weighted Model-Based Reinforcement Learning | Voelcker, Liao, Garg & Farahmand (2022) | ICLR 2022 | arXiv:2204.01464 | pairlab/vagram | Weights each state dimension's squared prediction error by the squared partial derivative of the current value function in that dimension; assumes near-deterministic dynamics. | Brings VAML to deep continuous control. It helps with small networks and with distracting state dimensions, where the MLE model degrades quickly; in the revised runs it is on par with MBPO on HalfCheetah and Walker2d and unstable on Ant. |
| λ-models: Effective Decision-Aware Reinforcement Learning with Latent Models | Voelcker, Ahmadian, Abachi, Gilitschenski & Farahmand (2024) | arXiv preprint | arXiv:2306.17366 | — | Studies the algorithmic ingredients that make decision-aware MBRL effective on continuous control; shows that a latent (MuZero-style) model is essential and characterizes the bias of MuZero's loss in stochastic environments. | Empirical-design study of decision-aware MBRL: identifies the latent-model substrate as load-bearing and shows MuZero's loss is biased in stochastic environments with practical performance consequences. |
