# Linear MPC — Foundations, Theory & Textbook Canon

Five-bullet syntheses for the foundational surveys, the explicit-MPC
piecewise-affine result, and the modern textbook trio.

## A1. Practitioner survey

- **Garcia-Prett-Morari MPC survey** — Garcia, Prett & Morari (Automatica 1989).
  - **Source:** https://doi.org/10.1016/0005-1098%2889%2990002-2
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Surveys industrial MPC variants (DMC, IDCOM, QDMC) as of 1989, defining MPC as the family of controllers that uses an explicit identifiable model, a finite prediction horizon, and a receding-horizon implementation.
  - **Result:** The first widely-cited academic MPC survey; established the practitioner framing that all later academic MPC theory builds on. Frequently cited as the canonical entry point for MPC's history.
  - **Status:** Verified.

## A2. Explicit MPC & the LQR-to-MPC bridge

- **Explicit LQR for constrained systems** — Bemporad, Morari, Dua & Pistikopoulos (Automatica 2002).
  - **Source:** https://doi.org/10.1016/S0005-1098%2801%2900174-1
  - **Code:** — (no widely-known repo; reference implementation in MPT3, see C2)
  - **Mechanism:** Recasts the constrained finite-horizon LQR QP as a multi-parametric QP (mp-QP) parameterized by the current state x; solves the mp-QP offline: the Karush-Kuhn-Tucker conditions at one parameter give the polyhedral region with the same active constraints, and the rest of the parameter space is explored recursively.
  - **Result:** Proves the optimal state-feedback law is piecewise affine and continuous over polyhedral regions of the state space. Eliminates online QP solution in favor of region lookup + affine evaluation for small problems.
  - **Status:** Unverified.

## A3. Survey of recent developments

- **MPC: Recent Developments and Future Promise** — Mayne (Automatica 2014).
  - **Source:** https://doi.org/10.1016/j.automatica.2014.10.128
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Retrospective survey of MPC's first ~40 years and a forward-look at open theoretical and computational questions, organized around stability/feasibility, robust, stochastic, distributed, and economic MPC.
  - **Result:** Synthesizes the stability/feasibility canon (terminal cost + terminal set) and identifies robust, stochastic, distributed, and economic MPC as the active research frontiers as of 2014. Frequently cited as the standard mid-2010s MPC survey.
  - **Status:** Verified.

## A4. Modern textbook canon

- **Rawlings-Mayne-Diehl MPC textbook (2nd ed.)** — Rawlings, Mayne & Diehl (Nob Hill Publishing 2017).
  - **Source:** https://sites.engineering.ucsb.edu/~jbraw/mpc/
  - **Code:** — (no widely-known repo; companion code at the book's author site)
  - **Mechanism:** Comprehensive textbook covering MPC stability/recursive-feasibility theory (Mayne / Rawlings part) and the numerical methods that solve the online QP/NLP (Diehl part) in a single integrated treatment.
  - **Result:** The canonical modern graduate MPC textbook. First textbook to give equal weight to theory and computation.
  - **Status:** Verified.

- **Borrelli-Bemporad-Morari Predictive Control textbook** — Borrelli, Bemporad & Morari (Cambridge UP 2017).
  - **Source:** http://www.mpc.berkeley.edu/mpc-course-material
  - **Code:** — (no widely-known repo; aligns with MPT3 toolbox, see C2)
  - **Mechanism:** Develops linear-MPC theory and extends it to piecewise-affine prediction models, mixed-logical-dynamical (MLD) systems, and the explicit-MPC / mp-QP machinery.
  - **Result:** Unifies linear and hybrid MPC under multi-parametric programming. The canonical reference for explicit MPC and mp-QP.
  - **Status:** Unverified.

- **Kouvaritakis-Cannon MPC: Classical, Robust and Stochastic** — Kouvaritakis & Cannon (Springer 2016).
  - **Source:** https://doi.org/10.1007/978-3-319-24853-0
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Graduate textbook organized around three formulations: nominal (deterministic), robust (worst-case bounded disturbances, tube methods), and stochastic (chance constraints, probabilistic tubes) linear MPC.
  - **Result:** First textbook to give stochastic MPC a chapter-length treatment alongside robust MPC. Useful when uncertainty is statistical rather than worst-case bounded.
  - **Status:** Unverified.
