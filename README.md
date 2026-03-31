# rl_and_control

Reinforcement learning and control theory from fundamentals to convergence.
Toy implementations, experiments, and a Tufte-style research guide.

## Quick Start

1. Read `roadmap.md` for the 28-week curriculum
2. Browse `references/` for papers, books, courses, and repos
3. Implementations live in `experiments/{python,jax,julia}/weekNN/`
4. Guide chapters in `guides/chapters/weekNN.tex`

## Architecture

```
experiments/
  python/    PyTorch/Gymnasium/SB3 — standard RL algorithms
  jax/       Brax, differentiable MPC, PureJaxRL
  julia/     ControlSystems.jl, JuMP MPC, Lyapunov analysis
  refs/      Cloned reference repos (gitignored)

guides/      Tufte-style LaTeX book + Jupyter notebooks
references/  Paper index, books, courses, upstream repos
notes/       Synthesis documents and learning journal
```

## Curriculum

| Part | Weeks | Topic | Primary Texts |
|------|-------|-------|---------------|
| I | 1-10 | RL Foundations | Sutton/Barto + Bertsekas "A Course in RL" |
| II | 11-18 | Control Theory | Astrom/Murray, Lewis, Rawlings, Astrom/Wittenmark |
| III | 19-28 | Convergence | Bertsekas RL+OC, convergence papers |

## Companion

[post_transformers](../post_transformers/) — SSM/Mamba curriculum.
Bridge: Week 24 (SSM world models).

## Build

```bash
# Python tests
make test

# Guide (fast single-pass)
make guide

# Full guide build
cd guides && make all
```
