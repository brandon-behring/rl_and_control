# Linear MPC — Robust & Tube MPC

Robust linear MPC handles bounded additive disturbances by replacing a single
nominal trajectory with a "tube" — a sequence of sets containing all possible
state trajectories under the disturbance. Tube cross-sections are constructed
from a robust positively invariant (RPI) set, and the online QP is solved on
the nominal center of the tube with constraints tightened by the tube radius.
This sub-area is foundational to any production linear-MPC deployment because
real systems always have disturbance bounds.

## D1. Tube-based robust MPC

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Robust model predictive control of constrained linear systems with bounded disturbances | Mayne, Seron & Rakovic (2005) | Automatica 41(2), 219-224 | doi:10.1016/j.automatica.2004.08.019 | — | Introduces rigid-tube MPC: the online QP is solved on a nominal trajectory and constraints are tightened by a pre-computed disturbance-induced RPI set. | Establishes the standard tube-MPC formulation for constrained LTI systems with bounded additive disturbances; online computation comparable to nominal MPC. |

## D2. Minimal RPI set computation

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Invariant approximations of the minimal robustly positively invariant set | Rakovic, Kerrigan, Kouvaritakis & Mayne (2005) | IEEE Transactions on Automatic Control 50(3), 406-410 | doi:10.1109/TAC.2005.843854 | — | A finite-time algorithm to compute outer polyhedral approximations of the minimal robust positively invariant (mRPI) set of an asymptotically stable LTI system with bounded disturbances. | Makes tube MPC practically computable: gives a constructive procedure for the RPI set that defines the tube cross-section, with a priori specified approximation accuracy. |
