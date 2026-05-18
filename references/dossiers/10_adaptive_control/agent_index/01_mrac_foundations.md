# Adaptive Control — MRAC Foundations & Lyapunov Analysis

Direct-adaptive control founded by Whitaker's 1958 MIT-rule architecture and stabilized by Parks 1966 Lyapunov redesign. The Narendra-Annaswamy 1989 monograph consolidates direct-MRAC theory.

## A1. MIT rule & origin of MRAC

- **Whitaker MRAC / MIT rule** — Whitaker, Yamron & Kezer (MIT Instrumentation Laboratory 1958).
  - **Source:** https://scholar.google.com/scholar_lookup?title=Design+of+model+reference+adaptive+control+systems+for+aircraft+%28Report+R-164%29&author=H.+Whitaker&author=J.+Yamron&author=A.+Kezer&publication_year=1958
  - **Code:** — (no widely-known repo)
  - **Mechanism:** A reference model defines the desired closed-loop response; controller gains are adjusted online by gradient descent (the MIT rule) on the squared tracking error between the plant and the reference model. Used for aircraft autopilot adaptation across operating conditions.
  - **Result:** Defines the MRAC architecture that becomes the central direct-adaptive paradigm; the MIT-rule gradient law is the field's heuristic starting point.
  - **Status:** Unverified.

## A2. Lyapunov-based redesign

- **Parks Lyapunov MRAC** — Parks (IEEE Transactions on Automatic Control 1966).
  - **Source:** https://doi.org/10.1109/TAC.1966.1098361
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Replaces the MIT-rule gradient adaptation law with an adaptation law derived from Lyapunov's second method so that the closed-loop adaptive system has a Lyapunov function whose derivative is negative semi-definite, giving stability by construction.
  - **Result:** Establishes Lyapunov-based stability analysis as the rigorous foundation for MRAC, displacing heuristic gradient laws and enabling subsequent stability theorems.
  - **Status:** Unverified.

## A3. Stable MRAC monograph

- **Stable Adaptive Systems** — Narendra & Annaswamy (Prentice-Hall 1989).
  - **Source:** https://archive.org/details/stableadaptivesy0000nare
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Comprehensive treatment of direct and indirect MRAC for linear plants, with error-model classification, positive-real conditions for stability, and persistence-of-excitation analysis for parameter convergence.
  - **Result:** The canonical 1980s-era reference consolidating direct-MRAC theory; cited as the standard stability reference in robust-adaptive-control papers of the 1990s-2000s.
  - **Status:** Unverified.
