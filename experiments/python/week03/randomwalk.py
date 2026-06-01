"""Episodic random-walk MDP as a generic ``(P, R)`` MDP with terminal states.

Companion to Chapter 3 (Week 3). A linear chain of ``n`` non-terminal states framed
by two absorbing terminals; from each non-terminal state action ``0`` steps left and
action ``1`` steps right (deterministically), and entering the right terminal yields
reward ``+1`` (all other transitions reward ``0``). This is the Sutton & Barto random
walk (Example 6.2) cast as an MDP with explicit left/right actions, so that under any
fixed policy the value function ``v_pi`` is available in closed form from the Week-1
linear solve ``dp.policy_evaluation`` — the exact oracle the Monte Carlo estimates in
``test_mc.py`` are checked against.

Because rewards are a deterministic function of ``(state, action)`` here, the expected
reward array ``R[s, a]`` *is* the realized reward, so the Monte Carlo episode sampler
can read rewards straight from ``R``.

Original implementation (not ported); released with the guide.
"""

from __future__ import annotations

import numpy as np


def random_walk_mdp(n_nonterminal: int = 5) -> tuple[np.ndarray, np.ndarray, list[int]]:
    """Build the random-walk ``(P, R)`` and its terminal-state list.

    States are ``0`` (left terminal), ``1..n`` (non-terminal), ``n+1`` (right
    terminal); actions are ``0 = left``, ``1 = right``. Terminals are absorbing with
    zero reward; entering the right terminal earns ``+1``.

    Returns
    -------
    (P, R, terminals) : tuple
        ``P`` shape ``(S, A, S)``, ``R`` shape ``(S, A)``, and the list of terminal
        state indices.
    """
    n_states, n_actions = n_nonterminal + 2, 2
    left_terminal, right_terminal = 0, n_states - 1
    P = np.zeros((n_states, n_actions, n_states))
    R = np.zeros((n_states, n_actions))
    for s in range(n_states):
        if s in (left_terminal, right_terminal):
            P[s, :, s] = 1.0  # absorbing, zero reward
            continue
        P[s, 0, s - 1] = 1.0  # left
        P[s, 1, s + 1] = 1.0  # right
        if s + 1 == right_terminal:
            R[s, 1] = 1.0  # entering the right terminal pays +1
    return P, R, [left_terminal, right_terminal]


def uniform_policy(n_states: int, n_actions: int = 2) -> np.ndarray:
    """Return the uniform-random stochastic policy, shape ``(S, A)``."""
    return np.full((n_states, n_actions), 1.0 / n_actions)
