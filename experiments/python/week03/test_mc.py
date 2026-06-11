"""Mathematical-correctness tests for the Week-3 Monte Carlo companion.

These assert statistical correctness against the exact ``v_pi`` from the Week-1
linear solve, not merely that the code runs:

* first-visit MC converges to the analytic ``v_pi`` within a sampling tolerance
  (Prop. 3.1);
* ordinary importance sampling is unbiased and weighted IS is consistent (Prop. 3.2);
* weighted IS has strictly lower variance than ordinary IS on identical episodes.

Run::

    PYTHONPATH=. pytest experiments/python/week03/test_mc.py -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "week01"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp  # noqa: E402
from mc import first_visit_mc_prediction, off_policy_mc_value  # noqa: E402
from randomwalk import random_walk_mdp, uniform_policy  # noqa: E402

# Every test here is sampling-based (25k-40k episodes against an analytic value).
pytestmark = pytest.mark.tier2

GAMMA = 0.9
START = 3  # middle non-terminal of the 5-state walk (states 0..6)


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


def test_ordinary_importance_sampling_is_unbiased() -> None:
    # Ordinary IS estimate of v_target(start) from biased behavior data is unbiased:
    # averaged over many episodes it matches the exact value (Prop. 3.2).
    P, R, terminals = random_walk_mdp(5)
    target = uniform_policy(P.shape[0])  # [0.5, 0.5]
    behavior = np.tile([0.4, 0.6], (P.shape[0], 1))  # rightward-biased, still covers target
    v_exact = dp.policy_evaluation(target, P, R, GAMMA)[START]
    rng = np.random.default_rng(1)
    est = off_policy_mc_value(
        P, R, target, behavior, GAMMA, terminals, START, 40_000, rng, weighted=False
    )
    assert abs(est - v_exact) < 0.03


def test_weighted_importance_sampling_is_consistent() -> None:
    # Weighted IS is biased at finite N but converges to the exact value (Prop. 3.2).
    P, R, terminals = random_walk_mdp(5)
    target = uniform_policy(P.shape[0])
    behavior = np.tile([0.4, 0.6], (P.shape[0], 1))
    v_exact = dp.policy_evaluation(target, P, R, GAMMA)[START]
    rng = np.random.default_rng(2)
    est = off_policy_mc_value(
        P, R, target, behavior, GAMMA, terminals, START, 40_000, rng, weighted=True
    )
    assert abs(est - v_exact) < 0.03


def test_weighted_has_lower_variance_than_ordinary() -> None:
    # On identical episodes (same seed per repetition), weighted IS has lower variance
    # than ordinary IS in the heavy-tailed regime the chapter warns about: the behavior
    # under-samples the reward path, so the few reward-reaching trajectories carry large
    # importance ratios and ordinary IS swings, while weighted IS (normalized) is
    # bounded by the largest return (Prop. 3.2). Mild mismatch would NOT show this --
    # there ordinary IS is already low-variance and normalization noise can dominate.
    P, R, terminals = random_walk_mdp(5)
    target = uniform_policy(P.shape[0])
    behavior = np.tile([0.8, 0.2], (P.shape[0], 1))  # biased away from the reward terminal
    reps, episodes = 50, 300
    ordinary = np.empty(reps)
    weighted = np.empty(reps)
    for r in range(reps):
        ordinary[r] = off_policy_mc_value(
            P,
            R,
            target,
            behavior,
            GAMMA,
            terminals,
            START,
            episodes,
            np.random.default_rng(100 + r),
            weighted=False,
        )
        weighted[r] = off_policy_mc_value(
            P,
            R,
            target,
            behavior,
            GAMMA,
            terminals,
            START,
            episodes,
            np.random.default_rng(100 + r),
            weighted=True,
        )
    assert np.var(weighted) < np.var(ordinary)


def test_blackjack_mc_control_values_are_bounded() -> None:
    # Showcase sanity (runs only with Gymnasium): MC control on Blackjack-v1 with
    # natural=False has returns in {-1, 0, +1} at gamma=1, so every learned
    # action-value must lie in [-1, 1]. A real bound, not just "it runs".
    pytest.importorskip("gymnasium")
    from blackjack import mc_control

    Q, policy = mc_control(n_episodes=20_000, epsilon=0.1, seed=0)
    assert len(policy) > 0
    all_q = np.concatenate([q for q in Q.values()])
    assert all_q.min() >= -1.0 - 1e-9
    assert all_q.max() <= 1.0 + 1e-9
