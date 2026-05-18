# Research Plan: Nonlinear Model Predictive Control with NLP Solvers

Build a curated, primary-source-grounded dossier covering nonlinear MPC — the
formulation and numerical solution of receding-horizon optimal control problems
where dynamics and/or constraints are nonlinear, solved as nonlinear programs
(NLPs) via interior-point or SQP methods. Scope: ~12-18 entries across 5
sub-areas feeding the Nonlinear MPC worksheet in `evidence_matrix.md`.

## Sub-areas

- A1. NMPC problem formulation, discretization & direct transcription
  - Source types: textbook chapter, journal (Automatica, J. Process Control),
    conference proceedings (CDC, IFAC)
  - Notes: Continuous-time OCP discretization via direct single shooting,
    direct multiple shooting (Bock & Plitt 1984), and direct collocation on
    finite elements (Biegler, Tsang). Sets up the NLP whose KKT system the
    A2/A3 solvers attack. Stability and recursive feasibility considerations
    deferred to A5.

- A2. NLP solver algorithms — interior-point & SQP
  - Source types: journal (Math. Programming, Math. Prog. Comp., SIAM
    J. Optim.), textbook
  - Notes: IPOPT primal-dual interior-point filter line-search (Wächter &
    Biegler 2006); SQP variants (active-set, exact-Hessian, quasi-Newton);
    HSL/MA27/MUMPS sparse linear solvers underneath. Biegler's NLP textbook
    is the standard reference unifying both families.

- A3. Real-time iteration & embedded NMPC frameworks
  - Source types: journal (J. Process Control, Math. Prog. Comp.), arXiv,
    open-source software paper
  - Notes: Real-time iteration scheme (Diehl, Bock, Schlöder 2002) which
    performs one Newton-type step per sampling instant, exploiting the
    parametric homotopy between consecutive OCPs. acados (Verschueren 2022)
    is the modern open-source embedded NMPC toolkit; precursors include
    qpOASES, ACADO Toolkit, and FORCES PRO.

- A4. Symbolic / algorithmic modeling frameworks
  - Source types: software journal article (Math. Prog. Comp., JOSS),
    open-source GitHub repository, conference proceedings (PSE, IFAC)
  - Notes: CasADi (Andersson 2019) provides automatic differentiation and a
    symbolic graph layer used by acados, do-mpc, and many research papers.
    do-mpc (Lucia, Tatulea-Codrean 2017) wraps CasADi for control engineers.
    openocl, Pyomo.DAE, and MPCTools are alternative or complementary
    frameworks.

- A5. Stability, recursive feasibility & economic NMPC
  - Source types: textbook, journal (Automatica, IEEE TAC, J. Process
    Control), arXiv
  - Notes: Terminal-cost / terminal-constraint stability arguments (Mayne
    et al. 2000 for linear-MPC; extended to NMPC by Magni, Allgöwer, Findeisen,
    De Nicolao, Scokaert). Economic MPC drops the tracking-stage cost in
    favor of an economic objective (Diehl, Amrit, Rawlings; Angeli & Rawlings).
    Rawlings-Mayne-Diehl textbook is the canonical theoretical reference,
    overlapping with linear MPC (`04_linear_mpc/`) but covering nonlinear
    extensions in dedicated chapters.

## Out-of-scope

- **Linear MPC theory & QP solvers** — Standard quadratic-program MPC with
  linear dynamics, polytopic constraints, and explicit/multiparametric MPC.
  Covered in `04_linear_mpc/`. Cited only as context for stability arguments.
- **MPC-RL hybrids** — Differentiable MPC, learned-cost MPC, MPC-as-policy,
  Q-learning with MPC roll-outs. Distinct methodological intent (data-driven
  policy improvement); covered in `08_mpc_rl_hybrids/`.
- **Pure trajectory optimization without receding horizon** — DDP, iLQR,
  direct shooting for one-shot trajectory generation (e.g., Crocoddyl,
  TrajOpt for robotics). Adjacent literature; not receding-horizon.
- **Stochastic / robust MPC** — Scenario-tree MPC, tube MPC, chance-constrained
  MPC. Distinct methodological family; deserves its own dossier.
- **Hybrid / mixed-integer MPC** — MIQP/MINLP formulations with discrete
  modes. Deferred; the NLP-solver focus here is on smooth nonlinear problems.
- **Distributed / hierarchical MPC** — Multi-agent and large-scale
  decomposition methods. Out of scope.
- **Reinforcement learning generally** — Tabular DP, DQN, policy gradient.
  Covered in `01_tabular_dp/`, `02_dqn_family/`, `03_policy_gradient_ac/`.

## Claim family taxonomy

- `formulation` — Discretization of continuous-time OCPs into NLPs:
  shooting, multiple shooting, direct collocation. Sets up the problem
  the solvers solve.
- `solver` — Generic NLP solver algorithms applied to NMPC: IPOPT,
  SQP, active-set, quasi-Newton, and the textbook treatments unifying
  them.
- `embedded` — Methods and software targeted at real-time embedded NMPC:
  the real-time iteration (RTI) scheme, code-generation toolchains
  (acados, ACADO, FORCES, qpOASES).
- `framework` — Symbolic modeling and AD frameworks used to build NMPC
  problems: CasADi, do-mpc, openocl, MPCTools.
- `stability` — Theoretical results on closed-loop stability and recursive
  feasibility of NMPC: terminal-cost arguments, dissipativity, economic
  MPC stability.
- `pedagogy` — Textbooks and survey treatments covering the full NMPC
  pipeline: Rawlings-Mayne-Diehl, Biegler NLP, Grüne-Pannek.

## Known landmark papers

- `andersson2019casadi` — Andersson, Gillis, Horn, Rawlings & Diehl
  "CasADi - A software framework for nonlinear optimization and optimal
  control" (Math. Prog. Comp. 2019). The dominant symbolic / AD layer for
  modern NMPC research code.
- `waechter2006ipopt` — Wächter & Biegler "On the implementation of an
  interior-point filter line-search algorithm for large-scale nonlinear
  programming" (Math. Programming 2006). IPOPT — the canonical large-scale
  NLP solver used inside most NMPC pipelines.
- `verschueren2022acados` — Verschueren et al. "acados: a modular open-source
  framework for fast embedded optimal control" (Math. Prog. Comp. 2022). The
  modern embedded NMPC toolkit; successor to ACADO Toolkit.
- `diehl2002realtime` — Diehl, Bock, Schlöder, Findeisen, Nagy & Allgöwer
  "Real-time optimization and nonlinear model predictive control of
  processes governed by differential-algebraic equations" (J. Process
  Control 2002). Defines the real-time iteration scheme.
- `rawlings2017mpc` — Rawlings, Mayne & Diehl "Model Predictive Control:
  Theory, Computation, and Design" 2nd ed. (Nob Hill 2017). Canonical
  theoretical reference; covers both linear and nonlinear MPC.
- `biegler2010nonlinear` — Biegler "Nonlinear Programming: Concepts,
  Algorithms, and Applications to Chemical Processes" (SIAM 2010). The
  standard NLP-side textbook; introduces interior-point and SQP methods at
  the level of detail needed to understand IPOPT internals.
