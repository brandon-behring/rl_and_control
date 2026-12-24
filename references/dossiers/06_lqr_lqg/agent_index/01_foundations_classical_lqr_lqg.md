# Foundations — Classical LQR, Kalman Filter, and the Separation Principle

The 1960-1971 founding papers of linear quadratic optimal control. These
four references establish the deterministic LQR (Kalman 1960 Boletín),
the discrete and continuous-time Kalman filter (Kalman 1960 Trans. ASME;
Kalman & Bucy 1961), and the LQG synthesis with the separation principle
(Athans 1971 IEEE TAC).

## A1. LQR origin

- **Contributions to the Theory of Optimal Control** — Kalman (Bol. Soc. Mat. Mexicana 1960).
  - **Source:** https://boletin.math.org.mx/pdf/2/5/BSMM%282%29.5.102-119.pdf
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Variational / Hamilton-Jacobi treatment of finite- and infinite-horizon LQ optimal control; derives the optimal feedback gain as u(t) = -R⁻¹B'P(t)x(t) where P satisfies a matrix Riccati equation.
  - **Result:** Gives a complete theory of the regulator problem for deterministic linear systems with quadratic cost, through the Hamilton-Jacobi equation and the concepts of controllability and observability; introduces the algebraic and differential Riccati equations governing optimal state feedback.
  - **Status:** Verified; (Boletín pre-DOI era — flagged for human-eye verification).

## A2. Kalman filter — discrete time and continuous time

- **A New Approach to Linear Filtering and Prediction Problems** — Kalman (Trans. ASME J. Basic Eng. 1960).
  - **Source:** https://doi.org/10.1115/1.3662552
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Recursive Bayes filter on the conditional Gaussian state for discrete-time linear systems with Gaussian process and measurement noise; minimum-mean-square-error estimation via prediction + correction update.
  - **Result:** Defines the discrete Kalman filter; the duality with LQR (LQR Riccati ↔ Kalman covariance Riccati) makes the filter and the regulator structurally identical computations.
  - **Status:** Verified.

- **New Results in Linear Filtering and Prediction Theory** — Kalman & Bucy (J. Basic Eng. 1961).
  - **Source:** https://doi.org/10.1115/1.3658902
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Continuous-time extension of the Kalman filter; the error covariance satisfies a matrix differential Riccati equation, and the optimal estimator is a linear ODE driven by the innovation.
  - **Result:** Uses the duality between estimation and deterministic control, already shown in the 1960 paper, to prove the continuous-time results.
  - **Status:** Unverified.

## A3. LQG synthesis and the separation principle

- **The Role and Use of the Stochastic Linear-Quadratic-Gaussian Problem in Control System Design** — Athans (IEEE TAC 1971).
  - **Source:** https://doi.org/10.1109/TAC.1971.1099818
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Combine the Kalman filter (estimator) with the LQR (controller) for the output-feedback problem under linear dynamics, quadratic cost, and additive Gaussian noise on state and measurement.
  - **Result:** States and motivates the separation principle: the optimal output-feedback LQG controller is the LQR gain applied to the Kalman-filter state estimate, with the two designs decoupled. Editorial reference for the 1971 IEEE TAC special issue on LQG.
  - **Status:** Unverified.

## A4. Margins of LQG

- **Guaranteed Margins for LQG Regulators** — Doyle (IEEE TAC 23(4), 756-757, 1978).
  - **Source:** https://doi.org/10.1109/TAC.1978.1101812
  - **Code:** — (no repo; the plant is reproduced in the companions of Chapter 13)
  - **Mechanism:** Gives one continuous-time plant with two states on which the LQG design becomes arbitrarily sensitive to a gain error as the state weight and the process noise grow.
  - **Result:** LQG has no guaranteed margins. This is a statement about the family of designs: every single LQG loop is stable on an open interval of gains around the nominal one.
  - **Status:** Verified.
