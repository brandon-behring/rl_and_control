# Mapping — Method-Family Dossiers ↔ Existing Organization

Crosswalk between the 10 method-family dossiers in this directory and the
three pre-existing organizational schemes in this repo (`~/Claude/rl_and_control/`):

1. `paper_index.md` thematic sections (curated paper index by method-family)
2. `roadmap.md` 28-week curriculum (temporal organization)
3. `evidence_matrix.md` 10-method-family worksheet slots

Compiled: 2026-05-17 as Phase C of the research-toolkit enrichment.

For Weeks 16 to 28 there is also one brief per week in [`../briefs/`](../briefs/README.md): the claim to
defend, the result to prove, exact numbers to reproduce, sources, and statements to avoid. The dossiers
hold the literature behind them.

## Primary mapping table

| Dossier | Slug | paper_index.md sections | roadmap.md weeks | evidence_matrix.md row |
|---|---|---|---|---|
| `01_tabular_dp/` | tabular_dp | §1 DP/MPC Foundations · §2 RL Foundations (partial) | **W1** MDP & DP · **W2** VI/PI Deeper | **#1** Tabular DP |
| `02_dqn_family/` | dqn_family | §2 RL Foundations (DQN portion) | **W6** DQN Family | **#2** DQN Family |
| `03_policy_gradient_ac/` | policy_gradient_ac | §2 RL Foundations · §3 Off-Policy Continuous Control · §14 Max-Entropy / KL-Regularized (SAC) | **W7** Policy Gradient · **W8** Actor-Critic/GAE/PPO/TRPO · **W9** Off-Policy Continuous | **#3** Policy Gradient / Actor-Critic |
| `04_linear_mpc/` | linear_mpc | §7 MPC Solvers (linear portion) | **W15** MPC Fundamentals | **#4** Linear MPC |
| `05_nonlinear_mpc/` | nonlinear_mpc | §7 MPC Solvers (nonlinear portion) | **W15** MPC Fundamentals · **W16** Nonlinear & Economic MPC | **#5** Nonlinear MPC |
| `06_lqr_lqg/` | lqr_lqg | §1 DP/MPC Foundations (LQR portion) | **W13** LQR/LQG | **#6** LQR/LQG |
| `07_model_based_rl/` | model_based_rl | §4 Model-Based RL · §10 SSM World Models (partial) | **W21** Dyna/MBPO/PETS · **W22** World Models | **#7** Model-Based RL |
| `08_mpc_rl_hybrids/` | mpc_rl_hybrids | §6 MPC-RL Convergence | **W20** Gros-Zanon RL-Tuned MPC · **W23** TD-MPC & Differentiable MPC | **#8** MPC+RL Hybrids |
| `09_decision_aware/` | decision_aware | §8 Decision-Aware Learning | **W22** World Models & Decision-Aware | **#9** Decision-Aware Methods |
| `10_adaptive_control/` | adaptive_control | §9 Adaptive Control | **W17** Adaptive Control | **#10** Adaptive Control |

## Inverse mapping (gap analysis)

### paper_index.md sections NOT covered by any method-family dossier

These are paper_index sections without a corresponding method-family
dossier in this directory. They sit either as adjacent / pre-requisite
material (control theory prerequisites) or as the user's deliberately
out-of-scope topics for the method-family enrichment effort.

| paper_index section | Why not covered | Recommended source |
|---|---|---|
| §5 RL Robotics Successes | Survey, not a methodology. Roadmap W10 is reading-week. | The existing `paper_index.md` curation stands. |
| §10 SSM World Models | Bridge topic to `post_transformers/`. Partial overlap with `07_model_based_rl/` (Dreamer v3). | Week 24 brief (`../briefs/w24_ssm_world_models.md`); `post_transformers/` companion repo for the architectures. |
| §11 Offline RL | Adjacent to model-based RL via D4RL/V-D4RL; not a "method family" in evidence_matrix. | Week 25 brief (`../briefs/w25_offline_safe.md`); datasets catalogued in `07_model_based_rl/dataset_index/`. |
| §12 Representation Learning | Adjacent to `07_model_based_rl/` (PlaNet, Dreamer latents). | Briefs of Weeks 21-22 and 27-28; cited as Mechanism in `07_model_based_rl/agent_index/`. |
| §13 Safe RL + Control Theory | Hybrid topic between RL and control theory; partial overlap with `08_mpc_rl_hybrids/`. | Week 25 brief; cross-references in `08_mpc_rl_hybrids/agent_index/`. |
| §14 Max-Entropy / KL-Regularized Control | SAC is in `03_policy_gradient_ac/`. KL-control theory adjacent. | Partial coverage in `03_policy_gradient_ac/`. |
| §15 Implementation and Reproducibility | Meta-topic about RL engineering. | Not a method family; existing `paper_index.md` is sufficient. |
| §16 Robust Control | Control theory, not a method family of the evidence matrix. | Week 18 brief (`../briefs/w18_robust_control.md`). |
| §E-A Multi-Agent RL (Elective) | Out of scope per evidence_matrix taxonomy. | Electives brief (`../briefs/electives.md`). |
| §E-C Hierarchical RL (Elective) | Out of scope. | Electives brief. |
| §E-D Sim-to-Real (Elective) | Out of scope. | Electives brief. |

### roadmap.md weeks NOT primarily covered

| Week | Topic | Disposition |
|---|---|---|
| W3 | Monte Carlo | Model-free method; not a method family. Cross-referenced in `01_tabular_dp/agent_index/` scope boundary. |
| W4 | TD/SARSA/Q-Learning | Model-free foundations. Adjacent to `02_dqn_family/`. |
| W5 | FA & Deadly Triad | Function-approximation discussion. Adjacent to `02_dqn_family/` and `03_policy_gradient_ac/`. |
| W10 | RL Robotics Survey | Reading-only week per roadmap. |
| W11 | State-Space & Transfer Functions | Control theory prerequisite. |
| W12 | Stability / Controllability / Observability | Control theory prerequisite. |
| W14 | Nonlinear Control | Adjacent to `05_nonlinear_mpc/`. |
| W18 | Robust Control | **No dossier covers the core of this week.** Only robust and tube MPC are covered, in `04_linear_mpc/agent_index/04_robust_and_tube_mpc.md`; the core sources (H-infinity synthesis, games, robust MDPs, margins) are in `paper_index.md` §16 and in the Week 18 brief. |
| W19 | DP Unification (Bertsekas) | Synthesis week; overlap with `01_tabular_dp/` (Bertsekas DP&OC entry) and `07_model_based_rl/`. See the Week 19 brief. |
| W24 | SSM World Models | Bridge to `post_transformers/` companion repo. See the Week 24 brief. |
| W25 | Offline + Safe RL | Adjacent; D4RL is in `07_model_based_rl/dataset_index/`, RL Unplugged in the dataset indexes of `02_dqn_family/` and `03_policy_gradient_ac/`, and safety filters in `08_mpc_rl_hybrids/agent_index/04_safe_rl_via_mpc.md`. See the Week 25 brief. |
| W26 | Representation Learning / JEPA | Adjacent to `07_model_based_rl/`. One page of the brief for Weeks 27-28. |
| W27 | Capstone | Synthesis week. See the brief for Weeks 27-28. |
| W28 | Research Directions | Forward-looking; no dossier. See the brief for Weeks 27-28. |

## How to use this crosswalk

**From a roadmap week → relevant dossiers:**

0. For Weeks 16 to 28, read the brief of the week first (`../briefs/README.md`).
1. Find the week in the "Primary mapping table" right-column.
2. Open the matching dossier directory.
3. Read `agent_index/README.md` for the scope-boundary and lookup recipes.

**From a paper_index section → matching dossier:**
1. Find the section in the "Primary mapping table" third-column.
2. Open the matching dossier; the entries there are primary-source-grounded
   with 5-bullet summaries.
3. paper_index.md retains the full curation (~313 papers across 20 sections).
   The dossiers add primary-source verification + structured synthesis.

**From an evidence_matrix.md worksheet slot → method-family dossier:**
1. The dossier slug matches the worksheet row 1:1 (see fourth column).
2. The bib_ledger + agent_index in the dossier are designed to populate the
   worksheet's six fields: Method Definition, Complexity Claims, Hardware
   Story, Benchmark Scope, Reproducibility Constraints, Counter-Evidence.

## Audit phase

After this crosswalk, the next phase is `/dossier-audit` per topic (Phase
D of the enrichment plan). Audit rounds are user-driven and apply
complementary-scope focus per round:

- **Round 1**: primary-source URLs + venue accuracy (catches misattributed venues / dead URLs)
- **Round 2**: completeness of mechanism descriptions (catches synthesis gaps)
- **Round 3** (datasets only): license risks + access stability

The current status of each entry is the `status:` field of its dossier's
`bib_ledger.yml`. The audit phase promotes an entry to `verified` after the
title, first author, year and venue agree with the primary source; a link that
resolves is not enough, because it can open another paper.
