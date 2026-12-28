"""Correctness tests for the Week-6 DQN companion.

Following the repo's deep-RL convention: fast, deterministic component tests for the
pieces (replay buffer, target updates, the done-masked Bellman target, the Double-DQN
selection/evaluation split, the dueling value stream), numeric checks of the chapter's
claims (the max-overestimation of Prop. 6.1 and when it is strict, what the Double split
changes, what a target network can and cannot stabilize, the Huber minimizer, reward
clipping), plus one seeded simple-environment (CartPole) convergence check asserting the
agent learns far above the random-return baseline. Heavy pixel envs are a deferred
showcase, not graded.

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

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "week01"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "week05"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp  # noqa: E402
from baird import baird_features, run_baird  # noqa: E402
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


class _TableNet(torch.nn.Module):
    """A "network" that looks its action-values up by state index ``x[:, 0]``."""

    def __init__(self, table: list[list[float]]) -> None:
        super().__init__()
        self.table = torch.tensor(table)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.table[x[:, 0].long()]


def test_replay_buffer_circular_overwrite() -> None:
    buf = ReplayBuffer(capacity=3, obs_dim=2, rng=np.random.default_rng(0))
    for i in range(5):
        buf.add([float(i), 0.0], i % 2, float(i), [float(i + 1), 0.0], False)
    assert buf.size == 3  # capped at capacity
    stored_first = {buf.states[j, 0] for j in range(3)}
    assert stored_first == {2.0, 3.0, 4.0}  # the three most recent overwrote t0, t1


def test_replay_buffer_samples_whole_transitions() -> None:
    # Transition i is stored with s = (i, -i), a = i mod 4, r = i / 2, s' = s + 100 and
    # done for odd i, so every sampled row shows whether its five fields belong together.
    buf = ReplayBuffer(capacity=100, obs_dim=2, rng=np.random.default_rng(0))
    for i in range(50):
        buf.add([i, -i], i % 4, i / 2, [i + 100, -i + 100], bool(i % 2))
    s, a, r, s_next, d = buf.sample(400)
    assert s.shape == (400, 2) and a.dtype == torch.int64
    i = s[:, 0]
    assert torch.equal(s[:, 1], -i)
    assert torch.equal(a, i.long() % 4)
    assert torch.equal(r, i / 2)
    assert torch.equal(s_next, s + 100)
    assert torch.equal(d, i % 2)
    assert len(i.unique()) == 50  # only filled slots, and every one of them is reachable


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


def test_td_target_double_selects_online_and_evaluates_with_the_target_net() -> None:
    # State 0: online prefers action 0, target action 1. State 1: the reverse. Row 2 is
    # state 0 again but terminal, so it must not bootstrap.
    target = _TableNet([[1.0, 5.0], [7.0, 2.0]])
    online = _TableNet([[9.0, 2.0], [0.0, 3.0]])
    next_states, rewards = torch.tensor([[0.0], [1.0], [0.0]]), torch.tensor([1.0, 2.0, 3.0])
    dones = torch.tensor([0.0, 0.0, 1.0])
    args = (rewards, next_states, dones, target, 0.5)
    double = td_target(*args, online_net=online, double=True)
    plain = td_target(*args, online_net=online, double=False)
    assert torch.allclose(double, torch.tensor([1 + 0.5 * 1, 2 + 0.5 * 2, 3.0]))
    assert torch.allclose(plain, torch.tensor([1 + 0.5 * 5, 2 + 0.5 * 7, 3.0]))


def test_plain_minus_double_target_does_not_measure_overestimation() -> None:
    # Exercise 5: the plain target is a maximum, so it is never below the Double target,
    # whatever the true values are; right after a hard update the two coincide.
    torch.manual_seed(0)
    online, target = QNetwork(4, 3), QNetwork(4, 3)
    args = (torch.zeros(256), torch.randn(256, 4), torch.zeros(256), target, 0.99)
    gap = td_target(*args) - td_target(*args, online_net=online, double=True)
    assert gap.min() >= 0.0
    assert gap.max() > 0.01
    hard_update(target, online)
    assert torch.equal(td_target(*args), td_target(*args, online_net=online, double=True))


def test_max_overestimation_bias() -> None:
    # Prop 6.1: five actions of true value 0 with independent N(0, 1) errors. The expected
    # maximum of five standard normals is 1.16296.
    rng = np.random.default_rng(0)
    estimates = rng.normal(size=(20_000, 5))
    assert abs(estimates.max(axis=1).mean() - 1.16296) < 0.03


def test_when_the_overestimation_is_strict() -> None:
    # Prop 6.1: the bias is zero exactly when a mean-maximizing action attains the maximum
    # with probability one. Each row lists equally likely estimates of both action values.
    one_noisy_action = np.array([[0.0, 1.0], [0.0, -1.0]])  # true values (0, 0)
    assert np.array_equal(one_noisy_action.mean(axis=0), [0.0, 0.0])
    assert one_noisy_action.max(axis=1).mean() == 0.5  # strict with noise in one action only
    no_bias = (
        # true values (0.5, 0), same error
        [[1.5, 1.0], [-0.5, -1.0]],
        # true values (0, 0, 5): two independent errors that never reach the best action
        [[x, y, 5.0] for x in (-1.0, 1.0) for y in (-1.0, 1.0)],
        # true values (0, -0.5): the second action ties with the best one half of the time
        [[1.0, 1.0], [1.0, 0.0], [-1.0, -1.0], [-1.0, -2.0]],
    )
    for estimates in map(np.array, no_bias):
        assert estimates.max(axis=1).mean() == estimates.mean(axis=0).max()


def test_double_split_removes_the_bias_only_as_far_as_the_errors_are_independent() -> None:
    # Exercise 2: select with one estimate, evaluate with another whose errors have
    # correlation rho with the first. Five equal actions, then two unequal ones.
    rng = np.random.default_rng(0)
    rows = np.arange(40_000)
    select, other = rng.normal(size=(2, len(rows), 5))
    chosen = select.argmax(axis=1)
    for rho, bias in ((0.0, 0.0), (0.9, 0.9 * 1.16296), (1.0, 1.16296)):
        evaluate = rho * select + np.sqrt(1 - rho**2) * other
        assert abs(evaluate[rows, chosen].mean() - bias) < 0.02
    values = np.array([0.0, -0.5])
    chosen = (values + select[:, :2]).argmax(axis=1)
    assert (values + other[:, :2])[rows, chosen].mean() < -0.1  # independent: biased downward


def test_dueling_value_stream_is_the_mean_action_value() -> None:
    # The advantage mean is subtracted, so averaging Q over the actions leaves the value
    # stream, and the advantages differ from Q only by a constant per state.
    torch.manual_seed(0)
    net = DuelingQNetwork(4, 3)
    x = torch.randn(7, 4)
    q, hidden = net(x), net.trunk(x)
    assert q.shape == (7, 3)
    assert torch.allclose(q.mean(dim=1, keepdim=True), net.value(hidden), atol=1e-6)
    offset = q - net.advantage(hidden)
    assert torch.allclose(offset, offset[:, :1].expand(-1, 3), atol=1e-6)
    assert not torch.allclose(q.max(dim=1).values, net.value(hidden).squeeze(1), atol=1e-3)


def _growth_per_copy(copy_every: int) -> float:
    """Spectral radius, on the values, of one copy interval of Baird's iteration."""
    basis = np.eye(8)
    runs = [run_baird(n_iter=copy_every, theta0=e, target_update=copy_every) for e in basis]
    interval = np.stack([thetas[-1] for thetas, _norms, _A in runs], axis=1)
    phi = baird_features()
    return float(np.abs(np.linalg.eigvals(phi @ interval @ np.linalg.pinv(phi))).max())


def test_target_network_cures_bairds_counterexample() -> None:
    # gamma = 0.99, alpha = 0.01: copying the weights every 11 sweeps or more often still
    # diverges, every 12 sweeps converges. A long interval is one exact backup (rate gamma).
    assert all(_growth_per_copy(c) > 1.0 for c in (1, 2, 5, 11))
    assert all(_growth_per_copy(c) < 1.0 for c in (12, 20, 100))
    assert abs(_growth_per_copy(1000) - 0.99) < 1e-4


def test_target_network_cannot_cure_an_expanding_projected_backup() -> None:
    # Sutton & Barto Example 11.1 at eps = 0: values theta and 2 theta, both states move to
    # state 2. No copy interval gives a factor below 1, though every regression converges.
    gamma, alpha, features = 0.99, 0.01, np.array([1.0, 2.0])
    for copy_every in (1, 10, 100, 1000):
        theta = frozen = 1.0
        for _ in range(copy_every):
            theta += alpha * features @ (gamma * 2.0 * frozen - features * theta)
        assert theta > 1.0
    assert abs(theta - gamma * 6 / 5) < 1e-12  # the exact projected backup


def test_huber_minimizer_of_a_random_target_is_not_its_mean() -> None:
    # Target 0 with probability 0.9 and 10 with probability 0.1: mean 1, Huber minimizer 1/9.
    grid = torch.linspace(0.0, 2.0, 18_001, dtype=torch.float64)
    weights = {0.0: 0.9, 10.0: 0.1}
    for loss, minimizer in (
        (torch.nn.functional.mse_loss, 1.0),
        (torch.nn.functional.smooth_l1_loss, 1 / 9),
    ):
        risk = sum(
            w * loss(grid, torch.full_like(grid, y), reduction="none") for y, w in weights.items()
        )
        assert abs(float(grid[risk.argmin()]) - minimizer) < 1e-3


def test_reward_clipping_can_change_the_optimal_action() -> None:
    # State 0: action 0 ends the episode with reward 1; action 1 moves on to state 1, which
    # then pays 10. At gamma = 0.99 waiting is worth 9.9 > 1; with clipped rewards 0.99 < 1.
    P = np.zeros((3, 2, 3))
    P[0, 0, 2] = P[0, 1, 1] = 1.0
    P[1, :, 2] = P[2, :, 2] = 1.0
    R = np.array([[1.0, 0.0], [10.0, 10.0], [0.0, 0.0]])
    for rewards, waiting, action in ((R, 9.9, 1), (np.clip(R, -1.0, 1.0), 0.99, 0)):
        solution = dp.value_iteration(P, rewards, 0.99)
        assert abs(0.99 * solution.values[1] - waiting) < 1e-8
        assert solution.policy[0] == action


@pytest.mark.tier2
def test_random_policy_return_on_cartpole_is_about_22() -> None:
    # The baseline quoted in the chapter and used by the learning check below.
    import gymnasium as gym

    env, rng, returns = gym.make("CartPole-v1"), np.random.default_rng(0), []
    env.reset(seed=0)
    for _ in range(500):
        env.reset()
        steps, done = 0, False
        while not done:
            _obs, _reward, terminated, truncated, _info = env.step(int(rng.integers(2)))
            steps, done = steps + 1, terminated or truncated
        returns.append(steps)
    env.close()
    assert abs(np.mean(returns) - 22.2) < 2.0  # standard error 0.5


@pytest.mark.tier3  # 55s measured: 30k-step seeded CartPole training run
def test_dqn_learns_cartpole_above_random() -> None:
    # Seeded CartPole run: the mean return over the last 20 episodes must clear the
    # ~22 random-policy baseline by a wide margin (genuine learning, not "it runs").
    from dqn import train

    _net, returns = train(total_steps=30_000, seed=0, double=True)
    assert len(returns) > 20
    # Measured ~119 at seed 0; the 80 bar leaves wide margin for torch multi-thread
    # float non-determinism and DQN's late-training oscillation, while still being
    # unambiguous learning (random ~22).
    assert np.mean(returns[-20:]) > 80.0
