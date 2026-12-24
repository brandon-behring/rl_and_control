# Nonlinear MPC with NLP Solvers — Research Synthesis

<!-- AGENT-INDEX: this folder is a self-contained reference for nonlinear MPC implemented as NLPs with interior-point / SQP solvers (IPOPT, acados, CasADi). Read this README first. -->

**Purpose:** primary-source-grounded reference for nonlinear model predictive control as a numerical optimization pipeline — discretization, NLP solvers, real-time iteration, modeling frameworks, and stability theory. Designed for dual consumption — humans (reading directly) and future LLM agents (grounding reasoning in this literature).
**Primary intended consumer:** future Claude Code / LLM agents working in adjacent control and RL projects who need detailed context on NMPC. Secondary consumers: humans reading the material directly.
**Self-containedness guarantee:** this folder has no hard dependence on sibling files outside itself. Move it elsewhere and it still works.
**Scope:** 1984-2022; the modern receding-horizon-NLP pipeline from Bock-Plitt direct multiple shooting through acados.
**Coverage:** 19 entries across 4 topic files; structured 5-bullet entries (Source / Code / Mechanism / Result / Status).
**Last updated:** 2026-12-24.

## Scope boundary

This folder covers **nonlinear MPC implemented as NLPs**: continuous-time
OCPs discretized by direct shooting / multiple shooting / collocation into a
finite-dimensional nonlinear program, then solved by interior-point or SQP
methods (IPOPT, HPIPM, structured QP solvers) using symbolic / AD frameworks
(CasADi, do-mpc, OpenOCL) and embedded toolchains (acados, ACADO, FORCES).
It also covers the stability theory — terminal cost / set arguments and
economic-MPC dissipativity — that justifies the receding-horizon controller
as a closed-loop feedback law.

This folder is **NOT**:

- **Linear MPC theory or QP solvers** — see `../04_linear_mpc/` for explicit
  MPC, multi-parametric QP, OSQP / qpOASES, and the linear-system stability
  results that NMPC stability proofs reduce to in the linear case.
- **MPC-RL hybrids** — differentiable MPC, MPC-as-policy, Q-learning with
  MPC roll-outs, terminal-cost learning. See `../08_mpc_rl_hybrids/`.
- **Stochastic / robust / mixed-integer MPC** — scenario-tree, tube,
  chance-constrained, and MINLP formulations are out of scope here.
- **Pure trajectory optimization** — iLQR, DDP, Crocoddyl, TrajOpt: these
  are one-shot OCP solvers without a receding horizon and live in robotics-
  flavored adjacent literature.
- **Reinforcement learning generally** — `../01_tabular_dp/`,
  `../02_dqn_family/`, `../03_policy_gradient_ac/`.

**Cross-vol overlap convention:** when an entry is methodologically
relevant to multiple dossiers, it lives in exactly one place. The
Rawlings-Mayne-Diehl textbook and CasADi paper are cited as adjacent
context in `../04_linear_mpc/` and `../08_mpc_rl_hybrids/` but their canonical
synthesis entry lives here.

## How this is organized

Sub-section anchors use a per-file letter prefix (`## A1.` in file 01, `## B1.`
in file 02, `## C1.` in file 03, `## D1.` in file 04). Lookup recipes below
reference these anchors.

| File | Topic | When to read |
|---|---|---|
| `01_formulation_and_solvers.md` | Discretization + NLP/QP solvers (anchors A1/A2/A3) | When you need to know what algorithm is solving the NLP and what linear-algebra runs underneath |
| `02_real_time_and_embedded.md` | RTI scheme + embedded toolkits (anchors B1/B2) | When deploying NMPC on hardware in real time |
| `03_modeling_frameworks.md` | CasADi + do-mpc + OpenOCL (anchor C1) | When choosing a symbolic / AD layer to build an NMPC problem |
| `04_stability_and_pedagogy.md` | Stability theorems + economic MPC + textbooks (anchors D1/D2/D3) | When you need a closed-loop stability guarantee or a textbook citation |

## Lookup recipes

- **"What's the foundational paper for direct multiple shooting?"** → `01_formulation_and_solvers.md` § A1 (Bock & Plitt 1984).
- **"What NLP solver do do-mpc and CasADi call?"** → `01_formulation_and_solvers.md` § A2 (IPOPT, Wächter & Biegler 2006).
- **"What solver is inside acados?"** → `01_formulation_and_solvers.md` § A3 (HPIPM, inside SQP or the real-time iteration; not IPOPT).
- **"What's the canonical NLP textbook for understanding IPOPT internals?"** → `01_formulation_and_solvers.md` § A2 (Biegler 2010).
- **"Where does the QP subproblem go inside acados?"** → `01_formulation_and_solvers.md` § A3 (HPIPM, Frison & Diehl 2020).
- **"Why is acados fast on small matrices?"** → `01_formulation_and_solvers.md` § A3 (BLASFEO, Frison et al. 2018).
- **"Who introduced the real-time iteration scheme?"** → `02_real_time_and_embedded.md` § B1 (Diehl, Bock, Schlöder, Findeisen, Nagy, Allgöwer 2002 = first application; Diehl, Bock & Schlöder 2005 = theoretical foundation).
- **"Which embedded NMPC toolkit should I use now (2026)?"** → `02_real_time_and_embedded.md` § B2 (acados, Verschueren et al. 2022).
- **"What's ACADO Toolkit?"** → `02_real_time_and_embedded.md` § B2 (Houska, Ferreau & Diehl 2011 — acados's predecessor).
- **"What's the commercial alternative to acados?"** → `02_real_time_and_embedded.md` § B2 (FORCES NLP / embotech FORCES PRO).
- **"What's CasADi and why does everyone use it?"** → `03_modeling_frameworks.md` § C1 (Andersson, Gillis, Horn, Rawlings & Diehl 2019).
- **"What's do-mpc?"** → `03_modeling_frameworks.md` § C1 (Lucia et al. 2017 — Python toolbox on CasADi).
- **"What gives NMPC a closed-loop stability guarantee?"** → `04_stability_and_pedagogy.md` § D1 (Mayne, Rawlings, Rao & Scokaert 2000 — three ingredients, four conditions).
- **"How do you construct a terminal cost / terminal set?"** → `04_stability_and_pedagogy.md` § D1 (Chen & Allgöwer 1998 quasi-infinite horizon).
- **"What's economic MPC?"** → `04_stability_and_pedagogy.md` § D2 (Diehl, Amrit & Rawlings 2011 + Angeli, Amrit & Rawlings 2012).
- **"What's the canonical NMPC textbook?"** → `04_stability_and_pedagogy.md` § D3 (Rawlings, Mayne & Diehl 2017).
- **"What's <ACRONYM>?"** → glossary below.

## Glossary

Canonical term + aliases + one-line definition. Resolves ambiguous lookups
without forcing the reader to search.

- **NMPC**: Nonlinear Model Predictive Control. Receding-horizon optimal-control feedback law where the prediction model and/or constraints are nonlinear, requiring an NLP solve per sampling instant.
- **OCP**: Optimal Control Problem. A continuous- or discrete-time problem of minimizing an integral cost subject to dynamics and constraints over a finite horizon.
- **NLP**: Nonlinear Program. A finite-dimensional optimization problem with nonlinear objective and/or constraints. The NMPC OCP becomes an NLP after direct transcription.
- **RTI**: Real-Time Iteration. The Diehl-Bock-Schlöder scheme of performing exactly one Newton-type step per sampling instant on a homotopy of OCPs.
- **SQP**: Sequential Quadratic Programming. NLP algorithm that solves a sequence of QP subproblems formed by Taylor-expanding the Lagrangian and linearizing constraints.
- **IPOPT**: Interior Point OPTimizer. Wächter-Biegler's primal-dual interior-point filter line-search NLP solver; the canonical large-scale NLP backend.
- **HPIPM**: High-Performance Interior-Point-Method. Frison-Diehl's structured QP solver targeting OCP-staircase QPs; the QP backend inside acados.
- **BLASFEO**: Basic Linear Algebra Subroutines For Embedded Optimization. Frison et al. hand-tuned dense BLAS/LAPACK kernels optimized for small (cache-resident) matrices.
- **CasADi**: Andersson et al.'s open-source symbolic / AD framework; the de-facto modeling layer for modern NMPC research code.
- **do-mpc**: Lucia et al.'s Python NMPC toolbox built on CasADi + IPOPT; supports multi-stage robust NMPC.
- **acados**: Verschueren et al.'s modular embedded NMPC framework written in C with Matlab/Python interfaces; successor to ACADO Toolkit.
- **Direct multiple shooting**: Bock & Plitt's OCP discretization that parameterizes controls piecewise and integrates dynamics in independent intervals with NLP equality constraints enforcing continuity.
- **Direct collocation**: OCP discretization that represents both states and controls by polynomials on finite elements, with collocation equations replacing the ODE.
- **Terminal cost / terminal set**: Stabilizing ingredients added to a finite-horizon NMPC that make the closed loop Lyapunov-stable (Mayne et al. 2000 framework).
- **Economic MPC**: NMPC variant where the stage cost is an economic objective rather than a tracking cost; the standard stability proof assumes strict dissipativity in place of a positive-definite stage cost.

## Verification & limits

- Citations resolved as of 2026-05-17 (compile date).
- The current status of each entry is the `status:` field of `../bib_ledger.yml`.
  The /dossier-audit phase upgrades an entry to `verified` after confirmation of
  title + first author + year + venue against the primary URL.
- This synthesis is a snapshot. acados, do-mpc, CasADi, and HPIPM are
  actively developed; the cited papers describe the canonical algorithmic
  designs but specific API details and performance numbers in those papers
  may drift relative to current releases.

**Independent audit, round 1 (2026-05-17):** A complementary-scope review pass focused on primary-source URLs + venue accuracy. Prior rounds covered none. Findings: 0 dropped, 1 corrected, 2 flagged. CORRECT: FORCES NLP publication year 2020 → 2017 (per DOI 10.1080/00207179.2017.1316017 and PDF filename Zanelli2017b.pdf; ledger venue now notes online-2017 / print-93(1):13-29-2020 split). FLAGs deferred to R2: HPIPM venue "IFAC World Congress 2020" not on arXiv; acados venue "Math Programming Computation 2022" not on arXiv — both plausible, need IEEE/Springer ToC confirmation. 18/19 entries SPOT-CHECK PASSED.

**Independent audit, round 2 (2026-05-17):** Mechanism-completeness pass via meta-audit. Prior rounds: R1 (URLs + venue accuracy). Findings on Topic 05: 0 dropped, 0 corrected, 0 flagged. Sampled entries (RTI 2005, HPIPM, MPPI): all mechanism descriptions verified verbatim against abstracts. Strongest mechanism-accuracy topic of the round. Recommendation: clean — stop here.

## Attribution

Synthesized from a research dossier maintained by the research_toolkit
(`~/Claude/research_toolkit/`) and the `rl_and_control` curriculum at
`~/rl_and_control`. URLs link to primary sources (arXiv, DOI, conference
proceedings, vendor websites). No local file paths are referenced.
