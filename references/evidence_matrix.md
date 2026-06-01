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

*Worksheets 2–10 are filled as the curriculum reaches each family: DQN (`02`) at
Week 6, Policy-Gradient / Actor-Critic (`03`) at Week 9, and the control families
in Part II.*
