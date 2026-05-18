# Nonlinear MPC — Datasets & Toolbox Example Libraries

<!-- AGENT-INDEX: this folder is a self-contained reference for NMPC toolbox example libraries — the closest analogue to "datasets" for nonlinear MPC research. Read this README first. -->

**Purpose:** index the toolbox example libraries that ship standardized
optimal-control problem (OCP) instances used in NMPC method
comparisons.
**Coverage:** 3 entries (do-mpc + acados + CasADi example collections).
**Last updated:** 2026-05-17.

## ⚠️ Scope boundary — why sparse

Nonlinear MPC inputs are system models + cost / constraint functions —
not "datasets" in the ML sense. The entries here are **toolbox example
libraries** — collections of canonical OCP instances (CSTR, pendulum,
race car, etc.) that NMPC methodology papers reuse for fair comparison.
**No traditional ML dataset is canonical for this domain.**

For paper synthesis, see [`../agent_index/`](../agent_index/) and
[`../dossier/`](../dossier/).

## How this is organized

| File | Topic | When to read |
|---|---|---|
| `01_toolbox_examples.md` | do-mpc + acados + CasADi example libraries (anchor A1.) | Read for "what canonical OCP should I test my NMPC algorithm on?" |

## Lookup recipes

- **"Process-control benchmarks (CSTR, batch reactor)?"** → `01_toolbox_examples.md` § A1 (do-mpc examples).
- **"Embedded-MPC example problems (race car, pendulum)?"** → `01_toolbox_examples.md` § A1 (acados examples).
- **"Symbolic-modeling example collection?"** → `01_toolbox_examples.md` § A1 (CasADi examples).
- **"Which toolbox is most idiomatic for stochastic / robust NMPC?"** → § A1 (do-mpc — designed for these explicitly).

## Glossary

- **OCP** (Optimal Control Problem): the mathematical formulation NMPC solves at each control step. Discretized into an NLP.
- **NLP** (Nonlinear Program): the discrete-time optimization solved by IPOPT / SQP backends.
- **do-mpc**: Python NMPC toolbox built on CasADi; ships process-control examples. Fiedler et al. (2023).
- **acados**: C/Python embedded OCP solver; ships robotics / vehicle-control examples. Verschueren et al. (2022).
- **CasADi**: symbolic optimization framework underlying both do-mpc and acados. Andersson et al. (2019).

## Verification & limits

- Citations resolved as of 2026-05-17. All entries `unverified`.

**Independent audit, round 3 (2026-05-17) — dataset side:** License + access-stability pass. Findings on Topic 05: 0 dropped, 0 corrected, 0 flagged, 3 passed. All three toolboxes verified: do-mpc (LGPL-3.0, active v5.1.1 Oct 2025), acados (BSD-2-Clause, active v0.5.4 May 2026), CasADi (LGPL-3.0, active v3.7.2 Sep 2025). Recommendation: clean — stop here.

## Attribution

Catalog assembled from a research dossier maintained by the
research_toolkit.
