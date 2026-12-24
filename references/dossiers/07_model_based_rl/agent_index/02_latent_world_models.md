# Model-Based RL — Latent-Space World Models

Mirror of dossier file `02_latent_world_models.md`. File 02 uses the `B`
anchor prefix per the per-file letter-prefix convention.

## B1. World Models (the deep-RL rebirth)

- **World Models** — Ha & Schmidhuber (NeurIPS 2018 preprint version).
  - **Source:** https://arxiv.org/abs/1803.10122
  - **Code:** —
  - **Mechanism:** Pipelines a VAE encoder (V), a mixture-density-network RNN dynamics model (M), and a small evolved controller (C); the controller can be trained entirely inside the M model's "dream" rollouts.
  - **Result:** Demonstrates that a deep generative world model is sufficient to train competitive policies inside hallucinated rollouts on CarRacing and DoomTakeCover, framing the modern world-model research agenda.
  - **Status:** Unverified; (no widely-known repo).

## B2. PlaNet & the Recurrent State-Space Model

- **Learning Latent Dynamics for Planning from Pixels** — Hafner, Lillicrap, Fischer, Villegas, Ha, Lee & Davidson (ICML 2019).
  - **Source:** https://arxiv.org/abs/1811.04551
  - **Code:** https://github.com/google-research/planet
  - **Mechanism:** Learns a Recurrent State-Space Model with both stochastic and deterministic latent components from pixels, then plans by cross-entropy-method MPC over imagined trajectories in latent space.
  - **Result:** Introduces the RSSM architecture (deterministic GRU path + stochastic state path) that becomes the standard backbone for Dreamer v1/v2/v3 and DreamerV2-discrete world-model variants.
  - **Status:** Unverified.

## B3. Dreamer v1: actor-critic via latent imagination

- **Dream to Control: Learning Behaviors by Latent Imagination** — Hafner, Lillicrap, Ba & Norouzi (ICLR 2020).
  - **Source:** https://arxiv.org/abs/1912.01603
  - **Code:** https://github.com/danijar/dreamer
  - **Mechanism:** Replaces PlaNet's online CEM planning with a learned actor-critic trained on imagined trajectories rolled out in the RSSM's latent space; backpropagates value gradients through learned dynamics.
  - **Result:** Shifts world-model RL from planning-at-test-time (PlaNet) to a learned-policy regime, reaching a mean score of 823 on 20 visual DMControl tasks after 5×10⁶ environment steps, against 786 for the model-free D4PG after 10⁸ steps. Training takes about 3 hours per 10⁶ steps on one GPU (PlaNet: 11 hours); D4PG needs 24 hours to reach similar performance.
  - **Status:** Unverified.

## B4. Dreamer v2: discrete latents for Atari

- **Mastering Atari with Discrete World Models** — Hafner, Lillicrap, Norouzi & Ba (ICLR 2021).
  - **Source:** https://arxiv.org/abs/2010.02193
  - **Code:** https://github.com/danijar/dreamerv2
  - **Mechanism:** Replaces RSSM's continuous Gaussian stochastic latent with a categorical (one-hot) stochastic latent and a straight-through gradient estimator, keeping the deterministic GRU path; otherwise inherits Dreamer v1's actor-critic-on-imagination training.
  - **Result:** First world-model agent to match top model-free methods (Rainbow, IQN) on Atari at 200M frames using a single GPU, validating discrete latents as the world-model representation for discrete-action domains.
  - **Status:** Unverified.

## B5. Dreamer v3: a single configuration across domains

- **Mastering Diverse Domains through World Models** — Hafner, Pasukonis, Ba & Lillicrap (arXiv 2023).
  - **Source:** https://arxiv.org/abs/2301.04104
  - **Code:** https://github.com/danijar/dreamerv3
  - **Mechanism:** Adds symlog-normalized predictions in the decoder, reward predictor, and critic, plus return-scale balancing and free-bits KL regularization, to make the same RSSM agent train stably across continuous/discrete actions, pixel/state inputs, and reward scales spanning many orders of magnitude.
  - **Result:** Reports a single hyper-parameter configuration outperforming specialized methods on 150+ tasks across DMControl, Atari, Crafter, and Minecraft, including collecting diamonds in Minecraft from scratch with no human data.
  - **Status:** Unverified.

## B6. TD-MPC: latent-MPC with TD-learned value

- **Temporal Difference Learning for Model Predictive Control** — Hansen, Wang & Su (ICML 2022).
  - **Source:** https://arxiv.org/abs/2203.04955
  - **Code:** https://github.com/nicklashansen/tdmpc
  - **Mechanism:** Learns a task-oriented latent dynamics model and uses it for short-horizon sampling-based planning (MPPI adapted with CEM-style top-k elites) while a TD-learned terminal value function estimates long-horizon return; all networks are trained jointly.
  - **Result:** Combines the short-horizon planning of PETS-style MPC with the long-horizon bootstrapping of TD learning, achieving strong sample efficiency on state- and pixel-based DMControl and Meta-World benchmarks.
  - **Status:** Unverified.
