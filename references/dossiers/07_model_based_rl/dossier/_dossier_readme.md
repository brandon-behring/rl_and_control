# Dossier — Model-Based Reinforcement Learning

Compiled: 2026-05-17
Source ledger: [`../bib_ledger.yml`](../bib_ledger.yml)
Research plan: [`../research_plan.md`](../research_plan.md)

## Stats

- Total entries: **18**
- Topic files: 4

## Entries per claim_family

| claim_family | count |
|---|---|
| foundation | 2 |
| algorithm | 13 |
| theory | 1 |
| benchmark | 1 |
| survey | 1 |

(Some bib_ledger entries are foundation rather than algorithm — Sutton's
1990 Dyna and Ha & Schmidhuber's World Models. MBPO is filed as theory
because its primary contribution is the branched-rollout error bound;
MOPO and MOReL are algorithm.)

## Topic files

| File | Sub-sections | Entries |
|---|---|---|
| [`01_classical_dyna_and_dynamics_learning.md`](01_classical_dyna_and_dynamics_learning.md) | A1 Dyna · A2 NN+MPC · A3 PILCO / deep-PILCO / PETS | 5 |
| [`02_latent_world_models.md`](02_latent_world_models.md) | B1 World Models · B2 PlaNet · B3 Dreamer v1 · B4 Dreamer v2 · B5 Dreamer v3 · B6 TD-MPC | 6 |
| [`03_sample_efficient_atari_image_control.md`](03_sample_efficient_atari_image_control.md) | C1 SimPLe · C2 EfficientZero · C3 DMControl benchmark | 3 |
| [`04_theory_and_offline_mbrl.md`](04_theory_and_offline_mbrl.md) | D1 MBPO theory · D2 MOPO + MOReL offline · D3 Survey | 4 |

Total entries across topic files: 5 + 6 + 3 + 4 = **18**, matching the
bib_ledger count.

## Status note

The current status of each entry is the `status:` field of `../bib_ledger.yml`.
The audit phase (`/dossier-audit`) upgrades an entry to `status: verified` after
confirmation against the primary source.
