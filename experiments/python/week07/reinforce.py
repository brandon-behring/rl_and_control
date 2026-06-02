"""REINFORCE (Monte Carlo policy gradient) on CartPole-v1, with an optional baseline.

Companion to Chapter 7 (Week 7). Implements the policy gradient theorem's Monte Carlo
estimator: roll out episodes under the current policy, weight each step's score
``grad log pi(a|s)`` by the return-to-go (minus a baseline), and ascend. The pieces
(``compute_returns``, the softmax ``PolicyNetwork``) are exposed so the correctness
suite can check them without training; only the loop needs Gymnasium.

Run::

    PYTHONPATH=. pytest experiments/python/week07/test_reinforce.py -q
    PYTHONPATH=. python experiments/python/week07/reinforce.py --baseline --episodes 800

Reference: Williams (1992), REINFORCE; Sutton et al. (2000), the policy gradient
theorem. Original implementation (not ported).
"""

from __future__ import annotations

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.distributions import Categorical


class PolicyNetwork(nn.Module):
    """Softmax policy: an MLP mapping observations to action logits."""

    def __init__(self, obs_dim: int, n_actions: int, hidden: int = 128) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(obs_dim, hidden),
            nn.Tanh(),
            nn.Linear(hidden, n_actions),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)


class ValueNetwork(nn.Module):
    """Scalar state-value baseline V_phi(s)."""

    def __init__(self, obs_dim: int, hidden: int = 128) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(obs_dim, hidden),
            nn.Tanh(),
            nn.Linear(hidden, 1),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x).squeeze(-1)


def compute_returns(rewards: list[float], gamma: float) -> list[float]:
    """Discounted returns-to-go ``G_t = r_{t+1} + gamma G_{t+1}`` (computed backward)."""
    returns = [0.0] * len(rewards)
    g = 0.0
    for t in range(len(rewards) - 1, -1, -1):
        g = rewards[t] + gamma * g
        returns[t] = g
    return returns


def train(
    env_name: str = "CartPole-v1",
    total_episodes: int = 800,
    seed: int = 0,
    gamma: float = 0.99,
    lr: float = 3e-3,
    baseline: bool = True,
    hidden: int = 128,
) -> tuple[nn.Module, list[float]]:
    """REINFORCE on a discrete-action env. Returns ``(policy_net, episode_returns)``.

    With ``baseline=True`` a learned value network supplies the per-state baseline
    (advantage = return - V_phi); advantages are standardized each episode for stable
    ascent.
    """
    import gymnasium as gym

    torch.manual_seed(seed)
    env = gym.make(env_name)
    obs_dim = int(env.observation_space.shape[0])
    n_actions = int(env.action_space.n)

    policy = PolicyNetwork(obs_dim, n_actions, hidden)
    value = ValueNetwork(obs_dim, hidden) if baseline else None
    params = list(policy.parameters()) + (list(value.parameters()) if value else [])
    optimizer = torch.optim.Adam(params, lr=lr)

    returns_history: list[float] = []
    for episode in range(total_episodes):
        obs, _ = env.reset(seed=seed + episode)
        log_probs, rewards, states = [], [], []
        done = False
        while not done:
            state = torch.as_tensor(obs, dtype=torch.float32)
            dist = Categorical(logits=policy(state))
            action = dist.sample()
            log_probs.append(dist.log_prob(action))
            states.append(state)
            obs, reward, terminated, truncated, _ = env.step(int(action.item()))
            rewards.append(float(reward))
            done = terminated or truncated

        returns_history.append(sum(rewards))
        returns_t = torch.tensor(compute_returns(rewards, gamma), dtype=torch.float32)
        states_t = torch.stack(states)
        log_probs_t = torch.stack(log_probs)

        value_loss = torch.zeros(())
        if value is not None:
            values = value(states_t)
            advantages = returns_t - values.detach()
            value_loss = F.mse_loss(values, returns_t)
        else:
            advantages = returns_t
        if advantages.numel() > 1:
            advantages = (advantages - advantages.mean()) / (advantages.std() + 1e-8)

        policy_loss = -(log_probs_t * advantages).sum()
        optimizer.zero_grad()
        (policy_loss + value_loss).backward()
        optimizer.step()

    env.close()
    return policy, returns_history


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--episodes", type=int, default=800)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()

    _policy, returns = train(total_episodes=args.episodes, seed=args.seed, baseline=args.baseline)
    last = returns[-50:] if returns else [0.0]
    print(f"REINFORCE{' + baseline' if args.baseline else ''} on CartPole-v1:")
    print(f"  {len(returns)} episodes; mean return (last 50): {np.mean(last):.1f}")
    print("  (random-policy baseline is about 22)")


if __name__ == "__main__":
    main()
