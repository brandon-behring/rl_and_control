# Adaptive Control — MRAC Foundations & Lyapunov Analysis

Origin of model-reference adaptive control (MRAC) and the canonical
Lyapunov-based stability theory built on top of it. Covers Whitaker's
1958 MIT-rule formulation, Parks' 1966 Lyapunov redesign that fixed its
instability, and the Narendra-Annaswamy monograph that consolidated the
field's stability analysis through the 1980s.

## A1. MIT rule & origin of MRAC

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Design of Model-Reference Adaptive Control Systems for Aircraft | Whitaker, Yamron & Kezer (1958) | MIT Instrumentation Laboratory Report R-164 | (no arXiv) | — | Introduces MRAC for aircraft autopilot adaptation: a reference model defines desired closed-loop behavior, and a gradient-descent rule (the "MIT rule") adjusts controller gains to drive tracking error to zero. | Defines the MRAC architecture and the MIT-rule gradient adaptation law that became the field's starting point. |

## A2. Lyapunov-based redesign

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Liapunov Redesign of Model Reference Adaptive Control Systems | Parks (1966) | IEEE Transactions on Automatic Control 11(3), 362-367 | doi:10.1109/TAC.1966.1098361 | — | Demonstrates that the MIT-rule adaptive law can produce instability and proposes a replacement adaptive law derived from Lyapunov's second method. | Establishes Lyapunov-based stability proofs as the foundation of rigorous MRAC, replacing heuristic gradient laws with provably stable updates. |

## A3. Stable MRAC monograph

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Stable Adaptive Systems | Narendra & Annaswamy (1989) | Prentice-Hall | (no arXiv) | — | Comprehensive monograph on direct and indirect MRAC, persistence of excitation, and parameter convergence under Lyapunov-derived adaptation laws. | Consolidates 1970s-80s direct-MRAC theory into a unified treatment: error models, positive-real conditions, and the persistence-of-excitation requirement for parameter convergence. |
