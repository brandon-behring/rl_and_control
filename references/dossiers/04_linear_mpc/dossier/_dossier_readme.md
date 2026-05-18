# Dossier — Linear MPC with QP Solvers (OSQP, qpOASES, HPIPM)

Compiled: 2026-05-17
Source ledger: [`../bib_ledger.yml`](../bib_ledger.yml)
Research plan: [`../research_plan.md`](../research_plan.md)

## Stats

- Total entries: **18**
- Topic files: 4

## Entries per claim_family

| claim_family | count |
|---|---|
| foundation | 3 |
| solver | 6 |
| pedagogy | 3 |
| software | 4 |
| robust | 2 |

## Topic files

| File | Sub-sections | Entries |
|---|---|---|
| [`01_foundations_and_theory.md`](01_foundations_and_theory.md) | A1 Practitioner survey · A2 Explicit MPC · A3 Mayne 2014 survey · A4 Textbook canon | 6 |
| [`02_qp_solvers.md`](02_qp_solvers.md) | B1 OSQP (ADMM) · B2 qpOASES (active-set) · B3 Interior-point (HPIPM/PIQP/fast-MPC) · B4 CVXGEN code-gen | 6 |
| [`03_software_and_benchmarks.md`](03_software_and_benchmarks.md) | C1 Embedded frameworks (acados, do-mpc) · C2 Explicit-MPC toolbox (MPT3) · C3 QP benchmark | 4 |
| [`04_robust_and_tube_mpc.md`](04_robust_and_tube_mpc.md) | D1 Tube-MPC (Mayne-Seron-Rakovic) · D2 mRPI computation | 2 |

## Status note

All 18 entries are currently `status: unverified` in the ledger. The audit
phase (`/dossier-audit`, run in Phase D of the rl_and_control enrichment
plan) is responsible for WebFetch confirmation and the upgrade to
`status: verified`.

## Cross-pipeline notes

The dataset pipeline (sibling `dataset_ledger.yml` + `dataset_index/`)
is SPARSE for this topic — linear MPC is a pure-algorithm / solver
family and datasets aren't central. Only the QP-solver benchmark test
sets (Maros-Meszaros, mpc_qpbenchmark) appear in the dataset ledger.
This is intentional per the subagent brief, which explicitly warned to
accept few-to-zero dataset entries and not fabricate.
