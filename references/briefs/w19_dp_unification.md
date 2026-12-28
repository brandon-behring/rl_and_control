# Week 19 brief: one-step lookahead as a Newton step on the Bellman equation

**In one sentence.** Choosing the control that minimizes one stage cost plus an approximate value is one Newton step on
the Bellman equation, and what this loses against the optimum depends on the problem: nothing if the error of the value
stays below a threshold in a finite problem, an amount of second order in the error in a linear-quadratic problem whose
resulting loop is stable, and in a general discounted problem only an amount of first order.

Costs are minimized. Status 2026-12-24. `roadmap.md` stays the contract; where the brief suggests a change to it, the
section *Your choices* says so. Parts marked *core* make a chapter of about 3,800 words; *room* means only if there is
room. O1, A1 and so on are rows in the tables of numbers.

## Where it sits

The chapter uses the Bellman operators, the optimal policy and the contraction (Definitions 1.4 and 1.6, Theorems 1.2
and 1.3), monotonicity and constant shift (Proposition 2.1), the Riccati equation (Theorem 13.2), Lyapunov's theorem for
maps (Theorem 14.3), MPC and value descent (Definition 15.1, Lemma 15.1), and Lemma 16.1 (comparison) of
[Week 16](w16_nonlinear_economic_mpc.md). The plants P1 (here with $a=2$), P2 and P4 and Facts 1 and 3 are on the
[index page](README.md). Chapters 1 to 15 do not state three facts, so this chapter states them:

| Fact | Used in |
|---|---|
| $I-\gamma P_\pi$ is invertible; its inverse has nonnegative entries and row sums $1/(1-\gamma)$ | Proposition 19.1 |
| $x^\top Px$ is the least cost over all control sequences, not only over feedbacks | Theorem 19.3 |
| $X=H^\top XH+S$ has exactly one solution for every symmetric $S$ if $H$ is *Schur* (all eigenvalues inside the unit circle); Chapter 12 has positive definite $S$ | Theorem 19.3 |

Other weeks use Theorems 19.1 and 19.3 (Week 20), Lemma 19.2 (21 and 22), Theorem 19.2 (23 and 25) and Proposition 19.2
(17 and 28). The capstone gate falls in this week; the [brief for Weeks 27 and 28](w27-28_capstone_synthesis.md)
describes its memo.

## What to prove

Sources are in the last table of this page.

### The setting (core)

The plant is $x^+=f(x,u)$ on any sets of states and controls. The stage cost $\ell(x,u)\in[0,\infty]$ is infinite for a
forbidden pair, and $0<\gamma\le1$. For a policy $\pi$ write $\ell_\pi(x)=\ell(x,\pi(x))$, $(P_\pi h)(x)=h(f(x,\pi(x)))$
and

$$\mathcal T^\pi h=\ell_\pi+\gamma P_\pi h,\qquad(\mathcal T^\ast h)(x)=\inf_u\big[\ell(x,u)+\gamma h(f(x,u))\big].$$

| Symbol or word | Meaning |
|---|---|
| $v_\pi=\sum_{k\ge0}\gamma^kP_\pi^k\ell_\pi$ | cost of the policy $\pi$ |
| $v_\ast$, $D$ | infimum of the cost over all control sequences; set of states where it is finite |
| greedy | $\pi$ is greedy for $V$ if $\mathcal T^\pi V=\mathcal T^\ast V$; this assumes that the minimum is attained |
| $q_\ast(x,u)$ | $\ell(x,u)+\gamma v_\ast(f(x,u))$ |
| gap $g_\pi$ | $g_\pi(x)=q_\ast(x,\pi(x))-v_\ast(x)$ on $D$, and 0 elsewhere |
| loss of $\pi$ | $v_\pi-v_\ast$ on $D$ |
| span | $\operatorname{sp}(e)=\sup e-\inf e$ |

In a finite Markov decision process with $\gamma<1$ read $h(f(x,u))$ as the expected value of $h$ at the next state, and
use Theorem 1.2 instead of Lemma 19.1 (a). Rewards $r$ become costs $r_{\max}-r$ and values $V$ become
$r_{\max}/(1-\gamma)-V$, which changes neither greedy policies nor losses. In P4, with $\gamma=\tfrac9{10}$, staying in
state B then costs 0 and every other action costs 1.

**Lemma 19.1.** (a) $v_\ast=\mathcal T^\ast v_\ast$. (b) Let $F\ge0$ and $V_N=(\mathcal T^\ast)^NF$. Then $V_N(x_0)$ is
the optimal cost of $N$ steps with the terminal cost $\gamma^NF(x_N)$, and the first control of an optimal plan is
greedy for $V_{N-1}$.

So MPC is greedy for $V_{N-1}$, rollout of a policy $\pi$ is greedy for $v_\pi$, and lookahead with a learned value is
greedy for that value.

<details><summary>Proof (try it first: split off the first control)</summary>

(a) A control sequence from $x$ costs $\ell(x,u_0)$ plus $\gamma$ times the cost of the remaining sequence from
$f(x,u_0)$. Take the infimum over the remaining controls first and over $u_0$ last. (b) The same splitting and induction
over $N$ show that $V_N$ is the optimal cost. An optimal plan that begins with $u_0$ costs $V_N(x)$, and it costs at
least $\ell(x,u_0)+\gamma V_{N-1}(f(x,u_0))\ge(\mathcal T^\ast V_{N-1})(x)=V_N(x)$. So equality holds. ∎

</details>

### What a wrong value costs (core)

**Theorem 19.1 (loss identity).** For every policy $\pi$, on $D$ and with both sides in $[0,\infty]$,

$$v_\pi-v_\ast=\sum_{k\ge0}\gamma^kP_\pi^kg_\pi .$$

So a policy that is greedy for $v_\ast$ is optimal.

**Theorem 19.2 (loss inequality).** Let $V$ be finite exactly on $D$, let $e=V-v_\ast$ there, and let
$\mathcal T^\pi V\le\mathcal T^\ast V+\varepsilon$ with a constant $\varepsilon\ge0$ (zero for a greedy policy). On $D$:

- (a) $0\le g_\pi\le\gamma(P_{\pi_\ast}-P_\pi)e+\varepsilon$, if $\pi_\ast$ is an optimal policy;
- (b) $v_\pi-v_\ast\le\big(\gamma\operatorname{sp}(e)+\varepsilon\big)/(1-\gamma)$, if $\gamma<1$;
- (c) $v_\pi-v_\ast\le\gamma^N\operatorname{sp}(F-v_\ast)/(1-\gamma)$, if $\gamma<1$, $F$ is finite exactly on $D$ and
  $\pi$ is greedy for $V_{N-1}$.

**Corollary 19.1 (no loss below a threshold).** Let $F$ be finite exactly on $D$ and let $g_{\min}>0$ be a lower bound
for all positive values of $q_\ast(x,u)-v_\ast(x)$ with $x\in D$. If $\gamma^N\operatorname{sp}(F-v_\ast)<g_{\min}$,
then every greedy policy for $V_{N-1}$ is optimal, also for $\gamma=1$.

The span appears because adding a constant to $V$ changes no greedy policy; it is at most twice the largest error. Both
results are sharp on P4: every $V$ with $\operatorname{sp}(e)<1$ gives an optimal policy, and a constant $V$, with
$\operatorname{sp}(e)=1$, can lose $9=\gamma/(1-\gamma)$ (O6).

| Hypothesis | What fails without it |
|---|---|
| $\ell\ge0$ | In state $i\ge1$ one can stop at the cost $-(1-1/i)$ or move to $i+1$ for nothing; $\gamma=1$. Then $v_\ast=-1$, and moving on for ever has gap 0 and cost 0. |
| $v_\ast$ is the infimum, not just a solution of $v=\mathcal T^\ast v$ | $x^+=2x+u$ with cost $u^2$ and $\gamma=1$: $3x^2$ is a solution too, and its greedy policy costs $3x^2$. Doing nothing costs 0 (O4). |
| $V$ is infinite outside $D$ | The greedy policy can enter a state from which every continuation costs $\infty$. |
| $\gamma<1$ in (b) and (c) | The errors add up for ever (Exercise 1). |
| $g_{\min}>0$ | It holds in finite problems. With continuous controls the positive values usually have the infimum 0. Then there is no threshold, only an order in the error (Theorem 19.3, Example 19.2). |

<details><summary>Proof of Theorem 19.1 (try it first: add the gaps along the trajectory, and never subtract infinity)</summary>

Everywhere $v_\ast+g_\pi=\ell_\pi+\gamma P_\pi v_\ast$: on $D$ this defines the gap, and elsewhere both sides are
infinite by Lemma 19.1 (a). Add $\gamma^kP_\pi^kg_\pi$ to both sides for $k=1,\dots,n-1$ in turn, and each time use the
same equation, $k$ steps further along the trajectory, for the last two terms on the right:

$$v_\ast+\sum_{k<n}\gamma^kP_\pi^kg_\pi=\sum_{k<n}\gamma^kP_\pi^k\ell_\pi+\gamma^nP_\pi^nv_\ast .$$

Drop the last term and let $n\to\infty$: $v_\ast+\sum_k\gamma^kP_\pi^kg_\pi\ge v_\pi$. This settles the states of $D$
with $v_\pi(x)=\infty$. If $v_\pi(x)<\infty$, then at $x$
$0\le\gamma^nP_\pi^nv_\ast\le\gamma^nP_\pi^nv_\pi=\sum_{k\ge n}\gamma^kP_\pi^k\ell_\pi\to0$, and the limit is an
equality. A policy that is greedy for $v_\ast$ has gap 0 by Lemma 19.1 (a). ∎

</details>

<details><summary>Proof of Theorem 19.2 and Corollary 19.1 (try it first: write the cost of an action followed by V with the help of q and e)</summary>

Let $x\in D$ and $x^\pi=f(x,\pi(x))$. Let $u$ satisfy $q_\ast(x,u)\le v_\ast(x)+\delta$ with $\delta\ge0$. Then
$f(x,u)\in D$, so $(\mathcal T^\ast V)(x)<\infty$. Hence $V(x^\pi)<\infty$ and $x^\pi\in D$. On $D$ we have
$V=v_\ast+e$, so $(\mathcal T^\pi V)(x)\le(\mathcal T^\ast V)(x)+\varepsilon$ says

$$q_\ast(x,\pi(x))+\gamma e(x^\pi)\le q_\ast(x,u)+\gamma e(f(x,u))+\varepsilon\le v_\ast(x)+\delta+\gamma e(f(x,u))+\varepsilon ,$$

that is, $0\le g_\pi(x)\le\gamma\big(e(f(x,u))-e(x^\pi)\big)+\varepsilon+\delta$. For (a) take $u=\pi_\ast(x)$ and
$\delta=0$. For (b) the right side is at most $\gamma\operatorname{sp}(e)+\varepsilon+\delta$ for every $\delta>0$. The
trajectory stays in $D$, so Theorem 19.1 gives a geometric series. For (c), $\mathcal T^\ast$ is monotone, and
$\mathcal T^\ast(h+c)=\mathcal T^\ast h+\gamma c$ for constants $c$. So $v_\ast+m\le F\le v_\ast+M$ implies
$v_\ast+\gamma^{N-1}m\le V_{N-1}\le v_\ast+\gamma^{N-1}M$, and (b) applies to $V_{N-1}$. For the corollary, the same
inequality gives $g_\pi\le\gamma\operatorname{sp}(V_{N-1}-v_\ast)\le\gamma^N\operatorname{sp}(F-v_\ast)<g_{\min}$, so
$g_\pi=0$ on $D$. ∎

</details>

### The Newton step (core)

Newton's method for $V-\mathcal T^\ast V=0$ replaces $\mathcal T^\ast$ by an affine map that touches it at $V$, and
solves the affine equation.

**Proposition 19.1.** (a) Let $\gamma<1$, let $\ell$ and $V$ be bounded, and let $\pi$ be greedy for $V$. Then
$\mathcal T^\ast U\le\mathcal T^\ast V+\gamma P_\pi(U-V)$ for every bounded $U$, with equality at $U=V$. The affine
equation $U=\mathcal T^\ast V+\gamma P_\pi(U-V)$ has exactly one bounded solution, the cost of $\pi$:

$$v_\pi=V+(I-\gamma P_\pi)^{-1}(\mathcal T^\ast V-V).$$

(b) For a linear plant with quadratic cost and $\gamma=1$, let $\mathcal R$ be the Riccati map, $\tilde K$ the greedy
gain for $\tilde P\succeq0$ and $H=A-B\tilde K$. The derivative of $\mathcal R$ at $\tilde P$ is $E\mapsto H^\top EH$,
and the affine equation is $X=H^\top XH+Q+\tilde K^\top R\tilde K$. If $H$ is Schur, its only solution is the cost
matrix of $u=-\tilde Kx$. Otherwise a solution need not be a cost.

On P1 with $\tilde P=\tfrac12$ the greedy loop is $x^+=\tfrac43x$. Its cost is infinite, but the affine equation has the
root $-\tfrac{13}7$ (O4). So the Newton step is the cost of the greedy policy only after a test: $\gamma<1$ and bounded
functions in (a), a Schur loop in (b).

<details><summary>Proof (try it first: a minimum of affine functions lies below each of them)</summary>

(a) $\mathcal T^\ast U\le\mathcal T^\pi U=\mathcal T^\pi V+\gamma P_\pi(U-V)$, and $\mathcal T^\pi V=\mathcal T^\ast V$.
In the sup norm $\gamma P_\pi$ has norm at most $\gamma<1$, so $\sum_k\gamma^kP_\pi^k$ is the inverse of
$I-\gamma P_\pi$. For a finite problem each $P_\pi^k$ has nonnegative entries and row sums 1, which gives the first fact
listed in *Where it sits*. The affine equation says $U=\mathcal T^\pi U$, so its solution is $v_\pi$; subtract $V$ on
both sides for the formula. (b) $\mathcal R(\tilde P)$ is the minimum over $K$ of
$Q+K^\top RK+(A-BK)^\top\tilde P(A-BK)$. So its derivative is the derivative at the minimizing $K$ (Fact 1). For a Schur
matrix $H$ the solution is unique by tool 1 in the proof of Theorem 19.3, and the cost matrix solves the equation. ∎

</details>

**Theorem 19.3 (linear-quadratic problems).** Let $x^+=Ax+Bu$, $\ell=x^\top Qx+u^\top Ru$, $Q\succeq0$, $R\succ0$,
$\gamma=1$, $(A,B)$ stabilizable and $(A,Q^{1/2})$ detectable. Take $P$ and $K$ from Theorem 13.2 and put
$M=R+B^\top PB$. (A discount $\gamma<1$ leads to the same problem with $\sqrt\gamma A$ and $\sqrt\gamma B$; then
$\sqrt\gamma H$ takes the place of $H$ below.)

- (a) $v_\ast(x)=x^\top Px$ and $q_\ast(x,u)-v_\ast(x)=(u+Kx)^\top M(u+Kx)$.
- (b) A gain $\tilde K$ with the loop $H=A-B\tilde K$ costs
  $x^\top Px+\sum_{k\ge0}\lvert M^{1/2}(\tilde K-K)H^kx\rvert^2$. This is finite for every $x$ exactly when $H$ is
  Schur.
- (c) The greedy gain for $\tilde P\succeq0$ satisfies $\tilde K-K=(R+B^\top\tilde PB)^{-1}B^\top(\tilde P-P)(A-BK)$. So
  its loss is of second order as $\tilde P\to P$.
- (d) $\mathcal R^N(\tilde P)\to P$ for every $\tilde P\succeq0$. So the loop of $N$-step lookahead is stable for all
  large $N$, and its loss tends to 0.
- (e) *(room)* One state: a closed form for the loss of $N$-step lookahead, folded below.

On P1 without terminal cost the loops for $N=1,2,3,4$ are $2,1,\tfrac12,\tfrac25$; the cost exceeds the optimum by 2.3 %
for $N=3$ and by 0.05 % for $N=4$ (O2).

**Example 19.1 (a longer lookahead can destabilize).** Take $x_1^+=3x_2+u$, $x_2^+=x_2-u$, $Q=I$, $R=1$ and the terminal
cost $x_2^2$. One step gives a loop with spectral radius $\tfrac12$, two steps give $\tfrac{10}7$, three give
$\tfrac7{18}$, and every longer lookahead is stable (O8).

**Example 19.2 (first order and no better).** Take $x^+=u$ with cost $u^2/2$ and $\gamma=\tfrac9{10}$, so $v_\ast=0$.
For $V(x)=\sin(\omega x)/(0.9\omega^2)$ the loss is 2.458 times the largest $\lvert V\rvert$, for every $\omega>0$. For
$V(x)=\varepsilon\sin x$ it is about $4.05\varepsilon^2$ (O9). In the first case the error is small and its second
derivative is not; in the second case, as in (c), both are small.

| Hypothesis of Theorem 19.3 | What fails without it |
|---|---|
| $(A,B)$ stabilizable | $v_\ast$ is infinite for some states. |
| $(A,Q^{1/2})$ detectable | Finite cost does not imply stability: with cost $u^2$ alone on P1's plant, $P=0$ and the optimal loop is $x^+=2x$. |
| $R\succ0$ | $M$ can be singular, and then the optimal gain is not unique. |
| one state in (e) | Example 19.1: with two states the test $\theta<1$ has no counterpart, and stability is not monotone in $N$. |

<details><summary>Proof of Theorem 19.3 (try it first: for (a) compare with N steps without terminal cost, for (b) use Theorem 19.1)</summary>

*Tool 1.* If $H$ is Schur and $S$ symmetric, $X=\sum_k(H^\top)^kSH^k$ solves $X=H^\top XH+S$. The difference $Y$ of two
solutions satisfies $Y=(H^\top)^kYH^k\to0$, so there is only one.

*Tool 2.* If a trajectory has finite cost, then $x_k\to0$. By detectability there is $L$ with $A-LQ^{1/2}$ Schur. Then
$x_{k+1}=(A-LQ^{1/2})x_k+(LQ^{1/2}x_k+Bu_k)$, and the second bracket is square summable because $R\succ0$. So $x_k\to0$.

(a) The first $N$ stages of any control sequence cost at least $x^\top\mathcal R^N(0)x$, which tends to $x^\top Px$ by
Theorem 13.2. The feedback $-Kx$ attains $x^\top Px$: its loop is Schur, the Riccati equation says that $P$ solves the
evaluation equation, and by tool 1 nothing else does. Completing the square in $q_\ast(x,u)$ with $MK=B^\top PA$ and the
Riccati equation gives the second formula.

(b) The formula is Theorem 19.1 with the gap from (a). If $H$ is Schur, the sum converges. If the cost is finite for
every $x$, then $H^kx\to0$ for every $x$ by tool 2, so $H$ is Schur.

(c) Subtract $(R+B^\top\tilde PB)K=B^\top PA+B^\top(\tilde P-P)BK$ from $(R+B^\top\tilde PB)\tilde K=B^\top\tilde PA$.
For $\tilde P$ near $P$ the loop is near $A-BK$, so the sum in (b) is bounded by a constant times
$\lvert\tilde P-P\rvert^2\lvert x\rvert^2$.

(d) $\mathcal R^N(0)\preceq\mathcal R^N(\tilde P)$ by monotonicity, and $x^\top\mathcal R^N(\tilde P)x$ is at most the
cost of $N$ steps of $-Kx$ followed by $\tilde P$, which is $x^\top Px+x_N^\top(\tilde P-P)x_N$. Both bounds tend to
$x^\top Px$. So the greedy gain for $\mathcal R^{N-1}(\tilde P)$ tends to $K$, and (b) and (c) apply. ∎

</details>

<details><summary>Theorem 19.3 (e), room (try the proof first: in the coordinate w of Fact 1 the Riccati map is a multiplication)</summary>

*Statement.* One state, $ab\ne0$, $q>0$: let $\bar p<0<p_\ast$ be the fixed points of $\mathcal R$, $\mu_\ast$ the
optimal multiplier and $w(p)=(p-p_\ast)/(p-\bar p)$. The loop of $N$-step lookahead with the terminal cost $px^2$,
$p\ge0$, is stable exactly when $\theta=\mu_\ast^{2(2N-1)}w(p)^2<1$, and then it costs
$(p_\ast-\bar p)\theta/(1-\theta)$ times $x^2$ more than the optimum.

*Proof.* Put $\psi(p)=r+b^2p$. Then $\mathcal R(p)=q+a^2rp/\psi(p)$, the greedy loop has the multiplier
$\mu(p)=ar/\psi(p)$, and

$$\mathcal R(p)-\mathcal R(p')=\frac{a^2r^2(p-p')}{\psi(p)\psi(p')} .$$

With $p=p_\ast$ and $p'=\bar p$ this says $\psi(p_\ast)\psi(\bar p)=a^2r^2$. Taking $p'=p_\ast$ and then $p'=\bar p$ and
dividing the two equations gives $w(\mathcal R(p))=w(p)\psi(\bar p)/\psi(p_\ast)=\mu_\ast^2w(p)$. Now let $k$ be the
greedy gain for $p\ge0$, $\mu=\mu(p)$, and $\hat p=q+rk^2+\mu^2\hat p$. Let $p'$ be a fixed point with greedy gain $k'$.
Completing the square, $q+rk^2+\mu^2p'=p'+\psi(p')(k-k')^2$, and $k-k'=abr(p-p')/(\psi(p)\psi(p'))$. So

$$(1-\mu^2)(\hat p-p')=\frac{a^2b^2r^2(p-p')^2}{\psi(p)^2\psi(p')} .$$

Dividing the equations for $p'=p_\ast$ and $p'=\bar p$ gives $w(\hat p)=\mu_\ast^2w(p)^2$. Since
$1-w(\hat p)=(p_\ast-\bar p)/(\hat p-\bar p)$, the equation for $\bar p$ becomes $1-\mu^2=c(1-\mu_\ast^2w(p)^2)$ with
some $c>0$, by continuity also where $\mu^2=1$. So the loop is stable exactly when $\mu_\ast^2w(p)^2<1$. The first $N-1$
steps of lookahead multiply $w$ by $\mu_\ast^{2(N-1)}$, so $w(\hat p)=\theta$ for the $N$-step loop. Solve this for
$\hat p-p_\ast$. ∎

</details>

<details><summary>Proofs of the examples (try them first: diagonal matrices stay diagonal; substitute z for the product of frequency and control)</summary>

*Example 19.1.* For the terminal weight $\operatorname{diag}(p,s)$ the greedy loop has the eigenvalues $0$ and
$(1+4p)/(1+p+s)$, so it is stable exactly when $s>3p$. The Riccati map sends $\operatorname{diag}(p,s)$ to
$\operatorname{diag}\big(1,1+9p+s-(s-3p)^2/(1+p+s)\big)$. From $(p,s)=(0,1)$ this gives $(1,\tfrac32)$, where
$\tfrac32<3$, and then $(1,\tfrac{76}7)$. With $p=1$ the second entry follows $s\mapsto(18s+11)/(s+2)$, which increases
and sends 3 to 13, so all later loops are stable. Value iteration converges fast near $P$: its derivative
$E\mapsto H_\ast^\top EH_\ast$, $H_\ast=A-BK$, has the spectral radius $(2-\sqrt3)^2=0.0718$. But it sends $E=I$ to a
matrix of norm 14, so an error can grow before it shrinks.

*Example 19.2.* With $z=\omega u$ the greedy control minimizes $(z^2/2+\sin z)/\omega^2$. So $z=-d$ with
$d=\cos d=0.739085$, in every state. Each step costs $d^2/(2\omega^2)$, in all $5d^2/\omega^2$, and
$\max\lvert V\rvert=1/(0.9\omega^2)$. The quotient is $4.5d^2$. For $V=\varepsilon\sin x$ the control is
$-0.9\varepsilon+O(\varepsilon^3)$, and the loss is $5\cdot0.81\varepsilon^2$ to leading order. ∎

</details>

### Relaxed descent (core)

**Lemma 19.2.** Let $\beta>0$, and let $V\ge0$ be finite on a set $S$ that the loop of $\pi$ does not leave. If
$V(x)\ge\beta\ell_\pi(x)+\gamma V(f(x,\pi(x)))$ on $S$, then $\beta v_\pi\le V$ on $S$. If moreover $\gamma=1$,
$\ell_\pi(x)\ge\alpha_3(\lvert x\rvert)$, and $S$ and $V$ satisfy the other hypotheses of Theorem 14.3, the origin is
asymptotically stable and attracts all of $S$.

Lemma 15.1 is the case $\beta=1$. With $\beta<1$ the value may fall by less than the stage cost, and the price is the
factor $1/\beta$.

**Theorem 19.4 (relative error; the proof is Exercise 3).** Let an optimal policy exist, and let
$v_\ast(x)\le C\inf_u\ell(x,u)$ on $D$ with a constant $C\ge1$. Let
$(1-\varepsilon_-)v_\ast\le V\le(1+\varepsilon_+)v_\ast$ with $0\le\varepsilon_-<1$ and $\varepsilon_+\ge0$, and let
$\pi$ be greedy for $V$. If

$$\beta=\frac{1-C\varepsilon_--(C-1)\varepsilon_+}{1-\varepsilon_-}>0 ,$$

then $v_\ast(x)-\gamma v_\ast(f(x,\pi(x)))\ge\beta\ell_\pi(x)$ and $v_\pi\le v_\ast/\beta$ on $D$.

If both errors equal $\varepsilon$, the condition is $\varepsilon<1/(2C-1)$, and no larger number would do (O10). The
growth constant $C$ compares the whole cost to come with the cost of the present step. For $Q\succ0$ it is the largest
eigenvalue of $Q^{-1/2}PQ^{-1/2}$. P1 has $C=2+\sqrt5$, so there the value may be wrong by 13 %.

| Hypothesis of Theorem 19.4 | What fails without it |
|---|---|
| relative error, with $\varepsilon_-<1$ | An absolute bound on the error is not enough when $\gamma=1$: the loss can be infinite (Exercise 1). |
| $v_\ast\le C\inf_u\ell$ | A singular $Q$ usually has no such $C$. Then only Theorem 19.3 (d) is left, without a number for $N$. |
| $\beta>0$ | In the sharp example of Exercise 3 the greedy policy then has infinite cost. |

<details><summary>Proof of Lemma 19.2 (try it first: add the inequality along the trajectory)</summary>

$Th=\beta\ell_\pi+\gamma P_\pi h$ is monotone and $V\ge TV$ on $S$. By Lemma 16.1 with the inequalities reversed,
$V\ge T^nV\ge\beta\sum_{k<n}\gamma^kP_\pi^k\ell_\pi$. Let $n\to\infty$. For $\gamma=1$, $V$ falls by at least
$\beta\alpha_3(\lvert x\rvert)$ in each step, which is the decrease in Theorem 14.3. ∎

</details>

### What the discount does to the loop (core)

**Theorem 19.5 (threshold).** Let $x^+=ax+bu$ with cost $\sum_k\gamma^k(qx_k^2+ru_k^2)$, $b\ne0$, $q,r>0$ and
$0<\gamma\le1$. If $\lvert a\rvert\le1$, the optimal loop is stable for every $\gamma$. If $\lvert a\rvert>1$, it is
stable exactly for

$$\gamma>\gamma_c=\frac{(\lvert a\rvert-1)r}{b^2q+\lvert a\rvert(\lvert a\rvert-1)r} .$$

On P1, $\gamma_c=\tfrac13$ (O11). The cost is finite on both sides of the threshold, because that needs only
$\gamma\mu^2<1$ for the multiplier $\mu$ of the loop. Fact 3 lists the other effects of a discount.

| Hypothesis of Theorem 19.5 | What fails without it |
|---|---|
| $q>0$ | With $q=0$ the optimal control is 0. So for $\lvert a\rvert>1$ the loop is unstable at every discount. |
| one state | With two states the good discounts need not form an interval (O12). For a pole on a cart, Exercise 7 finds a discount below which the optimal loop is always unstable. |

<details><summary>Proof (try it first: write the Riccati equation as an equation for the product of discount, squared b and p)</summary>

Multiply $p=q+\gamma a^2rp/(r+\gamma b^2p)$ by $\gamma b^2$ and divide by $\gamma X$, where $X=\gamma b^2p>0$:

$$\frac1\gamma=\frac{b^2q}X+\frac{a^2r}{r+X} .$$

The right side decreases in $X$, so $X$ increases with $\gamma$, and $\lvert\mu\rvert=\lvert a\rvert r/(r+X)$ does not
increase. The loop is stable exactly when $X>(\lvert a\rvert-1)r$. For $\lvert a\rvert\le1$ this always holds. For
$\lvert a\rvert>1$ put $X=(\lvert a\rvert-1)r$ into the equation:
$1/\gamma_c=b^2q/((\lvert a\rvert-1)r)+\lvert a\rvert$. ∎

</details>

**Theorem 19.6 (an exact diagram; its proof is *room*).** Take $x^+=2x/(1+x^2)+u$ with cost
$\sum_k\gamma^k(x_k^2+u_k^2)$ and $0<\gamma<1$. A steady state $\bar x\ne0$ of the optimal loop has
$\lvert\bar x\rvert<1$ and

$$\gamma=\gamma_{ss}(\bar x^2),\qquad\gamma_{ss}(s)=\frac{1+s-s^2-s^3}{3-s+5s^2+s^3} .$$

As $\bar x$ goes from 0 to 1, $\gamma_{ss}$ rises from $\tfrac13$ to $\gamma_f=0.383036$ at $\bar x_f=0.454735$ and then
falls to 0. Every optimal orbit converges:

| Discount | Limit of the orbit from $x_0\ne0$; the sign is that of $x_0$ |
|---|---|
| $\gamma\le\tfrac13$ | $\pm\bar x$, where $\bar x$ is the only positive solution |
| $\tfrac13<\gamma<\gamma_f$, two solutions $\bar x_1<\bar x_2$ | $\pm\bar x_2$ if $\bar x_1<\lvert x_0\rvert<1/\bar x_1$; 0 if $\lvert x_0\rvert<\bar x_1$ or $\lvert x_0\rvert>1/\bar x_1$; $\pm\bar x_1$ at the two ends |
| $\gamma=\gamma_f$ | $\pm\bar x_f$ if $\bar x_f\le\lvert x_0\rvert\le1/\bar x_f$; 0 otherwise |
| $\gamma>\gamma_f$ | 0 |

So the origin loses stability at $\tfrac13$, the threshold for $a=2$, in a subcritical pitchfork: the branch of steady
states that starts there is unstable and turns back at $\gamma_f$. Between $\tfrac13$ and $\gamma_f$ the start decides
where the optimal loop ends.

<details><summary>Where the formula comes from (core; try it first: move one state of a constant path)</summary>

Write $a(x)=2x/(1+x^2)$. If staying at $\bar x$ is optimal, then moving only $x_1$ from $\bar x$ to $y$ cannot reduce
the cost. The terms that change are $(y-a(\bar x))^2+\gamma y^2+\gamma(\bar x-a(y))^2$. Their derivative at $y=\bar x$
vanishes: with $m=a(\bar x)-\bar x$,

$$m=\gamma\big(\bar x+a'(\bar x)m\big).$$

Insert $m=\bar x(1-s)/(1+s)$ and $a'(\bar x)=2(1-s)/(1+s)^2$ with $s=\bar x^2$, and solve for $\gamma$. The derivative
of $\gamma_{ss}$ has the numerator $-4(s+1)(s^3-s^2+5s-1)$, whose only zero in $[0,1]$ is $s_f=0.206783$.

</details>

<details><summary>Proof of the table (room; try it first: orbits are monotone, and the formula gives the direction of the first step)</summary>

Write $c$ for the optimal loop. The drift $a$ is odd, increases on $[0,1]$ from 0 to 1, and $a(1/x)=a(x)$.

*Reduction to the unit interval.* Let $V_0=0$ and $V_{n+1}=\mathcal T^\ast V_n$. These functions are even, and
$V_n(y)-V_n(1/y)=y^2-y^{-2}>0$ for $y>1$ and $n\ge1$. So for $z=a(x)\in[0,1]$ a next state $y<0$ can be replaced by $-y$
and a next state $y>1$ by $1/y$ without extra cost (note $y+1/y\ge2\ge2z$), and $\min_y[(y-z)^2+\gamma V_n(y)]$ is
attained in $[0,1]$. Going to 0 in one step costs $x^2+a(x)^2\le2$, so $V_n\le v_\ast\le V_n+2\gamma^n$ on $[0,1]$.
Hence $v_\ast$ is continuous there, and the optimal next states are the minimizers of $(y-z)^2+\gamma v_\ast(y)$ in
$[0,1]$.

*Monotone orbits.* By induction over $n\ge1$, $V_n(x')-V_n(x)\ge x'^2-x^2$ for $0\le x<x'\le1$: for a smaller $z$
replace a minimizer $y$ by $\min(y,z)$. The same then holds for $v_\ast$. So for $z>0$ a minimizer satisfies $0<y<z$: a
small step down from $z$ or up from 0 lowers the sum. Adding the optimality of $y$ for $z$ and of $y'$ for $z'$ gives
$(y'-y)(z'-z)\ge0$. So $c$ is nondecreasing on $(0,1]$, orbits in $(0,1]$ are monotone, and they converge. By continuity
it is optimal to stay at the limit, so the limit is 0 or satisfies the formula. For $\gamma>\gamma_f$ only 0 is left.

*Convexity.* Let $\gamma\le\tfrac25$ and $\kappa=6-4\sqrt2$; then $1/\kappa=\tfrac32+\sqrt2$ is the largest value of
$\lvert a''\rvert$ on $[0,1]$. Claim: $\tfrac12V_n'=\eta_n$ with $\eta_n(x)=x+a'(x)m_n(x)$, where $m_n$ is nondecreasing
and $0\le m_n\le\kappa$. This holds for $n=1$ with $m_1=0$. If it holds for $n$, then $\eta_n$ is increasing, because
$m_n$ and $a'$ are nonnegative, $m_n$ does not decrease and $m_n\lvert a''\rvert\le1$. So there is one minimizer $y$, it
satisfies $z-y=\gamma\eta_n(y)$, and the envelope theorem gives the claim for $n+1$ with $m_{n+1}(x)=a(x)-y$, which
again does not decrease. Its largest value $m$ belongs to $x=1$, so $m=\gamma\eta_n(1-m)$. If $m>\kappa$, then
$m\le\gamma\eta_n(1-\kappa)\le\gamma(1-\kappa+\kappa a'(1-\kappa))<0.8473\gamma<\kappa$, a contradiction. In the limit
$v_\ast$ is convex on $[0,1]$, so $c$ is unique and continuous there, and $m(x)=a(x)-c(x)=\gamma\eta(c(x))$ with the
increasing function $\eta(x)=x+a'(x)m(x)$.

*Direction.* If $c(x)>x$, then $m(x)>\gamma\eta(x)$, that is, $m(x)(1-\gamma a'(x))>\gamma x$. Since $a(x)-x>m(x)$ and
$\gamma a'(x)<1$, also $(a(x)-x)(1-\gamma a'(x))>\gamma x$, and this says $\gamma<\gamma_{ss}(x^2)$. If $c(x)<x$, all
signs turn around. So the state grows exactly where $\gamma_{ss}(x^2)>\gamma$, falls exactly where
$\gamma_{ss}(x^2)<\gamma$, and stays where they are equal. Since $c$ does not decrease, no orbit crosses a steady state,
and the shape of $\gamma_{ss}$ gives the rows with $\gamma\le\gamma_f$ for $0<x_0\le1$. For $x_0>1$ use
$c(x_0)=c(1/x_0)$, and for $x_0<0$ the symmetry. ∎

</details>

### The average cost (core)

**Proposition 19.2.** Keep the hypotheses of Theorem 19.3, and let $x^+=Ax+Bu+w$ with independent noise $w$ of mean 0
and covariance $W$. Let $P_\gamma$ and $K_\gamma$ belong to the discount $\gamma$. Policies may use all past and present
states.

- (a) For $\gamma<1$ the least expected cost is
  $v_\gamma(x)=x^\top P_\gamma x+\tfrac{\gamma}{1-\gamma}\operatorname{tr}(P_\gamma W)$, and $u=-K_\gamma x$ attains it.
- (b) As $\gamma\to1$, $P_\gamma\to P$ and $(1-\gamma)v_\gamma(x)\to\operatorname{tr}(PW)$ for every $x$. This is the
  average cost per step of $u=-Kx$, and no policy has a smaller one (upper limit of the averages).

On P2 with $W=I$ the limit is 4.9546 (O16).

| Hypothesis of Proposition 19.2 | What fails without it |
|---|---|
| independent noise | Noise that is correlated in time can be predicted, and then a better policy exists. |
| $(A,Q^{1/2})$ detectable | The least average cost can belong to a loop that diverges: with cost $u^2$ alone on P1's plant it is 0. |

<details><summary>Proof (try it first: for (a) take n stages and let n grow; for (b) bound a discounted sum by the averages)</summary>

(a) Let $\Pi_0=0$ and $\Pi_{j+1}=\mathcal R_\gamma(\Pi_j)$ with the Riccati map for discount $\gamma$. By backward
induction the least expected cost of $n$ stages is $x^\top\Pi_nx+\sum_{j<n}\gamma^{n-j}\operatorname{tr}(\Pi_jW)$; here
the independence of the noise enters. By Theorem 13.2 for $(\sqrt\gamma A,\sqrt\gamma B)$, $\Pi_n\to P_\gamma$, so these
costs tend to $v_\gamma(x)$, and no policy costs less. For $u=-K_\gamma x$ the Riccati equation gives

$$\mathbb E[x_k^\top P_\gamma x_k]-\gamma\mathbb E[x_{k+1}^\top P_\gamma x_{k+1}]=\mathbb E[\ell_k]-\gamma\operatorname{tr}(P_\gamma W).$$

Multiply by $\gamma^k$ and add: the first $n$ stages cost at most $v_\gamma(x)$.

(b) For each control sequence the cost without noise does not decrease with $\gamma$, so $P_\gamma$ increases and is at
most $P$. Its limit solves the Riccati equation for $\gamma=1$, and $P$ is the only positive semidefinite solution. This
gives the two limits. For $u=-Kx$ the displayed identity with $\gamma=1$ says that $n$ stages cost
$x^\top Px-\mathbb E[x_n^\top Px_n]+n\operatorname{tr}(PW)$. The loop is Schur, so the second term is bounded and the
average is $\operatorname{tr}(PW)$. For any policy let $c_k=\mathbb E[\ell_k]\ge0$, $S_n=\sum_{k<n}c_k$ and
$L=\limsup S_n/n<\infty$. For $\epsilon>0$ there is $C_\epsilon$ with $S_n\le(L+\epsilon)n+C_\epsilon$ for all $n$. Then

$$v_\gamma(x)\le\sum_k\gamma^kc_k=(1-\gamma)\sum_{n\ge1}\gamma^{n-1}S_n\le\frac{L+\epsilon}{1-\gamma}+C_\epsilon .$$

Multiply by $1-\gamma$ and let $\gamma\to1$: $\operatorname{tr}(PW)\le L+\epsilon$. ∎

</details>

### Without proof, and only if there is room

| State without proof (core) | Hypotheses in the source | Reference |
|---|---|---|
| MPC without terminal cost satisfies the inequality of Lemma 19.2 with an explicit $\beta$, positive for all large $N$ | $V_k\le\gamma_k\inf_u\ell$ with bounded constants $\gamma_k$ (growth constants, not discounts) | Grüne 2019, Assumption 7, Proposition 8, equation (23) |
| Policy iteration is a semismooth Newton method and converges locally quadratically | finitely many states and actions, $\gamma<1$, and no greedy policy is *spurious*, that is, greedy only on a set of values without interior points | Gargiani et al. 2022 ([2203.08678](https://arxiv.org/abs/2203.08678)), Definition 3.2 to Proposition 3.5 |

| Only if there is room | Content | Basis |
|---|---|---|
| Corollary 19.2, a horizon for MPC | If $v_\ast\le C\inf_u\ell$ everywhere, value iteration multiplies both relative errors by at most $1-1/C$. So for $N>1+\ln C/(\ln C-\ln(C-1))$ MPC without terminal cost costs at most $v_\ast/\beta$ with some $\beta>0$, and for $\gamma=1$ it is stable under the hypotheses of Lemma 19.2. On P1 this gives $N\ge7$; $N\ge3$ is enough | the inequality chain in Exercise 3, and Theorem 19.4 with $\varepsilon_-=(1-1/C)^{N-1}$; O10. For constant growth it is Grüne's estimate |
| What to measure next, at most 450 words | Expected improvement, knowledge gradient and information gain are one-step lookahead for three terminal rewards; each is optimal when one measurement is left | [electives](electives.md), *Choosing the next measurement* |
| One margin note on games | The unification covers one decision maker, or two with exactly opposed interests. For the two, value iteration contracts, but policy iteration that improves both at once can cycle | [electives](electives.md), row A4; O17 |
| Basin of Newton's method on P1 | It converges to $p_\ast$ from every start above $\tfrac13$, except a sequence of starts that tends to $\tfrac13$, from which a step divides by zero | O5 |

## Numbers the companion must reproduce

The script `oracles/w19_dp_unification.py` checks every row. Here $\varphi=(1+\sqrt5)/2$.

| Label | Quantity | Setting | Value | How obtained |
|---|---|---|---|---|
| O1 | $p_\ast$, $\bar p$; $\mu_\ast^2$; loss over squared error of the value, for small errors | P1 | $2+\sqrt5$, $2-\sqrt5$; $\varphi^{-4}=0.145898$; 0.0326238 | iteration of the map and of its inverse, difference quotients |
| O2 | loops for $N=1,\dots,8$; cost over optimum for $N=3,4$ | P1 without terminal cost | $2,1,\tfrac12,\tfrac25,\tfrac5{13},\tfrac{13}{34},\tfrac{34}{89},\tfrac{89}{233}$; 1.022961, 1.000479 | normal equations and Riccati map, exact; Theorem 19.3 (e) agrees |
| O3 | Newton's method from 3: iterates; errors | P1 | $\tfrac{13}3,\tfrac{233}{55},\tfrac{75025}{17711}$; 0.0973, 0.000296, $2.85\cdot10^{-9}$ | each iterate equals the cost of the greedy policy, exact |
| O4 | greedy loop for $\tfrac12x^2$, its cost, root of the affine equation; further Newton steps | P1 | $\tfrac43$, $\infty$, $-\tfrac{13}7$; $-\tfrac{89}{20}$, $\tfrac{36445}{3161}$, 4.5017, 4.2381, 4.2361 | exact fractions; SciPy's `solve_discrete_lyapunov` returns the same root without a warning |
| O4 | Newton's method from 0 | P1 | $-\tfrac13,-\tfrac14,-\tfrac{13}{55},-\tfrac{305}{1292}\to2-\sqrt5$ | exact fractions |
| O4 | solutions of $p=4p/(1+p)$; cost of the policy that is greedy for $3x^2$; optimal loop | P1's plant with cost $u^2$ | 0 and 3; $3x^2$; $x^+=2x$ | exact fractions |
| O5 (room) | starts from which Newton step $1,\dots,5$ divides by zero; end of the basin | P1 | 1, 0.618034, 0.463976, 0.395839, 0.363899; $\tfrac13$ | bisection |
| O6 | $v_\ast$ in A and B; positive gaps | P4 | 1 and 0; $\tfrac9{10}$ (stay in A), $\tfrac{19}{10}$ (leave B) | all four policies, exact |
| O6 | largest loss if the largest error is $\tfrac14$, 0.499, $\tfrac12$, 1, $\tfrac{19}{18}$; loss for a constant $V$; loss for $V=(0.49,0.51)$ and $\gamma$ times its largest error | P4 | 0, 0, 9, 9, 10; 9; 9 and 0.459 | the same |
| O7 | violations of Theorems 19.1 and 19.2, Corollary 19.1, Proposition 19.1 (a); largest loss over the bound (b) | 120 random problems with 2 to 4 states and actions, $\gamma=\tfrac12,\tfrac9{10},\tfrac{19}{20}$; 89 of them test the corollary | none; 0.557 | exact fractions |
| O7, O10 | violations of Theorem 19.2 with $\varepsilon>0$, of the inequality in Proposition 19.1 (a) and of Theorem 19.4 | 60 more such problems; 54 of the 177 chosen actions are not greedy | none | exact fractions |
| O8 | loop radius for $N=1,\dots,7$ | Example 19.1 | $\tfrac12,\tfrac{10}7,\tfrac7{18},\tfrac{18}{65},\tfrac{65}{242},\tfrac{242}{903},\tfrac{903}{3370}$ | exact fractions |
| O8 | the same for $N=1$ and the terminal weights $(0,2)$, $(1,\tfrac{29}{10})$, $(1,3)$ | the same plant | $\tfrac13,\tfrac{50}{49},1$ | exact fractions |
| O8 | optimal radius; extra cost from $(0,1)$ for $N=1$; derivative of value iteration at $P$: spectral radius, norm | the same plant | $2-\sqrt3$; 1.339746; 0.0717968, 14 | Riccati solver, simulation |
| O9 | loss over largest $\lvert V\rvert$ for $\omega=1,10,100$; $d$ | Example 19.2 | 2.458111; 0.739085 | minimization on a refined grid, simulation |
| O9 | loss over $\varepsilon^2$ for $V=\varepsilon\sin x$, $\varepsilon=1,\tfrac12,\dots,2^{-8}$; loss over largest error for a steep $V$ | the same plant | rises from 2.3986 to 4.0499; 17.98, where Theorem 19.2 (b) allows 18 | root finding, minimization |
| O10 | $1/(2C-1)$; cost over optimum in the sharp example for $(C,\varepsilon)=(3,\tfrac1{10}),(\tfrac52,\tfrac17),(4,\tfrac18)$ | $C=p_\ast$ of P1; Exercise 3 | 0.133831; $\tfrac95$, 2, 7 | simulation |
| O10 | smallest $N$ by Corollary 19.2 and by Grüne's equation (23); smallest $N$ with a stable loop | P1 without terminal cost | 7 (bound 6.3612) and 6; 3 | exact growth constants of $V_k$ |
| O11 | $\gamma_c$; $(p_\gamma,\mu)$ for $\gamma=0.9,0.4,0.36,\tfrac13,0.2$ | P1 | $\tfrac13$; (4.156225, 0.421887), (3.265564, 0.867218), (3.114195, 0.942902), (3, 1), (2.236068, 1.381966) | value iteration, bisection |
| O12 | discounts for which the optimal loop is unstable | $A$ = `[[-0.97, 0], [3.88, 0.97]]`, $B=(2,-1)^\top$, $Q=\operatorname{diag}(2,3)$, $R=5$ | from 0.0199898 to 0.1258826 | value iteration, bisection |
| O13 | $\gamma_f$, $\bar x_f$ | Theorem 19.6 | 0.383036301, 0.454734532; roots of $31\gamma^3+18\gamma^2-\gamma-4$ and of $s^3-s^2+5s-1$ with $s=\bar x^2$, $s_f=0.206783$ | scan of the condition for a steady state |
| O13 | optimal step for $\gamma=\gamma_f$ from the states in $(0,1]$ | the same | $\bar x_f$ stays, every other state falls | sign of the condition on a grid |
| O13 | positive steady states for $\gamma=0.25,0.3,\tfrac13,0.36,0.38$ | the same | 0.754979; 0.694339; 0.643594; 0.262554 and 0.587434; 0.396793 and 0.506156 | the same |
| O13 | slope of the loop at the two states for $\gamma=0.36$ and for $\gamma=0.38$ | the same | 1.12502 and 0.64896; 1.11349 and 0.86628 | second variation of the cost |
| O14 | limits of the orbits from 0.05, 0.25, 0.28, 1, 3.6, 4.1, 50; $1/\bar x_1$ | the same, $\gamma=0.36$ | 0, 0, 0.5874, 0.5874, 0.5874, 0, 0; 3.80874 | value iteration on a grid. The direction of the step agrees with the formula for six discounts from 0.2 to 0.6 |
| O15 (room) | largest $\lvert a''\rvert$ on $[0,1]$; $1-\kappa+\kappa a'(1-\kappa)$; largest discount for the convexity step | proof of Theorem 19.6 | $\tfrac32+\sqrt2$ at $\sqrt2-1$; 0.847275; 0.404999 | grid; the two properties of $m$ hold on a grid for $\gamma=0.4$ |
| O16 | $\operatorname{tr}P$; $(1-\gamma)v_\gamma(0)$ for $\gamma=0.9,0.99,0.999,0.9999$ | P2, $W=I$ | 4.954584; 4.232726, 4.880207, 4.947125, 4.953838 | stationary covariance |
| O17 (room) | policy iteration from 2; value iteration; policy iteration for $\gamma=\tfrac25$ | one-state game of the electives, $\gamma=\tfrac34$ | $-3,3,-3,3$; reaches 0; reaches 0 | exact fractions |
| O18 | largest relative error of the formulas in Proposition 19.1 (b) and Theorem 19.3 (a) to (d) | 100 random plants, 2 to 4 states, 1 or 2 inputs, often with singular $Q$ | below $10^{-6}$ | simulation, difference quotients |

<details><summary>Values that the exercises ask for, A1 to A7 (try the exercises first)</summary>

| Label | Quantity | Setting | Value | How obtained |
|---|---|---|---|---|
| A1 | steps from 1 until the state is $\eta$, for $\eta=10^{-1},\dots,10^{-4}$; cost of each later step; gap at $\eta$ | Exercise 1 | 3, 5, 8, 10; $2\eta^2$; $2\eta^2$ | simulation |
| A2 | $\varepsilon$; loss and bound | P4, $V=(0.5001,0.4999)$, stay in A | $\tfrac{9}{50000}$; 9 and 9 | exact fractions |
| A2 | largest loss for $N=1,2,3$; $N$ that the bound with twice the largest error asks for | P4, reward value 0, that is, cost value 10 | 9, 0, 0; 30 | exact fractions |
| A3 | relative error up to which the loop is stable; limit of Theorem 19.4 for errors from below only | P1, $V=(1-\varepsilon)v_\ast$ | $1-1/p_\ast=0.763932$; $1/C=0.236068$ | bisection, for the limit with the sharp example of Exercise 3 |
| A4 | gain and cost before; after $\eta=\tfrac12$; after $\eta=1$ | P1 from $K=\tfrac32$ | $\tfrac32$, $\tfrac{13}3$; $\tfrac{13}8$, $\tfrac{233}{55}$; $\tfrac74$, $\tfrac{13}3$ | exact fractions, numerical gradient |
| A4 | the same with the trace of the cost matrix | P2 from $K=(\tfrac12,1)$ | $\tfrac{241}{48}$; $(\tfrac7{16},\tfrac{33}{32})$, $\tfrac{223635}{45136}$; $(\tfrac38,\tfrac{17}{16})$, $\tfrac{241}{48}$ | exact fractions |
| A5 | $\gamma_c$ for $a=\tfrac65$ and $a=3$; largest $\gamma_c$ | $q=r=b=1$ | $\tfrac5{31}$, $\tfrac27$; $\tfrac13$ at $a=2$ | bisection, grid |
| A6 | cost of $u=-a(x)$, after one and after two rollout steps; optimum | Exercise 6 | 2, 1.78108, 1.775264; 1.775259 | splines on 801 points of $[-2,2]$ |
| A6 | losses; loss over the square of the loss before | the same | 0.2247, 0.0058, 0.0000044; 0.1153, 0.1292 | the same |
| A6 | cost of $N$-step lookahead from $V=0$, $N=1,\dots,6$ | the same | 10, 2.97255, 1.80808, 1.776283, 1.775286, 1.775260 | the same |
| A7 (room) | $\omega_0$; zero $z_0$; discount $\gamma_0$ | cart-pole of the DeepMind Control Suite ([model file](https://github.com/google-deepmind/dm_control/blob/main/dm_control/suite/cartpole.xml)): cart of 1 kg; pole a capsule of 0.1 kg, length 1 m, radius 0.045 m; step 0.01 s; $g=9.81$ m/s²; without the friction of the file, which changes $\gamma_0$ by less than $10^{-6}$ | 3.775 per second; 1.038469; 0.96296 | zeros of the sampled plant and the formula in (b); Riccati solver and bisection for three sets of weights |
| A7 (room) | the same | second cart: 1 kg; uniform pole of 0.1 kg, length 1 m; step 0.02 s | 3.836 per second; 1.079740; 0.92615 | the same |
| A7 (room) | eigenvalues at $\gamma=0.952$, their modulus; largest modulus at $\gamma=0.96$ | second cart, cost of Exercise 7 (c) | $1.00031\pm0.01331i$, 1.00040; 0.99902 | Riccati solver |
| A7 (room) | largest relative error of the identity in (a) | 100 random plants with one input | below $10^{-6}$ | Riccati solver |

</details>

## Companion

Python with NumPy and SciPy in `experiments/python/week19/`. It reuses `dare_gain` of week 13 and the arrays of `dp.py`
of week 1. The oracle script takes a few seconds.

| File | Contents |
|---|---|
| `lookahead.py` (core) | `riccati_map`, `greedy_gain`, `newton_step`, `lookahead_loop`; `evaluation_root` (root of the affine equation) and `policy_cost` (infinite unless the loop is stable) are two functions; for finite problems `greedy`, `gap`, `policy_value` |
| `discount_loop.py` (core) | `threshold`, `steady_state_discount`, `steady_states`; `lookahead_step` and `rollout_step` on a grid for the drift $2x/(1+x^2)$; *room*: `cart_pole`, the sampled carts of Exercise 7 |
| `test_lookahead.py`, `test_discount_loop.py` (core) | tier 1: O1 to O4, O6, O8 to O11, O13, O16, A1 to A5 (*room*: O5, O15, O17, A7), with `fractions.Fraction` where the table has fractions; tier 2: O7, O12, O14, O18, A6 |
| `make_fig.py` (core) | the figures, called by `make figures` |

## Figures

| Figure | Axes and content | Pinned by |
|---|---|---|
| 1, the exact diagram (core) | discount from 0 to 0.6 against $\lvert\bar x\rvert$: stable branches solid, unstable ones dashed, the fold, the band with two stable states shaded | O11, O13, O14 |
| 2, three orders of the loss (core) | largest error of the value against the loss, both logarithmic: P4 (0, then 9 from $\tfrac12$ on), P1 (slope 2; infinite for $\tilde p\le1$), Example 19.2 (slope 1) | O1, O3, O6, O9 |
| 3, longer lookahead (room) | $N$ against the spectral radius of the loop: P1 and Example 19.1, with a line at 1 | O2, O8 |

## Exercises

Exercises 1 to 6 are core.

**1** (Prove). On P1 take $V_\eta(x)=p_\ast\max(x^2-\eta^2,0)$. How large is its error? Find the greedy loop and its
cost. Which hypothesis of Theorem 19.4 fails?

<details><summary>Answer (try it first: minimize over the next state y instead of u)</summary>

The error is $p_\ast\min(x^2,\eta^2)\le p_\ast\eta^2$. The greedy next state minimizes $(y-2x)^2+V_\eta(y)$. If
$2\lvert x\rvert\le\eta$, it is $2x$, at no cost for the control. Otherwise it is
$\operatorname{sign}(x)\max(\varphi^{-2}\lvert x\rvert,\eta)$: outside $[-\eta,\eta]$ the minimizer is that of the
optimal loop, and inside the sum still falls towards the edge. So every orbit with $x_0\ne0$ reaches
$\lvert x\rvert=\eta$ and stays there. Each step then costs $\eta^2+\eta^2=2\eta^2$, and the loss is infinite, although
the error is as small as we like. Theorem 19.2 (a) still holds: the gap at $\eta$ is $2\eta^2$. Theorem 19.4 does not
apply because $V_\eta=0$ near the origin, so $\varepsilon_-=1$.

</details>

**2** (Compute). P4 with $V=(V_A,V_B)$. (a) For which $V$ is every greedy policy optimal? (b) Let $V=(0.5001,0.4999)$
and stay in A. Find $\varepsilon$, the loss and the bound. (c) Start lookahead from the reward value 0. How many steps
suffice, and how many does the bound with twice the largest error ask for?

<details><summary>Answer (try it first: in A only the next value matters)</summary>

(a) For $V_B<V_A$. In A both actions cost 1, so the greedy action goes to the smaller value. In B staying then costs
$\gamma V_B<1+\gamma V_A$. At $V_A=V_B$ staying in A is greedy too, and it loses 9. (b) Staying costs
$\varepsilon=0.9\cdot0.0002=0.00018$ more than going, and staying for ever costs 10 instead of 1. The errors are
$-0.4999$ and $0.4999$, so the bound is $(0.9\cdot0.9998+0.00018)/0.1=9$: it is attained. A tiny excess in the
minimization can lose as much as a tie. (c) The reward value 0 is the cost value 10, so $F-v_\ast=(9,10)$ has span one.
For $N=1$ there is a tie. For $N=2$, $\gamma^2=0.81<0.9=g_{\min}$, and Corollary 19.1 applies. With twice the largest
error, 20, one needs $20\gamma^N<0.9$, that is, $N\ge30$.

</details>

**3** (Prove). Prove Theorem 19.4 and show that its constant is best possible. Compare it on P1 with the true limit for
$V=(1-\varepsilon)v_\ast$.

<details><summary>Answer (try it first: compare the greedy control with the optimal one, once)</summary>

Let $x^\pi$ and $x^\ast$ be the next states under $\pi$ and under an optimal policy $\pi_\ast$. Then

$$\ell_\pi+\gamma(1-\varepsilon_-)v_\ast(x^\pi)\le\ell_\pi+\gamma V(x^\pi)\le\ell_{\pi_\ast}+\gamma V(x^\ast)\le(1+\varepsilon_+)v_\ast-\varepsilon_+\ell_{\pi_\ast}\le\big(1+\varepsilon_+(1-\tfrac1C)\big)v_\ast ,$$

because $\ell_{\pi_\ast}\ge v_\ast/C$. Solve for $\gamma v_\ast(x^\pi)$, subtract it from $v_\ast$ and use
$v_\ast\le C\ell_\pi$:

$$v_\ast-\gamma v_\ast(x^\pi)\ge\frac{\ell_\pi-\big(\varepsilon_-+\varepsilon_+(1-\tfrac1C)\big)v_\ast}{1-\varepsilon_-}\ge\beta\ell_\pi .$$

Lemma 19.2 with $V=v_\ast$ gives $v_\pi\le v_\ast/\beta$. For $\gamma=1$, $\ell_\pi\ge v_\ast/C$ shows that each step
multiplies $v_\ast$ by at most $1-\beta/C$.

*Best possible.* Take $\gamma=1$, states $(x,i)$ with $x\ge0$, $i\in\lbrace0,1\rbrace$, and two actions that both cost
$x/C$: one leads to $((1-\tfrac1C)x,0)$, the other to $(\varrho x,1)$ with
$\varrho=\frac{1+\varepsilon_+}{1-\varepsilon_-}(1-\tfrac1C)$. Then $v_\ast=x$: no step lowers $x$ by more than it
costs, a finite cost forces $x\to0$, and always taking the first action costs $x$. Let $V=(1+\varepsilon_+)x$ for $i=0$
and $(1-\varepsilon_-)x$ for $i=1$. Both actions tie, and always taking the second one costs $\frac xC\sum_k\varrho^k$.
Since $1-\varrho=\beta/C$, this is $x/\beta$, and it is infinite for $\beta\le0$.

*P1.* The greedy loop for $(1-\varepsilon)p_\ast$ is $2/(1+(1-\varepsilon)p_\ast)$, which is stable for
$\varepsilon<1-1/p_\ast=0.7639$. This error is from below only, so $\varepsilon_+=0$, and the theorem asks for
$\varepsilon<1/C=0.2361$ (for errors of both signs the limit is 0.1338). It allows less because it admits every error of
that size, not only quadratic ones.

</details>

**4** (Derive). The cost $J(K)$ of a stabilizing gain, averaged over random starts in all directions, has the gradient
$2E_K\Sigma_K$ with $E_K=(R+B^\top P_KB)K-B^\top P_KA$. Here $P_K$ is the cost matrix and
$\Sigma_K=\mathbb E\sum_kx_kx_k^\top$. Which gain and which cost follow from
$K-\eta(R+B^\top P_KB)^{-1}\nabla J(K)\Sigma_K^{-1}$ with $\eta=\tfrac12$, and with $\eta=1$?

<details><summary>Answer (try it first: write E with the greedy gain for the cost matrix)</summary>

Let $K_g$ be the greedy gain for $P_K$ and $M_K=R+B^\top P_KB$. Then $E_K=M_K(K-K_g)$, so the step gives
$K-2\eta(K-K_g)$. For $\eta=\tfrac12$ this is $K_g$: policy iteration, which is a Newton step by Proposition 19.1. For
$\eta=1$ it is $K'=2K_g-K$, on the other side of $K_g$. One step of any gain $L$ followed by $P_K$ costs
$\mathcal R(P_K)+(L-K_g)^\top M_K(L-K_g)$. This is $P_K$ for $L=K$, so it is $P_K$ for $L=K'$ too. By Lemma 19.2 with
$\beta=1$ the gain $K'$ has finite cost, by Theorem 19.3 (b) its loop is Schur, and by uniqueness its cost matrix is
$P_K$. So the full step changes the gain and not the cost, and every $\eta$ between 0 and 1 lowers the cost unless
$K=K_g$. On P1 from $K=\tfrac32$, cost $\tfrac{13}3$: $\eta=\tfrac12$ gives $\tfrac{13}8$ with cost $\tfrac{233}{55}$,
and $\eta=1$ gives $\tfrac74$ with cost $\tfrac{13}3$. Fazel et al. (version 3) call $\eta=1$ policy iteration; with the
factor 2 of their gradient it is $\eta=\tfrac12$. If Chapter 13 takes this exercise ([electives](electives.md), *Eight
additions to Part I*, item 2), cite it here instead.

</details>

**5** (Derive). Let $q=r=b=1$ in Theorem 19.5. Find $\gamma_c$ for $a=\tfrac65$ and $a=3$. For which $a$ is it largest?
How fast does value iteration converge at the threshold?

<details><summary>Answer (try it first: compute one over the threshold as a function of a - 1)</summary>

With $t=a-1$, $1/\gamma_c=\tfrac1t+1+t$. This is $\tfrac{31}5$ for $a=\tfrac65$ and $\tfrac72$ for $a=3$. It is smallest
at $t=1$, so $\gamma_c\le\tfrac13$, with equality for $a=2$: a discount above $\tfrac13$ is safe for all these plants. A
plant that is almost stable tolerates a small discount, and a very unstable one is too expensive to neglect. By Fact 1
value iteration converges with the factor $\gamma\mu^2$, which is $\gamma_c\le\tfrac13$ at the threshold: fast, while
the loop does not converge at all.

</details>

**6** (Implement). Take $x^+=2x/(1+x^2)+u$, cost $x^2+u^2$, $\gamma=\tfrac9{10}$ and start at 1. Compute the cost of
repeated one-step rollout from $u=-2x/(1+x^2)$ and of $N$-step lookahead from $V=0$. What does Proposition 19.1 predict
for the first?

<details><summary>Answer (try it first: rollout is policy iteration, so the loss should be squared)</summary>

Rollout: 2, 1.78108, 1.775264, with the optimum 1.775259. The losses are 0.2247, 0.0058 and 0.0000044: each is 0.115 to
0.129 times the square of the one before, as for Newton's method on a smooth problem. Lookahead from $V=0$ costs 10,
2.97255, 1.80808, 1.776283, 1.775286, 1.775260 for $N=1,\dots,6$: for $N=1$ the control is 0 and the state stays at 1.
One rollout step lies between $N=3$ and $N=4$, two steps between $N=5$ and $N=6$. This is one plant, one discount and
one start.

</details>

**7** (Derive and implement; *room*). Discount the problem of Theorem 19.3 with $\gamma<1$. Let $(A,B)$ be controllable
with one input, $K$ the optimal gain and $\Phi(z)=(zI-A)^{-1}B$. (a) If neither 1 nor $1/\gamma$ is an eigenvalue of
$A$, show that $A-BK$ has the eigenvalue 1 exactly when $R+\Phi(1/\gamma)^\top Q\Phi(1)=0$. (b) Linearize a pole on a
cart without friction at the upright position, and sample it with a held force. The cost has no products of the cart's
position with other states. At which discounts does the loop have the eigenvalue 1? (c) Is it stable at every larger
discount?

<details><summary>Answer (try it first: the square in Theorem 19.3 (a) also holds for two different pairs of state and control)</summary>

Put $\chi_A(z)=\det(zI-A)$, $H=A-BK$, $\chi_H(z)=\det(zI-H)$ and $\nu(z)=\chi_A(z)\Phi(z)$. The entries of $\nu$ are
polynomials, $A\nu(z)+B\chi_A(z)=z\nu(z)$, and $\chi_A(z)+K\nu(z)=\chi_H(z)$.

(a) With the discount, the square in Theorem 19.3 (a) says for all $x$ and $u$

$$x^\top Qx+Ru^2+\gamma(Ax+Bu)^\top P(Ax+Bu)=x^\top Px+M(u+Kx)^2,\qquad M=R+\gamma B^\top PB .$$

Two equal quadratic forms have equal bilinear forms. As in the return difference of [Week 18](w18_robust_control.md),
insert special pairs $(x,u)$, here $(\nu(1/\gamma),\chi_A(1/\gamma))$ and $(\nu(1),\chi_A(1))$. Their next states are
$\nu(1/\gamma)/\gamma$ and $\nu(1)$, so the two terms with $P$ cancel, and

$$R\chi_A(1/\gamma)\chi_A(1)+\nu(1/\gamma)^\top Q\nu(1)=M\chi_H(1/\gamma)\chi_H(1) .$$

Since $\sqrt\gamma H$ is Schur, the eigenvalues of $H$ have modulus below $1/\sqrt\gamma<1/\gamma$, so
$\chi_H(1/\gamma)\ne0$. Divide by $\chi_A(1/\gamma)\chi_A(1)$. For one state with $a>1$ the condition is
$\gamma=\gamma_c$ of Theorem 19.5.

(b) The position $y$ of the cart does not enter the dynamics, so its unit vector $e_y$ satisfies $Ae_y=e_y$. Hence
$\chi_A(1)=0$ and $A\nu(1)=\nu(1)$. Because $(A,B)$ is controllable with one input, all eigenvectors for 1 are multiples
of $e_y$, and $\nu(1)\ne0$; otherwise $\chi_A(1)+K\nu(1)=0$ for every gain, and no feedback could move the eigenvalue 1.
So $\nu(1)=ce_y$ with $c\ne0$. The cost contains $y$ only in a term $q_yy^2$, and $q_y>0$ by detectability. What is left
of the identity is

$$cq_y\nu_y(1/\gamma)=M\chi_H(1/\gamma)\chi_H(1) .$$

So the loop has the eigenvalue 1 exactly when $1/\gamma$ is a zero of the transfer function $\nu_y/\chi_A$ from the
force to the position. Let $m_c$ and $m$ be the masses of cart and pole, $l$ the distance from the pivot to the centre of
the pole and $J$ its inertia about the pivot. The linear equations are $(m_c+m)\ddot y+ml\ddot\theta=u$ and
$ml\ddot y+J\ddot\theta=mgl\theta$. Eliminate $\theta$: before sampling, the transfer function is a positive multiple of

$$\frac{s^2-\omega_0^2}{s^2(s^2-\omega_p^2)}=\frac\sigma{s^2}+\frac{1-\sigma}{s^2-\omega_p^2},\qquad\omega_0^2=\frac{mgl}J,\quad\omega_p^2=\frac{(m_c+m)mgl}{(m_c+m)J-m^2l^2},\quad\sigma=\frac{\omega_0^2}{\omega_p^2}<1 .$$

Here $\omega_0$ is the angular frequency of small swings of the same pole hanging from a fixed pivot. A force that is held
for a step $\Delta$ turns the two terms into positive multiples of $(z+1)/(z-1)^2$ and
$(z+1)/(z^2-2z\cosh(\omega_p\Delta)+1)$, and $\nu_y(z)$ is a positive multiple of

$$(z+1)\big[a_1\big(z^2-2z\cosh(\omega_p\Delta)+1\big)+a_2(z-1)^2\big],\qquad a_1=\frac{\sigma\Delta^2}2,\quad a_2=\frac{(1-\sigma)(\cosh(\omega_p\Delta)-1)}{\omega_p^2} .$$

Its zeros are $-1$ and the two solutions of $z+1/z=2+2a_1(\cosh(\omega_p\Delta)-1)/(a_1+a_2)$. The right side is larger
than 2, so these are a number $z_0>1$ and $1/z_0$. For a small step it is about $2+\omega_0^2\Delta^2$, so
$z_0\approx e^{\omega_0\Delta}$. There is exactly one such discount, $\gamma_0=1/z_0$, whatever the weights are.

Below $\gamma_0$ the loop is always unstable. For $\gamma$ near 1 it is stable, and then $\chi_H(1)>0$. At $\gamma_0$
the sign of $\nu_y(1/\gamma)$ changes, so $\chi_H(1)<0$ for every $\gamma<\gamma_0$, and $H$ has a real eigenvalue above
1: the optimal controller lets the cart run away. For the cart-pole of the DeepMind Control Suite, $\omega_0=3.775$ per
second and $\Delta=0.01$ s give $\gamma_0=0.96296$. In units of time: $-\Delta/\ln\gamma$, the time in which the weights
$\gamma^k$ fall by the factor $e$, has to exceed $1/\omega_0=0.265$ s.

(c) No, because other eigenvalues can leave the unit circle. Take a cart of 1 kg with a uniform pole of 0.1 kg and
length 1 m, the step 0.02 s, and the cost $y^2+\theta^2+10\dot\theta^2+0.1u^2$ with the angle $\theta$ of the pole from
the upright position. Then $\gamma_0=0.92615$, but at $\gamma=0.952$ the loop has the eigenvalues $1.00031\pm0.01331i$
of modulus 1.00040. At $\gamma=0.96$ it is stable. ∎

</details>

## Traps

| Misleading statement | What is true | Source |
|---|---|---|
| "it is generally true that the region of stability is enlarged as the length of the lookahead increases" | In Example 19.1 one step gives a stable loop and two steps do not. True is Theorem 19.3 (d): stability for all large $N$. The 2019 draft says so itself: "we are not asserting that multistep lookahead will lead to better performance than one-step lookahead" | Bertsekas 2024, Section 2.4; Bertsekas 2019, after Proposition 4.6.1 |
| "There is a superlinear relation between the approximation error ... and the performance error" | A small error alone gives a loss of first order (Example 19.2). For P4 there is no order, but a threshold (O6) | Bertsekas 2024, Section 1.6 (c) |
| The set of values with a stable greedy loop "is also the set of initial conditions for which Newton's method converges" | On P1 the start $\tfrac12$ gives an unstable loop, and Newton's method still converges to $p_\ast$ (O4) | Bertsekas 2024, caption of Figure 13 |
| "all the insights obtained through the Riccati equation survive intact to far more general problems" | The Newton step and the identity do. Second order and the stability test do not | Bertsekas 2024, Section 1.6 |
| The solution of the evaluation equation is the cost of the policy | Only for a Schur loop. `solve_discrete_lyapunov` returns $-\tfrac{13}7$ for a loop with infinite cost, without a warning | O4 |
| $N$-step lookahead loses at most $\gamma^N$ times the largest error of the value | The factor is $2\gamma^N/(1-\gamma)$. On P4 with $V=(0.49,0.51)$ and $N=1$ the loss is 9, not 0.459 | Rawat 2026 ([2603.08956](https://arxiv.org/abs/2603.08956), version 6), equation (53); O6 |
| An optimal controller is stabilizing | With a discount only above a threshold (Theorem 19.5), and for matrices not even that: a plant that is stable without control has an unstable optimal loop for discounts between 0.020 and 0.126 | de Brusse et al. 2025, Example 1, prints the window as 0.02 to 0.12; O12 |

## Reading order

| Source | Read | For | Access |
|---|---|---|---|
| Bertsekas 2024, [2406.00592](https://arxiv.org/abs/2406.00592) | Sections 1.6, 2.4 | the claim that this chapter tests | free, `[in-kb]` |
| Bertsekas 2022, *Lessons from AlphaZero* | Sections 3.2 to 3.4, Appendix A | pictures of the Newton step, its history | free from the author, in your library |
| Bertsekas 2019, draft of *Reinforcement Learning and Optimal Control* | Proposition 4.6.1 to Example 4.6.1 | the bound for $N$ steps, the shift by a constant, sharpness | in your library |
| Munos and Szepesvári 2008, [JMLR 9:815-857](https://jmlr.org/papers/v9/munos08a.html) | Lemma 3 | the inequality for gaps, there for fitted value iteration | free |
| Grüne 2019, *Dynamic Programming, Optimal Control and Model Predictive Control* | Section 4.2 | relaxed descent for MPC without terminal cost | `[in-kb]` |
| Rantzer 2005, [doi](https://doi.org/10.1109/CDC.2005.1582353) | Section II | relative errors under value iteration | free from Lund University |
| Postoyan et al. 2014, [doi](https://doi.org/10.1109/CDC.2014.7039995); de Brusse et al. 2025, [2508.19599](https://arxiv.org/abs/2508.19599) | Example 1 in each | discount against stability | free |
| Reiter et al. 2026, [2502.02133](https://arxiv.org/abs/2502.02133) | Sections V, VI, X | the map of the field, for the synthesis entry | free, `[in-kb]` |

## Your choices

| Decision | Options | Recommended, and why |
|---|---|---|
| Texts by Bertsekas | the 2019 book and the 2024 paper, as the roadmap says; or the 2024 paper, Appendix A of *Lessons*, and of the 2019 draft only Proposition 4.6.1 to Example 4.6.1 | The second. It is shorter, and the 2024 paper states the claim that the chapter tests |
| *Write* | "rigorous for LQR, more delicate for nonlinear systems"; or: "the Newton step is general, the size of the loss is not" | The second. LQR is delicate too: Example 19.1 is linear |
| *Code* | one-step rollout with approximate value functions, as the roadmap says; or exact P1 and P4, then rollout and lookahead on a grid for $2x/(1+x^2)$ | The second. Every number has a check, and it covers *Extend* (A6) |
| Proof of Theorem 19.6 | in the chapter; in a companion note; left out | A companion note. The formula and the figure carry the point |
| Costs or rewards | either | Costs, as in Part II. One sentence turns the rewards of P4 into costs |
| Capstone gate | inside the chapter; separate | Separate, with one line in the chapter |
| What to cut if the slot is too small | any core part of the next table | First Exercise 5, then the table of Theorem 19.6. Keep Example 19.2, because the last part of the claim rests on it, and Theorems 19.1 and 19.2, Lemma 19.2 and Proposition 19.2, because other weeks cite them |

| Core part | Opening, close | Setting | Loss | Newton step, linear-quadratic | Relaxed descent | Discount | Average cost | Exercises |
|---|---|---|---|---|---|---|---|---|
| Words, 3,800 in all | 250 | 350 | 850 | 850 | 400 | 450 | 250 | 400 |

## How sure this is

| Statement | Source | Checked by | Not checked |
|---|---|---|---|
| Theorem 19.1 | derived for this brief; for $\gamma<1$ and bounded rewards it is Lemma 6.1 of Kakade and Langford (ICML 2002) | second derivation; O7 | whether a textbook has this version |
| Theorem 19.2, Corollary 19.1 | derived for this brief. Published for discounted problems with bounded costs: (a) in the proof of Lemma 3 of Munos and Szepesvári 2008; (b) for finite problems and twice the largest error by Singh and Yee 1994 ([doi](https://doi.org/10.1007/BF00993308)); (c) for finite problems after Proposition 4.6.1 of Bertsekas 2019, where half the span is written as a minimum over shifts by a constant and Example 4.6.1 shows that it is sharp; a threshold for finitely many policies in Bertsekas, *Abstract Dynamic Programming*, Proposition 2.3.1 | second derivation; O6, O7 | nothing further |
| Proposition 19.1 | published; *Lessons*, Section 3.4, credits Kleinman 1968 for linear-quadratic problems and Pollatschek and Avi-Itzhak 1969 for finite ones | second derivation; O3, O4, O7, O18 | the two old papers were not opened |
| Theorem 19.3 (a) to (d) | standard; for two stabilizing gains (b) is Lemma 10 of Fazel et al. 2018 ([1801.05039](https://arxiv.org/abs/1801.05039)) | second derivation; O18 | nothing further |
| Theorem 19.3 (e), Examples 19.1 and 19.2 | derived for this brief. According to [1105.3266](https://arxiv.org/abs/1105.3266), Di Palma and Magni 2007 showed that MPC need not come closer to the optimum when the horizon grows | second derivation; exact fractions; O2, O8, O9 | the paper of 2007 was not opened |
| Lemma 19.2 | Lincoln and Rantzer 2006 ([doi](https://doi.org/10.1109/TAC.2006.878720)), inequalities (4) and (5); Grüne 2019, Proposition 6 | second derivation | nothing further |
| Theorem 19.4 | Rantzer 2005, Theorem 1, for value iterates below $v_\ast$, if $v_\ast(f(x,u))\le c\ell(x,u)$ for every $u$. The two-sided form and its best constant: derived for this brief; I did not find them stated elsewhere (search of December 2026) | second derivation; O10 | nothing further |
| Theorem 19.5 | derived for this brief; I did not find the formula stated elsewhere (search of December 2026). The threshold $\tfrac13$ of P1 is Example 1 of Postoyan et al. 2014 | second derivation; O11 | nothing further |
| Theorem 19.6 | derived for this brief; I did not find it stated elsewhere (search of December 2026). Growth theory has such diagrams for other models (Mitra and Nishimura 2001, [doi](https://doi.org/10.1006/jeth.2000.2642)) | second derivation; O13 to O15; a second program that minimizes over whole paths | whether the optimal control is unique for $\gamma>0.405$ |
| Lemma 19.1, Proposition 19.2 | standard; these proofs were written for the brief | second derivation; O16 | not compared with printed proofs |
| Exercise 7 | derived for this brief; I did not find it stated elsewhere (search of December 2026) | second derivation; a second program with exact fractions for the identity and 50 digits for the zeros; A7 | carts with friction |
| Costs in A6 | numerical experiment: one plant, one discount, one start | a grid, and a second program without a grid | other plants, dimensions, learned values |
