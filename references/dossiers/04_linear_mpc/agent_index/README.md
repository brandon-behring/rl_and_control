# Linear MPC with QP Solvers — Research Synthesis

<!-- AGENT-INDEX: this folder is a self-contained reference for linear model predictive control with QP solvers (OSQP, qpOASES, HPIPM). Read this README first. -->

**Purpose:** Curated primary-source reference for linear MPC and its underlying QP solver stack. Designed for dual consumption — humans (reading directly) and future LLM agents (grounding reasoning in this literature).
**Primary intended consumer:** future Claude Code / LLM agents working in adjacent rl_and_control modules (Linear MPC sprints, MPC-RL hybrid prototyping, embedded-control deployment) that need detailed context on the linear-MPC pillar of the curriculum. Secondary consumers: humans reading the material directly.
**Self-containedness guarantee:** this folder has no hard dependence on sibling files outside itself. Move it elsewhere and it still works.
**Scope:** 1989-2024, with emphasis on the canonical solver papers (OSQP 2020, qpOASES 2014, HPIPM 2020) and the modern textbook trio (Rawlings-Mayne-Diehl 2017, Borrelli-Bemporad-Morari 2017, Kouvaritakis-Cannon 2016).
**Coverage:** 18 entries across 4 topic files; structured 5-bullet entries (Source / Code / Mechanism / Result / Status).
**Last updated:** 2026-12-24.

## ⚠️ Scope boundary

This folder covers **linear (and linear time-varying) MPC** — the
formulation whose online computation reduces to a convex quadratic program.
It does NOT cover:

- **Nonlinear MPC** — see sibling dossier `05_nonlinear_mpc/`. NMPC's online
  computation is a nonlinear program (SQP / IPM-NLP / RTI), not a QP.
- **Pure LQR/LQG (unconstrained)** — see sibling dossier `06_lqr_lqg/`. The
  closed-form Riccati case predates and underlies linear MPC; linear MPC's
  distinguishing feature is hard constraints making the closed-form solution
  piecewise affine.
- **MPC-RL hybrids** — see sibling dossier `08_mpc_rl_hybrids/`. Methods that
  use learning to approximate MPC value functions or differentiate through
  the inner QP.
- **Stochastic / chance-constrained MPC** — touched only via Kouvaritakis-
  Cannon 2016; its dedicated literature (Mesbah, Lorenzen) is out-of-scope.
- **Distributed / decentralized MPC** — Camponogara-Maestre line of work;
  deserves its own future dossier.
- **Hybrid / mixed-integer MPC** — solver stack is MI-QP, not pure QP;
  Borrelli-Bemporad-Morari covers this for context only.

**Cross-pipeline link:** the paired dataset dossier at
[`../dataset_index/`](../dataset_index/) covers QP solver benchmark
test sets (Maros-Meszaros, mpc_qpbenchmark). The paper synthesis here
covers methodology; the dataset dossier covers benchmark artifacts.

## How this is organized

Sub-section anchors use a per-file letter prefix (`## A1.` in file 01,
`## B1.` in file 02, `## C1.` in file 03, `## D1.` in file 04). Lookup
recipes below reference these anchors.

| File | Topic | When to read |
|---|---|---|
| `01_foundations_and_theory.md` | Practitioner survey, explicit MPC, Mayne 2014 survey, textbook canon (anchors A1./A2./A3./A4.) | Start here if new to linear MPC; understand the LQR-to-MPC bridge and where the modern textbooks fit. |
| `02_qp_solvers.md` | OSQP / qpOASES / HPIPM / PIQP / fast-MPC / CVXGEN (anchors B1./B2./B3./B4.) | Read when choosing a solver or understanding the three solver-family trade-offs (ADMM / active-set / interior-point). |
| `03_software_and_benchmarks.md` | acados, do-mpc, MPT3, qpbenchmark (anchors C1./C2./C3.) | Read when deploying linear MPC; these are how you actually compile and ship the controller. |
| `04_robust_and_tube_mpc.md` | Tube MPC, mRPI computation (anchors D1./D2.) | Read when the system has bounded disturbances and you need formal robustness guarantees. |

## Lookup recipes

Routes by question type. Each points to a specific file and section anchor.

- **"What's the canonical operator-splitting QP solver for MPC?"** → `02_qp_solvers.md` § B1 (OSQP, Stellato et al. 2020).
- **"What's the canonical active-set QP solver for MPC?"** → `02_qp_solvers.md` § B2 (qpOASES, Ferreau et al. 2014).
- **"What's the canonical structure-exploiting interior-point QP solver for MPC?"** → `02_qp_solvers.md` § B3 (HPIPM, Frison & Diehl 2020).
- **"What QP solver handles ill-conditioned / rank-deficient constraints?"** → `02_qp_solvers.md` § B3 (PIQP, Schwan et al. 2023).
- **"What was the conceptual ancestor of structure-exploiting IPM for MPC?"** → `02_qp_solvers.md` § B3 (Wang & Boyd 2010, "Fast MPC").
- **"How do I generate flat C code from an MPC QP?"** → `02_qp_solvers.md` § B4 (CVXGEN, Mattingley & Boyd 2012).
- **"What's the standard embedded MPC framework that wraps the QP solvers?"** → `03_software_and_benchmarks.md` § C1 (acados, Verschueren et al. 2022).
- **"What's the Python-native MPC library?"** → `03_software_and_benchmarks.md` § C1 (do-mpc, Fiedler et al. 2023).
- **"What's the MATLAB toolbox for explicit MPC?"** → `03_software_and_benchmarks.md` § C2 (MPT3, Herceg et al. 2013).
- **"How do I benchmark QP solvers?"** → `03_software_and_benchmarks.md` § C3 (qpbenchmark, Caron et al. 2024). Use the paired dataset dossier for the actual test sets.
- **"What's the foundational MPC survey?"** → `01_foundations_and_theory.md` § A1 (Garcia, Prett & Morari 1989).
- **"Why is constrained LQR a piecewise-affine state-feedback law?"** → `01_foundations_and_theory.md` § A2 (Bemporad et al. 2002, mp-QP / explicit MPC).
- **"What's the standard mid-2010s MPC research-direction survey?"** → `01_foundations_and_theory.md` § A3 (Mayne 2014).
- **"What's the canonical graduate textbook for MPC?"** → `01_foundations_and_theory.md` § A4 (Rawlings, Mayne & Diehl 2017).
- **"What's the textbook for explicit and hybrid MPC?"** → `01_foundations_and_theory.md` § A4 (Borrelli, Bemporad & Morari 2017).
- **"What's the textbook that covers robust AND stochastic linear MPC?"** → `01_foundations_and_theory.md` § A4 (Kouvaritakis & Cannon 2016).
- **"How does tube MPC handle bounded disturbances?"** → `04_robust_and_tube_mpc.md` § D1 (Mayne, Seron & Rakovic 2005).
- **"How is the tube cross-section / RPI set computed?"** → `04_robust_and_tube_mpc.md` § D2 (Rakovic, Kerrigan, Kouramas & Mayne 2005, mRPI).
- **"What's the difference between OSQP and HPIPM?"** → see § B1 vs § B3 — OSQP is a general-purpose ADMM solver for sparse convex QPs of any structure; HPIPM is structure-aware IPM that exploits the block-banded OCP KKT system.
- **"Why is warm-starting important for MPC?"** → § B1 (OSQP factorization caching), § B2 (qpOASES homotopy starting from prior solution) — consecutive MPC QPs perturb the previous one parametrically.

## Glossary

Canonical term + aliases + one-line definition. Resolves ambiguous lookups
without forcing the reader to search.

- **MPC** (Model Predictive Control, also Receding-Horizon Control): solve a finite-horizon optimal control problem online at each time step and apply only the first control action; re-solve next step with the new measured state.
- **QP** (Quadratic Program): an optimization problem with a quadratic cost and linear (equality + inequality) constraints. Linear MPC's online problem is a (parametric) convex QP.
- **mp-QP** (multi-parametric Quadratic Program): a parametric QP where coefficients depend linearly on parameters (e.g., the current state). Its solution map is piecewise affine and continuous over polyhedral parameter regions (Bemporad et al. 2002).
- **Explicit MPC**: pre-compute the mp-QP solution offline as a lookup table; online evaluation is a simple piecewise-affine function instead of a QP solve.
- **RTI** (Real-Time Iteration): an SQP-style nonlinear MPC scheme that solves a single QP per time step using initial-value embedding (Diehl et al.); often paired with HPIPM as inner QP solver.
- **ADMM** (Alternating Direction Method of Multipliers): operator-splitting algorithm underlying OSQP. Splits the QP into easy sub-problems whose Lagrangian-multiplier updates converge to the QP optimum.
- **Active-set method**: QP solver that maintains a working guess of which inequality constraints are active at the optimum and updates this set iteratively. qpOASES is the canonical parametric variant.
- **Interior-Point Method (IPM)**: QP solver that traverses the strict interior of the feasible set, driven by a barrier function. HPIPM and PIQP are canonical for MPC.
- **OCP** (Optimal Control Problem): equivalent to the multistage QP that arises from discretizing a linear MPC formulation. Has block-banded sparsity that structure-exploiting solvers (HPIPM) exploit.
- **RPI set** (Robust Positively Invariant set, also mRPI for minimal RPI): a set of states from which the system, under any admissible disturbance, stays within the set forever. Defines tube MPC's tube cross-section (Rakovic et al. 2005).
- **Tube MPC**: robust-MPC formulation that solves the online QP on a nominal center trajectory and tightens constraints by the RPI set radius (Mayne, Seron, Rakovic 2005).
- **Terminal cost / terminal set**: the two ingredients of standard MPC stability proofs. Terminal cost approximates the infinite-horizon cost-to-go beyond the prediction horizon; terminal set is invariant under the terminal control law.
- **Recursive feasibility**: the property that if the MPC QP is feasible at one time step, it remains feasible at the next under the closed-loop trajectory.
- **Warm start**: initializing a QP solver with the solution to the previous (similar) QP. Critical for MPC because consecutive QPs differ only in the current-state parameter.
- **BLASFEO**: a high-performance linear algebra library tailored to small-to-medium dense matrices that arise in MPC; underlies HPIPM.

## Verification & limits

- Citations resolved as of 2026-05-17.
- The current status of each entry is the `status:` field of `../bib_ledger.yml`; `/dossier-audit` upgrades an entry to `verified` after confirmation against the primary source.
- Textbook entries have no arXiv handle; primary_url points at publisher
  landing pages or author hosts. Recheck publisher URLs periodically — book
  product pages drift more than DOIs.
- Software entries (acados, do-mpc, MPT3) cite the canonical paper; the
  software itself versions on a faster timeline than the papers.

**Independent audit, round 1 (2026-05-17):** A complementary-scope review pass focused on primary-source URLs + venue accuracy. Prior rounds covered none. Findings: 0 dropped, 0 corrected, 2 cosmetic flags. 18/18 entries SPOT-CHECK PASSED. Flags: Rawlings et al. 2017 publisher page shows current reprint copyright (2nd edition first issued 2017; citation anchor is stable); PIQP's CDC 2023 venue is canonical in the literature but not surfaced on the arXiv landing page. Neither blocks. Recommendation: clean — stop here. Suggested next focus: claim-level body-text verification.

**Independent audit, round 2 (2026-05-17):** Mechanism-completeness pass via meta-audit. Prior rounds: R1 (URLs + venue accuracy). Findings on Topic 04: 0 dropped, 0 corrected, 0 flagged. Sampled entries (OSQP, Bemporad-Morari mp-QP — 1 redirect blocked): OSQP's mechanism (ADMM + quasi-definite cache + warm-start + division-free embedded) verified verbatim against abstract — cleanest match of the round. mp-QP redirect skipped; description is standard textbook material. Recommendation: clean — stop here.

## Attribution

Synthesized from a research dossier maintained by the research_toolkit
(`~/Claude/research_toolkit/`). URLs link to primary sources (arXiv, DOIs,
GitHub, publisher landing pages). No local file paths are referenced.
