# Decision-Aware Learning — Datasets & Benchmark Substrates

<!-- AGENT-INDEX: this folder is a self-contained reference for the substrates used in decision-aware / value-equivalent model-learning research (MuZero, VAML, VaGraM). Read this README first. -->

**Purpose:** index the substrates evaluated by MuZero / EfficientZero
/ λ-models / (m,b)-VAML / TreeQN — Atari ALE, Atari-100k, DM Control, Procgen.
**Coverage:** 4 entries.
**Last updated:** 2026-12-24.

## ⚠️ Scope boundary

Decision-aware methods share substrates with **model-based RL** and
**DQN family** — particularly Atari ALE. Board-game evaluations
(MuZero on Go / Shogi / Chess) don't ship as datasets — they use
self-play against a perfect game simulator; not in this catalog.

For paper synthesis, see [`../agent_index/`](../agent_index/) and
[`../dossier/`](../dossier/).

Adjacent dossiers:
- DQN-family substrates (overlapping Atari) → `../02_dqn_family/dataset_index/`
- Model-based RL substrates (overlapping DM Control, Atari 100k) → `../07_model_based_rl/dataset_index/`
- Continuous-control simulators primary location → `../03_policy_gradient_ac/dataset_index/`

## How this is organized

| File | Topic | When to read |
|---|---|---|
| `01_substrates.md` | ALE + Atari-100k + DM Control + Procgen (anchor A1.) | Read for "what substrate should I evaluate my MuZero-derivative on?" |

## Lookup recipes

- **"MuZero's primary benchmark?"** → `01_substrates.md` § A1 (ALE, especially the Atari 57-game protocol).
- **"Sample-efficient EfficientZero benchmark?"** → `01_substrates.md` § A1 (Atari 100k).
- **"Continuous-control evaluation of value-aware losses?"** → `01_substrates.md` § A1 (DM Control Suite for λ-models and (m,b)-VAML; VaGraM used Gym tasks, which are not catalogued here).
- **"Generalization test for decision-aware methods?"** → `01_substrates.md` § A1 (Procgen).

## Glossary

- **MuZero**: Schrittwieser et al. (2020, Nature) — search-with-learned-model algorithm; Atari + board games.
- **EfficientZero**: Ye et al. (2021, NeurIPS) — MuZero made sample-efficient via auxiliary losses; Atari 100k.
- **VAML / VaGraM**: Farahmand 2017 / Voelcker et al. 2022 — value-aware loss functions for model learning.
- **Atari 100k**: ALE protocol with 100k env steps; canonical sample-efficiency benchmark.
- **TreeQN**: Farquhar et al. (2018) — differentiable tree-structured model for deep RL.

## Verification & limits

- Citations resolved as of 2026-05-17. All entries `unverified`.
- ROM caveats apply to Atari entries (Atari ROMs bundled in ale-py since v0.10).

**Independent audit, round 3 (2026-05-17) — dataset side:** License + access-stability pass. Findings on Topic 09: 0 dropped, 1 deferred-CORRECT, 0 flagged, 4 passed. ALE, Atari 100k, DM Control, Procgen all license-verified clean. Deferred CORRECT (inherited from Topic 07/02/03): the D4RL substrate's `deprecation_status: redirected_to_Minari` note should be propagated — but D4RL itself is not currently in this dossier's dataset_ledger, so no in-place fix needed. Recommendation: clean — stop here for this topic.

## Attribution

Catalog assembled from a research dossier maintained by the
research_toolkit.
