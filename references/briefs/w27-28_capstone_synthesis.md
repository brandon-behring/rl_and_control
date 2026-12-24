# Weeks 27 and 28: the capstone gate and the synthesis chapter

**In one sentence.** Latency has a price that dynamic programming computes exactly, and the evidence for learning
against optimization is a matter of objectives and of amortization (computing before deployment instead of at every
step), not of the number of states.

Status 2026-12-24. Costs are minimized. `roadmap.md` stays the contract; where the brief suggests a change to it, the
section *Your choices* says so.

Part 1 is the memo for the capstone gate at the end of Week 19. Parts 2 and 3 plan the chapter of Week 28, which
contains Week 26 (decision D2 of the roadmap). P1 and P2 are plants of the [index page](README.md), O1 to O17 rows of
the table of numbers; the [oracle script](oracles/w27-28_capstone_synthesis.py) recomputes all but O16 and O17.

## Part 1: memo for the capstone gate

The gate picks exactly one of the four options in `notes/project_ideas.md`. You decide; this part is a proposal.

### What the rule can and cannot see

The matrix in `notes/curriculum_design.md` names the *core weeks* of each option: without them it cannot run. A tie goes
to the option whose core weeks are healthiest when Week 19 ends: chapter written, companion tested.

| Option, as recorded | Core weeks | Ready at the gate, if Weeks 16 to 19 are finished | Still to come |
|---|---|---|---|
| 1. MPC with a wrong model, its cost tuned by RL, on a Brax task | 9, 15, 16, 20 | 3 of 4 | 20 |
| 2. A state-space (Mamba) world model on DeepMind Control tasks, analysed with control tools | 22, 24 | 0 of 2 | 22, 24 |
| 3. Value-aware losses against least squares for learned models, on five tasks | 21, 22 | 0 of 2 | 21, 22 |
| 4. Adaptive control against SAC and against MPC with adaptation, on changing dynamics | 9, 15, 17 | 3 of 3 | none |

The rule measures how far the calendar has come, not whether a question is worth asking: options 2 and 3 score zero
whatever their merit. Nor does it show that option 4 has no core week from 20 to 26, which the roadmap wants written
around the capstone. A stricter rule, "at least one core or two supporting weeks there", would exclude option 4 on the
present matrix, and option 1 would win every tie. So I would amend the matrix first.

### The four options, restated

None should run as recorded: option 1 needs Brax, which is no longer maintained; options 2 and 3 need weeks of a
graphics card (O12) for questions partly answered in print; option 4 names no optimum to compare with. Except for a
second stage of option 2, the restated forms need only this repo and the processor.

| Option | Claim to test | What is known |
|---|---|---|
| 1. Tune the cost, or fit the model? | The true input gain of a double integrator and of a pendulum is $\beta$ times the modelled one. Quadratic weights tuned by RL leave at most 5 % excess cost for the errors that such weights can absorb ([Week 20](w20_rl_tuned_mpc.md): $\beta$ from 0.755 to 1.240 on P2 with the terminal cost of the model) and more for larger errors, and for some $\beta$ they beat a model fitted to the same data | Tuned weights repair small model errors and not large ones; on a pendulum with a very wrong model even tuning cost and model together did not give a good controller (Sawant et al. 2023, [2301.01667](https://arxiv.org/abs/2301.01667)). Not compared with a fitted model, and stability is not reported |
| 2. Loss or architecture? | On a plant with a known unstable equilibrium, training a recurrent model on 16-step instead of one-step predictions halves the share of models whose controller loses the equilibrium, for state-space and for gated networks | First test (O16), one-step against 16-step loss: 14 and 7 of 60 state-space networks lost it, 6 and 0 of 60 gated ones. But all 27 cases come from 4 of the 10 seeds, which fix data and initial weights; with the seed as the unit $p=0.125$ (O12). Attractors in the latent state of the Dreamer world model: Berger et al. 2026 ([2604.25416](https://arxiv.org/abs/2604.25416)). None of 108 offline summaries predicted in which training runs MPC on a learned model collapses: Smolyanskiy and Shock 2026 ([2607.01736](https://arxiv.org/abs/2607.01736)) |
| 3. Does a decision-aware loss protect the loop? | At equal one-step error, a value-aware or a value-gradient loss leaves fewer closed loops unstable than a multi-step squared loss | The recorded benchmark is mostly done: VaGraM ([2204.01464](https://arxiv.org/abs/2204.01464)); Modhe et al. 2021 ([2106.14080](https://arxiv.org/abs/2106.14080)), value-aware losses against likelihood: better in most environments inside one algorithm (SLBO), at best equal inside another (MBPO), where they fail on two of seven; Voelcker et al. 2025 ([2505.22772](https://arxiv.org/abs/2505.22772)), the usual losses are uncalibrated for stochastic models. The test of option 2 had no decision-aware loss; there the cost showed every lost loop |
| 4. What does not knowing the plant cost, and how much of it does learning win back? | On the *switching plant* $x^+=ax+bu+w$ of [Week 17](w17_adaptive_dual_control.md) the sign $b=\pm1$ (there $\beta$) is hidden and flips with probability $h$ per step; $w$ is standard normal and the cost is $x^2$. A recurrent policy trained without a model and without the filter has a lower average cost than *certainty equivalence*, which computes the exact belief about $b$ and acts as if the likelier sign were true | On an integrator whose unknown gain drifts, an approximately optimal controller that was given the belief and the model cost 470 in one simulation, certainty equivalence with a bounded input 1300; in longer simulations it cost "almost half" (Cervin 1998, [thesis](https://lup.lub.lu.se/student-papers/record/8848550), Sections 5 and 6.1). Eight searches in December 2026 found no study in which a policy is trained without the model and without the belief and compared with the exact optimum |

| Option | Smallest experiment | Cost and its basis (O12) | Stop if (my proposal) | A negative result | Core weeks |
|---|---|---|---|---|---|
| 1 | 10 values of $\beta$, 4 parametrizations, 10 seeds: 400 runs for each of the two plants | for each plant 4 to 8 core-hours at 5,000 steps per run, 15 to 31 at 20,000; 5,000 steps took 34 to 70 s on the constrained two-state example of Gros and Zanon 2020 | two RL algorithms give costs more than 5 % apart, or the fitted model wins at all ten values on P2 | the fitted model wins for every $\beta$. This is the likelier outcome, and worth a report: it says when the theorem of Week 20 matters | 13, 15, 16, 20 |
| 2 | 2 losses, 2 architectures, every model with its own data and initial weights. To see a halving with 80 % power takes 170 models per loss for state-space networks, of which 23 % lost the equilibrium in the first test, and 435 for gated ones, of which 10 % did. Then one DeepMind Control task from recorded data | 3.5 core-hours at 10.4 s per model; no measured time for the second stage, which needs the graphics card | the 95 % interval of the difference contains 0 for either architecture | a paragraph | 21-22, 24 |
| 3 | 4 losses, 400 models each, every one with its own data and initial weights. This detects, with 80 % power, 2 % of lost loops against the 6 % of the 16-step loss in the first test | 4.6 core-hours, same basis | the decision-aware losses lose as many loops as the one-step loss | a page in Weeks 21-22 | 21-22 |
| 4 | 4 settings, 2 kinds of information, 40 seeds: 320 runs of $10^8$ steps | 120 to 190 core-hours with the tuning; 142 to 223 s per $7.8\cdot10^6$ steps with memory, 133 to 205 s per $2.05\cdot10^7$ with the belief | the tuned policy that is given the belief does not beat certainty equivalence with all three tuning seeds, or Week 17 does not deliver the optimum to about 1 % | worth a report: it puts a price on an exact filter | 8, 13, 17 |

### Recommendation

Option 4, restated, first; option 1, restated, second. My confidence: 65 % that option 4 is the best choice, 80 % that 4
and 1 are the best two, 85 % that 2 and 3 should not be chosen at this gate. Option 4 has an exact reference, because
Week 17 computes the least average cost by dynamic programming on the belief; its core weeks can be ready; and either
outcome is informative.

The strongest argument against it is that no week from 20 to 26 is a core week of option 4. If you choose it, enter
Weeks 8 (PPO) and 13 as core weeks in place of 9 and 15, and these as supporting weeks:

| Week | What it takes from the switching plant |
|---|---|
| 18, 19 | the worst-case counterpart of the plant; the optimum as dynamic programming on a belief |
| 20 | for $\lvert a\rvert\ge1$ no gain stabilizes both signs of $b$, so no quadratic weights absorb that error |
| 21-22, 24 | whether the memory of a learned model contains the belief; the filter multiplies input and residual, which a linear state-space layer cannot do |
| 25 | data recorded under certainty equivalence contain almost no probing |

Take option 1 if supporting weeks are not enough for you, or if Week 17 is not finished with a tested companion. Option
3 moves up if a new graphics card allows runs on DeepMind Control.

### The type of the loop: an outcome measure, not a fifth option

The *type* of a closed loop is the number and kind of its attractors in a stated region. On plants whose equilibrium can
be lost, nearly the best cost did not hide the wrong type (O13, O16):

| Experiment | Loops | Lost the equilibrium | Near the best cost | Lost among these |
|---|---|---|---|---|
| Regulators designed on learned pendulum models. *Lost*: fewer than half of the starts near the top settle there | 2,880 | 653 | 1,452 within 2 % of the best in their setting | 0 |
| The same with other random numbers | 2,880 | 735 | 1,402 within 2 % | 0; but three loops of one model, whose gains are so high that they chatter around the top, cost only 5 % more than the best |
| Controllers designed on the recurrent models of option 2: 10 seeds for each of 2 architectures, that is 20 initializations, each used in 12 cells, so not 240 independent trials. *Lost*: fewer than 95 % of the starts settle at the equilibrium | 240 | 27 | 77 within twice the best; only 2 within 2 % | 0 of the 77; within 2 % nothing is known, since 0 of 2 is compatible with any rate up to 84 % |

Whichever option wins should report the type where the cost cannot show it:

- heavy tails: on the switching plant a controller of infinite average cost can pass a finite evaluation
  ([Week 17](w17_adaptive_dual_control.md), Theorem 17.7);
- flat rewards: CartPole-v1 and InvertedPendulum-v5 pay a cycle inside the limits as much as rest;
- small cycles and offsets: a cycle that grows from amplitude 0 costs little at first (Weeks 21-22), and loops that
  settled 0.05 to 0.06 from the equilibrium changed the cost by "at most 1%" (Kushwaha and Biron 2026,
  [2612.00448](https://arxiv.org/abs/2612.00448), p. 11);
- a short discount horizon at a high control rate: below a threshold even the optimal loop is unstable (Week 19, Theorem
  19.5 and Exercise 7), and with several states it can also be unstable above it.

### To fix before the first run of option 4

| Item | Proposal |
|---|---|
| Known to every controller | $a$, $h$, the noise variance and $\lvert b\rvert=1$; not the sign |
| Settings $(a,h)$ | $(0.8,0.05)$, $(1,0.01)$, $(1,0.05)$, $(1.2,0.01)$. All have $16a^4h<1$ (O11); otherwise, as at $(1.2,0.05)$, $x^2$ has infinite variance under certainty equivalence and its simulated mean no standard error |
| Information | *memory*: a gated recurrent policy with 32 units sees $x$, the last $u$, the residual $r=x^+-ax$ and $ur$, from which the exact filter updates the log-odds of $b$; *belief*: the policy sees $x$ and these log-odds |
| Training | PPO with $10^8$ steps for both; tuning only at $(1.1,0.03)$ with 24 configurations, 3 seeds and $2\cdot10^7$ steps for each, then frozen |
| Rules during training | $\lvert x\rvert$ held within 40 and never reset for being large; restarts at random times that do not depend on the state; scaled returns; gradients of policy and value clipped separately; no early stopping; runs that diverge count |
| References, not trained | the optimum and certainty equivalence (Week 17 tabulates both), one-step lookahead with the cost function of certainty equivalence, Thompson sampling, and a controller that is told each sign one step late |
| Decision | per setting, count the seeds with memory that beat certainty equivalence. Support: at least 26 of 40 in at least three settings. Refutation: at most 14 of 40 in at least three. Otherwise undecided |
| Error rates (O11) | 26 of 40 has probability 0.040 if half of all seeds win and 0.81 if 70 % do; support overall 0.0003 and 0.83 |
| Also reported | the share of the gap to the optimum that is closed; learning curves; the growth factor of $\mathbb E x^2$ at large $\lvert x\rvert$, which shows the type of the loop |
| Expectation, on record | support 35 %, refutation 35 %, undecided 30 % |
| Pilot at $(1,0.05)$ (O16) | *loss*, the average cost minus the unavoidable 1: certainty equivalence 0.867 on the noise of the pilot (0.873 in O11), optimum 0.76 |
| Pilot, belief | 6 of 6 policies beat certainty equivalence after $2\cdot10^7$ steps, one of them by less than the simulation error; with other training rules and $9\cdot10^6$ steps 10 of 13 did. Three that started from a copy of the optimal policy, with a loss of 0.77, moved away from it, to 0.797, 0.844 and 0.858. At $(1.2,0.01)$ none of 5 beat certainty equivalence: two diverged, and the last two lost 0.324 and 0.325 against 0.314 after 8 % of the budget. At $(1.2,0.18)$, where certainty equivalence has infinite average cost and which is not planned, all 7 failed, under four versions of the trainer |
| Pilot, memory | 0 of 11 runs at $(1,0.05)$ beat certainty equivalence, at 5 to 15 % of the planned budget and from only 6 seeds and 3 versions of the trainer; a twelfth, at 4 %, did not either. Five more were stopped by a time limit and gave no result. The outcome is open |
| Pilot, another algorithm | gradients taken through the simulated plant instead of PPO, one run each at $(1,0.05)$: loss 1.65 with the belief, 9.84 with memory |

## Part 2: the chapter of Week 28

### Where it sits

From earlier chapters: the spectral test (Theorem 12.1), the optimal gain (Theorems 13.1 and 13.2), and MPC without
constraints as LQR (Proposition 15.1). From the index page: $\varphi$ and Fact 2. From other weeks: the lower bound on
the average cost (Proposition 19.2, [Week 19](w19_dp_unification.md)), the loop transfer function
([Week 18](w18_robust_control.md)), the type of a loop ([Weeks 21-22](w21-22_model_based_rl.md)) and the Kalman
predictor ([Week 24](w24_ssm_world_models.md)). No later chapter depends on this one.

### Theorem 28.1 (core): the price of latency

Let $x^+=Ax+Bu+w$ with cost $x^\top Qx+u^\top Ru$ per step, and let the controller know its past inputs and the states
up to $d$ steps ago. Then the least average cost is $J_d=\operatorname{tr}(\bar P_dW)$, where $\bar P_0=P$ solves the
Riccati equation and $\bar P_{d+1}=Q+A^\top\bar P_dA$. The optimal gain $K$ of the problem without delay attains it when
it acts on the prediction

$$\hat x_t=A^dx_{t-d}+\sum_{i=1}^dA^{i-1}Bu_{t-i}.$$

Proof: Fact 2 of the index page.

| Hypothesis | What fails without it |
|---|---|
| The noise $w$ is independent from step to step and of the start, with mean 0 and covariance $W$ | Correlated noise can be predicted, and then $-K\hat x_t$ is not optimal |
| $A$ and $B$ are known exactly | The prediction inherits the model error. On P1 with $a=1$ the loop tolerates a true input gain up to $2\varphi=3.236$ times the modelled one without delay, and up to $\varphi^2=2.618$ times with one predicted step (O8) |
| The old state is measured without error | The error of the Kalman filter, carried forward by $A^d$, adds to that of the prediction (Week 24) |
| No bounds on $x$ or $u$ | Bounds leave fewer policies, so $J_d$ is only a lower bound |
| The controller uses each state as soon as it knows it | If it executes $m$ steps of each optimal plan before it plans again, the cost without delay is the mean of $J_0$ to $J_{m-1}$ (O2). Exercise 1 of [Week 16](w16_nonlinear_economic_mpc.md) has the best $m$ when planning has a price |
| $d$ is constant and a whole number of periods | If the age of the data varies, is known and does not depend on the noise, the cost is the average of $J$ over the ages. A fraction of a period changes the discrete-time plant itself |
| $(A,B)$ stabilizable, $(A,Q^{1/2})$ detectable, $R\succ0$ | Theorem 13.2 needs them; without detectability the least cost can belong to a loop that diverges (Week 19) |
| Average over an endless run with noise | Without noise every $J_d$ is 0: an exact model predicts a quiet plant without error, and after the first $d$ steps latency is free |

<details><summary>Why no policy does better (try it first: put the inputs that are on their way into the state)</summary>

Let $\xi_t$ hold $x_{t-d}$ and $u_{t-d},\dots,u_{t-1}$. It is the state of a linear plant that is driven by $u_t$ and by
$w_{t-d}$, and the controller has seen exactly the past of $\xi$. Charge $x_{t-d}^\top Qx_{t-d}+u_t^\top Ru_t$ at time
$t$, with states before the start set to 0. Up to any time this sum is at most the original one, so a lower bound for
its average is a lower bound for the original average. Stored inputs are forgotten after $d$ steps, so the new plant is
stabilizable and detectable if the old one is, and Proposition 19.2 applies: no policy has a smaller average than
$\operatorname{tr}(\Pi W_\xi)$, where $\Pi$ solves the Riccati equation of the new plant and $W_\xi$ is the covariance
of its noise. The noise enters only the block of $x_{t-d}$. That block of $\Pi$ is the cost of a noise-free start from
$x$ with empty storage: $d$ free steps and then the optimal cost, that is
$\sum_{i<d}\lvert Q^{1/2}A^ix\rvert^2+(A^dx)^\top PA^dx=x^\top\bar P_dx$. ∎

</details>

An algorithm that computes this law enters only through the number of periods that it needs. A policy of 0.2 ms and an
optimizer of 20 ms both cost $J_1$ if the input is applied at the next sample and the period exceeds 20 ms; if it is
shorter, the theorem gives the difference.

### Proposition 28.1 (core): a delay that the controller ignores

Let $x^+=ax+u+w$ with noise of variance 1, and let the controller apply $u_t=-Kx_{t-d}$ with $d\ge1$.

1. For $a=1$ the loop is stable exactly for $0<K<K_d$ with $K_d=2\sin\frac{\pi}{2(2d+1)}$.
2. The optimal gain of P1 with $a=1$ is $1/\varphi=K_2$. With one ignored step its loop costs $\varphi+2$, where the
   predicting loop costs $\varphi+1$. With two it has multipliers $e^{\pm i\pi/5}$ on the unit circle, and the variance
   of $x$ grows by 0.6076 per step in the long run. With three or more it is unstable.
3. If $a\ge1+\frac1d$, no gain gives a stable loop. So on P1 with $a=2$ no gain tolerates one ignored step; with the
   optimal one the spectral radius is $\sqrt\varphi=1.272020$.

On P2 the optimal gain does not tolerate one ignored step either: radius 1.197699 (O3).

<details><summary>Proof (try it first: for part 1 look for roots on the unit circle, for part 3 look at the roots of the derivative)</summary>

*Part 1.* The multipliers are the roots of $p(z)=z^{d+1}-z^d+K$. If $K\le0$, then $p(1)\le0$ and $p$ has a real root
$z\ge1$. For small $K>0$ one root is close to $1-K$ and the others are close to 0. A root on the circle, $z=e^{i\omega}$
with $0<\omega\le\pi$, satisfies $z^d(1-z)=K$. Since $1-z=2\sin\frac\omega2 e^{i(\omega-\pi)/2}$, this means
$K=2\sin\frac\omega2$ and $(2d+1)\omega=\pi+4\pi j$ with an integer $j\ge0$. The smallest such $K$ belongs to $j=0$ and
is $K_d$. There and at every later crossing roots move outwards, because $dz/dK=-1/p'(z)$ gives

$$\frac{d\lvert z\rvert^2}{dK}=\frac{2(2d+1)(1-\cos\omega)}{K\lvert(d+1)z-d\rvert^2}>0 .$$

So all roots are inside for $0<K<K_d$, and for $K\ge K_d$ never again.

*Part 2.* $K_2=2\sin\frac\pi{10}=1/\varphi$, and $K_d$ falls with $d$. For $d=1$ the loop is $x_{t+1}=x_t-Kx_{t-1}+w_t$.
Put $v=\mathbb E x_t^2$ and $c=\mathbb E x_tx_{t-1}$. Multiplying the loop by $x_t$ gives $c(1+K)=v$, and squaring it
gives $2Kc=1+K^2v$. Hence $v=\frac{1+K}{K(1-K)(2+K)}=\varphi^2$, and the cost is $v(1+K^2)=\varphi^2+1=\varphi+2$. For
$d=2$, $p(z)=(z^2-\varphi z+1)(z+1/\varphi)$ and $\varphi=2\cos\frac\pi5$. The pair on the circle does not decay: the
squared impulse response has the long-run mean $2/(13-6\varphi)=0.6076$, and the variance of $x$ is its running sum.

*Part 3.* Now $p(z)=z^{d+1}-az^d+K$, and $p'$ has the roots 0 and $\frac{ad}{d+1}$. By the theorem of Gauss and Lucas
they lie in the convex hull of the roots of $p$. So if all roots of $p$ are inside the unit circle, then $ad<d+1$. For
$a=2$ and $d=1$ the optimal gain is $\varphi$, the roots of $z^2-2z+\varphi$ are complex, and
$\lvert z\rvert^2=\varphi$. ∎

</details>

### The fair benchmark (core)

Hold equal: plant, sampling period, model, cost, constraints, state information, seeds, processor core, number format,
tolerance. State when the input is applied. Report median, 95th and 99th percentile and maximum time, missed deadlines,
work before deployment, and the cost at the delay that was reached. A test may pin costs, operation counts and the
identity $u_0=-Kx$ of unconstrained MPC, but not milliseconds, their ratios or their order.

| Controller for P2 | Multiply-adds and activations per decision (O9) | Work before deployment | Median and 99th percentile, 2026-12-24 (O17) |
|---|---|---|---|
| LQR gain | 2 | Riccati equation | 0.3 to 0.4 ns, not resolved |
| Plan of 10 inputs without bounds, inverse stored | 120 | one matrix inversion | 0.13 to 0.24 µs, 0.7 µs |
| Policy network, two layers of 64 units | 4,288 and 128 | training | 1.7 to 3.3 µs, 4.0 µs; in PyTorch 30 to 34 µs, 60 µs |
| MPC with $\lvert u\rvert\le1$, 10 steps, solver OSQP from a cold start | depends on the state: 50 iterations in the median, at most 250 | one factorization | 16 to 17 µs, 43 µs |
| One rollout of 20 steps of a learned model of the same size | 88,320 and 2,560 | training | 32 to 35 µs, 65 µs; in PyTorch 1.1 to 1.2 ms, 1.3 ms |
| Sampling planner: 512 such rollouts in one batch | 45,219,840 and 1,310,720 | training | 14 to 15 ms, 34 ms; in PyTorch 12 to 13 ms, 17 ms |

The policy is the same network in both languages, so at this size the clock measures the software, not the algorithm. If
one step of P2 lasts 10 ms, every row but the last fits into it and costs at least $J_1=11.56$. The sampling planner
needs two steps in the median and cannot start again before it is done, so its data are two and three steps old: even
with optimal plans it costs 33.93, 2.9 times as much (O2).

### What the comparisons show (core)

The table holds only comparisons in which both sides were tuned or the reason for the difference was isolated.

| Comparison | Result | What it isolates |
|---|---|---|
| Song et al. 2023 ([2310.10943](https://arxiv.org/abs/2310.10943)): racing quadrotor in simulation, MPC and RL on the same tracking objective | tracking loss 3.32 ± 3.14 for MPC and 12.62 ± 12.69 for RL on the nominal model, 71.26 ± 111.80 and 313.08 ± 344.88 on a more realistic one | The optimizer: MPC optimized the shared objective better. In real flights RL with a gate-progress objective won, 5.35 s with 85 % success against 5.54 s with 50 % for contouring MPC; only RL was trained on randomized models |
| Krinner et al. 2024 ([2403.17551](https://arxiv.org/abs/2403.17551)): the same track, MPC with gate constraints, tuned automatically on lap time | 5.38 ± 0.26 s in 10 of 10 flights; 5.41 ± 0.14 s, also 10 of 10, without the learned part of the model | Constraints and tuning closed the gap, not the learned model. The numbers for RL are those of Song et al.; the paper does not say whether RL was flown again |
| Czechmanowski et al. 2025 ([2504.02420](https://arxiv.org/abs/2504.02420)): small race car, same model, 20 laps each | mean lap 5.768 ± 0.10 s for RL, 5.804 ± 0.17 s for MPC; the paper does not say what ± means | Exercise 5 asks whether the difference is resolved |
| Kunapuli et al. 2025 ([2506.17832](https://arxiv.org/abs/2506.17832)): quadrotor in simulation, RL against a geometric controller, with equal access to objective, tuning data and feedforward | position error 0.119 ± 0.05 m for RL, 0.158 ± 0.20 m for the geometric controller; with a rigid arm 0.118 ± 0.05 m and 0.136 ± 0.10 m | With equal access the gaps are "much smaller than previously published" |
| Exact model on both sides: Ernst et al. 2009 ([doi](https://doi.org/10.1109/TSMCB.2008.2007630), `[in-kb]`), Lin et al. 2021 ([1910.12047](https://arxiv.org/abs/1910.12047)), Kaufmann et al. 2022 ([2202.10796](https://arxiv.org/abs/2202.10796)) | "essentially policies equivalent"; RL 5.8 % above the optimized benchmark; MPC "significantly better" | With an exact model and one objective, learning had no advantage. In Lin et al. RL was better under large model errors and worse outside its training range |

The conclusions, in agreement with `notes/rl_mpc_synthesis.md`:

1. With the same objective and an accurate model, online optimization was at least as good as RL.
2. RL won the race by a more direct objective and by training on varied models; MPC can use both.
3. The argument from computing time concerns amortization: a policy network, an LQR gain and an explicit MPC law all
   compute before deployment. Some of these papers give computing time as a reason to choose RL; none shows that it is
   why RL won.
4. The number of states does not decide. On hardware, linear MPC ran at about 500 Hz with 36 states (Bishop et al. 2025,
   [2509.17884](https://arxiv.org/abs/2509.17884)), nonlinear MPC on a desktop graphics card at 50 Hz with 61 (Fang and
   Chou 2026, [2604.07644](https://arxiv.org/abs/2604.07644)).
5. Online optimization can take a new constraint, target or model at any step; a policy knows only what it was trained
   on.

The roadmap also asks where the common theory is useful and where only vocabulary:

| Common idea | Useful | Only vocabulary |
|---|---|---|
| Monotone Bellman operator | stability of economic MPC (Week 16), safe sets and cautious values (Week 25) | as long as no one-step inequality has been checked |
| Lookahead as a Newton step (Week 19) | loss of second order in linear-quadratic problems if the resulting loop is stable, none below a threshold in finite ones | as a promise of second order for every problem: in Example 19.2 the loss is of first order |
| A cost that absorbs a wrong model (Week 20) | says where the error can go | as a recipe, because the cost contains the solution |
| MPC as a trainable policy (Week 23) | the optimal value has a gradient in the model and the weights at every state | for the plan itself, which has no gradient where an input reaches its bound |
| Belief as a state (Weeks 17 and 24) | the exact price of not knowing | when the belief has more variables than a grid can hold |

### Open problems (core)

| Problem, in the words of the source | Source | Met in |
|---|---|---|
| "It remains an open question to analyze the performance of policy gradient methods on LQG" | Hu et al. 2023, [2210.04810](https://arxiv.org/abs/2210.04810), p. 21 | Chapters 7 and 13 |
| "further research is required to extend these results to general uncertain linear systems" (minimax dual control) | Meijer and Rantzer 2026, [2608.20073](https://arxiv.org/abs/2608.20073), p. 21 | Week 17, option 4 |
| "a rigorous study of the significance of first-order backpropagation through the MPC layer compared to sampling the parameters is not available" | Reiter et al. 2026, Annual Reviews in Control 61:101045, p. 28; not in the arXiv version | Week 23, option 1 |
| "When precisely can complex policies mitigate compounding error?" (imitation) | Simchowitz et al. 2025, [2503.09722](https://arxiv.org/abs/2503.09722), p. 19 | Weeks 21-22, for the error of a model over many steps |
| "formal verification is still challenging for higher dimensional systems" (learned stabilizing controllers) | Li et al. 2025, [2506.01356](https://arxiv.org/abs/2506.01356), p. 10 | Weeks 18 and 25 |
| "Planning remains restricted to short horizons" (in a learned latent space) | Maes et al. 2026, [2603.19312](https://arxiv.org/abs/2603.19312), p. 9 | Weeks 21 to 23 |
| How often does a policy trained by TD3 or SAC with nearly the best return end on a cycle? | asked here; no count was found (search of December 2026) | Part 1 |

## Part 3: one page on representation (core)

What must a learned state keep, for prediction and for control? In one family of plants both answers are exact rankings
of the modes, and they differ only because of unstable modes.

**Proposition 28.2.** Let $dx=(Ax+u)dt+dw$ with symmetric $A$, unit noise and cost $\lvert x\rvert^2+\lvert u\rvert^2$
per unit time. Let $a_i$ be the eigenvalues of $A$, the growth rates of its modes, $\kappa_i=\sqrt{a_i^2+1}$ and
$\mu_i=a_i+\kappa_i$.

1. The optimal controller is $u=-Px$ with $P=A+(A^2+I)^{1/2}$. Its loop $-(A^2+I)^{1/2}$ is the same for $A$ and $-A$,
   so recorded states do not show whether the plant is stable.
2. On data of this loop the best linear state $z=Ex$ with $k$ components keeps $k$ modes; which ones depends on its
   task.

| Task of $z$ | Modes kept | Decided by |
|---|---|---|
| predict $x$ a time $\tau$ later by least squares, without seeing the input | the smallest $\lvert a_i\rvert$ | $e^{-\kappa_i\tau}/\sqrt{2\kappa_i}$: correlation times standard deviation |
| the same for $z$ itself, if its components are uncorrelated with variance 1 | the smallest $\lvert a_i\rvert$ | the correlation $e^{-\kappa_i\tau}$ |
| predict the input $u$ | the largest $a_i$ | its standard deviation $\mu_i/\sqrt{2\kappa_i}$ |
| let the controller act optimally on $k$ modes and never on the others | the largest $a_i$ | extra cost of a neglected mode: $\mu_i^2/(2\lvert a_i\rvert)$ if $a_i<0$, infinite if $a_i\ge0$ |

For a stable plant the smallest $\lvert a_i\rvert$ are the largest $a_i$, and the rankings agree.

<details><summary>Proof (try it first: everything commutes with A, so treat one mode at a time)</summary>

*The loop.* Put $H=(A^2+I)^{1/2}$. Then $P=A+H$ commutes with $A$, is positive definite and satisfies $2AP-P^2+I=0$,
because $(P-A)^2=H^2$. The loop $A-P=-H$ is stable and even in $A$.

*Predicting the state.* The stationary covariance $X=(2H)^{-1}$ solves $-HX-XH+I=0$, and
$\mathbb E[x_{t+\tau}\mid x_t]=e^{-H\tau}x_t$. The error of predicting from $z$ with a matrix $D$ is a constant plus the
squared Frobenius norm of $(e^{-H\tau}-DE)X^{1/2}$. By the theorem of Eckart and Young the best $DE$ of rank $k$ keeps
the $k$ largest singular values $e^{-\kappa_i\tau}/\sqrt{2\kappa_i}$, which belong to the smallest $\kappa_i$. For the
second row let $U=EX^{1/2}$, which has orthonormal rows. The covariance of $z$ with its later value is
$Ue^{-H\tau}U^\top$, and the error of the best linear prediction is $k$ minus the squared Frobenius norm of this matrix.
Its eigenvalues are at most the $k$ largest $e^{-\kappa_i\tau}$, by the interlacing theorem of Cauchy, with equality if
$U$ spans their modes.

*Predicting the input.* The same argument with $P$ in place of $e^{-H\tau}$ gives the singular values
$\mu_i/\sqrt{2\kappa_i}$. With $a_i=\sinh\theta$ their squares are $e^{2\theta}/(2\cosh\theta)$, whose logarithm has the
derivative $2-\tanh\theta>0$.

*Neglecting a mode.* Modes do not interact. An optimally controlled mode costs $\mu_i$. A neglected one costs
$\mathbb E x^2=\frac1{2\lvert a_i\rvert}$ if $a_i<0$, and its variance grows without bound if $a_i\ge0$. The difference
is $\frac1{2\lvert a_i\rvert}-\mu_i=\frac{\mu_i^2}{2\lvert a_i\rvert}$, since $\mu_i^2=1+2a_i\mu_i$, and both factors
grow with $a_i<0$. If more than $k$ modes have $a_i\ge0$, every choice costs infinitely much. The kept modes are unique
if the $k$-th and the next value in the ranking differ. ∎

</details>

*Example.* `A = [[1/6, 7/12], [7/12, 1/6]]` has the unstable mode $x_1+x_2$ and the stable mode $x_1-x_2$ (O14).

| | $x_1+x_2$, rate $\frac34$ | $x_1-x_2$, rate $-\frac5{12}$ | Kept |
|---|---|---|---|
| Correlation with itself one time unit later | 0.287 | 0.338 | stable mode |
| Variance of the optimal input | $\frac85$ | $\frac8{39}$ | unstable mode |
| Cost if the controller acts on this mode only; the optimum is $\frac83$ | $\frac{16}5$ | infinite | unstable mode |

This is proved only for symmetric $A$ with an input on every mode and equal weights; I did not find it stated elsewhere
(search of December 2026). Published are two existence results. For some unstable plants and data the prediction loss
with the usual Gaussian regularizer has a minimizer that drops every unstable mode (Toso et al. 2026,
[2610.07540](https://arxiv.org/abs/2610.07540), Lemma 2). Under conditions on the latent dimension the multi-step loss
has a global minimizer from which no gain stabilizes the plant (Lutkus et al. 2026,
[2610.40931](https://arxiv.org/abs/2610.40931), Theorem 5.7).

## Numbers the companion must reproduce

For P1 and P2, $Q=I$, $R=1$ and $W=I$.

| Label | Quantity | Setting | Value | How obtained |
|---|---|---|---|---|
| O1 | $J_0,\dots,J_3$ | P1, $a=1$; P1, $a=2$; P2 | $\varphi+d$; 4.236068, 17.944272, 72.777088, 292.108351; 4.954584, 11.557754, 23.895126, 43.966702 | twice: Riccati equation of the plant that also stores the inputs on their way; covariance of the predicting loop |
| O2 | cost with data of age $d$ to $2d-1$; with a plan every $m$ steps | P1, $a=1$; P2, $d=2$ | folded in Exercise 2, and 33.930914 or 2.936 $J_1$; $\varphi+\frac{m-1}2$ | covariance |
| O3 | ignored delay: radius for $d=1,2,3$; multipliers for $d=2$; cost for $d=1$; growth for $d=2$ | P1, $a=1$ | 0.786151, 1, 1.070177; $e^{\pm i\pi/5}$, $-1/\varphi$; 3.618034; 0.607571 | eigenvalues; covariance; impulse response |
| | radius for $d=1$ | P1, $a=2$; P2 | 1.272020; 1.197699 | eigenvalues |
| O4 | $K_0,\dots,K_5$ | P1, $a=1$ | 2, 1, 0.618034, 0.445042, 0.347296, 0.284630 | bisection; no larger gain up to 4 is stable |
| O5 | limit $1+\frac1d$; largest $a$ for the optimal gain | $d=1,\dots,4$; $d=1$ | a gain exists 0.02 below the limit, none 0.02 above; folded in Exercise 4 | search over gains; bisection |
| O6 | $J_1/J_0^2$; $J_2/J_0$ | P1, four values of $a$; $a=1$ | 1; folded in Exercise 1 | Riccati equations |
| O7 | crossover, phase margin, delay margin | P1, $a=1$; P1, $a=2$; P2 | folded in Exercise 3; 53.45°, 29.77°, 0.557; folded | loop transfer on the unit circle |
| O8 | largest true over modelled input gain | P1, $a=1$, $d=0$ and 1 | $2\varphi$, $\varphi^2$ | bisection |
| O9 | operation counts | benchmark | as there; the last row equals 10,546 evaluations of the policy | sizes of the stored arrays |
| O10 | Welch's test; laps for 80 % power; chance of 10 of 10 | race car; quadrotor | folded in Exercise 5 | formulas, $t$ distribution |
| O11 | error rates; $16a^4h$; loss of certainty equivalence at $(1,0.05)$ | option 4 | 0.0403, 0.807, 0.00025, 0.831; 0.328, 0.16, 0.8, 0.332 and 1.659; 0.873 to within 0.015 | exact fractions; $1.6\cdot10^7$ simulated steps |
| O12 | core-hours; days of a graphics card as recorded; power of a two-sided test at 5 %; sign-flip test of the first test with the seed as the unit | options | as there; option 2: 11.3 to 33.3 (135 to 200 hours on an RTX 3090, here two to four times slower), option 3: 16.9 (150 runs of 2.7 hours on an RTX A5000); 0.81 for 170 models at 23.3 % against 11.7 %, 0.80 for 435 at 10 % against 5 % and for 400 at 5.8 % against 2 %; 0.125 | arithmetic from the time per run; normal approximation; enumeration |
| O13 | upper end of the 95 % interval for 0 of 2; second pendulum experiment | Part 1 | 84 %; as there, counts to within 60 | binomial; script of Weeks 21-22, only with `--full` |
| O14 | example of Part 3; $P$; covariance of $x$ | plant given there | as there; `[[4/3, 2/3], [2/3, 4/3]]`; `[[28, -2], [-2, 28]]/65` | Riccati and Lyapunov equations; search over all $E$ with $k=1$ |
| O15 | violations of the four rankings in Proposition 28.2 | 40 random symmetric $A$, 5 modes, $k=1,\dots,4$ | 0 | singular values, eigenvectors, Lyapunov equations |
| O16 | first pendulum experiment; recurrent models; pilot of option 4 | Part 1 | as there; losses 0.816 to 0.866 with the belief, 0.878 to 1.057 with memory | recount of the raw output; not in the script, needs hours |
| O17 | run times | AMD 3990X, one thread, machine half loaded | benchmark: range of the medians and largest 99th percentile of twelve runs, of six for the stored inverse | Julia 1.11.7, PyTorch 2.12.0; not in the script |

## Companion

The control part reuses `dare_gain` and `spectral_radius` (`experiments/julia/week13/lqr.jl`) and `build_mpc_qp` and
`solve_mpc` (`week15/mpc.jl`), so it is in Julia.

| File | Content | Tests | |
|---|---|---|---|
| `experiments/julia/week28/latency.jl` | `delayed_cost` (Fact 2), `stored_input_plant`, `ignored_loop`, `critical_gain`, `loop_cost` | tier 1: O1 by both routes, O2 to O8; tier 2: seeded simulation of P1 within four standard errors | core |
| `experiments/julia/week28/bench.jl` | the six rows of the benchmark, `multiply_adds`, a dated table | tier 1: O9 and $u_0=-Kx$; tier 4: the timing, which asserts nothing about time. Fix `adaptive_rho_interval` of OSQP, or its iteration count depends on the clock | core |
| `experiments/python/week28/bench_policy.py` | policy and learned model in PyTorch | tier 1: O9 | core |
| `experiments/python/week28/modes.py` | `optimal_loop`, `best_encoder`, `neglect_cost` | tier 1: O14, O15 | core |

Measured: oracle script 3 s, with `--full` 20 s; timings 20 s in PyTorch, under a minute in Julia after compilation.

## Figures

1 (core). Average cost against $d$, logarithmic, for P1 with $a=1$ and P2: predicted, and ignored, which ends at $d=1$
on P1 and at $d=0$ on P2 (O1, O3).

2 (core). Unit circle and multipliers of P1 with $a=1$, $K=1/\varphi$ and $d=1,2,3$ (O3, O4).

## Exercises

**1 (core). A square.** Show that on P1 with noise of variance 1, for every $a$, one step of delay squares the cost:
$J_1=J_0^2$. What is $J_2/J_0$ for $a=1$?

<details><summary>Answer (try it first: clear the denominator in the Riccati equation)</summary>

$P=1+\frac{a^2P}{1+P}$ gives $P^2=1+a^2P$, and the right side is $\bar P_1=J_1$. For $a=1$,
$J_2/J_0=(\varphi+2)/\varphi=\sqrt5$ (O6).

</details>

**2 (core). A busy solver.** A solver needs $d$ periods, starts again as soon as it is done, and delivers a plan for $d$
steps. Find the average cost on P1 with $a=1$. What changes if $d$ solvers start one period apart?

<details><summary>Answer (try it first: how old are the data in each of the d steps?)</summary>

A plan computed from $x_t$ is used in steps $t+d$ to $t+2d-1$. So the ages are $d,\dots,2d-1$, and the cost is the mean
of $J_d,\dots,J_{2d-1}$, here $\varphi+\frac{3d-1}2$ (O2). With $d$ solvers the age is always $d$ and the cost
$J_d=\varphi+d$.

</details>

**3 (core). Delay margin.** For the optimal gains of P1 with $a=1$ and of P2, find the frequency at which the loop
transfer $K(zI-A)^{-1}B$ has modulus 1, the phase margin, and the steps of delay that use it up.

<details><summary>Answer (try it first: a delay of d steps multiplies the loop transfer by a number of modulus 1)</summary>

On P1 $\lvert e^{i\omega}-1\rvert=K$ gives $\omega=\pi/5$. The phase there is $-\frac\pi2-\frac\omega2$, so the margin
is $\frac{2\pi}5$, or 72°. A step of delay costs $\omega$, or 36°, so exactly two steps use it up, in agreement with
Proposition 28.1. On P2 the crossover is at 65.53° per step, the margin 39.06° and the quotient 0.596, so one step is
too much (O7). The gain margin does not show this: without delay P1 tolerates 3.236 times the gain.

</details>

**4 (core). Which plants tolerate one ignored step?** Let $x^+=ax+u$ with $a>0$. For which $a$ is the loop stable with
the optimal gain of P1? For which $a$ is there any gain that makes it stable?

<details><summary>Answer (try it first: z² - az + K with positive a and K has both roots inside exactly if K < 1 and a < 1 + K)</summary>

For the optimal gain the second condition always holds, because $a-K$ is the multiplier of the loop without delay and is
below 1. The gain $K=\frac{aP}{1+P}$ with $P^2=1+a^2P$ grows with $a$ and equals 1 at $a=\sqrt2$, where $P=1+\sqrt2$. So
the optimal loop is stable exactly for $a<\sqrt2$ (O5). Some gain works exactly for $a<2$: choose it below 1 and above
$a-1$.

</details>

**5 (core). Reading a comparison.** Two controllers drove 20 laps each: 5.768 ± 0.10 s and 5.804 ± 0.17 s, read as mean
and standard deviation. Is the difference resolved? How many laps would show it? Do ten successes in ten flights rule out
a rate of 85 %?

<details><summary>Answer (try it first: the standard error of the difference)</summary>

The standard error is 0.044 s, so $t=0.816$ with 30.7 degrees of freedom and $p=0.42$: not resolved. For 80 % power at
the 5 % level $n=(1.960+0.842)^2(0.10^2+0.17^2)/0.036^2$, that is 236 laps for each controller. A rate of 85 % gives ten
of ten with probability 0.20 (O10), so it is not ruled out.

</details>

**6 (core). When does prediction drop the wrong mode?** Take one unstable mode with rate $a$ and one stable mode with
rate $-\alpha$. When does the best predictive encoder with one component drop the unstable one? What if it must predict
the input?

<details><summary>Answer (try it first: compare absolute values)</summary>

Exactly for $a>\alpha$: the faster the unstable mode grows, the more strongly the optimal controller damps it, and the
less of it is left to predict. An encoder that predicts the input keeps the unstable mode for every $a>0$, by the third
row of the table in Proposition 28.2.

</details>

## Traps

| False or misleading | True | Source |
|---|---|---|
| A policy of 0.2 ms and an optimizer of 20 ms belong to different regimes | Not if the sampling period is above 20 ms: then both act one period late, at the same cost | Theorem 28.1 |
| The large gain margin of LQR protects against delay | P1 with $a=1$ tolerates 3.236 times the gain, and two steps of delay are too many | O3, O8 |
| The order of measured times belongs to the algorithms | The same policy takes about 2 µs or 30 µs, depending on the software | O17 |
| Certainty equivalence is a weak baseline | On the switching plant it uses the exact filter, and no run with memory has beaten it yet | O16 |
| A latent state that predicts well keeps what control needs | Prediction ranks by $\lvert a\rvert$, control by $a$ | Proposition 28.2 |

## Reading order

| | Source | For what | Access |
|---|---|---|---|
| 1 | Cervin 1998, *Dual Control of an Integrator Using Neuro-Dynamic Programming* | gate: the closest predecessor of option 4 | [free](https://lup.lub.lu.se/student-papers/record/8848550) |
| 2 | Sawant et al. 2023, Sections 4 and 5 | gate: what option 1 may still claim | [free](https://arxiv.org/abs/2301.01667) |
| 3 | Song et al. 2023, *Optimization Method versus Optimization Objective* | the best controlled comparison | [free](https://arxiv.org/abs/2310.10943) |
| 4 | Krinner et al. 2024, Table I | the answer of MPC on the same track | [free](https://arxiv.org/abs/2403.17551) |
| 5 | Kunapuli et al. 2025, Section IV | how a comparison becomes unfair | [free](https://arxiv.org/abs/2506.17832) |
| 6 | Reiter et al. 2026, Section 12 | open questions on MPC with RL | [free](https://publications.syscop.de/Reiter2026.pdf); the older arXiv version is `[in-kb]` |
| 7 | Toso et al. 2026, Lemmas 1 and 2 | representation | [free](https://arxiv.org/abs/2610.07540) |
| 8 | `notes/rl_mpc_synthesis.md`, Section 4 and the conclusion | must say the same as the chapter | this repo |

## Your choices

| Choice | Options | Recommended, with the reason |
|---|---|---|
| Capstone | the four options, as recorded or restated | option 4 restated, then option 1 restated; reasons in Part 1 |
| Type of the loop | a fifth option; or an outcome measure | outcome measure; reopen if, of 200 models within 2 % of the best cost on a plant with more than two states, 10 % have the wrong type |
| Matrix and tie-break | leave; or add rows for Weeks 8, 14, 18, 19 and 25, and then ask for one core or two supporting weeks after the gate | the second, before the gate: the rule sees only what the matrix contains |
| Dates in the roadmap | keep; or "the gate falls eight weeks after Week 16 starts, Week 28 twenty-two" | the second: a start on 2026-12-28 gives 2027-02-22 and 2027-05-31 |
| *Write* entry of Week 26 ("why a 0.2 ms policy and a 20 ms optimizer live in different deployment regimes") | keep; or "what a period of latency costs, and when it separates a policy from an optimizer" | the second: the present wording assumes the answer |
| *Extend* entry of Week 26 (JAX timing) | keep; or drop | drop: the batch in the benchmark already shows what batching does. The *Extend* entry of Week 23, planning against actor-only inference, can move here: the benchmark has a row for each |
| What to cut if the slot is too small | the table of comparisons down to Song et al. and Krinner et al., which Chapter 10 also needs; then part 3 of Proposition 28.1 with Exercise 4 | in this order |
| Division of the 2,500 words of the core | | opening 200, latency and delay 750, benchmark 350, comparisons and conclusions 650, open problems 100, representation 450 |
| Size of the capstone report | fixed now; or after the gate | after the gate: the options differ too much |

## How sure this is

| Statement | Source | Checked by | Not checked |
|---|---|---|---|
| Theorem 28.1 | classical; the step to all policies was written for this brief | second derivation; O1 by two routes | where it was first printed |
| Proposition 28.1 | parts 1 and 3 are known (Levin and May 1976, [doi](https://doi.org/10.1016/0040-5809%2876%2990043-5); Kuruklis 1994, [doi](https://doi.org/10.1006/jmaa.1994.1457)); proofs written for this brief | second derivation; O3 to O5 | these two papers: I know them only as quoted by later ones |
| Tolerance to a wrong input gain | derived for this brief | O8 | no proof is printed here |
| Proposition 28.2 | derived for this repo | second derivation; O14, O15 | older work on model reduction, which two searches cover poorly |
| Comparisons and quotations | published | the text of each paper | Cervin's thesis was read through character recognition |
| Loops in Part 1 | numerical experiments, one pendulum and one double well | recount from the raw output; O13 repeats the first with other random numbers | plants with more states; other seeds of the recurrent models |
| Pilot of option 4 | numerical, small budget, memory at one setting only | recount from the raw output | the full budget was not run |
| Run times | measured on one processor on one day while other programs ran | repeated on the same day | an idle machine; other processors |
| No earlier study with the comparison of option 4 | eight searches in December 2026 | one of them repeated independently | work under other names, for example in economics |
| Stop rules, amended matrix, confidences | judgement | | |
