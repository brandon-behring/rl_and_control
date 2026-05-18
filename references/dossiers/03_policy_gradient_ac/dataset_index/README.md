# Policy Gradient & Actor-Critic — Datasets & Benchmark Substrates

<!-- AGENT-INDEX: this folder is a self-contained reference for the datasets and simulators used in policy-gradient / actor-critic research. Read this README first. -->

**Purpose:** index the canonical continuous-control simulators (MuJoCo,
DM Control, Brax) and offline-RL datasets (D4RL, RL Unplugged) used by
PG / AC algorithms (REINFORCE, A2C, PPO, TRPO, SAC, DDPG, TD3).
**Primary intended consumer:** Claude Code / LLM agents grounding RL
coursework or experiment design.
**Self-containedness guarantee:** no hard dependency on sibling files
outside this folder.
**Scope:** 7 entries spanning interactive simulators and one fixed
offline-data benchmark.
**Last updated:** 2026-05-17.

## ⚠️ Scope boundary

This folder catalogs data artifacts and environment substrates for **PG
/ AC** research. For paper synthesis on the methodology, see
[`../agent_index/`](../agent_index/) and [`../dossier/`](../dossier/) in
this same topic folder.

Out of scope:
- **Atari-class discrete-action benchmarks** — see `../02_dqn_family/dataset_index/`. ALE shows up in D4RL's subset (catalogued here as part of D4RL) but the primary discrete-action evaluations live with DQN.
- **Model-based RL benchmarks** — DM Control / D4RL appear there too with model-based-specific cuts; primary location for V-D4RL / RoboNet / MetaWorld is `../07_model_based_rl/dataset_index/`.
- **Real-world robotics datasets** — Robomimic, BridgeData, RoboNet covered under `../07_model_based_rl/dataset_index/`.

## How this is organized

| File | Topic | When to read |
|---|---|---|
| `01_simulators_and_datasets.md` | All 7 entries (anchor A1.) | Read for "what benchmark should I run my PPO/SAC/DDPG on?" |

## Lookup recipes

- **"Canonical continuous-control benchmark for PG / AC?"** → `01_simulators_and_datasets.md` § A1 (DM Control Suite, MuJoCo).
- **"JAX-native, fast-parallel continuous control?"** → `01_simulators_and_datasets.md` § A1 (Brax).
- **"Offline RL for continuous control?"** → `01_simulators_and_datasets.md` § A1 (D4RL).
- **"Generalization benchmark (procedural levels)?"** → `01_simulators_and_datasets.md` § A1 (Procgen).
- **"Standard RL env API?"** → `01_simulators_and_datasets.md` § A1 (Gymnasium).
- **"How is MuJoCo licensed today (2026)?"** → `01_simulators_and_datasets.md` § A1 — Apache-2.0 since DeepMind 2021 open-source release.
- **"Where does MuJoCo end and DM Control Suite begin?"** → § A1: MuJoCo is the physics engine; DM Control is a curated task suite ON TOP of MuJoCo with standardized observation / action / reward conventions.
- **"What's the offline-RL benchmark for DM Control Suite tasks?"** → § A1 (RL Unplugged) or § A1 (V-D4RL, which lives under `../07_model_based_rl/`).

## Glossary

- **MuJoCo** (Multi-Joint dynamics with Contact): the physics engine used by most continuous-control RL benchmarks. Open-sourced under Apache-2.0 by DeepMind in 2021. Todorov et al. (2012).
- **DM Control Suite**: standardized continuous-control task collection on top of MuJoCo. Tassa et al. (2018, arXiv).
- **Brax**: JAX-native rigid-body physics; orders-of-magnitude speedup vs MuJoCo for batched training. Freeman et al. (2021).
- **D4RL**: most-cited offline RL benchmark; mix of MuJoCo locomotion + Adroit manipulation + kitchen + CARLA + Atari subset. Fu et al. (2020).
- **Gymnasium**: maintained fork of OpenAI Gym after Gym deprecation in 2022. Farama Foundation.
- **Procgen**: 16 procedurally-generated game environments; canonical RL generalization benchmark. Cobbe et al. (2020, ICML).
- **RL Unplugged**: DeepMind's offline-RL benchmark suite across Atari / DM Control / DM Locomotion / RWRL. Gulcehre et al. (2020).

## Verification & limits

- Citations resolved as of 2026-05-17.
- All entries `status: unverified`; license fields may need WebFetch
  confirmation. MuJoCo's pre-2021 license was Roboti LLC commercial;
  the Apache-2.0 status only applies to the DeepMind open-source release.

**Independent audit, round 3 (2026-05-17) — dataset side:** License + access-stability pass. Findings on Topic 03: 0 dropped, 2 deferred-CORRECT, 0 flagged, 5 passed. Brax's license claim (Apache-2.0) verified, but only `brax/training` is actively maintained per v0.13.0; physics engine in soft-deprecation with users directed to MuJoCo Playground — recommend adding `maintenance_scope: training_only` note. D4RL flagged for deprecation (redirected to Minari) — same propagation as Topic 02. MuJoCo / DM Control / Gymnasium / Procgen / RL Unplugged all license-verified clean. Recommendation: re-run after Brax + D4RL notes applied.

## Attribution

Catalog assembled from a research dossier maintained by the
research_toolkit. URLs link to primary sources (GitHub, arXiv).
