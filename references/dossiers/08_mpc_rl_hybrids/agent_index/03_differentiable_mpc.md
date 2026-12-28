# MPC+RL Hybrids — Differentiable MPC and Optimization Layers

Mirror of dossier file `03_differentiable_mpc.md`, except § C3, which stands
only here. File 03 uses the `C` anchor prefix per the per-file letter-prefix
convention.

## C1. Differentiable MPC for end-to-end control

- **Differentiable MPC for End-to-end Planning and Control** — Amos, Rodriguez, Sacks, Boots & Kolter (NeurIPS 2018).
  - **Source:** https://arxiv.org/abs/1810.13400
  - **Code:** https://github.com/locuslab/differentiable-mpc
  - **Mechanism:** Analytically differentiates through a box-constrained iLQR solver by using the KKT conditions of the convex sub-problem at the fixed point; computes gradients via one extra backward pass of a modified iLQR.
  - **Result:** Defines the foundational differentiable-MPC machinery for control; demonstrates that MPC policies trained end-to-end are dramatically more sample-efficient than generic neural-net policies on pendulum and cartpole imitation tasks.
  - **Status:** Unverified.

## C2. Differentiable optimization layers (general machinery)

- **OptNet: Differentiable Optimization as a Layer in Neural Networks** — Amos & Kolter (ICML 2017).
  - **Source:** https://arxiv.org/abs/1703.00443
  - **Code:** https://github.com/locuslab/optnet
  - **Mechanism:** Embeds quadratic programs as layers in deep networks by differentiating through the KKT conditions using implicit differentiation; provides a GPU-batched primal-dual interior-point solver.
  - **Result:** The QP-layer machinery that differentiable MPC inherits; demonstrates that hard constraints encoded as a QP can be learned end-to-end (e.g., 4x4 mini-Sudoku from input-output examples).
  - **Status:** Unverified.

- **Differentiable Convex Optimization Layers** — Agrawal, Amos, Barratt, Boyd, Diamond & Kolter (NeurIPS 2019).
  - **Source:** https://arxiv.org/abs/1910.12430
  - **Code:** https://github.com/cvxpy/cvxpylayers
  - **Mechanism:** Extends OptNet from QPs to disciplined parametrized convex programs by canonicalizing to a cone program and differentiating through the affine canonicalization map; integrates with CVXPY, for PyTorch and TensorFlow in the 2019 paper; version 1.3.0 (2026-11) ships PyTorch, JAX and MLX.
  - **Result:** The cvxpylayers tool that made differentiable convex optimization broadly accessible to ML researchers. Current differentiable-MPC codes have their own solvers (see C3).
  - **Status:** Unverified.

## C3. Solvers in use at the end of 2026

Status read from the repositories on 2026-12-24.

| Solver | What it differentiates | License | Limits to know |
|---|---|---|---|
| [acados](https://github.com/acados/acados) 0.6.2 | Nonlinear programs with state and input constraints; forward and adjoint | BSD-2 | CPU only |
| [leap-c](https://github.com/leap-c/leap-c) 0.2.0-alpha | PyTorch layer over acados | BSD-2 | Alpha release |
| [qpax](https://github.com/qpax-solver/qpax) 0.1.4 | Convex QP with equalities and inequalities, in JAX | Apache-2.0 | The derivative is relaxed; tighten `target_kappa` and `solver_tol` below their defaults for accuracy |
| [TurboMPC](https://github.com/ToyotaResearchInstitute/turbompc) 0.0.1 (arXiv:2606.24039) | Nonlinear MPC with inequalities, JAX front end, GPU | MIT | With the default constraint handling (projection) the backward pass keeps the active set fixed; the main branch pins `jax>=0.6.2,<0.7`, the tag v0.0.1 does not |
| DiffMPC (arXiv:2510.06179) | Nonlinear MPC in JAX on the GPU | CC BY-NC-ND 4.0 | No inequality constraints |
| WarpMPC (arXiv:2607.11603) | Sensitivities of the QP step on the GPU | MIT | Accuracy depends on the number of solver iterations |
| [DiffOpt.jl](https://github.com/jump-dev/DiffOpt.jl) 0.6.3 | JuMP models | MIT | Julia |
| [mpc.pytorch](https://github.com/locuslab/mpc.pytorch) 0.0.6 | Box-constrained iLQR | MIT | No commit since 2024-08; the backward pass fails with control bounds on torch 2.12 |
