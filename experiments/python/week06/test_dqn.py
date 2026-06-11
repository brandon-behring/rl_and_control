"""Correctness tests for the Week-6 DQN companion.

Following the repo's deep-RL convention: fast, deterministic component tests for the
pieces (replay buffer, target updates, the done-masked Bellman target, the Double-DQN
selection/evaluation split, the max-overestimation of Prop. 6.1), plus one seeded
simple-environment (CartPole) convergence check asserting the agent learns far above
the random-return baseline. Heavy pixel envs are a deferred showcase, not graded.

Run::

    PYTHONPATH=. pytest experiments/python/week06/test_dqn.py -q
    PYTHONPATH=. pytest experiments/python/week06/test_dqn.py -q -m tier1   # components only
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dqn import (  # noqa: E402
    DuelingQNetwork,
    QNetwork,
    ReplayBuffer,
    bootstrap_value,
    hard_update,
    soft_update,
    td_target,
)

pytestmark = pytest.mark.tier1


def test_replay_buffer_circular_overwrite() -> None:
    buf = ReplayBuffer(capacity=3, obs_dim=2, rng=np.random.default_rng(0))
    for i in range(5):
        buf.add([float(i), 0.0], i % 2, float(i), [float(i + 1), 0.0], False)
    assert buf.size == 3  # capped at capacity
    stored_first = {buf.states[j, 0] for j in range(3)}
    assert stored_first == {2.0, 3.0, 4.0}  # the three most recent overwrote t0, t1


def test_replay_buffer_sample_shapes() -> None:
    buf = ReplayBuffer(capacity=100, obs_dim=4, rng=np.random.default_rng(0))
    for i in range(50):
        buf.add(np.zeros(4), 1, 1.0, np.ones(4), bool(i % 2))
    s, a, r, s_next, d = buf.sample(16)
    assert s.shape == (16, 4) and s_next.shape == (16, 4)
    assert a.shape == (16,) and r.shape == (16,) and d.shape == (16,)
    assert a.dtype == torch.int64


def test_hard_update_copies_weights() -> None:
    online, target = QNetwork(4, 2), QNetwork(4, 2)
    # Initially different; after a hard update every parameter matches.
    hard_update(target, online)
    for tp, p in zip(target.parameters(), online.parameters(), strict=True):
        assert torch.allclose(tp, p)
    with torch.no_grad():
        next(online.parameters()).add_(1.0)  # perturb online
    assert not all(
        torch.allclose(tp, p)
        for tp, p in zip(target.parameters(), online.parameters(), strict=True)
    )


def test_soft_update_polyak() -> None:
    online, target = QNetwork(4, 2), QNetwork(4, 2)
    tau = 0.1
    p0 = next(target.parameters()).detach().clone()
    q0 = next(online.parameters()).detach().clone()
    soft_update(target, online, tau)
    expected = (1.0 - tau) * p0 + tau * q0
    assert torch.allclose(next(target.parameters()), expected, atol=1e-6)


def test_bootstrap_value_double_vs_plain() -> None:
    # Target prefers action 1 (value 5); online prefers action 0. Plain takes the
    # target's max (5); Double evaluates the online-selected action with the target (1).
    q_target = torch.tensor([[1.0, 5.0]])
    q_online = torch.tensor([[9.0, 2.0]])
    assert torch.allclose(bootstrap_value(q_target, double=False), torch.tensor([5.0]))
    assert torch.allclose(bootstrap_value(q_target, q_online, double=True), torch.tensor([1.0]))


def test_td_target_done_masking() -> None:
    torch.manual_seed(0)
    target = QNetwork(4, 2)
    next_states = torch.randn(8, 4)
    rewards = torch.ones(8)
    gamma = 0.99
    t_done = td_target(rewards, next_states, torch.ones(8), target, gamma)
    t_live = td_target(rewards, next_states, torch.zeros(8), target, gamma)
    assert torch.allclose(t_done, rewards)  # terminal: no bootstrap
    with torch.no_grad():
        boot = target(next_states).max(dim=1).values
    assert torch.allclose(t_live, rewards + gamma * boot)


def test_max_overestimation_bias() -> None:
    # Prop 6.1: with unbiased noisy estimates of equal true values, E[max] exceeds the
    # true max (here 0). E[max of 5 iid N(0,1)] ~ 1.16 > 0.
    rng = np.random.default_rng(0)
    estimates = rng.normal(size=(20_000, 5))  # true value 0 for every action
    assert estimates.max(axis=1).mean() > 0.3


def test_dueling_output_shape() -> None:
    net = DuelingQNetwork(4, 3)
    q = net(torch.randn(7, 4))
    assert q.shape == (7, 3)


@pytest.mark.tier3  # 55s measured: 30k-step seeded CartPole training run
def test_dqn_learns_cartpole_above_random() -> None:
    # Seeded CartPole run: the mean return over the last 20 episodes must clear the
    # ~22 random-policy baseline by a wide margin (genuine learning, not "it runs").
    pytest.importorskip("gymnasium")
    from dqn import train

    _net, returns = train(total_steps=30_000, seed=0, double=True)
    assert len(returns) > 20
    # Measured ~119 at seed 0; the 80 bar leaves wide margin for torch multi-thread
    # float non-determinism and DQN's late-training oscillation, while still being
    # unambiguous learning (random ~22).
    assert np.mean(returns[-20:]) > 80.0
