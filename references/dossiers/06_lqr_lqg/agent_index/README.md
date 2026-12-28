# LQR / LQG Control — Research Synthesis

<!-- AGENT-INDEX: this folder is a self-contained reference for linear quadratic regulator (LQR) and linear quadratic Gaussian (LQG) control. Read this README first. -->

**Purpose:** Curated primary-source synthesis of LQR and LQG — closed-form
DP solutions for linear-Gaussian dynamics with quadratic cost, the Kalman
filter, the algebraic Riccati equation, and the modern reframing of LQR
as a benchmark for reinforcement learning. Designed for dual consumption
— humans (reading directly) and future LLM agents (grounding reasoning
in this literature).
**Primary intended consumer:** future LLM agents working on continuous-
control RL, system identification, or sample-complexity arguments who
need detailed context on the LQR/LQG canon and its modern reframing.
Secondary consumers: humans reading the material directly.
**Self-containedness guarantee:** this folder has no hard dependence on
sibling files outside itself. Move it elsewhere and it still works.
**Scope:** 1960 (Kalman) through 2022 (Tsiamis et al. COLT). 16 entries
across 4 topic files.
**Coverage:** 16 entries (4 foundation, 2 algorithm, 6 rl_benchmark, 4
pedagogy); structured 5-bullet entries (Source / Code / Mechanism /
Result / Status).
**Last updated:** 2026-12-24.

## ⚠️ Scope boundary

This dossier covers the **closed-form, model-known** LQR/LQG family
plus the **sample-complexity / learning-to-control** literature that uses
LQR as a benchmark. It does not cover:

- **Nonlinear optimal control** — Pontryagin maximum principle for
  general nonlinear systems, indirect methods. See nonlinear MPC
  dossier (`../05_nonlinear_mpc/`).
- **Model predictive control (MPC)** — receding-horizon constrained
  optimization. Covered in `../04_linear_mpc/` and `../05_nonlinear_mpc/`.
  LQR is the unconstrained, infinite-horizon limit of linear MPC; MPC
  literature lives elsewhere.
- **Adaptive control / self-tuning regulators** — Åström-Wittenmark
  adaptive control and certainty-equivalence adaptive LQ. See
  `../10_adaptive_control/`. Recht/Dean's sample-complexity papers sit
  here (sub-area A4) because they are about *learning* LQR from data;
  classical adaptive-control theory is methodologically distinct.
- **H-infinity / robust control** — minimax disturbance attenuation
  rather than expected-quadratic cost.
- **Game-theoretic LQ** — Isaacs / Basar-Olsder differential games.
- **Tabular MDPs** — finite-state exact DP. See `../01_tabular_dp/`.

**Cross-vol overlap convention:** when an entry is methodologically
relevant to multiple dossiers (e.g., system level synthesis touches both
LQR and adaptive control), it is placed where its claim_family
dominates. Anderson-Doyle-Low-Matni "System Level Synthesis" is here
under `algorithm` (Riccati / synthesis) rather than in adaptive control,
because the parameterization is the load-bearing contribution.

## How this is organized

Sub-section anchors use a per-file letter prefix (`## A1.` in file 01,
`## B1.` in file 02, etc.). Lookup recipes in this README reference these
anchors.

| File | Topic | When to read |
|---|---|---|
| `01_foundations_classical_lqr_lqg.md` | Kalman's 1960-61 LQR + Kalman filter + LQG / separation principle and Doyle's margin result (anchors A1.-A4.) | Start here for the foundational papers and the LQR/LQG formalism |
| `02_riccati_algorithms.md` | Numerical ARE solvers + system level synthesis (anchors B1./B2.) | When you need an ARE solver reference or modern synthesis framework |
| `03_lqr_rl_benchmark.md` | LQR with unknown dynamics: Recht / Dean / Fazel / Tsiamis (anchors C1./C2./C3./C4.) | When learning-to-control LQR with sample-complexity / policy-gradient guarantees |
| `04_textbook_canon.md` | Kwakernaak, Anderson-Moore, Lewis-Vrabie-Syrmos, Bertsekas (anchors D1./D2.) | When you want a textbook pointer for self-study or curriculum |

## Lookup recipes

Routes by question type. Each points to a specific file and section anchor.

- **"What's the original LQR paper?"** → `01_foundations_classical_lqr_lqg.md` § A1 (Kalman 1960, *Contributions to the Theory of Optimal Control*).
- **"What's the original Kalman filter paper?"** → `01_foundations_classical_lqr_lqg.md` § A2 (Kalman 1960, *A New Approach to Linear Filtering and Prediction Problems*).
- **"Where is the separation principle stated?"** → `01_foundations_classical_lqr_lqg.md` § A3 (Athans 1971 review).
- **"How is the continuous-time Kalman filter derived?"** → `01_foundations_classical_lqr_lqg.md` § A2 (Kalman & Bucy 1961).
- **"What algorithm does Matlab `care` / `dare` use?"** → `02_riccati_algorithms.md` § B1 (Laub 1979 Schur method).
- **"What is system level synthesis (SLS)?"** → `02_riccati_algorithms.md` § B2 (Anderson, Doyle, Low & Matni 2019).
- **"What's the canonical RL-on-LQR survey?"** → `03_lqr_rl_benchmark.md` § C1 (Recht 2019).
- **"Where is a sample-complexity bound for learning LQR?"** → `03_lqr_rl_benchmark.md` § C2 (Dean et al. 2020).
- **"Does certainty equivalence work for LQR?"** → `03_lqr_rl_benchmark.md` § C2 (Mania, Tu & Recht 2019 — yes, fast rate).
- **"Does policy gradient converge on LQR despite non-convex K-parameterization?"** → `03_lqr_rl_benchmark.md` § C3 (Fazel et al. 2018 — yes, gradient domination).
- **"How fast does LSTD policy evaluation converge on LQR?"** → `03_lqr_rl_benchmark.md` § C3 (Tu & Recht 2018).
- **"When is learning LQR provably hard?"** → `03_lqr_rl_benchmark.md` § C4 (Tsiamis et al. 2022 — exponential lower bounds).
- **"What textbook should I read for LQG/LTR?"** → `04_textbook_canon.md` § D1 (Anderson & Moore 2007).
- **"What's the curriculum's Part-II optimal-control textbook?"** → `04_textbook_canon.md` § D2 (Lewis, Vrabie & Syrmos 2012).
- **"How does Bertsekas frame LQR within DP?"** → `04_textbook_canon.md` § D2 (Bertsekas 2017, Vol. I).
- **"What's the classical pre-1990 LQR/LQG reference?"** → `04_textbook_canon.md` § D1 (Kwakernaak & Sivan 1972).

## Glossary

Canonical term + aliases + one-line definition.

- **LQR** (Linear Quadratic Regulator): exact-DP feedback controller
  u = -Kx for linear dynamics x' = Ax + Bu under quadratic cost
  x'Qx + u'Ru; K = R⁻¹B'P with P solving an algebraic Riccati equation.
- **LQG** (Linear Quadratic Gaussian): output-feedback variant; combine
  the Kalman filter (state estimator) with the LQR (controller). Optimal
  by the separation principle.
- **Kalman filter**: recursive minimum-mean-square-error state estimator
  for linear-Gaussian systems; the dual of LQR. Discrete-time form due
  to Kalman 1960, continuous-time to Kalman & Bucy 1961.
- **ARE** (Algebraic Riccati Equation): the matrix equation
  A'P + PA - PBR⁻¹B'P + Q = 0 (continuous-time) whose stabilizing
  solution gives the LQR gain. Discrete-time analog: DARE.
- **Separation principle**: for LQG, the optimal output-feedback
  controller factorizes into independent design of the LQR gain and the
  Kalman filter. Each can be designed in isolation.
- **Hamiltonian matrix**: 2n×2n matrix whose stable invariant subspace
  encodes the LQR Riccati solution; the structure exploited by Laub's
  1979 Schur method.
- **SLS** (System Level Synthesis): controller parameterization that
  designs the closed-loop response rather than the controller; underlies
  the robust LQR in Dean et al. 2020.
- **Coarse-ID control**: the model-then-design template of Dean et al.
  — system identification followed by robust LQR via SLS. Yields an
  end-to-end finite-sample LQR suboptimality bound.
- **Certainty equivalence**: plug an LSE-fit model into LQR as if it
  were the true system. Suboptimality scales as (parameter error)².
- **Gradient domination**: the LQR cost J(K) satisfies
  J(K) - J(K*) ≤ c‖∇J(K)‖² for every stabilizing K, if the covariance of the
  initial state has full rank; this Polyak-Łojasiewicz-
  type condition is what makes policy gradient globally convergent on
  LQR despite the non-convex K-parameterization (Fazel et al. 2018).

## Verification & limits

- Citations resolved as of 2026-05-17.
- The current status of each entry is the `status:` field of `../bib_ledger.yml`; `/dossier-audit` upgrades an entry to `verified` after confirmation against the primary source.
- Two entries (`kalman1961control`, `kwakernaak1972linear`) link to
  archive scans rather than DOIs; flag for human-eye verification.
- The RL-benchmark sub-literature is fast-moving; 2023-2026 papers
  beyond Tsiamis et al. (COLT 2022) are out of this snapshot and should
  be checked against arXiv / proceedings if currency matters.

**Independent audit, round 1 (2026-05-17):** A complementary-scope review pass focused on primary-source URLs + venue accuracy. Prior rounds covered none. Findings: 0 dropped, 0 corrected, 0 hard flags (2 cosmetic notes only). 16/16 entries verified or SPOT-CHECK PASSED via DOI redirect resolution. Cosmetic notes: Kalman 1960 ASME DOI follow-redirects to the fluids-engineering subcollection (ASME site restructuring, not citation error); Anderson & Moore Dover product page doesn't display year, year is standard catalog knowledge. Recommendation: clean — stop here. Suggested next focus: claim accuracy vs paper abstracts.

**Independent audit, round 2 (2026-05-17):** Mechanism-completeness pass via meta-audit. Prior rounds: R1 (URLs + venue accuracy). Findings on Topic 06: 0 dropped, 0 corrected, 1 flagged → APPLIED. Sampled entries (Dean et al. coarse-ID, Fazel et al. PG-for-LQR). FLAG applied inline: Fazel "linear rate" claim in Result moved to body-level marker `(unverified body claim)`; abstract states only "polynomial in relevant problem-dependent quantities." PL-condition mechanism unchanged. Recommendation: clean — stop here.

## Attribution

Synthesized from a research dossier maintained by the research_toolkit
(`~/Claude/research_toolkit/`). URLs link to primary sources (arXiv,
DOIs, publisher pages). No local file paths are referenced.
