# Textbook and Pedagogical Canon

Four standard textbook references for LQR / LQG. Roughly chronological:
Kwakernaak & Sivan 1972 sets the structure; Anderson & Moore 1990/2007
is the standard graduate text and the LQG/LTR canon; Lewis-Vrabie-Syrmos
2012 is the modern engineering exposition (and the curriculum's Part-II
textbook); Bertsekas Vol. I embeds LQR within the broader DP framework.

## D1. Classical and standard textbook references

- **Linear Optimal Control Systems** — Kwakernaak & Sivan (Wiley 1972).
  - **Source:** https://archive.org/details/linearoptimalcon0000kwak
  - **Code:** — (no canonical companion repo)
  - **Mechanism:** Textbook covering deterministic and stochastic linear quadratic problems for continuous and discrete time; LQR, Kalman filter, LQG, stability, asymptotic behavior, and robustness all derived from first principles.
  - **Result:** The first comprehensive LQR/LQG textbook; sets the canonical pedagogical structure (state-space LQR → Kalman filter → LQG → robustness) that all later texts follow.
  - **Status:** Unverified; (archive scan — flagged for human-eye verification of edition).

- **Optimal Control: Linear Quadratic Methods** — Anderson & Moore (Dover 2007; republication of 1990 Prentice-Hall ed.).
  - **Source:** https://store.doverpublications.com/products/9780486457666
  - **Code:** — (no canonical companion repo)
  - **Mechanism:** Graduate textbook covering LQR, LQG, the H₂ frequency-domain interpretation, robustness limits, and the LQG/LTR (loop transfer recovery) design method.
  - **Result:** The standard reference for LQG/LTR; unifies the state-space and frequency-domain views of linear quadratic methods.
  - **Status:** Unverified.

## D2. Modern engineering text and DP-embedded treatment

- **Optimal Control (3rd Edition)** — Lewis, Vrabie & Syrmos (Wiley 2012).
  - **Source:** https://www.wiley.com/en-us/Optimal+Control,+3rd+Edition-p-9780470633496
  - **Code:** — (companion Matlab code distributed by publisher; no canonical public repo)
  - **Mechanism:** Engineering-oriented textbook covering static optimization, discrete- and continuous-time LQR, the tracking problem, dynamic output feedback, and adaptive optimal control bridging classical LQR with approximate dynamic programming and reinforcement learning.
  - **Result:** Modern engineering reference; the bridge from LQR/LQG to approximate dynamic programming / adaptive optimal control. The curriculum's Part-II textbook.
  - **Status:** Unverified.

- **Dynamic Programming and Optimal Control, Vol. I (4th Edition)** — Bertsekas (Athena Scientific 2017).
  - **Source:** http://www.athenasc.com/dpbook.html
  - **Code:** — (no canonical companion repo)
  - **Mechanism:** Graduate text on dynamic programming covering finite- and infinite-horizon DP for deterministic and stochastic problems, with a dedicated treatment of LQR as the canonical example of closed-form DP on linear-Gaussian dynamics.
  - **Result:** Derives the LQR Riccati recursion as a special case of the abstract DP / value-iteration framework; positions LQR within the broader DP literature as the continuous-state companion to tabular DP.
  - **Status:** Unverified.
