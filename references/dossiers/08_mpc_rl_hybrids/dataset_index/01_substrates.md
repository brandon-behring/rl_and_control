# MPC + RL Hybrids — Substrates

5-bullet entries for the 4 substrates in `dataset_ledger.yml`. File 01
uses the `A` anchor prefix.

## A1. Continuous-control simulators and MPC toolboxes

- **DeepMind Control Suite** — Google DeepMind (2018).
  - **Source:** https://github.com/google-deepmind/dm_control
  - **Access:** direct (`pip install dm_control`); auth_required: N
  - **Schema:** 28 benchmarking tasks in 14 domains on MuJoCo.
  - **Size+License:** Apache-2.0.
  - **Tasks:** TD-MPC and TD-MPC2 primary benchmark; also used in differentiable MPC + actor-critic hybrid work.
  - **Status:** Unverified.

- **MuJoCo (Multi-Joint dynamics with Contact)** — Todorov et al. (2012); DeepMind (open source since May 2022).
  - **Source:** https://github.com/google-deepmind/mujoco
  - **Access:** direct (`pip install mujoco`); auth_required: N
  - **Schema:** physics engine; ships standard locomotion / manipulation models.
  - **Size+License:** Apache-2.0.
  - **Tasks:** Backend for DM Control and Gymnasium MuJoCo envs; differentiable-MPC papers use it for forward simulation.
  - **Status:** Unverified.

- **Meta-World: Multi-Task and Meta-RL Benchmark** — Yu et al. (CoRL 2019).
  - **Source:** https://github.com/Farama-Foundation/Metaworld
  - **Access:** direct (pip install from git); auth_required: N
  - **Schema:** 50 robotic manipulation tasks on Sawyer arm.
  - **Size+License:** MIT.
  - **Tasks:** Goal-conditioned hybrid policies; TD-MPC2-style benchmarks across diverse manipulation tasks.
  - **Status:** Unverified.

- **do-mpc: A toolbox for nonlinear / robust / stochastic MPC** — Fiedler et al. (Control Engineering Practice 2023).
  - **Source:** https://github.com/do-mpc/do-mpc
  - **Access:** direct (`pip install do-mpc`); auth_required: N
  - **Schema:** Python NMPC toolbox built on CasADi. Examples: CSTR, batch reactor, double inverted pendulum, oscillating masses, robust MPC of CSTR.
  - **Size+License:** small; LGPL-3.0.
  - **Tasks:** Nonlinear and multi-stage robust MPC with moving-horizon estimation; the module `do_mpc.differentiator` gives the derivatives of the solution with respect to its parameters.
  - **Status:** Unverified.
