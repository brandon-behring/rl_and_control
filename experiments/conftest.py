"""Tier taxonomy for companion tests (adapted from double_ml_time_series).

Every test under ``experiments/`` must carry at least one tier marker; collection
fails loudly otherwise (never fail silently). Markers compose with module-level
``pytestmark``: a per-function marker may *raise* the module tier, and the highest
tier wins for the timeout budget.

Tier definitions:
    tier1: pure logic / shapes / analytic identities — no env rollouts, no NN
           training (<100ms each).
    tier2: deterministic small-env convergence or seeded sampling, e.g. FrozenLake
           VI/PI, randomwalk MC vs the analytic value (<60s each).
    tier3: stochastic training to a measured performance bar with fixed seeds,
           e.g. DQN/PPO/TD3 on CartPole/Pendulum (<5min each).
    tier4: replication/benchmark — SB3 baseline comparisons, multi-seed statistics
           (<30min each; nightly-weekly CI lane).

Orthogonal facets (not tiers): ``gpu`` (auto-skipped without CUDA), ``jax``.

Selection — tier markers COMPOSE (a per-test tier3 sits on top of a module-level
tier1), so gates exclude higher tiers explicitly; use the make targets, which keep
the expressions in one place::

    make test-unit         # -m "tier1 and not (tier2 or tier3 or tier4)"
    make test-integration  # -m "(tier1 or tier2) and not (tier3 or tier4)"
    make test-validation   # -m "(tier1 or tier2 or tier3) and not tier4"
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

import pytest

# One BLAS/OpenMP thread per test process, set before any test module imports torch
# or numpy. torch defaults to one thread per core, which on the 64-core host
# oversubscribes the CPU as soon as two suites run side by side, and is slower even
# alone for these small networks: the week06 DQN test took 44.7 s wall / 2,749 CPU-s
# at the default and 29.2 s / 30 CPU-s at one thread (audit 2026-12-05 F29).
# OMP_NUM_THREADS is the one knob (e.g. OMP_NUM_THREADS=8 make test); the MKL and
# OpenBLAS variables follow it unless set explicitly, because torch takes
# MKL_NUM_THREADS over OMP_NUM_THREADS when both are set.
COMPANION_THREAD_VARS = ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS")
_threads = os.environ.setdefault("OMP_NUM_THREADS", "1")
for _var in COMPANION_THREAD_VARS[1:]:
    os.environ.setdefault(_var, _threads)

EXPERIMENTS_DIR = Path(__file__).resolve().parent

TIER_NAMES = ("tier1", "tier2", "tier3", "tier4")


@dataclass(frozen=True)
class TierConfig:
    """Per-tier budgets available to tests as the ``tierN_config`` fixtures.

    Attributes
    ----------
    max_episodes : int
        Episode budget a training loop in this tier may use (-1 = unbounded).
    max_steps : int
        Environment-step budget (-1 = unbounded).
    n_seeds : int
        How many seeds a statistical claim in this tier should average over.
    timeout : int
        Hard per-test timeout in seconds (injected as a pytest-timeout marker).
    """

    max_episodes: int
    max_steps: int
    n_seeds: int
    timeout: int


TIER_CONFIGS: dict[str, TierConfig] = {
    "tier1": TierConfig(max_episodes=0, max_steps=0, n_seeds=1, timeout=10),
    "tier2": TierConfig(max_episodes=200, max_steps=20_000, n_seeds=1, timeout=60),
    "tier3": TierConfig(max_episodes=2_000, max_steps=200_000, n_seeds=3, timeout=300),
    "tier4": TierConfig(max_episodes=-1, max_steps=-1, n_seeds=5, timeout=1_800),
}


@pytest.fixture
def tier1_config() -> TierConfig:
    return TIER_CONFIGS["tier1"]


@pytest.fixture
def tier2_config() -> TierConfig:
    return TIER_CONFIGS["tier2"]


@pytest.fixture
def tier3_config() -> TierConfig:
    return TIER_CONFIGS["tier3"]


@pytest.fixture
def tier4_config() -> TierConfig:
    return TIER_CONFIGS["tier4"]


def _is_experiments_item(item: pytest.Item) -> bool:
    """True if the collected item lives under experiments/ (this hook sees the
    whole session's items, including tests/test_scripts.py, which are exempt)."""
    try:
        return EXPERIMENTS_DIR in Path(str(item.fspath)).resolve().parents
    except (OSError, ValueError):
        return False


def _highest_tier(item: pytest.Item) -> str | None:
    """Highest tier marker on the item (tier4 > tier3 > tier2 > tier1)."""
    present = {m.name for m in item.iter_markers() if m.name in TIER_NAMES}
    for name in reversed(TIER_NAMES):
        if name in present:
            return name
    return None


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    """Enforce the tier taxonomy and inject per-tier timeouts.

    Raises
    ------
    pytest.UsageError
        If any test under experiments/ carries no tier marker — unmarked tests
        would silently dodge the pre-commit/CI gates.
    """
    unmarked: list[str] = []
    for item in items:
        if not _is_experiments_item(item):
            continue
        tier = _highest_tier(item)
        if tier is None:
            unmarked.append(item.nodeid)
            continue
        if item.get_closest_marker("timeout") is None:
            item.add_marker(pytest.mark.timeout(TIER_CONFIGS[tier].timeout))
    if unmarked:
        preview = "\n  ".join(unmarked[:20])
        more = f"\n  ... and {len(unmarked) - 20} more" if len(unmarked) > 20 else ""
        raise pytest.UsageError(
            f"{len(unmarked)} test(s) under experiments/ have no tier marker "
            f"(tier1|tier2|tier3|tier4). Add a module-level "
            f"`pytestmark = pytest.mark.tierN` or a per-test marker:\n  {preview}{more}"
        )


def _cuda_available() -> bool:
    """CUDA visible to torch or JAX (lazy imports; absence of both = no GPU)."""
    try:
        import torch

        if torch.cuda.is_available():
            return True
    except ImportError:
        pass
    try:
        import jax

        return any(d.platform == "gpu" for d in jax.devices())
    except (ImportError, RuntimeError):
        return False
    return False


def pytest_runtest_setup(item: pytest.Item) -> None:
    """Auto-skip gpu-marked tests on CUDA-less machines (CI runners)."""
    if item.get_closest_marker("gpu") is not None and not _cuda_available():
        pytest.skip("requires CUDA (gpu marker); none available")
