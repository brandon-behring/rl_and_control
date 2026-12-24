# Model-Based RL — Classical Dyna & Learned-Dynamics Methods

The origin of the model-based RL paradigm in Sutton's Dyna architecture and
its modern descendants that swap the tabular model for a learned deep
dynamics network. Covers the Dyna template (learn-plan-act in one loop),
deterministic neural-net dynamics + MPC (Nagabandi), Gaussian-process
dynamics + analytic policy search (PILCO), Bayesian-NN dynamics
(deep-PILCO), and probabilistic ensemble dynamics + CEM-MPC (PETS).

## A1. Classical Dyna architecture

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Dyna, an Integrated Architecture for Learning, Planning, and Reacting | Sutton (1991) | ACM SIGART Bulletin 2(4), 160-163 (revised from ICML 1990 paper) | doi:10.1145/122344.122377 | — | Defines a single agent that interleaves direct RL updates from real experience, model learning from real experience, and indirect RL updates from model-generated experience inside one acting loop. | Establishes the template followed by every later MBRL system: collect real data, fit a model, sample additional updates from the model, never stop acting. |

## A2. Deep deterministic dynamics + MPC

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Neural Network Dynamics for Model-Based Deep Reinforcement Learning with Model-Free Fine-Tuning | Nagabandi, Kahn, Fearing & Levine (2018) | ICRA 2018 | arXiv:1708.02596 | anagabandi/nn_dynamics | Trains a deterministic feed-forward neural net to predict state deltas, then uses random-shooting MPC over short horizons; optionally fine-tunes with a model-free learner. | Reports 3-5× sample-efficiency gains over purely model-free learning on swimmer, cheetah, hopper and ant for the hybrid, in which a small deterministic NN dynamics model with trajectory-shooting MPC initializes a model-free learner. |

## A3. Probabilistic and ensemble dynamics models

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| PILCO: A Model-Based and Data-Efficient Approach to Policy Search | Deisenroth & Rasmussen (2011) | ICML 2011 | (no arXiv) | — | Learns a Gaussian-process dynamics model and propagates state distributions analytically through it, then optimizes a parameterized policy by closed-form policy gradients on the predicted long-horizon cost. | Establishes the data-efficiency frontier (cart-pole swing-up in ~17.5s of real interaction) by treating model uncertainty as part of the planning objective, not an add-on. |
| Improving PILCO with Bayesian Neural Network Dynamics Models | Gal, McAllister & Rasmussen (2016) | ICML 2016 Data-Efficient Machine Learning Workshop | (no arXiv) | — | Replaces PILCO's Gaussian-process dynamics with a Bayesian neural net trained via Monte-Carlo dropout, then uses particle-based rollouts to propagate predictive uncertainty. | Scales PILCO's data-efficient paradigm linearly with trials and observation dimensionality while preserving its uncertainty-aware planning posture. |
| Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models | Chua, Calandra, McAllister & Levine (2018) | NeurIPS 2018 | arXiv:1805.12114 | kchua/handful-of-trials | Trains an ensemble of probabilistic NN dynamics models that capture both aleatoric and epistemic uncertainty, then plans via cross-entropy-method MPC with trajectory sampling through the ensemble (TS1/TSinf). | Matches asymptotic performance of model-free methods (SAC, PPO) on MuJoCo while using ~8-125× fewer samples; widely treated as the reference ensemble-MBRL baseline. |
