"""Correctness tests for the Week-7 REINFORCE companion.

Component tests for the policy-gradient pieces — the returns-to-go, the expected-score
identity that underlies the baseline (Prop. 7.1), and a bandit where a baseline cuts
the gradient estimator's variance — plus a seeded CartPole convergence check.

Run::

    PYTHONPATH=. pytest experiments/python/week07/test_reinforce.py -q
    PYTHONPATH=. pytest experiments/python/week07/test_reinforce.py -q -m tier1
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reinforce import PolicyNetwork, compute_returns  # noqa: E402

pytestmark = pytest.mark.tier1


def test_compute_returns_matches_hand_calculation() -> None:
    # G_t = r_{t+1} + gamma G_{t+1}; for [1,2,3], gamma=0.5: [2.75, 3.5, 3.0].
    out = compute_returns([1.0, 2.0, 3.0], 0.5)
    assert np.allclose(out, [2.75, 3.5, 3.0])


def test_expected_score_is_zero() -> None:
    # Prop 7.1's mechanism: sum_a pi(a|s) grad_theta log pi(a|s) = 0.
    torch.manual_seed(0)
    policy = PolicyNetwork(4, 3)
    state = torch.randn(4)
    logp = torch.log_softmax(policy(state), dim=-1)
    probs = logp.exp().detach()
    weighted = None
    for a in range(3):
        grads = torch.autograd.grad(logp[a], policy.parameters(), retain_graph=True)
        flat = torch.cat([g.reshape(-1) for g in grads])
        contrib = probs[a] * flat
        weighted = contrib if weighted is None else weighted + contrib
    assert weighted.norm().item() < 1e-5


def test_baseline_reduces_gradient_variance() -> None:
    # Bandit (uniform softmax over 3 actions, rewards [2,1,0]): the REINFORCE gradient
    # estimator g = (onehot(a) - pi) * (reward[a] - b) has lower variance when the
    # baseline b = E_pi[reward] centers the weight (Prop. 7.1, a control variate).
    rng = np.random.default_rng(0)
    rewards = np.array([2.0, 1.0, 0.0])
    pi = np.full(3, 1.0 / 3.0)
    n = 20_000
    actions = rng.choice(3, size=n, p=pi)
    score = np.eye(3)[actions] - pi  # grad log pi(a) wrt logits
    b = float(pi @ rewards)  # = 1.0
    g_no = score * (rewards[actions] - 0.0)[:, None]
    g_yes = score * (rewards[actions] - b)[:, None]
    assert g_yes.var(axis=0).sum() < g_no.var(axis=0).sum()


@pytest.mark.tier3  # 103s measured: 600-episode seeded CartPole training run
def test_reinforce_learns_cartpole_above_random() -> None:
    # Seeded CartPole run with the value baseline: mean return over the last 50 episodes
    # must clear the ~22 random baseline by a wide margin (genuine learning).
    pytest.importorskip("gymnasium")
    from reinforce import train

    _policy, returns = train(total_episodes=600, seed=0, baseline=True)
    assert len(returns) >= 50
    assert np.mean(returns[-50:]) > 80.0
