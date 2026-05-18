# LQR/LQG — Algebraic Riccati Equation Algorithms and Modern Synthesis

Numerical algorithms for solving the algebraic Riccati equation (ARE) that
defines the LQR feedback gain, plus modern controller-synthesis frameworks
that parameterize the entire closed-loop system. ARE solvers are the
inner loop of every LQR / LQG / H₂ computation; system level synthesis
generalizes the parameterization to constrained / distributed settings.

## B1. Schur method for the algebraic Riccati equation

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| A Schur Method for Solving Algebraic Riccati Equations | Laub (1979) | IEEE Transactions on Automatic Control 24(6), 913-921 | doi:10.1109/TAC.1979.1102178 | — | Replaces the classical eigenvector decomposition of the Hamiltonian matrix with a Schur decomposition, gaining numerical stability for dense systems up to order ~100. | The standard reference algorithm behind Matlab `care` and `dare`; numerically stable continuous- and discrete-time ARE solver. |

## B2. System level synthesis (modern parameterization)

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| System Level Synthesis | Anderson, Doyle, Low & Matni (2019) | Annual Reviews in Control 47, 364-393 | arXiv:1904.01634 | — | Reframes controller synthesis as designing the closed-loop response (system level parameterization) rather than the controller itself, generalizing Youla and state-space parameterizations of stabilizing controllers. | Provides the convex parameterization underlying the Coarse-ID / robust-adaptive LQR work in topic 03; enables localized control of large-scale linear systems with stability and robustness guarantees. |
