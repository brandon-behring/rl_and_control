# Research Plan: Model-Based Reinforcement Learning (Dyna, PETS, MBPO, Dreamer)

Build a curated, primary-source-grounded dossier covering model-based RL — the
family of methods that learn (or use) a dynamics model of the environment to
plan, generate imagined rollouts, or both. Scope: ~15-20 papers across 5 sub-
areas, intended to feed the Model-Based RL worksheet in `evidence_matrix.md`
and ground the model-based-RL block of the curriculum.

## Sub-areas

- A1. Classical Dyna lineage & deep Dyna-style methods
  - Source types: conference proceedings (ACM SIGART, ICML), arXiv
  - Notes: Sutton's 1990/1991 Dyna architecture as the integrating-planning-
    learning-acting template. Modern Dyna descendants that swap the tabular
    model for a deep neural net (MBPO, deep Dyna-Q variants). PILCO and
    deep-PILCO sit on the boundary with A2.

- A2. Ensemble dynamics models & uncertainty-aware planning (PETS, PILCO)
  - Source types: arXiv, NeurIPS / ICRA proceedings, journal
  - Notes: Probabilistic ensemble dynamics models (Chua/Calandra/McAllister/
    Levine 2018 PETS) + planning via cross-entropy method MPC; the Gaussian-
    process predecessor PILCO (Deisenroth & Rasmussen 2011) and its
    Bayesian-NN extension deep-PILCO; Nagabandi/Kahn/Fearing/Levine 2018
    deterministic-NN dynamics + MPC for locomotion.

- A3. Latent-space world models (PlaNet, Dreamer v1/v2/v3, World Models)
  - Source types: arXiv, ICML / ICLR proceedings, conference workshop
  - Notes: World Models (Ha & Schmidhuber 2018); PlaNet's Recurrent State-
    Space Model; Dreamer v1 actor-critic via latent imagination; Dreamer v2
    discrete-latent for Atari; Dreamer v3's symlog-normalized single-
    configuration agent on more than 150 tasks; latent-MPC hybrid TD-MPC.

- A4. High-sample-efficiency Atari and image-based control (SimPLe, EfficientZero)
  - Source types: arXiv, ICLR / NeurIPS proceedings
  - Notes: Methods evaluated against the Atari 100k benchmark (100k agent steps,
    400k frames, about 2 hours of play). SimPLe video-prediction model rollouts;
    EfficientZero (MuZero + self-supervised consistency + value-prefix).
    Pixel-based DMControl is the continuous-control analogue evaluated by
    PlaNet / Dreamer / TD-MPC.

- A5. Model-based policy optimization theory & branched rollouts
  - Source types: arXiv, NeurIPS / ICML proceedings, journal
  - Notes: Janner et al. 2019 MBPO's bound on model error under k-step
    branched rollouts; offline model-based RL (MOPO uncertainty-penalized
    rewards; MOReL pessimistic MDPs) where the same model-error machinery
    is repurposed to handle distribution shift; survey context (Moerland,
    Broekens, Plaat, Jonker 2023).

## Out-of-scope

- **MPC+RL hybrids** with no learned dynamics — covered in
  `08_mpc_rl_hybrids/`. The boundary is murky: TD-MPC straddles A3 and
  `08`, so we include it here under "model-learning + MPC at planning
  time" and reference rather than duplicate from `08`.
- **Decision-aware model learning** (VAML, VaGraM, value-equivalence
  losses, MuZero's learning of a "value-equivalent" model) — covered in
  `09_decision_aware/`. Methods here learn a model that predicts state
  transitions; methods there learn a model that predicts value / policy
  targets. MuZero is referenced for context but lives in `09`.
- **POMDPs and belief-state planning**. Belief-MDP DP (Cassandra, Kaelbling,
  Littman) is a distinct literature; latent-state Dreamer treats partial
  observability operationally rather than via belief-state DP.
- **Multi-task / meta model-based RL** (PEARL-style context models, MAML
  for dynamics models). Adjacent but its own thread.
- **Differentiable physics simulators as the model** (Brax, DiffTaichi,
  Nimble). Different methodology — replaces the *learning* of the model
  with an analytical model. Covered separately if at all.
- **Adaptive control with system-identification models** — covered in
  `10_adaptive_control/`. MRAC / STR are control-theoretic system ID, not
  RL with a learned dynamics neural net.
- **Tabular Dyna-Q on toy MDPs** without function approximation — covered
  conceptually in `01_tabular_dp/` and Sutton & Barto Ch 8. Cited here
  only for historical lineage (Sutton 1990).

## Claim family taxonomy

- `foundation` — Foundational origin papers establishing the model-based RL
  paradigm (Sutton 1990 Dyna; Ha & Schmidhuber World Models as the deep-RL
  rebirth).
- `algorithm` — A specific MBRL algorithm: PILCO, deep-PILCO, PETS, MBPO,
  SimPLe, PlaNet, Dreamer v1/v2/v3, EfficientZero, TD-MPC, MOPO, MOReL,
  Nagabandi MB-MF.
- `theory` — Theoretical contributions: branched-rollout error bounds,
  bounds on policy improvement under model error, pessimistic MDP
  constructions, sample-complexity results.
- `benchmark` — Benchmark / evaluation contributions: Atari 100k as an
  evaluation regime, DMControl as the pixel-continuous-control benchmark.
- `survey` — Surveys and integrative reviews (Moerland et al. 2023
  Foundations and Trends).

## Known landmark papers

- `sutton1990dyna` — Sutton's 1990 ICML paper introducing Dyna; the origin
  of "learn a model, plan with the model, act in the world" as one loop.
- `chua2018pets` — PETS: probabilistic ensemble dynamics + CEM-MPC; the
  reference point for ensemble-uncertainty MBRL.
- `janner2019mbpo` — MBPO: short branched rollouts, supported by measured
  model error; taken literally, its first bound is best without model
  rollouts (k = 0).
- `hafner2019planet` — PlaNet: the RSSM latent-dynamics architecture
  reused by all subsequent Dreamer variants.
- `hafner2020dreamer` — Dreamer v1: actor-critic via latent imagination
  (replaces PlaNet's online CEM planning with learned policies).
- `hafner2021dreamerv2` — Dreamer v2: discrete-latent world model that
  matches model-free SOTA on Atari.
- `hafner2023dreamerv3` — Dreamer v3: a single config + symlog
  normalization works on more than 150 tasks; the current canonical
  reference for "general" world-model RL.
- `kaiser2020simple` — SimPLe: the first model-based agent to beat
  Rainbow at 100k Atari agent steps using a learned video-prediction model.
- `ye2021efficientzero` — EfficientZero: MuZero + self-supervised
  consistency objectives; first to reach super-human mean Atari 100k score.
