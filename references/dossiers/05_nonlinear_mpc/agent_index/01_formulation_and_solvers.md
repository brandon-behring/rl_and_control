# Formulation & NLP Solvers — Entries

Five entries: one for OCP discretization (Bock & Plitt direct multiple
shooting), two for general-purpose NLP-solver methods (IPOPT + Biegler
textbook), and two for the structured QP / linear-algebra layer (HPIPM,
BLASFEO).

## A1. Discretization

- **Direct Multiple Shooting** — Bock & Plitt (IFAC World Congress 1984).
  - **Source:** https://www.sciencedirect.com/science/article/pii/S1474667017612059
  - **Code:** — (foundational paper; no canonical reference implementation)
  - **Mechanism:** Discretizes a continuous-time OCP by parameterizing the control piecewise on a grid and integrating the ODE in independent shooting intervals, with continuity at interval boundaries enforced by NLP equality constraints. Includes a condensing step that reduces the resulting QP to control-only variables.
  - **Result:** Establishes direct multiple shooting as the dominant OCP transcription for embedded NMPC. Combined with structured QP solvers (HPIPM) and condensing, scales to long horizons while keeping per-iteration cost linear in horizon length.
  - **Status:** Unverified.

## A2. NLP solver algorithms

- **IPOPT** — Wächter & Biegler (Mathematical Programming 2006).
  - **Source:** https://doi.org/10.1007/s10107-004-0559-y
  - **Code:** https://github.com/coin-or/Ipopt
  - **Mechanism:** Primal-dual interior-point algorithm with a filter line-search globalization, feasibility restoration phase, second-order corrections, and inertia correction of the KKT system. Evaluated on 954 problems of the CUTEr test set with the sparse linear solver MA27 (Harwell library).
  - **Result:** Defines the IPOPT algorithm. IPOPT is the large-scale NLP solver behind most NMPC modeling tools (CasADi, do-mpc, OpenOCL, the Rawlings-Mayne-Diehl textbook examples). acados does not embed it: acados uses SQP or the real-time iteration with a QP solver such as HPIPM.
  - **Status:** Unverified.

- **Nonlinear Programming (textbook)** — Biegler (MOS-SIAM 2010).
  - **Source:** https://epubs.siam.org/doi/book/10.1137/1.9780898719383
  - **Code:** — (textbook)
  - **Mechanism:** Graduate-level treatment of nonlinear programming: KKT conditions, interior-point methods, SQP, active-set methods, quasi-Newton updates, line-search and trust-region globalization, applied to chemical-process optimization including dynamic optimization via direct transcription.
  - **Result:** The canonical NLP reference text for understanding IPOPT / SQP at the level of detail an NMPC implementer needs. Bridges the optimization literature with the optimal-control transcription literature.
  - **Status:** Unverified.

## A3. Structured QP & linear-algebra kernels

- **HPIPM** — Frison & Diehl (IFAC World Congress 2020).
  - **Source:** https://arxiv.org/abs/2003.02547
  - **Code:** https://github.com/giaf/hpipm
  - **Mechanism:** Interior-point QP solver specialized to OCP-structured (staircase block-diagonal) QPs that arise as SQP subproblems in NMPC. Implements dense, sparse-OCP, and tree-structured QP forms with full and partial condensing routines.
  - **Result:** The QP backend inside acados. Specializes the linear-algebra calls to exploit the OCP staircase pattern, yielding speedups over generic QP solvers on the matrix sizes typical of embedded NMPC.
  - **Status:** Unverified.

- **BLASFEO** — Frison et al. (ACM TOMS 2018).
  - **Source:** https://arxiv.org/abs/1704.02457
  - **Code:** https://github.com/giaf/blasfeo
  - **Mechanism:** Custom dense BLAS / LAPACK-style kernels written in hand-tuned assembly for several CPU architectures, optimized for matrix sizes that fit in L1/L2 cache (~100×100 and smaller).
  - **Result:** Outperforms reference BLAS / LAPACK and is competitive with proprietary tuned BLAS on the small-matrix regime that arises inside embedded NMPC (~20-30% faster than level-3 BLAS, 2-3× faster than LAPACK on the target sizes). Provides the linear-algebra layer underneath HPIPM and acados.
  - **Status:** Unverified.
