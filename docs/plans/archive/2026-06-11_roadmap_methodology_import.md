# Plan: Roadmap Refinement + Methodology Import (dml + ssm)

**Date**: 2026-06-11
**Status**: COMPLETE 2026-06-11 — executed (8 commits incl. the CI setuptools
fix), pushed, all workflows green, secrets set, first deploy live, custom
domain `rl-and-control-guide.brandon-behring.dev` attached and serving.
**Source plan**: approved Claude Code plan (`~/.claude/plans/review-everything-in-this-eager-phoenix.md`)

## Problem

Repo review (three parallel exploration passes over this repo, `double_ml_time_series`,
and `ssm-foundations`/`post_transformers`) found:

1. **roadmap.md stale where it meets reality** — "do not start Astro scaffolding" while
   14 chapters are live; LaTeX paths listed as current; JAX/Julia companions promised
   but `experiments/jax/` and `experiments/julia/` are empty.
2. **No canonical narrative status or audit discipline** — `audits/` has a protocol but
   zero audits; doc contradictions accumulate (Luo/HIL-SERL both "still needed" and `[in-kb]`).
3. **Code-quality infra lags the guide gate** — pytest markers declared but unused, no
   Python lint in pre-commit, no code CI job, deploy dormant.

## User decisions (binding)

- **Full three-language commit**: Python + JAX + Julia stay; backfill scheduled as
  Track 2 units B1–B5; two exemplars built now.
- **Full methodology import**: dml 4-tier test taxonomy + collection-time enforcement,
  CURRENT_STATUS/DEFERRED_IDEAS/audit patterns; ssm testing bar + claim-skeptic agent.
- **Activate deploy**: Cloudflare Workers via `deploy-workflows@v1`, pre-release banner.
- **Capstone decision gate at W19**: pilot-driven authoring for W20–26.

## Decisions Made

| ID | Decision | Alternatives rejected | Rationale |
|----|----------|----------------------|-----------|
| D1 | Julia exemplar = week11; JAX exemplar = week01 | Julia week01 (tabular DP) | Exemplar must set the pattern for Julia's actual lane (ControlSystems.jl ↔ python-control parity, shared env, precompile/CI caching). A stdlib-only week01 would set a misleadingly easy pattern. JAX week01 already demonstrates cross-language DP parity. |
| D2 | One shared `experiments/julia/Project.toml` + committed Manifest.toml | ssm's per-chapter Project.toml | ControlSystems/JuMP precompile is minutes; per-week Manifests re-precompile ×28. companion-verifier agent already documents `julia --project=experiments/julia`. |
| D3 | Root pyproject single env; split `jax` (CPU) / `jax-cuda` (local) extras | separate experiments/_shared pyproject | CI needs CPU jax; current extra hardwires `jax[cuda12]`+brax. One env keeps imports simple. |
| D4 | black for format, ruff for lint | ruff-format | User-global standard mandates Black 100-char; pyproject already configured. |
| D5 | Rename site → `rl-and-control-guide.brandon-behring.dev` | keep `rl-and-control.` | brandon-behring.dev subdomain convention: mixed code+book repo → `-guide` suffix (post_transformers precedent). Nothing live yet; 3-line edit now vs broken links later. |
| D6 | Tiers tier1–4 adapted to RL/control; `slow`→`tier3`; `gpu`/`jax` kept as facets; `julia` marker dropped | keep `slow` alongside tiers | One taxonomy, collection-time enforced (`--strict-markers` + conftest UsageError). Julia tests aren't pytest. |
| D7 | Keep `experiments/{python,jax,julia}/weekNN/` and top-level `audits/` | ssm `companions/chXX/`, dml `docs/audits/` | companion-verifier, Makefile, CLAUDE.md already key on `experiments/`; audit rotation protocol already lives at `audits/`. |

## Tier taxonomy (D6)

| Tier | Definition | Budget |
|------|-----------|--------|
| tier1 | Pure logic/shapes/analytic identities; no rollouts, no training | <100ms |
| tier2 | Deterministic small-env convergence, seeded | <60s |
| tier3 | Stochastic training to measured bar, fixed seeds | <5min |
| tier4 | Replication/benchmark, multi-seed stats | <30min |

Parity bars (ssm import): self-framework exact `<1e-12`; cross-framework `<1e-9` at
float64 (JAX must enable x64).

## Phases

0. Mirror plan (this file) + baseline gates (`make check/test/script-test/sync-to-kb-dry-run`, durations run).
1. First claim-vs-artifact audit `audits/2026-06-11_roadmap_reality_audit.md` (F1–F9) + audits/README update + status/kb sync.
2. Test methodology core: pyproject (markers/extras/ruff-lint/pytest-timeout), `experiments/conftest.py` (tier enforcement, timeouts, gpu auto-skip, path-filtered), marker retrofit on 13 test files, Makefile targets, pre-commit (gitleaks, ruff, black, tier1 pre-commit, tier1|2 pre-push, large-commit-warning).
3. Exemplars: JAX week01 (`dp_jax.py` + parity tests) and Julia week11 (`state_space.jl` + runtests pinning the same constants as `test_state_space.py`).
4. CI: `.github/workflows/tests.yml` (lint→tier1→tier2 + julia) + `nightly.yml` (daily tier1|2|3, weekly full).
5. Deploy: D5 rename, PreReleaseBanner ×14 chapters, deploy.yml → `deploy-workflows@v1` reusable. Cloudflare secrets/domain attach = manual follow-up.
6. Roadmap restructure (Plan vs Reality, Three Tracks B1–B5, Capstone Gate W19, contract/publishing rewrites) + `docs/CURRENT_STATUS.md` + `docs/plans/active/DEFERRED_IDEAS.md` + `notes/curriculum_design.md` + CLAUDE.md/README/STYLE.md edits + `.claude/agents/claim-skeptic.md`.
7. Close: flip audit dispositions, final gates, commit sequence ①–⑦, move this plan to implemented.

## Out of scope (→ DEFERRED_IDEAS / Track 2)

Backfill B1–B5 beyond the two exemplars; tier4 SB3-replication tests; coverage gate;
PR previews; W15–28 chapter authoring; Cloudflare dashboard steps.
