# Research Plan: Decision-Aware Model Learning for Reinforcement Learning

Build a curated, primary-source-grounded dossier covering decision-aware
model-based RL — methods that learn dynamics models targeted at the
downstream control task (planning loss, value-aware loss, value equivalence)
rather than maximum-likelihood prediction of next states. Scope: ~12-18
papers across 5 sub-areas, intended to feed the Decision-Aware worksheet
in `evidence_matrix.md` and ground the late-curriculum weeks on MuZero,
VAML, and value-equivalence methods.

## Sub-areas

- A1. Value-prediction networks & end-to-end planning architectures
  - Source types: NeurIPS / ICLR conference proceedings, arXiv
  - Notes: Value Prediction Network (Oh, Singh & Lee 2017) and TreeQN /
    ATreeC (Farquhar et al. 2018). Differentiable tree search over an
    abstract latent transition; the model's outputs are values and rewards,
    not full next-state observations. Predecessors to MuZero.

- A2. Value-aware loss functions for model-based RL (VAML lineage)
  - Source types: AISTATS / NeurIPS / ICLR conference proceedings, arXiv
  - Notes: VAML (Farahmand, Barreto & Nikovski 2017), Iterative VAML
    (Farahmand 2018), VaGraM (Voelcker et al. 2022). Reweight the
    transition-model loss by the value function's local sensitivity so the
    model focuses capacity on transitions that matter for the value.

- A3. Value-equivalence theory
  - Source types: NeurIPS / JMLR / arXiv preprints
  - Notes: Grimm, Barreto, Singh & Silver 2020 (origin), Grimm et al. 2021
    follow-up on proper value equivalence. Defines the set of models that
    induce identical Bellman backups for a chosen policy/value class;
    the authors offer it as an explanation of why MuZero can plan with a
    model that ignores much of the true environment. MuZero's learned model is
    not accurate enough to evaluate policies far from its own data (He et al.,
    arXiv:2306.00840).

- A4. Search + learned models in practice (MuZero family)
  - Source types: Nature / NeurIPS / ICLR conference proceedings, arXiv,
    DeepMind technical reports
  - Notes: MuZero (Schrittwieser et al. 2020), EfficientZero (Ye et al.
    2021), Sampled MuZero (Hubert et al. 2021), Stochastic MuZero, MuZero
    Unplugged. MCTS over a learned latent model trained on reward + value
    + policy targets. Strong empirical results on Atari + board games.

- A5. Decision-aware vs maximum-likelihood model learning (analysis)
  - Source types: NeurIPS / ICML / ICLR conference proceedings, arXiv
  - Notes: Talvitie 2014/2017 on model-based RL with imperfect models;
    Lambert et al. 2020 "objective mismatch"; Voelcker et al. 2024 survey
    on decision-aware model learning. Articulates *why* MLE-trained models
    can degrade downstream policy quality even when held-out prediction
    accuracy is high.

## Out-of-scope

- **Maximum-likelihood / MBPO-style model-based RL** — Pure
  next-state-prediction Dyna-style methods (PETS, MBPO, Dreamer, World
  Models). Adjacent but methodologically distinct; covered in
  `07_model_based_rl/`. Decision-aware reframes the model objective.
- **Hand-crafted-model planning (MPC) without learning the dynamics** —
  Covered in `04_linear_mpc/` and `05_nonlinear_mpc/`. Decision-aware is
  about *learning* the model, not engineering it.
- **MPC-RL hybrids** — Methods that blend learned policies with rollout
  optimization but do not target the dynamics-model loss specifically
  (e.g., MPC-fallback for safety) live in `08_mpc_rl_hybrids/`.
- **Tabular DP / DQN family** — Foundational model-free literature in
  `01_tabular_dp/` and `02_dqn_family/`. Cited here only where MuZero
  reuses their value-prediction substrate.
- **Pure POMDP belief-state world models** — Belief-state filtering and
  variational world models (Dreamer line) emphasize representation
  learning under partial observability; touched only where the model is
  trained value-aware (i.e., Dreamer is mostly out-of-scope).
- **Multi-agent search-with-learned-model variants** — AlphaZero / AlphaGo
  precede MuZero but use the *true* simulator, not a learned dynamics
  model; cited for context but not in primary scope.
- **Offline / fully-batch MuZero variants** — MuZero Unplugged and
  follow-ups are mentioned for completeness but offline-RL methodology
  belongs to a different research plan (sample-reuse + conservatism
  rather than decision-aware loss design).

## Claim family taxonomy

- `foundation_value_aware` — Foundational papers that introduce the
  decision-aware idea: value-aware loss (Farahmand 2017), iterative VAML
  (Farahmand 2018), value-equivalence (Grimm 2020).
- `algorithm_muzero` — MuZero and its direct descendants: original MuZero,
  EfficientZero, Sampled MuZero, Stochastic MuZero. End-to-end
  reward + value + policy targets with MCTS.
- `algorithm_abstract_model` — Differentiable planning architectures that
  predate or parallel MuZero: Value Prediction Network, TreeQN, ATreeC,
  Predictron. The model outputs values rather than observations.
- `algorithm_value_gradient` — VaGraM and related methods that reweight
  the model loss by the value-function gradient. Direct descendants of
  VAML in the deep-RL regime.
- `theory_equivalence` — Theoretical analyses of when two models induce
  identical planning behavior (value equivalence, proper value
  equivalence, approximate value equivalence).
- `analysis_objective_mismatch` — Analyses and surveys that quantify the
  gap between MLE and decision-aware model learning: Talvitie's
  hallucinated-replay, Lambert et al. objective mismatch, Voelcker survey.
- `pedagogy` — Survey papers, tutorials, and reference implementations.

## Known landmark papers

- `schrittwieser2020mastering` — MuZero (Nature 2020). Combines MCTS with
  a learned latent model trained on reward + value + policy targets;
  matches AlphaZero on board games and state-of-the-art on Atari.
- `farahmand2017value` — VAML (AISTATS 2017). Introduces the value-aware
  loss function: weight the transition-model loss by the value function's
  variation so the model focuses on decision-relevant transitions.
- `farahmand2018iterative` — Iterative VAML (NeurIPS 2018). Extends VAML
  to iterative policy improvement; uses the value function from the
  previous iteration to weight model fitting.
- `grimm2020value` — Value Equivalence Principle (NeurIPS 2020).
  Characterizes the equivalence class of models that produce identical
  Bellman backups over a chosen policy/value class.
- `voelcker2022vagram` — VaGraM (ICLR 2022). Value-gradient-weighted model
  loss; brings VAML to the deep-RL / continuous-control regime.
- `farquhar2018treeqn` — TreeQN / ATreeC (ICLR 2018). Differentiable
  tree-structured planning over a learned abstract transition; a Q-value
  network shaped as a planning rollout.
- `ye2021efficientzero` — EfficientZero (NeurIPS 2021). MuZero variant
  with sample-efficient extensions; first to exceed human Atari
  performance with limited data.
- `oh2017value` — Value Prediction Network (NeurIPS 2017). Predicts only
  future values and rewards along simulated rollouts, not full
  observations; the conceptual predecessor of MuZero.
