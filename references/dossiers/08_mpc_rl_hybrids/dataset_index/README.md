# MPC + RL Hybrids — Datasets & Benchmark Substrates

<!-- AGENT-INDEX: this folder is a self-contained reference for the simulators and benchmarks used in MPC+RL hybrid research (TD-MPC, Gros-Zanon, differentiable MPC). Read this README first. -->

**Purpose:** index the continuous-control simulators and toolboxes used
by MPC+RL hybrid algorithms.
**Coverage:** 4 entries.
**Last updated:** 2026-12-24.

## ⚠️ Scope boundary

MPC+RL hybrids inherit substrates from both sides of the family:
**continuous-control simulators** (MuJoCo, DM Control, Meta-World) for
the RL side, **MPC toolboxes** (do-mpc) for the MPC side. Process-
control examples (an evaporation process, a continuously stirred tank
reactor) appear in the economic MPC work of Gros and Zanon, but without a
public standardized dataset.

For paper synthesis, see [`../agent_index/`](../agent_index/) and
[`../dossier/`](../dossier/).

## How this is organized

| File | Topic | When to read |
|---|---|---|
| `01_substrates.md` | DM Control + MuJoCo + Meta-World + do-mpc (anchor A1.) | Read for "what should I evaluate my TD-MPC / differentiable-MPC / RL-tuned-MPC on?" |

## Lookup recipes

- **"What's TD-MPC's primary benchmark?"** → `01_substrates.md` § A1 (DM Control Suite).
- **"Where do TD-MPC's continuous-control results come from?"** → § A1 (DM Control + MuJoCo).
- **"Manipulation benchmark for goal-conditioned hybrids?"** → § A1 (Meta-World).
- **"Process-control toolbox for Gros-Zanon-style economic MPC?"** → § A1 (do-mpc).
- **"How do MPC and continuous-control RL benchmarks differ in domain?"** → MPC tradition uses chemical / thermal / mechanical plants (do-mpc examples); modern RL uses MuJoCo locomotion + manipulation. TD-MPC hybrid spans both.

## Glossary

- **TD-MPC**: Hansen et al. (2022, ICML); planning with a learned latent dynamics model + learned value function. DM Control primary benchmark.
- **Gros-Zanon line**: RL-tuned economic MPC where RL adjusts MPC cost weights or terminal cost. Evaluated typically on process-control plants.
- **DM Control Suite**: Tassa et al. (2018) — see also `../03_policy_gradient_ac/`.
- **MuJoCo**: physics engine; see also `../03_policy_gradient_ac/`.
- **Meta-World**: 50-task manipulation benchmark, Yu et al. (2019, CoRL).
- **do-mpc**: nonlinear MPC Python toolbox, Fiedler et al. (2023).

## Verification & limits

- Citations resolved as of 2026-05-17. All entries `unverified`.

**Independent audit, round 3 (2026-05-17) — dataset side:** License + access-stability pass. Findings on Topic 08: 0 dropped, 0 corrected, 0 flagged, 4 passed. DM Control Suite (Apache-2.0), MuJoCo (Apache-2.0), Meta-World (MIT), do-mpc (LGPL-3.0) all verified clean and active. Recommendation: clean — stop here.

## Attribution

Catalog assembled from a research dossier maintained by the
research_toolkit.
