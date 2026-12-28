# Adaptive Control — Research Synthesis

<!-- AGENT-INDEX: this folder is a self-contained reference for adaptive control (MRAC, STR, L1, dual control). Read this README first. -->

**Purpose:** Curated synthesis of classical and modern adaptive control for the rl_and_control curriculum. Bridges classical control's adaptive-controller literature to modern stochastic MPC and learning-based control. Designed for dual consumption — humans (reading directly) and future LLM agents (grounding reasoning in this literature).
**Primary intended consumer:** future Claude Code / LLM agents working on rl_and_control adjacent topics (LQR/LQG, MPC, model-based RL, MPC+RL hybrids) who need adaptive-control context. Secondary consumers: humans reading the material directly.
**Self-containedness guarantee:** this folder has no hard dependence on sibling files outside itself. Move it elsewhere and it still works.
**Scope:** Classical adaptive control 1958-2010 + modern bridges to stochastic MPC + RL, with primary focus on MRAC, STR, L1 adaptive, and dual control.
**Coverage:** 20 entries (21 ledger rows) across 5 topic files; structured 5-bullet entries (Source / Code / Mechanism / Result / Status).
**Last updated:** 2026-12-24.

## ⚠️ Scope boundary

This folder covers controllers whose own parameters are adjusted online to maintain performance despite plant uncertainty: direct MRAC, indirect self-tuning regulators, L1 adaptive control, and the dual-control formulation that subsumes them. It does NOT cover:

- **Reinforcement learning / approximate DP / actor-critic methods** — see [`../../02_dqn_family/`](../../02_dqn_family/), [`../../03_policy_gradient_ac/`](../../03_policy_gradient_ac/), and [`../../07_model_based_rl/`](../../07_model_based_rl/). Adaptive Dynamic Programming overlaps conceptually but lives there.
- **LQR / LQG fixed-gain optimal control** — see [`../../06_lqr_lqg/`](../../06_lqr_lqg/). LQR is the certainty-equivalent target of many indirect adaptive controllers but the design itself is non-adaptive.
- **Linear / nonlinear MPC** — see [`../../04_linear_mpc/`](../../04_linear_mpc/) and [`../../05_nonlinear_mpc/`](../../05_nonlinear_mpc/). Standard MPC assumes a fixed model; the *stochastic-MPC-with-active-learning* sub-line (Mesbah 2018) is included here as it descends from dual control.
- **MPC+RL hybrids** — see [`../../08_mpc_rl_hybrids/`](../../08_mpc_rl_hybrids/). Differentiable-MPC / TD-MPC sit there, not here.
- **Gain scheduling, ILC, extremum seeking, pure system identification** — out of scope per `research_plan.md`.

## How this is organized

Sub-section anchors use a per-file letter prefix: `## A1.` in file 01, `## B1.` in file 02, `## C1.` in file 03, etc. — mirroring the dossier convention.

| File | Topic | When to read |
|---|---|---|
| `01_mrac_foundations.md` | MIT rule + Lyapunov redesign + stable-MRAC canon (A1-A3) | Studying direct-MRAC theory or stability proofs |
| `02_self_tuning_regulators.md` | STR origin + indirect-adaptive textbooks (B1-B2) | Studying recursive ID + certainty-equivalent control |
| `03_robustness_modifications.md` | Rohrs counterexample + σ-modification + retrospective diagnosis (C1-C3) | Understanding why naive MRAC fails and which fix to use |
| `04_l1_adaptive_control.md` | L1 architecture + monograph + NASA AirSTAR flights + critique (D1-D4) | Designing a modern adaptive controller with transient-performance bounds |
| `05_dual_control_and_bridges.md` | Fel'dbaum dual control + Mesbah stochastic MPC + Annaswamy history + Krstić backstepping (E1-E4) | Connecting classical adaptive control to modern stochastic MPC / RL exploration |

## Lookup recipes

- **"Where does MRAC come from?"** → `01_mrac_foundations.md` § A1 (Whitaker, Yamron & Kezer 1958).
- **"Why doesn't the MIT rule always work?"** → `01_mrac_foundations.md` § A2 (Parks 1966) + `03_robustness_modifications.md` § C3 (Anderson 2005).
- **"Canonical stability proof for MRAC?"** → `01_mrac_foundations.md` § A3 (Narendra & Annaswamy 1989).
- **"What's the indirect-adaptive analog of MRAC?"** → `02_self_tuning_regulators.md` § B1 (Åström & Wittenmark 1973).
- **"Best graduate textbook on adaptive control overall?"** → `02_self_tuning_regulators.md` § B2 (Åström & Wittenmark 1995) or `03_robustness_modifications.md` § C3 (Ioannou & Sun 1996).
- **"What's the Rohrs counterexample?"** → `03_robustness_modifications.md` § C1 (Rohrs et al. 1985).
- **"What's σ-modification?"** → `03_robustness_modifications.md` § C2 (Ioannou & Kokotović 1984).
- **"What advantage over MRAC does L1 adaptive control claim, and who disputes it?"** → `04_l1_adaptive_control.md` § D1 (Cao & Hovakimyan 2008) and § D4 (Ioannou et al. 2014; Ortega & Panteley 2016).
- **"Where's the L1 reference book?"** → `04_l1_adaptive_control.md` § D2 (Hovakimyan & Cao 2010).
- **"Has L1 adaptive control flown on real aircraft?"** → `04_l1_adaptive_control.md` § D3 (Gregory et al. 2009, 2010 NASA AirSTAR).
- **"What is dual control?"** → `05_dual_control_and_bridges.md` § E1 (Fel'dbaum 1960).
- **"How does adaptive control connect to stochastic MPC?"** → `05_dual_control_and_bridges.md` § E2 (Mesbah 2018).
- **"How does adaptive control connect to RL?"** → `05_dual_control_and_bridges.md` § E3 (Annaswamy & Fradkov 2021).
- **"What's the canonical reference for adaptive control of nonlinear plants?"** → `05_dual_control_and_bridges.md` § E4 (Krstić, Kanellakopoulos & Kokotović 1995).
- **"What's the difference between direct and indirect adaptive control?"** → Glossary entries below.
- **"What's the difference between certainty-equivalent, cautious, and dual control?"** → `05_dual_control_and_bridges.md` § E2 (Mesbah 2018 survey defines the taxonomy).
- **"Why does L1 adaptive use a low-pass filter?"** → `04_l1_adaptive_control.md` § D1; its authors claim that the filter decouples adaptation rate from robustness via a small-gain (L1-norm) condition; § D4 has the critique.

## Glossary

- **MRAC** — Model-Reference Adaptive Control. A reference model defines desired closed-loop response; an adaptation law adjusts controller gains to drive tracking error to zero. *Direct* MRAC updates controller parameters directly; *indirect* MRAC estimates plant parameters first.
- **MIT rule** — Original 1958 gradient-descent adaptation law (Whitaker). Adjusts controller gain proportional to error × sensitivity derivative. Heuristic; can be unstable per Parks 1966.
- **STR** — Self-Tuning Regulator (Åström & Wittenmark 1973). Indirect adaptive: recursive least-squares plant ID combined with minimum-variance control using the parameter estimate as if it were truth (certainty equivalence).
- **L1 adaptive control** — Cao-Hovakimyan architecture inserting a low-pass filter between the adaptive law and the plant input; its authors derive a priori transient-performance bounds and claim that it decouples adaptation rate from robustness; the claim is disputed.
- **Dual control** — Fel'dbaum 1960 framing of stochastic optimal control with unknown parameters as a dynamic program where the control input has both a *directing* effect (regulate the plant) and a *probing* effect (reduce parameter uncertainty). Computationally intractable in general.
- **Certainty equivalence** — Solve the control problem as if the current parameter estimate were the true parameter. The STR and most practical adaptive controllers do this.
- **Cautious control** — Account for parameter uncertainty in the cost but not for the information gained by future probing actions. Sits between certainty-equivalent and full dual control.
- **σ-modification** — Ioannou-Kokotović 1984. Adds a leakage term `−σ·θ̂` to the adaptive law that bounds parameter estimates and prevents drift under unmodeled dynamics + disturbances.
- **e-modification** — Narendra-Annaswamy 1987 variant of σ-modification where the leakage coefficient depends on the tracking error magnitude.
- **Persistence of excitation (PE)** — Condition on the regressor signal that guarantees parameter convergence in adaptive identification; absent PE, σ/e-modifications still give bounded but possibly non-convergent estimates.
- **Rohrs counterexample** — Rohrs, Valavani, Athans & Stein 1985. Explicit MRAC failure under unmodeled dynamics, from a sinusoidal reference or from an output disturbance; catalyzed the robust-adaptive-control program.

## Verification & limits

- The current status of each citation is the `status:` field of `../bib_ledger.yml`. A link that resolves does not show that it opens the right paper: compare title and first author (one Crossref request per DOI) before marking a row verified.
- Translated work (Fel'dbaum dual control) cites the canonical Russian-language venue; English translations in Automation and Remote Control are the standard cited source.
- No quantitative performance claims are made in this synthesis (the literature reports application-specific numbers; we cite mechanisms, not results percentages).

**Independent audit, round 1 (2026-05-17):** A complementary-scope review pass focused on primary-source URLs + venue accuracy. Prior rounds covered none. Findings: 0 dropped, 4 corrected, 2 flagged. CORRECTs: (1) Åström & Wittenmark 1973 STR DOI suffix corrected from 90062-8 → 90073-3 (canonical Automatica 9(2):185-199); (2) Whitaker 1958 NTRS URL was 404 — replaced with Google Scholar lookup link; (3) Goodwin & Sin 1984 archive.org URL was 404 (likely Dover-reprint copyright takedown) — replaced with Dover product page; (4) Fel'dbaum 1960 mathnet `at12303` URL was 404 — replaced with Wikipedia dual-control-theory page as stable secondary (1960 Part I citation text preserved). 14/18 entries verified or SPOT-CHECK PASSED via DOI redirect resolution.

**Independent audit, round 2 (2026-05-17):** Mechanism-completeness pass via meta-audit. Prior rounds: R1 (URLs + venue accuracy). Findings on Topic 10: 0 dropped, 0 corrected, 0 flagged. The L1 IEEE TAC paper (Cao-Hovakimyan 2008) was redirect-blocked in the meta-audit budget; mechanism description (low-pass filter decoupling adaptation from robustness + L1-norm small-gain) is standard textbook L1, not flagged. Sample is thin on Topic 10 due to redirect; recommend a targeted re-audit focused on the L1 architecture algorithmic claims if higher confidence is needed. No fixes applied this round.

## Attribution

Synthesized from a research dossier maintained by the research_toolkit (`~/Claude/research_toolkit/`). URLs link to primary sources (IEEE TAC DOIs, Automatica DOIs, NASA NTRS, SIAM, arXiv). No local file paths are referenced.
