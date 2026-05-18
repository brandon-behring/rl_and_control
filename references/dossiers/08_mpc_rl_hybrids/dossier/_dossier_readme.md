# Dossier — MPC + RL Hybrids

Compiled: 2026-05-17
Source ledger: [`../bib_ledger.yml`](../bib_ledger.yml)
Research plan: [`../research_plan.md`](../research_plan.md)

## Stats

- Total entries: **19**
- Topic files: 5

## Entries per claim_family

| claim_family | count |
|---|---|
| rl_tuned_mpc | 4 |
| td_mpc | 5 |
| diff_mpc | 3 |
| safe_rl_mpc | 2 |
| theory_bridge | 5 |

## Topic files

| File | Sub-sections | Entries |
|---|---|---|
| [`01_rl_tuned_mpc.md`](01_rl_tuned_mpc.md) | A1 Foundational · A2 BP closed-loop · A3 Architectural integrations | 4 |
| [`02_td_mpc_family.md`](02_td_mpc_family.md) | B1 TD-MPC algorithms · B2 Related online-planning · B3 MPPI inference | 5 |
| [`03_differentiable_mpc.md`](03_differentiable_mpc.md) | C1 Differentiable MPC · C2 General optimization layers | 3 |
| [`04_safe_rl_via_mpc.md`](04_safe_rl_via_mpc.md) | D1 Robust MPC safe-RL · D2 Predictive safety filters | 2 |
| [`05_theory_bridges.md`](05_theory_bridges.md) | E1 Bertsekas Newton method · E2 Modern surveys + pre-deep-RL bridge | 5 |

## Status note

All 19 entries are currently `status: unverified` in the ledger. The
audit phase (`/dossier-audit`, run in Phase D of the rl_and_control
enrichment plan) is responsible for WebFetch confirmation and the
upgrade to `status: verified`.
