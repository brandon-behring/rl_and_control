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
* Synchronous sweeps of evaluation and improvement converge from any start; the same
  steps taken one state at a time can cycle for ever (Williams & Baird, 1993).
* The residual of ``V`` bounds its error with the constant ``1/(1 - gamma)``, so
  prioritized sweeping with ``theta = eps (1 - gamma)`` meets accuracy ``eps``.
* Prioritized sweeping always updates the state with the largest current residual. On a
  sparse-reward grid it makes fewer value updates than a synchronous sweep schedule, and
  at accuracy 1e-3 more residual evaluations.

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


def _one_way_chain(n_states: int) -> tuple[np.ndarray, np.ndarray]:
    """One action: state ``i`` moves to ``i - 1``. State 0 absorbs, and entering it pays 1."""
    P = np.zeros((n_states, 1, n_states))
    P[0, 0, 0] = 1.0
    for s in range(1, n_states):
        P[s, 0, s - 1] = 1.0
    R = np.zeros((n_states, 1))
    R[1, 0] = 1.0
    return P, R


def test_gauss_seidel_matches_value_iteration() -> None:
    # Gauss--Seidel reaches the same fixed point as synchronous VI and PI (Thm 2.1).
    P, R = _grid()
    gs_values, _, _ = gauss_seidel_value_iteration(P, R, GAMMA, tol=1e-10)
    vi = dp.value_iteration(P, R, GAMMA, tol=1e-10)
    pi = dp.policy_iteration(P, R, GAMMA)
    np.testing.assert_allclose(gs_values, vi.values, rtol=0, atol=1e-9)
    np.testing.assert_allclose(gs_values, pi.values, rtol=0, atol=1e-9)


def test_gauss_seidel_updates_in_place() -> None:
    # Numbered outward from the goal, one in-place sweep carries the reward down the whole
    # chain and a second sweep confirms it. The synchronous sweep moves it one state per
    # sweep, and so does the in-place sweep in the reverse numbering.
    exact = np.array([0.0, 1.0, 0.9, 0.81, 0.729, 0.6561])
    P, R = _one_way_chain(6)
    values, sweeps, _ = gauss_seidel_value_iteration(P, R, 0.9)
    np.testing.assert_allclose(values, exact, rtol=0, atol=1e-12)
    assert sweeps == 2
    assert dp.value_iteration(P, R, 0.9).n_iter == 6
    values_rev, sweeps_rev, _ = gauss_seidel_value_iteration(P[::-1, :, ::-1], R[::-1], 0.9)
    np.testing.assert_allclose(values_rev, exact[::-1], rtol=0, atol=1e-12)
    assert sweeps_rev == 6


def test_zero_discount_needs_one_sweep() -> None:
    # gamma = 0: v_*(s) = max_a r(s, a), and the stopping rule must not divide by gamma.
    P, R = _grid()
    values, sweeps, _ = gauss_seidel_value_iteration(P, R, 0.0)
    np.testing.assert_array_equal(values, R.max(axis=1))
    assert sweeps == 1


@pytest.mark.tier2
def test_prioritized_sweeping_matches_optimum() -> None:
    # Prioritized sweeping converges to the same v_* as the reference solvers.
    P, R = _grid()
    ps_values, _, _ = prioritized_sweeping(P, R, GAMMA, theta=1e-10)
    pi = dp.policy_iteration(P, R, GAMMA)
    np.testing.assert_allclose(ps_values, pi.values, rtol=0, atol=1e-8)


def test_prioritized_sweeping_requeues_predecessors() -> None:
    # Only the state next to the goal has a residual at V = 0. Each update must wake the
    # one state that can reach the updated state, so five updates fill the chain. The 10
    # evaluations are 6 at the start and 4 predecessors.
    P, R = _one_way_chain(6)
    values, updates, evaluations = prioritized_sweeping(P, R, 0.9)
    np.testing.assert_allclose(values, [0.0, 1.0, 0.9, 0.81, 0.729, 0.6561], rtol=0, atol=1e-12)
    assert (updates, evaluations) == (5, 10)


def test_prioritized_sweeping_takes_the_largest_residual_first() -> None:
    # A -> B -> C (absorbing) with r_A = 1, r_B = 10. Backing up B first leaves A with one
    # update; first-in-first-out order would update A twice (3 updates in all).
    P = np.zeros((3, 1, 3))
    P[0, 0, 1] = P[1, 0, 2] = P[2, 0, 2] = 1.0
    R = np.array([[1.0], [10.0], [0.0]])
    values, updates, _ = prioritized_sweeping(P, R, 0.9)
    np.testing.assert_allclose(values, [10.0, 10.0, 0.0], rtol=0, atol=1e-12)
    assert updates == 2
    with pytest.raises(RuntimeError):
        prioritized_sweeping(P, R, 0.9, max_backups=1)  # A is still wrong: do not return


def test_prioritized_sweeping_acts_on_current_residuals() -> None:
    # A moves to B or D with probability 1/2 each; B and D move to the absorbing C. With
    # r = (4, -8, 0, 2), backing up B cuts the residual of A from 4 to 0.4, so D goes next and
    # A last: 3 updates. Acting on the first entry of A would update it before D and once
    # more after D (4 updates).
    P = np.zeros((4, 1, 4))
    P[0, 0, [1, 3]] = 0.5
    P[1:, 0, 2] = 1.0
    R = np.array([[4.0], [-8.0], [0.0], [2.0]])
    values, updates, _ = prioritized_sweeping(P, R, 0.9)
    np.testing.assert_allclose(values, [1.3, -8.0, 0.0, 2.0], rtol=0, atol=1e-12)
    assert updates == 3
    # A -> B -> C with r = (7.2, -8, 0): backing up B cancels the residual of A. One update is
    # enough, and the entry that A got at the start must not be used.
    P = np.zeros((3, 1, 3))
    P[0, 0, 1] = P[1, 0, 2] = P[2, 0, 2] = 1.0
    values, updates, _ = prioritized_sweeping(P, np.array([[7.2], [-8.0], [0.0]]), 0.9)
    np.testing.assert_allclose(values, [0.0, -8.0, 0.0], rtol=0, atol=1e-12)
    assert updates == 1
    # On this random MDP the largest residual is never tied, so the queue must make the same
    # updates as a search over all current residuals.
    rng = np.random.default_rng(6)
    P, R = rng.dirichlet(np.full(6, 0.3), size=(6, 2)), rng.normal(size=(6, 2))
    V, searched = np.zeros(6), 0
    while True:
        TV, _ = dp.bellman_optimality_operator(V, P, R, 0.9)
        residual = np.abs(TV - V)
        if residual.max() <= 1e-6:
            break
        s = int(residual.argmax())
        V[s] = TV[s]
        searched += 1
    values, updates, _ = prioritized_sweeping(P, R, 0.9, theta=1e-6)
    np.testing.assert_allclose(values, V, rtol=0, atol=1e-12)
    assert updates == searched


def test_residual_bound_constant() -> None:
    # ||V - v_*|| <= ||T*V - V|| / (1 - gamma). One state with r = 1 attains it: at V = 0 and
    # gamma = 0.5 the residual is 1 and the error is 2. The constant gamma / (1 - gamma) of
    # Chapter 1 belongs to the backed-up vector T*V, whose error here is 1.
    P, R, gamma = np.ones((1, 1, 1)), np.ones((1, 1)), 0.5
    v_star = dp.policy_iteration(P, R, gamma).values
    TV, _ = dp.bellman_optimality_operator(np.zeros(1), P, R, gamma)
    residual = np.abs(TV - 0.0).max()
    assert residual == 1.0
    assert np.abs(0.0 - v_star).max() == pytest.approx(residual / (1 - gamma), abs=1e-12)
    assert np.abs(TV - v_star).max() == pytest.approx(gamma * residual / (1 - gamma), abs=1e-12)
    # Both inequalities on the grid, from random vectors.
    P, R = _grid()
    v_star = dp.policy_iteration(P, R, GAMMA).values
    rng = np.random.default_rng(3)
    for _ in range(50):
        V = rng.normal(size=P.shape[0]) * 5.0
        TV, _ = dp.bellman_optimality_operator(V, P, R, GAMMA)
        residual = np.abs(TV - V).max()
        assert np.abs(V - v_star).max() <= residual / (1 - GAMMA) + 1e-9
        assert np.abs(TV - v_star).max() <= GAMMA * residual / (1 - GAMMA) + 1e-9


@pytest.mark.tier2
@pytest.mark.parametrize("gamma", [0.5, 0.95])
@pytest.mark.parametrize("eps", [1e-2, 1e-3])
def test_prioritized_sweeping_meets_target_accuracy(gamma: float, eps: float) -> None:
    # Stopping at residuals <= eps (1 - gamma) certifies sup-norm accuracy eps.
    P, R = gridworld_mdp(n_rows=10, n_cols=10, slip=0.2, step_cost=0.0, goal_reward=1.0)
    v_star = dp.policy_iteration(P, R, gamma).values
    values, _, _ = prioritized_sweeping(P, R, gamma, theta=eps * (1 - gamma))
    assert np.abs(values - v_star).max() <= eps
    if gamma == 0.5:
        # The larger threshold eps (1 - gamma) / gamma misses the target (1.2 to 1.35 eps).
        loose, _, _ = prioritized_sweeping(P, R, gamma, theta=eps * (1 - gamma) / gamma)
        assert np.abs(loose - v_star).max() > eps


@pytest.mark.tier2
def test_prioritized_sweeping_fewer_updates_more_evaluations() -> None:
    # The chapter's comparison at gamma = 0.95. On the 10x10 grid and at accuracy 1e-3
    # prioritized sweeping makes about 1,700 value updates against 4,300 synchronous backups,
    # and about 6,700 residual evaluations. The order among equal residuals does not change
    # these counts.
    def work(size: int, eps: float) -> tuple[int, int, int]:
        P, R = gridworld_mdp(n_rows=size, n_cols=size, slip=0.2, step_cost=0.0, goal_reward=1.0)
        _, updates, evaluations = prioritized_sweeping(P, R, GAMMA, theta=eps * (1 - GAMMA))
        return dp.value_iteration(P, R, GAMMA, tol=eps).n_iter * size**2, updates, evaluations

    assert work(10, 1e-3) == (4300, 1678, 6734)
    # The saving in updates widens slowly with the number of states and shrinks with eps.
    for size, eps, ratio in ((6, 1e-3, 2.3), (14, 1e-3, 2.8), (10, 1e-6, 1.8)):
        sync, updates, _ = work(size, eps)
        assert sync / updates == pytest.approx(ratio, abs=0.05)


def test_gauss_seidel_no_more_sweeps_than_synchronous() -> None:
    # On this grid (V_0 = 0, nonnegative rewards) Gauss--Seidel stops after no more sweeps
    # than synchronous VI at the same threshold. It is not so from every start: see below.
    P, R = _grid()
    _, gs_sweeps, _ = gauss_seidel_value_iteration(P, R, GAMMA, tol=1e-10)
    vi = dp.value_iteration(P, R, GAMMA, tol=1e-10)
    assert gs_sweeps <= vi.n_iter


def test_gauss_seidel_is_closer_from_a_monotone_start() -> None:
    # From V_0 <= T*V_0 (here V_0 = 0 with nonnegative rewards) every Gauss--Seidel iterate
    # lies between the synchronous iterate and v_*, state by state (Exercise 2).
    P, R = _grid()
    v_star = dp.policy_iteration(P, R, GAMMA).values
    sync = gs = np.zeros(P.shape[0])
    for _ in range(20):
        sync, _ = dp.bellman_optimality_operator(sync, P, R, GAMMA)
        gs, sweeps, _ = gauss_seidel_value_iteration(P, R, GAMMA, tol=np.inf, v_init=gs)
        assert sweeps == 1  # tol = inf: exactly one in-place sweep
        assert np.all(sync <= gs + 1e-12)
        assert np.all(gs <= v_star + 1e-12)


def test_gauss_seidel_can_be_worse_than_synchronous() -> None:
    # Exercise 2: one action, two states, all transition probabilities 1/2, rewards -1 and 1.
    # Then v_* = (-1, 1). The synchronous sweep from 0 is exact; the in-place sweep is not.
    P = np.full((2, 1, 2), 0.5)
    R = np.array([[-1.0], [1.0]])
    v_star = np.array([-1.0, 1.0])
    np.testing.assert_allclose(dp.policy_iteration(P, R, 0.9).values, v_star, rtol=0, atol=1e-12)
    sync, _ = dp.bellman_optimality_operator(np.zeros(2), P, R, 0.9)
    np.testing.assert_allclose(sync, v_star, rtol=0, atol=1e-12)
    gs, _, _ = gauss_seidel_value_iteration(P, R, 0.9, tol=np.inf)
    np.testing.assert_allclose(gs, [-1.0, 0.55], rtol=0, atol=1e-12)
    assert dp.value_iteration(P, R, 0.9, tol=1e-3).n_iter == 2
    assert gauss_seidel_value_iteration(P, R, 0.9, tol=1e-3)[1] == 45


def test_euclidean_contraction_can_diverge_in_place() -> None:
    # Why the sup norm matters (margin note at Theorem 2.1): 0.99 times a rotation by 120
    # degrees contracts Euclidean distances, but updating its two components in turn diverges.
    c, s = -0.5, np.sqrt(3.0) / 2.0
    M = 0.99 * np.array([[c, -s], [s, c]])
    assert np.linalg.norm(M, 2) == pytest.approx(0.99, abs=1e-12)
    first = np.array([M[0], [0.0, 1.0]])  # update component 1, keep component 2
    second = np.array([[1.0, 0.0], M[1]])  # then component 2, seeing the new component 1
    spectral_radius = np.abs(np.linalg.eigvals(second @ first)).max()
    assert spectral_radius == pytest.approx(1.569, abs=1e-3)


@pytest.mark.tier2  # 0.5s measured: about 9,800 updates from a random start to theta=1e-10
def test_async_converges_from_arbitrary_start() -> None:
    # Theorem 2.1 holds for any V_0, not just zero: seed with a random vector.
    P, R = _grid()
    rng = np.random.default_rng(0)
    v_init = rng.normal(size=P.shape[0]) * 5.0
    gs_values, _, _ = gauss_seidel_value_iteration(P, R, GAMMA, tol=1e-10, v_init=v_init)
    ps_values, _, _ = prioritized_sweeping(P, R, GAMMA, theta=1e-10, v_init=v_init.copy())
    pi = dp.policy_iteration(P, R, GAMMA)
    np.testing.assert_allclose(gs_values, pi.values, rtol=0, atol=1e-9)
    np.testing.assert_allclose(ps_values, pi.values, rtol=0, atol=1e-8)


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
        np.testing.assert_allclose(tv_shift, tv + GAMMA * c * ones, rtol=0, atol=1e-12)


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


# ── generalized policy iteration: sweeps versus single states ───────────────


def _williams_baird_ring() -> tuple[np.ndarray, np.ndarray]:
    """Figure 1 of Williams & Baird (1993): six states on a ring. Action 0 moves one state
    on and pays 1, action 1 moves two states on and pays 3."""
    P = np.zeros((6, 2, 6))
    for s in range(6):
        P[s, 0, (s - 1) % 6] = 1.0
        P[s, 1, (s - 2) % 6] = 1.0
    return P, np.tile([1.0, 3.0], (6, 1))


# One pass of their schedule, states numbered 1 to 6. Each pair evaluates the first state under
# its current action and then makes the second state greedy, so a pass has 12 steps and touches
# every state once in each way.
RING_PASS = [(1, 3), (4, 6), (2, 4), (5, 1), (3, 5), (6, 2)]


def _run_pass(
    V: np.ndarray, policy: np.ndarray, P: np.ndarray, R: np.ndarray, gamma: float
) -> list[np.ndarray]:
    """Apply one pass in place, one state at a time; return V after each evaluation."""
    history = []
    for evaluated, improved in RING_PASS:
        e, i = evaluated - 1, improved - 1
        V[e] = dp.action_values(V, P, R, gamma)[e, policy[e]]
        policy[i] = int(dp.action_values(V, P, R, gamma)[i].argmax())
        history.append(V.copy())
    return history


def test_single_state_policy_iteration_can_cycle() -> None:
    # Theorem 4.2.2 of Williams & Baird: from this start the values are back where they began
    # after two passes (24 steps), and the error is 20 after every step (v_* = 30).
    P, R = _williams_baird_ring()
    np.testing.assert_allclose(dp.policy_iteration(P, R, 0.9).values, 30.0, rtol=0, atol=1e-9)
    V = np.array([30.0, 30.0, 30.0, 10.0, 10.0, 10.0])
    policy = np.array([0, 0, 1, 1, 1, 0])
    V_start, policy_start = V.copy(), policy.copy()
    for _ in range(5):
        history = _run_pass(V, policy, P, R, 0.9) + _run_pass(V, policy, P, R, 0.9)
        for V_step in history:
            assert np.abs(V_step - 30.0).max() == pytest.approx(20.0, abs=1e-9)
        np.testing.assert_allclose(V, V_start, rtol=0, atol=1e-9)
        np.testing.assert_array_equal(policy, policy_start)


def test_single_state_policy_iteration_converges_from_a_monotone_start() -> None:
    # Theorem 4.2.6: the same schedule converges from V_0 <= T^{pi_0} V_0. Rewards are
    # nonnegative here, so V_0 = 0 qualifies under any policy.
    P, R = _williams_baird_ring()
    V, policy = np.zeros(6), np.array([0, 0, 1, 1, 1, 0])
    previous = V.copy()
    for _ in range(300):
        for V_step in _run_pass(V, policy, P, R, 0.9):
            assert np.all(V_step >= previous - 1e-12)  # the values never decrease
            previous = V_step
    np.testing.assert_allclose(V, 30.0, rtol=0, atol=1e-9)


def test_synchronous_sweeps_converge_from_any_start() -> None:
    # Full greedy improvement followed by one to six full evaluation sweeps, from random
    # starts and from the start that cycles above.
    rng = np.random.default_rng(4)

    def modified_policy_iteration(V: np.ndarray, P: np.ndarray, R: np.ndarray) -> np.ndarray:
        for _ in range(100):
            policy = dp.policy_improvement(V, P, R, 0.9)
            for _ in range(rng.integers(1, 7)):
                V = dp.bellman_expectation_operator(V, policy, P, R, 0.9)
        return V

    P, R = _williams_baird_ring()
    V = modified_policy_iteration(np.array([30.0, 30.0, 30.0, 10.0, 10.0, 10.0]), P, R)
    np.testing.assert_allclose(V, 30.0, rtol=0, atol=1e-9)
    for _ in range(3):
        P = rng.dirichlet(np.full(4, 0.3), size=(4, 3))
        R = rng.normal(size=(4, 3))
        V = modified_policy_iteration(rng.normal(size=4) * 50.0, P, R)
        exact = dp.policy_iteration(P, R, 0.9).values
        np.testing.assert_allclose(V, exact, rtol=0, atol=1e-9)


# ── counting the work, and the cost of a wrong model ────────────────────────


def test_iteration_count_carries_the_log_of_the_horizon() -> None:
    # Proposition 2.2 on one state with r = 1, where v_* = 1/(1 - gamma) and the bound is
    # attained: 44 and 688 sweeps to accuracy 0.1 at gamma = 0.9 and 0.99.
    P, R, eps = np.ones((1, 1, 1)), np.ones((1, 1)), 0.1
    ratio = []
    for gamma, expected in ((0.9, 44), (0.99, 688)):
        horizon = 1.0 / (1.0 - gamma)
        V, sweeps = np.zeros(1), 0
        while np.abs(V - horizon).max() > eps:
            V, _ = dp.bellman_optimality_operator(V, P, R, gamma)
            sweeps += 1
        assert sweeps == expected
        assert sweeps == int(np.ceil(np.log(horizon / eps) / np.log(1.0 / gamma)))
        assert sweeps <= horizon * np.log(horizon / eps) + 1.0
        ratio.append(sweeps / (horizon * np.log(1.0 / eps)))
    assert ratio[1] > 1.5 * ratio[0]  # horizon * log(1/eps) alone does not bound the count


def test_model_error_bound() -> None:
    # Exercise 5: rows wrong by at most delta in l1 and rewards by at most delta_r move the
    # fixed point by at most (delta_r + gamma delta ||v_*||) / (1 - gamma). On the default grid
    # of async_dp.py the bound is 5.7, and the largest change is 0.072.
    P, R = gridworld_mdp(n_rows=8, n_cols=8, slip=0.2)
    P_new, R_new = gridworld_mdp(n_rows=8, n_cols=8, slip=0.3)
    old, new = dp.policy_iteration(P, R, GAMMA), dp.policy_iteration(P_new, R_new, GAMMA)
    delta = np.abs(P_new - P).sum(axis=2).max()
    delta_r = np.abs(R_new - R).max()
    assert delta == pytest.approx(0.2, abs=1e-12)  # slip raised by 0.1 moves a row by 0.2
    bound = (delta_r + GAMMA * delta * np.abs(old.values).max()) / (1 - GAMMA)
    assert bound == pytest.approx(5.71, abs=0.01)
    fall = old.values - new.values
    assert fall.min() >= -1e-12
    assert fall.max() == pytest.approx(0.072, abs=5e-4)
    assert (old.values[0], new.values[0]) == pytest.approx((0.414, 0.349), abs=5e-4)
    # The arrows that change are ties or near ties: the old policy loses almost nothing.
    kept = dp.policy_evaluation(old.policy, P_new, R_new, GAMMA)
    assert np.abs(new.values - kept).max() < 2e-5
    # Two factors 1/(1 - gamma) are real: an absorbing state that pays 1 leaks with
    # probability delta/2 into one that pays 0. The change is 47.6, not the
    # gamma delta / (1 - gamma) = 0.1 of a single factor.
    gamma, delta = 0.999, 1e-4
    R = np.array([[1.0], [0.0]])
    P = np.eye(2)[:, None, :]
    P_new = P.copy()
    P_new[0, 0] = [1.0 - delta / 2, delta / 2]
    before = dp.policy_iteration(P, R, gamma).values[0]
    after = dp.policy_iteration(P_new, R, gamma).values[0]
    assert before - after == pytest.approx(47.57, abs=0.01)
    assert before - after <= gamma * delta * before / (1 - gamma)


def test_gridworld_rewards() -> None:
    # The step cost is charged on every move that does not enter the goal, slips included.
    P, R = gridworld_mdp(n_rows=3, n_cols=3, slip=0.3, step_cost=0.1, goal_reward=1.0)
    assert R[0, 1] == pytest.approx(-0.1, abs=1e-12)  # corner state 0, action right
    assert R[5, 2] == pytest.approx(0.7 * 1.0 - 0.3 * 0.1, abs=1e-12)  # state 5, down to the goal
    np.testing.assert_array_equal(R[8], 0.0)  # the goal absorbs without reward
    np.testing.assert_array_equal(P[8, :, 8], 1.0)
