# Decision-Aware — Value-Aware Loss Functions (VAML, IterVAML, VaGraM, λ-models)

Methods that replace or reweight the standard maximum-likelihood
transition-model loss with a *value-aware* loss so the learned model
concentrates capacity on transitions whose error matters for the value
function. The VAML lineage, from the original AISTATS 2017 paper through
its deep-RL descendant VaGraM and the latent-model λ-models follow-up.

## B1. Value-aware loss (VAML, IterVAML)

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Value-Aware Loss Function for Model-based Reinforcement Learning | Farahmand, Barreto & Nikovski (2017) | AISTATS 2017 | (no arXiv) | — | Replaces the MLE transition-model loss with one that penalizes prediction errors weighted by their effect on the Bellman backup of a chosen value-function class. | Defines VAML — the founding decision-aware loss — and proves a finite-sample bound on the resulting policy's suboptimality in terms of value-aware (rather than KL-divergence) model error. |
| Iterative Value-Aware Model Learning | Farahmand (2018) | NeurIPS 2018 | (no arXiv) | — | Couples VAML to approximate value iteration: at each iteration, fit the model using a value-weighted loss based on the previous iteration's value estimate, then re-plan. | Derives IterVAML, replacing VAML's sup over a value-function class with a single value function at each iteration — yields a simpler optimization while preserving the decision-aware property. |

## B2. Value-gradient-weighted loss (VaGraM, λ-models)

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Value Gradient weighted Model-Based Reinforcement Learning | Voelcker, Liao, Garg & Farahmand (2022) | ICLR 2022 | arXiv:2204.01464 | pairlab/vagram | Rescales the model-prediction MSE loss by the local gradient norm of the current value function, so transitions in high-value-sensitivity regions dominate the loss. | Brings VAML to deep continuous control: replaces MBPO's MLE model with the value-gradient-weighted variant; performance remains stable as model capacity shrinks where MLE rapidly degrades. |
| λ-models: Effective Decision-Aware Reinforcement Learning with Latent Models | Voelcker, Ahmadian, Abachi, Gilitschenski & Farahmand (2024) | arXiv preprint | arXiv:2306.17366 | — | Studies the algorithmic ingredients that make decision-aware MBRL effective on continuous control; shows that a latent (MuZero-style) model is essential and characterizes the bias of MuZero's loss in stochastic environments. | Empirical-design study of decision-aware MBRL: identifies the latent-model substrate as load-bearing and shows MuZero's loss is biased in stochastic environments with practical performance consequences. |
