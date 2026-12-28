# DQN Family Datasets — Offline / Fixed-Transition Datasets

4 entries. Pre-collected transition data for offline RL, behavior
cloning, and imitation learning evaluation. Distinct from § A
environment substrates: these are static collections of
(state, action, reward, next_state, done) tuples that don't change
across runs.

## B1. D4RL — the most-cited offline RL benchmark

- **D4RL: Datasets for Deep Data-Driven Reinforcement Learning** — Fu, Kumar, Nachum, Tucker & Levine (Berkeley, 2020).
  - **Source:** https://github.com/Farama-Foundation/D4RL
  - **Access:** Minari (`D4RL/...` for AntMaze, PointMaze, MiniGrid FourRooms, Adroit and kitchen; `mujoco/...` for newly generated MuJoCo locomotion data); the original package is unmaintained; auth_required: N
  - **Schema:** dict per task with `observations`, `actions`, `rewards`, `terminals`, `infos` arrays. Domains: MuJoCo locomotion (HalfCheetah, Walker, Hopper, Ant), AntMaze, PointMaze, MiniGrid FourRooms, Adroit (manipulation), Franka kitchen, Flow (traffic) and CARLA (driving). No Atari: for offline Atari data see RL Unplugged below.
  - **Size+License:** Multi-domain; CC-BY-4.0 (datasets) + Apache-2.0 (code).
  - **Tasks:** offline RL benchmark — evaluate algorithms that learn from a fixed batch of transitions without environment interaction. Standard substrate for CQL, BCQ, IQL and AWR.
  - **Status:** Unverified.

## B2. RL Unplugged — DeepMind's offline-RL benchmark suite

- **RL Unplugged: Benchmarks for Offline Reinforcement Learning** — Gulcehre et al. (DeepMind, 2020).
  - **Source:** https://github.com/google-deepmind/deepmind-research/tree/master/rl_unplugged
  - **Access:** direct via TF Records on GCS; per-domain installation required; auth_required: N
  - **Schema:** dataset format varies by domain — TF Records with episode-level observation/action/reward fields. Domains: Atari 2600 (46 games), DM Control Suite (continuous control), DM Locomotion, Real-World RL Suite (RWRL).
  - **Size+License:** large multi-domain corpus; Apache-2.0 (code) + custom restrictions: dataset license varies per domain (Atari ROM caveats apply).
  - **Tasks:** offline RL benchmark with unified API across discrete (Atari) and continuous (DM Control) action spaces. Less widely used than D4RL, which has no Atari data.
  - **Status:** Unverified.

## B3. Atari Grand Challenge — crowd-sourced human replays

- **The Atari Grand Challenge Dataset** — Kurin, Nowozin, Hofmann, Beyer & Leibe (2017).
  - **Source:** https://arxiv.org/abs/1705.10998
  - **Access:** direct download from project page (originally atarigrandchallenge.com); auth_required: N. Current host may need rotation verification.
  - **Schema:** ~9.7M frames of human Atari replays. Each frame paired with: action taken, current score, in-game frame buffer.
  - **Size+License:** 5 games (Ms. Pacman, Space Invaders, Video Pinball, Q*bert, Montezuma's Revenge); **license: unknown** (no explicit license disclosed on the project page as of last check; Atari ROM caveats apply to the underlying gameplay).
  - **Tasks:** imitation learning and learning-from-demonstration baseline. Useful for hard-exploration Atari games (Montezuma's Revenge particularly) where DQN-family agents struggle to discover reward.
  - **Status:** (uncertain license) Unverified.

## B4. Atari-HEAD — Human Eye-Tracking + Demonstration

- **Atari-HEAD: Atari Human Eye-Tracking and Demonstration Dataset** — Zhang, Liu, Walshe et al. (UT Austin / Stanford, 2020).
  - **Source:** https://zenodo.org/records/3451402
  - **Access:** direct download from Zenodo; auth_required: N
  - **Schema:** per-game folders containing action sequences, reward sequences, and time-aligned eye-tracking gaze coordinates. Frame-by-frame "semi-frame-by-frame" gameplay mode used during collection.
  - **Size+License:** ~117 hours; 20 Atari games; ~8M action demonstrations + ~328M gaze samples; CC-BY-4.0.
  - **Tasks:** gaze-conditioned imitation learning, gaze prediction, attention-driven RL. Demonstrated to provide ~115% imitation-learning game-performance improvement (unverified body claim — verify per-paper numbers during audit).
  - **Status:** Unverified.
