"""Correctness tests for the Week-9 TD3 companion and the identities of Chapter 9.

Component tests for the TD3 pieces: target-policy-smoothing noise and its clip, the clipped
double-Q (twin-minimum) target and its done masking, the actor loss, and the Polyak soft
update. Exact checks of the chapter's statements: the deterministic policy gradient
(Theorem 9.1) and the state weighting it needs, the Boltzmann policy (Prop. 9.1) and its
KL-regularized form, when the soft Bellman equation is linear in ``exp(v / alpha)``, the
maximum-entropy LQR, and the bias of the twin minimum. A seeded Pendulum run checks learning.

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
from scipy.special import logsumexp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from td3 import (  # noqa: E402
    Actor,
    Critic,
    actor_loss,
    smooth_target_action,
    soft_update,
    td3_target,
)

pytestmark = pytest.mark.tier1


def test_smooth_target_action_clips() -> None:
    # Noise is clipped to [-noise_clip, noise_clip], then the action to [-max, max].
    next_action = torch.tensor([[1.9], [-1.9]])
    noise = torch.tensor([[1.0], [-1.0]])  # exceeds noise_clip=0.5
    out = smooth_target_action(next_action, noise, noise_clip=0.5, max_action=2.0)
    # 1.9 + clip(1.0)=0.5 -> 2.4 -> clamp 2.0; -1.9 + clip(-1.0)=-0.5 -> -2.4 -> -2.0
    assert torch.allclose(out, torch.tensor([[2.0], [-2.0]]))
    # Away from the action bound only the noise clip acts: 0 + clip(+-1) = +-0.5.
    out = smooth_target_action(torch.zeros(2, 1), noise, noise_clip=0.5, max_action=2.0)
    assert torch.allclose(out, torch.tensor([[0.5], [-0.5]]))


class _Echo(torch.nn.Module):
    """As an actor: the action 0. As a critic: twin values equal to the action."""

    def forward(self, s: torch.Tensor, a: torch.Tensor | None = None):
        return torch.zeros(len(s), 1) if a is None else (a.squeeze(-1), a.squeeze(-1))


def test_smoothing_noise_scales_with_the_action_bound() -> None:
    # policy_noise and noise_clip are fractions of max_action, as in the TD3 authors' code.
    # The echo critic turns the target into the smoothed action itself.
    n, echo = 64, _Echo()
    zeros = torch.zeros(n)

    def smoothed(max_action: float, policy_noise: float) -> torch.Tensor:
        torch.manual_seed(0)
        return td3_target(
            zeros, torch.zeros(n, 3), zeros, echo, echo, 1.0, max_action, policy_noise, 0.5
        )

    # Noise far below the clip: the same draws, scaled by the action bound.
    assert torch.allclose(smoothed(2.0, 0.01), 2.0 * smoothed(1.0, 0.01), atol=1e-7)
    assert smoothed(1.0, 0.01).std().item() == pytest.approx(0.01, rel=0.3)
    # Noise far above the clip: every action sits at the clip, half the action bound.
    assert torch.allclose(smoothed(2.0, 1e4).abs(), torch.ones(n))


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


def test_actor_loss_follows_the_critic_action_gradient() -> None:
    # The gradient of the loss is minus the batch mean of grad mu(s) grad_a Q1(s, mu(s)).
    torch.manual_seed(2)
    actor, critic, s = Actor(3, 1, 2.0, hidden=8), Critic(3, 1, hidden=8), torch.randn(5, 3)
    params = list(actor.parameters())
    grads = torch.autograd.grad(actor_loss(actor, critic, s), params)
    expected = [torch.zeros_like(p) for p in params]
    for state in s:
        action = actor(state[None]).detach().requires_grad_(True)
        (slope,) = torch.autograd.grad(critic(state[None], action)[0].sum(), action)
        jacobian = torch.autograd.grad(actor(state[None]).sum(), params)
        expected = [e - slope.item() * j / len(s) for e, j in zip(expected, jacobian, strict=True)]
    for g, e in zip(grads, expected, strict=True):
        assert torch.allclose(g, e, atol=1e-6)


def test_soft_update_polyak() -> None:
    src, tgt = Critic(3, 1), Critic(3, 1)
    tau = 0.05
    p0 = next(tgt.parameters()).detach().clone()
    q0 = next(src.parameters()).detach().clone()
    soft_update(tgt, src, tau)
    assert torch.allclose(next(tgt.parameters()), (1 - tau) * p0 + tau * q0, atol=1e-6)


def _dpg_on_a_random_problem(seed: int, gamma: float = 0.9, n: int = 4) -> tuple:
    """Gradient of ``J = E_{s ~ rho}[v(s)]`` and the formula of Theorem 9.1 for two weightings.

    Finite states, one action in R, smooth rewards and transitions, and a deterministic policy
    linear in two parameters that the states share.
    """
    rng = np.random.default_rng(seed)
    base, slope = torch.tensor(rng.normal(size=(2, n, n)))
    gain, target = torch.tensor(rng.normal(size=(2, n)))
    features, rho = torch.tensor(rng.normal(size=(n, 2))), torch.tensor(rng.dirichlet(np.ones(n)))
    theta = torch.tensor(rng.normal(size=2), requires_grad=True)
    eye = torch.eye(n, dtype=torch.double)

    def reward(a: torch.Tensor) -> torch.Tensor:
        return gain * a - 0.5 * (a - target) ** 2

    def transition(a: torch.Tensor) -> torch.Tensor:
        return torch.softmax(base + a[:, None] * slope, dim=1)

    mu = features @ theta
    v = torch.linalg.solve(eye - gamma * transition(mu), reward(mu))
    (gradient,) = torch.autograd.grad(rho @ v, theta)
    a = mu.detach().requires_grad_(True)
    q = reward(a) + gamma * transition(a) @ v.detach()
    (dq_da,) = torch.autograd.grad(q.sum(), a)
    # d(s) = sum_t gamma^t P(S_t = s | S_0 ~ rho, mu)
    visitation = torch.linalg.solve((eye - gamma * transition(a.detach())).T, rho)
    return gradient, features.T @ (visitation * dq_da), features.T @ (rho * dq_da)


def test_dpg_theorem_holds_with_the_discounted_visitation() -> None:
    # Theorem 9.1 against automatic differentiation of J. With rho in place of the visitation
    # the formula leaves out the change of q with theta, and is not the gradient.
    for seed in range(5):
        gradient, formula, truncated = _dpg_on_a_random_problem(seed)
        assert torch.allclose(formula, gradient, rtol=1e-10, atol=1e-12)
        assert (truncated - gradient).norm() > 0.05 * gradient.norm()


def test_dpg_exercise_1_chain() -> None:
    # s0 -> s1 -> end, r(s0,a) = -3a, r(s1,a) = -(a-1)^2, mu = theta = 0, gamma = 0.9, and
    # the start state is s0 or s1 with probability 1/2.
    theta = torch.tensor(0.0, dtype=torch.double, requires_grad=True)
    v1 = -((theta - 1.0) ** 2)
    v0 = -3.0 * theta + 0.9 * v1
    (0.5 * v0 + 0.5 * v1).backward()
    slopes = np.array([-3.0, 2.0])  # grad_a q at a = 0 in s0 and s1
    assert np.isclose(theta.grad.item(), 0.4, atol=1e-12)
    assert np.isclose(np.dot([0.5, 0.5 + 0.9 * 0.5], slopes), 0.4, atol=1e-12)  # visitation
    assert np.isclose(np.dot([0.5, 0.5], slopes), -0.5, atol=1e-12)  # rho itself: wrong sign


def test_dpg_theorem_for_deterministic_linear_dynamics() -> None:
    # Continuous states, x' = a x + b u, reward -(q x^2 + r u^2), and u = -k x. There is no
    # transition density; the value -P x^2 is smooth, and the formula is still the gradient.
    a, b, q, r, gamma, k, x0 = 1.1, 0.4, 1.0, 0.3, 0.95, 0.9, 1.5
    closed = a - b * k

    def cost(gain: float) -> float:
        return (q + r * gain**2) / (1 - gamma * (a - b * gain) ** 2)

    formula, x = 0.0, x0
    for t in range(2000):
        dq_du = 2 * r * k * x - 2 * gamma * cost(k) * b * closed * x  # grad_a q at u = -k x
        formula += gamma**t * -x * dq_du  # grad_k mu(x) = -x
        x *= closed
    gradient = -(cost(k + 1e-5) - cost(k - 1e-5)) / 2e-5 * x0**2
    assert np.isclose(formula, gradient, rtol=1e-8)


def _regularized_value(pi: np.ndarray, q: np.ndarray, alpha: float, reference) -> np.ndarray:
    """``E_pi[q] - alpha KL(pi || reference)``; with reference 1 this is the entropy form."""
    return (pi * q).sum(axis=-1) - alpha * (pi * np.log(pi / reference)).sum(axis=-1)


def test_boltzmann_policy_attains_the_soft_value_and_nothing_beats_it() -> None:
    # Prop. 9.1: pi* = exp(q/alpha) / Z with value alpha log sum exp(q/alpha).
    rng = np.random.default_rng(0)
    others = rng.dirichlet(np.ones(5), size=5000).clip(1e-300)
    for alpha in (0.1, 1.0, 5.0):
        q = rng.normal(size=5)
        soft_value = alpha * logsumexp(q / alpha)
        boltzmann = np.exp(q / alpha - logsumexp(q / alpha))
        assert np.isclose(_regularized_value(boltzmann, q, alpha, 1.0), soft_value, atol=1e-12)
        assert (_regularized_value(others, q, alpha, 1.0) <= soft_value + 1e-12).all()
    # alpha -> 0: the greedy policy and the ordinary maximum.
    greedy = np.exp(q / 1e-3 - logsumexp(q / 1e-3))
    assert np.allclose(greedy, np.eye(5)[q.argmax()], atol=1e-12)
    assert np.isclose(1e-3 * logsumexp(q / 1e-3), q.max(), atol=1e-12)


def test_kl_regularized_optimum_is_tilted_by_the_reference() -> None:
    # Maximizing E_pi[q] - alpha KL(pi || pi0) gives pi* proportional to pi0 exp(q/alpha).
    q, reference, alpha = np.array([1.0, 0.0, 0.5]), np.array([0.1, 0.6, 0.3]), 0.5
    boltzmann = np.exp(q / alpha - logsumexp(q / alpha))
    tilted = reference * np.exp(q / alpha)
    value, tilted = alpha * np.log(tilted.sum()), tilted / tilted.sum()
    others = np.random.default_rng(0).dirichlet(np.ones(3), size=5000).clip(1e-300)
    assert np.isclose(_regularized_value(tilted, q, alpha, reference), value, atol=1e-12)
    assert (_regularized_value(others, q, alpha, reference) <= value + 1e-12).all()
    # The policy of Prop. 9.1 is not the optimum for this reference ...
    assert _regularized_value(boltzmann, q, alpha, reference) < value - 0.1
    # ... and is the optimum for the uniform one, with the value lower by alpha log|A|.
    uniform_value = alpha * np.log((np.exp(q / alpha) / 3).sum())
    assert np.isclose(_regularized_value(boltzmann, q, alpha, 1 / 3), uniform_value, atol=1e-12)
    assert np.isclose(alpha * logsumexp(q / alpha) - uniform_value, alpha * np.log(3), atol=1e-12)


def test_uniform_reference_adds_a_constant_to_the_reward() -> None:
    # alpha H(pi) = alpha log|A| - alpha KL(pi || uniform) in every step.
    rng = np.random.default_rng(4)
    states, actions, alpha, gamma = 5, 3, 1.0, 0.9
    reward = rng.normal(size=(states, actions))
    transition = rng.dirichlet(np.ones(states), size=(states, actions))

    def solve(r: np.ndarray, p: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Soft value iteration for the entropy reward; ``p`` may leave out a final state."""
        v = np.zeros(len(p))
        for _ in range(250):
            q = r + gamma * p @ v
            v = alpha * np.logaddexp.reduce(q / alpha, axis=1)
        return v, np.exp((q - v[:, None]) / alpha)

    # A task without end: the values shift by alpha log|A| / (1 - gamma), the policy stays.
    shift = alpha * np.log(actions)
    (v_entropy, pi_entropy), (v_kl, pi_kl) = (solve(reward - c, transition) for c in (0.0, shift))
    assert np.allclose(v_entropy - v_kl, shift / (1 - gamma), atol=1e-9)
    assert np.allclose(pi_entropy, pi_kl, atol=1e-9)
    # A policy that can end the episode: staying pays 0, stopping pays 1. The constant matters.
    stay_or_stop, stays = np.array([[0.0, 1.0]]), np.array([[[1.0], [0.0]]])
    (_, with_entropy), (_, with_kl) = (
        solve(stay_or_stop - c, stays) for c in (0.0, alpha * np.log(2))
    )
    assert with_entropy[0, 1] < 0.25 and with_kl[0, 1] > 0.5  # the probability of stopping


def test_soft_bellman_equation_in_z_is_linear_only_in_special_cases() -> None:
    # z = exp(v/alpha) satisfies z(s) = sum_a e^{r(s,a)/alpha} prod_s' z(s')^{gamma p(s'|s,a)}.
    rng = np.random.default_rng(1)
    states, actions, alpha = 5, 3, 0.7
    reward = rng.normal(size=(states, actions))
    stochastic = rng.dirichlet(np.ones(states), size=(states, actions))
    deterministic = np.eye(states)[rng.integers(states, size=(states, actions))]

    def right_side(z: np.ndarray, gamma: float, transition: np.ndarray) -> np.ndarray:
        return (np.exp(reward / alpha) * np.prod(z ** (gamma * transition), axis=2)).sum(axis=1)

    # The soft value function, found by value iteration, solves it.
    v = np.zeros(states)
    for _ in range(400):
        v = alpha * logsumexp((reward + 0.9 * stochastic @ v) / alpha, axis=1)
    z = np.exp(v / alpha)
    assert np.allclose(right_side(z, 0.9, stochastic) / z, 1.0, atol=1e-10)

    # It is additive in z, as a linear equation is, only without a discount and with
    # deterministic transitions.
    x, y = np.exp(rng.normal(size=(2, states)))

    def defect(gamma: float, transition: np.ndarray) -> float:
        parts = right_side(x, gamma, transition) + right_side(y, gamma, transition)
        return float(np.abs(right_side(x + y, gamma, transition) - parts).max())

    assert defect(1.0, deterministic) < 1e-12
    assert min(defect(0.9, deterministic), defect(1.0, stochastic), defect(0.9, stochastic)) > 1e-3


def test_linearly_solvable_mdp() -> None:
    # Todorov's class: the controller picks the law u of the next state and pays alpha KL(u || p0).
    # Without a discount, z(s) = e^{r(s)/alpha} sum p0(s'|s) z(s'), a linear system.
    rng = np.random.default_rng(2)
    n, alpha = 6, 0.5
    p0 = rng.dirichlet(np.ones(n), size=n - 1)  # the last state is terminal, with value 0
    reward = -rng.uniform(0.1, 1.0, size=n - 1)
    weights = np.exp(reward / alpha)[:, None] * p0
    z = np.append(np.linalg.solve(np.eye(n - 1) - weights[:, :-1], weights[:, -1]), 1.0)
    v = alpha * np.log(z)
    # v solves the Bellman equation: the best law is p0 z / sum, and no other law beats it.
    laws = rng.dirichlet(np.ones(n), size=5000).clip(1e-300)
    for s in range(n - 1):
        best = p0[s] * z / (p0[s] @ z)
        assert np.isclose(reward[s] + _regularized_value(best, v, alpha, p0[s]), v[s], atol=1e-12)
        assert (reward[s] + _regularized_value(laws, v, alpha, p0[s]) <= v[s] + 1e-12).all()


def test_maximum_entropy_lqr_keeps_the_classical_mean_control() -> None:
    # One soft backup of V(x) = -P x^2 for x' = a x + b u, cost q x^2 + r u^2: for every alpha
    # the Boltzmann policy is Gaussian with mean -K x, and the quadratic part of the value is
    # the Riccati one. Only the variance alpha / (2 H) depends on alpha.
    a, b, q, r, gamma, p = 1.1, 0.4, 1.0, 0.3, 0.95, 1.0
    for _ in range(500):  # scalar discounted Riccati recursion
        h = r + gamma * b**2 * p
        gain = gamma * a * b * p / h
        p = q + gamma * a**2 * p - gain**2 * h
    for alpha in (0.01, 1.0, 10.0):
        soft_values = []
        for x in (0.0, 1.0, 2.0):
            spread = np.sqrt(alpha / (2 * h))
            u = np.linspace(-gain * x - 12 * spread, -gain * x + 12 * spread, 4001)
            action_value = -(q * x**2 + r * u**2) - gamma * p * (a * x + b * u) ** 2
            density = np.exp(action_value / alpha - logsumexp(action_value / alpha))
            assert np.isclose(density @ u, -gain * x, atol=1e-9)
            assert np.isclose(density @ (u + gain * x) ** 2, spread**2, rtol=1e-6)
            soft_values.append(alpha * logsumexp(action_value / alpha))
        curvature = soft_values[2] - 2 * soft_values[1] + soft_values[0]
        assert np.isclose(-curvature / 2, p, rtol=1e-8)


def test_twin_minimum_bias_depends_on_the_correlation() -> None:
    # Ten equally good actions of value 0; the first critic picks the action, as the actor does
    # for Q1. The minimum caps the overestimate. It underestimates when the two errors are
    # independent, and still overestimates when they are correlated.
    rng = np.random.default_rng(0)
    first_error = rng.normal(size=(20_000, 10)).max(axis=1)  # at the action that critic 1 picks
    fresh = rng.normal(size=20_000)

    def twin(correlation: float) -> np.ndarray:
        second_error = correlation * first_error + np.sqrt(1 - correlation**2) * fresh
        return np.minimum(first_error, second_error)

    assert first_error.mean() > 1.5
    assert (twin(0.5) <= first_error).all()
    assert twin(0.0).mean() < -0.02
    assert twin(0.5).mean() > 0.5


@pytest.mark.tier2  # 100 episodes of 200 steps, no learning
def test_random_policy_return_on_pendulum() -> None:
    # The random-policy return that the training run is compared with: about -1200.
    import gymnasium as gym

    env = gym.make("Pendulum-v1")
    env.action_space.seed(0)
    returns = []
    for episode in range(100):
        env.reset(seed=episode)
        total, done = 0.0, False
        while not done:
            _, reward, terminated, truncated, _ = env.step(env.action_space.sample())
            total, done = total + float(reward), terminated or truncated
        returns.append(total)
    env.close()
    assert abs(np.mean(returns) + 1200.0) < 100.0  # standard error about 30


@pytest.mark.tier2  # six episodes of random actions, no learning
def test_the_seed_fixes_the_random_start_of_a_run() -> None:
    # The first 1,000 actions come from the environment's action space, which has its own
    # generator. Two episodes of 200 steps contain nothing else.
    from td3 import train

    first, again, other = (train(total_steps=400, seed=seed)[1] for seed in (0, 0, 1))
    assert len(first) == 2
    assert first == again
    assert first != other


@pytest.mark.tier3  # 68s measured on a quiet machine: 10k-step seeded TD3 Pendulum run
@pytest.mark.timeout(900)  # up to 6 times slower on a busy one
def test_td3_learns_pendulum_above_random() -> None:
    # Seeded TD3 run: the mean return over the last 10 episodes clears the ~-1200 random
    # baseline by a wide margin (Pendulum is solved around -150). Measured -205 at seed 0 and
    # -390 to -125 at seeds 0-9.
    from td3 import train

    _actor, returns = train(total_steps=10_000, seed=0)
    assert len(returns) == 50
    assert np.mean(returns[-10:]) > -500.0
