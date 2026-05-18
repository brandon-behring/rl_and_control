# MPC+RL Hybrids — Differentiable MPC and Optimization Layers

Mirror of dossier file `03_differentiable_mpc.md`. File 03 uses the `C`
anchor prefix per the per-file letter-prefix convention.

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
  - **Mechanism:** Extends OptNet from QPs to disciplined parametrized convex programs by canonicalizing to a cone program and differentiating through the affine canonicalization map; integrates with CVXPY for PyTorch and TensorFlow.
  - **Result:** The cvxpylayers tool that made differentiable convex optimization broadly accessible to ML researchers; underlies most modern differentiable-MPC implementations that go beyond box-constrained iLQR.
  - **Status:** Unverified.
