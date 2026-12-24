# Week 17 brief: adaptive and dual control

**In one sentence.** An adaptive controller can track its reference perfectly without learning the plant; learning has a
price, and only dynamic programming on the belief about the plant sets that price correctly: for $x^+=ax+\beta u+w$
with $\beta=\pm1$, standard normal $w$ and cost $(x^+)^2$, not knowing the sign adds in the end at least twice the
entropy of the belief (in nats) to the cost, acting on the likelier sign adds about twice as much as necessary at $a=1$,
and if the sign can flip, that rule has infinite average cost at flip rates where another controller has a finite one.

Costs are minimized. Status date 2026-12-24. `roadmap.md` stays the contract; where the brief suggests a change to it,
the section *Your choices* says so.

## Where it sits

| From | The chapter takes |
|---|---|
| Chapter 14 | stability of flows that do not depend on time (Theorems 14.1 and 14.2). A loop that follows a command does depend on time; Lemma 17.1 closes the gap |
| Chapters 12 and 13 | the Lyapunov equation (Theorem 12.2); the separation principle for a known plant (section *LQG* and Exercise 6) |
| Chapters 1 and 3 | policy improvement (Theorem 1.4); the importance ratio (Definition 3.2) |
| [Week 19](w19_dp_unification.md) | *average cost*: the upper limit of the averages over time (Proposition 19.2) |

[Week 24](w24_ssm_world_models.md) uses the belief defined here, [Weeks 27 and 28](w27-28_capstone_synthesis.md) the
switching plant with its optimum to about 1 %. In Theorem D of the [electives](electives.md) one step with $u\ne0$
reveals the unknown gain, because there is no noise.

## What to prove

The labels belong to this brief, not to the book; O1 to O16 are in the table of numbers. The core has 3,300 words of
chapter prose:

| Part of the chapter | Words | Contents |
|---|---|---|
| Tracking without learning | 700 | Lemma 17.1 and Theorem 17.1 with proofs; Theorem 17.2 stated; one paragraph on robustness |
| Belief as the state | 600 | Definition 17.1, Theorem 17.3 with proof; dual control as principled exploration, which the roadmap asks for |
| The price of a missing sign | 750 | Propositions 17.1 to 17.3, Lemma 17.2, Theorem 17.4; Theorem 17.5 stated |
| Turn-off | 300 | Theorem 17.6, proof folded |
| A sign that may flip | 600 | Theorem 17.7, Proposition 17.4, the companion run |
| What learning costs elsewhere, what is next | 350 | table of regrets, Example 17.1 |
| Marked *room*: only if there is room | extra | proof of Theorem 17.5; Exercises 5 and 6 |

### Tracking without learning (core)

The plant is the flow $\dot x=Ax+\beta Bu$ with measured state $x\in\mathbb R^n$ and scalar input. The vector $B\ne0$ is
known; $A$ and the *input gain* $\beta>0$ are not. A *reference model* $\dot x_m=A_mx_m+B_mr$ says how the plant should
answer the command $r$. The controller $u=-Kx+k_rr=\theta^\top\phi$ has the parameters $\theta=(K,k_r)$ and the
*regressor* $\phi=(-x,r)$. *Matching* means that some $\theta^\ast=(K^\ast,k_r^\ast)$ turns the plant into the model:
$A-\beta BK^\ast=A_m$, $\beta k_r^\ast B=B_m$. Let $e=x-x_m$, $\tilde\theta=\theta-\theta^\ast$ and $A_m^\top P+PA_m=-Q$
with $Q\succ0$. *Model-reference adaptive control* (MRAC) is the law

$$\dot\theta=-\Gamma\phi(e^\top PB)\qquad(1)$$

with the *adaptation gain* $\Gamma\succ0$.

**Lemma 17.1** (Barbalat's argument). If $f:[0,\infty)\to\mathbb R^n$ is Lipschitz and $\int_0^\infty\lvert f\rvert^2dt$
is finite, then $f(t)\to0$.

<details><summary>Proof (try it first: how much does one time with a large value cost the integral?)</summary>

Let $M>0$ be a Lipschitz constant. If $f$ does not tend to 0, there are $\varepsilon>0$ and infinitely many times $t_k$,
at least $\varepsilon/(2M)$ apart, with $\lvert f(t_k)\rvert\ge\varepsilon$. On $[t_k,t_k+\varepsilon/(2M)]$ the norm of
$f$ is at least $\varepsilon/2$, so each of these intervals adds at least $\varepsilon^3/(8M)$ to the integral. ∎

Without the Lipschitz condition it fails: take bumps of height 1 and width $2^{-k}$ at the times $k$.

</details>

**Theorem 17.1** (tracking). Let $A_m$ be Hurwitz, $\beta>0$, matching hold, and $r$ be bounded and piecewise
continuous. From every start the loop has exactly one solution, for all $t\ge0$. Along it $x$ and $\theta$ stay bounded,
$e\to0$, $\dot\theta\to0$, and $V=e^\top Pe+\beta\tilde\theta^\top\Gamma^{-1}\tilde\theta$ satisfies
$\dot V=-e^\top Qe$.

<details><summary>Proof (try it first: write the equation of e, and choose the second term of V so that the mixed terms cancel)</summary>

*The error.* The control $\phi^\top\theta^\ast$ would give the model, so

$$\dot e=A_me+\beta B\phi^\top\tilde\theta.\qquad(2)$$

With (1) the derivative of $V$ is
$e^\top(A_m^\top P+PA_m)e+2\beta(e^\top PB)\phi^\top\tilde\theta-2\beta\tilde\theta^\top\phi(e^\top PB)$, and the last
two terms cancel.

*All times.* The right side is locally Lipschitz in $(x,x_m,\theta)$, uniformly in $t$, so there is one maximal
solution. On it $V$ does not grow, which bounds $e$ and $\tilde\theta$. Since $A_m$ is Hurwitz and $r$ bounded, $x_m$ is
bounded. A maximal solution that stays bounded exists for all times.

*Convergence.* Integrating $\dot V$ gives $\int_0^\infty e^\top Qe\ dt\le V(0)$. By (2) $\dot e$ is bounded, so Lemma
17.1 gives $e\to0$, and then (1) gives $\dot\theta\to0$. ∎

</details>

| Hypothesis | What fails without it |
|---|---|
| the sign of $\beta$ is known | for $\dot x=x+\beta u$ with $\beta=-1$ and $r=0$, the law $\dot K=x^2$ gives $x=1/(1-t)$, infinite at $t=1$ (O1) |
| matching | an input with $B=(0,1)^\top$ changes only the last row of $A$; "no K∗, L∗ may exist to satisfy the matching condition" (Ioannou and Sun, Section 6.2.3) |
| $A_m$ Hurwitz, $r$ bounded | there is no $P\succ0$, or $\dot e$ is unbounded and Lemma 17.1 does not apply |
| no disturbance, no neglected dynamics | a disturbance lets the gains drift until the neglected dynamics make the loop unstable, "no matter how small the disturbance" (Rohrs et al. 1985, [doi](https://doi.org/10.1109/TAC.1985.1104070); wording of the 1983 preprint). This is the paragraph on robustness; Ioannou and Sun, Chapter 8, has the repairs |

Theorem 17.1 does not give $\theta\to\theta^\ast$. For $\dot x=x+u$, $r=0$ and $\dot K=x^2$, the state rises from 1 to
$\sqrt2$, dies out, and leaves $K=1+\sqrt2$, which depends on the start (O1). On the plant $\dot x=x+3u$ of Slotine and
Li with the model $\dot x_m=-4x_m+4r$ the command $r=4$ identifies only $K-k_r=\frac13$; $r=4\sin3t$ identifies both
parameters (O2).

**Theorem 17.2** (excitation; stated, proof in Exercise 6). Under the hypotheses of Theorem 17.1 let $\phi_m=(-x_m,r)$,
the regressor of the *reference*, be *persistently exciting*: $\int_t^{t+T}\phi_m\phi_m^\top ds\succeq\alpha I$ for some
$T,\alpha>0$ and all $t\ge0$. Let the total variation of $r$ over windows of length $T$ be bounded. Then there are a
rate $\rho>0$ and constants $C(v_0)$ with
$\lvert(e,\tilde\theta)(t)\rvert\le C(v_0)e^{-\rho t}\lvert(e,\tilde\theta)(0)\rvert$ whenever $V(0)\le v_0$.

The rate is the same for all starts, the constant is not: with $r=4\sin3t$, $V$ falls to a quarter in 2.25 time units if
$K$ starts 1 above $K^\ast$, and in 331 if it starts 64 above (O3). So this is not exponential stability in the large
(Jenkins et al. 2018, [1511.03222](https://arxiv.org/abs/1511.03222), Theorem 5). Without the bound on the variation one
run nearly stops learning (O3).

### Belief as the state (core)

**Definition 17.1.** The state has an observed part $x_t$ and a hidden part $z_t$, in a finite set or in $\mathbb R^k$.
The *data* are $H_t=(x_0,u_0,x_1,\dots,u_{t-1},x_t)$. An *admissible policy* chooses $u_t$ from $H_t$ and an independent
random number. The *belief* $\pi_t$ is the law of $z_t$ given $H_t$; $\pi_0$ is the *prior*.

**Theorem 17.3** (the belief is a state). Suppose that, given everything up to time $t$ and $u_t=u$, the pair
$(z_{t+1},x_{t+1})$ has the law $G(dz'\mid x_t,z_t,u)q(x'\mid x_t,z_t,u,z')dx'$ with a density $q$, and that step $t$
costs $c(x_t,z_t,u_t,x_{t+1})\ge0$. Let $\bar c(x,\pi,u)$ be the mean of this cost when $z_t$ has the law $\pi$.

1. *Filter.* $\pi_{t+1}=\Phi(x_t,\pi_t,u_t,x_{t+1})$, where $\Phi(dz')$ is
   $\int\pi_t(dz)G(dz'\mid x_t,z,u_t)q(x_{t+1}\mid x_t,z,u_t,z')$ divided by its total mass.
2. *Markov property.* Given $H_t$ and $u_t=u$, the law of $(x_{t+1},\pi_{t+1})$ depends only on $(x_t,\pi_t,u)$. Write
   $\mathcal P_uf(x,\pi)$ for the mean of $f(x_{t+1},\pi_{t+1})$ from $(x,\pi)$.
3. *Dynamic programming.* Let $v_0=0$ and $v_n=\min_u[\bar c(\cdot,u)+\mathcal P_uv_{n-1}]$, with minima attained by
   measurable $\mu_n(x,\pi)$. Over $N$ steps no admissible policy has a smaller expected cost than $v_N(x_0,\pi_0)$, and
   $u_t=\mu_{N-t}(x_t,\pi_t)$ attains it.
4. $v_N(x,\pi)$ is concave in $\pi$.

<details><summary>Proof (try it first: Bayes' rule for 1 and 2, then add the costs so far to the cost to go)</summary>

*Filter.* The control $u_t$ is a function of $H_t$ and of an independent random number, so given $(H_t,u_t)$ the hidden
part still has the law $\pi_t$. Hence $(z_{t+1},x_{t+1})$ has, given $(H_t,u_t=u)$, the joint law $g(dz',x')dx'$ with
$g(dz',x')=\int\pi_t(dz)G(dz'\mid x_t,z,u)q(x'\mid x_t,z,u,z')$. Its total mass over $z'$, say $\bar g(x')$, is the
density of $x_{t+1}$, and $g(\cdot,x_{t+1})/\bar g(x_{t+1})$ is the conditional law of $z_{t+1}$ given $H_{t+1}$. Where
$\bar g=0$, an event of probability 0, let $\Phi$ return $\pi_t$.

*Markov property.* $\bar g$ and $\Phi$ involve the past only through $(x_t,\pi_t,u)$, so the same holds for the law of
$x_{t+1}$, for that of the pair, and for $\bar c$.

*Dynamic programming.* Fix a policy and let $Y_t=\sum_{s\lt t}\bar c(x_s,\pi_s,u_s)+v_{N-t}(x_t,\pi_t)$. The definition
of $v_{N-t}$ gives $\mathbb E[Y_{t+1}\mid H_t,u_t]\ge Y_t$, with equality if $u_t=\mu_{N-t}(x_t,\pi_t)$. So
$\mathbb EY_N\ge Y_0=v_N(x_0,\pi_0)$, and $\mathbb EY_N$ is the expected cost of the policy.

*Concavity.* Keep the policy as a function of the data and change only the prior: its expected cost is an integral over
$\pi_0(dz)$, hence linear in $\pi_0$. An infimum of linear functions is concave. ∎

</details>

| Hypothesis | What fails without it |
|---|---|
| $(x,z)$ is Markov given the control | with correlated noise the filter is wrong until the noise is made part of $z$ |
| the policy sees only the data | the input of an expert who knows $z$ is itself an observation of $z$ |
| costs are not negative | the expected total can be $\infty-\infty$ |
| the minimum is attained | part 3 holds with infima, and perhaps only nearly optimal policies exist; on the two-gain plant below it is attained (Proposition 17.1) |
| $x_{t+1}$ has a density | without noise the belief is still a state, but the filter is not a quotient of densities |

*Dual control* (Feldbaum 1960) is this recursion when inputs also change what later data reveal. For a linear plant with
known matrices and Gaussian noise the belief is $N(\hat x_t,\Sigma_t)$, and $\Sigma_t$ does not depend on the inputs:
none is more informative than another, which is why estimation and control separate.

### The price of a missing sign (core)

The *two-gain plant* is P1 of the [index page](README.md) with noise, a hidden gain and no charge on $u$:
$x_{t+1}=ax_t+\beta u_t+w_t$, where $\beta$ is $+1$ or $-1$ for ever and the $w_t$ are independent standard normal. A
step costs $x_{t+1}^2$. With known $\beta$ the best control, $u=-\beta ax$, costs 1 per step; so the *loss* over $n$
steps is the expected cost minus $n$. Given the data, let $p$ be the probability of $\beta=1$,
$\eta=\frac12\log\frac p{1-p}$, and $m=\tanh\eta$ the mean of $\beta$.

**Proposition 17.1.** With a standard normal $z$:

- (a) $\eta_{t+1}=\eta_t+u_t(x_{t+1}-ax_t)$.
- (b) A step loses $g=(ax+um)^2+u^2(1-m^2)=(u+axm)^2+a^2x^2(1-m^2)$.
- (c) $\mathcal P_uf(x,\eta)=e^{-u^2/2}\operatorname{sech}\eta\cdot\mathbb E[\cosh(\eta+uz)f(ax+z,\eta+uz)]$.
- (d) The least losses $L_0=0$, $L_n=\min_u[g+\mathcal P_uL_{n-1}]$ are finite and attained, even in $x$ and in $\eta$,
  and nondecreasing in $n$. $L_1=a^2x^2\operatorname{sech}^2\eta$, at the *cautious* control $u=-axm$.

<details><summary>Proof (try it first: the density of x⁺ - ax is a mixture of two normal densities)</summary>

Let $\zeta=x_{t+1}-ax_t=\beta u+w$. Its densities under $\beta=\pm1$ have the ratio $e^{2u\zeta}$, which gives (a).
Since $p=e^\eta/(2\cosh\eta)$, the density of $\zeta$ is the standard normal one times
$e^{-u^2/2}\cosh(\eta+u\zeta)/\cosh\eta$, which gives (c): the plant with control is the plant without control, weighted
by an importance ratio. For (b) expand $\mathbb E(ax+\beta u+w)^2-1=a^2x^2+2axum+u^2$.

In (d), $g\ge(\lvert u\rvert-\lvert ax\rvert)^2$ grows with $\lvert u\rvert$, and $\mathcal P_uL_{n-1}$ is continuous in
$(x,\eta,u)$. So minima exist (take the smallest minimizer), and $L_n$ is continuous and, as $u=0$ shows, at most a
constant times $1+x^2$. Changing the signs of $(x,u,z)$, or of $(\eta,u)$, changes neither $g$ nor the recursion.
$L_1\ge L_0$, and the recursion is monotone. ∎

</details>

**Lemma 17.2** (information has a price). Let $H(\eta)=\log(2\cosh\eta)-\eta\tanh\eta$ be the entropy of the belief, in
nats. For every control, $0\le2(H(\eta)-\mathbb EH(\eta^+))\le u^2(1-m^2)\le g$. Also
$H\le\log2\cdot\operatorname{sech}\eta$.

<details><summary>Proof (try it first: let the size of the control grow continuously from 0, and use the heat equation)</summary>

Let $\Psi=\cosh\eta\cdot H$. Then $\Psi''=\Psi-\operatorname{sech}\eta$. Put
$F(v)=e^{-v/2}\mathbb E\Psi(\eta+\sqrt vz)$. The heat equation
$\frac d{dv}\mathbb E\Psi(\eta+\sqrt vz)=\frac12\mathbb E\Psi''(\eta+\sqrt vz)$ gives
$F'(v)=-\frac12e^{-v/2}\mathbb E\operatorname{sech}(\eta+\sqrt vz)$. By Proposition 17.1 (c),
$F(u^2)=\cosh\eta\cdot\mathbb EH(\eta^+)$, and $-2\operatorname{sech}\eta\cdot F'(v)$ is the mean of $1-(m^+)^2$ after a
control of size $\sqrt v$, written $\mathbb E_{\sqrt v}[1-(m^+)^2]$. Hence

$$2(H(\eta)-\mathbb EH(\eta^+))=\int_0^{u^2}\mathbb E_{\sqrt v}[1-(m^+)^2]dv\le u^2(1-m^2),$$

because the mean of $m^+$ is $m$ and $1-m^2$ is concave. The integrand is not negative, so neither is the integral. The
identity is the two-point case of Theorem 1 of Guo, Shamai and Verdú
([cs/0412108](https://arxiv.org/abs/cs/0412108)).

For the last claim let $\eta\ge0$. Then $\Psi'=-\cosh\eta\cdot f$ with $f=\eta-\tanh\eta\log(2\cosh\eta)$. Here
$f(0)=0$, $f\to0$ as $\eta\to\infty$, and $f'=\operatorname{sech}^2\eta(1-\log(2\cosh\eta))$ is first positive and then
negative. So $f\ge0$, and $\Psi\le\Psi(0)=\log2$. ∎

</details>

**Theorem 17.4** (the price). Let $a\ne0$ and $c_a=\frac4{\sqrt e(1-(1+a^2)^{-1/2})}$. The limit $L_\infty$ of the $L_n$
satisfies

$$2H(\eta)\le L_\infty(x,\eta)\le2a^2\operatorname{sech}\eta(x^2+c_a),$$

and *certainty equivalence*, which takes the likelier sign for the true one ($+1$ at equal odds), obeys the upper bound
over any number of steps.

So at equal odds the price is at least $2\log2=1.386$, however close $a$ is to 0, and finite, however unstable the
plant.

<details><summary>Proof (try it first: follow the mean of S = sech η under certainty equivalence; for the lower bound add up Lemma 17.2)</summary>

*Upper bound.* Certainty equivalence has $\lvert u\rvert=\lvert ax\rvert$ and loses
$2a^2x^2(1-\lvert m\rvert)\le2a^2x^2S$ in a step. By Proposition 17.1 (c),
$\mathbb E[S^+k(x^+)]=e^{-u^2/2}S\cdot\mathbb Ek(ax+z)$ for every $k\ge0$. With $u^2=a^2x^2$ this gives

- $\mathbb ES^+\le S$ and $\mathbb E[(x^+)^2S^+]=(1+a^2x^2)e^{-a^2x^2/2}S\le\frac2{\sqrt e}S$;
- after two steps, $\mathbb ES^{++}\le S\cdot\mathbb Ee^{-a^2(ax+z)^2/2}\le(1+a^2)^{-1/2}S$.

So $\sum_t\mathbb ES_t\le2S_0/(1-(1+a^2)^{-1/2})$, and the loss is at most
$2a^2(x_0^2S_0+\frac2{\sqrt e}\sum_t\mathbb ES_t)\le2a^2S_0(x_0^2+c_a)$.

*Lower bound.* Take the optimal policy for $n$ steps. Adding up Lemma 17.2 gives $L_n\ge2H(\eta_0)-2\mathbb EH(\eta_n)$,
and it remains to show $\mathbb EH(\eta_n)\to0$. Let $b$ be the upper bound just proved. Since $g\ge a^2x^2S^2$ by
Proposition 17.1 (b), some $t$ with $1\le t\lt n$ has $\mathbb E[x_t^2S_t^2]\le\vartheta=b/(a^2(n-1))$. Given the past,
the density of $x_t$ is below $\frac12$, so $\lvert x_t\rvert\le\delta$ has probability at most $\delta$, and
$\mathbb ES_t\le\delta+\sqrt\vartheta/\delta$. With $\delta=\vartheta^{1/4}$ this is $2\vartheta^{1/4}$. By Lemma 17.2
the mean entropy never grows, so $\mathbb EH(\eta_n)\le\mathbb EH(\eta_t)\le2\log2\cdot\vartheta^{1/4}\to0$. ∎

</details>

**Proposition 17.2** (onset of probing). At equal odds and with two steps to go, $u=0$ is optimal exactly if
$a^2(2+a^2x^2)\le1$; at $x=0$ that is $\lvert a\rvert\le1/\sqrt2$.

<details><summary>Proof (try it first: use v = u² as the variable, and show that the loss is convex in it)</summary>

By Proposition 17.1 the loss is $s+F(v)$ with $s=a^2x^2$, $v=u^2$ and
$F(v)=v+a^2\mathbb E[(s+z^2)e^{-v/2}\operatorname{sech}(\sqrt vz)]$. The derivative of $\log\cosh(\sqrt vz)$ in $v$ is
$\frac{z^2}2\cdot\frac{\tanh y}y$ at $y=\sqrt vz$ and falls with $v$, so $e^{-v/2}\operatorname{sech}(\sqrt vz)$ is
log-convex and $F$ is strictly convex. From $\operatorname{sech}y=1-\frac{y^2}2+\dots$ one gets $F'(0)=1-a^2(2+s)$. ∎

</details>

**Theorem 17.5** (probing never stops paying; stated). Let $a\ne0$. At equal odds and with three or more steps to go,
$u=0$ is not optimal for any $x$: a small probe gains to first order in $\lvert u\rvert$ and costs only to second order.

<details><summary>Proof, only if there is room (try it first: at equal odds a policy can be used with all its controls reversed)</summary>

Let $\nu=n-1\ge2$ be the steps that remain after the first. For a position $y$ take the optimal policy from equal odds,
and let $J_\pm(y)$ be its losses if $\beta=\pm1$ is true, so $L_\nu(y,0)=\frac12(J_++J_-)$.

*A kink at equal odds.* From the odds $p$ the same policy loses $\frac12(J_++J_-)+(p-\frac12)(J_+-J_-)$. With all
controls reversed, $J_+$ and $J_-$ change places. So the least loss at $p$ is at most
$L_\nu(y,0)-\lvert p-\frac12\rvert k(y)$ with $k=\lvert J_+-J_-\rvert$.

*The kink is real far from the origin.* A first control of size $\sqrt{2\log(1+y^2)}$, followed by certainty
equivalence, loses at most $a^2y^2+2\log(1+y^2)+C$ with $C=2a^2(a^2+1+c_a)$, by Theorem 17.4 and Proposition 17.1 (c).
An optimal first control $u^\ast$ with $\lvert u^\ast\rvert\lt1$ would lose at least $a^2y^2+\mathcal P_{u^\ast}L_1$,
which exceeds $a^2y^2$ by at least $a^4y^2e^{-1/2}\mathbb E\operatorname{sech}z$. That is too much for large
$\lvert y\rvert$, so $\lvert u^\ast\rvert\ge1$. As $J_\pm\ge(ay\pm u^\ast)^2$,

$$k(y)\ge2(\lvert ay\rvert+\lvert u^\ast\rvert)^2-(J_++J_-)\ge4\lvert ay\rvert-4\log(1+y^2)-2C,$$

which is at least 1 for $\lvert y\rvert\ge Y$, say.

*First order against second.* With $p^+-\frac12=\frac12\tanh(uz)$, the loss of the first control $u$ is at most

$$a^2x^2+u^2+e^{-u^2/2}\mathbb E[\cosh(uz)L_\nu(ax+z,0)]-\tfrac12e^{-u^2/2}\mathbb E[\lvert\sinh(uz)\rvert k(ax+z)].$$

For $\lvert u\rvert\le1$ the third term differs from its value at $u=0$ by at most a constant times $u^2$, and the last
one is at least $\frac12e^{-1/2}\lvert u\rvert$ times the mean of $\lvert z\rvert$ over $\lvert ax+z\rvert\ge Y$, which
is positive. ∎

</details>

**Proposition 17.3** (one step of *rollout*). Let $J_n$ be the losses of some policy with $n$ steps to go. The policy
that minimizes $g+\mathcal P_uJ_{n-1}$ at every step loses at most $J_n$.

<details><summary>Proof (try it first: induction on n)</summary>

Let $\hat u_n$ be the minimizer and $\hat J_n$ its loss. If $\hat J_{n-1}\le J_{n-1}$, then
$\hat J_n=g+\mathcal P_{\hat u_n}\hat J_{n-1}\le g+\mathcal P_{\hat u_n}J_{n-1}\le J_n$, because $\mathcal P_u$
preserves order and the base policy is one of the candidates. This is Theorem 1.4 with beliefs as states. ∎

</details>

Losses from $x=0$ and equal odds (O6):

| Controller | $a=1$, 10 steps | $a=1$, 20 steps | $a=\frac12$, 20 steps |
|---|---|---|---|
| optimum | 2.391 | 2.394 | 1.855 |
| rollout on certainty equivalence | 2.49 | 2.49 | 1.91 |
| certainty equivalence | 4.822 | 4.855 | 2.625 |
| cautious law, which never leaves equal odds (Exercise 2) | 45 | 190 | 6.222 |

At $a=1$ rollout closes 96 % of the gap to the optimum.

### Turn-off (core)

Caution can end learning for good. In Wittenmark's loop (1971, [report](https://lup.lub.lu.se/record/8601107)) the gain
drifts, $\beta_{t+1}=a\beta_t+v_t$, and the output $y_t=\beta_tu_t+\lambda\varepsilon_t$, $\lambda>0$, should be 1;
$v_t$ and $\varepsilon_t$ are independent standard normal. From a normal prior the Kalman filter gives the belief
$N(\hat\beta_t,\Sigma_t)$ on $\beta_t$, and the cautious control $u_t=\hat\beta_t/(\hat\beta_t^2+\Sigma_t)$ minimizes
the mean of $(y_t-1)^2$. A small estimate gives a small control, and a small control little information.

**Theorem 17.6.** Let $\chi(a,\lambda)=\mathbb E\log\lvert a(1+\xi/\lambda)\rvert$ with a standard normal $\xi$.

1. If $\chi<0$ and $\Sigma_0\ge1$, then for every $\delta>0$ there is an $\epsilon_0>0$ such that $\hat\beta_t\to0$ with
   probability at least $1-\delta$ whenever $\lvert\hat\beta_0\rvert\le\epsilon_0$.
2. If $\chi<0$ and $0\lt\lvert a\rvert\lt1$, then $\hat\beta_t\to0$ and $u_t\to0$ with probability 1 from every start.
3. If $\chi>0$ and $\hat\beta_0\ne0$, the probability of $\hat\beta_t\to0$ is 0.
4. For $0\lt\lvert a\rvert\le1$ there is one critical noise $\lambda_c(a)$: $\chi<0$ exactly for $\lambda>\lambda_c$.

At $a=0.9$ the critical noise is 0.550923 (O8). Wittenmark proves the criterion for the linearized recursion
$\hat\beta_{t+1}=a(1+\xi_t/\lambda)\hat\beta_t$ and finds "about 0.55".

<details><summary>Proof (try it first: write the filter as a product of random factors, and compare them with their limits for a small estimate)</summary>

*A product.* Given the data, $y_t-\hat\beta_tu_t$ is normal with mean 0 and variance $\lambda^2+\Sigma_tu_t^2$, so it is
$(\lambda^2+\Sigma_tu_t^2)^{1/2}\xi_t$ with independent standard normal $\xi_t$. The filter becomes

$$\hat\beta_{t+1}=a\hat\beta_t(1+g_t\xi_t),\qquad g_t=\frac{\Sigma_t}{(\hat\beta_t^2+\Sigma_t)(\lambda^2+\Sigma_tu_t^2)^{1/2}}$$

with $\Sigma_{t+1}=1+a^2\lambda^2\Sigma_t/(\lambda^2+\Sigma_tu_t^2)$. After one step $\Sigma_t\ge1$, hence
$\Sigma_tu_t^2\le\hat\beta_t^2$ and, with $c=1+\frac1{2\lambda^2}$,

$$\tfrac1\lambda(1-c\hat\beta_t^2)\le g_t\le\tfrac1\lambda.\qquad(3)$$

*Part 1.* Let $A_t=\lvert a\rvert(\lvert1+\xi_t/\lambda\rvert+s\lvert\xi_t\rvert)$ with $s>0$ so small that
$\mathbb E\log A_t<0$; this mean tends to $\chi$ as $s\to0$. By the law of large numbers the products
$A_0\cdots A_{t-1}$ tend to 0. So their largest value, counting the empty product 1, is at most some $R$ with
probability at least $1-\delta$. Choose $\epsilon_0$ with $c(\epsilon_0R)^2\le s\lambda$. While
$\lvert\hat\beta_i\rvert\le\epsilon_0R$, (3) gives $\lvert\hat\beta_{i+1}\rvert\le A_i\lvert\hat\beta_i\rvert$. On the
event just described this holds for all $i$, by induction, and $\hat\beta_t\to0$.

*Part 2.* Now $\Sigma_{t+1}\le1+a^2\Sigma_t$, so $\Sigma_t$ stays bounded. If $\lvert\hat\beta_t\rvert\le b$, then $g_t$
lies between two positive numbers, and the next estimate is at most $\epsilon_0$ in modulus with a probability that is
bounded below. So by part 1 the probability of $\hat\beta_t\to0$, given the data at time $t$, is at least some $p_b>0$
whenever $\lvert\hat\beta_t\rvert\le b$. By Lévy's zero-one law it tends to 0 if the event does not happen, and then
$\lvert\hat\beta_t\rvert\to\infty$. But $\mathbb E\hat\beta_t^2\le\mathbb E\beta_t^2$ is bounded, so by Fatou's lemma
that has probability 0.

*Part 3.* For $0<g\le1/\lambda$ the mean of $\log^2\lvert1+g\xi\rvert$ is at most $2+5/\lambda^2$: where
$\lvert g\xi\rvert\le\frac12$ use $\log^2\lvert1+v\rvert\le4v^2$; elsewhere the density of $1+g\xi$ is below $\frac12$,
which bounds the part with $\lvert1+g\xi\rvert\le1$ by 2, and in the rest the logarithm is at most $\lvert g\xi\rvert$.
So $\log\lvert a(1+g_s\xi_s)\rvert$ minus its conditional mean $\ell(g_s)$ are martingale differences with bounded
variances, and their averages tend to 0. If $\hat\beta_t\to0$, then $g_s\to1/\lambda$ by (3) and $\ell(g_s)\to\chi$, so
$\frac1t\log\lvert\hat\beta_t\rvert\to\chi>0$, a contradiction.

*Part 4.* Let $\ell_0(y)=\mathbb E\log\lvert y+\xi\rvert$, so that
$\chi=\log\lvert a\rvert-\log\lambda+\ell_0(\lambda)$. Stein's identity, used for $\frac12\log((y+\xi)^2+\epsilon^2)$
with $\epsilon\to0$, gives $y\ell_0'+\ell_0''=1$. Hence $\lambda\frac{\partial\chi}{\partial\lambda}=-\ell_0''(\lambda)$
and $\ell_0'(y)=e^{-y^2/2}\int_0^ye^{s^2/2}ds$. Where $\ell_0''=0$ and $y>0$, the third derivative is $-\ell_0'<0$. So
$\ell_0''$, which is 1 at 0 and negative for large $y$, changes its sign once. Therefore $\chi$ falls from $+\infty$ to
its minimum and then rises towards $\log\lvert a\rvert\le0$, which it does not reach. It has one zero and is negative
beyond it. ∎

</details>

### A sign that may flip (core)

In the *switching plant* $\beta_t$ flips with probability $h\in(0,\frac12)$ after each step, independently of everything
else; the rest is the two-gain plant. The filter is Bayes' rule and then the flip:

$$m_{t+1}=(1-2h)\tanh(\operatorname{artanh}m_t+u_t(x_{t+1}-ax_t)),\qquad\lvert m_0\rvert\le1-2h.$$

Certainty equivalence acts on the likelier sign. The *floored cautious law* is $u=-ax\sigma$ with
$\sigma=\operatorname{sign}(m)\max(\lvert m\rvert,m_f)$, $\operatorname{sign}(0)=1$ and a floor $m_f\in(0,1-2h)$, so
that it keeps learning.

**Theorem 17.7.** Let $a\ne0$ and $\kappa=4a^2h(1-h)$.

1. If $4a^2h\ge1$, certainty equivalence has infinite average cost; if $4a^2h<1$, it keeps $\mathbb Ex_t^2$ bounded.
2. If $\kappa\ge1$, every admissible policy has infinite average cost; if $\kappa<1$, no policy costs less than
   $1/(1-\kappa)$ on average, and the floored cautious law keeps $\mathbb Ex_t^2$ bounded, with any floor.

At $a=1.2$ the limits are $h=\frac{25}{144}=0.1736$ and $h=\frac12-\frac{\sqrt{11}}{12}=0.2236$ (O10). The second is the
scalar case of a theorem of Xue and Guo (Theorem 5.2 in Guo's survey,
[math/0305011](https://arxiv.org/abs/math/0305011)).

<details><summary>Proof (try it first: whatever was done and seen, how sure can the controller be of the present sign?)</summary>

*The flip leaves a doubt.* For $t\ge1$ the flip after step $t-1$ is independent of $\beta_{t-1}$ and of everything that
determines $H_t$. So

$$P(\beta_t=1\mid H_t)=(1-h)P(\beta_{t-1}=1\mid H_t)+hP(\beta_{t-1}=-1\mid H_t),$$

which lies between $h$ and $1-h$. For $t=0$ this is the condition on $m_0$. So each sign has conditional probability at
least $h$ at every time, and $\lvert m_t\rvert\le1-2h$.

*Lower bounds.* If certainty equivalence acts on the wrong sign, $x_{t+1}=2ax_t+w_t$; otherwise $x_{t+1}=w_t$. So
$\mathbb E[x_{t+1}^2\mid H_t]\ge1+4a^2hx_t^2$, and if $4a^2h\ge1$, then $\mathbb Ex_t^2\ge t$. For any policy,
Proposition 17.1 (b) gives $\mathbb E[x_{t+1}^2\mid H_t]\ge1+a^2x_t^2(1-m_t^2)\ge1+\kappa x_t^2$. If $\kappa\ge1$, again
$\mathbb Ex_t^2\ge t$; otherwise the lower limit of $\mathbb Ex_t^2$ is at least $1/(1-\kappa)$.

*Upper bounds.* Both laws are $u=-ax\sigma(m)$ with $m\sigma\ge0$ and $\sigma_0\le\lvert\sigma\rvert\le1$, where
$\sigma_0$ is 1 or $m_f$. By Proposition 17.1 (b), $\mathbb E(x^+)^2=1+a^2x^2(1-2m\sigma+\sigma^2)$. Let $q=1-2h$. For
$m_1\lt q$, above the floor, and $\lvert m\rvert\ge m_1$ the factor of $x^2$ is at most $\kappa_1=2a^2(1-m_1)$ for
certainty equivalence and $\kappa_1=a^2(1-m_1^2)$ for the floored law. As $m_1\to q$ these tend to $4a^2h$ and to
$\kappa$, so fix $m_1$ with $\kappa_1<1$. For $\lvert m\rvert\lt m_1$ the factor is at most $k=2a^2$. Let
$V(x,m)=(1+k)x^2$ if $\lvert m\rvert\lt m_1$ and $V=x^2$ otherwise.

After a strong control a weak belief is rare. For either sign, $\lvert m^+\rvert\lt m_1$ confines $w$ to an interval of
length $2R/\lvert u\rvert$ with $R=\operatorname{artanh}(m_1/q)$, so it has probability at most
$R/(\sigma_0\lvert ax\rvert)$. As $(x^+)^2\le8a^2x^2+2w^2$, the mean of $(x^+)^2$ on this event is at most
$C_1\lvert x\rvert+2$ with $C_1=8\lvert a\rvert R/\sigma_0$. With $c=1-\kappa_1$ this gives, in both cases,

$$\mathbb EV(x^+,m^+)\le V-cx^2+kC_1\lvert x\rvert+1+2k\le\Big(1-\frac c{2(1+k)}\Big)V+1+2k+\frac{k^2C_1^2}{2c}.$$

So $\mathbb EV$ stays bounded, and $x^2\le V$. ∎

</details>

**Proposition 17.4** (a fixed gain does not help). Let $\beta_0$ be $\pm1$ with equal probability, independent of $x_0$.
Under $u=-Kx$ every $\mathbb Ex_t^2$ is at least as large as with $K=0$. So for $\lvert a\rvert\ge1$ every fixed gain
has infinite average cost, and for $\lvert a\rvert\lt1$ none beats $u=0$, which costs $1/(1-a^2)$.

<details><summary>Proof (try it first: follow the means of x² and of βx² together)</summary>

Let $S_t=\mathbb Ex_t^2$ and $D_t=-aK\mathbb E[\beta_tx_t^2]$. From $x_{t+1}=(a-\beta_tK)x_t+w_t$, and because the flip
multiplies the mean of $\beta$ by $1-2h$ and $\mathbb E\beta_t=0$,

$$S_{t+1}=(a^2+K^2)S_t+2D_t+1,\qquad D_{t+1}=(1-2h)\big((a^2+K^2)D_t+2a^2K^2S_t\big).$$

$D_0=0$, so $D_t\ge0$ by induction, and $S_{t+1}\ge a^2S_t+1$. ∎

</details>

The roadmap's comparison with a fixed gain, as loss per step (average cost minus 1), with $m_f=(1-2h)/2$ (O11):

| $a$, $h$ | $4a^2h$ | $\kappa$ | Optimum | Certainty equivalence | Floored cautious law | Best fixed gain |
|---|---|---|---|---|---|---|
| 0.8, 0.05 | 0.128 | 0.122 | 0.5235 | 0.573 | 0.711 | 1.778 |
| 1, 0.01 | 0.04 | 0.040 | 0.214 | 0.240 | 0.258 | infinite |
| 1, 0.05 | 0.2 | 0.19 | 0.760 | 0.873 | 1.075 | infinite |
| 1.2, 0.01 | 0.058 | 0.057 | 0.270 | 0.313 | 0.314 | infinite |
| 1.2, 0.05 | 0.288 | 0.274 | 1.063 | 1.292 | 1.504 | infinite |
| 1.2, 0.15 | 0.864 | 0.734 | 5.20 | 12.03 | 7.13 | infinite |
| 1.2, 0.18 | 1.037 | 0.850 | 9.91 | infinite | 13.10 | infinite |

A finite evaluation hides the infinite entry. The mean loss over 100 episodes of 200 steps from $x=0$ at $(1.2,0.18)$
has the median 9.7 for certainty equivalence and 7.1 for the optimum, and in 22 % of independent pairs of evaluations
the first looks better (O13). By the argument of part 1, $\mathbb E\lvert x_t\rvert^p$ is unbounded under certainty
equivalence if $(2\lvert a\rvert)^ph\ge1$. At $(1.2,0.05)$ this includes $p=4$, so the standard error of a simulated
average cost means nothing. That $\log(1/h)/\log(2\lvert a\rvert)$ is the tail exponent of $x$ is a heuristic.

| Hypothesis | What fails without it |
|---|---|
| $a\ne0$ in Theorems 17.4 and 17.5 | for $a=0$ the control $u=0$ loses nothing, whatever the sign is |
| gains $\pm1$, three steps in Theorem 17.5 | the proof reverses the controls, which exchanges only opposite gains; for two steps see Proposition 17.2 |
| $\lvert a\rvert\lt1$ in Theorem 17.6, part 2 | otherwise the variance of the gain grows without bound, and the proof no longer excludes $\lvert\hat\beta_t\rvert\to\infty$ |
| $\Sigma_0\ge1$ in Theorem 17.6, part 1 | a convenience: it holds after one step, and that step multiplies the estimate by at most $\lvert a\rvert(1+\lvert\xi\rvert/\lambda)$ with a standard normal $\xi$ |
| $\hat\beta_0\ne0$ in Theorem 17.6, part 3 | from $\hat\beta_0=0$ control and estimate stay 0 |
| $\lvert m_0\rvert\le1-2h$ in Theorem 17.7 | a surer start changes only the first step; the conclusions stay |
| equal odds for $\beta_0$ in Proposition 17.4 | a gain that fits a known first sign helps at first; the average cost stays the same |

### What learning costs elsewhere (core)

*Regret* is the expected extra cost over $T$ steps against the best controller that knows the plant.

| Growth of the regret | Problem | Reason or source |
|---|---|---|
| bounded | two-gain plant | Theorem 17.4 |
| $\log T$ | unknown constant disturbance | every step measures it, whatever $u$ is (Exercise 3) |
| $\sqrt T$ | cost $x^\top Qx+u^\top Ru$, unknown $A$ and $B$, a known stabilizing gain | Simchowitz and Foster 2020, [2001.09576](https://arxiv.org/abs/2001.09576), Theorems 1 and 2; for some scalar plants even if $A$ is known: Cassel et al. 2020, [2002.08095](https://arxiv.org/abs/2002.08095), Theorem 3. Exercise 4 shows what the closed loop hides |
| linear | certainty equivalence that locks in | Example 17.1 |

**Example 17.1** (Bertsekas 2005, Example 6.1.7, after Kumar). In $x^+=ax+bu+w$ with cost $x^2+2u^2$ the pair $(a,b)$ is
$(1,1)$ or $(0,-1)$; the second is true. The controller takes the pair with the smaller sum of squared prediction errors
and applies its optimal law, $u=-\frac x2$ or $u=0$. Under $u=-\frac x2$ both pairs predict $\frac x2$, so a wrong
choice is never revised. From a standard normal $x_0$ with $u_0=0$, 35.24 % of the runs hold it after one step and 54.22
% for ever, at a cost of 2 per step instead of 1 (O14).

For the roadmap's probing term: a random dither ignores the belief, and at $(1,0.05)$ it raises the loss of certainty
equivalence (O12). What is next: randomization in a simulator, with a policy that has memory, is dual control with the
simulator's distribution as the prior ([electives](electives.md), E-D).

## Numbers the companion must reproduce

The [oracle script](oracles/w17_adaptive_dual_control.py) recomputes every row in about 30 s on one thread.

| Label | Quantity | Setting | Value | How obtained |
|---|---|---|---|---|
| O1 | limit of $K$; largest $x$ and its time; $x(0.9)$ for $\beta=-1$ | $\dot x=x+\beta u$, $\dot K=x^2$, $x(0)=1$, $K(0)=0$ | $1+\sqrt2$; $\sqrt2$ at 0.6232252401; 10 | integration; Exercise 1 |
| O2 | limits of $(K,k_r)$; $V$ at the start and at the end | $\dot x=x+3u$, $\dot x_m=-4x_m+4r$, $\Gamma=2I$, $P=1$, all start at 0; $r=4$ | $(1.29513,0.96179)$; $\frac{41}6$, 0.41413 | integration |
| | limits of $(K,k_r)$ | $r=4\sin3t$ | $(\frac53,\frac43)$ | integration |
| O3 | time until $V$ is a quarter of its start | $r=4\sin3t$, $k_r$ right, $K$ too large by 1; by 64 | 2.2466; 331.09 | integration |
| | $V(20)$, $V(80)$; least eigenvalue of $\int_t^{t+1}\phi_m\phi_m^\top ds$ | start at 0, $r=4+4\sin((t+20)^2)$ | 0.0987, 0.0471; above 3 for $t\ge1$ | integration |
| | $V(40)$ | start at 0, $r=4+4\sin3t$ | below $10^{-9}$ | integration |
| O4 | best $\lvert u\rvert$ and $L_2$ | $x=0$, equal odds; $a=1$; $a=\frac34$ | 0.484061, 0.906454; 0.176583, 0.560626 | quadrature with Proposition 17.1; the first also by the recursion of O5 |
| | $\frac{dL}{d(u^2)}$ at $u=0$ over two steps | equal odds, three pairs $(a,x)$; $a=0.3$ | $1-a^2(2+a^2x^2)$; negative for $\lvert x\rvert>10.06$ | difference quotient |
| O5 | best $\lvert u\rvert$ and $L_3$ | as O4; $a=1$; $a=\frac12$ | 0.749, 1.7003; 0.130, 0.5590 (with two steps $u=0$) | recursion on $(x,\eta)$ |
| O6 | losses of four controllers; first optimal $\lvert u\rvert$ | table above; $a=1$, 20 steps | as there; 0.94 | recursion, three codes |
| O7 | bounds of Theorem 17.4; Lemma 17.2 | $a=1$, $x=0$, equal odds; 12 pairs $(\eta,u)$ | 1.386294 and 16.5666, with the losses of O6 between them; holds | formulas; quadrature |
| O8 | $\chi(0.9,\lambda)$ | $\lambda=0.50,0.54,0.56,0.60$ | 0.0726, 0.0146, $-0.0118$, $-0.0600$ | quadrature; Wittenmark's Table 4.1 |
| | $\lambda_c(a)$ | $a=0.5,0.9,1$ | 0.274999, 0.550923, 0.642658 | root |
| O9 | runs with $\lvert\hat\beta\rvert\lt10^{-30}$ after 4,000 steps | $a=0.9$, $\hat\beta_0=0.1$, $\Sigma_0=1$; $\lambda=0.5,0.6,0.7$ | at most 1 %, at least 98.5 %, at least 99.9 % | 2,000 simulated runs each |
| O10 | the two limits; last display in the proof of Theorem 17.7; $16a^4h$ | $a=1.2$; $(1.2,0.17)$, $(1.2,0.18)$ and $(3,0.02)$; $(1.2,0.05)$ | $\frac{25}{144}$, 0.223615; holds; 1.659 | exact; normal distribution function on a grid of states; quadrature |
| | solution of the two published equations | $a=1.2$; $h=0.18$, $0.22$ | both unknowns are $1/(1-\kappa)$ | fixed-point iteration |
| O11 | $4a^2h$, $\kappa$ and the losses per step | table above | as there; each optimum is above $\kappa/(1-\kappa)$ | quadrature; policy iteration on $(x,m)$, three codes; 61 fixed gains |
| | average cost of $K=\frac12$ and of $K=0$ | $a=\frac12$, $h=\frac1{20}$ | 11 and $\frac43$ | recursion of Proposition 17.4 |
| O12 | loss with a random dither of size 0.1, 0.3, 0.5: either sign with probability one half, and the filter knows it | $(1,0.05)$, certainty equivalence | 0.883, 0.963, 1.130 | as O11 |
| O13 | median mean loss of certainty equivalence and of the optimum; share of evaluations in which the first is below $2\cdot9.91$; below the second | $(1.2,0.18)$, 100 episodes of 200 steps, independent for the two | 9.7, 7.1; 88 %; 22 % | 200,000 simulated evaluations; 600 in the script |
| O14 | wrong pair after one step; for ever | Example 17.1 | $\frac12-\frac1\pi\arctan\frac12=0.352416$; 0.5422 | quadrature; $6\cdot10^9$ simulated runs |
| O15, O16 | values asked for in Exercises 4 and 5 | see there | folded | finite differences; one period of the linearized loop |

## Companion

In Julia, in `experiments/julia/week17/`, like Weeks 11 to 13 and 15; add `Random` to the shared `Project.toml`.

| File | Content | Tests, by the repo's tiers | |
|---|---|---|---|
| `mrac.jl` | `rk4`, `mrac_loop` for any $(A,B,A_m,B_m)$ | tier 1: O1, O2, $\dot V=-e^\top Qe$ along a run; tier 2: O3 | core |
| `two_gain.jl` | `filter_step`, `stage_loss`, `two_step_loss`, `loss_table`. The losses of certainty equivalence have kinks at equal odds and at $x=0$: split the integral over the noise there. The optimal control jumps as the horizon grows: scan all $u$ at every stage | tier 1: O4, O7, the formulas of Proposition 17.1; tier 2 (about 10 s in the script): O5, O6 | core |
| `turnoff.jl` | `growth_rate`, `critical_noise`, `simulate` | tier 1: O8; tier 2, seeded: O9 | core |
| `switching.jl` | `filter_step`, `evaluate`, `improve`, `simulate`, the laws of the table. Near the limits of Theorem 17.7 the grid has to reach far, $\lvert x\rvert\le1000$ in the script; a short one gives losses that are too small | tier 1: O10, Proposition 17.4; tier 2 (about 2 s per row in the script): O11, O12; tier 3, seeded: O13 | core |
| `lockin.jl` | `simulate`, which gives two digits of O14 with $10^6$ runs | tier 1: first step; tier 2, seeded: O14 | core |
| | the quadrature of the script for four digits | tier 2 | room |
| `figure_data.jl` | the numbers behind the figures | none | core |

## Figures

| Figure | Axes and content | Pinned by |
|---|---|---|
| 1, tracking without learning (core) | time from 0 to 20 against $K$ and $k_r$, for $r=4$ and $r=4\sin3t$, with lines at $\frac53$ and $\frac43$; below, the two tracking errors | O2 |
| 2, the price of the sign (core) | horizon from 1 to 20 steps against the loss at $a=1$: optimum, rollout, certainty equivalence, and the lower bound $2\log2$ | O4 to O7 |
| 3, two limits (core) | $h$ against the loss per step at $a=1.2$, logarithmic: optimum, certainty equivalence, floored cautious law; vertical lines at the two limits | O10, O11 |

## Exercises

**1 (core). Closed form.** Solve $\dot x=(a-K)x$, $\dot K=\Gamma x^2$. What decides where $K$ ends?

<details><summary>Answer (try it first: find a conserved quantity)</summary>

$c^2=\Gamma x^2+(K-a)^2$ is conserved, so $\dot K=c^2-(K-a)^2$. This gives $K=a+c\tanh(c(t-t_p))$ and
$\lvert x\rvert=\frac c{\sqrt\Gamma}\operatorname{sech}(c(t-t_p))$, with the peak at
$t_p=\frac1c\operatorname{artanh}\frac{a-K(0)}c$. The limit $a+c$ depends on $x(0)$, $K(0)$ and $\Gamma$; it stabilizes
the plant and does not reveal $a$. For $a=\Gamma=x(0)=1$ and $K(0)=0$, $c=\sqrt2$ (O1). With the wrong sign of the
input, $(1+K)^2-x^2$ is conserved, and from the same start $\dot x=x^2$.

</details>

**2 (core). Averaging is not probing.** For each sign take the optimal cost of the known two-gain plant after a control
$u$, average over the belief, and minimize over $u$. Which law results, and what does it lose from $x=0$ and equal odds?

<details><summary>Answer (try it first: what does a known plant lose from any state?)</summary>

A known plant loses nothing from any state, so what is averaged is the loss $g$ of the present step: the result is the
cautious law $u=-axm$. At equal odds $u=0$, and then $x^+-ax=w$ says nothing about $\beta$. So $m=0$ for ever, and the
loss is $\sum_t(\mathbb Ex_t^2-1)$ for the plant without control. For $a=1$, $\mathbb Ex_t^2=t$, and $T$ steps lose
$T(T-1)/2$, or 190 for $T=20$ (O6). Bertsekas gives the rule for general plants: *A Course in Reinforcement Learning*,
2nd ed., equation (2.104).

</details>

**3 (core). What every step measures.** Let $x^+=ax+u+d+w$ with cost $(x^+)^2$, standard normal $w$, and an unknown
constant $d$ with the prior $N(0,1)$. Find the optimal controller and its loss over $T$ steps.

<details><summary>Answer (try it first: does the belief depend on the control?)</summary>

$x^+-ax-u=d+w$ is seen whatever $u$ is, so after $t$ steps the belief is $N(\hat d_t,\frac1{1+t})$ for every policy. The
next step loses $(ax+u+\hat d_t)^2+\frac1{1+t}$, and $u=-ax-\hat d_t$ is optimal at every step, because no control
changes what is learned. The loss is $1+\frac12+\dots+\frac1T$, which grows like $\log T$.

</details>

**4 (core). What a closed loop hides.** Let $K$ be the optimal gain of $x^+=ax+bu+w$ with cost $qx^2+ru^2$ and $q>0$.
The models with $a'-b'K=a-bK$ predict the same closed loop. Does the optimal gain change along them?

<details><summary>Answer (try it first: P is a minimum over K, so its derivative along this line is easy)</summary>

$P=\min_K[q+rK^2+(a-bK)^2P]$. By the envelope theorem $P$ is stationary along the line $da=K\ db$. Differentiating
$K=\frac{abP}{r+b^2P}$ with $P$ fixed gives $\frac{dK}{db}=\frac{arP}{(r+b^2P)^2}$. For $a=b=q=r=1$ this is
$\sqrt5-2=0.2360679775$ (O15). It vanishes exactly if $ar=0$. So with a charge on $u$ the closed loop hides a direction
in which the optimal gain changes, and the controller has to probe. Without a charge all these models have the same
optimal gain, and the hidden direction does no harm.

</details>

**5 (room). A speed limit for learning.** Show that the rate in Theorem 17.2 is at most
$\lvert\operatorname{tr}A_m\rvert/(2n+1)$, however large $\Gamma$ is. Compute the rate on the plant of O2 with
$r=4\sin3t$ and $\Gamma=cI$ for several $c$.

<details><summary>Answer (try it first: Liouville's formula for the linearized loop)</summary>

Near $(e,\tilde\theta)=0$ the loop is linear with the matrix `[[A_m, βBφ_mᵀ], [-Γφ_m BᵀP, 0]]`, whose trace is
$\operatorname{tr}A_m$. So the determinant of its fundamental matrix is $e^{t\operatorname{tr}A_m}$. If all $2n+1$
solutions decay at least like $e^{-\rho t}$, then $(2n+1)\rho\le\lvert\operatorname{tr}A_m\rvert$. Here the limit is
$\frac43$, and the slowest rates are (O16):

| $c$ | 0.1 | 1 | 2 | 5 | 50 | 200 |
|---|---|---|---|---|---|---|
| Rate | 0.102 | 1.021 | 0.645 | 1.289 | 0.218 | 0.035 |

A larger gain does not mean faster learning.

</details>

**6 (room). Proof of Theorem 17.2.**

<details><summary>Answer (try it first: on a long window V must fall by a fixed factor, by compactness)</summary>

Let $V(0)\le v_0$. The constants below depend on $v_0$ and on the reference, not on $(e,\tilde\theta)(0)$ or on $t$.

*The loop's own regressor is excited.* $\phi-\phi_m=(-e,0)$, and $\int\lvert e\rvert^2dt\le v_0/\lambda_{\min}(Q)$ by
Theorem 17.1. Over a window of length $T'=jT$ with $j\alpha\ge4v_0/\lambda_{\min}(Q)$ and for a unit vector $v$, the
$L^2$ norm of $v^\top\phi$ is therefore at least $\sqrt{j\alpha}-\sqrt{v_0/\lambda_{\min}(Q)}\ge\frac12\sqrt{j\alpha}$.

*Compactness.* Shift all windows to $[0,T']$. The functions $x$ are bounded with a common Lipschitz constant, the
functions $r$ are bounded with bounded variation. By the theorems of Arzelà-Ascoli and Helly the regressors lie in a
compact set of $L^2$, on which the lower bound still holds.

*Contraction.* For a given $\phi$ the system (2), (1) is linear in $(e,\tilde\theta)$, and $V(T')$ depends continuously
on $\phi\in L^2$ and on the start. So $V(T')$ has a maximum $\varrho$ over the compact set and the starts with $V=1$. If
$\varrho=1$, then $e=0$ on the window, so $\tilde\theta$ is constant and not 0, and (2) gives $\phi^\top\tilde\theta=0$
almost everywhere, against the first step. So $\varrho<1$, and by linearity $V(t+T')\le\varrho V(t)$ for all $t$.

*Rate.* This gives exponential decay with a rate that depends on $v_0$. But $V\le1$ after a time that depends only on
$v_0$, and from then on the rate for $v_0=1$ applies. ∎

The bound on the variation is used only for compactness. The windows of a command that oscillates faster and faster lie
in no compact set. Its fast part excites $\phi_m$ through $r$, but leaves almost no trace in $e$ (O3).

</details>

## Traps

| False or misleading | True | Source |
|---|---|---|
| For linear dynamics and quadratic cost, certainty equivalence holds if and only if the control has no dual effect on the covariance of the belief (Bar-Shalom and Tse 1974) | Without such an effect it holds. That "CE implies NDE" (certainty equivalence implies no dual effect) was refuted by a counterexample | Derpich and Yüksel 2023, [doi](https://doi.org/10.1109/TAC.2022.3151189), who restate the theorem |
| Caution and probing are two terms of the control | They are two of the three terms of an approximate expected cost to go; the third is deterministic, and the control minimizes the sum of all three | Bar-Shalom and Tse 1976, [chapter](https://www.nber.org/chapters/c10483), equations (2.25) and (3.7) |
| The tracking error is 0, so the controller knows the plant | A constant command identifies one combination of two parameters | O2, Theorem 17.1 |
| With an exciting reference the loop is exponentially stable in the large | The constant depends on the start | Jenkins et al. 2018, Theorem 5; O3 |
| Averaging over the belief is dual control | It gives the cautious law, which can stop learning | Exercise 2, Theorem 17.6 |
| Certainty equivalence with an exact filter is a safe baseline | Its average cost can be infinite where another controller has a finite one | Theorem 17.7 |
| The simulated averages look normal, so the average cost is finite | The mean can come from rare runs with several wrong signs in a row | O13 |

## Reading order

| | Source | For what | Access |
|---|---|---|---|
| 1 | Slotine and Li 1991, Section 8.2 with Example 8.3 | adaptive control of a first-order plant | `[in-kb]` |
| 2 | Annaswamy 2023, *Adaptive Control and Intersections with Reinforcement Learning* | the two fields side by side | `[in-kb]` |
| 3 | Bertsekas 2005, *Dynamic Programming and Optimal Control* I, 3rd ed., Sections 6.1.1 to 6.1.3 | caution, probing and identifiability in small examples | owned (scan) |
| 4 | Bertsekas 2025, *A Course in Reinforcement Learning*, Sections 1.6.6 and 2.11 | belief as a state, rollout; (1.73) states Theorem 17.3 without proof | `[in-kb]` |
| 5 | Wittenmark 1971, *On the Turn Off Phenomenon in Adaptive Control* | Theorem 1, Table 4.1; a perturbation signal as a remedy | [free](https://lup.lub.lu.se/record/8601107) |
| 6 | Jenkins et al. 2018, Theorems 4 and 5 | what excitation of the reference gives | [free](https://arxiv.org/abs/1511.03222) |
| 7 | Meijer and Rantzer 2026, *Dual Control: On Exploration-Exploitation in Linear Systems* | survey, regret; "even small mismatch between the model structure and the true system will typically lead to growth rate T" | [free](https://arxiv.org/abs/2608.20073) |
| 8 | Ioannou and Sun 1996, Sections 3.2 and 6.2, Chapter 8 | Lemma 3.2.5, matching, robust laws | `[in-kb]`, free PDF |

## Your choices

| Question | Options | Recommended | Why |
|---|---|---|---|
| Which plant changes its parameters, as `roadmap.md` asks? | MRAC on a plant that drifts; the switching plant | the switching plant, with MRAC on a constant one | Theorem 17.1 says nothing about drifting parameters; here every number has a reference |
| Should the companion compute the optimum there? | yes; only the simple laws and the bounds | yes | option 4 of the capstone gate needs it |
| Where does the proof of Theorem 17.6 go? | in the text; folded or in an appendix | folded, with part 1 sketched in the text | it is the longest proof, and nothing later uses it |
| What goes first if the chapter gets too long? | Theorem 17.6; Theorem 17.2; the table of regrets | shorten the turn-off to statement and figure | the claim does not rest on it |
| Does *Adaptive Control* by Åström and Wittenmark stay on the reading list of `roadmap.md`? | yes; no, the list above replaces it | no | the library does not hold it, and nothing here rests on it |
| Letters | $\beta$ or $\Lambda$ for the unknown gain; $\phi$ or $\varphi$ for the regressor | $\beta$, $\phi$ | $\Lambda$ is the storage function and $\varphi$ the golden ratio in these briefs |

## How sure this is

| Statement | Kind | Checked how | Open |
|---|---|---|---|
| Lemma 17.1, Theorem 17.1 | classical | proofs written out; O1, O2 | nothing |
| Theorem 17.2 | content classical, this proof written for the brief | second derivation; O3 | it gives no explicit rate |
| Theorem 17.3 | classical, this proof written for the brief | second derivation; enumeration of all policies on small finite models | nothing |
| Propositions 17.1 to 17.3, Lemma 17.2 | elementary, derived for this brief | second derivation; O4 to O7 | nothing |
| Theorems 17.4, 17.5 | derived for this brief; I did not find them stated elsewhere (search of December 2026) | second derivation; O5 to O7 | Bernhardsson 1989 ([doi](https://doi.org/10.1002/acs.4480030103)) computed the optimal control for two possible gains. I read only the abstract, which says "For small a there is no probing". With three steps from $x=0$ and $a=0.3$ a small probe pays only through next states beyond 10.06 (O4), so a computation shows none; whether that is his case is open |
| Theorem 17.6 | derived for this brief from Wittenmark's analysis; the statement about the whole loop not found elsewhere (same search) | second derivation; O8, O9 | of Petridis 1981 ([doi](https://doi.org/10.1109/TAC.1981.1102628)), on the convergence of cautious controllers, I read only the abstract |
| Theorem 17.7, limit for all policies | published; direct proof written for the brief | the published criterion, two coupled equations with a positive solution, gives $\kappa<1$ for this plant; O10 | read in Guo's survey, not in the original article |
| Theorem 17.7, certainty equivalence and the floored law; Proposition 17.4 | derived for this brief, not found elsewhere (same search) | second derivation; O10, O11 | nothing |
| O5, O6, O11 | computed | Python, Julia and C++, on finer grids than the script's, agree in the printed digits | the script's coarser grids are off by up to 0.1 % |
| O13 | simulation | two programs; with 200,000 evaluations the shares have a standard error of 0.1 % | nothing |
| O14 | computed | quadrature; two programs simulate it, with a standard error of $6\cdot10^{-6}$ | nothing |
| Tail exponent | heuristic | | no proof |
