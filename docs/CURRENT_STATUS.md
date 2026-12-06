# Current Status — rl_and_control

Canonical *narrative* status; hand-edited (dml `CURRENT_STATUS.md` pattern).
Mechanical metrics — the per-chapter table, rollups, companion counts — live in
[STATUS.md](STATUS.md) (auto-generated, 14-day staleness gate) and are
deliberately **not** repeated here: if a number appears in STATUS.md, link it,
don't copy it.

**Last updated**: 2026-12-05

## Status

**Paused at W15; re-scope in progress.** Chapters W1-15 are authored and public (see the
[STATUS.md](STATUS.md) rollup), deployed to `rl-and-control-guide.brandon-behring.dev` behind
a pre-release banner. The spine stopped after W15 (MPC fundamentals, Julia-first) on
2026-06-24; nothing moved for 164 days, while CI and the local environment decayed. The
2026-12-05 stall audit ([`audits/2026-12-05_stall_reality_audit.md`](../audits/2026-12-05_stall_reality_audit.md))
re-ran every gate, fixed the quick findings, and feeds a re-scope proposal that is walked with
the owner before `roadmap.md` changes. Until then the roadmap's next spine week is W16
(nonlinear and economic MPC).

Ch. 10 (robotics survey) is `prose_only`: the roadmap asks for no code that week. Companion
code is Python-complete for the other authored weeks, with one JAX exemplar (week01,
parity-locked to the NumPy reference) and the Julia control lane at weeks 11-13 and 15
(ControlSystems.jl + JuMP/OSQP). An elective, ch29 (Zermelo time-optimal navigation), is
authored on the local branch `feat/ch29-zermelo`, graded in the audit, and not merged; its
placement is a re-scope decision. The capstone is undecided until the W19 gate.

## Verified Baseline (live, 2026-12-05)

Every gate re-run on a restored environment (`uv sync --frozen --extra dev --extra jax`,
`npm ci`), after the infrastructure phase (scaffold 5.2, lockfile CI, pinned threads, figures);
the audit's gate table has the commands and raw output.

- `make check` — all gates passed (lint, including `check-roadmap-lines` and the figure
  ids; status freshness; full Astro build on book-scaffold-astro 5.2).
- `make test` (full Python + JAX suite, all tiers) — 103 passed, wall 368 s and 367 CPU-s,
  including `experiments/jax/week01` (parity < 1e-9 vs NumPy, x64).
- `make test-julia` — 219 passed (weeks 11-13 and 15, including the ch15 figure run); the
  environment instantiates and precompiles with no warning.
- `make script-test` — 48 passed (including the CI lock check, `scripts/check_env_lock.py`).
- `make sync-to-kb-dry-run` — clean (no arXiv rows pending).
- Companion tests run single-threaded by default (`experiments/conftest.py`; export
  `OMP_NUM_THREADS` to override). Default torch threading had oversubscribed the 64-core host
  and timed out the DQN test under load (audit F29).

Previous baselines are superseded in place; history lives in `audits/`.

## Tracks

- **Track 1 — chapter spine**: W1-15 authored; the roadmap's next week is ch16 (nonlinear and
  economic MPC). Cadence and the shape of the remaining weeks are re-scope decisions.
- **Track 2 — companion backfill**: B1 (Julia W12-13) **complete** (paired with W15). B2 (JAX
  W7+W9) and B3-B4 have not started; whether they stay, fold into chapters, or go is a
  re-scope decision. B5 stays deferred under the escape clause.
- **Track 3 — capstone**: GATE NOT REACHED. Decision due end of W19; inputs and consequence in
  `roadmap.md` §Capstone Gate; dependency matrix in `notes/curriculum_design.md` §2.

## Capstone Gate

Status: **undecided** (by design until W19). The four candidate options live in
`notes/project_ideas.md`; the selection records here and in the
`notes/curriculum_design.md` §6 decision log.

## Canonical References

- Current audit: [`audits/2026-12-05_stall_reality_audit.md`](../audits/2026-12-05_stall_reality_audit.md)
- Audit index + rotation protocol: [`audits/README.md`](../audits/README.md)
- Plan: [`roadmap.md`](../roadmap.md) · Design rationale: [`notes/curriculum_design.md`](../notes/curriculum_design.md)
- Deferred scope: [`docs/plans/active/DEFERRED_IDEAS.md`](plans/active/DEFERRED_IDEAS.md)
- Authoring contract: [`STYLE.md`](../STYLE.md) · Per-week workflow: [`AUTHORING_PLAYBOOK.md`](AUTHORING_PLAYBOOK.md) · Mechanical snapshot: [`STATUS.md`](STATUS.md)

## Working Rules

- Runtime behavior, test output, build logs, and primary literature outrank
  `roadmap.md`, this file, and any older status claim.
- `docs/STATUS.md` is never hand-edited; this file never duplicates its numbers.
- Exactly one canonical audit at a time (`audits/README.md` protocol); every
  audit opens with a live gate table re-run that pass.
- Deferred work remains deferred unless a specific module, chapter, or audit
  finding proves otherwise.
- Never fail silently: companions and scripts raise on bad state — no silent
  fallbacks, no swallowed exceptions, no neutral-looking fabricated output.
- Superseded docs move to `docs/archive/superseded_YYYY-MM-DD/` with an
  `ARCHIVE_INDEX.md` entry noting what remains durable vs stale (directory
  created on first supersession).
