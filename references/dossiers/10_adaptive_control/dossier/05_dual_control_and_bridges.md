# Adaptive Control — Dual Control & Modern Bridges

Fel'dbaum's 1960 dual-control formulation is contemporary with the first
MRAC work (1958) and predates the STR (1973). It asks the question that the
rest of adaptive control side-steps: in
a stochastic system with unknown parameters, optimal control inputs
both *direct* the system AND *probe* it for information. The full
dual-control problem is computationally intractable, so most practical
adaptive controllers approximate it via certainty equivalence or
cautious control. Modern stochastic MPC and learning-based control
descend from this lineage. Also includes Krstić-Kanellakopoulos-
Kokotović adaptive backstepping for nonlinear plants and the
Annaswamy-Fradkov historical synthesis bridging adaptive control to
modern learning.

## E1. Dual control origin

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Dual Control Theory, I and II | Fel'dbaum (1960) | Avtomatika i Telemekhanika 21(9), 1240-1249 and 21(11), 1453-1464 / Automation and Remote Control transl. 1961 | https://www.mathnet.ru/eng/at12624, https://www.mathnet.ru/eng/at12665 | — | Part I introduces the idea and formulates the problem; Part II gives the general algorithm, a dynamic program over information states. Optimal control inputs both regulate the plant *and* generate information that reduces parameter uncertainty. | Originates the dual-control problem: the input must both regulate the plant and probe it. It is contemporary with the first MRAC work and predates the STR; both can be read as approximations that drop the probing component. |

## E2. Modern dual control / stochastic MPC bridge

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Stochastic Model Predictive Control with Active Uncertainty Learning: A Survey on Dual Control | Mesbah (2018) | Annual Reviews in Control 45, 107-117 | doi:10.1016/j.arcontrol.2017.11.001 | — | Surveys stochastic MPC formulations where the control input has both a directing effect (driving the state) and a probing effect (reducing parameter uncertainty), and reviews approximations: certainty-equivalent, cautious, explicit dual, and persistent-excitation-augmented MPC. | The modern entry point connecting adaptive control's dual-control roots to current stochastic MPC + learning-based control literature; explicit taxonomy of dual approximations. |

## E3. Adaptive control / learning historical synthesis

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| A Historical Perspective of Adaptive Control and Learning | Annaswamy & Fradkov (2021) | Annual Reviews in Control 52, 18-41 | arXiv:2108.11336 | — | Chronological synthesis of adaptive control from Whitaker 1958 through L1 to deep-RL-era learning-based control, identifying recurring themes (stability, robustness, learning) across communities. | A historical map placing MRAC, STR, L1, dual control, and reinforcement learning on a single timeline; useful for orienting RL researchers in the adaptive-control canon. |

## E4. Nonlinear adaptive backstepping

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Nonlinear and Adaptive Control Design | Krstić, Kanellakopoulos & Kokotović (1995) | John Wiley & Sons | (no arXiv) | — | Develops adaptive backstepping: a recursive design methodology for strict-feedback nonlinear systems with unknown parameters, building controller and adaptation laws layer-by-layer through Lyapunov functions. | Extends adaptive control beyond linear plants to a broad class of nonlinear systems; canonical reference for nonlinear adaptive control. |
