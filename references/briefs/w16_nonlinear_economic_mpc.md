# Week 16: Nonlinear and economic model predictive control (MPC)

**In one sentence.** If a plant is strictly dissipative for its stage cost, and the terminal cost covers what some simple
controller pays beyond the best steady state, then MPC drives every feasible state to that steady state, for every
horizon, and the proof is value iteration that starts above the optimum; without strict dissipativity the same controller
can settle on a cycle that is cheaper than every steady state. Costs are minimized.

Status 2026-12-24. `roadmap.md` stays the contract; where the brief suggests a change to it, the section *Your choices*
says so. *Core* parts make a chapter of about 3,400 words; *room* marks what is added only if there is room. O1 to O18 are
the rows of the table of numbers; the [oracle script](oracles/w16_nonlinear_economic_mpc.py) recomputes all but O9. P1 to
P3 and Facts 1 and 2 are on the [index page](README.md).

## Where it sits

Chapter 15 treats linear plants and a stage cost that is smallest at the target. This chapter drops both restrictions. The
next section lists what later weeks cite. From earlier chapters this one uses:

| Chapter | Statement | Text |
|---|---|---|
| 2 | Proposition 2.1: the Bellman operator is monotone, and adding a constant adds $\gamma$ times the constant; here $\gamma=1$ | merged |
| 12 | After Theorem 12.2: $A$ is *Schur* (all eigenvalues inside the unit circle) exactly if for every symmetric $Q\succ0$ the equation $A^\top PA-P=-Q$ has a unique solution and this solution is positive definite; it is $P=\sum_k(A^\top)^kQA^k$ | repair |
| 13 | Theorem 13.2: for a stabilizable and detectable plant the Riccati equation has one positive semidefinite solution, and its gain makes the loop Schur | merged; the reason given below it is a repair |
| 14 | Theorem 14.3: Lyapunov's theorem for $x^+=f(x)$, where $f$ may be discontinuous | repair |
| 15 | Definition 15.2 (closed terminal set with the origin in its interior); Theorem 15.1, with a proof for detectable $Q\succeq0$ | repair |
| 15 | Lemma 15.1 (value descent), Theorem 15.2 (recursive feasibility) | merged |

A *repair* is a corrected text, already written, that a separate pull request brings. On 2026-12-24 it was not merged.
Merge it first.

## What to prove

**Setting.** The plant is $x^+=f(x,u)$ with $x\in\mathcal X$ and $u\in\mathcal U$; a pair $(x,u)$ is *admissible* if also
$f(x,u)\in\mathcal X$. The stage cost $\ell$ may have either sign. A steady state $x_s=f(x_s,u_s)$ costs
$\ell_s=\ell(x_s,u_s)$ per step. MPC minimizes $\sum_{k<N}\ell(x_k,u_k)+F(x_N)$ over admissible plans that end in the
terminal set $\mathcal X_f\subseteq\mathcal X$, and applies the first input. $V_N(x)$ is the least cost, and the *feasible
set* $\mathcal X_N$ holds the states with such a plan. Put $F=\infty$ outside $\mathcal X_f$, $W_N=V_N-N\ell_s$ and, over
the admissible inputs,

$$(Th)(x)=\inf_u\big(\ell(x,u)-\ell_s+h(f(x,u))\big).$$

Then $W_0=F$ and $W_N=TW_{N-1}$: the horizon counts steps of value iteration.

| | Hypothesis | What fails without it |
|---|---|---|
| (H0) | On $\mathcal X_N$ the minimum is attained. Continuous $f,\ell,F$, closed $\mathcal X,\mathcal X_f$ and compact $\mathcal U$ suffice | There is no best plan, so no controller |
| (H1) | At every $x\in\mathcal X_f$ some input $\kappa_f(x)\in\mathcal U$ leads back into $\mathcal X_f$ with $F(f(x,\kappa_f(x)))\le F(x)-\ell(x,\kappa_f(x))+\ell_s$. Hence $TF\le F$ | P1 with $a=2$ and $F=0$: the loop is $x^+=2x$, $x^+=x$, $x^+=\frac x2$ for $N=1,2,3$ (O1) |
| (H2), first part | The plant is *strictly dissipative*: there are $\Lambda:\mathcal X\to\mathbb R$ and a function $\sigma$ of class $\mathcal K$ (continuous and strictly increasing, with $\sigma(0)=0$) such that $\Lambda(f(x,u))-\Lambda(x)\le\ell(x,u)-\ell_s-\sigma(\lvert x-x_s\rvert)$ for all admissible pairs. At steady states this reads $\ell\ge\ell_s+\sigma$, so $x_s$ is the only best one | The loop can settle on a cycle (Proposition 16.4) |
| (H2), second part | $F+\Lambda$ is bounded below on $\mathcal X_f$ | $x^+=2x+u$, $\ell=u^2$, $F=0$: with $\Lambda=-x^2$ and $\sigma(r)=r^2$ all else holds, but MPC never acts and the loop is $x^+=2x$ (O1, Exercise 5) |
| (H3) | $x_s\in\mathcal X_f$, and at $x_s$ both $F+\Lambda$ on $\mathcal X_f$ and $V_N+\Lambda$ on $\mathcal X_N$ are continuous. The second follows from the first if $\mathcal X_f$ contains all states of $\mathcal X_N$ near $x_s$ | $x^+=u^2+x(1-x)$ on $[0,1]$ with $u\in[0,1]$, $\ell=x^2+u^2$, $\mathcal X_f=\lbrace0\rbrace$, $N=2$: from every $x\in(0,1)$ the loop goes to 1 and then to 0, so 0 attracts but is not stable (O1) |

| Statement | Status | Does the proof use value iteration, stage by stage? | Cited in weeks |
|---|---|---|---|
| Lemma 16.1, comparison | core, proved only here | it is the step that such proofs repeat | 18, 19, 25 |
| Lemma 16.2, dissipation inequality | core, proved only here | no, a sum along a path | 18, 20 |
| Lemma 16.3, rotated cost | core | no, a sum along a path | 20 |
| Theorem 16.1, economic MPC | core | yes: from above, starting at $F$, and from below, starting at $-\Lambda$ | |
| Corollary 16.1, warm start | core | no, it compares two plans; so it covers local solvers | |
| Proposition 16.1, terminal cost for tracking | core | one step: $TF\le F$ | |
| Proposition 16.2, detectable cost | core | no | |
| Proposition 16.3, stirred tank | core | one step, $TF\le F$; then Theorem 16.1 | |
| Proposition 16.4, a cycle beats rest | core; the proof for $N\ge2$ is room | no, it rearranges paths | |
| Theorem 16.2, multipliers | core, proved only here | only part 3: the rest of a plan solves a shorter problem | 20, 23 |
| Corollary 16.2, slope of the terminal cost | core | no | |
| Proposition 16.5, terminal cost for an economic cost | room | one step: $TF\le F$ | |

| Section of the chapter | Core content | Words |
|---|---|---|
| 1. The horizon as value iteration | setting, Lemma 16.1 | 400 |
| 2. The economic theorem | Lemmas 16.2 and 16.3, Theorem 16.1, Corollary 16.1 | 1,000 |
| 3. Swing-up | Propositions 16.1 and 16.2, two ways to swing | 550 |
| 4. The tank | Proposition 16.3, economic against tracking MPC | 500 |
| 5. A cycle beats rest | Proposition 16.4, with the proof of part 3 for $N=1$ | 400 |
| 6. Trajectory or value function | Theorem 16.2, Corollary 16.2, and the answer to the roadmap's *Write* entry: one solved trajectory gives the value and its gradient along the plan, up to the solver's tolerance, and nothing elsewhere; a learned value function gives numbers everywhere, with errors | 550 |

### Lemma 16.1 (core): comparison

Let $T$ map functions with values in $[-\infty,\infty]$ to such functions, and let $h\le h'$ imply $Th\le Th'$. If
$W\le TW$, then $W\le TW\le T^2W\le\dots$; if also $W\le h$, then $W\le T^nh$ for all $n$. The same holds with every
inequality reversed.

For the proof apply $T$ to both sides, again and again. Monotonicity is needed: for $Th=1-2h$ on numbers and $W=0$, $TW=1$
but $T^2W=-1$ (O1).

### Lemma 16.2 (core): dissipation inequality

Let $x^+=f(x,w)$, where $w$ is a control, a disturbance, or both. For a real function $s(x,w)$, the *supply rate*, a
*storage function* is a $\Lambda:\mathcal X\to\mathbb R$ with $\Lambda(f(x,w))-\Lambda(x)\le s(x,w)$ for all admissible
pairs.

1. Equivalently, $\Lambda(x_M)-\Lambda(x_0)\le\sum_{t<M}s(x_t,w_t)$ on every path. So a closed path has total supply at least
   0, and where $\Lambda$ is bounded below along a path, the limit inferior of the average supply is at least 0.
2. The *available storage* $\Lambda_a(x)$ is the supremum of $-\sum_{t<M}s(x_t,w_t)$ over all paths from $x$ and all
   $M\ge0$. A nonnegative storage function exists exactly if $\Lambda_a$ is finite, and $\Lambda_a$ is then the smallest.
3. For $s=\ell-\ell_s$ and $w=u$, $\Lambda$ is a storage function exactly if $-\Lambda\le T(-\Lambda)$.

<details><summary>Proof (try it first: put one step in front of a path)</summary>

1. Add the one-step inequality along the path; a path of one step gives the converse. On a closed path the left side is
zero. If $\Lambda\ge c$ along the path, the average supply over $M$ steps is at least $(c-\Lambda(x_0))/M$. The bound is
needed: $x^+=2x$ with $\Lambda=-x^2$ and $s=-3x^2$ satisfies the inequality, and its average supply tends to $-\infty$.

2. If $\Lambda\ge0$ is a storage function, part 1 gives $-\sum s\le\Lambda(x_0)-\Lambda(x_M)\le\Lambda(x_0)$, so
$\Lambda_a\le\Lambda$. Conversely, let $\Lambda_a$ be finite. It is nonnegative, because $M=0$ is allowed. Put the step
$(x,w)$ in front of a path from $f(x,w)$ and take the supremum over these paths:
$\Lambda_a(x)\ge-s(x,w)+\Lambda_a(f(x,w))$. So $\Lambda_a$ is a storage function.

3. The inequality says $-\Lambda(x)\le\ell(x,u)-\ell_s-\Lambda(f(x,u))$ for every admissible $u$. Take the infimum. ∎

</details>

### Lemma 16.3 (core): the rotated cost

For any $\Lambda:\mathcal X\to\mathbb R$ replace $\ell$ by $\tilde\ell=\ell-\ell_s+\Lambda(x)-\Lambda(f(x,u))$ and $F$ by
$F+\Lambda$. The differences of $\Lambda$ telescope, so the cost of every plan from $x$ changes by the same number
$\Lambda(x)-N\ell_s$, and the minimizers stay the same. Strict dissipativity says $\tilde\ell\ge\sigma$, so the economic
problem is equivalent to one with a positive stage cost. The terminal cost must be rotated too, unless $\mathcal X_f$ is
one point.

### Theorem 16.1 (core): economic MPC

- (a) Under (H0) and (H1), $W_N\le W_{N-1}\le\dots\le F$. The closed loop stays in $\mathcal X_N$ with
  $W_N(x^+)\le W_N(x)-(\ell(x,u)-\ell_s)$. If $W_N$ is bounded below along a run, the limit superior of the average cost is at
  most $\ell_s$.
- (b) Under (H0) to (H2), the closed loop converges to $x_s$ from every state of $\mathcal X_N$.
- (c) Under (H0) to (H3), $x_s$ is asymptotically stable with region of attraction $\mathcal X_N$, and
  $U=W_N+\Lambda-F(x_s)-\Lambda(x_s)$ is a Lyapunov function.
- (d) If $\Lambda$ is also continuous at $x_s$, the total excess cost $C(x_0)=\sum_t(\ell(x_t,u_t)-\ell_s)$ satisfies
  $\Lambda(x_s)-\Lambda(x_0)\le C(x_0)\le W_N(x_0)-F(x_s)$. The lower bound holds for every path that converges to $x_s$.

<details><summary>Proof (try it first: one side of the comparison lemma gives the descent, the other the lower bound)</summary>

(a) (H1) says $TF\le F$, so Lemma 16.1 gives $W_N=T^NF\le T^{N-1}F=W_{N-1}\le\dots\le F$. Let $u$ be the first input of a
best plan from $x$, and $x^+=f(x,u)$. The rest of the plan is a plan of length $N-1$ from $x^+$. Hence

$$W_N(x)\ge\ell(x,u)-\ell_s+W_{N-1}(x^+)\ge\ell(x,u)-\ell_s+W_N(x^+).$$

So $W_N(x^+)$ is finite and $x^+$ is feasible. Adding up, the first $M$ terms $\ell-\ell_s$ have a sum of at most
$W_N(x_0)-W_N(x_M)$. Divide by $M$.

(b) Let $c$ be the infimum of $F+\Lambda$ on $\mathcal X_f$. By (H2) and Lemma 16.2, $-\Lambda\le T(-\Lambda)$. A constant
passes through $T$, so $c-\Lambda\le T(c-\Lambda)$, and $c-\Lambda\le F$ by the choice of $c$. Lemma 16.1 gives
$c-\Lambda\le T^NF=W_N$, so $W_N+\Lambda\ge c$ on $\mathcal X_N$. Add (H2) to the inequality in (a): along the closed loop
$W_N+\Lambda$ falls by at least $\sigma(\lvert x-x_s\rvert)$ in every step. So the sum of all
$\sigma(\lvert x_t-x_s\rvert)$ is finite, and $x_t\to x_s$.

(c) First follow $\kappa_f$ from a state $x$ of $\mathcal X_f$. By (H1) and (H2), $F+\Lambda$ falls by at least
$\sigma(\lvert x_t-x_s\rvert)$ in every step. So $x_t\to x_s$ as in (b), and by continuity $F+\Lambda$ falls to
$c_s=F(x_s)+\Lambda(x_s)$. Therefore $F+\Lambda\ge c_s+\sigma(\lvert x-x_s\rvert)$ on $\mathcal X_f$, and $c=c_s$.

Now $U\ge0$ on $\mathcal X_N$ by (b), and $U(x)\ge U(x^+)+\sigma(\lvert x-x_s\rvert)\ge\sigma(\lvert x-x_s\rvert)$. Because
$W_N\le F$, $U(x_s)\le0$. So $U(x_s)=0$, and the successor of $x_s$, where $U\le0$ too, is $x_s$. By (H3), $U$ is continuous
at $x_s$, so near $x_s$ it lies below a function of $\lvert x-x_s\rvert$ of class $\mathcal K$. These are the hypotheses of
Theorem 14.3, shifted to $x_s$. That theorem asks for a region that contains a neighbourhood of the fixed point. The set
$\mathcal X_N$ need not contain one, but it is kept by the loop, and the proof of the theorem works word for word for starts
in it. If $\mathcal X_f$ contains all states of $\mathcal X_N$ near $x_s$, then $0\le U\le F+\Lambda-c_s$ there, and $U$ is
continuous at $x_s$ without a further assumption.

(d) Along the closed loop $U$ falls by at least $\tilde\ell\ge0$ in every step, so the sum of all $\tilde\ell$ is at most
$U(x_0)$. The first $M$ terms of this sum add up to $\sum_{t<M}(\ell-\ell_s)+\Lambda(x_0)-\Lambda(x_M)$, and
$\Lambda(x_M)\to\Lambda(x_s)$. So $C(x_0)$ exists and $0\le C(x_0)+\Lambda(x_0)-\Lambda(x_s)\le U(x_0)$. These are the two
bounds, and the left one used only (H2) and convergence. ∎

</details>

Published forms: Rawlings, Mayne and Diehl (2017, *RMD* below), Theorem 2.56, for $\mathcal X_f=\lbrace x_s\rbrace$, $F=0$;
Grüne (2019), Section 5.1, convergence.

### Corollary 16.1 (core): warm starts

The *shifted plan* is the plan of the step before without its first input, with $\kappa_f(x_N)$ appended. Let the
controller use at every step any feasible plan that costs no more than the shifted one. Under (H1) and (H2) the closed
loop stays feasible and converges to $x_s$. Under (H3) $x_s$ is also stable, if $\mathcal X_f$ contains all states of
$\mathcal X_N$ near $x_s$ and the first plan from each of them costs at most $F(x_0)+N\ell_s$, as $N$ steps of
$\kappa_f$ do. So a local solver is enough, if the shifted plan is kept whenever the solver returns a worse one.

<details><summary>Proof (try it first: what does the appended step cost?)</summary>

By (H1) the appended step changes the cost by at most $\ell_s$. So the costs $J$ of the plans in use satisfy
$J(x^+)\le J(x)-\ell(x,u)+\ell_s$, which is the inequality of (a). Also $J-N\ell_s\ge W_N\ge c-\Lambda$, as in (b),
where (H0) was not used. So the sum $J-N\ell_s+\Lambda$ is at least $c$ and falls by at least
$\sigma(\lvert x-x_s\rvert)$ in every step, and $x_t\to x_s$ as in (b). Under (H3) $c=c_s$ by the proof of (c), so the
sum is at least $c_s+\sigma(\lvert x-x_s\rvert)$. Near $x_s$ it starts at most at $F(x_0)+\Lambda(x_0)$, which is finite
there and tends to $c_s$ as $x_0\to x_s$. Since it never rises, the whole run stays near $x_s$.

Both conditions on the start are needed (O1). For $x^+=x+u$, $\ell=x^2+u^2$, $\mathcal X_f=\lbrace0\rbrace$, $F=0$ and
$N=2$ the first plan $(5,-5-x_0)$ leads from every $x_0\ne0$ near 0 to $5+x_0$ and then to 0. For $x^+=u$, the same
$\ell$, $\mathcal X_f=\mathbb R$, $F=x^2$, $\kappa_f=0$ and $N=1$ the first plan $u_0=1$ leads from every $x_0$ to 1 and
then to 0. ∎

</details>

### Proposition 16.1 (core): a terminal cost for tracking

Let $f(0,0)=0$ with $(0,0)$ an interior point of $\mathcal X\times\mathcal U$, let $f$ have the derivatives $A,B$ there, and
let $\ell=x^\top Qx+u^\top Ru$. Let $A_K=A-BK$ be Schur, $Q_K=Q+K^\top RK\succ0$, $\beta>1$, and let $P$ solve
$A_K^\top PA_K-P=-\beta Q_K$. Then for every small enough $c>0$ the choice $\mathcal X_f=\lbrace x^\top Px\le c\rbrace$,
$F=x^\top Px$, $\kappa_f=-Kx$ satisfies (H1). For the LQR gain, $P$ is $\beta$ times the Riccati solution. For $\beta=1$
the inequality can fail at every $x\ne0$ (Exercise 2).

<details><summary>Proof (try it first: the linear part leaves a quadratic reserve)</summary>

With $u=-Kx$ the plant is $x^+=A_Kx+e$ with $e=o(\lvert x\rvert)$. So

$$F(x^+)-F(x)+\ell=-(\beta-1)x^\top Q_Kx+2x^\top A_K^\top Pe+e^\top Pe=-(\beta-1)x^\top Q_Kx+o(\lvert x\rvert^2),$$

which is at most 0 near 0, because $Q_K\succ0$. There $F(x^+)\le F(x)\le c$, so $\mathcal X_f$ is kept. For small $c$ it lies
in any given ball ($P\succ0$ by the statement of Chapter 12), hence inside the constraints. The Riccati solution $P_D$
satisfies $A_K^\top P_DA_K-P_D=-Q_K$, and the solution is unique. ∎

</details>

**Example (core): swing-up of P3** (setting in O6). The loop swings up and costs less than its first plan promises (O7).
There are two ways to swing. After ten steps the shifted plan leads the solver to a locally optimal plan of cost 295, and
zero inputs lead it to another one, of cost 591 (O8).

### Proposition 16.2 (core): a detectable stage cost is strictly dissipative

Let $x^+=Ax+Bu$ and $\ell=\lvert Cx\rvert^2+u^\top Ru$ with $R\succ0$. The pair $(A,C)$ is detectable exactly if some
$S\succeq0$ and $\varepsilon>0$ satisfy

$$(Ax+Bu)^\top S(Ax+Bu)-x^\top Sx\le\ell(x,u)-\varepsilon\lvert x\rvert^2\quad\text{for all }x,u.$$

So $V_N+x^\top Sx$ is a Lyapunov function in the case $Q\succeq0$ of Theorem 15.1, which Chapter 15 proves without one.

<details><summary>Proof (try it first: write the plant as a stable system driven by Cx and u)</summary>

Let $(A,C)$ be detectable. Then $(A^\top,C^\top)$ is stabilizable, and Theorem 13.2 for this pair with unit weights
gives an $L$ with $A_L=A-LC$ Schur. Choose $S_0\succ0$ with $A_L^\top S_0A_L-S_0=-I$ (Chapter 12). Then $x^+=A_Lx+v$
with $v=LCx+Bu$. Write $\lvert y\rvert_0^2=y^\top S_0y$ and let $s_0$ be the largest eigenvalue of $S_0$. For $\eta>0$,

$$\lvert x^+\rvert_0^2\le(1+\eta)\lvert A_Lx\rvert_0^2+(1+\tfrac1\eta)\lvert v\rvert_0^2,\qquad\lvert A_Lx\rvert_0^2=\lvert x\rvert_0^2-\lvert x\rvert^2.$$

With $\eta=1/(2s_0)$ this gives $\lvert x^+\rvert_0^2-\lvert x\rvert_0^2\le-\frac12\lvert x\rvert^2+(1+2s_0)s_0\lvert v\rvert^2$.
Moreover $\lvert v\rvert^2\le2c_0\ell$ with $c_0=\max(\lVert L\rVert^2,\lVert B\rVert^2/r_0)$, where $r_0$ is the smallest
eigenvalue of $R$. For any $M>0$ with $M\ge2c_0s_0(1+2s_0)$ take $S=S_0/M$ and $\varepsilon=1/(2M)$.

Conversely, let the inequality hold and suppose that $(A,C)$ is not detectable. Then $Av=\mu v$ and $Cv=0$ for some
$v\ne0$, possibly complex, with $\lvert\mu\rvert\ge1$. Put $u=0$ and add the inequality for the real and the imaginary part
of $v$: $(\lvert\mu\rvert^2-1)v^\ast Sv\le-\varepsilon\lvert v\rvert^2<0$. This is impossible for $S\succeq0$. ∎

$R\succ0$ is needed: for $x^+=u$ and $\ell=0$ the pair is detectable, but the inequality at $x=0$ forces $S=0$, and then no
$\varepsilon>0$ is left.

</details>

### Proposition 16.3 (core): the stirred tank

The concentrations of a substance and of its product in a tank are $x_1,x_2$, and the feed is $u\in[0,20]$:

$$\dot x_1=\tfrac u{10}(1-x_1)-1.2x_1,\qquad\dot x_2=-\tfrac u{10}x_2+1.2x_1,\qquad\text{cost per minute }-2ux_2+\tfrac u2 .$$

The best steady state is $x_s=(\frac12,\frac12)$ with $u_s=12$ and cost $-6$ per minute. Let the feed be constant over
sampling intervals of any length, $\ell$ the integral of the cost over one interval, and $\mathcal X=\mathcal X_f$ the set
$x_1,x_2\ge0$, $x_1\le0.9$, $x_1+x_2\le1$. Then the plant is strictly dissipative,
$F=-10(x_1-\frac12)-20(x_2-\frac12)$ is exactly the excess cost of holding $u=12$ for ever, and Theorem 16.1 applies for
every $N\ge1$.

<details><summary>Proof (try it first: look for a storage function whose derivative cancels the feed)</summary>

On each of the four edges of $\mathcal X$ the flow does not point outward, so $\mathcal X$ is kept for every feed. With
$r=x_2/(1-x_1)$ the feed cancels in $\dot r=1.2\frac{x_1}{1-x_1}(1-r)$. Put

$$\Lambda=20x_2-5\ln(1-x_1)+\tfrac12(r-1)^2 .$$

Along the flow $\frac{d}{dt}(20x_2-5\ln(1-x_1))=-2ux_2+\frac u2+24x_1-\frac{6x_1}{1-x_1}$, so for every feed

$$\Big(-2ux_2+\tfrac u2+6\Big)-\dot\Lambda=\frac{6(1-2x_1)^2+1.2x_1(r-1)^2}{1-x_1}.$$

The right side is zero only at $x_1=\frac12$, $r=1$, which is $x_s$. Integrate over one interval. The result is continuous in
$(x,u)$ on a compact set and positive for $x\ne x_s$, so it is bounded below by a function of $\lvert x-x_s\rvert$ of class
$\mathcal K$. This is (H2). For $u=12$ one finds $\dot F=-12+24x_2$, which is minus the excess cost $-24x_2+6+6$. This
is (H1) with equality. Everything is continuous and $\mathcal X_f=\mathcal X$, so (H0) and (H3) hold. ∎

</details>

Diehl, Amrit and Rawlings (2011), the source of the plant, add a quadratic penalty to obtain a linear storage function.

**Example (core).** Total cost beyond $-6$ per minute for intervals of half a minute (O11):

| Start | Hold $u=12$: $F(x_0)$ | Tracking MPC, $N=8$ | Economic MPC, $N=1$ | Economic MPC, $N=8$ | Lower bound of Theorem 16.1(d) |
|---|---|---|---|---|---|
| $(0,0)$ | 15 | 14.880638 | 14.252956 | 14.252956 | 13.465736 |
| $(0.1,0.1)$ | 12 | 11.945935 | 11.450635 | 11.450612 | 10.938933 |
| $(0.9,0.1)$ | 4 | 3.970425 | 2.939120 | 2.939118 | $-0.047190$ |
| $(0.1,0.9)$ | $-4$ | $-4.058986$ | $-4.549365$ | $-4.549388$ | $-5.061067$ |

Both controllers reach $x_s$, so their long-run averages agree; economic MPC gains only on the way.

### Proposition 16.4 (core): a cycle beats rest

For $0\le a<1$ let $x^+=ax+(1-a)u$ and $\ell=(x+\frac u3)(2u-x)+(x-u)^4$ (Angeli, Amrit and Rawlings 2012, Example 4.3).
The steady states $x=u$ cost $\frac43x^2$, so 0 is the best. Put $p=\frac{4a+5}{6(1-a)}$.

1. If $a\ge\frac12$, the plant is strictly dissipative with $\Lambda=px^2$, and Theorem 16.1 applies, for example with
   $\mathcal X_f=\lbrace0\rbrace$, $F=0$ and bounded inputs.
2. If $a<\frac12$, the cycle between $X$ and $-X$ with $X^2=\frac1{48}(1-a)^2(3+a)(1-2a)$ has the average cost
   $-\frac1{144}(3+a)^2(1-2a)^2$. No path has a lower one, and no storage function exists.
3. Take $F=-px^2$ and $\mathcal X=\mathcal X_f=[-r,r]$, with $r>X$ if $a<\frac12$, and $\lvert u\rvert\le\bar u$ with
   $\bar u\ge r\frac{1+a}{1-a}$, so that every state reaches every other in one step. For every $N$, MPC settles at 0 if
   $a\ge\frac12$. If $a<\frac12$ it settles on the cycle from every start with $0<\lvert x_0\rvert<\sqrt2X$, and from every
   other start unless the state hits 0 exactly.

At $a=\frac12$ the quadratic part of the problem has the loop multiplier $-1$ (Fact 1, O14).

<details><summary>Proof (try it first: write the cost in x minus x⁺ and x plus x⁺)</summary>

Let $b=\frac1{1-a}$, $q=\frac16(2a-1)(a+3)$ and $g(s)=qb^2s^2+b^4s^4$. Insert $u=(x^+-ax)b$ and compare coefficients (O14):

$$\ell+px^2-p(x^+)^2=g(x-x^+)+\tfrac13(x+x^+)^2=:G(x,x^+).$$

*Part 1.* For $q\ge0$, $G\ge b^4(x-x^+)^4+\frac13(x+x^+)^2$. One of $\lvert x-x^+\rvert$, $\lvert x+x^+\rvert$ is at least
$\lvert x\rvert$, so $G\ge\sigma(\lvert x\rvert)$ with $\sigma(r)$ the smaller of $b^4r^4$ and $\frac13r^2$.

*Part 2.* For $q<0$ the least value of $g$ is $-\frac14q^2$, at $s^2=-q/(2b^2)$. So $G\ge-\frac14q^2$, with equality exactly
for $x^+=-x$ and $4x^2=-q/(2b^2)$, which is the cycle. By Lemma 16.2 with the supply rate $\ell+\frac14q^2$ and the storage
function $px^2\ge0$, no path has a lower average. The cycle is a closed path with negative total cost, so by Lemma 16.2
there is no storage function for $s=\ell-\ell_s=\ell$.

*Part 3, reduction.* With $F=-px^2$ the cost of a plan is $-px_0^2$ plus the sum of $G(x_k,x_{k+1})$, and the states of a
plan are free in $[-r,r]$. Put $y_k=(-1)^kx_k$ and $\psi(y,y')=g(y+y')+\frac13(y-y')^2$, which is symmetric. Then
$G(x_k,x_{k+1})=\psi(y_k,y_{k+1})$. So $U=V_N+px^2$ is the least sum of $\psi$ over $N$ steps from $y_0$. The closed loop,
written in $(-1)^tx_t$, moves $y_0$ to $y_1$, where $y_0,\dots,y_N$ is a best path; let $c_1,\dots,c_N$ be the costs of its
steps.

*Part 3, descent.* From $y_1$ there are two candidates: follow the path to $y_N$ and go back one step, or go back to $y_0$,
return, and follow the path to $y_{N-1}$. They cost $U(y_0)-c_1+c_N$ and $U(y_0)+c_1-c_N$, so
$U(y_1)\le U(y_0)-\lvert c_1-c_N\rvert$. Hence $U$ converges along the closed loop.

*Part 3, limits.* Let $y_0$ now be a limit point of the closed loop. By compactness and continuity it has a best path
$y_0,\dots,y_N$, a limit of best paths, with $U(y_1)=U(y_0)$ and $c_1=c_N$. Let $a_j$ be the mean of $c_{j+1},\dots,c_N$. After
$j\ge1$ steps, going back and forth over step $j$ is allowed, so $a_j\le c_j$. Then $a_{j-1}$, a mean of $c_j$ and copies of
$a_j$, satisfies $a_j\le a_{j-1}\le c_j$. So $c_N=a_{N-1}\le\dots\le a_0\le c_1$, all are equal, and all steps cost the same.
Going back and forth between $y_0$ and $y_1$ is therefore a best path from $y_0$, and also from $y_1$. (For $N=1$ this follows
at once from $U(y_1)=U(y_0)$.) The last point of a best path is free, and one of the two paths ends with the step from $y_0$
to $y_1$, the other with the step from $y_1$ to $y_0$. So on $[-r,r]$ the point $y_1$ minimizes $\psi(y_0,\cdot)$ and $y_0$
minimizes $\psi(y_1,\cdot)$. Test the first-order condition at $y_1$ with $y_0$, and the one at $y_0$ with $y_1$:

$$\big(g'(y_0+y_1)-\tfrac23(y_0-y_1)\big)(y_0-y_1)\ge0,\qquad\big(g'(y_0+y_1)+\tfrac23(y_0-y_1)\big)(y_1-y_0)\ge0 .$$

The sum is $-\frac43(y_0-y_1)^2\ge0$, so $y_1=y_0$. The first-order condition is now $g'(2y_0)(w-y_0)\ge0$ for all
$w\in[-r,r]$. Since $g'(s)>0$ for $s>2X$ (for all $s>0$ if $q\ge0$), the ends $\pm r$ are excluded, so $g'(2y_0)=0$ and
$y_0\in\lbrace0,X,-X\rbrace$, or $y_0=0$ if $q\ge0$. Every limit point has $y_1=y_0$, so the steps of the closed loop tend to 0
and the sequence converges to one of these points.

*Part 3, which limit.* Let $q<0$. Staying at $y$ costs $Ng(2y)$, which is negative for $0<\lvert y\rvert<\sqrt2X$, so $U<0$
there. If a run converges to 0, all steps in the limit cost $\psi(0,0)=0$, so $U$ tends to 0. Since $U$ never rises, such a
run never visits a state with $0<\lvert x\rvert<\sqrt2X$, so it reaches 0 by hitting it. Let $q\ge0$. Then
$\sigma(\lvert x_t\rvert)\le U(x_t)\le U(x_0)\le Ng(2x_0)$, so 0 is also stable. ∎

</details>

### Theorem 16.2 (core): multipliers are gradients of the value

Minimize $J(z)$ subject to $g(z)=0$ and $h(z)\le0$. An inequality with $h_i(\bar z)=0$ is *active* at $\bar z$. Let
$L=J+\lambda^\top g+\eta^\top h$.

1. (Karush-Kuhn-Tucker, KKT.) Let the data be continuously differentiable, $\bar z$ a local minimizer, and the gradients of
   $g$ and of the active inequalities linearly independent there. Then unique $\lambda$ and $\eta\ge0$ satisfy
   $\nabla_zL(\bar z)=0$ and $\eta_ih_i(\bar z)=0$ for all $i$.
2. (Envelope.) Let the data be twice continuously differentiable in $z$ and a parameter $\theta$. At $\bar\theta$ let part 1
   apply, with $\eta_i>0$ for the active inequalities and $d^\top(\nabla_z^2L)d>0$ for all $d\ne0$ orthogonal to these
   gradients. Then for $\theta$ near $\bar\theta$ the minimizer near $\bar z$ and its multipliers are continuously
   differentiable, and its value has the gradient $\nabla V=\partial_\theta L$. For a constraint $h_i\le\theta_i$ this is
   $\partial V/\partial\theta_i=-\eta_i$. If $\bar z$ is a global minimizer and the constraints do not contain $\theta$, it is enough
   that the least value $V$ and $J(\bar z,\cdot)$ are differentiable at $\bar\theta$; then $\nabla V=\partial_\theta J$.
3. (Costates.) In the MPC problem write the dynamics as constraints $f(x_k,u_k)-x_{k+1}=0$ with multipliers $\lambda_{k+1}$,
   and let only the inputs have bounds. Then the gradients are always independent, $\lambda_N=\nabla F(x_N)$ and
   $\lambda_k=\nabla_x\ell+f_x^\top\lambda_{k+1}$. Under the hypotheses of part 2, $\lambda_k=\nabla V_{N-k}(x_k)$, with
   $V_{N-k}$ the value of this local plan. For linear-quadratic problems without active bounds $\lambda_k=2P_kx_k$, with $P_k$
   the Riccati iterate.

<details><summary>Proof (try it first: for part 1 bend a line so that it stays feasible; for part 2 differentiate L)</summary>

*Part 1.* Collect $g$ and the active $h_i$ in $G$, let $M=DG(\bar z)$, which has independent rows, and
$M^+=M^\top(MM^\top)^{-1}$. Let $d$ satisfy $Dg(\bar z)d=0$ and $Dh_i(\bar z)d\le0$ for the active $i$. The equation
$G(\bar z+td+M^+y)=tMd$ holds at $t=0$, $y=0$, and its derivative in $y$ there is $MM^+=I$. The implicit function theorem gives a
curve $y(t)$, and differentiating gives $y'(0)=0$. So $z(t)=\bar z+td+M^+y(t)$ has the direction $d$ at $t=0$ and is feasible
for small $t\ge0$. Hence $\nabla J\cdot d\ge0$. If $Md=0$, both $d$ and $-d$ qualify, so $\nabla J$ is orthogonal to the kernel
of $M$: $\nabla J=-M^\top\nu$, with $\nu$ unique because the rows are independent. For an active inequality $i$ take
$d=-M^+e_i$, so that $Md=-e_i$. Then $0\le\nabla J\cdot d=-\nu^\top Md=\nu_i$. Inactive inequalities get the multiplier 0.

*Part 2, the last sentence.* $\bar z$ stays feasible, so $J(\bar z,\theta)-V(\theta)$ is nonnegative. It vanishes at
$\bar\theta$, so its gradient there is zero.

*Part 2, the branch.* Consider $\nabla_zJ+D_zG^\top\nu=0$, $G=0$ as equations for $(z,\nu)$. The Jacobian is
$[[H,M^\top],[M,0]]$ with $H=\nabla_z^2L$. It is invertible: $Hd+M^\top n=0$ and $Md=0$ give $d^\top Hd=0$, so $d=0$, and then
$n=0$. So there is a continuously differentiable branch $(z(\theta),\nu(\theta))$. By continuity its inactive inequalities stay
strict and its $\eta_i$ stay positive.

*Part 2, the branch is the minimizer.* At $\bar\theta$, $\bar z$ is the only minimizer in a small closed ball. Otherwise there
are feasible $z_n\to\bar z$, $z_n\ne\bar z$, with $J(z_n)\le J(\bar z)$, and the directions of $z_n-\bar z$ have a limit point
$d$, $\lvert d\rvert=1$. Then $Dg(\bar z)d=0$, $Dh_i(\bar z)d\le0$ and $\nabla J\cdot d\le0$. By part 1
$\nabla J\cdot d=-\sum\eta_iDh_i(\bar z)d\ge0$, so $Dh_i(\bar z)d=0$ for all active $i$, that is $Md=0$. But
$L(z_n)\le J(z_n)\le J(\bar z)=L(\bar z)$, while Taylor's formula with $\nabla_zL=0$ gives
$L(z_n)-L(\bar z)=\frac12\lvert z_n-\bar z\rvert^2(d^\top Hd+o(1))>0$, a contradiction. For $\theta\to\bar\theta$ the minimizers
in the ball converge to $\bar z$: they do no worse than $z(\theta)$, and every limit point is feasible at $\bar\theta$. Near
$\bar z$ the active gradients stay independent, so by part 1 these minimizers have multipliers, which converge to those of
$\bar z$. So all $\eta_i$ with $i$ active at $\bar z$ are positive and these inequalities stay active. The minimizers therefore
solve the equations of the branch, and by uniqueness they are the branch.

*Part 2, the gradient.* On the branch $G=0$, so $V(\theta)=L(z(\theta),\nu(\theta),\theta)$. Since $\nabla_zL=0$ and
$\partial_\nu L=G=0$, only $\partial_\theta L$ remains.

*Part 3.* Take the states $x_0,\dots,x_N$ and the inputs as variables, and add the constraint $x-x_0=0$ with multiplier
$\lambda_0$, where the parameter $x$ is the given state. In the columns of the states the gradients of the equality constraints
form a triangular matrix with $-1$ on the diagonal, and an active input bound has no entry there. So all are independent.
Setting the derivatives of $L$ in $x_N$ and $x_k$ to zero gives the recursion, and part 2 gives $\nabla V_N(x)=\lambda_0$. The
rest of the plan from $x_k$ on solves the problem with horizon $N-k$, with the same multipliers. It inherits the second-order
condition, because its directions, extended by zero, are directions of the full problem. So $\lambda_k=\nabla V_{N-k}(x_k)$. For
a quadratic value $x^\top P_kx$ the gradient is $2P_kx$. ∎

</details>

| Hypothesis | What fails without it |
|---|---|
| Independent gradients | Minimize $z$ subject to $z^2\le0$: the minimizer is 0, and no multiplier exists |
| $\eta_i>0$ | Minimize $(z-\theta)^2$ over $z\le0$: the minimizer has a corner at $\theta=0$ |
| Second-order condition | Minimize $\theta z$ over $\lvert z\rvert\le1$: the value $-\lvert\theta\rvert$ has a corner |

### Corollary 16.2 (core): the slope of the terminal cost

Under (H0) to (H3), let $x_s$ and $u_s$ be interior points of $\mathcal X_f$ and $\mathcal U$, and $f,\ell,F,\Lambda$
differentiable there. Then $\nabla F(x_s)=-\nabla\Lambda(x_s)$, and this vector is a multiplier $\lambda_s$ of the
steady-state problem: minimize $\ell(x,u)$ subject to $f(x,u)-x=0$. So a quadratic terminal cost centred at $x_s$ violates
the hypotheses unless $\lambda_s=0$. For the tank $\lambda_s=(-10,-20)$, and such a cost moves the limit of the loop (O13).

<details><summary>Proof (try it first: two functions have their minimum at the steady state)</summary>

By (H2) $\tilde\ell=\ell-\ell_s+\Lambda(x)-\Lambda(f(x,u))\ge0$, with equality at $(x_s,u_s)$. So its gradient is zero there:
$\nabla_x\ell+\nabla\Lambda-f_x^\top\nabla\Lambda=0$ and $\nabla_u\ell-f_u^\top\nabla\Lambda=0$. With
$\lambda_s=-\nabla\Lambda(x_s)$ this is the KKT system for $L=\ell+\lambda_s^\top(f-x)$. By the proof of (c), $F+\Lambda$ has its
minimum on $\mathcal X_f$ at $x_s$, so $\nabla F(x_s)=-\nabla\Lambda(x_s)$. ∎

In Proposition 16.3 the state $x_s$ lies on the edge $x_1+x_2=1$ of $\mathcal X_f$. With $x_1+x_2\le2$ in place of
$x_1+x_2\le1$ the proposition and its proof stay true (O10), and $x_s$ is an interior point.

</details>

### Proposition 16.5 (room): a terminal cost for an economic stage cost

<details><summary>Statement and proof (try it first: a linear term, then the same reserve as in Proposition 16.1)</summary>

Let $x_s$ and $u_s$ be interior points of $\mathcal X$ and $\mathcal U$, let $f$ and $\ell$ be twice continuously differentiable
near them, with $A,B$ the derivatives of $f$ there, and let $A_K=A-BK$ be Schur. Write $z=x-x_s$,
$\bar f(z)=f(x_s+z,u_s-Kz)-x_s$ and $\bar\ell(z)=\ell(x_s+z,u_s-Kz)-\ell_s$. Let $q$ and $H$ be the gradient and the Hessian
of $\bar\ell$ at 0, $g=(I-A_K^\top)^{-1}q$, and $E=\sum_ig_i\nabla^2\bar f_i(0)$. For $\varepsilon>0$ let $S$ and $\Pi$ solve

$$S-A_K^\top SA_K=\tfrac12(H+E)+\varepsilon I,\qquad\Pi-A_K^\top\Pi A_K=I .$$

Then for small $c>0$ the choice $\mathcal X_f=\lbrace z^\top\Pi z\le c\rbrace$, $F=g^\top z+z^\top Sz$, $\kappa_f=u_s-Kz$
satisfies (H1). If the plant is strictly dissipative and $\Lambda$ is differentiable at $x_s$, the first two equations in the
proof of Corollary 16.2 give $q=-(I-A_K^\top)\nabla\Lambda(x_s)$, so $g=-\nabla\Lambda(x_s)$ for every $K$.

*Proof.* Insert the Taylor expansions of $\bar f$ and $\bar\ell$ into $F(\bar f(z))-F(z)+\bar\ell(z)$. The linear part is
$g^\top(A_K-I)z+q^\top z=0$. The quadratic part is
$z^\top\big(\frac12E+A_K^\top SA_K-S+\frac12H\big)z=-\varepsilon\lvert z\rvert^2$. So the sum is at most 0 near 0. In the same way
$\bar f(z)^\top\Pi\bar f(z)-z^\top\Pi z=-\lvert z\rvert^2+o(\lvert z\rvert^2)$, so small sublevel sets of $z^\top\Pi z$ are
kept. ∎

The source is Amrit's thesis (2011), Lemma 3.27 and Theorem 3.28. There $S$ is built without $E$, and the margin is only
asked to make the right side of the equation for $S$ positive definite. For $x^+=\frac x2+x^2$ and $\ell=x$ this $F$ violates
(H1) near 0 if $\varepsilon<2$ and satisfies it if $\varepsilon>2$ (O18).

</details>

### State without proof

| Statement | Source and its hypotheses | Status |
|---|---|---|
| Converse: if no admissible path has an average cost below $\ell_s$, then for each $N$ the plant is dissipative (not strictly) on the pairs of feasible paths that stay among the states reachable from $x_s$ and steerable to $x_s$ in $N$ steps | Müller, Angeli and Allgöwer (2015), Theorem 3; $f,\ell$ continuous, the set of admissible pairs compact | core, one sentence |
| Without terminal conditions the loop reaches only a neighbourhood of $x_s$, which shrinks to $x_s$ as $N\to\infty$ | Grüne (2019), inequality (34) in Section 5.2, which refers to Grüne and Pannek (2017), Theorem 8.33, for the proof; $\mathcal X$ bounded, and Assumption 12: strict dissipativity with $\Lambda$ bounded below, and $\Lambda$ and the values $V_N$ (original and rotated) continuous at $x_s$, uniformly in $N$ up to an error that tends to 0 | room |
| Without constraints a plan can also be computed by repeated Riccati recursions along the last trajectory. The iterative linear-quadratic regulator (iLQR) linearizes $f$; differential dynamic programming (DDP) also uses the second derivatives of $f$, weighted with estimates of the costates of Theorem 16.2 | RMD, Section 8.8.6 | room, one sentence |

## Numbers the companion must reproduce

| Label | Quantity and setting | Value | How obtained |
|---|---|---|---|
| O1 | The counterexamples of Lemma 16.1, of the table of hypotheses and of Corollary 16.1. $x^+=2x+u$, $\ell=u^2$: factor of the loop for $N=1$ with $F=0$ and $F=3x^2$; least value over $u$ of $\ell+\Lambda(x)-\Lambda(x^+)$ at $x=1$ for $\Lambda=-\vartheta x^2$, $\vartheta=\frac12,1,2,3$ | as stated there; 2 and $\frac12$; $\frac56$, 1, $\frac23$, 0 | exact fractions |
| O2 | Terminal cost with $\beta=1$ and $\beta=\frac{21}{20}$ | folded in Exercise 2 | exact fractions; root finding |
| O3 | Detectable plant | folded in Exercise 3 | value iteration; smallest eigenvalue |
| O4 | P2 from $(5,2)$, $N=20$, $\lvert u\rvert\le\bar u=1$, $F=x^\top Px$: value; $\lambda_0$; $\partial V/\partial\bar u$. From $(0.3,0.1)$, where no bound is active: $\lambda_k=2Px_k$ | 215.666789; $(69.198879,161.625924)$; $-237.912664$ | active-set solution and costate recursion, against difference quotients |
| O5 | Input and Hamiltonian in discrete time | folded in Exercise 4 | exact fractions |
| O6 | P3 with $\lvert u\rvert\le5$, Runge-Kutta step 0.05, $\ell=\theta^2+0.1\dot\theta^2+0.01u^2$ with the angle $\theta$ measured from the upright position, $N=60$, $\beta=1.05$, the LQR gain, and the largest $c$ with $\lvert Kx\rvert\le5$ on $\mathcal X_f$: gain; spectral radius of the linear loop; level $c$; largest angle in $\mathcal X_f$; largest value of $(F(x^+)-F(x)+\ell)/\lvert x\rvert^2$ on 24,000 points of $\mathcal X_f$ | $(21.455420,6.656829)$; 0.854002; 0.908803; 0.342474; $-0.00765$ | Riccati equation; grid |
| O7 | P3 from hanging: $V_N$; cost of 80 steps of the loop; largest excess over the inequality of Corollary 16.1 | 407.1654; 407.1340; below $10^{-6}$ | sequential quadratic programming |
| O8 | P3 after ten steps, at $(\theta,\dot\theta)=(3.634177,1.534607)$: cost and first input of the two plans; smallest eigenvalue of $d^\top(\nabla_z^2L)d$ as a quadratic form in the changes of the inputs that keep the active constraints (second-order condition of Theorem 16.2). The second plan ends on the edge of $\mathcal X_f$, so for it the terminal constraint is active | 294.6244 with $+5$, 591.1609 with $-5$; 0.0201 and 0.0306 | two first guesses; second-order condition |
| O9 | P3, the 80 steps of O7 with JuMP and Ipopt, tolerance $10^{-9}$: iterations per solve (median, largest). First guess: the shifted plan; or zero inputs with all states equal to the present one | 11.5, 49 (the first solve, which has no plan to shift); or 38, 105, and this loop does not swing up. Solver time, median and standard deviation: 11 and 6 ms; or 37 and 14 ms | Julia with Ipopt.jl 1.16.0, two runs with equal iteration counts; not in the script |
| O10 | Tank: best steady feed and cost; $\lambda_s$; storage identity and (H1) at 200 random states with $x_1+x_2\le2$ | 12 and $-6$; $(-10,-20)$; exact up to rounding | exact fractions; matrix exponential and quadrature |
| O11 | Tank: total costs. Tracking MPC minimizes $\frac12\lvert x-x_s\rvert^2+\frac1{200}(u-12)^2$ per step; its terminal cost is the sum of this cost under the constant feed 12. The lower bound uses $\Lambda$ without the term $\frac12(r-1)^2$, which is still a storage function. First feed of the best plan from $(0.9,0.1)$ for $N=1$ and 8 | table after Proposition 16.3; 0 | gradient method from several first guesses |
| O12 | Tank: $W_N(0.1,0.1)$ for $N=0,\dots,4$; $W_1$ along the loop from $(0.1,0.9)$; the same with $\Lambda-\Lambda(x_s)$ added | 12, 11.452489, 11.450699, 11.450617, 11.450612; $-4.547511$, 0.188253, $-0.035947$, 0.006652; 0.513556, 0.001916, 0.000066, 0.000002 | the same |
| O13 | Tank with $F=0$, $N=1$: limit of $x_1$, cost per minute. With $F=10\lvert x-x_s\rvert^2$, $N=1,2,4$: limit of $x_1$ | 0.625, $-5$; 0.594686, 0.483783, 0.499091 | the same |
| O14 | Proposition 16.4: identity; at $a=\frac12$ the double Riccati solution and the loop; at $a=\frac14$ $X^2$, $X$, average cost, input on the cycle | exact; $-\frac73$ and $-1$; $\frac{39}{2048}$, 0.137996, $-\frac{169}{9216}$, 0.229994 | exact fractions; value iteration on a grid |
| O15 | Loops of Proposition 16.4, $r=1$, from 0.9, $N=1$ and 5 | 0 at $a=\frac34$; the cycle at $a=\frac14$ | dynamic programming on a grid, then descent |
| O16 | Steady state left by its own best plan | folded in Exercise 6 | smallest eigenvalue |
| O17 | Several moves per plan | folded in Exercise 1 | stationary variance; tank |
| O18 | Proposition 16.5. For $x^+=\frac x2+x^2$, $\ell=x$: sign of $F(x^+)-F(x)+\ell$ at $x=\pm\frac1{100}$, with $E$ and $\varepsilon=1$; without $E$, for $\varepsilon=1$ and $\varepsilon=3$. Tank: $g$ for $K=0$ and $K=(2,-3)$ | negative; positive, negative; $(-10,-20)$ both times | exact fractions; derivatives of the plant |

## Companion

Julia with JuMP and Ipopt, on the tested code of Weeks 13 and 15. Paths are relative to `experiments/julia/`.

| File | Content | Status |
|---|---|---|
| `week16/nmpc.jl` | `pendulum` (right side of P3, so far only in Python: `deriv_upright` in `../python/week14/nonlinear.py`); `rk4`; `build_nmpc` (states and inputs as variables, dynamics as constraints, the initial state as a JuMP parameter, so that one model serves the whole loop); `solve_plan!` (plan, cost, costates as constraint duals, iterations, time); `shift_plan` | core |
| `week16/economic.jl` | `tank_step` in closed form, with the limit for zero feed, because the best first feed from $(0.9,0.1)$ is 0; `flip_step`, `flip_cost` | core |
| `week16/runtests.jl` | tests below; the shared `runtests.jl` finds the folder by itself | core |
| `week16/figure_data.jl`, `../python/week16/make_fig.py` | data and drawing, as in Week 15 | core |

Reuse by `include`: `dare_gain` from `week13/lqr.jl`; `build_mpc_qp`, `solve_mpc` and `terminal_region` from
`week15/mpc.jl`. The Julia suites have no tier markers, so the tier goes into the name of the test set.

| Test | Tier | Oracle |
|---|---|---|
| Identities of the flip plant and of the tank | tier1 | O10, O14 |
| P2: value of Ipopt against OSQP to $10^{-4}$ (Ipopt relaxes bounds by $10^{-8}$); costates against $2P_kx_k$ and difference quotients | tier2 | O4 |
| Swing-up: the loop; the inequality of Corollary 16.1; at step ten the shifted plan is cheaper by at least 100 | tier2 | O7, O8 |
| Tank: economic and tracking MPC | tier2 | O11 |
| Flip: 0 at $a=\frac34$, the cycle at $a=\frac14$; three first guesses per step | tier2 | O15 |

| Item | What to do, or what was measured |
|---|---|
| Shared project file | In `experiments/julia` run `Pkg.Registry.update()` and `Pkg.add("Ipopt"; preserve=PRESERVE_ALL)`, add `Ipopt = "1"` under `[compat]`, commit `Project.toml` and `Manifest.toml`. With Julia 1.11.7 and the registry of December 2026 this adds Ipopt.jl 1.16.0 (Ipopt_jll 300.1400.1902+0) and eleven packages that it needs, twelve in all, and changes no existing version. Ipopt.jl 1.17 needs MathOptInterface 1.55 or later, and the manifest pins 1.50.1 |
| Run time of the tests | With Ipopt.jl 1.16.0 a prototype (59 checks) took 80 seconds on one thread of a busy machine, mostly compilation; the 82 solves of the swing-up took 2 seconds |
| Continuous integration | not measured |

## Figures

| Figure | Shows | Fixed by |
|---|---|---|
| 1 (core) | Two ways to swing: the two plans of O8 in the plane of angle and speed, and their inputs against time | O8 |
| 2 (core) | Tank: left, loops of economic and tracking MPC from four starts in the plane $x_1,x_2$; right, $W_1$ and $W_1+\Lambda-\Lambda(x_s)$ against the step from $(0.1,0.9)$. Only the second falls at every step | O11, O12 |
| 3 (room) | Limit of $\lvert x\rvert$ against $a$: the curve $X(a)$, 0 from $a=\frac12$ on, and MPC runs as points | O14, O15 |

## Exercises

**1 (core). Several moves per plan.** Let MPC apply the first $m\le N$ inputs of each plan before it plans again: a temporally
extended action, called *option* in reinforcement learning. (a) Show that (a) and (b) of Theorem 16.1 hold for every $m$.
(b) On P1 with $a=1$, terminal cost $\varphi x^2$ with $\varphi=\frac12(1+\sqrt5)$, and noise of variance 1, find the average
cost for every $m$. (c) If every plan costs $c$, which $m$ is best, and what is the average cost for $c=3$?

<details><summary>Answer (try it first: the rest of a plan is a plan for a shorter horizon)</summary>

(a) The rest of the plan after $m$ moves is a plan of length $N-m$, and $W_{N-m}\ge W_N$. So $W_N(x_m)$ is at most $W_N(x_0)$
minus the sum of $\ell-\ell_s$ over the $m$ moves. The rest of the proof is unchanged. (b) By Fact 2 the average is
$(J_0+\dots+J_{m-1})/m$ with $J_d=\varphi+d$, that is $\varphi+\frac{m-1}2$. Without noise every $m$ costs $\varphi x_0^2$.
(c) The cost per step is $\varphi+\frac{m-1}2+\frac cm$. Going from $m$ to $m+1$ changes it by $\frac12-\frac c{m(m+1)}$, so $m$
is best exactly if $\frac{m(m-1)}2\le c\le\frac{m(m+1)}2$. For $c=3$ both $m=2$ and $m=3$ cost $\varphi+2=3.618034$ (O17).

</details>

**2 (core). The factor $\beta$.** Let $x^+=\frac x2+x^3$ without input and $\ell=x^2$. Show that Proposition 16.1 fails with
$\beta=1$, and find the largest terminal set for $\beta=\frac{21}{20}$.

<details><summary>Answer (try it first: compute P, then insert x⁺ into F(x⁺) − F(x) + ℓ)</summary>

For $\beta=1$, $P=\frac43$ and $F(x^+)-F(x)+\ell=\frac43(x^4+x^6)>0$; at $x=\frac12$ it is $\frac5{48}$. For
$\beta=\frac{21}{20}$ it is $-\frac1{20}x^2+\frac75(x^4+x^6)$, which is at most 0 exactly if $x^2+x^4\le\frac1{28}$, that is
$\lvert x\rvert\le0.185802$ (O2).

</details>

**3 (core). A value that is not a Lyapunov function.** Let $A=\mathrm{diag}(\frac12,2)$, $B=(0,1)^\top$, $Q=\mathrm{diag}(0,1)$,
$R=1$, $F=x^\top Px$ with the Riccati solution $P$. Why is $V_N$ not a Lyapunov function? For which $\vartheta>0$ is
$\Lambda=\vartheta(\frac43x_1^2+x_2^2)$ a strict storage function?

<details><summary>Answer (try it first: on which states does the Riccati solution vanish?)</summary>

$P=\mathrm{diag}(0,\varphi^3)$ with gain $(0,\varphi)$, so the value is 0 on the whole axis $x_2=0$. The margin
$\ell+\Lambda(x)-\Lambda(x^+)$ is $\vartheta x_1^2+(1-3\vartheta)x_2^2-4\vartheta x_2u+(1-\vartheta)u^2$. It is positive definite
exactly if $1-4\vartheta-\vartheta^2>0$, that is $\vartheta<\sqrt5-2=0.236068$ (O3).

</details>

**4 (core). No minimum principle in discrete time.** Let $x_1=x_0+u$, $\lvert u\rvert\le1$, $x_0=0$, with cost
$-u^2+2x_1^2$. Compare the best input with the minimizer of the Hamiltonian $-u^2+\lambda_1(x_0+u)$. What does Theorem 16.2
still give?

<details><summary>Answer (try it first: insert x₁ = u into the cost)</summary>

The cost is $u^2$, so $u=0$ is best, $x_1=0$ and $\lambda_1=4x_1=0$. The Hamiltonian is $-u^2$, which is largest at $u=0$ (O5).
Only its derivative in $u$ vanishes. A minimum follows if the Hamiltonian is convex in $u$, for example if $f$ is affine and
$\ell$ convex in $u$.

</details>

**5 (core). Testing the hypotheses.** Let $x^+=2x+u$, $\ell=u^2$, $F=px^2$ with $p\ge0$, without constraints. For which $p$ do
(H1) and (H2) hold, and what does MPC with $N=1$ do? Why does Proposition 16.2 not apply?

<details><summary>Answer (try it first: compute TF for F = px²)</summary>

$TF=\frac{4p}{1+p}x^2$, so (H1) holds for $p=0$ and for $p\ge3$. For $\Lambda=-\vartheta x^2$ the margin
$\ell+\Lambda(x)-\Lambda(x^+)$ is $3\vartheta x^2+4\vartheta xu+(1+\vartheta)u^2$. It is positive definite exactly if
$0<\vartheta<3$ (O1), and $F+\Lambda$ is bounded below exactly if $\vartheta\le p$. So (H2) holds for every $p>0$, and
both hold for $p\ge3$. The loop is $x^+=\frac2{1+p}x$: factor 2 for $p=0$, at most $\frac12$ for $p\ge3$ (O1). For $p=0$
it diverges, so by Theorem 16.1 no $\Lambda$ satisfies (H2). The state does not enter the cost and is unstable, so it is
not detectable: Proposition 16.2 would need a storage function that is bounded below.

</details>

**6 (room). A steady state that its own plan leaves.** In Proposition 16.4 with $F=-px^2$, show that below a threshold $a_N$
the best plan from $x=0$ leaves 0, and find $a_1,a_2,a_3$.

<details><summary>Answer (try it first: keep the quadratic part of the sum in the proof, and guess the path)</summary>

In the proof, the quadratic part of the sum over $\psi$ from $y_0=0$ is negative for some path exactly if $-qb^2$ exceeds one
third of the least ratio of $\sum(y_k-y_{k-1})^2$ to $\sum(y_k+y_{k-1})^2$. The minimizing path is $y_k=\sin\frac{k\pi}{2N}$ with
ratio $\tan^2\frac\pi{4N}$. So $a_N$ solves $(1-2a)(3+a)=2(1-a)^2\tan^2\frac\pi{4N}$: $a_1=\frac{\sqrt{17}-1}8=0.390388$,
$a_2=0.487054$, $a_3=0.494756$ (O16).

</details>

## Traps

| False or misleading | True | Source |
|---|---|---|
| MPC settles where the steady cost is lowest | Only under strict dissipativity; otherwise a cycle can win | Proposition 16.4 |
| $V_N$ is a Lyapunov function for economic MPC | $V_N+\Lambda$ is; $V_N$ itself can rise | RMD Section 2.8.1; O12 |
| Centre the terminal cost at the best steady state | Its slope there must be $\lambda_s$ | Corollary 16.2, O13; Zanon and Faulwasser (2018, doi 10.1016/j.jprocont.2017.12.005), of which only the abstract was read |
| A longer horizon is always better | Under (H1) the upper bound $W_N$ on the cost falls with $N$, which says nothing about the cost itself. Without terminal conditions even stability depends on $N$ | Theorem 16.1; O1 |
| Economic MPC has a better long-run average than tracking MPC | Under strict dissipativity both averages are $\ell_s$ | Theorem 16.1(b), O11 |
| Economic MPC of the tank needs a quadratic penalty in the cost to be stable | The penalty serves to make a linear storage function possible | Diehl et al. (2011), Section V; Proposition 16.3 |
| No systematic way to build terminal conditions for an economic cost is known | For smooth data Proposition 16.5 gives one | Grüne (2019), Section 5.1, says it; Amrit's thesis (2011), Theorem 3.28, has the construction |
| The solver returns the best plan | It returns a local one; the first guess decides which | O8 |
| On the cycle of Example 4.3 the state has $\frac{1+a}{1-a}$ times the amplitude of the input (so in the accepted manuscript) | It is $\frac{1-a}{1+a}$ times, since $-x=ax+(1-a)u$ | O14 |

## Reading order

| | Source | For what | Access |
|---|---|---|---|
| 1 | RMD: Rawlings, Mayne and Diehl 2017, *Model Predictive Control*, 2nd edition, Sections 2.4.2, 2.5.5, 2.7, 2.8 | terminal conditions, nonlinear plants, solvers that stop early, economic costs | [free](https://sites.engineering.ucsb.edu/~jbraw/mpc/MPC-book-2nd-edition-5th-printing.pdf); listed in `references/books_to_acquire.md` |
| 2 | Grüne 2019, Section 5 | the rotated cost with terminal conditions, and what remains without them | `[in-kb]` |
| 3 | Angeli, Amrit and Rawlings 2012 (doi 10.1109/TAC.2011.2179349), Section 4 of the manuscript | strict dissipativity; the plant of Proposition 16.4 | [free manuscript](http://hdl.handle.net/10044/1/15421) |
| 4 | Diehl, Amrit and Rawlings 2011 (doi 10.1109/TAC.2010.2101291), Section V | the tank | [free](https://publications.syscop.de/Diehl2011.pdf) |
| 5 | Faulwasser and Zanon 2020 (arXiv:2007.14306) | the same tank under several terminal conditions | free |
| 6 | Müller, Angeli and Allgöwer 2015 (doi 10.1109/TAC.2014.2361193) | when dissipativity is necessary | [free preprint](https://hdl.handle.net/2158/1038975) |
| 7 | Andersson et al. 2019 (CasADi); Verschueren et al. 2022 (acados) | how such problems are solved fast; the roadmap's *Read* entry | `[in-kb]` |
| 8 | R. Amrit, PhD thesis, University of Wisconsin-Madison, 2011, Chapter 3 | only for Proposition 16.5 | [free](https://sites.engineering.ucsb.edu/~jbraw/jbrweb-archives/theses/amrit.pdf) |

## Your choices

| Choice | Options | Recommended, with the reason |
|---|---|---|
| What the slot of this week holds. It now has the chapter, the merge of the repairs, and a batch of seven backfill companions | (a) the chapter, the merge, and from the batch only the Julia phase portraits of Week 14; the other six go to the slot of Week 23. (b) All of it. (c) One more slot; every later week, with the gate at Week 19, then moves by two weeks | (a): the chapter alone is a quarter longer than Chapter 15, Week 23 has the shortest chapter of those that remain, and only the phase portraits serve this week (Figure 1) |
| What to cut if the core is too long. It has eleven numbered statements, Chapter 15 has six | (a) Proposition 16.2 with Exercise 3; (b) in the proof of Theorem 16.2, the paragraph *the branch is the minimizer*, with RMD Theorem 8.16 cited in its place; (c) part 3 of Proposition 16.4 | in this order: no later week cites (a), later weeks use only the statement of (b), and (c) carries the claim |
| Where Ipopt goes | the shared Julia project; or a project of its own for this week | the shared project: no existing version changes |
| Home of the multipliers | this week; or Week 23, whose brief holds the half page it would then need | this week: Weeks 20 and 23 cite Theorem 16.2 |
| *Code* entry of the roadmap | CasADi, as the file says on the branch of this brief; or Julia with JuMP and Ipopt, as decided in December 2026 | Julia: write the decision into the file |
| *Extend* entry ("real-time iteration or warm-starting") | either | warm starting: Corollary 16.1 proves something about it, and O9 measures it |

## How sure this is

| Statement | Source | Checked by | Unchecked |
|---|---|---|---|
| Lemmas 16.1 to 16.3, Theorem 16.1, Corollary 16.1 | published in special cases (RMD Theorems 2.48 and 2.56; Grüne 2019, Section 5.1; Amrit 2011, Theorem 3.21, for continuous data and a compact terminal set); this form derived for this repo | two derivations; counterexamples in exact arithmetic | |
| Proposition 16.1 | published (RMD Section 2.5.5) | second derivation; O2, O6 | On P3 the inequality was checked on a grid, not proved |
| Proposition 16.2 | published: Grüne and Guglielmi (SIAM J. Control Optim. 56(2), 2018, doi 10.1137/17M112350X), Theorem 6.1 of the preprint of March 2017; this proof derived for this repo. RMD Theorem 2.24 is a nonlinear version of one direction | two derivations; O3 | the printed article was not compared with the preprint |
| Proposition 16.3 | derived for this brief; I did not find it stated elsewhere (search of December 2026) | identity by hand and by quadrature | the search was short |
| Proposition 16.4, parts 1 and 2 | plant and claim published; constants derived for this repo | exact fractions, grid | |
| Proposition 16.4, part 3 | derived for this brief; I did not find it stated elsewhere (search of December 2026) | proof for every $N$; loops for $N=1$ and 5 | whether the bound on the input is necessary |
| Theorem 16.2 | textbook theorem (RMD Theorems 8.14 to 8.16) with a full proof here | O4 with difference quotients | |
| Corollary 16.2 | published in similar form (Zanon and Faulwasser 2018, abstract only) | second derivation; O10, O13 | the article itself |
| Proposition 16.5 | Amrit's thesis, Theorem 3.28, with the term $E$ added | second derivation; O18 | the thesis takes the proof of its Lemma 3.27 from an article (Amrit, Rawlings and Angeli 2011) that was not read |
| Two ways to swing | numerical | two solvers, second-order condition | other local minima may exist, and which one a first guess leads to depends on the solver |
