# Linear MPC — Software Libraries & Benchmarks

End-user MPC software packages that build on the underlying QP solvers, plus
the benchmark harness used to compare those solvers. acados is the most
widely-used embedded-MPC framework that integrates HPIPM, qpOASES, and OSQP
behind a single interface. do-mpc is the Python-centric counterpart. MPT3
is the explicit-MPC / mp-QP toolbox. qpbenchmark is the community-maintained
QP solver benchmark.

## C1. Embedded MPC frameworks

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| acados—a modular open-source framework for fast embedded optimal control | Verschueren et al. (2022) | Mathematical Programming Computation 14(1), 147-183 | arXiv:1910.13753 | acados/acados | A C library of optimal-control solvers (SQP, RTI, condensing) that delegates the inner QP to HPIPM / qpOASES / OSQP via a uniform interface. | First widely-adopted embedded-OCP framework with high-level (MATLAB/Python/CasADi) modeling AND a swappable inner-QP solver layer; the canonical bridge from MPC algorithm research to deployable code. |
| do-mpc: Towards FAIR nonlinear and robust model predictive control | Fiedler et al. (2023) | Control Engineering Practice 140, 105676 | doi:10.1016/j.conengprac.2023.105676 | do-mpc/do-mpc | A Python toolbox for modeling and solving nonlinear/robust MPC problems with CasADi-based symbolic backends. | Applies the FAIR principles (Findable, Accessible, Interoperable, Reusable) to an MPC toolbox with a unified API for nominal, robust-multi-stage, and stochastic-scenario MPC. |

## C2. Explicit MPC toolbox

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Multi-Parametric Toolbox 3.0 | Herceg, Kvasnica, Jones & Morari (2013) | 2013 European Control Conference (ECC), 502-510 | doi:10.23919/ECC.2013.6669862 | — | A MATLAB toolbox for modeling, control, analysis, and deployment of constrained optimal controllers, with first-class support for explicit-MPC synthesis via mp-QP. | Standard MATLAB toolbox for explicit-MPC computation and PWA region analysis; reference implementation of the Bemporad-Morari mp-QP machinery. |

## C3. QP solver benchmark

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| qpbenchmark: Benchmark for quadratic programming solvers available in Python | Caron et al. (2024) | GitHub project (community-maintained QP solver benchmark) | (no arXiv) | qpsolvers/qpbenchmark | Community-maintained benchmark harness that runs the same QP test problems through OSQP, qpOASES, HPIPM, PIQP, and many other solvers, reporting success rate, solve time, and primal/dual residuals. | Standardizes solver-comparison methodology across Maros-Meszaros, MPC, and free-for-all test sets; the de-facto neutral ground for QP solver claims. |
