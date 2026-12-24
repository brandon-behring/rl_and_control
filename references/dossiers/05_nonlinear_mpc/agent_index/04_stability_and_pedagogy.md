# Stability, Economic MPC & Pedagogy — Entries

Six entries: two foundational stability results (Mayne et al. survey, Chen
& Allgöwer quasi-infinite horizon), two economic-MPC papers, and two
canonical textbooks (Rawlings-Mayne-Diehl, Grüne-Pannek).

## D1. Stability & recursive feasibility

- **Constrained MPC Stability & Optimality** — Mayne, Rawlings, Rao & Scokaert (Automatica 2000).
  - **Source:** https://doi.org/10.1016/S0005-1098%2899%2900214-9
  - **Code:** — (theoretical survey)
  - **Mechanism:** Survey unifying constrained MPC stability results into a single framework: terminal-equality, terminal-cost-only, terminal-set + terminal-cost, and contractive-constraint families. Names three ingredients (terminal cost F, terminal constraint set Xf, local controller κf) and gives four conditions, A1-A4, that are sufficient for closed-loop stability: Xf is closed, contains the origin and lies in the state constraints; κf satisfies the input constraints on Xf; Xf is positively invariant under κf; F is a local Lyapunov function on Xf.
  - **Result:** The canonical reference for "when does MPC have a closed-loop stability guarantee?" Frames the three ingredients and four conditions that virtually every subsequent stability proof for constrained MPC / NMPC reduces to.
  - **Status:** Verified.

- **Quasi-Infinite Horizon NMPC** — Chen & Allgöwer (Automatica 1998).
  - **Source:** https://doi.org/10.1016/S0005-1098%2898%2900073-9
  - **Code:** — (theoretical paper; reference implementations in textbooks and do-mpc examples)
  - **Mechanism:** Adds a quadratic terminal cost and a terminal region (a sublevel set of a control-Lyapunov function computed from the Jacobian linearization at the origin) to a finite-horizon NMPC. Inside the terminal region, a local stabilizing linear feedback maintains the CLF decrease.
  - **Result:** First widely-cited explicit construction of terminal cost + terminal region for nonlinear MPC. Establishes asymptotic stability for both stable and unstable nonlinear plants with input constraints. Baseline for the entire quasi-infinite-horizon literature.
  - **Status:** Unverified.

## D2. Economic MPC

- **Lyapunov Function for Economic MPC** — Diehl, Amrit & Rawlings (IEEE TAC 2011).
  - **Source:** https://ieeexplore.ieee.org/document/5672577/
  - **Code:** — (theoretical paper)
  - **Mechanism:** For nonlinear systems and economic stage costs satisfying strong duality of the steady-state problem, constructs a rotated Lyapunov function: stage-cost shifted by a duality term. The rotated cost decreases along closed-loop trajectories even when the raw economic cost does not.
  - **Result:** First explicit Lyapunov function for economic (non-tracking) MPC. Opens the dissipativity-based line of stability proofs for economic MPC; stated with a terminal equality constraint, for finite and infinite horizons; the terminal-cost case is Amrit, Rawlings & Angeli (Annual Reviews in Control 35(2), 178-186, 2011, doi:10.1016/j.arcontrol.2011.10.011).
  - **Status:** Unverified.

- **Average Performance of Economic MPC** — Angeli, Amrit & Rawlings (IEEE TAC 2012).
  - **Source:** https://doi.org/10.1109/TAC.2011.2179349
  - **Code:** — (theoretical paper)
  - **Mechanism:** Analyzes the asymptotic average closed-loop cost of economic MPC and shows it never exceeds the optimal steady-state operation cost. Proposes two modified controllers: one whose average cost is guaranteed to be no worse than that of a chosen periodic orbit, and one that enforces constraints on average quantities.
  - **Result:** Establishes that the average cost of economic MPC, with the best steady state as terminal constraint, is never worse than the cost of that steady state. The bound needs no dissipativity. If the system is dissipative, steady-state operation is already optimal on average, so a lower average cost is possible only without dissipativity.
  - **Status:** Unverified.

## D3. Pedagogy & textbooks

- **Model Predictive Control (textbook, 2nd Edition)** — Rawlings, Mayne & Diehl (Nob Hill Publishing 2017).
  - **Source:** https://sites.engineering.ucsb.edu/~jbraw/mpc/
  - **Code:** https://bitbucket.org/rawlings-group/mpc-tools-casadi (MPCTools — companion code release on CasADi; the old `github.com/JBRawlings/MPC-Tools` URL is 404, checked 2026-12-05)
  - **Mechanism:** Graduate textbook covering linear and nonlinear MPC. The 2nd edition adds Diehl as coauthor and a new Chapter 8 "Numerical Optimal Control" with direct multiple shooting, direct collocation, RTI, and IPOPT/HPIPM-style QP solvers.
  - **Result:** Canonical theoretical reference for both linear and nonlinear MPC. Unifies the stability theorems (Mayne et al. 2000) with the algorithmic treatment (Diehl) in one volume; widely adopted for graduate MPC courses.
  - **Status:** Verified.

- **Nonlinear Model Predictive Control (textbook, 2nd Edition)** — Grüne & Pannek (Springer 2017).
  - **Source:** https://doi.org/10.1007/978-3-319-46024-6
  - **Code:** — (companion Matlab and C++ code distributed with the book)
  - **Mechanism:** Textbook focused on NMPC for discrete-time and sampled-data systems. Explicitly covers stability with and without stabilizing terminal conditions (Grüne's prediction-horizon-only suboptimality analysis), terminal cost / set constructions, and economic NMPC.
  - **Result:** Complementary to Rawlings-Mayne-Diehl: focuses on NMPC-without-terminal-constraints (where stability follows from a sufficient prediction horizon) and on economic-NMPC suboptimality bounds derived from dissipativity.
  - **Status:** Unverified.
