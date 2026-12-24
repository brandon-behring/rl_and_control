# Nonlinear MPC — Stability, Economic MPC & Pedagogy

The theory side of NMPC: when does the closed-loop system inherit a stability
guarantee from the receding-horizon optimization, and how is that guarantee
constructed (terminal cost, terminal set, dissipativity)? Includes the
economic-MPC line that drops the tracking-stage cost in favor of an economic
objective, plus the canonical textbook treatments.

## D1. Stability & recursive feasibility

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Constrained model predictive control: Stability and optimality | Mayne, Rawlings, Rao & Scokaert (2000) | Automatica 36(6), 789-814 | doi:10.1016/S0005-1098%2899%2900214-9 | — | Survey of constrained MPC stability results, unifying the terminal-equality, terminal-cost, terminal-set, and contractive-constraint families into one framework. | Names three ingredients (terminal cost, terminal constraint set, local controller) and gives four conditions on them, A1-A4, that are sufficient for closed-loop stability. |
| A Quasi-Infinite Horizon Nonlinear Model Predictive Control Scheme with Guaranteed Stability | Chen & Allgöwer (1998) | Automatica 34(10), 1205-1217 | doi:10.1016/S0005-1098%2898%2900073-9 | — | Adds a quadratic terminal cost and a terminal region (a sublevel set of a CLF computed from the Jacobian linearization) to a finite-horizon NMPC, yielding asymptotic stability. | First widely-cited construction of an explicit terminal cost + terminal region for nonlinear MPC; baseline for the entire quasi-infinite-horizon literature. |

## D2. Economic MPC

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| A Lyapunov Function for Economic Optimizing Model Predictive Control | Diehl, Amrit & Rawlings (2011) | IEEE Transactions on Automatic Control 56(3), 703-707 | doi:10.1109/TAC.2010.2101291 | — | For economic stage costs satisfying strong duality at the optimal steady state, constructs a rotated Lyapunov function whose decrease implies closed-loop stability under economic NMPC. | First explicit Lyapunov function for economic (non-tracking) MPC; opens the line on dissipativity-based stability proofs without a quadratic tracking stage cost. |
| On Average Performance and Stability of Economic Model Predictive Control | Angeli, Amrit & Rawlings (2012) | IEEE Transactions on Automatic Control 57(7), 1615-1626 | doi:10.1109/TAC.2011.2179349 | — | Analyzes the asymptotic average closed-loop cost of economic MPC and shows it is no worse than the optimal steady-state operation, plus two MPC variants: one no worse on average than a chosen periodic orbit, and one that enforces average constraints. | Establishes that the average cost, with the best steady state as terminal constraint, is never worse than the cost of that steady state; no dissipativity is needed. If the system is dissipative, the steady state is already optimal on average. |

## D3. Pedagogy & textbooks

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Model Predictive Control: Theory, Computation, and Design (2nd Edition) | Rawlings, Mayne & Diehl (2017) | Nob Hill Publishing | (no arXiv) | — | Graduate textbook covering linear and nonlinear MPC, including a dedicated Chapter 8 on numerical optimal control (direct multiple shooting, collocation, RTI, IPOPT/QP solvers). | Canonical theoretical reference for NMPC; the 2nd edition adds Diehl as a coauthor and a new chapter unifying the algorithmic treatment with the stability theory. |
| Nonlinear Model Predictive Control: Theory and Algorithms (2nd Edition) | Grüne & Pannek (2017) | Springer Communications and Control Engineering | doi:10.1007/978-3-319-46024-6 | — | Textbook focused on NMPC for discrete-time and sampled-data systems, with explicit treatment of stability with and without stabilizing terminal conditions plus a chapter on economic NMPC. | Complementary to Rawlings-Mayne-Diehl: focuses on the "NMPC without terminal constraints" line (Grüne's prediction-horizon-only analysis) and economic-NMPC suboptimality bounds. |
