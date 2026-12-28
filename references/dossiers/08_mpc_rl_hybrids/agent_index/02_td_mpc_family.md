# TD-MPC Family and Online Planning with Learned Values

Methods that jointly train a (latent) dynamics model, reward, value, and
policy via TD targets, then plan by short-horizon MPC at every control
step using the learned value as terminal reward.

## B1. TD-MPC algorithms

- **TD-MPC** — Hansen, Wang & Su (ICML 2022).
  - **Source:** https://arxiv.org/abs/2203.04955
  - **Code:** https://github.com/nicklashansen/tdmpc
  - **Mechanism:** Trains a Task-Oriented Latent Dynamics (TOLD) model, which has five learned components (encoder, latent dynamics, reward, value, policy) and no decoder, with temporal-difference targets for the value. At inference, samples action sequences in the latent space via MPPI/CEM, scores trajectories with the learned reward plus terminal value, and applies the first action.
  - **Result:** Sample efficiency and asymptotic performance superior to prior model-based and model-free RL baselines on DMControl and Meta-World; demonstrates that TD targets supply the missing piece that lets short-horizon planning produce strong long-horizon policies.
  - **Status:** Unverified.

- **TD-MPC2** — Hansen, Su & Wang (ICLR 2024).
  - **Source:** https://arxiv.org/abs/2310.16828
  - **Code:** https://github.com/nicklashansen/tdmpc2
  - **Mechanism:** Keeps the decoder-free latent model of TOLD, and adds ensemble Q-functions, SimNorm latent regularization, and reward and value heads trained by discrete regression (soft cross-entropy) in a log-transformed space. Inference loop unchanged from TD-MPC: MPPI over learned latent dynamics with terminal value.
  - **Result:** Single set of hyperparameters generalizes across 104 continuous-control tasks (DMControl, Meta-World, ManiSkill, MyoSuite). Demonstrates scaling laws — capability grows with model and data size — and trains a 317M-parameter single agent that performs 80 tasks across multiple embodiments and action spaces.
  - **Status:** Unverified.

## B2. Closely-related planning + value-learning algorithms

- **LOOP (Learning Off-Policy with Online Planning)** — Sikchi, Zhou & Held (CoRL 2021, [best paper finalist](https://robohub.org/top-tweets-from-the-conference-on-robot-learning-corl-2021/)).
  - **Source:** https://arxiv.org/abs/2008.10066
  - **Code:** https://github.com/hari-sikchi/LOOP
  - **Mechanism:** H-step lookahead planning with a learned model and a terminal value learned by an off-policy actor-critic (SAC variants). Identifies the "Actor Divergence" problem (planner output drifts from the actor used to bootstrap Q) and introduces Actor Regularized Control (ARC) to constrain trajectory optimization near the actor.
  - **Result:** Predates TD-MPC with the same core architecture (learned model + terminal Q + online planning). Provides theoretical analysis of the model-error / value-error trade-off and characterizes when planning helps actor-critic learning.
  - **Status:** Unverified.

- **POLO (Plan Online, Learn Offline)** — Lowrey, Rajeswaran, Kakade, Todorov & Mordatch (ICLR 2019).
  - **Source:** https://arxiv.org/abs/1811.01848
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Combines local trajectory optimization (MPC with a known model) with global value-function learning from a replay buffer; uses the value as terminal cost in MPC, and uses planning to generate good data for value learning.
  - **Result:** Articulates the synergy thesis that TD-MPC implements at scale: local planning stabilizes value learning, and the value function compensates for short planning horizons. Strong continuous-control results on MuJoCo when a model is available.
  - **Status:** Unverified.

## B3. Sampling-based MPC at the inference loop

- **MPPI (Model Predictive Path Integral)** — Williams, Aldrich & Theodorou (arXiv 2015; JGCD 2017).
  - **Source:** https://arxiv.org/abs/1509.01149
  - **Code:** — (no widely-known repo)
  - **Mechanism:** Path-integral, sampling-based MPC: rolls out many noisy action sequences in parallel on GPU and weights them by exponentiated cost (importance sampling under a Gaussian noise model) to update the nominal trajectory.
  - **Result:** Defines the path-integral planner that POLO uses, and that TD-MPC uses in a hybrid form with CEM; LOOP uses iterative importance sampling around an actor prior instead. The information-theoretic derivation is a later paper: Williams, Drews, Goldfain, Rehg & Theodorou, IEEE T-RO 34(6), 1603-1622, 2018 (https://arxiv.org/abs/1707.02342). Trades QP/SQP precision for massive parallelism on GPU; outperforms DDP on quadrotor cluttered-environment navigation where local quadratic approximation fails.
  - **Status:** Unverified.
