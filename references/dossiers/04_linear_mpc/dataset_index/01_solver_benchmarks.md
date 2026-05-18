# Linear MPC — Solver Benchmarks

5-bullet entries for the 2 substrates in `dataset_ledger.yml`. File 01
uses the `A` anchor prefix.

## A1. QP test sets and linear control environment suites

- **Maros-Meszaros QP test problem repository** — Maros & Meszaros (1999, Optimization Methods and Software).
  - **Source:** https://www.cuter.rl.ac.uk/Problems/marmes.shtml
  - **Access:** direct download from CUTEr (or via OSQP's benchmark scripts); auth_required: N
  - **Schema:** ~120 convex QP problems of varying dimension (10²-10⁵ vars) and sparsity. Each instance: H, g, A, l, u (standard QP form).
  - **Size+License:** small (KBs each instance); **license: unknown** (academic redistribution per repository terms).
  - **Tasks:** Solver benchmarking. Cited by every OSQP / qpOASES / HPIPM paper for solve-time comparisons.
  - **Status:** Unverified.

- **Controlgym: Large-Scale Control Environments for Benchmarking RL Algorithms** — Zhang, Mao, Mowlavi, Benosman & Başar (L4DC 2024).
  - **Source:** https://github.com/xiangyuan-zhang/controlgym
  - **Access:** direct (pip install from git); auth_required: N
  - **Schema:** 36 linear industrial control environments (chemical reactors, mechanical systems, thermal systems). Each ships nominal system matrices + uncertainty bounds + canonical control task definition.
  - **Size+License:** small; MIT.
  - **Tasks:** Benchmarking RL controllers vs robust / adaptive baselines on standardized linear plants.
  - **Status:** Unverified.
