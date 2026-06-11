"""Correctness tests for the Week-8 actor-critic / PPO companion.

Component tests for the math pieces — the GAE recursion against its closed-form
exponential sum and the lambda=1 telescoping identity (Prop 8.1), advantage
normalization, and the PPO clip's values and its zero gradient outside the clip
range — plus a seeded PPO CartPole convergence check.

Run::

    PYTHONPATH=. pytest experiments/python/week08/test_ppo.py -q
    PYTHONPATH=. pytest experiments/python/week08/test_ppo.py -q -m tier1
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ppo import compute_gae, normalize, ppo_clip_objective  # noqa: E402

pytestmark = pytest.mark.tier1

GAMMA, LAM = 0.99, 0.95


def test_gae_recursion_matches_closed_form() -> None:
    # With no terminations, GAE equals the exponential sum sum_l (gamma*lam)^l delta_{t+l}.
    rng = np.random.default_rng(0)
    n = 12
    rewards = rng.normal(size=n)
    values = rng.normal(size=n + 1)
    dones = np.zeros(n)
    delta = rewards + GAMMA * values[1:] - values[:-1]
    brute = np.array(
        [sum((GAMMA * LAM) ** k * delta[t + k] for k in range(n - t)) for t in range(n)]
    )
    assert np.allclose(compute_gae(rewards, values, dones, GAMMA, LAM), brute)


def test_gae_lambda_one_equals_returns_minus_values() -> None:
    # lambda=1 GAE telescopes to the (bootstrapped) return minus the value (Prop 8.1).
    rng = np.random.default_rng(1)
    n = 10
    rewards = rng.normal(size=n)
    values = rng.normal(size=n + 1)
    dones = np.zeros(n)
    adv = compute_gae(rewards, values, dones, GAMMA, lam=1.0)
    returns = np.zeros(n)
    g = values[n]  # bootstrap
    for t in range(n - 1, -1, -1):
        g = rewards[t] + GAMMA * g
        returns[t] = g
    assert np.allclose(adv + values[:n], returns)


def test_gae_done_resets_bootstrap() -> None:
    # A termination zeroes both the bootstrap and the recursion carry at that step.
    rewards = np.array([1.0, 1.0, 1.0])
    values = np.array([0.5, 0.5, 0.5, 0.5])
    dones = np.array([0.0, 1.0, 0.0])  # episode ends at t=1
    adv = compute_gae(rewards, values, dones, GAMMA, LAM)
    # At t=1 (done): delta = r - V = 1 - 0.5 = 0.5, no bootstrap, no carry.
    assert np.isclose(adv[1], 0.5)


def test_normalize_zero_mean_unit_std() -> None:
    z = normalize(torch.tensor([1.0, 2.0, 3.0, 4.0, 5.0]))
    assert abs(z.mean().item()) < 1e-6
    assert abs(z.std().item() - 1.0) < 1e-2


def test_ppo_clip_objective_values() -> None:
    eps = 0.2
    pos = torch.tensor([1.0])
    assert torch.allclose(ppo_clip_objective(torch.tensor([1.0]), pos, eps), torch.tensor([1.0]))
    assert torch.allclose(ppo_clip_objective(torch.tensor([1.5]), pos, eps), torch.tensor([1.2]))
    assert torch.allclose(ppo_clip_objective(torch.tensor([0.5]), pos, eps), torch.tensor([0.5]))
    neg = torch.tensor([-1.0])
    assert torch.allclose(ppo_clip_objective(torch.tensor([0.5]), neg, eps), torch.tensor([-0.8]))
    assert torch.allclose(ppo_clip_objective(torch.tensor([1.5]), neg, eps), torch.tensor([-1.5]))


def test_ppo_clip_gradient_zero_when_clipped() -> None:
    eps = 0.2
    adv = torch.tensor([1.0])
    # Inside the clip range: gradient w.r.t. ratio is the advantage.
    r_in = torch.tensor([1.0], requires_grad=True)
    ppo_clip_objective(r_in, adv, eps).sum().backward()
    assert torch.allclose(r_in.grad, torch.tensor([1.0]))
    # Clipped (advantage > 0, ratio > 1+eps): gradient is zero -- no push further.
    r_clip = torch.tensor([1.5], requires_grad=True)
    ppo_clip_objective(r_clip, adv, eps).sum().backward()
    assert torch.allclose(r_clip.grad, torch.tensor([0.0]))


@pytest.mark.tier3  # 19s measured: 40-update seeded PPO CartPole run
def test_ppo_learns_cartpole_above_random() -> None:
    # Seeded PPO run: the mean return over the last 20 episodes clears the ~22 random
    # baseline by a wide margin.
    pytest.importorskip("gymnasium")
    from ppo import train

    _net, returns = train(total_updates=40, seed=0, algo="ppo")
    assert len(returns) > 20
    # Measured ~130 at seed 0; 80 leaves margin for torch float non-determinism.
    assert np.mean(returns[-20:]) > 80.0
