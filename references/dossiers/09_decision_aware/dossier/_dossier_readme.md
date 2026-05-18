# Dossier — Decision-Aware Model Learning for RL

Compiled: 2026-05-17
Source ledger: [`../bib_ledger.yml`](../bib_ledger.yml)
Research plan: [`../research_plan.md`](../research_plan.md)

## Stats

- Total entries: **18**
- Topic files: 5

## Entries per claim_family

| claim_family | count |
|---|---|
| algorithm_abstract_model | 3 |
| foundation_value_aware | 2 |
| algorithm_value_gradient | 2 |
| theory_equivalence | 3 |
| algorithm_muzero | 5 |
| analysis_objective_mismatch | 3 |

## Topic files

| File | Sub-sections | Entries |
|---|---|---|
| [`01_abstract_planning_architectures.md`](01_abstract_planning_architectures.md) | A1 Value-prediction rollouts (VPN, Predictron) · A2 Differentiable tree-search (TreeQN/ATreeC) | 3 |
| [`02_value_aware_loss_functions.md`](02_value_aware_loss_functions.md) | B1 VAML / IterVAML · B2 VaGraM / λ-models | 4 |
| [`03_value_equivalence_theory.md`](03_value_equivalence_theory.md) | C1 VE / proper-VE / approximate-VE | 3 |
| [`04_muzero_family.md`](04_muzero_family.md) | D1 MuZero · D2 EfficientZero / Sampled / Stochastic / Unplugged | 5 |
| [`05_objective_mismatch_analysis.md`](05_objective_mismatch_analysis.md) | E1 Imperfect-model robustness · E2 Objective-mismatch framing | 3 |

## Status note

All 18 entries are currently `status: unverified` in the ledger. The
audit phase (`/dossier-audit`, run in Phase D of the rl_and_control
enrichment plan) is responsible for WebFetch confirmation and the
upgrade to `status: verified`.
