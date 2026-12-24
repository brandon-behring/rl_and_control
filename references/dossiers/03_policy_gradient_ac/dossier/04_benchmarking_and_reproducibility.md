# Policy Gradient & Actor-Critic — Benchmarking & Reproducibility

The reality-check literature. Continuous-control benchmark suites and the
reproducibility studies that documented how brittle deep-PG results can be
to seeds, hyperparameters, and implementation tricks. Critical reading
before believing any deep-RL algorithmic comparison.

## D1. Continuous-control benchmark suite

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Benchmarking Deep Reinforcement Learning for Continuous Control | Duan, Chen, Houthooft, Schulman & Abbeel (2016) | ICML 2016 | arXiv:1604.06778 | — | Assembles a continuous-control benchmark suite — cart-pole swing-up, 3D humanoid locomotion, partial-observation tasks, hierarchical tasks — and systematically evaluates batch (TRPO, REPS) and online (DDPG) policy-gradient algorithms on it. | Establishes the rllab benchmark as the de-facto continuous-control evaluation suite of the mid-2010s; provides the first systematic side-by-side comparison of major deep-PG methods on the same tasks and protocol. |

## D2. Reproducibility & seed-variance studies

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Deep Reinforcement Learning that Matters | Henderson, Islam, Bachman, Pineau, Precup & Meger (2018) | AAAI 2018 | arXiv:1709.06560 | — | Replicates DDPG, TRPO, PPO, and ACKTR across multiple seeds, hyperparameter settings, network architectures, and reward-scale choices on MuJoCo benchmarks, documenting the resulting variance in reported scores. | Documents that reported deep-RL improvements often vanish or reverse under different seeds or hyperparameters; calls for significance testing and standardized reporting in the community. |
| Implementation Matters in Deep Policy Gradients: A Case Study on PPO and TRPO | Engstrom, Ilyas, Santurkar, Tsipras, Janoos, Rudolph & Madry (2020) | ICLR 2020 | arXiv:2005.12729 | — | Lists nine "code-level" optimizations bundled into PPO implementations and ablates four of them — value-function clipping, reward scaling, orthogonal init, Adam learning-rate annealing — separate from the surrogate-objective clipping itself. | Shows that the code-level tricks, not the clipped-surrogate objective, account for most of PPO's reported edge over TRPO; reframes PPO-vs-TRPO comparisons as confounded by implementation choices rather than algorithmic differences. |

## D3. Large-scale deployment & emergent behaviour

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Emergence of Locomotion Behaviours in Rich Environments | Heess, TB, Sriram, Lemmon, Merel, Wayne, Tassa, Erez, Wang, Eslami, Riedmiller & Silver (2017) | arXiv preprint | arXiv:1707.02286 | — | Trains simulated bipeds and quadrupeds across diverse procedurally-generated obstacle terrains using a distributed PPO (DPPO) implementation with up to 64 parallel workers in the reported comparison (Figure 1), with a simple forward-progress reward. | Demonstrates that scaling on-policy PG to large distributed actor pools, combined with environment diversity, yields qualitatively rich locomotion (running, jumping, crouching, turning) from a minimal reward signal — a flagship demonstration of PPO at scale. |
