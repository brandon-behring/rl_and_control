# Tabular Dynamic Programming for RL — Research Synthesis

<!-- AGENT-INDEX: this folder is a self-contained reference for tabular DP. Read this README first. -->

**Purpose:** Curated primary-source synthesis of tabular dynamic programming as
applied to reinforcement learning — the exact-MDP, finite-state-and-action
foundation on which sample-based and approximate RL methods build. Designed for
dual consumption: humans (reading directly) and future LLM agents (grounding
reasoning in the canonical literature).
**Primary intended consumer:** future Claude Code / LLM agents working in the
`rl_and_control` curriculum (or adjacent RL / control projects) that need
detailed context on tabular DP. Secondary consumers: humans reading the
material as a study reference.
**Self-containedness guarantee:** this folder has no hard dependence on sibling
files outside itself. Move it elsewhere and it still works.
**Scope:** Tabular DP from Bellman 1957 through 2018 sample-complexity results.
6 sub-areas covering foundations, pedagogy, async / prioritized variants, and
complexity bounds.
**Coverage:** 13 entries across 3 topic files; structured 5-bullet entries
(Source / Code / Mechanism / Result / Status).
**Last updated:** 2026-05-17.

## ⚠️ Scope boundary

This dossier is about **tabular** DP — finite-state, finite-action MDPs solved
on a known transition kernel via exact value/policy iteration. It excludes:

- **Function approximation** in any form (linear FA, DQN, deep RL). The DQN
  family is covered in `../02_dqn_family/`; policy-gradient / actor-critic
  methods in `../03_policy_gradient_ac/`.
- **Model-free sample-based methods** — MC, TD, SARSA, Q-learning. Those use
  samples rather than a known model; different methodology family.
- **Continuous-state stochastic optimal control & LQR/LQG** — closed-form DP
  solutions on linear-Gaussian dynamics, covered in `../06_lqr_lqg/`.
- **POMDPs / partial observability** — belief-state DP is a distinct
  literature; deferred.
- **Model-based RL with learned dynamics** — Dyna, PETS, MBPO, Dreamer are in
  `../07_model_based_rl/`. They use a tabular-DP-shaped backbone but the model
  is learned, not known.
- **Approximate Dynamic Programming / Neuro-Dynamic Programming** — overlaps
  with function approximation and model-based RL; cited for context only.
- **Average-cost / undiscounted formulations** — theoretically distinct
  (no contraction); narrow specialization deferred.

**For adjacent topics in the same enrichment effort:**
- DQN family → `../02_dqn_family/`
- Policy gradient / actor-critic → `../03_policy_gradient_ac/`
- LQR / LQG → `../06_lqr_lqg/`
- Model-based RL → `../07_model_based_rl/`
- MPC+RL hybrids → `../08_mpc_rl_hybrids/`

**Cross-vol overlap convention:** when a paper is methodologically relevant to
multiple dossiers (e.g., Bertsekas DP&OC underlies tabular DP, model-based RL,
and MPC+RL convergence), the primary location is here for foundational
treatment; cross-references appear inline rather than duplicating entries.

## How this is organized

Sub-section anchors use a per-file letter prefix (`## A1.` in file 01, `## B1.`
in file 02, `## C1.` in file 03) — the same scheme used by the underlying
dossier at `../dossier/`. Lookup recipes below reference these anchors.

| File | Topic | When to read |
|---|---|---|
| `01_foundations_and_canon.md` | Bellman, Howard, Puterman, Bertsekas, Sutton & Barto, Silver (anchors A1./A2./A3./A4.) | Start here for the canonical theory + the standard textbook & lecture references |
| `02_async_and_prioritized.md` | Prioritized sweeping; real-time DP (anchors B1./B2.) | Read when you need DP variants that drop the uniform full-state sweep |
| `03_complexity_and_sample_bounds.md` | VI/PI iteration bounds; sample complexity with a generative model (anchors C1./C2.) | Read when you need worst-case iteration counts or sample-complexity results |

## Lookup recipes

- **"Who coined dynamic programming?"** → `01_foundations_and_canon.md` § A1 (Bellman 1957, *Dynamic Programming*).
- **"What is the Bellman equation?"** → `01_foundations_and_canon.md` § A1.
- **"Who introduced policy iteration?"** → `01_foundations_and_canon.md` § A2 (Howard 1960).
- **"Standard rigorous MDP reference?"** → `01_foundations_and_canon.md` § A2 (Puterman 1994).
- **"What's the canonical RL textbook chapter on DP?"** → `01_foundations_and_canon.md` § A4 (Sutton & Barto 2018, Chapter 4).
- **"Where is generalized policy iteration (GPI) defined?"** → `01_foundations_and_canon.md` § A4 (Sutton & Barto 2018) and § A2 (Howard's foundational alternation).
- **"What's a graduate-level theoretical reference for DP?"** → `01_foundations_and_canon.md` § A3 (Bertsekas DP&OC Vol I).
- **"Are there video lectures?"** → `01_foundations_and_canon.md` § A4 (Silver UCL course).
- **"What is prioritized sweeping?"** → `02_async_and_prioritized.md` § B1 (Moore & Atkeson 1993).
- **"What is real-time DP (RTDP)?"** → `02_async_and_prioritized.md` § B2 (Barto, Bradtke & Singh 1995).
- **"How many VI iterations does it take to reach ε-optimal?"** → `03_complexity_and_sample_bounds.md` § C1 (Tseng 1990).
- **"Best upper bound on policy iteration's iteration count?"** → `03_complexity_and_sample_bounds.md` § C1 (Scherrer 2013).
- **"VI complexity / decidability beyond discounted MDPs?"** → `03_complexity_and_sample_bounds.md` § C1 (Balaji et al. 2018).
- **"What's the sample complexity of solving an MDP with a generative model?"** → `03_complexity_and_sample_bounds.md` § C2 (Azar, Munos & Kappen 2013).
- **"Sharpest near-optimal sample bound for discounted MDP via a sampler?"** → `03_complexity_and_sample_bounds.md` § C2 (Sidford et al. 2018).
- **"What's the principle of optimality?"** → § Glossary; primary citation A1.
- **"What does GPI stand for?"** → § Glossary.
- **"What does it mean for an operator to be a contraction?"** → § Glossary.
- **"What's the discount factor γ doing in convergence rates?"** → § Glossary; primary citations C1 (Tseng) and C2 (Azar).
- **"Where do I find Bellman 1957 online?"** → A1 (Internet Archive scan).

## Glossary

- **Bellman equation**: the recursive optimality condition V*(s) = max_a [r(s,a) + γ Σ_s' P(s'|s,a) V*(s')]. Defines the optimal value function as a fixed point of an operator. Bellman 1957.
- **Principle of optimality**: an optimal policy has the property that, regardless of the initial state and decision, the remaining decisions must constitute an optimal policy with respect to the resulting state. Bellman 1957.
- **MDP (Markov Decision Process)**: 5-tuple (S, A, P, R, γ) with transition kernel P and reward R. Sutton & Barto 2018 Ch 3 for the RL-flavored definition; Puterman 1994 for the theoretical one.
- **Value iteration (VI)**: repeated application of the Bellman optimality operator until convergence; converges to V* at rate γ.
- **Policy iteration (PI)**: alternate exact policy evaluation with greedy policy improvement; converges in finite iterations for finite MDPs (Howard 1960).
- **Modified policy iteration (MPI)**: PI with truncated (rather than exact) policy evaluation. Puterman & Shin 1978; canonical treatment in Puterman 1994.
- **Generalized policy iteration (GPI)**: the broader template encompassing VI and PI — any process that interleaves policy evaluation steps with policy improvement steps. Sutton & Barto 2018.
- **Contraction operator**: an operator T such that ‖T(x) - T(y)‖ ≤ γ ‖x - y‖ for some γ < 1. The Bellman operator is a γ-contraction in the sup-norm on discounted-reward MDPs; this is what gives VI its geometric convergence rate.
- **Banach fixed-point theorem**: a contraction on a complete metric space has a unique fixed point, which iteration converges to geometrically. The standard convergence proof for VI invokes this.
- **Discount factor γ**: a parameter in [0, 1) that weights future rewards. Smaller γ → faster contraction, easier problem; γ → 1 → harder (no contraction). Convergence rates and sample-complexity bounds typically scale as polynomials in 1/(1-γ).
- **Generative model setting**: a sampling oracle that returns a single transition s' ~ P(·|s,a) for any (s,a) query. Used to define sample-complexity questions distinct from full model access. Azar et al. 2013.
- **Prioritized sweeping**: variant of DP that updates states in order of Bellman-residual magnitude, not uniformly. Moore & Atkeson 1993.
- **Real-time DP (RTDP)**: variant that updates only states reachable along greedy trajectories during action selection. Barto, Bradtke & Singh 1995.

## Verification & limits

- Citations resolved as of 2026-05-17.
- All 13 entries currently carry `Status: Unverified` — the `/dossier-audit`
  phase (Phase D of the rl_and_control enrichment plan) is responsible for
  WebFetch confirmation against the linked primary sources.
- Some classical references (Bellman 1957, Howard 1960) link to scanned or
  third-party-hosted full texts rather than publisher pages; these are stable
  but not the publisher's canonical URL.
- This synthesis is a snapshot of well-established literature; tabular DP is
  not a fast-moving field. Most entries pre-date 2020.

**Independent audit, round 1 (2026-05-17):** A complementary-scope review
pass focused on primary-source URLs + venue accuracy. Prior rounds covered
none. Findings: 0 dropped, 1 corrected, 0 flagged. The single CORRECT
swapped Silver's UCL course URL from `davidsilver.uk` (now a redirect)
to its current home `davidstarsilver.wordpress.com/teaching/`. 10/13
entries spot-check passed; 2 textbook publisher pages (Athena Scientific,
incompleteideas.net) were not WebFetch-tractable at audit time due to
cert/connection issues — bibliographic data is canonically attested
elsewhere. Recommendation: re-run with focus "completeness of mechanism
descriptions" in Round 2 (textbook venue accuracy can be deferred since
URLs are stable per Phase A).

**Independent audit, round 2 (2026-05-17):** Mechanism-completeness pass via meta-audit covering all 10 topics. Prior rounds: R1 (URLs + venue accuracy). Findings on Topic 01: 1 FLAG applied — Scherrer 2013 C1 mechanism narrowed from "VI / PI / modified PI broad operator class" to the abstract's actual scope (Howard's PI + Simplex-PI; broader extensions are body-level). Result text retains the improved O(m/(1-γ)·log(1/(1-γ))) bound which IS in the abstract. 0 dropped, 1 corrected, 0 flagged remaining.

## Attribution

Synthesized from a research dossier maintained by the research_toolkit
(`~/Claude/research_toolkit/`). URLs link to primary sources (arXiv, DOI,
publisher pages, Internet Archive). No local file paths are referenced
outside of the cross-links to sibling dossier topics.
