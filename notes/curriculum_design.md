# Curriculum Design Rationale

Why the 28 weeks are ordered as they are, which weeks feed which capstone, and
how the W19 gate re-weights Part III authoring. `roadmap.md` says **what**;
this file says **why** (the ssm-foundations `foundations_curriculum_design`
pattern, scaled to this repo). Hand-edited; decisions logged in §6.

## 1. The DP spine

The ordering follows one argument: dynamic programming is the meeting point of
RL and control, so the curriculum walks Bellman operators (W1-2) to their
sampling relaxations (W3-9), then restarts from the control side (W11-14) to
reach LQR — the exact point where Riccati, Bellman, and optimal feedback
coincide (W13) — then MPC as online approximate DP (W15-16), and only then the
convergence literature (W19+), which presumes both vocabularies. See
`roadmap.md` §Thesis; this file does not duplicate it.

## 2. Week → capstone dependency matrix

The four W27 capstone options (`notes/project_ideas.md`) against the weeks
they depend on. **core** = the capstone cannot run without this week's
companion; **support** = improves it. Prereq lines come from
`project_ideas.md`; support rows are judgment calls recorded here so the W19
gate argues from a fixed document, not memory.

| Week | O1 Gros-Zanon | O2 SSM world model | O3 Decision-aware | O4 Adaptive-vs-RL |
|---|---|---|---|---|
| W9 SAC/TD3 | core | support | support | core |
| W13 LQR/LQG | support | support | — | support |
| W15 Linear MPC | core | — | — | core |
| W16 NMPC | core | — | — | support |
| W17 Adaptive control | — | — | — | core |
| W20 Gros-Zanon | core | — | — | support |
| W21 MBRL | — | support | core | — |
| W22 World models / decision-aware | — | core | core | — |
| W23 TD-MPC / differentiable MPC | support | support | — | — |
| W24 SSM world models | — | core | — | — |

Gate tie-break input: the option whose **core** rows are healthiest (authored
chapter + tested companion) by the end of W19 wins ties. Hardware note: O2's
pixel variant is HARDWARE_BLOCKED until the 24 GB GPU; its state-based variant
is not.

## 3. Reading paths

- **Fast (Python-only)**: Track 1 in order, skipping Track 2 entirely —
  5-6 h/wk (`roadmap.md` §Execution Model).
- **Full (three-language)**: Track 1 + Track 2 units B1-B4 at their paired
  weeks — 7-10 h/wk.
- **Control-first**: readers with RL background can start at W11-18, then loop
  back to W1-10 before entering Part III; W13 and W19 are the two chapters
  that assume both vocabularies.

## 4. Language rationale per part

- **Julia owns W11-18**: ControlSystems.jl/JuMP are the native idiom for
  transfer functions, Riccati, and MPC-as-QP; solvers are CPU-bound, which
  fits the 64-core Threadripper. The week11 exemplar pins ControlSystems.jl to
  the python-control reference via shared literal constants.
- **JAX pays off at W21+**: Brax physics, PureJaxRL-style vectorized training,
  ensembles, and differentiable MPC need jit/vmap to fit the 8 GB GPU; W5/W7-9
  backfill (B2/B4) exists to build fluency before those weeks, not for its own
  sake.
- **Python is the lingua franca**: every deterministic object has a Python
  reference implementation, and cross-language tests pin against it
  (STYLE.md §8 bar: < 1e-9 at float64 for deterministic objects).

## 5. Pilot-driven authoring (ssm-foundations import)

After the W19 gate, W20-26 chapters are authored with the chosen capstone as
the primary use case: its **core** weeks get full three-language companion
depth and figures; its "—" weeks keep the Python minimum. The three unchosen
options move to `docs/plans/active/DEFERRED_IDEAS.md` with their §2 matrix
rows preserved. Pilot-driven authoring is a feature, not a constraint — the
curriculum should be informed by what the capstone actually needs.

## 6. Decision log

| Date | Decision | Alternatives rejected | Where reflected |
|---|---|---|---|
| 2026-06-11 | Three-track execution model adopted (spine / backfill / gated capstone) | single-track linear plan; full-parallel three-language authoring | `roadmap.md` §Execution Model |
| 2026-06-11 | Exemplar-first backfill: JAX week01 + Julia week11 set the pattern; B1-B5 scheduled | backfilling all of W1-14 before resuming the spine | `roadmap.md` Track 2; `experiments/{jax,julia}/` |
| 2026-06-11 | Capstone selection deferred to a hard W19 gate | committing to a capstone today | `roadmap.md` §Capstone Gate |
| 2026-06-11 | W15 D1: Julia backfill B1 (W12-13) first, then ch15, so the MPC companion imports a tested Julia `dare_gain` | ch15 first (duplicated Riccati code); one interleaved pass | `docs/plans/archive/2026-06-11_w15_mpc_fundamentals.md` |
| 2026-06-11 | W15 D2: full terminal-ingredient stability theorem (MPC value function as Lyapunov function — the DP bridge made rigorous) | statement plus sketch | ch15 Theorems 15.1-15.2 |
| 2026-06-11 | W15 D3/D4: Julia-only companion (JuMP + OSQP) on the discrete double integrator, parity via the week13 literals | a thin Python QP mirror; a cart-pole linearization | `experiments/julia/week15/` |
| 2026-06-11 | W15 D5: two-rail parity bar — analytic KKT solve < 1e-9, OSQP ~1e-6 with polish; never claim 1e-9 from ADMM | one 1e-9 bar for both rails | `experiments/julia/week15/runtests.jl`; STYLE §8 |
| 2026-06-11 | W15 R3: minimal `provenance:` (`ai_tools` + `citation_backstop`) is the template for ch16 on | carrying `audit_history` in every chapter | STYLE §1 (written in 2026-12-05) |
| 2026-12-05 | E-E Zermelo elective (ch29) taken out of deferral; authored on the local branch `feat/ch29-zermelo`, graded but not merged; its placement is re-scope decision D5 | leaving it deferred | `audits/2026-12-05_stall_reality_audit.md` §Chapter grades |
| 2026-12-05 | Stall audit scope (owner Q&A): fold ch29 into the audit; fix quick items, then infrastructure; re-plan the remaining scope option by option before `roadmap.md` changes | audit only; re-scope by fiat | `docs/plans/active/2026-12-05_reality_audit_and_rescope.md` |
| (W19) | Capstone = O_ | … | here, `docs/CURRENT_STATUS.md`, DEFERRED_IDEAS |
