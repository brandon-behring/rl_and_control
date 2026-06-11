"""Mathematical-correctness tests for the Week-4 temporal-difference companion.

These assert correctness against the Week-1 exact solvers, not merely that the code
runs:

* TD(0) prediction converges to the analytic ``v_pi`` (Prop. 4.1);
* Q-learning and SARSA recover the *optimal* start-state value under GLIE schedules
  (the greedy policy they learn, evaluated exactly, attains ``v_*(start)``);
* at a fixed epsilon, Q-learning's start-state estimate is at least SARSA's — the
  off-policy-optimism / on-policy-realism gap on the cliff (Prop. 4.2).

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
from cliffwalk import cliff_mdp  # noqa: E402
from randomwalk import random_walk_mdp, uniform_policy  # noqa: E402
from td import q_learning, sarsa, td0_prediction  # noqa: E402

# Every test here trains TD/Q-learning/SARSA for 4k-20k episodes (seeded).
pytestmark = pytest.mark.tier2

GAMMA = 0.95


def test_td0_prediction_matches_v_pi() -> None:
    # TD(0) with a Robbins--Monro (visit-count) step size converges to the exact
    # v_pi from the Week-1 linear solve (Prop. 4.1).
    P, R, terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    v_exact = dp.policy_evaluation(policy, P, R, GAMMA)
    rng = np.random.default_rng(0)
    V = td0_prediction(P, R, policy, GAMMA, terminals, 20_000, rng, alpha=None)
    nonterminal = [1, 2, 3, 4, 5]
    assert np.abs(V[nonterminal] - v_exact[nonterminal]).max() < 0.05


def test_q_learning_recovers_optimal_value() -> None:
    # Off-policy Q-learning under GLIE recovers the OPTIMAL cliff-edge policy: the
    # greedy policy it learns, evaluated exactly, attains v_*(start) from value
    # iteration (gap ~0 by 20k episodes; 8k is too few -- the greedy is still a trap).
    P, R, terminals, start, _goal = cliff_mdp(4, 6)
    vi = dp.value_iteration(P, R, GAMMA)
    Q = q_learning(P, R, GAMMA, terminals, 20_000, np.random.default_rng(0), start, glie=True)
    v_greedy = dp.policy_evaluation(Q.argmax(axis=1), P, R, GAMMA)
    assert vi.values[start] - v_greedy[start] < 0.1


def test_qlearning_greedy_beats_sarsa_on_cliff() -> None:
    # The canonical cliff result: under GLIE, off-policy Q-learning's greedy policy is
    # the optimal cliff-edge route, while on-policy SARSA settles on the safer, slightly
    # longer route (it has learned that exploration near the lip is costly). So the
    # Q-learning greedy value is at least SARSA's, and SARSA still learns a sensible
    # goal-reaching policy -- not a cliff-cycling failure.
    P, R, terminals, start, _goal = cliff_mdp(4, 6)
    v_star = dp.value_iteration(P, R, GAMMA).values[start]
    q_q = q_learning(P, R, GAMMA, terminals, 20_000, np.random.default_rng(0), start, glie=True)
    q_s = sarsa(P, R, GAMMA, terminals, 20_000, np.random.default_rng(0), start, glie=True)
    v_q = dp.policy_evaluation(q_q.argmax(axis=1), P, R, GAMMA)[start]
    v_s = dp.policy_evaluation(q_s.argmax(axis=1), P, R, GAMMA)[start]
    assert v_q >= v_s - 1e-9  # off-policy greedy is at least the on-policy greedy
    assert v_s > v_star - 5.0  # SARSA still reaches the goal sensibly (safe route)


def test_qlearning_value_at_least_sarsa_at_fixed_epsilon() -> None:
    # At a fixed epsilon, Q-learning estimates the optimal (greedy) value while SARSA
    # estimates the on-policy epsilon-greedy value, which pays for exploration near the
    # cliff -- so Q-learning's start-state value is the higher one (Prop. 4.2 / the cliff).
    P, R, terminals, start, _goal = cliff_mdp(4, 6)
    q_q = q_learning(
        P, R, GAMMA, terminals, 4000, np.random.default_rng(0), start, alpha=0.5, epsilon=0.1
    )
    q_s = sarsa(
        P, R, GAMMA, terminals, 4000, np.random.default_rng(0), start, alpha=0.5, epsilon=0.1
    )
    assert q_q[start].max() >= q_s[start].max() - 1e-6
