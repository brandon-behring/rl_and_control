# Research Plan: Linear Model Predictive Control with QP Solvers (OSQP, qpOASES, HPIPM)

Build a primary-source-grounded dossier covering linear (and linear time-varying)
MPC — the receding-horizon, constraint-aware control formulation whose online
computation reduces to a (parametric) convex quadratic program. Scope: ~15-20
papers/textbooks/software primaries across 5 sub-areas, intended to feed the
Linear MPC worksheet in `evidence_matrix.md` and ground the QP-solver-aware
Weeks of the curriculum.

## Sub-areas

- A1. LQR-to-MPC bridge & receding-horizon theory
  - Source types: textbook, journal (Automatica / IEEE TAC), foundational essay
  - Notes: how constrained-finite-horizon LQR becomes online MPC. Includes the
    Garcia/Prett/Morari 1989 survey that establishes the practitioner framing,
    the Bemporad-Morari explicit-MPC piecewise-affine result, and Mayne's
    Automatica 2014 survey of recent developments.

- A2. QP solver algorithms (OSQP, qpOASES, HPIPM, PIQP)
  - Source types: arXiv, journal (Math. Prog. Comput.), conference (IFAC, CDC), software docs
  - Notes: the three solvers in the topic string plus close cousins. Operator
    splitting (OSQP), parametric active-set (qpOASES), structure-exploiting
    interior-point with custom BLAS (HPIPM), proximal interior-point with
    PMM regularization (PIQP). Includes the embedded-MPC building blocks
    (CVXGEN, fast-MPC online IPM).

- A3. Stability & recursive feasibility guarantees
  - Source types: journal (Automatica), conference (CDC, ACC), textbook
  - Notes: terminal-cost / terminal-set constructions that prove asymptotic
    stability and recursive feasibility of receding-horizon control. Rawlings &
    Muske 1993, Mayne 2014 survey. Includes references to the canonical
    Rawlings-Mayne-Diehl textbook (2017) which collates the modern proofs.

- A4. Software libraries & MPC benchmarks
  - Source types: software docs, journal (Math. Prog. Comput., Control Eng. Pract.), GitHub
  - Notes: end-user toolboxes (acados, do-mpc, MPT3, FORCES Pro). Maros-
    Meszaros + mpc_qpbenchmark benchmark sets. CVXGEN-style code generation.
    These are how a linear MPC problem actually gets compiled and shipped.

- A5. Robust & tube MPC for linear systems
  - Source types: journal (Automatica, IEEE TAC), conference (CDC), textbook chapters
  - Notes: tube MPC for bounded-disturbance linear systems. Mayne-Seron-Rakovic
    2005, Rakovic et al. mRPI approximations. Excludes purely stochastic /
    chance-constrained MPC (out of scope here — different formulation).

## Out-of-scope

- **Nonlinear MPC and its solver stack (SQP, RTI, IPOPT, GRAMPC)** — covered
  in `05_nonlinear_mpc/`. Linear-MPC dossier touches RTI / acados only where
  they have first-class linear-QP support; the nonlinear formulation belongs
  elsewhere.
- **Stochastic / chance-constrained MPC** — covered in
  `kouvaritakis2016model` and in dedicated literature (Cannon, Kouvaritakis,
  Mesbah). Different uncertainty model and different solver requirements.
- **LQR / LQG without constraints** — the closed-form Riccati case is the
  topic of `06_lqr_lqg/`. Linear MPC's distinguishing feature is hard
  constraints making the closed-form solution piecewise affine instead.
- **Distributed / decentralized MPC** — Camponogara-Maestre body of work;
  deserves its own plan when it becomes relevant.
- **Hybrid / mixed-integer MPC (MLD, PWA prediction models)** — solver stack
  is mixed-integer QP, not pure QP. Borrelli-Bemporad-Morari (2017) is cited
  for context but the hybrid sub-area is deferred.
- **MPC-RL hybrids** — covered in `08_mpc_rl_hybrids/`. This dossier covers
  the classical control-theoretic linear-MPC pillar that RL hybrids extend.
- **Process-industry domain papers** — refinery / chemical-plant case studies
  citing MPC but not introducing new algorithmic ideas; cited only via the
  Garcia-Prett-Morari 1989 survey.

## Claim family taxonomy

- `foundation` — Foundational origin or canonical-survey papers that establish
  the formalism (Garcia-Prett-Morari 1989, Mayne 2014, Bemporad-Morari
  explicit-MPC).
- `solver` — A specific QP solver algorithm or software package targeting MPC
  (OSQP, qpOASES, HPIPM, PIQP, CVXGEN, fast-MPC).
- `stability` — Stability and recursive feasibility theory: terminal cost,
  terminal set, contraction-based proofs.
- `software` — End-user MPC software libraries / toolboxes / benchmark
  harnesses (acados, do-mpc, MPT3, mpc_qpbenchmark).
- `robust` — Robust / tube-based MPC formulations and their invariant-set
  computations (Mayne-Seron-Rakovic, Rakovic et al. mRPI).
- `pedagogy` — Textbook treatments that synthesize the canon (Rawlings-Mayne-
  Diehl 2017, Borrelli-Bemporad-Morari 2017, Kouvaritakis-Cannon 2016).

## Known landmark papers

- `stellato2020osqp` — Stellato, Banjac, Goulart, Bemporad & Boyd "OSQP: An
  Operator Splitting Solver for Quadratic Programs" (Math. Prog. Comput.
  2020). The de-facto reference operator-splitting QP solver for MPC.
- `ferreau2014qpoases` — Ferreau, Kirches, Potschka, Bock & Diehl "qpOASES:
  a parametric active-set algorithm for quadratic programming" (Math. Prog.
  Comput. 2014). The canonical online active-set QP solver for MPC.
- `frison2020hpipm` — Frison & Diehl "HPIPM: a high-performance quadratic
  programming framework for model predictive control" (IFAC 2020). The
  structure-exploiting interior-point QP solver for MPC.
- `rawlings2017model` (canonicalized 2026-06-24 to `rawlings2017mpc`, the single Rawlings key in
  `bibliography.bib`) — Rawlings, Mayne & Diehl "Model Predictive Control:
  Theory, Computation, and Design" 2nd ed. (Nob Hill 2017). The canonical
  modern textbook collating MPC stability and computation.
- `kouvaritakis2016model` — Kouvaritakis & Cannon "Model Predictive Control:
  Classical, Robust and Stochastic" (Springer 2016). Modern graduate
  textbook spanning robust + stochastic linear MPC.
- `borrelli2017predictive` — Borrelli, Bemporad & Morari "Predictive Control
  for Linear and Hybrid Systems" (Cambridge UP 2017). Treats explicit MPC,
  PWA prediction models, mp-QP machinery.
- `mayne2014model` — Mayne "Model predictive control: Recent developments
  and future promise" (Automatica 2014). The standard mid-2010s survey.
