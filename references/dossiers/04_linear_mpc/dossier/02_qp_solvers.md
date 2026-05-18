# Linear MPC — QP Solvers

The three canonical solvers in the topic string (OSQP, qpOASES, HPIPM)
plus the close cousins that share their target application — real-time
linear MPC on embedded or HFT-grade hardware. Three solver families are
represented: operator splitting (OSQP), parametric active-set (qpOASES),
and structure-exploiting interior-point (HPIPM, PIQP, fast-MPC). CVXGEN is
the canonical code-generation tool that compiles small MPC QPs to
flat C source.

## B1. Operator splitting

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| OSQP: An Operator Splitting Solver for Quadratic Programs | Stellato, Banjac, Goulart, Bemporad & Boyd (2020) | Mathematical Programming Computation 12(4), 637-672 | arXiv:1711.08013 | osqp/osqp | A general-purpose convex QP solver based on alternating direction method of multipliers (ADMM) with division-free iterations after an initial factorization. | First operator-splitting QP solver that reliably detects primal and dual infeasibility from algorithm iterates; supports factorization caching and warm-starting for parametric MPC QPs. |

## B2. Parametric active-set

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| qpOASES: a parametric active-set algorithm for quadratic programming | Ferreau, Kirches, Potschka, Bock & Diehl (2014) | Mathematical Programming Computation 6(4), 327-363 | doi:10.1007/s12532-014-0071-1 | coin-or/qpOASES | A parametric active-set QP solver that traces the solution along a linear homotopy from a known starting QP to the QP to be solved. | The de-facto online active-set QP solver for MPC; exploits the warm-start structure of consecutive MPC QPs by treating the next QP as a parametric perturbation of the last. |

## B3. Structure-exploiting interior-point

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| HPIPM: a high-performance quadratic programming framework for model predictive control | Frison & Diehl (2020) | IFAC-PapersOnLine 53(2), 6563-6569 (IFAC World Congress 2020) | arXiv:2003.02547 | giaf/hpipm | An interior-point-method QP solver built on the high-performance BLASFEO linear algebra library and tailored to the block-banded sparsity of optimal-control QPs. | Outperforms competing OCP QP solvers in speed by exploiting OCP-specific sparsity and cache-aware dense linear-algebra kernels; supersedes the older HPMPC. |
| PIQP: A Proximal Interior-Point Quadratic Programming Solver | Schwan, Jiang, Kuhn & Jones (2023) | 2023 IEEE 62nd Conference on Decision and Control (CDC) | arXiv:2304.00290 | PREDICT-EPFL/piqp | An infeasible interior-point method combined with the proximal method of multipliers to regularize ill-conditioned constraint Jacobians. | Handles ill-conditioned and rank-deficient QPs without requiring linear independence of the constraints; pivoting-free factorization makes it suitable for embedded MPC. |
| Fast Model Predictive Control Using Online Optimization | Wang & Boyd (2010) | IEEE Transactions on Control Systems Technology 18(2), 267-278 | doi:10.1109/TCST.2009.2017934 | — | A primal-barrier interior-point method exploiting the block-structured KKT system of MPC QPs to achieve sub-millisecond solve times. | Demonstrates that careful structure exploitation enables kHz-rate MPC on commodity hardware; the conceptual ancestor of HPIPM's block-banded factorization. |

## B4. Code generation for embedded MPC

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| CVXGEN: a code generator for embedded convex optimization | Mattingley & Boyd (2012) | Optimization and Engineering 13(1), 1-27 | doi:10.1007/s11081-011-9176-9 | — | A code generator that takes a high-level convex-optimization problem family description and emits library-free C with predictable run-time. | Establishes the code-generation pattern (problem family → custom flat C source) that later became standard for embedded MPC deployment; used by SpaceX for first-stage landings. |
