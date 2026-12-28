# Policy Gradient & Actor-Critic — Benchmarking & Reproducibility

Mirror of dossier file `04_benchmarking_and_reproducibility.md`. File 04
uses the `D` anchor prefix per the per-file letter-prefix convention.

## D1. Continuous-control benchmark suite

- **Benchmarking Deep Reinforcement Learning for Continuous Control** — Duan, Chen, Houthooft, Schulman & Abbeel (ICML 2016).
  - **Source:** https://arxiv.org/abs/1604.06778
  - **Code:** —
  - **Mechanism:** Assembles a continuous-control benchmark suite (cart-pole swing-up, 3D humanoid locomotion, partial-observation tasks, hierarchical tasks) and systematically evaluates batch (TRPO, REPS) and online (DDPG) policy-gradient algorithms on it.
  - **Result:** Establishes the rllab benchmark as the de-facto continuous-control evaluation suite of the mid-2010s; provides the first systematic side-by-side comparison of major deep-PG methods on the same tasks and protocol.
  - **Status:** Unverified; (no widely-known repo).

## D2. Reproducibility & seed-variance studies

- **Deep Reinforcement Learning that Matters** — Henderson, Islam, Bachman, Pineau, Precup & Meger (AAAI 2018).
  - **Source:** https://arxiv.org/abs/1709.06560
  - **Code:** —
  - **Mechanism:** Replicates DDPG, TRPO, PPO, and ACKTR across multiple seeds, hyperparameter settings, network architectures, and reward-scale choices on MuJoCo benchmarks, documenting the resulting variance in reported scores.
  - **Result:** Documents that reported deep-RL improvements often vanish or reverse under different seeds or hyperparameters; calls for significance testing and standardized reporting in the community.
  - **Status:** Verified; (no widely-known repo).

- **Implementation Matters in Deep Policy Gradients: A Case Study on PPO and TRPO** — Engstrom, Ilyas, Santurkar, Tsipras, Janoos, Rudolph & Madry (ICLR 2020).
  - **Source:** https://arxiv.org/abs/2005.12729
  - **Code:** —
  - **Mechanism:** Lists nine "code-level" optimizations bundled into PPO implementations and ablates four of them (value-function clipping, reward scaling, orthogonal init, Adam learning-rate annealing) separate from the surrogate-objective clipping itself.
  - **Result:** Shows that the code-level tricks, not the clipped-surrogate objective, account for most of PPO's reported edge over TRPO; reframes PPO-vs-TRPO comparisons as confounded by implementation choices rather than algorithmic differences.
  - **Status:** Verified; (no widely-known repo).

## D3. Large-scale deployment & emergent behaviour

- **Emergence of Locomotion Behaviours in Rich Environments** — Heess et al. (arXiv 2017).
  - **Source:** https://arxiv.org/abs/1707.02286
  - **Code:** —
  - **Mechanism:** Trains simulated bipeds and quadrupeds across diverse procedurally-generated obstacle terrains using a distributed PPO (DPPO) implementation with up to 64 parallel workers in the reported comparison (Figure 1), with a simple forward-progress reward.
  - **Result:** Demonstrates that scaling on-policy PG to large distributed actor pools, combined with environment diversity, yields qualitatively rich locomotion (running, jumping, crouching, turning) from a minimal reward signal — a flagship demonstration of PPO at scale.
  - **Status:** Unverified; (no widely-known repo).
