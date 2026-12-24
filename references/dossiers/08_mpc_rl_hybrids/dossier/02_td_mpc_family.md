# MPC+RL Hybrids — TD-MPC Family and Online Planning with Learned Values

Methods that jointly train a (possibly latent) dynamics model, reward
function, value function, and policy via temporal-difference targets,
then execute by running short-horizon MPC-style trajectory optimization
at every control step using the learned value as the terminal reward.
The defining feature: planning AND value learning are integrated, with
the value function acting as the lookahead horizon's terminal cost.

## B1. TD-MPC algorithms

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Temporal Difference Learning for Model Predictive Control | Hansen, Wang & Su (2022) | ICML 2022, PMLR 162, 8387-8406 | arXiv:2203.04955 | nicklashansen/tdmpc | Jointly trains a Task-Oriented Latent Dynamics (TOLD) model, reward, value, and policy by temporal-difference targets, then runs MPPI-style trajectory optimization at inference with the value as terminal reward. | Defines the TD-MPC algorithm: planning over a learned latent dynamics with a learned terminal value, where the value learning corrects for the short rollout horizon. Strong continuous-control results on DMControl and Meta-World. |
| TD-MPC2: Scalable, Robust World Models for Continuous Control | Hansen, Su & Wang (2024) | ICLR 2024 | arXiv:2310.16828 | nicklashansen/tdmpc2 | Scales TD-MPC with implicit (decoder-free) world models, ensemble Q-functions, and SimNorm latent regularization; demonstrates a single 317M-parameter agent performing 80 tasks across multiple embodiments. | Demonstrates scaling laws for MPC+RL: capability grows with model and data size, and one set of hyperparameters generalizes across 104 continuous-control tasks spanning DMControl, Meta-World, ManiSkill, and MyoSuite. |

## B2. Closely-related planning + value-learning algorithms

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Learning Off-Policy with Online Planning | Sikchi, Zhou & Held (2022) | CoRL 2021 (PMLR 164); [Best Paper Finalist](https://robohub.org/top-tweets-from-the-conference-on-robot-learning-corl-2021/) | arXiv:2008.10066 | hari-sikchi/LOOP | H-step lookahead planning with a learned model and a terminal value learned by an off-policy actor-critic; identifies the "Actor Divergence" problem and introduces Actor Regularized Control (ARC) to constrain the planner near the actor. | Predates TD-MPC with the same core architecture (learned model + terminal Q + online planning); provides theoretical analysis of model-error vs value-error trade-off and characterizes when planning helps actor-critic learning. |
| Plan Online, Learn Offline: Efficient Learning and Exploration via Model-Based Control | Lowrey, Rajeswaran, Kakade, Todorov & Mordatch (2019) | ICLR 2019 | arXiv:1811.01848 | — | Combines local trajectory optimization (model-based MPC) with global value-function learning from a replay buffer; uses the value as terminal cost in MPC, and uses planning to generate good data for value learning. | Articulates the synergy thesis that later TD-MPC implements at scale: local planning stabilizes value learning, and the value function compensates for short planning horizons. |

## B3. Sampling-based MPC at the inference loop

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Model Predictive Path Integral Control using Covariance Variable Importance Sampling | Williams, Aldrich & Theodorou (2015) | arXiv preprint (later JGCD 40(2), 344-357, 2017) | arXiv:1509.01149 | — | Path-integral, sampling-based MPC: rolls out many noisy action sequences in parallel on GPU and weights them by exponentiated cost to update the nominal trajectory. | Defines the MPPI planner that POLO uses, and that TD-MPC uses in a hybrid form with CEM (the information-theoretic derivation is Williams et al. 2018, arXiv:1707.02342); trades QP/SQP precision for massive parallelism on GPU. |
