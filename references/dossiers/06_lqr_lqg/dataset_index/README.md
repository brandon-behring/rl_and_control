# LQR / LQG — Datasets & Linear Control Benchmark Suites

<!-- AGENT-INDEX: this folder is a self-contained reference for LQR/LQG benchmark substrates. Read this README first. -->

**Purpose:** index the linear-system benchmark suite relevant to LQR /
LQG / sample-complexity-of-LQR research.
**Coverage:** 1 entry (Controlgym).
**Last updated:** 2026-05-17.

## ⚠️ Scope boundary — why deeply sparse

LQR is **closed-form on known linear-Gaussian systems**. There's no
"dataset" to learn from in the classical setting; the algorithm
*derives* the optimal controller from (A, B, Q, R) via the Riccati
equation. Recent sample-complexity work (Recht 2019, Dean et al. 2020,
Fazel et al. 2018) needs *known* nominal systems to evaluate against,
typically chosen ad-hoc per paper. The Controlgym suite below
(Zhang et al. 2024) is the closest thing to a standardized public
testbed.

For paper synthesis, see [`../agent_index/`](../agent_index/) and
[`../dossier/`](../dossier/).

## How this is organized

| File | Topic | When to read |
|---|---|---|
| `01_benchmark_suite.md` | Controlgym (anchor A1.) | Read for "what standardized linear plant should I evaluate my LQR estimator on?" |

## Lookup recipes

- **"Standardized linear control plants for sample-complexity LQR work?"** → `01_benchmark_suite.md` § A1 (Controlgym).

## Glossary

- **LQR**: Linear Quadratic Regulator. Closed-form optimal control on linear-Gaussian dynamics with quadratic cost. Kalman (1961).
- **LQG**: Linear Quadratic Gaussian. LQR + Kalman filter via the separation principle.
- **Riccati equation**: the algebraic / differential equation whose solution gives the optimal LQR gain.
- **Controlgym**: 36 linear industrial control environments for benchmarking. Zhang et al. (2024).

## Verification & limits

- Citations resolved as of 2026-05-17. Entry `unverified`.

**Independent audit, round 3 (2026-05-17) — dataset side:** License + access-stability pass. Findings on Topic 06: 0 dropped, 0 corrected, 0 flagged, 1 passed. Controlgym MIT license verified clean. Recommendation: clean — stop here.

## Attribution

Catalog assembled from a research dossier maintained by the
research_toolkit.
