# rl_and_control — 2026-12-05 reality audit, repairs, and re-scope

**Status**: IN PROGRESS (started 2026-12-05) · Phase 0 done: ch29 WIP snapshot `d04df50` on local
branch `feat/ch29-zermelo` (not pushed)
**Owner docs**: `docs/CURRENT_STATUS.md` · `roadmap.md` · `audits/README.md` (audit protocol)
**Approved**: 2026-12-05, after option-by-option Q&A (ch29 folded in; fixes then infra; re-scope
proposal walked decision by decision before `roadmap.md` changes)

---

## Context

The owner reports the repo is "really out of date and unfinished" and asked for a thorough audit of
where it stands and what remains. `main` last moved at `0aeb66c` on 2026-06-24, 164 days before
today (2026-12-05). The roadmap's cadence ("~7 months at one week per week" from 2026-03-31) put W28
around 2026-10; the spine stands at W15 of 28. Meanwhile CI decayed, the local environment
disappeared, and docs drifted. A ch29 elective was started today, in an uncommitted worktree.

Owner decisions (2026-12-05 Q&A):
- **ch29** — fold the in-flight Zermelo elective into the audit: run its tests, review it with the
  five subagents, and grade it alongside ch01-15.
- **Fix scope** — write the audit, then make the quick fixes, then the infrastructure upgrades:
  scaffold 5.x, favicon, CI pinned to the lockfile, no silent skips, and the figures that are
  generated but never committed.
- **Remaining scope** — produce an inventory plus a re-scoping proposal. We walk the proposal option
  by option (the owner prefers exploring-options), and `roadmap.md`'s scope changes only after that.

This is a large task. It spans several commits and probably more than one session, and the fleet
rule therefore applies: the first execution step copies this plan to
`docs/plans/active/2026-12-05_reality_audit_and_rescope.md` and commits it with the type `plan:`.

## Findings ledger (from live checks + three Explore passes; re-verified live in Phase 1)

Severity follows `audits/README.md`: H = High, I = Important, M = Moderate. Track is A (quick),
B (substantive → issue) or C (structural debt).

| # | Finding (evidence) | Sev | Track | Phase |
|---|---|---|---|---|
| F1 | `make check` is red: `docs/STATUS.md:3` was verified 2026-06-24 (164 d old, against the 14-d gate at `scripts/generate-status.mjs:31`), so the next push fails Validate | H | A | 3 |
| F2 | The Nightly workflow is `disabled_inactivity` (last run 2026-08-24), so tier3 (the only RL-convergence checks, W6-9) and the nightly Julia run have not run in CI for 3.5 months | H | A | 3 |
| F3 | The local environment is gone: `.venv/` is missing (every `make test*` target and the pre-commit ruff/black hooks use it) and `guides/web/node_modules/` is missing | H | A | 1 |
| F4 | The live site carries the scaffold's identity: `src/pages/index.astro` is the untouched scaffold page, so the title is `rlc-scaffold` with a placeholder description (#7), and `/favicon.svg` returns 404 (#6) | H | A/B | 3, 4 |
| F5 | The ch29 work (worktree `feat/ch29-zermelo`) is entirely untracked: a 569-line MDX file, `experiments/julia/week29` (105 `@test`), 3 PNGs, dossier 11, +150 bib lines, and edits to roadmap/STYLE/DEFERRED/STATUS/nightly | H | A | 0, 5 |
| F6 | The spine has stalled: W16-28 (13 chapters) are unwritten, Track 2 B2-B4 have not started, and the capstone gate (W19) has not been reached | H | C | 6 |
| F7 | Authored weeks miss their contract: no W6 Atari Pong; no W9 SB3 SAC/TD3 (SB3 is a core dependency that nothing imports, `pyproject.toml:9`); W5 MountainCar tile coding was replaced (ch05:312) and none of these is recorded in DEFERRED_IDEAS | I | B | 6 |
| F8 | Authored weeks only partly meet their contract: W1 has no value plot; W3 Blackjack covers control only; W4 has no learning curves; W8 has no value-loss diagnostics (`ppo.py:170`); W11 has no impulse/forced response and no Julia simulation; W12 has no observability Gramian; W14 has no phase portraits (B3) | I | B | 4, 6 |
| F9 | Only 2 of 15 chapters have a figure. ch01, ch02 and ch11 already emit plots behind `--plot` into `public/figures/` that were never committed. No caption names its pinning test (STYLE §8:246) | I | A | 4 |
| F10 | The scaffold is pinned at `^4.11.0` (`guides/web/package.json:21`) while npm has **5.2.0**, a major bump. `content.config.ts` hand-copies the scaffold schema, so it will drift on upgrade | I | B | 4 |
| F11 | Chapters have drifted: `roadmap_lines` is off by 83 in all 15; the ch01-14 banners still say "Weeks 1-14 authored"; forward references are wrong (ch01:102 "Ch. 18 average-cost", ch14:246 "Part III … Week 15", ch15:235/259-264 call W16 "nonlinear/robust" where the roadmap says "nonlinear/economic"); the ch11-13 companion sections omit Julia and ch01 omits JAX; ch15:368 says the Julia lane covers "weeks 11-15", but `julia/week14` does not exist | I | A | 3 |
| F12 | ch10 is labelled `chapter_only`, yet its exercises exist and the roadmap requires no code that week, so `prose_only` fits. Its banner claims companion tests it does not have, and HIL-SERL (ch10:76) is uncited | M | A | 3 |
| F13 | Tests skip silently on core deps: `importorskip("gymnasium")` at 7 sites (e.g. `week01/test_dp.py:141`) and dead `skipif` python-control guards (`week12/test_structural.py:133`, `week13/test_lqr.py:121`) | I | A | 4 |
| F14 | CI ignores `uv.lock`: `tests.yml:45` and `nightly.yml:30` run `pip install -e ".[dev,jax]"`, so versions float. This must keep the CPU torch wheel | M | B | 4 |
| F15 | Docs have drifted: README:8-11,71,95 (14 chapters, "W15 planned"); CONTRIBUTING:73; CLAUDE.md:18-20 (Julia 11-13), :39-42 (paper, book and repo counts), :74 (KB domain "deferred", yet `reinforcement_learning` exists), :115 (Cloudflare steps "remaining"; `deploy-workflows@v1` where the code pins `@v2.0.2`), :27/:150 (3090 "Q2-Q3 2026" has lapsed and the GPU is still the 2070S); roadmap:64,122,124,195; CURRENT_STATUS:9-41 (164-day-old baseline), :18,:47 (W16 framing); STYLE:5-8,73-75 (§7/§10 "deferred", Solutions contradiction), :49-58 (provenance example vs W15 decision R3); old audit :7 (plan path) | I | A | 3 |
| F16 | Agent definitions have drifted: `companion-verifier.md:53-55` names `make companion-*` targets that never landed, and :44 has the wrong figure path; `chapter-auditor.md:57-60,64` says §7 is deferred and §13 is empty; `prose-pedagogy-reviewer.md:39` says §10 is deferred | M | A | 3 |
| F17 | STYLE debt is repo-wide: none of the 26 `kind="proof"` blocks has an id (§11:300, and the linter does not check); 8 chapters lack per-step proof annotations (§10); about 27 of 40 margin notes run over the ~25-word budget (§9) | M | C | 6 |
| F18 | Reference drift: `reading_inventory.md` contradicts itself (:14-19,51 vs :76-77,94-97); `paper_index` has stale `[needed]` tags on works already cited (Bellman 1957, Mayne 2000/2014, Baird 1995, Tsitsiklis-Van Roy 1997); the Rawlings bibkey is not canonical in `04_linear_mpc/bib_ledger.yml:91`; `evidence_matrix.md:298` says W18 where it means W17; `mapping.md` has an old path (:4) and its W18 row misses `04/agent_index/04_robust_and_tube_mpc.md` | M | A | 3 |
| F19 | 14 gitignored PDFs sit in the repo root. 12 are SHA-identical to copies in `research-kb/fixtures/papers/other/`; `lecun_path_ami_2022.pdf` (an nginx 403 page) and `todorov_linearly_solvable_2006.pdf` (an HTML homepage) are broken downloads | M | A | 3 |
| F20 | Repo hygiene: `archive/` is empty; the latex-archive stubs contain a literal `\n`; the `.gitignore:43-44` exceptions point at paths that no longer exist; `scripts/backfill_anchor_aliases.py` is orphaned; `scripts/README.md` points outside the repo; `guides/web/README.md` and `CLAUDE.md` still carry scaffold boilerplate; CITATION.cff lacks version/date and declares MIT only, although the content is CC-BY; the `validate.yml` header says deploy is "dormant" and the job has no timeout | M | A | 3 |
| F21 | Governance has lapsed: the quarterly audit and the `notes/watchlist.md` refresh are about two cycles overdue; the §6 decision log lacks the W15 D1-D5 decisions and the ch29 decision; the W15 plan's minimal provenance template (R3) was never written into STYLE §1 | M | A | 3 |
| F22 | The per-week authoring playbook is lost: the memory and the W15 plan cite `~/.claude/plans/what-is-the-full-jolly-rabbit.md`, which no longer exists | I | A | 3 |
| F23 | Test-infra inconsistencies: the conftest header says "exactly one tier" while the code allows several; the tier4 lane is empty; Julia has no tiers (ch29 introduces `RLC_JULIA_TIER`) | M | A | 4 |
| F24 | The roadmap contract asks for "one synthesis note" per week, but these exist only as chapter sections, and `notes/` never held the learning journal that roadmap:141 claims | M | C | 6 |

## Execution phases

Commits are made per logical unit with the message format of `patterns/git.md`; approving this plan
is the request for them. Pushes to `main` happen only at the two points named below; each one
triggers Validate, Tests and the public Deploy.

### Phase 0 — Safety and the plan file
1. Confirm that no live session owns the ch29 worktree: run `ListAgents` and check that its newest
   mtime is still 14:57. If a session is live, message it instead of acting.
2. `git add -A && git commit` inside the ch29 worktree: one **local** WIP commit on
   `feat/ch29-zermelo`, not pushed (the repo is public), so the branch can later be rebased.
3. Copy this plan to `docs/plans/active/2026-12-05_reality_audit_and_rescope.md` and commit it on
   `main` as `plan:`.

### Phase 1 — Restore the environment and run the live gate table (F3)
- `uv sync --extra dev --extra jax`, then check that `.venv/bin/python` resolves outside `~/snap`
  (see the snap-venv memory). Then `cd guides/web && npm ci` and
  `julia --project=experiments/julia -e 'using Pkg; Pkg.instantiate()'`.
- Re-run every gate. Save the logs to the scratchpad and record each one as command / claimed /
  observed / verdict:
  - `make status-check` (expected to fail), `make lint`, `make build`;
  - `make test`, `make test-validation` (tier3), `make test-julia`, `make script-test`,
    `make sync-to-kb-dry-run`;
  - `gh workflow list`, `curl` of the site's title and of `/favicon.svg`,
    `npm view @brandon_m_behring/book-scaffold-astro version`.
- In the ch29 worktree: run the Julia suite with and without `RLC_JULIA_TIER=nightly`, then
  `make check` (its `node_modules` already exists).

### Phase 2 — Write the canonical audit and rotate the old one
- Run the five review subagents on ch29: chapter-auditor, claim-skeptic, companion-verifier,
  prose-pedagogy-reviewer and citation-link-auditor. Point each at the worktree paths. Their
  findings become the audit's ch29 section.
- Write `audits/2026-12-05_stall_reality_audit.md` following the protocol in `audits/README.md:18-36`.
  It contains:
  - the live gate table;
  - F-numbered findings with `file:line` evidence, severity, track, and status
    `[open]/[tracked]/[fixed]/[withdrawn]`;
  - the ch29 grade;
  - the remaining-work inventory (Phase 6 input);
  - a disposition summary and a "What to trust going forward" section.
- `git mv` the 2026-06-11 audit into `audits/archive/` and fill in the row in `ARCHIVE_INDEX.md`.
- Repoint the inbound links: `audits/README.md:9-10`, `CLAUDE.md:38`, `CURRENT_STATUS.md:64`,
  `STYLE.md:56`.
- Commit (`docs:`).

### Phase 3 — Quick fixes (Track A: F1, F2, F4-title, F11, F12, F15, F16, F18-F22)
- `make status-snapshot`. Rewrite the verified baseline in CURRENT_STATUS from the Phase 1 logs.
- `gh workflow enable Nightly`, then `gh workflow run Nightly`. Record in the audit that 60 idle days
  disable the workflow again. Add a keepalive only if the re-scope picks a cadence with long gaps.
- `index.astro`: set the real title and description from `package.json:3`, so the landing page is no
  longer the placeholder (#7).
- Chapters:
  - recompute `roadmap_lines` from the `### Week N` headings with a one-off script;
  - update the banner text in ch01-14;
  - fix the wrong forward references: ch01:102, ch14:246, ch15:235/259-264 and CURRENT_STATUS W16;
  - add Julia/JAX run commands to the companion sections of ch01 and ch11-13, and fix ch15:368;
  - ch10: set `status: prose_only`, correct the banner, and add the HIL-SERL citation after
    verifying the Luo 2025 DOI or arXiv id just in time.
- Docs and agents (F15, F16, F21): correct the counts and claims; fix STYLE §7/§10 and the Solutions
  contradiction; write the R3 minimal provenance template into STYLE §1; log the W15 D1-D5 and ch29
  decisions in `curriculum_design.md` §6; restate the 3090 hardware line as "not acquired; no date".
- Restore the per-week authoring playbook (F22) to a durable place in the repo, as
  `docs/AUTHORING_PLAYBOOK.md`. Rebuild it from the memory note and the archived W15 plan, and point
  the memory at it.
- References and hygiene (F18-F20):
  - Delete the 14 root PDFs after re-checking each SHA-256 against its research-kb twin. The two
    broken downloads have no valid twin: delete them and note each in `reading_inventory`.
  - Fix the stale tags and ledger key, the `.gitignore` exceptions, the CITATION.cff fields, the
    `validate.yml` header and the README/CLAUDE.md boilerplate.
  - Remove the empty `archive/`.
  - For the orphaned `backfill_anchor_aliases.py`, either document it or move it to research-kb.
- Gate: `make check` green. Then **push #1**: watch Validate, Tests and Deploy to green, `curl` the
  live title, then close #7.

### Phase 4 — Infrastructure upgrades (F4-favicon, F9, F10, F13, F14, F23)
- **Scaffold 5.x**:
  - read the package's CHANGELOG / migration notes for 4.11→5.2 first, from the npm tarball or the
    repo;
  - bump the scaffold and reconcile `content.config.ts` against 5.x's exported `academicChapterSchema`
    (keep the `control`/`convergence` part enum and the 7-state status);
  - add `public/favicon.svg` if 5.x does not ship one;
  - `make check`, then check ch01, ch05 and ch15 in the dev server (KaTeX, Figure, Theorem);
  - commit this alone, so it can be reverted. Closes #6.
- **CI pinned to the lockfile**: install from `uv.lock` (`uv sync --frozen --extra dev --extra jax`)
  while keeping the CPU torch wheel (a `[tool.uv.sources]` / index pin, or a constraints file from
  `uv export`). Show that the lock resolves CPU torch, without CUDA wheels, before switching.
- **No silent skips**: replace `importorskip` on core deps with plain imports, delete the dead
  `skipif` guards, and fix the conftest header.
- **Figures**:
  - regenerate the ch01/ch02/ch11 plots with `--plot`, commit them, and embed them with
    `<Figure id=…>`;
  - write every caption, including the existing ch05 and ch15 ones, to name the test that pins its
    number (STYLE §8);
  - add a `make figures` target.
- Gate: `make check`, `make test`, `make test-julia` green. Then **push #2** and watch CI to green.

### Phase 5 — Integrate ch29 (graded, not merged)
- Rebase `feat/ch29-zermelo` onto the new `main`. Resolve the conflicts in roadmap, STYLE §1/§13,
  DEFERRED_IDEAS, STATUS (regenerate it, never hand-merge) and nightly.yml. Rebuild under scaffold 5.x.
- Fix the mechanical review findings from Phase 2; record the substantive ones as open items in the
  audit.
- Leave the branch green, rebased and local. **Merging, and the push that follows, wait for the
  owner's word.** Where ch29 sits in the curriculum is decision D5 of the re-scope.

### Phase 6 — Remaining-work inventory and re-scope (interactive)
- Write `docs/plans/active/2026-12-05_rescope_proposal.md`. Each decision gets options and a
  recommendation:
  - D1: cadence and target date for W28; full or fast track;
  - D2: the shape of Part III (keep 10 weeks, or merge, e.g. W21+W22 and W26 into W28);
  - D3: Track 2 B2-B4 (keep, fold into the Part III chapters, or cut);
  - D4: the authored-week misses F7/F8 (implement the W9 SB3 baseline, which is cheap; defer Pong
    for hardware and time; record the MountainCar substitution);
  - D5: ch29's placement (elective week 29, or an interlude before W16 as the first HJB/PMP chapter);
  - D6: the capstone gate (keep it at W19, or decide now);
  - D7: STYLE debt F17 and the synthesis-note contract F24 (backfill and lint, or amend the rule).
- Walk D1-D7 with the owner, one `AskUserQuestion` per decision. Then record:
  - the decisions in `curriculum_design.md` §6;
  - the scope and dates in `roadmap.md`;
  - the deferrals in DEFERRED_IDEAS;
  - the new state in CURRENT_STATUS.
- File GitHub issues labelled `tracked` for the Track B items that survive the re-scope, and include
  the W16-21 acquisition list: Grüne 2013 and 2019, Annaswamy 2023, Feldbaum, Bar-Shalom & Tse,
  Heirung 2017, Zames 1981, DGKF 1989, Sutton 1991; retag LeCun 2022.

### Phase 7 — Close-out
- Update the authoring memory: the stall, the new canonical audit, the playbook path, the re-scoped
  next week. Move this plan to `docs/plans/archive/`.
- The final report gives the gate table, the dispositions, links to the new audit and proposal, and
  the commands to re-run the gates.

## Critical files
- New: `audits/2026-12-05_stall_reality_audit.md`, `docs/plans/active/2026-12-05_*.md` (two files),
  `docs/AUTHORING_PLAYBOOK.md`.
- Edited: `docs/CURRENT_STATUS.md`, `docs/STATUS.md` (generated), `README.md`, `CLAUDE.md`,
  `roadmap.md` (Phase 3 counts; Phase 6 scope), `STYLE.md`, `CONTRIBUTING.md`, `CITATION.cff`,
  `audits/README.md`, `.claude/agents/*.md`, `guides/web/{package.json,src/content.config.ts,src/pages/index.astro}`,
  all 15 `ch*.mdx` (frontmatter and banner), `experiments/python/week*/test_*.py` (imports),
  `.github/workflows/{tests,nightly,validate}.yml`, `Makefile`, `references/*`.
- Reused, not rewritten: `scripts/generate-status.mjs` (via `make status-snapshot`),
  `scripts/check-bibkeys.mjs`, `scripts/check-xref-labels.mjs`, the five `.claude/agents/` reviewers,
  and the `--plot` paths already in `week01/frozenlake.py:120`, `week02/async_dp.py:211`,
  `week11/state_space.py:92`.

## Verification
- `make check` (lint + status + full Astro build), `make test`, `make test-validation`,
  `make test-julia`, `make script-test`: all green locally, with logs quoted in the audit's gate table.
- `gh run list --limit 5` shows Validate, Tests and Deploy green after each push.
  `gh workflow list` shows Nightly `active`, and a dispatched Nightly run goes green.
- `curl -s https://rl-and-control-guide.brandon-behring.dev/ | grep -o '<title>[^<]*</title>'`
  shows the real title; `/favicon.svg` returns 200.
- In the ch29 worktree: the Julia suite is green at both tiers, and `make check` is green after the
  rebase.
- `git status` is clean on `main`. `git worktree list` still shows the ch29 worktree; it is not
  removed in this task.
