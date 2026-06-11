"""Monte Carlo prediction and off-policy importance sampling.

Companion to Chapter 3 (Week 3). Estimates value functions from sampled episodes on
a generic finite, *episodic* MDP (terminal states absorbing). The estimate itself
uses no model — only realized returns; the model appears solely in the episode
sampler for this self-contained demo, and the Week-1 ``dp.policy_evaluation`` gives
the exact ``v_pi`` the tests check against.

Reward convention: ``R[s, a]`` is the expected immediate reward, which for the
random-walk MDP (deterministic rewards) equals the realized reward, so the sampler
reads step rewards directly from ``R``.

Run::

    PYTHONPATH=. pytest experiments/python/week03/test_mc.py -q

Original implementation (not ported); released with the guide.
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np


def generate_episode(
    P: np.ndarray,
    R: np.ndarray,
    policy: np.ndarray,
    terminals: Sequence[int],
    rng: np.random.Generator,
    start: int | None = None,
    max_steps: int = 10_000,
) -> list[tuple[int, int, float]]:
    """Sample one episode as a list of ``(state, action, reward)`` under ``policy``.

    Parameters
    ----------
    policy : ndarray, shape (S, A)
        Stochastic policy; ``policy[s]`` is the action distribution at ``s``.
    start : int, optional
        Forced start state; if ``None``, a non-terminal state is chosen uniformly.
    max_steps : int
        Safety cap; episodic MDPs terminate almost surely well within it.
    """
    n_states, n_actions = R.shape
    terminal_set = set(terminals)
    nonterminal = [s for s in range(n_states) if s not in terminal_set]
    s = int(rng.choice(nonterminal)) if start is None else int(start)
    episode: list[tuple[int, int, float]] = []
    for _ in range(max_steps):
        if s in terminal_set:
            break
        a = int(rng.choice(n_actions, p=policy[s]))
        reward = float(R[s, a])
        episode.append((s, a, reward))
        s = int(rng.choice(n_states, p=P[s, a]))
    return episode


def _discounted_returns(episode: list[tuple[int, int, float]], gamma: float) -> list[float]:
    """Return ``G_t`` for each step, computed backward (``G_t = r_{t+1} + gamma G_{t+1}``)."""
    returns = [0.0] * len(episode)
    g = 0.0
    for i in range(len(episode) - 1, -1, -1):
        g = episode[i][2] + gamma * g
        returns[i] = g
    return returns


def first_visit_mc_prediction(
    P: np.ndarray,
    R: np.ndarray,
    policy: np.ndarray,
    gamma: float,
    terminals: Sequence[int],
    n_episodes: int,
    rng: np.random.Generator,
    start: int | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """First-visit Monte Carlo estimate of ``v_pi`` (Chapter 3, Def. 3.1).

    Returns
    -------
    (V, counts) : tuple of ndarray
        ``V[s]`` is the mean first-visit return; ``counts[s]`` the number of episodes
        contributing to it (states never visited keep ``V = 0``).
    """
    n_states = R.shape[0]
    returns_sum = np.zeros(n_states)
    counts = np.zeros(n_states, dtype=int)
    for _ in range(n_episodes):
        episode = generate_episode(P, R, policy, terminals, rng, start=start)
        returns = _discounted_returns(episode, gamma)
        seen: set[int] = set()
        for i, (s, _a, _r) in enumerate(episode):
            if s not in seen:  # first visit only
                seen.add(s)
                returns_sum[s] += returns[i]
                counts[s] += 1
    V = np.zeros(n_states)
    nz = counts > 0
    V[nz] = returns_sum[nz] / counts[nz]
    return V, counts


def off_policy_mc_value(
    P: np.ndarray,
    R: np.ndarray,
    target: np.ndarray,
    behavior: np.ndarray,
    gamma: float,
    terminals: Sequence[int],
    start: int,
    n_episodes: int,
    rng: np.random.Generator,
    weighted: bool = False,
) -> float:
    """Off-policy MC estimate of ``v_target(start)`` from ``behavior`` data (Def. 3.2).

    Every episode is forced to begin at ``start``; the importance ratio is the
    product of ``target/behavior`` over the episode's action choices. With
    ``weighted=False`` this is the (unbiased) ordinary estimator; with
    ``weighted=True`` the (biased, lower-variance, consistent) weighted estimator.
    """
    rho_g = np.empty(n_episodes)
    rhos = np.empty(n_episodes)
    for k in range(n_episodes):
        episode = generate_episode(P, R, behavior, terminals, rng, start=start)
        g = 0.0
        for i in range(len(episode) - 1, -1, -1):
            g = episode[i][2] + gamma * g
        rho = 1.0
        for s, a, _r in episode:
            rho *= target[s, a] / behavior[s, a]
        rho_g[k] = rho * g
        rhos[k] = rho
    if weighted:
        denom = rhos.sum()
        return float(rho_g.sum() / denom) if denom > 0 else 0.0
    return float(rho_g.mean())
