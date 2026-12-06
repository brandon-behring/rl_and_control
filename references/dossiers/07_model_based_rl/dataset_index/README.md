# Model-Based RL — Datasets & Benchmark Substrates

<!-- AGENT-INDEX: this folder is a self-contained reference for the datasets and simulators used in model-based RL research. Read this README first. -->

**Purpose:** index the substrates evaluated by Dyna / PETS / MBPO /
Dreamer / SimPLe / EfficientZero — continuous-control simulators
(MuJoCo, DM Control), pixel-input Atari, offline datasets (V-D4RL,
D4RL), and manipulation benchmarks (Meta-World, RoboNet).
**Last updated:** 2026-05-17.
**Coverage:** 8 entries across 1 topic file.

## ⚠️ Scope boundary

This folder catalogs substrates for **model-based RL** research. For
paper synthesis, see [`../agent_index/`](../agent_index/) and
[`../dossier/`](../dossier/).

Adjacent dossiers:
- DQN-family Atari benchmarks → `../02_dqn_family/dataset_index/`
- Continuous-control simulators primary location → `../03_policy_gradient_ac/dataset_index/` (also catalogued here for model-based context)
- MPC+RL hybrid benchmarks → `../08_mpc_rl_hybrids/dataset_index/`
- Decision-aware / MuZero substrates → `../09_decision_aware/dataset_index/` (Atari-100k overlap noted)

## How this is organized

| File | Topic | When to read |
|---|---|---|
| `01_substrates.md` | All 8 entries (anchor A1.) | Read for "what benchmark should I run my Dreamer / MBPO / PETS on?" |

## Lookup recipes

- **"Canonical Dreamer-style benchmark?"** → `01_substrates.md` § A1 (DM Control Suite + Atari ALE).
- **"Pixel-input Atari with low-sample protocol?"** → § A1 (Atari 100k benchmark).
- **"Vision-based offline RL?"** → § A1 (V-D4RL).
- **"Manipulation tasks for model-based RL?"** → § A1 (Meta-World, RoboNet).
- **"Multi-robot pre-collected demos?"** → § A1 (RoboNet — 7 robot platforms).
- **"Procedural-generation environment with rich tasks?"** → § A1 (MiniHack).
- **"Standard offline-RL benchmark with locomotion + manipulation?"** → § A1 (D4RL).
- **"What's the difference between Atari ALE and Atari 100k?"** → § A1: ALE is the env; 100k is a sample-budget PROTOCOL ON ALE used in SimPLe / EfficientZero / DreamerV2 for sample-efficiency comparisons.

## Glossary

- **Atari 100k benchmark**: ALE-on-26-games protocol with 100k env steps per game. Sample-efficient RL stress test. Kaiser et al. (2020, ICLR).
- **DM Control Suite**: Tassa et al. (2018) — standardized continuous-control task collection on MuJoCo.
- **D4RL**: Fu et al. (2020) — multi-domain offline-RL benchmark.
- **MetaWorld**: Yu et al. (2019, CoRL) — 50 manipulation tasks (ML1, ML10, ML45, MT10, MT50 protocols).
- **MiniHack**: Samvelyan et al. (2021) — NetHack-based procedural environment suite.
- **RoboNet**: Dasari et al. (2019, CoRL) — ~15M video frames across 7 robot platforms.
- **V-D4RL**: Lu et al. (2022) — vision-based offline RL benchmark across DM Control domains.

## Verification & limits

- Citations resolved as of 2026-05-17.
- All entries `status: unverified`.
- ROM licensing caveats apply to ALE / Atari 100k entries (Atari ROMs not redistributable; ALE ships them under custom license as of v0.10).

**Independent audit, round 3 (2026-05-17) — dataset side:** License + access-stability pass via meta-audit. Findings on Topic 07: 0 dropped, 2 corrected (APPLIED), 2 flagged (deferred), 4 passed. APPLIED CORRECTs: (1) MiniHack license re-framed from "NetHack General Public License (NGPL) + custom additions" to "Apache-2.0 (per LICENSE file; original facebookresearch repo archived 2026-02, canonical fork at NetHack-LE/minihack)" — primary_url updated to the active fork; (2) RoboNet dataset license upgraded from "unknown" to "MIT (code) + CC-BY-4.0 (dataset, per LICENSE_DATASET file)" — the dataset is more usable than the ledger previously represented. DEFERRED FLAGs: V-D4RL's CC-BY-4.0 dataset license claim is unverifiable from the upstream LICENSE (MIT only); D4RL itself is upstream-deprecated (redirected to Minari) — recommend adding deprecation note. Other 4 substrates (DM Control, ALE, MuJoCo equivalents, MetaWorld) verified clean. Highest-priority dataset_index topic in the round.

## Attribution

Catalog assembled from a research dossier maintained by the
research_toolkit. URLs link to primary sources (GitHub, arXiv).
