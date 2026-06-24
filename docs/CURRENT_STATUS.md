# Current Status — rl_and_control

Canonical *narrative* status; hand-edited (dml `CURRENT_STATUS.md` pattern).
Mechanical metrics — the per-chapter table, rollups, companion counts — live in
[STATUS.md](STATUS.md) (auto-generated, 14-day staleness gate) and are
deliberately **not** repeated here: if a number appears in STATUS.md, link it,
don't copy it.

**Last updated**: 2026-06-24

## Status

Part I and the first five control weeks are authored and public: chapters W1-15
(see the [STATUS.md](STATUS.md) rollup), deployed to
`rl-and-control-guide.brandon-behring.dev` behind a pre-release banner. W15 (MPC
fundamentals) is authored **Julia-first** — the first chapter whose companion
lives in the Julia control lane (JuMP + OSQP), with the terminal-ingredient
theorem as the rigorous DP bridge. The active spine is the Part II tail (W16-18,
nonlinear/robust MPC → adaptive → robust). Companion code is Python-complete for
the authored weeks, with one JAX exemplar (week01, parity-locked to the NumPy
reference) and the **Julia control lane now spanning weeks 11-15**
(ControlSystems.jl + JuMP/OSQP); the B1 backfill (Julia W12-13) is complete. The
capstone is undecided until the W19 gate.

## Verified Baseline (live, 2026-06-24)

Gates re-run for the W15 pass (the Julia line refreshes here; the Python/JAX
lines carry from 2026-06-11, unaffected by W15 — which added no Python tests,
only a Julia companion and a non-test figure script):

- `make check` — all gates passed (lint + status + full Astro build, incl. ch15).
- `make test-julia` — 213 passed (control lane weeks 11-15: week11 14 + week12 +
  week13 + week15; same literal pins as the Python suites). Green in CI.
- `make test-unit` / `make test-integration` — re-run green via the pre-commit /
  pre-push hooks this pass.
- ch15 reviewed by all five subagents (prose-pedagogy, chapter-auditor,
  claim-skeptic, companion-verifier, citation-link-auditor); findings addressed.
- `make test` (full suite, python + jax) — 101 passed (2026-06-11, unchanged).
- `experiments/jax/week01` — 9 passed (parity < 1e-9 vs NumPy, x64; 2026-06-11).
- `make script-test` — 31 passed (2026-06-11).
- `make sync-to-kb-dry-run` — clean (no arXiv rows pending; 2026-06-11).

Previous baselines are superseded in place; history lives in `audits/`.

## Tracks

- **Track 1 — chapter spine**: W1-15 authored; next is ch16 (nonlinear / robust
  MPC), continuing Julia-first per the Track 2 language table.
- **Track 2 — companion backfill**: B1 (Julia W12-13) **complete** (paired with
  W15); the Julia control lane now spans weeks 11-15. Next unit: B2 (JAX W7+W9),
  paired with W16-17. B5 stays deferred under the escape clause.
- **Track 3 — capstone**: GATE NOT REACHED. Decision due end of W19; inputs
  and consequence in `roadmap.md` §Capstone Gate; dependency matrix in
  `notes/curriculum_design.md` §2.

## Capstone Gate

Status: **undecided** (by design until W19). The four candidate options live in
`notes/project_ideas.md`; the selection records here and in the
`notes/curriculum_design.md` §6 decision log.

## Canonical References

- Current audit: [`audits/2026-06-11_roadmap_reality_audit.md`](../audits/2026-06-11_roadmap_reality_audit.md)
- Audit index + rotation protocol: [`audits/README.md`](../audits/README.md)
- Plan: [`roadmap.md`](../roadmap.md) · Design rationale: [`notes/curriculum_design.md`](../notes/curriculum_design.md)
- Deferred scope: [`docs/plans/active/DEFERRED_IDEAS.md`](plans/active/DEFERRED_IDEAS.md)
- Authoring contract: [`STYLE.md`](../STYLE.md) · Mechanical snapshot: [`STATUS.md`](STATUS.md)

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
