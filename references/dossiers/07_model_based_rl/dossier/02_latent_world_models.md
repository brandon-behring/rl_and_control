# Model-Based RL — Latent-Space World Models

World-model methods learn a compact latent dynamics in which the policy is
trained, planned, or both. Covers Ha & Schmidhuber's original VAE+MDN-RNN
"World Models", the Recurrent State-Space Model (RSSM) backbone introduced
by PlaNet and reused across all three Dreamer versions, and the
latent-space MPC hybrid TD-MPC.

## B1. World Models (the deep-RL rebirth)

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| World Models | Ha & Schmidhuber (2018) | NeurIPS 2018 (preprint version) | arXiv:1803.10122 | — | Pipelines a VAE encoder (V), a mixture-density-network RNN dynamics model (M), and a small evolved controller (C); the controller can be trained entirely inside the M model's "dream" rollouts. | Demonstrates that a deep generative world model is sufficient to train competitive policies inside hallucinated rollouts on CarRacing and DoomTakeCover, framing the modern world-model research agenda. |

## B2. PlaNet & the Recurrent State-Space Model

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Learning Latent Dynamics for Planning from Pixels | Hafner, Lillicrap, Fischer, Villegas, Ha, Lee & Davidson (2019) | ICML 2019 | arXiv:1811.04551 | google-research/planet | Learns a Recurrent State-Space Model with both stochastic and deterministic latent components from pixels, then plans by cross-entropy-method MPC over imagined trajectories in latent space. | Introduces the RSSM architecture (deterministic GRU path + stochastic state path) that becomes the standard backbone for Dreamer v1/v2/v3 and DreamerV2-discrete world-model variants. |

## B3. Dreamer v1: actor-critic via latent imagination

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Dream to Control: Learning Behaviors by Latent Imagination | Hafner, Lillicrap, Ba & Norouzi (2020) | ICLR 2020 | arXiv:1912.01603 | danijar/dreamer | Replaces PlaNet's online CEM planning with a learned actor-critic trained on imagined trajectories rolled out in the RSSM's latent space; backpropagates value gradients through learned dynamics. | Shifts world-model RL from planning-at-test-time (PlaNet) to a learned-policy regime, reaching a mean score of 823 on 20 visual DMControl tasks after 5×10⁶ environment steps, against 786 for the model-free D4PG after 10⁸ steps. Training takes about 3 hours per 10⁶ steps on one GPU (PlaNet: 11 hours); D4PG needs 24 hours to reach similar performance. |

## B4. Dreamer v2: discrete latents for Atari

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Mastering Atari with Discrete World Models | Hafner, Lillicrap, Norouzi & Ba (2021) | ICLR 2021 | arXiv:2010.02193 | danijar/dreamerv2 | Replaces RSSM's continuous Gaussian stochastic latent with a categorical (one-hot) stochastic latent and a straight-through gradient estimator, keeping the deterministic GRU path; otherwise inherits Dreamer v1's actor-critic-on-imagination training. | First world-model agent to match top model-free methods (Rainbow, IQN) on Atari at 200M frames using a single GPU, validating discrete latents as the world-model representation for discrete-action domains. |

## B5. Dreamer v3: a single configuration across domains

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Mastering Diverse Domains through World Models | Hafner, Pasukonis, Ba & Lillicrap (2023) | arXiv preprint | arXiv:2301.04104 | danijar/dreamerv3 | Adds symlog-normalized predictions in the decoder, reward predictor, and critic, plus return-scale balancing and free-bits KL regularization, to make the same RSSM agent train stably across continuous/discrete actions, pixel/state inputs, and reward scales spanning many orders of magnitude. | Reports a single hyper-parameter configuration outperforming specialized methods on 150+ tasks across DMControl, Atari, Crafter, and Minecraft, including collecting diamonds in Minecraft from scratch with no human data. |

## B6. TD-MPC: latent-MPC with TD-learned value

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Temporal Difference Learning for Model Predictive Control | Hansen, Wang & Su (2022) | ICML 2022 | arXiv:2203.04955 | nicklashansen/tdmpc | Learns a task-oriented latent dynamics model and uses it for short-horizon sampling-based planning (MPPI adapted with CEM-style top-k elites) while a TD-learned terminal value function estimates long-horizon return; all networks are trained jointly. | Combines the short-horizon planning of PETS-style MPC with the long-horizon bootstrapping of TD learning, achieving strong sample efficiency on state- and pixel-based DMControl and Meta-World benchmarks. |
