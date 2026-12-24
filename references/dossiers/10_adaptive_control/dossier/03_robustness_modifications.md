# Adaptive Control — Robustness Modifications

The robustness crisis of the early 1980s: Rohrs et al. showed that
canonical MRAC schemes can become unstable under unmodeled dynamics +
disturbances even with seemingly innocuous inputs. The response was a
sequence of adaptive-law modifications (σ-modification, e-modification,
projection, dead-zones) that bound parameter drift and restore robust
stability. Anderson 2005 reviews five failures of the theory, this one
among them.

## C1. The robustness counterexample

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Robustness of Continuous-Time Adaptive Control Algorithms in the Presence of Unmodeled Dynamics | Rohrs, Valavani, Athans & Stein (1985) | IEEE Transactions on Automatic Control 30(9), 881-889 | doi:10.1109/TAC.1985.1104070 | — | Constructs an explicit first-order plant with two unmodeled complex poles where sinusoidal reference inputs at specific frequencies, or output disturbances at any frequency including a constant one, can drive the parameters of canonical MRAC without bound. | The "Rohrs counterexample" — proves that 1970s adaptive-control stability proofs were not robust to unmodeled high-frequency dynamics, motivating an entire decade of robustness modifications. |

## C2. Sigma-modification & parameter-drift fixes

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Instability Analysis and Improvement of Robustness of Adaptive Control | Ioannou & Kokotović (1984) | Automatica 20(5), 583-594 | doi:10.1016/0005-1098%2884%2990009-8 | — | Diagnoses parameter drift as the central robustness failure mode and proposes adding a small leakage term to the adaptive law that bounds parameter estimates without requiring persistence of excitation. | Introduces σ-modification, the canonical fix for parameter drift; opens the broader robust-adaptive-control program (later joined by e-modification, projection, dead-zones, composite adaptive control). |

## C3. Diagnosis & textbook synthesis

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Failures of Adaptive Control Theory and Their Resolution | Anderson (2005) | Communications in Information and Systems 5(1), 1-20 | (no arXiv) | — | Reviews five cases in which theory and practice did not agree: the MIT rule, bursting, the Rohrs counterexample, iterative identification and controller redesign, and multiple-model adaptive control. | Explains each instability and how to avoid it, for example adaptation slower than the plant dynamics and persistently exciting signals. |
| Robust Adaptive Control | Ioannou & Sun (1996) | Prentice-Hall (Dover reprint 2012) | (no arXiv) | — | The canonical graduate textbook on robust adaptive control: parametric models, Lyapunov stability theorems, σ/e-modification, projection, dead-zones, composite adaptation, and persistence-of-excitation theory. | The definitive textbook reference for robust adaptive control; cited by virtually every subsequent paper in the area. |
