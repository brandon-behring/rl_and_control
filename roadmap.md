# Roadmap: RL and Control Theory

This is the canonical learning syllabus for `rl_and_control`: a 28-week path from
finite Markov decision processes to modern MPC/RL hybrids, with dynamic
programming as the through-line.

The guide is an authored technical book in the style of `post_transformers`:
narrative chapters, evidence-backed claims, companion code, and synthesis notes.
This file is not a project backlog.

## Plan vs Reality

This file is the canonical *plan*; it changes rarely. Reality lives elsewhere:

- `docs/STATUS.md` — mechanical per-chapter snapshot (auto-generated; never
  hand-edit).
- `docs/CURRENT_STATUS.md` — canonical narrative status: verified baseline,
  track state, working rules.
- `audits/` — the current canonical audit is the truth source when this file
  and the repo disagree.

If a week below claims an artifact that does not exist yet, the claim is
*scheduled*, not done; Track 2 below says when.

## Thesis

Reinforcement learning and control theory meet most cleanly through dynamic
programming. The same pressure appears repeatedly:

- Bellman operators explain tabular RL, approximate DP, and rollout.
- Hamilton-Jacobi-Bellman is the continuous-time limit of Bellman reasoning.
- LQR is the exact point where Riccati equations, Bellman equations, and optimal
  feedback coincide.
- MPC is online approximate dynamic programming implemented through numerical
  optimization.
- Model-based RL, TD-MPC, decision-aware learning, and safe RL revisit the same
  tradeoff: model, value, planner, policy, and guarantees.

The guide should make that continuity visible without flattening the differences
between communities. RL brings sampling, function approximation, benchmarks, and
scale. Control brings stability, robustness, constraints, and state estimation.
The point is to learn both vocabularies well enough to see where they genuinely
converge.

## Reader Profile

Primary reader: future Brandon.

Assumed background: applied mathematics PhD, dynamical systems, ODEs, linear
algebra, optimization, probability, numerical methods. That background helps
with Bellman equations, fixed-point iterations, Riccati equations, Lyapunov
functions, and HJB limits, but RL/control domain conventions are treated as new
material rather than review.

Secondary readers: future agents and collaborators who need a grounded map of
the repository. The syllabus should therefore name the evidence trail for each
claim: readings, dossiers, experiment paths, and synthesis notes.

## Execution Model: Three Tracks

Work proceeds on three concurrent tracks. **Full track**: 7-10 hours/week
(~200-280 hours total) runs all three. **Fast track**: 5-6 hours/week
(~140-170 hours) runs Track 1 Python-only and defers Track 2 entirely.
Elapsed cadence: about 7 months at one week per week (the original plan from
2026-03-31; the spine paused after W15, and cadence is under re-scope as of 2026-12-05).

### Track 1 — Chapter spine (W15 → W28)

One chapter per elapsed week, in syllabus order, per the Weekly Chapter
Contract. The spine never blocks on Track 2.

### Track 2 — Companion backfill (JAX + Julia)

The three-language commitment stands, scheduled honestly. Language roles per
part:

| Part | Python | JAX | Julia |
|---|---|---|---|
| I (W1-10) | primary (done) | backfill B2/B4 | not scheduled |
| II (W11-18) | parity reference (W11-14 done) | — | primary: native W15-18, backfill B1/B3 |
| III (W19-28) | primary | primary W21-24 (Brax/PureJaxRL/diff-MPC) | W25 safety filters (optional) |

Backfill units, in order, each paired with a Track 1 week so neither track
stalls the other:

| Unit | Scope | Why this order | Paired with |
|---|---|---|---|
| B1 | Julia W12-13 (Gramians, Lyapunov, LQR/Riccati) | W15-16 MPC is authored Julia-first and needs the Julia control base; W11 exemplar landed 2026-06-11 | W15 |
| B2 | JAX W7 + W9 (REINFORCE via `jax.grad`; SAC on Brax) | gateway to all of W21+ and capstone options O1-O3 | W16-17 |
| B3 | Julia W14 (pendulum, DifferentialEquations.jl phase portraits) | completes Part II Julia | W18 |
| B4 | JAX W5 + W8 (linear FA/LSTD; minimal PPO, PureJaxRL port-credit) | rounds out deep-RL-in-JAX before W21 | W19-20 |
| B5 | JAX W1-4, W6 (tabular, DQN) | low marginal value — W1 exemplar exists; PyTorch covers the rest | deferred — see Deferred Work |

Exemplars setting the pattern (landed 2026-06-11): `experiments/jax/week01/`
(value-iteration parity vs the NumPy reference, < 1e-9) and
`experiments/julia/week11/` (ControlSystems.jl pinning the same literal
constants as the Python suite). Every backfill companion meets the STYLE.md §8
testing bar. Julia W1-10 is out of scope (Julia is the control language), and
B5 remains deferred unless a specific Part III chapter proves otherwise.

### Track 3 — Capstone pilot (gated at W19)

See the Capstone Gate section below. Until the gate: no capstone code, only
the dependency matrix in `notes/curriculum_design.md` §2.

## Hardware

- CPU: 64-core AMD Threadripper 3990X, 128 GB RAM.
- GPU: RTX 2070S 8 GB.
- Weeks 1-5: no GPU required.
- Weeks 6-10: GPU helpful for DQN/Atari and continuous-control baselines.
- Weeks 11-18: mostly CPU, Julia, CasADi, and control tooling.
- Weeks 19-28: RTX 2070S is enough for state-based work; pixel world models and
  large sim-to-real are deferred until 24 GB GPU hardware is available (tracked
  in `docs/plans/active/DEFERRED_IDEAS.md`).

## Publishing Direction

The public surface is the Astro/MDX academic book at `guides/web/`
(book-scaffold-astro, academic profile); the legacy LaTeX tree is archived at
`guides/chapters-latex-archive/` (notation reference only). `make check` is the
content gate; deploy to Cloudflare Workers was activated 2026-06-11
(`.github/workflows/deploy.yml`, reusable `deploy-workflows@v2.0.2`), publishing to
`rl-and-control-guide.brandon-behring.dev` behind a site-wide pre-release
banner. The authored chapters (W1-15 as of 2026-12-05) are public drafts; later
weeks publish as they land.

## Repository Contract

- `roadmap.md`: learning syllabus and week contract (the plan).
- `docs/CURRENT_STATUS.md`: canonical narrative status — verified baseline,
  track state, working rules.
- `docs/STATUS.md`: mechanical progress snapshot (auto-generated).
- `docs/plans/active/`: active plan documents and `DEFERRED_IDEAS.md`.
- `audits/`: dated claim-vs-artifact audits; exactly one canonical at a time.
- `guides/web/`: the Astro/MDX guide (active public surface; LaTeX archived at
  `guides/chapters-latex-archive/`).
- `experiments/python/`: PyTorch/Gymnasium/SB3 and baseline RL work.
- `experiments/jax/`: Brax, vectorized RL, differentiable MPC, world models.
- `experiments/julia/`: ControlSystems.jl, JuMP, MPC, Lyapunov, adaptive control.
- `references/`: paper index, courses, repos, dossiers, and evidence matrix.
- `notes/`: the synthesis essay `rl_mpc_synthesis.md`, `project_ideas.md` (capstone
  options), `watchlist.md`, and `curriculum_design.md` (design rationale +
  week-to-capstone matrix).

## Weekly Chapter Contract

Every week should eventually satisfy this contract:

1. **Read**: primary readings plus dossier/evidence pointers.
2. **Code**: one core implementation with tests or numerical checks.
3. **Write**: one synthesis note that connects RL and control vocabulary.
4. **Extend**: optional JAX, Julia, benchmark, or deeper-theory variants.
5. **Languages**: the Track 2 table names which languages are due at authoring
   time vs backfill. A chapter may reach `implemented` with the Python
   companion only if its other-language work is named in a Track 2 unit.

The authored guide chapter should open with the core question, state the
production or research relevance, then walk from math to implementation to
evidence. A week is complete only when the code and prose reinforce each other.

## Capstone Gate (End of Week 19)

By the end of Week 19, exactly one of the four `notes/project_ideas.md`
capstone options is selected. The decision is recorded in the
`notes/curriculum_design.md` §6 decision log and in `docs/CURRENT_STATUS.md`;
the three unchosen options move to `docs/plans/active/DEFERRED_IDEAS.md` with
their dependency-matrix rows preserved.

**Gate inputs**: the W9-W19 chapters and companions actually produced, the
week-to-capstone dependency matrix (`notes/curriculum_design.md` §2), and
hardware state (O2's pixel-based variant requires the 24 GB GPU; its
state-based variant does not).

**Consequence (pilot-driven authoring, the ssm-foundations pattern)**: Weeks
20-26 are authored with the chosen capstone as the primary use case — its
"core" weeks get full companion depth and figures; other weeks keep the Python
minimum. W27 *executes* the capstone selected here; it is not a selection week.

The gate may not be skipped: if no option is clearly ahead, W19's Write
artifact must argue the tie-break explicitly and pick anyway.

## Evidence Map

Use `references/dossiers/mapping.md` as the crosswalk from weeks to dossiers.
The main dossier anchors are:

| Dossier | Primary weeks |
|---|---|
| `references/dossiers/01_tabular_dp/` | W1-W2 |
| `references/dossiers/02_dqn_family/` | W6 |
| `references/dossiers/03_policy_gradient_ac/` | W7-W9 |
| `references/dossiers/04_linear_mpc/` | W15 |
| `references/dossiers/05_nonlinear_mpc/` | W15-W16 |
| `references/dossiers/06_lqr_lqg/` | W13 |
| `references/dossiers/07_model_based_rl/` | W21-W22 |
| `references/dossiers/08_mpc_rl_hybrids/` | W20, W23 (W25 adjacent: predictive safety filters) |
| `references/dossiers/09_decision_aware/` | W22 |
| `references/dossiers/10_adaptive_control/` | W17 |

When a week has no dossier coverage, use `references/paper_index.md`,
`references/upstream_repos.md`, and `references/evidence_matrix.md` directly.

---

## Part I: RL Foundations (Weeks 1-10)

### Week 1: MDP Formalism And Dynamic Programming

**Core question**: What exactly is the Bellman fixed point, and why does it
define optimal behavior in a finite MDP?

**Read**: Sutton/Barto Ch 3-4; Bertsekas, *A Course in RL*, Ch 1.

**Code**: Implement value iteration and policy iteration on FrozenLake-v1 from
scratch. Include the Bellman optimality operator as an explicit function and
plot the value function.

**Write**: Bellman equations vs Hamilton-Jacobi-Bellman: same principle of
optimality, different time/state limits.

**Evidence**: `references/dossiers/01_tabular_dp/`,
`references/evidence_matrix.md` row 1.

**Extend**: Prove contraction in your own notation; implement the LP form of a
small MDP.

### Week 2: Value Iteration, Policy Iteration, And Asynchronous DP

**Core question**: How do update order, residual size, and state priority change
the practical convergence of dynamic programming?

**Read**: Sutton/Barto Ch 4.5-4.7; Bertsekas Ch 1.3; tabular DP dossier
sections on asynchronous and prioritized methods.

**Code**: Build a stochastic gridworld and compare synchronous value iteration,
Gauss-Seidel value iteration, policy iteration, and prioritized sweeping.

**Write**: DP algorithms as fixed-point iterations: Banach contraction,
successive approximation, residual scheduling, and numerical-analysis instincts.

**Evidence**: `references/dossiers/01_tabular_dp/agent_index/`.

**Extend**: Add transition-model misspecification and measure how the optimal
policy changes.

### Week 3: Monte Carlo Methods

**Core question**: What changes when values are estimated from sampled returns
instead of a known model?

**Read**: Sutton/Barto Ch 5; Bertsekas Ch 2.1; paper index RL foundations.

**Code**: Implement first-visit MC prediction, on-policy MC control, and
off-policy MC with importance sampling on Blackjack-v1.

**Write**: Monte Carlo estimation as quadrature: unbiasedness, variance, and why
off-policy correction becomes fragile.

**Evidence**: `references/paper_index.md` section 2.

**Extend**: Compare ordinary and weighted importance sampling on a deliberately
bad behavior policy.

### Week 4: TD Learning, SARSA, And Q-Learning

**Core question**: Why does bootstrapping work, and where does TD sit between
Monte Carlo and dynamic programming?

**Read**: Sutton/Barto Ch 6 and Ch 7.1-7.3; Bertsekas Ch 2.2-2.3; Watkins and
Dayan 1992.

**Code**: Implement TD(0), SARSA, and Q-learning on RandomWalk and
CliffWalking-v0. Plot learning curves and learned paths.

**Write**: TD updates as stochastic Euler steps toward the Bellman fixed point.

**Evidence**: `references/paper_index.md` section 2.

**Extend**: Sweep n-step TD and reproduce the qualitative S&B bias/variance
pattern.

### Week 5: Function Approximation And The Deadly Triad

**Core question**: Why do function approximation, bootstrapping, and off-policy
learning become unstable together?

**Read**: Sutton/Barto Ch 9 and Ch 11.1-11.3; Bertsekas Ch 3; Baird 1995;
Tsitsiklis and Van Roy 1997.

**Code**: Implement semi-gradient TD with tile coding on MountainCar-v0 and
Baird's counterexample. Show divergence and the on-policy contrast.

**Write**: The deadly triad as the first place the DP-to-control analogy breaks:
approximation error changes the fixed point itself.

**Evidence**: `references/paper_index.md` section 2.

**Extend**: Implement LSTD and compare sample efficiency and stability against
semi-gradient TD.

### Week 6: DQN Family

**Core question**: What engineering tricks make approximate Q-learning stable
enough for pixels?

**Read**: Mnih et al. 2015; Double DQN; Dueling DQN; Prioritized Experience
Replay; Rainbow overview.

**Code**: Implement DQN on CartPole-v1 from scratch, then run an Atari Pong
variant with replay buffer, target network, and standard preprocessing.

**Write**: Replay buffers and target networks as control of data correlation and
moving-target instability.

**Evidence**: `references/dossiers/02_dqn_family/`,
`references/upstream_repos.md` entries for CleanRL and SB3.

**Extend**: Add Double DQN and Dueling DQN; measure overestimation bias.

### Week 7: Policy Gradient Foundations

**Core question**: What does it mean to optimize a stochastic policy directly?

**Read**: Williams 1992; Sutton et al. 2000; Sutton/Barto Ch 13; Bertsekas Ch 5.

**Code**: Implement REINFORCE with and without a learned baseline on
CartPole-v1.

**Write**: Policy gradients as Monte Carlo sensitivity analysis.

**Evidence**: `references/dossiers/03_policy_gradient_ac/`.

**Extend**: Add entropy regularization and a JAX implementation using `jax.grad`.

### Week 8: Actor-Critic, GAE, PPO, And TRPO

**Core question**: How do actor-critic methods trade bias, variance, and policy
update size?

**Read**: Konda and Tsitsiklis 2000; TRPO; GAE; PPO; Implementation Matters in
Deep Policy Gradients.

**Code**: Implement advantage actor-critic and PPO on CartPole-v1 or
Pendulum-v1. Include advantage normalization and value-loss diagnostics.

**Write**: Trust regions as step-size control in policy space.

**Evidence**: `references/dossiers/03_policy_gradient_ac/agent_index/`.

**Extend**: Compare PPO clip ranges and KL early stopping across seeds.

### Week 9: Off-Policy Continuous Control

**Core question**: Why do DDPG, TD3, and SAC dominate continuous-action model-free
baselines?

**Read**: DDPG, TD3, SAC v1/v2, deterministic policy gradient theorem,
Todorov linearly-solvable MDPs.

**Code**: Run SB3 SAC and TD3 on Pendulum or a MuJoCo state-based task. Then
implement a minimal SAC or TD3 variant for a small environment.

**Write**: Maximum entropy RL and KL-regularized optimal control.

**Evidence**: `references/dossiers/03_policy_gradient_ac/`,
`references/paper_index.md` sections 3 and 14.

**Extend**: JAX/Brax SAC baseline if time permits.

### Week 10: RL Robotics Survey

**Core question**: Where has RL actually worked in the real world, and what
conditions made those successes possible?

**Read**: Rubik's Cube hand; quadruped locomotion; humanoid locomotion; tokamak
plasma control; drone racing; HIL-SERL if available.

**Code**: No new algorithm required. Build a small evidence table from the
robotics papers: task, simulator, real hardware, adaptation mechanism, and
control baseline.

**Write**: The empirical case for RL when model accuracy is hard, adaptation is
required, and simulation is abundant.

**Evidence**: `references/paper_index.md` section 5.

**Extend**: Reproduce a tiny domain-randomization toy task.

---

## Part II: Control Theory Foundations (Weeks 11-18)

### Week 11: State-Space Models And Transfer Functions

**Core question**: How do state-space, transfer-function, and input-output views
represent the same dynamical system?

**Read**: Astrom/Murray Ch 2-3 and Ch 8; Hespanha notes; python-control docs.

**Code**: Model a mass-spring-damper system in Python and Julia. Convert between
state-space and transfer-function forms. Simulate impulse, step, and forced
responses.

**Write**: State-space models everywhere: Kalman filters, SSM neural layers,
and control plants all share the same skeleton.

**Evidence**: `references/paper_index.md` sections 1 and 7.

**Extend**: Add a discretization comparison with exact ZOH and forward Euler.

### Week 12: Stability, Controllability, Observability

**Core question**: What can be known about a linear system before designing a
controller?

**Read**: Astrom/Murray Ch 4-5; Sontag Ch 3-4; Chen Ch 5-6.

**Code**: Compute eigenvalues, controllability matrices, observability matrices,
and Gramians for several small systems. Construct one uncontrollable and one
unobservable example.

**Write**: Reachability and observability as structural prerequisites for
learning and control.

**Evidence**: `references/paper_index.md` sections 1 and 9.

**Extend**: Compare numerical rank decisions under poor scaling.

### Week 13: LQR/LQG, The Exact DP-Control Meeting Point

**Core question**: Why is LQR the Rosetta Stone where Bellman, Riccati, and
feedback control become the same calculation?

**Read**: Lewis/Vrabie/Syrmos Ch 3-4; Hespanha LQR/LQG notes; Kalman 1960
papers; Doyle 1978.

**Code**: Solve finite-horizon and infinite-horizon LQR. Implement Riccati
recursion and compare against library `lqr`. Reproduce an LQG margin failure.

**Write**: LQR as exact dynamic programming: value function, Riccati equation,
feedback gain, and policy.

**Evidence**: `references/dossiers/06_lqr_lqg/`.

**Extend**: Compare Kalman filter separation with situations where separation
breaks.

### Week 14: Nonlinear Control

**Core question**: What tools replace eigenvalues and Riccati equations when the
plant is nonlinear?

**Read**: Kellett/Braun *Introduction to Nonlinear Control* (primary; MinerU-ingested in research-kb);
Sastry *Nonlinear Systems* (peer); Slotine/Li (owned); Astrom/Murray nonlinear sections
(owned); ETH-Zurich nonlinear-systems notes (free). Khalil (classic reference; scan-only).

**Code**: Implement feedback linearization, sliding-mode control, and a
Lyapunov-designed controller on a pendulum or unicycle model.

**Write**: Nonlinear control vs deep RL: when structure beats sampling, and when
the structure is too hard to obtain.

**Evidence**: `references/paper_index.md` sections 1, 7, and 9.

**Extend**: Julia DifferentialEquations.jl simulation with phase portraits.

### Week 15: MPC Fundamentals

**Core question**: How does receding-horizon optimization turn a model into a
feedback policy?

**Read**: Rawlings/Mayne/Diehl MPC text; Mayne et al. 2000; OSQP and CasADi
references.

**Code**: Implement linear MPC for double integrator or cart-pole linearization
using a QP solver. Compare constrained MPC to unconstrained LQR.

**Write**: MPC as online approximate dynamic programming.

**Evidence**: `references/dossiers/04_linear_mpc/`,
`references/dossiers/05_nonlinear_mpc/`.

**Extend**: Add terminal costs and terminal sets; inspect feasibility failures.

### Week 16: Nonlinear MPC And Economic MPC

**Core question**: What changes when the optimizer solves the real nonlinear
problem rather than a linear-quadratic approximation?

**Read**: CasADi; acados; economic MPC; Grune dissipativity work.

**Code**: Build nonlinear MPC in CasADi for pendulum swing-up or a simple
process-control plant. Compare tracking MPC and economic MPC objectives.

**Write**: The difference between optimizing a trajectory and learning a value
function.

**Evidence**: `references/dossiers/05_nonlinear_mpc/`.

**Extend**: Try real-time iteration or warm-starting; measure solve-time
variance.

### Week 17: Adaptive Control

**Core question**: How do classical controllers learn parameters online, and how
is that different from RL?

**Read**: Astrom/Wittenmark; Ioannou/Sun; Annaswamy 2023; dual-control
references.

**Code**: Implement MRAC or self-tuning regulation on a plant with changing
parameters. Compare to a fixed LQR or PID baseline.

**Write**: Feldbaum's dual control as principled exploration.

**Evidence**: `references/dossiers/10_adaptive_control/`.

**Extend**: Add a probing term and measure regulation-vs-identification tradeoff.

### Week 18: Robust Control Essentials

**Core question**: How do uncertainty, margins, and worst-case reasoning change
the controller design problem?

**Read**: Doyle/Francis/Tannenbaum; H-infinity notes; robust/adaptive control
references.

**Code**: Compare LQR, LQG, and a robust controller under plant perturbations.
Plot gain/phase margins and failure cases.

**Write**: Robustness as the control-theory critique of learned controllers.

**Evidence**: `references/paper_index.md` sections 9 and 13.

**Extend**: Try H-infinity synthesis in Julia or python-control if dependencies
are available.

---

## Part III: Convergence (Weeks 19-28)

### Week 19: The DP Unification Thesis

**Core question**: How far can Bertsekas's claim that MPC and RL are unified by
dynamic programming be pushed before it becomes only conceptual?

**Read**: Bertsekas RL+OC (2019); IFAC 2024 MPC/RL paper; Grune 2019; synthesis
survey.

**Code**: Implement one-step rollout with approximate value functions on a small
continuous-control problem.

**Write**: A critical reconstruction of the Newton-step-on-Bellman thesis:
rigorous for LQR, more delicate for nonlinear systems. Plus the Capstone Gate
decision memo (see Capstone Gate above) — this week closes Track 3's selection.

**Evidence**: `notes/rl_mpc_synthesis.md`,
`references/dossiers/08_mpc_rl_hybrids/agent_index/05_theory_bridges.md`.

**Extend**: Compare policy performance as the lookahead horizon increases.

### Week 20: Gros-Zanon, RL-Tuned MPC With Wrong Models

**Core question**: How can an MPC with the wrong dynamics model still become an
optimal policy after RL tunes its parameters?

**Read**: Gros and Zanon 2020; Kordabad/Zanon/Gros 2024; Reiter et al. survey.

**Code**: Build a small MPC with deliberately misspecified dynamics, then tune
cost or terminal parameters using an RL signal.

**Write**: Wrong models, right policies: why the cost and constraints can absorb
model error.

**Evidence**: `references/dossiers/08_mpc_rl_hybrids/agent_index/01_rl_tuned_mpc.md`.

**Extend**: Reproduce a minimal example from `mpc-reinforcement-learning` if
dependencies are manageable.

### Week 21: Model-Based RL

**Core question**: When does learning a model help, and when does model error
make planning worse?

**Read**: Dyna; PETS; MBPO; model-based RL survey.

**Code**: Implement Dyna on a tabular environment and PETS-style ensemble
planning on a small continuous-control task.

**Write**: Model-based RL as adaptive control with statistical function
approximation.

**Evidence**: `references/dossiers/07_model_based_rl/`.

**Extend**: Compare one-step model error with downstream control return.

### Week 22: World Models And Decision-Aware Learning

**Core question**: What should a learned model predict if its only purpose is
decision-making?

**Read**: PlaNet; DreamerV2/V3; objective mismatch; value-aware losses; value
equivalence; MuZero.

**Code**: Train a small latent dynamics model or use a simplified value-aware
loss on a toy environment. Compare MSE model loss to policy-relevant loss.

**Write**: Objective mismatch: why accurate prediction is not the same as useful
planning.

**Evidence**: `references/dossiers/07_model_based_rl/`,
`references/dossiers/09_decision_aware/`.

**Extend**: Implement a tiny MuZero-style latent dynamics toy problem.

### Week 23: TD-MPC And Differentiable MPC

**Core question**: What happens when MPC becomes a differentiable, learned,
GPU-friendly policy class?

**Read**: TD-MPC; TD-MPC2; differentiable MPC; Actor-Critic MPC; BP-MPC.

**Code**: Run a small TD-MPC or differentiable-MPC reproduction, or build a
minimal differentiable LQR/iLQR layer and backpropagate through it.

**Write**: Planning as inference-time computation vs planning as trainable
network layer.

**Evidence**: `references/dossiers/08_mpc_rl_hybrids/agent_index/02_td_mpc_family.md`,
`references/dossiers/08_mpc_rl_hybrids/agent_index/03_differentiable_mpc.md`.

**Extend**: Compare solve-time planning against actor-only inference.

### Week 24: SSM World Models, Bridge To post_transformers

**Core question**: Can sequence-model state be read as a control-theoretic world
model?

**Read**: Drama; R2I; S4WM; Dreamer; relevant `post_transformers` weeks on SSMs,
Delta-rule, and online learning.

**Code**: Build or inspect a small SSM-based dynamics model on a state-based
control task. Compare recurrent rollout stability with an MLP dynamics model.

**Write**: SSM world models as linear-time state observers, and where the analogy
breaks.

**Evidence**: `references/paper_index.md` section 10 and the `post_transformers`
roadmap (private companion repo; public book: `ssm-foundations`).

**Extend**: Cross-link shared notation and operator properties with the
post-transformers evidence matrix.

### Week 25: Offline RL, Safe RL, And Control-Theoretic Safety

**Core question**: How do dataset support, constraints, and safety certificates
shape what an RL policy is allowed to do?

**Read**: Offline RL survey material; IQL/CQL; CLF/CBF papers; predictive safety
filters; robust MPC safe RL.

**Code**: Run IQL or CQL on a small offline dataset, then implement a simple
safety filter or CBF projection around an unsafe action proposal.

**Write**: Safety filters as MPC layers around learned policies.

**Evidence**: `references/dossiers/07_model_based_rl/dataset_index/`,
`references/dossiers/08_mpc_rl_hybrids/agent_index/04_safe_rl_via_mpc.md`.

**Extend**: Use Safety Gymnasium or OmniSafe if setup cost is acceptable.

### Week 26: Representation Learning And Computational Arithmetic

**Core question**: What is the compute story behind learned control: policy
inference, planner solve time, model rollout, and representation learning?

**Read**: JEPA and representation-learning notes; robotics deployment papers;
implementation/reproducibility section of the paper index.

**Code**: Measure wall-clock inference and optimization latency for a simple RL
policy, LQR, MPC, and learned model rollout on the same environment.

**Write**: The computational arithmetic: why a 0.2 ms policy and a 20 ms optimizer
live in different deployment regimes.

**Evidence**: `references/paper_index.md` sections 12 and 15.

**Extend**: Add JAX `jit` timing and batching to show where GPU parallelism helps.

### Week 27: Capstone Project

**Core question**: Which synthesis claim can be demonstrated end-to-end with the
available hardware?

**Read**: `notes/project_ideas.md`; relevant dossier for the selected capstone.

**Code**: Implement the capstone selected at the W19 gate as a tested,
reproducible experiment. The historical option set (selection happened at W19,
not here):

- Gros-Zanon demonstrator.
- SSM world model for control.
- Decision-aware model benchmark.
- Adaptive control vs RL showdown.

**Write**: A research-style report with claim, method, result, limitations, and
future work.

**Evidence**: selected dossier plus `references/evidence_matrix.md`.

**Extend**: Package the capstone into a guide chapter with figures and code
excerpts.

### Week 28: Research Directions And Critical Assessment

**Core question**: After learning both fields, what research claims are actually
worth pursuing?

**Read**: Re-read `notes/rl_mpc_synthesis.md`, the capstone report, and the
latest state of `references/evidence_matrix.md`.

**Code**: No new algorithm required. Consolidate reproducibility scripts,
figures, and benchmark outputs from the capstone.

**Write**: Final critical assessment: where RL wins, where control wins, where
the convergence story is operationally useful, and where it is just vocabulary.

**Evidence**: all 10 dossiers plus capstone artifacts.

**Extend**: Convert the strongest thread into a public essay or research note.

---

## Elective Modules

### E-A: Multi-Agent RL

Focus on MAPPO, QMIX, MADDPG, league training, and the boundary between
multi-agent credit assignment and control/game theory.

### E-B: Constrained MDPs And Safe RL

Deepen Week 25 with CMDPs, Lagrangian methods, CPO/PCPO, OmniSafe, and
Safety-Gymnasium.

### E-C: Hierarchical RL

Study options, skills, goal-conditioned policies, and where temporal abstraction
connects to receding-horizon planning.

### E-D: Large-Scale Sim-To-Real

Deferred until RTX 3090-class hardware. Focus on IsaacLab, legged locomotion,
domain randomization, and large-batch simulation.

---

## Deferred Work

Deferred scope lives in `docs/plans/active/DEFERRED_IDEAS.md` with per-item
rationale and re-entry conditions. Standing rule (escape clause): a deferred
item remains deferred unless a specific chapter, capstone, or audit finding
proves otherwise — deferrals are re-argued from artifacts, not vibes.
