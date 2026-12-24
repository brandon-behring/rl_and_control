# Adaptive Control — Dual Control & Modern Bridges

Mirror of dossier file `05_dual_control_and_bridges.md`. File 05 uses
the `E` anchor prefix per the per-file letter-prefix convention.

## E1. Dual control origin

- **Dual Control Theory, I and II** — Fel'dbaum (Avtomatika i Telemekhanika 21(9), 1240-1249 and 21(11), 1453-1464, 1960; Automation and Remote Control translation 1961).
  - **Source:** https://www.mathnet.ru/eng/at12624 (Part I); https://www.mathnet.ru/eng/at12665 (Part II)
  - **Code:** —
  - **Mechanism:** Part I introduces the idea and formulates the problem; Part II gives the general algorithm, a dynamic program over information states. The tradeoff: optimal control inputs both regulate the plant and generate information that reduces parameter uncertainty.
  - **Result:** Originates the dual-control problem: the input must both regulate the plant and probe it; contemporary with the first MRAC work and earlier than the STR; both can be read as approximations that drop the probing component.
  - **Status:** Verified (bibliographic record); (no widely-known repo).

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
