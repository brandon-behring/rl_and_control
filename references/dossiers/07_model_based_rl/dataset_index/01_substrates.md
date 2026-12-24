# Model-Based RL — Substrates

5-bullet entries for the 8 substrates in `dataset_ledger.yml`. File 01
uses the `A` anchor prefix per the per-file letter-prefix convention.

## A1. Simulators, Atari, and offline datasets

- **DeepMind Control Suite** — Google DeepMind (2018).
  - **Source:** https://github.com/google-deepmind/dm_control
  - **Access:** direct (`pip install dm_control`); auth_required: N
  - **Schema:** 28 benchmarking tasks in 14 domains on top of MuJoCo.
  - **Size+License:** Apache-2.0.
  - **Tasks:** Dreamer (v1/v2/v3) and TD-MPC primary benchmark for continuous control. PETS and MBPO were evaluated on other MuJoCo tasks: PETS on its own cartpole, pusher and reacher and on half-cheetah, MBPO on the standard Gym locomotion tasks.
  - **Status:** Unverified.

- **Arcade Learning Environment (ALE)** — Bellemare, Naddaf, Veness & Bowling (2013), Farama Foundation (2022+).
  - **Source:** https://github.com/Farama-Foundation/Arcade-Learning-Environment
  - **Access:** direct (`pip install gymnasium[atari]`); auth_required: N
  - **Schema:** Stella-emulator-based RL interface to hundreds of Atari 2600 games, of which 57 are the usual benchmark set. Pixel observations (210x160 RGB) or RAM observations.
  - **Size+License:** GPLv2 emulator + custom (Atari ROMs not redistributable but bundled in ale-py since v0.10).
  - **Tasks:** SimPLe, DreamerV2, EfficientZero, Atari-100k benchmark. DreamerV2 is evaluated at 200M environment steps.
  - **Status:** Unverified.

- **Atari 100k benchmark** — Kaiser et al. (ICLR 2020).
  - **Source:** https://arxiv.org/abs/1903.00374
  - **Access:** direct via ALE + paper protocol; auth_required: N
  - **Schema:** 26 Atari games; 100,000 agent steps (400,000 frames) per game, about 2 hours of play. The standard sample-efficient RL evaluation protocol.
  - **Size+License:** derives from ALE; ROM caveats apply.
  - **Tasks:** Sample-efficiency comparisons (SimPLe, EfficientZero, DrQ, SPR).
  - **Status:** Unverified.

- **V-D4RL: Visual-D4RL Benchmark** — Lu, Ball, Parker-Holder, Osborne & Roberts (arXiv 2022).
  - **Source:** https://github.com/conglu1997/v-d4rl
  - **Access:** direct (Google Drive / GCS); auth_required: N
  - **Schema:** Visual offline RL datasets for 3 DM Control tasks (walker-walk, cheetah-run, humanoid-walk), 5 levels each (random, medium-replay, medium, medium-expert, expert).
  - **Size+License:** MIT (code); no license stated for the datasets.
  - **Tasks:** Vision-based offline model-based RL evaluation.
  - **Status:** Unverified.

- **RoboNet** — Dasari et al. (CoRL 2019).
  - **Source:** https://github.com/SudeepDasari/RoboNet
  - **Access:** direct (HDF5 download instructions in repo); auth_required: N
  - **Schema:** ~15M video frames of robot trajectories across 7 different robot platforms. Pixel observations + action labels.
  - **Size+License:** MIT (code) + CC-BY-4.0 (dataset, LICENSE_DATASET file).
  - **Tasks:** Multi-robot pretraining for video-prediction-based model-based RL; cross-embodiment transfer.
  - **Status:** Unverified.

- **Meta-World: A Benchmark and Evaluation for Multi-Task and Meta Reinforcement Learning** — Yu et al. (CoRL 2019).
  - **Source:** https://github.com/Farama-Foundation/Metaworld
  - **Access:** direct (pip install from git); auth_required: N
  - **Schema:** 50 robotic manipulation tasks (push, pick, place, drawer-open, etc.) with shared 7-DOF Sawyer arm. Protocol splits: ML1 (one task), ML10 and ML45 (10 or 45 training tasks and 5 test tasks), MT10 and MT50 (multi-task, 10 or 50 tasks).
  - **Size+License:** MIT.
  - **Tasks:** Multi-task and meta-RL benchmark; used by world-model methods for manipulation transfer.
  - **Status:** Unverified.

- **D4RL: Datasets for Deep Data-Driven Reinforcement Learning** — Fu, Kumar, Nachum, Tucker & Levine (arXiv 2020).
  - **Source:** https://github.com/Farama-Foundation/D4RL
  - **Access:** Minari (`D4RL/...` for AntMaze, PointMaze, MiniGrid FourRooms, Adroit and kitchen; `mujoco/...` for newly generated MuJoCo locomotion data); the original package is unmaintained; auth_required: N
  - **Schema:** Multi-domain offline RL trajectories: MuJoCo locomotion, AntMaze, PointMaze, MiniGrid FourRooms, Adroit, kitchen, Flow, CARLA. Flow and CARLA belong to the original D4RL and are not in Minari's `D4RL` namespace. No Atari.
  - **Size+License:** CC-BY-4.0 (datasets) + Apache-2.0 (code).
  - **Tasks:** Offline model-based RL (COMBO, MOPO, MOReL) and offline model-free RL evaluation.
  - **Status:** Unverified.

- **MiniHack the Planet: A Sandbox for Open-Ended Reinforcement Learning Research** — Samvelyan et al. (NeurIPS 2021 Datasets & Benchmarks).
  - **Source:** https://github.com/NetHack-LE/minihack (the original repository is archived)
  - **Access:** direct (`pip install minihack`); auth_required: N
  - **Schema:** NetHack-based procedurally-generated environments. Configurable task complexity from corridor navigation to multi-room dungeon exploration.
  - **Size+License:** Apache-2.0.
  - **Tasks:** Open-ended RL research with rich procedural-generation properties; model-based exploration benchmarks.
  - **Status:** Unverified.
