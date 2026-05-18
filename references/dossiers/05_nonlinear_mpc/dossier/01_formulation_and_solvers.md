# Nonlinear MPC — Problem Formulation & NLP Solvers

The two halves of the NMPC pipeline below the framework layer: (1) how a
continuous-time optimal control problem becomes a finite-dimensional NLP via
direct transcription, and (2) the general-purpose nonlinear-program solver
algorithms (and supporting linear-algebra kernels) that attack the resulting
problem.

## A1. Discretization & direct transcription

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| A Multiple Shooting Algorithm for Direct Solution of Optimal Control Problems | Bock & Plitt (1984) | IFAC Proceedings Volumes 17(2), 1603-1608 (9th IFAC World Congress, Budapest) | (no arXiv) | — | Discretizes a continuous-time OCP by parameterizing controls piecewise on a grid and integrating the ODE in independent shooting intervals, with continuity enforced by NLP equality constraints. | Introduces direct multiple shooting with condensing and high-rank quasi-Newton updates; structured to stay tractable on long horizons and become the dominant transcription for embedded NMPC. |

## A2. NLP solver algorithms — interior-point & SQP

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| On the implementation of an interior-point filter line-search algorithm for large-scale nonlinear programming | Wächter & Biegler (2006) | Mathematical Programming 106(1), 25-57 | doi:10.1007/s10107-004-0559-y | — | Primal-dual interior-point method with a filter line search, feasibility restoration phase, and inertia-controlled KKT factorization, evaluated on the CUTEr test set. | Defines the IPOPT algorithm: the canonical large-scale NLP solver embedded inside most modern NMPC pipelines (CasADi, acados, do-mpc, OpenOCL). |
| Nonlinear Programming: Concepts, Algorithms, and Applications to Chemical Processes | Biegler (2010) | MOS-SIAM Series on Optimization 10 | (no arXiv) | — | Graduate textbook unifying SQP, interior-point, active-set, and quasi-Newton methods for NLP, with optimal-control transcription as a running application. | Provides the canonical treatment of the NLP algorithms underneath NMPC; the reference text for understanding IPOPT and SQP at the level of detail an NMPC implementer needs. |

## A3. Structured QP solvers and linear-algebra kernels

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| HPIPM: a high-performance quadratic programming framework for model predictive control | Frison & Diehl (2020) | IFAC-PapersOnLine 53(2), 6563-6569 (IFAC World Congress 2020) | arXiv:2003.02547 | giaf/hpipm | Interior-point QP solver targeted at the OCP-structured QP subproblems of SQP-type NMPC, with dense, sparse-OCP, and tree forms plus full and partial condensing. | The QP backend inside acados; specializes the linear-algebra calls to exploit the staircase structure of the receding-horizon problem. |
| BLASFEO: basic linear algebra subroutines for embedded optimization | Frison, Kouzoupis, Sartor, Zanelli & Diehl (2018) | ACM Transactions on Mathematical Software 44(4), Article 42 | arXiv:1704.02457 | giaf/blasfeo | Custom dense BLAS/LAPACK-style kernels optimized for matrices small enough to fit in L1/L2 cache, written in hand-tuned assembly for several CPUs. | Provides the linear-algebra layer underneath HPIPM and acados; outperforms reference BLAS/LAPACK on the matrix sizes that arise inside embedded NMPC. |
