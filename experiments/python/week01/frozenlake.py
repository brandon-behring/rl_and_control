"""Canonical FrozenLake showcase for the Week-1 dynamic-programming companion.

Builds a generic ``(P, R, gamma)`` MDP from Gymnasium's ``FrozenLake-v1`` and runs
value iteration and policy iteration from ``dp.py`` on it. Gymnasium is an
*optional* extra: the core algorithms and the correctness suite (``test_dp.py``)
have no environment dependency — only this showcase does.

Run::

    PYTHONPATH=. python experiments/python/week01/frozenlake.py
    PYTHONPATH=. python experiments/python/week01/frozenlake.py --deterministic
    PYTHONPATH=. python experiments/python/week01/frozenlake.py --plot   # needs matplotlib

References: Sutton & Barto Ch. 4 uses gridworlds of this kind; FrozenLake is the
standard slippery-gridworld MDP. Original implementation (not ported).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np

# Same-directory import of the companion core, robust to how the script is launched.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dp import policy_iteration, value_iteration  # noqa: E402

# FrozenLake action indices (Gymnasium convention).
ACTION_ARROWS = {0: "<", 1: "v", 2: ">", 3: "^"}


def frozenlake_mdp(
    map_name: str = "4x4", is_slippery: bool = True
) -> tuple[np.ndarray, np.ndarray]:
    """Construct ``(P, R)`` arrays for ``FrozenLake-v1``.

    Reads the exact transition table Gymnasium exposes at ``env.unwrapped.P``
    (a dict ``{s: {a: [(prob, next_state, reward, terminated), ...]}}``) and
    accumulates it into the dense ``P`` (S, A, S) kernel and the expected-reward
    ``R`` (S, A) array used by ``dp.py``. Terminal cells (holes, goal) are
    absorbing with zero ongoing reward, exactly as Gymnasium encodes them.

    Raises
    ------
    ImportError
        If Gymnasium, a core dependency, is not installed.
    """
    try:
        import gymnasium as gym
    except ImportError as exc:  # pragma: no cover - broken install only
        raise ImportError(
            "frozenlake_mdp requires Gymnasium, a core dependency: run `uv sync --extra dev`"
        ) from exc

    env = gym.make("FrozenLake-v1", map_name=map_name, is_slippery=is_slippery)
    n_states = int(env.observation_space.n)
    n_actions = int(env.action_space.n)
    P = np.zeros((n_states, n_actions, n_states))
    R = np.zeros((n_states, n_actions))
    for s, transitions in env.unwrapped.P.items():
        for a, outcomes in transitions.items():
            for prob, s_next, reward, _terminated in outcomes:
                P[s, a, s_next] += prob
                R[s, a] += prob * reward  # expected immediate reward
    env.close()
    return P, R


def render_policy(policy: np.ndarray, n_rows: int, n_cols: int) -> str:
    """Render a deterministic policy as an arrow grid for printing."""
    arrows = [ACTION_ARROWS.get(int(a), "?") for a in policy]
    return "\n".join(" ".join(arrows[r * n_cols : (r + 1) * n_cols]) for r in range(n_rows))


def save_value_heatmap(values: np.ndarray, n_rows: int, n_cols: int, path: Path) -> None:
    """Save a heatmap of the value function (optional; needs matplotlib)."""
    import matplotlib.pyplot as plt  # lazy: only when --plot is requested

    fig, ax = plt.subplots(figsize=(4, 4))
    grid = values.reshape(n_rows, n_cols)
    im = ax.imshow(grid, cmap="viridis")
    for r in range(n_rows):
        for c in range(n_cols):
            ax.text(c, r, f"{grid[r, c]:.2f}", ha="center", va="center", color="w")
    ax.set_title("FrozenLake optimal value $v_*$")
    ax.set_xticks(range(n_cols))
    ax.set_yticks(range(n_rows))
    ax.set_xlabel("column")
    ax.set_ylabel("row")
    fig.colorbar(im, ax=ax)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=120, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deterministic", action="store_true", help="disable slippage")
    parser.add_argument("--gamma", type=float, default=0.99)
    parser.add_argument("--plot", action="store_true", help="save a value heatmap (matplotlib)")
    args = parser.parse_args()

    P, R = frozenlake_mdp(is_slippery=not args.deterministic)
    n_states = P.shape[0]
    side = int(round(n_states**0.5))

    vi = value_iteration(P, R, args.gamma)
    pi = policy_iteration(P, R, args.gamma)

    print(
        f"FrozenLake-v1 ({'deterministic' if args.deterministic else 'slippery'}), "
        f"gamma={args.gamma}, |S|={n_states}"
    )
    print(f"value iteration: {vi.n_iter} sweeps; policy iteration: {pi.n_iter} iterations")
    print(f"VI and PI agree on v_*: {np.allclose(vi.values, pi.values, atol=1e-6)}")
    print("\noptimal value v_* (grid):")
    print(np.array2string(vi.values.reshape(side, side), precision=3, suppress_small=True))
    print("\ngreedy policy (arrows):")
    print(render_policy(vi.policy, side, side))

    if args.plot:
        out = (
            Path(__file__).resolve().parents[3]
            / "guides/web/public/figures/ch01/frozenlake-v-star.png"
        )
        save_value_heatmap(vi.values, side, side, out)
        print(f"\nsaved value heatmap to {out}")


if __name__ == "__main__":
    main()
