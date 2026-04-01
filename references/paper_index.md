# Paper Index

Comprehensive paper reference for the RL and Control Theory curriculum.
Organized by thematic section. ~135 papers across 18 sections (15 core + 3 elective).

**Status key**: `[needed]` not yet acquired | `[downloaded]` PDF saved | `[in-kb]` in research-kb | `[ingested]` indexed and searchable

---

## 1. DP/MPC Foundations

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| Bellman 1957 | Dynamic Programming (Princeton UP) | Foundational work on optimal substructure and the principle of optimality | 1957 | `[needed]` |
| Pontryagin et al. 1962 | Mathematical Theory of Optimal Processes | Maximum principle for continuous-time optimal control; adjoint/costate equations | 1962 | `[needed]` |
| Mayne et al. 2000 | Constrained MPC: Stability and Optimality (Automatica 36(6):789-814) | Unified stability framework for constrained MPC via terminal cost and constraint sets | 2000 | `[needed]` |
| [1811.00168](https://arxiv.org/abs/1811.00168) | Generalized LQR (Stanford) | Extends LQR beyond quadratic costs; convex formulation with constraints | 2022 | `[downloaded]` |
| Gruene 2013 | Economic Receding Horizon Control without Terminal Constraints (Automatica 49:725-734) | Proves asymptotic performance without terminal cost/constraints under dissipativity | 2013 | `[needed]` |
| Mayne 2014 | MPC: Review of Its Promise and Future (Springer) | Retrospective on 20 years of MPC theory; identifies open problems | 2014 | `[needed]` |
| Gruene 2019 | Dynamic Programming, Optimal Control and MPC (Handbook of MPC, Birkhauser) | Textbook chapter connecting DP, HJB, and MPC under one theoretical umbrella | 2019 | `[needed]` |
| Katayama & Ohtsuka 2023 | Whole-Body Humanoid MPC (Advanced Robotics) | Real-time whole-body MPC for humanoid locomotion with contact scheduling | 2023 | `[needed]` |
| [2406.00592](https://arxiv.org/abs/2406.00592) | MPC and RL: Unified Framework Based on DP (IFAC-PapersOnLine Vol 58 No 18) | Formal unification of MPC and RL through abstract DP; rollout as common thread | 2024 | `[downloaded]` |
| [2502.02133](https://arxiv.org/abs/2502.02133) | Synthesis of MPC and RL (Reiter et al.) | Survey of MPC-RL integration; taxonomy of combination strategies | 2025 | `[downloaded]` |

## 2. RL Foundations

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| Baird 1995 | Residual Algorithms: RL with Function Approximation (ICML) | Identifies divergence of off-policy TD with function approximation; residual gradient fix | 1995 | `[needed]` |
| Tsitsiklis & Van Roy 1997 | Analysis of Temporal-Difference Learning with Function Approximation (IEEE TAC) | Proves convergence of linear TD(lambda); characterizes approximation error bounds | 1997 | `[needed]` |
| Watkins & Dayan 1992 | Q-Learning (Machine Learning 8:279-292) | Convergence proof for tabular Q-learning to optimal action-value function | 1992 | `[downloaded]` |
| Williams 1992 | Simple Statistical Gradient-Following Algorithms for Connectionist RL (Machine Learning 8:229-256) | REINFORCE algorithm; Monte Carlo policy gradient via likelihood ratio trick | 1992 | `[downloaded]` |
| Sutton et al. 2000 | Policy Gradient Methods for RL with Function Approximation (NIPS 1999) | Policy gradient theorem; compatible function approximation for unbiased gradients | 2000 | `[downloaded]` |
| Konda & Tsitsiklis 2000 | Actor-Critic Algorithms (NIPS 2000) | Two-timescale convergence proof for actor-critic with linear function approximation | 2000 | `[downloaded]` |
| Kakade 2001 | A Natural Policy Gradient (NIPS) | Fisher information metric for policy space; natural gradient converges faster than vanilla | 2001 | `[downloaded]` |
| [1312.5602](https://arxiv.org/abs/1312.5602) | Human-Level Control Through Deep RL (Mnih et al., Nature 2015) | DQN: experience replay + target networks stabilize deep Q-learning; Atari from pixels | 2015 | `[downloaded]` |
| [1602.01783](https://arxiv.org/abs/1602.01783) | Asynchronous Methods for Deep RL (Mnih et al.) | A3C: parallel actor-learners replace replay buffer; on-policy deep RL at scale | 2016 | `[downloaded]` |
| [1502.05477](https://arxiv.org/abs/1502.05477) | Trust Region Policy Optimization (Schulman et al.) | TRPO: monotonic improvement via KL-constrained surrogate objective | 2015 | `[downloaded]` |
| [1506.02438](https://arxiv.org/abs/1506.02438) | High-Dimensional Continuous Control Using GAE (Schulman et al.) | Generalized Advantage Estimation; bias-variance tradeoff via exponential weighting of TD residuals | 2016 | `[downloaded]` |
| [1707.06347](https://arxiv.org/abs/1707.06347) | Proximal Policy Optimization Algorithms (Schulman et al.) | PPO: clipped surrogate objective achieves TRPO-level performance with first-order methods | 2017 | `[downloaded]` |
| [1509.06461](https://arxiv.org/abs/1509.06461) | Deep RL with Double Q-Learning (van Hasselt et al.) | Double DQN: decouples selection and evaluation to reduce overestimation bias | 2016 | `[downloaded]` |
| [1511.06581](https://arxiv.org/abs/1511.06581) | Dueling Network Architectures for Deep RL (Wang et al.) | Separate value and advantage streams improve sample efficiency on Atari | 2016 | `[downloaded]` |
| [1511.05952](https://arxiv.org/abs/1511.05952) | Prioritized Experience Replay (Schaul et al.) | TD-error prioritization yields 2x faster learning; importance sampling correction | 2016 | `[downloaded]` |
| [1710.02298](https://arxiv.org/abs/1710.02298) | Rainbow: Combining Improvements in Deep RL (Hessel et al.) | Combines 6 DQN improvements; establishes SOTA on Atari-57 | 2018 | `[downloaded]` |
| [1707.01495](https://arxiv.org/abs/1707.01495) | Hindsight Experience Replay (Andrychowicz et al.) | HER: relabel failed episodes as successes for alternative goals; sparse reward breakthrough | 2017 | `[downloaded]` |

## 3. Off-Policy Continuous Control

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| [1509.02971](https://arxiv.org/abs/1509.02971) | Continuous Control with Deep RL (Lillicrap et al.) | DDPG: deterministic policy gradient + replay buffer for continuous action spaces | 2016 | `[downloaded]` |
| [1802.09477](https://arxiv.org/abs/1802.09477) | Addressing Function Approximation Error in Actor-Critic Methods (Fujimoto et al.) | TD3: clipped double Q, delayed updates, target smoothing fix overestimation in DDPG | 2018 | `[downloaded]` |
| [1801.01290](https://arxiv.org/abs/1801.01290) | Soft Actor-Critic: Off-Policy Maximum Entropy Deep RL (Haarnoja et al.) | SAC: entropy-regularized RL; stable off-policy learning for continuous control | 2018 | `[downloaded]` |
| [1812.05905](https://arxiv.org/abs/1812.05905) | Soft Actor-Critic Algorithms and Applications (Haarnoja et al.) | SAC v2: automatic entropy tuning; state-of-the-art on MuJoCo locomotion benchmarks | 2018 | `[downloaded]` |
| [1406.2199](https://arxiv.org/abs/1406.2199) | Deterministic Policy Gradient Algorithms (Silver et al.) | DPG: deterministic policy gradient theorem; foundation for DDPG | 2014 | `[downloaded]` |

## 4. Model-Based RL

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| Sutton 1991 | Dyna, an Integrated Architecture for Learning, Planning, and Reacting (Machine Learning) | Dyna: interleave real experience with model-generated rollouts for sample efficiency | 1991 | `[needed]` |
| [1805.12114](https://arxiv.org/abs/1805.12114) | Deep RL in a Handful of Trials Using Probabilistic Dynamics Models (Chua et al.) | PETS: ensemble of probabilistic NNs for planning; competitive with model-free in 100x fewer samples | 2018 | `[downloaded]` |
| [1906.08253](https://arxiv.org/abs/1906.08253) | When to Trust Your Model: Model-Based Policy Optimization (Janner et al.) | MBPO: short model rollouts branching from real data; monotonic improvement guarantee | 2019 | `[downloaded]` |
| [1811.04551](https://arxiv.org/abs/1811.04551) | Learning Latent Dynamics for Planning from Pixels (Hafner et al.) | PlaNet: latent dynamics model with RSSM; planning in latent space from image observations | 2019 | `[downloaded]` |
| [2010.02193](https://arxiv.org/abs/2010.02193) | Mastering Atari with Discrete World Models (Hafner et al.) | DreamerV2: discrete latent representations; first world model to match model-free on Atari | 2020 | `[downloaded]` |
| [2301.04104](https://arxiv.org/abs/2301.04104) | Mastering Diverse Domains Through World Models (Hafner et al.) | DreamerV3: single algorithm across 150+ tasks; symlog predictions + entropy regularization | 2023 | `[downloaded]` |
| [2206.09328](https://arxiv.org/abs/2206.09328) | Survey of Model-Based RL (Luo et al.) | Comprehensive taxonomy: dynamics models, planning, policy learning, and hybrid approaches | 2024 | `[downloaded]` |
| [2209.00588](https://arxiv.org/abs/2209.00588) | Transformers Are Sample-Efficient World Models (Micheli et al.) | IRIS: autoregressive Transformer world model; 2 hours of game-play matches 50M frame methods | 2023 | `[downloaded]` |
| [1803.10122](https://arxiv.org/abs/1803.10122) | World Models (Ha & Schmidhuber) | VAE + MDN-RNN for learning environment dynamics in latent space; dream-based training | 2018 | `[in-kb]` |
| [2502.00021](https://arxiv.org/abs/2502.00021) | PixelBrax: Learning Control from Pixels End-to-End on GPU (2025) | Continuous control from pixels entirely in JAX; end-to-end differentiable | 2025 | `[downloaded]` |

## 5. RL Robotics Successes

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| [1910.07113](https://arxiv.org/abs/1910.07113) | Solving Rubik's Cube with a Robot Hand (Akkaya et al.) | Automatic domain randomization enables sim-to-real transfer for dexterous manipulation | 2019 | `[downloaded]` |
| [2010.11251](https://arxiv.org/abs/2010.11251) | Learning Quadrupedal Locomotion over Challenging Terrain (Science Robotics) | Teacher-student distillation enables blind quadruped locomotion over rough terrain | 2020 | `[downloaded]` |
| [2201.08117](https://arxiv.org/abs/2201.08117) | Learning Robust Perceptive Locomotion for Quadrupedal Robots in the Wild (Science Robotics) | Proprioceptive + exteroceptive RL policy traverses stairs, gaps, and obstacles outdoors | 2022 | `[needed]` |
| [2303.03381](https://arxiv.org/abs/2303.03381) | Real-World Humanoid Locomotion with RL (Science Robotics) | Zero-shot sim-to-real transfer for full-size humanoid walking in outdoor environments | 2024 | `[downloaded]` |
| Kaufmann et al. 2023 | Champion-Level Drone Racing Using Deep RL (Nature 620:982-987) | RL-trained drone beats human world champions in physical FPV racing | 2023 | `[downloaded]` |
| Degrave et al. 2022 | Magnetic Control of Tokamak Plasmas Through Deep RL (Nature 602:414-419) | RL controls plasma shape in real tokamak; handles multiple simultaneous constraints | 2022 | `[downloaded]` |
| Luo et al. 2025 | Precise and Dexterous Robotic Manipulation via Human-in-the-Loop RL (Science Robotics) | HIL-SERL: human corrections during RL training enable sub-millimeter precision manipulation | 2025 | `[needed]` |
| [1912.06680](https://arxiv.org/abs/1912.06680) | Dota 2 with Large Scale Deep RL (Berner et al.) | OpenAI Five: multi-agent RL at scale; beats world champion team in Dota 2 | 2019 | `[downloaded]` |
| Vinyals et al. 2019 | Grandmaster Level in StarCraft II Using Multi-Agent RL (Nature 575:350-354) | AlphaStar: league training + population-based self-play reaches Grandmaster in StarCraft II | 2019 | `[downloaded]` |
| [2408.03539](https://arxiv.org/abs/2408.03539) | Deep RL for Robotics: A Survey of Real-World Successes (Tang et al.) | Comprehensive survey of deployed RL systems; identifies common sim-to-real patterns | 2025 | `[downloaded]` |
| [1703.06907](https://arxiv.org/abs/1703.06907) | Domain Randomization for Transferring DNNs from Simulation to Real World (Tobin et al.) | Randomizing visual parameters in sim enables zero-shot real-world transfer | 2017 | `[downloaded]` |
| [1804.02717](https://arxiv.org/abs/1804.02717) | Sim-to-Real Transfer of Robotic Control with Dynamics Randomization (Peng et al.) | DeepMimic: dynamics randomization + reference motion enables physical robot imitation | 2018 | `[downloaded]` |
| [1808.00177](https://arxiv.org/abs/1808.00177) | Learning Dexterous In-Hand Manipulation (OpenAI) | PPO + domain randomization on Shadow Hand; precursor to Rubik's cube work | 2019 | `[downloaded]` |
| [2502.13187](https://arxiv.org/abs/2502.13187) | Survey of Sim-to-Real Transfer Methods in RL (2025) | Sim-to-real with foundation models survey | 2025 | `[downloaded]` |

## 6. MPC-RL Convergence

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| Gros & Zanon 2020 | Data-Driven Economic NMPC Using RL (IEEE TAC 65(2):636-648) | Parameterize MPC cost/constraints as RL policy; Q-learning updates MPC parameters | 2020 | `[needed]` |
| Zanon & Gros 2021 | Safe RL Using Robust MPC (IEEE TAC 66:3638-3652) | MPC-based policy class guarantees constraint satisfaction during RL exploration | 2021 | `[needed]` |
| Kordabad, Zanon & Gros 2024 | MPC-MDP Formal Equivalence (IEEE TAC 69(2):1149-1156) | Proves MPC policy is equivalent to an MDP policy under specific structural conditions | 2024 | `[needed]` |
| [2002.04523](https://arxiv.org/abs/2002.04523) | Objective Mismatch in Model-Based RL (L4DC, PMLR Vol 120) | Maximum likelihood model training misaligned with control performance; proposes alternatives | 2020 | `[downloaded]` |
| [2203.04955](https://arxiv.org/abs/2203.04955) | Temporal Difference Learning for Model Predictive Control (ICML) | TD-MPC: learned latent dynamics + MPPI planning + TD learning; sample-efficient continuous control | 2022 | `[downloaded]` |
| [2310.16828](https://arxiv.org/abs/2310.16828) | TD-MPC2: Scalable, Robust World Models for Continuous Control (ICLR) | Single 317M-param world model across 104 tasks; no task-specific tuning | 2024 | `[downloaded]` |
| [1810.13400](https://arxiv.org/abs/1810.13400) | Differentiable MPC for End-to-End Planning and Control (Amos et al.) | Backpropagation through MPC solver enables end-to-end learning of cost functions | 2018 | `[downloaded]` |
| [2306.09852](https://arxiv.org/abs/2306.09852) | Actor-Critic MPC (Romero et al.) | Augments MPC with learned value function as terminal cost; bridges optimality gap | 2023 | `[downloaded]` |
| [2312.15521](https://arxiv.org/abs/2312.15521) | BP-MPC: Optimizing Closed-Loop Performance Using BackPropagation (Zuliani et al.) | Differentiates through MPC rollout to optimize closed-loop cost over entire trajectory | 2023 | `[downloaded]` |
| [2510.06179](https://arxiv.org/abs/2510.06179) | GPU Differentiable MPC | GPU-accelerated differentiable MPC solver; enables batch optimization at scale | 2025 | `[downloaded]` |
| [2603.28243](https://arxiv.org/abs/2603.28243) | Cost-Matching MPC for Humanoids | Learns MPC cost from RL demonstrations; applies to humanoid locomotion | 2026 | `[downloaded]` |
| Wang et al. 2026 | Control-Oriented RL: A Survey (Wiley) | Survey of RL methods designed with control-theoretic structure and guarantees | 2026 | `[needed]` |

## 7. MPC Solvers

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| Verschueren et al. 2021 | acados: Modular Open-Source Framework for Fast Embedded Optimal Control (Mathematical Programming Computation) | Template-based code generation for real-time NMPC; microsecond solve times | 2021 | `[downloaded]` |
| Andersson et al. 2019 | CasADi: A Software Framework for Nonlinear Optimization and Optimal Control (Math. Prog. Comp. 11(1):1-36) | Algorithmic differentiation + symbolic framework; standard tool for NMPC formulation | 2019 | `[downloaded]` |
| Stellato et al. 2020 | OSQP: An Operator Splitting Solver for Quadratic Programs (Math. Prog. Comp. 12(4):637-672) | ADMM-based QP solver; robust to ill-conditioning; embeddable for real-time MPC | 2020 | `[downloaded]` |
| Frison & Diehl 2020 | HPIPM: A High-Performance QP Solver Framework for MPC (IFAC-PapersOnLine) | Exploits block-sparse structure of MPC QPs; outperforms general-purpose solvers | 2020 | `[downloaded]` |
| [2505.08238](https://arxiv.org/abs/2505.08238) | MPC-squared: Massively Parallel MPC (Wei et al.) | GPU-parallelized MPC with thousands of parallel solves; enables population-based MPC | 2025 | `[downloaded]` |

## 8. Decision-Aware Learning

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| [1712.01815](https://arxiv.org/abs/1712.01815) | Mastering Chess and Shogi by Self-Play with a General RL Algorithm (Silver et al.) | AlphaZero: MCTS + neural network generalizes across chess, shogi, and Go | 2017 | `[downloaded]` |
| [1911.08265](https://arxiv.org/abs/1911.08265) | Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model (Schrittwieser et al.) | MuZero: learns dynamics model without game rules; plans in latent space with MCTS | 2020 | `[downloaded]` |
| [2011.03506](https://arxiv.org/abs/2011.03506) | The Value Equivalence Principle for Model-Based RL (NeurIPS) | Model need only be value-equivalent, not observation-equivalent; formalizes decision-aware models | 2020 | `[downloaded]` |
| Farahmand 2017 | Value-Aware Loss Function for Model-Based RL (AISTATS) | Weight model loss by value relevance; model errors in high-value regions matter most | 2017 | `[downloaded]` |
| Farahmand 2018 | Iterative Value-Aware Model Learning (NeurIPS) | IterVAML: iteratively reweights model loss using current value function estimates | 2018 | `[downloaded]` |
| [2204.01464](https://arxiv.org/abs/2204.01464) | Value Gradient Weighted Model-Based RL (ICLR spotlight) | VaGraM: weights model gradients by value gradient magnitude; improves policy-relevant accuracy | 2022 | `[downloaded]` |
| [2505.22772](https://arxiv.org/abs/2505.22772) | (m,b)-VAML: Calibrated Value-Aware Model Learning (ICML) | Calibrates value-aware loss with bias-variance control; more stable than prior VAML methods | 2025 | `[downloaded]` |
| [2310.06253](https://arxiv.org/abs/2310.06253) | A Unified View on Solving Objective Mismatch in Model-Based RL (TMLR) | Unifies decision-aware model learning approaches under single theoretical framework | 2024 | `[downloaded]` |

## 9. Adaptive Control

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| Kalman 1960a | Contributions to the Theory of Optimal Control | LQR foundations: optimal linear state feedback for quadratic cost; Riccati equation solution | 1960 | `[downloaded]` |
| Kalman 1960b | A New Approach to Linear Filtering and Prediction Problems | Kalman filter: recursive optimal state estimation for linear Gaussian systems | 1960 | `[downloaded]` |
| Feldbaum 1960-61 | Dual Control Theory (Avtomatika i Telemekhanika) | Dual effect: optimal control must balance exploitation (control) and exploration (identification) | 1961 | `[needed]` |
| Bar-Shalom & Tse 1974 | Dual Effect, Certainty Equivalence, and Separation in Stochastic Control (IEEE TAC 19(5):494-500) | Formalizes when certainty equivalence fails; conditions for separation principle breakdown | 1974 | `[needed]` |
| [1806.09460](https://arxiv.org/abs/1806.09460) | A Tour of RL: The View from Continuous Control (Recht) | Bridges control theory and RL; shows classical results imply strong baselines for RL benchmarks | 2019 | `[downloaded]` |
| Heirung et al. 2017 | Dual Adaptive Model Predictive Control (Automatica 80:340-348) | Dual MPC that explicitly plans for information gain alongside regulation objective | 2017 | `[needed]` |
| Annaswamy 2023 | Adaptive Control and Intersections with RL (Annual Review of Control, Robotics, and Autonomous Systems 6:65-93) | Survey connecting classical adaptive control (MRAC, L1) to modern RL; identifies synergies and gaps | 2023 | `[needed]` |
| Parsi et al. 2023 | Dual Adaptive MPC Using Exact Set-Membership Reformulation (IFAC) | Set-membership uncertainty quantification for dual adaptive MPC; tractable reformulation | 2023 | `[needed]` |
| [1703.03400](https://arxiv.org/abs/1703.03400) | Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks (Finn et al.) | MAML: gradient-based meta-learning; few-shot adaptation connects to adaptive control | 2017 | `[downloaded]` |

## 10. SSM World Models

> All entries tagged `[also: post_transformers]` -- cross-reference with `~/Claude/post_transformers/references/paper_index.md`

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| [2410.08893](https://arxiv.org/abs/2410.08893) | Drama: Mamba-Enabled MBRL Is Sample and Parameter Efficient (Wang et al., ICLR) | Mamba world model matches DreamerV3 with 40% fewer parameters; SSM recurrence for latent dynamics | 2025 | `[downloaded]` `[also: post_transformers]` |
| [2403.04253](https://arxiv.org/abs/2403.04253) | Mastering Memory Tasks with World Models (R2I, ICLR) | Recurrent imagination with reverse imagination for credit assignment over long horizons | 2024 | `[downloaded]` `[also: post_transformers]` |
| [2307.02064](https://arxiv.org/abs/2307.02064) | Facing Off World Model Backbones: RNNs, Transformers, and S4 (NeurIPS) | S4WM: S4 world model competitive with GRU/Transformer on Atari; better long-term predictions | 2023 | `[downloaded]` `[also: post_transformers]` |
| [2312.06211](https://arxiv.org/abs/2312.06211) | Structured State-Space Models Are Deep Wiener Models (Bonassi et al.) | SSMs equivalent to Wiener models in systems identification; control-theoretic interpretation | 2023 | `[downloaded]` `[also: post_transformers]` |
| [2502.20168](https://arxiv.org/abs/2502.20168) | Accelerating MBRL with State-Space World Models (Krinner et al.) | SSM world models enable 10x faster imagination rollouts versus RNN-based Dreamer variants | 2025 | `[downloaded]` `[also: post_transformers]` |

## 11. Offline RL

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| [2005.01643](https://arxiv.org/abs/2005.01643) | Offline RL: Tutorial, Review, and Perspectives on Open Problems (Levine et al.) | Comprehensive tutorial on distributional shift, pessimism, and offline policy evaluation | 2020 | `[downloaded]` |
| [2006.04779](https://arxiv.org/abs/2006.04779) | Conservative Q-Learning for Offline RL (Kumar et al., NeurIPS) | CQL: lower-bounds Q-values on out-of-distribution actions; prevents overestimation without data | 2020 | `[downloaded]` |
| [2106.01345](https://arxiv.org/abs/2106.01345) | Decision Transformer: RL via Sequence Modeling (Chen et al.) | Casts RL as sequence prediction conditioned on desired return; no Bellman backup needed | 2021 | `[downloaded]` |
| [2110.06169](https://arxiv.org/abs/2110.06169) | Offline RL with Implicit Q-Learning (Kostrikov et al., ICLR) | IQL: avoids querying out-of-distribution actions entirely via expectile regression | 2022 | `[downloaded]` |

## 12. Representation Learning

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| [2004.04136](https://arxiv.org/abs/2004.04136) | CURL: Contrastive Unsupervised Representations for RL (ICML) | Contrastive learning on augmented observations yields sample-efficient visual RL | 2020 | `[downloaded]` |
| [2107.09645](https://arxiv.org/abs/2107.09645) | Mastering Visual Continuous Control: Improved Data-Augmented RL (Yarats et al.) | DrQ-v2: simple augmentation + DDPG achieves state-of-the-art visual control; no encoder pretraining | 2021 | `[downloaded]` |
| [2301.08243](https://arxiv.org/abs/2301.08243) | Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture (CVPR) | I-JEPA: predicts latent representations rather than pixels; avoids representation collapse | 2023 | `[downloaded]` |
| [2404.08471](https://arxiv.org/abs/2404.08471) | V-JEPA: Video Joint Embedding Predictive Architecture (Bardes et al.) | V-JEPA: self-supervised video representation via latent prediction; strong downstream transfer | 2024 | `[downloaded]` |
| [2506.09985](https://arxiv.org/abs/2506.09985) | V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction, and Planning (Assran et al.) | V-JEPA 2: unified video model for perception, prediction, and action; enables planning from video | 2025 | `[downloaded]` |
| LeCun 2022 | A Path Towards Autonomous Machine Intelligence (position paper) | JEPA architecture as foundation for world models; energy-based self-supervised learning paradigm | 2022 | `[needed]` |
| [1504.00702](https://arxiv.org/abs/1504.00702) | End-to-End Training of Deep Visuomotor Policies (Levine et al.) | GPS + CNN policy for real robotic manipulation from raw pixels; foundational visuomotor RL | 2016 | `[downloaded]` |

## 13. Safe RL + Control Theory

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| Doyle 1978 | Guaranteed Margins for LQG Regulators (IEEE TAC 23(4):756-757) | LQG has no guaranteed stability margins; motivates robust control (H-infinity) | 1978 | `[downloaded]` |
| Zames 1981 | Feedback and Optimal Sensitivity (IEEE TAC) | Original H-infinity formulation; sensitivity minimization as robust control criterion | 1981 | `[needed]` |
| Doyle, Glover, Khargonekar & Francis 1989 | State-Space Solutions to Standard H2 and H-infinity Control Problems (IEEE TAC) | DGKF: state-space solution to H-infinity control via two Riccati equations | 1989 | `[needed]` |
| [2004.07584](https://arxiv.org/abs/2004.07584) | RL for Safety-Critical Control Under Model Uncertainty Using CLF and CBF (Choi et al.) | Combines control Lyapunov functions and control barrier functions with model-free RL | 2020 | `[downloaded]` |
| [2205.10330](https://arxiv.org/abs/2205.10330) | A Review of Safe RL: Methods, Theory and Applications (Gu et al.) | Comprehensive taxonomy of safe RL: constrained MDPs, Lyapunov methods, barrier functions, shielding | 2024 | `[downloaded]` |
| [2508.09128](https://arxiv.org/abs/2508.09128) | Safe RL Survey 2025: Lyapunov and Barrier Functions | Survey of Lyapunov and barrier function methods for safety guarantees in RL | 2025 | `[downloaded]` |
| [2505.17342](https://arxiv.org/abs/2505.17342) | Safe RL + Constrained MDPs | Constrained MDP formulation for safe RL; Lagrangian and primal-dual approaches | 2025 | `[downloaded]` |
| Wang 2024 | Physics-Informed RL for Optimal Control of Nonlinear Systems (AIChE Journal) | Physics-informed neural network structure in RL for chemical process control | 2024 | `[needed]` |

## 14. Max-Entropy / KL-Regularized Control

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| Kappen 2005 | Path Integrals and Symmetry Breaking for Optimal Control Theory (J. Statistical Mechanics) | Path integral formulation makes nonlinear SOC tractable via free energy / KL minimization | 2005 | `[downloaded]` |
| Todorov 2007 | Linearly-Solvable Markov Decision Problems (NIPS) | KL-regularized control yields linearly-solvable MDPs; optimal policy in closed form via desirability | 2007 | `[downloaded]` |
| Rawlik et al. 2012 | On Stochastic Optimal Control and RL by Approximate Inference (RSS) | Casts SOC as approximate inference; message passing yields policy gradient and value function | 2012 | `[downloaded]` |
| [1805.00909](https://arxiv.org/abs/1805.00909) | RL and Control as Probabilistic Inference: Tutorial and Review (Levine) | Unifying tutorial: RL as inference in graphical model; connects entropy, KL, and optimal control | 2018 | `[downloaded]` |

## 15. Implementation and Reproducibility

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| [2005.12729](https://arxiv.org/abs/2005.12729) | Implementation Matters in Deep Policy Gradients: A Case Study on PPO and TRPO (ICLR) | Code-level choices (clipping, normalization) matter more than algorithm choice for PPO/TRPO | 2020 | `[downloaded]` |
| [1709.06560](https://arxiv.org/abs/1709.06560) | Deep RL That Matters (AAAI) | Hyperparameters, seeds, and codebases cause more variance than algorithm differences | 2018 | `[downloaded]` |
| Raffin et al. 2021 | Stable-Baselines3: Reliable RL Implementations (JMLR) | Reference implementation of PPO, SAC, TD3, DQN; reproducible baselines for benchmarking | 2021 | `[downloaded]` |
| Ernst et al. 2009 | RL vs MPC on Power Oscillation Damping (IEEE Trans SMC-B 39(2):517-529) | Direct comparison: RL competitive with MPC for power system stabilization; model-free advantage | 2009 | `[needed]` |
| [1910.12047](https://arxiv.org/abs/1910.12047) | DDPG vs MPC for Adaptive Cruise Control (Cai et al.) | Head-to-head comparison; MPC better with accurate model, DDPG better under model mismatch | 2019 | `[needed]` |

## E-A. Multi-Agent RL (Elective)

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| [2103.01955](https://arxiv.org/abs/2103.01955) | The Surprising Effectiveness of PPO in Cooperative Multi-Agent Games (Yu et al.) | MAPPO: simple PPO with parameter sharing matches specialized MARL algorithms on SMAC | 2022 | `[downloaded]` |
| [1803.11485](https://arxiv.org/abs/1803.11485) | QMIX: Monotonic Value Function Factorisation for Deep MARL (Rashid et al.) | QMIX: factorized Q-function with monotonicity constraint; SOTA on StarCraft micromanagement | 2018 | `[downloaded]` |
| [1706.02275](https://arxiv.org/abs/1706.02275) | Multi-Agent Actor-Critic for Mixed Cooperative-Competitive Environments (Lowe et al.) | MADDPG: centralized training + decentralized execution paradigm for multi-agent continuous control | 2017 | `[downloaded]` |
| [2006.07869](https://arxiv.org/abs/2006.07869) | Is Independent Learning All You Need in the StarCraft MARL Challenge? (de Witt et al.) | Independent PPO competitive with specialized MARL methods; questions need for complex architectures | 2020 | `[downloaded]` |

## E-C. Hierarchical RL (Elective)

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| [1609.05140](https://arxiv.org/abs/1609.05140) | The Option-Critic Architecture (Bacon et al.) | End-to-end learning of options (temporally extended actions) via policy gradient over option policies | 2017 | `[downloaded]` |
| [1805.08296](https://arxiv.org/abs/1805.08296) | Data-Efficient Hierarchical RL (Nachum et al.) | HIRO: off-policy correction for hierarchical goal-conditioned RL; enables reuse of experience | 2018 | `[downloaded]` |
| [1703.01161](https://arxiv.org/abs/1703.01161) | FeUdal Networks for Hierarchical RL (Vezhnevets et al.) | Manager-worker hierarchy with directional goals; transition policy gradient for multi-level learning | 2017 | `[downloaded]` |

## E-D. Sim-to-Real (Elective Supplement)

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| [1710.06537](https://arxiv.org/abs/1710.06537) | Sim-to-Real Robot Learning from Pixels with Progressive Nets (Rusu et al.) | Progressive neural networks transfer learned features from sim to real without catastrophic forgetting | 2017 | `[downloaded]` |
| [2009.05228](https://arxiv.org/abs/2009.05228) | Sim-to-Real Transfer in Deep RL for Robotics: a Survey (Zhao et al.) | Taxonomy: domain randomization, system identification, domain adaptation, curriculum transfer | 2020 | `[downloaded]` |
