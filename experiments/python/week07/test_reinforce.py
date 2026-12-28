"""Correctness tests for the Week-7 REINFORCE companion.

Component tests for the policy-gradient pieces: the returns-to-go, the loss, the factor
``gamma^t`` in the policy gradient theorem (Theorem 7.1), the expected-score identity behind
the baseline (Prop. 7.1), and what a baseline does to the mean and the variance of the
estimator. The expectations are exact sums over every action sequence, not samples. A seeded
CartPole run checks learning.

Run::

    PYTHONPATH=. pytest experiments/python/week07/test_reinforce.py -q
    PYTHONPATH=. pytest experiments/python/week07/test_reinforce.py -q -m tier1
"""

from __future__ import annotations

import itertools
import sys
from pathlib import Path

import numpy as np
import pytest
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reinforce import PolicyNetwork, compute_returns, reinforce_loss  # noqa: E402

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


def test_loss_gradient_is_the_weighted_score() -> None:
    # d(-loss)/d(logits_t) = gamma^t (G_t - b_t) (onehot(a_t) - pi_t), on fixed arrays.
    logits = torch.tensor([[0.3, -0.2], [1.0, 0.5], [-0.4, 0.8]], dtype=torch.double)
    logits.requires_grad_(True)
    actions = torch.tensor([0, 1, 1])
    returns = torch.tensor([2.75, 3.5, 3.0], dtype=torch.double)
    baseline = torch.tensor([1.0, 4.0, 0.5], dtype=torch.double)
    log_probs = torch.log_softmax(logits, dim=-1)[torch.arange(3), actions]
    reinforce_loss(log_probs, returns, baseline, gamma=0.5).backward()
    score = torch.eye(2, dtype=torch.double)[actions] - torch.softmax(logits.detach(), dim=-1)
    weights = torch.tensor([1.0, 0.5, 0.25], dtype=torch.double) * (returns - baseline)
    assert torch.allclose(-logits.grad, weights[:, None] * score, atol=1e-12)


def test_standardized_weights_of_an_episode_sum_to_zero() -> None:
    # d(-loss)/d(log_probs) is the weight of each step. The training loop standardizes it, so
    # an episode is not reinforced as a whole, with or without a learned baseline.
    returns = torch.tensor([9.0, 7.0, 4.0, 1.0], dtype=torch.double)
    for baseline in (None, torch.tensor([3.0, 1.0, 4.0, 1.0], dtype=torch.double)):
        log_probs = torch.full((4,), -0.7, dtype=torch.double, requires_grad=True)
        reinforce_loss(log_probs, returns, baseline, standardize=True).backward()
        assert abs(log_probs.grad.sum().item()) < 1e-12
        assert abs(log_probs.grad.std().item() - 1.0) < 1e-6
    one_step = torch.tensor([-0.7], requires_grad=True)
    reinforce_loss(one_step, torch.tensor([5.0]), standardize=True).backward()
    assert one_step.grad.item() == -5.0


def _two_step_chain(theta: torch.Tensor, gamma: float, outer_gamma: float) -> tuple[float, float]:
    """Exact gradient of J and exact mean of the REINFORCE estimator on a two-step chain.

    s0 -> s1 -> end, whatever the action. Action 1 costs 1 in s0 and pays 3/2 in s1; action 0
    pays nothing. Both states use action 1 with probability sigmoid(theta).
    """
    prob = torch.sigmoid(theta)
    (gradient,) = torch.autograd.grad(-prob + gamma * 1.5 * prob, theta)
    logp = torch.stack([torch.log(1 - torch.sigmoid(theta)), torch.log(torch.sigmoid(theta))])
    mean_loss = torch.zeros((), dtype=theta.dtype)
    for a0, a1 in itertools.product((0, 1), repeat=2):
        returns = torch.tensor(compute_returns([-1.0 * a0, 1.5 * a1], gamma), dtype=theta.dtype)
        loss = reinforce_loss(logp[[a0, a1]], returns, gamma=outer_gamma)
        mean_loss = mean_loss + (logp[a0] + logp[a1]).exp().detach() * loss
    (mean_gradient,) = torch.autograd.grad(-mean_loss, theta)
    return gradient.item(), mean_gradient.item()


def test_policy_gradient_theorem_needs_gamma_to_the_t() -> None:
    # Theorem 7.1 on the chapter's example: gamma = 1/2, both probabilities 1/2.
    theta = torch.zeros((), dtype=torch.double, requires_grad=True)
    gradient, with_factor = _two_step_chain(theta, gamma=0.5, outer_gamma=0.5)
    _, without_factor = _two_step_chain(theta, gamma=0.5, outer_gamma=1.0)
    assert np.isclose(gradient, -0.0625, atol=1e-12)
    assert np.isclose(with_factor, gradient, atol=1e-12)
    assert np.isclose(without_factor, 0.125, atol=1e-12)
    # J = -p/4 is worst at p = 1, and the update without the factor always raises p.
    for start in (-3.0, -1.0, 1.0, 3.0):
        theta = torch.tensor(start, dtype=torch.double, requires_grad=True)
        gradient, without_factor = _two_step_chain(theta, gamma=0.5, outer_gamma=1.0)
        assert gradient < 0 < without_factor
    # Without a discount the factor is 1 and nothing is lost.
    gradient, without_factor = _two_step_chain(theta, gamma=1.0, outer_gamma=1.0)
    assert np.isclose(without_factor, gradient, atol=1e-12)


def _bandit_mean_and_variance(probs: list[float], q: list[float], b: float) -> tuple:
    """Exact mean and total variance of ``grad log pi(A) (q(A) - b)`` for one decision.

    Two actions share one logistic parameter; more actions have one logit each.
    """
    if len(probs) == 2:
        theta = torch.tensor(np.log(probs[0] / probs[1]), requires_grad=True)
        logp = torch.stack([torch.nn.functional.logsigmoid(theta * s) for s in (1.0, -1.0)])
    else:
        theta = torch.tensor(np.log(probs), requires_grad=True)
        logp = torch.log_softmax(theta, dim=-1)
    weight = torch.tensor([b], dtype=torch.double)
    grads = []
    for a, q_a in enumerate(q):
        loss = reinforce_loss(logp[[a]], torch.tensor([q_a], dtype=torch.double), weight)
        grads.append(-torch.autograd.grad(loss, theta, retain_graph=True)[0].reshape(-1).numpy())
    pi, g = np.asarray(probs), np.stack(grads)
    mean = pi @ g
    return mean, float(pi @ (g**2).sum(axis=1) - mean @ mean)


@pytest.mark.parametrize(
    ("probs", "q", "best", "variances"),
    [
        # One logistic parameter: the value baseline (0.9) is worse than no baseline.
        ([0.9, 0.1], [1.0, 0.0], 0.1, (0.0009, 0.0576, 0.0)),
        # The same with an offset of 100: now the value baseline removes almost everything.
        ([0.9, 0.1], [101.0, 100.0], 100.1, (901.8009, 0.0576, 0.0)),
        # Uniform softmax: the squared score is the same for every action, so v = b*.
        ([1 / 3, 1 / 3, 1 / 3], [2.0, 1.0, 0.0], 1.0, (8 / 9, 2 / 9, 2 / 9)),
    ],
)
def test_baseline_keeps_the_mean_and_changes_the_variance(
    probs: list[float], q: list[float], best: float, variances: tuple[float, float, float]
) -> None:
    # Prop. 7.1: the mean is the same for every b. The variance is least at
    # b* = E[|score|^2 q] / E[|score|^2], which is the value only in special cases.
    value = float(np.dot(probs, q))
    mean_0, var_0 = _bandit_mean_and_variance(probs, q, 0.0)
    mean_v, var_v = _bandit_mean_and_variance(probs, q, value)
    mean_b, var_b = _bandit_mean_and_variance(probs, q, best)
    assert np.allclose(mean_v, mean_0, atol=1e-12) and np.allclose(mean_b, mean_0, atol=1e-12)
    assert np.allclose((var_0, var_v, var_b), variances, rtol=1e-9, atol=1e-10)
    for shift in (-0.05, 0.05):  # b* is the minimizer
        assert _bandit_mean_and_variance(probs, q, best + shift)[1] > var_b


@pytest.mark.tier2  # 800 episodes of about 22 steps, no learning
def test_random_policy_return_on_cartpole() -> None:
    # The random-policy return that Chapters 7 and 8 compare against: about 22.
    import gymnasium as gym

    env = gym.make("CartPole-v1")
    env.action_space.seed(0)
    lengths = []
    for episode in range(800):
        env.reset(seed=episode)
        steps, done = 0, False
        while not done:
            _, _, terminated, truncated, _ = env.step(env.action_space.sample())
            steps, done = steps + 1, terminated or truncated
        lengths.append(steps)
    env.close()
    assert abs(np.mean(lengths) - 22.0) < 1.5  # standard error about 0.4


@pytest.mark.tier3  # 32s measured: 300-episode seeded CartPole training run
def test_reinforce_learns_cartpole_above_random() -> None:
    # Seeded CartPole run with the value baseline: the mean return over the last 50 episodes
    # against ~22 for a random policy. Measured 488 at seed 0 and 437 to 488 at seeds 0-3.
    from reinforce import train

    _policy, returns = train(total_episodes=300, seed=0, baseline=True)
    assert len(returns) == 300
    assert np.mean(returns[-50:]) > 250.0
