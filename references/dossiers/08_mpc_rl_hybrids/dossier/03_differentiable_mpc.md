# MPC+RL Hybrids — Differentiable MPC and Optimization Layers

Methods that embed the MPC optimization itself (or a more general
quadratic/convex/nonlinear program) as a differentiable layer inside a
larger network, allowing gradients to flow through the KKT conditions of
the optimization solve. Used for end-to-end imitation learning, learning
cost functions from demonstrations, and policy learning where MPC is the
inductive bias.

## C1. Differentiable MPC for end-to-end control

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Differentiable MPC for End-to-end Planning and Control | Amos, Rodriguez, Sacks, Boots & Kolter (2018) | NeurIPS 2018 | arXiv:1810.13400 | locuslab/differentiable-mpc | Analytically differentiates through a box-constrained iLQR solver by using the KKT conditions of the convex sub-problem at the fixed point; computes gradients via one extra backward pass of a modified iLQR. | Defines the foundational differentiable-MPC machinery for control; demonstrates that MPC policies trained end-to-end are dramatically more sample-efficient than generic neural-net policies on pendulum and cartpole imitation tasks. |

## C2. Differentiable optimization layers (general machinery)

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| OptNet: Differentiable Optimization as a Layer in Neural Networks | Amos & Kolter (2017) | ICML 2017 | arXiv:1703.00443 | locuslab/optnet | Embeds quadratic programs as layers in deep networks by differentiating through the KKT conditions using implicit differentiation; provides a GPU-batched primal-dual interior-point solver. | The QP-layer machinery that differentiable MPC inherits; demonstrates that hard constraints encoded as a QP can be learned end-to-end (e.g., 4x4 mini-Sudoku from input-output examples). |
| Differentiable Convex Optimization Layers | Agrawal, Amos, Barratt, Boyd, Diamond & Kolter (2019) | NeurIPS 2019 | arXiv:1910.12430 | cvxpy/cvxpylayers | Extends OptNet from QPs to disciplined parametrized convex programs by canonicalizing to a cone program and differentiating through the affine canonicalization map; integrates with CVXPY for PyTorch and TensorFlow. | The cvxpylayers tool that made differentiable convex optimization broadly accessible to ML researchers; underlies most modern differentiable-MPC implementations that go beyond box-constrained iLQR. |
