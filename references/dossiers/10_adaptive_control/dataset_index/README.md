# Adaptive Control — Datasets & Benchmark Substrates

<!-- AGENT-INDEX: this folder is a self-contained reference for adaptive-control benchmark substrates. Read this README first. -->

**Purpose:** index the one standardized linear benchmark suite relevant
to adaptive control method comparisons.
**Coverage:** 1 entry (Controlgym).
**Last updated:** 2026-05-17.

## ⚠️ Scope boundary — why deeply sparse

Adaptive control is applied to specific plants — there is **no canonical
public dataset** for it analogous to ImageNet. Empirical work typically
simulates a known nominal plant with parameter uncertainty (textbook
reference systems like aircraft pitch dynamics, wing rock, Van der Pol
oscillator). The single entry below is Controlgym, providing 36 linear
plants usable for adaptive-vs-robust comparison.

For paper synthesis, see [`../agent_index/`](../agent_index/) and
[`../dossier/`](../dossier/).

## How this is organized

| File | Topic | When to read |
|---|---|---|
| `01_benchmark_suite.md` | Controlgym (anchor A1.) | Read for "what standardized linear plant should I evaluate my MRAC / L1 / STR controller on?" |

## Lookup recipes

- **"Linear plant suite for adaptive-vs-robust controller comparison?"** → `01_benchmark_suite.md` § A1 (Controlgym).
- **"Where do I find canonical wing-rock / aircraft-pitch test cases?"** → Not in this catalog; textbook references in Ioannou & Sun (1996) and Narendra & Annaswamy (1989). Cited in `../agent_index/` synthesis entries.

## Glossary

- **MRAC**: Model Reference Adaptive Control.
- **STR**: Self-Tuning Regulator (Åström & Wittenmark 1973).
- **L1 adaptive control**: Cao & Hovakimyan (2006-2008) — adaptive control with predictable transient.
- **Controlgym**: 36 linear industrial control environments for benchmarking. Zhang et al. (2024).

## Verification & limits

- Citations resolved as of 2026-05-17. Entry `unverified`.

**Independent audit, round 3 (2026-05-17) — dataset side:** License + access-stability pass. Findings on Topic 10: 0 dropped, 0 corrected, 0 flagged, 1 passed. Controlgym MIT license verified clean. Recommendation: clean — stop here.

## Attribution

Catalog assembled from a research dossier maintained by the
research_toolkit.
