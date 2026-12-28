# Decision-Aware Learning — Substrates

5-bullet entries for the 4 substrates in `dataset_ledger.yml`. File 01
uses the `A` anchor prefix.

## A1. Atari, continuous control, and generalization benchmarks

- **Arcade Learning Environment (ALE)** — Bellemare, Naddaf, Veness & Bowling (2013), Farama Foundation (2022+).
  - **Source:** https://github.com/Farama-Foundation/Arcade-Learning-Environment
  - **Access:** direct (`pip install gymnasium[atari]`); auth_required: N
  - **Schema:** Stella-emulator-based interface to hundreds of Atari 2600 games, of which 57 are the usual benchmark set.
  - **Size+License:** GPLv2 emulator + custom (ROMs bundled since v0.10).
  - **Tasks:** MuZero's primary benchmark; EfficientZero evaluation; value-equivalent model-learning experiments.
  - **Status:** Unverified.

- **Atari 100k benchmark** — Kaiser et al. (ICLR 2020).
  - **Source:** https://arxiv.org/abs/1903.00374
  - **Access:** direct via ALE + paper protocol; auth_required: N
  - **Schema:** 26 Atari games; 100,000 environment steps per game (≈2 hours of play).
  - **Size+License:** derives from ALE; ROM caveats apply.
  - **Tasks:** Sample-efficient RL benchmark; EfficientZero's headline result is here.
  - **Status:** Unverified.

- **DeepMind Control Suite** — Google DeepMind (2018).
  - **Source:** https://github.com/google-deepmind/dm_control
  - **Access:** direct (`pip install dm_control`); auth_required: N
  - **Schema:** ~30 continuous-control tasks on MuJoCo.
  - **Size+License:** Apache-2.0.
  - **Tasks:** Continuous-control evaluation for λ-models and (m,b)-VAML. VaGraM was evaluated on Gym tasks (Pendulum, Hopper and the MuJoCo suite), not here.
  - **Status:** Unverified.

- **Procgen Benchmark** — Cobbe, Hesse, Hilton & Schulman (ICML 2020).
  - **Source:** https://github.com/openai/procgen
  - **Access:** direct (`pip install procgen`); auth_required: N
  - **Schema:** 16 procedurally-generated environments.
  - **Size+License:** MIT (code).
  - **Tasks:** Generalization test for decision-aware methods; reveals whether learned models help out-of-distribution.
  - **Status:** Unverified.
