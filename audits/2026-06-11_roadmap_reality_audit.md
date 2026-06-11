# 2026-06-11 — Roadmap Reality Audit

**Scope**: claims in `roadmap.md`, `CLAUDE.md`, `STYLE.md`, `references/paper_index.md`,
and `references/books_to_acquire.md` versus repo artifacts (chapters, companion code,
gates). First canonical audit under the `audits/README.md` rotation protocol; written
at the head of the 2026-06-11 roadmap-refinement + methodology-import pass (plan:
`docs/plans/active/2026-06-11_roadmap_methodology_import.md`), so most findings are
fixed in the same pass — dispositions below record where.

**Method**: every gate re-run live this pass (not copied from prior docs); every
finding cites `file:line` evidence captured before the fix landed.

## Gate table (live, 2026-06-11)

| Gate | Command | Claimed | Observed | Verdict |
|---|---|---|---|---|
| Content gate | `make check` | green (CI badge) | all gates passed | PASS |
| Python companions | `pytest experiments/python --durations=0 -q` | 13 test files, math-correctness suites | 92 passed (see Phase-0 log) | PASS |
| Script tests | `make script-test` | green | **FAIL — target calls system `python3` (no pytest)**; suite itself passes under `.venv/bin/python` (31 passed, 0.03s) | FAIL → F10 |
| Status freshness | `make status-check` | verified 2026-06-02 | regenerated this pass (`make status-snapshot`) | PASS |
| Chapter count | `ls guides/web/src/content/chapters/*.mdx \| wc -l` | 14 (STATUS.md rollup) | 14 (10 `foundations`, 4 `control`) | PASS |
| KB tag sync (arXiv) | `make sync-to-kb-dry-run` | tags current | "No rows at status [downloaded] with an arxiv ID. Nothing to do." | PASS |
| JAX/Julia reality | `ls experiments/jax experiments/julia` | roadmap promises both as first-class | both empty (`.gitkeep` only) | FAIL → F8 |
| part-enum validation | `make validate` on `part: control` chapters | STYLE.md says "only `foundations` validates today" | ch11–ch14 validate green via `guides/web/src/content.config.ts` enum extension | DOC STALE → F6 |

## Findings

| F# | Claim (evidence) | Artifact observed | Severity | Track | Disposition |
|---|---|---|---|---|---|
| F1 | `roadmap.md:65-71` "Astro **will become** the primary surface… **Do not start Astro scaffolding**" | `guides/web/` live with 14 CI-green chapters since ch01 | Important | A | `[fixed]` this pass (Publishing Direction rewritten) |
| F2 | `roadmap.md:77-78` repository contract lists `guides/chapters/weekNN.tex` as current, `guides/web/` as "Future" | LaTeX archived at `guides/chapters-latex-archive/`; `guides/web/` is the active surface | Important | A | `[fixed]` this pass (Repository Contract rewritten) |
| F3 | `roadmap.md:369` W14 Read: "Kellett/Braun … (clean primary, **to acquire**)" | Acquired 2026-06-02 and MinerU-ingested into research-kb (source `722218f5`, 2295 chunks) per `CLAUDE.md:126` | Moderate | A | `[fixed]` this pass (line fix) |
| F4 | `CLAUDE.md:125` "Luo 2025 (HIL-SERL) **still needed**" | `references/paper_index.md:82`: 2410.21845 HIL-SERL is `[in-kb]` | Moderate | A | `[fixed]` this pass (Known Issues prune) |
| F5 | `references/books_to_acquire.md:250` "MinerU re-ingest **backlogged #3**" (Slotine) and `:276` "KB ingestion **backlogged** (issue #3)" (Kellett-Braun) | `CLAUDE.md:126`: issue #3 **CLOSED** 2026-06-03 — Slotine re-extracted (820 eq-chunks), Kellett-Braun ingested | Moderate | A | `[fixed]` this pass (both lines) |
| F6 | `STYLE.md:44-47` + `STYLE.md:264-272` "only `foundations` validates today… resolve before Week 11" | Resolved in `guides/web/src/content.config.ts` (part enum extended with `control`/`convergence`); ch11–ch14 CI-green with `part: control` | Moderate | A | `[fixed]` this pass (STYLE.md §1/§13 updated) |
| F7 | `roadmap.md:49` fast track says "skip most `[JAX]`, `[JL]` … variants" | Those markers appear **nowhere** in the 28 per-week bodies (1 occurrence repo-wide: line 49 itself) | Moderate | A | `[fixed]` this pass (Three-Tracks section replaces the marker convention) |
| F8 | `CLAUDE.md:10-16` Three-Language table + roadmap per-week Extends promise JAX & Julia companions | `experiments/jax/`, `experiments/julia/` empty (`.gitkeep` only); 32 Python files are the only companions | High | B | `[tracked]` — Track 2 backfill units B1–B5 in `roadmap.md`; exemplars (JAX week01, Julia week11) land this pass |
| F9 | `references/paper_index.md` ~24 rows at `[downloaded]` — are tags stale? | Spot-check vs research-kb (Kaufmann 2023 absent from KB; remaining `[downloaded]` rows are all non-arXiv, which `scripts/sync_to_kb.py` cannot auto-ingest) | Low | A | `[withdrawn]` — tags are *accurate*: `[downloaded]` = PDF on disk, not in KB. Non-arXiv ingestion is manual by design; no contradiction. The only true tag contradiction was F4. |
| F10 | `Makefile:94` `script-test:` uses `python3 -m pytest` | System `python3` has no pytest → target errors; venv run passes 31/31 | Moderate | A | `[fixed]` this pass (target repointed to `.venv/bin/python`; same for `sync-to-kb*` / `graph-export` interpreters left as-is — they are stdlib-only and pass) |

## Resolved Known-Issues ledger (pruned from CLAUDE.md this pass)

Preserved verbatim before pruning, per the supersession rule:

> | W10 unblocked (preprints found) | All 5 robotics papers acquired: Lee/Miki/Radosavovic on arXiv, Kaufmann/Degrave Nature open-access. Luo 2025 (HIL-SERL) still needed. |

*(Correction: HIL-SERL was already `[in-kb]` — see F4.)*

> | W14 (nonlinear control) — DONE | Resolved 2026-06-02: both W14 texts acquired — **Kellett & Braun** (Princeton 2023, clean born-digital, ch14's primary cite) + **Sastry** (acquired but a **scan**, no text layer — human-read backup). `ch14-nonlinear-control` authored, CI-green. **Both W14 texts now MinerU-quality in research-kb (2026-06-03):** Slotine re-extracted (gaps 450→0, 820 eq-chunks) + **Kellett-Braun ingested** (source `722218f5`, 2295 chunks, 1539 eq-chunks, 0 gaps, embedded; ISS/Lyapunov search returns it with clean LaTeX). MinerU venv durably fixed — was never absent, only a dangling `bin/python` symlink from VS Code-snap churn, repointed to a non-snap CPython-3.12 (use `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` for 500+pp books on the 8 GB GPU). **Issue #3 CLOSED.** |

> | W19 (Bertsekas RL+OC) — owned | On disk: `bertsekas_rl_optimal_control_2019.pdf` (draft) + free *A Course in RL* 2025 + DP&OC Vol I + the IFAC-2024 paper, under research-kb fixtures. No purchase. W22 (World Models/Dreamer) needs no Bertsekas. |

## Disposition summary

- `[fixed]` this pass: F1, F2, F3, F4, F5, F6, F7, F10
- `[tracked]`: F8 (Track 2 backfill, `roadmap.md` Execution Model + `docs/plans/active/DEFERRED_IDEAS.md`)
- `[withdrawn]`: F9 (tags verified accurate)

## What to trust going forward

- `docs/CURRENT_STATUS.md` — canonical narrative status (created this pass).
- `docs/STATUS.md` — mechanical snapshot (auto-generated; never hand-edit).
- This audit — current canonical audit until superseded per `audits/README.md`.
