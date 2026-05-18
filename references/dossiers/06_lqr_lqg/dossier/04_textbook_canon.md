# LQR/LQG — Textbook and Pedagogical Canon

The standard textbook treatments of LQR/LQG, in roughly chronological
order. Each volume covers the full LQR/LQG arc (Riccati equation,
separation principle, stability, robustness) but with different
emphasis: Kwakernaak & Sivan is the classical reference; Anderson &
Moore is the standard graduate text; Lewis et al. is the modern
engineering exposition used in the curriculum's Part II; Bertsekas Vol. I
embeds LQR within the broader dynamic-programming framework.

## D1. Classical and standard textbook references

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Linear Optimal Control Systems | Kwakernaak & Sivan (1972) | Wiley-Interscience | (no arXiv) | — | The first comprehensive textbook on LQR / LQG, covering deterministic and stochastic linear-quadratic problems for continuous and discrete time. | Sets the canonical pedagogical structure (state-space LQR → Kalman filter → LQG → robustness) that later textbooks build on. |
| Optimal Control: Linear Quadratic Methods | Anderson & Moore (2007) | Dover Publications (republication of 1990 Prentice-Hall ed.) | (no arXiv) | — | The standard graduate textbook on linear quadratic methods; covers LQR, LQG, LQG/LTR robustness recovery, and the H₂ interpretation. | Develops LQR/LQG as a unified design method including frequency-domain interpretation and robustness limits; the canonical reference for LQG/LTR. |

## D2. Modern engineering text and DP-embedded treatment

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Optimal Control (3rd Edition) | Lewis, Vrabie & Syrmos (2012) | John Wiley & Sons | (no arXiv) | — | Engineering-oriented textbook covering static optimization, discrete- and continuous-time LQR, tracking, dynamic output feedback, and reinforcement-learning-flavored adaptive optimal control. | Standard modern engineering reference; includes worked Matlab examples and the bridge from LQR/LQG to approximate dynamic programming / adaptive optimal control. |
| Dynamic Programming and Optimal Control, Vol. I (4th Edition) | Bertsekas (2017) | Athena Scientific | (no arXiv) | — | Graduate text on finite- and infinite-horizon DP including a dedicated treatment of LQR as the canonical example of closed-form DP on linear-Gaussian dynamics. | Embeds LQR within the abstract DP framework: derives the LQR Riccati recursion as a special case of the value-iteration / Bellman-operator machinery used throughout the volume. |
