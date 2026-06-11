# rl_and_control

Reinforcement learning and control theory from fundamentals to convergence.
This repo is a self-study and research guide built around one spine: dynamic
programming as the bridge from tabular RL to LQR, MPC, model-based RL, and
modern MPC/RL hybrids.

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

The guide itself is published (pre-release) at
**https://rl-and-control-guide.brandon-behring.dev** — 14 of 28 chapters
drafted (domain attach pending; workers.dev URL until then).

## Shape Of The Guide

The guide feels like `post_transformers`: authored chapters, companion
implementations, notebooks/figures, and evidence-backed synthesis. The
publishing surface is an **Astro/MDX academic book** under `guides/web/`
(built on `@brandon_m_behring/book-scaffold-astro`, academic profile). The
legacy LaTeX guide is archived under `guides/chapters-latex-archive/` and kept
for notation reference only.

## Repository Layout

```text
roadmap.md             Canonical 28-week learning syllabus (the plan)
docs/CURRENT_STATUS.md Canonical narrative status: baseline, tracks, working rules
docs/STATUS.md         Auto-generated metrics snapshot (never hand-edit)
docs/plans/            Active plan documents + DEFERRED_IDEAS.md
audits/                Dated claim-vs-artifact audits (one canonical at a time)
experiments/
  python/              PyTorch/Gymnasium/SB3 RL implementations (W1-14)
  jax/                 Brax, differentiable MPC, vectorized RL (exemplar: week01)
  julia/               ControlSystems.jl, JuMP MPC, Lyapunov (exemplar: week11)
  refs/                Cloned reference repos, gitignored
guides/
  web/                 Astro/MDX academic book (book-scaffold-astro) — primary surface
  chapters-latex-archive/  Archived LaTeX guide (notation reference only)
references/            Paper index, courses, upstream repos, dossiers
notes/                 Synthesis essays, learning journal, curriculum_design.md
```

## Curriculum Arc

| Part | Weeks | Focus | Through-line |
|---|---:|---|---|
| I | 1-10 | RL foundations | Bellman operators, sampling, approximation, policy optimization |
| II | 11-18 | Control theory | state-space systems, stability, LQR/LQG, nonlinear/MPC/adaptive/robust control |
| III | 19-28 | Convergence | DP unification, RL-tuned MPC, model-based RL, TD-MPC, safe RL, capstone |

## Companion Repo

[`post_transformers`](../post_transformers/) is the SSM/Mamba companion guide.
The main bridge is Week 24: SSM world models for control.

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
