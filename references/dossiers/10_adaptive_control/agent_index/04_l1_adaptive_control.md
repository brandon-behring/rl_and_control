# Adaptive Control — L1 Adaptive Control

The L1 adaptive architecture (Cao & Hovakimyan 2006-2008) inserts a low-pass filter between the adaptive law and the plant input, decoupling adaptation rate from robustness. Hovakimyan & Cao 2010 SIAM book is the consolidated reference; NASA AirSTAR flight tests demonstrate the architecture on a subscale jet transport.

## D1. L1 adaptive control architecture

- **L1 adaptive controller** — Cao & Hovakimyan (IEEE Transactions on Automatic Control 2008).
  - **Source:** https://doi.org/10.1109/TAC.2007.914282
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Adds a low-pass filter in the feedback loop between the adaptive law and the plant input. The filter allows the adaptation gain to be arbitrarily large while a small-gain (L1-norm) condition on the filter + plant guarantees robustness and bounded transient response.
  - **Result:** Defines the L1 adaptive control architecture with a priori transient-performance bounds — a quantitative improvement over MRAC's asymptotic-only guarantees. Forms the basis for the entire L1 line of work.
  - **Status:** Unverified.

## D2. Consolidated L1 reference monograph

- **L1 Adaptive Control Theory** — Hovakimyan & Cao (SIAM 2010).
  - **Source:** https://doi.org/10.1137/1.9780898719376
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Book-length treatment of L1 adaptive control covering state-feedback and output-feedback variants, time-varying parameter cases, nonlinear extensions, output-predictor architecture, and worked applications in flight control and process control.
  - **Result:** The consolidated graduate reference for L1 adaptive control; the standard citation for anyone applying the method.
  - **Status:** Unverified.

## D3. NASA AirSTAR flight applications

- **L1 design for AirSTAR** — Gregory, Cao, Xargay, Hovakimyan & Zou (AIAA GNC 2009).
  - **Source:** https://ntrs.nasa.gov/citations/20090032601
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Designs an L1 adaptive flight-control law for the AirSTAR subscale jet transport with a multivariable inner-loop architecture; adaptation gains tuned for upset-recovery and post-stall regimes.
  - **Result:** First detailed L1 controller design for a flight-grade subscale jet transport; sets up the 2010 flight-test campaign.
  - **Status:** Unverified.

- **L1 flight test on AirSTAR** — Gregory, Xargay, Cao & Hovakimyan (AIAA GNC 2010).
  - **Source:** https://ntrs.nasa.gov/citations/20100033219
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Flight-test campaign using the L1 controller from Gregory et al. 2009 on the NASA AirSTAR Generic Transport Model, including pilot-in-the-loop evaluation under simulated component failures and dynamic envelope changes.
  - **Result:** Reports the first flight test of a direct all-adaptive controller with pilot in the loop on a subscale jet transport.
  - **Status:** Unverified.
