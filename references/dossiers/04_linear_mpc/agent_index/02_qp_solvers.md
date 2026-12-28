# Linear MPC — QP Solvers

Five-bullet syntheses for the three canonical solvers (OSQP, qpOASES, HPIPM)
plus the close cousins (PIQP, fast-MPC) and the code-generation tool (CVXGEN).

## B1. OSQP — operator splitting (ADMM)

- **OSQP** — Stellato, Banjac, Goulart, Bemporad & Boyd (Math. Prog. Comput. 2020).
  - **Source:** https://arxiv.org/abs/1711.08013
  - **Code:** https://github.com/osqp/osqp
  - **Mechanism:** Alternating Direction Method of Multipliers (ADMM) operator splitting for convex QPs. Requires the solution of a quasi-definite linear system with the same coefficient matrix at almost every iteration; supports factorization caching so the matrix is factored once and reused.
  - **Result:** First operator-splitting QP solver that reliably detects primal and dual infeasibility from algorithm iterates. Configurable to be division-free post-initial-factorization, making it suitable for embedded MPC. Supports warm-starting for parametric MPC QPs.
  - **Status:** Verified.

## B2. qpOASES — parametric active-set

- **qpOASES** — Ferreau, Kirches, Potschka, Bock & Diehl (Math. Prog. Comput. 2014).
  - **Source:** https://doi.org/10.1007/s12532-014-0071-1
  - **Code:** https://github.com/coin-or/qpOASES
  - **Mechanism:** Parametric active-set algorithm that traces the QP solution along a linear homotopy between a known starting QP and the QP to be solved. Treats each new MPC QP as a parametric perturbation of the previous one (the "online active-set strategy"), so the working set updates incrementally rather than restarting.
  - **Result:** De-facto online active-set QP solver for MPC. Theoretical features (homotopy-based working-set updates) make it particularly suited to MPC's sequential-QP structure. Open-source C++ with MATLAB/Python interfaces.
  - **Status:** Unverified.

## B3. HPIPM — structure-exploiting interior-point

- **HPIPM** — Frison & Diehl (IFAC World Congress 2020).
  - **Source:** https://arxiv.org/abs/2003.02547
  - **Code:** https://github.com/giaf/hpipm
  - **Mechanism:** Interior-point QP solver built on the high-performance BLASFEO linear algebra library and tailored to the block-banded sparsity of optimal-control QPs (the Riccati-style block-diagonal-plus-coupling structure). Supports dense QPs, OCP QPs, and tree-structured OCP QPs.
  - **Result:** Outperforms competing state-of-the-art QP solvers on OCP-structured problems in speed; reliably solves challenging QPs. Supersedes the older HPMPC solver. Standard inner solver for acados (see C1).
  - **Status:** Unverified.

- **PIQP — Proximal Interior-Point QP Solver** — Schwan, Jiang, Kuhn & Jones (IEEE CDC 2023).
  - **Source:** https://arxiv.org/abs/2304.00290
  - **Code:** https://github.com/PREDICT-EPFL/piqp
  - **Mechanism:** Combines an infeasible interior-point method (IPM) with the Proximal Method of Multipliers (PMM) to regularize the constraint Jacobian. Pivoting-free factorization routine and allocation-free updates of the problem data.
  - **Result:** Handles ill-conditioned convex QPs without requiring linear independence of the constraints (a known IPM weakness). State-of-the-art performance on the Maros-Mészáros problem set and OCP problems.
  - **Status:** Unverified.

- **Fast MPC** — Wang & Boyd (IEEE TCST 2010).
  - **Source:** https://doi.org/10.1109/TCST.2009.2017934
  - **Code:** — (no widely-known repo; conceptual predecessor of HPIPM)
  - **Mechanism:** Primal-barrier interior-point method exploiting the block-structured KKT system of the MPC QP (forward-backward Riccati-style factorization of the block-banded matrix).
  - **Result:** Demonstrated sub-millisecond solve times on commodity hardware enabling kHz-rate MPC. The conceptual ancestor of HPIPM's block-banded factorization approach.
  - **Status:** Unverified.

## B4. CVXGEN — code generation for embedded MPC

- **CVXGEN** — Mattingley & Boyd (Optimization and Engineering 2012).
  - **Source:** https://doi.org/10.1007/s11081-011-9176-9
  - **Code:** — (online generator at cvxgen.com; no public source repo)
  - **Mechanism:** Code generator that takes a high-level convex-optimization problem family description and emits library-free, branch-free C source with predictable run-time. Targets small QP-representable problems (~2000 total coefficients).
  - **Result:** Established the code-generation pattern (problem family → custom flat C source) that later became standard for embedded MPC deployment. Used in SpaceX first-stage landings as the embedded MPC code generator (Blackmore, "Autonomous Precision Landing of Space Rockets", Frontiers of Engineering 2016 Symposium, 2017).
  - **Status:** Unverified.
