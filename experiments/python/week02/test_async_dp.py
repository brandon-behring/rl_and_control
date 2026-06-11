"""Mathematical-correctness tests for the Week-2 asynchronous-DP companion.

These assert correctness against the Week-1 reference fixed point and the
structural properties that Chapter 2's convergence proof rests on — not merely
that the code runs:

* Gauss--Seidel VI and prioritized sweeping reach the *same* ``v_*`` as
  ``dp.value_iteration`` / ``dp.policy_iteration`` (Theorem 2.1).
* Asynchronous iteration converges from an arbitrary start, not just ``V_0 = 0``.
* The Bellman optimality operator is monotone and satisfies the constant-shift
  identity ``T*(v + c·1) = T*v + gamma·c·1`` (Proposition 2.1) — the two facts the
  proof uses.
* Prioritized sweeping spends strictly fewer backups than a synchronous sweep
  schedule on a sparse-reward grid (the empirical claim of the chapter).

Run::

    PYTHONPATH=. pytest experiments/python/week02/test_async_dp.py -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "week01"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp  # noqa: E402
from async_dp import (  # noqa: E402
    gauss_seidel_value_iteration,
    prioritized_sweeping,
)
from gridworld import gridworld_mdp  # noqa: E402

pytestmark = pytest.mark.tier1

GAMMA = 0.95


def _grid() -> tuple[np.ndarray, np.ndarray]:
    """A 6x6 slippery sparse-reward gridworld used across the tests."""
    return gridworld_mdp(n_rows=6, n_cols=6, slip=0.2, step_cost=0.0, goal_reward=1.0)


def test_gauss_seidel_matches_value_iteration() -> None:
    # Gauss--Seidel reaches the same fixed point as synchronous VI and PI (Thm 2.1).
    P, R = _grid()
    gs_values, _, _ = gauss_seidel_value_iteration(P, R, GAMMA, tol=1e-10)
    vi = dp.value_iteration(P, R, GAMMA, tol=1e-10)
    pi = dp.policy_iteration(P, R, GAMMA)
    np.testing.assert_allclose(gs_values, vi.values, atol=1e-6)
    np.testing.assert_allclose(gs_values, pi.values, atol=1e-6)


@pytest.mark.tier2
def test_prioritized_sweeping_matches_optimum() -> None:
    # Prioritized sweeping converges to the same v_* as the reference solvers.
    P, R = _grid()
    ps_values, _ = prioritized_sweeping(P, R, GAMMA, theta=1e-10)
    pi = dp.policy_iteration(P, R, GAMMA)
    np.testing.assert_allclose(ps_values, pi.values, atol=1e-6)


@pytest.mark.tier2
def test_prioritized_sweeping_uses_fewer_backups_at_target_accuracy() -> None:
    # The chapter's efficiency claim, stated correctly: to reach a *target accuracy*
    # eps, residual-ordered backups beat a uniform sweep schedule (Exercise 4). The
    # advantage is in reaching useful accuracy fast, not grinding to machine
    # precision (where the queue thrashes near convergence); it widens with |S|.
    eps = 1e-3
    P, R = gridworld_mdp(n_rows=10, n_cols=10, slip=0.2, step_cost=0.0, goal_reward=1.0)
    n_states = P.shape[0]
    vi = dp.value_iteration(P, R, GAMMA, tol=eps)
    theta = eps * (1.0 - GAMMA) / GAMMA  # PS residual stop matching sup-norm accuracy eps
    _, ps_backups = prioritized_sweeping(P, R, GAMMA, theta=theta)
    sync_backups = vi.n_iter * n_states
    assert ps_backups < sync_backups


def test_gauss_seidel_no_more_sweeps_than_synchronous() -> None:
    # In-place updates propagate information within a sweep, so Gauss--Seidel needs
    # no more sweeps than synchronous VI to the same threshold (Exercise 2).
    P, R = _grid()
    _, gs_sweeps, _ = gauss_seidel_value_iteration(P, R, GAMMA, tol=1e-10)
    vi = dp.value_iteration(P, R, GAMMA, tol=1e-10)
    assert gs_sweeps <= vi.n_iter


@pytest.mark.tier2  # 9s measured: PS from a random init grinds the queue to theta=1e-10
def test_async_converges_from_arbitrary_start() -> None:
    # Theorem 2.1 holds for any V_0, not just zero: seed with a random vector.
    P, R = _grid()
    rng = np.random.default_rng(0)
    v_init = rng.normal(size=P.shape[0]) * 5.0
    gs_values, _, _ = gauss_seidel_value_iteration(P, R, GAMMA, tol=1e-10, v_init=v_init)
    ps_values, _ = prioritized_sweeping(P, R, GAMMA, theta=1e-10, v_init=v_init.copy())
    pi = dp.policy_iteration(P, R, GAMMA)
    np.testing.assert_allclose(gs_values, pi.values, atol=1e-6)
    np.testing.assert_allclose(ps_values, pi.values, atol=1e-6)


def test_constant_shift_identity() -> None:
    # T*(v + c·1) == T*v + gamma·c·1 for every constant c (Proposition 2.1(2)).
    P, R = _grid()
    rng = np.random.default_rng(1)
    ones = np.ones(P.shape[0])
    for _ in range(50):
        v = rng.normal(size=P.shape[0]) * 10.0
        c = float(rng.normal() * 3.0)
        tv, _ = dp.bellman_optimality_operator(v, P, R, GAMMA)
        tv_shift, _ = dp.bellman_optimality_operator(v + c * ones, P, R, GAMMA)
        np.testing.assert_allclose(tv_shift, tv + GAMMA * c * ones, atol=1e-9)


def test_monotonicity() -> None:
    # u <= v componentwise  =>  T*u <= T*v (Proposition 2.1(1)).
    P, R = _grid()
    rng = np.random.default_rng(2)
    for _ in range(50):
        u = rng.normal(size=P.shape[0]) * 10.0
        v = u + np.abs(rng.normal(size=P.shape[0])) * 5.0  # v >= u componentwise
        tu, _ = dp.bellman_optimality_operator(u, P, R, GAMMA)
        tv, _ = dp.bellman_optimality_operator(v, P, R, GAMMA)
        assert np.all(tu <= tv + 1e-12)
