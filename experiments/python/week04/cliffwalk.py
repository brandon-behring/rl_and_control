"""Cliff-walking MDP as a generic ``(P, R)`` MDP (Sutton & Barto Example 6.6).

Companion to Chapter 4 (Week 4). A grid whose bottom-row interior is a cliff: every
move costs ``step_reward`` (-1), stepping toward a cliff cell costs ``cliff_reward``
(-100) and teleports the agent back to the start, and reaching the goal (bottom-right)
ends the episode. Built in the ``dp.py`` representation so the optimal policy and
value come from ``dp.value_iteration`` — the exact oracle the learned SARSA/Q-learning
policies in ``test_td.py`` are checked against.

The optimal (greedy) route hugs the cliff edge. An on-policy learner (SARSA) that keeps
exploring with a fixed ``epsilon = 0.1`` prefers a safer route one row up, which is the
whole point of the chapter's on-/off-policy comparison. The safer route belongs to the
fixed ``epsilon``: below about 0.016 the route along the edge is best for SARSA too.

Run::

    PYTHONPATH=. python experiments/python/week04/cliffwalk.py

Original implementation (not ported); released with the guide.
"""

from __future__ import annotations

import numpy as np

# (row, col) deltas for actions up, right, down, left.
_MOVES = [(-1, 0), (0, 1), (1, 0), (0, -1)]
ACTION_ARROWS = {0: "^", 1: ">", 2: "v", 3: "<"}


def cliff_mdp(
    rows: int = 4,
    cols: int = 6,
    step_reward: float = -1.0,
    cliff_reward: float = -100.0,
) -> tuple[np.ndarray, np.ndarray, list[int], int, int]:
    """Build the cliff-walking ``(P, R)`` plus terminal list, start, and goal.

    Returns
    -------
    (P, R, terminals, start, goal) : tuple
        ``P`` shape ``(S, A, S)``, ``R`` shape ``(S, A)``, the terminal-state list
        (just the goal), and the start/goal state indices.
    """
    n_states, n_actions = rows * cols, 4
    start = (rows - 1) * cols + 0
    goal = (rows - 1) * cols + (cols - 1)
    cliff = {(rows - 1) * cols + c for c in range(1, cols - 1)}
    P = np.zeros((n_states, n_actions, n_states))
    R = np.zeros((n_states, n_actions))

    for s in range(n_states):
        if s == goal or s in cliff:
            P[s, :, s] = 1.0  # goal absorbing; cliff cells are never occupied
            continue
        row, col = divmod(s, cols)
        for a in range(n_actions):
            d_row, d_col = _MOVES[a]
            n_row, n_col = row + d_row, col + d_col
            if not (0 <= n_row < rows and 0 <= n_col < cols):
                n_row, n_col = row, col  # bounce off the boundary
            s_next = n_row * cols + n_col
            if s_next in cliff:
                P[s, a, start] += 1.0  # fall: reset to start
                R[s, a] += cliff_reward
            else:
                P[s, a, s_next] += 1.0
                R[s, a] += step_reward
    return P, R, [goal], start, goal


def render_policy(policy: np.ndarray, rows: int, cols: int, start: int, goal: int) -> str:
    """Render a deterministic policy as an arrow grid (S = start, G = goal, C = cliff)."""
    cliff = {(rows - 1) * cols + c for c in range(1, cols - 1)}
    cells = []
    for s in range(rows * cols):
        if s == start:
            cells.append("S")
        elif s == goal:
            cells.append("G")
        elif s in cliff:
            cells.append("C")
        else:
            cells.append(ACTION_ARROWS.get(int(policy[s]), "?"))
    return "\n".join(" ".join(cells[r * cols : (r + 1) * cols]) for r in range(rows))


def greedy_path(
    P: np.ndarray, Q: np.ndarray, start: int, goal: int, max_steps: int = 100
) -> list[int]:
    """States that the greedy policy of ``Q`` visits from ``start`` (moves are deterministic)."""
    path = [start]
    while path[-1] != goal and len(path) <= max_steps:
        s = path[-1]
        path.append(int(np.argmax(P[s, int(np.argmax(Q[s]))])))
    return path


def main() -> None:
    import argparse
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "week01"))
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import dp  # noqa: E402
    from td import epsilon_greedy_fixed_point, q_learning, sarsa  # noqa: E402

    parser = argparse.ArgumentParser(description="SARSA and Q-learning on the cliff.")
    parser.add_argument("--rows", type=int, default=4)
    parser.add_argument("--cols", type=int, default=6)
    parser.add_argument("--episodes", type=int, default=12_000)
    parser.add_argument("--gamma", type=float, default=0.95)
    parser.add_argument("--alpha", type=float, default=0.05)
    parser.add_argument("--epsilon", type=float, default=0.1)
    args = parser.parse_args()

    P, R, terminals, start, goal = cliff_mdp(args.rows, args.cols)
    vi = dp.value_iteration(P, R, args.gamma)
    q_exact = epsilon_greedy_fixed_point(P, R, args.gamma, args.epsilon)
    fixed = {"alpha": args.alpha, "epsilon": args.epsilon}
    q_q = q_learning(
        P, R, args.gamma, terminals, args.episodes, np.random.default_rng(0), start, **fixed
    )
    q_s = sarsa(
        P, R, args.gamma, terminals, args.episodes, np.random.default_rng(0), start, **fixed
    )

    print(
        f"Cliff {args.rows}x{args.cols}, gamma={args.gamma}, {args.episodes} episodes, "
        f"fixed epsilon={args.epsilon}, alpha={args.alpha}"
    )
    print(f"  Q-learning max_a Q(start)  = {q_q[start].max():.2f}   exact: {vi.values[start]:.2f}")
    print(
        f"  SARSA      max_a Q(start)  = {q_s[start].max():.2f}   exact: {q_exact[start].max():.2f}"
    )
    print("\noptimal policy (value iteration):")
    print(render_policy(vi.policy, args.rows, args.cols, start, goal))
    print("\nQ-learning greedy policy:")
    print(render_policy(q_q.argmax(axis=1), args.rows, args.cols, start, goal))
    print("\nSARSA greedy policy:")
    print(render_policy(q_s.argmax(axis=1), args.rows, args.cols, start, goal))


if __name__ == "__main__":
    main()
