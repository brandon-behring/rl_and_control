# Upstream Repositories

Canonical implementations, tools, and learning resources.
Organized by role taxonomy (same as post_transformers).

**Last updated**: 2026-03-31

## Role Taxonomy

| Role | Meaning |
|------|---------|
| **Official** | Maintained by paper authors or affiliated lab |
| **Community** | Third-party re-implementation (pedagogical or production) |
| **Benchmark** | Standardized evaluation infrastructure |
| **Docs/Systems** | Documentation, tooling, infrastructure references |

---

## RL Frameworks

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [vwxyzjn/cleanrl](https://github.com/vwxyzjn/cleanrl) | github.com/vwxyzjn/cleanrl | PyTorch | Community | Single-file implementations of PPO, DQN, SAC, TD3, DDPG, C51, and more. No abstraction layers -- each algorithm is one self-contained file. Best for learning and research. |
| [DLR-RM/stable-baselines3](https://github.com/DLR-RM/stable-baselines3) | github.com/DLR-RM/stable-baselines3 | PyTorch | Community | Reliable, benchmarked implementations of PPO, SAC, TD3, DQN, A2C, HER. Well-tested with consistent API. Production-quality but readable. |
| [DLR-RM/rl-baselines3-zoo](https://github.com/DLR-RM/rl-baselines3-zoo) | github.com/DLR-RM/rl-baselines3-zoo | PyTorch | Community | Training framework + hyperparameter optimization for SB3. Pre-tuned hyperparameters for many environments. Useful for reproducing baselines. |
| [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium) | github.com/Farama-Foundation/Gymnasium | Python | Official | Standard RL environment API, successor to OpenAI Gym. Maintained by Farama Foundation. All modern RL code targets this interface. |
| [openai/spinningup](https://github.com/openai/spinningup) | github.com/openai/spinningup | PyTorch/TF | Docs | Educational implementations of VPG, TRPO, PPO, DDPG, TD3, SAC. Excellent documentation explaining each algorithm. Best starting point for reading RL code. |

---

## JAX RL

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [luchris429/purejaxrl](https://github.com/luchris429/purejaxrl) | github.com/luchris429/purejaxrl | JAX | Community | End-to-end JAX RL: environment, agent, and training loop all JIT-compiled. 1000x faster than PyTorch baselines on simple envs. Key reference for JAX RL patterns. |
| [keraJLi/rejax](https://github.com/keraJLi/rejax) | github.com/keraJLi/rejax | JAX | Community | Hardware-accelerated RL in pure JAX. Clean API, multiple algorithms. Good complement to PureJaxRL. |
| [ikostrikov/jaxrl](https://github.com/ikostrikov/jaxrl) | JAX/Flax | Community | Deep RL for continuous control in JAX. SAC, DrQ, DrQ-v2. Clean Flax-based implementations. |
| [FLAIROx/JaxMARL](https://github.com/FLAIROx/JaxMARL) | github.com/FLAIROx/JaxMARL | JAX | Community | Multi-agent RL in JAX (ICLR 2025). Hardware-accelerated MARL environments and training. |
| [google/brax](https://github.com/google/brax) | github.com/google/brax | JAX | Official | GPU-accelerated physics engine with built-in RL training. Differentiable simulation. PPO, SAC, ARS. Interactive Colab notebooks. |

---

## Physics Simulators

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [google-deepmind/mujoco](https://github.com/google-deepmind/mujoco) | github.com/google-deepmind/mujoco | C/Python | Official | Multi-joint dynamics with contact. Free and open-source since 2022. The standard physics simulator for continuous control RL. |
| [google-deepmind/mujoco_playground](https://github.com/google-deepmind/mujoco_playground) | github.com/google-deepmind/mujoco_playground | Python | Official | GPU-accelerated RL environments built on MuJoCo. Sim-to-real transfer tasks. Released 2025. |
| [google-deepmind/dm_control](https://github.com/google-deepmind/dm_control) | github.com/google-deepmind/dm_control | Python | Official | DeepMind control suite: standardized continuous control benchmarks on MuJoCo. Cartpole, walker, humanoid, manipulation tasks. |

---

## Control / MPC Toolboxes

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [casadi/casadi](https://web.casadi.org/) | web.casadi.org | Python/C++ | Official | Symbolic framework for nonlinear optimization and optimal control. Automatic differentiation, NLP solvers (IPOPT, SNOPT), direct collocation. The foundation for most MPC toolboxes. |
| [acados/acados](https://github.com/acados/acados) | github.com/acados/acados | C/Python | Official | Fast embedded NMPC solvers. Real-time iteration, condensing, code generation. For when CasADi is too slow and you need embedded deployment. |
| [do-mpc/do-mpc](https://github.com/do-mpc/do-mpc) | github.com/do-mpc/do-mpc | Python | Community | MPC + MHE toolbox built on CasADi. Multi-stage robust MPC, scenario trees. Excellent documentation with step-by-step tutorials. |
| [TUM-AAS/ml-casadi](https://github.com/TUM-AAS/ml-casadi) | github.com/TUM-AAS/ml-casadi | Python | Community | Bridge between PyTorch neural networks and CasADi/acados. Embed learned dynamics models into MPC optimization. Key for learning-based MPC. |

---

## Tutorial / Learning Repos

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [dennybritz/reinforcement-learning](https://github.com/dennybritz/reinforcement-learning) | github.com/dennybritz/reinforcement-learning | Python | Docs | Exercises and solutions following Sutton/Barto and David Silver's course. Jupyter notebooks for every chapter. Classic learning resource. |
| [tsmatz/reinforcement-learning-tutorials](https://github.com/tsmatz/reinforcement-learning-tutorials) | github.com/tsmatz/reinforcement-learning-tutorials | Python | Docs | From-scratch implementations of RL algorithms with clear explanations. Good for building understanding without framework abstractions. |
| [Eric-Bradford/Nominal_NMPC](https://github.com/Eric-Bradford/Nominal_NMPC) | github.com/Eric-Bradford/Nominal_NMPC | Python | Community | Basic nonlinear MPC with CasADi + UKF for state estimation. Clean, minimal implementation. Good starting point for MPC experiments. |
| [taskbjorn/mpc-playground](https://github.com/taskbjorn/mpc-playground) | github.com/taskbjorn/mpc-playground | Python/C++ | Community | MPC examples using CasADi. Multiple system types (linear, nonlinear, MIMO). Useful for quickly prototyping MPC controllers. |

---

## Curated Lists

| Repo | URL | Role | Notes |
|------|-----|------|-------|
| [aikorea/awesome-rl](https://github.com/aikorea/awesome-rl) | github.com/aikorea/awesome-rl | Docs | Comprehensive RL resource list: papers, courses, books, frameworks, environments. Good starting point for finding anything RL-related. |
| [kengz/awesome-deep-rl](https://github.com/kengz/awesome-deep-rl) | github.com/kengz/awesome-deep-rl | Docs | Deep RL resources organized by algorithm family. Includes paper links, blog posts, and implementations. |
| [A-make/awesome-control-theory](https://github.com/A-make/awesome-control-theory) | github.com/A-make/awesome-control-theory | Docs | Control theory resources: textbooks, courses, software, conferences. Covers classical, modern, and robust control. |
| [opendilab/awesome-model-based-RL](https://github.com/opendilab/awesome-model-based-RL) | github.com/opendilab/awesome-model-based-RL | Docs | Model-based RL papers organized by topic. Continuously updated. Covers world models, Dreamer, MBPO, and planning methods. |

---

## Safe RL

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [chauncygu/Safe-Reinforcement-Learning-Baselines](https://github.com/chauncygu/Safe-Reinforcement-Learning-Baselines) | github.com/chauncygu/Safe-Reinforcement-Learning-Baselines | Python | Community | Safe RL implementations: constrained MDPs, CPO, PCPO, safety layers. Includes benchmarks on Safety Gym. Relevant for constrained RL and control-theoretic safety guarantees. |
