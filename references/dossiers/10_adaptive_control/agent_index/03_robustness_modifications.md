# Adaptive Control — Robustness Modifications

The robustness crisis of the early 1980s and its resolution: Rohrs et al. 1985 produced a concrete MRAC failure under unmodeled dynamics; Ioannou & Kokotović 1984 σ-modification + subsequent fixes restored bounded parameter estimates and robust stability; Anderson 2005 reviews five failures of the theory, this one among them.

## C1. The robustness counterexample

- **Rohrs counterexample** — Rohrs, Valavani, Athans & Stein (IEEE Transactions on Automatic Control 1985).
  - **Source:** https://doi.org/10.1109/TAC.1985.1104070
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Constructs an explicit first-order plant with two unmodeled complex poles (relative degree 3) and shows that sinusoidal reference inputs at specific frequencies, or output disturbances at any frequency including a constant one, can drive the parameter estimates of canonical MRAC without bound.
  - **Result:** Proves that 1970s adaptive-control stability proofs were not robust to unmodeled high-frequency dynamics; catalyzes the entire robust-adaptive-control research program of the late 1980s.
  - **Status:** Verified.

## C2. Sigma-modification & parameter-drift fixes

- **σ-modification** — Ioannou & Kokotović (Automatica 1984).
  - **Source:** https://doi.org/10.1016/0005-1098%2884%2990009-8
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Diagnoses parameter drift as the central robustness failure mode; adds a small leakage term `−σ·θ̂` to the adaptive law that bounds parameter estimates and trades off ideal-case asymptotic convergence for robust bounded behavior under unmodeled dynamics.
  - **Result:** Introduces σ-modification, the canonical fix for parameter drift; opens the broader robust-adaptive program later joined by e-modification, projection, dead-zones, and composite adaptive control.
  - **Status:** Unverified.

## C3. Diagnosis & textbook synthesis

- **Failures of Adaptive Control Theory** — Anderson (Communications in Information and Systems 2005).
  - **Source:** https://projecteuclid.org/journals/communications-in-information-and-systems/volume-5/issue-1/Failures-of-Adaptive-Control-Theory-and-their-Resolution/cis/1149698471.full
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Reviews five cases in which theory and practice did not agree: the MIT rule, bursting, the Rohrs counterexample, iterative identification and controller redesign, and multiple-model adaptive control.
  - **Result:** Explains each instability and how to avoid it: adaptation slower than the plant dynamics (MIT rule), persistently exciting signals or no adaptation at a constant set point (bursting), no abrupt controller changes (iterative redesign, multiple models).
  - **Status:** Unverified.

- **Robust Adaptive Control** — Ioannou & Sun (Prentice-Hall 1996 / Dover 2012).
  - **Source:** https://flyingv.ucsd.edu/krstic/teaching/282/ioannousun.pdf
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Graduate textbook covering parametric models, Lyapunov stability theorems for adaptive systems, σ-modification, e-modification, projection, dead-zones, composite adaptive control, and persistence-of-excitation theory.
  - **Result:** The definitive textbook reference for robust adaptive control; cited by virtually every subsequent paper in the area as the foundational stability-theory text.
  - **Status:** Unverified.
