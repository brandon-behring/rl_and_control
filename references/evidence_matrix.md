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
$O\big((1-\gamma)^{-1}\log(1/\varepsilon)\big)$ sweeps (ch01 Cor 1.1; `tseng1990horizon`
gives the precise log-horizon result). PI terminates in finitely many iterations;
worst-case PI bounds were improved by `scherrer2013improved` (pending). Per-sweep
cost is $O(\lvert S\rvert^2\lvert A\rvert)$ with a dense kernel. With only a
generative model, model-based VI needs $\tilde O\big(\lvert S\rvert\lvert
A\rvert(1-\gamma)^{-3}\varepsilon^{-2}\big)$ samples (`azar2013sample`, matched
upper+lower; `sidford2018near` closes a $(1-\gamma)^{-1}$ gap to near-optimal time
*and* samples). The effective horizon $1/(1-\gamma)$ is the load-bearing scale
throughout.

**Hardware Story.** CPU-bound and trivially vectorized (the backup is `R + gamma *
(P @ V)`); the binding constraint is *memory*, $O(\lvert S\rvert^2\lvert A\rvert)$
for a dense $P$, not compute. The 64-core / 256 GB workstation is far more than the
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
is accuracy- and structure-dependent: the companion (`async_dp.py`) shows it wins
to a *target* accuracy on sparse-reward grids and the margin grows with $\lvert
S\rvert$, but the edge narrows toward machine precision (near the fixed point the
queue thrashes) and on small dense grids. Tabular exactness does **not** survive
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
Refinements: **Double DQN** decouples action selection from evaluation to cut the
max-overestimation bias (`vanhasselt2016double`); **Dueling** splits value and
advantage streams (`wang2016dueling`); **Prioritized Experience Replay** samples by
Bellman residual (`schaul2016prioritized`); **Rainbow** combines six improvements and
ablates them (`hessel2018rainbow`). Regime: discrete actions, value-based, off-policy,
function approximation — the deadly triad (ch05) survived by engineering (ch06).

**Complexity Claims.** No convergence guarantee — the triad forfeits the contraction
(ch05). Stability is empirical, from replay (decorrelation + reuse + re-weighting) and
the frozen target (a sequence of stationary regressions). The $\max$ target
overestimates (ch06 Prop 6.1); Double DQN corrects most of it. Sample-hungry: Atari DQN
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

*Worksheet 3 (Policy-Gradient / Actor-Critic, `03`) is filled at Week 9; the control
families (`04`–`10`) in Part II.*
