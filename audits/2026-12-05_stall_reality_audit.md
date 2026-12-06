# 2026-12-05 — Stall Reality Audit

**Scope**: the whole repo after the spine stalled. `main` last moved at `0aeb66c` on 2026-06-24,
164 days before this audit. In that time CI decayed, the local environment disappeared, and the
docs drifted. The audit covers ch01-15 (claims against artifacts), the companions and the test
infrastructure, the docs and references, CI and the live site, and the in-flight ch29 elective,
which sits on the local branch `feat/ch29-zermelo` (`d04df50`). Plan:
`docs/plans/active/2026-12-05_reality_audit_and_rescope.md`.

**Method**: every gate was re-run live in this pass (2026-12-05) on a freshly restored
environment; nothing was copied from earlier docs. Three read-only Explore passes collected the
`file:line` evidence before any fix landed, and each finding was re-checked against the live tree
in Phase 1. ch29 was reviewed by all five `.claude/agents/` reviewers. The dispositions record
where each fix landed.

## Gate table (live, 2026-12-05)

Run on `main` at `5ab87bd` (plan commit; content identical to `0aeb66c`) unless noted. Logs:
the session scratchpad, quoted here.

| Gate | Command | Claimed | Observed | Verdict |
|---|---|---|---|---|
| Local Python env | `ls .venv/bin/python` | every `make test*` target and the ruff/black hooks use it | **missing**; the first commit of this pass failed with "pre-commit: not found". Restored with `uv sync --frozen --extra dev --extra jax` on the non-snap CPython 3.13.17 | FAIL → F3 (fixed in Phase 1) |
| Guide deps | `ls guides/web/node_modules` | `make build` needs them | **missing**; restored with `npm ci` (4 s) | FAIL → F3 (fixed in Phase 1) |
| Julia env | `julia --project=experiments/julia -e 'using Pkg; Pkg.instantiate()'` | committed Manifest, reproducible | instantiates, but warns "project dependencies or compat requirements have changed since the manifest was last resolved" and fails to precompile `RLAndControlCompanions` ("Missing source file") | WARN → F25 |
| Status freshness | `make status-check` | `CURRENT_STATUS.md:31` "all gates passed" | **FAIL**: "docs/STATUS.md is 165.0 days stale (verified 2026-06-24, limit 14)" | FAIL → F1 |
| Lint | `make lint` | green | `check-bibkeys: ok (56 bibkeys, 79 citations across 56 distinct keys)`; `check-xref-labels: ok (59 distinct IDs across 59 occurrences)` | PASS |
| Build | `make build` | green | `[build] Complete!`, but with `[WARN] [router] The route "/" is defined in both "src/pages/index.astro" and "node_modules/@brandon_m_behring/book-scaffold-astro/pages/index.astro" … A collision will result in a hard error in following versions of Astro` | PASS with WARN → F4 |
| Python/JAX, tiers 1-3 | `make test-validation` | 101 passed (`CURRENT_STATUS.md:38`, 2026-06-11) | **1 failed, 100 passed in 721.79s**: `week06/test_dqn.py::test_dqn_learns_cartpole_above_random` hit `Timeout (>300.0s)` while two pytest and two Julia runs shared the machine (load average ~100 on 64 cores; 523 CPU-min in 12 wall-min). Re-run alone: passes in 44.7 s with default torch threads (2749 CPU-s) and in 29.2 s with `OMP_NUM_THREADS=1` (30 CPU-s) | PASS on re-run; fragile under load → F29 |
| Python/JAX, all | `make test` (run alone) | 101 passed (2026-06-11) | **101 passed, 1 warning in 448.15s**; `/usr/bin/time`: wall 450.9 s, user CPU 19,154 s (about 42 cores busy on average) | PASS; CPU use → F29 |
| Julia lane | `make test-julia` | 213 passed (`CURRENT_STATUS.md:32`) | `experiments/julia \| 213 213 50.0s` | PASS |
| Script tests | `make script-test` | 31 passed (`CURRENT_STATUS.md:40`) | **40 passed in 0.08s** | PASS (doc stale → F15) |
| KB tag sync | `make sync-to-kb-dry-run` | clean | "No rows at status [downloaded] with an arxiv ID. Nothing to do." | PASS |
| CI workflows | `gh workflow list --all` | four active workflows | Deploy, Tests, Validate `active`; **Nightly `disabled_inactivity`** | FAIL → F2 |
| CI history | `gh run list` | green | Validate/Tests/Deploy last ran 2026-06-24, all `success`; Nightly ran green daily until **2026-08-24**, then GitHub disabled it | FAIL → F2 |
| Live title | `curl -s https://rl-and-control-guide.brandon-behring.dev/ \| grep -o '<title>[^<]*</title>'` | the book's identity (#7) | `<title>rlc-scaffold</title>` | FAIL → F4 |
| Live favicon | `curl -o /dev/null -w '%{http_code}' …/favicon.svg` | served (#6) | `404` | FAIL → F4 |
| Scaffold version | `npm view @brandon_m_behring/book-scaffold-astro version` | `^4.11.0` (`guides/web/package.json:21`) | latest `5.2.0` (modified 2026-07-13) | FAIL → F10 |
| ch29: content gate | `make check` (worktree) | — | `check-bibkeys: ok (69 bibkeys, 96 citations …)`; `check-xref-labels: ok (63 …)`; status ok; build complete; "make check: all gates passed" | PASS |
| ch29: Julia, fast tier | `julia --project=experiments/julia experiments/julia/runtests.jl` (worktree) | — | `experiments/julia \| 1112 1112 1m38.9s` (main's 213 + week29's 899) | PASS |
| ch29: Julia, nightly tier | same with `RLC_JULIA_TIER=nightly` (worktree) | — | `experiments/julia \| 1288 1288 4m56.5s` (week29: 1075/1075 per companion-verifier) | PASS |
| ch29: pre-commit | the WIP commit `d04df50` | — | all hooks passed (gitleaks, bibkeys, xrefs, validate, build, ruff, black, tier1) | PASS |

### Re-run after Phase 4 (infrastructure)

On `main` at `6559f21` with the docs commit pending; same scratchpad logs.

| Gate | Command | Observed | Verdict |
|---|---|---|---|
| Guide | `make check` | lint (59 figure/theorem ids), status, validate (per-kind numbering), build on scaffold 5.2: all passed | PASS |
| Python/JAX, all tiers | `make test` (now collects all of `experiments/`) | 103 passed in 365.5 s; `/usr/bin/time`: wall 368 s, user CPU 367 s (single-threaded by default, F29) | PASS |
| Julia lane | `make test-julia` | `experiments/julia \| 219 219 46.6s` (213 + the ch15 figure-run testset); instantiate and precompile print nothing (F25) | PASS |
| Scripts | `make script-test` | 48 passed (adds `check_env_lock`) | PASS |
| CI install, locally | `bash scripts/ci-install-python.sh` in a fresh venv | `check_env_lock: ok (96 distributions match uv.lock)`; torch 2.12.0+cpu, no nvidia/triton; tier1+2: 97 passed | PASS |
| Figures | `make figures` | all four PNGs regenerated byte-identical to the committed files | PASS |

## Findings

Severity: H = High, I = Important, M = Moderate. Track: **A** quick (≤ 1 session), **B**
substantive (→ GitHub issue), **C** structural debt. "Phase" names the plan phase that disposes
of the finding.

| F# | Finding (evidence) | Sev | Track | Status |
|---|---|---|---|---|
| F1 | `make check` is red: `docs/STATUS.md:3` was verified 2026-06-24, against the 14-day gate at `scripts/generate-status.mjs:31`, so the next push fails Validate | H | A | `[fixed]` Phase 3: `make status-snapshot`; `make check` green (`status-check: ok`) |
| F2 | Nightly is `disabled_inactivity` (GitHub disables scheduled workflows after 60 days without repo activity). Its last run was 2026-08-24, so tier3 (the only RL-convergence checks, W6-9) and the nightly Julia run have not run in CI for 3.5 months | H | A | `[fixed]` Phase 3: `gh workflow enable Nightly` → `active`; a run is dispatched after push #1. GitHub disables a scheduled workflow again after 60 days without repository activity |
| F3 | The local environment was gone: `.venv/` (used by `Makefile:97-125` and `.pre-commit-config.yaml:65,73`) and `guides/web/node_modules/` were both missing | H | A | `[fixed]` Phase 1 (`uv sync --frozen`, `npm ci`, `Pkg.instantiate`) |
| F4 | The live site carries the scaffold's identity. **Cause**: the leftover `guides/web/src/pages/index.astro` from `create-book` overrides the scaffold's injected landing page, which already reads the real title and description from `astro.config.mjs:28-30`. Result: title `rlc-scaffold` with a placeholder description (#7), and a route collision that Astro says will become a hard error. Separately, `/favicon.svg` returns 404 (#6) | H | A/B | title `[fixed]` Phase 3: the stale `src/pages/index.astro` deleted, so the scaffold's landing page renders `astro.config.mjs`'s title and description (built head: `<title>rl-and-control</title>`, the fleet's slug-title convention as on ssm-foundations; the router-collision warning is gone); favicon `[fixed]` Phase 4: `guides/web/public/favicon.svg` added in `dea71de` (5.x ships none); the sidebar subtitle placeholder replaced in the same commit |
| F5 | The ch29 work (worktree `feat/ch29-zermelo`) was entirely untracked: 23 files, among them a 569-line MDX chapter, `experiments/julia/week29` (8 files), `experiments/python/week29/make_fig.py`, 3 PNGs, dossier 11, and edits to roadmap/STYLE/DEFERRED/STATUS/nightly/bibliography | H | A | `[fixed]` Phase 0 (local WIP commit `d04df50`, not pushed); integration → Phase 5 |
| F6 | The spine has stalled: W16-28 (13 chapters) are unwritten, Track 2 B2-B4 have not started, and the capstone gate (W19) has not been reached. At the roadmap's cadence (`roadmap.md:64`, from 2026-03-31) W28 would have landed around 2026-10 | H | C | `[open]` → Phase 6 re-scope |
| F7 | Authored weeks miss their Code contract: no W6 Atari Pong (no ALE dependency, `ch06:149,237` call it a "deferred showcase"); no W9 SB3 SAC/TD3 (`stable-baselines3` is a core dependency at `pyproject.toml:9` that nothing imports; `ch09:228-229`); W5's MountainCar tile coding was replaced by the random walk (`ch05:312-314`). None of these is recorded in `DEFERRED_IDEAS.md` | I | B | `[open]` → Phase 6 (D4) |
| F8 | Authored weeks only partly meet their contract: W1 has no value plot (behind `--plot` only, `frozenlake.py:120`); W3 Blackjack covers control only; W4 has no learning curves (`ch04:297` prints paths); W8 does not surface value-loss diagnostics (`ppo.py:170` returns `(net, episode_returns)`); W11 has no impulse or forced response and no Julia simulation; W12 has no observability Gramian; W14 has no phase portraits (B3) | I | B | `[open]` → Phase 4 (figures), Phase 6 (D4) |
| F9 | Only 2 of 15 chapters have a figure (`ch05:195-202`, `ch15:201-208`). ch01, ch02 and ch11 already emit plots behind `--plot` (`week01/frozenlake.py:120`, `week02/async_dp.py:211`, `week11/state_space.py:92`) that were never committed; `ch02:419` and `ch11:256` say "saved locally, not committed". Neither caption names its pinning test (STYLE §8, `STYLE.md:246`) | I | A | `[fixed]` Phase 4: ch01 (FrozenLake v\*) and ch11 (step response) figures committed and embedded; every caption, ch05 and ch15 included, names the test that pins its numbers for that exact run (the Baird test and a new ch15 Julia testset were extended to pin the caption claims); `make figures` regenerates all four. ch02 stays figure-free by its W2 decision (`async_dp.py:149`), which the plan had overlooked → re-scope D4 |
| F10 | The scaffold is pinned at `^4.11.0` (`guides/web/package.json:21`) while npm has 5.2.0, a major bump. `guides/web/src/content.config.ts` hand-copies the scaffold schema, so it will drift on upgrade | I | B | `[fixed]` Phase 4: `dea71de` (scaffold 4.11 → 5.2; schema = exported `academicChapterSchema` `.extend`ed with the two parts; `numberStyle: 'per-kind'` keeps all 117 rendered theorem labels unchanged). Closes #6 |
| F11 | Chapters have drifted. (a) `roadmap_lines` is off by 83 in all 15 chapters (ch01 says `[123, 141]`; Week 1 is at `roadmap.md:206-224`), the result of the `e01c34c` roadmap restructure; the old ch14/ch15 ranges were also off by one at the edges. (b) The ch01-14 banners say "Weeks 1–14 are authored" (`ch01:18` … `ch10:15`). (c) Forward references are wrong: `ch01:102` "the average-cost aside in Ch. 18" (W18 is robust control); `ch14:246` "Part III … model predictive control (Week 15)" (W15 is Part II); `ch15:235` and `ch15:259-264` call W16 "nonlinear and robust MPC" (roadmap W16 is "Nonlinear MPC And Economic MPC", `roadmap.md:484`; robust is W18). (d) The companion sections of ch11-13 omit their Julia suites, and ch01 omits `experiments/jax/week01`. (e) `ch15:368` says the Julia lane covers "weeks 11–15", but `experiments/julia/week14` does not exist | I | A | `[fixed]` Phase 3: `roadmap_lines` recomputed in all 15 and guarded by the new `check-roadmap-lines` lint (in `make lint` and pre-commit); banners count-free; forward references in ch01, ch14, ch15 corrected; JAX/Julia twin commands added to ch01 and ch11-13; ch15's Julia-lane line says weeks 11-13 and 15 |
| F12 | ch10 is labelled `chapter_only` ("companions/exercises deferred"), yet it has 4 exercises with solutions (`ch10:139`) and the roadmap requires no code that week, so `prose_only` fits. Its banner (`ch10:15`) says "Numeric claims are pinned by companion tests", but it has no companion. HIL-SERL is described at `ch10:76` without a citation (Luo et al. 2025, *Science Robotics* 10(105):eads5033, DOI `10.1126/scirobotics.ads5033`, verified on Crossref this pass; `paper_index.md:82` has it `[in-kb]`) | M | A | `[fixed]` Phase 3: `status: prose_only`; banner says it has no companion; HIL-SERL cited as `luo2025precise` (Science Robotics 10(105), DOI verified on Crossref) with the abstract's claims only |
| F13 | Tests can skip silently on core dependencies: `pytest.importorskip("gymnasium")` at 7 sites (`python/week01/test_dp.py:141`, `week03/test_mc.py:121`, `week06/test_dqn.py:122`, `week07/test_reinforce.py:70`, `week08/test_ppo.py:105`, `week09/test_td3.py:76`, `jax/week01/test_dp_jax.py:140`), and dead `skipif(not _HAVE_CONTROL)` guards (`week12/test_structural.py:133`, `week13/test_lqr.py:121`). Both packages are core dependencies (`pyproject.toml:8-15`) | I | A | `[fixed]` Phase 4: the 7 `importorskip("gymnasium")` and the 2 dead python-control guards removed; a missing core dependency is now an import error. The only skip left is the explicit `gpu` marker |
| F14 | CI ignores `uv.lock`: `tests.yml:44-45,66-67,83-84` and `nightly.yml:29-30` run `pip install torch --index-url …/cpu` and then `pip install -e ".[dev,jax]"`, so every version floats. The lock itself resolves CUDA torch (`torch 2.12.0` from PyPI, 126 `nvidia` lines), so pinning CI to it needs a CPU-index source | M | B | `[fixed]` Phase 4: CI installs from `uv.lock` via `scripts/ci-install-python.sh` (export + `--prune torch`, `uv pip install --torch-backend cpu` with the full export as constraints), and `scripts/check_env_lock.py` fails the job if any installed version differs from the lock or any CUDA package is present. setup-uv is pinned by SHA (v10.4.2; no floating major tag exists) |
| F15 | Docs have drifted. `README.md:8-11,71,95-97` (14 chapters; W15 `planned`); `CONTRIBUTING.md:73` (14 of 28); `CLAUDE.md:18-20` (Julia 11-13), `:39` (~125 papers/15 sections; the file says ~135/18), `:40` (14 free + 11 to buy; the file says no purchase outstanding), `:42` (~30 repos; the file says ~60), `:74` (KB domains "deferred"; `reinforcement_learning` exists with 49 sources), `:115` (Cloudflare steps "remaining"; `deploy-workflows@v1` where `deploy.yml` pins `@v2.0.2`), `:148` ("Embed daemon not deployed … FTS5-only"; a live `research_kb_search` this pass returned vector scores 0.93/0.91), `:27,150` (3090 "Q2-Q3 2026"; `nvidia-smi` still shows the RTX 2070 SUPER 8 GB); `roadmap.md:64,122,124,141,195`; `CURRENT_STATUS.md:9-41` (164-day-old baseline; script tests now 40, not 31), `:18,47` (W16 framing); `STYLE.md:5-8,74` (§7/§10 "deferred"; a separate Solutions section that §7 forbids), `:49-58` (the provenance example, against the W15 decision R3); `audits/2026-06-11_roadmap_reality_audit.md:7` (plan path moved to `archive/`) | I | A | `[fixed]` Phase 3: README, CONTRIBUTING, CLAUDE.md (Julia coverage, counts, KB domain, deploy, GPU), roadmap, CURRENT_STATUS (baseline rewritten from this table; W16 framing), STYLE (§7/§10 codified, Solutions inline, R3 template, count-free banner rule) |
| F16 | Agent definitions have drifted: `companion-verifier.md:53-55` names `make companion-*` targets that never landed, and `:44` gives a figure path STYLE does not use; `chapter-auditor.md:57-60,64` says §7 is deferred and §13 is empty (it has 4 entries); `prose-pedagogy-reviewer.md:39` says §10 is deferred | M | A | `[fixed]` Phase 3: the three agent files now name real test commands, the `ch##/` figure path, and the codified §7/§10 |
| F17 | STYLE debt is repo-wide: none of the 26 `kind="proof"` blocks has an id (§11, `STYLE.md:300`; the linter does not check proofs); 8 of 14 chapters with proofs lack per-step annotations (§10: ch02, ch03, ch06, ch08, ch09, ch13, ch14, ch15); about 27 of 40 margin notes run over the ~25-word budget (§9) | M | C | `[open]` → Phase 6 (D7) |
| F18 | Reference drift: `reading_inventory.md` contradicts itself (`:14-19,51` vs `:76-77,94-97`); `paper_index.md` tags 20 rows `[needed]`, but a live `research_kb_list_sources(domain=reinforcement_learning)` this pass shows **18 of them already in research-kb** (Bellman 1957, Pontryagin 1962, Mayne 2000, Grüne 2013, Mayne 2014, Grüne 2019, Baird 1995, Tsitsiklis-Van Roy 1997, Sutton 1991, Feldbaum, Bar-Shalom & Tse, Heirung 2017, Annaswamy 2023, LeCun 2022, Zames 1981, DGKF 1989, Wang 2024, Ernst 2009) — `scripts/sync_to_kb.py` reconciles only `[downloaded]` arXiv rows, so non-arXiv ingestions never flow back; the Mayne 2014 row also carried a wrong title (`:19`); the old Rawlings key survives at `04_linear_mpc/research_plan.md:96` (the ledger row at `bib_ledger.yml:91-95` already carries `canonical_bibkey: rawlings2017mpc`); `evidence_matrix.md:298-299` says "adaptive control, Week 18" (it is W17); `mapping.md:4` has the old path `~/rl_and_control/`, and its W18 row (`:60`) misses `04_linear_mpc/agent_index/04_robust_and_tube_mpc.md`; `roadmap.md:195` maps dossier 08 to W25, which `mapping.md:63` calls only "adjacent" | M | A | `[fixed]` Phase 3: `reading_inventory` reconciled (and the W16-21 papers found already in the KB); 18 `paper_index` rows retagged `[in-kb]`; Rawlings key annotated at `04_linear_mpc/research_plan.md:96`; evidence_matrix W17; mapping path and W18 row |
| F19 | 14 gitignored PDFs sit in the repo root. Re-hashed this pass: 12 are SHA-256-identical to `research-kb/fixtures/papers/other/`; `lecun_path_ami_2022.pdf` (146 B) is an nginx 403 page with no KB twin; `todorov_linearly_solvable_2006.pdf` (7.7 KB) is an HTML homepage, while the KB copy is a real PDF | M | A | `[fixed]` Phase 3: 12 removed after `cmp` against their research-kb twins; the 2 HTML pages removed. Both works do have valid copies after all — LeCun 2022 is ingested in research-kb, and a real Todorov PDF sits in `papers/other/` (not ingested); `reading_inventory` W9 and W26 rows record this |
| F20 | Repo hygiene: `archive/` holds only `.gitkeep`; the 28 latex-archive stubs contain a literal `\n` (`guides/chapters-latex-archive/chapters/week05.tex`); `.gitignore:43-44` exceptions point at paths that no longer exist; `scripts/backfill_anchor_aliases.py` is orphaned (no target, absent from `scripts/README.md`); `scripts/README.md` points at `~/.claude/plans/…`, outside the repo; `guides/web/README.md` and `guides/web/CLAUDE.md` carry scaffold boilerplate (a nonexistent `week01-hello-world.mdx`, a nonexistent `src/styles/`); `CITATION.cff` has no `version`/`date-released` and declares `license: MIT` only, though the prose is CC-BY-4.0 (`LICENSE-CONTENT`); the `validate.yml:6` header says deploy is "currently dormant", and the job has no `timeout-minutes` | M | A | `[fixed]` Phase 3: empty `archive/` removed; 28 latex stubs fixed; dead `.gitignore` PDF exceptions dropped; `backfill_anchor_aliases.py` and the lint scripts documented in `scripts/README.md`; guide README/CLAUDE.md rewritten; CITATION.cff licenses MIT + CC-BY-4.0 (version/date omitted per the fleet recipe for book repos); `validate.yml` header and `timeout-minutes: 15`. `guides/web/.env` is tracked on purpose (`033f1cf`, CI profile resolution) and gitleaks-clean |
| F21 | Governance has lapsed: the quarterly audit (`audits/README.md:42`) and the `notes/watchlist.md` refresh are about two cycles overdue; the `notes/curriculum_design.md` §6 decision log lacks the W15 D1-D5 decisions and the ch29 decision; the W15 plan's minimal provenance template (R3, `docs/plans/archive/2026-06-11_w15_mpc_fundamentals.md:185`) was never written into STYLE §1 | M | A | `[fixed]` Phase 3: this audit is the overdue quarterly one; watchlist refreshed for GitHub releases only (arXiv/venues/authors deferred, recorded in its changelog); §6 log gains W15 D1-D5, R3 and the ch29 and audit-scope decisions; R3 written into STYLE §1 |
| F22 | The per-week authoring playbook is lost: the authoring memory and the W15 plan (`docs/plans/archive/2026-06-11_w15_mpc_fundamentals.md:7`) cite `~/.claude/plans/what-is-the-full-jolly-rabbit.md`, which no longer exists | I | A | `[fixed]` Phase 3: rebuilt as `docs/AUTHORING_PLAYBOOK.md` from the W15 plan, the memory and STYLE (the original is unrecoverable: no copy in any transcript) |
| F23 | Test-infra inconsistencies: the `experiments/conftest.py:3` header and `pyproject.toml:64` say "exactly one tier marker" while the code lets markers compose (highest wins); the tier4 lane is empty; Julia has no tiers (ch29 introduces `RLC_JULIA_TIER`) | M | A | `[fixed]` Phase 4 (header and `pyproject.toml` comment now say "at least one tier marker"). The empty tier4 lane stays SCHEDULED (DEFERRED_IDEAS); Julia tiers arrive with ch29's `RLC_JULIA_TIER` (Phase 5) |
| F24 | The Weekly Chapter Contract asks for "one synthesis note" per week (`roadmap.md:150`), but these exist only as chapter sections (e.g. `ch04:70`, `ch05:167`, `ch15:237`), and `notes/` never held the learning journal that `roadmap.md:141` claims (git history shows none) | M | C | `[open]` → Phase 6 (D7) |
| F25 | Julia env drift (found this pass): the committed `experiments/julia/Manifest.toml` `project_hash` no longer matches `Project.toml`, so `Pkg.instantiate` warns on every run; and the environment declares `name`/`uuid` with no `src/`, so Pkg tries to precompile `RLAndControlCompanions` and prints an error. Tests are unaffected | M | A | `[fixed]` Phase 4: `name`/`uuid`/`version` dropped from `experiments/julia/Project.toml` (an environment, not a package), then `Pkg.resolve()`: only `project_hash` changed, no package moved. `Pkg.instantiate(); Pkg.precompile()` now prints no warning and no error |
| F26 | Dead and drifting external links (citation-link-auditor this pass): `github.com/JBRawlings/MPC-Tools` 404 (`05_nonlinear_mpc/agent_index/04_stability_and_pedagogy.md:43`); `github.com/osqp/maros_meszaros_data` 404 (`04_linear_mpc/` dataset ledger and index); four repo redirects (`dm_control`, `JaxMARL`, `nn_dynamics`, `minihack`) and five bib URL redirects (`bibliography.bib:248,260,431,450,501`). 59 bib DOIs all resolve | M | A | `[fixed]` Phase 3: MPCTools → `bitbucket.org/rawlings-group/mpc-tools-casadi`, Maros-Mészáros → `qpsolvers/maros_meszaros_qpbenchmark` (both confirmed via their APIs); 4 redirected repos updated to the canonical names GitHub's API reports |
| F28 | Published prose claimed code that does not exist: `ch11:244` said the companion "simulates impulse/step/forced responses", but `experiments/python/week11/state_space.py` has only `control.step_response` (`:84`) (found while adding the Julia twins this pass) | I | A | `[fixed]` Phase 3: prose corrected to the step response it simulates; the missing impulse/forced responses stay in F8 |
| F29 | Torch's default intra-op threading oversubscribes this 64-core machine: a 4→128 MLP DQN uses about 59 cores (2749 CPU-s in 44.7 s) where one thread is faster (29.2 s, 30 CPU-s). Under any concurrent load the tier3 RL tests overrun their 300 s budget (the `make test-validation` failure in the gate table). CI's 4-core runners hide it | I | A | `[fixed]` Phase 4: `experiments/conftest.py` defaults `OMP_NUM_THREADS` to 1 and mirrors it into `MKL_NUM_THREADS`/`OPENBLAS_NUM_THREADS` (torch reads MKL first); `experiments/test_conftest_threads.py` pins it. `make test`: 101 passed, wall 381 s and 380 CPU-s, against 451 s and 19,154 CPU-s before (about 50 times less CPU) |
| F27 | "No git hooks are installed" (an Explore claim from `.git/hooks` holding only samples) | — | — | `[withdrawn]`: hooks run through the global `core.hooksPath` chain (`~/.git-hooks/pre-commit`), which ran the full repo hook set on `d04df50` and `5ab87bd` this pass |
| F30 | Every `<CodeRef>` link pointed at the wrong repository (found in Phase 4): scaffold 4.11 fell back to a hard-coded `post_transformers` GitHub URL when `githubRepo` was unset, so all 56 live code links on the site led to the companion repo. 5.x refuses to build without a resolved repo, which exposed it | I | A | `[fixed]` Phase 4 (`dea71de`: `githubRepo: 'brandon-behring/rl_and_control'`, `githubBranch: 'main'`) |
| F31 | `npm audit` on the guide (found in Phase 4): 20 advisories at astro 6.4.2. The in-range `npm audit fix` (`c728ef9`, astro → 6.4.8) leaves 10, all needing Astro ≥ 7.4.7, outside the scaffold's peer range `^6.1.7`. The critical one is remote code execution through AVIF image optimization (< 7.2.8); figures here are PNGs in `public/` rendered as plain `<img>` and never pass through the image optimizer, so the build does not exercise it. (`c728ef9`'s message names the XSS advisory as the critical one; that is wrong, and this row is the correction) | I | B | `[tracked]` → book-scaffold-astro#231 ("Support Astro 7", open since 2026-10-29; it already names the critical advisory) |
| F32 | Every chapter rendered its title twice (found in Phase 4): the layout's `<h1>` from frontmatter `title`, then the MDX body's `# Title`, also an `<h1>`. Pre-existing under 4.11 | M | A | `[fixed]` Phase 4: the 15 body H1s (each identical to its frontmatter title; none linked) removed; STYLE §1 now says content starts at `##`. Built pages: one `<h1>` each |
| F33 | Scaffold 5.x layout defect (found in Phase 4): after scrolling, the sticky right-rail TOC header overlaps the floating search and theme buttons | M | B | `[tracked]` → upstream scaffold issue (`consumer:rl-and-control`), filed in Phase 6. Measured at 1440×900 on the 5.2 build: once scrolled, `nav.section-map` sticks at y = 32 px under `.chrome-buttons` (fixed, y = 12-48 px, z-index 10), so the buttons cover its first line |

## Chapter grades

### ch01-15 at a glance

"Honest status" is what the artifacts support under the 7-state taxonomy. "Gaps" names the
contract findings above that touch the chapter.

| Ch | Status | Honest status | Companions | Figure | Gaps |
|---|---|---|---|---|---|
| 01 | implemented | implemented | Python + JAX (parity < 1e-9) | none (plot behind `--plot`) | F8, F9, F11d |
| 02 | implemented | implemented | Python | none (plot behind `--plot`) | F9 |
| 03 | implemented | implemented | Python | none | F8 (Blackjack control only) |
| 04 | implemented | implemented | Python | none | F8 (no learning curves) |
| 05 | implemented | implemented | Python | Baird divergence | F7 (MountainCar), F9 caption |
| 06 | implemented | implemented | Python | none | F7 (no Pong) |
| 07 | implemented | implemented | Python | none | — (JAX variant is B2) |
| 08 | implemented | implemented | Python | none | F8 (value-loss diagnostics) |
| 09 | implemented | implemented | Python | none | F7 (no SB3 SAC/TD3) |
| 10 | chapter_only | **prose_only** | none (none required) | none | F12 |
| 11 | implemented | implemented | Python + Julia | none (plot behind `--plot`) | F8, F9, F11d, F28 |
| 12 | implemented | implemented | Python + Julia | none | F8 (no observability Gramian), F11d |
| 13 | implemented | implemented | Python + Julia | none | F11d |
| 14 | implemented | implemented | Python | none | F8 (phase portraits are B3) |
| 15 | implemented | implemented | Julia (Python renders the figure) | MPC trajectory | F9 caption, F11c/e |

No authored chapter overstates its status except ch10, whose label understates it. The gaps are
contract misses and missing figures, not false mathematics. F28 (below) is the one case where
published prose claimed code that does not exist.

### ch29 (Zermelo vortex navigation) — grade

Reviewed on `feat/ch29-zermelo` at `d04df50` by chapter-auditor, claim-skeptic,
companion-verifier, prose-pedagogy-reviewer and citation-link-auditor (2026-12-05). The IDs below
are the reviewers' own: C = chapter-auditor, S = claim-skeptic.

| Dimension | Verdict | Evidence |
|---|---|---|
| Gates | strong | worktree `make check` green; whole Julia lane 1112/1112 (fast) and 1288/1288 (nightly), of which week29 is 899/899 and 1075/1075; 13 new bib DOIs resolve to the works named |
| Mathematics | sound core | claim-skeptic re-derived and confirmed Zermelo's equation, the costate and transversality algebra (ν = 1/(V − n·u)), Prop 29.2, Exercises 1, 2 and 4, and the Bonnard–Cots–Wembe separatrix law |
| Companion | strong | three numerically independent routes (indirect shooting, forward level-set HJB, backward value iteration) cross-checked in Julia; figures reproducible from `figure_data.jl` via `make_fig.py`; tier switch `RLC_JULIA_TIER` |
| Truthfulness of prose | **needs work** | S1 (High): "the extremals' endpoints lie on the fronts" (`ch29:349`) states the reverse of what `runtests.jl:436` checks (front → endpoints); S2: abnormal extremals constrained only at arrival, and ‖u‖ ≈ 2V over the whole far field (`ch29:206-209`); S3: value iteration at γ = 1 asserted to converge with no argument, against `ch01:307-310`; S5/C1: the banner says the numbers are pinned, but about ten (ten minima, 0.5807, the value-iteration row, the orders 2.05/1.05/1.88/0.93, the 4.4 slope, 3×10⁻¹⁴) are only bounded or logged; S6-S9 smaller overclaims |
| Pedagogy | needs one revision | the Key insight's bridge (costate = ∇v\*, the HJB discretizing to Bellman) is promised, not derived (S4 and the pedagogy review's first priority); PMP is applied, never stated; notation collides with the book's (`u` is the flow, `V` the speed; φ, G and S each mean two things; μ and T undefined); the vortex-dynamics block splits the control argument |
| Integration | open | `bryson1975applied` is `verified` in the dossier-11 ledger but absent from the bib; `paper_index.md:15` still tags Pontryagin 1962 `[needed]`; CURRENT_STATUS and CLAUDE.md do not mention the elective |

**Grade: not yet `implemented`; `code_only` is honest today** (chapter-auditor's verdict). The
mathematics and the companion are at or above the ch15 bar. The prose overclaims what the tests
pin, and the chapter's central DP bridge is asserted rather than derived. Phase 5 fixes the
mechanical items: wording, alt text, the undefined symbols, the figure credits, the bib/ledger
mismatch, the stale tag. The substantive items stay open, because their fixes are authoring, not
editing: S1-S5 (pin or relabel the numbers; derive the backward HJB and λ = ∇v\*; state the γ = 1
convergence argument; state PMP). Five claims need a source check before they can stand: S12
tracer retention, S13 counting grazing hits as extremals, S14 Lolla's Rankine validation, S15
Zermelo 1930 vs 1931, S16 the Bardi page cite.

**Placement evidence for re-scope D5.** The pedagogy review found that ch29 assumes nothing from
W16-28. It also found that its opening claim, "every optimal-control problem so far has been
linear-quadratic or a finite MDP" (`ch29:30-31`), is false after W16, W19, W21 and W23 but true
before W16 (in the solved-exactly sense). Its local-vs-global theme is W16's own writing prompt
(`roadmap.md:496-497`), and it would pay ch07's "(Part II)" PMP promise (`ch07:171-174`) inside
Part II. Moving it before W16 makes S4 and the missing PMP statement blocking, because it would
become the book's HJB/PMP introduction.

## Remaining-work inventory

This is the input to the re-scope (`docs/plans/active/2026-12-05_rescope_proposal.md`). It lists
what is left under the current `roadmap.md`, without judging what should survive.

### Track 1 — the spine, W16-W28 (13 chapters, none started)

"Lane" is the language the Track 2 table (`roadmap.md:75-80`) assigns. "Ledger" counts verified
and unverified rows in the primary dossier's `bib_ledger.yml`. Rows are verified just in time
while a chapter is authored, so low counts are expected. "Readings" reports the KB state of
the week's `paper_index.md` papers, checked live this pass (see F18).

| Wk | Topic | Code contract (abridged) | Lane | Primary dossier · ledger | Readings |
|---|---|---|---|---|---|
| 16 | Nonlinear and economic MPC | NMPC **in CasADi** (pendulum swing-up or a process plant); tracking vs economic objective | Julia native — **conflicts** with the CasADi (Python) Code line | `05_nonlinear_mpc` · 2 / 17 | Grüne 2013 in KB |
| 17 | Adaptive control | MRAC or STR on a drifting plant vs fixed LQR/PID | Julia | `10_adaptive_control` · 0 / 18 | Feldbaum, Bar-Shalom & Tse, Heirung 2017, Annaswamy 2023 all in KB |
| 18 | Robust control | LQR vs LQG vs a robust design under perturbation; margin plots | Julia | none (`mapping.md:60` "adjacent to 10"; misses `04/agent_index/04_robust_and_tube_mpc.md`) | Zames 1981, DGKF 1989 in KB |
| 19 | DP unification thesis | one-step rollout with approximate values | Python | `08/agent_index/05_theory_bridges.md` · 08 is 0 / 19 | Grüne 2019 in KB; **capstone gate decision due** |
| 20 | Gros-Zanon RL-tuned MPC | misspecified MPC tuned by an RL signal | Python | `08_mpc_rl_hybrids` · 0 / 19 | — |
| 21 | Model-based RL | tabular Dyna + PETS-style ensemble planning | JAX primary | `07_model_based_rl` · 0 / 18 | Sutton 1991 (Dyna) in KB |
| 22 | World models, decision-aware learning | small latent model or value-aware loss vs MSE | JAX primary | `07` + `09` · 0 / 18 each | — (pixel world models hardware-blocked) |
| 23 | TD-MPC, differentiable MPC | small TD-MPC, or a differentiable LQR/iLQR layer | JAX primary | `08` · 0 / 19 | — |
| 24 | SSM world models | SSM vs MLP dynamics rollout stability | JAX | post_transformers (bridge) | — |
| 25 | Offline and safe RL | IQL/CQL + a CBF safety filter | Python (Julia filters optional) | adjacent (`07` dataset index) | — |
| 26 | Representation, computational arithmetic | latency benchmark across RL/LQR/MPC/model rollout | Python | adjacent (`07`) | LeCun 2022 in KB |
| 27 | Capstone | the option selected at W19 | — | — | gated on W19 |
| 28 | Research directions | consolidation, no new algorithm | — | none | — |

### Track 2 — companion backfill

- **B1** (Julia W12-13): done (`d138f19`, 2026-06-24).
- **B2** (JAX W7 + W9, paired with W16-17), **B3** (Julia W14 phase portraits, paired with W18), and
  **B4** (JAX W5 + W8, paired with W19-20): not started. No partial work exists on any branch.
- **B5** (JAX W1-4, W6): deferred under the escape clause.

### Track 3 — capstone

The gate has not been reached. The four options (O1 Gros-Zanon, O2 SSM world model, O3
decision-aware benchmark, O4 adaptive vs RL) in `notes/project_ideas.md` are all open, by design
until W19.

### Debt in the authored weeks

- **Contract misses** (F7): W5 MountainCar tile coding, W6 Atari Pong, W9 SB3 SAC/TD3.
- **Partial contracts** (F8): the W1 value plot, W3 Blackjack prediction/off-policy, W4 learning
  curves, W8 value-loss diagnostics, W11 impulse/forced response, the W12 observability Gramian, the
  W14 phase portraits.
- **Figures** (F9): 13 of 15 chapters have none.
- **STYLE debt** (F17): proof ids, per-step annotations, margin-note length.
- **Synthesis-note contract** (F24).
- **ch10 → `implemented`**: needs a companion (the Exercise 3 domain-randomization toy is the
  natural one), a Companion code section, `code_path`/`tests_path`, and an audit record, or the
  re-label to `prose_only` (F12).

### References and evidence

- `references/evidence_matrix.md` worksheets 5, 7, 8, 9 and 10 have no section yet; they fill as
  their weeks arrive (`:306-307`).
- The W16-28 dossier ledgers are almost entirely unverified (table above).
- **No acquisition is outstanding for W16-28.** Every `[needed]` reading for those weeks is
  already in research-kb; the only `paper_index.md` rows still `[needed]` are Katayama 2023
  (`:21`; the KB holds a Katayama–Murooka 2023 survey that may or may not be the intended
  work) and the Wang et al. 2026 survey (`:106`).

## Disposition summary

Phase 2 state, updated in place as later phases land:

- `[fixed]`: F3 (Phase 1); F5 (Phase 0 snapshot); F1, F2, F4 (title), F11, F12, F15, F16, F18,
  F19, F20, F21, F22, F26, F28 (Phase 3); F4 (favicon), F9, F10, F13, F14, F23, F25, F29, F30, F32
  (Phase 4)
- `[tracked]`, upstream on book-scaffold-astro: F31 (#231, already open), F33 (filed in Phase 6)
- `[open]`, Phase 6 re-scope: F6, F7, F8, F17, F24
- `[withdrawn]`: F27

## What to trust going forward

- **This audit**: the current canonical audit until superseded per `audits/README.md`. Its gate
  table is the last live baseline.
- **`docs/CURRENT_STATUS.md`**: narrative status. Its baseline is rewritten from this audit's gate
  table in Phase 3; until then its 2026-06-24 numbers are history.
- **`docs/STATUS.md`**: the mechanical snapshot (auto-generated; never hand-edited).
- **`roadmap.md`**: the plan, not a status. Its scope and cadence are under re-scope (Phase 6), so
  dates in it (`:64`) describe the original intent, not a commitment.
- **Not to trust without re-checking**: any count in `CLAUDE.md`, `README.md` or `CONTRIBUTING.md`
  dated before this audit; the per-week Code contracts for W5, W6 and W9 (F7) until D4 records
  their disposition.
