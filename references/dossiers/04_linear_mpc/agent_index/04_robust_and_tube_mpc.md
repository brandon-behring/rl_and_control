# Linear MPC — Robust & Tube MPC

Five-bullet syntheses for the two foundational papers on tube-based robust
MPC for bounded-disturbance linear systems.

## D1. Tube-based robust MPC

- **Tube MPC for constrained linear systems** — Mayne, Seron & Rakovic (Automatica 2005).
  - **Source:** https://doi.org/10.1016/j.automatica.2004.08.019
  - **Code:** — (no widely-known repo; reference implementations in MPT3, see C2)
  - **Mechanism:** Replaces the single nominal trajectory of standard MPC with a "tube" — a sequence of sets centered on the nominal trajectory whose cross-section is a pre-computed robust positively invariant (RPI) set. The online QP optimizes the nominal trajectory; constraints are tightened by the RPI radius to guarantee the actual (disturbed) trajectory stays in the original constraint set.
  - **Result:** Standard tube-MPC formulation for constrained LTI systems with bounded additive disturbances. Online computation comparable to nominal MPC (same QP size); robustness comes from offline RPI-set computation.
  - **Status:** Unverified.

## D2. Minimal RPI set computation

- **Invariant approximations of the mRPI set** — Rakovic, Kerrigan, Kouvaritakis & Mayne (IEEE TAC 2005).
  - **Source:** https://doi.org/10.1109/TAC.2005.843854
  - **Code:** — (no widely-known repo; reference implementations in MPT3, see C2)
  - **Mechanism:** Finite-time algorithm to compute outer polyhedral approximations of the minimal robust positively invariant (mRPI) set of an asymptotically stable discrete-time LTI system with polyhedrally bounded additive disturbance. Iterative Minkowski-sum construction with an a-priori-specified accuracy tolerance.
  - **Result:** Makes tube MPC practically computable: gives a constructive procedure for the RPI set that defines the tube cross-section. The standard companion paper to Mayne-Seron-Rakovic 2005 — the latter defines the formulation, the former defines how to compute its key offline ingredient.
  - **Status:** Unverified.
