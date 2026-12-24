# Adaptive Control — L1 Adaptive Control

The L1 adaptive architecture (Cao & Hovakimyan, mid-2000s) inserts a
low-pass filter between the adaptive law and the control input. Its
authors claim that the filter decouples the adaptation rate from
robustness, gives transient-performance bounds that follow from design
parameters, and allows very fast adaptation. This claim is disputed:
Ioannou et al. (2014) find, for a simple plant with measured state, that the
filter lowers performance and the robust-stability margin compared with
standard MRAC, and that very high gains make the adaptive law stiff and the
scheme less robust to unmodeled dynamics; Ortega & Panteley (2016) argue that the
adaptation is unnecessary in this scheme. NASA AirSTAR flight tests ran the
architecture on a subscale jet transport.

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
| Flight Test of an L1 Adaptive Controller on the NASA AirSTAR Flight Test Vehicle | Gregory, Xargay, Cao & Hovakimyan (2010) | AIAA GNC 2010 | (no arXiv) | — | Reports flight-test results from the AirSTAR-mounted L1 controller, including pilot-in-the-loop evaluation under simulated component failures and dynamic envelope changes. | Reports a successful flight test of a direct all-adaptive controller with pilot in the loop on a subscale jet transport. |

## D4. Critique

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| L1-Adaptive Control: Stability, Robustness, and Interpretations | Ioannou, Annaswamy, Narendra, Jafari, Rudd, Ortega & Boskovic (2014) | IEEE Transactions on Automatic Control 59(11), 3075-3080 | doi:10.1109/TAC.2014.2318871 | — | Compares the L1 architecture with standard MRAC. | For a simple plant with measured state, the input filter "deteriorates the performance and robust stability margin bounds compared to standard MRAC"; very high adaptive gains make the adaptive law stiff and the scheme less robust to unmodeled dynamics, against the claim that adaptation rate and robustness are decoupled (abstract). |
| Adaptation Is Unnecessary in L1-Adaptive Control: What Makes an Adaptive Controller "Adaptive"? | Ortega & Panteley (2016) | IEEE Control Systems 36(1), 47-52 | doi:10.1109/MCS.2015.2495023 (preprint arXiv:1409.2389) | — | Asks what the adaptation contributes to the L1 scheme. | Argues that it is unnecessary there. |
