# Week 25 brief: offline and safe reinforcement learning

**In one sentence.** A guarantee is a one-step inequality for a monotone Bellman operator: a set that one step does not
shrink can be kept for ever, and a value estimate that is at most the backup of its own policy never promises more than
this policy earns; the usual discounted safety value satisfies the opposite inequality and can label as safe states from
which a violation is unavoidable. Rewards and safety margins are maximized.

Status 2026-12-24. `roadmap.md` stays the contract; where the brief suggests a change to it, the section *Your choices*
says so.

## Where it sits

Chapter 1 supplies the Bellman operators (Definitions 1.4 and 1.6), their contraction (Theorem 1.3) and the linear
program (Exercise 6); Chapter 2 monotonicity (Proposition 2.1); Chapter 6 the upward bias of a maximum over noisy
estimates (Proposition 6.1); Chapter 15 recursive feasibility (Theorem 15.2). [Week 16](w16_nonlinear_economic_mpc.md)
proves the *comparison lemma* (Lemma 16.1): if $T$ is monotone and $W\le TW$, then $W\le T^nW$ for all $n$.
[Week 18](w18_robust_control.md) treats disturbances, [Week 19](w19_dp_unification.md) the loss of a greedy policy,
[Week 20](w20_rl_tuned_mpc.md) the model error. No later week uses a result proved here.

The [index page](README.md) defines P1 (here with $a=2$, $\lvert u\rvert\le1$ and $\lvert x\rvert\le2$), P2 and P5
(FrozenLake, "the lake" below). Its fact 3 lists the other effects of the discount, for one sentence in the chapter.

## What to prove

### Safe sets (core)

Let $\mathcal X$ be the allowed states, $\mathcal U$ the inputs, $x^+=f(x,u)$ the plant and $\mathrm{Pre}(S)$ the set of
states from which some input leads into $S$. The operator $\mathcal F(S)=\mathcal X\cap\mathrm{Pre}(S)$ is monotone. A
set with $S\subseteq\mathcal F(S)$ *can be kept* (is *controlled invariant*): from each of its states some input leads
into $S$ again.

**Theorem 25.1.**

1. Let $S_\infty$ be the union of all sets with $S\subseteq\mathcal F(S)$. Then $\mathcal F(S_\infty)=S_\infty$, every
   fixed point of $\mathcal F$ lies in $S_\infty$, and $S_\infty$ consists of the states from which some input sequence
   keeps the state in $\mathcal X$ for ever.
2. If $\mathcal X$ is closed, $\mathcal U$ compact and $f$ continuous (finite sets qualify), then $S_0=\mathcal X$,
   $S_{n+1}=\mathcal F(S_n)$ decreases to $S_\infty$.
3. If $\mathcal X_f\subseteq\mathcal F(\mathcal X_f)$, then $\mathcal X_0=\mathcal X_f$,
   $\mathcal X_{N+1}=\mathcal F(\mathcal X_N)$ increases, and every $\mathcal X_N$ can be kept. $\mathcal X_N$ is the
   feasible set of a predictive controller with horizon $N$ and terminal set $\mathcal X_f$. The union is $S_\infty$
   exactly when every state of $S_\infty$ can be steered into $\mathcal X_f$ in finite time inside $\mathcal X$.

| Hypothesis | Without it |
|---|---|
| compact $\mathcal U$, in part 2 | Let the first input choose among corridors of length 1, 2, 3, and so on, each ending in a violation. The start lies in every $S_n$ but not in $S_\infty$. |
| closed $\mathcal X$ and continuous $f$, in part 2 | Add a limit input to the corridors, which makes $\mathcal U$ compact. If it leads out of $\mathcal X$, the conclusion fails as before, and $\mathcal X$ is not closed or $f$ not continuous. |
| $\mathcal X_f\subseteq\mathcal F(\mathcal X_f)$, in part 3 | $\mathcal X_N$ need not grow with $N$, and a predictive controller can lose feasibility. |

<details><summary>Proof (try it first: apply F to the inclusion that you have just proved)</summary>

1. If $S\subseteq\mathcal F(S)$, then $S\subseteq S_\infty$, and monotonicity gives
$S\subseteq\mathcal F(S)\subseteq\mathcal F(S_\infty)$. The union over all such $S$ is
$S_\infty\subseteq\mathcal F(S_\infty)$. Apply $\mathcal F$ to this inclusion: $\mathcal F(S_\infty)$ is itself one of
the sets, so $\mathcal F(S_\infty)\subseteq S_\infty$. A fixed point is one of the sets, so it lies in $S_\infty$. From
a state of $S_\infty=\mathcal F(S_\infty)$ some input leads into $S_\infty$ again, and so on for ever. Conversely, the
states of a run that stays in $\mathcal X$ for ever form a set with $S\subseteq\mathcal F(S)$.

2. $S_1\subseteq S_0$, and monotonicity gives $S_{n+1}\subseteq S_n$ for all $n$. Also
$S_\infty=\mathcal F^n(S_\infty)\subseteq\mathcal F^n(\mathcal X)=S_n$. Let $D$ be the intersection of the $S_n$. It is
enough to show $D\subseteq\mathcal F(D)$, because then $D\subseteq S_\infty$. Every $S_n$ is closed: if $x_k\to x$ and
$f(x_k,u_k)\in S_n$, a subsequence of the $u_k$ converges to some $u\in\mathcal U$, and $f(x,u)\in S_n$ by continuity.
For $x\in D$ the sets $\lbrace u\in\mathcal U: f(x,u)\in S_n\rbrace$ are therefore compact, and they are nonempty and
decreasing in $n$. So they have a common element $u$, and $f(x,u)\in D$.

3. $\mathcal X_0\subseteq\mathcal X_1$ is the hypothesis, and monotonicity gives
$\mathcal X_N\subseteq\mathcal X_{N+1}=\mathcal F(\mathcal X_N)$ for all $N$. So every $\mathcal X_N$ is one of the sets
in part 1. By induction, $\mathcal X_N$ consists of the states from which some inputs keep $x_0,\dots,x_{N-1}$ in
$\mathcal X$ and bring $x_N$ into $\mathcal X_f$. The last claim restates this. ∎

</details>

A *safety filter* applies the input nearest to the proposed one among those that lead into a set that can be kept. With
$S_\infty$ it refuses only inputs after which a violation is unavoidable; a predictive filter with horizon $N$ uses
$\mathcal X_{N-1}$ and can refuse more (O3). With disturbances, $\mathrm{Pre}$ asks for one input that works against all
of them, and part 1 stays true with a feedback policy in place of the input sequence (O15).

*The example to print* is P2 on the lattice $x_1\in\frac12\mathbb Z$, $x_2\in\mathbb Z$, $u\in\lbrace-1,0,1\rbrace$,
with $\lvert x_1\rvert\le p$ ($2p$ an integer) and any speed $x_2$. There

$$S_\infty=\lbrace x: -p+\tfrac12\min(x_2,0)^2\le x_1\le p-\tfrac12\max(x_2,0)^2\rbrace .$$

The bounds are the braking parabolas of continuous time, and $S_n=S_\infty$ first holds at $n=\lfloor\sqrt{4p+1}\rfloor$
(O1). From the states of rest, $\mathcal X_N$ is the part of $S_\infty$ with $\lvert x_2\rvert\le N$. Exact data that
show braking only up to speed $N$ certify the same part (O2): fewer known inputs make $\mathcal F$ smaller, so a
certified set can be too small but never wrong.

### What a discount does (core)

Let $c$ be a bounded continuous margin with $\mathcal X=\lbrace c\ge0\rbrace$, $f$ continuous and $\mathcal U$ compact.
Let $V(x)$ be the largest $\inf_kc(x_k)$ that an input sequence can reach, so that $S_\infty=\lbrace V\ge0\rbrace$. Call
the states of $\mathcal X$ outside $S_\infty$ *doomed*. For $0\lt\gamma\le1$ let

$$(T_\gamma W)(x)=(1-\gamma)c(x)+\gamma\min\lbrace c(x),\max_{u\in\mathcal U}W(f(x,u))\rbrace .$$

Then $V=T_1V$. If $W$ is continuous and $W\le T_1W$, the set $\lbrace W\ge0\rbrace$ can be kept. But learning methods
use the fixed point $V_\gamma$ of $T_\gamma$ for some $\gamma\lt1$ (Fisac et al. 2019), and it satisfies the opposite
inequality.

**Theorem 25.2.**

1. $T_\gamma$ is monotone, and a $\gamma$-contraction for $\gamma\lt1$. For $\gamma=1$ every constant below $\inf c$ is
   a fixed point.
2. $T_1V_\gamma\le V_\gamma$, and $V\le V_{\gamma'}\le V_\gamma\le c$ for $\gamma\lt\gamma'\lt1$, and $V_\gamma\to V$
   pointwise as $\gamma\to1$. So $S_\infty\subseteq\lbrace V_\gamma\ge0\rbrace$: a wrong label always calls a doomed
   state safe.
3. If $S_\infty$ has a boundary point $\bar x$ with $c(\bar x)\gt0$, then $V_\gamma\ge0$ at some doomed states, for
   every $\gamma\lt1$.
4. Scale $c$ so that $c\le1$. Let $c\le-\beta\lt0$ at every state outside $\mathcal X$ that can be entered from
   $\mathcal X$, and let every run from a doomed state leave $\mathcal X$ within $\bar k$ steps, that is
   $S_{\bar k}=S_\infty$. Then $V_\gamma\le1-(1+\beta)\gamma^{\bar k}$ at the doomed states. So
   $\lbrace V_\gamma\ge0\rbrace=S_\infty$ as soon as $(1+\beta)\gamma^{\bar k}\gt1$, and for every $\gamma$ the states
   of $\mathcal X$ with $V_\gamma\gt1-(1+\beta)\gamma^{\bar k}$ are safe.
5. The operator $W\mapsto\min\lbrace c,\gamma\max_uW\circ f\rbrace$ is a $\gamma$-contraction too. For every
   $\gamma\lt1$ its fixed point is 0 on $S_\infty$ and negative elsewhere: it gives the set, but no margin inside.

| Hypothesis | Without it |
|---|---|
| bounded $c$ | The sup-norm distance can be infinite, and then the contraction says nothing. Clipping $c$ at $-1$ and 1 prevents this and changes neither $\mathcal X$ nor $S_\infty$. |
| compact $\mathcal U$, for the limit in part 2 | With margin 1 in the corridors above and $-1$ at their ends, $V_\gamma=1$ at the start for every $\gamma$, but $V=-1$. |
| continuous $c$ and $f$, for the limit in part 2 | Add a limit input that leads to a state with margin $-1$. Then $\mathcal U$ is compact and the values stay the same, and $c$ or $f$ is not continuous. |
| the boundary point in part 3 | If $S_\infty=\mathcal X$, no label is wrong. A lattice has no boundary points, and there a discount close to 1 gives the right labels (O8). |
| the bound $\bar k$ in part 4 | On P1 a start at distance $\varepsilon$ outside $S_\infty$ survives about $\log_2(1/\varepsilon)$ steps, so no $\gamma\lt1$ is exact. |

On P1 the mislabelled strip is negligible, thinner than $10^{-32}$ at $\gamma=0.99$ (O4). It is wide where a violation
comes late and is slight, as on P2 with $p=100$ (O6): a filter that uses the labels for $\gamma=0.99$ lets 3263 of the
10701 safe starts leave the limit (O7). The margin $\beta$ at the failure matters as much as $\gamma$: if every run of
this example ends at its violation with margin $-1$, then $\gamma=0.99$ gives no wrong label (O8).

<details><summary>Proof (try it first: compare T for two discounts at the same function, then use the comparison lemma)</summary>

1. Minimum and maximum do not increase the sup-norm distance, which leaves the factor $\gamma$. Monotonicity can be read
off, and $T_\gamma W\le c$ always. The maximum over a compact set of a continuous function is continuous, so $V_\gamma$
is continuous. For a constant $k\le\inf c$ and $\gamma=1$, $\min\lbrace c,k\rbrace=k$.

2. If $W\le T_1W$ and $W(x)\ge0$, then $c(x)\ge0$, and some input leads to a state where $W$ is at least $W(x)$. So
$\lbrace W\ge0\rbrace$ can be kept. For $\gamma\lt\gamma'$ and every $W$,

$$T_\gamma W-T_{\gamma'}W=(\gamma'-\gamma)\big(c-\min\lbrace c,\max_uW\circ f\rbrace\big)\ge0 .$$

With $\gamma'=1$ and $W=V_\gamma$ this is $T_1V_\gamma\le V_\gamma$. For $\gamma'\lt1$ it gives
$V_{\gamma'}=T_{\gamma'}V_{\gamma'}\le T_\gamma V_{\gamma'}$, and with the comparison lemma
$V_{\gamma'}\le T_\gamma^nV_{\gamma'}\to V_\gamma$. Separating the first step shows $V=T_1V$, where the maximum is read
as a supremum until the end of this part shows that it is attained. With the supremum $T_\gamma$ is a monotone
contraction of all bounded functions, so in the same way $V\le V_\gamma$. Let $W$ be the decreasing limit of $V_\gamma$
as $\gamma\to1$. For fixed $x$ let $m$ be the limit of $\max_uV_\gamma(f(x,u))$. The sets
$\lbrace u: V_\gamma(f(x,u))\ge m\rbrace$ are nonempty, compact and decreasing, so they have a common element, at which
$W(f(x,u))\ge m$. Hence $W=\min\lbrace c,\max_uW\circ f\rbrace$ with the maximum attained. Along the run that follows
maximizing inputs, $W(x)\le W(x_k)\le c(x_k)$ for all $k$. So $W(x)\le V(x)$, which gives $W=V$, and this run attains
$V(x)$. In particular $S_\infty=\lbrace V\ge0\rbrace$.

3. $S_\infty$ is the intersection of the closed sets $\lbrace V_\gamma\ge0\rbrace$, so $\bar x\in S_\infty$ and
$V(\bar x)\ge0$. Monotonicity and $V=T_1V$ give

$$V_\gamma(\bar x)\ge(T_\gamma V)(\bar x)=(1-\gamma)c(\bar x)+\gamma V(\bar x)\ge(1-\gamma)c(\bar x)\gt0 .$$

By continuity $V_\gamma$ and $c$ are positive near $\bar x$, and there are states outside $S_\infty$ near $\bar x$.

4. Let $t(x)\le\bar k$ be the largest number of steps after which a run from $x$ has left $\mathcal X$, and $t=0$ for a
state outside. The claim is $V_\gamma(x)\le1-(1+\beta)\gamma^{t(x)}$. For $t=0$ it is $V_\gamma\le c\le-\beta$. For a
doomed state all successors are doomed or outside, with a smaller $t$, so by induction
$V_\gamma(x)\le(1-\gamma)+\gamma\big(1-(1+\beta)\gamma^{t(x)-1}\big)=1-(1+\beta)\gamma^{t(x)}$.

5. The contraction is clear. The fixed point is the largest value of $\inf_k\gamma^kc(x_k)$ over input sequences. It is
at most 0 because $c$ is bounded. It is attained, because the infimum is upper semicontinuous on the compact set of
input sequences, and so it is 0 exactly when some run has $c(x_k)\ge0$ for all $k$. ∎

</details>

### Learning from recorded data (core)

**Theorem 25.3.** Take a finite MDP with $\gamma\lt1$, estimates $\hat r$ and $\hat{\mathcal P}$ from data, and a
penalty $b(s,a)\ge0$. Let $\hat V$ be the fixed point of $\hat V(s)=\max_a(\hat r+\gamma\hat{\mathcal P}\hat V-b)(s,a)$
and let $\hat\pi$ attain the maximum. If at every $(s,a)$

$$\lvert(\hat r+\gamma\hat{\mathcal P}\hat V)-(r+\gamma\mathcal P\hat V)\rvert\le b ,$$

then $\hat V\le v_{\hat\pi}\le v_\ast$, and $v_\ast-v_{\hat\pi}\le2(I-\gamma P_{\pi_\ast})^{-1}b_{\pi_\ast}$ for every
optimal policy $\pi_\ast$.

Call $b$ *valid* if this holds, and *valid at* $V$ if it holds with $V$ in place of $\hat V$.

| Hypothesis | Without it |
|---|---|
| $b$ valid at every pair, also at the unrecorded ones | An estimate without data can be wrong by the largest possible amount, 1 on the lake, and the policy may choose this pair. |
| $b$ valid at $\hat V$ | Validity at $v_\ast$ is not enough (Exercise 3). |
| both signs of the error | An error from above breaks the promise $\hat V\le v_{\hat\pi}$, one from below the bound on the loss. |
| probability distributions $\hat{\mathcal P}(\cdot\mid s,a)$ | The backup need not be a contraction, and $\hat V$ need not exist. |
| $\gamma\lt1$ | At $\gamma=1$, with rewards and penalties 0, every constant solves the equation for $\hat V$, also one that no policy earns. |

For one fixed function with values in $[0,1]$ and the value 0 at the goal, Hoeffding's inequality and a union bound over
the 44 pairs of the lake allow $b=1.94/\sqrt n$ after $n(s,a)$ recordings, with probability 0.95. But $\hat V$ comes
from the same data, so one needs fresh data in every iteration (Rashidinejad et al. 2021, Algorithm 3) or a finer
argument (Li et al. 2024, Theorem 1).

If $r\ge0$, $\hat V$ may also be cut off at zero. On the lake this matters: without the cut the penalties make the
estimates negative, and a hole, worth 0, looks better than going on (O12).

<details><summary>Proof (try it first: write one inequality for the policy found and one for an optimal policy)</summary>

At the maximizing action,
$\hat V=(\hat r+\gamma\hat{\mathcal P}\hat V-b)(\cdot,\hat\pi)\le(r+\gamma\mathcal P\hat V)(\cdot,\hat\pi)=\mathcal T^{\hat\pi}\hat V$.
The comparison lemma gives $\hat V\le v_{\hat\pi}$. At an optimal action,
$\hat V\ge(\hat r+\gamma\hat{\mathcal P}\hat V-b)(\cdot,\pi_\ast)\ge r_{\pi_\ast}+\gamma P_{\pi_\ast}\hat V-2b_{\pi_\ast}$.
Subtract this from $v_\ast=r_{\pi_\ast}+\gamma P_{\pi_\ast}v_\ast$:

$$(I-\gamma P_{\pi_\ast})(v_\ast-\hat V)\le2b_{\pi_\ast} .$$

The inverse of $I-\gamma P_{\pi_\ast}$ is $\sum_k\gamma^kP_{\pi_\ast}^k$, which has no negative entry, so
$v_\ast-\hat V\le2(I-\gamma P_{\pi_\ast})^{-1}b_{\pi_\ast}$, and $v_{\hat\pi}\ge\hat V$. If $\hat V$ is cut off at zero
and $r\ge0$, then where the cut acts $\hat V=0\le\mathcal T^{\hat\pi}\hat V$, and the lower estimate only improves. ∎

</details>

*The experiment to print* (O12, O13, with the cut) shows what the theorem leaves open. On data from a nearly optimal
policy the method without penalty promises 0.74 and earns 0.16. With $b=1/\sqrt n$ it promises 0 and earns the optimum,
0.54: where all estimates are zero, the maximum picks the smallest penalty, that of the most recorded action. On data
that mostly show a bad action the same penalty earns 0.06, while $b=0.3/\sqrt n$, almost never valid there, earns 0.51.
Both times the loss bound for $1/\sqrt n$ exceeds any possible loss. A valid penalty makes the promise true; it does not
by itself make the policy good.

**Proposition 25.4 (tabular implicit Q-learning, IQL).** Let $\pi_D$ be the policy that recorded the data and
$\frac12\le\tau\lt1$. Let $V_\tau(s)$ be the $\tau$-expectile of $q(a)=(r+\gamma\mathcal PV_\tau)(s,a)$ under
$a\sim\pi_D$, that is the number $m$ with $\tau\mathbb E\max(q-m,0)=(1-\tau)\mathbb E\max(m-q,0)$. Then $V_\tau$ is the
largest value, state by state, among the policies $\pi\propto w\pi_D$ with weights $1-\tau\le w(s,a)\le\tau$. So
$V_{1/2}=v_{\pi_D}$, $V_\tau$ increases with $\tau$ to the best value that recorded actions can reach, and
$V_\tau\le v_{\hat\pi}$ for the policy $\hat\pi$ that is greedy among the recorded actions (O11).

The last inequality needs the exact $r$ and $\mathcal P$. With estimates nothing is subtracted, and the promise breaks
(O12).

<details><summary>Proof (try it first: the defining equation is a weighted mean with the weights τ and 1−τ)</summary>

Write the defining equation as $\mathbb E[w_0(a)(q(a)-m)]=0$ with $w_0=\tau$ where $q\ge m$ and $w_0=1-\tau$ where
$q\lt m$. So $m$ is the mean of $q$ under the policy proportional to $w_0\pi_D$. For any other $w$ with values in
$[1-\tau,\tau]$, $\mathbb E[w(q-m)]\le\mathbb E[w_0(q-m)]=0$, because $w_0$ puts the largest weight on the positive
terms and the smallest on the negative ones. So the mean of $q$ under $w\pi_D$ is at most $m$. (For $\tau\lt\frac12$ the
inequality turns round, and $V_\tau$ is the smallest value.) The backup is therefore the Bellman optimality operator of
the MDP in which the admissible policies are the reweighted ones, and its fixed point is the largest value among them,
attained by $w_0$.

For $\tau=\frac12$ the only policy is $\pi_D$. The interval $[1-\tau,\tau]$ grows with $\tau$, so $V_\tau$ increases.
Every reweighted policy uses recorded actions only, so $V_\tau$ stays below the best value reachable with them. The
policy with weight $\tau$ on a best recorded action and $1-\tau$ on the others tends to the best one as $\tau\to1$, and
values depend continuously on the policy. Finally, a mean of $q$ is at most its largest entry, so
$V_\tau\le\mathcal T^{\hat\pi}V_\tau$, and the comparison lemma gives $V_\tau\le v_{\hat\pi}$. ∎

</details>

### A budget on expected cost (core, without proof)

For a cost $\ell(s,a)$, a budget $\kappa$ and a start distribution $p_0$, let $\rho(s,a)$ be the expected discounted
number of visits, the occupancy measure of Chapter 1. If some policy meets the budget, the linear program

$$\max_{\rho\ge0}\sum_{s,a}r\rho\quad\text{subject to}\quad\sum_a\rho(s',a)=p_0(s')+\gamma\sum_{s,a}p(s'\mid s,a)\rho(s,a),\quad\sum_{s,a}\ell\rho\le\kappa$$

gives an optimal policy $\pi(a\mid s)\propto\rho(s,a)$, and some optimal policy randomizes in at most one state (Altman
1999, Theorems 3.3 and 3.8, finite MDP). The dual asks for $v\ge r-\lambda\ell+\gamma\mathcal Pv$ with a price
$\lambda\ge0$: the inequality of Chapter 1 for a changed reward.

This does not make a policy safe. On the lake with cost 1 for entering a hole and $\kappa=0.05$, an optimal policy
waits: at the start it plays "up", which stays in the top row, with probability 0.77, and earns 0.23. The probability
that it ever falls is 3/17 with and without the budget (O14), because a discounted cost counts late falls less.

## Numbers the companion must reproduce

`python references/briefs/oracles/w25_offline_safe.py` recomputes every row in 5 to 20 s.

| Label | Quantity and setting | Value | How obtained |
|---|---|---|---|
| O1 | P2 lattice, limit $p$ = 4, 25, 100: states in $S_\infty$; steps until nothing changes. Closed form and step formula | 93, 1351, 10701; 4, 10, 20. Right at every state, and for $p$ = 1/2, 1, ..., 30 | set iteration on integers |
| O2 | $p$ = 25: size of $\mathcal X_N$ for $N$ = 1, 3, 5, 9, 10; size of the set certified by data in which braking is recorded up to speed 1, 3, 5 and the other inputs everywhere | 301, 679, 1001, 1349, 1351; 301, 679, 1001, all inside $S_\infty$ | set iteration from below, and from above with the recorded inputs |
| O3 | $p$ = 25: safe state-input pairs; how many of them a predictive filter refuses with $N$ = 5 and 10 | 3505; 1080, of which 374 at states of $\mathcal X_5$, and 0 | counting |
| O4 | P1, $\lvert u\rvert\le1$, $\lvert x\rvert\le2$: radius of $S_n$; of $\mathcal X_N$ from $\lbrace0\rbrace$; limits on the grid of step $2^{-10}$; width of the mislabelled strip, margin $\max(-1,1-\lvert x\rvert/2)$, $\gamma$ = 0.9 and 0.99 | $1+2^{-n}$; $1-2^{-N}$; 1 and $1-2^{-10}$; between $2^{-10}$ and $2^{-9}$, between $2^{-109}$ and $2^{-108}$ | integer counting; exact fractions |
| O5 | The chain of Exercise 2 | folded there | value iteration |
| O6 | P2, $p$ = 100, margin $\max(-1,1-\lvert x_1\rvert/p)$, at $x=(3,14)$, where the limit is violated after 13 steps at the latest: $V_\gamma$ for $\gamma$ = 0.9, 0.99, 0.999; $\gamma$ at which the sign changes | 0.369403, 0.039194, -0.004941; 0.998017 | value iteration, and the sum along the braking path |
| O7 | Same setting: doomed states with $V_\gamma\ge0$; safe starts, of 10701, that leave the limit when $u=1$ passes if $V_\gamma\ge0$ at the next state and is otherwise replaced by the input with the largest next $V_\gamma$ | $\gamma$ = 0.95: 1422, 7253. 0.99: 238, 3263. 0.999: 14, 94. 0.9999: 0, 0 | value iteration, 400 steps from every start |
| O8 | Same setting, part 4 of Theorem 25.2: $\bar k$; threshold for $\gamma$ with $\beta$ = 1/200, and with $\beta$ = 1 for runs that end at the violation; wrong labels just above each threshold, and in the second case at $\gamma$ = 0.99; for $\beta$ = 1/200 and $\gamma$ = 0.99, states with $V_\gamma\gt1-(1+\beta)\gamma^{\bar k}$ | 20; 0.999751, 0.965936; 0, 0, 0; 8123, all safe | time to exit; value iteration |
| O9 | $p$ = 25: zero set of the fixed point in part 5 for $\gamma$ = 0.5, 0.9, 0.99 | $S_\infty$ each time | value iteration |
| O10 | The lake, value at the start: optimum; uniform policy; best without the action "up" | 0.542025932; 0.012356137; 0.189056129 | value iteration; linear program |
| O11 | The lake, exact table, uniform $\pi_D$, $\tau$ = 0.9, 0.99, 0.999, 0.99999: $V_\tau$ at the start; value of its greedy policy; $V_\tau$ for the last $\tau$ without "up" | 0.115389, 0.428270, 0.528739, 0.541891; 0.532480 for 0.9, then the optimum; 0.189041 | expectile by root finding; exact evaluation of the reweighted policy |
| O12 | The lake, 200 random datasets of 1,000 transitions from a policy that plays the optimal action with probability 0.95, otherwise a uniform one; value of this policy; constant in the Hoeffding bound, rounded up; for $b=1/\sqrt n$ the mean loss bound and the share of states with the most recorded action | 0.402; 1.94; 6.4, 1.00; the rest in the next table | simulation, fixed seed |
| O13 | The same with 30,000 transitions from a policy that plays the optimal action with probability 0.40, the opposite direction with 0.55, otherwise a uniform one | 0.030; 2.2, 0.70; the rest in the next table | simulation, fixed seed |
| O14 | Budget program: value per unit of $\kappa$, up to which $\kappa$; for $\kappa$ = 0.05 the value, and the probabilities of "up" and "left" at the start in one optimal policy; probability of ever falling | 4.591471, 0.118051; 0.229574, 0.7695, 0.2305; 3/17 | linear program and its dual; exact fractions |
| O15 | The lake: states from which a fall can be excluded | 0, 1, 2, 3 (top row) and the goal | set iteration |
| O16 to O18 | Exercises 3, 5 and 6 | folded there | exact fractions; eigenvalues |

O12 and O13 draw pairs from the discounted visits of the data policy to the 11 states before the goal or a hole. An
unrecorded pair has penalty 1 and an estimate that stays in place with reward 0. The entries are values at the start,
averaged over 28,000 datasets; the script's 200 give a standard error of at most 0.01 (0.02 for -1.18).

| Method | O12: promise | O12: earns | O13: promise | O13: earns |
|---|---|---|---|---|
| no penalty | 0.74 | 0.16 | 0.60 | 0.45 |
| $b=0.3/\sqrt n$, cut off at zero (valid in about 36 and 6 of 200 datasets) | 0.00 | 0.48 | 0.23 | 0.51 |
| $b=1/\sqrt n$, cut off at zero (valid in about 196 and 195) | 0.00 | 0.54 | 0.00 | 0.06 |
| $b=1/\sqrt n$ without the cut (valid in about 24 and 194) | -1.18 | 0.07 | -0.10 | 0.05 |
| IQL, $\tau=0.9$, greedy among recorded actions | 0.56 | 0.17 | 0.21 | 0.41 |
| the same, reweighted policy of Proposition 25.4 | 0.56 | 0.43 | 0.21 | 0.21 |
| most recorded action | none | 0.54 | none | 0.01 |

Wherever a penalty was valid, both inequalities of Theorem 25.3 held.

## Companion (core)

`experiments/python/week25/`, with NumPy and SciPy; from week 1 it imports `dp.py` and `frozenlake.py`, which needs
Gymnasium.

| File | Contents | Tests |
|---|---|---|
| `safe_set.py` | `predecessor`, `iterate_sets`, `safety_value`, `run_filter`; *only if there is room*, a filter built on Exercise 6 | tier 1: O1 to O5; tier 2: O6 to O9 |
| `offline.py` | `sample_counts`, `estimate_table`, `penalized_value_iteration`, `implicit_q`, `occupancy_program` (with `scipy.optimize.linprog`) | tier 1: O10, O14 to O17; tier 2: O11 to O13 |
| `make_fig.py` | the figures below | none |

No safety library is used. Safety-Gymnasium 1.0.0 requires Gymnasium 0.28.1 and MuJoCo 2.3.3, OmniSafe 0.5.0 requires
Safety-Gymnasium, and this repo pins Gymnasium 1.2.3 and MuJoCo 3.8.1 (PyPI and `uv.lock`, 24 December 2026). The
lattice and the lake take their place. Deep IQL and conservative Q-learning (CQL) are left out: on their usual
locomotion tasks no optimal value is known, so a loss cannot be measured.

## Figures (core)

| | Shows | Pinned by |
|---|---|---|
| 1 | In the plane $(x_1,x_2)$: $S_\infty$ for $p$ = 25 and $\mathcal X_N$ for $N$ = 1, 3, 5, 10 | O1, O2 |
| 2 | In the same plane for $p$ = 100: the doomed states with $V_\gamma\ge0$ at $\gamma$ = 0.95 and 0.99, and the braking path from $(3,14)$ | O6, O7 |
| 3 | True value against promise, one point per method, one panel for O12 and one for O13, with the diagonal; the most recorded action, which promises nothing, as a horizontal line | O12, O13 |

## Exercises

1. (Prove, core) Prove the closed form of $S_\infty$ on the lattice and the number of steps.

<details><summary>Answer (hint: count in i = 2x₁ and j = x₂, and find a quantity that braking conserves)</summary>

The step is $(i,j)\mapsto(i+2j+u,j+u)$ and the limit is $\lvert i\rvert\le2p$. Let $j\ge0$. Every input sequence gives
$i_k\ge i+2jk-k^2$, and the right side is largest at $k=j$, where it is $i+j^2$. So $i+j^2\le2p$ is necessary, for real
inputs with $\lvert u\rvert\le1$ as well. It is sufficient together with $i\ge-2p$: braking keeps $i+j^2$ constant,
since $(i+2j-1)+(j-1)^2=i+j^2$, and at rest $u=0$. For $j\lt0$ use the symmetry. The number of states is the sum of
$4p+1-j^2$ over $j^2\le4p$.

In the same way $S_n$ is given for $j\ge n$ by $-2p\le i\le2p-2jn+n^2$, and for $j\le n$ by the final condition. For
$j\gt n$ it contains $(j-n)^2$ values of $i$ too many, if they are not cut off by $i\ge-2p$. Some of them survive
exactly when $2jn-n^2\le4p$, and $j=n+1$ is the easiest case: $(n+1)^2\le4p+1$. So $S_n=S_\infty$ first holds at
$n=\lfloor\sqrt{4p+1}\rfloor$. ∎

</details>

2. (Implement, core) A chain reaches a violation after $j$ steps and stays there. The margin is 1 before and $-\beta$ at
   the violation. For $\gamma$ = 0.99 and $\beta$ = 1 and 25, up to which $j$ is the label right? Is part 4 of Theorem
   25.2 sharp?

<details><summary>Answer (hint: there is one input, so the recursion is linear)</summary>

$V_\gamma(j)=1-(1+\beta)\gamma^j$, so part 4 holds with equality at $j=\bar k$. The label is right while
$(1+\beta)\gamma^j\gt1$. For $\beta=1$ this holds up to $j=68$, where the value is $-0.009772$; at $j=69$ it is
$+0.000326$. So $j=69$ is labelled safe and its only successor is not: $\lbrace V_\gamma\ge0\rbrace$ cannot even be
kept. For $\beta=25$ the label is right up to $j=324$. The margins 1 and 25 with $\gamma=0.99$ are those of FISOR (Zheng
et al. 2024, arXiv:2401.10700, Appendix D), where 25 was chosen so that the learned values average about zero.

</details>

3. (Derive, core) From state $s$ the only action leads to $g_1$ or $g_2$, with probability ½ each. There one action pays
   1, the other 0, and the run ends. The data show only moves to $g_2$, and never the paying action in $g_1$. The
   estimate for this pair is 0 and its penalty 1; all other penalties are 0. Is $b$ valid at $v_\ast$? With $\gamma$ =
   0.9, what does the method promise at $s$, and what does it earn?

<details><summary>Answer (hint: compute the model error at s for two different functions)</summary>

At $v_\ast$ both successors are worth 1, so the wrong probabilities do no harm: the error at $s$ is 0 and the penalty is
valid. But $\hat V(g_1)=0$, because the penalized choice there is the worthless action, and $\hat V(g_2)=1$. At $\hat V$
the model error at $s$ is $\gamma-\gamma/2=0.45$, and the penalty is 0. The method promises 0.9 and its policy earns
0.45.

</details>

4. (Prove, core) Show that an optimal basic solution of the budget program randomizes in at most one state. Explain why
   on the lake every budget $0\lt\kappa\le0.118$ leaves the probability of a fall at 3/17.

<details><summary>Answer (hint: count rows; then ask how the top row can be left)</summary>

The columns of the positive variables of a basic solution are linearly independent. An unvisited state has a zero row in
all of them. So there are at most as many positive variables as visited states, plus one for the budget. Each visited
state has at least one, so at most one state has two.

On the lake every optimal policy for such a budget plays "up" in states 1, 2 and 3, which stays in the top row, and
mixes "up" with other actions in the start state 0. So the row can be left only from state 0, and only into state 4
below it. If "up" has a probability less than one there, every visit to the row ends in this way with probability one,
and nothing outside the row depends on the mixture. The mixture only changes how long the run waits. So discounted
reward and discounted cost shrink by the same factor, which is why the value is proportional to $\kappa$.

</details>

5. (Prove, core) An expert applies $u=-Kx$ to a controllable pair $(A,B)$. All recorded states lie in a proper subspace
   $S$ that $A-BK$ maps into itself. Show that for any $n-\dim S$ numbers closed under conjugation some gain $\hat K$
   agrees with $K$ on $S$ and gives $A-B\hat K$ these numbers as its other eigenvalues. Try P2 with $K=(0.12,0.70)$,
   data along the slower eigenvector, and the number 1.5.

<details><summary>Answer (hint: add to K a gain that vanishes on S)</summary>

Choose a basis of $S$ and complete it. In these coordinates $A-BK$ is block upper triangular with diagonal blocks
$A_{11}$, $A_{22}$, and $B$ has the blocks $B_1,B_2$. A gain $L=(0,L_2)$ vanishes on $S$, and $A-B(K+L)$ has the
diagonal blocks $A_{11}$ and $A_{22}-B_2L_2$. The pair $(A_{22},B_2)$ is controllable because $(A-BK,B)$ is, so $L_2$
can place its eigenvalues (pole placement: Kellett and Braun 2023, a text of Week 14, Section 3.5.3, Theorem 3.37). ∎

On P2 the expert loop has the eigenvalues 0.776205 and 0.463795, with slower eigenvector $(0.969686,-0.244353)$. The
learner $\hat K=(-0.111898,-0.220256)$ reproduces every recorded input and has the eigenvalues 0.776205 and 1.5. A
perturbation of $10^{-6}$ orthogonal to the data grows to $9.8\cdot10^{-5}$, $5.66\cdot10^{-3}$ and 18.8 after 10, 20
and 40 steps.

</details>

6. (Extend, only if there is room) A function $h$ is a control barrier function (CBF) with rate $\alpha\in[0,1]$ if
   $\max_uh(f(x,u))\ge(1-\alpha)h(x)$ wherever $h\ge0$, and $\lbrace h\ge0\rbrace\subseteq\mathcal X$. Show that
   $\lbrace h\ge0\rbrace$ can be kept. For P1, for which $r$ is $h=r-\lvert x\rvert$ such a function?

<details><summary>Answer (hint: check the edge of the set)</summary>

If $h(x)\ge0$, some input gives $h(x^+)\ge0$, which is $S\subseteq\mathcal F(S)$ for $S=\lbrace h\ge0\rbrace$. On P1 the
best input gives $\lvert x^+\rvert=\max(2\lvert x\rvert-1,0)$. At $\lvert x\rvert=r$ the condition is $r-(2r-1)\ge0$, so
$r\le1$, and then it holds at every smaller $\lvert x\rvert$ and for every rate. Such a function certifies a set that
can be kept. The definition does not say how to find one, and no such set is larger than $S_\infty$.

</details>

## Traps

| False or misleading statement | What is true | Source |
|---|---|---|
| The states where a discounted safety value is at least 0 form the largest safe set. | For $T_\gamma$ they include the largest safe set, and in general doomed states as well. Choudhury et al. 2026 (doi 10.24963/ijcai.2026/470) state equality for a class of operators (Lemma 3.2) and count $T_\gamma$, their rule (9) with the opposite sign, in this class (Proposition 4.1). The chain of Exercise 2 is a counterexample. Rule (9) maps $h=-1$ and the next value $v=(1-\gamma)/\gamma\gt0$ to $q=0$, and their Assumption 3.2 would then require $v\le0$. For their rule (8), the operator in part 5 of Theorem 25.2, equality holds. | Theorem 25.2 |
| A discount close to 1 is enough to get the safe set right. | What counts is $(1+\beta)\gamma^{\bar k}\gt1$. For small $\beta$ the labels are certain only for failures within about $\beta/(1-\gamma)$ steps. | Theorem 25.2 |
| The set of states where a predictive filter is feasible, "using a sufficiently long planning horizon coincides with the explicit safe set" (Wabersich et al. 2023). | True on the lattice of P2 (for $p$ = 25 from $N$ = 10 on). False on P1 with terminal set $\lbrace0\rbrace$: the union of the $\mathcal X_N$ is open, and on a grid the iterations from above and from below stop at different sets. | O2, O4; Borrelli et al. 2017, Remark 10.6 and Example 10.7 |
| A budget on expected discounted cost makes a policy safe. | It bounds an average in which late accidents count less. On the lake no positive budget changes the probability that an optimal policy falls. | O14 |
| A penalty makes the learned policy cautious. | Penalties that push the estimates below 0 make the end of a run attractive, also in a hole. Without the cut at zero the penalty $1/\sqrt n$ earns 0.07 instead of 0.54. | O12 |
| The penalty worked, since it beats the unpenalized method. | Compare with the most recorded action as well. In a bandit it has the better rate when the best arm is played more than half of the time, and it can fail completely otherwise. | O12, O13; Rashidinejad et al. 2021, Proposition 2 |
| CQL learns a lower bound of $Q$. | With a large enough penalty weight, the variant in use bounds the state value of the evaluated policy $\pi$ if the penalized actions are drawn from $\pi$ (Theorem 3.2). $Q$ itself is bounded only without the term that rewards recorded actions (Theorem 3.1). | Kumar et al. 2020 |
| Good coverage is enough for offline learning. | In a finite table, coverage of one optimal policy is enough. With function approximation, realizability and bounded concentrability together are not. | Rashidinejad et al. 2021, Theorem 6; Foster et al. 2022 (arXiv:2111.10919), Theorem 1.1 |
| The learner reproduces the expert, so its loop is good. | On states that the expert never visits it can be anything. | Exercise 5 |

## Reading order

| | Source | For what | Access |
|---|---|---|---|
| 1 | Bertsekas 1972 (doi 10.1109/TAC.1972.1100085), Sections II to IV | the set recursion, with disturbances | [free](https://web.mit.edu/dimitrib/www/Infinite-TimeReachability.pdf) |
| 2 | Borrelli, Bemporad and Morari 2017 (doi 10.1017/9781139061759), Sections 10.1, 10.2 and 11.2 | both iterations, with the double integrator | [free](http://cse.lab.imtlucca.it/~bemporad/publications/papers/BBMbook.pdf) |
| 3 | Fisac et al. 2019 (doi 10.1109/ICRA.2019.8794107), or Chapter 9 of Fisac's thesis | the discounted operator | thesis [free](https://escholarship.org/uc/item/1xh7s61r) |
| 4 | Wabersich et al. 2023 (doi 10.1109/MCS.2023.3291885), first half (known dynamics) | three kinds of safety filter on one example | a free preprint exists |
| 5 | Rashidinejad et al. 2021 (arXiv:2103.12021), Sections 3, 5.1 and 5.2 | penalty against cloning; data splitting | free |
| 6 | Kostrikov et al. 2022 (arXiv:2110.06169), Section 4 | implicit Q-learning | `[in-kb]`, free |
| 7 | Kumar et al. 2020 (arXiv:2006.04779), Section 3.1 | Theorems 3.1 and 3.2 | `[in-kb]`, free |
| 8 | Altman 1999, *Constrained Markov Decision Processes* (doi 10.1201/9781315140223), Chapter 3 | the linear program | [free](https://www-sop.inria.fr/members/Eitan.Altman/PAPERS/h.pdf) |

## Your choices

| Choice | Options | Recommended, with the reason |
|---|---|---|
| *Code* entry of the roadmap ("Run IQL or CQL on a small offline dataset, then implement a simple safety filter or CBF projection") | keep; or exact sets on the lattice, and penalized and implicit value iteration on the lake | the second: every number has a known answer. A deep run can follow as an extension |
| *Write* entry ("Safety filters as MPC layers around learned policies") | keep; or the sentence at the top of this page | the second: the predictive filter is one of three kinds, beside the largest safe set and the CBF |
| *Extend* entry (Safety Gymnasium or OmniSafe) | keep, in a separate environment; or leave it to elective E-B, which names both | leave it: neither installs beside the pinned packages |
| The linear program | half a page here; or elective E-B | here: Chapter 1 introduces the occupancy measure, and no other week uses it |
| The incorrect statement in the first row of *Traps*, in the published chapter | name the paper; or state the fact and the counterexample only | without the name, until its appendix has been read |
| One chapter or two | one; or safe sets and offline learning apart | one: both halves rest on the same inequality, and the core is planned for about 3,200 words of prose |

## How sure this is

| Statement | Source | Checked by | Unchecked |
|---|---|---|---|
| Theorem 25.1 | published: part 1 and, for compact sets, part 2 in Bertsekas 1972 (Propositions 1, 2 and 4); part 3 for linear plants in Borrelli et al. 2017 (Theorem 11.2) | second derivation; O1 to O4 | |
| Closed form and step count on the lattice | derived for this brief | second derivation; exact integers for 61 values of $p$ | |
| Theorem 25.2, contraction and limit | published: Fisac et al. 2019, read as equation (9.7), Theorem 9.1 and Proposition 9.1 of Fisac's thesis | second derivation | the conference version was not read |
| Theorem 25.2, the order in $\gamma$, parts 3 and 4 | derived for this brief; I did not find them stated elsewhere (search of December 2026). Related: the inclusion and a raised level for a shifted operator (Akametalu et al. 2024, arXiv:1809.00706, equations (47) and (51) of version 1); the analogue of part 4 for a failure penalty in a sum of rewards (Massiani et al. 2023, arXiv:2105.12204, Theorem 2); the order in $\gamma$ for a reach-avoid value, where a discount can only shrink the set, and the remark that the safety-only value has no such guarantee (Hsu et al. 2021, arXiv:2112.12288, Theorem 1 and introduction) | second derivation; O4 to O8 | the journal version of Akametalu et al. was not read |
| Theorem 25.2, part 5 | published: in continuous time, with the remark that the value is flat on the set (Choi et al. 2023, arXiv:2310.17180, Section 2.3 of version 5); in discrete time the value 0 on the safe set (Tabbara, Badr and Sibai 2025, arXiv:2511.15238, Section 8 of version 6). The other sections of the second paper treat a reach-avoid operator, and parts 1 to 4 are not in it | second derivation; O9 | |
| Theorem 25.3 | derived for this brief in this form. Published forms: finite horizon, Jin, Yang and Wang 2021 (arXiv:2012.15085, Theorem 4.2); discounted, with one part of the data per iteration, Rashidinejad et al. 2021 (Proposition 4 and Theorem 6); the same data reused, Li et al. 2024 (arXiv:2204.05275, Theorem 1) | second derivation; O12, O13 | |
| Penalty experiment | numerical: one lake, two data policies, 200 datasets each | a second program, written from the description, with other seeds and 28,000 datasets each; the table prints its means | $1/\sqrt n$ has no proof; other sizes and constants |
| Proposition 25.4 | published: monotonicity and limit (Kostrikov et al. 2022, Lemma 2 and Theorem 3), the reweighted policy (Hansen-Estruch et al. 2023, arXiv:2304.10573, Theorem 4.1). The form as a largest value is derived for this brief | second derivation; O11 | |
| Budget program | published (Altman 1999) | O14, with its dual | the theorem numbers are those of the author's free copy |
| Waiting on the lake; Exercises 3 and 5 | derived for this brief | exact fractions in O14 and O16; eigenvalues in O17 | |
| Counterexample to Lemma 3.2 with Proposition 4.1 of Choudhury et al. 2026 | derived for this brief; both statements were read in the proceedings | O5 | the proofs of the paper are in an appendix that I have not seen |
