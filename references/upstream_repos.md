# Upstream Repositories

Canonical implementations, tools, and learning resources.
~60 repos across 14 categories. Organized by role taxonomy (same as post_transformers).

**Last updated**: 2026-12-24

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
| [luchris429/purejaxrl](https://github.com/luchris429/purejaxrl) | github.com/luchris429/purejaxrl | JAX | Community | End-to-end JAX RL: environment, agent, and training loop all JIT-compiled. 1000x faster than PyTorch baselines on simple envs (authors' figure). Key reference for JAX RL patterns. Last push 2024-09; needs `gymnax==0.0.9`, a default install crashes. |
| [keraJLi/rejax](https://github.com/keraJLi/rejax) | github.com/keraJLi/rejax | JAX | Community | Hardware-accelerated RL in pure JAX. Clean API, multiple algorithms. Good complement to PureJaxRL. Needs `gymnax==0.0.9`. |
| [ikostrikov/jaxrl](https://github.com/ikostrikov/jaxrl) | github.com/ikostrikov/jaxrl | JAX/Flax | Community | Deep RL for continuous control in JAX. SAC, DrQ, DrQ-v2. Clean Flax-based implementations. W9 [JAX] reference. |
| [bold-lab-ai/JaxMARL](https://github.com/bold-lab-ai/JaxMARL) | github.com/bold-lab-ai/JaxMARL | JAX | Community | Multi-agent RL in JAX (NeurIPS 2024, Datasets and Benchmarks). Hardware-accelerated MARL environments and training. |
| [google/brax](https://github.com/google/brax) | github.com/google/brax | JAX | Official | GPU-accelerated physics engine with built-in RL training. Differentiable simulation. PPO, SAC, ARS. **Unmaintained since 2026-12-05** (README); the last release, 0.14.2, fails with JAX 0.10 or later. |

---

## Physics Simulators

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [google-deepmind/mujoco](https://github.com/google-deepmind/mujoco) | github.com/google-deepmind/mujoco | C/Python | Official | Multi-joint dynamics with contact. Free and open-source since 2022. The standard physics simulator for continuous control RL. |
| [google-deepmind/mujoco_playground](https://github.com/google-deepmind/mujoco_playground) | github.com/google-deepmind/mujoco_playground | Python | Official | GPU-accelerated RL environments built on MuJoCo. Sim-to-real transfer tasks. Released 2025. Version 1.x is PyTorch and MuJoCo Warp; the JAX environments are frozen at 0.2.0 (`rss2025` directory). |
| [google-deepmind/dm_control](https://github.com/google-deepmind/dm_control) | github.com/google-deepmind/dm_control | Python | Official | DeepMind control suite: standardized continuous control benchmarks on MuJoCo. Cartpole, walker, humanoid, manipulation tasks. |

---

## Control / MPC Toolboxes

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [casadi/casadi](https://web.casadi.org/) | web.casadi.org | Python/C++ | Official | Symbolic framework for nonlinear optimization and optimal control. Automatic differentiation, NLP solvers (IPOPT, SNOPT), direct collocation. The foundation for most MPC toolboxes. |
| [acados/acados](https://github.com/acados/acados) | github.com/acados/acados | C/Python | Official | Fast embedded NMPC solvers. Real-time iteration, condensing, code generation. For when CasADi is too slow and you need embedded deployment. |
| [do-mpc/do-mpc](https://github.com/do-mpc/do-mpc) | github.com/do-mpc/do-mpc | Python | Community | MPC + MHE toolbox built on CasADi. Multi-stage robust MPC, scenario trees. Excellent documentation with step-by-step tutorials. |
| [TUM-AAS/ml-casadi](https://github.com/TUM-AAS/ml-casadi) | github.com/TUM-AAS/ml-casadi | Python | Community | Bridge between PyTorch neural networks and CasADi/acados. Embed learned dynamics models into MPC optimization. Key for learning-based MPC. |
| [python-control/python-control](https://github.com/python-control/python-control) | github.com/python-control/python-control | Python | Community | Python control systems library: ss(), tf(), bode(), lqr(), hinfsyn(). Python analog to MATLAB Control Toolbox. Essential for W11-W18 Python exercises. `hinfsyn`, `h2syn` and `mixsyn` need the optional package slycot (binary wheels since 0.7.0, June 2026) and handle continuous time only. |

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
| [nicklashansen/tdmpc2](https://github.com/nicklashansen/tdmpc2) | github.com/nicklashansen/tdmpc2 | PyTorch | Official | TD-MPC2: one hyperparameter set across 104 single-task runs; separately, one 317M-parameter agent on 80 tasks. ICLR 2024. HuggingFace checkpoints. |
| [sfujim/TD3](https://github.com/sfujim/TD3) | github.com/sfujim/TD3 | PyTorch | Official | TD3 + DDPG official implementations by Fujimoto. Clean, minimal. |
| [MishaLaskin/curl](https://github.com/MishaLaskin/curl) | github.com/MishaLaskin/curl | PyTorch | Official | CURL: contrastive unsupervised representations for sample-efficient visual RL. ICML 2020. |
| [facebookresearch/drqv2](https://github.com/facebookresearch/drqv2) | github.com/facebookresearch/drqv2 | PyTorch | Official | DrQ-v2: data augmentation + DDPG for visual continuous control. Solves humanoid from pixels. Archived; last push 2022-05. |
| [ikostrikov/implicit_q_learning](https://github.com/ikostrikov/implicit_q_learning) | github.com/ikostrikov/implicit_q_learning | JAX | Official | IQL: offline RL via expectile regression. Avoids OOD actions entirely. ICLR 2022. |
| [kzl/decision-transformer](https://github.com/kzl/decision-transformer) | github.com/kzl/decision-transformer | PyTorch | Official | Decision Transformer: RL as conditional sequence modeling. NeurIPS 2021. 2.7k+ stars. |
| [realwenlongwang/Drama](https://github.com/realwenlongwang/Drama) | github.com/realwenlongwang/Drama | PyTorch | Official | Drama: first Mamba/Mamba-2 MBRL agent. 7M params, trainable on laptop. ICLR 2025. `[also: post_transformers]` |
| [locuslab/mpc.pytorch](https://github.com/locuslab/mpc.pytorch) | github.com/locuslab/mpc.pytorch | PyTorch | Official | Differentiable MPC solver for PyTorch. Backprop through LQR/iLQR. Amos et al. NeurIPS 2018. No commit since 2024-08; the backward pass fails with control bounds on torch 2.12 (`mpc/util.py:35`). |
| [qpax-solver/qpax](https://github.com/qpax-solver/qpax) | github.com/qpax-solver/qpax | JAX | Official | Differentiable convex QP solver with inequalities. The derivative is relaxed: tighten `target_kappa` and `solver_tol` for accurate gradients. |
| [ToyotaResearchInstitute/turbompc](https://github.com/ToyotaResearchInstitute/turbompc) | github.com/ToyotaResearchInstitute/turbompc | JAX | Official | TurboMPC (2026): differentiable nonlinear MPC with inequalities on the GPU. The main branch pins `jax<0.7`. |
| [leap-c/leap-c](https://github.com/leap-c/leap-c) | github.com/leap-c/leap-c | PyTorch | Official | PyTorch layer over acados for RL with MPC. Alpha release. |
| [jump-dev/DiffOpt.jl](https://github.com/jump-dev/DiffOpt.jl) | github.com/jump-dev/DiffOpt.jl | Julia | Official | Differentiates JuMP models; fits the Julia companions. |
| [RiccardoZuliani98/bpmpc](https://github.com/RiccardoZuliani98/bpmpc) | github.com/RiccardoZuliani98/bpmpc | JAX | Official | BP-MPC: backpropagation through closed-loop MPC. IEEE TAC 2025. |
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
| [facebookresearch/mbrl-lib](https://github.com/facebookresearch/mbrl-lib) | github.com/facebookresearch/mbrl-lib | PyTorch | Official | Modular MBRL library: PETS, MBPO, PlaNet built-in. Interchangeable models and planners. MIT license. Archived; last push 2024-07. |

---

## Offline RL / Datasets

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [Farama-Foundation/Minari](https://github.com/Farama-Foundation/Minari) | github.com/Farama-Foundation/Minari | Python | Official | Standard offline RL dataset format. Successor to D4RL. Includes D4RL reproductions. |
| [Farama-Foundation/D4RL](https://github.com/Farama-Foundation/D4RL) | github.com/Farama-Foundation/D4RL | Python | Benchmark | Classic offline RL datasets: MuJoCo locomotion, Adroit hand, kitchen, maze. Unmaintained; environments moved to Gymnasium, MiniGrid and Gymnasium-Robotics, datasets to Minari. |
| [takuseno/d3rlpy](https://github.com/takuseno/d3rlpy) | github.com/takuseno/d3rlpy | PyTorch | Community | Offline deep RL library with scikit-learn-style API. CQL, IQL, BCQ, BEAR. JMLR 2022. |

---

## Sim-to-Real / Robotics

| Repo | URL | Language | Role | Notes |
|------|-----|----------|------|-------|
| [isaac-sim/IsaacLab](https://github.com/isaac-sim/IsaacLab) | github.com/isaac-sim/IsaacLab | Python | Official | NVIDIA unified robot learning framework. 30+ envs, domain randomization, sim-to-real. The default installation uses the Newton engine without Isaac Sim: a Turing or newer GPU with driver 595.58.03 or later on Linux x86_64 (documentation read 2026-12-24). Isaac Sim and RTX rendering have higher requirements of their own. |
| [leggedrobotics/legged_gym](https://github.com/leggedrobotics/legged_gym) | github.com/leggedrobotics/legged_gym | Python | Official | Isaac Gym quadruped locomotion. Rough terrain RL training. Superseded: its README says the environments have moved to Isaac Lab and that this repository gets limited updates. |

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
| [chauncygu/Safe-Reinforcement-Learning-Baselines](https://github.com/chauncygu/Safe-Reinforcement-Learning-Baselines) | github.com/chauncygu/Safe-Reinforcement-Learning-Baselines | Python | Community | Safe RL implementations: constrained MDPs, CPO, PCPO, safety layers. Includes benchmarks on Safety Gym. Relevant for constrained RL and control-theoretic safety guarantees. No license file. |
| [PKU-Alignment/omnisafe](https://github.com/PKU-Alignment/omnisafe) | github.com/PKU-Alignment/omnisafe | PyTorch | Official | OmniSafe: comprehensive safe RL framework. CMDP algorithms, Lagrangian methods, distributed training. JMLR 2024. Last release 0.5.0; last push 2025-03. Needs the pre-1.0 Gymnasium stack. |
| [PKU-Alignment/safety-gymnasium](https://github.com/PKU-Alignment/safety-gymnasium) | github.com/PKU-Alignment/safety-gymnasium | Python | Benchmark | Safety Gymnasium: constrained RL environments (successor to OpenAI Safety Gym). Optional for W25: it does not install with gymnasium 1.x or Python 3.11 and later. |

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
