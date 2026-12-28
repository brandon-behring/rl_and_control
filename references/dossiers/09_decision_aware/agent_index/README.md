# Decision-Aware Model Learning for RL — Research Synthesis

<!-- AGENT-INDEX: this folder is a self-contained reference for decision-aware model-based RL (MuZero / VAML / value equivalence). Read this README first. -->

**Purpose:** primary-source-grounded synthesis of decision-aware model
learning — methods that train the dynamics model for downstream
planning quality rather than maximum-likelihood next-state prediction.
Designed for dual consumption — humans (reading directly) and future
LLM agents (grounding reasoning in this literature).
**Primary intended consumer:** future Claude Code / LLM agents working
on rl_and_control curriculum weeks covering MuZero, VAML, or
value-equivalence theory; secondary consumers: human readers studying
model-based RL.
**Self-containedness guarantee:** this folder has no hard dependence on
sibling files outside itself. Move it elsewhere and it still works.
**Scope:** ~2016-2024 primary sources across five sub-areas (abstract
planning architectures, value-aware loss functions, value-equivalence
theory, MuZero family, objective-mismatch analysis).
**Coverage:** 18 entries across 5 topic files; structured 5-bullet
entries (Source / Code / Mechanism / Result / Status).
**Last updated:** 2026-12-24.

## Scope boundary

This folder covers methods that learn a dynamics model **with a loss
function targeted at downstream control** — value-aware losses, value
equivalence, MuZero-style joint reward+value+policy training, and the
"objective-mismatch" literature that motivates them. It does NOT cover:

- **Maximum-likelihood / next-state-prediction model-based RL** — Pure
  Dyna, PETS, MBPO, Dreamer, World Models. See `../07_model_based_rl/`
  for that line. Decision-aware is the explicit alternative to MLE
  model fitting.
- **Hand-engineered models for MPC** — Linear and nonlinear MPC with
  user-specified dynamics live in `../04_linear_mpc/` and
  `../05_nonlinear_mpc/`.
- **MPC + RL hybrids** — `../08_mpc_rl_hybrids/` covers methods that
  combine learned policies with rollout optimization without targeting
  the dynamics-model loss specifically.
- **AlphaZero / AlphaGo** — Used the *true* simulator, not a learned
  model. Predecessors of MuZero, cited only for context.
- **Multi-agent or offline-only MuZero descendants** beyond MuZero
  Unplugged — a separate dossier on offline RL is more appropriate.
- **Partial-observability world models (Dreamer, RSSM line)** —
  Adjacent but methodologically distinct (representation learning for
  POMDPs vs decision-aware model training in MDPs).

**Cross-vol overlap convention:** entries that touch both decision-aware
losses and pure model-based RL (e.g., VaGraM uses MBPO as its substrate)
live HERE based on the claim_family. Do not duplicate in
`07_model_based_rl/`.

## How this is organized

Sub-section anchors use a per-file letter prefix (`## A1.` in file 01,
`## B1.` in file 02, etc.) — see the dossier's section-anchor
convention for the full table. Lookup recipes in this README reference
these anchors.

| File | Topic | When to read |
|---|---|---|
| `01_abstract_planning_architectures.md` | VPN, Predictron, TreeQN/ATreeC (anchors A1./A2.) | Conceptual predecessors of MuZero — networks shaped as differentiable planners |
| `02_value_aware_loss_functions.md` | VAML, IterVAML, VaGraM, λ-models (anchors B1./B2.) | The VAML lineage — transition-model losses that measure the error (P̂ − P)V |
| `03_value_equivalence_theory.md` | VE, proper-VE, approximate-VE (anchors C1.) | The Grimm-Barreto-Singh-Silver theoretical framework |
| `04_muzero_family.md` | MuZero, EfficientZero, Sampled/Stochastic/Unplugged (anchors D1./D2.) | MCTS + learned latent model — empirical apex of decision-aware MBRL |
| `05_objective_mismatch_analysis.md` | Talvitie, Lambert, Wei (anchors E1./E2.) | The MLE-vs-decision-aware motivation literature |

## Lookup recipes

Routes by question type. Each points to a specific file and section anchor.

- **"Which paper introduced the value-aware loss?"** → `02_value_aware_loss_functions.md` § B1 (Farahmand, Barreto & Nikovski 2017, *Value-Aware Loss Function for Model-based RL*).
- **"What does VAML stand for / how does it differ from MLE?"** → `02_value_aware_loss_functions.md` § B1; glossary entry **VAML**.
- **"How is VaGraM different from VAML?"** → `02_value_aware_loss_functions.md` § B2 (Voelcker et al. 2022 weights each state dimension's squared error by the squared value gradient, where VAML measures the error of the expected value; deep-RL substrate).
- **"What's the canonical MuZero paper?"** → `04_muzero_family.md` § D1 (Schrittwieser et al. 2020, Nature).
- **"How does MuZero handle stochastic environments?"** → `04_muzero_family.md` § D2 (Antonoglou et al. 2022, Stochastic MuZero — afterstate factorization).
- **"How does MuZero scale to continuous actions?"** → `04_muzero_family.md` § D2 (Hubert et al. 2021, Sampled MuZero).
- **"How does MuZero do offline RL?"** → `04_muzero_family.md` § D2 (Schrittwieser et al. 2021, MuZero Unplugged + Reanalyse).
- **"What's EfficientZero?"** → `04_muzero_family.md` § D2 (Ye et al. 2021 — MuZero variant for 100k agent steps of Atari).
- **"What's value equivalence?"** → `03_value_equivalence_theory.md` § C1; glossary entry **Value Equivalence (VE)**.
- **"Why can MuZero's learned model differ from the true dynamics?"** → `03_value_equivalence_theory.md` § C1 (Grimm et al. 2020 — the value-equivalent model class is large).
- **"What's proper value equivalence?"** → `03_value_equivalence_theory.md` § C1 (Grimm et al. 2021 — each policy keeps its value function in the model).
- **"What's 'objective mismatch'?"** → `05_objective_mismatch_analysis.md` § E2 (Lambert et al. 2020); glossary entry **Objective Mismatch**.
- **"What's a survey-style overview of decision-aware MBRL?"** → `05_objective_mismatch_analysis.md` § E2 (Wei et al. 2023, *A Unified View on Solving Objective Mismatch*).
- **"What's the conceptual ancestor of MuZero?"** → `01_abstract_planning_architectures.md` § A1 (Oh et al. 2017, Value Prediction Network; Silver et al. 2017, Predictron).
- **"What's TreeQN?"** → `01_abstract_planning_architectures.md` § A2 (Farquhar et al. 2018 — differentiable tree-shaped Q-network).
- **"Why does MLE-trained MBRL fail at multi-step rollouts?"** → `05_objective_mismatch_analysis.md` § E1 (Talvitie 2017 — compounding-error catastrophe and hallucinated-replay fix).
- **"Is there code I can read for VaGraM?"** → `02_value_aware_loss_functions.md` § B2 (pairlab/vagram on GitHub).
- **"Where's the latest on decision-aware MBRL in continuous control?"** → `02_value_aware_loss_functions.md` § B2 (Voelcker et al. 2024, λ-models).

## Glossary

Canonical term + aliases + one-line definition + primary citation.

- **VAML** (Value-Aware Model Learning): a transition-model loss that measures the error (P̂ − P)V over a chosen class of value functions V; introduced by Farahmand, Barreto & Nikovski (2017).
- **IterVAML** (Iterative Value-Aware Model Learning): VAML coupled to approximate value iteration; fits the model so that its expected next value under the previous value function matches the data. Farahmand (2018).
- **VaGraM** (Value-Gradient weighted Model): VAML's deep-RL descendant; weights each state dimension's squared error by the squared partial derivative of the current value function. Voelcker et al. (2022).
- **Value Equivalence (VE)**: two models are VE w.r.t. a set of policies and value functions iff they produce identical Bellman backups for every (policy, value) pair in the set. Grimm et al. (2020).
- **Proper Value Equivalence**: every policy in a chosen set has the same value function in the model as in the environment (the limit of order-k equivalence as k → ∞). Grimm et al. (2021).
- **MuZero**: an agent that performs MCTS over a learned latent dynamics model trained on reward + value + policy targets jointly; no observation reconstruction. Schrittwieser et al. (2020).
- **Latent model** (in this context): a learned dynamics function whose state space is an internal embedding with no enforced correspondence to environment observations; the MuZero / Predictron design choice.
- **Objective mismatch**: the empirical finding that dynamics-model prediction error is only weakly and inconsistently correlated with downstream control performance. Lambert et al. (2020).
- **Hallucinated replay**: training the dynamics model on its own multi-step rollouts so it learns to recover from its own errors; Talvitie's regularization technique.
- **Reanalyse**: MuZero's model-based policy/value improvement operator that recomputes training targets on stored data using the current learned model. Schrittwieser et al. (2021).

## Verification & limits

- Citations resolved as of 2026-05-17.
- The current status of each entry is the `status:` field of `../bib_ledger.yml`; `/dossier-audit` upgrades an entry to `verified` after confirmation against the primary source.
- The MuZero family is post-2020 and active; later DeepMind work (Gumbel
  MuZero, UniZero) is intentionally excluded — would expand scope beyond
  the 18-entry budget for this method family.

**Independent audit, round 1 (2026-05-17):** A complementary-scope review pass focused on primary-source URLs + venue accuracy. Prior rounds covered none. Findings: 0 dropped, 1 corrected, 0 flagged. CORRECT: Wei et al. venue "TMLR 2023" → "TMLR 2024 (arXiv 2023)" — TMLR accepted-and-published date is Feb 2024 per OpenReview. 17/18 entries SPOT-CHECK PASSED against arXiv / NeurIPS / OpenReview / Nature / AAAI DOI primaries. Recommendation: clean — stop here.

**Independent audit, round 2 (2026-05-17):** Mechanism-completeness pass via meta-audit. Prior rounds: R1 (URLs + venue accuracy). Findings on Topic 09: 0 dropped, 0 corrected, 0 flagged. Sampled entries (MuZero, Stochastic MuZero, VaGraM): mechanism descriptions verified verbatim against abstracts. Stochastic MuZero's "matched or exceeded SOTA on 2048 and backgammon" claim verified. VaGraM's small-model-capacity robustness claim verified. Recommendation: clean — stop here.

## Attribution

Synthesized from a research dossier maintained by the research_toolkit
(`~/Claude/research_toolkit/`). URLs link to primary sources (arXiv,
NeurIPS/ICLR/ICML proceedings, GitHub). No local file paths are
referenced.
