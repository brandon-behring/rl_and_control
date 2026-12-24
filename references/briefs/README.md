# Week briefs, Weeks 16 to 28

A brief is the page to open first when a week begins. It says what the chapter can defend, which result to prove, which
exact numbers the companion must reproduce, what to leave out, and which statements to avoid. `roadmap.md` stays the
contract for each week, and `docs/AUTHORING_PLAYBOOK.md` stays the order of work. Where a brief suggests a change to the
contract, it says so under *Your choices*, and nothing changes until the owner decides.

The briefs were compiled in December 2026 from the research recorded in `notes/2026-12-24_research_sweep.md`. This is a
learning repo, so proofs, exercise answers and the values that an exercise asks for are folded: try them first.

Two things are taken for granted. Weeks 21 and 22 are one chapter, and Week 26 is a part of Week 28. And statements of
Chapters 1 to 15 are cited in their corrected form, which `CORRECTIONS.md` and
`audits/2026-12-24_math_audit_ch01-15.md` describe.

| Week | Claim the chapter defends | Brief |
|---|---|---|
| 16 | A strictly dissipative plant makes economic MPC settle at the best steady state, and the proof is value iteration that starts above the optimum | [w16](w16_nonlinear_economic_mpc.md) |
| 17 | An adaptive controller can track perfectly without learning its plant; learning has a price, and only dynamic programming on the belief sets it correctly | [w17](w17_adaptive_dual_control.md) |
| 18 | H-infinity state feedback is dynamic programming against an adversary who pays for the disturbance; below the smallest achievable level the value iteration reaches an inadmissible matrix after finitely many steps | [w18](w18_robust_control.md) |
| 19 | One-step lookahead is one Newton step on the Bellman equation; how small that makes the loss depends on the class of problem | [w19](w19_dp_unification.md) |
| 20 | For any model, a stage cost and a terminal cost exist that make MPC optimal, at every state from which the model's trajectory under the optimal policy keeps the optimal value finite; both are built from the solution, so the theorem says where model error can go and not how to learn it | [w20](w20_rl_tuned_mpc.md) |
| 21-22 | A learned model enters dynamic programming only through the numbers it gives for the few functions that are used as values | [w21-22](w21-22_model_based_rl.md) |
| 23 | The optimal value of a lookahead with bounded inputs has a gradient in the model and the weights at every state; the optimal plan has none where an input reaches its bound, and sampling plans needs more samples the longer the lookahead | [w23](w23_tdmpc_differentiable_mpc.md) |
| 24 | A linear state-space layer is a Kalman predictor when data drive it, and only then; its free-running imagination and the closed loop are two other loops | [w24](w24_ssm_world_models.md) |
| 25 | A guarantee is a one-step inequality for a monotone Bellman operator, for a safe set as for a pessimistic value | [w25](w25_offline_safe.md) |
| 27-28 | Latency has a price that dynamic programming computes exactly, and the evidence for learning against optimization is a matter of objectives and of amortization, not of the number of states | [w27-28](w27-28_capstone_synthesis.md) |
| Electives | Only the part of sim-to-real that asks when to randomize, identify or adapt is ready to become a chapter, and it needs no GPU; also multi-agent, hierarchy, choosing the next measurement, KL control, and additions to Part I | [electives](electives.md) |

## Shared plants

Six plants carry most of the examples, so that a number met in one week can be recognized in the next.

| Name | Plant | Where its code is |
|---|---|---|
| P1 | $x^+ = ax + u$, stage cost $x^2 + u^2$, with $a = 1$ or $a = 2$ | a $1 \times 1$ call of `dare_gain` in `experiments/python/week13/lqr.py` |
| P2 | Double integrator of Chapters 13 and 15: $x_1^+ = x_1 + x_2 + \tfrac12 u$, $x_2^+ = x_2 + u$, $Q = I$, $R = 1$; with $\lvert u\rvert \le 1$ where constraints matter | the tests of weeks 13 and 15 |
| P3 | Pendulum of Chapter 14: mass 1, length 1, damping 0.2, $g = 9.81$ | `experiments/python/week14/nonlinear.py` |
| P4 | Two-state MDP of Chapter 1, Exercise 3 | `experiments/python/week01/test_dp.py` |
| P5 | FrozenLake $4 \times 4$, slippery, $\gamma = 0.99$ | `experiments/python/week01/frozenlake.py` |
| P6 | Doyle's LQG example of Chapter 13 | `doyle_plant` in the week 13 companions |

On P1, with $\varphi = (1+\sqrt5)/2$: for $a = 1$ the Riccati solution is $P = \varphi$ and the gain $K = 1/\varphi$; for
$a = 2$ they are $P = 2+\sqrt5$ and $K = \varphi$. Both loops have the multiplier $a - K = \varphi^{-2} = 0.381966$. The
Kalman predictor for P1 with unit noises is the dual problem and has the same numbers: error variance $\Sigma = P$ and
gain $L = K$. P4 is used as a cost problem in two forms, one minus the reward in Week 19 and minus the reward in Week 20;
the optimal policy is the same.

Two variants of P1 have unit noise, no charge on $u$ and a hidden input gain, which is $+1$ or $-1$. In the *two-gain
plant* of Week 17 it stays the same for ever; in the *switching plant* of Weeks 17 and 27-28 it flips with probability
$h$ after each step.

## Three facts that several weeks use

`python references/briefs/oracles/shared.py` recomputes every number in this section and in the paragraph above.

**1. The scalar Riccati map is a Möbius map, and its slope at a fixed point is the squared multiplier of the loop.**
With discount $\gamma$ and a cross term $s$, write

$$F(P) = q + \gamma a^2 P - \frac{(s + \gamma a b P)^2}{r + \gamma b^2 P}, \qquad K = \frac{s + \gamma abP}{r + \gamma b^2P}, \qquad \mu = a - bK .$$

Then $F'(P) = \gamma\mu^2$. A Möbius map has reciprocal slopes at its two fixed points, so the solution that belongs to a
stable loop and the other one meet exactly when $\gamma\mu^2 = 1$. There are three instances:

- Week 16, where steady operation turns into a cycle: $\mu = -1$. In Proposition 16.4 this happens at $a = \tfrac12$, and
  both solutions are $P = -\tfrac73$.
- Week 18, where the smallest attenuation level is reached by a fold: $\mu = +1$. In the game $b^2/r$ is replaced by
  $b^2/r - e^2/\gamma_w^2$, where the disturbance enters as $e w$, and $\mu$ is the multiplier under the worst
  disturbance.
- Week 20, where a wrong model's solution loses stability: $\mu$ is the multiplier of the *model* loop.

<details><summary>Proof (try it first: differentiate the minimum over u, and count the degree of the numerator)</summary>

$F(P)$ is the minimum over $K$ of $q - 2sK + rK^2 + \gamma P (a-bK)^2$, so by the envelope theorem its derivative is the
partial derivative at the minimizing $K$, which is $\gamma(a-bK)^2$. Over the common denominator $r + \gamma b^2P$ the
terms in $P^2$ cancel ($\gamma^2a^2b^2 - \gamma^2a^2b^2$), so $F$ is a quotient of two affine functions. For such a map
with two distinct fixed points $P_1, P_2$, the coordinate $w = (P-P_1)/(P-P_2)$ turns $F$ into multiplication by
$F'(P_1)$, and near $P_2$ the coordinate $1/w$ is multiplied by $1/F'(P_1)$, so $F'(P_1)F'(P_2) = 1$. ∎

</details>

**2. Stale information costs one Lyapunov step per period.** Let the plant be linear and known, without bounds on state or
input, and let the noise be independent with mean zero and covariance $W$. Let $P$ solve the Riccati equation, and set
$\bar P_0 = P$ and $\bar P_{d+1} = Q + A^\top \bar P_d A$. When the controller knows its past inputs and the exact states
up to $d$ steps ago, the least average cost is $J_d = \operatorname{tr}(\bar P_d W)$. Re-planning only every $m$ steps
costs $(J_0 + \dots + J_{m-1})/m$ on average, and a solver that is busy for $d$ steps before it can start again costs
$(J_d + \dots + J_{2d-1})/d$. A plan of $N$ steps with terminal weight $P$, executed
without feedback, has the expected cost $x_0^\top P x_0 + J_0 + \dots + J_{N-1}$. On P1 with $a = 1$ and unit noise,
$J_d = \varphi + d$. On P2 with $W = I$, $J_0$ to $J_3$ are 4.954584, 11.557754, 23.895126 and 43.966702.

<details><summary>Proof (try it first: complete the square as in Chapter 13, then use the Riccati equation once more)</summary>

Write $M = R + B^\top PB$. Completing the square step by step, a controller that keeps $\mathbb E\lvert x_t\rvert^2$
bounded has average cost $\operatorname{tr}(PW)$ plus the average of
$\mathbb E\big[(u_t+Kx_t)^\top M (u_t+Kx_t)\big]$. An input that knows the state $d$ steps late minimizes this with
$u_t = -K\hat x_t$, where $\hat x_t$ is the conditional mean, and what remains is the prediction error
$x_t - \hat x_t = \sum_{i<d} A^i w_{t-1-i}$. Its contribution is
$\sum_{i<d}\operatorname{tr}\big(A^{i\top}K^\top MK A^i W\big)$. The Riccati equation says
$K^\top MK = Q + A^\top PA - P$, so the sum telescopes to $\operatorname{tr}\big((\bar P_d - P)W\big)$. With a plan
every $m$ steps the information is $0, 1, \dots, m-1$ steps old in turn, and in a blind plan it is $t$ steps old at step
$t$. Theorem 28.1 extends the lower bound from controllers with bounded $\mathbb E\lvert x_t\rvert^2$ to all policies. ∎

</details>

**3. The discount has four different effects.** With bounded costs it gives existence and uniqueness of the value (Week 1,
and robust Markov decision processes in Week 18). It can remove the stability of the optimal loop (Week 19,
Theorem 19.5: on P1 with $a = 2$ the optimal loop is unstable for $\gamma < 1/3$, as Postoyan et al. 2014 show in their
Example 1). It lets the Riccati map of a wrong model converge (Week 20). And it can label doomed states as safe (Week 25,
Theorem 25.2). Each chapter needs one sentence that points to the other three.

## Statements with one home

| Statement | Home | Used in |
|---|---|---|
| Lyapunov theorem for $x^+ = f(x)$ | Chapter 14, Theorem 14.3 | 16, 19, 21-22 |
| Its linear case: the discrete Lyapunov equation | Chapter 12, *Internal stability*, after Theorem 12.2 | 16, 18, 19, 20, 24 |
| Comparison: if $T$ is monotone, $W \le TW$ gives $W \le T^nW$, and $W \ge TW$ gives $W \ge T^nW$ | Week 16, Lemma 16.1 | 18, 19, 25 |
| Dissipation inequality with a storage function and a general supply rate | Week 16, Lemma 16.2 | 18, 20 |
| Multipliers of equalities and inequalities, KKT conditions, envelope theorem | Week 16, Theorem 16.2 | 20, 23 |
| Belief as the state of a dynamic program | Week 17, Theorem 17.3 | 24, 27-28, electives |
| When certainty equivalence, and when any controller, has a finite average cost on the switching plant | Week 17, Theorem 17.7 | 27-28 |
| Loop transfer function, Nyquist criterion, sensitivity, H-infinity norm; return difference; small gain | Week 18, Definitions 18.2 and 18.3, Theorem 18.2 | 19, 20, 28, electives |
| Loss of a policy as a sum of action gaps; loss of the policy that is greedy for an approximate value | Week 19, Theorems 19.1 and 19.2 | 20, 21-22, 23, 25 |
| Linear-quadratic facts; discounted LQR as LQR for $(\sqrt\gamma A, \sqrt\gamma B)$ | Week 19, Theorem 19.3 | 20 |
| Relaxed descent | Week 19, Lemma 19.2 | 21-22 |
| Average cost as the limit of the discounted one | Week 19, Proposition 19.2 | 17, 28 |
| The model-error operator; the loss of an MPC that keeps the original cost on a wrong model | Week 20, Definition 20.1 and Proposition 20.2 | 21-22, 25 |
| Error after $N$ model steps; simulation lemma with the best constant | Weeks 21-22, Theorem 21.1 and Corollary 21.1 | 23, 24, 25 |
| Soft Bellman recursion, sampling of plans, effective sample size | Week 23, Proposition 23.2 and Corollary 23.2 | electives |
| Kalman predictor, with proof | Week 24, Theorem 24.1 | 18 (cited from Chapter 13), 28 |
| Minimal realization and pole placement | Chapters 11 and 12 | 24, 25 |
| Limits of one controller for an unknown constant input gain | Electives, Theorem D | 17, 18; Chapter 10, Exercise 3 |
| The policy-gradient step that is a Newton step | Week 19, Exercise 4; it moves to Chapter 13 if the owner accepts the addition to Part I | electives |

## Notation in the briefs

The chapters fix the notation (`STYLE.md` section 2). For quantities that they do not use yet, the briefs write:

- **Costs and values:** stage cost $\ell(x,u) = x^\top Qx + u^\top Ru$ without a factor one half; terminal cost $F$ with
  weight $P_f$; growth constant $C$ in $v_\ast \le C\inf_u \ell$; largest reward $r_{\max}$.
- **Loops:** feedback $u = -Kx$; Riccati map $\mathcal R$; closed-loop multiplier $\mu$; gain of the one-step predictor
  $L = AL_f$, where $L_f$ is the filter gain.
- **Dissipation and games:** storage function $\Lambda$ with $\Lambda(x^+) - \Lambda(x) \le s$ for the supply rate $s$;
  attenuation level $\gamma_w$; disturbance matrix $E$, which is $e$ on a scalar plant.
- **Model error** is truth minus model, $(\mathcal P - \hat{\mathcal P})V$. A total variation distance $\varepsilon$ is one
  half of the $l_1$ distance.
- **Noise and time:** process noise covariance $W$, measurement noise covariance $V$; horizon and lookahead $N$, delay
  $d$, steps between two plans $m$. The discount is $\gamma$ and nothing else is.
- **Sets and penalties (Week 25):** $\mathcal F(S)$ is the set of admissible states from which some input leads into $S$,
  $S_\infty$ the largest safe set, $c(x)$ the safety margin; $b(s,a)$ is the penalty on an estimate, $\pi_D$ the policy
  that recorded the data, $\rho(s,a)$ the occupancy and $\kappa$ the budget.
- **Learned recurrences:** matrices $A_h, B_h, B_u, C_h$, state size $n_h$, innovation $\nu_t$ with covariance $\Omega$.
  The encoder and other features are $\phi$; $\varphi$ is the golden ratio.

Plants are in $x, u$; Markov decision processes are in $s, a$. Every brief says in its first paragraph whether it
minimizes cost or maximizes reward.

Some letters change their meaning from brief to brief:

| Letter | Meanings |
|---|---|
| $\beta$ | factor on the terminal cost (16); kept share of the stage cost in relaxed descent (19, 21-22); true input gain over the modelled one (20); the hidden input gain (17; Weeks 27-28 write $b$ for it); margin at a failure (25) |
| $M$ | $R + B^\top PB$ (Fact 2, 19); matrix of a closed loop (18, 24) |
| $d$ | delay (Fact 2); a quotient of determinants (Proposition 20.4); an unknown constant disturbance (17, Exercise 3) |
| $m$ | steps between two plans (Fact 2); mean of the hidden input gain (17) |
| $L$ | gain of the one-step predictor (24); $L_n$ is the loss with $n$ steps to go (17) |
| $\kappa$ | budget (25); $4a^2h(1-h)$ on the switching plant (17); decay rate of a mode under optimal control (27-28) |
| $\lambda$ | multiplier of an equality, with $\eta$ for an inequality (16; in Week 17 $\eta$ is half the log-odds of the hidden gain); multiplier of an inequality (23); eigenvalue (18); noise level (17) |

## Check the numbers

Beside each brief stands a script that recomputes its numbers and stops at the first mismatch. All of them together:

```bash
for f in references/briefs/oracles/*.py; do .venv/bin/python "$f" > /dev/null && echo "ok $f" || echo "FAILED $f"; done
```

## Size

A chapter of the size of Chapter 15 (about 2,700 words of prose, six numbered statements, four proofs, six exercises) was
written in two weeks. The first designs of the remaining chapters were 1.2 to 2.0 times that size. Each brief therefore
marks its parts *core* or *only if there is room*, and the core is what fits the two weeks.
