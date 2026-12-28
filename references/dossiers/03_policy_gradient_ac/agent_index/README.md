# Policy Gradient & Actor-Critic — Research Synthesis

<!-- AGENT-INDEX: this folder is a self-contained reference for policy-gradient and actor-critic methods. Read this README first. -->

**Purpose:** A primary-source-grounded reference for the policy-gradient and actor-critic family of RL algorithms — REINFORCE, the policy gradient theorem, TRPO/PPO, GAE, A2C/A3C/IMPALA, DDPG/TD3/SAC, and the major benchmarking + reproducibility studies. Designed for dual consumption — humans (reading directly) and future LLM agents (grounding reasoning in this literature).
**Primary intended consumer:** future Claude Code / LLM agents working in the `rl_and_control` curriculum or adjacent deep-RL projects who need primary-source-grounded context on PG/AC methods. Secondary consumers: humans reading the material directly.
**Self-containedness guarantee:** this folder has no hard dependence on sibling files outside itself. Move it elsewhere and it still works.
**Scope:** 1992-2021 PG/AC literature; ~23 entries across 4 topic files; structured 5-bullet entries (Source / Code / Mechanism / Result / Status).
**Last updated:** 2026-12-24.

## ⚠️ Scope boundary

This folder covers **policy-gradient and actor-critic methods**: algorithms that parameterize a policy and optimize it by following the gradient of expected return (with or without a critic baseline). It is NOT a general deep-RL survey; specifically out of scope:

- **Value-based / pure Q-learning methods** (DQN family, double Q-learning, Rainbow, distributional DQN). See sibling `02_dqn_family/` for those. PG/AC methods reference them when inheriting tricks (target networks, double-Q minimization in TD3) but those papers are filed under DQN.
- **Tabular / exact-MDP methods** (VI, PI, prioritized sweeping). See sibling `01_tabular_dp/`. The papers here use function approximation; tabular policy-gradient theory exists and is out of scope.
- **Pure model-based RL** (PETS, Dreamer, MBPO). See sibling `07_model_based_rl/`. Some entries here (REDQ in particular) are benchmarked against MBPO but the model-learning machinery is filed there.
- **RLHF for LLMs** — PPO-RLHF is a high-impact application but is filed in `manning_rlhf_book` and similar; not duplicated here.
- **IRL / imitation / GAIL** — separate objective (reward inference); out of scope.
- **Hierarchical RL / option-critic** — separate literature; out of scope.
- **Multi-agent PG** — MADDPG, MAPPO, COMA; out of scope.
- **Finite-sample / global-convergence PG theory** — Agarwal-Kakade et al. softmax PG convergence, mirror-descent PG; out of scope for this practitioner-facing dossier.

**Cross-vol overlap convention:** when a paper is methodologically relevant to multiple dossiers (e.g., REDQ touches Q-learning ensembles and SAC-style actor-critic), pick ONE primary location based on the claim_family declared in `bib_ledger.yml`. **Do NOT duplicate entries across dossiers** — the duplicate-detection rule lives here in the scope-boundary callout, not in the synthesis files.

## How this is organized

Sub-section anchors use a per-file letter prefix (`## A1.` in file 01, `## B1.` in file 02, `## C1.` in file 03, `## D1.` in file 04). Lookup recipes in this README reference these anchors.

| File | Topic | When to read |
|---|---|---|
| [`01_foundations.md`](01_foundations.md) | REINFORCE, PG theorem, actor-critic formalism, natural PG, deterministic PG (anchors A1–A4) | Start here for the mathematical foundation; any modern PG/AC paper assumes you know A1–A2. |
| [`02_trust_region_and_on_policy.md`](02_trust_region_and_on_policy.md) | TRPO/PPO/Truly-PPO, GAE, A3C/ACKTR/IMPALA/PPG (anchors B1–B3) | Read when implementing or comparing on-policy methods; PPO is the default on-policy baseline. |
| [`03_off_policy_continuous_action.md`](03_off_policy_continuous_action.md) | DDPG, TD3, SAC + SAC-Applications, D4PG, REDQ (anchors C1–C4) | Read when working on continuous-control with off-policy methods; SAC + TD3 are the default baselines. |
| [`04_benchmarking_and_reproducibility.md`](04_benchmarking_and_reproducibility.md) | rllab benchmark, Henderson reproducibility study, Implementation-Matters, Heess emergent locomotion (anchors D1–D3) | Read BEFORE drawing conclusions from any PG/AC empirical comparison — these papers document how brittle deep-PG results are. |

## Lookup recipes

Routes by question type. Each points to a specific file and section anchor.

- **"Where is the policy gradient theorem stated?"** → `01_foundations.md` § A2 (Sutton, McAllester, Singh, Mansour 2000).
- **"What's the canonical REINFORCE reference?"** → `01_foundations.md` § A1 (Williams 1992).
- **"Who proved actor-critic convergence with a linear critic?"** → `01_foundations.md` § A2 (Konda & Tsitsiklis 2000).
- **"What's the natural policy gradient?"** → `01_foundations.md` § A3 (Kakade 2001; Peters & Schaal 2008 for the natural actor-critic).
- **"Where's the deterministic policy gradient theorem?"** → `01_foundations.md` § A4 (Silver et al. 2014).
- **"What's the canonical TRPO paper?"** → `02_trust_region_and_on_policy.md` § B1 (Schulman et al. 2015).
- **"What's the canonical PPO paper?"** → `02_trust_region_and_on_policy.md` § B1 (Schulman et al. 2017).
- **"Does PPO actually enforce a trust region?"** → `02_trust_region_and_on_policy.md` § B1 (Wang et al. 2020 Truly-PPO argues no); cross-ref `04_benchmarking_and_reproducibility.md` § D2 (Engstrom et al. 2020).
- **"What's GAE / why does it matter?"** → `02_trust_region_and_on_policy.md` § B2 (Schulman et al. 2016).
- **"What's the difference between A3C and A2C?"** → `02_trust_region_and_on_policy.md` § B3 (Mnih et al. 2016; A2C is the synchronous variant of A3C, established by follow-up community implementations).
- **"What's IMPALA / V-trace?"** → `02_trust_region_and_on_policy.md` § B3 (Espeholt et al. 2018).
- **"What's ACKTR?"** → `02_trust_region_and_on_policy.md` § B3 (Wu et al. 2017).
- **"What's PPG?"** → `02_trust_region_and_on_policy.md` § B3 (Cobbe et al. 2020).
- **"What's the canonical DDPG paper?"** → `03_off_policy_continuous_action.md` § C1 (Lillicrap et al. 2016).
- **"How does TD3 fix DDPG's overestimation?"** → `03_off_policy_continuous_action.md` § C2 (Fujimoto et al. 2018 — twin critics, delayed actor updates, target smoothing).
- **"What's the canonical SAC paper?"** → `03_off_policy_continuous_action.md` § C3 (Haarnoja et al. 2018 ICML); see also `03_off_policy_continuous_action.md` § C3 (Haarnoja et al. 2018b for automatic temperature tuning).
- **"What's D4PG?"** → `03_off_policy_continuous_action.md` § C4 (Barth-Maron et al. 2018).
- **"What's REDQ and why does it matter?"** → `03_off_policy_continuous_action.md` § C4 (Chen et al. 2021 — model-free matches MBPO via UTD>>1 + Q-ensemble).
- **"Are PPO's gains over TRPO from the algorithm or the implementation?"** → `04_benchmarking_and_reproducibility.md` § D2 (Engstrom et al. 2020 — mostly the implementation).
- **"How reproducible are deep-RL results?"** → `04_benchmarking_and_reproducibility.md` § D2 (Henderson et al. 2018).
- **"What was the rllab benchmark?"** → `04_benchmarking_and_reproducibility.md` § D1 (Duan et al. 2016).
- **"Has PPO scaled to distributed-actor regimes?"** → `04_benchmarking_and_reproducibility.md` § D3 (Heess et al. 2017 distributed PPO).
- **"What's the right on-policy baseline today?"** → PPO with GAE: `02_trust_region_and_on_policy.md` § B1 + § B2.
- **"What's the right off-policy continuous-control baseline today?"** → SAC: `03_off_policy_continuous_action.md` § C3.
- **"What's the right TLDR comparison of TRPO/PPO/SAC/TD3?"** → check `04_benchmarking_and_reproducibility.md` § D2 (Henderson; Engstrom) — be skeptical of any single-seed comparison.

## Glossary

Canonical term + aliases + one-line definition.

- **REINFORCE**: the score-function policy-gradient estimator of Williams (1992); `∇θ J(θ) = E[∇θ log π(a|s) · R]`. Foundational; ancestor of all on-policy PG methods.
- **Policy Gradient Theorem (PGT)**: Sutton et al. 2000's result that the gradient of expected return can be written as an expectation over states and actions of `∇θ log π(a|s) · Q^π(s,a)`, with a compatible value-function approximator preserving unbiasedness.
- **Actor-Critic**: a PG variant where a learned value function (the "critic") provides a low-variance baseline or advantage estimate for actor (policy) updates. Konda & Borkar (SIAM J. Control Optim. 38(1), 94-123, 1999) proved convergence for lookup-table policies; Konda & Tsitsiklis (NIPS 1999) extended the analysis to parametrized policies with a linear critic.
- **GAE (Generalized Advantage Estimation)**: Schulman et al. 2016's exponentially-discounted sum of TD residuals controlled by parameter λ ∈ [0,1]; trades off bias and variance in advantage estimation. λ=0 → TD; λ=1 → Monte Carlo.
- **TRPO (Trust Region Policy Optimization)**: Schulman et al. 2015's policy-update method that maximizes a surrogate objective subject to a per-step KL-divergence constraint between old and new policy.
- **PPO (Proximal Policy Optimization)**: Schulman et al. 2017's simpler successor to TRPO that uses a clipped probability-ratio surrogate objective in place of the KL constraint, allowing multiple SGD epochs per rollout batch.
- **A3C / A2C**: Asynchronous Advantage Actor-Critic (Mnih et al. 2016) — multi-CPU asynchronous actor-critic. A2C is the synchronous variant established by community implementations as the standard baseline.
- **DDPG (Deep Deterministic Policy Gradient)**: Lillicrap et al. 2016's off-policy continuous-control actor-critic combining the deterministic policy gradient with DQN-style infrastructure (replay buffer + target networks).
- **TD3 (Twin Delayed DDPG)**: Fujimoto et al. 2018's three-trick fix to DDPG — twin Q-critics with min-of-two target, delayed actor updates, and target-policy smoothing — designed to combat Q-function overestimation.
- **SAC (Soft Actor-Critic)**: Haarnoja et al. 2018's off-policy actor-critic for the maximum-entropy RL objective; uses twin soft-Q critics and a stochastic Gaussian policy. Currently the default off-policy continuous-control baseline.
- **Maximum-Entropy RL**: the objective `E[sum_t r_t + α · H(π(·|s_t))]` — expected return plus an entropy bonus. Yields stochastic policies that explore by design; foundation of the SAC family.
- **V-trace**: IMPALA's (Espeholt et al. 2018) off-policy correction for the lag between trajectories generated by distributed actors and the centralized learner's current policy.
- **K-FAC / Natural-Gradient AC**: Kronecker-Factored Approximate Curvature applied to actor-critic in ACKTR (Wu et al. 2017); a tractable approximation to Fisher-information-preconditioned natural policy gradient.
- **Update-to-Data ratio (UTD)**: number of gradient updates per environment step. REDQ (Chen et al. 2021) shows UTD >> 1 with a Q-ensemble matches model-based sample efficiency.

## Verification & limits

- Citations resolved as of 2026-05-17.
- The current status of each entry is the `status:` field of `../bib_ledger.yml`; `/dossier-audit` upgrades an entry to `verified` after confirmation against the primary source.
- Quantitative claims in this synthesis (sample-efficiency ratios, throughput numbers) reproduce what the cited papers report in their abstracts; full numeric details require reading the bodies.
- This synthesis is a snapshot of the 1992-2021 PG/AC literature. The field continues to evolve (most actively in distributed implementations and entropy-regularized off-policy variants); periodic refresh recommended.

**Independent audit, round 1 (2026-05-17):** A complementary-scope review pass focused on primary-source URLs + venue accuracy. Prior rounds covered none. Findings: 0 dropped, 2 corrected, 1 flagged. CORRECTs were author-list fixes (Truly PPO: added missing author "Wen" → "Wang, He, Wen & Tan"; ACKTR: author-order swap to "Wu, Mansimov, Grosse, Liao & Ba"). FLAG is convention-question about algorithm acronyms vs canonical paper titles in display names (current convention preserved). 21/24 entries SPOT-CHECK PASSED. Recommendation: clean — stop here. Suggested next focus: code-repository availability + claim quantitative accuracy.

**Independent audit, round 2 (2026-05-17):** Mechanism-completeness pass via meta-audit covering all 10 topics. Prior rounds: R1 (URLs + venue accuracy). Findings on Topic 03: 0 dropped, 0 corrected, 0 flagged. Sampled entries (TRPO, GAE, REDQ): mechanism descriptions verified against abstracts. Recommendation: clean — stop here.

## Attribution

Synthesized from the research dossier at [`../dossier/`](../dossier/), itself populated from [`../bib_ledger.yml`](../bib_ledger.yml). URLs in entries link to primary sources (arXiv, DOI, conference proceedings). No local file paths are referenced.
