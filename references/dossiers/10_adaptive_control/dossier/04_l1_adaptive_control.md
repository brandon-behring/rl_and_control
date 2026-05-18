# Adaptive Control — L1 Adaptive Control

The L1 adaptive architecture (Cao & Hovakimyan, mid-2000s) decouples
adaptation rate from robustness by inserting a low-pass filter between
the adaptive law and the control input. This yields transient-
performance bounds predictable from design parameters (rather than
asymptotic-only) and tolerates very fast adaptation gains without the
high-frequency oscillations that plague classical MRAC. NASA AirSTAR
flight tests demonstrated the architecture on a subscale jet transport.

## D1. L1 adaptive control architecture

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Design and Analysis of a Novel L1 Adaptive Control Architecture with Guaranteed Transient Performance | Cao & Hovakimyan (2008) | IEEE Transactions on Automatic Control 53(2), 586-591 | doi:10.1109/TAC.2007.914282 | — | Inserts a low-pass filter in the feedback loop between the adaptive law and the plant input, allowing arbitrarily fast adaptation while a small-gain (L1-norm) condition guarantees robustness. | Defines the L1 adaptive control architecture with a priori transient-performance bounds — a quantitative improvement over MRAC's asymptotic-only guarantees. |

## D2. Consolidated L1 reference monograph

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| L1 Adaptive Control Theory: Guaranteed Robustness with Fast Adaptation | Hovakimyan & Cao (2010) | SIAM Advances in Design and Control, Vol. 21 | doi:10.1137/1.9780898719376 | — | Book-length treatment of L1 adaptive control: state-feedback and output-feedback variants, time-varying parameter cases, nonlinear extensions, output-predictor architecture, and worked applications. | The consolidated graduate reference for L1 adaptive control; the standard citation for anyone applying the method. |

## D3. NASA AirSTAR flight applications

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| L1 Adaptive Control Design for NASA AirSTAR Flight Test Vehicle | Gregory, Cao, Xargay, Hovakimyan & Zou (2009) | AIAA GNC 2009 | (no arXiv) | — | Designs an L1 adaptive flight control law for the AirSTAR subscale jet transport with multivariable inner-loop architecture and adaptation gains targeted at upset-recovery regimes. | The first detailed L1 controller design for a flight-grade subscale jet transport; sets up the 2010 flight-test campaign. |
| Flight Test of an L1 Adaptive Controller on the NASA AirSTAR Flight Test Vehicle | Gregory, Xargay, Cao & Hovakimyan (2010) | AIAA GNC 2010 | (no arXiv) | — | Reports flight-test results from the AirSTAR-mounted L1 controller, including pilot-in-the-loop evaluation under simulated component failures and dynamic envelope changes. | First reported successful flight test of a direct all-adaptive controller with pilot in the loop on a subscale jet transport. |
