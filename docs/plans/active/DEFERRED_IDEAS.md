# Deferred Ideas & Future Enhancements

Per-item rationale for everything deliberately not being done (dml
`DEFERRED_IDEAS.md` pattern). Reviewed at each gate week (W19, W27).

**Standing rule (escape clause)**: an item remains deferred unless a specific
chapter, capstone, or audit finding proves otherwise — deferrals are re-argued
from artifacts, not vibes.

Status vocabulary: `DEFERRED` (re-entry condition named) ·
`SCHEDULED` (has a Track 2 unit / date) · `HARDWARE_BLOCKED` ·
`OUT_OF_SCOPE` (no planned venue) · `FUTURE_ENHANCEMENT` (post-W28 venue).

## Companion backfill (Track 2 remainder)

- **JAX W1-4 + W6 backfill (unit B5)**
  - **Why deferred**: tabular DP/MC/TD and DQN are already proven in
    Python/PyTorch; jit/vmap adds little pedagogy at that scale, and the
    week01 exemplar already demonstrates JAX↔NumPy parity for the DP spine.
  - **Future**: only if a Part III chapter needs vectorized tabular baselines.
  - **Status**: DEFERRED (escape clause).
- **Julia W1-10 (RL weeks)**
  - **Why deferred**: Julia is the control-theory language; the roadmap commits
    it to W11-18 + optional W25. A third tabular-RL implementation has no lane.
  - **Future**: none planned.
  - **Status**: OUT_OF_SCOPE.

## Hardware-blocked (24 GB GPU; none acquired, no date set — the Q2-Q3 2026 plan lapsed)

- **Pixel-based world models** (DreamerV3 on Atari, pixel S4WM, capstone O2's
  pixel variant) — state-based variants proceed on the 2070S.
  - **Status**: HARDWARE_BLOCKED.
- **E-D large-scale sim-to-real (IsaacLab, legged locomotion)**
  - **Status**: HARDWARE_BLOCKED.

## Electives (post-W28 venues)

- **E-A multi-agent RL · E-B constrained/safe-RL deep-dive · E-C hierarchical RL**
  - **Why deferred**: outside the 28-week spine by design.
  - **Future**: second volume or standalone essays after W28.
  - **Status**: FUTURE_ENHANCEMENT.

## Infrastructure

- **research-kb domain `control_theory`**
  - **Why deferred**: a further domain would split the reading list again. It is already split:
    the textbooks are under `reinforcement_learning`, and most of the arXiv papers are under
    another domain. Until that is corrected, search without a domain filter.
  - **Status**: DEFERRED. (The former "embed daemon" deferral is closed: vector scores
    are returned as of 2026-12-05.)
- **`provenance:` frontmatter backfill for ch01-ch14**
  - **Why deferred**: optional field; new chapters adopt it from ch15 forward
    (STYLE.md §1); backfilling 14 chapters adds churn without reader value.
  - **Status**: DEFERRED.
- **Coverage gate (`--cov-fail-under`) for companions**
  - **Why deferred**: no installable package yet — experiments/ is per-week
    scripts; a coverage number over sys.path-injected modules would be noise.
  - **Future**: revisit if a shared `rl_and_control` package emerges.
  - **Status**: DEFERRED.
- **tier4 replication tests (SB3 baseline comparisons, multi-seed statistics)**
  - **Why deferred**: the weekly-CI lane exists (nightly.yml) but no tier4
    tests are written; W21+ chapters are their natural authors.
  - **Status**: SCHEDULED (W21+ chapters).
- **PR preview deploys**
  - **Why deferred**: solo-dev repo (ssm-foundations precedent); the reusable
    workflow already has the input when needed.
  - **Status**: DEFERRED.

## Post-W19 placeholder

The three capstone options not chosen at the W19 gate land here with their
`notes/curriculum_design.md` §2 dependency-matrix rows preserved.
