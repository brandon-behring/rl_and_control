# Adaptive Control — Self-Tuning Regulators & Indirect Adaptive

The indirect-adaptive line: estimate plant parameters online via
recursive identification, then feed those parameters into a fixed
control-design rule (minimum variance, pole placement, GPC). Founded by
Åström & Wittenmark's 1973 self-tuning regulator (STR) and consolidated
by Goodwin & Sin's 1984 textbook.

## B1. Self-tuning regulator origin

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| On Self-Tuning Regulators | Åström & Wittenmark (1973) | Automatica 9(2), 185-199 | doi:10.1016/0005-1098(73)90073-3 | — | Combines recursive least-squares plant identification with minimum-variance certainty-equivalent control: estimate the plant online, then plug the parameter estimate into the closed-form minimum-variance controller as if it were the true plant. | Analyzes the self-tuning regulator (STR): if the parameter estimates converge, the control law is the minimum-variance law of the true system. It applies certainty equivalence, a principle known since Simon (1956) and Theil (1957). |

## B2. Indirect-adaptive textbooks

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Adaptive Filtering, Prediction and Control | Goodwin & Sin (1984) | Prentice-Hall (Dover reprint 2009) | (no arXiv) | — | Graduate text covering recursive least-squares identification, projection algorithms, minimum-variance and pole-placement self-tuning controllers, and stability/convergence analysis for the indirect-adaptive line. | Unifies recursive system identification and self-tuning control under a discrete-time, projection-algorithm framework that became the standard indirect-adaptive reference. |
| Adaptive Control (2nd Edition) | Åström & Wittenmark (1995) | Addison-Wesley (Dover reprint 2008) | (no arXiv) | — | Canonical textbook covering both MRAC and STR with stability theory, robustness modifications, practical implementation considerations, and applications. | The single-most-cited adaptive-control textbook; bridges the direct-MRAC and indirect-STR traditions into one pedagogical narrative. |
