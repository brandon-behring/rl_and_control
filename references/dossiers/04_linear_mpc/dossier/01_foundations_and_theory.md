# Linear MPC — Foundations, Theory & Textbook Canon

The foundational survey papers and canonical textbooks for linear model
predictive control. Covers the practitioner-framing 1989 survey, the
explicit-MPC piecewise-affine result that ties constrained LQR to multi-
parametric quadratic programming, the standard mid-2010s research-direction
survey, and the three modern textbooks that synthesize linear-MPC theory,
computation, robust extensions, and stochastic extensions.

## A1. Practitioner survey & receding-horizon framing

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Model predictive control: Theory and practice—A survey | Garcia, Prett & Morari (1989) | Automatica 25(3), 335-348 | doi:10.1016/0005-1098%2889%2990002-2 | — | The first widely-cited survey of MPC, written when MPC was already industrially dominant in refineries but academically nascent. | Establishes the practitioner framing — explicit model + finite prediction horizon + receding-horizon implementation — that all later academic MPC theory builds on. |

## A2. Explicit MPC & the LQR-to-MPC bridge

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| The explicit linear quadratic regulator for constrained systems | Bemporad, Morari, Dua & Pistikopoulos (2002) | Automatica 38(1), 3-20 | doi:10.1016/S0005-1098%2801%2900174-1 | — | Re-casts constrained finite-horizon LQR as a multi-parametric quadratic program parameterized by the current state. | Proves the optimal feedback law is piecewise affine and continuous over polyhedral state-space regions, eliminating online QP solution in favor of a lookup table for small problems. |

## A3. Survey of recent developments

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Model predictive control: Recent developments and future promise | Mayne (2014) | Automatica 50(12), 2967-2986 | doi:10.1016/j.automatica.2014.10.128 | — | A retrospective survey of MPC's first ~40 years and a forward-look at open theoretical and computational questions. | Synthesizes the stability/feasibility canon (terminal cost + terminal set) and identifies robust, stochastic, distributed, and economic MPC as the active research frontiers. |

## A4. Modern textbook canon

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Model Predictive Control: Theory, Computation, and Design (2nd Edition) | Rawlings, Mayne & Diehl (2017) | Nob Hill Publishing | (no arXiv) | — | The canonical modern MPC textbook; collates stability and recursive-feasibility proofs alongside the numerical methods used to solve the online QP. | First textbook to give equal weight to theory (Mayne/Rawlings) and computation (Diehl); the de-facto graduate reference. |
| Predictive Control for Linear and Hybrid Systems | Borrelli, Bemporad & Morari (2017) | Cambridge University Press | (no arXiv) | — | Develops linear-MPC theory and extends it to piecewise-affine prediction models, mixed-logical-dynamical systems, and explicit-MPC machinery. | Unifies linear and hybrid MPC under multi-parametric programming; canonical reference for explicit-MPC / mp-QP. |
| Model Predictive Control: Classical, Robust and Stochastic | Kouvaritakis & Cannon (2016) | Springer (Advanced Textbooks in Control and Signal Processing) | doi:10.1007/978-3-319-24853-0 | — | Graduate textbook covering nominal, robust, and stochastic linear MPC in a single integrated treatment. | First textbook to give stochastic MPC (chance constraints, probabilistic tubes) a chapter-length treatment alongside robust MPC. |
