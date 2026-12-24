# Adaptive Control — Self-Tuning Regulators & Indirect Adaptive

Indirect-adaptive line: estimate plant parameters online (recursive least-squares), then feed them into a fixed control-design rule under the certainty-equivalence assumption. Åström & Wittenmark 1973 defined the STR; Goodwin & Sin 1984 and Åström & Wittenmark 1995 consolidated the textbook treatment.

## B1. Self-tuning regulator origin

- **Self-Tuning Regulator (STR)** — Åström & Wittenmark (Automatica 1973).
  - **Source:** https://doi.org/10.1016/0005-1098%2873%2990073-3
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Recursive least-squares estimates plant parameters online; the estimate is plugged into the closed-form minimum-variance certainty-equivalent controller as if it were the true plant. The composite scheme is the self-tuning regulator (STR).
  - **Result:** Analyzes the self-tuning regulator: if the parameter estimates converge, the control law is the minimum-variance law of the true system, although the least-squares estimate is biased. It applies certainty equivalence, a principle known since Simon (1956) and Theil (1957); pairs with MRAC as the two canonical adaptive-control architectures.
  - **Status:** Unverified.

## B2. Indirect-adaptive textbooks

- **Adaptive Filtering, Prediction and Control** — Goodwin & Sin (Prentice-Hall 1984 / Dover 2009).
  - **Source:** https://store.doverpublications.com/products/9780486469324
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Discrete-time treatment of recursive identification (RLS, projection algorithm), self-tuning controllers (minimum variance, pole placement), and full stability/convergence analysis for the indirect-adaptive line.
  - **Result:** The standard reference for discrete-time indirect adaptive control; unifies recursive identification and self-tuning control under a projection-algorithm framework.
  - **Status:** Unverified.

- **Adaptive Control (2nd Edition)** — Åström & Wittenmark (Addison-Wesley 1995 / Dover 2008).
  - **Source:** https://store.doverpublications.com/products/9780486462783
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Comprehensive textbook covering MRAC, STR, gain scheduling, dual control framing, robustness modifications, and applications. Continuous and discrete-time treatments.
  - **Result:** The most-cited adaptive-control textbook overall; bridges direct-MRAC and indirect-STR traditions into a single pedagogical narrative.
  - **Status:** Unverified.
