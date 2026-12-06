# Audits

Periodic self-audits of the repo (roadmap ↔ dossiers ↔ evidence matrix ↔ paper
index consistency, chapter truthfulness, build/tooling health, source freshness).
Patterned on `post_transformers/audits/`.

## Current canonical audit

**[`2026-12-05_stall_reality_audit.md`](2026-12-05_stall_reality_audit.md)** —
the whole repo after the W15 stall (164 days idle): gates, ch01-15, companions,
CI, the live site, docs/references drift, and the ch29 elective; F1–F29.

This audit is the current truth source: older claims in `roadmap.md`, `CLAUDE.md`,
or `notes/` are not current status unless this audit or `docs/CURRENT_STATUS.md`
revalidates them.

## Rotation protocol

- **One canonical audit** lives at the top of `audits/` (most recent dated file).
- **Naming:** `YYYY-MM-DD_<short-scope>.md` (e.g. `2026-07-01_repo_health.md`).
- **Findings format:** F-numbered (`F1`, `F2`, …), each with severity
  (High/Important/Moderate), a `file:line` evidence trail, and a Track:
  **A** (quick, ≤1 session) · **B** (substantive → GitHub issue) · **C** (structural debt).
- **Status vocabulary** per finding: `[open]` → `[tracked]` → `[fixed]` / `[withdrawn]`.
- **When superseded:** `git mv` the prior canonical audit into `archive/` and add a
  one-line entry to `archive/ARCHIVE_INDEX.md` noting what in it remains *durable*
  vs *stale*.

## Method

Prefer command output + primary sources over documentation claims. Every finding
cites concrete evidence (a `make check` failure, a `file:line`, a dead URL). Do
not invent findings to seem thorough.

**Live gate table.** Every audit opens with a gate table — command, claimed value,
observed value, verdict — where every command is re-run in that audit pass, never
copied from a previous audit or from docs.

## When to audit

- Before a release/deploy milestone.
- After a batch of chapters lands (drift accumulates fastest in authoring conventions).
- Quarterly, aligned with the `notes/watchlist.md` refresh.

