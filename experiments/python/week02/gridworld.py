"""Parametric stochastic gridworld as a generic ``(P, R)`` MDP.

Companion to Chapter 2 (Week 2). Builds a slippery gridworld in the exact
``dp.py`` representation (``P`` shape ``(S, A, S)``, ``R`` shape ``(S, A)``) so the
asynchronous methods in ``async_dp.py`` can be checked against the Week-1 value-
and policy-iteration reference on the *same* MDP.

Dynamics
--------
States are grid cells ``s = row * n_cols + col``; actions are
``0=up, 1=right, 2=down, 3=left``. With probability ``1 - slip`` the agent moves
in the intended direction; with probability ``slip`` it slips, split uniformly
over the other three directions. Moves off the grid bounce back in place. A single
``goal`` cell is absorbing. The default reward is sparse — ``goal_reward`` on the
transition that *enters* the goal, ``-step_cost`` otherwise (default ``0``) — which
is the canonical setting in which prioritized sweeping concentrates work near the
goal frontier (Moore & Atkeson, 1993).

Original implementation (not ported); released with the guide.
"""

from __future__ import annotations

import numpy as np

# (row, col) deltas for actions up, right, down, left.
_MOVES = [(-1, 0), (0, 1), (1, 0), (0, -1)]
ACTION_ARROWS = {0: "^", 1: ">", 2: "v", 3: "<"}


def gridworld_mdp(
    n_rows: int = 8,
    n_cols: int = 8,
    goal: int | None = None,
    slip: float = 0.2,
    step_cost: float = 0.0,
    goal_reward: float = 1.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Construct ``(P, R)`` for a slippery gridworld.

    Parameters
    ----------
    n_rows, n_cols : int
        Grid dimensions; ``S = n_rows * n_cols`` states, ``A = 4`` actions.
    goal : int, optional
        Absorbing goal state index; defaults to the bottom-right cell ``S - 1``.
    slip : float in [0, 1)
        Probability the intended move is replaced by a uniformly random one of the
        other three directions.
    step_cost : float
        Cost subtracted on every non-goal-entering transition (reward ``-step_cost``).
    goal_reward : float
        Reward granted on the transition that enters ``goal``.

    Returns
    -------
    (P, R) : tuple of ndarray
        Transition kernel ``P[s, a, s']`` (rows sum to 1) and expected immediate
        reward ``R[s, a]``, ready for the ``dp.py`` operators.

    Raises
    ------
    ValueError
        If ``slip`` is not in ``[0, 1)`` or ``goal`` is out of range.
    """
    if not 0.0 <= slip < 1.0:
        raise ValueError(f"slip must lie in [0, 1); got {slip}")
    n_states, n_actions = n_rows * n_cols, 4
    if goal is None:
        goal = n_states - 1
    if not 0 <= goal < n_states:
        raise ValueError(f"goal must lie in [0, {n_states}); got {goal}")

    P = np.zeros((n_states, n_actions, n_states))
    R = np.zeros((n_states, n_actions))

    def step(row: int, col: int, action: int) -> int:
        d_row, d_col = _MOVES[action]
        n_row, n_col = row + d_row, col + d_col
        if 0 <= n_row < n_rows and 0 <= n_col < n_cols:
            return n_row * n_cols + n_col
        return row * n_cols + col  # bounce off the boundary

    for s in range(n_states):
        if s == goal:
            P[s, :, s] = 1.0  # absorbing; R[goal, :] stays 0
            continue
        row, col = divmod(s, n_cols)
        for a in range(n_actions):
            for a_actual in range(n_actions):
                prob = (1.0 - slip) if a_actual == a else slip / 3.0
                s_next = step(row, col, a_actual)
                P[s, a, s_next] += prob
                reward = goal_reward if s_next == goal else -step_cost
                R[s, a] += prob * reward
    return P, R


def render_policy(policy: np.ndarray, n_rows: int, n_cols: int, goal: int) -> str:
    """Render a deterministic policy as an arrow grid (goal marked ``*``)."""
    cells = [ACTION_ARROWS.get(int(a), "?") for a in policy]
    cells[goal] = "*"
    return "\n".join(" ".join(cells[r * n_cols : (r + 1) * n_cols]) for r in range(n_rows))
