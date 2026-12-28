"""Minimal TD3 (Twin Delayed DDPG) on Pendulum-v1.

Companion to Chapter 9 (Week 9). Off-policy actor-critic for continuous actions: a
deterministic actor improved through the critic (the deterministic policy gradient),
twin critics whose minimum forms the bootstrap target (clipped double Q-learning), delayed
policy updates, and target-policy smoothing. The testable pieces (``smooth_target_action``,
``td3_target``, ``actor_loss``, ``soft_update``) are exposed; only the training loop needs
Gymnasium.

Run::

    PYTHONPATH=. pytest experiments/python/week09/test_td3.py -q
    PYTHONPATH=. python experiments/python/week09/td3.py --steps 40000

Reference: Silver et al. (2014), DPG; Lillicrap et al. (2016), DDPG; Fujimoto et al.
(2018), TD3. Original implementation (not ported).
"""

from __future__ import annotations

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F


class ReplayBuffer:
    """Circular replay buffer for continuous-action transitions."""

    def __init__(self, capacity: int, obs_dim: int, act_dim: int, rng: np.random.Generator):
        self.rng = rng
        self.s = np.zeros((capacity, obs_dim), dtype=np.float32)
        self.a = np.zeros((capacity, act_dim), dtype=np.float32)
        self.r = np.zeros(capacity, dtype=np.float32)
        self.s2 = np.zeros((capacity, obs_dim), dtype=np.float32)
        self.d = np.zeros(capacity, dtype=np.float32)
        self.capacity, self.size, self.pos = capacity, 0, 0

    def add(self, s, a, r: float, s2, d: bool) -> None:
        i = self.pos
        self.s[i], self.a[i], self.r[i], self.s2[i], self.d[i] = s, a, r, s2, float(d)
        self.pos = (self.pos + 1) % self.capacity
        self.size = min(self.size + 1, self.capacity)

    def sample(self, batch: int):
        idx = self.rng.integers(0, self.size, size=batch)
        return (
            torch.as_tensor(self.s[idx]),
            torch.as_tensor(self.a[idx]),
            torch.as_tensor(self.r[idx]),
            torch.as_tensor(self.s2[idx]),
            torch.as_tensor(self.d[idx]),
        )


class Actor(nn.Module):
    """Deterministic policy mu(s) in [-max_action, max_action]."""

    def __init__(self, obs_dim: int, act_dim: int, max_action: float, hidden: int = 256):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(obs_dim, hidden),
            nn.ReLU(),
            nn.Linear(hidden, hidden),
            nn.ReLU(),
            nn.Linear(hidden, act_dim),
            nn.Tanh(),
        )
        self.max_action = max_action

    def forward(self, s: torch.Tensor) -> torch.Tensor:
        return self.max_action * self.net(s)


class Critic(nn.Module):
    """Twin action-value critics Q1, Q2."""

    def __init__(self, obs_dim: int, act_dim: int, hidden: int = 256):
        super().__init__()

        def block():
            return nn.Sequential(
                nn.Linear(obs_dim + act_dim, hidden),
                nn.ReLU(),
                nn.Linear(hidden, hidden),
                nn.ReLU(),
                nn.Linear(hidden, 1),
            )

        self.q1, self.q2 = block(), block()

    def forward(self, s: torch.Tensor, a: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        sa = torch.cat([s, a], dim=1)
        return self.q1(sa).squeeze(-1), self.q2(sa).squeeze(-1)


def smooth_target_action(
    next_action: torch.Tensor,
    noise: torch.Tensor,
    noise_clip: float,
    max_action: float,
) -> torch.Tensor:
    """Target-policy smoothing: add clipped noise, then clamp to the action bounds.

    All four arguments are in units of the action.
    """
    smoothed = next_action + torch.clamp(noise, -noise_clip, noise_clip)
    return torch.clamp(smoothed, -max_action, max_action)


def td3_target(
    rewards: torch.Tensor,
    next_states: torch.Tensor,
    dones: torch.Tensor,
    actor_target: Actor,
    critic_target: Critic,
    gamma: float,
    max_action: float,
    policy_noise: float = 0.2,
    noise_clip: float = 0.5,
    noise: torch.Tensor | None = None,
) -> torch.Tensor:
    """Clipped double-Q TD3 target ``r + gamma (1-d) min(Q1', Q2')`` at the smoothed action.

    ``policy_noise`` and ``noise_clip`` are fractions of ``max_action``, as in the code of the
    TD3 authors. ``noise``, if given, is in units of the action.
    """
    with torch.no_grad():
        next_action = actor_target(next_states)
        if noise is None:
            noise = torch.randn_like(next_action) * policy_noise * max_action
        next_action = smooth_target_action(next_action, noise, noise_clip * max_action, max_action)
        q1, q2 = critic_target(next_states, next_action)
        return rewards + gamma * (1.0 - dones) * torch.min(q1, q2)


def actor_loss(actor: Actor, critic: Critic, states: torch.Tensor) -> torch.Tensor:
    """``-mean Q1(s, mu(s))``. Its negative gradient averages ``grad mu(s) grad_a Q1(s, mu(s))``.

    That is the deterministic policy gradient with the batch's states in place of the
    discounted visitation of ``mu`` (Chapter 9, after Theorem 9.1).
    """
    return -critic(states, actor(states))[0].mean()


def soft_update(target: nn.Module, source: nn.Module, tau: float) -> None:
    """Polyak averaging: theta_target <- tau theta + (1 - tau) theta_target."""
    for tp, p in zip(target.parameters(), source.parameters(), strict=True):
        tp.data.mul_(1.0 - tau).add_(tau * p.data)


def train(
    env_name: str = "Pendulum-v1",
    total_steps: int = 40_000,
    seed: int = 0,
    gamma: float = 0.99,
    tau: float = 0.005,
    lr: float = 3e-4,
    batch: int = 256,
    start_steps: int = 1000,
    expl_noise: float = 0.1,
    policy_delay: int = 2,
    policy_noise: float = 0.2,
    noise_clip: float = 0.5,
) -> tuple[Actor, list[float]]:
    """Minimal TD3 on a continuous-control env. Returns ``(actor, episode_returns)``."""
    import gymnasium as gym

    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    env = gym.make(env_name)
    env.action_space.seed(seed)  # the first start_steps actions are drawn from it
    obs_dim = int(env.observation_space.shape[0])
    act_dim = int(env.action_space.shape[0])
    max_action = float(env.action_space.high[0])

    actor, actor_t = Actor(obs_dim, act_dim, max_action), Actor(obs_dim, act_dim, max_action)
    critic, critic_t = Critic(obs_dim, act_dim), Critic(obs_dim, act_dim)
    actor_t.load_state_dict(actor.state_dict())
    critic_t.load_state_dict(critic.state_dict())
    actor_opt = torch.optim.Adam(actor.parameters(), lr=lr)
    critic_opt = torch.optim.Adam(critic.parameters(), lr=lr)
    buffer = ReplayBuffer(100_000, obs_dim, act_dim, rng)

    obs, _ = env.reset(seed=seed)
    ep_ret, returns = 0.0, []
    for step in range(total_steps):
        if step < start_steps:
            action = env.action_space.sample()
        else:
            with torch.no_grad():
                a = actor(torch.as_tensor(obs, dtype=torch.float32)).numpy()
            action = np.clip(
                a + rng.normal(0, expl_noise * max_action, size=act_dim), -max_action, max_action
            )
        next_obs, reward, terminated, truncated, _ = env.step(action.astype(np.float32))
        buffer.add(obs, action, float(reward), next_obs, terminated)
        obs = next_obs
        ep_ret += float(reward)
        if terminated or truncated:
            returns.append(ep_ret)
            ep_ret = 0.0
            obs, _ = env.reset()

        if buffer.size >= start_steps:
            s, a, r, s2, d = buffer.sample(batch)
            target = td3_target(
                r, s2, d, actor_t, critic_t, gamma, max_action, policy_noise, noise_clip
            )
            q1, q2 = critic(s, a)
            critic_loss = F.mse_loss(q1, target) + F.mse_loss(q2, target)
            critic_opt.zero_grad()
            critic_loss.backward()
            critic_opt.step()
            if step % policy_delay == 0:
                loss = actor_loss(actor, critic, s)
                actor_opt.zero_grad()
                loss.backward()
                actor_opt.step()
                soft_update(actor_t, actor, tau)
                soft_update(critic_t, critic, tau)

    env.close()
    return actor, returns


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steps", type=int, default=40_000)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    _actor, returns = train(total_steps=args.steps, seed=args.seed)
    last = returns[-10:] if returns else [0.0]
    print(f"TD3 on Pendulum-v1: {len(returns)} episodes")
    print(f"  mean return (last 10): {np.mean(last):.1f}   (random ~ -1200; solved ~ -150)")


if __name__ == "__main__":
    main()
