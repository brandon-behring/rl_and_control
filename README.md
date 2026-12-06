# rl_and_control

A 28-week curriculum bridging reinforcement learning and control theory from
fundamentals to convergence, built around one spine: **dynamic programming as
the bridge** from tabular RL to LQR, MPC, model-based RL, and modern MPC/RL
hybrids.

> **Status — alpha (updated 2026-12-05)**: 15 of 28 chapters authored (14
> `implemented`, ch10 `prose_only`). The arc spans RL foundations (W1–10),
> control theory (W11–18), and convergence (W19–28). Authoring paused after W15
> (2026-06-24); the remaining scope is being re-planned — see the
> [2026-12-05 audit](audits/2026-12-05_stall_reality_audit.md). Python companions
> cover W1–14; W15 is Julia-first; JAX (`week01`) and Julia (`week11–13`, `week15`)
> carry parity-locked suites. The Astro/MDX guide is live (pre-release) at
> **[rl-and-control-guide.brandon-behring.dev](https://rl-and-control-guide.brandon-behring.dev)**.
> Expect breaking changes to chapter structure and prose; substantive feedback
> welcome via issues.

---

## Who this is for

- Graduate students in RL or control theory who want the fundamentals explicit,
  not assumed.
- ML practitioners with a numerical-analysis or systems background who want
  RL/control framed in their native vocabulary.
- Anyone choosing between model-free RL, policy gradient, actor-critic, LQR,
  MPC, and model-based RL who wants a non-empirical-only basis for the choice.

## Reading paths

- **RL foundations only** (W1–10): a self-contained primer on Bellman operators,
  sampling, function approximation, and policy optimization.
- **Full curriculum** (W1–28): the 28-week design — see [`roadmap.md`](roadmap.md)
  for the week-at-a-glance and the curriculum arc.
- **Control-theory focus** (W11–18): readable with W1–3 as the RL/control bridge
  prerequisites.

## Start Here

1. Read [`roadmap.md`](roadmap.md) for the canonical 28-week syllabus (the plan).
2. Read [`docs/CURRENT_STATUS.md`](docs/CURRENT_STATUS.md) for narrative status,
   the verified baseline, and working rules
   ([`docs/STATUS.md`](docs/STATUS.md) is the auto-generated metrics snapshot).
3. Check [`audits/`](audits/) for the current canonical claim-vs-artifact audit.
4. Use [`references/dossiers/mapping.md`](references/dossiers/mapping.md) to
   connect weeks to method-family dossiers.
5. Browse [`references/`](references/) for papers, courses, repos, and evidence
   tracking.

## Weeks

28 weeks in three parts. `Status` is the 7-state taxonomy (defined in
[`CLAUDE.md`](CLAUDE.md)); the live per-chapter metric snapshot (lines, theorems,
exercises, companions) lives in [`docs/STATUS.md`](docs/STATUS.md).

| Week | Status | Part | Topic |
|-----:|--------|------|-------|
| 1 | `implemented` | foundations | MDP formalism and dynamic programming |
| 2 | `implemented` | foundations | Value/policy iteration, asynchronous DP |
| 3 | `implemented` | foundations | Monte Carlo methods |
| 4 | `implemented` | foundations | TD learning, SARSA, Q-learning |
| 5 | `implemented` | foundations | Function approximation and the deadly triad |
| 6 | `implemented` | foundations | DQN family |
| 7 | `implemented` | foundations | Policy gradient foundations |
| 8 | `implemented` | foundations | Actor-critic, GAE, PPO, TRPO |
| 9 | `implemented` | foundations | Off-policy continuous control |
| 10 | `prose_only` | foundations | RL robotics survey |
| 11 | `implemented` | control | State-space models and transfer functions |
| 12 | `implemented` | control | Stability, controllability, observability |
| 13 | `implemented` | control | LQR/LQG — the exact DP-control meeting point |
| 14 | `implemented` | control | Nonlinear control |
| 15 | `implemented` | control | MPC fundamentals |
| 16 | `planned` | control | Nonlinear and economic MPC |
| 17 | `planned` | control | Adaptive control |
| 18 | `planned` | control | Robust control essentials |
| 19 | `planned` | convergence | The DP unification thesis |
| 20 | `planned` | convergence | Gros-Zanon: RL-tuned MPC with wrong models |
| 21 | `planned` | convergence | Model-based RL |
| 22 | `planned` | convergence | World models and decision-aware learning |
| 23 | `planned` | convergence | TD-MPC and differentiable MPC |
| 24 | `planned` | convergence | SSM world models — bridge to post_transformers |
| 25 | `planned` | convergence | Offline RL, safe RL, control-theoretic safety |
| 26 | `planned` | convergence | Representation learning and computational arithmetic |
| 27 | `planned` | convergence | Capstone project |
| 28 | `planned` | convergence | Research directions and critical assessment |

## Repository Layout

```text
roadmap.md             Canonical 28-week learning syllabus (the plan)
docs/CURRENT_STATUS.md Canonical narrative status: baseline, tracks, working rules
docs/STATUS.md         Auto-generated metrics snapshot (never hand-edit)
docs/plans/            Active plan documents + DEFERRED_IDEAS.md
audits/                Dated claim-vs-artifact audits (one canonical at a time)
experiments/
  python/              PyTorch/Gymnasium RL + scipy/python-control (W1-14)
  jax/                 Brax, differentiable MPC, vectorized RL (exemplar: week01)
  julia/               ControlSystems.jl, JuMP/OSQP MPC (week11-13, week15)
  refs/                Cloned reference repos, gitignored
guides/
  web/                 Astro/MDX academic book (book-scaffold-astro) — primary surface
  chapters-latex-archive/  Archived LaTeX guide (notation reference only)
references/            Paper index, courses, upstream repos, dossiers
notes/                 Synthesis essays, curriculum_design.md
```

## Lineage

- **Companion curriculum**: the SSM/Mamba sibling — its public book is
  [`ssm-foundations`](https://github.com/brandon-behring/ssm-foundations)
  ([site](https://ssm-foundations.brandon-behring.dev)). The **Week 24 bridge**
  (SSM world models for control) connects the two; both share notation where
  applicable and query the same research knowledge base.
- **Design rationale**: [`roadmap.md`](roadmap.md) (the 28-week syllabus) and
  [`notes/curriculum_design.md`](notes/curriculum_design.md) (why this ordering;
  the week → capstone matrix).

## Build

```bash
# Repo-wide gate: lint + status staleness + guide validate (see Makefile)
make check

# Web guide: install deps + live dev server (http://localhost:4321)
cd guides/web && npm install && npm run dev

# Web guide: static build
cd guides/web && npm run build

# Companion tests (tier taxonomy — see CLAUDE.md "Testing")
make test-unit          # tier1, ~seconds (pre-commit gate)
make test-integration   # tier1+2, ~2 min (pre-push/CI gate)
make test               # full Python/JAX suite
make test-julia         # Julia suites (shared env experiments/julia/)
```

Built with
[`@brandon_m_behring/book-scaffold-astro`](https://github.com/brandon-behring/book-scaffold-astro)
(academic profile).

## License

Code (`experiments/`, `scripts/`, the Astro site under `guides/web/`) is
[MIT](LICENSE); prose (chapter MDX, `audits/`, `notes/`, `STYLE.md`, this README)
is [CC BY 4.0](LICENSE-CONTENT). See [`CONTRIBUTING.md`](CONTRIBUTING.md) to get
involved.

## Author

Brandon Behring (PhD applied math, NJIT 2020; vortex-dynamics specialization).
