"""A minimal Deep Q-Network on CartPole-v1, with Double and Dueling variants.

Companion to Chapter 6 (Week 6) — the curriculum's first PyTorch code. It keeps the
Bellman optimality backup of Chapter 1 as a regression target and adds the chapter's two
pieces of engineering: a circular experience-replay buffer, which averages over past
policies and decorrelates the data, and a periodically copied target network, which holds
the bootstrap target fixed between copies. The pieces (replay buffer, target updates, the
done-masked TD target, the Double-DQN selection/evaluation split) are exposed as small
functions so the correctness suite can check them without an environment; only the
training loop needs Gymnasium.

Run::

    PYTHONPATH=. pytest experiments/python/week06/test_dqn.py -q
    PYTHONPATH=. python experiments/python/week06/dqn.py --double --steps 40000

Reference: Mnih et al. (2015), "Human-level control through deep RL"; van Hasselt et
al. (2016), Double DQN; Wang et al. (2016), Dueling. Original implementation (not ported).
"""

from __future__ import annotations

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F


class ReplayBuffer:
    """Fixed-capacity circular replay buffer of transitions."""

    def __init__(self, capacity: int, obs_dim: int, rng: np.random.Generator) -> None:
        self.capacity = capacity
        self.rng = rng
        self.states = np.zeros((capacity, obs_dim), dtype=np.float32)
        self.actions = np.zeros(capacity, dtype=np.int64)
        self.rewards = np.zeros(capacity, dtype=np.float32)
        self.next_states = np.zeros((capacity, obs_dim), dtype=np.float32)
        self.dones = np.zeros(capacity, dtype=np.float32)
        self.size = 0
        self.pos = 0

    def add(self, s, a: int, r: float, s_next, done: bool) -> None:
        """Store one transition, overwriting the oldest when full (circular)."""
        i = self.pos
        self.states[i] = s
        self.actions[i] = a
        self.rewards[i] = r
        self.next_states[i] = s_next
        self.dones[i] = float(done)
        self.pos = (self.pos + 1) % self.capacity
        self.size = min(self.size + 1, self.capacity)

    def sample(self, batch_size: int) -> tuple[torch.Tensor, ...]:
        """Uniformly sample a minibatch as tensors ``(s, a, r, s', done)``."""
        idx = self.rng.integers(0, self.size, size=batch_size)
        return (
            torch.as_tensor(self.states[idx]),
            torch.as_tensor(self.actions[idx]),
            torch.as_tensor(self.rewards[idx]),
            torch.as_tensor(self.next_states[idx]),
            torch.as_tensor(self.dones[idx]),
        )


class QNetwork(nn.Module):
    """Two-hidden-layer MLP mapping observations to action-values."""

    def __init__(self, obs_dim: int, n_actions: int, hidden: int = 128) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(obs_dim, hidden),
            nn.ReLU(),
            nn.Linear(hidden, hidden),
            nn.ReLU(),
            nn.Linear(hidden, n_actions),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)


class DuelingQNetwork(nn.Module):
    """Dueling architecture: Q(s,a) = V(s) + (A(s,a) - mean_a A(s,a)).

    With the mean subtracted, the ``value`` stream equals ``mean_a Q(s, a)``.
    """

    def __init__(self, obs_dim: int, n_actions: int, hidden: int = 128) -> None:
        super().__init__()
        self.trunk = nn.Sequential(nn.Linear(obs_dim, hidden), nn.ReLU())
        self.value = nn.Sequential(nn.Linear(hidden, hidden), nn.ReLU(), nn.Linear(hidden, 1))
        self.advantage = nn.Sequential(
            nn.Linear(hidden, hidden), nn.ReLU(), nn.Linear(hidden, n_actions)
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h = self.trunk(x)
        value = self.value(h)
        advantage = self.advantage(h)
        return value + (advantage - advantage.mean(dim=1, keepdim=True))


def bootstrap_value(
    q_next_target: torch.Tensor, q_next_online: torch.Tensor | None = None, double: bool = False
) -> torch.Tensor:
    """Next-state value for the TD target: plain ``max`` or Double-DQN selection split.

    Plain: ``max_a Q_target(s', a)``. Double: ``Q_target(s', argmax_a Q_online(s', a))`` —
    the online net *selects* the action, the target net *evaluates* it (Chapter 6).
    """
    if double:
        if q_next_online is None:
            raise ValueError("double=True requires q_next_online for action selection")
        actions = q_next_online.argmax(dim=1, keepdim=True)
        return q_next_target.gather(1, actions).squeeze(1)
    return q_next_target.max(dim=1).values


def td_target(
    rewards: torch.Tensor,
    next_states: torch.Tensor,
    dones: torch.Tensor,
    target_net: nn.Module,
    gamma: float,
    online_net: nn.Module | None = None,
    double: bool = False,
) -> torch.Tensor:
    """Done-masked Bellman optimality target ``r + gamma (1 - done) * bootstrap``."""
    with torch.no_grad():
        q_next_target = target_net(next_states)
        q_next_online = online_net(next_states) if (double and online_net is not None) else None
        boot = bootstrap_value(q_next_target, q_next_online, double=double)
        return rewards + gamma * (1.0 - dones) * boot


def hard_update(target_net: nn.Module, online_net: nn.Module) -> None:
    """Copy online weights into the target network (theta^- <- theta)."""
    target_net.load_state_dict(online_net.state_dict())


def soft_update(target_net: nn.Module, online_net: nn.Module, tau: float) -> None:
    """Polyak average: theta^- <- tau theta + (1 - tau) theta^-."""
    for tp, p in zip(target_net.parameters(), online_net.parameters(), strict=True):
        tp.data.mul_(1.0 - tau).add_(tau * p.data)


def train(
    env_name: str = "CartPole-v1",
    total_steps: int = 40_000,
    seed: int = 0,
    gamma: float = 0.99,
    lr: float = 1e-3,
    batch_size: int = 64,
    capacity: int = 10_000,
    learning_starts: int = 1000,
    target_update: int = 500,
    eps_decay_steps: int = 10_000,
    double: bool = False,
    dueling: bool = False,
) -> tuple[nn.Module, list[float]]:
    """Train DQN on a state-based control env. Returns ``(online_net, episode_returns)``."""
    import gymnasium as gym

    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    env = gym.make(env_name)
    obs_dim = int(env.observation_space.shape[0])
    n_actions = int(env.action_space.n)

    Net = DuelingQNetwork if dueling else QNetwork
    online = Net(obs_dim, n_actions)
    target = Net(obs_dim, n_actions)
    hard_update(target, online)
    optimizer = torch.optim.Adam(online.parameters(), lr=lr)
    buffer = ReplayBuffer(capacity, obs_dim, rng)

    returns: list[float] = []
    obs, _ = env.reset(seed=seed)
    ep_return = 0.0
    for step in range(total_steps):
        eps = max(0.05, 1.0 - step / eps_decay_steps)
        if rng.random() < eps:
            action = int(rng.integers(n_actions))
        else:
            with torch.no_grad():
                action = int(online(torch.as_tensor(obs, dtype=torch.float32)).argmax())
        next_obs, reward, terminated, truncated, _ = env.step(action)
        done = terminated or truncated
        buffer.add(obs, action, float(reward), next_obs, terminated)  # bootstrap mask on terminated
        obs = next_obs
        ep_return += float(reward)
        if done:
            returns.append(ep_return)
            ep_return = 0.0
            obs, _ = env.reset()

        if buffer.size >= learning_starts:
            s, a, r, s_next, d = buffer.sample(batch_size)
            target_q = td_target(r, s_next, d, target, gamma, online_net=online, double=double)
            q = online(s).gather(1, a.unsqueeze(1)).squeeze(1)
            # Huber loss: its gradient is the error clipped to [-1, 1].
            loss = F.smooth_l1_loss(q, target_q)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            if step % target_update == 0:
                hard_update(target, online)

    env.close()
    return online, returns


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steps", type=int, default=40_000)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--double", action="store_true")
    parser.add_argument("--dueling", action="store_true")
    args = parser.parse_args()

    _net, returns = train(
        total_steps=args.steps, seed=args.seed, double=args.double, dueling=args.dueling
    )
    tag = f"{'Double ' if args.double else ''}{'Dueling ' if args.dueling else ''}DQN".strip()
    last = returns[-20:] if returns else [0.0]
    print(f"{tag} on CartPole-v1: {len(returns)} episodes in {args.steps} steps")
    print(
        f"  mean return (last 20): {np.mean(last):.1f}   max: {max(returns) if returns else 0:.0f}"
    )
    print("  (random-policy baseline is about 22)")


if __name__ == "__main__":
    main()
