# Research Plan: Linear Quadratic Regulator (LQR) and LQG Control

Build a curated, primary-source-grounded dossier covering linear quadratic
optimal control — the closed-form DP solutions for linear-Gaussian dynamics
with quadratic cost, and their modern reframing as a benchmark for
reinforcement learning. Scope: ~12-18 papers/textbook chapters across 5
sub-areas, intended to feed the LQR/LQG worksheet in `evidence_matrix.md`
and ground the linear-systems portion of the curriculum.

## Sub-areas

- A1. Classical LQR (continuous and discrete time)
  - Source types: journal (early 1960s control theory), textbook, conference
  - Notes: Kalman's 1960 LQR origin, the discrete- and continuous-time
    formulations, the algebraic and differential Riccati equations,
    state-feedback gain via P(A - BK). Finite-horizon vs infinite-horizon
    versions.

- A2. LQG and the Kalman filter (separation principle)
  - Source types: journal (Kalman 1960 Trans. ASME, Kalman-Bucy 1961),
    textbook (Anderson & Moore, Kwakernaak & Sivan)
  - Notes: state estimation under Gaussian noise; the separation principle
    that lets LQR-on-estimated-state achieve the optimal output-feedback
    cost when the cost is quadratic and noise is Gaussian.

- A3. Algebraic Riccati equation (ARE) theory and numerics
  - Source types: journal (SIAM J. Control, Automatica, IEEE TAC),
    textbook chapter, software documentation
  - Notes: existence/uniqueness of stabilizing solutions, Hamiltonian
    matrix and Schur decomposition, numerical algorithms (Laub 1979,
    Arnold-Laub 1984), structured Riccati solvers (SLICOT / Matlab `care`
    and `dare`).

- A4. LQR as RL benchmark (Recht / Fazel / Dean)
  - Source types: arXiv, ICML/NeurIPS proceedings, Annual Reviews
  - Notes: 2018-2020 wave of papers reframing LQR as the canonical
    continuous-control benchmark for RL — sample complexity of
    learning-to-control (Dean et al.), convergence of policy gradient on
    LQR (Fazel et al.), system-level synthesis (Anderson, Doyle et al.),
    and Recht's survey framing.

- A5. Textbook and pedagogical canon
  - Source types: textbook
  - Notes: Anderson & Moore "Optimal Control: Linear Quadratic Methods",
    Lewis, Vrabie & Syrmos "Optimal Control" 3rd ed., Kwakernaak & Sivan
    "Linear Optimal Control Systems", Bertsekas DP&OC Vol I (LQR
    chapter), Athans & Falb "Optimal Control" (historical).

## Out-of-scope

- **Nonlinear optimal control** — Pontryagin maximum principle for general
  nonlinear systems, indirect methods, calculus of variations. Lives in
  the nonlinear-MPC dossier (`05_nonlinear_mpc/`) and its broader
  optimal-control literature.
- **Model predictive control (MPC)** — receding-horizon constrained
  optimization. Covered in `04_linear_mpc/` and `05_nonlinear_mpc/`. LQR
  is the *unconstrained, infinite-horizon* limit of linear MPC; MPC
  literature lives elsewhere.
- **Adaptive LQR / online identification + control** — covered in
  `10_adaptive_control/`. Includes self-tuning regulators and
  certainty-equivalence adaptive control. Recht/Dean's "robust adaptive
  LQR" (2017-2018) is borderline; we include the sample-complexity papers
  here but not the broader adaptive-control canon.
- **H-infinity / robust control** — minimax disturbance attenuation rather
  than expected-quadratic cost. Different objective; out of scope.
- **Game-theoretic LQ (differential games)** — Isaacs / Basar-Olsder LQ
  zero-sum and team-game extensions. Distinct literature; deferred.
- **Discrete-state LQ / Markov jump LQ** — hybrid system variants; out.
- **Tabular MDPs** — covered in `01_tabular_dp/`. LQR's relationship to
  DP is conceptual (closed form on linear-Gaussian); the finite-state
  tabular literature is methodologically distinct.

## Claim family taxonomy

- `foundation` — Kalman's original LQR and Kalman-filter papers (1960-61)
  and their immediate successors that established the formalism.
- `algorithm` — Specific algorithms for computing LQR / LQG controllers:
  Riccati-equation solvers, Schur methods, doubling algorithms, system-
  level synthesis.
- `theory` — Existence, uniqueness, stability, and convergence results
  for the algebraic Riccati equation; separation principle proofs.
- `rl_benchmark` — Modern (2018+) papers treating LQR as a benchmark for
  reinforcement-learning sample complexity, policy gradient convergence,
  and learning-to-control.
- `pedagogy` — Textbooks and lecture notes; canonical pedagogical
  treatments of LQR/LQG. Not novel research; teaches the canon.

## Known landmark papers

- `kalman1960new` — Kalman 1960 "A New Approach to Linear Filtering and
  Prediction Problems", Trans. ASME J. Basic Eng. The Kalman filter.
- `kalman1961control` — Kalman 1960 (Boletín Soc. Mat. Mexicana 1960)
  "Contributions to the theory of optimal control". The LQR origin.
- `anderson2007optimal` — Anderson & Moore "Optimal Control: Linear
  Quadratic Methods", Dover republication 2007. Standard textbook.
- `lewis2012optimal` — Lewis, Vrabie & Syrmos "Optimal Control" 3rd ed.,
  Wiley 2012. The Part-II curriculum textbook.
- `kwakernaak1972linear` — Kwakernaak & Sivan "Linear Optimal Control
  Systems", Wiley 1972. The classical LQ reference.
- `recht2019tour` — Recht "A Tour of Reinforcement Learning: The View
  from Continuous Control", Annual Review of Control 2019. Frames LQR
  as the canonical RL benchmark for continuous control.
- `dean2020sample` — Dean, Mania, Matni, Recht & Tu "On the Sample
  Complexity of the Linear Quadratic Regulator", FoCM 2020. First
  end-to-end sample-complexity result for learning LQR from data.
- `fazel2018global` — Fazel, Ge, Kakade & Mesbahi "Global Convergence of
  Policy Gradient Methods for the Linear Quadratic Regulator", ICML
  2018. First proof that gradient methods on the (non-convex) LQR cost
  reach a globally optimal stabilizing controller.
