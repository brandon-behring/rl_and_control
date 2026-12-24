# Evidence Matrix

Systematic cross-method comparison for RL and control approaches.
Each family gets a worksheet with consistent fields.

**Fields per worksheet**: Method Definition | Complexity Claims | Hardware Story | Benchmark Scope | Reproducibility Constraints | Counter-Evidence

---

## Method Families

1. **Tabular DP** (value iteration, policy iteration)
2. **DQN Family** (DQN, Double DQN, Dueling, Rainbow)
3. **Policy Gradient / Actor-Critic** (REINFORCE, A2C, PPO, TRPO, SAC)
4. **Linear MPC** (QP solvers: OSQP, qpOASES, HPIPM)
5. **Nonlinear MPC** (NLP solvers: CasADi/IPOPT, acados)
6. **LQR/LQG** (exact DP solutions, Riccati equation)
7. **Model-Based RL** (Dyna, PETS, MBPO, Dreamer)
8. **MPC+RL Hybrids** (Gros-Zanon, TD-MPC, differentiable MPC)
9. **Decision-Aware Methods** (MuZero, VAML, VaGraM, value equivalence)
10. **Adaptive Control** (MRAC, STR, L1 adaptive, dual control)

---

## Worksheet 1 — Tabular DP

*Filled 2026-06-01 (Weeks 1–2: ch01 value/policy iteration; ch02 asynchronous,
Gauss–Seidel, prioritized sweeping, real-time DP). Family `01_tabular_dp`.*

**Method Definition.** Exact-model, finite-state-and-action dynamic programming.
Value iteration iterates the optimality operator $\mathcal{T}^*$ to its fixed
point; policy iteration alternates an *exact* policy evaluation (linear solve
$(I-\gamma P_\pi)v_\pi=r_\pi$) with greedy improvement; modified PI truncates the
evaluation to $m$ sweeps (VI and PI are the $m=1$ and $m=\infty$ poles).
Asynchronous / Gauss–Seidel VI replaces the simultaneous sweep with in-place
state-by-state backups; prioritized sweeping orders those backups by Bellman
residual via a priority queue; real-time DP restricts them to states on greedy
trajectories.

**Complexity Claims.** Synchronous VI reaches $\varepsilon$-accuracy in
$O((1-\gamma)^{-1}\log(1/(\varepsilon(1-\gamma))))$ sweeps for bounded rewards (ch02 Prop 2.2);
for a problem with $H$ stages `tseng1990horizon` needs time proportional to $\log H$. PI terminates in finitely many iterations;
worst-case PI bounds were improved by `scherrer2013improved` (pending). Per-sweep
cost is $O(\lvert S\rvert^2\lvert A\rvert)$ with a dense kernel. With only a
generative model, model-based VI needs $\tilde O\big(\lvert S\rvert\lvert
A\rvert(1-\gamma)^{-3}\varepsilon^{-2}\big)$ samples (`azar2013sample`, matched
upper+lower; `sidford2018near` closes a $(1-\gamma)^{-1}$ gap to near-optimal time
*and* samples). The effective horizon $1/(1-\gamma)$ is the load-bearing scale
throughout.

**Hardware Story.** CPU-bound and trivially vectorized (the backup is `R + gamma *
(P @ V)`); the binding constraint is *memory*, $O(\lvert S\rvert^2\lvert A\rvert)$
for a dense $P$, not compute. The 64-core / 128 GB workstation is far more than the
tabular regime needs; dense kernels hit the memory wall around $\lvert S\rvert\sim
10^4$ before they hit a compute wall. No GPU involved. Gauss–Seidel halves the
working set (no second value buffer); prioritized sweeping/RTDP trade a queue or
trajectory bookkeeping for skipping converged states.

**Benchmark Scope.** Pedagogical by construction — exact enumeration. A
hand-checkable two-state MDP with closed-form $v_*=(9,10)$ is the correctness
oracle (ch01); Gymnasium FrozenLake-v1 (ch01) and a parametric stochastic
gridworld (ch02) are the worked instances. No large-scale or pixel benchmarks: the
regime is deliberately small, known-model, finite.

**Reproducibility Constraints.** Fully deterministic given $(P,R,\gamma)$ — no
seeds, no sampling, no training noise. Correctness is *exact* (compared to a
closed-form optimum), not statistical; results are bit-reproducible. The only
free knobs are the stopping tolerance and the update order, neither of which
changes the fixed point reached.

**Counter-Evidence.** Prioritized sweeping's "order-of-magnitude fewer backups"
counts only the *value updates*: on the companion's sparse-reward grids (`async_dp.py`)
it needs fewer of them than synchronous VI, but each update also re-evaluates the backup
at all predecessors, and counted in evaluations it is slower on most of these grids. Tabular exactness does **not** survive
function approximation — bootstrapping + off-policy + approximation is the deadly
triad (Week 5). And the $(1-\gamma)^{-3}$ sample cost is precisely the pressure
that pushes the curriculum out of the exact-model regime into sampling (Week 3+)
and function approximation.

---

## Worksheet 2 — DQN Family

*Filled 2026-06-02 (Week 6: ch06 — DQN, Double, Dueling, prioritized replay, Rainbow).
Family `02_dqn_family`.*

**Method Definition.** Deep Q-Network: Q-learning with a neural-network action-value
approximator, trained *off-policy* from an experience-replay buffer with a
periodically-frozen target network (`mnih2015human`; origin `mnih2013playing`).
Refinements: **Double DQN** selects the action with the online network and evaluates it with
the target network, which reduces the max-overestimation bias (`vanhasselt2016double`); **Dueling** splits value and
advantage streams (`wang2016dueling`); **Prioritized Experience Replay** samples by
a power of the last absolute TD error (`schaul2016prioritized`); **Rainbow** combines six improvements and
ablates them (`hessel2018rainbow`). Regime: discrete actions, value-based, off-policy,
function approximation — the deadly triad (ch05) survived by engineering (ch06).

**Complexity Claims.** No convergence guarantee: with off-policy data the averaged update
of a bootstrapping method can be unstable (ch05). Stability is empirical, from replay
(less correlated samples and reuse, at the price of more off-policy data) and the frozen
target (a sequence of regressions, each with a fixed target function). The $\max$ target
overestimates (ch06 Prop 6.1); Double DQN reduces the bias, by less the more its two
networks agree. Sample-hungry: Atari DQN
trained on ~200M frames; Rainbow improved data efficiency several-fold. Per-update cost
is one minibatch forward/backward on the Q-network.

**Hardware Story.** GPU-bound for pixels: a convolutional net over stacked 84×84 frames
plus a replay buffer of ~10⁶ transitions (several GB). On the repo's 8 GB GPU, Atari is
tight — the frame buffer + CNN are the binding constraint — so the companion trains the
**state-based** CartPole variant (CPU-fine, fully testable) and defers Atari as a
showcase. State-based classic control is the sweet spot for this hardware.

**Benchmark Scope.** The Arcade Learning Environment — 57 Atari games
(`bellemare2013ale`; evaluation protocols revisited in the ledger's `machado2018revisiting`)
— with human-normalized score the standard metric. CartPole / classic control for
pedagogy; the companion uses CartPole-v1 with a seeded above-random learning check.

**Reproducibility Constraints.** Notoriously seed- and detail-sensitive (the ledger's
`henderson2018matters`, "Deep RL that Matters"); standardized implementations
(`raffin2021sb3`) and protocols exist precisely because small choices swing scores.
Torch multi-thread float reductions perturb exact reproduction, so the companion asserts
a wide-margin learning threshold (mean return ≫ random), not an exact value.

**Counter-Evidence.** No theoretical convergence (deadly triad); training can still
diverge or suffer catastrophic forgetting despite replay + target net. Overestimation
persists without Double. The $\argmax$ restricts DQN to **discrete** actions —
continuous control needs the policy-gradient / actor-critic families (Weeks 7–9). And
the reproducibility findings mean headline gains require careful ablation (Rainbow's
real evidence is its per-component ablation, not the combined score alone).

---

## Worksheet 3 — Policy-Gradient / Actor-Critic

*Filled 2026-06-02 (Weeks 7–9: ch07 REINFORCE; ch08 A2C/GAE/PPO/TRPO; ch09 DDPG/TD3/SAC).
Family `03_policy_gradient_ac`.*

**Method Definition.** Optimize a parameterized policy by gradient ascent on expected
return. **On-policy:** REINFORCE (Monte Carlo policy gradient, `williams1992simple` /
`sutton2000policy`), advantage actor-critic with a learned critic (`konda2000actor`),
and trust-region methods — TRPO's KL ball and PPO's clipped surrogate
(`schulman2015trpo` / `schulman2017ppo`) — using generalized advantage estimation
(`schulman2016gae`). **Off-policy continuous:** the deterministic policy gradient
(`silver2014dpg`) made deep in DDPG (`lillicrap2015ddpg`), its twin-critic
overestimation fix TD3 (`fujimoto2018td3`), and maximum-entropy SAC (`haarnoja2018sac`,
auto-temperature `haarnoja2019sacapps`).

**Complexity Claims.** The Monte Carlo policy-gradient estimator is unbiased if it keeps
the factor $\gamma^t$, which most implementations drop, and its variance is high. A
state-dependent baseline changes only the variance; the $\lambda$ of GAE trades variance
against the bias of the critic. On-policy
methods are sample-inefficient (data discarded per update); the PPO clip allows a few
epochs of reuse. Off-policy replay is more sample-efficient but reopens the deadly
triad and overestimation (TD3's clipped double-Q). With exact advantages, tabular softmax
natural policy gradient converges globally at a rate $O(1/T)$ that does not depend on the
number of states (Agarwal et al. 2021, arXiv:1908.00261); function approximation adds error terms, and no
global guarantee covers the deep methods as they are run. For the average cost of a
finite MDP, actor-critic with a linear TD(1) critic whose features contain the components of
$\nabla_\theta\log\pi_\theta(a\mid s)$, and with an actor slower than the critic, satisfies
$\liminf_k \lVert\nabla J(\theta_k)\rVert = 0$ with probability one (`konda2000actor`,
Theorem 2); a neural critic is not covered. SAC's soft Bellman operator is a
$\gamma$-contraction, so soft value iteration converges.

**Hardware Story.** State-based continuous control is the repo's sweet spot: the
companions (REINFORCE/PPO on CartPole, TD3 on Pendulum) train on CPU in 1–3 minutes.
Per-update cost is a small-MLP forward/backward, with twin critics for TD3 and several
epochs for PPO. The 8 GB GPU is ample for state-based actors/critics; wall-clock is
dominated by environment stepping and the on-policy rollout/epoch structure rather than
by the networks.

**Benchmark Scope.** Classic control (CartPole, Pendulum) for pedagogy and the
companions; the MuJoCo continuous-control suite (`duan2016benchmarking`, pending) is the
standard actor-critic benchmark; Atari for on-policy A2C/PPO. Companion instances:
CartPole-v1 (REINFORCE, PPO) and Pendulum-v1 (TD3).

**Reproducibility Constraints.** The most severe of any family here. Deep policy
gradients are the canonical reproducibility-crisis case (`henderson2018deeprl`), and
**implementation matters**: most of PPO's gain over TRPO comes from code-level details,
of which value-function clipping, reward scaling, orthogonal initialization and
learning-rate annealing were tested in all 16 on/off combinations
(`engstrom2020implementation`). Results are seed- and hyperparameter-sensitive, and
torch multi-thread float reductions perturb exact reproduction. The companions
therefore test the *math components* (the GAE recursion, the clip's value and gradient,
the twin-critic minimum, the DPG/Boltzmann identities) and assert wide-margin learning,
never a benchmark number.

**Counter-Evidence.** No convergence guarantee covers the deep methods as they are run, and
the off-policy ones combine function approximation, bootstrapping and off-policy data, the
deadly triad. On-policy sample-inefficiency versus off-policy and model-based methods.
DDPG is brittle and overestimating without TD3's three fixes. Trust regions are only
approximate (the PPO clip is not the exact KL constraint TRPO solves). The
reproducibility findings mean headline numbers require careful ablation, and SAC trades
one hyperparameter (the temperature) for its robustness — mitigated, not eliminated, by
automatic tuning.

---

## Worksheet 4 — Linear MPC

*Filled 2026-06-24 (Week 15: ch15 — constrained finite-horizon LQ-MPC as a QP, the
MPC≡LQR identity, terminal ingredients, stability and recursive feasibility).
Family `04_linear_mpc`.*

**Method Definition.** At each state, solve the constrained finite-horizon LQ problem
(ch15 Def 15.1) as a convex **quadratic program** — quadratic stage + terminal cost,
linear dynamics equalities, polyhedral state/input constraints — apply the first move,
and re-solve at the next state (receding horizon). The control law is *implicit*: the
optimizer, not a stored gain. With terminal cost = the DARE solution $P$ and no active
constraints, MPC reproduces LQR for every horizon (ch15 Prop 15.1). **Terminal
ingredients** — a terminal cost and an invariant terminal set with a local controller
(`mayne2000constrained`) — make the value function a Lyapunov function, giving
closed-loop stability and recursive feasibility. **Explicit MPC** (`bemporad2002explicit`)
precomputes the piecewise-affine solution map offline.

**Complexity Claims.** Per step = one QP solve. The *condensed* dense QP eliminates
states for an $O((mN)^3)$ factorization; the *sparse* banded KKT system is
Riccati-structured and solves in $O(N(n+m)^3)$ — linear in the horizon. First-order
operator splitting (OSQP, `stellato2020osqp`) gives $O(1/k)$ ergodic convergence with
cheap, warm-startable iterations to $\sim10^{-3}$–$10^{-6}$ tolerance; active-set
(`ferreau2014qpoases`) and interior-point (`frison2020hpipm`) trade per-iteration cost
for accuracy. There is **no $(1-\gamma)^{-1}$ horizon factor** — it is a direct QP, not
iterate-to-$\varepsilon$ value iteration; stability and feasibility are *guarantees*, not
convergence rates.

**Hardware Story.** CPU-bound; QP solves run in microseconds-to-milliseconds, and
embedded real-time deployment is the explicit design target (online optimization,
`wang2010fastmpc`; code generation, `mattingley2012cvxgen`). The repo companion is Julia
(`JuMP` + `OSQP`) on the 2-state double integrator — trivial compute; the 64-core / 128 GB
workstation vastly exceeds what linear MPC needs. No GPU. The binding cost is solver
iterations × problem size, not memory.

**Benchmark Scope.** Pedagogically, the discrete double integrator with the closed-form
LQR oracle: the MPC≡LQR identity is the correctness anchor, checked on two rails. Standard
practice benchmarks are process-control and mechatronic regulation; the community
`caron2024qpbenchmark` suite compares QP solvers head-to-head. Companion instance: double
integrator, terminal cost = DARE $P$, box constraints on input and state, a box or a polytope as terminal set, horizons
$\horizon\in\{1,\dots,40\}$.

**Reproducibility Constraints.** The QP solution is unique (strictly convex, $R\succ0$),
so the *minimizer* is deterministic — no seeds, no sampling, the opposite of the RL
families. But a first-order solver reports to a finite tolerance, so the companion runs
**two rails**: the analytic condensed-KKT solve carries the $<10^{-9}$ bar, while the OSQP
rail is checked to $\sim10^{-6}$ with polishing and tightened tolerances. Never claim ADMM
precision it cannot deliver — the rail discipline is the reproducibility contract.

**Counter-Evidence.** The guarantees are **nominal**: a disturbance or model error can
violate the constraints the plan respects — robust and tube MPC (`mayne2005robust`,
Week 18) tighten constraints to recover them, the gap MPC shares with LQR's Doyle warning
(`doyle1978lqg`). Computing an invariant terminal set is nontrivial in general; the
companion uses the ellipsoidal Lyapunov sublevel set $\{x:x^\top P x\le c\}$, imposed as a
*verified invariant plus terminal cost* rather than a QCQP constraint (OSQP solves QPs).
Short horizons shrink the feasible set — recursive feasibility needs a horizon long enough
to reach the terminal region. And explicit MPC's piecewise-affine map grows combinatorially
in the number of regions as dimension and constraints increase.

---

## Worksheet 6 — LQR/LQG

*Filled 2026-06-02 (Week 13: ch13 — LQR as exact DP, the backward Riccati recursion, the
algebraic Riccati equation, the LQG separation principle, and Doyle's margin failure).
Family `06_lqr_lqg`.*

**Method Definition.** Exact dynamic programming for linear dynamics and quadratic cost.
Finite-horizon LQR is the backward **Riccati recursion** — Chapter 1's Bellman optimality
operator on a quadratic value function $\valuefn^*(x)=x^\top P x$ (ch13 Thm 13.1).
Infinite-horizon LQR solves the **algebraic Riccati equation** (discrete DARE / continuous
CARE) for the stationary gain $K$, optimal policy $u=-Kx$ (Thm 13.2). **LQG** extends to
noisy partial observation: a Kalman filter (the *dual* Riccati, by the Week-12 duality)
feeds the LQR gain through the **separation principle**. If $(A,B)$ is stabilizable
and $(A,Q^{1/2})$ detectable (Week 12), the equation has exactly one positive-semidefinite
solution, and it stabilizes.

**Complexity Claims.** The Riccati step is $O(n^3)$ (matrix products + an $m\times m$
solve); the ARE is solved in $O(n^3)$ by Schur/Hamiltonian methods (`laub1979schur`).
Unlike the general MDP there is **no $(1-\gamma)^{-1}$ horizon factor** — the quadratic
structure gives a direct algebraic solve rather than iterate-to-$\varepsilon$; the
finite-horizon recursion converges to the ARE geometrically (the closed-loop spectral
radius sets the rate). As an RL benchmark LQR's sample complexity is sharply
characterized: certainty-equivalent control has a cost gap quadratic in the model error,
so $O(1/N)$ in the number of samples (`mania2019certainty`), against $O(1/\sqrt N)$ for the
robust design of `dean2020sample`, which tolerates larger model errors; and policy gradient
converges globally despite non-convexity (`fazel2018global`). That paper calls policy
iteration its Gauss-Newton step with step size 1; with the gradient $2E_K\Sigma_K$ that it
defines, where $E_K=(R+B^\top P_KB)K-B^\top P_KA$, $P_K$ is the cost matrix of the gain $K$
and $\Sigma_K$ the sum of the state correlation matrices along a trajectory, policy
iteration is step size $1/2$, and step size 1 leaves the cost unchanged (Bu et al. 2019,
arXiv:1907.08921, checked numerically).

**Hardware Story.** Trivial for the model-based solve: 2-state examples solve instantly,
the binding cost is the $O(n^3)$ ARE solve (irrelevant below $n\sim10^3$), pure CPU, no
GPU. The companion's plants are 2-state (double integrator, Doyle); `scipy.linalg`'s
`solve_{discrete,continuous}_are` wrap LAPACK. The repo's 64-core workstation vastly
exceeds what LQR needs — the demanding compute is in the *learning* variants
(LQR-as-RL-benchmark), not the Riccati solve.

**Benchmark Scope.** Pedagogically, hand-checkable small systems with closed-form scalar
solutions (ch13 Ex 2) and the matrix ARE verified by zero residual + `python-control`
cross-check. LQR is increasingly the canonical *theory* benchmark for RL
(`recht2019tour`): a continuous-control problem with a known optimal policy, used to prove
sample-complexity bounds (`dean2020sample`, `tu2018lstd`, `mania2019certainty`) and
hardness results (`tsiamis2022learning`). Doyle's plant is the standard robustness
counter-benchmark.

**Reproducibility Constraints.** Fully deterministic given $(A,B,Q,R)$ — the positive-semidefinite ARE
solution is unique under stabilizability + detectability, bit-reproducible, validated against a
closed-form / library oracle rather than a statistical threshold. The one subtlety is the
numerical conditioning of the ARE solve under poor scaling (echoing Week 12's
rank-tolerance lesson). No seeds, no sampling — the opposite of the RL families.

**Counter-Evidence.** The headline cautionary result is `doyle1978lqg`: LQG has **no
guaranteed stability margins** (ch13 Prop 13.1, reproduced in the companion) — nominal
optimality does not imply robustness, the gap robust control exists to close. LQR's own
guarantees (gain margin $(\tfrac12,\infty)$, $60^\circ$ phase margin) hold in *continuous
time* with *full state*, for one gain common to all inputs, or for each input separately
when $R$ is diagonal. With output feedback there is no guaranteed margin, and in discrete
time the guaranteed range depends on the plant (ch13 Prop 13.1): with one input it is
$(\tfrac1{1+s},\tfrac1{1-s})$, $s^2=R/(R+B^\top PB)$. The linear-quadratic assumptions are restrictive — real
systems are nonlinear (Week 14), constrained (MPC, Week 15), and uncertain (adaptive
control, Week 17); LQR is the local, unconstrained special case. And even this "easy"
target can be hard to *learn*: `tsiamis2022learning` exhibits linear systems whose control
has large sample complexity.

---

*The RL-foundations families (`01`–`03`), the LQR/LQG family (`06`), and linear MPC (`04`)
are filled. The remaining control families (`05`, `07`–`10`) are filled in Part II/III as
the curriculum reaches them (nonlinear MPC `05` at Week 16, and so on).*
