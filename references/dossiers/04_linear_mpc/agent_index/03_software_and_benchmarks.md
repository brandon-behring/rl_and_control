# Linear MPC — Software Libraries & Benchmarks

Five-bullet syntheses for the embedded MPC frameworks (acados, do-mpc), the
explicit-MPC toolbox (MPT3), and the QP solver benchmark harness.

## C1. Embedded MPC frameworks

- **acados** — Verschueren, Frison, Kouzoupis, Frey, van Duijkeren, Zanelli, Novoselnik, Albin, Quirynen & Diehl (Math. Prog. Comput. 2022).
  - **Source:** https://arxiv.org/abs/1910.13753
  - **Code:** https://github.com/acados/acados
  - **Mechanism:** Modular C library of optimal-control solvers (SQP, real-time iteration, condensing, partial condensing). Delegates the inner QP to a swappable backend — HPIPM (default), qpOASES, OSQP, DAQP — via a uniform interface. High-level modeling via CasADi + MATLAB/Python wrappers.
  - **Result:** First widely-adopted embedded-OCP framework with high-level (MATLAB/Python/CasADi) modeling AND swappable inner-QP solver. Canonical bridge from MPC algorithm research to deployable code. Standard tool for nonlinear-MPC deployment but fully supports linear MPC as a special case.
  - **Status:** Unverified.

- **do-mpc** — Fiedler, Karg, Lüken, Brandner, Heinlein, Brabender & Lucia (Control Eng. Pract. 2023).
  - **Source:** https://doi.org/10.1016/j.conengprac.2023.105676
  - **Code:** https://github.com/do-mpc/do-mpc
  - **Mechanism:** Python toolbox for nonlinear/robust MPC built on CasADi for symbolic modeling and IPOPT / qpOASES / acados as solver backends. Unified API for nominal, multi-stage robust, and stochastic-scenario MPC; integrated moving-horizon estimation.
  - **Result:** First Python-native MPC library targeting reproducibility (FAIR principles — Findable, Accessible, Interoperable, Reusable). Actively maintained at TU Dortmund.
  - **Status:** Unverified.

## C2. Explicit MPC toolbox

- **MPT3 — Multi-Parametric Toolbox 3.0** — Herceg, Kvasnica, Jones & Morari (ECC 2013).
  - **Source:** https://doi.org/10.23919/ECC.2013.6669862
  - **Code:** — (toolbox at mpt3.org; no widely-known git mirror)
  - **Mechanism:** MATLAB toolbox for modeling, control, analysis, and deployment of constrained optimal controllers. Reference implementation of the Bemporad-Morari mp-QP machinery: takes a linear (or PWA) MPC formulation and returns the piecewise-affine explicit-MPC controller. Includes a powerful computational-geometry library for polyhedral set operations.
  - **Result:** Standard MATLAB toolbox for explicit-MPC computation and PWA region analysis. Used widely in academic explicit-MPC research and teaching.
  - **Status:** Unverified.

## C3. QP solver benchmark

- **qpbenchmark** — Caron et al. (community-maintained, 2024).
  - **Source:** https://github.com/qpsolvers/qpbenchmark
  - **Code:** https://github.com/qpsolvers/qpbenchmark
  - **Mechanism:** Community-maintained benchmark harness with three subtests: Maros-Meszaros (general convex QP, 138 problems), mpc_qpbenchmark (MPC-derived QPs), and free_for_all_qpbenchmark (community-submitted hard cases). Runs the same problems through OSQP, qpOASES, HPIPM, PIQP, DAQP, ProxQP, and others.
  - **Result:** Standardizes solver-comparison methodology across multiple test sets. Reports success rate, solve time, and primal/dual residuals. The de-facto neutral ground for QP solver claims in 2024+ literature.
  - **Status:** Unverified.
