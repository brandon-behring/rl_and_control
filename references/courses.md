# Online Courses and Lecture Series

Free and owned course resources for the RL + Control Theory curriculum.

**Last updated**: 2026-12-24

---

## RL Courses (free)

### David Silver -- UCL RL Course

| Field | Value |
|-------|-------|
| **Instructor** | David Silver |
| **Institution** | University College London |
| **URL** | http://www0.cs.ucl.ac.uk/staff/d.silver/web/Teaching.html |
| **Format** | 10 lectures, YouTube + slides |
| **Notes** | Classic introduction to RL by the lead researcher on AlphaGo. Covers MDPs, dynamic programming, model-free prediction/control, function approximation, policy gradient. Slightly dated but unmatched for building intuition. |

### CS 285: Deep Reinforcement Learning

| Field | Value |
|-------|-------|
| **Instructor** | Sergey Levine |
| **Institution** | UC Berkeley |
| **URL** | https://rail.eecs.berkeley.edu/deeprlcourse/ |
| **Format** | Full semester, YouTube lectures + slides + homework |
| **Notes** | Graduate-level deep RL. Model-free (policy gradient, actor-critic, Q-learning), model-based RL, exploration, offline RL, inverse RL. The most comprehensive free deep RL course available. |

### CS 234: Reinforcement Learning

| Field | Value |
|-------|-------|
| **Instructor** | Emma Brunskill |
| **Institution** | Stanford University |
| **URL** | https://web.stanford.edu/class/cs234/ |
| **Format** | Full semester, latest edition Winter 2026; assignments with starter code |
| **Notes** | Rigorous treatment with emphasis on exploration-exploitation, batch RL, and safety. Assignments available with starter code. Good complement to Levine (more theoretical). |

### DeepMind x UCL Lecture Series

| Field | Value |
|-------|-------|
| **Instructors** | Various (Hado van Hasselt, Diana Borsa, Matteo Hessel, et al.) |
| **Institution** | DeepMind / UCL |
| **URL** | YouTube (search "DeepMind x UCL RL Lecture Series") |
| **Format** | Lecture series, YouTube |
| **Notes** | Advanced RL topics from active DeepMind researchers. Covers distributional RL, multi-agent RL, model-based planning, and return decomposition. Good for after the basics. |

### Deep RL Bootcamp

| Field | Value |
|-------|-------|
| **Instructors** | Pieter Abbeel, Sergey Levine, et al. |
| **Institution** | UC Berkeley |
| **URL** | https://sites.google.com/view/deep-rl-bootcamp/lectures |
| **Format** | Intensive bootcamp, recorded lectures |
| **Notes** | Condensed coverage of core deep RL algorithms with lab sessions. Good for rapid onboarding before diving into papers. |

---

## Control Theory + Bridge Courses (free)

### 16-745: Optimal Control and Reinforcement Learning

| Field | Value |
|-------|-------|
| **Instructor** | Zachary Manchester (Spring 2025); Christopher Atkeson (Spring 2026, https://www.cs.cmu.edu/~cga/dynopt/) |
| **Institution** | Carnegie Mellon University |
| **URL** | https://optimalcontrol.ri.cmu.edu/ |
| **Format** | Full semester, lecture notes + assignments |
| **Notes** | THE bridge course between optimal control and RL. Covers trajectory optimization, LQR, iLQR, DDP, MPC, and then connects each to RL counterparts. Exactly the intellectual bridge this curriculum needs. |

### 6.8210: Underactuated Robotics

| Field | Value |
|-------|-------|
| **Instructor** | Russ Tedrake |
| **Institution** | MIT |
| **URL** | https://underactuated.csail.mit.edu/ |
| **Format** | Full semester, free textbook + YouTube + interactive notebooks |
| **Notes** | Dynamic programming, trajectory optimization, Lyapunov analysis, and LQR applied to real robotic systems (acrobots, quadrotors, walking). Free online textbook doubles as reference. Drake simulator for hands-on work. |

### Model Predictive Control

| Field | Value |
|-------|-------|
| **Institution** | ETH Zurich |
| **URL** | https://idsc.ethz.ch/education/lectures/model-predictive-control.html |
| **Format** | Lecture slides + exercises |
| **Notes** | Systematic treatment of MPC from the leading European control group. Covers stability, feasibility, and robust MPC. Complements Rawlings/Mayne/Diehl textbook. |

### Nonlinear Systems (MIT OCW video lectures)

| Field | Value |
|-------|-------|
| **Instructor** | Jean-Jacques Slotine |
| **Institution** | MIT |
| **URL** | https://web.mit.edu/nsl/www/videos/lectures.html |
| **Format** | Video lectures |
| **Notes** | Slotine's nonlinear control lectures. Covers Lyapunov theory, sliding mode, adaptive control with his characteristic geometric intuition. Companion to the Slotine/Li textbook. |

### MPC Tutorial Series

| Field | Value |
|-------|-------|
| **Instructor** | Aleksandar Haber |
| **URL** | https://aleksandarhaber.com/ |
| **Format** | 250+ free tutorials (blog + video) |
| **Notes** | Step-by-step MPC tutorials with Python/MATLAB code. Covers linear MPC, nonlinear MPC, Kalman filtering, and system identification. Practical complement to Rawlings textbook. |

### More open courses and textbooks

| Source | Latest edition | Use here |
|---|---|---|
| [CS 224R: Deep RL](https://cs224r.stanford.edu/) (Finn, Stanford) | Spring 2026 | Offline RL, goal-conditioned and multi-task RL |
| [AA 203: Optimal and Learning-Based Control](https://stanfordasl.github.io/aa203/sp2526/) (Pavone & Gammelli, Stanford) | Spring 2026 | Second bridge course beside 16-745 |
| [Dynamic Programming and Optimal Control](https://idsc.ethz.ch/education/lectures/optimal-control.html) (D'Andrea, ETH) | Autumn 2026 | DP from the control side, with Bertsekas's notation |
| [Optimal Control and Estimation](https://hankyang.seas.harvard.edu/OptimalControlEstimation/) and [Optimal Control and RL](https://hankyang.seas.harvard.edu/OptimalControlReinforcementLearning/) (Yang, Harvard) | 2023, 2025 | Two online books that cover both halves of this curriculum |
| [RL theory lecture notes](https://rltheory.github.io/) (Szepesvári) | current site | Approximate DP, planning and lower bounds |
| [Reinforcement Learning: Theory and Algorithms](https://rltheorybook.github.io/rltheorybook_ABJKS.pdf) (Agarwal, Brantley, Jiang, Kakade & Sun) | draft of 2026-06-27 | Sample complexity, policy-gradient theory |
| [Foundations of RL and Interactive Decision Making](https://arxiv.org/abs/2312.16730) (Foster & Rakhlin) | v3, 2026-12-04 | Exploration and decision-estimation theory |
| [Reinforcement Learning: An Overview](https://arxiv.org/abs/2412.05265) (Murphy) | v5, 2025-12-01 | Broad, current survey |
| [Control Systems and Reinforcement Learning](https://meyn.ece.ufl.edu/control-systems-and-reinforcement-learning/) (Meyn) | free draft, 2022 | Stochastic approximation and the ODE method |
| [Mathematical Foundations of RL](https://github.com/MathFoundationRL/Book-Mathematical-Foundation-of-Reinforcement-Learning) (Zhao) | 2025 | Slow, fully derived introduction |

---

## Already Owned (in ~/Claude/course_learning/)

### Manning Deep RL in Action

| Field | Value |
|-------|-------|
| **Format** | 12 modules |
| **Status** | Owned |
| **Notes** | Hands-on deep RL with PyTorch. DQN, policy gradient, actor-critic, multi-agent. |

### Manning Grokking Deep RL

| Field | Value |
|-------|-------|
| **Format** | 13 modules (M1--M13) |
| **Status** | Owned |
| **Notes** | Intuition-first approach to deep RL. Good for building understanding before diving into math. |

### Coursera RL Specialization

| Field | Value |
|-------|-------|
| **Format** | Full specialization (4 courses) |
| **Status** | Owned (completed) |
| **Notes** | MDPs, Bellman equations, TD learning, SARSA, policy gradient. Based on Sutton/Barto. Solid foundation. |

### Manning RLHF Book

| Field | Value |
|-------|-------|
| **Format** | Book |
| **Status** | Owned |
| **Notes** | RL from Human Feedback. Relevant to alignment and preference-based RL. |

### DLAI Fine-tuning & RL Intro

| Field | Value |
|-------|-------|
| **Format** | Short course |
| **Status** | Owned |
| **Notes** | DeepLearning.AI short course on fine-tuning with RL. Lightweight intro. |

---

## Implementation Resources (free)

### OpenAI Spinning Up

| Field | Value |
|-------|-------|
| **URL** | https://spinningup.openai.com/ |
| **Format** | Docs + implementations |
| **Notes** | Key concepts explained clearly, plus clean implementations of VPG, TRPO, PPO, DDPG, TD3, SAC. Best starting point for reading RL code. |

### CleanRL Documentation

| Field | Value |
|-------|-------|
| **URL** | https://docs.cleanrl.dev/ |
| **Format** | Docs + single-file implementations |
| **Notes** | Algorithm-by-algorithm documentation with single-file implementations. Each algorithm is one file with no abstraction layers. Best for understanding what each algorithm actually does. |

### Brax Colab Notebooks

| Field | Value |
|-------|-------|
| **URL** | https://github.com/google/brax |
| **Format** | Interactive Colab notebooks |
| **Notes** | JAX-based physics engine with built-in RL training. **Unmaintained since 2026-12-05**; the notebooks fail with JAX 0.10 or later. The MuJoCo MJX tutorial (https://github.com/google-deepmind/mujoco, `mjx/tutorial.ipynb`) replaces them for simulation only: its training sections call Brax PPO and fail in the same way, so run them with `jax<0.10`. |

### do-mpc Theory + Tutorials

| Field | Value |
|-------|-------|
| **URL** | https://www.do-mpc.com/en/latest/ |
| **Format** | Documentation + tutorial notebooks |
| **Notes** | MPC + MHE toolbox with excellent theory documentation. Built on CasADi. Step-by-step tutorials from CSTR to multi-stage robust MPC. |

### CasADi Tutorials

| Field | Value |
|-------|-------|
| **URL** | https://web.casadi.org/ |
| **Format** | Example packs + workshop materials |
| **Notes** | Symbolic framework for nonlinear optimization and optimal control. Example packs cover NLP, OCP, and direct collocation. Essential tool for any serious MPC work. |

### Rawlings MPCTools

| Field | Value |
|-------|-------|
| **URL** | https://sites.engineering.ucsb.edu/~jbraw/mpc/ |
| **Format** | CasADi companion code |
| **Notes** | CasADi-based companion code for the Rawlings/Mayne/Diehl MPC textbook. Examples for every chapter. |

### Ben Recht -- Argmin Blog

| Field | Value |
|-------|-------|
| **URL** | https://www.argmin.net/ |
| **Format** | Blog series |
| **Notes** | "An Outsider's Tour of Reinforcement Learning" series. Control theorist's perspective on RL. Essential reading for understanding where RL and control agree and disagree. Directly relevant to the bridge weeks. |
