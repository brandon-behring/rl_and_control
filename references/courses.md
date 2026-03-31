# Online Courses and Lecture Series

Free and owned course resources for the RL + Control Theory curriculum.

**Last updated**: 2026-03-31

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
| **Format** | Full semester, YouTube (Winter 2019) + assignments |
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
| **Instructor** | Zachary Manchester |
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
| **Notes** | JAX-based physics engine with built-in RL training. Interactive notebooks for PPO, SAC, ARS on simulated robotics tasks. Hardware-accelerated environments. |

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
