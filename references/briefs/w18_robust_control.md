# Week 18 brief: robust and H-infinity control

**In one sentence.** H-infinity state feedback is dynamic programming against an adversary who pays for the disturbance:
for every price above a smallest one, value iteration from zero converges to a linear feedback whose worst-case
amplification of disturbances is at most the square root of the price; for every lower price the iteration reaches an
inadmissible matrix after finitely many steps, and no controller that acts before it sees the disturbance has an
amplification below the square root of the smallest price.

The controller minimizes cost, the disturbance maximizes it. Status date 2026-12-24. `roadmap.md` stays the contract; where
the brief suggests a change to it, the section *Your choices* says so.

## Where it sits

Chapter 13 supplies the completed square (Theorem 13.1), the Riccati iterates from zero (Theorem 13.2) and the
discrete-time margins of the linear-quadratic regulator, LQR (Proposition 13.1, part (ii)). Chapter 11 has transfer
functions in continuous time only (Definition 11.2), Chapter 12 has stabilizability and detectability only in words.
[Week 16](w16_nonlinear_economic_mpc.md) has the comparison lemma and storage functions, [Week 24](w24_ssm_world_models.md)
the Kalman filter, the [index page](README.md) the plants P1 and P2. Weeks [20](w20_rl_tuned_mpc.md) and
[27-28](w27-28_capstone_synthesis.md) need the section *One loop*, [elective](electives.md) E-D the H-infinity norm and
Theorem 18.2.

Two remarks. Costs and disturbances are unbounded here, so the value can be infinite: that is why a smallest level
exists, with a discount too (O4). With bounded costs, a discount, and nature choosing transition probabilities separately
for each state and action, the robust Bellman operator is a contraction without a threshold (Iyengar 2005; Nilim and
El Ghaoui 2005); fact 3 of the index page has the discount's other effects. The saddle point needs opposite interests:
with others, or with more players, value iteration and gradient methods can cycle ([electives](electives.md), E-A).

## What to prove

The labels belong to this brief, not to the book. The core has 2,900 words of chapter prose:

| Part of the chapter | Words | Contents |
|---|---|---|
| The question and the game | 500 | Definitions 18.1, 18.2 |
| Dynamic programming | 800 | Lemma 18.1, Theorem 18.1; Lemma 18.2 with its proof folded |
| Two ways to reach the smallest level | 450 | Examples 18.1, 18.2; the scalar formulas |
| Uncertainty in the loop | 300 | Theorem 18.2 |
| One loop | 550 | Definition 18.3, Nyquist, return difference, Proposition 18.1 |
| Learned controllers, what is next | 300 | the critique that `roadmap.md` asks for |
| Marked *room*: only if there is room | extra | Theorem 18.3; robust performance; tubes; Figure 3; Exercise 6 |

### The game (core)

The plant is $x_{k+1}=Ax_k+Bu_k+Ew_k$ with the disturbance $w_k$ and the *disturbance matrix* $E$. Let $Q\succeq0$,
$R\succ0$ and $z_k=(Q^{1/2}x_k,R^{1/2}u_k)$, so that $\lvert z_k\rvert^2=\ell(x_k,u_k)$. Write
$\lvert y\rvert_P^2=y^\top Py$ and $\lVert w\rVert^2=\sum_k\lvert w_k\rvert^2$. The pair $(A,B)$ is *stabilizable* if some
$A-BK$ is Schur (spectral radius below 1); $(A,Q^{1/2})$ is *detectable* if $A\xi=\lambda\xi$, $Q\xi=0$, $\xi\ne0$ imply
$\lvert\lambda\rvert\lt1$.

**Definition 18.1** (the priced game). In each stage the controller moves first: $u_k$ depends on $x_0,\dots,x_k$ and not
on $w_k$. Such a rule is a *causal law*; it may be nonlinear and have memory. Then the disturbance chooses $w_k$, knowing
$u_k$, and pays $\gamma_w^2\lvert w_k\rvert^2$. The payoff is $\sum_k(\ell(x_k,u_k)-\gamma_w^2\lvert w_k\rvert^2)$, for
disturbances of finite norm. A law *has the level* $\gamma_0$ if some constant $c$ gives
$\lVert z\rVert\le c\lvert x_0\rvert+\gamma_0\lVert w\rVert$ for all $x_0$ and $w$. A matrix $P\succeq0$ is *admissible* at
the level $\gamma_w$ if $\Theta_P=\gamma_w^2I-E^\top PE\succ0$.

A law is deterministic, so against it every strategy of the disturbance is one sequence $w$, and a bound for all sequences
covers all strategies.

**Definition 18.2** (H-infinity norm). Let $M$ be Schur, $x_{k+1}=Mx_k+Ew_k$, $z_k=Cx_k$ and
$\Phi(\zeta)=C(\zeta I-M)^{-1}E$. The *amplification* at the frequency $\theta$ is the largest singular value
$\sigma_{\max}(\Phi(e^{i\theta}))$, and the norm $\lVert\Phi\rVert_\infty$ is its maximum over $\theta$. It is the least
$g$ with $\lVert z\rVert\le g\lVert w\rVert$ for $x_0=0$. For the loop $u=-Kx$ write $T_K$ instead of $\Phi$. The
*smallest level* $\gamma_w^\ast$ is the infimum of $\lVert T_K\rVert_\infty$ over all $K$ with $A-BK$ Schur.

<details><summary>Proof that the norm is this least number (try it first: Parseval's identity, then a sinusoid at the worst frequency)</summary>

*At most.* $z$ is the convolution of $w$ with the summable kernel $CM^{k-1}E$, so the Fourier series satisfy
$\hat z(\theta)=\Phi(e^{i\theta})\hat w(\theta)$, and Parseval's identity gives
$\lVert z\rVert\le\lVert\Phi\rVert_\infty\lVert w\rVert$.

*At least.* Let the maximum be at $\zeta_0=e^{i\theta_0}$, with the unit right singular vector $v$, real if
$\zeta_0=\pm1$. Play $w_k=\operatorname{Re}(v\zeta_0^k)$ for $k\lt N$ and zero afterwards. For $k\lt N$ the output is
$\operatorname{Re}(\Phi(\zeta_0)v\zeta_0^k)$ up to a term that decays like $M^k$. As $N\to\infty$, the ratio of the two
sums of squares over $k\lt N$ tends to $\lvert\Phi(\zeta_0)v\rvert^2=\lVert\Phi\rVert_\infty^2$. ∎

From $x_0\ne0$ the response to $x_0$ is added, so $u=-Kx$ has the level $\lVert T_K\rVert_\infty$ in the sense of
Definition 18.1.

</details>

### Lemma 18.1 (core): one stage

Let $P\succeq0$, $h_P(x,u,w)=\ell(x,u)-\gamma_w^2\lvert w\rvert^2+\lvert Ax+Bu+Ew\rvert_P^2$ and
$G=BR^{-1}B^\top-\gamma_w^{-2}EE^\top$.

1. If $P$ is admissible, put $\tilde P=P+PE\Theta_P^{-1}E^\top P$ and
   $K_P=(R+B^\top\tilde PB)^{-1}B^\top\tilde PA$. Then
   $\min_u\max_wh_P=\max_w\min_uh_P=x^\top\mathcal R(P)x$ with $\mathcal R(P)=Q+A^\top\tilde P(A-BK_P)$. The moves are
   $u^\ast=-K_Px$ and $w^\ast=\Theta_P^{-1}E^\top P(Ax+Bu^\ast)$.
2. Both moves come from one vector. With $x^+=Ax+Bu^\ast+Ew^\ast$ they are $Ru^\ast=-B^\top Px^+$ and
   $\gamma_w^2w^\ast=E^\top Px^+$. Also $x^+=(I+GP)^{-1}Ax$ and $\mathcal R(P)=Q+A^\top P(I+GP)^{-1}A$.
3. If $0\preceq P_1\preceq P_2$ and $P_2$ is admissible, then so is $P_1$, and
   $\mathcal R(P_1)\preceq\mathcal R(P_2)$. At a higher level $P$ stays admissible and $\mathcal R(P)$ does not grow.
4. If $\Theta_P$ has a negative eigenvalue, then $\sup_wh_P=\infty$ for all $x$ and $u$.

So $\mathcal R$ is the Bellman operator of the game, with the admissible matrices as its domain; $(I+GP)^{-1}A$ is the
*worst-case loop*.

<details><summary>Proof (try it first: complete the square in w, and Theorem 13.1 does the rest)</summary>

*Part 1.* With $y=Ax+Bu$, completing the square in $w$ gives

$$-\gamma_w^2\lvert w\rvert^2+\lvert y+Ew\rvert_P^2=\lvert y\rvert_{\tilde P}^2-\lvert w-\Theta_P^{-1}E^\top Py\rvert_{\Theta_P}^2 .$$

So the maximum over $w$ is $\ell(x,u)+\lvert Ax+Bu\rvert_{\tilde P}^2$. Since $\tilde P\succeq P\succeq0$, Theorem 13.1 with
$\tilde P$ as cost-to-go matrix gives the minimizer $u^\ast$ and the value. For the other order put $y^\ast=Ax+Bu^\ast$ and
keep $w^\ast$ fixed. The function $h_P(x,\cdot,w^\ast)$ is convex, and half its gradient at $u^\ast$ is

$$Ru^\ast+B^\top P(y^\ast+Ew^\ast)=Ru^\ast+B^\top\tilde Py^\ast=0 ,$$

because $P(y^\ast+Ew^\ast)=\tilde Py^\ast$ and $u^\ast$ minimizes $\ell(x,u)+\lvert Ax+Bu\rvert_{\tilde P}^2$. So $u^\ast$
is a best reply to $w^\ast$, and $\max_w\min_uh_P\ge\min_u\max_wh_P$. The opposite inequality holds for every function.

*Part 2.* The gradient says $Ru^\ast=-B^\top Px^+$. The equation $\Theta_Pw^\ast=E^\top Py^\ast$ is the same as
$\gamma_w^2w^\ast=E^\top Px^+$. Inserted into the dynamics, they give $(I+GP)x^+=Ax$. The same argument with an arbitrary
vector $g$ in place of $Ax$ shows that $(I+GP)x^+=g$ has a solution for every $g$, so $I+GP$ is invertible. The value is

$$x^\top Qx+u^{\ast\top}Ru^\ast-\gamma_w^2\lvert w^\ast\rvert^2+\lvert x^+\rvert_P^2=x^\top Qx+(x^+-Bu^\ast-Ew^\ast)^\top Px^+=x^\top Qx+x^\top A^\top Px^+ .$$

*Part 3.* $\Theta_{P_1}\succeq\Theta_{P_2}\succ0$, and $h_{P_1}\le h_{P_2}$ at every point; a maximum followed by a minimum
keeps the order. A higher level raises $\Theta_P$ and lowers $h_P$.

*Part 4.* Along an eigenvector of $\Theta_P$ with a negative eigenvalue, $h_P$ is a parabola in $w$ that opens upwards. ∎

</details>

### Theorem 18.1 (core): value iteration finds the smallest level

1. *Sufficient.* Let $(A,Q^{1/2})$ be detectable. If $P$ is admissible and $\mathcal R(P)\preceq P$, then $A-BK_P$ is
   Schur, and under $u=-K_Px$, for all $x_0$, $w$ and $N$,
   $\sum_{k\lt N}\lvert z_k\rvert^2+\lvert x_N\rvert_P^2\le\gamma_w^2\sum_{k\lt N}\lvert w_k\rvert^2+\lvert x_0\rvert_P^2$
   (1). So $\lVert T_{K_P}\rVert_\infty\le\gamma_w$.
2. *Necessary for every causal law.* If some causal law has a level $\gamma_0\lt\gamma_w$ with the constant $c$, the
   iterates $P_0=0$, $P_{j+1}=\mathcal R(P_j)$ stay admissible and increase, with $E^\top P_jE\preceq\gamma_0^2I$ and
   $P_j\preceq\frac{c^2\gamma_w^2}{\gamma_w^2-\gamma_0^2}I$. Their limit is a fixed point of $\mathcal R$ and the smallest
   admissible $P$ with $\mathcal R(P)\preceq P$, and $x_0^\top Px_0$ is the value of the game: the least worst payoff of
   any causal law.
3. *Threshold.* Let $(A,B)$ be stabilizable and $(A,Q^{1/2})$ detectable. Then $\gamma_w^\ast$ is finite, and a
   stabilizing gain attains it. For $\gamma_w\gt\gamma_w^\ast$ the iterates converge as in part 2. For
   $0\lt\gamma_w\lt\gamma_w^\ast$ no admissible $P$ has $\mathcal R(P)\preceq P$, and some iterate $P_j$ is not
   admissible. For $\gamma_0\lt\gamma_w^\ast$ no causal law has $\lVert z\rVert\le\gamma_0\lVert w\rVert$ from $x_0=0$.

Inequality (1) is the dissipation inequality of Week 16 with the storage function $x^\top Px$.

| Hypothesis | What fails without it |
|---|---|
| the controller moves first | a controller that sees $w_k$ has the smallest level 1 instead of $\sqrt2$ on the unit plant of Example 18.1 (Exercise 4) |
| $R\succ0$ | with $R=0$ every input is a minimizer at $P_0=0$, and $K_P$ is not defined |
| $(A,Q^{1/2})$ detectable | for $x^+=2x+u+w$ with $Q=0$, $P=0$ is an admissible fixed point, and its gain 0 does not stabilize (O3) |
| $(A,B)$ stabilizable | no gain is stabilizing; for $x^+=\frac65x+w$, $B=0$, $Q=1$ no admissible $P$ solves $P=\mathcal R(P)$, so the iteration fails at every level (O3) |
| $\gamma_0\lt\gamma_w$ strictly | on the unit plant at $\gamma_w=\gamma_w^\ast$ the iterates converge to $P=2$, where $\Theta_P=0$ (O3) |

<details><summary>Proof (try it first: telescope for part 1; for part 2 let the disturbance reply with the matrices in reverse order)</summary>

*Part 1.* Lemma 18.1 with $u=-K_Px$ gives, for all $x$ and $w$,

$$\ell(x,-K_Px)-\gamma_w^2\lvert w\rvert^2+\lvert(A-BK_P)x+Ew\rvert_P^2\le x^\top\mathcal R(P)x\le\lvert x\rvert_P^2 .\qquad(2)$$

Summed along a trajectory, the terms with $P$ telescope, and this is (1). With $x_0=0$ and $N\to\infty$ it says
$\lVert z\rVert\le\gamma_w\lVert w\rVert$. For stability put $w=0$ and let $(A-BK_P)\xi=\lambda\xi$ with $\xi\ne0$ and
$\lvert\lambda\rvert\ge1$. Inequality (2) holds for complex vectors too, so

$$0\le(\lvert\lambda\rvert^2-1)\lvert\xi\rvert_P^2\le-\lvert Q^{1/2}\xi\rvert^2-\lvert R^{1/2}K_P\xi\rvert^2 .$$

Hence $Q\xi=0$ and $K_P\xi=0$, so $A\xi=\lambda\xi$, which detectability forbids. So $A-BK_P$ is Schur.

*Part 2, the reply.* Let $P_0,\dots,P_{j-1}$ be admissible, so that $P_j$ is defined. From a time $k_0$ on, let the
disturbance answer the input that it has just seen by the maximizer over $w$ in Lemma 18.1, using
$P_{j-1},P_{j-2},\dots,P_0$ in turn. At time $k=k_0+i$ this maximum is at least the minimum over all inputs, whatever
$u_k$ is:

$$\ell(x_k,u_k)-\gamma_w^2\lvert w_k\rvert^2+\lvert x_{k+1}\rvert_{P_{j-1-i}}^2\ge\lvert x_k\rvert_{P_{j-i}}^2 .$$

Summed over $i=0,\dots,j-1$ the terms telescope, and $P_0=0$, so

$$\sum_{k_0\le k\lt k_0+j}\big(\ell(x_k,u_k)-\gamma_w^2\lvert w_k\rvert^2\big)\ge\lvert x_{k_0}\rvert_{P_j}^2 .\qquad(3)$$

This is where the order of moves enters.

*Part 2, the bound.* Take $k_0=0$ and $w_k=0$ for $k\ge j$. With $a=c\lvert x_0\rvert$ and $s=\lVert w\rVert$,

$$\lvert x_0\rvert_{P_j}^2\le\lVert z\rVert^2-\gamma_w^2\lVert w\rVert^2\le\max_{s\ge0}\big((a+\gamma_0s)^2-\gamma_w^2s^2\big)=\frac{\gamma_w^2a^2}{\gamma_w^2-\gamma_0^2} .$$

*Part 2, admissible.* Take $x_0=0$. For $w=0$ the level gives $z=0$, so $u_0=0$, because $R\succ0$. Since $u_0$ cannot
depend on $w$, it is zero for every disturbance. Play $w_0=v$, then the reply from $k_0=1$ on, then zero. Now $z_0=0$ and
$x_1=Ev$, and (3) gives

$$\lvert Ev\rvert_{P_j}^2-\gamma_w^2\lvert v\rvert^2\le\lVert z\rVert^2-\gamma_w^2\lVert w\rVert^2\le-(\gamma_w^2-\gamma_0^2)\lVert w\rVert^2\le-(\gamma_w^2-\gamma_0^2)\lvert v\rvert^2 ,$$

that is $E^\top P_jE\preceq\gamma_0^2I$. Also $P_j\succeq0$, because $x^\top\mathcal R(P)x\ge\min_uh_P(x,u,0)\ge0$. So
$P_j$ is admissible, and the induction goes on.

*Part 2, the limit.* $P_0=0\preceq P_1$, and Lemma 18.1, part 3, carries the order forward. For each $x$ the numbers
$x^\top P_jx$ increase and are bounded. So they converge, and with them all entries of $P_j$. The limit $P$ satisfies
$E^\top PE\preceq\gamma_0^2I$, so it is admissible, $\mathcal R$ is continuous there, and $P=\mathcal R(P)$. If $\hat P$
is admissible with $\mathcal R(\hat P)\preceq\hat P$, then $P_j\preceq\hat P$ for all $j$ by induction, and
$P\preceq\hat P$. This is the comparison lemma of Week 16.

*Part 2, the value.* By (3) with $k_0=0$ and $w_k=0$ for $k\ge j$, every causal law has a worst payoff of at least
$\lvert x_0\rvert_{P_j}^2$, for every $j$. By (1), which needs no detectability, $u=-K_Px$ has a worst payoff of at most
$\lvert x_0\rvert_P^2$.

*Part 3, above and below.* A stabilizing gain exists, so $\gamma_w^\ast\lt\infty$. If $\gamma_w\gt\gamma_w^\ast$, some
stabilizing $K$ has $\lVert T_K\rVert_\infty\lt\gamma_w$, and its law has this level, so part 2 applies. Now let
$0\lt\gamma_w\lt\gamma_w^\ast$. An admissible $P$ with $\mathcal R(P)\preceq P$ would give, by part 1, a stabilizing gain
with a norm of at most $\gamma_w$, which does not exist. Suppose that all iterates were admissible. They increase, and (2)
for $P_j$ has the middle term $\lvert x\rvert_{P_{j+1}}^2$. These are the hypotheses of Lemma 18.2 with
$\gamma_j=\gamma_w$. It returns a stabilizing gain with a norm of at most $\gamma_w$, which does not exist.

*Part 3, attained.* Let levels $\gamma_j$ decrease strictly to $\gamma_w^\ast$, and let $P_{(j)}$ be the limit in part 2
at the level $\gamma_j$. By Lemma 18.1, part 3, $P_{(j+1)}$ is admissible at the level $\gamma_j$, and
$\mathcal R(P)\preceq P$ holds for it there. So $P_{(j)}\preceq P_{(j+1)}$, because $P_{(j)}$ is the smallest such matrix.
Now (2) for $P_{(j)}$, with $\lvert x\rvert_{P_{(j)}}^2\le\lvert x\rvert_{P_{(j+1)}}^2$ on the right, satisfies the
hypotheses of Lemma 18.2, which returns a stabilizing gain with a norm of at most $\gamma_w^\ast$.

*Part 3, no causal law.* Let a causal law have $\lVert z\rVert\le\gamma_0\lVert w\rVert$ from $x_0=0$ with
$\gamma_0\lt\gamma_w^\ast$. Choose a level $\gamma_w$ between the two. The steps *reply* and *admissible* use nothing else
about the law, so all iterates at this level are admissible, which was just excluded. ∎

</details>

### Lemma 18.2 (core, proof folded in the chapter): limits of dissipation inequalities

Let $(A,B)$ be stabilizable, $(A,Q^{1/2})$ detectable, $0\preceq P_0\preceq P_1\preceq\dots$ and $\gamma_j\to\bar\gamma$.
If gains $K_j$ satisfy, for all $x$ and $w$,
$\ell(x,-K_jx)-\gamma_j^2\lvert w\rvert^2+\lvert(A-BK_j)x+Ew\rvert_{P_j}^2\le\lvert x\rvert_{P_{j+1}}^2$, then some
stabilizing $K$ has $\lVert T_K\rVert_\infty\le\bar\gamma$. The $P_j$ may be unbounded.

In the chapter assume (C): $\operatorname{im}B\subseteq\operatorname{im}E$ and $(A,E)$ controllable. All examples satisfy
it; then the $P_j$ are bounded and step 5 takes two lines.

<details><summary>Proof (try it first: look at the subspace on which the quadratic forms stay bounded)</summary>

Write $\Lambda_j(x)=\lvert x\rvert_{P_j}^2$.

1. *A good subspace.* Let $\mathcal V$ be the set of all $x$ with $\sup_j\Lambda_j(x)\lt\infty$. Each $\Lambda_j^{1/2}$ is
   a seminorm, so $\mathcal V$ is a linear subspace. It contains $\operatorname{im}E$, because the hypothesis at $x=0$
   says $\Lambda_j(Ew)\le\gamma_j^2\lvert w\rvert^2$. On $\mathcal V$ the $\Lambda_j$ increase to a quadratic form
   $\Lambda\ge0$.
2. *A limit gain.* For $x\in\mathcal V$ the hypothesis with $w=0$ gives
   $\lvert R^{1/2}K_jx\rvert^2\le\Lambda_{j+1}(x)\le\Lambda(x)$. So the $K_j$, restricted to $\mathcal V$, are bounded,
   and a subsequence converges to a linear map $K_\infty$ on $\mathcal V$.
3. *The limit inequality.* Fix $i$. For $j\ge i$ replace $\Lambda_j$ on the left by the smaller $\Lambda_i$ and
   $\Lambda_{j+1}$ on the right by the larger $\Lambda$, and let $j\to\infty$ along the subsequence. For $x\in\mathcal V$
   and all $w$ this gives $\ell(x,-K_\infty x)-\bar\gamma^2\lvert w\rvert^2+\Lambda_i(Ax-BK_\infty x+Ew)\le\Lambda(x)$.
   The right side does not depend on $i$. So $Ax-BK_\infty x+Ew$ lies in $\mathcal V$, and the inequality holds with
   $\Lambda$ in place of $\Lambda_i$.
4. *Stable on* $\mathcal V$. The eigenvector argument of Theorem 18.1, part 1, shows that $A-BK_\infty$ is Schur on
   $\mathcal V$.
5. *The whole space.* Under (C), $\mathcal V$ contains $\operatorname{im}E$ and therefore $\operatorname{im}B$. It is
   invariant under $A-BK_\infty$, hence under $A$, and controllability of $(A,E)$ makes it the whole space; take
   $K=K_\infty$. In general choose coordinates $x=(\xi,\eta)$ in which $\mathcal V$ is the set $\eta=0$. Invariance says
   $A_{21}=B_2K_\infty$. So for $K=(K_\infty,K_2)$ the matrix $A-BK$ is block triangular, and its diagonal blocks are
   $A-BK_\infty$ on $\mathcal V$ and $A_{22}-B_2K_2$. It remains to stabilize $(A_{22},B_2)$. Let $A-BF$ be Schur and run
   $x_{k+1}=(A-BF)x_k$ from $\xi_0=0$. The second block is $\eta_{k+1}=A_{22}\eta_k+B_2v_k$ with $v_k=K_\infty\xi_k-Fx_k$,
   and $\sum_k(\lvert\eta_k\rvert^2+\lvert v_k\rvert^2)\le c^2\lvert\eta_0\rvert^2$. This is a causal law of finite cost,
   so Theorem 18.1, parts 2 and 1, for this pair with $E=0$ and unit weights, returns a stabilizing $K_2$. (These two
   parts do not use the lemma.)
6. *The norm.* From $x_0=0$ the state stays in $\mathcal V$. The limit inequality, summed along the trajectory, says
   $\sum_{k\lt N}\lvert z_k\rvert^2\le\bar\gamma^2\sum_{k\lt N}\lvert w_k\rvert^2$. ∎

Detectability is needed: for $x^+=2x+u+w$ with $Q=0$ the choice $P_j=0$, $K_j=0$ satisfies the inequality at every level,
but every stabilizing gain has a norm of at least 2 (the scalar formulas below, with $q\to0$).

</details>

### Two examples (core)

**Example 18.1.** The *unit plant* is P1 with $a=1$ and a disturbance: $x^+=x+u+w$, $\ell=x^2+u^2$. At the squared level
$\gamma_w^2=21/5$ the worst disturbance is $w=\frac5{28}x$; the loop has the multiplier $1/4$, and $3/7$ under this
disturbance.

| Squared level | $K$ | $P$ | $\lVert T_K\rVert_\infty$ | Cost from $x_0=1$, no disturbance | *Stable gain factors:* the $\beta$ around 1 for which $u=-\beta Kx$ is stable |
|---|---|---|---|---|---|
| no limit (LQR) | 0.618034 | 1.618034 | 1.902113 | 1.618034 | 0 to 3.236068 |
| 21/5 | 3/4 | 7/4 | 5/3 | 5/3 | 0 to 8/3 |
| 2, the smallest | 1 | 2 | $\sqrt2$ | 2 | 0 to 2 |

A lower level needs a larger gain, which costs more without a disturbance and tolerates a smaller increase of the gain. So
the chapter must say against what a controller is robust. At the smallest level the iterates tend to $P=2$ with
$\Theta_P=0$, and the payoff is no longer strictly concave in $w$: *loss of concavity*.

**Example 18.2.** The *fold plant* is $x^+=\frac12x+u+w$ with $\ell=x^2+8u^2$. At its smallest squared level $8/3$ it has
$P=2$, $K=1/4$, and $\Theta_P=2/3$ is still positive. But the worst-case loop has the multiplier 1: two solutions of
$P=\mathcal R(P)$ meet there (fact 1 of the index page), and below this level none is admissible.

For $x^+=ax+bu+ew$ with weights $q,r\gt0$ and $b,e\ne0$, the norm is
$\lVert T_K\rVert_\infty=\lvert e\rvert\sqrt{q+rK^2}/(1-\lvert a-bK\rvert)$. At the smallest level:

| | Loss of concavity | Fold |
|---|---|---|
| Condition | $qb^2/r\ge\lvert a\rvert(1-\lvert a\rvert)$ | $qb^2/r\lt\lvert a\rvert(1-\lvert a\rvert)$ |
| Squared level | $e^2(q+a^2r/b^2)$ | $e^2/(b^2/r+(1-\lvert a\rvert)^2/q)$ |
| $K$ | $a/b$ | $\operatorname{sign}(a)bq/(r(1-\lvert a\rvert))$ |
| $P$ | $q+a^2r/b^2$ | $q/(1-\lvert a\rvert)$ |
| Amplification over frequency | constant | one peak |

<details><summary>Proof (try it first: use the closed-loop multiplier as the variable)</summary>

The transfer matrix is $e(\sqrt q,-\sqrt rK)^\top/(\zeta-m)$ with $m=a-bK$, which gives the norm. Replacing $x_k$ by
$(-1)^kx_k$ changes the sign of $a$, so let $a\ge0$. Put $\rho=r/b^2$. We minimize
$f(m)=\sqrt{q+\rho(a-m)^2}/(1-\lvert m\rvert)$. For $m\lt0$ the numerator is larger and the denominator smaller than at
$m=0$, so the minimum lies in $[0,1)$. There the derivative of $\log f$ has the sign of $q-\rho(a-m)(1-a)$. If $a\ge1$,
this is positive. If $a\lt1$, it increases with $m$, and at $m=0$ it is $\rho(qb^2/r-a(1-a))$. So in the first column the
minimum is at $m=0$. In the second it is where $\rho(a-m)=q/(1-a)$, and inserting this gives the squared level and $K$.

For $P$ use $\mathcal R(P)=q+a^2P/(1+GP)$ with $G=b^2/r-e^2/\gamma_w^2$ (fact 1 of the index page). In
the first column $1+GP=P/\rho$ at $P=q+a^2\rho$, so $P$ solves the fixed-point equation, and $\Theta_P=0$. In the second
column the worst-case multiplier is $a/(1+GP)=1$, and $P=q+aP$. ∎

</details>

### Theorem 18.2 (core): uncertainty in the loop

Let the plant's own signals generate the disturbance, $w_k=\Delta_k(z_0,\dots,z_k)$, possibly nonlinear and varying in
time, with $\delta,\kappa\ge0$ and $\sum_{k\lt N}\lvert w_k\rvert^2\le\delta^2\sum_{k\lt N}\lvert z_k\rvert^2+\kappa$ for
all $N$.

1. Let $(A,Q^{1/2})$ be detectable, $P$ admissible with $\mathcal R(P)\preceq P$, and $u=-K_Px$. If $\delta\gamma_w\lt1$,
   then $\lVert z\rVert^2\le(\lvert x_0\rvert_P^2+\gamma_w^2\kappa)/(1-\delta^2\gamma_w^2)$ and $x_k\to0$.
2. For every stabilizing $K$ with $\lVert T_K\rVert_\infty\gt0$ some stable linear $\Delta$ with the norm
   $1/\lVert T_K\rVert_\infty$ gives the loop an eigenvalue on the unit circle.

So some linear controller tolerates every uncertainty with $\delta\lt1/\gamma_w^\ast$, and none tolerates all with
$\delta=1/\gamma_w^\ast$. Hence equality in part 1 is not enough (fold plant at its smallest level). The theorem covers
only uncertainty that reads this $z$ and enters through this $E$. It may depend on $u_k$, because the controller moves
first.

<details><summary>Proof (try it first: insert the bound into (1); for part 2 build a Δ that returns the worst sinusoid)</summary>

*Part 1.* The loop can be computed forwards, because $z_k$ contains only $x_k$ and $u_k$. Inequality (1) and the bound on
$w$ give

$$\sum_{k\lt N}\lvert z_k\rvert^2\le\lvert x_0\rvert_P^2+\gamma_w^2\kappa+\delta^2\gamma_w^2\sum_{k\lt N}\lvert z_k\rvert^2 .$$

The sums are finite, so the last term can be moved to the left; let $N\to\infty$. Then $w$ has a finite norm, and
$x_{k+1}=(A-BK_P)x_k+Ew_k$ with a Schur matrix tends to zero. For any stabilizing $K$ with
$\delta\lVert T_K\rVert_\infty\lt1$ use the level of its law on each horizon instead of (1):
$\lVert z\rVert\le c\lvert x_0\rvert+\lVert T_K\rVert_\infty(\delta\lVert z\rVert+\sqrt\kappa)$. By Theorem 18.1, part 3,
some $K$ has $\lVert T_K\rVert_\infty=\gamma_w^\ast$.

*Part 2.* Let $\sigma=\lVert T_K\rVert_\infty$ be reached at $\zeta_0$, that is $T_K(\zeta_0)v=\sigma y$ with unit vectors
$v$ and $y$. If $\zeta_0=\pm1$, all this is real, and the constant matrix $\Delta=\sigma^{-1}vy^\top$ serves. Otherwise
take the functions $\pm(1-a\zeta)/(\zeta-a)$ with $\lvert a\rvert\lt1$. They are stable and have modulus 1 on the unit
circle. Their value at $\zeta_0$ is never real, and it moves from $\pm1$ to $\mp1$ as $a$ runs through $(-1,1)$. So,
together with the constants $\pm1$, they take every value of modulus 1 at $\zeta_0$. Choose $\alpha_i$ and $\beta_i$ among
them with $\alpha_i(\zeta_0)=v_i/\lvert v_i\rvert$ and $\beta_i(\zeta_0)=\bar y_i/\lvert y_i\rvert$ (any choice if the
entry is zero), and put $\Delta(\zeta)=\sigma^{-1}f(\zeta)g(\zeta)^\top$ with $f_i=\lvert v_i\rvert\alpha_i$ and
$g_i=\lvert y_i\rvert\beta_i$. On the circle $f$ and $g$ are unit vectors, so $\Delta$ has the norm $1/\sigma$. At
$\zeta_0$ we have $f=v$ and $g^\top y=1$, hence $\Delta(\zeta_0)T_K(\zeta_0)v=v$, and the loop has a solution proportional
to $\zeta_0^k$. ∎

A linear controller with memory changes only the transfer matrix in part 2, and by Theorem 18.1, part 3, its norm is at
least $\gamma_w^\ast$.

</details>

### One loop (core)

**Definition 18.3.** For a loop with one input, and with $L$ strictly proper:

| Name | Symbol | Meaning |
|---|---|---|
| loop transfer function | $L$ | $K(\zeta I-A)^{-1}B$ for $u=-Kx$; $HC$ for a plant $y=Hu$ with the controller $u=-Cy$ |
| return difference | $1+L$ | $\lvert1+L\rvert$ is the distance of $L$ from $-1$ |
| sensitivity, complementary sensitivity | $S$, $T$ | $1/(1+L)$, $L/(1+L)$ |
| phase margin | | the smallest angle $\vartheta$ for which $e^{i\vartheta}L$ or $e^{-i\vartheta}L$ in place of $L$ gives a loop that is not stable |

**Nyquist criterion.** Let plant and controller together have $n_+$ eigenvalues outside the unit circle and none on it. The
closed loop is Schur if and only if the curve $L(e^{i\theta})$, $0\le\theta\le2\pi$, avoids $-1$ and winds $n_+$ times
counterclockwise around it. (In continuous time: $L(i\omega)$ for $\omega$ from $-\infty$ to $\infty$, and eigenvalues with
positive real part.)

**Return difference of LQR.** For an LQR solution $P$, $K$ with one input, on the unit circle and away from eigenvalues of
$A$, $(R+B^\top PB)\lvert1+L(\zeta)\rvert^2=R+\lvert Q^{1/2}(\zeta I-A)^{-1}B\rvert^2$. So the curve stays outside the
disk of radius $\alpha=(1+B^\top PB/R)^{-1/2}$ around $-1$, which is Proposition 13.1, part (ii), as a picture.

<details><summary>Proofs (try them first: 1+L is a quotient of two characteristic polynomials; put u = 1 into the completed square)</summary>

*Nyquist.* $1+L=\chi_c/\chi_o$, the characteristic polynomial of the closed loop over that of plant and controller; for
$u=-Kx$ this is $\det(\zeta I-A+BK)=\det(\zeta I-A)(1+K(\zeta I-A)^{-1}B)$. Both have the same degree $n$. If $\chi_c$ has
$n_c$ roots outside the circle and none on it, then $\chi_c(e^{i\theta})$ winds $n-n_c$ times around zero, and $\chi_o$
winds $n-n_+$ times. So $L$ winds $n_+-n_c$ times around $-1$, which is $n_+$ exactly when $n_c=0$. A root of $\chi_c$ on
the circle is a point where $L=-1$. In continuous time the argument of $i\omega-p$ grows by $\pi$ or $-\pi$, depending on
the side of $p$, with the same result.

*Return difference.* At the fixed point the completed square of Theorem 13.1 reads
$\ell(x,u)+\lvert Ax+Bu\rvert_P^2=\lvert x\rvert_P^2+(R+B^\top PB)\lvert u+Kx\rvert^2$, also for complex vectors. Put
$u=1$ and $x=(\zeta I-A)^{-1}B$. Then $Ax+B=\zeta x$, so the two terms with $P$ cancel, and $u+Kx=1+L(\zeta)$. ∎

</details>

The three controllers that `roadmap.md` asks for, on $x^+=2x+u$, with $\varphi=(1+\sqrt5)/2$; LQG is the LQR gain on the
Kalman prediction (Theorem 24.1) for unit noises:

| Controller | $L$ | Stable gain factors | Phase margin | Distance of $L$ from $-1$ | $\lVert T\rVert_\infty$ | Turns around $-1$ |
|---|---|---|---|---|---|---|
| LQR, $K=\varphi$ | $\varphi/(\zeta-2)$ | 0.618 to 1.854 | 29.8° | 0.461 | 2.618 | 1 |
| LQG | $\varphi^2/((\zeta-2)(\zeta-2+2\varphi))$ | 0.854 to 1.326 | 10.3° | 0.171 | 6.854 | 2, since this controller is itself unstable |
| smallest level, $K=2$ | $2/(\zeta-2)$ | 0.5 to 1.5 | 29.0° | 0.333 | 2 | 1 |

LQG has the smallest margins and the largest norm. LQR tolerates a larger increase of the gain than $K=2$ does, and a
smaller loss.

**Proposition 18.1** (robust stability, continuous time). Let $H$ and $C$ be rational and proper, $L=HC$ strictly proper,
and the loop $y=H(u+d)$, $u=-Cy$ stable for $d=0$; let $W_2$ be rational, proper and stable. With $d=\Delta W_2u$ the loop
is stable for every rational, proper, stable $\Delta$ with $\lVert\Delta\rVert_\infty\le1$ if and only if
$\lVert W_2T\rVert_\infty\lt1$. Otherwise $\pm1$ or some $\pm(s-a)/(s+a)$, $a\gt0$, destabilizes it.

*Stable* means that every mode of plant, controller, $W_2$ and $\Delta$ decays; the norm is the maximum on the imaginary
axis; coefficients are real. An unstable $\Delta$ destabilizes the loop however small its norm is. The textbook form
perturbs the plant to $(1+\Delta W_2)H$ and excludes every $\Delta$ that cancels an unstable pole of $H$. Then "only if"
fails at equality: $H=1/s$, $C=W_2=1$ has the norm 1, and no remaining $\Delta$ destabilizes it (O11).

<details><summary>Proof (try it first: write the loop as Δ in feedback with one stable system)</summary>

From $y=H(u+d)$ and $u=-Cy$ follows $u=-Td$. So the loop is the stable system $d\mapsto W_2u=-W_2Td$ in feedback with the
stable $\Delta$. It is unstable exactly when $1+\Delta W_2T$ has a zero with $\operatorname{Re}s\ge0$.

*If.* $\Delta W_2T$ is analytic there, and by the maximum modulus principle its modulus is at most
$\lVert\Delta\rVert_\infty\lVert W_2T\rVert_\infty\lt1$.

*Only if.* Let $\lVert W_2T\rVert_\infty\ge1$. On the axis $\lvert W_2T\rvert$ is continuous and tends to zero, so
$W_2T(i\omega_0)=e^{i\vartheta}$ for some $\omega_0\ge0$. We need $\Delta(i\omega_0)=-e^{-i\vartheta}$. If this number is
real, take $\Delta=\pm1$; this covers $\omega_0=0$. Otherwise $(i\omega_0-a)/(i\omega_0+a)$ has modulus 1 and the argument
$\pi-2\arctan(\omega_0/a)$, which takes every value in $(0,\pi)$ for $a\gt0$. With the sign, every value of modulus 1 that
is not real is reached.

*Unstable* $\Delta$. If $\lvert\Delta W_2T\rvert\lt1$ on the axis, $1+\Delta W_2T$ does not wind around zero. So it has as
many zeros as poles with positive real part, and the poles are those of $\Delta$. A pole that $W_2T$ cancels remains a
mode of the loop.

*The counterexample.* With $H=1/s$ and $C=W_2=1$ the perturbed loop is unstable only if $s+1+\Delta(s)=0$ for some
$\operatorname{Re}s\ge0$. For $s\ne0$ there, $\lvert s+1\rvert\gt1\ge\lvert\Delta(s)\rvert$. At $s=0$ the equation is
$\Delta(0)=-1$, and then $1+\Delta$ cancels the pole of $H$, which the textbook form excludes. ∎

The proof works in discrete time with $\pm(1-a\zeta)/(\zeta-a)$, $\lvert a\rvert\lt1$.

</details>

### Learned controllers (core)

A low cost on the training plant does not mean a small amplification: in Example 18.1 the cheapest gain has the largest
norm. For a linear gain $K$ a frequency sweep computes the norm up to its grid, and one $P\succeq0$ with
$\ell(x,-Kx)-\gamma_w^2\lvert w\rvert^2+\lvert(A-BK)x+Ew\rvert_P^2\le\lvert x\rvert_P^2$ for all $x$ and $w$ certifies the
level $\gamma_w$. Training against an adversary is no such certificate. In Example 3.2 of Zhang, Hu and Başar (2020) the
first gain has the norm 1.908 at the level 1.44, so the adversary, the inner loop of the training, has no best reply (O13).

### Theorem 18.3 (only if there is room): two ways to reach the smallest level

For matrices the same two cases occur. Either two solutions meet, and the amplification reaches the level at finitely many
frequencies, or concavity is lost, and the amplification is the same at every frequency, as on P2 with $E=I$ (O5).

<details><summary>Statement and proof (try it first: write the gap between level and amplification as a quotient of determinants)</summary>

Let $(A,B)$ be stabilizable, $(A,Q^{1/2})$ detectable, $\gamma_w^\ast\gt0$, and let the fixed points of Theorem 18.1 stay
bounded as $\gamma_w$ falls to $\gamma_w^\ast$; (C) is sufficient. Then they increase to a matrix $P^\ast$, their gains
have a limit point $K^\ast$ with $\lVert T_{K^\ast}\rVert_\infty=\gamma_w^\ast$, and exactly one of two things happens.

1. *Fold:* $\Theta_{P^\ast}\succ0$. Then $P^\ast$ is an admissible fixed point, its worst-case loop has spectral radius 1,
   and the amplification reaches $\gamma_w^\ast$ at no more points of the unit circle than the plant has states.
2. *Loss of concavity:* $\Theta_{P^\ast}$ is singular. Then no admissible $P$ has $\mathcal R(P)\preceq P$ at this level,
   and the amplification is $\gamma_w^\ast$ at every frequency, as on P2 with $E=I$ (O5).

*Proof.* *Step 1: above* $\gamma_w^\ast$ *the worst-case loop is Schur.* Let $P$ be the fixed point at $\gamma_w$, and
$P'$ with gain $K'$ the one at a level $\gamma'$ between $\gamma_w^\ast$ and $\gamma_w$. As in the proof of Theorem 18.1,
$P\preceq P'$. Follow the worst case $x_{k+1}=(I+GP)^{-1}Ax_k$ with the moves $u_k$, $w_k$ of Lemma 18.1. Keep the $w_k$
and vary the inputs in $J(v)=\sum_{k\lt N}(\ell(y_k,v_k)-\gamma_w^2\lvert w_k\rvert^2)+\lvert y_N\rvert_P^2$, where
$y_{k+1}=Ay_k+Bv_k+Ew_k$, $y_0=x_0$. $J$ is convex. It is stationary at $v=u$, because $p_k=Px_k$ satisfies
$Ru_k+B^\top p_{k+1}=0$ and $p_k=Qx_k+A^\top p_{k+1}$. So its minimum is $J(u)=\lvert x_0\rvert_P^2$. Compare with
$v_k=-K'y_k$, using (1) for $P'$ at the level $\gamma'$:

$$\lvert x_0\rvert_P^2\le J(v)\le\lvert x_0\rvert_{P'}^2-(\gamma_w^2-\gamma'^2)\sum_{k\lt N}\lvert w_k\rvert^2 .$$

So $\sum_k\lvert w_k\rvert^2$ is finite, and then so is $\sum_k\ell(x_k,u_k)$. If $(I+GP)^{-1}A\xi=\lambda\xi$ with
$\lvert\lambda\rvert\ge1$ and $\xi\ne0$, the trajectories from the real and imaginary parts of $\xi$ have finite sums. Hence
$Q\xi=0$, and both moves vanish at $\xi$, so $A\xi=\lambda\xi$, against detectability.

*Step 2: a factorization.* At a fixed point (2) is an equality once $-\lvert w-Wx\rvert_{\Theta_P}^2$ is added on the
right, with the gain $W$ of the worst disturbance. Let $M=A-BK_P$, $\lvert\zeta\rvert=1$, $w=v$ and
$x=(\zeta I-M)^{-1}Ev$. Then $Mx+Ew=\zeta x$, the terms with $P$ cancel, and with $X(\zeta)=I-W(\zeta I-M)^{-1}E$ what
remains is

$$\gamma_w^2I-T_{K_P}^{\mathsf H}T_{K_P}=X^{\mathsf H}\Theta_PX,\qquad\det X(\zeta)=\frac{\det(\zeta I-(I+GP)^{-1}A)}{\det(\zeta I-M)} ,$$

where ${}^{\mathsf H}$ is the conjugate transpose; note $M+EW=(I+GP)^{-1}A$.

*Step 3: the limit.* The fixed points increase and are bounded, so they converge. By the proof of Lemma 18.2 with
$\mathcal V=\mathbb R^n$ every limit point of their gains is stabilizing with a norm of at most $\gamma_w^\ast$, hence
equal to it.

*Fold.* If $\Theta_{P^\ast}\succ0$, everything is continuous at $P^\ast$. It is an admissible fixed point, and by step 1
its worst-case loop has a spectral radius of at most 1. By step 2 the amplification equals $\gamma_w^\ast$ exactly at the
eigenvalues of this loop on the unit circle. There must be one, since the norm is $\gamma_w^\ast$, and there are at most
$n$, the number of states.

*Loss of concavity.* If $\hat P$ were admissible with $\mathcal R(\hat P)\preceq\hat P$ at $\gamma_w^\ast$, the same would
hold at every higher level. Then $P^\ast\preceq\hat P$ and $\Theta_{P^\ast}\succeq\Theta_{\hat P}\succ0$, a contradiction.
For the amplification take determinants in step 2. By step 1 the numerator of $\lvert\det X\rvert^2$ is at most $4^n$, and
the denominator stays away from zero along the subsequence. Since $\det\Theta_P\to0$, the matrix
$\gamma_w^{\ast2}I-T_{K^\ast}^{\mathsf H}T_{K^\ast}$ is singular on the whole circle. It is also positive semidefinite, so
$\sigma_{\max}=\gamma_w^\ast$ everywhere. ∎

*Library solvers.* They return the solution whose worst-case loop is Schur, and there is only one: for two of them,
$P_1-P_2=A_1^\top(P_1-P_2)A_2$ with the worst-case loops $A_1$, $A_2$, and iterating this gives zero. By step 1 it is the
limit of value iteration at every level above $\gamma_w^\ast$.

</details>

### To state without proof

| | Statement | Source |
|---|---|---|
| core | Discrete time: a linear controller that sees only measurements reaches a norm below $\gamma_w$ exactly if two Riccati equations have suitable solutions, provided that two parts of the plant have no invariant zeros on the unit circle. State feedback and a controller that sees $w_k$ are special cases. Allowing "more general, possibly even non-linear, causal feedbacks" does not lower the norm | Stoorvogel, Saberi and Chen (SSC, 1992), Theorem 2.1 and Remark (ii) |
| core | The second of these equations belongs to a filter, and a condition couples it to the first. Week 24 has the filter | Doyle, Glover, Khargonekar and Francis (DGKF, 1989), in continuous time |
| margin note | With $k=100$ and $T=0.025$ the step responses of $k/(s+1)$ and $k/((s+1)(sT+1)^2)$ differ by less than 5 percent of the final value, but with unit feedback only the first plant is stable (O18). The ν-gap metric compares plants by their closed loops: a controller also stabilizes every plant whose distance from the design plant is below the *generalized stability margin* of the design | Åström and Murray, 2nd edition, Example 13.2 and, in Section 13.4, Theorem 13.1 |
| room | *Robust performance:* for every $\Delta$ of Proposition 18.1 the loop is stable and its sensitivity $S_\Delta=S/(1+\Delta W_2T)$ satisfies $\lVert W_1S_\Delta\rVert_\infty\lt1$, with a proper stable weight $W_1$, if and only if the maximum over frequency of $\lvert W_1S\rvert+\lvert W_2T\rvert$ is below 1 | Doyle, Francis and Tannenbaum (DFT, 1992), Section 4.3, Theorem 2, for the smaller class of $\Delta$ in their Section 4.1 |
| room | *Tubes,* half a page. A level bounds sums of squares, not single steps, so constraints need a set. If $\lvert w_k\rvert\le\bar w$, the error between plant and nominal plan obeys $e^+=(A-BK)e+Ew$, and the plan runs with constraints tightened by a set that $e$ cannot leave (O16) | Rawlings, Mayne and Diehl, 2nd edition, Section 3.5.2 |

## Numbers the companion must reproduce

`python references/briefs/oracles/w18_robust_control.py` recomputes every row in 15 to 40 seconds. *Level* means the squared
level $\gamma_w^2$ here.

| Label | Quantity and setting | Value | How obtained |
|---|---|---|---|
| O1 | Unit plant at 21/5: $P$, $K$, worst $w/x$; the loop without and with it; slope of $\mathcal R$ at $P$; payoff from $x_0=1$. The same at 10 | 7/4, 3/4, 5/28; 1/4, 3/7; 9/49; 7/4. At 10 folded in Exercise 1 | exact fractions; value iteration; 500 other disturbances earn less |
| O2 | Example 18.1: norm, cost, stable gain factors | table there; at 10 folded in Exercise 1 | frequency sweep; simulation; bisection |
| O3 | First inadmissible iterate: unit plant at 1.99, 1.9, 1.5, 1; fold plant at 2.66, 2.6, 2.5, 2. Unit plant at 2. The two plants of the hypothesis table | 5, 3, 2, 1; 69, 19, 11, 4. None in 40 iterates, limit 2. $P=0$ is fixed, with the gain 0, and every stabilizing gain has a norm of at least 2; failure at 10, 100, and so on to $10^{12}$ | exact fractions; search |
| O4 | Smallest level: unit plant; $x^+=2x+u+w$; fold plant; P2 with $E=I$; P2 with $E=B$. Unit plant with the discount $\gamma=9/10$: multiplying the signals of stage $k$ by $\gamma^{k/2}$ gives the game without a discount for $\sqrt\gamma A$, $\sqrt\gamma B$, $\sqrt\gamma E$ | 2; 5; 8/3; 5.0426496698; 4.7150940659. 9/5 | bisection as in *Companion*; direct search over all gains, without a Riccati equation; for the discount also value iteration from the definition |
| O5 | P2 with $E=I$, for LQR, at 9 and at the smallest level: $K$; range of the amplification. At 9: $P_{11}$, $P_{12}$, $P_{22}$. At the smallest level: eigenvalues of the loop | (0.434483, 1.028466), 1.328249 to 2.785106; (0.532795, 1.168392), 1.654937 to 2.491598; (0.669485, 1.334742), 2.245584 everywhere. 2.738809, 1.402200, 2.869492. 0 and 0.330515 | value iteration; search; sweep |
| O6 | P2 with $E=B$ at 9: LQR problem with the same $P$; factor between the two gains; norm | input weight 9/8; 9/8; 2.383879 | value iteration against a Riccati solver |
| O7 | Fold plant at 8/3: $P$, $K$, loop, worst-case loop, $\Theta_P$; range of the amplification. At 4: $P$; input weight of the LQR problem with the same $P$. At 2.66: smallest increment of the iterates | 2, 1/4, 1/4, 1, 2/3; 0.979796 to 1.632993. $\frac12(7-\sqrt{17})=1.438447$; $-8$. 0.003746 | exact fractions; sweep |
| O8 | Unit plant with $K=3/4$: smallest constant $\Delta$; 300 random linear $\Delta$ of norm 0.5994; 300 nonlinear ones | folded in Exercise 3; all loops are Schur; the bound of Theorem 18.2 holds | exact fractions; eigenvalues; simulation |
| O9 | Unit plant at 1.9: library solution, its $\Theta_P$, gain and norm; laws that see $w_k$. Fold plant at 2.6: error of the library's matrix in the equation | folded in Exercise 4. 1.27; the script asks only for more than 1, because this value belongs to one version | `solve_discrete_are` of SciPy 1.17, which gives no warning |
| O10 | $x^+=2x+u$: the three loops; radius $\alpha$ for LQR; turns for the unstable loop $K=\frac12$ | table in *One loop*; 0.437016; 0 | eigenvalues; curves with 100,001 points |
| O11 | $L=4/(s(s+1))$, $W_2=1$: $\lVert T\rVert_\infty$; closed loop with $\Delta=(7-s)/(7+s)$, and with the unstable $\Delta=0.01/(s-1)$. $H=1/s$, $C=W_2=1$: 2,000 all-pass $\Delta$ with $\Delta(0)=1$ | $8/\sqrt{15}=2.065591$; $(s^2+7)(s+8)$, not stable; not stable. All loops are stable | polynomial arithmetic; roots |
| O12 | $x^+=ax+u$ with $a$ = 1.5, 2, 3: least $\lVert T\rVert_\infty$ over all gains, and its gain | folded in Exercise 5 | search |
| O13 | Example 3.2 of Zhang, Hu and Başar: norm of the first gain; $\gamma_w$; first inadmissible iterate for this fixed gain | 1.908422; 1.44; 6 | sweep; iteration |
| O14 | Fold plant at 2.66: iterates 64 and 128; decision rule of *Companion* | 2.252109, 2.099032, both below 2.66; infeasible at doubling 7 | doubling, compared with value iteration on two plants |
| O15 | Random tests: Lemma 18.1 (1,000 stages); Theorem 18.1 (200 plants with one to three states); Theorem 18.2, part 2 (100 gains); scalar formulas (60 plants, 14 folds); Theorem 18.3 (40 plants, 5 folds); return difference (200 plants); Nyquist (300 loops, 213 unstable) | no violation | tolerances in the script |
| O16 | Room: tube on the unit plant with $\lvert w_k\rvert\le1$, for $K=1/\varphi$, 3/4 and 1: half-width; input reserved for the error | 1.618034, 4/3, 1; 1 for each | recursion |
| O17 | Room: the chain of Exercise 6 | folded there | exact fractions; robust value iteration |
| O18 | The two plants of the margin note: largest difference of their unit step responses, as a fraction of the final value; stable with unit feedback | 0.0446; yes and no | matrix exponential; roots |

## Companion

Core, in Julia first like Week 15, without a new dependency. Here `week18/` stands for `experiments/julia/week18/`.

| File | Content |
|---|---|
| `week18/robust.jl` | the functions below; `game_backup` takes any number type, so that the exact rows run in `Rational{BigInt}` |
| `week18/runtests.jl` | one test set per row; its name states the tier, because the Julia suites have no tier markers |
| `week18/figure_data.jl`, `experiments/python/week18/make_fig.py` | data and drawing, as in Week 15 |
| `references/briefs/oracles/w18_robust_control.py` | the cross-check in Python: both sides assert the same literals (`STYLE.md` section 8), so no second Python companion is needed |

| Function | Does | Tests |
|---|---|---|
| `game_backup`, `price_margin` | one step of $\mathcal R$ with $K_P$ and the worst-case loop; smallest eigenvalue of $\Theta_P$ | tier 1: O1, O3, O7 |
| `peak_gain` | the H-infinity norm: a frequency grid, then a refinement around its maximum | tier 1: O2, O5, O8, O13 |
| `winding_number`, `loop_margins` | turns of a closed curve around $-1$; stable gain factors and phase margin | tier 1: O2, O10 |
| `library_game` | the solution of a library, with the three tests of the last row below | tier 1: O9 |
| `decide_level`, `smallest_level` | the verdicts below, and bisection | tier 2: O4, O14 |

*The smallest level, computed safely.* A general Riccati solver can return a wrong matrix without a warning (O9). So decide
each level by doubling: from $A_0=A$, $G_0=G$, $H_0=Q$ repeat, with $Z_j=(I+G_jH_j)^{-1}$,

```math
A_{j+1}=A_jZ_jA_j,\qquad G_{j+1}=G_j+A_jZ_jG_jA_j^\top,\qquad H_{j+1}=H_j+A_j^\top H_jZ_jA_j .
```

Then $H_j$ is the iterate $P_N$ of Theorem 18.1 with $N=2^j$.

| Verdict or step | Rule |
|---|---|
| infeasible | $\Theta_{H_j}$ or $H_{j+1}-H_j$ has a negative eigenvalue (below $-10^{-12}$ of the size of the matrix), or $I+G_jH_j$ is singular |
| feasible | $H_j$ no longer changes, its gain is stabilizing, and a frequency sweep gives a norm of at most $\gamma_w$. The norm, squared, is the new upper end of the bracket |
| undecided | anything else. Stop, and report the bracket and this level |
| first bracket | 0 and the squared norm of the LQR gain; a guessed upper end can lie below the smallest level |
| library as a cross-check | accept its matrix only if the relative residual is at most $10^{-10}$, the matrix is admissible, and its worst-case loop is Schur |

<details><summary>Why the rule is right (try it first: write N stages as one linear relation between the two ends, and compose it with itself)</summary>

By Lemma 18.1, part 2, the saddle point of $N$ stages satisfies $x_{k+1}=Ax_k-Gp_{k+1}$ and $p_k=Qx_k+A^\top p_{k+1}$,
where $p_N$ is half the gradient of the terminal cost. Eliminating the inner variables leaves $x_N=A_jx_0-G_jp_N$ and
$p_0=H_jx_0+A_j^\top p_N$; for one stage the matrices are $A_0$, $G_0$, $H_0$. Compose this relation with itself. The
state in the middle is $Z_j(A_jx_0-G_jA_j^\top p_{2N})$, and what remains is the recursion. Without a terminal cost
$p_N=0$ and $p_0=H_jx_0$, so $H_j=P_N$.

*Infeasible.* Let $\gamma_w\gt\gamma_w^\ast$. By Theorem 18.1 all iterates are admissible and increase. Also $I+G_jH_j$ is
invertible. For the terminal cost $\lvert x_N+g\rvert_{H_j}^2$ with any vector $g$, the game of $N$ stages has a saddle
point, because the quadratic parts of its cost-to-go functions are the iterates after $P_N$. From $x_0=0$ it satisfies
$x_N=-G_jH_j(x_N+g)$, that is $(I+G_jH_j)(x_N+g)=g$. So a level that fails one of the tests is not above $\gamma_w^\ast$.

*Feasible.* The norm of a stabilizing gain bounds $\gamma_w^\ast$ from above by definition, whatever error $H_j$ has. The
sweep computes this norm up to the error of its grid.

The test of the order is needed near a fold. On the fold plant at the squared level 2.66 iterate 69 is inadmissible.
Doubling sees only iterates 64 and 128, both look admissible, and only their order shows the failure (O14). For
$G\succeq0$ the recursion is published (Guo, Chu, Liang and Lin 2020, arXiv:2005.08288, equation (4)).

</details>

| Measured with a prototype of these functions | Result |
|---|---|
| Tests | all 53 pass, in 31 seconds of processor time, and in up to 150 on a busy machine; most of it is compilation |
| `are` of MatrixEquations 2.5.6 | returns an inadmissible matrix without a warning for the unit plant at the squared level 1.9 and for P2 with $E=I$ at 4.5; refuses the fold plant at 2.6 |
| `hinfnorm` of ControlSystemsBase 1.20.3 | gives 1.6666683 for the norm 5/3 with its default tolerance; set `tol=1e-10` |

## Figures

| Figure | Shows | Fixed by |
|---|---|---|
| 1 (core) | The positive solutions of $P=\mathcal R(P)$ against the squared level, for the unit plant and the fold plant, with the line $P=\gamma_w^2$. The solution of the first plant crosses the line at 2; the two solutions of the second meet below the line at 8/3 | O1, O4, O7 |
| 2 (core) | Nyquist curves of the three loops on $x^+=2x+u$, the point $-1$, and the disk of radius $\alpha$ that the LQR curve avoids | O10 |
| 3 (room) | Amplification against frequency on P2 for the three gains of O5: the lower the level, the flatter the curve | O5 |

## Exercises

All but Exercise 6 are core.

1. Solve the game on the unit plant for every level, and evaluate the solution at $\gamma_w^2=10$. Where is $\Theta_P=0$?

<details><summary>Answer (try it first: Lemma 18.1, part 2, with the number G = 1 - 1/γ_w²)</summary>

$P=1+P/(1+GP)$ gives $GP^2-GP-1=0$, so $P=\frac12(1+\sqrt{(5\gamma_w^2-1)/(\gamma_w^2-1)})$ and $K=P/(1+GP)=P-1$. At 10:
$P=5/3$, $K=2/3$, worst disturbance $w=x/15$, multipliers $1/3$ and $2/5$, norm $\frac12\sqrt{13}=1.802776$, cost $13/8$
from $x_0=1$ without a disturbance, stable gain factors 0 to 3. Putting $P=\gamma_w^2$ gives $(\gamma_w^2-1)^2=1$, so
$\gamma_w^2=2$, the smallest level.

</details>

2. Let $E=B$ and $R=rI$. Show that the game is an LQR problem with another input weight. When is this weight positive?

<details><summary>Answer (try it first: compute G)</summary>

$G=(\frac1r-\frac1{\gamma_w^2})BB^\top$, so $\mathcal R$ is the Riccati map of the LQR problem with the weight
$\hat r=r\gamma_w^2/(\gamma_w^2-r)$. Since $K_P=\frac1rB^\top P(I+GP)^{-1}A$, the gain is $\gamma_w^2/(\gamma_w^2-r)$
times the LQR gain $\hat K$ for $\hat r$ (O6). The weight is positive for $\gamma_w^2\gt r$.

If $A$ is not Schur, this holds at every level above $\gamma_w^\ast$. For $\gamma_w^2\le r$ the reply $w=-u$ costs the
disturbance no more than the controller pays for $u$, and it leaves $x^+=Ax$. So $N$ such replies earn at least
$\sum_{k\lt N}x_k^\top Qx_k$ along this motion, which by detectability is unbounded in $N$ for some $x_0$. Then no law has
a level below $\gamma_w$, that is $\gamma_w\le\gamma_w^\ast$. If $A$ is Schur, the weight can be negative: the fold plant
at $\gamma_w^2=4$ has $\hat r=-8$, and the game has the solution $P=1.438447$ (O7).

</details>

3. For $K=3/4$ on the unit plant find the smallest constant $\Delta$ in $w=\Delta z$ that destroys stability.

<details><summary>Answer (try it first: the multiplier of the loop is an affine function of Δ)</summary>

With $z=(x,-\frac34x)$ the multiplier is $\frac14+\Delta_1-\frac34\Delta_2$. The nearest point where it is 1 is
$\Delta=(\frac{12}{25},-\frac9{25})$, of size $3/5$, one over the norm $5/3$. The multiplier $-1$ needs the size 1.

</details>

4. Give a library Riccati solver the inputs $(u,w)$ with the weight $\operatorname{diag}(R,-\gamma_w^2)$, for the unit
   plant at $\gamma_w^2=19/10$. Which test rejects its answer, and for which controllers is this answer right?

<details><summary>Answer (try it first: compute Θ_P; then let the controller see w before it acts)</summary>

The solver gives no warning. $P=2.036591$ solves $P=\mathcal R(P)$ up to rounding, but $\Theta_P=1.9-P=-0.136591$ is
negative. The gain $P-1$ has the norm 1.495024, above $\sqrt{1.9}=1.378405$. The matrix belongs to the game in which the
controller sees $w_k$ first. It then plays $u=-P(x+w)/(1+P)$, and the norm is $\sqrt{1+1/P^2}=1.114045$. The smallest
level of linear controllers that see $w_k$ is 1. In the steady state for a constant $w$ each of them has $u=-w$, so the
norm is at least 1, and $u=-(x+w)$ attains it.

</details>

5. Let a stabilizing linear controller, possibly with memory, act on $x^+=ax+u$ with $a\gt1$. Show
   $\lVert T\rVert_\infty\ge a$. Which gain attains this, and which error of the input does it not survive?

<details><summary>Answer (try it first: L has a pole at a, so T(a) = 1)</summary>

In a stable loop no zero of the controller cancels the pole of the plant. So $L$ has a pole at $\zeta=a$, and $T(a)=1$.
$L$ is strictly proper, so $\zeta T(\zeta)$ is analytic and bounded for $\lvert\zeta\rvert\ge1$. By the maximum modulus
principle $a=\lvert aT(a)\rvert\le\max_{\lvert\zeta\rvert=1}\lvert\zeta T(\zeta)\rvert=\lVert T\rVert_\infty$. The gain
$K=a$ gives $T=a/\zeta$ and attains the bound. If the plant receives $(1+\delta)u$, its multiplier is $-\delta a$, so
$\delta=-1/a$ and $\delta=1/a$ destroy stability.

By Theorem 18.2 no linear controller tolerates all stable errors $\Delta$ of norm $1/a$ at the input. An error that is
known to be a constant real number is a smaller class: for $a=2$ a controller with memory reaches every limit below 4/5
instead of 1/2 ([electives](electives.md), E-D).

</details>

6. Two states, discount 9/10, cost 1 in state 2. Nature picks the probabilities $p$ of staying in state 1 and $q$ of
   moving from 2 to 1: separately from $[1/2,9/10]$ and $[1/5,3/5]$, or coupled as $p=1/2+s$, $q=3/5-s$ with
   $0\le s\le2/5$. Which case has a Bellman equation?

<details><summary>Answer (try it first: find the worst choice for each start)</summary>

The separate one. Its worst choice is $p=1/2$, $q=1/5$ for both starts, with the costs $450/73$ from state 1 and $550/73$
from state 2, and robust value iteration finds them. In the coupled case the worst cost from state 1 is $450/109$, at
$s=0$, and from state 2 it is $190/37$, at $s=2/5$. No single $s$ is the worst for both starts, so a maximum taken state
by state describes a different problem.

</details>

## Traps

| False or misleading | Correct | Source |
|---|---|---|
| The game has a smallest level because it has no discount | The reason is that costs and disturbances are unbounded. With the discount 9/10 the smallest squared level of the unit plant is 9/5 instead of 2 | O4 |
| No controller does better than the H-infinity controller | Only controllers that choose $u_k$ before they see $w_k$ are compared. On the unit plant a controller that sees it reaches 1 instead of $\sqrt2$ | Theorem 18.1, Exercise 4 |
| The Riccati solver returned a matrix, so the level is feasible | The matrix can be inadmissible, and near a fold it can miss the equation by 1.27 without a warning | O9 |
| Shrinking increments show that value iteration converges | On the fold plant at 2.66 they fall to 0.0037 and grow again, and iterate 69 is inadmissible | O3, O7 |
| Doubling needs only the test $\Theta_P\succ0$ | It can jump over the inadmissible iterates; the order must be tested too | O14 |
| $\lVert W_2T\rVert_\infty\lt1$ is necessary also when cancellations are excluded | Not at equality, if the maximum is reached only at poles of $H$. The textbook's definition asks for $\lVert\Delta\rVert_\infty\lt1$, and then the test is never necessary at equality; its proof uses $\Delta=\pm1$, so read $\le1$ | Proposition 18.1; DFT, definition in Section 4.1, Theorem 1 in Section 4.2 |
| A robust controller is a cautious one with a smaller gain | On scalar plants a lower level needs a larger gain | Example 18.1 |
| A disturbance through the input is LQR with a larger input weight | Only for $\gamma_w^2\gt r$ | Exercise 2 |
| Training against an adversary gives a robust controller | "the popular RARL scheme that greedily alternates agents' updates can easily destabilize the system" (RARL: robust adversarial reinforcement learning). With exact gradients, small enough steps and an inner loop solved to the end, the double loop of the same paper keeps the norm below the level, if its first gain has such a norm | Zhang, Hu and Başar (2020), abstract, Lemma 4.1, Theorem 4.2; O13 |
| `hinfsyn` of python-control and `hinfsynthesize` of RobustAndOptimalControl.jl solve this week's problem | Both are for continuous time. The first does not check the time base of its input, and it needs the package slycot | code and documentation, read 2026-12-24 |

## Reading order

| | Source | For what | Access |
|---|---|---|---|
| 1 | DFT: Doyle, Francis and Tannenbaum 1992, *Feedback Control Theory*, Sections 3.2 and 4.1 to 4.3 | Nyquist, uncertainty, one loop | [free](https://www.control.utoronto.ca/people/profs/francis/dft.pdf); `[in-kb]` |
| 2 | Zhang, Hu and Başar 2019, *Policy Optimization for H2 Linear Control with H-infinity Robustness Guarantee* ([1910.09496](https://arxiv.org/abs/1910.09496)), Sections 2.3 and 6.1 | the norm in discrete time as a matrix inequality; the link to the game | free |
| 3 | SSC: Stoorvogel, Saberi and Chen 1992, *The discrete-time H-infinity control problem with measurement feedback*, Section 2 | the published theorem in discrete time | [free](https://ntrs.nasa.gov/citations/19940014856) |
| 4 | DGKF: Doyle, Glover, Khargonekar and Francis 1989, Section V-G | what happens at the smallest level, in continuous time | `[in-kb]` |
| 5 | Zhang, Hu and Başar 2020, *On the Stability and Convergence of Robust Adversarial Reinforcement Learning: A Case Study on Linear Quadratic Systems*, Sections 3, 4.1 and 4.2 | how training against an adversary fails, and a scheme that keeps the level | [free](https://proceedings.neurips.cc/paper/2020/hash/fb2e203234df6dee15934e448ee88971-Abstract.html) |
| 6 | Åström and Murray, *Feedback Systems*, 2nd edition, Sections 10.1 to 10.3, 12.1, 13.1 and 13.4 | Nyquist and margins in pictures; the ν-gap metric | free from the authors; `[in-kb]` |
| 7 | Rawlings, Mayne and Diehl, *Model Predictive Control*, 2nd edition, Section 3.5.2 | tubes | free from the authors; `[in-kb]` |
| 8 | Dullerud and Paganini 2000, *A Course in Robust Control Theory* | room: structured uncertainty, where the small-gain test is not exact | `[in-kb]` |

## Your choices

| Choice | Options | Recommended, with the reason |
|---|---|---|
| Who moves first | the controller; the disturbance | the controller: then the uncertainty in Theorem 18.2 may depend on $u_k$ without a further condition |
| Roadmap, *Evidence*: "`references/paper_index.md` sections 9 and 13" | keep; replace by "sections 13 and 16" | replace: the sources of this week stand there now |
| Roadmap, *Extend*: H-infinity synthesis in Julia or python-control | keep; replace by "the smallest level by doubling, against a library solution" | replace: both synthesis functions are for continuous time |
| Roadmap, *Code*: the plant for LQR, LQG and a robust controller | Doyle's plant P6; $x^+=2x+u$ | $x^+=2x+u$: every number can be checked by hand, and Chapter 13, Exercise 5 already has P6 |
| Stabilizable and detectable | define them here; in Chapter 12 after Proposition 12.1 | in Chapter 12, because Weeks 16 and 24 use them too |
| Chapter 15 announces tube MPC for this week | half a page here; change the sentence there | half a page if there is room, otherwise change the sentence |
| Macros (`STYLE.md` section 2) | write the letters; add `\distmat` for $E$ and `\attlevel` for $\gamma_w$ | add them: `STYLE.md` says to declare a macro when a chapter first needs it |

## How sure this is

| Statement | Kind | Checked how | Open |
|---|---|---|---|
| Lemma 18.1; Theorem 18.1, parts 1 and 2 | textbook results; for linear controllers the existence statement is published (SSC, Theorem 2.1). Proofs written out for this brief | two derivations; O15 | |
| Theorem 18.1, part 3; Lemma 18.2 | the failure after finitely many steps is derived for this brief; I did not find it stated elsewhere (search of December 2026) | two derivations; O3, O4 | no bound on the number of steps. The book of Başar and Bernhard on such games was not read and may contain it |
| Scalar formulas | derived for this brief | 60 plants by direct search (O15) | |
| Theorem 18.2, Nyquist, return difference | textbook results; proofs written out for this brief | O8, O10, O15 | whether a nonlinear controller tolerates more |
| Proposition 18.1 | DFT, Section 4.2, Theorem 1, for a class of uncertainties without cancellations; the counterexample is derived for this brief | O11 | |
| Theorem 18.3 | DGKF describe the two corresponding cases in continuous time, "without proof"; this statement and its proof are derived for this brief | two derivations; 40 plants (O15) | what happens when the fixed points are unbounded |
| Rule of *Companion* | recursion published for $G\succeq0$; its use for the game and the test of the order derived for this brief | O4, O14 | badly scaled or large plants |
| Statements on software | read and run on 2026-12-24 | prototype; O9 | later versions |
