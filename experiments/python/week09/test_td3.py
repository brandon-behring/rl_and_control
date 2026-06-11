"""Correctness tests for the Week-9 TD3 companion.

Component tests for the TD3 pieces — target-policy-smoothing clipping, the clipped
double-Q (twin-minimum) target and its done masking, and the Polyak soft update — plus
a seeded Pendulum convergence check.

Run::

    PYTHONPATH=. pytest experiments/python/week09/test_td3.py -q
    PYTHONPATH=. pytest experiments/python/week09/test_td3.py -q -m tier1
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from td3 import Actor, Critic, smooth_target_action, soft_update, td3_target  # noqa: E402

pytestmark = pytest.mark.tier1


def test_smooth_target_action_clips() -> None:
    # Noise is clipped to [-noise_clip, noise_clip], then the action to [-max, max].
    next_action = torch.tensor([[1.9], [-1.9]])
    noise = torch.tensor([[1.0], [-1.0]])  # exceeds noise_clip=0.5
    out = smooth_target_action(next_action, noise, noise_clip=0.5, max_action=2.0)
    # 1.9 + clip(1.0)=0.5 -> 2.4 -> clamp 2.0; -1.9 + clip(-1.0)=-0.5 -> -2.4 -> -2.0
    assert torch.allclose(out, torch.tensor([[2.0], [-2.0]]))
    assert out.abs().max().item() <= 2.0 + 1e-6


def test_td3_target_uses_twin_minimum() -> None:
    # The bootstrap target uses min(Q1, Q2) and therefore never exceeds the single-Q1
    # target -- the clipped double-Q overestimation fix (Chapter 9 / Prop 6.1).
    torch.manual_seed(0)
    actor_t, critic_t = Actor(3, 1, 2.0), Critic(3, 1)
    n = 16
    s2, r, d = torch.randn(n, 3), torch.ones(n), torch.zeros(n)
    zero_noise = torch.zeros(n, 1)
    target = td3_target(r, s2, d, actor_t, critic_t, 0.99, 2.0, noise=zero_noise)
    with torch.no_grad():
        a2 = smooth_target_action(actor_t(s2), zero_noise, 0.5, 2.0)
        q1, q2 = critic_t(s2, a2)
    assert torch.allclose(target, r + 0.99 * (1 - d) * torch.min(q1, q2), atol=1e-6)
    assert torch.all(target <= r + 0.99 * (1 - d) * q1 + 1e-6)  # min <= Q1


def test_td3_target_done_mask() -> None:
    torch.manual_seed(1)
    actor_t, critic_t = Actor(3, 1, 2.0), Critic(3, 1)
    n = 8
    s2, r, d = torch.randn(n, 3), torch.full((n,), 2.0), torch.ones(n)
    target = td3_target(r, s2, d, actor_t, critic_t, 0.99, 2.0, noise=torch.zeros(n, 1))
    assert torch.allclose(target, r)  # terminal: no bootstrap


def test_soft_update_polyak() -> None:
    src, tgt = Critic(3, 1), Critic(3, 1)
    tau = 0.05
    p0 = next(tgt.parameters()).detach().clone()
    q0 = next(src.parameters()).detach().clone()
    soft_update(tgt, src, tau)
    assert torch.allclose(next(tgt.parameters()), (1 - tau) * p0 + tau * q0, atol=1e-6)


@pytest.mark.tier3  # 181s measured: 25k-step seeded TD3 Pendulum run
def test_td3_learns_pendulum_above_random() -> None:
    # Seeded TD3 run: the mean return over the last 10 episodes clears the ~-1200 random
    # baseline by a wide margin (Pendulum is solved around -150).
    pytest.importorskip("gymnasium")
    from td3 import train

    _actor, returns = train(total_steps=25_000, seed=0)
    assert len(returns) >= 10
    assert np.mean(returns[-10:]) > -500.0
