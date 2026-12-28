# Research Plan: Policy Gradient & Actor-Critic Methods for Reinforcement Learning

Build a curated, primary-source-grounded dossier on policy-gradient and
actor-critic methods — the family of RL algorithms that optimizes a
parameterized policy by following the gradient of expected return. Scope:
~15-20 papers across 5 sub-areas, intended to feed the
Policy-Gradient / Actor-Critic row of `references/evidence_matrix.md` and
ground the deep-RL portion of the curriculum (Weeks 5-9).

## Sub-areas

- A1. Foundations: policy gradient theorem, REINFORCE, score-function estimators
  - Source types: journal (Machine Learning), conference proceedings
    (NeurIPS), textbook
  - Notes: Williams 1992 REINFORCE, Sutton-McAllester-Singh-Mansour 2000
    policy gradient theorem, Konda-Tsitsiklis 2000 actor-critic formalism,
    Kakade 2001 natural policy gradient. The mathematical foundation
    everything else builds on.

- A2. Trust-region & clipping: TRPO / PPO and successors
  - Source types: arXiv preprints, ICML / ICLR proceedings
  - Notes: Schulman et al.'s TRPO (2015) and PPO (2017), Wang et al.'s
    Truly PPO refinement, Engstrom et al.'s "Implementation Matters"
    critique. Constrained policy updates via KL-divergence or ratio
    clipping. Currently the dominant on-policy paradigm in practice.

- A3. Advantage estimation & on-policy actor-critic
  - Source types: arXiv preprints, ICML / ICLR proceedings
  - Notes: Schulman et al. 2016 GAE, Mnih et al. 2016 A3C/A2C, Wu et al.
    2017 ACKTR, Espeholt et al. 2018 IMPALA, Cobbe et al. 2020 PPG.
    Variance-reduction via critic baselines, the "synchronous A2C" vs
    "asynchronous A3C" distinction, distributed actor-learner
    architectures.

- A4. Off-policy continuous-action actor-critic: DDPG / TD3 / SAC family
  - Source types: arXiv preprints, ICLR / ICML proceedings
  - Notes: Silver et al. 2014 DPG, Lillicrap et al. 2016 DDPG, Fujimoto
    et al. 2018 TD3, Haarnoja et al. 2018 SAC + 2019 SAC-applications,
    Barth-Maron et al. 2018 D4PG, Chen et al. 2021 REDQ. The continuous-
    control deep-RL workhorse family, including overestimation-bias and
    sample-efficiency fixes.

- A5. Entropy regularization & maximum-entropy RL
  - Source types: arXiv preprints, ICML proceedings
  - Notes: Haarnoja's SAC line + the maximum-entropy framework. Entropy
    as exploration regularizer; automatic temperature tuning. Where
    "soft" value functions, soft Bellman backups, and exploration via
    stochasticity come from.

- A6. Reproducibility & benchmarking of policy-gradient methods
  - Source types: AAAI / ICML proceedings, arXiv preprints
  - Notes: Duan et al. 2016 rllab benchmark, Henderson et al. 2018
    "Deep RL That Matters", Heess et al. 2017 distributed-PPO emergent
    locomotion. The reality-check literature on what does and doesn't
    generalize across implementations / seeds.

## Out-of-scope

- **Value-based / pure Q-learning methods** — DQN family, double Q-learning,
  rainbow. Covered in `02_dqn_family/`. Mentioned only when an actor-critic
  paper inherits a Q-learning trick (e.g., target networks, double Q).
- **Tabular / exact-MDP methods** — Bellman, VI, PI in finite state spaces.
  Covered in `01_tabular_dp/`. The papers here use function
  approximation; tabular policy-gradient theory exists and is out of scope.
- **Pure model-based RL** — World-model methods (PETS, Dreamer, MBPO).
  Covered in `07_model_based_rl/`. Some actor-critic methods use a learned
  model (e.g., MBPO uses SAC), but the model-learning machinery itself is
  out of scope here.
- **RLHF / preference-based PG for language models** — PPO-RLHF on LLMs
  is a downstream application, not a method-family contribution; covered
  elsewhere (Manning RLHF curriculum). Cited only as a high-impact
  PPO deployment.
- **Inverse RL / imitation learning** — GAIL, behavioral cloning, AIRL.
  Distinct objective (reward inference, not return maximization). Some
  use actor-critic infrastructure but live in their own literature.
- **Hierarchical RL / options framework** — option-critic and related.
  Out of scope; deserves its own dossier.
- **Multi-agent policy gradient** — MADDPG, COMA, MAPPO. Multi-agent
  generalizations not covered.
- **Convergence theory for finite-sample PG** — Agarwal-Kakade et al.
  global-optimality results, softmax/log-linear PG convergence, mirror-
  descent PG. Theoretical strand; out of scope for this practitioner-
  facing dossier.

## Claim family taxonomy

- `foundation` — Foundational origin papers and the policy-gradient
  theorem (Williams 1992, Sutton et al. 2000, Konda-Tsitsiklis 2000).
  Establishes the score-function estimator and its actor-critic
  reformulation.
- `algorithm` — A specific named algorithm: TRPO, PPO, A3C, A2C, ACKTR,
  IMPALA, PPG, DDPG, TD3, SAC, D4PG, REDQ.
- `variance_reduction` — Methods that reduce policy-gradient variance:
  GAE, baselines, advantage estimation. The mechanism underpinning
  practical actor-critic.
- `trust_region` — Trust-region and clipping-based constrained-update
  methods: TRPO, PPO, Truly-PPO. Distinguished by an explicit per-update
  size constraint via KL-divergence or probability-ratio clipping.
- `max_entropy` — Maximum-entropy / entropy-regularized RL: SAC line,
  soft Bellman backups, automatic temperature tuning.
- `benchmarking` — Reproducibility studies, benchmark suites, and
  empirical comparisons across PG methods. Critical for what "works".

## Known landmark papers

- `williams1992simple` — REINFORCE; the original score-function policy-
  gradient estimator.
- `sutton2000policy` — Policy gradient theorem with function
  approximation; foundational compatibility result.
- `konda2000actor` — Actor-critic algorithms; convergence analysis.
- `mnih2016a3c` — A3C / A2C; the deep-RL workhorse on-policy actor-critic.
- `schulman2015trpo` — TRPO; trust-region constrained policy update.
- `schulman2016gae` — Generalized Advantage Estimation; the variance-bias
  tradeoff that makes deep PG practical.
- `schulman2017ppo` — PPO; clipped surrogate objective, currently the
  dominant on-policy PG method.
- `haarnoja2018sac` — SAC; off-policy maximum-entropy actor-critic.
- `lillicrap2015ddpg` — DDPG; continuous-control deep-RL with deterministic
  policy gradient.
- `fujimoto2018td3` — TD3; clipped double Q-learning addresses DDPG
  overestimation.
