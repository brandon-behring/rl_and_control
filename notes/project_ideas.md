# Project Ideas

Concrete project ideas with hardware requirements and curriculum prerequisites.

---

## Capstone Options (Week 27)

1. **Gros-Zanon Demonstrator**: MPC with wrong model + RL cost tuning on a Brax environment.
   - Hardware: RTX 2070S sufficient
   - Prereqs: W15-16 (MPC), W20 (Gros-Zanon), W9 (SAC)

2. **SSM World Model for Control**: Mamba-based world model on DMControl, analyzed with control tools.
   - Hardware: RTX 2070S (state-based) or RTX 3090 (pixel-based)
   - Prereqs: W22 (world models), W24 (SSM world models)

3. **Decision-Aware Model Benchmark**: VAML vs VaGraM vs MSE model learning on 5 tasks.
   - Hardware: RTX 2070S sufficient
   - Prereqs: W22 (decision-aware learning)

4. **Adaptive Control vs RL Showdown**: Changing dynamics — compare MRAC vs SAC vs MPC+adaptation.
   - Hardware: RTX 2070S sufficient (Julia + Python)
   - Prereqs: W17 (adaptive control), W9 (SAC), W15 (MPC)

## Smaller Projects (throughout curriculum)

*Add project ideas as they emerge from weekly work.*

---

*Hardware note: RTX 2070S (8GB) handles all state-based RL and MPC work.
Pixel-based world models and large-scale sim-to-real need a 24 GB GPU (RTX 3090-class), not acquired as of 2026-12-05.*
