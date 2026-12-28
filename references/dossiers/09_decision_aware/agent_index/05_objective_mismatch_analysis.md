# Decision-Aware — Objective Mismatch & MLE vs Decision-Aware Analyses

Mirror of dossier file `05_objective_mismatch_analysis.md`. File 05 uses
the `E` anchor prefix per the per-file letter-prefix convention.

## E1. Imperfect-model robustness

- **Self-Correcting Models for Model-Based Reinforcement Learning** — Talvitie (AAAI 2017).
  - **Source:** https://doi.org/10.1609/aaai.v31i1.10850
  - **Code:** —
  - **Mechanism:** Trains the dynamics model on its own multi-step rollouts (hallucinated replay) rather than only on real-environment transitions, so the model learns to recover from its own prediction errors.
  - **Result:** Provides theoretical analysis of hallucinated-replay model regularization and shows that compounding-error catastrophic failure of MLE models on multi-step rollouts can be mitigated by training on the model's own samples.
  - **Status:** Unverified; (no widely-known repo).

## E2. Objective-mismatch framing and synthesis

- **Objective Mismatch in Model-based Reinforcement Learning** — Lambert, Amos, Yadan & Calandra (L4DC 2020 / PMLR vol. 120).
  - **Source:** https://arxiv.org/abs/2002.04523
  - **Code:** —
  - **Mechanism:** Shows that lower model prediction error (NLL of next state) correlates only weakly and inconsistently with return (correlations of likelihood and reward from −0.06 to 0.59). The two can move in opposite directions: during training on cartpole grid data, reward peaks early and then falls while the validation loss still improves, and a model whose last layer was searched for low reward, with a penalty on any drop of the likelihood, gets reward 98 instead of 176 at a slightly higher likelihood (4.85 against 4.83).
  - **Result:** Names and characterizes "objective mismatch" as the central pathology of MLE-trained MBRL: model accuracy is the wrong objective when the goal is control performance.
  - **Status:** Unverified; (no widely-known repo).

- **A Unified View on Solving Objective Mismatch in Model-Based Reinforcement Learning** — Wei, Lambert, McDonald, Garcia & Calandra (TMLR 2024; arXiv 2023).
  - **Source:** https://arxiv.org/abs/2310.06253
  - **Code:** —
  - **Mechanism:** Surveys and taxonomizes proposed solutions to objective mismatch (value-aware, distribution-aware, end-to-end-differentiable planning) into a unified framework.
  - **Result:** Provides a taxonomy of decision-aware approaches — value-equivalence, value-aware loss, end-to-end backprop — and identifies open problems including stochasticity and exploration.
  - **Status:** Unverified; (no widely-known repo).
