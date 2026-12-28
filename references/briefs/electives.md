# Electives after Week 28, and eight additions to Part I

**In one sentence.** Of the topics below only one is ready to become a chapter, the part of elective E-D (sim-to-real
transfer) that asks when to randomize a simulator, when to identify the plant and when to adapt: it has a theorem with
three exact limits, it runs on one CPU core, and the hardware block recorded for E-D does not concern it.

Status of 2026-12-24. Nothing in this file is planned work; it helps the owner to decide. `roadmap.md` stays the
contract; where this file suggests a change to it, the section *Your choices* says so.

E-A to E-D are the electives of `roadmap.md`, and `docs/plans/active/DEFERRED_IDEAS.md` records their status. Choosing
the next measurement and KL control are in neither list. Plants and games minimize cost; measurements, KL control and
Markov decision processes maximize reward. The plants P1 to P4 and Fact 2 are on the [index page](README.md), and
$\varphi = (1+\sqrt5)/2$. Labels such as A1 name the numbers that the [oracle script](oracles/electives.py) recomputes.

## Decisions at a glance

Size 1.0 is Chapter 15: about 2,700 words, four proofs, six exercises. All sizes are estimates.

| Elective | Result that would carry it | Needs | Size | Recommendation |
|---|---|---|---|---|
| E-A Multi-Agent RL | Three players who follow their own gradients can circle a unique equilibrium; in the same class of games two cannot | Weeks 12, 13, 18, 19; one CPU core, NumPy | 1.0 | Keep deferred, with a narrower focus: the settled part is control theory, and the rankings of deep methods change with the benchmark |
| E-B Constrained MDPs And Safe RL | Not examined for this file. The brief for Week 25 solves a small problem with a budget exactly. Safety-Gymnasium and OmniSafe pin older versions of Gymnasium and MuJoCo than `uv.lock`, so deep benchmarks need an environment of their own | Week 25 | open | Keep deferred: nothing here speaks for or against it |
| E-C Hierarchical RL | Actions that last several steps can speed up value iteration that starts below the optimum, and never one that starts above it | Weeks 13, 15, 16, 19; one CPU core, about 100 lines of Julia | 1.0 | Keep deferred: one exercise in Week 16 and one sentence in Week 28 carry what later weeks use |
| E-D, part 1: randomize, identify or adapt | How much uncertainty one gain, a linear controller with memory and a nonlinear one tolerate, each limit exact | Weeks 13, 17, 18; one CPU core, NumPy | 0.8 to 1.0 | Adopt as the first piece after Week 28: it has the most exact result, and nothing blocks it |
| E-D, part 2: Large-Scale Sim-To-Real | None; it is an engineering project | Isaac Lab or MuJoCo Playground, a larger GPU | open | Keep deferred until the hardware exists |
| Choosing the next measurement | One-step lookahead is optimal with one measurement left; before that it can stop too early | Weeks 17, 19; Python standard library | 1.1 | Keep deferred and record it: it applies the belief state of Week 17, and no plan names it |
| KL control | A KL penalty tilts the reference distribution exponentially; with random steps, two different problems share the name | Weeks 9, 19 | 1.0 | Drop as an elective: Chapter 9 states most of it, and one exercise adds the rest |

## E-A: Multi-Agent RL

**Claim.** Discounted dynamic programming is a contraction for one decision maker, and for two with exactly opposed
interests. With other interests an equilibrium can exist, be the only one, and still repel players who learn by gradient
steps.

**Setting.** One state, $x^+ = ax + \sum_j b_ju_j$. Player $i$ uses $u_i = -k_ix$ and pays
$J_i = \sum_t \big(q_ix_t^2 + \sum_j r_{ij}u_{j,t}^2\big)$ with $q_i, r_{ii} > 0$ and $r_{ij} \ge 0$. Only gains with
$\lvert\mu\rvert < 1$ count, where $\mu = a - \sum_j b_jk_j$. An *equilibrium* is a choice of gains that no player can
improve alone. In *gradient play* every player lowers its own cost, $\dot k_i = -c_i\partial J_i/\partial k_i$ with a rate
$c_i > 0$.

**Theorem A.** (a) If no player pays for another player's input ($r_{ij} = 0$ for $i \ne j$), gradient play approaches
the set of equilibria, for any number of players. (b) With two players it has no periodic orbit. (c) Take three players
with $b_j = 1$, equal rates and stage costs $x^2/18 + u_i^2 + u_{i+1}^2/4$, indices modulo 3. At $a = 7/4$ the only
equilibrium, $k_i = 1/3$, has a pair of imaginary eigenvalues. For $a$ slightly above $7/4$ their real part is positive,
and from nearby unequal gains gradient play settles on a periodic orbit around the equilibrium (a Hopf bifurcation).

<details><summary>Proof (try it first: divide out the positive factor that all players share, then look for a potential, a divergence and a circulant matrix)</summary>

Put $D = 1-\mu^2$ and $s_i = q_i + \sum_j r_{ij}k_j^2$. Then $J_i = s_ix_0^2/D$. Since $\partial D/\partial k_i = 2\mu b_i$,

$$\frac{\partial J_i}{\partial k_i} = \frac{2x_0^2}{D^2}F_i, \qquad F_i = r_{ii}k_iD - b_i\mu s_i, \qquad \frac{\partial F_i}{\partial k_i} = r_{ii}D + b_i^2s_i > 0 .$$

The last inequality says that $J_i$ has one minimum in $k_i$, so a rest point of gradient play is an equilibrium.

(a) Let $\Phi = \sum_j \log s_j - \log D$ with $s_j = q_j + r_{jj}k_j^2$. Then
$\partial\Phi/\partial k_i = \partial\log J_i/\partial k_i$, so
$\dot\Phi = -\sum_i c_iJ_i(\partial\Phi/\partial k_i)^2 \le 0$, with equality only at equilibria. $\Phi$ tends to infinity
where $\lvert\mu\rvert \to 1$ and where some $\lvert k_j\rvert \to \infty$. So an orbit stays in a compact set and
approaches the set of equilibria.

(b) The factor $2x_0^2/D^2$ is the same for both players, so it changes the speed and not the orbits. The field
$(-c_1F_1, -c_2F_2)$ has the divergence $-\sum_i c_i(r_{ii}D + b_i^2s_i) < 0$ on the strip $\lvert\mu\rvert < 1$, which is
convex. Bendixson's criterion excludes periodic orbits.

(c) At equal gains $s = \frac1{18} + \frac54k^2$. The values $k = \frac13$, $\mu = \frac34$, $D = \frac7{16}$,
$s = \frac7{36}$ give $kD = \mu s = \frac7{48}$, an equilibrium. The Jacobian of $-F$ is circulant. On $(1,1,1)$ its
eigenvalue is $-\frac{91}{48}$. On $v = (1,\omega,\omega^2)$ with $\omega = e^{2\pi i/3}$, and on the conjugate vector, it is
$\frac74\mu k - D \pm i\frac{\sqrt3}4\mu k$, which is $\pm i\frac{\sqrt3}{16}$ here. Along the branch of equal gains
$\frac3{16}dk + \frac{25}{36}d\mu = 0$ and $da = d\mu + 3dk$, so $d\mu/da = -\frac9{91}$ and $dk/da = \frac{100}{273}$.
The real part $\frac74\mu k - 1 + \mu^2$ therefore grows with $a$ at the speed $\frac{25}{91}$. Write the gains as the
equilibrium plus $2\operatorname{Re}(zv)$ plus terms of second order in $z$. Computer algebra gives the normal form
$\dot z = \lambda z + cz\lvert z\rvert^2$ with $\operatorname{Re}c = -\frac{3555}{728}$ at $a = \frac74$. This is negative, so
the periodic orbits exist for $a > \frac74$ and attract. To leading order each gain swings by $4\lvert z\rvert$ from peak to
peak, with $\lvert z\rvert^2 = \frac{25}{91}(a - \frac74)/\frac{3555}{728}$.

There is exactly one equilibrium for every $a$ with $0 < a \le 10$. By $k_iD = \mu s_i$ every $k_i$ has the sign of
$\mu$, and then $a > 0$ forces $\mu > 0$. With $\beta = 1/\mu - \mu$ the equations are
$\beta k_i = \frac1{18} + k_i^2 + \frac14k_{i+1}^2$. *Equal gains:* here $\mu = a - 3k$. The function
$\beta k - \frac1{18} - \frac54k^2$ of $k$ is negative where $k = 0$ or $\mu = 1$, tends to infinity as $\mu \to 0$, and
has the derivative $\beta + 3k(1+\mu^{-2}) - \frac52k > 0$. So it has one zero. *Unequal gains:* write
$k_j = p + 2\operatorname{Re}(z\omega^j)$ with $z \ne 0$. The mean of the three equations is
$\beta p = \frac1{18} + \frac54(p^2 + 2\lvert z\rvert^2)$, and their first Fourier coefficient is
$\beta z = (1 + \frac\omega4)(2pz + \bar z^2)$. The second gives
$\lvert z\rvert^2 = 4p^2 - \frac{56}{13}\beta p + \frac{16}{13}\beta^2$. With this the first is a quadratic equation in
$p$ with the discriminant $\frac9{169}(\beta^2 - \frac{845}{18})$. So $\beta > 6.8$ and $p \ge \frac{20}{39}\beta$,
which gives $a > 3p > 10$. ∎

</details>

The theorem is about continuous time, and the number $7/4$ needs equal rates. With one state, gradient descent of two
players converges (Salizzoni and Kamgarpour 2025, [doi](https://doi.org/10.1109/LCSYS.2025.3574107); I read only the
abstract). With two states, two players already cycle in the simulations of Mazumdar et al. I did not find an exact
threshold stated elsewhere (search of December 2026).

| Label | Quantity | Value |
|---|---|---|
| A1 | Game of (c) at $a = 7/4$: gains; cost of each player; eigenvalues after division by $2x_0^2/D^2$ | $\frac13$; $\frac49x_0^2$; $-\frac{91}{48}$ and $\pm i\frac{\sqrt3}{16}$ |
| A2 | The same at $a = 1.76$: number of equilibria; peak-to-peak size of each gain on the orbit | one; 0.0955 (normal form: 0.0949) |
| A3 | The same game solved backward in time, by the coupled Riccati recursion: its fixed point attracts up to | $a = 1.729704$ |
| A4 | Zero-sum game with one state and the Bellman operator $TJ = \min\lbrace\max\lbrace0, \gamma(J-1)\rbrace, \gamma(J+1)\rbrace$, $\gamma = \frac34$, value 0. Policy iteration from $J = 2$ in which both players improve at once and the new pair is evaluated | $-3, 3, -3, 3, \dots$; for $\gamma < \frac12$ it reaches 0 |
| A5 | First game printed in Mazumdar et al., equation (5): eigenvalues of the Jacobian of the players' gradients at the equilibrium (a negative one repels) | $4.9242, 0.0471, 0.0063, 0.0001$; the paper prints $10.88, 2.02, -0.21, -0.06$ |

**Trap.** The orbit is not a failure to choose between equilibria, since there is only one. A simulation that starts from
equal gains hides it: the gains stay equal and converge. Do not test code on the two example games of Mazumdar et al.: the
printed matrices do not give me the printed eigenvalues (A5).

**Sources.** Mazumdar, Ratliff, Jordan and Sastry ([1907.03712](https://arxiv.org/abs/1907.03712)), whose Theorem 3
identifies rest points of gradient play with equilibria; Zinkevich, Greenwald and Littman 2005 for general-sum games in
which value iteration does not converge to the stationary equilibrium; Bertsekas, *Lessons from AlphaZero*, the section
on Markov games, for the failure in A4.

**Recorded plan.** `FUTURE_ENHANCEMENT` is right. The focus line begins with the least settled part (MAPPO, QMIX, MADDPG,
league training): MAPPO, a form of PPO, beats QMIX, a form of Q-learning, in the JaxMARL paper
([2311.10090](https://arxiv.org/abs/2311.10090)), and QMIX generally beats MAPPO in the SMACv2 paper
([2212.07489](https://arxiv.org/abs/2212.07489)). Until then a margin note in Week 19 is enough: the unification covers
one decision maker, or two with exactly opposed interests; for the two, value iteration still contracts, but the policy
iteration that improves both at once, which is Newton's method, can cycle (A4).

## E-C: Hierarchical RL

**Claim.** An action that lasts several steps does two separate things. It carries information further in one sweep of
value iteration, which can help from below the optimum and never helps from above. It also saves decisions, and on a
linear plant with quadratic cost that saving has an exact price.

**Theorem C.** Take a finite problem with discount $\gamma < 1$ and optimal value $V^\ast$. An *option* is a policy that
is followed for at least one step, until its stopping rule ends it. Let $T_A$ be the Bellman operator with the primitive
actions, and $T$ the one that also allows a set of options; an option of $\tau$ steps counts with the mean of its
discounted rewards plus $\gamma^\tau V$ at the state it reaches. Then $TV^\ast = V^\ast$, and for every $k$:
if $V_0 \le V^\ast$, then $T_A^kV_0 \le T^kV_0 \le V^\ast$; if $V_0 \ge V^\ast$, then $V^\ast \le T_A^kV_0 \le T^kV_0$.

<details><summary>Proof (try it first: both operators are monotone, and one dominates the other)</summary>

Following an option and then acting optimally is one way to act, so its value is at most $V^\ast$. Hence
$TV^\ast \le V^\ast$, and $TV^\ast \ge T_AV^\ast = V^\ast$. For the order of the iterates use induction: if
$T_A^kV_0 \le T^kV_0$, then $T_A^{k+1}V_0 \le T_AT^kV_0 \le T^{k+1}V_0$, by monotonicity of $T_A$ and by $T_A \le T$.
The bounds by $V^\ast$ follow from monotonicity and from $T_AV^\ast = TV^\ast = V^\ast$. ∎

</details>

| Label | Quantity | Value |
|---|---|---|
| C1 | Eight states in a row, moves to a neighbour, reward 1 on reaching the goal, $\gamma = 0.9$, $V_0 = 0$: sweeps until exact | 8; with the option "walk to the goal" 1 |
| C2 | The same from $V_0 = 10$: largest error after 1, 2, 3 sweeps, with and without the option | 8.5217, 7.6217, 6.8117 |
| C3 | P1 with $a = 1$, unit noise, and the price 3 for each decision: least average cost, over the number of steps per decision | $\varphi + 2 = 3.618034$ |
| C4 | $x^+ = ax + u$, cost $x^2 + u^2$, optimal plans of $m = 1, 2, \dots$ steps from a wrong model: factor on the state per plan | true $a = \frac12$, model $a = 3$: $-2.2033, -1.9038, -1.1899, -0.6656$; true $a = 1$, model $a = 2$: $-0.6180, -1.2361$ |

**Trap.** "Options that last $d$ steps contract with the factor $\gamma^d$" is true for options alone, and their fixed
point is only the best value among options. With the primitive actions added the factor is $\gamma$ again. Nor is deciding
more often always safer: C4 shows both cases.

**Sources.** Sutton, Precup and Singh 1999 ([doi](https://doi.org/10.1016/S0004-3702%2899%2900052-1)); Mann, Mannor and
Precup 2015 ([doi](https://doi.org/10.1613/jair.4676)) for convergence rates and the gain from a low starting value; Huang
and Zhu ([2012.14925](https://arxiv.org/abs/2012.14925)) for the discounted form of C3.

**Recorded plan.** `FUTURE_ENHANCEMENT` is right. The focus line's link to receding-horizon planning holds: a plan that is
executed for $m$ steps is an option. *Skills* have less support: Nachum et al.
([1909.10618](https://arxiv.org/abs/1909.10618)) attribute most of the benefit of hierarchy in their tasks to better
exploration.

Week 16, one exercise, which its [brief](w16_nonlinear_economic_mpc.md) has in a more general form: for a linear plant
with quadratic cost, plan with the optimal terminal cost, execute $m$ moves, plan again. Show that the cost without noise
is $x^\top Px$ for every $m$. On P1 with $a = 1$ and unit noise, find the average cost, and the best $m$ if every decision
costs $p$.

<details><summary>Answer (try it first: how old is the information in step j of a plan?)</summary>

Without noise, the rest of an optimal plan is optimal for the state that it has led to, so planning again changes nothing.
With noise, the information is $j$ steps old in step $j$ of a plan. By Fact 2 the average is the mean of $\varphi + j$
over $j = 0, \dots, m-1$, which is $\varphi + (m-1)/2$. The price adds $p/m$. Comparing $m$ with its two neighbours shows
that $m$ is best when $m(m-1)/2 \le p \le m(m+1)/2$. For $p = 3$ these are $m = 2$ and $m = 3$, with the value in C3. ∎

</details>

Week 28, one sentence: for a linear plant with quadratic cost, an exact model and independent additive noise, executing
$m$ steps of each optimal plan has as its average cost the mean of the costs with latencies $0$ to $m-1$.

## E-D: Large-Scale Sim-To-Real

**Claim.** Randomization asks for one controller that works on average over many plants, identification for one that works
on the true plant, and a controller with memory can identify while it acts. On a scalar plant the limits of one gain, of
a linear and of a nonlinear controller with memory differ, and all three are exact.

**Theorem D.** Let $x^+ = ax + bu$ without noise, with known $a > 1$ and a constant $b$ that is only known to lie in
$[b_0(1-\delta), b_0(1+\delta)]$, where $b_0 > 0$ and $0 < \delta < 1$. (a) A single gain, $u = -kx$, can stabilize every
plant if and only if $\delta < 1/a$. (b) A linear controller with memory, which may also vary in time, can drive $x$ to zero
uniformly over the interval if and only if $\delta < 2a/(1+a^2)$. With $s = \delta/(1+\sqrt{1-\delta^2})$ the controller
$u_t = -\frac a{b_0}(1+s^2)x_t + as^2u_{t-1}$ does so, and both its eigenvalues have the modulus $as$ for every $b$ in the
interval. (c) A nonlinear controller with memory reaches $x = 0$ in two steps, for every $\delta < 1$.

<details><summary>Proof (try it first: in (b) the state after N steps is a polynomial in b, and its value at b = 0 is known)</summary>

(a) $\lvert a-bk\rvert < 1$ means $(a-1)/b < k < (a+1)/b$. These intervals have a common point if and only if
$(a-1)/(1-\delta) < (a+1)/(1+\delta)$, which is $\delta < 1/a$.

(b) *Necessity.* Start with empty memory. Inputs enter multiplied by $b$, so by induction $x_N = p_N(b)x_0$ with a
polynomial $p_N$ of degree at most $N$ and $p_N(0) = a^N$. Among all such polynomials the smallest possible maximum of
$\lvert p\rvert$ on the interval is $a^N/T_N(1/\delta)$, with the Chebyshev polynomial $T_N$. Since
$1/\delta = (s+1/s)/2$, this equals $2(as)^N/(1+s^{2N}) \ge (as)^N$, which does not tend to zero if $as \ge 1$.
*Sufficiency.* Insert $bu_{t-1} = x_t - ax_{t-1}$: the loop is $x_{t+1} = \big(a(1+s^2) - bk\big)x_t - a^2s^2x_{t-1}$ with
$k = a(1+s^2)/b_0$. Its two roots have the product $(as)^2$, and both have the modulus $as$ if and only if
$\lvert a(1+s^2)-bk\rvert \le 2as$, that is $a(1-s)^2 \le bk \le a(1+s)^2$. Because $1 \mp \delta = (1\mp s)^2/(1+s^2)$,
the product $bk$ runs exactly through this range. At its two ends the root is double, so
$\lvert x_t\rvert \le C(1+t)(as)^t$ with one constant $C$ for the whole interval. Finally $\delta = 2s/(1+s^2)$ increases
with $s$, so $as < 1$ is the same as $\delta < 2a/(1+a^2)$.

(c) Any $u_0 \ne 0$ reveals $b = (x_1-ax_0)/u_0$, and $u_1 = -ax_1/b$ gives $x_2 = 0$. ∎

</details>

Part (a) is the classical gain margin. For controllers with constant or periodic gains, Wu et al. prove the limit in (b)
and link it to the heavy-ball method. Part (b) needs the whole interval: for the two end plants alone, their two gains
$a/b$ used in turn reach zero.

In D1 to D3 $a = 2$, $b_0 = 1$ and the stage cost is $x^2 + u^2$; D2 and D3 take the two plants $b = 1 \pm \delta$ as
equally likely. Costs in D2, D4 and D5 are averages per step with unit noise, infinite for an unstable loop. *Extra* cost
is measured against the best gain for the true plant.

| Label | Quantity | Value |
|---|---|---|
| D1 | Limits of $\delta$: for the gain $\varphi$ that is optimal at $b = 1$; for any gain; for a linear controller with memory | $\varphi^{-2} = 0.381966$; $\frac12$; $\frac45$ |
| D2 | $\delta = 0.49$: best gain; best controller $u_t = -kx_t + cu_{t-1}$; plant known | 117.67; 14.008; 7.681 |
| D3 | $\delta = 0.51$, no noise, $x_0 = 1$, gain tuned for the cost with discount 0.95: that cost; its two loop multipliers | 399.68; 1.0209 and $-1.0171$ |
| D4 | $a = 2$, unknown $b$ with true value 1, standard error $1/\sqrt{40}$, cost $x^2 + u^2$: median extra cost of the gain that is optimal for the estimate; of the gain with the least average cost over the 95% interval (uniform law) | 0.151; 0.246 |
| D5 | $b = 1$, unknown $a$ with true value 1.05, standard error $1/\sqrt{200}$, cost $x^2 + 1000u^2$: the same two costs; the two probabilities of an unstable loop | 61.1; 61.7; then 0.313 and 0.018 |

**Trap.** A finite training cost does not show stability: in D3 the tuned gain is unstable on both plants it was trained
on. Nor does one method always win: in D4 the estimate is better, and in D5, where the optimal gain lies near the
stability limit, tuning over the interval is far safer at almost the same cost.

**Sources.** Wu, Chen, Jovanović and Georgiou ([2409.19882](https://arxiv.org/abs/2409.19882)), equation (9) and
Proposition 2; Fujinami et al. ([2502.12310](https://arxiv.org/abs/2502.12310)), Theorem 1: randomization over a
confidence set matches the leading error rate of identification, with no proved advantage for few data; Chen et al.
([2110.03239](https://arxiv.org/abs/2110.03239)), Theorem 2: for finitely many decision processes in which every state can
be reached in bounded mean time, the gap of a randomized policy with memory grows only like the square root of the
horizon, up to logarithms.

**Recorded plan.** `HARDWARE_BLOCKED` does not apply to part 1, which would prove Theorem D, plot the three costs of D2
against $\delta$, and end with one identification exercise in a simulator. Part 2 waits for a larger GPU, although the
software does not ask for one: Isaac Lab 3.1.0 needs an NVIDIA GPU of the Turing generation or newer, and without
rendering its default engine needs no RTX hardware
([installation page](https://isaac-sim.github.io/IsaacLab/main/source/isaaclab/installation.html), read 2026-12-24).
Published humanoid runs use one or two RTX 4090 ([2512.01996](https://arxiv.org/abs/2512.01996),
[2502.08844](https://arxiv.org/abs/2502.08844)), and whether useful training fits into 8 GB is untested.

Until then, Week 17 can say in one sentence that randomization with a policy that has memory is dual control with the
simulator's distribution as the prior. Week 18 can ask, as an exercise, whether the small-gain theorem gives the same
limit as (a); Chapter 10, Exercise 3 has the case $a = 2$.

<details><summary>Answer (try it first: write b as b_0 times 1 + Δ, and treat the part with Δ as an extra input)</summary>

Yes. Put $\mu = a - b_0k$. The transfer function from the extra input to $b_0u$ is $-(a-\mu)/(z-\mu)$, with the
H-infinity norm $(a-\mu)/(1-\lvert\mu\rvert)$. Since $a > 1$, this is least at $\mu = 0$, that is $k = a/b_0$, and
equals $a$ there. So the theorem allows every $\delta < 1/a$, and by (a) no gain allows more. ∎

</details>

## Choosing the next measurement

**Claim.** Choosing the next expensive measurement is dynamic programming on the belief (Week 17) with a terminal reward.
Expected improvement, knowledge gradient and information gain are its one-step lookahead for three terminal rewards.

**Theorem M.** Let $u(D)$ be the reward for stopping with the data $D$. Put $V_0 = u$ and
$V_n(D) = \max_x\mathbb E\big[V_{n-1}(D \cup \lbrace (x,y)\rbrace) \mid D\big]$, where $y$ is the random result of the
measurement $x$. (a) With one measurement left, the rule that maximizes the gain
$\mathbb E[u(D \cup \lbrace (x,y)\rbrace) \mid D] - u(D)$ is optimal. (b) This gain is the expected improvement if $u$ is
the best value seen and measurements are exact, the knowledge gradient if $u$ is the largest posterior mean, and the
mutual information if $u$ is minus the posterior entropy. (c) With more measurements left, the gain can be zero for every
single measurement although two of them together are worth something.

<details><summary>Proof (try it first: write u after the measurement minus u before it)</summary>

(a) is the definition of $V_1$; subtracting $u(D)$ does not change the maximizer. (b) With exact measurements the best
value changes from $f^\ast$ to $\max(f^\ast, f(x))$, so the gain is the mean of $\max(f(x)-f^\ast, 0)$. For the largest
posterior mean, the gain is the definition of the knowledge gradient. For minus the entropy $H$ of the unknown $\theta$,
it is $H(\theta \mid D) - \mathbb E[H(\theta \mid D, y)]$, the mutual information of $\theta$ and $y$. (c) Take two arms
with success probabilities drawn independently and uniformly, and let $u$ be the largest posterior mean. After one success
on the first arm the means are $\frac23, \frac12$. One more pull of the first arm gives $\frac34$ with probability
$\frac23$ and $\frac12$ otherwise, on average $\frac23$. A pull of the second arm gives $\frac23$ in both cases. The gain
is zero for both arms, and the same holds after a first failure. Two pulls of the second arm, however, give it the mean
$\frac34$, $\frac12$ or $\frac14$, each with probability $\frac13$. The larger of the two means is then $\frac{25}{36}$ on
average, which is $\frac1{36}$ more than $\frac23$. ∎

</details>

| Label | Quantity (two arms as in the proof) | Value |
|---|---|---|
| M1 | Expected success probability of the arm chosen after 0, 1, ..., 6 pulls | $\frac12, \frac7{12}, \frac7{12}, \frac{11}{18}, \frac{37}{60}, \frac58, \frac{113}{180}$ |
| M2 | After the first pull, whatever its result: gain of one more pull; of two more | 0; $\frac1{36}$ |
| M3 | Total number of successes as the reward: first loss against the optimum of the greedy rule, which pulls the arm with the larger posterior mean | $\frac1{360}$ at 4 pulls with random ties; $\frac1{1260}$ at 9 pulls if ties go to the arm with fewer pulls |

**Trap.** "Stop when the next measurement is not worth its price" stops after one pull, although two more can be worth
theirs (M2). Before calling a rule suboptimal, state how it breaks ties (M3).

**Sources.** Garnett, *Bayesian Optimization* ([2023](https://doi.org/10.1017/9781108348973), free on the book's website),
equation (5.18) and Chapter 7; Frazier's tutorial ([1807.02811](https://arxiv.org/abs/1807.02811)), Section 4;
Frazier and Powell 2010 ([doi](https://doi.org/10.1287/deca.1100.0190)) for the effect in M2. The evidence has limits: 61
of 65 teams beat random search in a public challenge ([2104.10201](https://arxiv.org/abs/2104.10201)), but a mostly greedy
rule is generally at least as effective as expected improvement ([1911.12809](https://arxiv.org/abs/1911.12809)).

**Recorded plan.** There is none, and Weeks 16 to 28 need nothing from this topic.

## KL control

**Claim.** Under a KL penalty the best distribution is the reference, tilted exponentially by the reward. With random
steps, two problems share that name, and only one of them respects the dynamics.

**Theorem K.** Let $\pi_0 > 0$ be a distribution on a finite set, $r$ a reward and $\alpha > 0$. (a) With
$Z = \sum_y\pi_0(y)e^{r(y)/\alpha}$ and $\pi^\ast = \pi_0e^{r/\alpha}/Z$, every distribution $\pi$ satisfies
$\mathbb E_\pi[r] - \alpha\mathrm{KL}(\pi \Vert \pi_0) = \alpha\log Z - \alpha\mathrm{KL}(\pi \Vert \pi^\ast)$. (b) Let
the action $y$ lead to a random state $s'$ with value $V(s')$. If the penalty is on the action only, the best value is
$\alpha\log\sum_y\pi_0(y)e^{r(y)/\alpha}\exp(\mathbb E[V(s') \mid y]/\alpha)$. If the law of $s'$ may be tilted at the same
price, it is $\alpha\log\sum_y\pi_0(y)e^{r(y)/\alpha}\mathbb E[\exp(V(s')/\alpha) \mid y]$, which is larger unless $V(s')$
is determined by $y$.

<details><summary>Proof (try it first: insert the formula for the tilted distribution into its KL divergence)</summary>

(a) $\alpha\mathrm{KL}(\pi \Vert \pi^\ast) = \alpha\sum_y\pi(y)\big(\log\pi(y) - \log\pi_0(y) - r(y)/\alpha + \log Z\big)$,
which is $\alpha\mathrm{KL}(\pi \Vert \pi_0) - \mathbb E_\pi[r] + \alpha\log Z$. So the maximum is $\alpha\log Z$, and
only $\pi^\ast$ attains it. (b) For the first value use (a) with the reward $r(y) + \mathbb E[V(s') \mid y]$. For the
second use (a) on the pairs $(y, s')$ with the reference $\pi_0(y)P(s' \mid y)$ and the reward $r(y) + V(s')$. Jensen's
inequality compares the two. ∎

</details>

| Label | Quantity, all with $\alpha = 1$ | Value |
|---|---|---|
| K1 | Two actions with equal reference weights and rewards 1 and 0. The next state has value 3 with probability $\frac12$ after the first and $\frac1{10}$ after the second, else 0. The two values of (b) | 1.911936; 2.758958 |
| K2 | Two states, equal chances at the start, one step that keeps the state with probability 0.9, reward 1 for ending in state 1. Probability of ending there, if whole paths are tilted; if only the step is tilted | 0.731059; 0.596350 |

**Trap.** Exact inference in the graphical model of "control as inference" computes the second value of (b). No policy
attains it, because a policy cannot choose the law of the next state. K2 shows the same effect at the start: tilting
whole paths also tilts the start state.

**Sources.** Levine's tutorial ([1805.00909](https://arxiv.org/abs/1805.00909)), which calls the result of exact inference
risk-seeking and repairs it by variational inference; Domingo-Enrich et al.
([2409.08861](https://arxiv.org/abs/2409.08861)), who treat the start state for diffusion models; Todorov 2007 for the case
in which the Bellman equation becomes linear.

**Recorded plan.** There is none. Chapter 9 already derives the tilted policy for a general reference and says when the
soft Bellman equation is linear. One exercise there is enough: derive both values of K1, and find the policy that attains
the first. A chapter on training over the many turns of a conversation would be a reason to return.

<details><summary>Answer to the exercise (try it first: which reward does the first formula of (b) give to each action?)</summary>

With the penalty on the action only, the two actions have the rewards $1 + \frac32$ and $0 + \frac3{10}$. So the first value
is $\log\frac{e^{5/2} + e^{3/10}}2$, and the policy that attains it takes the first action with probability
$1/(1 + e^{-11/5}) = 0.900250$. The second value is $\log\frac{e(1+e^3)/2 + (9+e^3)/10}2$. Its maximizer also raises the
probability of the good next state, which no action does. ∎

</details>

## Eight additions to Part I

In ranked order; items 1 to 4 carry most of the value. Places refer to the chapters of December 2026; costs are
estimates.

1. **The natural gradient is a damped greedy step.** Chapter 8, start of *The dynamic-programming bridge*, where the actor
   "takes a small step". With exact advantages $A$ and a tabular softmax policy, one step along the natural gradient (the
   gradient times the inverse Fisher matrix of the policy) with rate $\eta$ is
   $\pi^+(a \mid s) \propto \pi(a \mid s)\exp(\eta A(s,a)/(1-\gamma))$ in every state that the policy reaches, and
   $\eta \to \infty$ is policy iteration. Cost: 35 lines, four references, one tier-1 test (I1). Evidence: Agarwal et
   al. ([1908.00261](https://arxiv.org/abs/1908.00261)), Lemma 5.1; Kakade 2001, Theorem 2.
2. **A policy-gradient step that is Newton's method.** Chapter 13, one new exercise, which Week 19 can use again. For the
   linear-quadratic cost $C(K)$, the step
   $K^+ = K - \eta(R+B^\top P_KB)^{-1}\nabla C(K)\Sigma_K^{-1}$ equals $K - 2\eta(K-K_g)$, with $K_g$ the greedy gain for
   the cost matrix $P_K$ of $K$ and $\Sigma_K$ the summed state covariance. So $\eta = \frac12$ is policy iteration, and
   $\eta = 1$ changes the gain but not the cost. Cost: 25 lines, three references, one tier-1 test (I2). Evidence: Bu et
   al. ([1907.08921](https://arxiv.org/abs/1907.08921)), Remark 6.4. Fazel et al.
   ([1801.05039](https://arxiv.org/abs/1801.05039), version 3) name $\eta = 1$, which does not fit the factor 2 in their
   gradient.
3. **Why a ridge term stabilizes off-policy TD.** Chapter 5, one new *Prove* exercise; Chapter 6 names ridge
   regularization as an addition to the target network. If all features have norm at most $B$, the averaged update with an
   extra $-\eta\theta$ is stable for small steps and every distribution of the data as soon as $\eta > \gamma^2B^2/4$; the
   price is a shifted fixed point. Cost: 15 lines, no new reference, one tier-1 test (I3). Evidence: the proof below, and
   Zhang et al. ([2101.08862](https://arxiv.org/abs/2101.08862)) for the full algorithm with linear features.
4. **A protocol for comparing seeds.** Chapter 8, *Implementation matters* and Exercise 5, which asks to "compare
   stability across seeds" without saying how many; its solution uses eight. At least 20 seeds per arm, every seed
   plotted, an interval for the difference, tuning seeds kept apart from test seeds. Cost: 25 lines, two references, no
   test. Evidence: Patterson et al. ([2304.01315](https://arxiv.org/abs/2304.01315)), Agarwal et al.
   ([2108.13264](https://arxiv.org/abs/2108.13264)), and I4.
5. **What came after Rainbow.** Chapter 6, after *Dueling, prioritized replay, and Rainbow*, which ends in 2018: value
   learning without replay or target network ([2407.04811](https://arxiv.org/abs/2407.04811),
   [2410.14606](https://arxiv.org/abs/2410.14606)), a large network that needs the target network
   ([2305.19452](https://arxiv.org/abs/2305.19452)), and classification losses for values
   ([2403.03950](https://arxiv.org/abs/2403.03950)). Cost: 20 lines, four references.
6. **When the twin minimum hurts.** Chapter 9, a margin note at TD3's first fix. With layer normalization in the critics,
   two studies got better results from the mean of the two critics than from their minimum
   ([2405.16158](https://arxiv.org/abs/2405.16158), [2512.01996](https://arxiv.org/abs/2512.01996)). Cost: 5 lines, two
   references.
7. **The rate of soft policy iteration.** Chapter 9, the margin note *Soft, not hard*, which gives no rate. No round
   lowers the soft value ([1801.01290](https://arxiv.org/abs/1801.01290), Lemma 2), and the error shrinks at least by the
   factor $\gamma$ per round ([2007.06558](https://arxiv.org/abs/2007.06558), Theorem 1 at its largest step). Cost: 5
   lines, one new reference.
8. **What distributional values do not change.** Chapter 6, where Rainbow lists them. A distributional method learns the
   law of the return on a fixed grid. With a table, the same start and a grid that spans all returns, the mean of that law
   equals the value of ordinary TD at every step ([1901.11084](https://arxiv.org/abs/1901.11084), Propositions 2 to 6), so
   the gains of deep networks need another explanation. Cost: 2 lines, one reference.

<details><summary>Proofs for items 1 to 3 (try them first: solve a linear system in each state; complete the square in K; complete the square in one number)</summary>

*Item 1.* Let $d$ be the discounted state distribution. The gradient in $\theta_{sa}$ is
$d(s)\pi(a \mid s)A(s,a)/(1-\gamma)$, and the Fisher matrix has one block $d(s)(\mathrm{diag}(\pi_s) - \pi_s\pi_s^\top)$ per
state. For $w = A/(1-\gamma)$ the block gives back the gradient, because $\sum_a\pi(a \mid s)A(s,a) = 0$. Other solutions
differ by a constant in each state, which a softmax policy ignores. So the step is $\theta^+ = \theta + \eta A/(1-\gamma)$.
As $\eta \to \infty$ all probability goes to the actions with the largest advantage. ∎

*Item 2.* With $M = R + B^\top P_KB$ the gradient is $\nabla C(K) = 2M(K-K_g)\Sigma_K$, which gives the formula. Completing
the square in the Lyapunov equation of $K$ gives
$P_K = Q + A^\top P_KA - K_g^\top MK_g + (K-K_g)^\top M(K-K_g)$. The reflected gain $2K_g - K$ satisfies the same equation
with the same $P_K$. Since $Q > 0$, its loop is stable, and $P_K$ is its cost matrix. ∎

*Item 3.* Let $\phi, \phi'$ be the features of a state and its successor, and $A_\mu$ the matrix of the averaged update.
From $x^2 - \gamma xy \ge -\gamma^2y^2/4$ with $x = v^\top\phi$, $y = v^\top\phi'$,
$v^\top(A_\mu + \eta I)v = \mathbb E[x^2 - \gamma xy] + \eta\lVert v\rVert^2 \ge (\eta - \gamma^2B^2/4)\lVert v\rVert^2$.
So every eigenvalue of $A_\mu + \eta I$ has a positive real part. ∎

</details>

| Label | Quantity | Value |
|---|---|---|
| I1 | P4 from the uniform policy: value of state A (now $\frac94$, optimum 9) after one step with $\eta = 0.01, 0.1, 1$ | 2.5238, 5.4249, 8.9900 |
| I2 | P2, cost $\operatorname{tr}P_K$ (optimum 4.9546) for $K = (\frac12, 1)$; after $\eta = \frac12$; after $\eta = 1$ | $\frac{241}{48}$; $\frac{223635}{45136}$ at $(\frac7{16}, \frac{33}{32})$; $\frac{241}{48}$ at $(\frac38, \frac{17}{16})$ |
| I3 | Baird's example of Chapter 5, $\gamma = 0.99$, $B^2 = 5$: ridge that is always enough; ridge that this example needs | 1.2251; 0.2393 |
| I4 | Seeds per arm to detect a difference of one standard deviation (two-sided 5% t test, power 80%); chance that the mean ± one standard error of three seeds covers the truth, normal data | 17 (20 seeds give 87%); 0.577 |

## Your choices

| Decision | Options | Recommended, and why |
|---|---|---|
| First piece after Week 28 | E-D part 1; E-A; E-C; none | E-D part 1: Theorem D is exact, short, and needs only Weeks 13, 17 and 18 |
| Status of E-D | one blocked item; two items | Two: part 1 `FUTURE_ENHANCEMENT`, part 2 `HARDWARE_BLOCKED`. Only part 2 needs the GPU |
| Focus line of E-A | keep; replace | Replace, because this names what can be proved: "When dynamic programming and gradient play survive several decision makers: zero-sum contraction, coupled Riccati equations, learning dynamics that cycle; deep multi-agent RL as an evidence section" |
| Focus line of E-C | keep; drop *skills* | Drop it, with the working title "How often to decide": that is the part with a theorem |
| The two unrecorded topics | leave; record | Record measurement as `FUTURE_ENHANCEMENT` and KL control as `OUT_OF_SCOPE`, so that the reasons can be found |
| Additions to Part I | none; items 1 to 4; all | Items 1 to 4, about 100 lines. The others can wait for the next edit of their chapter |

## How sure this is

| Statement | Source | Checked how | Open |
|---|---|---|---|
| All proofs, all numbers with a label | as below | proofs derived twice; numbers recomputed by a second program that shares no code with the oracle script | chapter sizes and line counts are estimates |
| Theorem A | derived for this brief | computer algebra; 200 random games; simulation from inside and outside the orbit; a search for equilibria from 400 starts | the proof that two players converge is published and was not read |
| Theorem C, C3 | derived for this brief; the gain from a low start is in Mann et al. 2015; C3 follows from Fact 2 | 100 random problems; enumeration over 79 prices | none known |
| Theorem D | (a) classical; (b) derived for this brief, published for constant and for periodic gains | linear programs for the Chebyshev bound; eigenvalues on a grid | who first stated (b) for all linear controllers |
| D4, D5 | numerical experiments | 4,001 equally likely estimates each | the estimates follow a normal law, not an identification run; 0.8% of the intervals in D4 admit no gain and are left out |
| Theorems M, K | published; the example in M (c) is from this brief | exact fractions; numerical maximization | none known |
| Items 1 to 3 | published results, own proofs | exact fractions; numerical gradients; 500 random feature sets | none known |
| Items 5 to 8, rankings in E-A | read in the papers | not run again | whether they transfer to other tasks |
| Hardware needs | installation page and two papers | read on 2026-12-24 | they change within months |
