# Dossier — Policy Gradient & Actor-Critic Methods for RL

Compiled: 2026-05-17
Source ledger: [`../bib_ledger.yml`](../bib_ledger.yml)
Research plan: [`../research_plan.md`](../research_plan.md)

## Stats

- Total entries: **23**
- Topic files: 4

## Entries per claim_family

| claim_family | count |
|---|---|
| foundation | 6 |
| trust_region | 3 |
| variance_reduction | 1 |
| algorithm | 9 |
| max_entropy | 2 |
| benchmarking | 3 |

## Topic files

| File | Sub-sections | Entries |
|---|---|---|
| [`01_foundations.md`](01_foundations.md) | A1 REINFORCE · A2 PG theorem + actor-critic · A3 Natural PG · A4 Deterministic PG | 6 |
| [`02_trust_region_and_on_policy.md`](02_trust_region_and_on_policy.md) | B1 TRPO/PPO/Truly-PPO · B2 GAE · B3 A3C/ACKTR/IMPALA/PPG | 8 |
| [`03_off_policy_continuous_action.md`](03_off_policy_continuous_action.md) | C1 DDPG · C2 TD3 · C3 SAC · C4 D4PG/REDQ | 6 |
| [`04_benchmarking_and_reproducibility.md`](04_benchmarking_and_reproducibility.md) | D1 rllab benchmark · D2 Reproducibility studies · D3 Distributed PPO at scale | 4 |

## Status note

All 23 entries are currently `status: unverified` in the ledger. The
audit phase (`/dossier-audit`, run in Phase D of the rl_and_control
enrichment plan) is responsible for WebFetch confirmation and the
upgrade to `status: verified`.
