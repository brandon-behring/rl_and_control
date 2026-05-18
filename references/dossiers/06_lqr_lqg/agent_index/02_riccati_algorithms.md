# Algebraic Riccati Equation Algorithms and Modern Synthesis

Numerical algorithms for solving the algebraic Riccati equation that
defines the LQR gain, plus the modern system-level parameterization
that generalizes classical state-space synthesis to constrained /
distributed settings.

## B1. Schur method for the algebraic Riccati equation

- **A Schur Method for Solving Algebraic Riccati Equations** — Laub (IEEE TAC 1979).
  - **Source:** https://doi.org/10.1109/TAC.1979.1102178
  - **Code:** — (folded into Matlab `care` / `dare`, SLICOT library)
  - **Mechanism:** Replace the classical eigenvector decomposition of the Hamiltonian (continuous case) or symplectic (discrete case) matrix with a real Schur decomposition; extract the stabilizing solution P from the stable invariant subspace via Schur vectors.
  - **Result:** The standard reference algorithm behind production ARE solvers; numerically stable for dense systems up to order ~100 in 1979, scaling to larger systems with modern BLAS/LAPACK.
  - **Status:** Unverified.

## B2. System level synthesis

- **System Level Synthesis** — Anderson, Doyle, Low & Matni (Annual Reviews in Control 2019).
  - **Source:** https://arxiv.org/abs/1904.01634
  - **Code:** — (no canonical single repo; reference implementations live across multiple author groups)
  - **Mechanism:** Reframe controller synthesis as a design of the closed-loop response (Φ_x, Φ_u) — the system level parameterization (SLP) — rather than designing the controller K directly; the parameterization is convex and generalizes Youla / state-space parameterizations.
  - **Result:** Provides the convex parameterization that underlies the robust-LQR / Coarse-ID work in topic 03; enables localized control of large-scale linear systems and clean handling of structural constraints. (vendor blog) is not applicable — this is a survey in a refereed journal.
  - **Status:** Unverified.
