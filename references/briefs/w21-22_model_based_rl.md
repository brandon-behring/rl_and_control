# Weeks 21-22 brief: model-based reinforcement learning and decision-aware models

**In one sentence.** A learned model enters dynamic programming only through the numbers that it gives for the few
functions that are used as values; so a model can predict the next state better and still plan worse, and the size of its
one-step error does not settle whether the controlled system comes to rest, cycles or runs away.

Decision problems in $s,a$ maximize reward; plants in $x,u$ minimize cost. Status date 2026-12-24. `roadmap.md` stays the
contract; where the brief suggests a change to it, the section *Your choices* says so. *Core* parts fit the slot; *room*
parts are added only if there is room. O1 to O17 are rows of the tables of numbers.

## Where it sits

The chapter uses Corollary 1.1 (a greedy policy for $v_\ast$ is optimal), Definition 1.4 (the operator $\mathcal T^\pi$),
Theorem 2.1 (asynchronous value iteration), Theorem 13.2 (Riccati equation) and Theorem 14.3 (Lyapunov's method for maps).
It takes two results from earlier weeks without proof: relaxed descent ([Week 19](w19_dp_unification.md), Lemma 19.2), and
that the optimal policies of a model are optimal if it is right about $v_\ast$ ([Week 20](w20_rl_tuned_mpc.md),
Proposition 20.2). Weeks [23](w23_tdmpc_differentiable_mpc.md), [24](w24_ssm_world_models.md) and
[25](w25_offline_safe.md) can cite Theorem 21.1.

The roadmap asks for two texts. *Model-based RL as adaptive control*: treating a fitted model as true is
certainty-equivalent control ([Week 17](w17_adaptive_dual_control.md)). *Objective mismatch*: the three examples below; in
control the topic is called identification for control (Gevers 2005, doi:10.3166/ejc.11.335-352). It also asks for two
comparisons: a prediction loss with a loss that serves the policy (O6 and O8), and model error with return (O16 and O17).

## What to prove

All decision problems are finite, with $0<\gamma<1$. The true kernel is $p$, the model is $\hat p$ with the true reward, and
a hat marks what is computed in the model. $(\mathcal PV)(s,a)=\sum_{s'}p(s'\mid s,a)V(s')$, and $P_\pi$ is the state matrix
of a policy. *Model error* is $(\mathcal P-\hat{\mathcal P})V$ (Week 20). Distances between distributions are in total variation,
$\tfrac12\sum\lvert p-q\rvert$.

**Dyna (core).** Between real steps, Dyna-Q repeats Bellman backups on remembered transitions. On a deterministic problem,
with initial values 0, this is asynchronous value iteration for the problem in which every action not yet tried pays 0 and
ends the episode. After one episode on the maze of Sutton and Barto, planning to convergence gives the start the value
$\gamma^{L-1}$, where $L$ is the length of the shortest path made of remembered transitions (O11; learning curves in O12).

<details><summary>Proof (try it first: which value does an action keep if no update ever touches it?)</summary>

An action not yet tried keeps the value 0, and 0 is its value if it pays 0 and ends the episode. A remembered pair $(s,a)$
with reward $r$ and successor $s'$ is updated by $Q(s,a)\leftarrow(1-\alpha)Q(s,a)+\alpha(r+\gamma\max_bQ(s',b))$ with a
step size $0<\alpha\le1$, and random selection reaches every remembered pair infinitely often. Theorem 2.1 is stated for
state values and $\alpha=1$, but its proof covers this case. An update leaves at most the share $1-\alpha+\alpha\gamma$ of
the largest error, so a round that touches every pair shrinks the error at least by the factor $1-\alpha(1-\gamma)$. In
the limit, a path of $L$ remembered transitions with reward 1 at its end is worth $\gamma^{L-1}$ at its start, and the
maximum over actions selects the shortest one. ∎

</details>

**Theorem 21.1 (error after N model steps, core).** For every policy $\pi$, function $V$ and $N\ge0$,

```math
v_\pi-(\hat{\mathcal T}^\pi)^NV=\gamma^N\hat P_\pi^N(v_\pi-V)+\sum_{t=0}^{N-1}\gamma^{t+1}\hat P_\pi^t\,(P_\pi-\hat P_\pi)\,v_\pi .
```

For $N\to\infty$, and once more with truth and model exchanged,

```math
v_\pi-\hat v_\pi=\gamma(I-\gamma\hat P_\pi)^{-1}(P_\pi-\hat P_\pi)\,v_\pi=\gamma(I-\gamma P_\pi)^{-1}(P_\pi-\hat P_\pi)\,\hat v_\pi .
```

<details><summary>Proof (try it first: the idea is a linear recursion for the error after j steps)</summary>

Let $\Delta_j=v_\pi-(\hat{\mathcal T}^\pi)^jV$. Subtract
$(\hat{\mathcal T}^\pi)^{j+1}V=r_\pi+\gamma\hat P_\pi(\hat{\mathcal T}^\pi)^jV$ from $v_\pi=r_\pi+\gamma P_\pi v_\pi$, and add
and subtract $\gamma\hat P_\pi v_\pi$:

$$\Delta_{j+1}=\gamma\hat P_\pi\Delta_j+\gamma(P_\pi-\hat P_\pi)v_\pi .$$

This is a linear recursion with a constant forcing term. Unroll it from $\Delta_0=v_\pi-V$. Because $\hat P_\pi$ is a
stochastic matrix, the first term is at most $\gamma^N\lVert v_\pi-V\rVert_\infty$, and
$\sum_t\gamma^t\hat P_\pi^t=(I-\gamma\hat P_\pi)^{-1}$. The first limit follows. It holds for any two kernels, so exchange
their roles and change the sign to get the second. ∎

</details>

The last form weighs the error by the states that the true system visits, so the policy's own data can show it (Exercise 5).

**Corollary 21.1 (simulation lemma with the best constant, core).** Let $0\le r_\pi\le r_{\max}$, and let the rows of $P_\pi$
and $\hat P_\pi$ be at distance at most $\varepsilon$ in every state. Then

$$\lVert v_\pi-\hat v_\pi\rVert_\infty\le\frac{\gamma\varepsilon r_{\max}}{(1-\gamma)(1-\gamma(1-\varepsilon))}\le\frac{\gamma\varepsilon r_{\max}}{(1-\gamma)^2},$$

and the first bound is attained. This is Theorem 1 of Lobel and Parr (2024) for equal rewards. If rows and rewards obey the
same limits for every action, both bounds hold for $v_\ast-\hat v_\ast$ too, which sharpens Exercise 5 of Chapter 2.

<details><summary>Proof (try it first: two rows at distance ε share a common part of mass 1 − ε)</summary>

Write the rows as $P_\pi=(1-\varepsilon)C+\varepsilon R$ and $\hat P_\pi=(1-\varepsilon)C+\varepsilon\hat R$ with stochastic
$C,R,\hat R$; this is possible because two rows at distance at most $\varepsilon$ have a common part of mass at least
$1-\varepsilon$. Then

$$v_\pi-\hat v_\pi=\gamma(1-\varepsilon)C(v_\pi-\hat v_\pi)+\gamma\varepsilon(Rv_\pi-\hat R\hat v_\pi).$$

Both values lie in $[0,r_{\max}/(1-\gamma)]$, so the last bracket is at most $r_{\max}/(1-\gamma)$ in absolute value. With
$\Delta=\lVert v_\pi-\hat v_\pi\rVert_\infty$ this gives
$\Delta\le\gamma(1-\varepsilon)\Delta+\gamma\varepsilon r_{\max}/(1-\gamma)$; solve for $\Delta$.

*For* $v_\ast$. If the limits hold for every action, they hold for averages over actions, and so the bound holds for every
policy. Two maxima over the same policies differ by at most the largest difference.

*Attained.* One state pays $r_{\max}$ and is kept forever. In the model it is left with probability $\varepsilon$ per step for a
state that pays nothing and is never left. Then $v=r_{\max}/(1-\gamma)$ and $\hat v=r_{\max}/(1-\gamma(1-\varepsilon))$. ∎

</details>

Theorem 21.1 has one factor $1/(1-\gamma)$; the second is the size of $v_\pi$.

**Proposition 21.1 (how deep to roll out, core).** The data come from a policy $\pi_D$; the current policy is $\pi$. A branched
rollout takes $N$ model steps under $\pi$ from a state of the data, so it collects the reward of time $t$ after $(t-N)^+$ true
steps under $\pi_D$ and $\min(t,N)$ model steps under $\pi$. Let $J_N$ be the discounted sum of these rewards and $J_\pi$ the
true return from the same start. Let $0\le r_\pi\le r_{\max}$ and $N\ge1$; let $\pi$ and $\pi_D$ be at distance at most
$\varepsilon_\pi$ in every state, and the $j$-th model step at distance at most $e_j<1$ from the true step wherever it can
start. Then $\lvert J_\pi-J_N\rvert\le D(N)$ with

$$D(N)=r_{\max}\sum_{t\ge0}\gamma^t\Big[1-(1-\varepsilon_\pi)^{(t-N)^+}\prod_{j\le\min(t,N)}(1-e_j)\Big],$$

and $D(N+1)-D(N)$ has the sign of $e_{N+1}-\varepsilon_\pi$.

<details><summary>Proof (try it first: follow the mass that the two state distributions have in common)</summary>

*One step.* Let two distributions have a common part $\nu$ of mass $m$, that is $\nu\ge0$ lies below both, and let two
stochastic matrices $A,B$ have rows at distance at most $\varepsilon$ on the support of $\nu$. Then
$\sum_s\nu(s)\min(A(s,\cdot),B(s,\cdot))$ lies below both new distributions and has mass at least $(1-\varepsilon)m$.

*All steps.* In the true system one step of $\pi$ and one of $\pi_D$ are at distance at most $\varepsilon_\pi$, because they mix
the same kernel over actions. Start from the same distribution and apply the first part $t$ times: at time $t$ the two
distributions share at least the mass $(1-\varepsilon_\pi)^{(t-N)^+}\prod_{j\le\min(t,N)}(1-e_j)$. Both processes then collect
$r_\pi\in[0,r_{\max}]$, so the expected rewards differ by at most $r_{\max}$ times the rest. Sum with weights $\gamma^t$.

*The sign.* The terms with $t\le N$ do not change from $N$ to $N+1$. In the others one factor $1-\varepsilon_\pi$ becomes
$1-e_{N+1}$. With $B_N=\prod_{j\le N}(1-e_j)$,

$$D(N+1)-D(N)=r_{\max}\frac{\gamma^{N+1}B_N}{1-\gamma(1-\varepsilon_\pi)}(e_{N+1}-\varepsilon_\pi) .$$

The factor in front is positive, because every $e_j<1$. ∎

</details>

So if $e_j$ never decreases, stop at the first $N\ge1$ with $e_{N+1}\ge\varepsilon_\pi$: add a model step as long as it is less
wrong than the policy has changed since the data were collected. With a constant error the best depth is 1 or unlimited.

The rule minimizes an upper bound, which is attained if all $e_j$ are equal (O3); in one problem errors can cancel. Derived
for this brief; I did not find it stated elsewhere (search of December 2026).

**Proposition 21.2 (which errors do no harm, core).** (i) $\hat v_\pi=v_\pi$ if and only if $(P_\pi-\hat P_\pi)v_\pi=0$. (ii) If
this holds for every deterministic policy, each deterministic policy that is optimal in the model is optimal. (iii) If
$(\mathcal P-\hat{\mathcal P})V=0$ for every $V$, then $\hat p=p$.

<details><summary>Proof (try it first: use Theorem 21.1 for (i) and compare policies for (ii))</summary>

(i) In the first limit of Theorem 21.1 the matrix $\gamma(I-\gamma\hat P_\pi)^{-1}$ is invertible. (ii) Let $\hat\pi$ be
deterministic and optimal in the model. For every deterministic $\pi$, $v_{\hat\pi}=\hat v_{\hat\pi}\ge\hat v_\pi=v_\pi$, and
by Corollary 1.1 one of these $\pi$ is optimal. (iii) Take for $V$ the indicator function of one state. ∎

</details>

Models that are right for chosen policies and functions are called *value equivalent* (Grimm et al. 2020); if
$\hat v_\pi=v_\pi$ for each chosen policy, they are *proper* value equivalent (Grimm et al. 2021, where (i) and (ii) are
Proposition 2 and Corollary 1). Being right about $v_\ast$ alone asks for little: every finite problem has such a model in
which each action leads to the best or the worst state (O7). But planning does not know $v_\ast$ yet, so a *value-aware* fit
makes $(\mathcal P-\hat{\mathcal P})V_k$ small for each iterate $V_k$ in turn (Farahmand 2018).

**Corollary 21.2 (a budget for model error in a control loop, core).** Let $x^+=f(x,u)$ be the plant and $\hat f$ the model.
Let a feedback $\kappa$ and a function $V\ge0$ come from the model, write $\ell_\kappa(x)=\ell(x,\kappa(x))\ge0$, and

$$\delta(x)=\ell_\kappa(x)+V(\hat f(x,\kappa(x)))-V(x),\qquad e(x)=V(f(x,\kappa(x)))-V(\hat f(x,\kappa(x))).$$

If $\delta+e\le(1-\beta)\ell_\kappa$ on a set $\lbrace V\le c\rbrace$ with $c>0$ and $0<\beta\le1$, the true loop stays in the
set, and the sum $J_\kappa$ of its stage costs satisfies $\beta J_\kappa\le V$. If $V$ and $\ell_\kappa$ also obey the bounds of
Theorem 14.3, the origin attracts the whole set.

<details><summary>Proof (try it first: write V after one true step as V before it plus three terms)</summary>

By definition $V(f(x,\kappa(x)))=V(x)-\ell_\kappa(x)+\delta(x)+e(x)$, which is at most $V(x)-\beta\ell_\kappa(x)$ on the set. So $V$
does not increase and the set is invariant. Adding up along an orbit gives $\beta\sum_k\ell_\kappa(x_k)\le V(x_0)$; this is
Lemma 19.2 with $\gamma=1$. For the last claim let $\ell_\kappa(x)\ge\alpha_3(\lvert x\rvert)$ and
$V(x)\ge\alpha_1(\lvert x\rvert)$ on the set and $V(x)\le\alpha_2(\lvert x\rvert)$ near the origin. Then $V(0)=0$, and the set
contains a neighborhood of 0, because $c>0$. The descent at 0 gives $V(f(0,\kappa(0)))\le0$, so $f(0,\kappa(0))=0$. These are
the hypotheses of Theorem 14.3 on the set. ∎

</details>

Here $\delta$ is the Bellman residual inside the model and $e$ the model error at $V$.

**Hypotheses, and what fails without them.**

| Statement | Hypothesis | Without it |
|---|---|---|
| Theorem 21.1 | the model has the true rewards | the term $\sum_{t<N}\gamma^t\hat P_\pi^t(r_\pi-\hat r_\pi)$ is added |
| | the same policy on both sides | the loss from choosing a policy in the model is a different question (Week 20) |
| | $\gamma<1$ | the two limits need not exist; the formula for finite $N$ holds for every solution $v_\pi$ of the Bellman equation |
| Corollary 21.1, Proposition 21.1 | rewards in $[0,r_{\max}]$ | for rewards in $[-r_{\max},r_{\max}]$ the bounds double |
| Corollary 21.1 | small distance in every state | an average over states does not suffice: the example that attains the bound is wrong in one state only |
| Proposition 21.1 | $N\ge1$ | at $N=0$ the data policy also picks the rewarded action, and depth 1 can be better although $e_1>\varepsilon_\pi$ (O4) |
| | $e_j$ holds where the $j$-th model step starts | from the second step on, these are states that the model produced; an error measured at the states of the data, with actions of $\pi$, covers only $e_1$ |
| | for $t>N$ only the last state of a rollout counts | MBPO (model-based policy optimization, Janner et al. 2019) trains on all states of its rollouts, a mixture of the depths 1 to $N$ (Hiraoka et al. 2021, arXiv:2006.02608, Appendix A.1) |
| Proposition 21.2 (ii) | every deterministic policy | the first kick model below is right for *hold* and wrong for *kick*, and its optimal policy is not optimal |
| Corollary 21.2 | errors compared with the stage cost | the stage cost vanishes at the equilibrium, so a uniform bound on the error cannot verify the condition there |
| | the bounds of Theorem 14.3 | only the cost is bounded; the state need not converge where the stage cost is 0 |

**Three examples (core).** In each, the model with the smaller mean squared prediction error gives the worse loop.

| | Truth | Models | Smaller prediction error | Larger prediction error |
|---|---|---|---|---|
| Kick, $\gamma=9/10$ (O6) | States −1, 0, 1. In 0, *hold* pays 1 and stays; *kick* pays 11/10 and lands on −1 or 1 with probability 1/2 each. From ±1 back to 0, reward 0 | one predicted next state for each action | kick lands on 0, squared error 1: the model promises 11, the policy kicks forever and earns 110/19 | kick lands on 1, squared error 2: both policies get their true values, the policy holds and earns 10 |
| Two modes (O8) | $x_1^+=2x_1+u+w_1$, $x_2^+=\tfrac12x_2+w_2$, cost $x_1^2+\tfrac54u^2$ | linear, with `[A B]` of rank one; $x_1,x_2,u$ independent and normal, standard deviations 1, 9/2, 1; errors without the noise | keeps $x_2$, error 5: gain 0, and $x_1$ keeps its multiplier 2 | keeps $x_1$, error 81/16: optimal gain 8/5, and $x_1$ has the multiplier 2/5 |
| Cubic plant (O9) | $x^+=2x+x^3+u$ | the same with input gain $\hat b$ in place of 1; $u=-(2/\hat b)x$ makes the model's loop $x^+=x^3$; error $(1-\hat b)^2$ for $\mathbb Eu^2=1$ | $\hat b=3/5$, error 0.16: a cycle of amplitude 0.577 | $\hat b=10/7$, error 0.184: 0 attracts $\lvert x\rvert<0.632$ |

Always name the loss: in total variation the first kick model is the worse one, 1 against 1/2. The kick has the fewest
states for which the two fits can differ (Exercise 1). In the second plant the value without noise is $5x_1^2$, so
control needs only $x_1$, but least squares keeps the larger $x_2$; *room:* more data make this worse (O8).

**Does the learned loop behave like the true one? (core)** In the cubic plant every model predicts the same loop,
$x^+=x^3$, but the true loop is $x^+=\mu x+x^3$ with $\mu=2-2/\hat b$:

| Input gain of the model | Type of the true loop |
|---|---|
| $\hat b\ge2$ | every orbit except 0 diverges |
| $2/3\le\hat b<2$ | 0 attracts $\lvert x\rvert<\sqrt{1-\mu}$ |
| $1/2<\hat b<2/3$ | 0 repels; a cycle of period 2 between $\pm\sqrt{-1-\mu}$ |
| $2(\sqrt5-2)<\hat b<1/2$ | two cycles of period 2; the start decides which |
| $2/5\le\hat b<2(\sqrt5-2)$ | period doubling, then chaos with periodic windows; at 2/5 the map is $x^3-3x$ on $[-2,2]$, Lyapunov exponent $\ln3$ |
| $0<\hat b<2/5$ | almost every orbit diverges |

<details><summary>Derivation (try it first: for a cycle x, y add and subtract the two equations)</summary>

*Point.* The multiplier at 0 is $\mu$, and $\lvert\mu x+x^3\rvert<\lvert x\rvert$ exactly when $-1<\mu+x^2<1$. For
$-1\le\mu<1$ this is $0<x^2<1-\mu$, and there the orbit shrinks to 0.

*Symmetric cycle.* $\mu x+x^3=-x$ gives $x^2=-1-\mu$. The multiplier of the cycle is $(\mu+3x^2)^2=(3+2\mu)^2$, which is below 1
exactly for $-2<\mu<-1$.

*Other cycles.* Let $y=\mu x+x^3$, $x=\mu y+y^3$ and $x\ne\pm y$. The difference gives $x^2+xy+y^2=-1-\mu$, the sum gives
$x^2-xy+y^2=1-\mu$, so $xy=-1$ and $x^2+y^2=-\mu$. These cycles exist for $\mu<-2$, and their multiplier
$(\mu+3x^2)(\mu+3y^2)=9-2\mu^2$ passes $-1$ at $\mu=-\sqrt5$, which is $\hat b=2(\sqrt5-2)$.

*Chaos and escape.* For $\mu=-3$ put $x=2\cos\theta$: the map becomes $\theta\mapsto3\theta$, with exponent $\ln3$. The interval
between the fixed points $\pm\sqrt{1-\mu}$ is mapped into itself as long as the extreme value $2(-\mu/3)^{3/2}$ stays at or below
$\sqrt{1-\mu}$, that is for $\mu\ge-3$. Beyond that both critical orbits escape, and with them almost every orbit. ∎

</details>

The gains 2/5 and 8/5 have the same one-step error 0.36; one loop is chaotic, the other comes to rest. The cost hides the
change of type at 2/3: on the new cycle the average of $x^2$ is $-1-\mu$, which grows from 0 (O10). Corollary 21.2 shows it:
with stage cost $x^2$, $e/\ell_\kappa\to\mu^2$ at the origin, so the condition holds near it only if $\mu^2<1$.

*Evidence on fitted models.* 960 models of a torque-limited pendulum gave 2,880 linear-quadratic regulators in 15 settings
(O17). 735 lost the upright state. Sort the 192 models of a setting by one-step error, smallest first: in every setting the
first model with a lost loop has rank 97 or later, so here a small error did protect the loop. A model with internal state
can have the smaller error and the unstable loop (Week 24). Where the errors of lost and kept loops overlap, being lost
explains a median of 78 percent of the variance of the return, the one-step error 2 percent. Limits: one plant, two seeds,
one design method; 508 of the 735 come from the linear model class; a lost loop has a low return by construction.

**State without proof (core).**

| Statement | Hypotheses | Source |
|---|---|---|
| Latent models: with an encoder $\phi$ and a latent model $(\hat r,\hat P)$ of value $\hat v$, $v_\pi-\hat v\circ\phi=(I-\gamma P_\pi)^{-1}[(r_\pi-\hat r\circ\phi)+\gamma(P_\pi(\hat v\circ\phi)-(\hat P\hat v)\circ\phi)]$. No decoder (a map back to observations) appears, so planning does not require predicting observations | the policy acts on the latent state | as Theorem 21.1; a bound for Lipschitz values is Lemma 2 of Gelada et al. 2019, arXiv:1906.02736 |
| The loss of the policy that is greedy for the last iterate is bounded by the value errors $(\mathcal P-\hat{\mathcal P})V_k$ of the fitted models, the regression errors of the iterates, and a term that vanishes with the number of iterations | bounded expected rewards; errors in a weighted $L_2$ norm, with a constant that compares state distributions | Farahmand 2018, Theorem 2 |
| Predictive control with a wrong model and horizon $2\le N\le\infty$. A number $\beta$ is computed from the discount, $N$, $B$, $Q$, $R$, the Lipschitz constant and the size of the mismatch. If $\beta>0$, then on the largest sublevel set of the model's optimal cost $V$ inside $S$ the true loop is exponentially stable, and its undiscounted cost satisfies $\beta J\le V$ | $\ell=x^\top Qx+u^\top Ru$ with $Q,R\succ0$; common equilibrium 0; mismatch on a set $S$ at most proportional to $\lvert x\rvert+\lvert u\rvert$; model continuous, and Lipschitz in $x$; its undiscounted infinite-horizon cost at most $Bx^\top Qx$ | Moldenhauer et al. 2026, arXiv:2604.08521, Theorem 1 |

## Numbers the companion must reproduce

`python references/briefs/oracles/w21-22_model_based_rl.py` recomputes every row except O17, which runs with `--full`.

| Label | Quantity | Setting | Value | How obtained |
|---|---|---|---|---|
| O1 | Theorem 21.1, both limits, latent form | 600 random problems | residual below $10^{-12}$ | both sides from their definitions |
| O2 | Error of the value; classical bound | $r_{\max}=1$; $\gamma=0.9$, $\varepsilon=0.1$; $\gamma=0.99$, $\varepsilon=0.01$ | error 4.736842, bound 9; error 49.748744, bound 99 | two-state example, step by step; 2,000 random problems |
| O3 | $D(N)$, $N=1,5,20,100,\infty$ | $\gamma=0.99$, $r_{\max}=1$, $\varepsilon_\pi=0.1$, $e_j=0.05$ | 90.372, 88.810, 85.431, 83.210, 83.193 | sum, term by term; the two-state example attains it; 300 random problems |
| | | $\varepsilon_\pi=0.05$, $e_j=0.1$ | 84.025, 86.540, 90.067, 90.826, 90.826 | |
| O4 | Best depth | $\gamma=0.99$, $\varepsilon_\pi=0.05$; $e_j=0.02+0.0021(j-1)$, $0.01+0.013(j-1)$, $0.06+0.01(j-1)$ | 15, 4, 1 | direct search in the two-state example, with another probability of leaving at each model step; the rule gives the same |
| | Error at $N=0$ and $N=1$ | $\gamma=0.9$, $\varepsilon_\pi=0.1$, $e_1=0.15$ | 5.263, 4.974: depth 1 is better although $e_1>\varepsilon_\pi$ | two-state example |
| O6 | Kick: values of −1, 0, 1; worth of kicking; loss | table above | 9, 10, 9; 110/19; 80/19, a share of 8/19 | linear systems in fractions |
| | Kick, by the predicted next state 0, −1, 1: squared error; total variation; promised value | table above | 1, 2, 2; 1, 1/2, 1/2; 11, 10, 10 | enumeration in fractions |
| | Kick, model fitted to each $V_k$ from $V_0=0$ | ties go to least squares | kicks in the first iteration only | value iteration in fractions |
| O7 | Models with two successor states | 200 random problems | $v_\ast$ exact, distance from the truth up to 0.997 | value iteration |
| O8 | Two modes: value $5x_1^2$, optimal multiplier of $x_1$ | table above | 5, 2/5 | Riccati equation |
| | Two modes: errors of least squares and of the fit that keeps $x_1$; largest multipliers of their true loops | standard deviation of $x_2$: 4.4; 4.5; 5 | 4.84, 4.84; 5, 5.0625; 5, 6.25. Loops 0.5, 0.5; 2, 0.5; 2, 0.5 | singular values, Riccati equation; errors without the noise |
| | Unstable loops of 400: least squares; value-aware, which fits only the equation of $x_1$ | standard deviation of $x_2$ 5, of the noise 1; 50, 200, 1,000 samples | 271, 363, 400; 0, 0, 0. With 50 samples the value-aware fit fails in 3 of 1,000 cases (40,000 fits) | seeded simulation |
| O9 | Borders between the regimes | cubic plant | 2, 2/3, 1/2, 0.472136, 2/5 | root finding on the slope of the map |
| | One-step error for $\mathbb Eu^2=1$; exponent | $\hat b=3/5$, 10/7, 8/5, 2/5 | 0.16, 0.1837, 0.36, 0.36; $-\ln3$, $\ln(3/5)$, $\ln(3/4)$, $\ln3$ | orbits |
| | Amplitude at 3/5; basin at 10/7 | cubic plant | 0.577350; 0.632456 | orbits |
| O10 | Average of $x^2$ on the cycle; $e/\ell_\kappa$ near 0 | $\mu=-1.01,-1.1,-1.5$; $\hat b=3/5,10/7$ | 0.01, 0.1, 0.5; 16/9, 9/25 | orbits |
| O11 | Dyna maze: shortest path; value of the start | $\gamma=0.95$, reward 1 at the goal | 14; $0.95^{13}=0.513342$ | value iteration |
| | Shortest remembered path after one episode | 200 seeds | 14 to 22; 14 in 124 seeds | planning to convergence |
| | Planning with step size 0.1: error after a round over the error before it | remembered transitions of one episode; one state that returns to itself | at most 0.995, which is $1-\alpha(1-\gamma)$; exactly 0.995 | updates in random order |
| O12 | Steps in episodes 2 to 50, mean of 100 seeds | 0, 5, 50 planning updates per step; step size and exploration 0.1 | 4,019, 1,024, 845 (standard errors 93, 8, 7) | seeded simulation |
| | First episode, a uniform random walk | the same maze | mean 868.7, standard deviation 789.2; 1,700 steps or more with probability 0.128; standard error of a mean of 30 runs 144 | linear system. Sutton and Barto report "about 1700 steps" (Example 8.1). That is possible for a single run, but not by chance for the mean of their 30 repetitions; I cannot explain the difference |
| O16 | Pendulum, one setting. Lost, which means that fewer than half of the starts near the top come to rest there; linear among them; rank of the first model with a lost loop, sorted by one-step error. Share of the variance of the return explained by being lost, by the one-step and by the 20-step error | constants of Gymnasium; lag 0.1 s, input weight 0.01, 192 models; the shares are squared correlations, for the errors with their logarithms, over the 78 models in the overlap | 63; 48; 112; 0.64, 0.01, 0.30 | seeded simulation |
| O17 | The same, all 15 settings | 960 models and 2,880 regulators: 4 model classes, 4 data sizes, 3 excitations, 2 noise levels, 2 seeds, 5 actuator lags (0 to 0.2 s) that the models leave out; 3 input weights | 735; 508; 97, the smallest of the 15; medians 0.78, 0.02, 0.30; ranges 0.31–0.97, 0–0.36, 0.01–0.79 | the same, only with `--full` |

<details><summary>Rows for the exercises (they give the answers)</summary>

| Label | Quantity | Setting | Value | How obtained |
|---|---|---|---|---|
| O5 | Best depth in the bound of Exercise 2; its penalty | $\gamma=0.99$, $\varepsilon_\pi=0.1$, $\varepsilon_m=0.05$, $r_{\max}=1$ | 69, the first $k$ with $\gamma^k\varepsilon_\pi\le\varepsilon_m$; 1689.7, where no return exceeds 100 | direct search |
| | The same with $\min(t,k)$ kept | $k=0$ to 2,000 | falls from 2000 to 990, no interior minimum | direct sums |
| | Full rollouts, no change of policy: model error above which Theorem 4.1 of Janner et al. guarantees nothing | $\gamma=0.99$ | 0.00505 | root finding |
| O13 | Old model in the changed maze: promised, earned, possible | path blocked (Example 8.2) | 0.630249, 0, 0.463291 | linear systems, value iteration |
| | | shortcut opened (Example 8.3) | 0.463291, 0.463291, 0.630249 | the same |
| | Error on the policy's own path, last form of Theorem 21.1 | blocked; opened | −0.630249; 0 | linear system |
| O14 | Input gains with a stable true loop | P1, $a=2$ | 0.513131 to 1.732051 | Riccati iteration, root finding |
| | Multipliers: wrong value; wrong gain; both | P1, $a=2$ | 10/11; 0.966111; 14/13 | the same |
| O15 | One-sample loss at $\theta=0,3/5,1$; minimizer without and with the variance subtracted | coin with probability 3/5 | 3/5, 12/25, 2/5; 1, 3/5 | enumeration in fractions |

</details>

## Companion

Python with NumPy and SciPy in `experiments/python/week21/`; no GPU. Reuse `week01/dp.py` and `dare_gain` from
`week13/lqr.py`.

| File | Functions | Tests | Rows |
|---|---|---|---|
| `model_error.py`, core | `rollout_error`, `simulation_bound`, `depth_bound`, `best_depth` | tier 1: identity to $10^{-12}$, attained bounds, stopping rule | O1 to O5 |
| `dyna.py`, core | `maze`, `dyna_q`, `plan_on_memory` | tier 1: paths, changed mazes; tier 2: 200 seeds; tier 3: learning curves | O11 to O13 |
| `value_aware.py`, core | `kick_model`, `rank_one_fits`, `coin_loss` | tier 1: exact; tier 3, room: sampled fits | O6 to O8, O15 |
| `loop_type.py`, core | `attractor`, `lyapunov_exponent`, `pendulum_setting` | tier 1: borders; tier 2: orbits; tier 3: one pendulum setting; room: all 15 | O9, O10, O14, O16, O17 |

On one thread, rows O1 to O16 take 12 to 27 s here, and O17 takes 15 to 40 s more.

## Figures

1. *Core.* Steps against episode for 0, 5 and 50 planning updates (O11, O12).
2. *Core.* Attractor of the cubic loop against $\hat b$ from 0.39 to 1, above the one-step error $(1-\hat b)^2$ (O9, O10).

## Exercises

1. **(Prove, core)** In a problem with two states, named by two numbers, a model predicts the mean of the next number. Let
   $V(s_1)\ne V(s_2)$. Average the squared error of the prediction and the value error $((\mathcal P-\hat{\mathcal P})V)^2$ over
   the same state-action pairs. Show that in every class of models both are smallest for the same model. Why can the kick
   separate them?
2. **(Derive, core)** Theorem A.2 of Janner et al. (2019) bounds the loss of a branched rollout of depth $k$ by
   $2r_{\max}[\frac{\gamma^{k+1}\varepsilon_\pi}{(1-\gamma)^2}+\frac{\gamma^k\varepsilon_\pi}{1-\gamma}+\frac{k\varepsilon_m}{1-\gamma}]$,
   where $\varepsilon_m$ bounds the error of one model step under the current policy. The last term replaces $\min(t,k)$ by $k$
   in $\varepsilon_m\sum_t\gamma^t\min(t,k)$. Find the best depth with and without this, for $\gamma=0.99$,
   $\varepsilon_\pi=0.1$, $\varepsilon_m=0.05$.
3. **(Compute, core)** On plant P1 ([index page](README.md)) with $a=2$, the model has input gain $\hat b$ instead of 1. For which
   $\hat b$ does its optimal gain stabilize the plant? Then minimize $x^2+u^2+V(x^+)$ over $u$ with $V=\tfrac65x^2$ and the right
   gain, with $\hat b=5/3$ and its Riccati solution, and with both errors. Compare the three loops.
4. **(Compute, core)** A gamble pays 1 with probability 3/5, the safe action 4/5. A model wins with probability $\theta$. Minimize
   the expected squared difference between one model sample and one real sample. What does planning in the fitted model choose,
   and what repairs the loss?
5. **(Implement, core)** In the changing mazes of Sutton and Barto the short path is blocked (Example 8.2), or a shortcut
   opens (Example 8.3). For the old optimal policy compute what the old model promises, what the policy earns, and the last
   form of Theorem 21.1. Which change can its data show?

<details><summary>Answers</summary>

1. Let $z(s)$ be the number that names the state. The mean squared error of the prediction $\hat{\mathcal P}z$ is the variance
   of the true next number, which no model changes, plus $((\mathcal P-\hat{\mathcal P})z)^2$, the value error of the function
   $z$. With two states $(\mathcal P-\hat{\mathcal P})V=(p_1-\hat p_1)(V(s_1)-V(s_2))$, where $p_1$ is the probability of $s_1$,
   and the same holds for $z$. So the two errors differ by one constant factor, the same for every pair $(s,a)$, and any
   common weights give the same best model. (If $V(s_1)=V(s_2)$, the value error is zero for every model.) With three states
   the error of a row has two degrees of freedom, and $z$ and $V$ can measure different ones. In the kick $z=(-1,0,1)$ and
   $V=(9,10,9)$: the model that lands on 0 is right about $z$, and the model that lands on 1 is right about $V$.
2. With the replacement the penalty grows from $k$ to $k+1$ by $2r_{\max}(\varepsilon_m-\gamma^k\varepsilon_\pi)/(1-\gamma)$, so
   the best depth is the first $k$ with $\gamma^k\varepsilon_\pi\le\varepsilon_m$. This is 69, with a penalty of 1689.7, although
   no return exceeds 100. Without the replacement $\sum_t\gamma^t\min(t,k)=\gamma(1-\gamma^k)/(1-\gamma)^2$, so the penalty is
   affine in $\gamma^k$ and has no interior minimum: it falls from 2000 at $k=0$ towards 990. It falls exactly when
   $\varepsilon_\pi>\gamma\varepsilon_m$. Derived for this brief; I did not find it stated elsewhere (search of December 2026).
3. The model's gain is $K=2\hat bP/(1+\hat b^2P)$ with $P=1+2K/\hat b$, and the plant needs $1<K<3$. $K=1$ gives
   $\hat b=\sqrt3$, and $K=3$ gives $3\hat b^2+16\hat b-9=0$, so $(\sqrt{91}-8)/3<\hat b<\sqrt3$. The three designs have the
   multipliers 10/11, 0.966111 and 14/13: each error is harmless alone, and together they destabilize the loop.
4. The loss is $\theta(1-p)+(1-\theta)p$ with $p=3/5$, which is linear in $\theta$ and smallest at $\theta=1$: the model gambles
   and loses 1/5 on average. Subtracting the model's own variance $\theta(1-\theta)$ leaves $(\theta-p)^2+p(1-p)$, with the
   minimum at $\theta=p$. The variance has to be estimated from at least two model samples (Voelcker et al. 2025,
   Proposition 3).
5. Blocked path: promised 0.630249, earned 0, and the last form gives −0.630249, so the first blocked step shows the error.
   Shortcut: promised 0.463291, earned 0.463291, possible 0.630249; the last form gives 0, so data from this policy never
   show the shortcut. Only exploration does.

</details>

## Traps

- *MBPO improves the return monotonically.* Theorem 4.1 of Janner et al. (2019) guarantees an improvement only if the return in
  the model rises by more than a penalty, and for full rollouts at $\gamma=0.99$ the penalty exceeds every possible return once
  the model error passes half a percent (O5).
- *Theory shows that short rollouts are best.* If the model error is measured under the data policy, a bound charges every
  model step for the change of policy too, and the best depth is 0 (Janner et al., Theorem 4.2) or 1 (Hiraoka et al. 2021,
  Theorem 2) whatever the errors are. With the error under the current policy it depends on the errors (Proposition 21.1,
  Exercise 2). The evidence is a measurement on one task, Hopper: depth 1 "retains much of the benefit" (Janner et al.,
  section 6.2).
- *A total variation bound for a density model of a deterministic simulator.* The distance is 1 everywhere, so it says nothing.
- *Proper value equivalence is the largest class that guarantees optimal planning.* This holds only "in the absence of
  additional information" such as $v_\ast$ (Grimm et al. 2021, section 3).
- *Value-aware losses find the right model.* Voelcker et al. (2025, abstract) show that "these losses, as normally used, are
  uncalibrated surrogate losses": with one sample from a stochastic model the minimizer can be wrong (Exercise 4).

## Reading order

| | Source | Read | For | Access |
|---|---|---|---|---|
| 1 | Sutton and Barto, *Reinforcement Learning*, second edition | sections 8.1 to 8.3 | Dyna and the changed mazes | free at incompleteideas.net |
| 2 | Janner et al. 2019, arXiv:1906.08253 | section 4, Appendix A | branched rollouts and what is proved about them | `[in-kb]` |
| 3 | Lobel and Parr 2024, arXiv:2406.16249 | Theorem 1 | the best constant in the simulation lemma | free |
| 4 | Grimm et al. 2020, arXiv:2011.03506; 2021, arXiv:2106.10316 | sections 3 and 4; section 3 | value equivalence; its proper form | `[in-kb]`; free |
| 5 | Farahmand 2018, *Iterative Value-Aware Model Learning* | section 3 | the fit to $V_k$ | `[downloaded]` |
| 6 | Voelcker et al. 2025, arXiv:2505.22772 | section 4.2 | when a sampled value-aware loss is wrong | `[in-kb]` |
| 7 | Lambert et al. 2020, arXiv:2002.04523 | section 4.1 | likelihood against return, measured | `[in-kb]` |
| 8 | Wei et al. 2024, arXiv:2310.06253 | section 4 | a survey with a taxonomy; it finds "no consensus on the aspects of the environment to model" (section 1) | `[in-kb]` |

## Your choices

| Decision | Options | Recommended, and why |
|---|---|---|
| Roadmap, Week 21, *Code*: a PETS-style ensemble (planning with an ensemble of probabilistic networks). Week 22, *Extend*: a MuZero-style model (trained on reward, value and policy only) | leave both out, with the readings on PETS, PlaNet, Dreamer and MuZero, and add a line for the ensemble to `docs/plans/active/DEFERRED_IDEAS.md`; or keep the ensemble, and drop the pendulum and Exercise 5 | Leave both out. No statement uses them, and each model would be the largest program of the slot |
| One slot or two. Decision D2 in `roadmap.md` makes Weeks 21 and 22 one chapter, which is the largest schedule risk of the plan | keep D2, with the core only; or split again, for about two more weeks | Keep D2. A split leaves room for the ensemble, but it separates the identity from the examples that show its point |
| What to cut if one slot is still too small | in this order: the pendulum; the proof of Proposition 21.1; the type of the loop | The cuts lose, in this order, the only evidence on fitted nonlinear models; the reason for the depth rule; and the answer to when model error makes a controller fail, and with it the second half of the opening claim. The first half rests on Theorem 21.1, Proposition 21.2 and the kick, which stay |
| Language. The roadmap lists JAX as a primary language for Weeks 21 to 24, and decision D3 puts REINFORCE and SAC in JAX inside Weeks 21 to 23, where a chapter needs them | NumPy; or NumPy with a JAX twin of `model_error.py` | NumPy. Nothing in this chapter needs gradients, a GPU, REINFORCE or SAC |
| Capstone option 3 (decision-aware models), if it is chosen at the Week 19 gate | report the return alone; or also the type of the loop | Both: near a border the return hides the type |

| Core part | Opening, close | Dyna | Identity, lemma | Depth | Value equivalence | Kick, two modes | Type of the loop | Latent models |
|---|---|---|---|---|---|---|---|---|
| Words, 3,800 in all | 300 | 450 | 700 | 550 | 450 | 650 | 600 | 100 |

## How sure this is

| Statement | Source type | Checked by | Unchecked |
|---|---|---|---|
| Theorem 21.1 | elementary; for action values it is Lemma 2 of Agarwal et al. 2020, arXiv:1906.03804 | proof derived twice; O1; a second program in fractions | nothing |
| Corollary 21.1 | published theorem, shorter proof here; the step to $v_\ast$ is elementary | text of the source; O2; a second program, all extreme cases with three states | nothing |
| Proposition 21.1 and its rule | derived for this brief | proof derived twice; O3, O4; a second program, 6,000 random problems | whether it is in print: five searches. The closest analyses found favor depth 1 for all errors (Hiraoka et al. 2021) and short rollouts always (Fan and Ramadge 2021, arXiv:2009.08586) |
| Proposition 21.2 | published (i, ii), elementary (iii) | text of the source; own proof; a second program | nothing |
| Corollary 21.2 | corollary of relaxed descent | own proof; O10; a second program | nothing |
| Kick, two modes, coin | derived for this repo; Grimm et al. 2020, Appendix A.1.2, has a related three-state example | exact arithmetic, two programs | whether the two-mode plant is in print: two searches |
| Regimes of the cubic plant | derived for this repo | derivation above; O9; a second program | "almost every orbit" below 2/5 rests on the standard theorem for maps whose critical orbits escape |
| Learning curves of Dyna | numerical experiment | a second program gave 4,111, 1,026 and 850 (300, 300 and 200 seeds) | the book's first episode |
| Pendulum | numerical experiment | two other programs for the same design, four runs: 653 to 726 lost loops, 476 to 496 of them linear; smallest rank of a lost model 93 to 109; medians 0.77 to 0.82, 0.02 to 0.09 and 0.18 to 0.36 | other plants, designs and model classes; more seeds |
| Statements without proof | published | statements read in the papers; the identity for latent models in O1 | the other proofs |
