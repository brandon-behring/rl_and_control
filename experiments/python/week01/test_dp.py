"""Mathematical-correctness tests for the Week-1 dynamic-programming companion.

These assert *correctness against known optima and proven inequalities*, not just
"the code runs": convergence to a closed-form v_* on a hand-checkable MDP, v_* as the
maximum over all deterministic policies (Theorem 1.2), the gamma-contraction of
Theorem 1.3, the fixed-point identity, and the geometric decay of the Bellman
residual. Only the FrozenLake tests use Gymnasium, a core dependency.

Run::

    PYTHONPATH=. pytest experiments/python/week01/test_dp.py -q
"""

from __future__ import annotations

import itertools
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp  # noqa: E402

pytestmark = pytest.mark.tier1

GAMMA = 0.9

# Analytic two-state MDP (Chapter 1, Exercise 3). States {A=0, B=1};
# actions {stay=0, switch=1}; deterministic.
#   A: stay -> A (r=0),  switch -> B (r=0)
#   B: stay -> B (r=1),  switch -> A (r=0)
# Closed form: v_*(B) = 1/(1-gamma) = 10; v_*(A) = gamma * v_*(B) = 9 (switch beats
# stay, whose self-loop value is 0). Optimal policy: A->switch(1), B->stay(0).
V_STAR = np.array([9.0, 10.0])
OPTIMAL_POLICY = np.array([1, 0])


def two_state_mdp() -> tuple[np.ndarray, np.ndarray, float]:
    """Return (P, R, gamma) for the analytic two-state MDP described above."""
    P = np.zeros((2, 2, 2))
    P[0, 0] = [1.0, 0.0]  # A, stay  -> A
    P[0, 1] = [0.0, 1.0]  # A, switch -> B
    P[1, 0] = [0.0, 1.0]  # B, stay  -> B
    P[1, 1] = [1.0, 0.0]  # B, switch -> A
    R = np.array([[0.0, 0.0], [1.0, 0.0]])  # only (B, stay) earns reward
    return P, R, GAMMA


def test_value_iteration_converges_to_analytic_optimum() -> None:
    P, R, gamma = two_state_mdp()
    result = dp.value_iteration(P, R, gamma, tol=1e-10)
    np.testing.assert_allclose(result.values, V_STAR, rtol=0, atol=1e-9)
    np.testing.assert_array_equal(result.policy, OPTIMAL_POLICY)


def test_policy_iteration_converges_to_analytic_optimum() -> None:
    P, R, gamma = two_state_mdp()
    result = dp.policy_iteration(P, R, gamma)
    np.testing.assert_allclose(result.values, V_STAR, rtol=0, atol=1e-12)
    np.testing.assert_array_equal(result.policy, OPTIMAL_POLICY)


def test_value_and_policy_iteration_agree() -> None:
    P, R, gamma = two_state_mdp()
    vi = dp.value_iteration(P, R, gamma, tol=1e-10)
    pi = dp.policy_iteration(P, R, gamma)
    np.testing.assert_allclose(vi.values, pi.values, rtol=0, atol=1e-9)
    np.testing.assert_array_equal(vi.policy, pi.policy)


def test_optimal_value_is_the_maximum_over_policies() -> None:
    # Theorem 1.2 by enumeration on random MDPs (4 states, 3 actions, 81 deterministic
    # policies): the fixed point of T* is max_pi v_pi in every state, one greedy policy
    # attains it in all states at once, and stochastic policies do not exceed it.
    rng = np.random.default_rng(0)
    for _ in range(3):
        P = rng.dirichlet(np.full(4, 0.3), size=(4, 3))
        R = rng.normal(size=(4, 3))
        v_hat = dp.value_iteration(P, R, GAMMA, tol=1e-12).values
        all_values = [
            dp.policy_evaluation(np.array(policy), P, R, GAMMA)
            for policy in itertools.product(range(3), repeat=4)
        ]
        np.testing.assert_allclose(np.max(all_values, axis=0), v_hat, rtol=0, atol=1e-11)
        greedy = dp.policy_improvement(v_hat, P, R, GAMMA)
        v_greedy = dp.policy_evaluation(greedy, P, R, GAMMA)
        np.testing.assert_allclose(v_greedy, v_hat, rtol=0, atol=1e-11)
        for _ in range(20):
            stochastic = rng.dirichlet(np.ones(3), size=4)
            assert np.all(dp.policy_evaluation(stochastic, P, R, GAMMA) <= v_hat + 1e-11)


def test_policy_evaluation_closed_form() -> None:
    # Always-stay policy [stay, stay]; analytic v_pi = [0, 10] (Exercise 3).
    P, R, gamma = two_state_mdp()
    v_pi = dp.policy_evaluation(np.array([0, 0]), P, R, gamma, method="solve")
    np.testing.assert_allclose(v_pi, [0.0, 10.0], rtol=0, atol=1e-12)


def test_expectation_operator_on_a_stochastic_policy() -> None:
    # Uniform policy on the two-state MDP: v_A = 0.45 (v_A + v_B), v_B = 0.5 + v_A, so
    # v = [2.25, 2.75]. It is the fixed point of T^pi (Def. 1.4).
    P, R, gamma = two_state_mdp()
    uniform = np.full((2, 2), 0.5)
    v_pi = np.array([2.25, 2.75])
    Tv = dp.bellman_expectation_operator(v_pi, uniform, P, R, gamma)
    np.testing.assert_allclose(Tv, v_pi, rtol=0, atol=1e-12)
    solved = dp.policy_evaluation(uniform, P, R, gamma)
    np.testing.assert_allclose(solved, v_pi, rtol=0, atol=1e-12)


def test_policy_evaluation_solve_matches_iterative() -> None:
    P, R, gamma = two_state_mdp()
    policy = np.array([1, 0])  # the optimal policy
    v_solve = dp.policy_evaluation(policy, P, R, gamma, method="solve")
    v_iter = dp.policy_evaluation(policy, P, R, gamma, method="iterative", tol=1e-12)
    np.testing.assert_allclose(v_solve, v_iter, rtol=0, atol=1e-10)
    np.testing.assert_allclose(v_solve, V_STAR, rtol=0, atol=1e-12)  # optimal policy attains v_*


def test_iterative_policy_evaluation_raises_when_unconverged() -> None:
    # Five sweeps leave [3.10, 4.10] instead of [9, 10]: that must not be returned.
    P, R, gamma = two_state_mdp()
    with pytest.raises(RuntimeError):
        dp.policy_evaluation(OPTIMAL_POLICY, P, R, gamma, method="iterative", max_iter=5)


def test_optimality_operator_fixed_point() -> None:
    # T* v_* == v_* (Theorem 1.2 / Def. 1.6): the analytic optimum is a fixed point.
    P, R, gamma = two_state_mdp()
    TV, greedy = dp.bellman_optimality_operator(V_STAR, P, R, gamma)
    np.testing.assert_allclose(TV, V_STAR, rtol=0, atol=1e-12)
    np.testing.assert_array_equal(greedy, OPTIMAL_POLICY)


def test_operators_are_gamma_contractions() -> None:
    # ||T u - T v||_inf <= gamma ||u - v||_inf for arbitrary u, v (Theorem 1.3), for T* and
    # for T^pi with a stochastic policy (Exercise 1).
    P, R, gamma = two_state_mdp()
    policy = np.array([[0.3, 0.7], [0.6, 0.4]])
    rng = np.random.default_rng(0)
    for _ in range(200):
        u = rng.normal(size=2) * 10.0
        v = rng.normal(size=2) * 10.0
        bound = gamma * np.abs(u - v).max() + 1e-12
        Tu, _ = dp.bellman_optimality_operator(u, P, R, gamma)
        Tv, _ = dp.bellman_optimality_operator(v, P, R, gamma)
        assert np.abs(Tu - Tv).max() <= bound
        Tu = dp.bellman_expectation_operator(u, policy, P, R, gamma)
        Tv = dp.bellman_expectation_operator(v, policy, P, R, gamma)
        assert np.abs(Tu - Tv).max() <= bound


def test_residual_decreases_geometrically() -> None:
    # Consecutive Bellman residuals shrink by at most gamma (drives Cor. 1.1(2)).
    P, R, gamma = two_state_mdp()
    result = dp.value_iteration(P, R, gamma, tol=1e-12)
    residuals = result.residuals
    for k in range(1, len(residuals)):
        assert residuals[k] <= gamma * residuals[k - 1] + 1e-12


def test_certified_stopping_rule_meets_accuracy() -> None:
    # The tol argument is a true sup-norm error bound on the returned values
    # (Exercise 5): ||V - v_*||_inf < tol.
    P, R, gamma = two_state_mdp()
    eps = 1e-4
    result = dp.value_iteration(P, R, gamma, tol=eps)
    assert np.abs(result.values - V_STAR).max() < eps


def test_zero_discount_needs_one_sweep() -> None:
    # gamma = 0: v_*(s) = max_a r(s, a), and the stopping rule must not divide by gamma.
    P, R, _ = two_state_mdp()
    result = dp.value_iteration(P, R, 0.0)
    np.testing.assert_array_equal(result.values, [0.0, 1.0])
    assert result.n_iter == 1


def test_invalid_mdp_fails_fast() -> None:
    P, R, gamma = two_state_mdp()
    with pytest.raises(ValueError):
        dp.value_iteration(P, R, 1.0)  # gamma must be < 1
    bad_P = P.copy()
    bad_P[0, 0] = [0.7, 0.0]  # row no longer sums to 1
    with pytest.raises(ValueError):
        dp.value_iteration(bad_P, R, gamma)


@pytest.mark.tier2
def test_frozenlake_rewards_accumulate_over_outcomes() -> None:
    # Only the cell left of the goal (state 14) can reach it. Each of the actions down,
    # right, up slips into the goal with probability 1/3; left cannot.
    from frozenlake import frozenlake_mdp

    _, R = frozenlake_mdp(is_slippery=True)
    np.testing.assert_allclose(R[14], [0.0, 1 / 3, 1 / 3, 1 / 3], rtol=0, atol=1e-12)
    assert np.count_nonzero(R) == 3


@pytest.mark.tier2
def test_frozenlake_value_and_policy_iteration_agree() -> None:
    # Canonical-environment check against Gymnasium's FrozenLake (a core dependency).
    from frozenlake import frozenlake_mdp

    P, R = frozenlake_mdp(is_slippery=True)
    gamma = 0.99
    vi = dp.value_iteration(P, R, gamma, tol=1e-10)
    pi = dp.policy_iteration(P, R, gamma)
    np.testing.assert_allclose(vi.values, pi.values, rtol=0, atol=1e-6)
    # The VI solution is a fixed point of T*: zero Bellman residual.
    TV, _ = dp.bellman_optimality_operator(vi.values, P, R, gamma)
    assert np.abs(TV - vi.values).max() < 1e-6
    # The figure in Chapter 1: the largest value, 0.86, sits next to the goal; the four
    # holes and the goal have value 0.
    assert int(vi.values.argmax()) == 14
    assert vi.values[14] == pytest.approx(0.8628, abs=5e-5)
    np.testing.assert_array_equal(np.flatnonzero(vi.values == 0.0), [5, 7, 11, 12, 15])
