"""Temporal-difference learning: TD(0) prediction, SARSA, and Q-learning.

Companion to Chapter 4 (Week 4). All three form the TD error from sampled transitions
on a generic finite, episodic MDP ``(P, R, terminals)`` — no model is used in the
update, only the sampled successor — and the Week-1 ``dp`` solvers provide the exact
oracle the tests check against. SARSA bootstraps off the sampled next action
(on-policy); Q-learning bootstraps off the greedy action (off-policy).

Step-size / exploration schedules: with ``glie=True`` the control methods use
visit-count step sizes ``alpha = 1 / N(s, a)`` (Robbins--Monro) and linearly decaying
``epsilon`` (greedy in the limit with infinite exploration), so they converge to the
optimal policy; with ``glie=False`` they use the fixed ``alpha`` and ``epsilon``
passed in, which is the regime that exposes the on-/off-policy gap on the cliff.

Run::

    PYTHONPATH=. pytest experiments/python/week04/test_td.py -q

Original implementation (not ported); released with the guide.
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np


def _sample_step(
    P: np.ndarray, R: np.ndarray, s: int, a: int, rng: np.random.Generator
) -> tuple[float, int]:
    """Sample ``(reward, next_state)`` for taking action ``a`` in state ``s``."""
    s_next = int(rng.choice(P.shape[0], p=P[s, a]))
    return float(R[s, a]), s_next


def _epsilon_greedy(Q: np.ndarray, s: int, epsilon: float, rng: np.random.Generator) -> int:
    """Epsilon-greedy action at ``s`` w.r.t. action-value table ``Q``."""
    if rng.random() < epsilon:
        return int(rng.integers(Q.shape[1]))
    return int(np.argmax(Q[s]))


def td0_prediction(
    P: np.ndarray,
    R: np.ndarray,
    policy: np.ndarray,
    gamma: float,
    terminals: Sequence[int],
    n_episodes: int,
    rng: np.random.Generator,
    alpha: float | None = None,
    start: int | None = None,
    max_steps: int = 10_000,
) -> np.ndarray:
    """TD(0) prediction of ``v_pi`` (Chapter 4, Prop. 4.1).

    With ``alpha=None`` uses a visit-count step size ``1 / N(s)`` (Robbins--Monro), so
    the estimate converges to ``v_pi``; pass a float for a fixed step size.
    """
    n_states = R.shape[0]
    terminal_set = set(terminals)
    nonterminal = [s for s in range(n_states) if s not in terminal_set]
    V = np.zeros(n_states)
    visits = np.zeros(n_states, dtype=int)
    for _ in range(n_episodes):
        s = int(rng.choice(nonterminal)) if start is None else int(start)
        for _step in range(max_steps):
            if s in terminal_set:
                break
            a = int(rng.choice(R.shape[1], p=policy[s]))
            reward, s_next = _sample_step(P, R, s, a, rng)
            visits[s] += 1
            step = (1.0 / visits[s]) if alpha is None else alpha
            bootstrap = 0.0 if s_next in terminal_set else gamma * V[s_next]
            V[s] += step * (reward + bootstrap - V[s])
            s = s_next
    return V


def sarsa(
    P: np.ndarray,
    R: np.ndarray,
    gamma: float,
    terminals: Sequence[int],
    n_episodes: int,
    rng: np.random.Generator,
    start: int,
    alpha: float = 0.5,
    epsilon: float = 0.1,
    glie: bool = False,
    max_steps: int = 10_000,
) -> np.ndarray:
    """SARSA: on-policy TD control (Chapter 4, Prop. 4.2). Returns the action-value Q."""
    n_states, n_actions = R.shape
    terminal_set = set(terminals)
    Q = np.zeros((n_states, n_actions))
    counts = np.zeros((n_states, n_actions), dtype=int)
    for episode in range(n_episodes):
        eps = epsilon * (1.0 - episode / n_episodes) if glie else epsilon
        s = start
        a = _epsilon_greedy(Q, s, eps, rng)
        for _step in range(max_steps):
            reward, s_next = _sample_step(P, R, s, a, rng)
            done = s_next in terminal_set
            a_next = _epsilon_greedy(Q, s_next, eps, rng) if not done else 0
            counts[s, a] += 1
            step = (1.0 / counts[s, a]) if glie else alpha
            target = reward + (0.0 if done else gamma * Q[s_next, a_next])
            Q[s, a] += step * (target - Q[s, a])
            if done:
                break
            s, a = s_next, a_next
    return Q


def q_learning(
    P: np.ndarray,
    R: np.ndarray,
    gamma: float,
    terminals: Sequence[int],
    n_episodes: int,
    rng: np.random.Generator,
    start: int,
    alpha: float = 0.5,
    epsilon: float = 0.1,
    glie: bool = False,
    max_steps: int = 10_000,
) -> np.ndarray:
    """Q-learning: off-policy TD control (Watkins & Dayan, 1992). Returns Q.

    The target uses ``max_a Q(s', a)`` (the sampled Bellman optimality backup), so Q
    converges to the optimal action-value regardless of the exploratory behaviour.
    """
    n_states, n_actions = R.shape
    terminal_set = set(terminals)
    Q = np.zeros((n_states, n_actions))
    counts = np.zeros((n_states, n_actions), dtype=int)
    for episode in range(n_episodes):
        eps = epsilon * (1.0 - episode / n_episodes) if glie else epsilon
        s = start
        for _step in range(max_steps):
            a = _epsilon_greedy(Q, s, eps, rng)
            reward, s_next = _sample_step(P, R, s, a, rng)
            done = s_next in terminal_set
            counts[s, a] += 1
            step = (1.0 / counts[s, a]) if glie else alpha
            target = reward + (0.0 if done else gamma * Q[s_next].max())
            Q[s, a] += step * (target - Q[s, a])
            if done:
                break
            s = s_next
    return Q
