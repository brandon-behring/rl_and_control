# PG / AC — Simulators & Datasets

5-bullet entries for the 7 substrates indexed in `dataset_ledger.yml`.
File 01 uses the `A` anchor prefix per the per-file letter-prefix
convention.

## A1. Continuous-control simulators and offline datasets

- **MuJoCo (Multi-Joint dynamics with Contact)** — Google DeepMind / Todorov, Erez & Tassa (2012).
  - **Source:** https://github.com/google-deepmind/mujoco
  - **Access:** direct (`pip install mujoco`); auth_required: N
  - **Schema:** physics engine; users define MJCF/URDF model files. Ships standard models (Humanoid, Cheetah, Ant, etc.).
  - **Size+License:** engine; standard envs live in Gymnasium/MuJoCo or DM Control. Apache-2.0 (post-2021 DeepMind release).
  - **Tasks:** Continuous-control RL evaluation across nearly every PG / AC paper since 2015 (DDPG, SAC, PPO continuous, TRPO).
  - **Status:** Unverified.

- **DeepMind Control Suite** — Google DeepMind (2018).
  - **Source:** https://github.com/google-deepmind/dm_control
  - **Access:** direct (`pip install dm_control`); auth_required: N
  - **Schema:** ~30 continuous-control tasks across ~10 domains (walker, cheetah, humanoid, pendulum, manipulator, etc.) on top of MuJoCo.
  - **Size+License:** Apache-2.0.
  - **Tasks:** Standardized continuous-control benchmark used by SAC, TD3, Dreamer, TD-MPC, and most modern continuous-control papers.
  - **Status:** Unverified.

- **Brax: Differentiable Physics for Hardware Accelerators** — Google / Freeman, Frey, Raichuk, Girgin, Mordatch & Bachem (NeurIPS 2021 Datasets & Benchmarks).
  - **Source:** https://github.com/google/brax
  - **Access:** direct (`pip install brax`); auth_required: N
  - **Schema:** JAX-native rigid-body physics; ships MuJoCo-equivalent locomotion envs (HalfCheetah, Ant, Humanoid).
  - **Size+License:** Apache-2.0.
  - **Tasks:** Fast-parallel continuous control; commonly used in JAX RL research (PureJaxRL ecosystem).
  - **Status:** Unverified.

- **D4RL: Datasets for Deep Data-Driven Reinforcement Learning** — Fu, Kumar, Nachum, Tucker & Levine (2020).
  - **Source:** https://github.com/Farama-Foundation/D4RL
  - **Access:** direct (via `env.get_dataset()`); auth_required: N
  - **Schema:** Multi-domain offline-RL benchmark with trajectories from medium / medium-expert / expert / random policies. Domains: MuJoCo locomotion (hopper, halfcheetah, walker2d, ant), Adroit (pen, hammer, door, relocate), kitchen (Franka), Flow (traffic), CARLA (driving), Atari subset.
  - **Size+License:** Tens of millions of transitions; CC-BY-4.0 datasets + Apache-2.0 code.
  - **Tasks:** Offline RL evaluation (CQL, BCQ, BEAR, IQL, AWAC, COMBO benchmark).
  - **Status:** Unverified.

- **Gymnasium** — Farama Foundation (2022).
  - **Source:** https://github.com/Farama-Foundation/Gymnasium
  - **Access:** direct (`pip install gymnasium`); auth_required: N
  - **Schema:** the maintained successor of OpenAI Gym. Standardized env API (observation_space, action_space, step, reset).
  - **Size+License:** MIT; wraps ALE, classic control, MuJoCo, Box2D, etc.
  - **Tasks:** Default env API used by nearly all RL research code post-2022; how you call `step(action)` and get `(obs, reward, done, truncated, info)`.
  - **Status:** Unverified.

- **Procgen Benchmark** — Cobbe, Hesse, Hilton & Schulman (ICML 2020).
  - **Source:** https://github.com/openai/procgen
  - **Access:** direct (`pip install procgen`); auth_required: N
  - **Schema:** 16 procedurally-generated game-like environments split into train/test seeds. Designed to measure RL generalization.
  - **Size+License:** MIT (code).
  - **Tasks:** Generalization benchmark for PPO and other PG methods; reveals how train-set overfitting affects RL test performance.
  - **Status:** Unverified.

- **RL Unplugged: Benchmarks for Offline Reinforcement Learning** — Gulcehre et al. (NeurIPS 2020 Datasets & Benchmarks).
  - **Source:** https://github.com/google-deepmind/deepmind-research/tree/master/rl_unplugged
  - **Access:** direct (TF Records via GCS); auth_required: N
  - **Schema:** Offline trajectories collected from policies trained on Atari / DM Control Suite / DM Locomotion / Real-World RL Suite domains.
  - **Size+License:** Apache-2.0 (code); domain dataset license varies.
  - **Tasks:** Offline RL evaluation; complement to D4RL with DeepMind's stack of domains.
  - **Status:** Unverified.
