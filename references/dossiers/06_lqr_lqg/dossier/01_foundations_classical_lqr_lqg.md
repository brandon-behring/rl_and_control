# LQR/LQG — Foundations: Classical LQR, Kalman Filter, and the Separation Principle

The 1960-1971 foundational papers that established linear quadratic optimal
control. Includes Kalman's two 1960 papers (LQR and the Kalman filter),
Kalman & Bucy's continuous-time extension, and Athans' 1971 unifying review
of the stochastic LQG problem.

## A1. LQR origin

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Contributions to the Theory of Optimal Control | Kalman (1960) | Boletín de la Sociedad Matemática Mexicana 5, 102-119 | (no arXiv) | — | Introduces the linear quadratic regulator: optimal state feedback for linear dynamics with quadratic cost is the solution of a matrix Riccati equation. | Establishes LQR through the Hamilton-Jacobi equation of the calculus of variations; derives the algebraic and differential Riccati equations governing the optimal feedback gain. |

## A2. Kalman filter and Kalman-Bucy continuous time

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| A New Approach to Linear Filtering and Prediction Problems | Kalman (1960) | Transactions of the ASME — Journal of Basic Engineering 82(D), 35-45 | doi:10.1115/1.3662552 | — | Recursive state estimator for discrete linear systems with Gaussian noise; minimizes mean-square estimation error. | Defines the discrete Kalman filter as a recursive Bayes filter on the conditional Gaussian state; the dual of the LQR Riccati equation. |
| New Results in Linear Filtering and Prediction Theory | Kalman & Bucy (1961) | Journal of Basic Engineering 83(1), 95-108 | doi:10.1115/1.3658902 | — | Continuous-time extension of the Kalman filter via a differential Riccati equation for the error covariance. | Uses the duality between estimation and deterministic control, already shown in the 1960 paper, to prove the continuous-time results. |

## A3. The LQG synthesis and separation principle

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| The Role and Use of the Stochastic Linear-Quadratic-Gaussian Problem in Control System Design | Athans (1971) | IEEE Transactions on Automatic Control 16(6), 529-552 | doi:10.1109/TAC.1971.1099818 | — | Tutorial / unifying review of LQG: combine the Kalman filter (estimator) with the LQR (controller) for output-feedback optimal control under Gaussian noise. | States and motivates the separation principle: the optimal output-feedback LQG controller is the LQR gain applied to the Kalman-filter state estimate, with the two designs decoupled. |

## A4. Margins of LQG

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Guaranteed Margins for LQG Regulators | Doyle (1978) | IEEE Transactions on Automatic Control 23(4), 756-757 | doi:10.1109/TAC.1978.1101812 | — | One continuous-time plant with two states on which the LQG design becomes arbitrarily sensitive to a gain error as the state weight and the process noise grow. | LQG has no guaranteed margins: there is no positive margin that all LQG designs share, although every single loop tolerates a small enough gain error. |
