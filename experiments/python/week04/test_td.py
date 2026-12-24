"""Mathematical-correctness tests for the Week-4 temporal-difference companion.

These assert correctness against the Week-1 exact solvers, not merely that the code
runs:

* TD(0) prediction converges to the analytic ``v_pi`` (Prop. 4.1), its start values fade
  at the rate that Exercise 4 names, and one update gives the numbers of Exercise 3;
* n-step TD is TD(0) at ``n = 1``, bootstraps from the right state, and has a U-shaped
  error curve at a moderate step size (Exercise 5);
* at a fixed ``epsilon`` SARSA's limit on the cliff is the exact fixed point of the
  epsilon-greedy operator, one row above the edge, while Q-learning's is ``q_*`` along the
  edge (Prop. 4.2); for a small enough ``epsilon`` SARSA's fixed point is on the edge too;
* the learned values and routes agree with those fixed points, and an annealed run lowers
  ``epsilon`` linearly to 0.

Run::

    PYTHONPATH=. pytest experiments/python/week04/test_td.py -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "week01"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "week03"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp  # noqa: E402
import td  # noqa: E402
from cliffwalk import cliff_mdp, greedy_path  # noqa: E402
from randomwalk import random_walk_mdp, uniform_policy  # noqa: E402
from td import (  # noqa: E402
    epsilon_greedy_fixed_point,
    nstep_rms_errors,
    nstep_td_prediction,
    q_learning,
    sarsa,
    td0_prediction,
)

pytestmark = pytest.mark.tier1

GAMMA = 0.95
COLS = 6
EDGE, ONE_ROW_UP = 2, 1  # rows of the 4x6 cliff: row 3 holds the start, the cliff, the goal


def _highest_row(P: np.ndarray, Q: np.ndarray, start: int, goal: int) -> int:
    """Row index of the highest cell on the greedy route (2 = along the edge)."""
    path = greedy_path(P, Q, start, goal)
    assert path[-1] == goal  # the route arrives; it does not cycle
    return min(s // COLS for s in path)


def _chain(rewards: list[float]) -> tuple[np.ndarray, np.ndarray, np.ndarray, list[int]]:
    """A one-action chain 0 -> 1 -> ... -> terminal that pays ``rewards`` in turn."""
    n = len(rewards)
    P = np.zeros((n + 1, 1, n + 1))
    for s in range(n):
        P[s, 0, s + 1] = 1.0
    P[n, 0, n] = 1.0
    return P, np.array([[r] for r in [*rewards, 0.0]]), np.ones((n + 1, 1)), [n]


# --- prediction -----------------------------------------------------------------------


def test_one_td0_update_gives_the_numbers_of_exercise_3() -> None:
    # gamma = 0.9, alpha = 0.1, V(s) = 2, reward 1, V(s') = 3: delta = 1.7, V(s) <- 2.17.
    P, R, policy, terminals = _chain([1.0, 0.0])
    V0 = np.array([2.0, 3.0, 0.0])
    V = td0_prediction(
        P, R, policy, 0.9, terminals, 1, np.random.default_rng(0), 0.1, start=0, max_steps=1, V0=V0
    )
    assert abs((V[0] - 2.0) / 0.1 - 1.7) < 1e-12
    assert np.abs(V - np.array([2.17, 3.0, 0.0])).max() < 1e-12


@pytest.mark.tier2
def test_td0_prediction_matches_v_pi() -> None:
    # TD(0) with a Robbins--Monro (visit-count) step size converges to the exact
    # v_pi from the Week-1 linear solve (Prop. 4.1). At gamma = 0.5 the start values fade
    # fast enough for a tight bound (96 seeds: at most 0.0083).
    gamma = 0.5
    P, R, terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    v_exact = dp.policy_evaluation(policy, P, R, gamma)
    rng = np.random.default_rng(0)
    V = td0_prediction(P, R, policy, gamma, terminals, 20_000, rng, alpha=None)
    nonterminal = [1, 2, 3, 4, 5]
    assert np.abs(V[nonterminal] - v_exact[nonterminal]).max() < 0.02


@pytest.mark.tier2
def test_start_values_fade_slowly_with_the_visit_count_step() -> None:
    # Exercise 4: with the step 1/N(s) the flow V' = T V - V runs in the time log N(s). Its
    # slowest rate on the walk is 1 - gamma cos(pi/6) = 0.177 at gamma = 0.95, so ten times
    # as many episodes shrink the influence of the start values to 10^-0.177 = 0.66 of its
    # size. The same episodes from V0 = 1 and from V0 = 0 differ by that influence alone.
    P, R, terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    rate = np.linalg.eigvals(np.eye(5) - GAMMA * P.mean(axis=1)[1:6, 1:6]).real.min()
    assert abs(rate - (1 - 0.95 * np.cos(np.pi / 6))) < 1e-12

    def influence(n_episodes: int, seed: int) -> float:
        ones, zeros = (
            td0_prediction(
                P, R, policy, GAMMA, terminals, n_episodes, np.random.default_rng(seed), V0=V0
            )
            for V0 in (np.ones(7), np.zeros(7))
        )
        return float((ones - zeros)[1:6].mean())

    early, late = (np.mean([influence(n, seed) for seed in range(4)]) for n in (100, 1000))
    assert abs(late / early - 10**-rate) < 0.03  # 24 batches of 4 seeds: within 0.014


def test_nstep_with_n_1_is_td0() -> None:
    # G_{t:t+1} is the TD(0) target, so the same episodes give the same table.
    P, R, terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    args = (P, R, policy, GAMMA, terminals)
    V_td0 = td0_prediction(*args, 30, np.random.default_rng(3), alpha=0.2)
    V_n1 = nstep_td_prediction(*args, 1, 30, np.random.default_rng(3), alpha=0.2)[-1]
    assert np.abs(V_td0).max() > 0.1
    assert np.abs(V_n1 - V_td0).max() < 1e-12


def test_nstep_return_on_a_deterministic_chain() -> None:
    # Rewards 1, 2, 4 and gamma = 1/2; alpha = 1 replaces each value by its n-step return.
    P, R, policy, terminals = _chain([1.0, 2.0, 4.0])
    V0 = np.array([10.0, 20.0, 30.0, 0.0])
    expected = {
        1: [1 + 20 / 2, 2 + 30 / 2, 4, 0],  # r + gamma V(s')
        2: [1 + 2 / 2 + 30 / 4, 2 + 4 / 2, 4, 0],  # two rewards, then gamma^2 V(s'')
        3: [1 + 2 / 2 + 4 / 4, 2 + 4 / 2, 4, 0],  # the episode ends first: Monte Carlo
    }
    for n, values in expected.items():
        V = nstep_td_prediction(
            P, R, policy, 0.5, terminals, n, 1, np.random.default_rng(0), 1.0, start=0, V0=V0
        )[-1]
        assert np.abs(V - np.array(values)).max() < 1e-12


@pytest.mark.tier2
def test_nstep_error_is_u_shaped_at_a_moderate_step_size_only() -> None:
    # Exercise 5: five-state walk, RMS error averaged over the first 10 episodes. At
    # alpha = 0.4 an intermediate n beats both ends; at alpha = 0.05 Monte Carlo wins.
    P, R, terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    v_exact = dp.policy_evaluation(policy, P, R, GAMMA)
    monte_carlo = 10_000
    ns = [1, 2, 4, 8, monte_carlo]
    args = (v_exact, P, R, policy, GAMMA, terminals)
    moderate = nstep_rms_errors(ns, 0.4, *args)
    for n, error in {1: 0.25, 2: 0.20, monte_carlo: 0.26}.items():
        assert abs(moderate[n] - error) < 0.015
    assert moderate[2] < min(moderate[1], moderate[monte_carlo]) - 0.03
    small = nstep_rms_errors(ns, 0.05, *args)
    assert small[monte_carlo] < min(small[n] for n in ns[:-1]) - 0.005


# --- control: the exact fixed points on the cliff ---------------------------------------


def test_fixed_points_on_the_cliff_at_epsilon_0_and_01() -> None:
    # The two numbers of the cliff section. Q-learning's fixed point is q_*, worth -6.03
    # at the start along the edge. SARSA's at epsilon = 0.1 is worth -8.43, one row up.
    P, R, _terminals, start, goal = cliff_mdp(4, COLS)
    q_star = epsilon_greedy_fixed_point(P, R, GAMMA, epsilon=0.0)
    v_star = dp.value_iteration(P, R, GAMMA).values
    assert np.abs(q_star.max(axis=1) - v_star).max() < 1e-8
    assert abs(q_star[start].max() - (-6.0333)) < 1e-4
    assert _highest_row(P, q_star, start, goal) == EDGE
    q_soft = epsilon_greedy_fixed_point(P, R, GAMMA, epsilon=0.1)
    assert abs(q_soft[start].max() - (-8.4301)) < 1e-4
    assert _highest_row(P, q_soft, start, goal) == ONE_ROW_UP


def test_sarsa_fixed_point_is_on_the_edge_for_small_epsilon() -> None:
    # The safer route belongs to the fixed epsilon: the switch is at about 0.016.
    P, R, _terminals, start, goal = cliff_mdp(4, COLS)
    below = epsilon_greedy_fixed_point(P, R, GAMMA, epsilon=0.0155)
    above = epsilon_greedy_fixed_point(P, R, GAMMA, epsilon=0.0165)
    assert _highest_row(P, below, start, goal) == EDGE
    assert _highest_row(P, above, start, goal) == ONE_ROW_UP


def test_sarsa_fixed_point_is_the_best_policy_that_keeps_exploring() -> None:
    # The fixed point is q_pi of its own epsilon-greedy policy, and no other
    # epsilon-greedy policy (here: the one around q_*) is better in any state.
    P, R, terminals, _start, _goal = cliff_mdp(4, COLS)
    eps, (n_states, n_actions) = 0.1, R.shape

    def explore_around(Q: np.ndarray) -> np.ndarray:
        policy = np.full((n_states, n_actions), eps / n_actions)
        policy[np.arange(n_states), Q.argmax(axis=1)] += 1.0 - eps
        return dp.policy_evaluation(policy, P, R, GAMMA)

    q_soft = epsilon_greedy_fixed_point(P, R, GAMMA, eps)
    v_soft = explore_around(q_soft)
    assert np.abs(R + GAMMA * P @ v_soft - q_soft).max() < 1e-9
    v_edge = explore_around(epsilon_greedy_fixed_point(P, R, GAMMA, 0.0))
    assert np.all(v_soft >= v_edge - 1e-9)
    assert (v_soft - v_edge).max() > 1.0
    assert v_soft[terminals[0]] == 0.0


# --- control: what the learners reach ---------------------------------------------------


@pytest.mark.tier2
def test_learners_reach_their_fixed_points_at_fixed_epsilon() -> None:
    # Prop. 4.2 on the cliff: with epsilon held at 0.1, Q-learning learns q_* and the
    # route along the edge; SARSA learns the epsilon-greedy fixed point, one row up.
    P, R, terminals, start, goal = cliff_mdp(4, COLS)
    run = dict(n_episodes=12_000, start=start, alpha=0.05, epsilon=0.1)
    q_q = q_learning(P, R, GAMMA, terminals, rng=np.random.default_rng(0), **run)
    q_s = sarsa(P, R, GAMMA, terminals, rng=np.random.default_rng(0), **run)
    assert abs(q_q[start].max() - (-6.0333)) < 1e-3
    assert _highest_row(P, q_q, start, goal) == EDGE
    assert abs(q_s[start].max() - (-8.4301)) < 0.5  # met by 94 of 96 seeds
    assert _highest_row(P, q_s, start, goal) == ONE_ROW_UP


@pytest.mark.parametrize("learner", [sarsa, q_learning])
def test_annealed_epsilon_falls_linearly_to_zero(learner, monkeypatch) -> None:
    # With anneal=True, episode k of K explores with probability epsilon (1 - k / K).
    P, R, terminals, start, _goal = cliff_mdp(4, COLS)
    seen: list[float] = []
    choose = td._epsilon_greedy

    def record(Q: np.ndarray, s: int, epsilon: float, rng: np.random.Generator) -> int:
        seen.append(epsilon)
        return choose(Q, s, epsilon, rng)

    monkeypatch.setattr(td, "_epsilon_greedy", record)
    learner(P, R, GAMMA, terminals, 50, np.random.default_rng(0), start, epsilon=0.1, anneal=True)
    schedule = sorted(set(seen), reverse=True)
    assert seen == sorted(seen, reverse=True)
    assert np.allclose(schedule, 0.1 * (1 - np.arange(50) / 50), rtol=0, atol=1e-12)


@pytest.mark.tier2
def test_annealed_q_learning_is_optimal_and_annealed_sarsa_is_still_one_row_up() -> None:
    # Epsilon falls linearly to 0 over 20k episodes. Q-learning's greedy policy attains
    # v_*(start). SARSA is still on the longer route: the GLIE limit, where it would walk
    # along the edge as well, is far away (24 of 24 seeds end one row up).
    P, R, terminals, start, goal = cliff_mdp(4, COLS)
    v_star = dp.value_iteration(P, R, GAMMA).values[start]
    run = dict(n_episodes=20_000, start=start, anneal=True)
    q_q = q_learning(P, R, GAMMA, terminals, rng=np.random.default_rng(0), **run)
    q_s = sarsa(P, R, GAMMA, terminals, rng=np.random.default_rng(0), **run)
    v_q = dp.policy_evaluation(q_q.argmax(axis=1), P, R, GAMMA)[start]
    v_s = dp.policy_evaluation(q_s.argmax(axis=1), P, R, GAMMA)[start]
    assert abs(v_q - v_star) < 1e-9
    assert _highest_row(P, q_s, start, goal) == ONE_ROW_UP
    assert abs(v_s - (-7.3950)) < 1e-4  # two steps longer than the route along the edge


@pytest.mark.tier2
def test_q_learning_value_exceeds_sarsa_value_at_a_large_step_size() -> None:
    # The gap does not depend on a small step size: at alpha = 0.5 Q-learning's start value
    # is still higher by more than 1 (measured over 20 seeds: more than 2).
    P, R, terminals, start, _goal = cliff_mdp(4, COLS)
    run = dict(n_episodes=4000, start=start, alpha=0.5, epsilon=0.1)
    q_q = q_learning(P, R, GAMMA, terminals, rng=np.random.default_rng(0), **run)
    q_s = sarsa(P, R, GAMMA, terminals, rng=np.random.default_rng(0), **run)
    assert q_q[start].max() > q_s[start].max() + 1.0
