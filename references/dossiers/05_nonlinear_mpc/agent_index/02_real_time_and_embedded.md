# Real-Time Iteration & Embedded Toolkits — Entries

Five entries: two for the real-time iteration scheme (the 2002 application
paper introducing the method and the 2005 SIAM J. Control Optim. paper
providing the theoretical foundation) and three for embedded NMPC
code-generation toolchains (acados, ACADO, FORCES NLP).

## B1. The real-time iteration scheme

- **Real-Time Optimization and NMPC of DAE Processes** — Diehl, Bock, Schlöder, Findeisen, Nagy & Allgöwer (Journal of Process Control 2002).
  - **Source:** https://doi.org/10.1016/S0959-1524%2801%2900023-3
  - **Code:** — (introduced in the paper; subsequent implementations in ACADO and acados)
  - **Mechanism:** Splits each sampling instant into a preparation phase (linearization, integration, condensing) done before the new state is measured, and a feedback phase (solve a small condensed QP) done after — so the controller delivers a control action within a small fraction of the sampling interval.
  - **Result:** First publication of the real-time iteration scheme, demonstrated on a binary distillation column DAE model. Establishes that "one Newton-type iteration per sampling instant" is sufficient for closed-loop nonlinear control of large DAE systems.
  - **Status:** Unverified.

- **Real-Time Iteration Scheme (theory)** — Diehl, Bock & Schlöder (SIAM Journal on Control and Optimization 2005).
  - **Source:** https://doi.org/10.1137/S0363012902400713
  - **Code:** — (theoretical paper)
  - **Mechanism:** Newton-type method that performs exactly one SQP iteration per sampling instant on a homotopy of OCPs as the state evolves. Treats the receding-horizon problem as a parametric optimization problem whose solution can be tracked by a single linearization per step.
  - **Result:** Provides the theoretical foundation of RTI. Proves contractivity of the iteration under standard regularity assumptions and gives bounds on the loss of optimality versus the exact NMPC feedback law. Validated on the airborne-kite-looping unstable system.
  - **Status:** Unverified.

## B2. Embedded NMPC code-generation toolchains

- **acados** — Verschueren, Frison, Kouzoupis, Frey, van Duijkeren, Zanelli, Novoselnik, Albin, Quirynen & Diehl (Mathematical Programming Computation 2022).
  - **Source:** https://arxiv.org/abs/1910.13753
  - **Code:** https://github.com/acados/acados
  - **Mechanism:** Modular embedded NMPC framework written in C with Matlab and Python interfaces. Uses CasADi for symbolic model input, BLASFEO for dense linear algebra, HPIPM for QP subproblems, and exposes both an RTI variant and a full SQP solver. BSD 2-Clause licensed.
  - **Result:** The current state-of-the-art open-source embedded NMPC toolkit; successor to ACADO Toolkit. Has become the canonical implementation of the modern RTI / structured-SQP pipeline for control research and several production deployments.
  - **Status:** Unverified.

- **ACADO Toolkit** — Houska, Ferreau & Diehl (Optimal Control Applications and Methods 2011).
  - **Source:** https://doi.org/10.1002/oca.939
  - **Code:** https://github.com/acado/acado
  - **Mechanism:** Self-contained C++ environment for direct optimal control with single and multiple shooting, SQP, real-time iterations and symbolic functions that can be exported as C code. The export of a complete NMPC solver is a later extension by the same authors (Automatica 47(10), 2279-2285, 2011). Object-oriented design for plug-in algorithm extensions.
  - **Result:** Gives an extensible open-source toolkit for dynamic optimization, widely used through the 2010s. Code generation for NMPC was introduced earlier, by Ohtsuka's AutoGenU (2004). Effectively succeeded by acados, but ACADO remains a citation reference and an installation option for legacy code bases.
  - **Status:** Unverified.

- **FORCES NLP** — Zanelli, Domahidi, Jerez & Morari (International Journal of Control 93(1), 13-29, 2020; online 2017).
  - **Source:** https://publications.syscop.de/Zanelli2017b.pdf
  - **Code:** — (commercial: https://forces.embotech.com/Documentation/)
  - **Mechanism:** Interior-point NLP solver specialized to the multistage block-diagonal structure of OCPs, with custom code generation targeting embedded micro-controllers. Distributed as embotech's commercial FORCES PRO product.
  - **Result:** Exploits the multistage sparsity of OCPs in an interior-point method and generates stand-alone code for embedded targets.
  - **Status:** Unverified.
