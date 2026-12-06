# Upstream Repositories

Canonical implementations, tools, and learning resources.
~60 repos across 14 categories. Organized by role taxonomy (same as post_transformers).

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
| [ikostrikov/jaxrl](https://github.com/ikostrikov/jaxrl) | github.com/ikostrikov/jaxrl | JAX/Flax | Community | Deep RL for continuous control in JAX. SAC, DrQ, DrQ-v2. Clean Flax-based implementations. W9 [JAX] reference. |
| [bold-lab-ai/JaxMARL](https://github.com/bold-lab-ai/JaxMARL) | github.com/bold-lab-ai/JaxMARL | JAX | Community | Multi-agent RL in JAX (ICLR 2025). Hardware-accelerated MARL environments and training. |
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
| [python-control/python-control](https://github.com/python-control/python-control) | github.com/python-control/python-control | Python | Community | Python control systems library: ss(), tf(), bode(), lqr(), hinfsyn(). Python analog to MATLAB Control Toolbox. Essential for W11-W18 Python exercises. |

---

## Tutorial / Learning Repos

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [dennybritz/reinforcement-learning](https://github.com/dennybritz/reinforcement-learning) | github.com/dennybritz/reinforcement-learning | Python | Docs | Exercises and solutions following Sutton/Barto and David Silver's course. Jupyter notebooks for every chapter. Classic learning resource. |
| [tsmatz/reinforcement-learning-tutorials](https://github.com/tsmatz/reinforcement-learning-tutorials) | github.com/tsmatz/reinforcement-learning-tutorials | Python | Docs | From-scratch implementations of RL algorithms with clear explanations. Good for building understanding without framework abstractions. |
| [ShangtongZhang/reinforcement-learning-an-introduction](https://github.com/ShangtongZhang/reinforcement-learning-an-introduction) | github.com/ShangtongZhang/reinforcement-learning-an-introduction | Python | Docs | Sutton/Barto companion code: every figure and exercise in Python. Includes tile coding (W5), Baird counterexample. The reference implementation for S&B. |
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

## Official Paper Implementations

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [danijar/dreamerv3](https://github.com/danijar/dreamerv3) | github.com/danijar/dreamerv3 | JAX | Official | DreamerV3: world model mastering 150+ tasks. Single config, runs on 1 GPU. Published in Nature 2025. |
| [nicklashansen/tdmpc](https://github.com/nicklashansen/tdmpc) | github.com/nicklashansen/tdmpc | PyTorch | Official | TD-MPC: temporal difference learning for MPC. Task-oriented latent dynamics. ICML 2022. |
| [nicklashansen/tdmpc2](https://github.com/nicklashansen/tdmpc2) | github.com/nicklashansen/tdmpc2 | PyTorch | Official | TD-MPC2: 317M-param agent, 104 tasks, single hyperparameters. ICLR 2024. HuggingFace checkpoints. |
| [sfujim/TD3](https://github.com/sfujim/TD3) | github.com/sfujim/TD3 | PyTorch | Official | TD3 + DDPG official implementations by Fujimoto. Clean, minimal. |
| [MishaLaskin/curl](https://github.com/MishaLaskin/curl) | github.com/MishaLaskin/curl | PyTorch | Official | CURL: contrastive unsupervised representations for sample-efficient visual RL. ICML 2020. |
| [facebookresearch/drqv2](https://github.com/facebookresearch/drqv2) | github.com/facebookresearch/drqv2 | PyTorch | Official | DrQ-v2: data augmentation + DDPG for visual continuous control. Solves humanoid from pixels. |
| [ikostrikov/implicit_q_learning](https://github.com/ikostrikov/implicit_q_learning) | github.com/ikostrikov/implicit_q_learning | JAX | Official | IQL: offline RL via expectile regression. Avoids OOD actions entirely. ICLR 2022. |
| [kzl/decision-transformer](https://github.com/kzl/decision-transformer) | github.com/kzl/decision-transformer | PyTorch | Official | Decision Transformer: RL as conditional sequence modeling. NeurIPS 2021. 2.7k+ stars. |
| [realwenlongwang/Drama](https://github.com/realwenlongwang/Drama) | github.com/realwenlongwang/Drama | PyTorch | Official | Drama: first Mamba/Mamba-2 MBRL agent. 7M params, trainable on laptop. ICLR 2025. `[also: post_transformers]` |
| [locuslab/mpc.pytorch](https://github.com/locuslab/mpc.pytorch) | github.com/locuslab/mpc.pytorch | PyTorch | Official | Fast differentiable MPC solver for PyTorch. Backprop through LQR/iLQR. Amos et al. NeurIPS 2018. |
| [locuslab/differentiable-mpc](https://github.com/locuslab/differentiable-mpc) | github.com/locuslab/differentiable-mpc | PyTorch | Official | Experiments for differentiable MPC paper. End-to-end planning and control. |
| [werner-duvaud/muzero-general](https://github.com/werner-duvaud/muzero-general) | github.com/werner-duvaud/muzero-general | PyTorch | Community | MuZero for board games and Atari. Clean implementation, good for learning MCTS + learned model. |

---

## MPC-RL Hybrid Implementations

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [FilippoAiraldi/mpc-reinforcement-learning](https://github.com/FilippoAiraldi/mpc-reinforcement-learning) | github.com/FilippoAiraldi/mpc-reinforcement-learning | Python | Community | RL-tuned MPC based on Gros-Zanon theory. Q-learning + DPG for MPC parameter optimization. Key for W20. |

---

## Model-Based RL Libraries

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [facebookresearch/mbrl-lib](https://github.com/facebookresearch/mbrl-lib) | github.com/facebookresearch/mbrl-lib | PyTorch | Official | Modular MBRL library: PETS, MBPO, PlaNet built-in. Interchangeable models and planners. MIT license. |

---

## Offline RL / Datasets

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [Farama-Foundation/Minari](https://github.com/Farama-Foundation/Minari) | github.com/Farama-Foundation/Minari | Python | Official | Standard offline RL dataset format. Successor to D4RL. Includes D4RL reproductions. |
| [Farama-Foundation/D4RL](https://github.com/Farama-Foundation/D4RL) | github.com/Farama-Foundation/D4RL | Python | Benchmark | Classic offline RL datasets: MuJoCo locomotion, Adroit hand, kitchen, maze. Being deprecated in favor of Minari. |
| [takuseno/d3rlpy](https://github.com/takuseno/d3rlpy) | github.com/takuseno/d3rlpy | PyTorch | Community | Offline deep RL library with scikit-learn-style API. CQL, IQL, BCQ, BEAR. JMLR 2022. |

---

## Sim-to-Real / Robotics

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [isaac-sim/IsaacLab](https://github.com/isaac-sim/IsaacLab) | github.com/isaac-sim/IsaacLab | Python | Official | NVIDIA unified robot learning framework. 30+ envs, domain randomization, sim-to-real. Needs RTX 3090+. |
| [leggedrobotics/legged_gym](https://github.com/leggedrobotics/legged_gym) | github.com/leggedrobotics/legged_gym | Python | Official | Isaac Gym quadruped locomotion. Rough terrain RL training. RTX 3090 recommended. |

---

## Meta-Learning

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [cbfinn/maml_rl](https://github.com/cbfinn/maml_rl) | github.com/cbfinn/maml_rl | TensorFlow | Official | MAML for RL: few-shot adaptation to new tasks. Finn et al. ICML 2017. |
| [tristandeleu/pytorch-maml-rl](https://github.com/tristandeleu/pytorch-maml-rl) | github.com/tristandeleu/pytorch-maml-rl | PyTorch | Community | MAML-RL PyTorch reproduction. Multi-armed bandits, tabular MDPs, MuJoCo tasks. |

---

## Safe RL

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [chauncygu/Safe-Reinforcement-Learning-Baselines](https://github.com/chauncygu/Safe-Reinforcement-Learning-Baselines) | github.com/chauncygu/Safe-Reinforcement-Learning-Baselines | Python | Community | Safe RL implementations: constrained MDPs, CPO, PCPO, safety layers. Includes benchmarks on Safety Gym. Relevant for constrained RL and control-theoretic safety guarantees. |
| [PKU-Alignment/omnisafe](https://github.com/PKU-Alignment/omnisafe) | github.com/PKU-Alignment/omnisafe | PyTorch | Official | OmniSafe: comprehensive safe RL framework. CMDP algorithms, Lagrangian methods, distributed training. JMLR 2024. |
| [PKU-Alignment/safety-gymnasium](https://github.com/PKU-Alignment/safety-gymnasium) | github.com/PKU-Alignment/safety-gymnasium | Python | Benchmark | Safety Gymnasium: constrained RL environments (successor to OpenAI Safety Gym). Required for W25 safe RL exercises. |

---

## Julia Ecosystem

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [JuliaControl/ControlSystems.jl](https://github.com/JuliaControl/ControlSystems.jl) | github.com/JuliaControl/ControlSystems.jl | Julia | Official | Julia control theory toolbox: ss(), tf(), bode(), lqr(), controllability, observability. Already cloned in post_transformers. |
| [JuliaControl/ModelPredictiveControl.jl](https://github.com/JuliaControl/ModelPredictiveControl.jl) | github.com/JuliaControl/ModelPredictiveControl.jl | Julia | Official | MPC for Julia. Linear and nonlinear MPC with constraint handling. |
| [JuliaControl/RobustAndOptimalControl.jl](https://github.com/JuliaControl/RobustAndOptimalControl.jl) | github.com/JuliaControl/RobustAndOptimalControl.jl | Julia | Official | Extension to ControlSystems.jl: H-infinity synthesis, LQG, uncertainty modeling. |
| [SciML/DifferentialEquations.jl](https://github.com/SciML/DifferentialEquations.jl) | github.com/SciML/DifferentialEquations.jl | Julia | Official | 300+ ODE/SDE/DDE solvers. Ground-truth continuous-time simulations. Already cloned in post_transformers. |
| [jump-dev/JuMP.jl](https://github.com/jump-dev/JuMP.jl) | github.com/jump-dev/JuMP.jl | Julia | Official | Algebraic optimization modeling. LP, QP, NLP, MILP. Interfaces to OSQP, IPOPT, Gurobi. For MPC formulation. |
| [LuxDL/Lux.jl](https://github.com/LuxDL/Lux.jl) | github.com/LuxDL/Lux.jl | Julia | Official | Explicitly parameterized neural networks for Julia. Successor to Flux for scientific ML. |
