# Model-Based RL — Substrates

5-bullet entries for the 8 substrates in `dataset_ledger.yml`. File 01
uses the `A` anchor prefix per the per-file letter-prefix convention.

## A1. Simulators, Atari, and offline datasets

- **DeepMind Control Suite** — Google DeepMind (2018).
  - **Source:** https://github.com/google-deepmind/dm_control
  - **Access:** direct (`pip install dm_control`); auth_required: N
  - **Schema:** ~30 continuous-control tasks across ~10 domains on top of MuJoCo.
  - **Size+License:** Apache-2.0.
  - **Tasks:** Dreamer (v1/v2/v3), PETS, MBPO, TD-MPC primary benchmark for continuous control.
  - **Status:** Unverified.

- **Arcade Learning Environment (ALE)** — Bellemare, Naddaf, Veness & Bowling (2013), Farama Foundation (2022+).
  - **Source:** https://github.com/Farama-Foundation/Arcade-Learning-Environment
  - **Access:** direct (`pip install gymnasium[atari]`); auth_required: N
  - **Schema:** Stella-emulator-based RL interface to ~57 Atari 2600 games. Pixel observations (210x160 RGB) or RAM observations.
  - **Size+License:** GPLv2 emulator + custom (Atari ROMs not redistributable but bundled in ale-py since v0.10).
  - **Tasks:** SimPLe, DreamerV2, EfficientZero, Atari-100k benchmark.
  - **Status:** Unverified.

- **Atari 100k benchmark** — Kaiser et al. (ICLR 2020).
  - **Source:** https://arxiv.org/abs/1903.00374
  - **Access:** direct via ALE + paper protocol; auth_required: N
  - **Schema:** 26 Atari games; 100,000 environment steps per game = ~2 hours of real-time play. The standard sample-efficient RL evaluation protocol.
  - **Size+License:** derives from ALE; ROM caveats apply.
  - **Tasks:** Sample-efficiency comparisons (SimPLe, DreamerV2, EfficientZero, DrQ, SPR).
  - **Status:** Unverified.

- **V-D4RL: Visual-D4RL Benchmark** — Lu, Ball, Parker-Holder, Osborne & Roberts (arXiv 2022).
  - **Source:** https://github.com/conglu1997/v-d4rl
  - **Access:** direct (Google Drive / GCS); auth_required: N
  - **Schema:** Visual offline RL datasets across 4 DM Control domains (cheetah-run, walker-walk, humanoid-walk, finger-spin), 4 suboptimality levels (random / medium / medium-expert / expert) each.
  - **Size+License:** CC-BY-4.0 (datasets) + MIT (code).
  - **Tasks:** Vision-based offline model-based RL evaluation.
  - **Status:** Unverified.

- **RoboNet** — Dasari et al. (CoRL 2019).
  - **Source:** https://github.com/SudeepDasari/RoboNet
  - **Access:** direct (HDF5 download instructions in repo); auth_required: N
  - **Schema:** ~15M video frames of robot trajectories across 7 different robot platforms. Pixel observations + action labels.
  - **Size+License:** MIT (code); dataset license unknown.
  - **Tasks:** Multi-robot pretraining for video-prediction-based model-based RL; cross-embodiment transfer.
  - **Status:** Unverified; (uncertain license).

- **Meta-World: A Benchmark and Evaluation for Multi-Task and Meta Reinforcement Learning** — Yu et al. (CoRL 2019).
  - **Source:** https://github.com/Farama-Foundation/Metaworld
  - **Access:** direct (pip install from git); auth_required: N
  - **Schema:** 50 robotic manipulation tasks (push, pick, place, drawer-open, etc.) with shared 7-DOF Sawyer arm. Protocol splits: ML1 (single task), ML10 / MT10 (10-task), ML45 / MT45 (45-train + 5-test) variants.
  - **Size+License:** MIT.
  - **Tasks:** Multi-task and meta-RL benchmark; used by world-model methods for manipulation transfer.
  - **Status:** Unverified.

- **D4RL: Datasets for Deep Data-Driven Reinforcement Learning** — Fu, Kumar, Nachum, Tucker & Levine (arXiv 2020).
  - **Source:** https://github.com/Farama-Foundation/D4RL
  - **Access:** direct (via `env.get_dataset()`); auth_required: N
  - **Schema:** Multi-domain offline RL trajectories. Domains include MuJoCo locomotion, Adroit, kitchen, Flow, CARLA, Atari subset.
  - **Size+License:** CC-BY-4.0 (datasets) + Apache-2.0 (code).
  - **Tasks:** Offline model-based RL (COMBO, MOPO, MOReL) and offline model-free RL evaluation.
  - **Status:** Unverified.

- **MiniHack the Planet: A Sandbox for Open-Ended Reinforcement Learning Research** — Samvelyan et al. (NeurIPS 2021 Datasets & Benchmarks).
  - **Source:** https://github.com/facebookresearch/minihack
  - **Access:** direct (`pip install minihack`); auth_required: N
  - **Schema:** NetHack-based procedurally-generated environments. Configurable task complexity from corridor navigation to multi-room dungeon exploration.
  - **Size+License:** NetHack General Public License (NGPL) + custom additions.
  - **Tasks:** Open-ended RL research with rich procedural-generation properties; model-based exploration benchmarks.
  - **Status:** Unverified.
