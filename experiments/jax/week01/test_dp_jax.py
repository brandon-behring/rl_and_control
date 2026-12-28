"""Parity and correctness tests for the Week-1 JAX DP companion.

Two layers, per the STYLE.md §8 testing bar:

* self-framework correctness — the analytic two-state optimum, the T* fixed-point
  identity, the gamma-contraction, and fail-fast validation, asserted < 1e-12;
* cross-framework parity — value-iteration fixed points, the values of the greedy
  policies, and operator outputs must match the NumPy reference
  (``python/week01/dp.py``) < 1e-9 at float64 (in practice they agree to ~1e-15),
  including on the canonical slippery FrozenLake MDP (tier2). The greedy policies
  themselves are compared only on the two-state MDP, where the optimum is unique.

``assert_allclose`` adds a relative tolerance of 1e-7 unless told otherwise, so every
call passes ``rtol=0``.

Run::

    PYTHONPATH=. pytest experiments/jax/week01/test_dp_jax.py -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "python" / "week01"))
import dp  # noqa: E402  (NumPy reference implementation)
import dp_jax  # noqa: E402

pytestmark = [pytest.mark.jax, pytest.mark.tier1]

GAMMA = 0.9
PARITY_ATOL = 1e-9  # STYLE.md §8 cross-framework bar (float64)

# The same analytic two-state MDP as the Python suite (Chapter 1, Exercise 3):
# v_*(B) = 1/(1-gamma) = 10, v_*(A) = gamma * v_*(B) = 9; optimal policy [switch, stay].
V_STAR = np.array([9.0, 10.0])
OPTIMAL_POLICY = np.array([1, 0])


def two_state_mdp() -> tuple[np.ndarray, np.ndarray, float]:
    P = np.zeros((2, 2, 2))
    P[0, 0] = [1.0, 0.0]
    P[0, 1] = [0.0, 1.0]
    P[1, 0] = [0.0, 1.0]
    P[1, 1] = [1.0, 0.0]
    R = np.array([[0.0, 0.0], [1.0, 0.0]])
    return P, R, GAMMA


# ── self-framework correctness ──────────────────────────────────────────────


def test_x64_is_enabled() -> None:
    # The parity bar is unreachable at float32; dp_jax must force x64 at import.
    import jax.numpy as jnp

    assert jnp.zeros(1).dtype == jnp.float64


def test_value_iteration_converges_to_analytic_optimum() -> None:
    P, R, gamma = two_state_mdp()
    result = dp_jax.value_iteration(P, R, gamma, tol=1e-13)
    np.testing.assert_allclose(np.asarray(result.values), V_STAR, rtol=0, atol=1e-12)
    np.testing.assert_array_equal(np.asarray(result.policy), OPTIMAL_POLICY)


def test_optimality_operator_fixed_point() -> None:
    # T* v_* == v_* (Theorem 1.2): the analytic optimum is a fixed point, < 1e-12.
    P, R, gamma = two_state_mdp()
    TV, greedy = dp_jax.bellman_optimality_operator(V_STAR, P, R, gamma)
    np.testing.assert_allclose(np.asarray(TV), V_STAR, rtol=0, atol=1e-12)
    np.testing.assert_array_equal(np.asarray(greedy), OPTIMAL_POLICY)


def test_optimality_operator_is_gamma_contraction() -> None:
    # ||T* u - T* v||_inf <= gamma ||u - v||_inf for arbitrary u, v (Theorem 1.3).
    P, R, gamma = two_state_mdp()
    rng = np.random.default_rng(0)
    for _ in range(100):
        u = rng.normal(size=2) * 10.0
        v = rng.normal(size=2) * 10.0
        Tu, _ = dp_jax.bellman_optimality_operator(u, P, R, gamma)
        Tv, _ = dp_jax.bellman_optimality_operator(v, P, R, gamma)
        assert (
            float(np.abs(np.asarray(Tu) - np.asarray(Tv)).max())
            <= gamma * np.abs(u - v).max() + 1e-12
        )


def test_certified_stopping_rule_meets_accuracy() -> None:
    # tol is a true sup-norm bound on the returned values (Exercise 5).
    P, R, gamma = two_state_mdp()
    eps = 1e-4
    result = dp_jax.value_iteration(P, R, gamma, tol=eps)
    assert float(np.abs(np.asarray(result.values) - V_STAR).max()) < eps


def test_zero_discount_needs_one_sweep() -> None:
    # gamma = 0: v_*(s) = max_a r(s, a), and the stopping rule must not divide by gamma.
    P, R, _ = two_state_mdp()
    result = dp_jax.value_iteration(P, R, 0.0)
    np.testing.assert_array_equal(np.asarray(result.values), [0.0, 1.0])
    assert result.n_iter == 1


def test_invalid_mdp_fails_fast() -> None:
    P, R, gamma = two_state_mdp()
    with pytest.raises(ValueError):
        dp_jax.value_iteration(P, R, 1.0)  # gamma must be < 1
    bad_P = P.copy()
    bad_P[0, 0] = [0.7, 0.0]  # row no longer sums to 1
    with pytest.raises(ValueError):
        dp_jax.value_iteration(bad_P, R, gamma)


# ── cross-framework parity vs python/week01/dp.py ───────────────────────────


def test_value_iteration_parity_two_state() -> None:
    P, R, gamma = two_state_mdp()
    ref = dp.value_iteration(P, R, gamma, tol=1e-10)
    jx = dp_jax.value_iteration(P, R, gamma, tol=1e-10)
    np.testing.assert_allclose(np.asarray(jx.values), ref.values, rtol=0, atol=PARITY_ATOL)
    np.testing.assert_array_equal(np.asarray(jx.policy), ref.policy)


def test_operator_parity_on_random_values() -> None:
    # The operators themselves agree pointwise on arbitrary value vectors.
    P, R, gamma = two_state_mdp()
    rng = np.random.default_rng(1)
    policy = np.array([1, 0])
    stochastic = np.array([[0.3, 0.7], [0.6, 0.4]])
    for _ in range(50):
        v = rng.normal(size=2) * 10.0
        TV_ref, greedy_ref = dp.bellman_optimality_operator(v, P, R, gamma)
        TV_jax, greedy_jax = dp_jax.bellman_optimality_operator(v, P, R, gamma)
        np.testing.assert_allclose(np.asarray(TV_jax), TV_ref, rtol=0, atol=PARITY_ATOL)
        np.testing.assert_array_equal(np.asarray(greedy_jax), greedy_ref)
        for pi in (policy, stochastic):
            Te_ref = dp.bellman_expectation_operator(v, pi, P, R, gamma)
            Te_jax = dp_jax.bellman_expectation_operator(v, pi, P, R, gamma)
            np.testing.assert_allclose(np.asarray(Te_jax), Te_ref, rtol=0, atol=PARITY_ATOL)


@pytest.mark.tier2
def test_value_iteration_parity_frozenlake() -> None:
    # Canonical-environment parity: the slippery FrozenLake fixed point and the
    # induced greedy values agree across frameworks < 1e-9.
    from frozenlake import frozenlake_mdp

    P, R = frozenlake_mdp(is_slippery=True)
    gamma = 0.99
    ref = dp.value_iteration(P, R, gamma, tol=1e-10)
    jx = dp_jax.value_iteration(P, R, gamma, tol=1e-10)
    np.testing.assert_allclose(np.asarray(jx.values), ref.values, rtol=0, atol=PARITY_ATOL)
    # Optimal actions can tie on the symmetric slippery dynamics, so compare the
    # *values of the greedy policies* (policy-invariant), not the argmax indices.
    v_ref = dp.policy_evaluation(ref.policy, P, R, gamma)
    v_jax = dp.policy_evaluation(np.asarray(jx.policy), P, R, gamma)
    np.testing.assert_allclose(v_jax, v_ref, rtol=0, atol=PARITY_ATOL)
