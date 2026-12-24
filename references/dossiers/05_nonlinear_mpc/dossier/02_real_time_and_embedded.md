# Nonlinear MPC — Real-Time Iteration & Embedded Toolkits

Methods and software that close the loop in real time on embedded hardware
budgets. The real-time iteration (RTI) scheme — one Newton-type step per
sampling instant, exploiting the parametric homotopy between consecutive OCPs
— is the central algorithmic idea, while acados / ACADO / FORCES are the
code-generation toolchains that turn an NMPC formulation into deployable C.

## B1. The real-time iteration scheme

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Real-time optimization and nonlinear model predictive control of processes governed by differential-algebraic equations | Diehl, Bock, Schlöder, Findeisen, Nagy & Allgöwer (2002) | Journal of Process Control 12(4), 577-585 | doi:10.1016/S0959-1524(01)00023-3 | — | Splits each sampling instant into a preparation phase (linearization, condensing) and a feedback phase (solve a small QP), so the controller delivers a control action within a fraction of the sampling interval. | First publication of the real-time iteration scheme, demonstrated on a binary distillation column DAE model. |
| A Real-Time Iteration Scheme for Nonlinear Optimization in Optimal Feedback Control | Diehl, Bock & Schlöder (2005) | SIAM Journal on Control and Optimization 43(5), 1714-1736 | doi:10.1137/S0363012902400713 | — | Newton-type method that performs exactly one SQP iteration per sampling instant on a homotopy of OCPs as the state evolves, with contractivity and suboptimality analysis. | Provides the theoretical foundation of RTI: proves contractivity of the iteration and bounds the loss of optimality vs. the exact NMPC feedback law. |

## B2. Embedded NMPC code-generation toolchains

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| acados — a modular open-source framework for fast embedded optimal control | Verschueren, Frison, Kouzoupis, Frey, van Duijkeren, Zanelli, Novoselnik, Albin, Quirynen & Diehl (2022) | Mathematical Programming Computation 14(1), 147-183 | arXiv:1910.13753 | acados/acados | Embedded NMPC framework written in C with Matlab/Python interfaces, using BLASFEO for linear algebra and HPIPM for QP subproblems, and CasADi for symbolic model input. | The current state-of-the-art open-source embedded NMPC toolkit; successor to ACADO Toolkit and the canonical implementation of the modern RTI/SQP pipeline. |
| ACADO toolkit — an open-source framework for automatic control and dynamic optimization | Houska, Ferreau & Diehl (2011) | Optimal Control Applications and Methods 32(3), 298-312 | doi:10.1002/oca.939 | acado/acado | Self-contained C++ environment for direct optimal control: single and multiple shooting, SQP, real-time iterations, and symbolic functions that can be exported as C code. | Gives an extensible open-source toolkit for dynamic optimization. The export of a complete NMPC solver is a later extension by the same authors (Automatica 47(10), 2011); code generation for NMPC was introduced earlier, by Ohtsuka's AutoGenU (2004). |
| FORCES NLP: an efficient implementation of interior-point methods for multistage nonlinear nonconvex programs | Zanelli, Domahidi, Jerez & Morari (2020) | International Journal of Control 93(1), 13-29 | (no arXiv) | — | Interior-point NLP solver specialized to the multistage block-diagonal structure of OCPs, with custom code generation targeting embedded micro-controllers. | Exploits the multistage sparsity of OCPs in an interior-point method and generates stand-alone code for embedded targets (distributed as embotech FORCES PRO). |
