# Tabular DP — Dataset Dossier

<!-- AGENT-INDEX: this folder is a self-contained dataset reference for tabular DP. Read this README first. -->

**Purpose:** Companion dataset dossier to `../agent_index/`. Documents the
small set of RL environment suites that ship discrete-action toy MDPs
commonly used as tabular DP testbeds.
**Primary intended consumer:** future Claude Code / LLM agents working
in the rl_and_control curriculum. Secondary: human readers picking a
benchmark for experiments.
**Self-containedness guarantee:** moves cleanly to another location
without breaking; only sibling-link is to `../agent_index/` for
methodology.
**Scope:** 2 entries — Gymnasium Toy Text envs + DeepMind bsuite.
**Coverage:** intentionally sparse, see scope-boundary callout.
**Last updated:** 2026-05-17.

## ⚠️ Scope boundary — why this dossier is sparse

Tabular DP is **algorithm-centric, not data-centric**. The "input" to a
tabular DP algorithm is a finite-state MDP (transition kernel + reward
function), typically defined in code or inline in textbook exercises.
There is no analogue of an MNIST or CIFAR-10 in this regime.

What we list here are **RL environment suites** that ship small
discrete-action MDPs widely used as canonical tabular DP testbeds. They
are not datasets in the supervised-ML sense (no labels, no train/test
split, no rows/columns); they are simulators that generate transitions
on demand.

**For paper synthesis on tabular DP methodology**, see
[`../agent_index/`](../agent_index/).

**For genuinely dataset-heavy topics in the same enrichment effort:**
- Model-based RL benchmarks (D4RL, V-D4RL, RoboNet) → `../07_model_based_rl/dataset_index/`
- MuJoCo / DM Control / Atari for off-policy continuous control → `../03_policy_gradient_ac/dataset_index/`
- Atari ALE for DQN family → `../02_dqn_family/dataset_index/`

**For datasets out of scope here:**
- Atari games (used by DQN, not tabular DP — state space too large)
- MuJoCo / DM Control (continuous, not tabular)
- D4RL offline RL datasets (model-free regime)
- Real-world MDPs from operations research (logistics, inventory) — interesting but not on this dossier's path

## How this is organized

Single file — entry count is small enough that one-per-source file would
be overkill.

| File | Topic | When to read |
|---|---|---|
| `01_environment_suites.md` | Gymnasium Toy Text + DeepMind bsuite (anchor A1.) | When picking a small discrete-action testbed for tabular DP experiments |

## Lookup recipes

- **"Standard FrozenLake / Taxi / CliffWalking implementation?"** → `01_environment_suites.md` § A1 (Gymnasium Toy Text).
- **"Which env suite ships a Blackjack MDP for tabular DP exercises?"** → `01_environment_suites.md` § A1 (Gymnasium Toy Text, env `Blackjack-v1`).
- **"Discrete-action env suite designed to stress-test core RL capabilities?"** → `01_environment_suites.md` § A1 (DeepMind bsuite).
- **"Where can I find a tabular MDP that's NOT a gridworld?"** → `01_environment_suites.md` § A1 (bsuite includes MNIST-bandit, deep-sea-exploration, etc.).
- **"License for the Toy Text envs?"** → `01_environment_suites.md` § A1 (Gymnasium: MIT).
- **"License for bsuite?"** → `01_environment_suites.md` § A1 (Apache-2.0).
- **"Does FrozenLake have a known transition kernel?"** → Yes — Gymnasium ships the kernel as a Python dict, suitable for direct value iteration without sampling. See env source in `gymnasium/envs/toy_text/frozen_lake.py`.

## Glossary

- **MDP testbed**: a small finite-state, finite-action environment used to demonstrate or benchmark a tabular DP algorithm. Distinct from a "dataset" — the MDP is the *generator* of trajectories.
- **Environment suite**: a software package shipping multiple ready-to-use environments. Gymnasium and bsuite are the two referenced here.
- **Toy Text environments (Gymnasium)**: a specific sub-package of Gymnasium containing FrozenLake, Taxi, CliffWalking, Blackjack — the four canonical pedagogical MDPs.

## Verification & limits

- Citations resolved as of 2026-05-17.
- Both entries currently `Status: Unverified` — the audit phase
  (Phase D of the rl_and_control enrichment plan) handles WebFetch
  confirmation.
- Entry sparsity is deliberate, not a gap in research. Tabular DP is a
  pure-algorithm domain; there is genuinely no MNIST-equivalent dataset
  for it.

**Independent audit, round 3 (2026-05-17) — dataset side:** License + access-stability pass via meta-audit across all 10 topic dataset_index folders. Findings on Topic 01: 0 dropped, 0 corrected, 0 flagged, 2 passed. Both substrates verified: Gymnasium Toy Text (MIT, active v1.3.0 Apr 2026) and bsuite (Apache-2.0, active v0.3.6 May 2026). Recommendation: clean — stop here.

## Attribution

Synthesized from a research dossier maintained by the research_toolkit
(`~/Claude/research_toolkit/`). URLs link to canonical environment-suite
pages (Gymnasium Farama page; bsuite GitHub).
