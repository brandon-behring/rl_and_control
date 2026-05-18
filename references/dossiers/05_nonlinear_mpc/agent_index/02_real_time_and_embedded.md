# Real-Time Iteration & Embedded Toolkits — Entries

Five entries: two for the real-time iteration scheme (the 2002 application
paper introducing the method and the 2005 SIAM J. Control Optim. paper
providing the theoretical foundation) and three for embedded NMPC
code-generation toolchains (acados, ACADO, FORCES NLP).

## B1. The real-time iteration scheme

- **Real-Time Optimization and NMPC of DAE Processes** — Diehl, Bock, Schlöder, Findeisen, Nagy & Allgöwer (Journal of Process Control 2002).
  - **Source:** https://www.sciencedirect.com/science/article/abs/pii/S0959152402000176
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
  - **Mechanism:** Self-contained C++ environment for direct optimal control, with multiple-shooting transcription, the RTI scheme, and code generation of a target-deployable embedded NMPC solver from a symbolic ODE/DAE model. Object-oriented design for plug-in algorithm extensions.
  - **Result:** Establishes the "symbolic model -> code-generated embedded solver" paradigm for NMPC. Widely used through the 2010s; effectively succeeded by acados, but ACADO remains a citation reference and an installation option for legacy code bases.
  - **Status:** Unverified.

- **FORCES NLP** — Zanelli, Domahidi, Jerez & Morari (International Journal of Control 2017).
  - **Source:** https://publications.syscop.de/Zanelli2017b.pdf
  - **Code:** — (commercial via https://www.embotech.com/products/forcespro/)
  - **Mechanism:** Interior-point NLP solver specialized to the multistage block-diagonal structure of OCPs, with custom code generation targeting embedded micro-controllers. Distributed as embotech's commercial FORCES PRO product.
  - **Result:** The commercial counterpart to acados. Optimized for short-horizon dense NMPC on automotive-grade hardware; widely used in industrial NMPC deployments (vehicle dynamics, drone trajectory control).
  - **Status:** Unverified.
