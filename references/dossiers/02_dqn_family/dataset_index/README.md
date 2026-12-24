# DQN Family — Datasets & Benchmark Substrates

<!-- AGENT-INDEX: this folder is a self-contained reference for the datasets, benchmark environments, and offline-RL data artifacts used in DQN-family research. Read this README first. -->

**Purpose:** index the canonical benchmark environments and offline-RL datasets used by DQN-family algorithms. Designed for dual consumption — humans (reading directly) and future LLM agents (grounding reasoning in the data artifacts).
**Primary intended consumer:** Claude Code / LLM agents grounding RL coursework or experiment design in available substrates. Secondary consumers: humans planning DQN-family experiments.
**Self-containedness guarantee:** this folder has no hard dependence on sibling files outside itself.
**Scope:** Atari Learning Environment and adjacent simulator benchmarks (Procgen, MinAtar), plus fixed-transition offline datasets used to evaluate offline RL (D4RL, RL Unplugged, Atari Grand Challenge, Atari-HEAD).
**Coverage:** 8 entries across 2 topic files.
**Last updated:** 2026-12-24.

## ⚠️ Scope boundary

This folder catalogs **data artifacts and environment substrates for DQN-family research**.

For **paper synthesis** on DQN family methodology, see [`../dossier/`](../dossier/) and [`../agent_index/`](../agent_index/) in this same topic folder. The synthesis there covers algorithms (DQN, Double, Dueling, Rainbow, etc.); this folder catalogs the environments and datasets they were trained / evaluated on.

This folder does NOT cover:

- **Continuous-control benchmarks** (MuJoCo locomotion, DM Control Suite as primary entries) — those are catalog in `03_policy_gradient_ac/` and `06_lqr_lqg/` dataset folders. RL Unplugged is listed here because it includes an Atari subset, and D4RL because it is the usual reference point for offline RL (it has no Atari data); their continuous-control portions are cross-referenced rather than primary.
- **Procedural-generation benchmarks beyond Procgen** (NetHack, Crafter, etc.) — listed in generalization-focused literature, out of DQN-family core scope.
- **Multi-agent benchmarks** — PettingZoo, SMAC; out of single-agent scope.
- **Robot-learning datasets** — Robomimic, BridgeData, RoboNet; for manipulation pipelines, not DQN-family.

**Sparsity note:** DQN-family research is dominated by INTERACTIVE simulators (you generate transitions online by stepping ALE/Procgen). Fixed-transition datasets are a recent (2020+) and offline-RL-flavored development. Expect ~50/50 split between "environment substrate" entries (treated as datasets per the dataset_sources.md v1.7 convention for benchmark portals) and true offline datasets.

## How this is organized

| File | Topic | When to read |
|---|---|---|
| `01_environments.md` | ALE, Gymnasium, MinAtar, Procgen — interactive benchmark substrates | Read for "what should I train DQN on?" |
| `02_offline_datasets.md` | D4RL, RL Unplugged, Atari Grand Challenge, Atari-HEAD — fixed-transition datasets | Read for offline RL / behavior cloning / imitation learning data |

## Lookup recipes

- **"What's the canonical Atari benchmark for DQN evaluation?"** → `01_environments.md` § A1 (Arcade Learning Environment).
- **"How do I install ALE today (2026)?"** → `01_environments.md` § A1 — `pip install "gymnasium[atari]"`; ROMs now bundled in ale-py since v0.10.
- **"What's a faster / simpler Atari substitute for DQN experiments?"** → `01_environments.md` § A3 (MinAtar — 10x10 grids, 5 games, minutes-not-days training).
- **"How do I measure DQN generalization?"** → `01_environments.md` § A4 (Procgen — procedurally generated levels split into train/test).
- **"Where do I get offline Atari data for batch RL / behavior cloning?"** → `02_offline_datasets.md` § B2 (RL Unplugged, 46 Atari games). D4RL (§ B1) has no Atari data.
- **"Are there human-demonstration datasets for Atari?"** → `02_offline_datasets.md` § B3 (Atari Grand Challenge — 5 games) or § B4 (Atari-HEAD — 20 games with eye-tracking).
- **"Does ALE / Procgen / etc. require auth?"** → all entries below: `auth_required: false`. ROMs ship via ale-py for ALE; everything else is pip-installable or GitHub-clonable.
- **"Which dataset has gaze / eye-tracking annotations?"** → Only `02_offline_datasets.md` § B4 (Atari-HEAD).

## Glossary

- **ALE** (Arcade Learning Environment): the Stella-emulator-based RL interface to Atari 2600. Bellemare et al. (2013, JAIR). Hosted as `Farama-Foundation/Arcade-Learning-Environment` since 2022.
- **Atari Grand Challenge**: ~9.7M frames of crowd-sourced human Atari replays across 5 games. Kurin et al. (2017).
- **Atari-HEAD**: Atari Human Eye-Tracking and Demonstration. 117 hours + gaze. Zhang et al. (2020, AAAI).
- **D4RL** (Datasets for Deep Data-Driven RL): the most-cited offline RL benchmark; includes MuJoCo, AntMaze, Adroit, kitchen, Flow and CARLA, but no Atari. Fu et al. (2020).
- **Farama Foundation**: open-source RL ecosystem maintainer that took over Gym from OpenAI in 2022 and also maintains ALE, first developed by Bellemare et al.
- **Gymnasium**: maintained fork of OpenAI Gym (deprecated since 2022). Standard RL env API. MIT licensed.
- **MinAtar**: 5 miniaturized Atari games on 10x10 grids with multi-channel observation. Young & Tian (2019).
- **Procgen Benchmark**: 16 procedurally-generated game-like environments. Used to measure generalization in RL. Cobbe et al. (2020, ICML). MIT licensed code.
- **RL Unplugged**: DeepMind's offline-RL benchmark suite spanning Atari, DM Control, DM Locomotion, RWRL. Gulcehre et al. (2020, NeurIPS).
- **Sticky actions**: ALE stochasticity convention with 25% probability of action repeat. Machado et al. (2018).

## Verification & limits

- Citations resolved as of 2026-05-17.
- All entries `status: unverified`; license fields may need WebFetch confirmation. Particular flags:
  - **Atari ROMs** are NOT redistributable — the ALE library bundles them since v0.10 but a ROM's actual license is the original game publisher's. Mark this caveat when teaching ALE setup.
  - **Atari Grand Challenge** primary host atarigrandchallenge.com may have rotated; license is `unknown` until WebFetch confirmation.
- The "source: other" entries (Atari Grand Challenge) reflect the dataset_sources.md v1.7 convention for legacy/uncommon hosts; no fabrication.

**Independent audit, round 3 (2026-05-17) — dataset side:** License + access-stability pass via meta-audit across all 10 topic dataset_index folders. Findings on Topic 02: 0 dropped, 1 deferred-CORRECT, 1 flagged, 7 passed. ALE's compound license rendering (GPLv2 emulator + ROM redistribution caveat with ale-py v0.10 bundling) is correct. D4RL needs `deprecation_status: redirected_to_Minari` note added (the upstream README declares D4RL deprecated; users redirected to Minari + Gymnasium-Robotics). Atari Grand Challenge URL stability flagged — host `atarigrandchallenge.com` not confirmed live; license already correctly marked unknown. Recommendation: re-run after applying D4RL deprecation propagation.

## Attribution

Catalog assembled from a research dossier maintained by the research_toolkit (`~/Claude/research_toolkit/`). URLs link to primary sources (GitHub, Zenodo, arXiv, official benchmark pages). No local file paths are referenced.
