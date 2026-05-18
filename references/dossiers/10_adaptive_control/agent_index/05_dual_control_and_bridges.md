# Adaptive Control — Dual Control & Modern Bridges

Mirror of dossier file `05_dual_control_and_bridges.md`. File 05 uses
the `E` anchor prefix per the per-file letter-prefix convention.

## E1. Dual control origin

- **Dual Control Theory, I** — Fel'dbaum (Avtomatika i Telemekhanika 21(9), 1240-1249, 1960; Automation and Remote Control translation 1961).
  - **Source:** https://en.wikipedia.org/wiki/Dual_control_theory
  - **Code:** —
  - **Mechanism:** Formulates stochastic optimal control with unknown parameters as a dynamic program over information states, exposing the inherent tradeoff: optimal control inputs both regulate the plant and generate information that reduces parameter uncertainty.
  - **Result:** Originates the dual-control problem and the probing-vs-caution tradeoff; predates and conceptually contains MRAC / STR as approximations that drop the probing component.
  - **Status:** Unverified; (no widely-known repo); (uncertain venue).

## E2. Modern dual control / stochastic MPC bridge

- **Stochastic Model Predictive Control with Active Uncertainty Learning: A Survey on Dual Control** — Mesbah (Annual Reviews in Control 45, 107-117, 2018).
  - **Source:** https://doi.org/10.1016/j.arcontrol.2017.11.001
  - **Code:** —
  - **Mechanism:** Surveys stochastic MPC formulations where the control input has both a directing effect (driving the state) and a probing effect (reducing parameter uncertainty), and reviews approximations: certainty-equivalent, cautious, explicit dual, and persistent-excitation-augmented MPC.
  - **Result:** The modern entry point connecting adaptive control's dual-control roots to current stochastic MPC + learning-based control literature; explicit taxonomy of dual approximations.
  - **Status:** Unverified; (no widely-known repo).

## E3. Adaptive control / learning historical synthesis

- **A Historical Perspective of Adaptive Control and Learning** — Annaswamy & Fradkov (Annual Reviews in Control 52, 18-41, 2021).
  - **Source:** https://arxiv.org/abs/2108.11336
  - **Code:** —
  - **Mechanism:** Chronological synthesis of adaptive control from Whitaker 1958 through L1 to deep-RL-era learning-based control, identifying recurring themes (stability, robustness, learning) across communities.
  - **Result:** A historical map placing MRAC, STR, L1, dual control, and reinforcement learning on a single timeline; useful for orienting RL researchers in the adaptive-control canon.
  - **Status:** Unverified; (no widely-known repo).

## E4. Nonlinear adaptive backstepping

- **Nonlinear and Adaptive Control Design** — Krstić, Kanellakopoulos & Kokotović (John Wiley & Sons 1995).
  - **Source:** https://www.wiley.com/en-us/Nonlinear+and+Adaptive+Control+Design-p-9780471127321
  - **Code:** —
  - **Mechanism:** Develops adaptive backstepping: a recursive design methodology for strict-feedback nonlinear systems with unknown parameters, building controller and adaptation laws layer-by-layer through Lyapunov functions.
  - **Result:** Extends adaptive control beyond linear plants to a broad class of nonlinear systems; canonical reference for nonlinear adaptive control.
  - **Status:** Unverified; (no widely-known repo).
