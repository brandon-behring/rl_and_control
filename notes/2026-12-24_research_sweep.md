# Research sweep, December 2026

What this repository claims, plans and cites was compared with the literature, the tools and its own code on 2026-12-23
and 2026-12-24, starting from commit `6bfce33`. This note says what came out, what changed because of it, and what only
the owner can decide. The details are elsewhere: the week briefs in `references/briefs/`, the audit of the published
chapters in `audits/2026-12-24_math_audit_ch01-15.md`, and the record of corrected statements in `CORRECTIONS.md`.

## 1. What came out

1. **The published chapters contain false statements.** The derivations that the chapters carry out are right. Many
   sentences around them are not: the audit has 242 findings, and 28 of them are of high severity. Examples: a circular
   proof in Chapter 1, a wrong error constant in Chapter 2, a policy gradient without its factor $\gamma^t$ in Chapters
   7 and 8, continuous-time gain margins claimed for a discrete-time plant in Chapter 13, and a stability proof in
   Chapter 15 that cites a theorem the book does not contain. The site also printed its two tables as raw text, named
   authors twice in front of a citation, and showed the state vector as a bold h in Chapters 11 to 15. Repairs with tests
   are in pull request #12, which is separate because merging it publishes the site.
2. **The plan for Weeks 16 to 28 holds, and the order need not change.** Each week now has one claim, one theorem that
   can be proved in the chapter, and exact numbers that its companion must reproduce. The first designs were together
   about one and a half times too large for their slots, so every brief marks its core.
3. **The reference layer sent readers to wrong papers.** Six arXiv numbers in the paper index opened a different paper,
   and 26 of the 91 findings with an arXiv number were contradicted or not supported by the paper they described. These
   rows, the dossiers and the synthesis essay are corrected.
4. **The central argument of the synthesis essay needed another conclusion.** The record does not show that model
   predictive control (MPC) is impractical where reinforcement learning (RL) succeeded. In the best controlled
   comparison, on one racing quadrotor, learning won because it optimized a better objective, and optimization won when
   both had the same objective ([arXiv:2310.10943](https://arxiv.org/abs/2310.10943)). A year later the same laboratory
   matched the lap time with an optimizer ([arXiv:2403.17551](https://arxiv.org/abs/2403.17551)).
5. **Brax has to leave the plan.** Since 2026-12-05 its README says that it "is no longer being maintained". Its last
   release calls a JAX function that the version in this repository's lock file no longer has, so its PPO and SAC
   trainers stop with an error.

## 2. Decisions for the owner

Nothing in this table has been carried out. The third column gives the option that the evidence favours.

| Decision | What is known | Recommended |
|---|---|---|
| Merge the chapter corrections (#12) | The merge redeploys the site. The false statements are public now. Briefs and record cite the corrected statements | Yes, after reading the high findings of the audit, and before this branch or together with it |
| Take Brax out of the plan | It appears in `CLAUDE.md`, `README.md`, `roadmap.md`, `STYLE.md`, `pyproject.toml`, the issue template and capstone option O1 | Yes. Write the small JAX environments in this repo; use MuJoCo MJX only where a body model is needed |
| Size of the chapters | One slot of two weeks holds a chapter like Chapters 13 to 15. In this unit the first designs add up to 14.9 for ten slots, and the cores of the briefs to 10.2, about 31,000 words | Adopt the cores. If more is wanted, one extra slot moves the end of Week 28 by two weeks |
| Six topics that no week covers | What the discount does to the stability of the optimal loop; multipliers as gradients of the value; the price of not knowing the plant; estimation as least squares; when tuning by gradient is safe; imitation before offline learning | As the briefs place them: the first as a section of Week 19, the second in Week 16 (Theorem 16.2), the third as the core of Week 17, the fourth in Week 24 (Theorem 24.1), the last two as exercises in Weeks 20 and 25 |
| Week 16's slot | It holds a chapter, the repairs it rests on, and a backfill batch of seven companion units | Only the pendulum unit (B3) with Week 16; the other six in Week 23's slot, which is the lightest |
| JAX unit B2 (REINFORCE and SAC) | The plan puts it inside Weeks 21 to 23, but no companion of Weeks 20 to 25 uses a JAX actor | Let it wait until the capstone needs one, and then without Brax |
| PETS-style planner in Weeks 21-22 | The chapter's claim does not need it | Cut it, with a line in `DEFERRED_IDEAS.md` |
| Capstone options | O1 is written for Brax. The title of O2, Mamba dynamics inside MPC, was carried out in 2025. The comparison that O3 plans has been published. O4 names no optimum to compare with | Keep four options, restated as in the brief for Weeks 27 and 28. First O4: what does it cost not to know the plant, and how much of that does learning win back? Second O1: tune the cost, or fit the model? The type of the closed loop (rest, cycle, escape) is an outcome measure of whichever option wins, and not a fifth option |
| Rule for the capstone gate | The rule weighs only the core weeks of the matrix in `notes/curriculum_design.md`. The matrix has no row for Weeks 8, 14, 18, 19 and 25, and O4 has no core week after the gate | Amend the matrix before the gate, then apply the rule |
| Electives | Hierarchy (E-C) has a theorem and an exact example but no claim that needs a chapter. Sim-to-real (E-D) mixes a part that can start now with a part that needs hardware | Keep E-A, E-B and E-C deferred. Split E-D; its first part, when to randomize, identify or adapt, is the best first piece after Week 28. Record the choice of the next measurement as deferred and KL control as out of scope |
| Additions to Part I | Eight are ranked in the electives brief | The first four, about 100 lines: the natural gradient as a damped greedy step (Chapter 8), a policy-gradient step that is Newton's method (Chapter 13), why a ridge term stabilizes off-policy TD (Chapter 5), and a protocol for comparing seeds (Chapter 8) |
| Wording of the plan for Weeks 16 to 28 | Each brief ends with a table *Your choices*, with the roadmap's present wording and a proposed one | Take them week by week, when the week begins |

## 3. What changed in the repository

- **Paper index** (`references/paper_index.md`): 344 rows instead of 132, in 20 sections, two of them new
  (robust control, and the choice of the next measurement). Every arXiv number and DOI was opened, and title and authors
  were compared.
- **Synthesis essay** (`notes/rl_mpc_synthesis.md`): the sections on where RL has won, on the Newton interpretation, on
  decision-aware models and on adaptive control have new conclusions.
- **Evidence matrix, dossiers 01 to 10, books, courses, repositories, watchlist:** corrected against the sources.
- **`CORRECTIONS.md`** (new): 153 entries with old text, new text and evidence, and a short list of wrong forms that a
  careful writer could write again.
- **Week briefs** (`references/briefs/`, new): one page per remaining week, one for the electives, one index page with
  shared plants, shared facts and notation, and a script per page that recomputes every number on it.
- **Audit** (`audits/2026-12-24_math_audit_ch01-15.md`, new): the findings on the published chapters.
- **Not changed:** the week entries of `roadmap.md`, the capstone options, the deferred ideas, and everything in the
  table above.

## 4. What is new outside since the plan was written

| Week | Development | Consequence here |
|---|---|---|
| 16 | Suitable terminal costs turn the practical stability of economic MPC into asymptotic stability (Grüne and Zanon, [arXiv:2412.13538](https://arxiv.org/abs/2412.13538); for linear-quadratic problems [arXiv:2501.03691](https://arxiv.org/abs/2501.03691)). A tutorial on receding horizons and dissipativity notes that a negative storage function is a subsolution of the Bellman equation (Hall et al. 2026, [arXiv:2609.36858](https://arxiv.org/abs/2609.36858)) | The chapter proves the case with terminal ingredients and points to these for the rest |
| 17 | A survey of dual control for linear systems (Meijer and Rantzer 2026, [arXiv:2608.20073](https://arxiv.org/abs/2608.20073)). One direction of the theorem of Bar-Shalom and Tse (1974) was refuted in 2023 ([doi](https://doi.org/10.1109/TAC.2022.3151189)) | The survey is the best entry point; the chapter must not repeat the refuted half |
| 18 | A lower bound on the data needed to learn an LQG controller shows when a fragile problem is also hard to learn (Lee et al. 2026, [arXiv:2604.24442](https://arxiv.org/abs/2604.24442)) | Doyle's example of Chapter 13 is among the problems treated, so it gets a second meaning |
| 19 | For a class of partial differential equations, policy iteration converges quadratically in a Hölder norm once it is close; the global result, in the sup norm, is geometric (Gomes et al. 2026, [arXiv:2611.15678](https://arxiv.org/abs/2611.15678)) | It supports the claim that the rate depends on the class of problem and on the norm |
| 19, 28 | A theorem connects the error in the return with practical stability of the closed loop (de Priester and Sanfelice, [RLC 2026](https://rlj.cs.umass.edu/2026/papers/Paper48.pdf)) | It is the first general statement of this kind that the search found |
| 21-22 | The failures of MBPO on the DeepMind Control Suite are traced to two faults: a scale mismatch between dynamics and reward targets, and residual prediction (Barkley and Fridovich-Keil, [arXiv:2510.01457](https://arxiv.org/abs/2510.01457)). Search can fail with a perfect model ([arXiv:2601.21306](https://arxiv.org/abs/2601.21306)) | The failures are not evidence against short rollouts from a model. Compare learned models with current model-free agents, not only with SAC |
| 23 | Newt ([arXiv:2511.19584](https://arxiv.org/abs/2511.19584)) and MBDPO ([arXiv:2605.26282](https://arxiv.org/abs/2605.26282)) train one agent on 200 tasks. acados differentiates through nonlinear MPC ([arXiv:2505.01353](https://arxiv.org/abs/2505.01353)) | TD-MPC2 is no longer the largest case, and the solver list of dossier 08 has new entries |
| 24 | A stable linear recurrence with a nonlinear readout can serve as a nonlinear observer (Andrieu et al. 2026, [arXiv:2611.09217](https://arxiv.org/abs/2611.09217)). A Mamba predictor ran inside MPC on a laboratory bench ([doi](https://doi.org/10.1109/OJCSYS.2026.3724785)) | The first supplies the nonlinear half of the chapter's claim; the second takes the title of capstone option O2 |
| 25 | A safety filter built from a barrier function can add undesired equilibria, limit cycles and unbounded trajectories to a stable loop (Mestres et al., [arXiv:2501.09289](https://arxiv.org/abs/2501.09289)); for planar linear plants the region of attraction is known, with its homoclinic transition (Kiss et al. 2026, [arXiv:2610.21221](https://arxiv.org/abs/2610.21221)). In a comparison with 160,000 trained policies no offline algorithm dominates ([arXiv:2609.13730](https://arxiv.org/abs/2609.13730)) | The first gives exact thresholds to reproduce; the second settles that no single offline algorithm needs to be defended |
| 28 | Robust nonlinear MPC with 61 states ran on hardware at 50 Hz ([arXiv:2604.07644](https://arxiv.org/abs/2604.07644)) | There is no fixed number of states above which MPC is impractical |
| Tools | Brax ended (2026-12-05); gymnax 1.0 broke PureJaxRL and Rejax; MuJoCo Playground 1.x uses PyTorch and Warp instead of JAX | Pin `gymnax==0.0.9` where these programs are used, and keep JAX environments in the repo |

## 5. Results derived for this repository

The search for a claim that each chapter can defend produced statements that the searches of December 2026 did not find in
print. That is a statement about the search, not a claim of novelty. Each has a proof in its brief, a second derivation by
another agent, and a script that recomputes its numbers.

| Brief | Result | What is open |
|---|---|---|
| 16 | On a published one-state plant with a cheap cycle, economic MPC settles at the best steady state if $a \ge \tfrac12$ and on the cycle if $a < \tfrac12$, for every horizon (Proposition 16.4) | whether the bound on the input is needed |
| 17 | For $x^+ = ax + \beta u + w$ with standard normal noise, cost $(x^+)^2$ and an unknown sign $\beta = \pm1$, not knowing the sign adds in the end at least twice the entropy of the belief to the cost, 1.386 at equal odds, and a finite amount for every $a$ (Theorem 17.4). At equal odds and with three or more steps to go a small probe always pays (Theorem 17.5). If the sign flips with probability $h$ per step, acting on the likelier sign has infinite average cost exactly for $4a^2h \ge 1$ (Theorem 17.7) | two short papers on such problems, of 1981 and 1989, were read only as abstracts |
| 18 | Below the smallest achievable attenuation level, value iteration from zero reaches an inadmissible matrix after finitely many steps (Theorem 18.1). This gives a test that ends on both sides of the level | no bound on the number of steps; a standard book on such games was not read |
| 19 | For $x^+ = ax + bu$ the discounted optimal loop is stable exactly above an explicit discount $\gamma_c$ (Theorem 19.5). For $x^+ = 2x/(1+x^2) + u$ the whole diagram is exact: the origin loses stability at $\gamma = \tfrac13$ in a subcritical pitchfork, and between $\tfrac13$ and 0.383 the start decides where the optimal loop ends (Theorem 19.6) | whether the optimal control is unique for $\gamma > 0.405$ |
| 20 | Two printed statements of the theorem on MPC with a wrong model need another hypothesis or another form; the brief has exact counterexamples and a repaired statement (Theorem 20.1). On the double integrator, quadratic weights without a cross term, with the terminal cost that belongs to the model, make MPC on a wrong input gain exactly optimal only if the true gain is between 0.755 and 1.240 times the modelled one | the journal versions were not compared with the preprints |
| 21-22 | A branched rollout should take one more model step exactly as long as the error of that step is smaller than the distance between the current policy and the one that recorded the data (Proposition 21.1) | whether it is in print |
| 23 | For planning by sampling, the share of samples that carries the weight falls at least geometrically with the length of the lookahead (Corollary 23.2) | planners that adapt their covariance |
| 24 | Every linear recurrence with the least one-step loss is the Kalman predictor plus extra poles, which are stable if the layer is. What it imagines without data has the plant's own poles besides these (Theorem 24.2) | when a small error in the input map destabilizes the plant |
| 25 | The usual discounted safety value can call doomed states safe, never the reverse. An explicit condition on the discount removes the error, and near a boundary with positive margin no discount below one does (Theorem 25.2). A rule for offline safe learning that was proposed in print does not keep the set safe in general; the brief has a counterexample | whether the authors' proof, which was not available, uses a further hypothesis |
| 27-28 | For a linear plant with a symmetric matrix and an input on every mode, the best low-dimensional state for prediction and the best one for control are two exact rankings of the modes. They differ only because of unstable modes (Proposition 28.2) | plants outside this class; the search in the literature on model reduction was thin |
| Electives | A linear controller with memory can stabilize $x^+ = ax + bu$ with a constant unknown $b$ within $\pm\delta$ of its mean exactly if $\delta < 2a/(1+a^2)$; one fixed gain needs $\delta < 1/a$; a nonlinear controller needs only the sign (Theorem D). On a one-state plant, three players who follow their own gradients can circle a unique equilibrium, while two cannot (Theorem A) | who first stated the linear limit for all linear controllers |

## 6. What is not known, or was not checked

- **No person has reviewed this work.** Research, checks and proofs were done by language-model agents. A second one that
  had not written the result checked it, except for the three reports named next. Such a check finds slips; it does not
  replace a reader who knows the field. The proofs in the briefs are short so that they can be read.
- Three first-round reports had no second check: the state of the tools, the inventory of this repository's assets, and
  the integrity of the references. Their facts were read from the live source on the day, and versions age quickly.
- 138 of the 185 rows in the dossier ledgers are still marked unverified, by this repository's rule that a row is
  verified when a chapter cites it. Their links were opened in this sweep; their findings were not all read.
- No GPU experiment and no training run longer than about ten minutes was made. Statements about deep agents rest on the
  papers' own tables.
- Seven findings on the chapters are open (#13). The most visible one is the sentence in the chapters' banner that
  says that tests pin the numeric claims. That is not true of every number in the prose.
- The confidence in the order of the capstone options is a judgement: about 65 % that O4 is the best choice, 80 % that O4
  and O1 are the best two. The pilot for O4 is small and mixed. With the exact belief as input, six of six policies beat
  the rule that acts on the likelier sign at one setting, and none of five did at another. With memory instead of the
  belief, none of eleven did, at 5 to 15 % of the planned budget.

## 7. How the work was done

Language-model agents did the work in three rounds.

1. **Breadth.** 23 topics gave 646 checkable statements. A second agent tested 552 of them against the source: 358 were
   confirmed, 192 were confirmed in part and then corrected, one was refuted, and one could not be checked. The other 94
   belong to the three reports named in Section 6.
2. **Depth.** Six topics were studied further (129 statements tested, none refuted), four reviewers derived the theorems
   for Weeks 16 to 19 again, one compared the plans of all weeks with each other, and one prepared the capstone gate.
3. **Repair.** Each finding on the chapters was fixed by one agent and tested by another. The changed reference layer was
   read by reviewers who made 326 remarks, and each remark was decided. Each week brief has an author and a checker.

All sources were read from the publisher, from arXiv or from the author's page. Where only an abstract could be read, the
index row or the brief says so.
