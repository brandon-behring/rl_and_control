# Finish the rl_and_control guide: Chapters 16–28, a new part on agents, electives, interactive figures

Plan of 2026-12-28, approved by the owner on that day. The checklist at the end is kept up to date; a new session
continues from it.

## Context

The guide stops at Chapter 15 of 28. The preparation for the rest has been finished since 2026-12-24, and nothing has
moved:

- **PR #12** corrects 234 of 242 audit findings (28 high) in the published Chapters 1–15. Merging it redeploys the site.
- **PR #15** adds eleven briefs for the remaining chapters: one each for Chapters 16 to 21 and 23 to 25, one for
  Chapters 27 and 28 together, and one for the two electives. Each has the claim, the proofs, the exact numbers, and
  an oracle script that recomputes them. The pull request also holds the corrected reference layer and the audit. It
  publishes nothing and must follow #12.
- Local `main` holds four unpushed commits (re-scope decisions D1–D6). They touch all 15 chapter headers.
- `feat/ch29-zermelo` (the navigation elective) exists only on this machine.
- Open issues: #8 (code that published chapters still owe), #9 (ch29), #13 (seven open findings), #14, #16.

No remaining chapter needs the GPU, a book or a paper. What was missing was the merge of the two pull requests and the
owner's decisions. This plan records the decisions and fixes the order of work.

**Finished means:** the site serves the corrected Chapters 1–15, Chapters 16–28 with the capstone report, a new
Part IV on agents (Chapters 31–33), the sim-to-real elective (Chapter 30) and six interactive figures. Every number on
a page is pinned by a test. Every pull request was read by two models that did not write it. Chapter 29 is finished
on this machine and waits for your word. No other finished work is left unpushed.

## Decisions (all answered 2026-12-28)

| | Question | Answer |
|---|---|---|
| 1 | Scope beyond Weeks 16–28 and the capstone | Browser demos; the code Weeks 3–14 still owe (#8); Chapter 29; the sim-to-real elective, part 1; RL for agents |
| 2 | PRs #12 and #15 | Re-check the 28 high findings, then merge #12, #15 and the four local commits, in this order |
| 3 | Review | GPT-6.3 Astra and Gemini Carbon each read every pull request independently before it merges |
| 4 | Publishing | A pull request merges when it passes the gate below, and what it changes under `guides/web` goes live with the merge. You read afterwards |
| 5 | Pace | All at once. One planned stop: the capstone choice. This replaces D1 (one chapter per two weeks) |
| 6 | RL for agents | A new part of three chapters: training; environments and checkers; the agent as a feedback loop |
| 7 | Size | The core of each brief; Chapters 19 and 21 (Weeks 21–22) in the full version. About 34,000 to 36,000 words |
| 8 | The December research's roadmap changes | Adopt all. This settles D7 as option C. Each chapter takes its brief's recommended choices |

Taken without a question; each can be changed by a word from you:

- Both models read all of #15, because your instruction names pull requests without exception.
- When Gemini Carbon's quota is used up, merges wait, writing continues, and I tell you at once.
- Chapters 29 (Zermelo) and 30 (sim-to-real) stay electives; the new part is Part IV with Chapters 31–33.
- The new part's code runs small exact environments on the CPU. It trains no language model and calls no hosted
  model. A small trained model is recorded as deferred.
- Six interactive figures: the five of the spine, and one in the new part.

## What approving this plan allows

- Restore `docs/STATUS.md` in the main checkout. I regenerated it by accident on 2026-12-28; only its date line differs.
- Commit and push on the branches named here, open their pull requests, and add fix commits to #12 and #15.
- Send the content of this public repository's pull requests to OpenAI (GPT-6.3 Astra) and Google (Gemini Carbon),
  through the hub's wrapper, and post each review's table of findings as a comment on its pull request.
- **Merge without asking again every pull request that passes the gate, including the merges that publish the site.**
- Add Part IV to the roadmap and the site. Edit `roadmap.md`, `STYLE.md`, `CLAUDE.md`, `README.md`,
  `pyproject.toml` with `uv.lock`, and the Julia `Project.toml` with `Manifest.toml`, as listed below.
- Start writer and reviewer agents, at most three writers at a time.
- Open and close issues in this repository, retire the worktrees of merged branches, update this project's memory.

**Still waits for you:** the capstone choice, and the compute it starts; everything about Chapter 29 beyond local
work; a review finding that stays disputed; a stand-in when a review model is unavailable; anything in the website
repository or the hub; anything that costs money beyond the subscriptions in use.

## The gate ("passes")

A pull request merges when items 1 to 5 hold, and not before. Item 6 is checked right after the merge; if it fails,
the fault is repaired at once or the merge is reverted.

1. **Local:** `make check`, `make test-unit`, `make test-integration`, `make script-test`, and `make figures` running
   without error. Where the pull request has a week: that week's tier 3 tests run alone, and the brief's oracle
   script. Where Julia changed: `make test-julia`.
2. **CI on the pull request:** every job green: Validate, Tests and, once the demo kit is merged, the demo job.
3. **The five repository agents** (`.claude/agents/`), in the playbook's order, with nothing open; `claim-skeptic` has
   passed before `status: implemented`.
4. **GPT-6.3 Astra and Gemini Carbon** have each finished with status `ok`. A run that ended `partial`, `timeout`,
   `quota` or `error`, or that reports a cut or skipped file, does not count. No other model stands in silently.
5. **Every finding is closed** by a fix, or by a computation or source that refutes it, written into the pull request.
6. **After the merge:** Deploy green, and each changed page and each changed figure or script answers 200 on the
   live site and equals the file that the merged commit builds on this machine.

Items 1, 2, 4 and 5 hold for every pull request, the ones that change only documents included. Item 3 holds where a
chapter or its companion changes. Item 6 holds where the merge touches `guides/web`, because that starts a deploy;
where no single page changes (the scaffold, the sidebar), it is checked on the start page, the chapter list and one
chapter. Before each push the diff is read for private content. Commit messages and
pull request bodies follow the hub's `patterns/git.md` and end with the attribution lines the session supplies.
To undo a publication: a pull request that reverts the merged commits, which redeploys the earlier text.

## Review by GPT-6.3 Astra and Gemini Carbon

- **Route:** the hub's skills, never a raw CLI. `/lever:ask-codex` with `--codex-model gpt-6.3-astra`;
  `/lever:ask-gemini` with `ASK_GEMINI_MODEL="Gemini Carbon (High)"` (the hub's `review` role would pick Gemini Neon
  first); `/lever:adversarial-review` with `AR_GEMINI_MODEL="Gemini Carbon (High)"` for code diffs under its
  60,000-character cap. Checked 2026-12-28: codex lists `gpt-6.3-astra`, `agy` lists `Gemini Carbon (High)`, and the
  hub's call log shows both answering that day. Timeout 1,800 s per call; codex keeps your configured effort.
- **Unit:** one chapter with its companion and tests (new chapters), or one commit's diff with the complete files
  after the change beside it (#12). Gemini takes at most 60,000 characters per file and 100,000 per call, so a longer
  file is staged in parts and a longer unit in as many calls as it needs.
- **Independent** means: each model gets the files and one fixed prompt, and sees neither my findings nor the other
  model's. A request to refute a finding and the second look at a fix are not independent readings: they name the
  finding. The prompt asks for (a) statements that are false or not proved, with a counterexample or the missing
  hypothesis; (b) numbers in text or captions that the code does not reproduce; (c) tests that cannot fail when the
  claim is false; (d) citations that do not support their sentence.
- **Reconciling:** a finding is first tested by a computation or a source. Where neither decides, the other model is
  asked to refute it. What stays disputed goes to you and blocks the merge. A fix to a statement or a proof gets a
  second look by the model that raised it.
- **Record:** each pull request carries a table of findings by reviewer with the disposition, and says that no person
  has read it. The protocol and the prompt go into `docs/REVIEW_PROTOCOL.md`.
- **Volume:** about 110 calls to each model: about 21 for #12 (17 commits, four of them over the cap and split by
  file), about 30 for #15, one or two for each later pull request, and the second looks. Read the quota first
  (`ask_model.py gemini --usage`) and size the batches to it. Another session on this account called Gemini Carbon
  about a dozen times within half an hour on 2026-12-28, so the quota is shared with work in progress.

## Phase 0 — land what is waiting (publishes the site)

1. `git restore docs/STATUS.md`. Check after today's restart that `.venv/bin/python` runs (it did at 12:30) and that
   research-kb answers (`research_kb_health`).
2. **#12.** In its worktree run the local gate. Then, in parallel and blind to each other:
   - my re-check of the 28 high findings: read the audit entry, re-derive the statement or re-run the named
     computation, and for the three tests that could not fail (F54, F197, F226) apply to a scratch copy the wrong
     implementations that the finding names, and see the test fail on its assertion;
   - Astra and Carbon on each of the 17 commits.
   Fix on the branch with new commits, re-run the gate, `gh pr merge 12 --rebase`, watch the deploy.
3. **#15.** Run every oracle script. Both models read all of it, file by file. The eleven briefs with their oracle
   scripts go first, because the chapters are written from them; then the record of corrected statements, the audit,
   the synthesis essay, the paper index, and the corrected reference lists and dossiers. The two `fix:` commits go
   through `/lever:adversarial-review`. `citation-link-auditor` opens the links of the reference lists, which the two
   models cannot do. Then `gh pr merge 15 --rebase`.
4. **The four local commits.** `git fetch origin && git merge origin/main`, resolve the 11 header conflicts with the
   rehearsed script (it must end "not resolved: 0"), run the local gate, commit. Push the result as a branch and open
   a pull request instead of pushing to `main`, so that CI and both models see it first; merge it with a merge commit;
   fast-forward local `main`.
5. Correct the research-kb row in `CLAUDE.md` (#16), update `docs/CURRENT_STATUS.md`, retire the two December
   worktrees (delete the `.venv` link in each, then `git worktree remove`). Update the project memory: the new pace,
   the rule that Astra and Carbon read every pull request, and the path of the in-repo plan.

## Phase 1 — foundations (parallel, after Phase 0)

| Pull request | Content |
|---|---|
| Plan | This plan without its private lines, as `docs/plans/active/2026-12-28_finish_the_guide.md`, with a checklist that a new session can continue from; `docs/REVIEW_PROTOCOL.md` |
| Roadmap and decisions | Pace "all at once" with relative dates; Part IV declared (`roadmap.md`, the `parts` list in `guides/web/src/content.config.ts`, the part's label in the sidebar, `CLAUDE.md`, and the dossier note that left language-model RL to another curriculum); Brax out of `CLAUDE.md`, `README.md`, `roadmap.md`, `STYLE.md`, `pyproject.toml` (then `uv lock`), the issue template and capstone option 1; PETS and the JAX unit B2 recorded in `DEFERRED_IDEAS.md`; the four capstone options restated; the week-to-capstone matrix amended (`notes/curriculum_design.md` §2); E-D split; decision log §6; `scripts/generate-status.mjs` no longer says "of 28 planned" and names Weeks 22 and 26 as covered by Chapters 21 and 28; the memory figure in the docs (they say 256 GB, the machine reports 123 GiB) |
| Style (D7 = C) | An id on every proof block in Chapters 1–15 and a lint for it; the annotation and margin-note rules as lint warnings for new chapters; the synthesis note defined as the chapter's bridge section |
| Scaffold 5.3.1 | From 5.2.0, for math in figure captions. Check theorem numbering and the bibliography page in the build |
| Code the published chapters owe (#8) | W9 SB3 baseline on Pendulum, W3 Blackjack prediction and off-policy evaluation, W4 learning curves, W8 value-loss diagnostics, W11 impulse and forced response, W12 observability Gramian, W14 phase portraits. Each: a tier-marked test of the mathematics, a `--plot` figure registered in `make figures`, a caption that names its test, the chapter's companion section |
| Additions to Part I | About 100 lines: the natural policy gradient for tabular softmax policies in its multiplicative form, with the coverage condition under which the two agree at every state, and a protocol for comparing seeds (Ch. 8); the policy-gradient step that is a Newton step (Ch. 13); why a large enough ridge term with a small enough step stabilizes off-policy TD, and what it costs (Ch. 5) |

## Phase 2 — the spine

**One chapter, one pull request, one writer.** The order of work is `docs/AUTHORING_PLAYBOOK.md`: companion first and
green, then the chapter, citations verified when cited, the five agents, the gate. Added here: the companion must
reproduce the brief's oracle numbers; the two models read the result; a chapter with a demo ships it in the same pull
request, except Chapter 16, whose demo comes with the kit in a pull request stacked on it.

The table names each chapter's subject and the brief's statement that carries it. It asserts nothing itself: the
statement, with its hypotheses and its proof, is in the brief (`references/briefs/`, added by #15 and reviewed
there), and the chapter proves it.

- **Chapter 16 goes first and alone.** It tests the whole process once (writer, gate, two models, merge, deploy) and
  gives the first measured times. After it, at most three writers work at a time.
- **Writers** are fresh agents, each in its own worktree (`~/Claude/.worktrees/rl_and_control-feat-chNN-<slug>/`, with
  the `.venv` link and `npm ci`). They follow the contract of `/lever:parallel-authors` where it fits: one shared
  canon (the briefs' `README.md`, `STYLE.md`, the playbook), one packet per writer (its brief with the oracle, the
  latest merged chapter of its part as the template, the statement ids it may cite), no sight of a sibling's draft,
  and a report with the gate's output pasted in: what it could not prove or reproduce, and where it left the brief.
  Unlike that contract, a writer here also writes the companion and commits on its own branch.
- **The main session integrates:** it runs the reviews, decides each finding, merges in dependency order, and keeps
  the checklist in the in-repo plan up to date.
- A chapter refers to a later week in words and to an earlier statement by id, so a writer starts when the chapters it
  cites are merged.

| Ch. | Subject; the claim is the brief's theorem named here | Size | Companion | Demo | Starts after |
|---|---|---|---|---|---|
| 16 | Economic MPC: when the loop settles at the best steady state (Theorem 16.1) and when a cycle wins (Proposition 16.4) | core | Julia `week16/{nmpc,economic,runtests,figure_data}.jl`, `python/week16/make_fig.py`; Ipopt added to the Julia project | yes | Phase 0 |
| 17 | The price of learning the plant, computed by DP on the belief | core | Julia `week17/{mrac,two_gain,turnoff,switching,lockin,figure_data}.jl` | | 16 |
| 18 | H-infinity control as DP against an adversary who pays | core | Julia `week18/robust.jl`, `python/week18/make_fig.py` | yes | 16 |
| 19 | One-step lookahead and Newton's method (the brief's statement treats ties); then the gate memo | **full** | Python `week19/{lookahead,discount_loop,make_fig}.py` | yes | 16, 18 |
| 20 | Which stage and terminal costs make the MPC of a wrong model optimal, and when none can | core | Python `week20/wrong_model_mpc.py` | | 19 |
| 21 (Weeks 21–22) | What DP needs from a model: the values it gives, action by action | **full** | Python `week21/{model_error,dyna,value_aware,loop_type}.py` | yes | 20 |
| 23 | Where the lookahead's value and its plan have gradients | core | Python `week23/lookahead.py`, JAX `week23/lookahead_jax.py` | | 21 |
| 24 | When a linear state-space layer is a Kalman predictor | core | Python `week24/kalman_recurrence.py`, JAX `week24/duffing_world_model.py` | | 17, 21 |
| 25 | Guarantees as one-step inequalities for a monotone operator, with the condition that ties them to the value | core | Python `week25/{safe_set,offline,make_fig}.py` | | 21 |
| 28 (with Week 26) | Latency has a price that DP computes | core | Julia `week28/{latency,bench}.jl`, Python `week28/{bench_policy,modes}.py` | yes | 24, capstone |

"Full" adds the parts that the brief marks *only if there is room*: in Chapter 19 the proof of Theorem 19.6 moves
from a companion note into the chapter. The longest chain is 16 → 18 → 19 → 20 → 21 → 24 → 28 → 33.

### Interactive figures

| Chapter | The reader moves | The figure shows | The brief's statement and oracle checks that fix it |
|---|---|---|---|
| 16 | the plant parameter a | the closed loop of the brief's example under MPC: the trajectory and where it ends | Proposition 16.4; O14, O15 |
| 18 | the attenuation level | the iterates of the brief's Riccati recursion for its game on P1, and the step at which an iterate stops being admissible, if one does | the brief's theorem on the smallest level; O1, O4, O7 |
| 19 | the discount, and the start | the multiplier of the optimal loop on the linear plant; on the brief's nonlinear plant, where each start ends | Theorems 19.5 and 19.6; O11, O13 |
| 21 | the model's input gain | the orbit of the true loop, and the regime that the brief's table assigns to that gain | the brief's table of regimes; O10 |
| 28 | the delay, predicted or ignored | the cost of a predicted delay, and the spectral radius of the loop that ignores the delay | O1, O3 |
| 32 | how hard the checker is optimized | the true goal as a function of the pressure, for the example checker that the brief constructs | the new brief's oracle |

The table says what each figure displays. What the reader then sees (a threshold, a cycle, a peak) is the brief's
statement, and the demo is tested against the brief's oracle; the table asserts no result. One requirement for the
brief of Chapter 32 is known already: in its example the true goal must rise and then fall as the pressure grows.
With a single prompt this takes a checker with at least three score levels, because with a two-valued checker the
sign of the covariance of checker and goal does not depend on the pressure. With several prompts a two-valued checker
is enough: the derivative of the goal is the mean of the covariances within the prompts, and this mean can change its
sign while each of them keeps its own. The brief may use either example.

- **Kit** (one pull request stacked on Chapter 16, with the first demo): pure numeric kernels in `guides/web/src/lib/`
  (scalar recursions of a few lines each; the scalar Riccati map is shared), Preact islands in
  `guides/web/src/components/demos/` built from the scaffold's `DemoFrame`, `Slider`, `StatCards` and
  `useThemeColors` (Recipe 23), mounted in MDX with `client:visible`.
- **Tests:** each kernel against a reference file that the chapter's companion writes, to 1e-9, run by `node --test`
  inside `make check` (Node 22 runs TypeScript as it is, here and in CI; no new package). A tier 1 test keeps the
  committed reference equal to what the companion computes. A demo decides a regime by the theorem's closed-form
  threshold, never by comparing a computed radius with 1. Its test lists inputs with the expected regime
  written by hand: values on each side of the threshold and, where floating point represents the threshold exactly
  (gain 1 at delay 1), the threshold as a literal, not as a value that the code under test computes. An irrational
  threshold has no such literal: there the demo calls a stated band around it marginal, and the test takes four
  values, one just inside and one just outside each end of the band. With fewer, a band of the wrong width or with a
  wrong centre passes.
  One Playwright file drives every slider on the built site (`make test-demos`, its own CI job).
- **Rules, into `STYLE.md`:** the chapter reads without JavaScript, because every demo has a static figure beside it;
  the slider marks the theorem's thresholds; the figure has an accessible name; motion respects the reader's setting.

## Phase 3 — the capstone (the one planned stop)

After Chapters 17 and 19 are merged I write the gate memo: the four restated options with their costs
(estimates from the table of options in the brief of Weeks 27–28, to be replaced in the memo by throughput measured
on Chapters 17 and 19: option 4, the price of not knowing the plant: 120–190
core-hours and 320 runs; option 1: 4–8 core-hours per plant; option 3: about 5 core-hours; option 2 needs the
graphics card for its second stage), the amended matrix, and a
recommendation (the brief's: option 4 first, then option 1). **You choose.** The runs then go in the background on
this machine, with the type of the closed loop as an outcome measure. Chapters 20–25 do not wait. The capstone report
(Chapter 27) and Chapter 28 follow the runs.

## Phase 4 — Part IV: reinforcement learning for language-model agents

**Step 1, briefs.** One pull request with a brief and an oracle script per chapter, made as the December briefs were:
each source read at the source, every number recomputed by the oracle, each statement re-derived by a second agent
that sees only the statement. Both models read the briefs. It can start after Phase 0, beside the spine.

| Ch. | Subject | Results to state with all hypotheses and to prove in the brief (sketches, not claims) | Companion (Python, NumPy) | Starts after |
|---|---|---|---|---|
| 31, training | A group of attempts replaces the critic; how the group's rewards are normalized fixes what is optimized; a critic for many turns is Chapter 1's Bellman equation on the group's own rollouts | For G ≥ 2 independent attempts, the group mean shrinks the expected gradient by 1 − 1/G, and leaving one's own reward out removes the shrinkage. For one prompt with a success rate p strictly between 0 and 1, rewards 0 or 1, an update that averages over the group, division by the group's population standard deviation, and no update from a group whose rewards are all equal, the expected update is the gradient of p at G = 2 and tends to the gradient of 2·arcsin √p as G grows. Over finitely many prompts, whose distribution does not depend on the policy, with a success rate strictly between 0 and 1 on each and every group drawn from one prompt and normalized by itself, the expected update tends to the gradient of the mean of 2·arcsin √p. If instead a prompt is drawn for every attempt and the mixed group is normalized as a whole, it tends to the gradient of that function of the mean success rate. To check in the brief: with three or more reward levels the expected update need not be the gradient of any goal. With one reward at the end, the surprise splits into credits per turn, and for a bounded reward they are uncorrelated when each credit is a difference of conditional expectations given the whole history; a critic that merges histories can lose this. To derive in the brief: the critic on the group's transition graph as Chapter 4's batch TD | `week31/{group_baseline,turn_credit,graph_critic}.py`; exact enumeration for bias, seeded sampling for variance. Room: critic against no critic on classical control with `experiments/python/week08/ppo.py` | its brief; cites Ch. 1, 4, 7, 8 |
| 32, environments and checkers | The reward is a checker's verdict; whether a little more optimization helps the true goal is decided, to first order, by the covariance of checker and goal under the current policy, prompt by prompt | For one prompt and the policy tilted by exp(β·checker), the derivative of the true reward in β is the covariance of checker and goal under the tilted policy. Over a distribution of prompts that does not depend on β, with the policy tilted for each prompt separately, it is the mean of the covariances within the prompts, not the covariance over all answers. A positive derivative means gain for a small enough step; at a zero derivative the first order decides nothing, and a finite step can lose although the derivative is positive at its start. Potential-based shaping leaves the best policy unchanged when every episode ends and the potential is zero at every terminal state, or when the horizon is infinite, the discount is below 1 and the potential is bounded. Rules a grader must pass, as tests: doing nothing earns nothing, known-wrong answers are rejected, a known-right answer is accepted | `week32/{checker,pressure,shaping}.py`; the demo | 25, 31 |
| 33, the agent as a feedback loop | Whether a deployed agent settles is a property of the loop (agent, tools, checker, delay), not of the agent alone. For explicit models of the loop the guide's theorems give exact answers; for real agents nothing comparable is proved, and the chapter says so | With independent, identically distributed attempts, each accepted with a probability strictly between 0 and 1, retrying until a checker accepts raises the acceptance rate and leaves the precision at p·a_c / (p·a_c + (1−p)·a_w). For the correction x(t+1) = x(t) − k·x(t−d), which acts on feedback that is d steps old, the loop is stable exactly for 0 < k < 2·sin(π/(2(2d+1))): 2, 1, 0.618 for d = 0, 1, 2. A guard that admits only actions which lower a potential V ≥ 0 by at least δ > 0 admits at most V(x₀)/δ actions; the rejected attempts need a bound of their own | `week33/{retry_chain,stale_feedback,guarded_loop}.py`; the delay code of Chapter 28 | 25, 28 |

- None of these results counts until its brief states it with hypotheses and the brief's oracle reproduces it.
  One number is fixed already: at the gain 1/φ = 0.618…, which is the critical gain of d = 2, the recurrence of
  Chapter 33 has the spectral radii 0.786151, 1 and 1.070177 for d = 1, 2, 3 (the largest modulus among the roots
  of z^(d+1) − z^d + k). These are the three radii of Chapter 28's brief.
- **Sources read on 2026-12-28** (arXiv): 2604.09459, 2609.35082, 2610.15840, 2511.03527, 2503.20783, 2607.00152,
  2511.18397, 2605.02964, 2605.21384, 2603.07084, 2605.03034, 2609.16599, and OpenEnv 1.0. Most are preprints. The
  chapters prove what they state and cite preprints as context. Classical sources (shaping, the delayed difference
  equation, the leave-one-out baseline) are verified when cited.
- **Left out, and recorded in `DEFERRED_IDEAS.md`:** training a language model; agents driven by a hosted model;
  preference optimization, which the public transformer guide already proves.

## Phase 5 — electives

| Chapter | Content | Starts after |
|---|---|---|
| 30, sim-to-real part 1 | When to randomize, identify or adapt: Theorem D with its three exact limits; NumPy on one core. Part 2 stays blocked by hardware | 17, 18 |

## Phase 6 — close out

- `docs/CURRENT_STATUS.md`, the decision log, `README.md` and `CITATION.cff` say what is true; `make status-snapshot`.
- Close #8, #13, #14 and #16 as they are done, each with its evidence; #9 stays open until Chapter 29 is published.
  Open issues for what was left out.
- One tracked issue in the website repository proposes to link the guide's interactive figures. Its body passes that
  repository's privacy gate. Nothing is changed there.
- Archive the in-repo plan; retire every worktree except Chapter 29's; update memory.

## Critical files, and what is reused

- **Order of work and contract:** `docs/AUTHORING_PLAYBOOK.md`, `STYLE.md`, `roadmap.md`.
- **Specification of each chapter:** `references/briefs/*.md`, `references/briefs/oracles/*.py` with `shared.py`
  (after #15).
- **Companion code to import, not copy:** `dare_gain` (`experiments/julia/week13/lqr.jl`,
  `experiments/python/week13/lqr.py`); `build_mpc_qp`, `solve_mpc`, `receding_horizon`, `terminal_region`
  (`experiments/julia/week15/mpc.jl`); the pendulum (`experiments/python/week14/nonlinear.py`); FrozenLake
  (`experiments/python/week01/frozenlake.py`); `compute_gae`, `ppo_clip_objective`, `ActorCritic`
  (`experiments/python/week08/ppo.py`); `compute_returns` (`experiments/python/week07/reinforce.py`).
- **Figure pattern:** Julia exports numbers, Python draws (`experiments/julia/week15/figure_data.jl`,
  `experiments/python/week15/make_fig.py`).
- **Gates:** `Makefile`, `experiments/conftest.py` (tiers, thread pinning), `scripts/generate-status.mjs`,
  `scripts/check-{bibkeys,xref-labels,roadmap-lines}.mjs`.
- **Reviewers:** `.claude/agents/*.md`; the hub's `scripts/ask_model.py` and `scripts/adversarial_review.py`.
- **Demo kit:** `@brandon_m_behring/book-scaffold-astro/demo` and `styles/demo.css`; as a model of a tested demo, the
  website's `src/lib/vortex.ts` with `vortex_reference.py` and `e2e/vortices.spec.ts` (read only).
- **New:** `guides/web/src/content/chapters/ch{16–21,23–25,27–33}-*.mdx`, `experiments/{julia,python,jax}/weekNN/`,
  `guides/web/src/{lib,components/demos}/`, `guides/web/tests/`, `guides/web/public/figures/chNN/`,
  three briefs with oracles under `references/briefs/`.

## Verification

- **Per pull request:** the gate above, with the command output in the pull request.
- **Per demo:** `node --test` against the companion's reference; the Playwright file against `npm run preview`; one
  look at the live page.
- **At the end, on `main`:** `make check && make test && make test-julia && make script-test && make figures`;
  `docs/STATUS.md` lists every published chapter as `implemented` (Chapter 10 `prose_only`); the live chapter index
  lists them; the nightly run is green; `git worktree list` shows the main checkout and Chapter 29's branch only;
  nothing else is ahead of `origin`.

## Time, and what could stop the work

- **Estimate:** 3 to 4 hours of session time per chapter. Basis: Chapter 15 took 2 hours 55 minutes from the commit
  before it to its close-out (12:12 to 15:07 on 2026-06-24), without outside reviews. How long a review by the two
  models takes is not measured: the hub's log records no durations. The longest chain has eight chapters, so the
  whole is about 35 to 50 hours of session time, spread over a week or more, not counting the wait for your capstone
  choice. This is the weakest number in the plan; #12 and Chapter 16 give the first measured ones.
- **Gemini's quota** is shared by all sessions on the account and has taken about six days to return. Writing
  continues and merges wait. Measured on 2026-12-28: one call with 44,000 characters took 16 minutes, and during it
  the weekly allowance fell by 2.0 % and the five-hour allowance by 5.1 % (other sessions may have used a part). At
  that rate a week holds about 50 calls, and the volume above needs more than two weeks. Carbon's calls, not the
  writing, then set the pace of the merges; #12 goes first.
- **Fifteen new chapters go live before you read them.** In June the five in-repository reviewers passed Chapter 15
  with four high findings in it, one of them a test that could not fail. The oracle scripts and the two outside
  models are the answer to that; a remainder of risk stays, and every pull request says so. The in-repo plan lists,
  per chapter, the pull request, the merge date, and that the owner has not read it yet.
- **Chapter 33 has the least to rest on.** Its theorems are exact for the models it states; that a real agent fits
  such a model is an assumption, and the chapter must not suggest otherwise.
- **The machine:** 80 GB of disk free (92 % full); other sessions load the processor, so tier 3 tests run alone.
- **The status snapshot** fails CI from 2027-01-04 unless it is refreshed; every chapter pull request refreshes it.
- **Julia's `Project.toml` and `Manifest.toml`** are changed by Chapter 16 (Ipopt) and by Chapter 29's branch. The
  later one resolves the environment again instead of merging the two files by hand.
- **Chapter 29 has no copy outside this machine.** With your word I make a private backup (a git bundle).

## Not checked while planning

No test suite and no build was run (plan mode). The Gemini quota was not read. Whether a stylesheet import inside an
island works in this build is settled by the kit's first demo; where the sidebar takes a part's label is settled by
the roadmap pull request. `guides/web/.env` is tracked in this public repository and I may not read it; the
scaffold's generator writes the book profile there, so it is probably harmless, but please look once.

## Checklist

Kept up to date by the session that does the work. `[x]` is done and checked, `[ ]` is open. A line names its evidence:
a pull request, a commit or a command. The review protocol is `docs/REVIEW_PROTOCOL.md`.

**No person has read any pull request of this plan before it merged.** The column "Read by the owner" below stays
"no" until the owner says otherwise.

### Phase 0 — land what is waiting

- [x] `docs/STATUS.md` restored; the Python environment and research-kb answer (2026-12-28)
- [ ] #12, the corrections to Chapters 1 to 15
  - [x] local gate at `0133764`, before any review fix: `make check`; 185, 244 and 249 Python tests (tiers 1, 1–2,
        1–3); 481 Julia tests; 48 script tests; `make figures` without a diff (2026-12-28)
  - [ ] re-check of the 28 High findings, with the three mutation tests (F54, F197, F226)
  - [ ] GPT-6.3 Astra on the 17 commits
  - [ ] Gemini Carbon on the 17 commits
  - [ ] every finding closed; the gate again; merged with `--rebase`; deploy green; live page checked
- [ ] #15, the briefs, the reference layer and the audit
  - [x] the 11 oracle scripts and the self-check of their common module `shared.py` run without a mismatch (2026-12-28)
  - [ ] GPT-6.3 Astra on all files (28 units)
  - [ ] Gemini Carbon on all files
  - [ ] the two `fix:` commits through the adversarial review; the links of the reference lists opened
  - [ ] every finding closed; the gate on the rebased state; merged with `--rebase`
- [ ] the four local commits (re-scope decisions D1–D6): merged with `origin/main`, pull request, merge commit
- [ ] `CLAUDE.md` research-kb row (#16); `docs/CURRENT_STATUS.md`; the two December worktrees retired

### Phase 1 — foundations

- [ ] this plan and `docs/REVIEW_PROTOCOL.md`
- [ ] roadmap and decisions (pace, Part IV, Brax out, PETS and B2 deferred, capstone options, matrix, status script)
- [ ] style (D7 = C): proof ids with a lint, annotation and margin-note warnings, the synthesis note
- [ ] scaffold 5.3.1
- [ ] the code the published chapters owe (#8)
- [ ] additions to Part I (Chapters 5, 8, 13)

### Phases 2 to 5 — chapters

| Chapter | Pull request | Merged | Read by the owner |
|---|---|---|---|
| 16 Nonlinear and economic MPC | | | no |
| The demo kit with the demo of Chapter 16 (stacked on Chapter 16) | | | no |
| 17 Adaptive and dual control | | | no |
| 18 Robust control | | | no |
| 19 DP unification (full) | | | no |
| 20 RL-tuned MPC | | | no |
| 21 Model-based RL (Weeks 21–22, full) | | | no |
| 23 TD-MPC and differentiable MPC | | | no |
| 24 State-space world models | | | no |
| 25 Offline and safe RL | | | no |
| 27 Capstone report | | | no |
| 28 Synthesis, with Week 26 | | | no |
| 30 Sim-to-real, part 1 (elective) | | | no |
| 31 Training language-model agents | | | no |
| 32 Environments and checkers | | | no |
| 33 The agent as a feedback loop | | | no |

- [ ] briefs and oracle scripts for Chapters 31 to 33
- [ ] the capstone gate memo (after Chapters 17 and 19); **the owner chooses**; the runs
- [ ] Chapter 29 (elective): local work; published only at the owner's word

### Phase 6 — close out

- [ ] `docs/CURRENT_STATUS.md`, the decision log, `README.md`, `CITATION.cff`; `make status-snapshot`
- [ ] #8, #13, #14 and #16 closed with their evidence; issues opened for what was left out
- [ ] one tracked issue in the website repository proposes to link the interactive figures
- [ ] this plan archived; every worktree retired except Chapter 29's

### Log

| Date | What happened |
|---|---|
| 2026-12-28 | Plan approved. Gemini Carbon's five-hour quota was empty until 15:37 EST, so its readings started later than Astra's |
