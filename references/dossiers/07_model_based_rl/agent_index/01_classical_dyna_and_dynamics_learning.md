# Classical Dyna & Learned-Dynamics Methods

Five entries spanning Sutton's foundational Dyna template, deterministic
NN dynamics + MPC (MB-MF), Gaussian-process and Bayesian-NN PILCO, and
the ensemble-probabilistic PETS reference.

## A1. Dyna architecture

- **Dyna** — Sutton (SIGART 1991, revised from ICML 1990).
  - **Source:** https://doi.org/10.1145/122344.122377
  - **Code:** — (no widely-known repo for the 1991 paper)
  - **Mechanism:** Interleaves three updates inside one acting loop: (1) direct RL from real experience, (2) supervised learning of a tabular environment model from real transitions, (3) indirect RL updates from imagined experience drawn from the model.
  - **Result:** Defines the canonical template — "learn-a-model, plan-with-the-model, act-in-the-world" as one loop — that every later MBRL system (PETS, MBPO, Dreamer) instantiates with deep-network substitutions.
  - **Status:** Unverified.

## A2. Deterministic NN dynamics + MPC

- **MB-MF / NN-Dynamics-MPC** — Nagabandi, Kahn, Fearing & Levine (ICRA 2018).
  - **Source:** https://arxiv.org/abs/1708.02596
  - **Code:** https://github.com/anagabandi/nn_dynamics
  - **Mechanism:** Trains a deterministic feed-forward NN to predict state deltas s_{t+1} − s_t given (s_t, a_t); plans using random-shooting MPC over short horizons; optionally distils the MPC controller into a model-free PPO/TRPO learner for fine-tuning.
  - **Result:** Reports 3-5× sample-efficiency gains over PPO on MuJoCo swimmer/cheetah/hopper/ant locomotion using a small deterministic NN dynamics model + trajectory shooting; serves as the simplest reference baseline for deep-MBRL with NN dynamics.
  - **Status:** Unverified.

## A3. Probabilistic and ensemble dynamics models

- **PILCO** — Deisenroth & Rasmussen (ICML 2011).
  - **Source:** https://mlg.eng.cam.ac.uk/pub/pdf/DeiRas11.pdf
  - **Code:** — (no widely-known canonical repo; multiple community ports exist)
  - **Mechanism:** Learns a Gaussian-process model of the dynamics; analytically propagates Gaussian state distributions through the GP using moment matching; optimises a deterministic parameterised policy by closed-form gradients of the expected long-horizon cost.
  - **Result:** Achieves data-efficiency milestones such as cart-pole swing-up in ~17.5 seconds of real interaction; established the principle that propagating model uncertainty *into* the planning objective (not as a post-hoc safety check) is what makes MBRL data-efficient.
  - **Status:** Unverified.

- **Deep-PILCO** — Gal, McAllister & Rasmussen (ICML 2016 Data-Efficient ML Workshop).
  - **Source:** https://www.cs.ox.ac.uk/people/yarin.gal/website/PDFs/DeepPILCO.pdf
  - **Code:** — (no widely-known canonical repo)
  - **Mechanism:** Replaces PILCO's GP with a Bayesian neural network whose approximate posterior is given by Monte-Carlo dropout; propagates uncertainty via particle-based rollouts rather than analytic moment matching; matches gradient flow through dropout-as-variational-inference.
  - **Result:** Scales the PILCO posture to higher-dimensional state spaces and larger trial counts by replacing the GP's O(N³) cost with NN training; preserves uncertainty-aware planning while supporting GPU acceleration.
  - **Status:** Unverified.

- **PETS** — Chua, Calandra, McAllister & Levine (NeurIPS 2018).
  - **Source:** https://arxiv.org/abs/1805.12114
  - **Code:** https://github.com/kchua/handful-of-trials
  - **Mechanism:** Trains an ensemble of probabilistic NN dynamics models that each output a Gaussian over the next state, capturing aleatoric uncertainty per-model and epistemic uncertainty via ensemble disagreement; plans using cross-entropy-method MPC with trajectory sampling (TS1: re-sample model index every step; TSinf: fix model per trajectory) through the ensemble.
  - **Result:** Matches asymptotic performance of model-free SAC and PPO on MuJoCo continuous-control benchmarks while requiring approximately 8-125× fewer samples on the half-cheetah task (confirmed in abstract); widely treated as the reference ensemble-MBRL baseline against which subsequent dynamics-model work positions itself.
  - **Status:** Unverified.
