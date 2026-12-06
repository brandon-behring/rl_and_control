"""The companion suite's thread pinning (experiments/conftest.py, audit 2026-12-05 F29)."""

from __future__ import annotations

import os

import pytest

pytestmark = pytest.mark.tier1

# Mirrors COMPANION_THREAD_VARS in experiments/conftest.py (not importable under
# --import-mode=importlib).
THREAD_VARS = ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS")


def test_thread_variables_are_set_before_tests_run() -> None:
    # conftest sets each variable unless the caller already did; either way it is set.
    assert all(os.environ.get(var) for var in THREAD_VARS)


def test_torch_intra_op_pool_follows_omp_num_threads() -> None:
    # torch sizes its intra-op pool from OMP_NUM_THREADS at import; with the default of
    # one, small-network training no longer spreads across all 64 cores.
    import torch

    assert torch.get_num_threads() == int(os.environ["OMP_NUM_THREADS"])
