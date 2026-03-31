# Roadmap: RL and Control Theory

From fundamentals to convergence. 28 weeks + 4 electives.

## Profile

Applied mathematician (PhD, dynamical systems, NJIT 2020) learning both RL and control theory
from fundamentals. Strong mathematical foundations: ODEs, linear algebra, optimization, probability,
dynamical systems. Domain-specific knowledge in both fields is treated as NEW, not review.

The mathematical background provides faster conceptual uptake — Bellman equations relate to
Hamilton-Jacobi-Bellman, policy gradients relate to sensitivity analysis, LQR is exact DP —
but the algorithms, engineering practices, and domain conventions must be learned from scratch.

## Time Budget

- **Fast track** (5-6 hrs/week): Python only, skip `[CTRL-JL]` and `[JAX]` exercises. ~140-170 hrs.
- **Full track** (7-10 hrs/week): All three languages. ~200-280 hrs.
- **Elapsed**: ~7 months at one-week-per-week cadence.

## Hardware

- **CPU**: 64-core AMD Threadripper 3990X (256GB RAM)
- **GPU**: RTX 2070S 8GB
- Weeks 1-5: No GPU needed (tabular, linear FA)
- Weeks 6-10: RTX 2070S sufficient (DQN on Atari, PPO/SAC on MuJoCo state-based)
- Weeks 11-18: Mostly CPU (control theory, CasADi, Julia)
- Weeks 19-28: RTX 2070S for most; pixel-based world models ideally want 24GB

## Companion Repo

post_transformers (`~/Claude/post_transformers/`) — SSM/Mamba curriculum.
Bridge point: Week 24 (SSM world models).

## Exercise Tags

- `[CORE]` — Essential (always do)
- `[CTRL]` — Control theory connection note (1-page written reflection)
- `[CTRL-JL]` — Julia control implementation
- `[JAX]` — JAX/Brax variant
- `[BRIDGE]` — Connects to post_transformers
- `[OPTIONAL]` — Heavy compute or niche

## Dual-Track Readings

- **Part I**: Sutton & Barto (S&B) for algorithms + Bertsekas "A Course in RL" (BRL) for math
- **Part II**: Astrom/Murray (W11-12) → Lewis/Vrabie/Syrmos (W13) → Rawlings/Mayne/Diehl (W15-16) → Astrom/Wittenmark (W17) → Doyle/Francis/Tannenbaum (W18)
- **Part III**: Bertsekas RL+OC Vol I + convergence papers

---

## Part I: RL Foundations (Weeks 1-10)

### Week 1: MDP Formalism and Dynamic Programming

**Goal**: Internalize the MDP tuple (S, A, P, R, gamma). Implement value iteration and policy iteration from scratch.

**Budget**: 6-8 hrs. GPU: None.

**Readings**: S&B Ch 3 (Finite MDPs) + Ch 4 (Dynamic Programming). BRL Ch 1.

**Exercises**:
1. `[CORE]` Implement value iteration on FrozenLake-v1 from scratch (no libraries). Plot V* heatmap.
2. `[CORE]` Implement policy iteration on FrozenLake-v1. Compare convergence speed to value iteration.
3. `[CORE]` Implement the Bellman optimality operator as a function. Verify it's a contraction: compute ||T^k V - V*|| for k=1..20.
4. `[CTRL]` Write note: "Bellman equations and Hamilton-Jacobi-Bellman — what's the same, what's different." The continuous-time limit of the Bellman equation is the HJB PDE.
5. `[OPTIONAL]` Read Puterman Ch 6 for the contraction mapping proof. Write the proof in your own notation.

**Code to read**: dennybritz/reinforcement-learning Ch 4 exercises.

---

### Week 2: Value Iteration and Policy Iteration (Deeper)

**Goal**: Understand convergence guarantees, explore gridworld variations, implement asynchronous DP.

**Budget**: 5-7 hrs. GPU: None.

**Readings**: S&B Ch 4.5-4.7 (async DP, efficiency). BRL Ch 1.3.

**Exercises**:
1. `[CORE]` Implement value iteration on a custom gridworld with stochastic transitions.
2. `[CORE]` Implement Gauss-Seidel (in-place) value iteration. Measure speedup vs synchronous.
3. `[CORE]` Implement prioritized sweeping. Compare convergence on larger gridworld (20x20).
4. `[CTRL]` Write note: "DP algorithms as fixed-point iterations." Connect to Banach fixed-point theorem.
5. `[OPTIONAL]` Implement the LP formulation of MDPs (scipy.optimize.linprog). Compare to value iteration.

---

### Week 3: Monte Carlo Methods

**Goal**: Learn prediction and control without a model. First-visit vs every-visit, on-policy vs off-policy.

**Budget**: 5-7 hrs. GPU: None.

**Readings**: S&B Ch 5 (Monte Carlo Methods). BRL Ch 2.1.

**Exercises**:
1. `[CORE]` Implement first-visit MC prediction on Blackjack-v1. Plot the value function surface.
2. `[CORE]` Implement MC control with epsilon-greedy (on-policy, first-visit). Solve Blackjack.
3. `[CORE]` Implement off-policy MC with importance sampling. Demonstrate high variance on a simple example.
4. `[CTRL]` Write note: "Monte Carlo estimation as quadrature." Connect MC sampling to numerical integration.
5. `[OPTIONAL]` Implement weighted importance sampling. Compare variance to ordinary IS.

---

### Week 4: TD Learning, SARSA, Q-Learning

**Goal**: Master temporal difference methods. Understand the bootstrap idea.

**Budget**: 6-8 hrs. GPU: None.

**Readings**: S&B Ch 6 (TD Learning) + Ch 7.1-7.3 (n-step). BRL Ch 2.2-2.3.

**Exercises**:
1. `[CORE]` Implement TD(0) prediction on RandomWalk. Compare to MC: plot learning curves.
2. `[CORE]` Implement SARSA on CliffWalking-v0. Visualize the safe (long) path it learns.
3. `[CORE]` Implement Q-learning on CliffWalking-v0. Visualize the optimal (cliff-edge) path.
4. `[CORE]` Run SARSA vs Q-learning head-to-head on CliffWalking. Plot reward curves, explain difference.
5. `[CTRL]` Write note: "TD updates as Euler-method Bellman iteration." TD(0) delta = r + gamma*V(s') - V(s) is a stochastic forward-Euler step for the Bellman fixed-point equation.
6. `[OPTIONAL]` Implement n-step TD. Sweep n={1,2,4,8,16} on RandomWalk, reproduce S&B Fig 7.2.

---

### Week 5: Function Approximation and the Deadly Triad

**Goal**: Transition from tabular to function approximation. Understand why FA + bootstrapping + off-policy can diverge.

**Budget**: 5-7 hrs. GPU: Minimal.

**Readings**: S&B Ch 9 (On-policy prediction with FA) + Ch 11.1-11.3 (deadly triad). BRL Ch 3.

**Exercises**:
1. `[CORE]` Implement semi-gradient TD(0) with tile coding on MountainCar-v0.
2. `[CORE]` Implement Baird's counterexample (S&B Example 11.1). Demonstrate divergence.
3. `[CORE]` Show that the same algorithm with on-policy sampling converges. Plot both curves.
4. `[CTRL]` Write note: "The deadly triad has no control theory analog." FA introduces a fundamentally new failure mode.
5. `[OPTIONAL]` Implement LSTD (Least-Squares TD). Compare sample efficiency to semi-gradient TD.

---

### Week 6: DQN Family

**Goal**: Implement DQN from scratch. Understand experience replay, target networks, key improvements.

**Budget**: 7-10 hrs. GPU: RTX 2070S (Atari fits in 2-4 GB).

**Readings**: Mnih et al. 2015 (DQN), van Hasselt 2016 (Double DQN), Wang 2016 (Dueling). S&B Ch 16.5.

**Exercises**:
1. `[CORE]` Implement DQN from scratch on CartPole-v1. Include replay buffer and target network.
2. `[CORE]` Train DQN on Atari Pong (standard preprocessing: frame stacking, grayscale, 84x84).
3. `[CORE]` Implement Double DQN. Measure overestimation bias: plot max Q-values for DQN vs Double DQN.
4. `[CORE]` Implement Dueling DQN architecture. Compare on CartPole.
5. `[CTRL]` Write note: "Experience replay as batch data processing." Replay buffers serve a decorrelation purpose similar to batch measurements in Kalman smoothing.
6. `[JAX]` Re-implement DQN in JAX. Compare training speed to PyTorch on CartPole.

**Code to read**: CleanRL dqn.py, dqn_atari.py.

---

### Week 7: Policy Gradient Foundations

**Goal**: Understand the policy gradient theorem. Implement REINFORCE with and without baselines.

**Budget**: 6-8 hrs. GPU: Minimal.

**Readings**: Williams 1992 (REINFORCE), Sutton et al. 2000 (PG theorem). S&B Ch 13. BRL Ch 5.

**Exercises**:
1. `[CORE]` Implement REINFORCE on CartPole-v1. No baseline. Plot the high-variance learning curve.
2. `[CORE]` Add a state-value baseline. Show variance reduction (overlay curves).
3. `[CORE]` Implement REINFORCE with entropy bonus. Prevent premature collapse to deterministic policy.
4. `[CTRL]` Write note: "Policy gradients as Monte Carlo sensitivity analysis." The score function grad_theta log pi(a|s) is the same score function from maximum likelihood estimation.
5. `[JAX]` Implement REINFORCE in JAX with jax.grad for automatic differentiation.

**Code to read**: CleanRL vpg.py, Spinning Up VPG.

---

### Week 8: Actor-Critic, GAE, PPO, TRPO

**Goal**: Master the modern policy optimization stack. PPO is the workhorse.

**Budget**: 8-10 hrs. GPU: RTX 2070S.

**Readings**: Schulman 2016 (GAE), Schulman 2015 (TRPO), Schulman 2017 (PPO). Engstrom 2020 (implementation matters).

**Exercises**:
1. `[CORE]` Implement A2C on CartPole. Shared feature network, separate policy/value heads.
2. `[CORE]` Implement GAE. Sweep lambda={0, 0.5, 0.9, 0.95, 1.0}. Plot bias-variance tradeoff.
3. `[CORE]` Implement PPO (clipped surrogate) on HalfCheetah-v4 (MuJoCo). Follow Engstrom implementation details.
4. `[CORE]` Read TRPO paper. Write 1-page summary: "Why PPO replaced TRPO in practice."
5. `[CTRL]` Write note: "Trust regions as step-size control." Trust regions are a classical optimization technique (Nocedal & Wright). TRPO applies this to policy space.
6. `[JAX]` Train PPO on a Brax environment (HalfCheetah). Compare wall-clock time to MuJoCo PyTorch.
7. `[OPTIONAL]` Implement PPO with multiple parallel environments (vectorized). Measure throughput.

**Code to read**: CleanRL ppo.py, ppo_continuous_action.py.

---

### Week 9: Off-Policy Continuous Control (DDPG, TD3, SAC)

**Goal**: Master off-policy algorithms for continuous action spaces. SAC is the state of the art.

**Budget**: 7-10 hrs. GPU: RTX 2070S.

**Readings**: Lillicrap 2016 (DDPG), Fujimoto 2018 (TD3), Haarnoja 2018a/b (SAC). Todorov 2007 (linearly solvable MDPs).

**Exercises**:
1. `[CORE]` Implement DDPG on Pendulum-v1. Observe instability. Document failure modes.
2. `[CORE]` Implement TD3 (twin critics, delayed policy update, target noise). Compare stability to DDPG.
3. `[CORE]` Implement SAC with automatic temperature tuning. Train on HalfCheetah-v4.
4. `[CORE]` Head-to-head: DDPG vs TD3 vs SAC on Pendulum and HalfCheetah. Plot reward curves (5 seeds).
5. `[CTRL]` Write note: "Maximum entropy RL and KL-regularized optimal control." SAC maximizes reward + entropy. Todorov (2007) showed this makes the Bellman equation linear.
6. `[JAX]` Implement SAC in JAX using JaxRL as reference.

**Code to read**: CleanRL sac.py, td3.py; JaxRL SAC.

---

### Week 10: RL Robotics Survey (Reading Week)

**Goal**: Survey where model-free RL has achieved real-world deployment.

**Budget**: 5-7 hrs. GPU: None.

**Readings**: Tang et al. 2025 (survey), Lee 2020, Miki 2022, Radosavovic 2024, Kaufmann 2023, Degrave 2022, Akkaya 2019, HIL-SERL 2025.

**Exercises**:
1. `[CORE]` Read all papers. Write 3-page synthesis: "Where model-free RL has definitively beaten MPC, and why."
2. `[CORE]` Create table: Task | DoF | RL Algorithm | Sim Platform | Key Innovation | Year | MPC Feasible?
3. `[CTRL]` Write note: "The computational arithmetic." RL inference ~0.1-1ms vs MPC solve ~1-100ms. Gap grows super-linearly with dimensionality.
4. `[OPTIONAL]` Run a pre-trained RL policy from SB3-Zoo on MuJoCo HalfCheetah. Observe behavior.

---

## Part II: Control Theory Foundations (Weeks 11-18)

### Week 11: State-Space Models and Transfer Functions

**Goal**: Learn the state-space representation (dx/dt = Ax + Bu, y = Cx + Du) and its frequency-domain dual.

**Budget**: 6-8 hrs. GPU: None.

**Readings**: Astrom/Murray Ch 2-3 (System modeling, I/O) + Ch 8 (State space). Hespanha LQR notes Sec 1-2.

**Exercises**:
1. `[CORE]` Implement a mass-spring-damper in state-space form. Simulate with scipy.integrate.odeint.
2. `[CORE]` Compute and plot the transfer function G(s). Verify with scipy.signal.
3. `[CORE]` Plot Bode magnitude and phase diagrams. Identify resonance peak.
4. `[CTRL-JL]` Implement using ControlSystems.jl in Julia: ss(), tf(), bode().
5. `[CTRL]` Write note: "State-space models everywhere." Same (A,B,C,D) structure in SSMs, Kalman filters, and control.
6. `[OPTIONAL]` Plot Nyquist diagram. Determine stability using Nyquist criterion.

---

### Week 12: Stability, Controllability, Observability

**Goal**: Learn Lyapunov stability, controllability/observability rank conditions, and implications.

**Budget**: 6-8 hrs. GPU: None.

**Readings**: Astrom/Murray Ch 4-5. Sontag Ch 3-4 (Lyapunov, controllability). Chen Ch 5-6.

**Exercises**:
1. `[CORE]` Compute eigenvalues of A for mass-spring-damper. Classify stability for different damping ratios.
2. `[CORE]` Implement Lyapunov's indirect method: linearize at equilibrium, check eigenvalues.
3. `[CORE]` Compute controllability matrix C = [B, AB, A^2B, ...] and observability matrix O. Check rank.
4. `[CORE]` Construct a system that is NOT controllable. Show physically what this means.
5. `[CTRL-JL]` Use ControlSystems.jl: ctrb(), obsv(), isstable(). Verify against manual computation.
6. `[CTRL]` Write note: "Controllability in RL terms." Controllability = can the agent reach the state? The Gramian measures effort.

---

### Week 13: LQR/LQG — The Exact DP-Control Meeting Point

**Goal**: LQR is the ONE problem where DP, optimal control, and RL all give the same answer. Master it.

**Budget**: 7-10 hrs. GPU: None.

**Readings**: Lewis/Vrabie/Syrmos Ch 3-4 (LQR, LQG). Hespanha LQR notes. Kirk Ch 4. Recht 2019.

**Exercises**:
1. `[CORE]` Derive discrete-time LQR via the Riccati equation. Implement: solve DARE, compute K.
2. `[CORE]` Implement continuous-time LQR via scipy.linalg.solve_continuous_are. Apply to inverted pendulum.
3. `[CORE]` Implement Kalman filter for noisy measurements. Combine with LQR to get LQG.
4. `[CORE]` Reproduce Doyle 1978: LQG has NO guaranteed stability margins. Break LQG by perturbing the plant.
5. `[CTRL-JL]` Implement LQR in Julia: lqr(). Compare to manual Riccati solve.
6. `[CTRL]` Write note: "LQR as Rosetta Stone." Riccati = Bellman for linear-quadratic. K = optimal policy. V(x) = x'Px = value function.
7. `[OPTIONAL]` Model-free LQR using REINFORCE on a linear system. Compare sample complexity to direct Riccati solve (Recht 2019 Fig 1).

---

### Week 14: Nonlinear Control

**Goal**: Learn feedback linearization, sliding mode, and Lyapunov-based design.

**Budget**: 7-10 hrs. GPU: None.

**Readings**: Khalil Ch 12-14. Slotine/Li Ch 6-9.

**Exercises**:
1. `[CORE]` Implement input-output feedback linearization for single-link robot arm.
2. `[CORE]` Implement sliding mode control. Observe chattering. Add boundary layer to reduce it.
3. `[CORE]` Design a Lyapunov-based controller: choose V(x), compute u such that dV/dt < 0.
4. `[CTRL-JL]` All three controllers in Julia with DifferentialEquations.jl for simulation.
5. `[CTRL]` Write note: "Nonlinear control vs deep RL." When would you choose each?
6. `[OPTIONAL]` Implement backstepping for a 2nd-order system.

---

### Week 15: MPC Fundamentals

**Goal**: Understand MPC as constrained finite-horizon DP. Implement linear MPC with CasADi.

**Budget**: 7-10 hrs. GPU: None (CPU).

**Readings**: Rawlings/Mayne/Diehl Ch 1-2. Mayne et al. 2000 (foundational paper). do-mpc getting started.

**Exercises**:
1. `[CORE]` Implement linear MPC for double integrator using CasADi. Add state and input constraints.
2. `[CORE]` Sweep prediction horizon N={5,10,20,50}. Plot performance vs solve time.
3. `[CORE]` Add terminal cost (Riccati weight from LQR). Show it improves stability for short horizons.
4. `[CORE]` MPC on inverted pendulum. Compare to LQR: when do constraints matter?
5. `[CTRL-JL]` Implement linear MPC in Julia using JuMP.jl + OSQP.
6. `[CTRL]` Write note: "MPC as receding-horizon DP." Terminal cost approximates value function beyond the horizon.
7. `[OPTIONAL]` Use do-mpc for the same problem. Compare convenience to raw CasADi.

**Code to read**: do-mpc tutorials, Rawlings MPCTools.

---

### Week 16: Nonlinear MPC and Economic MPC

**Goal**: Extend MPC to nonlinear systems. Understand economic MPC.

**Budget**: 7-10 hrs. GPU: None (CPU).

**Readings**: Rawlings/Mayne/Diehl Ch 3-4. Gruene 2013 (economic MPC).

**Exercises**:
1. `[CORE]` Implement nonlinear MPC for CSTR (continuous stirred-tank reactor) using CasADi + IPOPT.
2. `[CORE]` Implement economic MPC: optimize a profit objective instead of tracking a setpoint.
3. `[CORE]` Compare tracking vs economic MPC on the same system.
4. `[CTRL]` Write note: "Economic MPC IS RL's cumulative reward." Tracking MPC minimizes deviation; economic MPC maximizes a general objective — structurally identical to RL.
5. `[CTRL-JL]` Nonlinear MPC in Julia using JuMP.jl + Ipopt.jl.
6. `[OPTIONAL]` Profile MPC solve times vs system dimension for n_x = {2,4,8,16,32}.

---

### Week 17: Adaptive Control

**Goal**: Learn MRAC and self-tuning regulators. Feldbaum's dual control as ancestor of exploration-exploitation.

**Budget**: 6-8 hrs. GPU: None.

**Readings**: Astrom/Wittenmark Ch 1-5. Annaswamy 2023. Ioannou/Sun Ch 1-4. Feldbaum 1960 + Bar-Shalom/Tse 1974.

**Exercises**:
1. `[CORE]` Implement MRAC for a first-order system. Plot how parameters adapt.
2. `[CORE]` Implement a self-tuning regulator: online system ID + LQR/pole placement update.
3. `[CORE]` Read Annaswamy 2023. Write 2-page summary: "Adaptive control and RL — same, different."
4. `[CTRL]` Write note: "Feldbaum's dual control as principled exploration." Dual control = nominal + caution + probing. More principled than epsilon-greedy.
5. `[CTRL-JL]` MRAC in Julia with DifferentialEquations.jl (continuous-time version).
6. `[OPTIONAL]` Implement dual adaptive MPC (Heirung et al. 2017). Show probing behavior.

---

### Week 18: Robust Control Essentials

**Goal**: Understand uncertainty modeling, H-infinity, and why robustness matters for learned controllers.

**Budget**: 5-7 hrs. GPU: None.

**Readings**: Doyle/Francis/Tannenbaum Ch 1-4. Dullerud/Paganini (already owned) Ch 1-3.

**Exercises**:
1. `[CORE]` Compute sensitivity S(s) and complementary sensitivity T(s). Plot Bode diagrams.
2. `[CORE]` Demonstrate S+T=I constraint and implications.
3. `[CORE]` Implement H-infinity controller synthesis. Compare to LQR.
4. `[CTRL]` Write note: "Robustness as the missing piece in RL." H-infinity provides worst-case framework. Connection to robust RL.
5. `[OPTIONAL]` Read Doyle 1978 (1-page paper). Note on why LQG failed and H-infinity fixed it.

---

## Part III: Convergence (Weeks 19-28) — Lighter Detail

These weeks cover active research. Readings and exercises refined as the field evolves.

### Week 19: The DP Unification (Bertsekas's Thesis)

**Goal**: Study Bertsekas's argument that MPC and RL share a common DP ancestor.

**Budget**: 7-10 hrs. GPU: Minimal.

**Readings**: Bertsekas RL+OC Vol I Ch 1-3. Bertsekas 2024 IFAC. BRL Ch 6-7.

**Exercises**:
1. `[CORE]` Implement one-step lookahead with approximate value function on continuous control.
2. `[CORE]` Write synthesis: "The DP unification — formally correct but practically incomplete."
3. `[CTRL]` Write note: "HJB as continuous-time Bellman." Derive HJB from Bellman via delta_t -> 0.

---

### Week 20: Gros-Zanon — RL-Tuned MPC with Wrong Models

**Goal**: Implement the result that MPC with wrong model + RL cost tuning = optimal.

**Budget**: 7-10 hrs. GPU: Minimal.

**Readings**: Gros/Zanon 2020, Zanon/Gros 2021, Lambert 2020.

**Exercises**:
1. `[CORE]` MPC with deliberately wrong dynamics model. Show suboptimal performance.
2. `[CORE]` Add RL cost-function tuning. Show performance recovery.
3. `[CTRL]` Write note: "Model accuracy is sufficient but not necessary."

---

### Week 21: Model-Based RL (Dyna, MBPO, PETS)

**Goal**: Learn to use learned dynamics models for planning in RL.

**Budget**: 6-8 hrs. GPU: RTX 2070S.

**Readings**: Sutton 1991, Janner 2019, Chua 2018.

**Exercises**:
1. `[CORE]` Implement Dyna-Q: Q-learning + simulated experience from learned model.
2. `[CORE]` Implement PETS (probabilistic ensemble) on simple continuous control.
3. `[CTRL]` Write note: "Model-based RL IS adaptive control."

---

### Week 22: World Models and Decision-Aware Learning

**Goal**: Understand DreamerV3, MuZero, and decision-aware model learning.

**Budget**: 8-10 hrs. GPU: RTX 2070S (state-based Dreamer; MuZero on board games).

**Readings**: Hafner 2023, Schrittwieser 2020, Grimm 2020, Farahmand 2017/2018, Voelcker 2022.

**Exercises**:
1. `[CORE]` Implement simplified RSSM for a simple environment.
2. `[CORE]` Implement value-aware model learning loss. Compare to MSE.
3. `[CTRL]` Write note: "Decision-aware = models for decisions, not predictions."

---

### Week 23: TD-MPC and Differentiable MPC

**Goal**: TD-MPC line and differentiable MPC as a policy class.

**Budget**: 7-10 hrs. GPU: RTX 2070S.

**Readings**: Hansen 2022, Hansen 2024, Amos 2018.

**Exercises**:
1. `[CORE]` Study TD-MPC architecture. Summarize TOLD (Task-Oriented Latent Dynamics).
2. `[CORE]` Implement differentiable MPC (backpropagate through QP solve).
3. `[CTRL]` Write note: "TD-MPC is Bertsekas's Newton step made concrete."

---

### Week 24: SSM World Models — Bridge to post_transformers

**Goal**: Connect SSM theory from post_transformers to world modeling for control.

**Budget**: 7-10 hrs. GPU: RTX 2070S.

**Readings**: Wang 2025 (Drama), Samsami 2024 (R2I), Deng 2023 (S4WM), Bonassi 2023.

**Exercises**:
1. `[CORE]` Read all papers. Write synthesis: "SSMs as world model backbones."
2. `[BRIDGE]` Cross-reference post_transformers evidence matrix SSM operator properties.
3. `[CTRL]` Write note: "SSM world models are linear-time state observers."

---

### Week 25: Offline RL + Safe RL + Control-Theoretic Safety

**Goal**: Offline RL and safety through control-theoretic lenses.

**Budget**: 6-8 hrs. GPU: RTX 2070S.

**Readings**: Levine 2020, Kumar 2020, Chen 2021, Choi 2020 (CLF+CBF).

**Exercises**:
1. `[CORE]` Implement behavioral cloning on D4RL dataset.
2. `[CORE]` Read CLF+CBF paper. Write note on control-theoretic safety certificates.
3. `[CTRL]` Write note: "Constrained MDPs and constrained MPC — same optimization problem?"

---

### Week 26: Representation Learning, JEPA, Computational Arithmetic

**Goal**: Shared bottleneck (representation) and the RL-vs-MPC computational comparison.

**Budget**: 5-7 hrs. GPU: RTX 2070S.

**Readings**: Laskin 2020, Yarats 2021, LeCun 2022, Bardes 2024.

**Exercises**:
1. `[CORE]` Benchmark: RL inference time vs MPC solve time on 3 problems.
2. `[CORE]` Read LeCun 2022. Write note: "JEPA as latent-space MPC."
3. `[CTRL]` Write note: "Representation learning = learning the state-space realization."

---

### Week 27: Capstone Project

**Goal**: Apply convergence insights to a concrete project.

**Budget**: 14-20 hrs. GPU: Depends on project.

Choose from `notes/project_ideas.md`:
1. Gros-Zanon Demonstrator
2. SSM World Model for Control
3. Decision-Aware Model Benchmark
4. Adaptive Control vs RL Showdown

---

### Week 28: Research Directions and Critical Assessment

**Goal**: Synthesis document and personal research direction identification.

**Budget**: 5-7 hrs. GPU: None.

**Exercises**:
1. `[CORE]` Write 5-page synthesis: "The convergence is real and favors neither side."
2. `[CORE]` Identify 2-3 personal research directions.
3. `[CTRL]` Update phd_transfer_assessment.md with final reflections.

---

## Elective Modules

### E-A: Multi-Agent RL (MARL)
**Prereq**: W8. MAPPO, QMIX, connection to distributed MPC and game theory.

### E-B: Safe RL and Constrained MDPs
**Prereq**: W15. CPO, Lagrangian methods, constrained MPC connection.

### E-C: Hierarchical RL
**Prereq**: W8. Option-critic, HIRO, connection to hierarchical MPC.

### E-D: Large-Scale Sim-to-Real (needs RTX 3090)
**Prereq**: W25. Full Brax humanoid training, domain randomization analysis.
