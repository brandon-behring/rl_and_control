# Decision-Aware — Objective Mismatch & MLE vs Decision-Aware Analyses

Analyses that quantify the gap between maximum-likelihood model
learning and downstream policy quality. The "objective mismatch"
framing — articulated by Lambert et al. 2020 and refined by Wei et al.
2023 — gives the motivation for value-aware, value-equivalent, and
MuZero-style decision-aware losses.

## E1. Imperfect-model robustness

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Self-Correcting Models for Model-Based Reinforcement Learning | Talvitie (2017) | AAAI 2017 | doi:10.1609/aaai.v31i1.10850 | — | Trains the dynamics model on its own multi-step rollouts (hallucinated replay) rather than only on real-environment transitions, so the model learns to recover from its own prediction errors. | Provides theoretical analysis of hallucinated-replay model regularization and shows that compounding-error catastrophic failure of MLE models on multi-step rollouts can be mitigated by training on the model's own samples. |

## E2. Objective-mismatch framing and synthesis

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Objective Mismatch in Model-based Reinforcement Learning | Lambert, Amos, Yadan & Calandra (2020) | L4DC 2020 / PMLR vol. 120 | arXiv:2002.04523 | — | Shows that lower model prediction error (NLL of next state) correlates only weakly and inconsistently with return (correlations of likelihood and reward from −0.06 to 0.59). The two can move in opposite directions: during training on cartpole grid data, reward peaks early and then falls while the validation loss still improves, and a model whose last layer was searched for low reward, with a penalty on any drop of the likelihood, gets reward 98 instead of 176 at a slightly higher likelihood (4.85 against 4.83). | Names and characterizes "objective mismatch" as the central pathology of MLE-trained MBRL: model accuracy is the wrong objective when the goal is control performance. |
| A Unified View on Solving Objective Mismatch in Model-Based Reinforcement Learning | Wei, Lambert, McDonald, Garcia & Calandra (2023) | TMLR (arXiv preprint) | arXiv:2310.06253 | — | Surveys and taxonomizes proposed solutions to objective mismatch (value-aware, distribution-aware, end-to-end-differentiable planning) into a unified framework. | Provides a taxonomy of decision-aware approaches — value-equivalence, value-aware loss, end-to-end backprop — and identifies open problems including stochasticity and exploration. |
