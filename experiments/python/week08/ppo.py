"""Actor-critic with PPO (and A2C) on CartPole-v1.

Companion to Chapter 8 (Week 8). Implements generalized advantage estimation, the PPO
clipped surrogate, and a shared actor-critic network. The pieces (``compute_gae``,
``ppo_clip_objective``, ``policy_objective``, ``critic_loss``, ``approx_kl``,
``collect_rollout``, ``update``) are exposed so the correctness suite can check them in
isolation; only the training loop needs a Gymnasium environment by name.

Run::

    PYTHONPATH=. pytest experiments/python/week08/test_ppo.py -q
    PYTHONPATH=. python experiments/python/week08/ppo.py --updates 60

Reference: Konda & Tsitsiklis (2000), actor-critic; Schulman et al. (2016), GAE;
Schulman et al. (2015/2017), TRPO/PPO. Original implementation (not ported).
"""

from __future__ import annotations

from typing import NamedTuple

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.distributions import Categorical


def compute_gae(
    rewards: np.ndarray,
    values: np.ndarray,
    dones: np.ndarray,
    gamma: float,
    lam: float,
) -> np.ndarray:
    """Generalized advantage estimation by the backward recursion (Chapter 8, Prop 8.1).

    ``values`` has length ``T+1`` (the last entry is the bootstrap value of the state
    after the rollout). ``dones[t]`` is 1 when an episode ends at step ``t``, by reaching a
    terminal state or by a time limit; at a time limit the caller first adds the discounted
    value of the final state to ``rewards[t]`` (see ``collect_rollout``). Returns advantages
    of length ``T``: ``A_t = delta_t + gamma*lam*(1-done_t)*A_{t+1}`` with
    ``delta_t = r_t + gamma*(1-done_t)*V_{t+1} - V_t``.
    """
    rewards = np.asarray(rewards, dtype=np.float64)
    values = np.asarray(values, dtype=np.float64)
    dones = np.asarray(dones, dtype=np.float64)
    n = len(rewards)
    adv = np.zeros(n, dtype=np.float64)
    last = 0.0
    for t in range(n - 1, -1, -1):
        nonterminal = 1.0 - dones[t]
        delta = rewards[t] + gamma * values[t + 1] * nonterminal - values[t]
        last = delta + gamma * lam * nonterminal * last
        adv[t] = last
    return adv


def normalize(x: torch.Tensor) -> torch.Tensor:
    """Standardize to (approximately) zero mean and unit variance."""
    return (x - x.mean()) / (x.std() + 1e-8)


def ppo_clip_objective(ratio: torch.Tensor, advantage: torch.Tensor, eps: float) -> torch.Tensor:
    """Per-sample PPO clipped surrogate ``min(rho*A, clip(rho,1-eps,1+eps)*A)``.

    The ``min`` makes this a pessimistic lower bound on ``rho*A``; outside
    ``[1-eps, 1+eps]`` (on the side that would increase the objective) its gradient
    with respect to ``ratio`` is zero (Chapter 8).
    """
    clipped = torch.clamp(ratio, 1.0 - eps, 1.0 + eps) * advantage
    return torch.min(ratio * advantage, clipped)


def policy_objective(
    new_logp: torch.Tensor,
    old_logp: torch.Tensor,
    advantage: torch.Tensor,
    algo: str = "ppo",
    clip_eps: float = 0.2,
) -> torch.Tensor:
    """Batch mean that the actor ascends: PPO's clipped surrogate, or A2C's ``log pi * A``.

    At ``new_logp == old_logp`` the two have the same gradient, the score weighted by the
    advantage.
    """
    if algo == "ppo":
        return ppo_clip_objective(torch.exp(new_logp - old_logp), advantage, clip_eps).mean()
    return (new_logp * advantage).mean()


def critic_loss(value: torch.Tensor, returns: torch.Tensor, value_scale: float) -> torch.Tensor:
    """Mean squared error of the critic in units of ``value_scale``.

    Its gradient on the layers that the critic shares with the policy grows with the size of
    the returns (Chapter 8, "Implementation matters").
    """
    return F.mse_loss(value / value_scale, returns / value_scale)


def approx_kl(new_logp: torch.Tensor, old_logp: torch.Tensor) -> float:
    """Estimate ``KL(pi_old || pi_new)`` from actions drawn from ``pi_old``.

    Averages ``rho - 1 - log rho``. Its mean is the KL divergence, because ``rho`` has mean 1
    under ``pi_old``, and no sample is negative.
    """
    log_ratio = new_logp - old_logp
    return float((torch.expm1(log_ratio) - log_ratio).mean())


class ActorCritic(nn.Module):
    """Shared-trunk actor-critic: action logits and a scalar state value.

    The critic's head is multiplied by ``value_scale``, so the head itself predicts
    ``V / value_scale``. The value loss is computed in those units (see ``critic_loss``).
    """

    def __init__(
        self, obs_dim: int, n_actions: int, hidden: int = 64, value_scale: float = 1.0
    ) -> None:
        super().__init__()
        self.trunk = nn.Sequential(
            nn.Linear(obs_dim, hidden), nn.Tanh(), nn.Linear(hidden, hidden), nn.Tanh()
        )
        self.actor = nn.Linear(hidden, n_actions)
        self.critic = nn.Linear(hidden, 1)
        self.value_scale = value_scale

    def forward(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        h = self.trunk(x)
        return self.actor(h), self.value_scale * self.critic(h).squeeze(-1)


class Rollout(NamedTuple):
    """One batch of consecutive steps; ``values`` has one entry more than the others."""

    states: torch.Tensor
    actions: torch.Tensor
    logps: torch.Tensor
    rewards: np.ndarray
    values: np.ndarray
    dones: np.ndarray


def collect_rollout(
    env, net: nn.Module, obs: np.ndarray, length: int, gamma: float
) -> tuple[Rollout, np.ndarray, list[float]]:
    """Run the policy for ``length`` steps from ``obs``.

    Returns the batch, the observation to continue from, and the returns of the episodes
    that ended. ``env`` must be wrapped in ``gymnasium.wrappers.RecordEpisodeStatistics``.

    A time limit cuts an episode that would have gone on, so its last step still has to
    bootstrap, from the value of the final observation. The reset discards that observation.
    When a step is truncated and not terminated, ``gamma * V(final observation)`` is therefore
    added to its reward here, and ``dones`` marks both kinds of episode end. ``compute_gae``
    then neither bootstraps from the first state of the next episode nor carries the
    advantages of that episode back. (A vector environment with same-step autoreset has
    already reset when ``step`` returns; there the final observation is in
    ``info["final_obs"]``.)
    """

    def value_of(observation: np.ndarray) -> float:
        with torch.no_grad():
            return float(net(torch.as_tensor(observation, dtype=torch.float32))[1])

    states, actions, logps, rewards, values, dones = [], [], [], [], [], []
    episode_returns: list[float] = []
    for _ in range(length):
        state = torch.as_tensor(obs, dtype=torch.float32)
        with torch.no_grad():
            logits, value = net(state)
        dist = Categorical(logits=logits)
        action = dist.sample()
        obs, reward, terminated, truncated, info = env.step(int(action.item()))
        reward = float(reward)
        if truncated and not terminated:
            reward += gamma * value_of(obs)
        states.append(state)
        actions.append(action)
        logps.append(dist.log_prob(action))
        rewards.append(reward)
        values.append(float(value))
        dones.append(float(terminated or truncated))
        if terminated or truncated:
            episode_returns.append(float(info["episode"]["r"]))
            obs, _ = env.reset()
    values.append(value_of(obs))
    batch = Rollout(
        torch.stack(states),
        torch.stack(actions),
        torch.stack(logps),
        np.asarray(rewards),
        np.asarray(values),
        np.asarray(dones),
    )
    return batch, obs, episode_returns


def update(
    net: ActorCritic,
    optimizer: torch.optim.Optimizer,
    batch: Rollout,
    gamma: float,
    lam: float,
    algo: str = "ppo",
    epochs: int = 4,
    minibatch: int = 64,
    clip_eps: float = 0.2,
    vf_coef: float = 0.5,
    ent_coef: float = 0.0,
    target_kl: float | None = None,
) -> tuple[int, float]:
    """Improve the actor and the critic on one batch.

    PPO makes ``epochs`` passes in minibatches and stops early once the policy has moved
    further than ``target_kl`` from the one that collected the batch. A2C takes one gradient
    step on the whole batch. Returns the number of epochs run and that distance, the KL
    divergence from the old policy to the new one (``approx_kl``).
    """
    advantages = compute_gae(batch.rewards, batch.values, batch.dones, gamma, lam)
    returns = torch.as_tensor(advantages + batch.values[:-1], dtype=torch.float32)
    adv = normalize(torch.as_tensor(advantages, dtype=torch.float32))
    n = len(adv)
    if algo == "a2c":
        epochs, minibatch = 1, n
    epochs_run, kl = 0, 0.0
    for _epoch in range(epochs):
        order = torch.randperm(n)
        for start in range(0, n, minibatch):
            mb = order[start : start + minibatch]
            logits, value = net(batch.states[mb])
            dist = Categorical(logits=logits)
            objective = policy_objective(
                dist.log_prob(batch.actions[mb]), batch.logps[mb], adv[mb], algo, clip_eps
            )
            value_loss = critic_loss(value, returns[mb], net.value_scale)
            loss = -objective + vf_coef * value_loss - ent_coef * dist.entropy().mean()
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
        epochs_run += 1
        with torch.no_grad():
            logits, _ = net(batch.states)
        kl = approx_kl(Categorical(logits=logits).log_prob(batch.actions), batch.logps)
        if target_kl is not None and kl > target_kl:
            break
    return epochs_run, kl


def train(
    env_name: str = "CartPole-v1",
    total_updates: int = 60,
    rollout_len: int = 1024,
    epochs: int = 4,
    minibatch: int = 64,
    clip_eps: float = 0.2,
    gamma: float = 0.99,
    lam: float = 0.95,
    lr: float = 3e-3,
    vf_coef: float = 0.5,
    ent_coef: float = 0.0,
    seed: int = 0,
    algo: str = "ppo",
    target_kl: float | None = None,
    scale_values: bool = True,
) -> tuple[nn.Module, list[float], list[float]]:
    """PPO (or A2C) on a discrete-action env. Returns ``(net, episode_returns, kls)``.

    ``kls[i]`` is the KL divergence from the old policy to the new one after update ``i``.
    With rewards of size one the return can reach ``1 / (1 - gamma)``. ``scale_values``
    makes the critic regress ``(1 - gamma) * V`` on ``(1 - gamma) * return``. On raw returns
    the value loss dominates the gradient of the layers that the critic shares with the
    policy (Chapter 8, "Implementation matters").
    """
    import gymnasium as gym

    torch.manual_seed(seed)
    env = gym.wrappers.RecordEpisodeStatistics(gym.make(env_name))
    obs_dim = int(env.observation_space.shape[0])
    n_actions = int(env.action_space.n)
    value_scale = 1.0 / (1.0 - gamma) if scale_values else 1.0
    net = ActorCritic(obs_dim, n_actions, value_scale=value_scale)
    optimizer = torch.optim.Adam(net.parameters(), lr=lr)

    obs, _ = env.reset(seed=seed)
    episode_returns: list[float] = []
    kls: list[float] = []
    for _update in range(total_updates):
        batch, obs, finished = collect_rollout(env, net, obs, rollout_len, gamma)
        episode_returns.extend(finished)
        _epochs_run, kl = update(
            net,
            optimizer,
            batch,
            gamma,
            lam,
            algo=algo,
            epochs=epochs,
            minibatch=minibatch,
            clip_eps=clip_eps,
            vf_coef=vf_coef,
            ent_coef=ent_coef,
            target_kl=target_kl,
        )
        kls.append(kl)

    env.close()
    return net, episode_returns, kls


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--updates", type=int, default=60)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--algo", choices=["ppo", "a2c"], default="ppo")
    parser.add_argument("--clip", type=float, default=0.2)
    parser.add_argument("--target-kl", type=float, default=None, help="stop the epochs past this")
    parser.add_argument("--raw-values", action="store_true", help="regress on raw returns")
    args = parser.parse_args()

    _net, returns, kls = train(
        total_updates=args.updates,
        seed=args.seed,
        algo=args.algo,
        clip_eps=args.clip,
        target_kl=args.target_kl,
        scale_values=not args.raw_values,
    )
    last = returns[-20:] if returns else [0.0]
    print(f"{args.algo.upper()} on CartPole-v1: {len(returns)} episodes")
    print(f"  mean return (last 20): {np.mean(last):.1f}   (random policy ~22)")
    print(f"  KL(old || new) per update: median {np.median(kls):.4f}, largest {max(kls):.4f}")


if __name__ == "__main__":
    main()
