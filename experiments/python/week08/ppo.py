"""Actor-critic with PPO (and A2C) on CartPole-v1.

Companion to Chapter 8 (Week 8). Implements generalized advantage estimation, the PPO
clipped surrogate, and a shared actor-critic network. The math pieces (``compute_gae``,
``ppo_clip_objective``, ``normalize``) are exposed so the correctness suite can check
them in isolation; only the training loop needs Gymnasium.

Run::

    PYTHONPATH=. pytest experiments/python/week08/test_ppo.py -q
    PYTHONPATH=. python experiments/python/week08/ppo.py --updates 60

Reference: Konda & Tsitsiklis (2000), actor-critic; Schulman et al. (2016), GAE;
Schulman et al. (2015/2017), TRPO/PPO. Original implementation (not ported).
"""

from __future__ import annotations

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
    after the rollout). Returns advantages of length ``T``:
    ``A_t = delta_t + gamma*lam*(1-done_t)*A_{t+1}`` with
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


class ActorCritic(nn.Module):
    """Shared-trunk actor-critic: action logits and a scalar state value."""

    def __init__(self, obs_dim: int, n_actions: int, hidden: int = 64) -> None:
        super().__init__()
        self.trunk = nn.Sequential(
            nn.Linear(obs_dim, hidden), nn.Tanh(), nn.Linear(hidden, hidden), nn.Tanh()
        )
        self.actor = nn.Linear(hidden, n_actions)
        self.critic = nn.Linear(hidden, 1)

    def forward(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        h = self.trunk(x)
        return self.actor(h), self.critic(h).squeeze(-1)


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
) -> tuple[nn.Module, list[float]]:
    """PPO (or A2C) on a discrete-action env. Returns ``(net, episode_returns)``."""
    import gymnasium as gym

    torch.manual_seed(seed)
    env = gym.make(env_name)
    obs_dim = int(env.observation_space.shape[0])
    n_actions = int(env.action_space.n)
    net = ActorCritic(obs_dim, n_actions)
    optimizer = torch.optim.Adam(net.parameters(), lr=lr)

    obs, _ = env.reset(seed=seed)
    ep_return = 0.0
    episode_returns: list[float] = []

    for _update in range(total_updates):
        states, actions, old_logps, rewards, dones, values = [], [], [], [], [], []
        for _ in range(rollout_len):
            state = torch.as_tensor(obs, dtype=torch.float32)
            with torch.no_grad():
                logits, value = net(state)
            dist = Categorical(logits=logits)
            action = dist.sample()
            states.append(state)
            actions.append(action)
            old_logps.append(dist.log_prob(action))
            values.append(float(value))
            obs, reward, terminated, truncated, _ = env.step(int(action.item()))
            rewards.append(float(reward))
            dones.append(float(terminated))
            ep_return += float(reward)
            if terminated or truncated:
                episode_returns.append(ep_return)
                ep_return = 0.0
                obs, _ = env.reset()

        with torch.no_grad():
            _, last_value = net(torch.as_tensor(obs, dtype=torch.float32))
        values.append(float(last_value))
        advantages = compute_gae(rewards, values, dones, gamma, lam)
        returns = advantages + np.asarray(values[:-1])

        states_t = torch.stack(states)
        actions_t = torch.stack(actions)
        old_logps_t = torch.stack(old_logps).detach()
        adv_t = normalize(torch.as_tensor(advantages, dtype=torch.float32))
        ret_t = torch.as_tensor(returns, dtype=torch.float32)

        n = len(rewards)
        n_epochs = epochs if algo == "ppo" else 1
        for _epoch in range(n_epochs):
            order = torch.randperm(n)
            for start in range(0, n, minibatch):
                mb = order[start : start + minibatch]
                logits, value = net(states_t[mb])
                dist = Categorical(logits=logits)
                new_logp = dist.log_prob(actions_t[mb])
                if algo == "ppo":
                    ratio = torch.exp(new_logp - old_logps_t[mb])
                    policy_obj = ppo_clip_objective(ratio, adv_t[mb], clip_eps).mean()
                else:
                    policy_obj = (new_logp * adv_t[mb]).mean()
                value_loss = F.mse_loss(value, ret_t[mb])
                entropy = dist.entropy().mean()
                loss = -policy_obj + vf_coef * value_loss - ent_coef * entropy
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()

    env.close()
    return net, episode_returns


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--updates", type=int, default=60)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--algo", choices=["ppo", "a2c"], default="ppo")
    parser.add_argument("--clip", type=float, default=0.2)
    args = parser.parse_args()

    _net, returns = train(
        total_updates=args.updates, seed=args.seed, algo=args.algo, clip_eps=args.clip
    )
    last = returns[-20:] if returns else [0.0]
    print(f"{args.algo.upper()} on CartPole-v1: {len(returns)} episodes")
    print(f"  mean return (last 20): {np.mean(last):.1f}   (random baseline ~22)")


if __name__ == "__main__":
    main()
