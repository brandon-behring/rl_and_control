# DQN Family Datasets — Interactive Environment Substrates

4 entries. Simulator-based benchmarks where DQN-family agents generate
their own transitions by stepping the environment. Not strictly
"datasets" in the fixed-collection sense, but treated as such per the
dataset_sources.md v1.7 convention for benchmark portals.

## A1. Arcade Learning Environment (ALE)

- **Arcade Learning Environment (ALE)** — Farama Foundation (2022-, originally Bellemare et al. 2013).
  - **Source:** https://github.com/Farama-Foundation/Arcade-Learning-Environment
  - **Access:** direct via `pip install "gymnasium[atari]"`; auth_required: N. ROMs now bundled in ale-py since v0.10.
  - **Schema:** per-game RGB (210x160) or RAM observations; integer action space (typically 4-18 actions per game); scalar reward + done; lives-remaining diagnostic. Schema_url: https://ale.farama.org/
  - **Size+License:** ~57 games used in Atari-57; License: GPLv2 (emulator) + custom restrictions: Atari 2600 ROMs are NOT redistributable; each ROM remains property of its original publisher. ale-py bundles ROMs since v0.10 per a Farama Foundation agreement.
  - **Tasks:** discrete-action deep RL benchmark. Canonical eval substrate for the entire DQN family from Mnih 2013 through Rainbow and IQN.
  - **Status:** Unverified.

## A2. Gymnasium

- **Gymnasium** — Farama Foundation (2022-).
  - **Source:** https://github.com/Farama-Foundation/Gymnasium
  - **Access:** direct via `pip install gymnasium`; auth_required: N
  - **Schema:** standard env API (reset() → obs; step(action) → obs, reward, terminated, truncated, info). Wraps ALE, classic control, MuJoCo, Box2D, toy text.
  - **Size+License:** library (not a fixed dataset); MIT licensed.
  - **Tasks:** the standard RL environment API in 2025 — successor to OpenAI Gym (deprecated 2022). All modern DQN-family library implementations target Gymnasium.
  - **Status:** Unverified.

## A3. MinAtar — miniaturized Atari for fast experimentation

- **MinAtar** — Young & Tian (2019).
  - **Source:** https://github.com/kenjyoung/MinAtar
  - **Access:** direct via `pip install MinAtar`; auth_required: N
  - **Schema:** 5 games (Breakout, Asterix, Freeway, Seaquest, Space Invaders) on a 10x10 grid; observation is 10x10xN one-hot tensor where N channels correspond to game objects (ball, paddle, brick, etc.).
  - **Size+License:** 5 miniaturized games; small; GPL-3.0.
  - **Tasks:** drop-in faster-than-Atari testbed for DQN-family research. Captures Atari mechanics while training in minutes rather than days. Widely used for ablations and PhD-thesis-scale experiments.
  - **Status:** Unverified.

## A4. Procgen — generalization benchmark

- **Procgen Benchmark** — Cobbe, Hesse, Hilton & Schulman (OpenAI, 2019/2020).
  - **Source:** https://github.com/openai/procgen
  - **Access:** direct via `pip install procgen`; auth_required: N
  - **Schema:** 16 procedurally-generated game-like environments (CoinRun, BigFish, StarPilot, etc.); 64x64 RGB observation; discrete action space; integer seed determines level.
  - **Size+License:** 16 environments; MIT license (code) + ASSET_LICENSES file covers game asset attributions.
  - **Tasks:** RL generalization benchmark — distinct seed splits create train/test distinctions, measuring whether agents memorize specific levels or learn skills. Standard benchmark for evaluating generalization in DQN / PPO variants.
  - **Status:** Unverified.
