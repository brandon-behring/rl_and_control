# Linear MPC — Datasets & Solver Benchmarks

<!-- AGENT-INDEX: this folder is a self-contained reference for QP-solver benchmarks and control environment suites used in linear MPC research. Read this README first. -->

**Purpose:** index the benchmark instance collections relevant to linear
MPC + QP solver work.
**Coverage:** 2 entries (Maros-Meszaros QP repository + Controlgym).
**Last updated:** 2026-05-17.

## ⚠️ Scope boundary — why sparse

Linear MPC is an algorithm + solver topic. Inputs are system models
(A, B matrices, cost matrices, constraint polytopes) — not "datasets"
in the ML sense. The entries here are **solver benchmark sets** and
**control environment suites** that supply standardized instances for
comparing QP solver performance and adaptive / robust MPC algorithms.
**No traditional ML dataset is canonical for this domain.**

For paper synthesis, see [`../agent_index/`](../agent_index/) and
[`../dossier/`](../dossier/).

## How this is organized

| File | Topic | When to read |
|---|---|---|
| `01_solver_benchmarks.md` | Maros-Meszaros QP repository + Controlgym (anchor A1.) | Read for "what QP test set do solver papers use?" |

## Lookup recipes

- **"Canonical QP test set for OSQP/qpOASES benchmarking?"** → `01_solver_benchmarks.md` § A1 (Maros-Meszaros).
- **"Linear control envs for adaptive / robust comparison?"** → `01_solver_benchmarks.md` § A1 (Controlgym).
- **"Where does OSQP report timing vs other solvers?"** → typically in the paper's experiments section; benchmark instances drawn from Maros-Meszaros + custom MPC-shaped problems.

## Glossary

- **Maros-Meszaros QP repository**: convex QP test problem set from CUTEr; canonical solver benchmark. Maros & Meszaros (1999, OMS).
- **Controlgym**: 36 linear industrial control environments for RL / control benchmarking. Zhang et al. (2024, L4DC).

## Verification & limits

- Citations resolved as of 2026-05-17. Both entries `unverified`.
- CUTEr's hosting has changed several times; the URL may need refreshing on next audit.

**Independent audit, round 3 (2026-05-17) — dataset side:** License + access-stability pass. Findings on Topic 04: 0 dropped, 0 corrected, 1 flagged, 1 passed. Maros-Meszaros QP test set URL `www.cuter.rl.ac.uk/Problems/marmes.shtml` timed out during HEAD — the CUTEr URL is known to have intermittent availability; recommend adding OSQP's mirrored copy `github.com/osqp/maros_meszaros_data` (404 by 2026-12-05; use `github.com/qpsolvers/maros_meszaros_qpbenchmark`) as fallback. Controlgym MIT license verified clean. Recommendation: re-run after Maros-Meszaros fallback URL added.

## Attribution

Catalog assembled from a research dossier maintained by the
research_toolkit.
