# Week 23: TD-MPC and differentiable model predictive control (MPC)

**In one sentence.** In a lookahead with linear dynamics, quadratic costs and bounded inputs, the optimal value has at every
state a gradient in the model and the weights, while the optimal plan has in general no derivative where an input reaches
its bound, and derivative zero where all inputs stay at their bounds under small changes; a plan computed by sampling
estimates the solution of a softened problem, and without bounds, for positive definite state costs, the share of Gaussian
samples that carries the weight falls at least geometrically with the length of the lookahead. Costs are minimized.

Status 2026-12-24. `roadmap.md` stays the contract; where the brief suggests a change to it, the section *Your choices*
says so. *Core* parts make a chapter of about 2,400 words; *room* marks what is added only if there is room. O1 to O17 are
rows of the table of numbers.

## Where it sits

Chapter 15 defines the lookahead $V_N$ with a terminal cost $F$ (Definition 15.1) and announces a learned critic in the
place of $F$. This chapter says how its parameters are trained. The table answers the roadmap's writing task: planning at
run time against planning as a trainable layer.

| Route | What is computed | Signal it learns from | Where it fails | Used by |
|---|---|---|---|---|
| 1. Through the optimal value | derivative of the cost, with the plan held fixed | costs or values | nowhere, if the plan is unique and the parameter does not move the constraints | Q-learning for the parameters of an MPC (Gros and Zanon 2020) |
| 2. Through the plan | one more linear-quadratic solve | inputs: a demonstration or a policy gradient | derivative zero when a small change of the parameter leaves every input at its bound; two one-sided derivatives where an input reaches its bound | differentiable MPC (Amos et al. 2018), BP-MPC (MPC tuned by backpropagation through the closed loop, Zuliani et al. 2025), Actor-Critic MPC (Romero et al. 2026) |
| 3. By sampling | weighted mean of random plans | none: it only computes the plan | few samples carry the weight when the lookahead is long | model predictive path integral control (MPPI); in changed form TD-MPC (temporal-difference learning for MPC) and TD-MPC2 |

Route 2 uses the Riccati recursion of Theorem 13.1. Route 3 joins the optimum under a Kullback-Leibler (KL)
penalty of Chapter 9 (*The dynamic-programming bridge*) to importance sampling (Definition 3.2).
[Week 16](w16_nonlinear_economic_mpc.md) is the home of multipliers, the Karush-Kuhn-Tucker (KKT) conditions and the
envelope theorem. [Week 19](w19_dp_unification.md), applied here, says what an error in $F$ costs the lookahead policy.
[Week 20](w20_rl_tuned_mpc.md) tunes an MPC by route 1, and [Weeks 21-22](w21-22_model_based_rl.md) supply learned models.
[Week 28](w27-28_capstone_synthesis.md) uses the routes in its comparison and measures the run times.

## What to prove

The inputs $\mathbf u=(u_0,\dots,u_{N-1})$ drive a model $x_{k+1}=f(x_k,u_k)$ at the cost
$J(\mathbf u,\theta)=\sum_{k<N}\ell(x_k,u_k)+F(x_N)$, where $\theta$ collects what is trained: entries of the model, of the
weights, or of $F$. $V(\theta)$ is the minimum over the set $\mathcal U$ of admissible input sequences, and the minimizer
$\mathbf u^\ast(\theta)$ is the *plan*. For $x^+=Ax+Bu$, $\ell=x^\top Qx+u^\top Ru$ and $F=x^\top P_fx$ with $R\succ0$ and
$Q,P_f\succeq0$, the cost is $\mathbf u^\top H\mathbf u+2g^\top\mathbf u$ plus a constant, with $H\succ0$. An input at its
bound is *saturated*.

### Theorem 23.1 (core): the gradient of the value

Let $\mathcal U$ be compact and independent of $\theta$, let $J$ and $\partial_\theta J$ be jointly continuous, and let
$\mathbf u^\ast$ be the only minimizer at $\theta_0$. Then $V$ is differentiable at $\theta_0$ with
$\nabla V(\theta_0)=\partial_\theta J(\mathbf u^\ast,\theta_0)$. If the minimizer is unique for all $\theta$ near
$\theta_0$, the gradient is continuous there.

- Not unique: $\min_{\lvert u\rvert\le1}\theta u=-\lvert\theta\rvert$ has a corner.
- Not compact: minimizers can run to infinity as $\theta\to\theta_0$ (O13). With quadratic costs $R\succ0$ prevents it.
- If $\theta$ moves a bound, the multiplier of the bound enters (Exercise 3).

No multipliers and no derivative of the plan are needed. For a single input, $\partial V/\partial R=\sum_ku_k^2$ and
$\partial V/\partial P_f=x_Nx_N^\top$ along the plan.

<details><summary>Proof (try it first: compare the minimizer at one parameter with the cost at the other)</summary>

Let $\mathbf u_\theta$ be a minimizer at $\theta$. As $\theta\to\theta_0$ it has limit points, because $\mathcal U$ is
compact, and $J(\mathbf u_\theta,\theta)\le J(\mathbf u^\ast,\theta)$ shows that every limit point minimizes
$J(\cdot,\theta_0)$. By uniqueness $\mathbf u_\theta\to\mathbf u^\ast$. Insert each minimizer at the other parameter:

$$J(\mathbf u_\theta,\theta)-J(\mathbf u_\theta,\theta_0)\le V(\theta)-V(\theta_0)\le J(\mathbf u^\ast,\theta)-J(\mathbf u^\ast,\theta_0) .$$

The right side is $\partial_\theta J(\mathbf u^\ast,\theta_0)(\theta-\theta_0)$ up to $o(\lvert\theta-\theta_0\rvert)$. By
the mean value theorem the left side is $\partial_\theta J(\mathbf u_\theta,\theta')(\theta-\theta_0)$ with $\theta'$ between
$\theta_0$ and $\theta$, and $\partial_\theta J(\mathbf u_\theta,\theta')$ tends to
$\partial_\theta J(\mathbf u^\ast,\theta_0)$. So both sides have the same linear part. If the minimizer is unique near
$\theta_0$, the first step shows that it depends continuously on $\theta$ there, and so does the gradient. ∎

</details>

### Theorem 23.2 (core): the derivative of the plan

Minimize $\mathbf u^\top H\mathbf u+2g^\top\mathbf u$ subject to $G\mathbf u\le h$, with all data continuously
differentiable in $\theta$. At $\theta_0$ let $\mathbf u^\ast$ be the minimizer, $\mathcal A$ the set of rows that hold with
equality (the *active set*), and $\lambda^\ast\ge0$ the multipliers:
$2H\mathbf u^\ast+2g+G^\top\lambda^\ast=0$, with $\lambda^\ast_i=0$ off $\mathcal A$. Assume

1. the second-order condition $H\succ0$,
2. linear independence of the rows $G_{\mathcal A}$,
3. strict complementarity: $\lambda^\ast_i>0$ for all $i\in\mathcal A$.

Then the active set is constant near $\theta_0$, plan and multipliers are continuously differentiable, and

```math
2H\,d\mathbf u + G_{\mathcal A}^\top d\lambda_{\mathcal A} = -\big(2\,dH\,\mathbf u^\ast + 2\,dg + dG_{\mathcal A}^\top \lambda^\ast_{\mathcal A}\big),
\qquad G_{\mathcal A}\,d\mathbf u = dh_{\mathcal A} - dG_{\mathcal A}\,\mathbf u^\ast .
```

- Without 1 the plan can jump: the minimizer of $\theta u$ on $[-1,1]$ does at $\theta=0$.
- Without 2 even the value can jump: the minimizer of $(z-1)^2$ subject to $\theta z\le0$ goes from 1 to 0 as $\theta$
  becomes positive.
- Without 3 the derivatives from the two sides can differ (O4).

For bounds $\lvert u_k\rvert\le\bar u$ with $\bar u>0$, condition 1 holds because $R\succ0$, and condition 2 because no input
is at both of its bounds.

<details><summary>Proof (try it first: drop the inactive rows and apply the implicit function theorem)</summary>

The program is convex with linear constraints, so the conditions on $\lambda^\ast$ above, together with
$G\mathbf u\le h$, are necessary and sufficient for a minimizer. Keep only the equations
$2H\mathbf u+2g+G_{\mathcal A}^\top\lambda_{\mathcal A}=0$ and $G_{\mathcal A}\mathbf u=h_{\mathcal A}$. Their Jacobian in
$(\mathbf u,\lambda_{\mathcal A})$ is invertible: if $2Hv+G_{\mathcal A}^\top\eta=0$ and $G_{\mathcal A}v=0$, then
$2v^\top Hv=0$, so $v=0$ by 1 and $\eta=0$ by 2. The implicit function theorem gives a continuously differentiable solution
near $\theta_0$. By continuity the inactive rows stay strict, and by 3 the multipliers in $\mathcal A$ stay positive. So the
solution satisfies all conditions and is the plan. Differentiate the two equations. ∎

</details>

### Corollary 23.1 (core): the gradient of a loss is one more linear-quadratic solve

Under the assumptions of Theorem 23.2 let the constraints not depend on $\theta$, and let $c$ be the gradient of a loss $L$ at
$\mathbf u^\ast$. If $w$ minimizes $w^\top Hw+c^\top w$ subject to $G_{\mathcal A}w=0$, then
$dL=2w^\top(dH\mathbf u^\ast+dg)$.

For a lookahead, $w$ comes from the Riccati pass of Theorem 13.1 with a linear term, start state zero, and the saturated
inputs frozen at zero. If all inputs are saturated, $w=0$ and the gradient is exactly zero. The controller applies only
$u_0$, so its derivative is zero as soon as $u_0$ is saturated. A Gaussian policy with mean $u_0^\ast$, as in Actor-Critic
MPC, does not avoid this, because its score function contains the factor $du_0^\ast/d\theta$.

<details><summary>Proof (try it first: write down the conditions for w and multiply them with the change of the plan)</summary>

The conditions for $w$ are $2Hw+c+G_{\mathcal A}^\top\eta=0$ and $G_{\mathcal A}w=0$. Since the constraints are fixed,
$G_{\mathcal A}d\mathbf u=0$, and therefore $dL=c^\top d\mathbf u=-2w^\top Hd\mathbf u$. By Theorem 23.2,
$2Hd\mathbf u=-G_{\mathcal A}^\top d\lambda_{\mathcal A}-2dH\mathbf u^\ast-2dg$. The first term vanishes against $w$. ∎

*For the code.* The result is the derivative in $\theta$ of $w^\top\nabla_{\mathbf u}J(\mathbf u^\ast,\theta)$ with $w$ and
$\mathbf u^\ast$ held fixed.

</details>

### Proposition 23.1 (core, stated without proof): where the active set changes

Still (*Lectures on Parametric Optimization*, 2018), Theorems 6.6 and 6.7: let the data be twice continuously
differentiable. At a point that satisfies the KKT conditions let the gradients of the active constraints be independent, and
let the Lagrangian have positive curvature in every direction orthogonal to the gradients of the constraints with positive
multipliers. Then, without strict complementarity, the local minimizer and its multipliers are continuous with derivatives
in every direction, and its cost has a gradient, the derivative of the Lagrangian in $\theta$. So where an input reaches its
bound (a *switch*) the plan has in general a corner, while $V'$ is continuous and only $V''$ jumps (O4). Theorem 4.4 there
extends Theorem 23.2 to nonlinear models.

Corners do not stop route 2 from converging: BP-MPC reaches a critical point under the assumptions of Zuliani et al. (2025,
Theorem 2), among them independent active constraints, bounded iterates and square-summable steps. A start with derivative
zero is already critical, as in O7 from the states 7 and above.

### Proposition 23.2 (core): sampling solves the soft Bellman equation

Let $x^+=f(x,u)$ be deterministic, without discount. Let $S(\mathbf u)$ be the cost of a plan from $x_0$, bounded below, let
$p=p_0\otimes\dots\otimes p_{N-1}$ be a reference law for the inputs (it may live inside the bounds), and let $\alpha>0$.

1. The minimum over all laws $q$ of $\mathbb E_qS+\alpha\mathrm{KL}(q\Vert p)$ is the *soft value*
   $V^\alpha=-\alpha\log\mathbb E_pe^{-S/\alpha}$, attained only by $q^\ast\propto pe^{-S/\alpha}$.
2. $V^\alpha$ is $V^\alpha_0(x_0)$ in the recursion $V^\alpha_N=F$,
   $V^\alpha_k(x)=-\alpha\log\mathbb E_{u\sim p_k}\exp(-(\ell(x,u)+V^\alpha_{k+1}(f(x,u)))/\alpha)$, and $q^\ast$ is
   generated by the policy $\pi_k(u\mid x)\propto p_k(u)\exp(-(\ell(x,u)+V^\alpha_{k+1}(f(x,u)))/\alpha)$.
3. MPPI draws plans $\mathbf u^i$ from a law $\tilde p$ around the previous plan, positive wherever $p$ is, and returns
   $\sum_iw_i\mathbf u^i/\sum_iw_i$ with $w_i=(p/\tilde p)(\mathbf u^i)e^{-S(\mathbf u^i)/\alpha}$. This is the weighted
   importance-sampling estimate (Proposition 3.2) of the mean of $q^\ast$.
4. If the dynamics are linear, $S$ contains only quadratic state costs, and each $p_k$ is $\mathcal N(0,\Sigma)$, the mean of
   $q^\ast$ is the unconstrained plan for the input weight $R=\frac\alpha2\Sigma^{-1}$.

With random steps the weights answer another question ([electives](electives.md), Theorem K), and with a discount they
overestimate the soft value of part 2 (O14).

<details><summary>Proof (try it first: insert the formula for the optimal law into its own KL divergence)</summary>

1. With $Z=\mathbb E_pe^{-S/\alpha}$ we have $\log(q/p)=\log(q/q^\ast)-S/\alpha-\log Z$. Taking $\alpha\mathbb E_q$ gives
$\mathbb E_qS+\alpha\mathrm{KL}(q\Vert p)=\alpha\mathrm{KL}(q\Vert q^\ast)-\alpha\log Z$.

2. Let $Z_k(x)$ be the mean of $\exp(-c_k/\alpha)$ under $p$, where $c_k$ is the cost from step $k$ on, started at $x$. Since
$x_{k+1}$ is known once $u_k$ is, $Z_k(x)=\mathbb E_{u\sim p_k}[e^{-\ell(x,u)/\alpha}Z_{k+1}(f(x,u))]$. This is the recursion for
$V^\alpha_k=-\alpha\log Z_k$. The ratios $\pi_k/p_k=e^{-\ell(x_k,u_k)/\alpha}Z_{k+1}(x_{k+1})/Z_k(x_k)$ multiply to
$e^{-S/\alpha}/Z$, which is $q^\ast/p$.

3. The ratio of $q^\ast$ to $\tilde p$ is $(p/\tilde p)e^{-S/\alpha}/Z$, and $Z$ cancels in the weighted estimate.

4. The law $p$ contributes $\exp(-\frac12\sum_ku_k^\top\Sigma^{-1}u_k)$, so
$q^\ast\propto\exp(-(S+\sum_ku_k^\top Ru_k)/\alpha)$. This is Gaussian, and the mean of a Gaussian is the point of highest
density. ∎

*Discount.* Now part 2 has $\gamma V^\alpha_{k+1}$ in place of $V^\alpha_{k+1}$, and in the weights the cost of step $k$ has
the factor $\gamma^k$. For a cost $c$ after one step the recursion gives $-\gamma\alpha\log\mathbb Ee^{-c/\alpha}$, and the
weights give $-\alpha\log\mathbb Ee^{-\gamma c/\alpha}$. The second is at least the first, because $t\mapsto t^\gamma$ is
concave (Jensen). The recursion is monotone, so the same comparison at every step, from the last to the first, covers every
$N$.

</details>

### Corollary 23.2 (statement core, proof room): samples against the length of the lookahead

The effective sample size of $n$ weights is $(\sum_iw_i)^2/\sum_iw_i^2$, and the *effective fraction* is this number divided
by $n$: 1 for equal weights, $1/n$ when one sample carries everything. In part 4 of Proposition 23.2 let the samples be normal
with covariance $\Sigma$ and any mean, and let $S=\mathbf u^\top M\mathbf u$ plus lower-order terms. For $n\to\infty$ the
effective fraction tends to at most

$$\prod_i\frac{\sqrt{1+2y_i}}{1+y_i},\qquad y_i\text{ the eigenvalues of }R^{-1/2}MR^{-1/2},$$

with equality when the samples are centered at the plan. If $Q,P_f\succ0$ and $B\ne0$, at least $N$ of the $y_i$ exceed a
positive number that does not depend on $N$, so the fraction falls at least geometrically. On the double integrator P2 of the
[index page](README.md) it is 0.51 for $N=2$ and 0.0032 for $N=10$. With $Q=0$ it need not tend to zero: on
$x^+=\frac12x+u$ with $P_f=R=1$ the limit is 0.82 (O10).

<details><summary>Proof (try it first: both moments of the weights are Gaussian integrals)</summary>

Write $\mathbf u=\nu+\Sigma^{1/2}z$ with $z$ standard normal, $Y=R^{-1/2}MR^{-1/2}$ and
$b=\frac2\alpha\Sigma^{1/2}(M+R)(\nu-\mathbf u^\ast)$, with $\Sigma$ and $R$ repeated for every step. The density ratio
cancels the part of $R$, and $\log w=-\frac12z^\top Yz-b^\top z$ plus a constant. For such an exponent $\mathbb Ew$ is
proportional to $\det(I+Y)^{-1/2}\exp(\frac12b^\top(I+Y)^{-1}b)$. The same formula with $2Y$ and $2b$ gives $\mathbb Ew^2$. In
the eigenbasis of $Y$

$$\frac{(\mathbb Ew)^2}{\mathbb Ew^2}=\prod_i\frac{\sqrt{1+2y_i}}{1+y_i}\exp\Big(-\frac{b_i^2}{(1+y_i)(1+2y_i)}\Big).$$

Each root factor is at most 1 and decreases in $y_i\ge0$. Now let $\xi_0=0$ and $\xi_{k+1}=A\xi_k+Bu_k$. With $q_0$ the
smallest eigenvalue of $Q$ and $P_f$, $\mathbf u^\top M\mathbf u\ge q_0\sum_{k=1}^N\lvert\xi_k\rvert^2$. From
$Bu_k=\xi_{k+1}-A\xi_k$ and the triangle inequality,
$\sum_k\lvert Bu_k\rvert^2\le(1+\lVert A\rVert)^2\sum_k\lvert\xi_k\rvert^2$. Let $\sigma$ be the largest eigenvalue of
$R^{-1/2}B^\top BR^{-1/2}$, positive because $B\ne0$, and $e$ a unit eigenvector for it. For $R^{1/2}u_k=t_ke$ the
two inequalities give $\mathbf u^\top M\mathbf u\ge y_0\sum_kt_k^2$ with $y_0=q_0\sigma/(1+\lVert A\rVert)^2$. These vectors
form a space of dimension $N$, so at least $N$ eigenvalues of $Y$ are at least $y_0$, for every $N$ (Courant-Fischer). ∎

</details>

### If Week 16 does not carry the multipliers

The brief of Week 16 proves them for equalities and inequalities (Theorem 16.2); cite it before Theorem 23.2. If that
chapter drops them, state Theorem 23.2 for bounds only and add the half page below. Theorem 23.1 is proved here in any case,
because it does not assume a differentiable plan.

<details><summary>What to add (about half a page)</summary>

*Bounds.* Let $J$ be convex and differentiable. A point $\mathbf u$ of the box $\lvert u_i\rvert\le\bar u$ minimizes $J$ over
the box exactly when $\partial_iJ=0$ for inputs strictly inside, $\partial_iJ\le0$ at the upper bound and $\partial_iJ\ge0$ at
the lower bound. For, if this holds, every $v$ in the box satisfies
$J(v)-J(\mathbf u)\ge\sum_i\partial_iJ(\mathbf u)(v_i-u_i)\ge0$, since no term of the sum is negative. If it fails for one $i$, a
small admissible step in that input lowers $J$. The multiplier of an active bound is
$\lambda_i=\lvert\partial_iJ(\mathbf u)\rvert$.

*Theorem 23.2 for fixed bounds.* If $\lambda_i>0$ for every saturated input, the saturated inputs stay where they are, and the free
ones, with index set $E$, solve $H_{EE}d\mathbf u_E=-(dH\mathbf u^\ast+dg)_E$. The proof is the one above without the
multiplier rows.

</details>

### What the evidence on TD-MPC2 supports (core, one paragraph)

TD-MPC and TD-MPC2 learn a latent model, a reward, a terminal value and a policy. They plan by sampling, but fit mean and
standard deviation of the plan several times to the best samples, without the density ratio of Proposition 23.2. The target
of the terminal value contains the action of the policy, while the data come from the planner. So the terminal value belongs
to the policy and not to the lookahead. Lin et al.
([2502.03550](https://arxiv.org/abs/2502.03550), Section 3.3) find it 15, 231, 746 and 2159 percent too high on four tasks
with three seeds; their Theorem 4.1 is an upper bound and does not prove that the error accumulates. Whether it helps to
align policy and planner, as TD-M(PC)² (Lin et al.), BMPC (bootstrapped MPC,
[2503.18871](https://arxiv.org/abs/2503.18871)) and BOOM (bootstrap off-policy with a world model,
[2511.00423](https://arxiv.org/abs/2511.00423)) do, is disputed. On humanoid tasks with hands, after 2 million steps, Li et
al. ([2612.04799](https://arxiv.org/abs/2612.04799), Table 2) report average gains over TD-MPC2 of 281 to 422 percent. This
averages the percentages of single tasks; the mean score rises by factors of 1.4 to 2.0 (O17). After 1 million steps Chang et
al. ([2601.21306](https://arxiv.org/abs/2601.21306), Tables 2 and 10) find factors of 1.1 to 2.0, and without hands all three
score below TD-MPC2. State the measurement and the disagreement, and rank nothing.

## Numbers the companion must reproduce

`python references/briefs/oracles/w23_tdmpc_differentiable_mpc.py` recomputes every row except O16 in a few seconds.
Unless a row says otherwise: plant P2, $N=2$, $Q=P_f=I$, $\lvert u\rvert\le1$, input weight $R$ (a number, 1 if not stated),
start state $(a,0)$.

| Label | Quantity and setting | Value | How obtained |
|---|---|---|---|
| O1 | Condensed cost | $H_{11}=R+\frac92$, $H_{12}=\frac74$, $H_{22}=R+\frac54$, $g=(2a,\frac a2)$, constant $3a^2$ | simulated cost at 200 rational points |
| O2 | Plan and value at $a$ = 1; 3; 5; 10 | $(-\frac{58}{149},\frac{12}{149})$, $\frac{337}{149}$; $(-1,\frac19)$, $\frac{737}{36}$; $(-1,-\frac13)$, $\frac{241}{4}$; $(-1,-1)$, $\frac{1045}{4}$ | optimality conditions in exact fractions |
| O3 | $d\mathbf u/dR$ and $dV/dR$ at the same states | $(\frac{2424}{22201},-\frac{2680}{22201})$, $\frac{3508}{22201}$; $(0,-\frac{4}{81})$, $\frac{82}{81}$; $(0,\frac{4}{27})$, $\frac{10}{9}$; $(0,0)$, $2$ | difference quotients of the exact plan |
| O4 | $u_0$ reaches its bound at $a=\frac{149}{58}$, $u_1$ at $a=8$. At the first: plan; $d\mathbf u/dR$ from below and from above $R=1$; $dV/dR$ from both sides; $d^2V/dR^2$ from below and above. At the second the plan is $(-1,-1)$ and the multiplier of $u_1$ is zero: $du_1/dR$ from below and above | $(-1,\frac{6}{29})$; $(0,-\frac{8}{87})$, $(\frac{1212}{4321},-\frac{1340}{4321})$; $\frac{877}{841}$; $-\frac{32}{841}$, $-\frac{86376}{125309}$. $0$, $\frac49$ | one-sided difference quotients |
| O5 | Multipliers at $a$ = 3, 5, 10 | folded in Exercise 3 | slope of the cost, and difference quotient in the bound |
| O6 | Corollary 23.1. At $a=3$ with $L=u_1$: $w$ and $dL/dR$. For $N=10$, $P_f=2I$, $x_0=(10,0)$, $L=\sum_k\cos(k)u_k$, four inputs saturated: $dL$ in all 17 entries of $A,B,Q,R,P_f,x_0$ | $(0,-\frac29)$, $-\frac{4}{81}$; error below $10^{-6}$, the largest derivative being 51.5 | Riccati pass against difference quotients of SciPy's box solver |
| O7 | Learning $R=1$ from the start $R=\frac14$ by Gauss-Newton, from states $a$ = 1 to 6; 7 and 7.5; 9 to 12 | from values: 1; 1; 1. From plans: 1; $\frac14$; $\frac14$, with mean squared plan error 0; $\frac{5}{162}$; 0 | exact derivatives, 12 steps |
| O8 | Samples from $\mathcal N(0,1)$, $\alpha=2$, state costs only, no bounds: soft value from $(1,0)$; mean of $q^\ast$ | $\frac{337}{149}+\ln\frac{149}{16}=4.493102550$; the plan of O2 | integral over all plans, and soft Bellman recursion |
| O9 | The same: effective fraction, centered at zero; centered at the plan | 0.464875890; $8\sqrt{91}/149=0.512182122$, also for $\alpha=\frac12,1,4$ with $R=1$ kept | integral over all plans |
| O10 | The second number for $N$ = 1, 2, 3, 5, 10, 20; its limiting factor per step; the factor proved in Corollary 23.2. The limit for $x^+=\frac12x+u$ with $Q=0$, $P_f=R=1$ | 0.831479, 0.512182, 0.279656, 0.0787786, 0.00324817, 5.517e-6; 0.528453712; 0.988033. $\frac{\sqrt{33}}7=0.820652$ | eigenvalues; the recursion of Proposition 23.2, here a Riccati recursion; two Riccati equations for the limiting factor |
| O11 | One step on P1 | folded in Exercise 1 | exact fractions |
| O12 | Effective fraction on $x^+=x+\sin x+u$ | folded in Exercise 5 | integral over all plans |
| O13 | One hypothesis missing: slopes of $-\lvert\theta\rvert$; the two jumps under Theorem 23.2; $J(u,\theta)=u^2(1-\theta u)^2-\theta^2\lvert u\rvert$ on the real line, whose minimizer at $\theta=0$ is 0 | $\pm1$; from 1 to $-1$, from 1 to 0; $V(\theta)\le J(1/\theta,\theta)=-\lvert\theta\rvert$ | exact fractions |
| O14 | Cost 0 or 2 after one step with equal chances, $\alpha=1$, $\gamma=0.9$: soft value by the recursion; by the weights | 0.509597; 0.540170 | direct |
| O15 (room) | At $a=\frac{149}{58}$ with $-0.3\log(1+u_0)$ added to the cost in place of the bound: $d\mathbf u/dR$; the mean of the derivatives with $u_0$ free and with $u_0$ saturated. The same two for $d\mathbf u/da$ | $(0.103335,-0.106518)$; $(0.140245,-0.201034)$. Both $(-0.194631,-0.070843)$ | bisection and difference quotients |
| O16 (room) | $d\mathbf u/dR$ at $a=\frac{149}{58}$ from jaxopt 0.8.5 (`BoxCDQP`); cvxpylayers 1.3.0; qpth 0.0.18 and qpax 0.1.4 (`target_kappa=1e-10`). qpax with its defaults at $a=3$, given the cost $\frac12\mathbf u^\top H\mathbf u+g^\top\mathbf u$ or twice this cost | the value from below; from above; their mean. $(0.0022,-0.0505)$ or $(0.0011,-0.0500)$ instead of $(0,-0.0494)$ | measured in December 2026; not in the script, which would need the four libraries |
| O17 | Three variants of TD-MPC2, namely TD-M(PC)², BMPC and BOOM, on humanoid tasks with hands. Li et al., Table 2 (11 tasks; 2 million steps; 5 seeds, 3 for TD-MPC2): mean of the gains per task; ratio of the mean scores. Chang et al., Table 10 (13 tasks; 1 million steps; 10 seeds): ratio of the printed means; the same from the printed rows | 378, 281, 422 percent; 1.95, 1.43, 2.01; 2.03, 1.74, 1.07; 1.96, 1.77, 1.24 | arithmetic on the printed tables, not a task for the companion |

O7 is the learning demonstration (core): the learner sees the optimal values or the plans of an expert with $R=1$. From 7 and
7.5 its own plans are saturated at the start, so their derivative is zero although the error is not. From 9 to 12 both plans
are saturated and say nothing about $R$, while the values still do.

## Companion

| File | Contents | Tests |
|---|---|---|
| `experiments/python/week23/lookahead.py` (core, 45 lines, NumPy) | `condense`; `solve_box`, which tries all $3^N$ active sets; `plan_rate`, Theorem 23.2 for bounds | tier 1: O1 to O5 |
| `experiments/jax/week23/lookahead_jax.py` (core, 120 lines) | `plan`: interior-point method with 30 fixed iterations, then one exact solve on the active set found, with Corollary 23.1 as `custom_vjp`. The barrier parameter needs a floor ($10^{-12}$), or a slack becomes exactly zero. `lookahead_value`: Theorem 23.1 by `stop_gradient` on the plan; `adjoint_riccati` | tier 2: O2 to O4, O6, O7; with `jax_enable_x64`, agreement with the reference to $10^{-9}$ and of the two adjoints to $10^{-12}$. Test O4 at a distance of $10^{-5}$ in $R$: closer to a switch than a few times the square root of the floor, the method can find the wrong active set |
| `experiments/jax/week23/mppi_jax.py` (room, 30 lines) | `mppi` with the density ratio; `soft_lq_value` | tier 2: O8 and O9, exact to $10^{-12}$, with 200,000 samples to $10^{-2}$ |

JAX and NumPy are in the lock file; no solver library is needed. In a prototype the 12 tests of the first module ran in
0.1 s, and the 14 of the other two in 45 s (134 s on one core), mostly compilation.

## Figures

| Figure | Shows | Axes | Pinned by |
|---|---|---|---|
| 1 (core) | the plan; $dV/dR$, which is continuous; $d\mathbf u/dR$, which jumps at $\frac{149}{58}$ and at 8 and is zero beyond 8 | three panels over $a\in[0,10]$ | O2 to O4 |
| 2 (core) | what the two routes learn from the three sets of states | $R$ against the iteration | O7 |
| 3 (room) | the effective fraction, falling by the factor 0.528 per step | fraction, logarithmic, against $N$ | O10 |

## Exercises

1. (Compute, core) On P1 with $a=1$, that is $x^+=x+u$, one step and terminal cost $P_fx^2$, find the gain $K$ and
   $dK/dP_f$ at $P_f=1$. Then let $\lvert u\rvert\le1$ and $x=4$, and find $du/dP_f$ and $dV/dP_f$.

   <details><summary>Answer (hint: is the input saturated?)</summary>

   $K=P_f/(1+P_f)=\frac12$ and $dK/dP_f=1/(1+P_f)^2=\frac14$. From $x=4$ the input is $-1$, so $du/dP_f=0$, while
   $dV/dP_f=(x+u)^2=9$. The value can still teach $P_f$, the plan cannot (O11).

   </details>

2. (Prove, core) Show that $V$ is concave in every weight that enters the cost linearly. Deduce that Gauss-Newton, fitting
   $R$ to values computed with $R^\ast$ at states whose plans are not all zero, increases to $R^\ast$ after its first step.

   <details><summary>Answer (hint: a minimum of affine functions; then use the tangent as an upper bound)</summary>

   For a fixed plan the cost is affine in the weight, and a minimum of affine functions is concave. For the values $V_i$ from
   several states let $d_i=V_i'(R)=\lvert\mathbf u_i^\ast\rvert^2\ge0$ and $e_i=V_i(R)-V_i(R^\ast)$. The tangent lies above
   $V_i$, so $e_i\ge d_i(R-R^\ast)$, and the step gives $R-\sum_id_ie_i/\sum_id_i^2\le R^\ast$. (If it is not positive, replace
   it by a small positive number.) From $R\le R^\ast$ on, all $e_i\le0$, so the iterates increase to a limit
   $\bar R\le R^\ast$ with $d_ie_i=0$ for all $i$. A plan that is zero for one $R$ has $g=0$ and is zero for every $R$, so some
   $d_i>0$ at $\bar R$. For this $i$, $V_i(\bar R)=V_i(R^\ast)$, and a concave nondecreasing function with positive slope at
   $\bar R$ takes this value again only if $\bar R=R^\ast$.

   </details>

3. (Derive, core) Let $\bar u$ be the bound of all inputs. Show by Theorem 23.1 alone that $dV/d\bar u$ is minus the sum of
   the multipliers, and evaluate it at $a$ = 3, 5 and 10.

   <details><summary>Answer (hint: make the admissible set independent of the bound)</summary>

   Put $\mathbf u=\bar uv$ with $\lvert v_k\rvert\le1$. Then
   $dV/d\bar u=\nabla_{\mathbf u}J(\mathbf u^\ast)^\top\mathbf u^\ast/\bar u$. Free inputs contribute zero, a saturated one
   contributes $-\lambda_i$. The sums are $\frac{25}{18}$, $\frac{47}{6}$ and $\frac{55}{2}$ (O5).

   </details>

4. (Implement, core) At $a=\frac{149}{58}$ compute $d\mathbf u/dR$ by a central difference and by your layer. Which is right?

   <details><summary>Answer (hint: compute the derivative from each side)</summary>

   Neither, since the plan has no derivative there. The central difference gives the mean of the two one-sided values,
   $(0.140245,-0.201034)$, and the layer gives whatever its active set decides. Both agree on $dV/dR$ (O4).

   </details>

5. (Prove, room) For $\tilde p=p$ in Proposition 23.2 show that the effective fraction tends to
   $\exp(-\frac2\alpha(V^\alpha-V^{\alpha/2}))$. Check it on $x^+=x+\sin x+u$ with $u$ uniform on $[-1,1]$, cost $x^2$ for every
   state including the last, $N=3$, $\alpha=\frac12$, start 0.3.

   <details><summary>Answer (hint: the square of a weight is a weight at half the temperature)</summary>

   The limit is $(\mathbb E_pe^{-S/\alpha})^2/\mathbb E_pe^{-2S/\alpha}$, and
   $\mathbb E_pe^{-2S/\alpha}=\exp(-\frac2\alpha V^{\alpha/2})$. Both sides are 0.169854639 (O12). For general laws the limit
   $1/\mathbb E_p[(q^\ast/p)^2]$ is equation (6) of Metelli et al. ([1809.06098](https://arxiv.org/abs/1809.06098)).

   </details>

## Traps

| False or misleading | What is true | Source |
|---|---|---|
| The solution of a strictly convex quadratic program "is subdifferentiable everywhere" in all its data | True for fixed constraints. It can fail when the inequality rows depend on the parameter: see the second jump under Theorem 23.2 | OptNet, [1703.00443](https://arxiv.org/abs/1703.00443), Theorem 1 |
| At an active constraint with multiplier zero the gradients of the values $V_\theta$ and $Q_\theta$ of an MPC "may be defined only up to the subgradients generated by the possible active sets" | Under the assumptions of Proposition 23.1 they are unique. Only the derivative of the plan splits | Gros and Zanon 2020, Section IV-A; Proposition 23.1 |
| A differentiable solver returns the derivative of the plan | Where the active set changes there is in general none, and four libraries return three different answers | O16 |
| A logarithmic barrier in place of the bound, as in an interior-point layer, repairs saturation | The derivative zero becomes one of the order of the barrier parameter. Near a switch the derivative is a weighted mean of the free and the saturated one only for parameters that leave $H$ and the constraint row unchanged, such as the start state, and not for $R$ | O15 |
| A higher temperature makes the samples of MPPI more effective | For a given $R$ the effective fraction does not depend on $\alpha$ (O9). With $\Sigma$ fixed, a higher $\alpha$ raises $R=\frac\alpha2\Sigma^{-1}$, which is another control problem. Chapter 9 says that $\alpha$ does not move the mean in the linear-quadratic case; this holds for a flat reference law | Proposition 23.2, Corollary 23.2 |
| MPPI may drop the density ratio | Then the sampling law is the reference law, and the cost of an input is measured from the previous plan instead of from zero | Proposition 23.2 |

## Reading order

| Source | Sections | What for | Access |
|---|---|---|---|
| 1. Amos et al. 2018, [1810.13400](https://arxiv.org/abs/1810.13400) | 3 and 4 | Corollary 23.1 and bounds; 4.3 on solvers that have not converged | `[in-kb]` |
| 2. Still 2018, [Lectures on Parametric Optimization](https://optimization-online.org/2018/04/6587/) | 4.4 and 6.4 | the theorems behind Proposition 23.1 | free |
| 3. Gros and Zanon 2020, [1904.04152](https://arxiv.org/abs/1904.04152) | IV-A, IV-B | route 1 in use | `[in-kb]` |
| 4. Williams et al. 2018, [1707.02342](https://arxiv.org/abs/1707.02342) | III-A to III-C | MPPI with the density ratio | free |
| 5. TD-MPC, [2203.04955](https://arxiv.org/abs/2203.04955), and TD-MPC2, [2310.16828](https://arxiv.org/abs/2310.16828) | 3 and 4; 3.1 and 3.2 | the planner and the target | `[in-kb]` |
| 6. Chang et al. 2026, [2601.21306](https://arxiv.org/abs/2601.21306) | 4 | search can fail even with a perfect model | free |
| 7. Actor-Critic MPC, [2306.09852](https://arxiv.org/abs/2306.09852) | III-E to III-G | a layer trained by PPO (Chapter 8) | `[in-kb]` |
| 8. BP-MPC, [2312.15521](https://arxiv.org/abs/2312.15521) | III and V | convergence in spite of corners | `[in-kb]` |

Solver versions and licences are in section C3 of the
[dossier](../dossiers/08_mpc_rl_hybrids/agent_index/03_differentiable_mpc.md).

## Your choices

| Decision | Options | Recommended, and why |
|---|---|---|
| What fills the rest of the slot, the lightest one of Part III. As decided in December 2026 (D3 and D4 in `roadmap.md`), unit B2, REINFORCE and SAC in JAX, is written inside Weeks 21 to 23 where a chapter needs it, and a batch of seven missing companions beside Week 16 | (a) six of these seven, moved here: Blackjack prediction with off-policy evaluation (Week 3), learning curves (4), value-loss diagnostics (8), a Stable-Baselines3 baseline (9), impulse and forced response (11), the observability Gramian (12); (b) B2; (c) nothing | (a), as the brief of Week 16 recommends: the items are small, and each completes a chapter that is already published. No companion in the briefs of Weeks 20 to 25 uses a JAX actor, so B2 can wait until the capstone needs one |
| Roadmap, *Core question* | keep "What happens when MPC becomes a differentiable, learned, GPU-friendly policy class?"; or "Through what can a lookahead be trained, and where does each route fail?" | The second: it is what the chapter answers, and nothing here is measured on a GPU |
| Roadmap, *Code* | a small TD-MPC reproduction; a differentiable layer | The layer: its numbers are exact and its tests run in one to two minutes on a CPU. A TD-MPC run would add one curve to a disputed comparison |
| Roadmap, *Extend*: solve-time planning against actor-only inference | keep here; move to Week 28 | Move: Week 28 measures run times |
| Proposition 23.2 | with proof; as a statement | With proof: it is short and ties Chapters 3 and 9 together. Keep only the statement if the chapter grows beyond its size |

## How sure this is

| Statement | Kind of source | Checked by | Not checked |
|---|---|---|---|
| Theorem 23.1 | known as Danskin's theorem ([1966](https://doi.org/10.1137/0114053), not read); proof written for this brief | second derivation; exact difference quotients (O3 to O5), counterexamples (O13), a nonconvex nonlinear lookahead | |
| Theorem 23.2, Corollary 23.1 | published (Still, Theorem 4.4; Amos et al., Sections 3 and 4.2); proofs written for this brief | second derivation; O3, O4; 17 parameter entries against an independent solver (O6); 333 random programs | nonlinear models are only cited |
| Proposition 23.1; BP-MPC, Theorem 2 | published theorems, read in the source | O4; 200 random programs at a switch | their proofs |
| Proposition 23.2 | published in parts (Williams et al., Section III; Joshi et al., [2612.25017](https://arxiv.org/abs/2612.25017), Propositions 2.2 and 2.3); proof written for this brief | second derivation; two routes on a linear and a nonlinear plant (O8, O12); 200 random finite problems | |
| Corollary 23.2 | derived for this brief. Joshi et al., Proposition 5.2, bound an approximation of MPPI's mean squared error from below, also exponentially in the lookahead | second derivation; integrals for $N\le3$, eigenvalues to $N=20$ (O9, O10); 3,000 random plants for the bound | planners that adapt the covariance, as TD-MPC does |
| Learning demonstration (O7) | numerical experiment: one plant, one parameter, exact data, expert inside the model class | exact plans, and the JAX prototype | noise, several parameters, networks |
| Libraries at a switch (O16) | measurement on one machine | two programs | other versions, GPU |
| TD-MPC2 and its variants | conflicting papers, read in the source; BMPC and BOOM only as abstracts | averages recomputed (O17). In Table 10 of Chang et al. seven entries are printed under two methods each, and the printed means of the three variants do not follow from the rows | which side is right, and how much the different numbers of steps matter |
