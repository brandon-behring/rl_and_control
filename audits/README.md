# Audits

Periodic self-audits of the repo (roadmap ↔ dossiers ↔ evidence matrix ↔ paper
index consistency, chapter truthfulness, build/tooling health, source freshness).
Patterned on `post_transformers/audits/`.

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

## When to audit

- Before a release/deploy milestone.
- After a batch of chapters lands (drift accumulates fastest in authoring conventions).
- Quarterly, aligned with the `notes/watchlist.md` refresh.

*(No audits yet — the first one is written once Week 1+ content exists.)*
