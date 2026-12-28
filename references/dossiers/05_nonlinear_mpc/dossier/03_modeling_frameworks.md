# Nonlinear MPC — Symbolic Modeling & AD Frameworks

The symbolic / algorithmic-differentiation layer above the solver. Modern
NMPC research code is rarely written against a raw NLP solver; it is written
against a symbolic graph (typically CasADi) that emits derivatives, ODE
integrators, and code-generated functions. This file collects the canonical
open-source frameworks used to build NMPC problems.

## C1. CasADi and CasADi-based toolkits

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| CasADi — a software framework for nonlinear optimization and optimal control | Andersson, Gillis, Horn, Rawlings & Diehl (2019) | Mathematical Programming Computation 11(1), 1-36 | doi:10.1007/s12532-018-0139-4 | casadi/casadi | Symbolic framework for numerical optimization implementing forward + reverse AD on sparse matrix-valued computational graphs, interfacing IPOPT, SUNDIALS and structured QP solvers. | The dominant AD / symbolic-graph layer for modern NMPC research code; used by acados, do-mpc, OpenOCL, MPCTools, and the Rawlings-Mayne-Diehl textbook examples. |
| Rapid development of modular and sustainable nonlinear model predictive control solutions | Lucia, Tatulea-Codrean, Schoppmeyer & Engell (2017) | Control Engineering Practice 60, 51-62 | doi:10.1016/j.conengprac.2016.12.009 | do-mpc/do-mpc | Python toolbox wrapping CasADi for NMPC and moving-horizon estimation, including a multi-stage scenario tree formulation for robust NMPC. | Defines do-mpc: a control-engineer-facing API on top of CasADi+IPOPT, with built-in support for multi-stage robust NMPC; widely used as a teaching and prototyping framework. |
| OpenOCL - Open Optimal Control Library | Koenemann, Licitra, Alp & Diehl (2019) | Robotics Science and Systems 2019, workshop submission (extended abstract); repository archived | (no arXiv) | — | Matlab/Octave toolbox for trajectory optimization and optimal control on top of CasADi and IPOPT, with direct collocation transcription and a high-level modeling DSL. | Provides a high-level modeling layer for direct-collocation OCPs accessible from Matlab; complementary to do-mpc's Python ecosystem. |
