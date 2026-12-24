# Symbolic Modeling & AD Frameworks — Entries

Three entries: CasADi (the dominant AD / symbolic-graph layer for modern
NMPC research code), do-mpc (Python toolbox on CasADi for control engineers),
and OpenOCL (Matlab toolbox on CasADi for direct-collocation OCPs).

## C1. CasADi and CasADi-based toolkits

- **CasADi** — Andersson, Gillis, Horn, Rawlings & Diehl (Mathematical Programming Computation 2019).
  - **Source:** https://doi.org/10.1007/s12532-018-0139-4
  - **Code:** https://github.com/casadi/casadi
  - **Mechanism:** Symbolic framework for numerical optimization implementing forward and reverse automatic differentiation on sparse matrix-valued computational graphs. Interfaces IPOPT, SUNDIALS (for ODE/DAE integration), structured QP solvers (HPIPM, qpOASES), and supports self-contained C code generation.
  - **Result:** The dominant AD / symbolic-graph layer for modern NMPC research code. Used by acados, do-mpc, OpenOCL, MPCTools, and the Rawlings-Mayne-Diehl textbook examples. Effectively standardizes the "write OCP symbolically -> solve as NLP" workflow.
  - **Status:** Unverified.

- **do-mpc** — Lucia, Tatulea-Codrean, Schoppmeyer & Engell (Control Engineering Practice 2017).
  - **Source:** https://doi.org/10.1016/j.conengprac.2016.12.009
  - **Code:** https://github.com/do-mpc/do-mpc
  - **Mechanism:** Python toolbox wrapping CasADi for NMPC and moving-horizon estimation. Modular design with separable model / controller / simulator / estimator components. Includes a multi-stage scenario tree formulation for robust NMPC against parametric uncertainty.
  - **Result:** Defines do-mpc: a control-engineer-facing API on top of CasADi + IPOPT. Widely used as a teaching and prototyping framework; documented with example notebooks (CSTR, double pendulum, oscillator, batch reactor).
  - **Status:** Unverified.

- **OpenOCL** — Koenemann, Licitra, Alp & Diehl (Robotics Science and Systems 2019, workshop submission, extended abstract).
  - **Source:** https://openocl.github.io/publications/
  - **Code:** https://github.com/OpenOCL/OpenOCL (archived; last push 2020-05-24)
  - **Mechanism:** Matlab / Octave toolbox for trajectory optimization and optimal control on top of CasADi and IPOPT. Implements direct collocation transcription and exposes a higher-level modeling DSL where variables are accessed by name rather than index.
  - **Result:** Provides a high-level modeling layer for direct-collocation OCPs accessible from Matlab. Complementary to do-mpc's Python ecosystem; both wrap CasADi+IPOPT but target different language communities.
  - **Status:** Unverified.
