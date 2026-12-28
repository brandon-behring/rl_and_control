# Week 20: Reinforcement learning on top of model predictive control

**In one sentence.** For any transition model, right or wrong, there are a stage cost and a terminal cost with which
model predictive control (MPC) returns the optimal policy of the true process, at every state from which the model's
trajectory under that policy keeps the optimal value finite; both costs are computed from the optimal value, so the
theorem says where a model error can be put, and not how to learn the costs that absorb it.

Status 2026-12-24. Costs are minimized. `roadmap.md` stays the contract; where the brief suggests a change to it, the
section *Your choices* says so.

P1, P2, P4, Fact 1 and Fact 3 are on the [index page](README.md). O1 to O12 are rows of the tables of numbers, which the
[oracle script](oracles/w20_rl_tuned_mpc.py) recomputes. The *core* parts make a chapter of about 2,700 words.

## Where it sits

From earlier chapters: the Bellman equation and its contraction (Theorems 1.2, 1.3), monotonicity and constant shift
(Proposition 2.1), the target of Q-learning (Proposition 4.2), the two failures of semi-gradient learning (Chapter 5,
*The deadly triad*), the Lyapunov equation in discrete time (Chapter 12, *Internal stability*), the Riccati theorem and
the gain margin (Theorem 13.2, Proposition 13.1), and MPC with the exact terminal cost (Proposition 15.1), which Theorem
20.1 extends to any process and model. From recent weeks: storage functions and the envelope theorem
([Week 16](w16_nonlinear_economic_mpc.md)), the return difference ([Week 18](w18_robust_control.md)), and discounted LQR
as LQR for $(\sqrt\gamma A,\sqrt\gamma B)$ ([Week 19](w19_dp_unification.md)).

This week is the home of the model-error operator (Definition 20.1) and of the loss it causes (Proposition 20.2).
[Weeks 21-22](w21-22_model_based_rl.md) cite both and [Week 25](w25_offline_safe.md) the operator, with rewards in place
of costs. [Week 23](w23_tdmpc_differentiable_mpc.md) trains the terminal value that Theorem 20.1 takes as given.

## What to prove

Keep three layers apart. The published theorem states existence, for every process and model. For linear plants with
quadratic cost more is proved here: which costs work, and how much model error *ordinary weights* absorb (one weight on
the state and one on the input, without a cross term). Learning adds a signal from data, but no guarantee of the best
weights.

**Setting.** The true process has the stage cost $\ell(s,a)$, the discount $0<\gamma\le1$ and the kernel
$(\mathcal PV)(s,a)=\mathbb E[V(s^+)\mid s,a]$. Its optimal value, action value and policy are $v_\ast$,
$q_\ast=\ell+\gamma\mathcal Pv_\ast$ and $\pi_\ast$. A *model* is any kernel $\hat{\mathcal P}$ on the same states and
actions. MPC with horizon $N$, stage cost $c$ and terminal cost $F$ (*the scheme*) computes $\hat V_0=F$,
$\hat Q_k=c+\gamma\hat{\mathcal P}\hat V_{k-1}$, $\hat V_k=\inf_a\hat Q_k(\cdot,a)$, and applies a minimizer of
$\hat Q_N(s,\cdot)$. For a deterministic model this is the problem of Definition 15.1 with general costs; constraints
are infinite costs.

**Examples** (core). *20.1* is published (Gros and Zanon 2020, Section VI-B): truth $x^+=x+u$, cost $x^2+2u^2$, model
$\hat x^+=2x+u$. *20.2* is P1 with truth $a=2$ and model $a=1$. *20.3* is P2 with true input matrix $\beta B$ and model
$B$, so $\beta$ is the true input gain over the modelled one.

### The matched cost

**Definition 20.1** (core). The *model-error operator* is $e_V=(\mathcal P-\hat{\mathcal P})V$, a function of $(s,a)$.
The *matched cost* is $\hat\ell=\ell+\gamma e_{v_\ast}=q_\ast-\gamma\hat{\mathcal P}v_\ast$ where
$\hat{\mathcal P}v_\ast$ is finite, and $+\infty$ elsewhere.

**Theorem 20.1** (core). Let $v_\ast$ have values in $(-\infty,\infty]$, be bounded below, and satisfy
$v_\ast=\min_aq_\ast(\cdot,a)$, with the minimum attained by $\pi_\ast$. Let $S_0=\lbrace v_\ast<\infty\rbrace$, and let
$S_k$ contain the states of $S_0$ from which one model step under $\pi_\ast$ has a finite $\hat{\mathcal P}v_\ast$ and
ends in $S_{k-1}$ with probability one. MPC with stage cost $\hat\ell$ and terminal cost $v_\ast$ has, for every
$N\ge1$:

- (a) $\hat V_N\ge v_\ast$ and $\hat Q_N\ge q_\ast$ everywhere;
- (b) on $S_N$: $\hat V_N=v_\ast$, $\pi_\ast(s)$ minimizes $\hat Q_N(s,\cdot)$, and every minimizer of it also minimizes
  $q_\ast(s,\cdot)$;
- (c) $\hat Q_N(s,a)=q_\ast(s,a)$ where $\hat{\mathcal P}v_\ast(s,a)$ is finite and the model step from $(s,a)$ ends in
  $S_{N-1}$ with probability one.

<details><summary>Proof (try it first: what is the first backward step, when the terminal cost is the true optimal value?)</summary>

(a) Induction. $\hat V_0 = v_\ast$. If $\hat V_{k-1} \ge v_\ast$, then where $\hat{\mathcal P}v_\ast$ is finite
$\hat Q_k = \hat\ell + \gamma\hat{\mathcal P}\hat V_{k-1} \ge \hat\ell + \gamma\hat{\mathcal P}v_\ast = q_\ast$, and
elsewhere $\hat Q_k = \infty$. Minimizing over $a$ gives $\hat V_k \ge v_\ast$.

(b) and (c) together, by induction on $N$; the first claim of (b) holds for $N = 0$. If $\hat{\mathcal P}v_\ast(s,a)$ is
finite and the model step from $(s,a)$ ends in $S_{N-1}$, then $\hat V_{N-1} = v_\ast$ where it ends, so
$\hat Q_N(s,a) = \hat\ell(s,a) + \gamma\hat{\mathcal P}v_\ast(s,a) = q_\ast(s,a)$. This is (c). For $s \in S_N$ it
applies to $a = \pi_\ast(s)$, so $\hat V_N(s) \le \hat Q_N(s,\pi_\ast(s)) = q_\ast(s,\pi_\ast(s)) = v_\ast(s)$, and (a)
gives equality. If $a$ is any minimizer, then $q_\ast(s,a) \le \hat Q_N(s,a) = v_\ast(s)$, so $a$ minimizes
$q_\ast(s,\cdot)$. ∎

</details>

In print this is Theorem 1 of Gros and Zanon (*2020* below) and of Kordabad, Zanon and Gros (*2024* below), where part
(c) has a weaker hypothesis.

| Hypothesis | Part | What fails without it |
|---|---|---|
| $v_\ast$ is bounded below, and the minimum is attained | all | Expectations can be undefined, or there is no policy to return |
| The value stays finite along the model's trajectory under $\pi_\ast$: $s \in S_N$. 2020: condition (9), for all steps. 2024: Assumption 1, for finitely many | (b); value and policy in print | Example 20.1 with infinite cost for $\lvert x\rvert > 1$, $N = 1$, $x = 0.9$: MPC applies $-0.8$, optimal is $-0.45$ (O4) |
| The model step from $(s,a)$ ends in $S_{N-1}$. In print the hypothesis is only that $\hat{\mathcal P}v_\ast(s,a)$ is finite | (c); action value in print | The same example, $N = 3$, $(x,u) = (0,\frac12)$: $\hat Q_3 - q_\ast = \frac1{52}$ (O4) |
| $\gamma^N\mathbb E v_\ast(\hat s_N) \to 0$ under every admitted policy. 2020: condition (16), for a policy that is not specified. 2024: Assumption 2, a finite limit, for $\pi_\ast$ only | only the variant without terminal cost and $N \to \infty$: Corollary 1 (2020), Theorem 2 (2024) | In Example 20.2 one policy has the cost $-\infty$, although the model is stable under $\pi_\ast$ (Exercise 3, O5) |

Horizon and discount are not hypotheses: every $N\ge1$ and $\gamma=1$ are allowed. But if $\gamma=1$ and some costs are
negative, a policy that minimizes $q_\ast$ in every state need not be optimal (Week 19, hypothesis $\ell\ge0$ of Theorem
19.1). The scheme may use its own discount $\hat\gamma\in(0,1]$, with
$\hat\ell=q_\ast-\hat\gamma\hat{\mathcal P}v_\ast$ and the same proof; 2020 has $\hat\gamma=\gamma$, 2024 has
$\hat\gamma=1$. For $N=1$ the model cancels.

**Remark** (core). For finite $\Lambda$ and $\hat{\mathcal P}\Lambda$, adding $\Lambda-\gamma\hat{\mathcal P}\Lambda$ to
the stage cost and $\Lambda$ to the terminal cost adds $\Lambda(s)$ to the value and changes no decision. This is the
rotation by a storage function of Week 16; it can make an indefinite matched cost positive definite (Exercise 3).

### The cost left alone

**Proposition 20.2** (core). Let $\gamma<1$, let $v_\ast$ be bounded, and let
$\varepsilon=\frac12(\sup e_{v_\ast}-\inf e_{v_\ast})$. MPC with the original stage cost $\ell$, the terminal cost
$v_\ast$ and horizon $N$ applies a policy $\hat\pi$ with

$$v_{\hat\pi}-v_\ast\le\frac{2\gamma\varepsilon(1-\gamma^N)}{(1-\gamma)^2} .$$

For $N\to\infty$ this bounds the loss of the model's own optimal policy. So a model suffices if it is right about
$v_\ast$, up to an additive constant. A process with three states attains the bound (O2). In Example 20.3
$\varepsilon=\infty$ for every $\beta\ne1$, and the bound says nothing; for $\gamma=0.9$ the model's own optimal policy
has infinite cost from $\beta=2.0642$ on (O6).

<details><summary>Proof (try it first: compare the scheme's action value with the true one, up to a constant, by induction on the horizon)</summary>

Claim: there is a number $b_k$ with $\lvert\hat Q_k - q_\ast + b_k\rvert \le \eta_k$, where
$\eta_k = \gamma\varepsilon(1 + \gamma + \dots + \gamma^{k-1})$. Indeed
$\hat Q_k - q_\ast = -\gamma e_{v_\ast} + \gamma\hat{\mathcal P}(\hat V_{k-1} - v_\ast)$. The first term is within
$\gamma\varepsilon$ of a constant. For $k = 1$ the second is zero. For $k > 1$ it is within $\gamma\eta_{k-1}$ of a
constant, because taking minima over $a$ does not increase the distance. So
$\eta_k = \gamma\varepsilon + \gamma\eta_{k-1}$.

Now
$q_\ast(s,\hat\pi(s)) \le \hat Q_N(s,\hat\pi(s)) + b_N + \eta_N \le \hat Q_N(s,\pi_\ast(s)) + b_N + \eta_N \le v_\ast(s) + 2\eta_N$.
In words, one step of $\hat\pi$ followed by the value $v_\ast$ costs at most $v_\ast + 2\eta_N$. By monotonicity and
constant shift (Proposition 2.1), repeating the step gives $v_{\hat\pi} \le v_\ast + 2\eta_N/(1-\gamma)$. As
$N \to \infty$, $\hat Q_N$ converges uniformly to the optimal action value of the model, and the same argument applies
to the limit. ∎

*A process that attains the bound* (only if there is room). Take the states $w$, $L$, $H$. In truth every action leads
to $w$. At $w$ the first action costs 0 and the model sends it to $H$; the second costs $2\eta_N$ and the model sends it
to $L$. In $L$ and $H$ there is one action, with the costs $-\varepsilon$ and $\varepsilon$, and the model stays there.
Then $v_\ast = (0, -\varepsilon, \varepsilon)$, and $e_{v_\ast}$ is $-\varepsilon$ or $+\varepsilon$ at every pair. The
scheme gives both actions at $w$ the value $\eta_N$. If it takes the second one, it takes it at every step and pays
$2\eta_N/(1-\gamma)$, while the optimum is 0. If the second action is cheaper by any small amount, the scheme prefers it
strictly.

</details>

### Linear plants with quadratic cost

Truth $x^+=Ax+Bu$, model $\hat x^+=\hat Ax+\hat Bu$. The truth has the Riccati solution $P$, the gain $K$ and
$M=R+\gamma B^\top PB$. Write $v=u+Kx$, and $\tilde A=\hat A-\hat BK$ for the model under the true gain. Since
$v_\ast=x^\top Px$ is finite, $S_N$ is the whole space.

**Proposition 20.3** (core). (a) For every symmetric $X$, the stage cost
$\ell_X=v^\top Mv+x^\top Xx-\gamma\hat x^{+\top}X\hat x^+$ and the terminal cost $x^\top Xx$ give the value $x^\top Xx$
and the feedback $u=-Kx$ for every horizon; $X=P$ is the matched cost. (b) There is a stage cost, quadratic and positive
definite in $(x,u)$, whose infinite-horizon problem on the model has a finite value and the feedback $u=-Kx$, if and
only if $\sqrt\gamma\tilde A$ is stable (all eigenvalues inside the unit circle). (c) The matched cost is positive
semidefinite if and only if
$\gamma[\tilde A\enspace\hat B]^\top P[\tilde A\enspace\hat B]\preceq\mathrm{diag}(P,M)$.

For $\gamma=1$ the "if" of (b) is Theorem 4 of Zanon and Bemporad (2022). The "only if" needs the infinite horizon: for
$N=1$ and $F=0$ the stage cost $q_\ast$ works on any model.

<details><summary>Proof (try it first: write the stage cost in the coordinates x and v)</summary>

(a) $\ell_X + \gamma\hat x^{+\top}X\hat x^+ = v^\top Mv + x^\top Xx$. Since $M \succ 0$, the minimum over $u$ is
$x^\top Xx$, at $v = 0$. So every backward step returns the terminal cost. Completing the square gives
$q_\ast = x^\top Px + v^\top Mv$, so $\ell_P = q_\ast - \gamma\hat{\mathcal P}v_\ast$.

(b) and (c) Since $\hat x^+ = \tilde Ax + \hat Bv$, the matrix of $\ell_X$ in the coordinates $(x,v)$ has the diagonal
blocks $X - \gamma\tilde A^\top X\tilde A$ and $M - \gamma\hat B^\top X\hat B$, and the block
$-\gamma\tilde A^\top X\hat B$ beside them. $X = P$ gives (c). If $\sqrt\gamma\tilde A$ is stable, then
$X_0 = \sum_{k\ge0}\gamma^k(\tilde A^k)^\top\tilde A^k \succ 0$ solves $X_0 - \gamma\tilde A^\top X_0\tilde A = I$
(Chapter 12). Put $X = \epsilon X_0$. The first block is $\epsilon I$ and its Schur complement is $M + O(\epsilon)$, so
$\ell_X$ is positive definite for small $\epsilon > 0$. For a policy of finite cost
$\gamma^k\lvert\hat x_k\rvert^2 \to 0$, so its cost is $x^\top Xx + \sum_k\gamma^kv_k^\top Mv_k$, which is least for
$v = 0$. Conversely, a positive definite stage cost is at least a positive multiple of $\lvert x\rvert^2$. If its value
under $u = -Kx$ is finite, then $\sum_k\gamma^k\lvert\tilde A^kx\rvert^2 < \infty$ for every $x$, so
$\sqrt\gamma\tilde A$ is stable. ∎

</details>

**Exchange of stability** (core). With the matched cost, the derivative of the model's Riccati map (one backward step of
the scheme) at $P$ is $Z\mapsto\gamma\tilde A^\top Z\tilde A$. So a small error of the terminal cost dies out over the
horizon if $\sqrt\gamma\tilde A$ is stable, and can grow if it has an eigenvalue outside the unit circle; in one
dimension this is Fact 1 with the multiplier of the *model* loop. In Example 20.1 the matched value repels. A terminal
weight that is too large by 0.01 drifts to the other fixed point, whose gain costs more than twice the optimum; one that
is too small by 0.01 makes the problem unbounded within ten steps. If $\gamma$ is small enough, the matched value
attracts (Exercise 2, O3); Fact 3 has the other three effects of a discount.

**Proposition 20.4** (core). Let the stage cost be $x^\top\hat Qx+u^\top\hat Ru$ with $\hat Q\succeq0$,
$\hat R\succ0$, without cross term, let the terminal matrix be positive semidefinite, and $\hat A$ invertible. For every
horizon and discount, the gain $K'$ of the first input has the quotient $d=\det(\hat A-\hat BK')/\det\hat A$ in
$(0,1]$. With one input, every gain with $0<d<1$ is reached, already for $N=1$, by some terminal matrix.

<details><summary>Proof (try it first: the matrix inversion lemma; for the converse look for a terminal matrix of rank one)</summary>

$K' = (\hat R + \gamma\hat B^\top X\hat B)^{-1}\gamma\hat B^\top X\hat A$, where $X \succeq 0$ is the value matrix after
$N-1$ steps. The matrix inversion lemma gives
$\hat A - \hat BK' = (I + \gamma\hat B\hat R^{-1}\hat B^\top X)^{-1}\hat A$, and
$\det(I + \gamma\hat B\hat R^{-1}\hat B^\top X) = \det(I + \gamma\hat R^{-1/2}\hat B^\top X\hat B\hat R^{-1/2}) \ge 1$.

Conversely, let $k = K'\hat A^{-1}$ (a row) and $\kappa = k\hat B$ (a number), so $d = 1 - \kappa$. Take $N = 1$,
$\hat R = 1$ and the terminal matrix $k^\top k/(\gamma\kappa(1-\kappa))$. Then $\gamma\hat B^\top X = k/(1-\kappa)$ and
$\hat R + \gamma\hat B^\top X\hat B = 1/(1-\kappa)$, so the gain is $k\hat A = K'$. ∎

*Example 20.3.* The optimal gain has $k = \gamma\beta B^\top P/(1+y)$ with $y = \gamma\beta^2B^\top PB$, so
$\kappa = y/(\beta(1+y))$ lies between 0 and $1/\beta$. For every $\beta \ge 1$ a free terminal matrix therefore reaches
it.

</details>

So without a cross term the model loop keeps the sign of $\det\hat A$. In Example 20.3 with $\gamma=1$ the optimal gain
violates this up to $\beta=0.7550$. A terminal cost is *tied* if it is the stabilizing solution of the model's Riccati
equation for the same weights. Then there is also an upper end, $\beta=1.2397$, and both ends move with the discount
(O6).

**Frequency criterion** (core, its proof only if there is room). Let the model be controllable with one input and
$\hat A$ invertible. Weights without cross term and with tied terminal cost reach the gain $K$ if and only if
$\sqrt\gamma\tilde A$ is stable, $d>0$, and $\lvert\tilde\chi\rvert^2\ge d\lvert\hat\chi\rvert^2$ on the unit circle.
Here $d$ is the quotient for $K'=K$, and $\tilde\chi$ and $\hat\chi$ are the characteristic polynomials of
$\sqrt\gamma\tilde A$ and $\sqrt\gamma\hat A$.

<details><summary>Proof (try it first: one direction is the return difference of Week 18; for the other, factor the difference of the two sides)</summary>

Put $A_1 = \sqrt\gamma\hat A$, $B_1 = \sqrt\gamma\hat B$, $L = A_1 - B_1K$, and let $n$ be the number of states. Let
$\lvert z\rvert = 1$.

*Only if.* Let $X \succeq 0$ be the stabilizing solution, $M_1 = \hat R + B_1^\top XB_1$ and
$h = \hat\chi(z)(zI-A_1)^{-1}B_1$, a vector of polynomials. The return difference says
$M_1\lvert\tilde\chi\rvert^2 = \hat R\lvert\hat\chi\rvert^2 + h^\ast\hat Qh$. The last term is not negative, and
$\hat R/M_1 = d$ by the proof of Proposition 20.4.

*If.* $\lvert\tilde\chi\rvert^2 - d\lvert\hat\chi\rvert^2 \ge 0$ is a polynomial in $z$ and $z^{-1}$. Its degree is at
most $n-1$, because the coefficient of $z^n$ is $(-1)^n(\det L - d\det A_1) = 0$. By the theorem of Fejér and Riesz it
equals $\lvert c\rvert^2$ for a real polynomial $c$ of degree at most $n-1$. Since the model is controllable, there is a
row $C$ with $C(zI-A_1)^{-1}B_1 = c/\hat\chi$. Take the weights $\hat Q = C^\top C$ and $\hat R = d$, and let
$X = \sum_{k\ge0}(L^k)^\top(\hat Q + dK^\top K)L^k \succeq 0$, so that $X = L^\top XL + \hat Q + dK^\top K$. With
$v = u + Kx$, $x^+ = A_1x + B_1u$, $M_1 = d + B_1^\top XB_1$ and $E = B_1^\top XL - dK$, expanding the squares gives

$\lvert Cx\rvert^2 + du^2 + x^{+\top}Xx^+ - x^\top Xx = M_1v^2 + 2vEx$.

Insert $v = z^k$, $x = z^k(zI-L)^{-1}B_1$ and $u = z^k\hat\chi/\tilde\chi$, with squared moduli for squares and the real
part of $\bar vEx$ for the product. The terms with $X$ cancel, and the left side is
$(\lvert c\rvert^2 + d\lvert\hat\chi\rvert^2)/\lvert\tilde\chi\rvert^2 = 1$. So
$1 = M_1 + 2\operatorname{Re}g(z)$ with $g(z) = E(zI-L)^{-1}B_1$. This $g$ is analytic for $\lvert z\rvert \ge 1$ and
vanishes at infinity, and its real part is constant on the circle. So $g = 0$ and $M_1 = 1$. Since $(L, B_1)$ is
controllable, $E = 0$, that is $M_1K = B_1^\top XA_1$. So $X$ solves the Riccati equation for $\hat Q$ and $\hat R$ with
the gain $K$ and the stable loop $L$. ∎

</details>

### What learning adds

**Proposition 20.5** (core). Let the scheme with weights $\theta$ be stationary, that is
$Q_\theta=c_\theta+\gamma\hat{\mathcal P}V_\theta$ and $V_\theta=\min_aQ_\theta$, with finite $\mathcal PV_\theta$ and
$\hat{\mathcal P}V_\theta$. For a transition $(s,a,s^+)$ of the true process, the temporal-difference error
$\delta=\ell(s,a)+\gamma V_\theta(s^+)-Q_\theta(s,a)$ has the conditional mean
$\ell+\gamma e_{V_\theta}-c_\theta$.

<details><summary>Proof and consequence (try it first: take the expectation over the true successor)</summary>

$\mathbb E[\delta \mid s,a] = \ell + \gamma\mathcal PV_\theta - c_\theta - \gamma\hat{\mathcal P}V_\theta$. If it
vanishes everywhere, then $Q_\theta = \ell + \gamma\mathcal PV_\theta$, so $V_\theta$ solves the true Bellman equation.
For $\gamma < 1$ and bounded $V_\theta$, Theorem 1.3 gives $V_\theta = v_\ast$. ∎

</details>

So $\delta$ measures, without bias and without knowledge of $\mathcal P$, the gap between the stage cost and the matched
cost of the scheme's present value. This is the reinforcement-learning signal that the roadmap asks for. With few weights
its mean usually cannot vanish everywhere, and then the rule decides where learning stops:

| Rule | One step | It stops where |
|---|---|---|
| incremental Q-learning | $\theta\leftarrow\theta+\alpha\delta\nabla_\theta Q_\theta(s,a)$ with a small $\alpha>0$, for one transition | the average of $\delta\nabla_\theta Q_\theta$ over the data is zero |
| fitted Q iteration | fit $Q_\theta$ to the targets $\ell+\gamma V_{\theta'}(s^+)$ by least squares; then $\theta'\leftarrow\theta$ | the same average is zero |
| least Bellman residual | reduce the average of $\delta^2$, the squared Bellman residual if the plant has no noise | that average is least |

The gradient of $Q_\theta$ is that of the scheme's Lagrangian at its solution (envelope theorem, Week 16).

**Example 20.3, learned** (core): $\beta=1.2$, $\gamma=0.9$, weights without cross term, tied terminal cost. Some weights
return the optimal gain, because $\beta$ lies in the range (O6). Learning does not end there: the class contains
$\pi_\ast$ but not $q_\ast$. Costs are discounted and averaged over $x_0\sim\mathcal N(0,I)$.

| Weights from (O9, O10) | Gain | Cost over optimum |
|---|---|---|
| no tuning: $\hat Q=I$, $\hat R=1$ | $(0.4092, 0.9897)$ | 1.0216 |
| Q-learning, data near the policy: $x \sim \mathcal N(0,I)$, $u = -K_0x + 0.3\xi$, $\xi \sim \mathcal N(0,1)$, $K_0$ the untuned gain | $(0.3656, 0.8508)$ | 1.0007 |
| Q-learning, broad data: $(x,u) \sim \mathcal N(0,I)$ | $(0.2301, 0.7359)$ | 1.0790 |
| least mean squared Bellman residual, broad data | $(-0.0243, 0.4475)$ | 86.93 |
| the best weights in the class; also a fitted model | $(0.3732, 0.8723)$ | 1 |

Fitted Q iteration converges to both Q-learning points. The incremental rule with one step size for all weights is
repelled from the broad-data point, the second failure in *The deadly triad*. A fitted model gives the optimal gain here
because the model class contains the truth (O11).

## Numbers the companion must reproduce

| Label | Quantity | Setting | Value | How obtained |
|---|---|---|---|---|
| O1 | Error of $\hat V_N$ and $\hat Q_N$ with the matched cost, $N \le 25$ | 400 random processes with 2 to 7 states; random, partly right and constant models | below $10^{-12}$ | iteration on the model against policy iteration on the truth |
| O1 | Theorem 20.1 with infinite values and $\gamma=1$ | 300 random shortest-path problems with 3 to 7 states, $N\le8$ | (a), (b) and (c) hold without exception; a finite $\hat{\mathcal P}v_\ast(s,a)$ alone does not give (c) | exact integers |
| O2 | Loss divided by the bound of Proposition 20.2 | the processes of the first row, $N = 1, 2, 5, 60$ | below 1 in 1,600 cases | linear solves |
| O2 | The same quotient for the process with three states in the proof | $\gamma=\frac12,\frac9{10},\frac{99}{100}$; $N=1,2,5,40$ | 1 | exact fractions |
| O4 | $S_N$; first input and value at $x = 0.9$, $N = 1$; $\hat Q_3 - q_\ast$ at $(0,\frac12)$ | Example 20.1 with infinite cost for $\lvert x\rvert > 1$ | $\lvert x\rvert \le (\frac23)^N$; $-0.8$ and 2.11 (optimal: $-0.45$ and 1.62); $\frac1{52}$ | grid search, constrained minimization |
| O6 | $\beta$ up to which the untuned gain has finite cost | Example 20.3, $\gamma = 1$; 0.9 | 1.9446439; 2.0641419 | root finding |
| O6 | $\beta$ with a definite cost; with a semidefinite matched cost | $\gamma = 1$ | above 0.3539132; from 0.9171414 to 1.4612873 | root finding; the first also by iterating the map |
| O6 | $\beta$ for which weights without cross term suffice, tied terminal cost | $\gamma = 1$; 0.95; 0.9; 0.8 | $(0.7550, 1.2397]$; $(0.7330, 1.2710]$; $(0.7074, 1.3095]$; $(0.6408, 1.4195]$ | search for weights, and the frequency criterion |
| O6 | The frequency criterion, in both directions | models with 1 to 4 states: the gains of 300 random weights; 300 random stable loops that satisfy it | no exception; the weights built in the proof return the gain up to $10^{-9}$ | Riccati solver |
| O7 | Cost over optimum for seven values of $\beta$ | Example 20.3, $\gamma = 1$ | next table | search over the reachable gains, and directly over the weights |
| O8 | Error of the gain with $N = 1$, $\hat R = 1$ and the terminal matrix in the proof of Proposition 20.4 | $\beta = 0.76, 0.9, 1.5, 2, 4$ | below $10^{-12}$, and $0<\kappa<1/\beta$ | against the true Riccati solution; 300 random problems test 20.3 (a) and 20.4 |
| O9 | Learned gains and costs | Example 20.3, $\beta = 1.2$, $\gamma = 0.9$ | table above | fitted Q iteration with exact moments, and root finding |
| O9 | Contraction factor of fitted Q iteration; largest real part of the averaged incremental update | near data; broad data | 0.300 and $-0.213$; 0.831 and $+3.32$ | linearization |
| O9 | Cost over optimum from 500 sampled transitions near the policy | six seeds | below 1.002 | fitted Q iteration on samples |
| O10 | Least mean squared residual; that of the untuned weights | broad data | 2.986194, with the gain and cost in the table above; 11.7323 | search over state weights of rank one, where the minimum lies; other searches approach it slowly and stop early |

| $\beta$ (O7) | 0.3 | 0.5 | 0.7 | 0.9 | 1.2 | 1.5 | 2.0 |
|---|---|---|---|---|---|---|---|
| Untuned | 1.6921 | 1.2464 | 1.0718 | 1.0071 | 1.0286 | 1.2289 | unstable |
| Best weights without cross term, tied | 1.2991 | 1.0695 | 1.0028 | 1 | 1 | 1.0093 | 1.0605 |

Cost over optimum is the quotient of the traces of the cost matrices, which is the average over
$x_0\sim\mathcal N(0,I)$. Up to $\beta=0.7550$ the last row is an infimum, approached as $\hat R\to0$.

<details><summary>Rows for the exercises (they give the answers, so try the exercises first)</summary>

| Label | Quantity | Setting | Value | How obtained |
|---|---|---|---|---|
| O1 | P4 with a model that always predicts A: optimal costs; $q_\ast$ and matched cost of (A, stay), (A, switch), (B, stay), (B, switch) | $\gamma = 0.9$, staying in B costs $-1$ | $-9$ in A, $-10$ in B; $-8.1, -9, -10, -8.1$; $0, -0.9, -1.9, 0$ | exact fractions |
| O3 | Example 20.1: $P$, $K$, matched cost | $\gamma = 1$ | $2$, $\frac12$, $-5x^2 - 4xu + 2u^2$ | exact fractions |
| O3 | Fixed points of the model's map; gains; slopes | the same | 2 and 7; $\frac12$ and $\frac43$; $\frac94$ and $\frac49$ | exact fractions, difference quotients |
| O3 | Cost of gain $\frac43$ over the optimum; terminal weights 2.01 and 1.99 | the same | $\frac{41}{16}$; value 7; unbounded from $N = 8$ | simulation, iteration |
| O3 | Discount below which the matched value attracts | the same plant | 0.2969409 | root finding; iteration on both sides |
| O5 | Matched cost as `[[xx, xu], [xu, uu]]`; determinant | Example 20.2 | $[[7+3\sqrt5, 2+\sqrt5], [2+\sqrt5, 1]]$; $-(2+\sqrt5)$ | from the definition |
| O5 | The same with $\Lambda = -2x^2$; matched cost of $u = -4x$ | Example 20.2 | $[[7+3\sqrt5, 4+\sqrt5], [4+\sqrt5, 3]]$; $\sqrt5$; $(7-5\sqrt5)x^2$ | from the definition |
| O5 | Coefficients $\sigma$ of $\Lambda = \sigma x^2$ between which the cost is definite | Example 20.2 | $-(2+\sqrt5)$ and $-1$ | zeros of the determinant |
| O11 | Transitions that give the optimal gain, without noise | $\beta = 0.3, 1.2, 2$ | 3 for the model, 6 for a full quadratic action value | least squares |
| O12 | Exercise 6: cost of the zero controller; $m$ for $f = 0$ and $f = 0.5$; least cost | $a = 0.9$ | $\frac{100}{19}$; 44.8753463 and 81.5915387; 2.5494276 | Lyapunov equations and differences |

</details>

## Companion

Python with NumPy and SciPy, in `experiments/python/week20/`. The oracle script takes about 20 seconds on one core.

| File | Contents |
|---|---|
| `wrong_model_mpc.py` (core) | finite processes: `model_error`, `matched_cost`, `mpc_values`; plants: `lq_stage_cost`, `reachable`, `best_weights`, `fitted_q`, `identify`; `dare_gain` of week 13 is reused with $\sqrt\gamma A, \sqrt\gamma B$ |
| `test_wrong_model_mpc.py` (core) | tier 1: O3, O5, O8 and O1 on 20 processes; tier 2: the other rows |
| `make_fig.py` (core) | figures 1 and 2, called by `make figures` |
| `mpcrl_example.py` (only if there is room) | the constrained linear example of the 2020 paper, which the package `mpcrl` rebuilds; the `mpc` extra of `pyproject.toml` does not install that package |

## Figures

| Figure | Axes and content | Pinned by |
|---|---|---|
| 1, how much error weights absorb (core) | $\beta$ from 0.2 to 2.1 against cost over optimum: untuned, best weights, a line at 1 for the matched cost, the ranges of O6 shaded | O6, O7 |
| 2, exchange of stability (core) | the model's Riccati map of Example 20.1, the diagonal, the paths that start 0.01 above and below the matched value | O3 |
| 3, where learning goes (only if there is room) | the plane of the two gain entries: the reachable set, the optimal gains over $\beta$, the five gains of the learning table | O6, O9, O10 |

## Exercises

**1** (Compute, core). On P4, let the model predict state A whatever happens. Compute the matched cost and run $N=1,2$
by hand. What does Theorem 20.1 say about the quality of a model?

<details><summary>Answer (try it first: Chapter 1, Exercise 5, gives the optimal values as rewards)</summary>

As costs, $v_\ast = (-9, -10)$ and $q_\ast$ is $-8.1$ (A, stay), $-9$ (A, switch), $-10$ (B, stay), $-8.1$ (B, switch).
Subtract $\gamma v_\ast(A) = -8.1$: the matched costs are $0, -0.9, -1.9, 0$. One step adds $0.9 \cdot (-9) = -8.1$ back
and returns $q_\ast$, and so does every further step. The theorem says nothing about the quality of the model: this one
ignores state and input, and the policy is optimal, because the matched cost contains $q_\ast$.

</details>

**2** (Compute, core). Example 20.1 by hand: matched cost, both fixed points of the model's Riccati map, slopes. Which
one does value iteration find, and what does its gain cost on the truth? For which discounts does it find the right one?

<details><summary>Answer (try it first: the fixed-point equation is quadratic, and Fact 1 gives the slopes)</summary>

$P = 1 + P - P^2/(2+P)$ gives $P = 2$, $K = \frac12$. The matched cost is
$x^2 + 2u^2 + 2(x+u)^2 - 2(2x+u)^2 = -5x^2 - 4xu + 2u^2$. The map is $X \mapsto -5 + 4X - (2X-2)^2/(2+X)$, with the
fixed points 2 and 7. The gain is $(2X-2)/(2+X)$, which is $\frac12$ and $\frac43$. The model loops are $\frac32$ and
$\frac23$, their squares are the slopes $\frac94$ and $\frac49$. Iteration from any terminal weight above 2 finds 7. On
the truth its loop is $-\frac13$ and its cost $(1 + 2\cdot\frac{16}9)/(1 - \frac19) = \frac{41}8$, against 2.

With a discount, $P = 1 + 2K$ and $\gamma P = 2K/(1-K)$. The matched value attracts if $\gamma(2-K)^2 < 1$. At equality
$K = 2 - 1/g$ with $g = \sqrt\gamma$, which leads to $5g^3 - 7g^2 + 6g - 2 = 0$ and $\gamma = 0.296941$. Below this
discount the matched value is the larger of the two fixed points, and iteration from every terminal weight above the
smaller one finds it.

</details>

**3** (Compute, core). Example 20.2. (a) Is the matched cost definite? (b) For which $\Lambda=\sigma x^2$ does the
rotation make it positive definite? (c) Can weights without cross term stabilize the truth? (d) Drop the terminal cost,
let $N\to\infty$ and try $u=-4x$.

<details><summary>Answer (try it first: the determinant is a quadratic polynomial in the storage coefficient)</summary>

(a) No: $P = 2+\sqrt5$, and the determinant is $-(2+\sqrt5)$. (b) The rotation subtracts $\sigma$ from the entries $xu$
and $uu$. With $y = -\sigma$ the determinant is $-(2+\sqrt5) + (3+\sqrt5)y - y^2$, with the roots 1 and $2+\sqrt5$, so
$-(2+\sqrt5) < \sigma < -1$. The value is then $(2+\sqrt5+\sigma)x^2$, and the gain is still the optimal one,
$\varphi = (1+\sqrt5)/2$. (c) No. On the model they give gains in $[0,1)$, so the true loop $2 - K$ lies in $(1,2]$;
Proposition 20.4 says the same, since the true gain has $d = 1 - \varphi < 0$. (d) The model loop is $-3$, and each step
costs $(7-5\sqrt5)\hat x^2 < 0$, so the total is $-\infty$. In general $N$ steps of a policy cost
$v_\ast(s) - \gamma^N\mathbb E v_\ast(\hat s_N)$ plus terms that are not negative and vanish under $\pi_\ast$. So
$\pi_\ast$ is best among all policies for which the limit superior of $\gamma^N\mathbb E v_\ast(\hat s_N)$ is not above
its limit under $\pi_\ast$. Here that limit is 0, and under $u = -4x$ the expression grows without bound.

</details>

**4** (Prove, core). Example 20.3 with $\gamma=1$. Let $t$ and $d>0$ be trace and determinant of a stable model loop
$\hat A-\hat BK$. Show that the frequency criterion reads $1+t+d\ge4\sqrt d$. What happens at the two ends of the range
$(0.7550,1.2397]$?

<details><summary>Answer (try it first: the difference of the two squared moduli is affine in the cosine)</summary>

On $z = e^{i\omega}$ with $c = \cos\omega$: $\lvert z^2 - tz + d\rvert^2 = 4dc^2 - 2t(1+d)c + t^2 + (1-d)^2$ and
$\lvert z^2 - 2z + 1\rvert^2 = 4(1-c)^2$. The first minus $d$ times the second is affine in $c$. At $c = 1$ it is
$(1+d-t)^2$, at $c = -1$ it is $(1+t+d)^2 - 16d$. A stable loop has $1 + t + d > 0$, so the condition is
$1 + t + d \ge 4\sqrt d$. At the lower end $d = 0$: the weight on the input tends to zero. At the upper end equality
holds at $\omega = \pi$, and only singular state weights remain.

</details>

**5** (Implement, core). Take $N=1$ and a full quadratic stage cost. Show that the model plays no role. How many
noise-free transitions does fitted Q iteration then need on P2, and how many does fitting the model need? Check both
counts with `fitted_q` and `identify`.

<details><summary>Answer (try it first: count the coefficients)</summary>

$Q_\theta = c_\theta + \gamma\hat{\mathcal P}F$ is a full quadratic form plus a fixed quadratic form, so it can be any
quadratic form in $(x,u)$, whatever the model. It contains $q_\ast$, and fitted Q iteration becomes exact value
iteration on the truth. A form in three variables has 6 coefficients, so 6 transitions in general position suffice. The
model has the 6 numbers of $[A \enspace B]$, but each transition gives two equations, so 3 transitions suffice.

</details>

**6** (Extend, only if there is room). With state feedback and noise of full rank, every stabilizing gain at which the
gradient of the cost vanishes is optimal. Now let $x^+=ax+u+w$ with $0<\lvert a\rvert<1$, measure $y=x+v$ (independent
noises of variance 1), and use $z^+=fz+gy$, $u=hz$ with $\lvert f\rvert<1$. Show that $g=h=0$ is stationary for the
average of $x^2+u^2$, and find the Hessian in $(g,h)$.

<details><summary>Answer (try it first: what does the controller do when only one of g and h is zero?)</summary>

If $g = 0$ or $h = 0$, the input is zero in steady state and the cost is $1/(1-a^2)$. So both pure second derivatives
and the gradient vanish, and the Hessian is `[[0, m], [m, 0]]`. To first order in $gh$ the input is
$u = gh(z-f)^{-1}(x+v)$ with $z$ the shift, and
$m = \frac1\pi\int_{-\pi}^{\pi}\mathrm{Re}\frac{1}{\lvert z-a\rvert^2(z-a)(z-f)}d\omega = \frac{2a^2}{(1-a^2)^2(1-af)}$
with $z = e^{i\omega}$. The eigenvalues are $\pm m$, so the zero controller is a strict saddle for every $f$: a gradient
method that starts there does not move, although the cost is $\frac{100}{19}$ and the optimum 2.5494 for $a = 0.9$.
Tang, Zheng and Li (2023) prove the analogue in continuous time, where the Hessian is either indefinite or zero (Theorem
4.2 of the arXiv version). The statement on state feedback is Corollary 4 of Fazel et al.
([1801.05039](https://arxiv.org/abs/1801.05039)), who have a random initial state in place of the noise.

</details>

## Traps

| Misleading statement | What is true | Source |
|---|---|---|
| Reinforcement learning makes MPC with a wrong model optimal | Only existence is proved. A parameter that realizes the matched cost "is clearly not guaranteed to exist, and does not exist in most non-trivial practical cases", and the updates "yield no guarantee to find the global optimum of the parameters" | Gros and Zanon 2020, Sections III and IV-B |
| So the model does not matter | Theorem 20.1 also holds for a model that ignores its input (Exercise 1). The model matters as soon as the cost is restricted, learned or left alone | Propositions 20.2 and 20.4 |
| Stability of the model under $\pi_\ast$ is enough to drop the terminal cost | It makes $\pi_\ast$ best among the policies for which the limit superior of $\hat\gamma^N\mathbb E v_\ast(\hat s_N)$ is not above its limit under $\pi_\ast$. Another policy can do better, as in Example 20.2 | Exercise 3; the statement is Theorem 2 of the 2024 paper, arXiv version 2 |
| Weights absorb gain errors from 0.755 to 1.240 | Only for $\gamma = 1$ and a tied terminal cost. With a free terminal matrix there is no upper end | O6; proof of Proposition 20.4 |
| Weights with the least Bellman error control best | On broad data they cost 86.93 times the optimum. Q-learning "will in general not deliver the best performance that can be attained with the selected parametrization" | O10; Zanon and Gros 2021, Section V-B |
| $\delta$ contains the stage cost of the scheme, as printed in equations (32) to (34) | Then the true cost enters nowhere, and the mean of $\delta$ is $\gamma e_{V_\theta}$ alone. Use the observed cost, as Section IV of the 2024 paper does | Gros and Zanon 2020, arXiv version; Proposition 20.5 |
| MPC keeps its constraints while it learns | The 2020 scheme relaxes them. A guarantee needs a model set that contains every real transition; see Weeks 18 and 25 | Gros and Zanon 2020, Section IV-C; Zanon and Gros 2021 |

## Reading order

| Source | Read | For | Access |
|---|---|---|---|
| Gros and Zanon 2020, [1904.04152](https://arxiv.org/abs/1904.04152) | Sections II, VI-A, VI-B | the theorem, the linear case, Example 20.1 | free, `[in-kb]` |
| Kordabad, Zanon and Gros 2024, [2210.04302](https://arxiv.org/abs/2210.04302) | Section III | the undiscounted scheme, the variant without terminal cost | free, `[in-kb]` |
| Zanon and Bemporad 2022, [2003.10166](https://arxiv.org/abs/2003.10166) | Section III | a cost with cross term for a given gain | free |
| Chapter 5 | *The deadly triad* | why the incremental rule can diverge | this guide |
| Zanon and Gros 2021, [1906.04005](https://arxiv.org/abs/1906.04005) | Section V | limits of Q-learning, what safety needs | free, `[in-kb]` |
| Reiter et al. 2026, [2502.02133](https://arxiv.org/abs/2502.02133) | Sections VIII, X | the survey's map of methods and theory | free, `[in-kb]` |
| Anand, Sawant, Reinhardt and Gros 2026, [2501.06086](https://arxiv.org/abs/2501.06086) | Section IV | when a model suffices with the cost unchanged; leads to Weeks 21-22 | free |
| Tang, Zheng and Li 2023, [2102.04393](https://arxiv.org/abs/2102.04393) | Section 4 | Exercise 6 | free |

## Your choices

| Decision | Options | Recommended, and why |
|---|---|---|
| Core question | the roadmap's; or: which costs make MPC optimal on a wrong model, how much model error can ordinary weights absorb, and when is it better to fit the model? | The second. The present wording takes for granted that tuning reaches the optimum. For *Write*: "Wrong models, right costs" |
| Code | a small MPC with misspecified dynamics; or: Theorem 20.1 on a finite process, the range of $\beta$, and no tuning against tuned weights against a fitted model | The second. Each part has a number to reproduce |
| Learning signal | fitted Q iteration; the incremental rule of the 2020 paper; a policy gradient | Fitted Q iteration on data near the policy. It converges for both data sets of O9 |
| Extend: `mpcrl` | rebuild its example; leave it out | Leave it out of the core. It adds a solver stack and no statement |
| Capstone option 1, if it is chosen | a Brax task as recorded; or the question "How much model error can ordinary weights absorb?" on P2 and the pendulum, against a fitted model | The question. It has a baseline, the fitted model, that can turn out better |

## How sure this is

| Statement | Source | Checked by | Not checked |
|---|---|---|---|
| Theorem 20.1 (a), (b) | published theorem, restated with the sets $S_k$ | second derivation; O1, in exact arithmetic where values are infinite | measurability is ignored |
| Theorem 20.1 (c), and the counterexample to the printed form | derived for this brief | second derivation; O1, O4 | the journal versions were not compared with arXiv |
| Counterexample to Theorem 2 of the 2024 paper as printed | derived for this brief | exact arithmetic; O5 | as above |
| Proposition 20.2, and the process that attains the bound | derived for this brief by a standard argument | second derivation; O2 | nothing further |
| Proposition 20.3 | (b) "if" for $\gamma = 1$ published; the rest derived for this brief | second derivation; O5, O6, O8 | nothing further |
| Proposition 20.4 | derived for this brief from the matrix inversion lemma | second derivation; O8 | nothing further |
| Frequency criterion | discrete form of a classical criterion; the proof is written for this brief. Willems and Van de Voorde 1977 ([doi](https://doi.org/10.1049/el:19770361)) give a criterion for one input; only the abstract was read | second derivation; O6 | whether the letter of 1977 has the same statement |
| Proposition 20.5 | derived for this brief | second derivation | nothing further |
| Learned gains (O9) | numerical experiment: one plant, one $\beta$, Gaussian data, no process noise | two methods for each point; a second program | other plants, process noise, convergence from every start |
| Residual minimizer (O10) | numerical search over weights of rank one | a second program that searches over all weights ends at the same value | no proof that the minimum is global |
| Exercise 6 | derived for this brief; the analogue in continuous time is published | second derivation; O12 | the least cost is a numerical value |
| `mpcrl` | its package page and repository, read on 2026-12-24 | not applicable | it was not installed or run |
