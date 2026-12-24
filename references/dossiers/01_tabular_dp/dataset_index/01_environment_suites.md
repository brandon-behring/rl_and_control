# Tabular DP — Environment Suites

5-bullet entries for the two RL environment suites that ship the
discrete-action toy MDPs canonically used as tabular DP testbeds.
File 01 uses the `A` anchor prefix per the per-file letter-prefix
convention.

## A1. Discrete-action environment suites

- **Gymnasium Toy Text environments** — Farama Foundation (2023).
  - **Source:** https://gymnasium.farama.org/environments/toy_text/
  - **Access:** direct (`pip install gymnasium`); auth_required: N
  - **Schema:** 4 environments shipped: FrozenLake (discrete 4x4/8x8 gridworld), Taxi (5x5 grid, 500 states), CliffWalking (4x12 grid), Blackjack (player-sum × dealer-card × usable-ace tuple). FrozenLake, Taxi and CliffWalking expose their transition kernel `P` as a Python dict, so value and policy iteration need no sampling; Blackjack does not, and suits sampling methods.
  - **Size+License:** N/A in rows (simulator, not data); MIT license.
  - **Tasks:** Canonical pedagogical testbeds for tabular DP algorithms (value iteration, policy iteration, modified PI). FrozenLake is the most-used. Cited in nearly all introductory RL course materials and in Sutton & Barto's exercise solutions.
  - **Status:** Unverified.

- **bsuite: A collection of carefully-designed experiments that investigate core capabilities of RL agents** — Google DeepMind (2019, ICLR 2020).
  - **Source:** https://github.com/google-deepmind/bsuite
  - **Access:** direct (`pip install bsuite`); auth_required: N
  - **Schema:** 20+ small finite environments designed to isolate specific capabilities (exploration, credit assignment, memory, generalization). Examples: deep-sea-exploration (sparse-reward chain), mnist-bandit (label-as-reward), discounting chain (γ-sensitivity probe). Most are tabular or near-tabular.
  - **Size+License:** N/A in rows (simulator); Apache-2.0 license.
  - **Tasks:** Stress-testing canonical RL algorithms (including tabular DP variants) along orthogonal axes. Particularly useful for showing what tabular DP *can* solve perfectly when the model is known, exposing where sample-based methods diverge from it. (unverified body claim — abstract emphasizes broad agent benchmarking; the tabular-DP-friendly subset is documented in the package README, not the abstract.)
  - **Status:** Unverified.
