# Current Status — rl_and_control

Canonical *narrative* status; hand-edited (dml `CURRENT_STATUS.md` pattern).
Mechanical metrics — the per-chapter table, rollups, companion counts — live in
[STATUS.md](STATUS.md) (auto-generated, 14-day staleness gate) and are
deliberately **not** repeated here: if a number appears in STATUS.md, link it,
don't copy it.

**Last updated**: 2026-06-11

## Status

Part I and the first four control weeks are authored and public: chapters W1-14
(see the [STATUS.md](STATUS.md) rollup) deployed 2026-06-11 to
`rl-and-control-guide.brandon-behring.dev` behind a pre-release banner. The
active spine is the Part II tail (W15-18, MPC → adaptive → robust). Companion
code is Python-complete for the authored weeks, with one JAX exemplar (week01,
parity-locked to the NumPy reference) and one Julia exemplar (week11,
ControlSystems.jl) anchoring the Track 2 backfill. The capstone is undecided
until the W19 gate.

## Verified Baseline (live, 2026-06-11)

Gates re-run this pass (what the auto-snapshot cannot capture):

- `make check` — all gates passed (lint + status + full Astro build).
- `make test` (full suite, python + jax, all tiers) — 101 passed, 7:22.
- `make test-unit` (tier1) — 66 passed, 26 deselected, ~4 s.
- `make test-integration` (tier1+2) — 88 passed, 4 deselected, ~93 s.
- `experiments/jax/week01` — 9 passed (parity < 1e-9 vs NumPy, x64).
- `make test-julia` — 14 passed (week11, same literal pins as the Python suite).
- `make script-test` — 31 passed (after the F10 interpreter fix).
- `.venv/bin/pre-commit run --all-files` — all hooks passed.
- `make sync-to-kb-dry-run` — clean (no arXiv rows pending).

Previous baselines are superseded in place; history lives in `audits/`.

## Tracks

- **Track 1 — chapter spine**: next is ch15 (MPC fundamentals), authored
  Julia-first per the Track 2 language table.
- **Track 2 — companion backfill**: exemplars landed (JAX week01, Julia
  week11). Next unit: B1 (Julia W12-13), paired with W15. B5 stays deferred
  under the escape clause.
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
