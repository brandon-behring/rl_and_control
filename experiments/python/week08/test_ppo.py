"""Correctness tests for the Week-8 actor-critic / PPO companion.

Component tests for the math pieces: the GAE recursion against its closed-form exponential
sum, the lambda=1 telescoping identity (Prop 8.1) and the bias of the policy gradient that
GAE gives; advantage normalization; the PPO clip's values, where its gradient is zero and
where it is not, and that it does not bound the KL divergence; the time limit of an episode;
and the size of the value loss on the layers that the critic shares with the policy. Seeded
CartPole runs check learning.

Run::

    PYTHONPATH=. pytest experiments/python/week08/test_ppo.py -q
    PYTHONPATH=. pytest experiments/python/week08/test_ppo.py -q -m tier1
"""

from __future__ import annotations

import itertools
import sys
from functools import cache
from pathlib import Path

import gymnasium as gym
import numpy as np
import pytest
import torch
from torch.distributions import Categorical

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ppo import (  # noqa: E402
    ActorCritic,
    Rollout,
    approx_kl,
    collect_rollout,
    compute_gae,
    critic_loss,
    normalize,
    policy_objective,
    ppo_clip_objective,
    train,
    update,
)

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


def test_gae_exercise_3() -> None:
    # The numbers of Exercise 8.3: zero values make the rewards equal the TD residuals.
    adv = compute_gae([1.0, 0.5, -0.2], np.zeros(4), [0.0, 0.0, 1.0], GAMMA, LAM)
    assert np.allclose(adv, [1.2933, 0.3119, -0.2], atol=5e-5)


def _policy_gradient_from_gae(lam: float, critic_error: float) -> tuple[np.ndarray, np.ndarray]:
    """Exact gradient of J, and exact mean of ``sum_t gamma^t score_t GAE_t``.

    A random problem with two states, two actions, three decisions and one parameter vector
    shared by the states. The mean is a sum over every trajectory. The critic is the exact
    value function plus ``critic_error`` times a fixed random function of time and state.
    """
    rng = np.random.default_rng(3)
    horizon, gamma, start = 3, 0.9, np.array([0.3, 0.7])
    transition, reward = rng.dirichlet(np.ones(2), size=(2, 2)), rng.normal(size=(2, 2))
    features = rng.normal(size=(2, 2, 2))
    theta = torch.tensor(rng.normal(size=2), requires_grad=True)
    policy = torch.softmax(torch.tensor(features) @ theta, dim=-1)
    value = [torch.zeros(2, dtype=torch.double)]
    for _ in range(horizon):
        q = torch.tensor(reward) + gamma * torch.tensor(transition) @ value[0]
        value.insert(0, (policy * q).sum(dim=-1))
    (gradient,) = torch.autograd.grad(torch.tensor(start) @ value[0], theta)

    pi = policy.detach().numpy()
    score = features - np.einsum("sa,sak->sk", pi, features)[:, None, :]
    critic = torch.stack(value[:horizon]).detach().numpy()
    critic = critic + critic_error * rng.normal(size=critic.shape)
    mean = np.zeros(2)
    for states in itertools.product((0, 1), repeat=horizon):
        for actions in itertools.product((0, 1), repeat=horizon):
            prob = start[states[0]] * np.prod(
                [pi[s, a] for s, a in zip(states, actions, strict=True)]
            )
            prob *= np.prod([transition[states[t], actions[t], states[t + 1]] for t in (0, 1)])
            rewards = [reward[s, a] for s, a in zip(states, actions, strict=True)]
            values = [critic[t, s] for t, s in enumerate(states)] + [0.0]
            adv = compute_gae(rewards, values, [0.0, 0.0, 1.0], gamma, lam)
            for t in range(horizon):
                mean += prob * gamma**t * adv[t] * score[states[t], actions[t]]
    return gradient.numpy(), mean


def test_gae_bias_comes_only_from_the_critic() -> None:
    # lambda = 1 with returns to the end of the episode: no bias, whatever the critic.
    gradient, mean = _policy_gradient_from_gae(lam=1.0, critic_error=5.0)
    assert np.allclose(mean, gradient, atol=1e-12)
    # lambda < 1: no bias with an exact critic, and a bias with a wrong one.
    for lam in (0.0, 0.5, 0.95):
        gradient, mean = _policy_gradient_from_gae(lam, critic_error=0.0)
        assert np.allclose(mean, gradient, atol=1e-12)
        gradient, mean = _policy_gradient_from_gae(lam, critic_error=5.0)
        assert np.linalg.norm(mean - gradient) > 1e-3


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


@pytest.mark.parametrize(
    ("advantage", "ratio", "gradient"),
    [
        (1.0, 1.0, 1.0),  # inside the range: the gradient is the advantage
        (1.0, 1.5, 0.0),  # flat: moving on would raise the objective
        (-1.0, 0.5, 0.0),  # flat: moving on would raise the objective
        (1.0, 0.5, 1.0),  # outside, but on the side that lowers the objective
        (-1.0, 1.5, -1.0),  # outside, but on the side that lowers the objective
    ],
)
def test_ppo_clip_is_flat_only_on_the_side_that_would_raise_it(
    advantage: float, ratio: float, gradient: float
) -> None:
    rho = torch.tensor([ratio], requires_grad=True)
    ppo_clip_objective(rho, torch.tensor([advantage]), 0.2).sum().backward()
    assert rho.grad.item() == gradient


def test_clip_objective_does_not_bound_the_kl() -> None:
    # Chapter 8's example: one state, two actions, pi_old = (1/2, 1/2), advantages +1 and -1.
    old = torch.tensor([0.5, 0.5], dtype=torch.double)
    advantage = torch.tensor([1.0, -1.0], dtype=torch.double)

    def objective_and_kl(p: float) -> tuple[float, float]:
        new = torch.tensor([p, 1.0 - p], dtype=torch.double)
        objective = (old * ppo_clip_objective(new / old, advantage, 0.2)).sum()
        return objective.item(), (old * (old / new).log()).sum().item()

    # The maximum 0.2 is reached at p = 0.6 and held up to p = 1 ...
    assert max(objective_and_kl(p)[0] for p in np.linspace(0.01, 0.99, 99)) <= 0.2 + 1e-12
    for p in (0.6, 0.8, 0.99, 1.0 - 1e-6, 1.0 - 1e-12):
        assert np.isclose(objective_and_kl(p)[0], 0.2, atol=1e-12)
    # ... while the KL divergence grows from 0.02 without limit.
    assert np.isclose(objective_and_kl(0.6)[1], 0.0204, atol=5e-5)
    assert objective_and_kl(1.0 - 1e-6)[1] > 6.0
    assert objective_and_kl(1.0 - 1e-12)[1] > 13.0


def test_policy_objective_uses_new_over_old() -> None:
    # Ratios 1.2 and 0.6, advantage 1, eps 0.1: min(1.2, 1.1) and min(0.6, 0.9).
    new, old = torch.log(torch.tensor([0.6, 0.3])), torch.log(torch.tensor([0.5, 0.5]))
    ones = torch.ones(2)
    assert np.isclose(policy_objective(new, old, ones, "ppo", 0.1).item(), (1.1 + 0.6) / 2)
    # At the old policy PPO and A2C have the same gradient: the score weighted by A.
    advantage = torch.tensor([2.0, -3.0])
    for algo in ("ppo", "a2c"):
        logp = old.clone().requires_grad_(True)
        policy_objective(logp, old, advantage, algo).backward()
        assert torch.allclose(logp.grad, advantage / 2)


def test_approx_kl_is_the_kl_from_old_to_new() -> None:
    # Actions 0, 1, 1, 1 occur in the proportions of pi_old = (1/4, 3/4), so the sample mean
    # is the exact KL(pi_old || pi_new).
    pi_old, pi_new = torch.tensor([0.25, 0.75]), torch.tensor([0.5, 0.5])
    actions = torch.tensor([0, 1, 1, 1])
    kl = (pi_old * (pi_old / pi_new).log()).sum().item()
    assert np.isclose(approx_kl(pi_new.log()[actions], pi_old.log()[actions]), kl, atol=1e-6)


def _random_batch(net: ActorCritic, n: int = 256) -> Rollout:
    states, actions = torch.randn(n, 4), torch.randint(0, 2, (n,))
    with torch.no_grad():
        logits, value = net(states)
    rewards, values = np.random.default_rng(0).normal(size=n), np.append(value.numpy(), 0.0)
    logps = Categorical(logits=logits).log_prob(actions)
    return Rollout(states, actions, logps, rewards, values, np.zeros(n))


@pytest.mark.tier2  # a few gradient steps on a 64-unit network
@pytest.mark.parametrize(
    ("options", "epochs_run", "gradient_steps"),
    [
        ({"algo": "ppo"}, 4, 16),  # four epochs of four minibatches
        ({"algo": "ppo", "target_kl": 1e-9}, 1, 4),  # any move is past the target: stop
        ({"algo": "ppo", "target_kl": 1e9}, 4, 16),
        ({"algo": "a2c"}, 1, 1),  # one step on the whole batch
    ],
)
def test_update_epochs_and_kl_stop(options: dict, epochs_run: int, gradient_steps: int) -> None:
    torch.manual_seed(0)
    net = ActorCritic(4, 2)
    optimizer = torch.optim.Adam(net.parameters(), lr=3e-3)
    batch = _random_batch(net)
    epochs, kl = update(net, optimizer, batch, GAMMA, LAM, **options)
    assert epochs == epochs_run
    assert {int(state["step"]) for state in optimizer.state.values()} == {gradient_steps}
    with torch.no_grad():
        new_logps = Categorical(logits=net(batch.states)[0]).log_prob(batch.actions)
    assert kl == approx_kl(new_logps, batch.logps) > 0.0  # how far the final policy has moved


@pytest.mark.tier2  # one gradient step on an 8-unit network
@pytest.mark.parametrize("algo", ["a2c", "ppo"])
def test_update_descends_the_stated_loss(algo: str) -> None:
    # One step of plain gradient descent on the whole batch, against the loss written out here:
    # minus the mean of log pi weighted by the normalized advantages, plus the squared error of
    # the critic's head against (1 - gamma) * (advantage + V), minus the entropy bonus. At the
    # old policy PPO has the same gradient as A2C.
    torch.manual_seed(0)
    n, scale = 32, 100.0
    net = ActorCritic(4, 2, hidden=8, value_scale=scale)
    batch = _random_batch(net, n)
    adv = compute_gae(batch.rewards, batch.values, batch.dones, GAMMA, LAM)
    weight = torch.tensor((adv - adv.mean()) / adv.std(ddof=1), dtype=torch.float32)
    target = torch.tensor((adv + batch.values[:-1]) / scale, dtype=torch.float32)
    hidden = net.trunk(batch.states)
    logp = torch.log_softmax(net.actor(hidden), dim=1)
    policy_term = -(weight * logp[torch.arange(n), batch.actions]).mean()
    value_term = ((net.critic(hidden).squeeze(1) - target) ** 2).mean()
    entropy = -(logp.exp() * logp).sum(dim=1).mean()
    params = list(net.parameters())
    grads = torch.autograd.grad(policy_term + 0.5 * value_term - 0.1 * entropy, params)
    before = [p.detach().clone() for p in params]
    optimizer = torch.optim.SGD(params, lr=1.0)
    update(net, optimizer, batch, GAMMA, LAM, algo, epochs=1, minibatch=n, ent_coef=0.1)
    for p, start, grad in zip(params, before, grads, strict=True):
        assert torch.allclose(p.detach() - start, -grad, atol=1e-6)


@pytest.mark.tier2  # one 64-step CartPole rollout, no learning
def test_rollout_stores_the_state_before_each_step() -> None:
    # The stored states reproduce the stored log-probabilities and values.
    torch.manual_seed(0)
    env = gym.wrappers.RecordEpisodeStatistics(gym.make("CartPole-v1"))
    net = ActorCritic(4, 2)
    start, _ = env.reset(seed=0)
    batch, obs, _ = collect_rollout(env, net, start, 64, GAMMA)
    env.close()
    assert np.array_equal(batch.states[0].numpy(), start)
    with torch.no_grad():
        logits, values = net(torch.vstack([batch.states, torch.tensor(obs)]))
    logps = Categorical(logits=logits[:-1]).log_prob(batch.actions)
    assert torch.allclose(logps, batch.logps, atol=1e-6)
    assert np.allclose(values.numpy(), batch.values, atol=1e-6)


@pytest.mark.tier2  # seven runs of one 64-step update
def test_seed_fixes_the_run_and_every_option_changes_it() -> None:
    def trained(**options) -> torch.Tensor:
        net, _returns, _kls = train(total_updates=1, rollout_len=64, **options)
        return torch.cat([p.detach().reshape(-1) for p in net.parameters()])

    default = trained()
    assert torch.equal(trained(), default)
    for option in (
        {"seed": 1},
        {"algo": "a2c"},
        {"clip_eps": 0.01},
        {"target_kl": 1e-9},
        {"scale_values": False},
    ):
        assert not torch.allclose(trained(**option), default), option


class _StartupCost(gym.Env):
    """State 0 after a reset and state 1 from then on. The first step costs 50, the others pay 1.

    The task goes on forever unless ``terminal_step`` is set. At gamma = 0.99 its exact values
    are 100 in state 1 and -50 + 0.99 * 100 = 49 in state 0.
    """

    observation_space = gym.spaces.Box(0.0, 1.0, (1,), np.float32)
    action_space = gym.spaces.Discrete(2)

    def __init__(self, terminal_step: int | None = None) -> None:
        self.terminal_step = terminal_step

    def reset(self, *, seed: int | None = None, options: dict | None = None) -> tuple:
        super().reset(seed=seed)
        self.steps = 0
        return np.zeros(1, np.float32), {}

    def step(self, action: int) -> tuple:
        reward = -50.0 if self.steps == 0 else 1.0
        self.steps += 1
        return np.ones(1, np.float32), reward, self.steps == self.terminal_step, False, {}


class _ExactCritic(torch.nn.Module):
    """A uniform policy with the exact values of ``_StartupCost``."""

    def forward(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        return torch.zeros(2), 49.0 + 51.0 * x.squeeze(-1)


def _limited(terminal_step: int | None = None) -> gym.Env:
    env = gym.wrappers.TimeLimit(_StartupCost(terminal_step), max_episode_steps=5)
    return gym.wrappers.RecordEpisodeStatistics(env)


@pytest.mark.tier2  # deterministic toy environment under Gymnasium's own time limit
def test_time_limit_bootstraps_from_the_final_state() -> None:
    # With the exact critic every advantage is 0, across the time limits at steps 5 and 10.
    env = _limited()
    obs, _ = env.reset(seed=0)
    batch, obs, finished = collect_rollout(env, _ExactCritic(), obs, 12, GAMMA)
    adv = compute_gae(batch.rewards, batch.values, batch.dones, GAMMA, LAM)
    assert np.allclose(adv, 0.0, atol=1e-9)
    assert np.flatnonzero(batch.dones).tolist() == [4, 9]
    assert finished == [-46.0, -46.0]  # the bootstrap value is not part of the return
    # The next batch goes on inside the third episode and sees its end.
    batch, _, finished = collect_rollout(env, _ExactCritic(), obs, 3, GAMMA)
    assert batch.states[0].item() == 1.0 and finished == [-46.0]


@pytest.mark.tier2  # deterministic toy environment under Gymnasium's own time limit
def test_terminal_state_at_the_time_limit_does_not_bootstrap() -> None:
    # Step 5 is terminal and is also the time limit: its advantage is r - V = 1 - 100.
    env = _limited(terminal_step=5)
    obs, _ = env.reset(seed=0)
    batch, _, _ = collect_rollout(env, _ExactCritic(), obs, 10, GAMMA)
    adv = compute_gae(batch.rewards, batch.values, batch.dones, GAMMA, LAM)
    assert np.allclose(adv[[4, 9]], -99.0, atol=1e-9)


@pytest.mark.tier2  # sixteen 1024-step rollouts, no learning
def test_value_loss_dominates_the_shared_layers_on_raw_returns() -> None:
    # Chapter 8, "Implementation matters": the gradient of the value loss on the shared layers
    # against that of the policy objective, on the first batch. Measured at seeds 0-7: 84 to
    # 205 on raw returns; 0.2 to 6.7 with the critic scaled by 1 - gamma.
    def ratio(value_scale: float, seed: int) -> float:
        torch.manual_seed(seed)
        env = gym.wrappers.RecordEpisodeStatistics(gym.make("CartPole-v1"))
        net = ActorCritic(4, 2, value_scale=value_scale)
        obs, _ = env.reset(seed=seed)
        batch, _, _ = collect_rollout(env, net, obs, 1024, GAMMA)
        env.close()
        adv = compute_gae(batch.rewards, batch.values, batch.dones, GAMMA, LAM)
        returns = torch.as_tensor(adv + batch.values[:-1], dtype=torch.float32)
        logits, value = net(batch.states)
        logp = Categorical(logits=logits).log_prob(batch.actions)
        weights = normalize(torch.as_tensor(adv, dtype=torch.float32))
        policy_term = policy_objective(logp, batch.logps, weights)
        value_term = 0.5 * critic_loss(value, returns, net.value_scale)  # 0.5 is vf_coef
        norms = []
        for term in (value_term, policy_term):
            grads = torch.autograd.grad(term, net.trunk.parameters(), retain_graph=True)
            norms.append(torch.cat([g.reshape(-1) for g in grads]).norm().item())
        return norms[0] / norms[1]

    for seed in range(8):
        assert 50.0 < ratio(1.0, seed) < 400.0
        assert 0.05 < ratio(100.0, seed) < 20.0


@pytest.mark.tier3  # 16s measured: 40-update seeded PPO CartPole run
def test_ppo_learns_cartpole_above_random() -> None:
    # Seeded PPO run: the mean return over the last 20 episodes against ~22 for a random
    # policy (pinned in week07). Measured 500 at seed 0 and between 263 and 500 at seeds 0-7;
    # on raw returns 194 at seed 0.
    _net, returns, _kls = train(total_updates=40, seed=0, algo="ppo")
    assert len(returns) > 20
    assert np.mean(returns[-20:]) > 200.0


@pytest.mark.tier3  # 17s measured: 60-update seeded A2C CartPole run
def test_a2c_learns_cartpole_above_random() -> None:
    # One gradient step per batch, so A2C learns more slowly than PPO. Measured 160 at seed 0
    # and between 71 and 278 at seeds 0-7, against ~22 for a random policy.
    _net, returns, _kls = train(total_updates=60, seed=0, algo="a2c")
    assert np.mean(returns[-20:]) > 60.0


@cache
def _run(seed: int, clip_eps: float = 0.2, scale_values: bool = True) -> tuple[float, np.ndarray]:
    """40 PPO updates: the mean return over the last 20 episodes, and the KL of each update."""
    _net, returns, kls = train(
        total_updates=40, seed=seed, clip_eps=clip_eps, scale_values=scale_values
    )
    return float(np.mean(returns[-20:])), np.array(kls)


@pytest.mark.tier4  # 5 min measured: 16 seeded runs of 40 updates
def test_scaling_the_critic_over_eight_seeds() -> None:
    # Chapter 8, "Implementation matters": about 470 with the scaled critic, 175 on raw returns.
    scaled = np.mean([_run(seed)[0] for seed in range(8)])
    raw = np.mean([_run(seed, scale_values=False)[0] for seed in range(8)])
    assert scaled > 400.0
    assert 100.0 < raw < 250.0


@pytest.mark.tier4  # 5 min measured: 12 more runs, and the 8 clipped ones from the test above
def test_clip_range_and_kl_of_an_update() -> None:
    # Exercise 8.5: how far one update moves the policy, for four clip ranges.
    clipped = [_run(seed)[1] for seed in range(8)]
    narrow, wide = ([_run(seed, clip_eps=eps)[1] for seed in range(2)] for eps in (0.05, 0.4))
    unclipped = [_run(seed, clip_eps=1e6) for seed in range(8)]
    assert np.median(narrow) == pytest.approx(0.001, rel=0.5)
    assert np.median(clipped) == pytest.approx(0.01, rel=0.5)
    assert np.median(wide) == pytest.approx(0.025, rel=0.5)
    assert np.max(clipped) < 0.3
    # Without the clip every run makes an update of KL > 1, and most runs collapse.
    assert min(kls.max() for _, kls in unclipped) > 1.0
    assert sum(final < 30.0 for final, _ in unclipped) >= 3


@pytest.mark.tier4  # 11 min measured: 12 seeded runs of 150 updates
def test_the_clip_is_no_guarantee_in_longer_runs() -> None:
    # Exercise 8.5. Measured: 12 of 32 runs (seeds 0-31) contain an update of KL > 1, and 2 to 4
    # of each block of eight; 5 of 8 with another instruction set. At lr = 3e-4 the largest KL
    # of 16 runs is 0.023.
    def largest_kl(seed: int, **options: float) -> float:
        return max(train(total_updates=150, seed=seed, **options)[2])

    assert sum(largest_kl(seed) > 1.0 for seed in range(8)) >= 2
    assert max(largest_kl(seed, lr=3e-4) for seed in range(4)) < 0.05
