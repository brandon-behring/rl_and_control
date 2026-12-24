"""Mathematical-correctness tests for the Week-3 Monte Carlo companion.

These assert statistical correctness against the exact ``v_pi`` from the Week-1
linear solve, not merely that the code runs:

* first-visit MC converges to the analytic ``v_pi`` within a sampling tolerance
  (Prop. 3.1), and it averages the return from the *first* visit of an episode;
* ordinary importance sampling is unbiased, weighted IS is biased and consistent
  (Prop. 3.2);
* the exact variance of ordinary IS on the random walk falls or grows with the
  behaviour policy, and is infinite at large mismatch (Exercise 5);
* weighted IS has the lower variance when the behaviour policy makes the rewarded path
  rare, and the higher one when it favours that path moderately.

Run::

    PYTHONPATH=. pytest experiments/python/week03/test_mc.py -q
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "week01"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp  # noqa: E402
from mc import (  # noqa: E402
    first_visit_mc_prediction,
    first_visit_returns,
    generate_episode,
    off_policy_mc_value,
)
from randomwalk import random_walk_mdp, uniform_policy  # noqa: E402

# Most tests here are sampling-based (12k-40k episodes against an analytic value).
pytestmark = pytest.mark.tier2

GAMMA = 0.9
START = 3  # middle non-terminal of the 5-state walk (states 0..6)


def step_right_policy(n_states: int, q: float) -> np.ndarray:
    """The policy that steps right with probability ``q`` in every state."""
    return np.tile([1.0 - q, q], (n_states, 1))


def ordinary_is_variance(q: float) -> float:
    """Exact variance of ``rho * G`` for one episode of the 5-state walk from ``START``,
    when the target steps right with probability 1/2 and the behaviour policy with ``q``.

    The second moment ``M(s) = E_b[(rho G)^2 | s]`` solves ``M = c + gamma^2 W M`` on the
    non-terminal states, with ``W[s, s'] = sum_a target(a|s)^2 / b(a|s) P[s, a, s']`` and
    ``c[s] = sum_a target(a|s)^2 / b(a|s) R[s, a]^2``. There are no cross terms, because the
    only reward comes on the terminating step. ``M`` is finite iff the spectral radius of
    ``gamma^2 W`` is below 1.
    """
    P, R, _ = random_walk_mdp(5)
    target = uniform_policy(P.shape[0])
    weights = target**2 / step_right_policy(P.shape[0], q)
    inner = slice(1, 6)
    W = GAMMA**2 * np.einsum("sa,sat->st", weights, P)[inner, inner]
    if np.abs(np.linalg.eigvals(W)).max() >= 1.0:
        return math.inf
    second_moment = np.linalg.solve(np.eye(5) - W, (weights * R**2).sum(axis=1)[inner])
    v_exact = dp.policy_evaluation(target, P, R, GAMMA)[START]
    return float(second_moment[START - 1] - v_exact**2)


def test_first_visit_returns_on_a_fixed_episode() -> None:
    # Rewards 1, 2, 4 with state 0 visited at steps 0 and 2 (gamma = 1): the first visit
    # returns 7. The last visit would give 4 and the average over visits 5.5.
    assert first_visit_returns([(0, 1.0), (1, 2.0), (0, 4.0)], 1.0) == {0: 7.0, 1: 6.0}
    assert first_visit_returns([(0, 1.0), (1, 2.0), (0, 4.0)], 0.5) == {0: 3.0, 1: 4.0}
    # The same for state-action pairs, as Monte Carlo control uses it.
    steps = [((0, 1), 1.0), ((0, 0), 2.0), ((0, 1), 4.0)]
    assert first_visit_returns(steps, 1.0) == {(0, 1): 7.0, (0, 0): 6.0}


def test_first_visit_counts_once_per_episode() -> None:
    # One state that pays 1 per step and stops with probability 0.1: an episode visits it 10
    # times on average, and only the first visit counts. v = 1 / (1 - 0.9 * 0.9) = 5.263.
    P = np.zeros((2, 1, 2))
    P[0, 0] = [0.9, 0.1]
    P[1, 0, 1] = 1.0
    R = np.array([[1.0], [0.0]])
    policy = np.ones((2, 1))
    rng = np.random.default_rng(5)
    V, counts = first_visit_mc_prediction(P, R, policy, GAMMA, [1], 4_000, rng)
    assert counts[0] == 4_000
    assert V[0] == pytest.approx(1.0 / 0.19, abs=0.2)  # standard error 0.04


def test_unterminated_episode_raises() -> None:
    # A cut episode is not a sample of the return, so the sampler must not return it.
    P, R, terminals = random_walk_mdp(5)
    rng = np.random.default_rng(0)
    with pytest.raises(RuntimeError):
        generate_episode(P, R, uniform_policy(P.shape[0]), terminals, rng, START, max_steps=2)


def test_first_visit_mc_converges_to_analytic_value() -> None:
    # First-visit MC of the random policy matches the exact v_pi (Prop. 3.1).
    P, R, terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    v_exact = dp.policy_evaluation(policy, P, R, GAMMA)
    rng = np.random.default_rng(0)
    V, counts = first_visit_mc_prediction(P, R, policy, GAMMA, terminals, 25_000, rng)
    nonterminal = [1, 2, 3, 4, 5]
    assert np.all(counts[nonterminal] > 0)
    assert np.abs(V[nonterminal] - v_exact[nonterminal]).max() < 0.03


def test_single_episode_estimates_are_unbiased_for_ordinary_is_only() -> None:
    # Prop. 3.2 at the smallest sample size: the mean of 12,000 single-episode ordinary
    # estimates is within four standard errors of the exact value. The weighted estimate from
    # one episode is its plain return, so its mean is the value of the behaviour policy.
    P, R, terminals = random_walk_mdp(5)
    target = uniform_policy(P.shape[0])  # [0.5, 0.5]
    behavior = step_right_policy(P.shape[0], 0.6)  # rightward-biased, still covers target
    v_target = dp.policy_evaluation(target, P, R, GAMMA)[START]
    v_behavior = dp.policy_evaluation(behavior, P, R, GAMMA)[START]
    n = 12_000
    means = {}
    for weighted in (False, True):
        rng = np.random.default_rng(1)
        estimates = [
            off_policy_mc_value(
                P, R, target, behavior, GAMMA, terminals, START, 1, rng, weighted=weighted
            )
            for _ in range(n)
        ]
        means[weighted] = np.mean(estimates)
    standard_error = math.sqrt(ordinary_is_variance(0.6) / n)  # 0.0016
    assert abs(means[False] - v_target) < 4 * standard_error
    assert means[True] == pytest.approx(v_behavior, abs=0.012)
    assert means[True] - v_target > 0.1


def test_ratio_is_a_product_over_the_episode() -> None:
    # Exercise 3: the target always takes action 1, the behaviour policy is uniform. Three
    # on-target steps give rho = 2^3 = 8 and any other episode gives 0. The reward 1 comes on
    # the third step, so with gamma = 1 every single-episode estimate is 0 or 8.
    P = np.zeros((5, 2, 5))  # states 0, 1, 2; exits 3 (after three on-target steps) and 4
    for s in range(3):
        P[s, 1, s + 1] = 1.0
        P[s, 0, 4] = 1.0
    P[3, :, 3] = P[4, :, 4] = 1.0
    R = np.zeros((5, 2))
    R[2, 1] = 1.0
    target = step_right_policy(5, 1.0)
    rng = np.random.default_rng(6)
    estimates = [
        off_policy_mc_value(P, R, target, uniform_policy(5), 1.0, [3, 4], 0, 1, rng)
        for _ in range(200)
    ]
    assert set(estimates) == {0.0, 8.0}


def test_ordinary_is_needs_a_terminating_target() -> None:
    # Prop. 3.2 assumes that episodes terminate under the target as well. The target "always
    # stay" earns 1 per step for ever, so its value is 10. The uniform behaviour policy covers
    # it, but every finite episode ends with the other action: every ratio is 0, the ordinary
    # estimate is 0, and so is the weighted one, whose denominator is 0.
    P = np.zeros((2, 2, 2))
    P[0, 0, 0] = P[0, 1, 1] = 1.0  # action 0 stays, action 1 stops
    P[1, :, 1] = 1.0
    R = np.array([[1.0, 0.0], [0.0, 0.0]])
    stay = step_right_policy(2, 0.0)
    assert dp.policy_evaluation(stay, P, R, GAMMA)[0] == pytest.approx(10.0, abs=1e-12)
    for weighted in (False, True):
        rng = np.random.default_rng(7)
        estimate = off_policy_mc_value(
            P, R, stay, uniform_policy(2), GAMMA, [1], 0, 500, rng, weighted=weighted
        )
        assert estimate == 0.0


def test_weighted_importance_sampling_is_consistent() -> None:
    # Weighted IS is biased at finite N but converges to the exact value (Prop. 3.2).
    P, R, terminals = random_walk_mdp(5)
    target = uniform_policy(P.shape[0])
    behavior = step_right_policy(P.shape[0], 0.6)
    v_exact = dp.policy_evaluation(target, P, R, GAMMA)[START]
    rng = np.random.default_rng(2)
    est = off_policy_mc_value(
        P, R, target, behavior, GAMMA, terminals, START, 40_000, rng, weighted=True
    )
    assert abs(est - v_exact) < 0.03


def test_ordinary_is_variance_depends_on_the_direction_of_the_mismatch() -> None:
    # Exercise 5, exact: the target steps right (toward the reward) with probability 1/2 and
    # the behaviour policy with probability q.
    exact = {q: ordinary_is_variance(q) for q in (0.1, 0.2, 0.3, 0.4, 0.5, 0.7, 0.8, 0.9)}
    # Rewarded episodes made rarer: the variance only grows, and it is infinite at 0.1.
    assert exact[0.5] == pytest.approx(0.0949, abs=5e-5)
    assert exact[0.4] == pytest.approx(0.262, abs=5e-4)
    assert exact[0.3] == pytest.approx(0.850, abs=5e-4)
    assert exact[0.2] == pytest.approx(5.48, abs=5e-3)
    assert exact[0.1] == math.inf
    # Made more frequent: the variance first falls, and is infinite again at 0.9.
    assert exact[0.7] == pytest.approx(0.0056, abs=5e-5)
    assert exact[0.8] == pytest.approx(0.0201, abs=5e-5)
    assert exact[0.9] == math.inf


def _repeated_estimates(q: float, reps: int, episodes: int) -> tuple[np.ndarray, np.ndarray]:
    """``reps`` ordinary and weighted estimates of ``v_target(START)``, each pair computed
    from identical episodes (the same seed) under the behaviour policy with parameter ``q``."""
    P, R, terminals = random_walk_mdp(5)
    target, behavior = uniform_policy(P.shape[0]), step_right_policy(P.shape[0], q)

    def estimate(rep: int, weighted: bool) -> float:
        rng = np.random.default_rng(100 + rep)
        return off_policy_mc_value(
            P, R, target, behavior, GAMMA, terminals, START, episodes, rng, weighted=weighted
        )

    ordinary = np.array([estimate(rep, weighted=False) for rep in range(reps)])
    weighted = np.array([estimate(rep, weighted=True) for rep in range(reps)])
    return ordinary, weighted


def test_weighted_has_lower_variance_when_the_reward_path_is_rare() -> None:
    # The heavy-tailed regime the chapter warns about: the behaviour policy under-samples the
    # reward path, so the few reward-reaching trajectories carry large importance ratios and
    # ordinary IS swings, while weighted IS stays within the range of observed returns.
    ordinary, weighted = _repeated_estimates(q=0.2, reps=50, episodes=300)
    assert np.var(weighted) < np.var(ordinary)


def test_weighted_has_higher_variance_when_the_reward_path_is_frequent() -> None:
    # The other direction, in moderation: at q = 0.7 ordinary IS has less variance than
    # on-policy sampling, and normalizing by the ratios only adds noise. For a behaviour policy
    # that favours the reward path strongly (q = 0.9 above) the ordinary variance is infinite.
    ordinary, weighted = _repeated_estimates(q=0.7, reps=20, episodes=300)
    assert np.var(ordinary) < ordinary_is_variance(0.5) / 300
    assert np.var(weighted) > 10 * np.var(ordinary)


def test_weighted_error_is_mostly_bias_at_extreme_mismatch() -> None:
    # With q = 0.02 almost no episode reaches the reward, so nearly every weighted estimate
    # is 0: little variance, and a bias close to the whole value.
    P, R, _ = random_walk_mdp(5)
    v_exact = dp.policy_evaluation(uniform_policy(P.shape[0]), P, R, GAMMA)[START]
    _, weighted = _repeated_estimates(q=0.02, reps=20, episodes=300)
    assert np.mean(weighted) - v_exact < -0.9 * v_exact
    assert np.std(weighted) < 0.3 * v_exact


def test_blackjack_mc_control_sticks_on_twenty() -> None:
    # MC control on Gymnasium's Blackjack-v1 with natural=False has returns in {-1, 0, +1}
    # at gamma=1, so every learned action-value must lie in [-1, 1]. On a hard 20 the greedy
    # action is to stick (0) against each of the ten dealer cards.
    from blackjack import mc_control

    Q, policy = mc_control(n_episodes=20_000, epsilon=0.1, seed=0)
    assert len(policy) > 0
    all_q = np.concatenate([q for q in Q.values()])
    assert all_q.min() >= -1.0 - 1e-9
    assert all_q.max() <= 1.0 + 1e-9
    assert [policy[(20, dealer, False)] for dealer in range(1, 11)] == [0] * 10
