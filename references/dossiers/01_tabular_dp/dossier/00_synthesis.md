# Tabular Dynamic Programming — Cross-Topic Synthesis

> **Compiled:** 2026-06-01 · family **01** of the rl_and_control dossier set ·
> source ledger [`../bib_ledger.yml`](../bib_ledger.yml) · research plan
> [`../research_plan.md`](../research_plan.md). Pairs with the guide chapters
> **ch01** (Week 1, MDP formalism + the contraction) and **ch02** (Week 2, the
> asynchronous/prioritized variants).

This is the cross-topic narrative for the 13-entry tabular-DP dossier (three
topic files: [`01_foundations_and_canon.md`](01_foundations_and_canon.md),
[`02_async_and_prioritized.md`](02_async_and_prioritized.md),
[`03_complexity_and_sample_bounds.md`](03_complexity_and_sample_bounds.md)). The
topic files are paper tables; this document is the connective tissue — the family
map, the one theorem everything rests on, the complexity through-line, and a
pick-the-method lookup table. Scope is the **exact-model, finite-state-and-action**
regime: the transition kernel is known and states are enumerated explicitly.
Sampling (Week 3+), function approximation, and continuous state are out of scope
by construction (see `research_plan.md` "Out-of-scope").

---

## 1. The family — one axis: which states you back up, and in what order

Every tabular-DP method is the Bellman operator applied to a value vector; they
differ only in **which states are updated, in what order, and how exactly the
inner evaluation is solved.** That single axis organizes the whole family.

- **Synchronous value iteration** — apply the optimality operator $\mathcal{T}^*$
  to *all* states each sweep, $V_{k+1} = \mathcal{T}^* V_k$. The founding method
  (`bellman1957dp`); canonical RL exposition in `sutton2018rl` Ch. 4. Convergence
  is the γ-contraction (ch01, Thm 1.3 / Cor 1.1).
- **Policy iteration** — alternate *exact* policy evaluation (solve $(I-\gamma
  P_\pi)v_\pi = r_\pi$) with greedy improvement. Howard's 1960 algorithm
  (`howard1960dp`); terminates at an exact optimum in finitely many steps on a
  finite MDP (ch01, Thm 1.4).
- **Modified policy iteration** — truncate the evaluation to $m$ sweeps of
  $\mathcal{T}^\pi$ instead of a full linear solve; VI ($m{=}1$) and PI
  ($m{=}\infty$) are its endpoints. The unifying treatment is `puterman1994mdp`.
- **Asynchronous / Gauss–Seidel VI** — drop the full simultaneous sweep; update
  states one at a time, reusing the latest values within a pass. Converges as long
  as every state is updated infinitely often (Bertsekas, *Dynamic Programming and
  Optimal Control*, Vol. II, 4th ed., Section 2.6).
- **Prioritized sweeping** — order the asynchronous updates by a priority queue, so
  that the work goes where values are still moving (`moore1993prioritized`). On maze
  tasks it often finds optimal solutions 5 to 10 times faster (Sutton & Barto 2018,
  Example 8.4).
- **Real-time DP** — asynchronous updates restricted to states visited along
  greedy *trajectories*, interleaved with acting; converges on the relevant
  reachable states without updating all the others, if the starting values are
  optimistic (`barto1995rtdp`). The bridge to model-free RL: Q-learning replaces the
  expectation in the update by a sample.

Generalized policy iteration (`sutton2018rl`) is the umbrella: *make the value
consistent with the policy, make the policy greedy for the value* — every method
above is one schedule of those two moves.

---

## 2. The theory spine — why any of it converges

All convergence reduces to one fact, proved in ch01: the Bellman operators are
**γ-contractions in the sup norm**, so by the Banach fixed-point theorem each has
a unique fixed point reached geometrically (ch01 Thm 1.3, Cor 1.1).

- **Synchronous VI** is direct Banach iteration: $\lVert V_k - v_*\rVert_\infty
  \le \gamma^k \lVert V_0 - v_*\rVert_\infty$.
- **Asynchronous / prioritized** updates converge for the same reason in any order, as
  long as no state is starved: a contraction in the sup norm brings each state closer
  to $v_*$ on its own (Bertsekas, Vol. II, Section 2.6). **RTDP** does stop updating
  some states, and needs optimistic starting values instead.
- **Policy iteration** rides the **policy improvement theorem** (ch01 Thm 1.4):
  greedy improvement is monotone, finitely many deterministic policies exist, so
  PI strictly improves until it hits the optimality equation.

The discount $\gamma$ is the load-bearing constant in every case: it *is* the
contraction modulus, and $1/(1-\gamma)$ is the effective planning horizon that
reappears as the complexity through-line below.

---

## 3. Complexity — iterations and samples scale with the effective horizon

Two strands, both governed by $1/(1-\gamma)$ ([`03_complexity_and_sample_bounds.md`](03_complexity_and_sample_bounds.md)):

- **Iteration counts (known model).** For rewards of size at most one and
  $V_0 = 0$, VI reaches accuracy $\varepsilon$ in about
  $\log(1/(\varepsilon(1-\gamma)))/\log(1/\gamma)$ sweeps: logarithmic in the
  accuracy, linear in the effective horizon $1/(1-\gamma)$ up to a logarithm. For a
  problem with $H$ stages `tseng1990horizon` gives an algorithm whose time is
  proportional to $\log(1/\varepsilon)$, $\log H$ and $1/(1-\gamma)$. Howard's PI ends
  after at most $O(\frac{m}{1-\gamma}\log\frac{1}{1-\gamma})$ iterations, with $m$ actions
  in total (`scherrer2013improved`). Computing an optimal policy for a horizon that is
  written in binary is EXP-complete (`balaji2018vicomplexity`).
- **Sample complexity (generative model).** When the kernel is accessed through a
  sampling oracle, model-based VI needs $\tilde{O}\!\big(N(1-\gamma)^{-3}
  \varepsilon^{-2}\big)$ samples for an ε-optimal action-value (`azar2013sample`,
  matching upper+lower bounds); `sidford2018near` closes a $(1-\gamma)^{-1}$ gap
  with variance-reduced VI, hitting the near-optimal time *and* sample bound.

This is the quantitative reason the curriculum leaves the exact-model regime: the
$(1-\gamma)^{-3}$ sample cost and the explicit $|\mathcal{S}|$ enumeration are what
function approximation (later) and sampling (Week 3+) exist to escape.

---

## 4. Lookup recipes — pick the method by problem profile

| Situation | Use | Why | Anchor |
|---|---|---|---|
| Small known MDP, want the exact optimum | **Policy iteration** | finite termination, very few outer iterations | `howard1960dp`, ch01 §PI |
| Large known MDP, want simplest correct solver | **Synchronous VI** | one operator, geometric convergence, easy to vectorize | `bellman1957dp`, ch01 Cor 1.1 |
| Evaluation step too costly to solve exactly | **Modified PI** | truncate inner eval to $m$ sweeps; tune VI↔PI | `puterman1994mdp` |
| In-place sweeps / cache-friendly | **Gauss–Seidel VI** | reuse latest values mid-sweep; often fewer sweeps | `bertsekas2017dpvol1` |
| Updates expensive; want to spend them well | **Prioritized sweeping** | order by Bellman residual; skip converged states | `moore1993prioritized` |
| Online, only reachable states matter | **Real-time DP** | trajectory-focused async; no full enumeration | `barto1995rtdp` |
| Model unknown, but a simulator exists | → **sample-based** (Week 3+) | generative-model sample complexity sets the budget | `azar2013sample`, `sidford2018near` |
| Need a runtime accuracy certificate | **VI + residual stop** | $\lVert\Delta V\rVert_\infty < \varepsilon\frac{1-\gamma}{\gamma} \Rightarrow \lVert V-v_*\rVert_\infty < \varepsilon$ | ch01 §VI, Ex. 5 |

---

## 5. The DP bridge — where tabular DP goes next

Tabular DP is the spine; the rest of the curriculum is what happens when one of
its three assumptions (finite states, known model, exact backups) is relaxed.

- **Continuous state and time** → the Bellman recursion becomes the
  Hamilton–Jacobi–Bellman PDE; its linear-quadratic case has the closed-form
  Riccati solution (**Week 13, LQR** — the exact DP-control meeting point).
- **Online, finite-horizon, receding** → **MPC** (Week 15) is online approximate
  DP: re-solve a truncated horizon each step instead of storing $v_*$ everywhere.
- **Unknown model, sampled returns** → **Monte-Carlo, TD, Q-learning** (Weeks 3–5)
  estimate the same operators from experience; RTDP (`barto1995rtdp`) is the hinge.
- **Large/continuous state** → function approximation and approximate DP /
  neuro-dynamic programming — deliberately out of this dossier (see
  `research_plan.md`), picked up in the DQN and model-based families.

---

## Verification status

Per `references/SOURCE_HIERARCHY.md`, a `<Cite>`d entry must trace to a `verified`
ledger row. As of 2026-06-01:

- **Verified (10)** — the Week-1 anchors cited in ch01 (`bellman1957dp`,
  `howard1960dp`, `puterman1994mdp`, `bertsekas2017dpvol1`, `sutton2018rl`) and the
  Week-2 anchors cited in ch02 (`moore1993prioritized`, `barto1995rtdp`,
  `tseng1990horizon`, `azar2013sample`, `sidford2018near`) — primary-source-checked
  (see ledger `verified:` notes).
- **Pending (3)** — `silver2015ucl`, `scherrer2013improved`, and
  `balaji2018vicomplexity`, verified **just-in-time** when a chapter first cites
  them (the repo's per-family, per-week verification discipline), not front-loaded.

---

*Compiled from the tabular-DP dossier topic files; every method anchors to a
ledger bibkey and, where proved, to a ch01 theorem. Verification is incremental
per `SOURCE_HIERARCHY.md`.*
