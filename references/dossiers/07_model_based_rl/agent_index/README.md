# Model-Based RL — Research Synthesis

<!-- AGENT-INDEX: this folder is a self-contained reference for Model-Based RL (Dyna, PETS, MBPO, Dreamer). Read this README first. -->

**Purpose:** primary-source-grounded synthesis of the model-based RL literature
underpinning Topic 07 of the rl_and_control curriculum. Designed for dual
consumption — humans (reading directly) and future LLM agents (grounding
reasoning in this literature).
**Primary intended consumer:** future Claude Code / LLM agents working on
model-based RL implementations, evidence-matrix population, or curriculum
worksheets in adjacent projects who need detailed context on the family
"Dyna → PETS → MBPO → Dreamer".
**Self-containedness guarantee:** this folder has no hard dependence on
sibling files outside itself. Move it elsewhere and it still works.
**Scope:** Sutton 1990 Dyna through Dreamer v3 (2023) and EfficientZero
(2021). Survey + benchmarks dated through 2023.
**Coverage:** 18 entries across 4 topic files; structured 5-bullet entries
(Source / Code / Mechanism / Result / Status).
**Last updated:** 2026-12-24.

## Scope boundary

This folder covers methods that **learn a dynamics model and use it for
planning, imagined rollouts, or both** in an RL setting. Specifically in
scope: classical Dyna and its deep descendants; ensemble-uncertainty
dynamics models (PETS / PILCO); latent-space world models (World Models,
PlaNet, Dreamer v1/v2/v3, TD-MPC); high-sample-efficiency Atari (SimPLe,
EfficientZero); branched-rollout theory; offline MBRL (MOPO, MOReL); the
canonical survey.

What this folder is **NOT**:

- **MPC+RL hybrids that don't learn dynamics.** Differentiable MPC,
  Gros/Zanon RL-tuned MPC, and constraint-aware MPC live in
  [`../08_mpc_rl_hybrids/`](../../08_mpc_rl_hybrids/). TD-MPC straddles
  both folders; we keep it here because its primary novelty is a
  *learned* latent dynamics model.
- **Decision-aware model learning** (VAML, VaGraM, value-equivalent
  models including MuZero proper). These live in
  [`../09_decision_aware/`](../../09_decision_aware/). EfficientZero
  builds on MuZero but is kept here because its contribution is a
  self-supervised consistency loss on the latent model representation,
  which is a model-learning intervention.
- **Pure model-free DQN / actor-critic** baselines (Rainbow, SAC, PPO).
  These appear here only as reference points; their primary entries live
  in [`../02_dqn_family/`](../../02_dqn_family/) and
  [`../03_policy_gradient_ac/`](../../03_policy_gradient_ac/).
- **Tabular DP and exact-model methods** — see
  [`../01_tabular_dp/`](../../01_tabular_dp/). Sutton 1990 Dyna is cited
  here for lineage; the tabular Q-learning + Dyna-Q variants are in 01.
- **LQR/LQG closed-form solutions** — see
  [`../06_lqr_lqg/`](../../06_lqr_lqg/). Linear-Gaussian dynamics solved
  by Riccati are not what we mean by "learned model".
- **Adaptive control / system identification** (MRAC, STR, L1) — see
  [`../10_adaptive_control/`](../../10_adaptive_control/).

**Cross-vol overlap convention:** when a paper is methodologically
relevant to multiple folders, pick ONE primary location based on
claim_family and reference adjacency in this scope-boundary callout. Do
NOT duplicate entries across folders.

## How this is organized

Sub-section anchors use a per-file letter prefix: `## A1.` in file 01,
`## B1.` in file 02, `## C1.` in file 03, `## D1.` in file 04.

| File | Topic | When to read |
|---|---|---|
| [`01_classical_dyna_and_dynamics_learning.md`](01_classical_dyna_and_dynamics_learning.md) | Dyna (A1), NN+MPC (A2), PILCO / deep-PILCO / PETS (A3) | Start here if new to MBRL; gets you the Dyna template and the uncertainty-aware dynamics-modeling thread. |
| [`02_latent_world_models.md`](02_latent_world_models.md) | World Models (B1), PlaNet (B2), Dreamer v1 (B3), v2 (B4), v3 (B5), TD-MPC (B6) | Read for the modern world-model RL paradigm and the RSSM architecture lineage. |
| [`03_sample_efficient_atari_image_control.md`](03_sample_efficient_atari_image_control.md) | SimPLe (C1), EfficientZero (C2), DMControl (C3) | Read for the Atari 100k benchmark and the canonical pixel-control benchmark. |
| [`04_theory_and_offline_mbrl.md`](04_theory_and_offline_mbrl.md) | MBPO theory (D1), MOPO + MOReL (D2), Moerland survey (D3) | Read for "when to trust the model" theory and the extension to offline RL. |

## Lookup recipes

Routes by question type. Each points to a specific file and section anchor.

- **"What's the foundational paper for model-based RL?"** → `01` § A1 (Sutton 1991, *Dyna…*).
- **"What's the foundational deep-RL world-model paper?"** → `02` § B1 (Ha & Schmidhuber 2018, *World Models*).
- **"What's the canonical ensemble-dynamics MBRL paper?"** → `01` § A3 (Chua et al. 2018, PETS).
- **"What's the Gaussian-process MBRL paper?"** → `01` § A3 (Deisenroth & Rasmussen 2011, PILCO).
- **"What's the Bayesian-NN PILCO extension?"** → `01` § A3 (Gal, McAllister & Rasmussen 2016, deep-PILCO).
- **"How does NN-MPC compare to model-free on MuJoCo?"** → `01` § A2 (Nagabandi et al. 2018).
- **"What's RSSM and where was it introduced?"** → `02` § B2 (Hafner et al. 2019, PlaNet).
- **"What's the Dreamer v1 / v2 / v3 difference?"** → `02` § B3 / B4 / B5 — actor-critic on imagination → discrete latents for Atari → symlog + one configuration for more than 150 tasks.
- **"How does TD-MPC combine MPC and TD?"** → `02` § B6 (Hansen, Wang & Su 2022).
- **"What's the Atari 100k benchmark?"** → `03` § C1 (Kaiser et al. 2020, SimPLe established 100k as the regime).
- **"Which method first reached super-human mean and median scores on Atari 100k?"** → `03` § C2 (Ye et al. 2021, EfficientZero). Later methods with higher mean scores: BBF (arXiv:2305.19452) and EfficientZero V2 (arXiv:2403.00564).
- **"What's the standard pixel-control benchmark for Dreamer / PlaNet / TD-MPC?"** → `03` § C3 (Tassa et al. 2018, DMControl).
- **"What's the MBPO theoretical contribution beyond Dyna?"** → `04` § D1 (Janner et al. 2019, branched-rollout error bound).
- **"How is offline MBRL different from online MBRL?"** → `04` § D2 (Yu et al. 2020 MOPO + Kidambi et al. 2020 MOReL).
- **"Soft uncertainty penalty vs hard threshold in offline MBRL?"** → `04` § D2 (MOPO is soft, MOReL is hard).
- **"What's the canonical MBRL survey?"** → `04` § D3 (Moerland et al. 2023, *Foundations and Trends*).
- **"Why does Dreamer use a recurrent + stochastic split?"** → `02` § B2 — RSSM keeps a deterministic GRU path for long-range planning and a stochastic path for distribution.
- **"What's the minimal hyper-parameter recipe for cross-domain world-model RL?"** → `02` § B5 (DreamerV3's single configuration).
- **"What's the right reading order for a curriculum module?"** → A1 (Sutton Dyna) → A3 (PETS) → D1 (MBPO theory) → B2 (PlaNet) → B5 (DreamerV3) → C2 (EfficientZero).

## Glossary

- **Branched rollout:** rollouts of length k from states sampled in the real replay buffer, used by MBPO to keep model error from compounding across the full horizon. Janner et al. (2019).
- **CEM (Cross-Entropy Method):** sampling-based trajectory optimizer; iteratively fits a Gaussian to the top-elite sampled action sequences. Used as the MPC planner in PETS and PlaNet.
- **DMControl:** DeepMind Control Suite. The canonical continuous-control benchmark for image-based MBRL evaluation. Tassa et al. (2018).
- **Dyna:** Sutton's 1990/1991 architecture for interleaving direct RL, model learning, and indirect (model-based) updates inside one acting loop.
- **Ensemble probabilistic dynamics:** N parallel NNs each outputting a Gaussian over next-state; the ensemble disagreement gives an epistemic-uncertainty estimate. Used by PETS, MBPO, MOPO.
- **MBPO (Model-Based Policy Optimization):** MBRL algorithm that runs SAC on short branched rollouts from an ensemble model. Janner et al. (2019).
- **MOPO / MOReL:** Offline-RL extensions of MBPO. MOPO uses soft uncertainty penalty on rewards; MOReL uses a hard threshold to terminate into a pessimistic absorbing state.
- **PETS (Probabilistic Ensembles with Trajectory Sampling):** Chua et al. (2018). Ensemble probabilistic dynamics + CEM-MPC. The canonical PETS reference. TS1 and TSinf are two variants of how trajectories are sampled through the ensemble.
- **PILCO:** Probabilistic Inference for Learning Control. GP-dynamics policy-search method. Deisenroth & Rasmussen (2011).
- **RSSM (Recurrent State-Space Model):** the dynamics architecture introduced by PlaNet, with both a deterministic GRU path and a stochastic latent path. Used by PlaNet, Dreamer v1/v2/v3.
- **SimPLe (Simulated Policy Learning):** Kaiser et al. (2020). PPO trained on rollouts from a learned video-prediction model on Atari with 100k agent steps (400k frames).
- **Symlog scaling:** signed-log transformation used by DreamerV3 to normalize prediction targets across rewards/returns with widely different magnitudes. Allows one hyperparameter configuration for more than 150 tasks.
- **TD-MPC:** Temporal-Difference Model Predictive Control. Hansen, Wang & Su (2022). Latent-dynamics MPC, planned by MPPI with CEM-style top-k elites, with a TD-learned terminal value function.
- **World Model (Ha-Schmidhuber):** VAE + MDN-RNN + small evolved controller; the deep-RL rebirth of model-based RL with full "training inside the model" demos.

## Verification & limits

- Citations resolved as of 2026-05-17.
- The current status of each entry is the `status:` field of `../bib_ledger.yml`; `/dossier-audit` upgrades an entry to `verified` after confirmation against the primary source.
- This synthesis is a snapshot. Dreamer v3, TD-MPC2, and EfficientZero v2-style work post-2023 may shift the SOTA frontier; recheck for any "current SOTA" claim.

**Independent audit, round 1 (2026-05-17):** A complementary-scope review pass focused on primary-source URLs + venue accuracy. Prior rounds covered none. Findings: 0 dropped, 0 corrected, 1 optional gloss. Optional gloss: World Models entry says "(NeurIPS 2018 preprint version)" — arXiv 1803.10122 is the March 2018 preprint; the NeurIPS 2018 conference paper was retitled "Recurrent World Models Facilitate Policy Evolution". Current phrasing left as-is but could be tightened. 15/18 entries fully verified end-to-end against arXiv; 2 institutional-PDF PILCO entries deferred to a future round; 1 Sutton 1991 ACM DOI verified at lower confidence. Recommendation: clean — stop here.

**Independent audit, round 2 (2026-05-17):** Mechanism-completeness pass via meta-audit. Prior rounds: R1 (URLs + venue accuracy). Findings on Topic 07: 0 dropped, 1 corrected (UPGRADE), 0 flagged. APPLIED: removed the `(unverified body claim)` hedge on PETS's "8-125× fewer samples on half-cheetah" result — the 8/125× quantitative claim IS in the abstract verbatim, so the hedge was unnecessarily conservative. Sampled entries (PETS, EfficientZero): both verified clean. Recommendation: clean — stop here.

## Attribution

Synthesized from a research dossier maintained by the research_toolkit
(`~/Claude/research_toolkit/`). URLs link to primary sources (arXiv, GitHub,
journal pages). No local file paths are referenced.
