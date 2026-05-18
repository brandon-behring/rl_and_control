# Research Plan: Deep Q-Network Family Algorithms

Build a curated, primary-source-grounded dossier covering the DQN method
family — deep value-based RL on discrete actions, from the 2013/2015 origin
through Double DQN, Dueling, distributional, NoisyNet, prioritized replay,
and the Rainbow integration. Scope: ~12-18 papers across 5 sub-areas
feeding the DQN-family worksheet in `evidence_matrix.md`.

## Sub-areas

- A1. Origin DQN & deep value function approximation
  - Source types: NeurIPS workshop paper, Nature journal article,
    foundational reproducibility studies
  - Notes: Mnih 2013 (NeurIPS DRL Workshop) introduces experience replay
    + target network for deep Q-learning on Atari raw pixels; Mnih 2015
    (Nature) scales to 49 Atari games with full benchmark suite. The
    Arcade Learning Environment is the canonical benchmark substrate.

- A2. Variance & bias corrections (Double DQN, Dueling, prioritized replay)
  - Source types: AAAI / ICML / ICLR conference proceedings, arXiv
  - Notes: Double DQN (van Hasselt 2016) decouples action selection and
    evaluation networks to reduce maximization bias. Dueling architecture
    (Wang 2016) factors Q into V(s) + advantage A(s,a). Prioritized
    Experience Replay (Schaul 2016) samples transitions by TD-error
    magnitude rather than uniformly.

- A3. Distributional value learning & exploration
  - Source types: ICML conference proceedings, ICLR conference proceedings
  - Notes: C51 (Bellemare 2017) learns a categorical distribution over
    returns rather than a scalar Q. QR-DQN (Dabney 2018) replaces the
    fixed-support categorical with learned quantiles; IQN (Dabney 2018)
    extends to implicit quantile networks. NoisyNet (Fortunato 2018)
    adds parametric noise to network weights as a state-dependent
    exploration mechanism replacing epsilon-greedy.

- A4. Integration & ablation: Rainbow
  - Source types: AAAI conference proceedings
  - Notes: Hessel 2018 combines six DQN extensions (Double, Dueling,
    Prioritized, Multi-step, Distributional, NoisyNet) and ablates each.
    Establishes the dominant DQN-family baseline for Atari benchmarking
    through ~2020.

- A5. Scaling, benchmarks & pedagogical treatments
  - Source types: textbook chapters, JAIR / arXiv benchmarks, library
    papers, vendor implementations
  - Notes: The Arcade Learning Environment (Bellemare 2013, revisited
    Machado 2018) defines the discrete-action evaluation substrate.
    Apex-DQN (Horgan 2018) scales prioritized replay distributedly.
    Reference implementations: DeepMind Dopamine library, Stable
    Baselines3 DQN. Sutton & Barto Ch 9 + 16 cover value-function FA
    and Atari DQN as case study.

## Out-of-scope

- **Policy gradient & actor-critic methods** — REINFORCE, A2C, A3C,
  TRPO, PPO, SAC and variants. Distinct algorithmic family; covered in
  `03_policy_gradient_ac/`.
- **Model-based RL** — Dyna, PETS, MBPO, Dreamer, MuZero (despite
  MuZero using a DQN-like value head, its model-learning core puts it
  in `07_model_based_rl/` and decision-aware in `09_decision_aware/`).
- **Continuous-action variants of DQN** — NAF (Normalized Advantage
  Function, Gu 2016), Wire-Fitting, CDQN. These extend value-based
  methods to continuous actions and overlap with policy-gradient
  territory; deferred.
- **Multi-agent Q-learning** — MADDPG, QMIX, VDN are downstream
  applications outside the single-agent core.
- **Offline / batch DQN** — Conservative Q-Learning (CQL), BCQ, IQL,
  Fitted Q-Iteration. Distinct line on the data-collection axis;
  covered in offline-RL literature.
- **Tabular Q-learning convergence theory** — Watkins 1989/1992, Tsitsiklis
  1994. Tabular substrate sits in `01_tabular_dp/` and adjacent
  model-free tabular literature.
- **Imitation / reward shaping** — Not part of the DQN value-iteration
  pipeline.

## Claim family taxonomy

- `origin` — The foundational DQN papers introducing experience replay,
  target networks, and deep value function approximation on Atari.
- `variance_bias_fix` — Algorithmic modifications targeting known issues
  in vanilla DQN: Q-value overestimation, advantage entanglement,
  inefficient uniform replay sampling.
- `distributional` — Methods that learn a return distribution rather than
  a scalar expectation: C51, QR-DQN, IQN.
- `exploration` — Methods that change DQN's exploration strategy beyond
  epsilon-greedy: NoisyNet, parameter-space perturbation.
- `integration` — Combination + ablation papers that integrate multiple
  DQN extensions into a single agent (Rainbow).
- `benchmark` — Evaluation substrates and benchmark protocols (Arcade
  Learning Environment, Atari-57, revisited ALE).
- `scaling` — Distributed and high-throughput DQN variants (Ape-X,
  R2D2-style recurrent DQN).
- `pedagogy` — Textbook chapters, library reference implementations, and
  course materials covering the DQN family.

## Known landmark papers

- `mnih2013playing` — Original DQN. Introduces experience replay +
  target Q-network on Atari from raw pixels (NeurIPS DRL Workshop 2013).
- `mnih2015human` — Atari DQN at scale; 49-game Nature benchmark
  becomes the canonical eval suite for the entire family.
- `vanhasselt2016double` — Double DQN. Reduces Q-overestimation by
  decoupling selection and evaluation networks.
- `wang2016dueling` — Dueling network architecture. Factors Q into
  V(s) + A(s,a); improves credit assignment in states where action
  choice has small effect.
- `schaul2016prioritized` — Prioritized Experience Replay. Replaces
  uniform replay sampling with TD-error-weighted importance sampling.
- `bellemare2017c51` — C51 distributional RL. Learns the full return
  distribution as a categorical; opens the distributional RL line.
- `fortunato2018noisy` — NoisyNet. Replaces epsilon-greedy with learned
  parameter-space noise; reduces exploration brittleness.
- `hessel2018rainbow` — Rainbow. Integrates 6 DQN extensions; defines
  the strong DQN-family baseline for late-2010s Atari work.
