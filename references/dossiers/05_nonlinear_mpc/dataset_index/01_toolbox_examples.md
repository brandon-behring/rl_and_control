# Nonlinear MPC — Toolbox Example Libraries

5-bullet entries for the 3 substrates in `dataset_ledger.yml`. File 01
uses the `A` anchor prefix.

## A1. NMPC toolbox example collections

- **do-mpc: A toolbox for nonlinear / robust / stochastic MPC** — Fiedler et al. (Control Engineering Practice 2023).
  - **Source:** https://github.com/do-mpc/do-mpc
  - **Access:** direct (`pip install do-mpc`); auth_required: N
  - **Schema:** Python NMPC toolbox built on CasADi. Examples folder contains: CSTR (continuous stirred-tank reactor), batch reactor, double inverted pendulum, oscillating masses, robust MPC of CSTR.
  - **Size+License:** small; LGPL-3.0.
  - **Tasks:** Process-control NMPC; robust and stochastic NMPC reference implementations.
  - **Status:** Unverified.

- **acados example library** — Verschueren et al. (Mathematical Programming Computation 2022).
  - **Source:** https://github.com/acados/acados
  - **Access:** direct (git clone + build); auth_required: N
  - **Schema:** C/Python embedded OCP solver with ~30 example OCP instances: pendulum-on-cart, race car, simple manipulator, MHE / NMPC for robotic arm.
  - **Size+License:** small; BSD-2-Clause.
  - **Tasks:** Embedded fast NMPC (Real-Time Iteration scheme); benchmark for solver throughput on robotics-shaped problems.
  - **Status:** Unverified.

- **CasADi example collection** — Andersson, Gillis, Horn, Rawlings & Diehl (Mathematical Programming Computation 2019).
  - **Source:** https://github.com/casadi/casadi
  - **Access:** direct (`pip install casadi`); auth_required: N
  - **Schema:** symbolic-differentiation framework with `example_pack/` directory of canonical optimal-control problems. Cited as the modeling layer in most NMPC papers since 2015.
  - **Size+License:** small; LGPL-3.0.
  - **Tasks:** Symbolic modeling layer underlying do-mpc, acados, openocl. Reference examples include direct collocation and multiple shooting.
  - **Status:** Unverified.
