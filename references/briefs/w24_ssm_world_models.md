# Week 24 brief: state-space world models

**In one sentence.** A linear state-space layer that predicts the next measurement as well as possible is a Kalman
predictor, but only while measurements drive it; its free-running imagination and the loop with a controller have other
poles, and a small one-step training error makes neither of them right.

This brief minimizes: squared prediction error in training, quadratic cost in control. Status date 2026-12-24.
`roadmap.md` stays the contract; where the brief suggests a change to it, the section *Your choices* says so.

## Where it sits

Chapter 13 uses the Kalman filter without proof. The proof belongs here, and Weeks 18 and 28 cite it. The chapter needs
four earlier facts: minimal realizations of one transfer function differ by coordinates (Chapter 11, *Two views, one
system*); minimal means controllable and observable (Chapter 12, *Observability*); duality (Proposition 12.1);
convergence of the Riccati iterates (Theorem 13.2). Week 17 defines the belief, the distribution of the state given the
data. The [index page](README.md) has the plants P1 and P2 and the notation.

The plant is $x_{t+1}=Ax_t+Bu_t+w_t$, $y_t=Cx_t+v_t$, with $n$ states, known inputs, and noise covariances $W$ and
$V$. The model is a recurrence with $n_h$ states $h_t$ that predicts $y_t$ by $\hat y_t=C_hh_t$. It runs in three loops:

| Loop | Recurrence | Poles |
|---|---|---|
| 1. driven by data | $h_{t+1} = A_hh_t + B_hy_t + B_uu_t$ | eigenvalues of $A_h$ |
| 2. free-running, called imagination | the same with $\hat y_t$ in place of $y_t$ | eigenvalues of $\hat A = A_h + B_hC_h$ |
| 3. closed on the plant by $u_t = -K_hh_t$ | $(x_t, h_t)$ moves by $M$ = `[[A, -B K_h], [B_h C, A_h - B_u K_h]]` | eigenvalues of $M$ |

Most numbers use the *rotation plant* with $A$ = `[[0.9, 0.2], [-0.2, 0.9]]`, $B^\top = C$ = `(1, 0)`,
$W = \operatorname{diag}(23/40, 3/40)$ and $V = 1$.

## What to prove

The parts marked *core* make about 2,900 words of chapter prose.

### Theorem 24.1 (core): the Kalman predictor is least squares, eliminated forwards

Let $x_0$ have mean $\bar x_0$ and covariance $\Pi \succ 0$. Let the noises have mean zero and $W, V \succ 0$, and let
$x_0$ and all noises be uncorrelated. Write $\lvert z\rvert_X^2=z^\top Xz$, and let $Z_t(x)$ be the minimum over
$x_0, \dots, x_t$ with $x_t = x$ of

$$\lvert x_0-\bar x_0\rvert^2_{\Pi^{-1}}+\sum_{s\lt t}\lvert y_s-Cx_s\rvert^2_{V^{-1}}+\sum_{s\lt t}\lvert x_{s+1}-Ax_s-Bu_s\rvert^2_{W^{-1}}.$$

Start from $\hat x_0=\bar x_0$ and $\Sigma_0=\Pi$, and iterate with the *innovation* $\nu_t=y_t-C\hat x_t$:

```math
\Omega_t = C\Sigma_tC^\top+V,\quad L_t = A\Sigma_tC^\top\Omega_t^{-1},\quad
\hat x_{t+1} = A\hat x_t+Bu_t+L_t\nu_t,\quad \Sigma_{t+1} = A\Sigma_tA^\top+W-L_t\Omega_tL_t^\top.
```

1. $Z_t(x) = \lvert x-\hat x_t\rvert^2_{\Sigma_t^{-1}} + \sum_{s<t}\lvert\nu_s\rvert^2_{\Omega_s^{-1}}$.
2. If $x_0$ and the noises are jointly Gaussian, the belief given $y_0, \dots, y_{t-1}$ is normal with mean $\hat x_t$
   and covariance $\Sigma_t$, and the innovations are independent with covariances $\Omega_t$. Otherwise $\hat x_t$ is
   still the *best affine prediction*: the affine function of these data with the least mean squared error.
3. If $(A, C)$ is detectable and $(A, W^{1/2})$ stabilizable, then $\Sigma_t \to \Sigma$ and $L_t \to L$ from every
   $\Pi$, and $A - LC$ is Schur.

So the belief is the pair $(\hat x_t, \Sigma_t)$, and $\Sigma_t$ does not depend on the data. A layer has to carry only
$\hat x_t$, and its gain becomes constant.

| Hypothesis | What fails without it |
|---|---|
| $V \succ 0$ | $\Omega_t$ can be singular. $\Pi, W \succ 0$ only serve to write the sum: part 2 extends to singular ones by continuity, because $\Omega_t \succeq V$, and part 3 does not use them |
| noises uncorrelated in time | $x_t$ is no longer a state; a model of the noise has to be added to it |
| $w_t$ and $v_t$ uncorrelated | the gain has the extra term $\mathbb E(w_tv_t^\top)\Omega_t^{-1}$ |
| jointly Gaussian | a nonlinear function of the data can predict better (Chapter 13, Exercise 6) |
| $(A, C)$ detectable | an unstable mode that no sensor sees makes $\Sigma_t$ grow without bound |
| $(A, W^{1/2})$ stabilizable | the gain can tend to zero, and then the predictor stops using the data (Exercise 2) |

<details><summary>Proof (try it first: complete the square twice, once for the measurement and once for the step)</summary>

*Two squares into one.* Let $\Sigma, X \succ 0$, let $E$ be a matrix, and put $\Omega = E\Sigma E^\top + X$,
$G = \Sigma E^\top\Omega^{-1}$, $\Sigma' = \Sigma - G\Omega G^\top$. Then $\Sigma' \succ 0$, and for all $x, a, z$

$$\lvert x-a\rvert^2_{\Sigma^{-1}} + \lvert z-Ex\rvert^2_{X^{-1}} = \lvert x-a-G(z-Ea)\rvert^2_{\Sigma'^{-1}} + \lvert z-Ea\rvert^2_{\Omega^{-1}} .$$

Put $\xi = x-a$ and $\zeta = z-Ea$, so that $z-Ex = \zeta-E\xi$. The left side is a quadratic function of $\xi$ with the
matrix $H = \Sigma^{-1} + E^\top X^{-1}E \succ 0$ and its minimum where $H\xi = E^\top X^{-1}\zeta$. From
$H\Sigma E^\top = E^\top X^{-1}\Omega$ follows $HG = E^\top X^{-1}$, so the minimum is at $\xi = G\zeta$. Also
$H\Sigma' = H\Sigma - HGE\Sigma = I$, so $H = \Sigma'^{-1}$. At the minimum $\zeta - EG\zeta = X\Omega^{-1}\zeta$, and
the value is $\zeta^\top\Omega^{-1}(E\Sigma E^\top + X)\Omega^{-1}\zeta = \lvert\zeta\rvert^2_{\Omega^{-1}}$.

*Part 1.* The claim holds for $t = 0$. Minimizing over $x_t$ last gives the Bellman equation, run forwards:

$$Z_{t+1}(x') = \min_x \big( Z_t(x) + \lvert y_t - Cx\rvert^2_{V^{-1}} + \lvert x' - Ax - Bu_t\rvert^2_{W^{-1}} \big).$$

Insert the claim for $t$. The identity with $E = C$, $X = V$, $z = y_t$ turns the first two terms into the old sum, the
term $\lvert\nu_t\rvert^2_{\Omega_t^{-1}}$, and one square in $x$. That square has the center $\hat x_t + G_t\nu_t$ and
the weight $\Sigma_t'^{-1}$, with $G_t = \Sigma_tC^\top\Omega_t^{-1}$ and $\Sigma_t' = \Sigma_t - G_t\Omega_tG_t^\top$.
The identity with $E = A$, $X = W$, $z = x' - Bu_t$ then gives the minimum over $x$ of this square and the last term:
it is the square of $x' - Bu_t - A(\hat x_t + G_t\nu_t)$ with the weight $(A\Sigma_t'A^\top + W)^{-1}$. Since
$AG_t = L_t$, these are $x' - \hat x_{t+1}$ and $\Sigma_{t+1}^{-1}$.

*Part 2.* The joint density of the states and of $y_0, \dots, y_{t-1}$ is a constant times $e^{-S/2}$, where $S$ is the
sum of squares. Integrating a Gaussian over some of its variables is, up to a constant factor, the same as minimizing
the exponent over them. So the density of $(x_t, y_0, \dots, y_{t-1})$ is a constant times $e^{-Z_t(x_t)/2}$, and by
part 1 the law of $x_t$ given the data is the stated one. Integrating over $x_t$ too leaves $e^{-S'/2}$ with
$S' = \sum_{s<t}\lvert\nu_s\rvert^2_{\Omega_s^{-1}}$. The map from data to innovations is triangular with unit diagonal,
so the innovations are independent with covariances $\Omega_s$. For other distributions, the error covariance of an
affine estimate depends only on means and covariances. It is the same as in the Gaussian case, where $\hat x_t$ is
affine and is the conditional mean, hence the best estimate of all.

*Part 3.* The recursion for $\Sigma_t$ is the Riccati recursion of Theorem 13.1 with $(A^\top, C^\top, W, V)$ in place
of $(A, B, Q, R)$ and $\Pi$ in place of the terminal weight. By duality the two hypotheses are those of Theorem 13.2 for
these four matrices, and that theorem holds for every terminal weight. The gain is $L^\top$, so the stable matrix is
$A^\top - C^\top L^\top = (A - LC)^\top$. ∎

</details>

### Theorem 24.2 (core): the best linear recurrence is this predictor

Let $\Sigma$ and $L$ be the limits of Theorem 24.1, and start there: $\Pi=\Sigma$, $\bar x_0=0$, $u=0$,
$\Omega=C\Sigma C^\top+V$. A recurrence with $h_0=0$ has the impulse response $g_i=C_hA_h^iB_h$, the predictor
$g_i^\ast=C(A-LC)^iL$. Put $\delta_i=g_i-g_i^\ast$ and $D_i=\delta_i+\sum_{j<i}\delta_jCA^{i-1-j}L$.

1. $\mathbb E\lvert y_t-\hat y_t\rvert^2 = \operatorname{tr}\Omega+\sum_{i<t}\operatorname{tr}(D_i\Omega D_i^\top)$. So the
   one-step loss is least for all $t$ exactly when $g = g^\ast$; call such a recurrence *optimal*. Neither $A$ nor $A_h$
   has to be stable.
2. If $(A, C)$ is observable and $(A, L)$ controllable, an optimal recurrence has $n_h \ge n$. With $n_h = n$ it is the
   predictor in coordinates $h = T\hat x$: $A_h = T(A-LC)T^{-1}$, $B_h = TL$, $C_h = CT^{-1}$, and $\hat A = TAT^{-1}$.
3. Every optimal recurrence satisfies $\det(zI-\hat A)\det(zI-A+LC) = \det(zI-A)\det(zI-A_h)$. Under the
   hypotheses of part 2 the extra poles of $\hat A$ are poles of $A_h$, hence stable if the layer is.
4. Fed with its own predictions from time $t$ on, an optimal recurrence returns, for every $k \ge 1$, the best affine
   prediction $CA^{k-1}\hat x_t$ of $y_{t+k-1}$.

| Hypothesis | What fails without it |
|---|---|
| start in the steady state | the best gain varies in time, and no constant recurrence attains it |
| $(A, C)$ observable | a recurrence with fewer states is optimal too, and its imagination lacks the hidden mode (O8) |
| $(A, L)$ controllable | fewer than $n$ states suffice |
| $u = 0$ | nothing: white inputs, independent of the noises, can be added, and then $B_u = TB$ as well |

<details><summary>Proof (try it first: write both predictions as sums over the innovations, which are uncorrelated)</summary>

1. From $\hat x_{t+1} = A\hat x_t + L\nu_t$ follows $y_i = \nu_i + \sum_{j<i}CA^{i-1-j}L\nu_j$. From
$\hat x_{t+1} = (A-LC)\hat x_t + Ly_t$ follows $C\hat x_t = \sum_{i<t}g^\ast_{t-1-i}y_i$, and in the same way
$\hat y_t = \sum_{i<t}g_{t-1-i}y_i$. Hence

$$y_t - \hat y_t = \nu_t - \sum_{i\lt t}\delta_{t-1-i}y_i = \nu_t - \sum_{j\lt t}D_{t-1-j}\nu_j ,$$

and the innovations are uncorrelated with covariance $\Omega$. Since $\Omega \succ 0$ and $D_i - \delta_i$ contains only
earlier $\delta_j$, all $D_i$ vanish exactly when all $\delta_i$ do.

2. Adding $LC$ to $A - LC$ changes neither the controllability of $(A-LC, L)$ nor the observability of $(A-LC, C)$. So
$(A-LC, L, C)$ is a minimal realization of $g^\ast$, and every other one of order $n$ is similar to it. Then
$\hat A = T(A-LC)T^{-1} + TLCT^{-1} = TAT^{-1}$.

3. The determinant lemma gives $\det(zI-\hat A) = \det(zI-A_h)\det(I - C_h(zI-A_h)^{-1}B_h)$. For the predictor it reads
$\det(zI-A) = \det(zI-A+LC)\det(I - C(zI-A+LC)^{-1}L)$. The last factors agree when the impulse responses do. Under the
hypotheses of part 2 the controllable and observable part of the recurrence is similar to the predictor. So
$\det(zI-A_h) = \det(zI-A+LC)s(z)$ with a polynomial $s$, and $\det(zI-\hat A) = \det(zI-A)s(z)$.

4. The recurrence and the predictor are the same map from the sequence they are fed to the next output. Once each feeds on
its own output, both feed on the same numbers, by induction. The predictor then follows $\hat x \mapsto A\hat x$ and
returns $CA^{k-1}\hat x_t$. This is the best affine prediction, because $y_{t+k-1} - CA^{k-1}x_t$ is uncorrelated with the
data before $t$. ∎

</details>

### Proposition 24.1 (part 1 core, part 2 only if there is room): noise-free data leave poles open

Let $y$ be scalar and the data free of noise: $x_{t+1}=Ax_t$, $y_t=Cx_t$. Fix a Schur matrix $A_h$ and $B_h$ with
$(A_h, B_h)$ controllable and $n_h > n$.

1. For every monic real polynomial $q$ of degree $n_h - n$ exactly one $C_h$ gives
   $\det(zI-\hat A) = \det(zI-A)q(z)$, and with it $y_t - \hat y_t \to 0$ on every trajectory. The roots of $q$ are the
   *spare poles*. After a warm-up, in which the effect of $h_0$ dies out, the one-step loss carries no information about
   them.
2. Let also $(A,C)$ be observable, $A$ and $A_h$ without common eigenvalue, and let the states at the scored steps span
   $\mathbb R^n$. White sensor noise of variance $\eta^2$ adds $\eta^2(1+\sum_ig_i^2)$ to the loss after the warm-up. As
   $\eta\to0$ the best $C_h$ tends to the model of part 1 with the least sum, and this one has all spare poles strictly
   inside the unit circle.

| Hypothesis | What fails without it |
|---|---|
| $y$ scalar | many $C_h$ give the same poles, and the right poles no longer make the error vanish |
| $n_h > n$ | with $n_h = n$ no spare pole is left |
| no noise | with noise the best recurrence has only stable extra poles (Theorem 24.2, part 3) |
| $A_h$ Schur | the error need not decay |
| $(A_h, B_h)$ controllable | some poles of $\hat A$ are fixed |
| $(A, C)$ observable, scored states that span $\mathbb R^n$ (part 2) | the limit can lack poles of $A$ |
| no common eigenvalue (part 2) | no $T$ as below exists, and the proof fails |
| the warm-up is not scored | the errors that follow $h_0 = 0$ depend on the spare poles. If they are scored too, the best model of part 1 has all spare poles inside the unit circle without any noise (O6); one-step training then gives a stable loop in most seeds (O15) |

A loss over many steps does see the spare poles. Call the model *exact* if a matrix $T$ satisfies $TA=A_hT+B_hC$ and
$C_hT=C$. While data drive it, $\xi_t=h_t-Tx_t$ obeys $\xi_{t+1}=A_h\xi_t$; after $k$ steps of imagination the error is
$-C_h\hat A^k\xi_t$. A spare pole $\mu$ multiplies what is left of $\xi_t$ by $\mu^k$, and the one-step loss has $k=0$.
What training on one step or on many steps changes (core):

| Training data and model class | One-step loss | Loss over many steps |
|---|---|---|
| noise, and the class contains the predictor | optimum: the predictor | the same optimum (Theorem 24.2, part 4) |
| no noise, spare states | after the warm-up, leaves the spare poles open | penalizes spare poles outside the unit circle |
| class too small | an optimum of its own | another one; for $\hat y_t = \theta y_{t-1}$ on the rotation plant $\theta$ moves from 0.613 to 0.698 with four steps (O5) |

<details><summary>Proof (try it first: the numerator of the driven model decides the poles of the free-running one)</summary>

1. Put $p_h(z) = \det(zI-A_h)$, $\chi(z) = \det(zI-A)$ and $N(z) = C_h\operatorname{adj}(zI-A_h)B_h$. The determinant lemma
gives $\det(zI-\hat A) = p_h(z) - N(z)$. By the pole-shifting theorem (Sontag 1998, Section 5.1, Theorem 13) every monic
polynomial of degree $n_h$ occurs. The map from the $n_h$ entries of $C_h$ to the $n_h$ free coefficients is affine and
onto, hence one-to-one. Now let $\sigma$ be the forward shift, $\sigma y_t = y_{t+1}$. From $(\sigma I-A_h)h = B_hy$
follows $p_h(\sigma)\hat y = N(\sigma)y$, so

$$p_h(\sigma)(y-\hat y) = (p_h - N)(\sigma)y = q(\sigma)\chi(\sigma)y = 0,$$

because $\chi(\sigma)y_t = C\chi(A)x_t = 0$ by the Cayley-Hamilton theorem. The solutions of $p_h(\sigma)e = 0$ decay,
since $A_h$ is Schur. If $A$ and $A_h$ have no common eigenvalue, the Sylvester equation $TA = A_hT + B_hC$ has a
solution $T$, and such a model is exact in the sense used above: from $h_0 = Tx_0$ the error is $e_t = (C-C_hT)A^tx_0$,
which solves $p_h(\sigma)e = 0$ and $\chi(\sigma)e = 0$, so it is zero.

2. Take this $T$. After the warm-up $h_t = Tx_t$ without noise, and the error is $(C-C_hT)x_t$. It vanishes on the data
only if $C_hT = C$. Then $\hat AT = A_hT + B_hC = TA$, and $T$ is one-to-one because $(A, C)$ is observable (shown in the
proof of Proposition 24.2), so $\chi$ divides $\det(zI-\hat A)$. Hence the models without error are those of part 1.

With $s_t$ added to $y_t$ the prediction error gains $s_t - \sum_ig_is_{t-1-i}$, whose variance is the stated one. It is a
strictly convex quadratic function of $C_h$, because $(A_h, B_h)$ is controllable. So for $\eta \to 0$ the best $C_h$ tends
to the model of part 1 for which it is least.

By Parseval's identity $1 + \sum_ig_i^2$ is the mean over the unit circle of $\lvert 1 - \sum_ig_iz^{-i-1}\rvert^2$, which
is $\lvert\chi q/p_h\rvert^2$. So $q$ has the least norm $\lVert q\rVert$ among the monic polynomials of its degree, for the
weight $\lvert\chi/p_h\rvert^2$. Let $q(z_0) = 0$ and $q = (z-z_0)r$. Then $q$ is orthogonal to $r$, which has lower
degree. On the circle $\lvert zr\rvert = \lvert r\rvert$, and $zr = q + z_0r$, so
$\lVert r\rVert^2 = \lVert q\rVert^2 + \lvert z_0\rvert^2\lVert r\rVert^2$. Hence $\lvert z_0\rvert < 1$. ∎

*If the warm-up is scored.* The data from $x_0$ have the transform $\sum_ty_tz^{-t} = zn_0(z)/\chi(z)$ with a polynomial
$n_0$. So the errors that follow $h_0 = 0$ have the transform $zn_0q/p_h$, and the sum of their squares is the mean of
$\lvert n_0q/p_h\rvert^2$ over the circle. The last argument, with the weight $\lvert n_0/p_h\rvert^2$ averaged over the
trajectories, puts the zeros of the best $q$ inside the circle.

This is the classical argument for zeros of orthogonal polynomials on the circle. For models that use the last outputs
only ($A_h$ nilpotent), Corollary 4.1 of Usevich (arXiv:1006.3436) states that the model of least norm has all spare
poles inside the circle, with the same proof.

</details>

### Proposition 24.2 (core): the model inside the loop

1. For the Kalman predictor with $B_u = B$ and any gain $K$, the poles of $M$ are those of $A - BK$ and $A - LC$.
2. For an exact model with $B_u = TB$ they are those of $A - BK_hT$ and $A_h$. If $(A, C)$ is observable, the input cannot
   move a spare pole of $\hat A$; if one has modulus at least 1, no gain stabilizes the model. If all are inside the unit
   circle and $(A, B)$ is stabilizable, model and plant have the same LQR gain for the cost output squared plus input
   squared: $K_hT = K$.

| Hypothesis | What fails without it |
|---|---|
| exact model, $B_u = TB$ | the two groups of poles mix, and a small error can destabilize the plant (the example below) |
| $(A, C)$ observable | $T$ can lose rank, and then the model lacks modes of the plant |
| spare poles inside the unit circle | no LQR design on the model exists |
| $(A, B)$ stabilizable | no gain stabilizes the plant |

<details><summary>Proof (try it first: use the state error as a coordinate)</summary>

1. With $e = x - h$ the loop reads $x^+ = (A-BK)x + BKe$, $e^+ = (A-LC)e$.

2. With $\xi = h - Tx$ it reads $x^+ = (A-BK_hT)x - BK_h\xi$, $\xi^+ = A_h\xi$. If $Tx = 0$, then $Cx = C_hTx = 0$ and
$TAx = A_hTx + B_hCx = 0$. So the kernel of $T$ is invariant under $A$ and lies in the kernel of $C$, and observability
makes $T$ one-to-one. Next, $\hat AT = A_hT + B_hC = TA$. So the range of $T$ has dimension $n$, is invariant under
$\hat A$, carries the poles of $A$, and contains the columns of $B_u = TB$. The input has no effect on the quotient by this
range, where $\hat A$ has the spare poles. If they are stable, then $(\hat A, B_u)$ is stabilizable, as $(A, B)$ is.
An eigenvector $v$ of $\hat A$ for an eigenvalue of modulus at least 1 then lies in the range of $T$, so $v = Tw$ with an
eigenvector $w$ of $A$, and $C_hv = Cw \ne 0$ by observability. So $(\hat A, C_h)$ is detectable, and Theorem 13.2 applies
to the model. Started at $h = Tx$ the model gives the outputs of the plant for every input, so the two optimal inputs
agree: $K_hTx = Kx$. ∎

</details>

*Example (core).* Take two exact three-lag models of the noise-free rotation plant, one with spare pole 1.3 and one with
the spare pole of the least-norm fit (Exercise 3). In each let the last entry of $B_u$ be wrong by $10^{-3}$ (coordinates
in O7). Both have the same one-step error, and both LQR designs look stable on their own model. The first design
destabilizes the plant (O7). With spare pole 1.1 it does not, so this is an example and not a theorem.

### To state without proof (core, one paragraph each)

*Selective layers.* The layer S4 (arXiv:2111.00396) discretizes a linear differential equation with the bilinear rule. In
Mamba (arXiv:2312.00752) the step size and the input and output maps depend on the current input, so the layer is linear
in its state but varies with time, and Theorem 24.2 does not apply. For a linear plant with Gaussian noise, by Theorem
24.1, the best gain may depend on which measurements arrive, never on their values (Exercise 4). The layers themselves
belong to the companion repository `post_transformers`.

*Nonlinear plants.* Andrieu et al. (arXiv:2611.09217) feed the output of $\dot x = f(x)$, on a compact set and without
input or noise, into a contracting recurrence with a large gain, for example an S4 layer. Its state converges to a
function of $x$ (Theorem 3.4). If the output and its derivatives up to some order determine $x$, this function is
one-to-one, given enough latent dimensions and a rank condition (Theorem 3.7). Only loop 1 is covered.

*Published world models.* Drama, R2I and Krinner et al. (arXiv:2410.08893, 2403.04253, 2502.20168) use such layers as
the recurrent part of a world model like Dreamer, which trains its policy on imagined rollouts (Week 22). They train up
to 9 (R2I) and 10 times (Krinner et al.) faster than DreamerV3; imagination stays sequential, because each action needs
the imagined state. S4WM (arXiv:2307.02064, Table 1, Four Rooms) shows loops 1 and 2 side by side: a recurrent, a
Transformer and an S4 model have mean squared errors 1.5, 2.4 and 1.7 in reconstruction, and 219, 224 and 44 over 500
imagined steps. I found no guarantee for the closed loop of a trained deep model of this kind (search of December 2026).

## Numbers the companion must reproduce

`python references/briefs/oracles/w24_ssm_world_models.py` recomputes rows O1 to O10 in about 15 seconds. Rows O11 to O16
need training in JAX and are not in the script; *Companion* defines their models and the losses A and B.

| Label | Quantity and setting | Value | How obtained |
|---|---|---|---|
| O1 | P2 with $u = 0$, $C$ = `(1, 0)`, $W = 0.1I$, $V = 1$, $\bar x_0 = 0$, $\Pi = I$, data 1, 2, 2, 4, 3, 5, 7, 6: $\hat x_8$; minimum of $Z_8$; steady $L$; spectral radius of $A - LC$ (below only *radius*) | (7.429640, 0.810037); 5.048165; (0.783524, 0.205395); 0.649516 | recursion; one least-squares solve for all states |
| O2 | P1, $C = W = V = 1$: $\Sigma$, $L$, three loops | folded in Exercise 1 | iteration |
| O3 | Rotation plant: $\Sigma$; $\Omega$; $L$; poles of loops 1, 2, and 3 with the LQR gain for $y^2 + u^2$ | diag(1, 1/2); 2; (9/20, -1/10); 1/2, 17/20; 9/10 ± i/5; 0.388737, 1/2, 17/20, 0.883721 | exact fractions; iteration |
| O4 | Rotation plant, $\hat y_t = y_{t-1}$: loss at $t$ = 1, 2, 3 and in the limit; optimum | 2.605, 2.61345, 2.6245505, 2.693607; 2 | Theorem 24.2; propagated covariances, also on 40 random plants; optimum from the joint covariance of 31 outputs |
| O5 | Rotation plant: mean squared error of the fed-back predictor at $k$ = 1, 2, 4, 8, 16, 32; variance of $y$; best $\theta$ for one step and for the mean over four | 2, 2.405, 2.894271, 3.061046, 3.364292, 3.474991; 3.481735; 0.613180, 0.698078 | projection on the last 200 outputs |
| O6 | Exact three-lag models, spare pole of the least-norm fit | folded in Exercise 3 | exact fractions; least squares; 300 random models with noise, 300 with the warm-up scored |
| O7 | The two models of the example, with $A_h$ = `[[0, 1, 0], [0, 0, 1], [0, 0, 0]]`, $B_h = (a_1, a_2, a_3)^\top$ of Exercise 3, $C_h$ = `(1, 0, 0)`, exact $B_u = (1, -0.9-\mu, 0.9\mu)^\top$: 16-step over one-step error for white inputs; radius of $M$; norm of $K_h$. Input per unit of the spare mode 1.3; radius with spare pole 1.1 | 678.885 and 4.7358; 1.221467 and 0.883598; 2355 and 1.05. 998.7; 0.8528 | simulated impulse responses of plant and model; eigenvalues; Proposition 24.2 on 100 random models |
| O8 | $A = \operatorname{diag}(0.5, 0.9)$, $C$ = `(1, 0)`, $W = I$, $V = 1$: optimal recurrence with one state, $A_h$ and $B_hC_h$; its free-running pole | 0.234436, 0.265564; 0.5 (0.9 is missing) | impulse responses |
| O9 | P1, $a = 1$: no process noise; missing measurements | folded in Exercises 2 and 4 | variance recursions; all patterns of 20 arrivals |
| O10 | Duffing plant of the companion, eigenvalues of its one-step map: at the saddle; modulus at the wells | 1.0812, 0.8798; 0.9753 | differentiated Runge-Kutta step |
| O11 | Four trained models, five seeds each | table in *Companion* | training, not in the script: one hour of one core |
| O12 | A second program with five other seeds, radius of $M$: state-space A; state-space B; MLP A and B; GRU A. MLP A in both programs: largest distance of a saddle from the true one; seeds with three equilibria there | 1.02 to 5.02; 0.88 to 0.92; 0.86 to 0.90; 0.85 to 0.87. 0.23; 3 of 10 | training, not in the script |
| O13 | State-space model after 1,000 training steps instead of 3,000, A and B: 16-step error; radius of $M$ | 0.20 to 0.43 and 0.019 to 0.027; 1.10 to 2.04 and 0.90 to 0.96. Third program (O16): 0.05 to 0.21 and 0.03 to 0.05; 1.09 to 1.34 and 0.89 to 0.93 | training, not in the script: five seeds, 18 minutes |
| O14 | State-space model, loss A, trained without and with sensor noise of standard deviation 0.05: one-step error on the same clean inputs; on the same noisy inputs; radius of $M$ of the model trained with noise | 0.0031 and 0.0043; 0.030 and 0.016; 0.87 to 0.96. Second program: 0.0065 and 0.0085; 0.034 and 0.0175. Third program (O16): 0.0037 and 0.0047; 0.024 and 0.016; 0.89 to 0.91 | training, not in the script: medians of five seeds, of three in the second program |
| O15 | State-space model with another warm-up, radius of $M$ in the program of O11 and in the third program (O16): loss A, every step of a window scored; loss B, every step scored; loss A, first 16 steps not scored | 0.91 to 0.97 and 0.91 to 1.08; 0.92 to 1.03 and 0.90 to 0.98; 1.14 to 5.87 and 1.09 to 5.36 | training, not in the script: five seeds each |
| O16 | A third program, without gradient clipping and with other initial weights, state-space model with loss A and with loss B: one-step error; radius of $M$; seeds in which A has the smaller one-step error | 0.0037 and 0.0043; 1.17 to 1.43 and 0.87 to 0.91; 3 of 5 | training, not in the script: five seeds, medians of the errors |

## Companion

*Linear part (core):* `experiments/python/week24/kalman_recurrence.py` with `predictor_step`, `steady_predictor`,
`batch_least_squares`, `one_step_loss`, `lag_model` and `three_loops`. Tier-1 tests cover O1 to O9, tier 2 the random
models; the gain must agree with `dare_gain` of week 13 on the dual matrices.

*Learned part (core):* `experiments/jax/week24/duffing_world_model.py` with `trajectories`, `drive`, `imagine`, `train`,
`equilibria` and `audit`; it needs `jax` and `optax`, both in `pyproject.toml`.

| Item | Setting of O11 |
|---|---|
| Plant | $\ddot x = -0.5\dot x - x(x^2-1) + u$, Runge-Kutta step 0.1, both states measured without noise |
| Data | 400 trajectories of 128 steps, starts in $[-2, 2]^2$, random inputs in $[-1, 1]$ held for 5 steps |
| MLP (multilayer perceptron) | two hidden layers of 64 units with tanh; predicts the change from the last measurement. No memory, so there is no spare state; 4,546 parameters |
| State-space model | 8 complex linear modes inside the unit circle, driven by $(y, u)$ and read by an MLP of the same size: 16 real states for a plant with 2; 5,442 parameters. Initial moduli between 0.5 and 0.98, angles between 0 and 0.6, input weights with standard deviation 0.3 |
| Loss A | one-step squared error from the ninth prediction of a window on: the first 8 are the warm-up and are not scored (O15) |
| Loss B | mean of loss A and the squared error of a 16-step free run after 32 measured steps |
| Training | Adam, 3,000 steps, rate 0.003 with cosine decay to 2 percent of it, gradient norm clipped at 1, batches of 64 windows of 64 steps |
| Controller | LQR for $x^2 + 0.1u^2$ on the model linearized at its saddle nearest to the origin, tested on the plant linearized at the origin |
| Equilibria | search from a grid of starts: a model can misplace its saddle or have three equilibria there (for the MLP see O12), and Newton's method from a single start can end in a well |
| Errors in the next table | root mean squares of the position on 512 noise-free test trajectories, the same for all models, after 32 measured steps; medians over the seeds |

| O11: model, loss | One-step error | 16-step error | Eigenvalues of $\hat A$ outside the unit circle, at the saddle (plant: one) | Radius of $M$ |
|---|---|---|---|---|
| MLP, A | 0.0010 | 0.030 | one | 0.86 to 0.92 |
| MLP, B | 0.0024 | 0.033 | one | 0.86 to 0.91 |
| State-space, A | 0.0031 | 0.247 | two, the larger one 1.31 to 1.90 | 1.32 to 1.81 |
| State-space, B | 0.0043 | 0.011 | one; in one seed three | 0.89 to 0.96 |

In all 15 seeds of three programs the loop of the state-space model is unstable with loss A and stable with loss B (O11,
O12, O16), and in 13 of them the unstable loop has the smaller one-step error. The warm-up matters: with every step of a
window scored, the loop was stable in nine of ten seeds with loss A and in eight of ten with loss B (O15). Limits: one
plant, everything measured, small networks, at most 3,000 training steps; this does not rank architectures. A gated
recurrent network (GRU) also has spare states and stayed stable (O12): spare states allow the failure and do not force
it.

Tests: tier 1, O10 and $\hat A=A_h+B_hC_h$ by automatic differentiation in 64 bits; tier 3, one seed of O13 (165 seconds
here); tier 4, all of O13. O11 is a script.

## Figures

All three are core.

1. The unit circle and the poles of the three loops: rotation plant (O3), and spare pole 1.3 (O7).
2. Error against the number of steps $k$, logarithmic, for the two models of the example; O7 pins $k = 1$ and 16.
3. Radius of $M$ against one-step error, one point per trained model, with a line at 1 (O11).

## Exercises

All five are core.

1. P1 with $C = W = V = 1$, for $a = 2$ and $a = 1$: find $\Sigma$, $L$ and the poles of the three loops.

<details><summary>Answer (try it first: the filter is the dual of the LQR problem on P1)</summary>

Let $\varphi = (1+\sqrt5)/2$. For $a = 2$: $\Sigma = 4\Sigma - 4\Sigma^2/(\Sigma+1) + 1$ gives
$\Sigma^2 - 4\Sigma - 1 = 0$, so $\Sigma = 2+\sqrt5$ and $L = 2\Sigma/(\Sigma+1) = \varphi$. For $a = 1$:
$\Sigma = \varphi$ and $L = 1/\varphi$. Loop 1 has the pole $a - L = \varphi^{-2} = 0.381966$ in both cases, loop 2 the
pole $a$, and loop 3 the pole $\varphi^{-2}$ twice. For $a = 2$ the layer is stable and its imagination is unstable, as
it has to be.

</details>

2. P1 with $a = 1$, $C = V = \Pi = 1$ and $W = 0$: find $\Sigma_t$ and $L_t$. Which hypothesis fails?

<details><summary>Answer (try it first: work with the inverse of the variance)</summary>

$1/\Sigma_{t+1} = 1/\Sigma_t + 1$, so $\Sigma_t = 1/(t+1)$ and $L_t = 1/(t+2)$. The pair $(A, W^{1/2}) = (1, 0)$ is not
stabilizable. The predictor is a running mean. If the state moves later, although the model says that it cannot, the
estimate follows more and more slowly, because all old data keep the same weight.

</details>

3. Find all models $\hat y_t = a_1y_{t-1} + a_2y_{t-2} + a_3y_{t-3}$ that are exact on noise-free data of the rotation
   plant, and the one of least norm. Where are the spare poles?

<details><summary>Answer (try it first: multiply the characteristic polynomial by z minus the spare pole)</summary>

$(z^2 - \tfrac95z + \tfrac{17}{20})(z - \mu)$ gives
$a(\mu) = (\tfrac95 + \mu, -\tfrac{17}{20} - \tfrac95\mu, \tfrac{17}{20}\mu)$ for every $\mu$, for example
$(\tfrac{31}{10}, -\tfrac{319}{100}, \tfrac{221}{200})$ for $\mu = 1.3$. The norm is least at
$\mu = -\tfrac{1332}{1985} = -0.671$. Gradient descent on the one-step loss that starts at zero finds this model, and
training with a little sensor noise approaches it.

</details>

4. P1 with $a = 1$ and unit noises; each measurement is missing with probability one half, and the model knows when. What
   may the gain depend on? Which constant gain is best if the correction is skipped when nothing arrives? What happens if
   zeros are fed in instead?

<details><summary>Answer (try it first: Theorem 24.1 holds with a matrix C that depends on time)</summary>

With $C_t \in \lbrace 0, 1\rbrace$ the theorem gives a gain that depends on the pattern of arrivals and not on the
measured values; its mean squared error, averaged over the patterns, is 2.7013. With a constant gain $\ell$ and a gate
the error is $(\ell^2+2)/(2\ell-\ell^2)$, least at $\ell = \sqrt3-1$ with the value $1+\sqrt3 = 2.7321$. Without the
gate the layer takes a missing value for a measured zero, and its mean squared error grows linearly in time, like the
variance of the state.

</details>

5. In the example with spare pole $\mu = 1.3$, find the left eigenvector of $\hat A$ for $\mu$ and apply it to the exact
   $B_u$. Why does the wrong coefficient make an LQR design possible, and why is its gain so large?

<details><summary>Answer (try it first: in lag coordinates the matrix is a shift plus one column)</summary>

Take $\hat A$ = `[[a1, 1, 0], [a2, 0, 1], [a3, 0, 0]]` and $B_u = (1, -\tfrac9{10}-\mu, \tfrac9{10}\mu)^\top$. The left
eigenvector is $(\mu^2, \mu, 1)$, and it annihilates $B_u$: the exact model is not stabilizable. An error of $10^{-3}$ in
the last entry makes the product $10^{-3}$. Now the design exists, but it moves the spare mode through an effect that the
plant does not have. A unit of that mode takes an input of about 1,000 (O7), and the plant receives this input.

</details>

## Traps

| False or misleading | Correct | Source |
|---|---|---|
| A stable layer imagines stably | $A_h$ Schur says nothing about $\hat A$ | Exercise 1 |
| A small one-step error certifies the rollout or the controller | It certifies neither: "a good prediction can fail completely to generate a reliable simulation" | O7, O11; Schoukens and Ljung, arXiv:1902.00683, *Models for simulation or models for control?* |
| Imagination has the poles of the plant | Modes that no sensor sees can be missing, and spare states add poles | O8, Proposition 24.1 |
| The model with the smaller one-step error is the better one | Errors on different test inputs cannot be compared, and the order can change with the inputs; on equal inputs the smaller error can belong to the unstable loop | O14; O11 |
| S4 uses zero-order hold; Mamba uses it exactly and is time-invariant | S4 uses the bilinear rule, its successors S4D and S5 zero-order hold. Mamba varies with its input, and its released code approximates zero-order hold | Mamba-3, arXiv:2603.15569, Section 3.1 and Table 1 |
| State-space world models imagine faster | They train faster. In imagination the recurrent model of Dreamer (RSSM) had about ten times the throughput of S4WM | arXiv:2307.02064, Section 5.2 |
| A trained world model corrects its state like a Kalman filter | In one audited RSSM, state errors that the next observations can see mostly persisted and invisible ones decayed, "the reverse of what a Kalman filter would do" | Smolyanskiy and Shock, arXiv:2607.01736, Appendix F |
| The recursion for $\Sigma_t$ can be programmed as printed | Symmetrize $\Sigma_t$ at every step: with one output, an antisymmetric rounding error $E$ obeys $E \mapsto AEA^\top$ and can grow when $A$ is unstable | derived for this brief |

## Reading order

All are free; `[in-kb]` marks what the library holds.

1. Rawlings, Mayne and Diehl, *Model Predictive Control*, 2nd edition, Section 1.4.3: Theorem 24.1 `[in-kb]`.
2. Schoukens and Ljung, sidebar *Simulation Errors and Prediction Errors*: loops 1 and 2. Figure S9 shows both errors for
   a forced Duffing oscillator.
3. S4, Section 2: the layer `[in-kb]`.
4. Mamba-3, Section 3.1 with Table 1: the discretization rules `[in-kb]`.
5. S4WM, Section 5.3: loops 1 and 2 in a world model `[in-kb]`.
6. Drama and R2I, result tables: the layers inside complete Dreamer-like learners `[in-kb]`.
7. Andrieu et al., Section 3: loop 1 for nonlinear plants.
8. Smolyanskiy and Shock, Section 7: none of 108 offline measures predicted a failing loop.

## Your choices

| Decision | Options | Recommended, and why |
|---|---|---|
| Roadmap, *Write*: "SSM world models as linear-time state observers, and where the analogy breaks" | keep; replace by "State-space world models as state observers: which of the three loops the analogy covers" | Replace: the analogy breaks at a definite place, and linear time is not what makes a layer an observer |
| Roadmap, *Code*: compare an SSM with an MLP | one loss; two losses; also training with noise or with the warm-up scored | Two losses on the same noise-free data, warm-up not scored: the result is clear in all seeds. Add O14 and O15 only if there is room |
| Language of the learned part | JAX; PyTorch | JAX: O11 to O16 were computed with it |
| If time is short | fewer models; fewer seeds; fewer steps | One seed, 1,000 steps, state-space model with both losses |
| A GRU as third model | leave out; add | Leave out, and keep the sentence on O12: it supports a limit, not the claim |

## How sure this is

| Statement | Kind | Checked how | Open |
|---|---|---|---|
| Theorem 24.1 | textbook result (reading item 1); proof written out for this brief | second derivation; one least-squares solve (O1); a second program on 200 random problems | none known |
| Theorem 24.2 | derived for this brief from the innovations; I did not find part 1 stated elsewhere (search of December 2026) | second derivation; random plants, also unstable ones and with two outputs (O4); projections (O5); a second program on 200 optimal recurrences with extra states | none known |
| Proposition 24.1 | derived for this brief; for lag models the place of the spare poles in part 2 is published (Usevich) | second derivation; 600 random models (O6) | none known |
| Proposition 24.2 | part 1 is the textbook separation principle; part 2 derived for this brief | second derivation; 100 random models (O7) | when a small error in $B_u$ destabilizes the plant |
| O11 to O16 | numerical experiment | three programs written separately; the script does not cover them | other plants, sizes, budgets, partial measurements; the nonlinear closed loop |
| Published models and layers | read in the papers, not run again | numbers compared with the tables | whether they stabilize their plants when used as here |
