# W15 — MPC Fundamentals (ch15, Julia-first) + B1 backfill (Julia W12–13)

**Status**: COMPLETE 2026-06-24 (Phase A `d138f19`; Phase B `b638a57`; CI green)
**Track**: 1 (chapter spine) + 2 (backfill unit B1, paired with W15 per
`roadmap.md` §Execution Model)
**Owner docs**: `roadmap.md` §Week 15 · `docs/CURRENT_STATUS.md` §Tracks ·
playbook = `~/.claude/plans/what-is-the-full-jolly-rabbit.md` §Per-week authoring

---

## Decisions Made (2026-06-11, via option-by-option Q&A)

| # | Decision | Choice | Why / alternatives rejected |
|---|----------|--------|------------------------------|
| D1 | Execution order | **B1 first, then ch15** (two commits) | ch15's MPC companion imports a *tested* Julia `dare_gain`/Riccati base instead of inlining one; matches roadmap B1 rationale "MPC is authored Julia-first and needs the Julia control base". Rejected: ch15-first (duplicates Riccati code), one interleaved pass (review surface too large). |
| D2 | Stability-theory depth | **Full terminal-ingredient treatment** | The value-function-as-Lyapunov proof (terminal cost = DARE solution + control-invariant terminal set ⇒ V_N decreases along the closed loop) *is* the DP bridge made rigorous — ch01's Bellman operator meets ch14's Lyapunov certificate. W16 then adds only the nonlinear/economic deltas. Rejected: statement+sketch (defers the chapter's whole payoff). |
| D3 | Companion scope | **Julia-only (JuMP + OSQP), parity via shared literals** | Track 2 language table: Julia is the native lane W15–18; Python ended at W11–14 as parity reference. Cross-language parity comes free by pinning the SAME double-integrator literals as `experiments/python/week13/test_lqr.py` (`A=[[1,1],[0,1]]`, `B=[[0.5],[1]]`, `Q=I`, `R=[[1]]`) and asserting unconstrained-MPC-with-DARE-terminal-cost ≡ LQR. Rejected: thin Python QP mirror (unscheduled scope). |
| D4 | Plant | **Discrete double integrator** (not cart-pole linearization) | Same literals as the week13 Python suite ⇒ exact parity against already-tested numbers; analytic LQR identity available; cart-pole adds linearization noise with no pedagogical gain at W15. (Roadmap offers either; this resolves the "or".) |
| D5 | Parity bar mechanics | **Two-rail**: analytic KKT solve at <1e-9; OSQP at ~1e-6 with `polish=true` + tightened `eps_abs`/`eps_rel` | OSQP is first-order ADMM — 1e-9 is not honest for it. The equality-constrained (no-active-inequality) QP has a closed-form KKT solution via a direct linear solve: that rail carries the §8 <1e-9 bar; the OSQP rail pins solver-grade agreement and documents why its tolerance is looser. Never claim 1e-9 from an iterative solver. |

## Assumptions (verify live at implementation, not from memory)

- ControlSystems.jl v1 API surface for B1: `are(Discrete/Continuous, …)`,
  `lqr`, `ctrb`, `obsv`, `gram`/`grampd`, `lyap` (continuous, in
  LinearAlgebra stdlib) — confirm exact names/signatures in the REPL before
  writing; week11 needed an explicit `using ControlSystems: ss, dcgain, c2d, poles`.
- JuMP + OSQP.jl precompile cost on CI is absorbed by `julia-actions/cache@v2`
  keyed on the committed Manifest (first post-bump run is slow once).
- `scripts/generate-status.mjs` companion detection works with Julia
  `code_path:`/`tests_path:` frontmatter — check on ch15; ch11 pointed at the
  *Python* companion, so ch15 is the first Julia-pathed chapter.
- The week12 Python duality test uses `np.random.default_rng(0)` — cross-language
  RNG streams don't match; the Julia mirror replaces it with fixed literal
  matrices (documented deviation, same mathematical claim).

---

## Phase A — B1 backfill: `experiments/julia/week12/` + `week13/`

Pattern: the week11 exemplar (module-isolation `module Week12 … end` runtests,
shared `experiments/julia/Project.toml`, literal-constant parity vs the Python
suite, SciML 92-char formatting).

1. **`week12/structural.jl`** — name-for-name mirror of
   `experiments/python/week12/structural.py`: `is_hurwitz`, `is_schur`,
   `lyapunov_solve`, `is_positive_definite`, `controllability_matrix`,
   `observability_matrix`, `is_controllable`, `is_observable`,
   `controllability_gramian`, plus the example plants `damped_oscillator`,
   `uncontrollable_pair`, `unobservable_pair`, `unstable_system`.
2. **`week12/runtests.jl`** — pin the SAME literals as `test_structural.py`:
   `A_stable=[-1 2; 0 -3]` (eigs −1,−3), `A_schur=[0.5 0.1; 0 -0.3]`,
   Lyapunov certifies Hurwitz / fails on `unstable_system` (eigs 1,2),
   ctrb/obsv rank conditions incl. the rank-1 deficient pairs, duality
   (fixed literal 3×3/3×2 matrices — see Assumptions), Gramian solves the
   Lyapunov equation & rejects unstable A, cross-check vs ControlSystems
   `ctrb`/`obsv`/`gram`. Bars: exact-structure <1e-12, cross-library <1e-9.
3. **`week13/lqr.jl`** — mirror of `week13/lqr.py`: `riccati_recursion`,
   `dare_gain`, `care_gain`, `closed_loop_cost`, `spectral_abscissa`,
   `spectral_radius`, `doyle_plant`, `doyle_gains`, `lqg_closed_loop`,
   `gain_margin_scan`.
4. **`week13/runtests.jl`** — same pins as `test_lqr.py`: DARE residual
   (atol 1e-9), CARE residual + `K = R⁻¹BᵀP`, backward recursion → ARE
   (atol 1e-8), closed-loop cost ≡ `x₀ᵀPx₀` (rtol 1e-6), closed loop Schur /
   Hurwitz, **Doyle 1978 LQG margin failure** (β multiplies only the
   plant-input block — the W13 session's hard-won detail), cross-check vs
   `ControlSystems.lqr`/`are` (atol 1e-7).
5. Wire both into `experiments/julia/runtests.jl`; `make test-julia` green
   (14 week11 tests still pass); JuliaFormatter clean.
6. **Commit** `feat(julia): B1 backfill — weeks 12-13 structural + LQR/Riccati parity`
   (Track 2 unit B1 complete); push; CI julia job green.

## Phase B — ch15 chapter + `experiments/julia/week15/`

### Companion (built on Phase A's `week13/lqr.jl`)

7. **Deps**: add `JuMP`, `OSQP` to `experiments/julia/Project.toml` (+compat),
   re-instantiate, **commit the Manifest** (CI cache key; gitleaks allowlist
   already covers Julia manifests).
8. **`week15/mpc.jl`**: `build_mpc_qp` (finite-horizon constrained LQ problem
   as a QP over JuMP: dynamics equality constraints, box bounds on u and x,
   optional terminal cost P and terminal set), `solve_mpc` (open-loop;
   **raises on non-OPTIMAL termination** — never silent), `receding_horizon`
   (closed-loop simulation applying the first move), `kkt_solve_unconstrained`
   (direct linear-algebra solution of the equality-constrained QP — the
   <1e-9 parity rail, D5).
9. **`week15/runtests.jl`** graded tests (mathematical correctness):
   - **MPC ≡ LQR identity**: terminal cost = week13 `dare_gain` P, no active
     inequalities ⇒ first move `u₀ = −Kx₀` for the shared double-integrator
     literals, for several N and x₀ — KKT rail <1e-9, OSQP rail ≤1e-6
     (polish + tight eps), per D5.
   - **Constraints bind correctly**: with `|u| ≤ u_max` active, the MPC
     trajectory respects bounds everywhere and achieves cost ≤ the
     clipped-LQR rollout (constrained optimality beats saturation).
   - **Closed-loop stability (the D2 theorem, executed)**: under terminal
     ingredients the receding-horizon state → 0 and the MPC value function
     is non-increasing along the closed loop (Lyapunov decrease, sampled).
   - **Feasibility failure (roadmap Extend)**: tight state constraint +
     short N + far x₀ ⇒ solver infeasible and `solve_mpc` raises; relaxing N
     (or adding the terminal set) restores feasibility — recursive
     feasibility demonstrated positively and negatively.

### Chapter `guides/web/src/content/chapters/ch15-mpc-fundamentals.mdx`

10. **Frontmatter**: `week: 15`, `part: control`, `status: implemented` (end
    state), `roadmap_lines` for §Week 15, `code_path: experiments/julia/week15/mpc.jl`,
    `tests_path: experiments/julia/week15/runtests.jl`, **first adopter of the
    optional `provenance:` block** (STYLE §1) + PreReleaseBanner line copied
    from ch14.
11. **Arc** (full theorem treatment per D2): receding-horizon idea → from
    ch13's LQR to the constrained finite-horizon problem → condensed QP form →
    MPC as *implicit* feedback law → Mayne-et-al-2000 terminal ingredients
    (axioms as a Definition) → **Theorem: MPC value function is a Lyapunov
    function** (full value-decrease proof; explicit ch14 `\lyap` and ch01
    Bellman cross-refs) → recursive feasibility → **Write thesis: MPC as
    online approximate dynamic programming** (N-step lookahead + terminal
    cost = one step of approximate value iteration; on-disk Bertsekas
    IFAC-2024 paper as the W19 foreshadow) → feasibility failures → W16 hook.
    4–6 exercises with inline `<details>` solutions; theorems numbered 15.k.
12. **Macros (lean-add to `astro.config.mjs` + STYLE §2 same commit)**:
    candidates `\xset` → `\mathbb{X}`, `\uset` → `\mathbb{U}`, `\termset` →
    `\mathbb{X}_f`, `\mpcvalue` → `V_N`; reuse existing `\horizon`,
    `\riccati`, `\lqrgain`, `\lyap`. Finalize names at authoring; KaTeX
    `strict:'error'` will catch misses in `make check`.
13. **Citations (JIT-verify + flip ledger rows in the same commit)**:
    - **Bibkey collision to canonicalize first** (henderson precedent):
      `rawlings2017model` (04 ledger) vs `rawlings2017mpc` (05 ledger) — one
      book. Canonical: **`rawlings2017mpc`**; note in both ledgers.
    - Anchors: `rawlings2017mpc` (owned + KB-ingested, 2,948 chunks),
      `mayne2000constrained` (05 ledger), `garcia1989mpcsurvey`,
      `stellato2020osqp`, `mayne2014model` (04 ledger); `bemporad2002explicit`
      if explicit-MPC gets a margin note. Flip each cited row
      `unverified → verified` in `04_linear_mpc/bib_ledger.yml` (and the
      Mayne-2000 row in 05) after WebFetch/Crossref confirmation.
14. **Evidence matrix**: fill family **#4 Linear MPC** worksheet in
    `references/evidence_matrix.md` (dossier mapping ties it to W15).
15. **Reviews** (project agents are real Agent types here): prose-pedagogy-reviewer
    → chapter-auditor → **claim-skeptic** (required before `status: implemented`
    — D2's proof and the margin/optimality claims are exactly its beat) →
    companion-verifier → citation-link-auditor.
16. **Gate + commit**: `make check` green (build catches MDX/KaTeX; inline
    `$…$` single-line trap), `make test-julia` green, `make status-snapshot`;
    commit `feat: Week 15 — MPC fundamentals (Julia-first)`; push; CI watch.

## Phase C — Close-out

17. `docs/CURRENT_STATUS.md`: Status narrative + Tracks (B1 done; next Track 2
    unit = B2 JAX W7+W9, paired W16–17); refresh Verified Baseline lines that
    changed (julia test count). No STATUS.md numbers duplicated.
18. Session memory `authoring-28-week-guide-chapter-by-chapter.md`: W15 done,
    B1 done, resume pointer → W16 (+B2).
19. Mark this plan COMPLETE → move to `docs/plans/archive/` (move *after* the
    final content edit — the git-mv-staged-stale-content trap from 2026-06-11).

## Verification (end state)

- `make test-julia` green: week11 (14) + week12 + week13 + week15 suites, one
  aggregator run; every Phase-A pin numerically matches its Python twin's
  literals; the MPC≡LQR identity holds on both rails (D5).
- `make check` green; `docs/STATUS.md` = 15 chapters (14 prior + ch15
  `implemented`); ch15 carries `part: control` + `provenance:`.
- Cited 04/05 ledger rows `verified`; evidence-matrix family 4 filled;
  citation-link-auditor reports no dangling/unused bibkeys; exactly one
  Rawlings bibkey repo-wide.
- CI: tests.yml (julia job) + Validate + Deploy all green on push.

## Out of scope (stays where it is)

Python week15 twin (D3) · nonlinear/economic MPC (W16) · tube/robust MPC
(ch15 margin note at most; dossier A5 is W18-adjacent) · explicit MPC beyond a
margin note · acados/do-mpc (W16 tooling) · B2 (paired with W16–17).

---

## Phase B sub-decisions (2026-06-24, via `/exploring-options`)

Authoring-time decisions taken during Phase B execution (D1–D5 above were the
2026-06-11 architectural locks; these refine them). Recorded for posthoc traceability
(Large Task Protocol):

- **R1** Terminal ingredients = terminal cost `P` + Lyapunov sublevel set
  `Ω={x:x'Px≤c}`. Ω is quadratic ⇒ the companion imposes the terminal *cost* (and a
  linear terminal box for the feasibility study) and *verifies* Ω-invariance rather than
  encoding a QCQP (OSQP is QP-only).
- **R2** Analytic rail = condensed dense QP (`kkt_solve_unconstrained`), distinct from week13 Riccati.
- **R3** Provenance = minimal (`ai_tools` + `citation_backstop`; no `audit_history`) — the ch16-28 template.
- **R4** All 5 review subagents before `implemented`; **R14** run sequentially, ordered.
- **R5** Decomposed theorem: Def → Lemma (value descent) → Thm (stability) → Thm (recursive feasibility).
- **R6** Figure = closed-loop trajectory + Ω ellipse + value-decrease; **R9** Julia exports data → matplotlib renders (no plotting dep in the Julia env).
- **R7** Citations = core five only; Bertsekas IFAC-2024 prose pointer (formal cite deferred to W19).
- **R8** 6 exercises + a full "MPC as online approximate DP" section.
- **R10** Title "...Receding-Horizon Optimization as Implicit Feedback".
- **R11** MPC≡LQR stated as formal Proposition 15.1.
- **R12** Companion API = separate `build_mpc_qp` + `solve_mpc`.
- **R13** Practical scope strict (soft constraints / warm-start / RTI → one-line W16 preview).
- **R15** These decisions logged here before archiving (this section).
- **R16** Three margin notes: Doyle robustness cross-ref; OSQP-ADMM precision; Ω quadratic.

**Outcome.** ch15 `implemented`; `experiments/julia/week15` (mpc.jl + runtests.jl, 62 tests;
`make test-julia` 213 total); evidence-matrix family #4 filled; 04/05 ledger rows verified;
exactly one Rawlings bibkey (`rawlings2017mpc`). claim-skeptic gaps fixed (Q≻0 hypothesis on
Thm 15.1; stabilizability/detectability named; state-box half of constraint compatibility).
