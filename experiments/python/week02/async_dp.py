"""Asynchronous dynamic programming: Gauss--Seidel value iteration and model-based
prioritized sweeping.

Companion to Chapter 2 (Week 2). Both methods keep the Bellman optimality backup of
Chapter 1 but drop the uniform synchronous sweep: Gauss--Seidel updates states in
place (reusing freshly written values within a pass), and prioritized sweeping
orders updates by Bellman-residual magnitude through a priority queue, refreshing
only a backed-up state's predecessors (Moore & Atkeson, 1993). The Week-1 ``dp.py``
operators are *reused*, not reimplemented, so every method is validated against the
same reference fixed point.

Run::

    PYTHONPATH=. pytest experiments/python/week02/test_async_dp.py -q
    PYTHONPATH=. python experiments/python/week02/async_dp.py
    PYTHONPATH=. python experiments/python/week02/async_dp.py --plot   # needs matplotlib

Original implementation (not ported); released with the guide.
"""

from __future__ import annotations

import argparse
import heapq
import sys
from pathlib import Path

import numpy as np

# Reuse the Week-1 core (dp.py) and the same-directory gridworld builder, robust to
# how the script is launched.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "week01"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp  # noqa: E402
from gridworld import gridworld_mdp, render_policy  # noqa: E402


def gauss_seidel_value_iteration(
    P: np.ndarray,
    R: np.ndarray,
    gamma: float,
    tol: float = 1e-10,
    max_iter: int = 100_000,
    v_init: np.ndarray | None = None,
) -> tuple[np.ndarray, int, int]:
    """Gauss--Seidel (in-place) value iteration (Chapter 2, Def. 2.1).

    Sweeps states in index order, overwriting ``V[s] = (T* V)(s)`` immediately so
    later states in the same sweep see the updated value. Stops when the largest
    change in a sweep falls below ``tol * (1 - gamma) / gamma``, the threshold of
    synchronous VI; the same argument certifies ``||V - v_*||_inf < tol``.

    Returns
    -------
    (V, n_sweeps, backups) : tuple
        Converged values, number of full sweeps, and total single-state backups
        (``n_sweeps * n_states``).

    Raises
    ------
    RuntimeError
        If the sweep change does not fall below the threshold within ``max_iter``.
    """
    n_states, _ = dp.validate_mdp(P, R, gamma)
    V = np.zeros(n_states) if v_init is None else np.array(v_init, dtype=float)
    threshold = tol * (1.0 - gamma) / gamma if gamma > 0.0 else np.inf
    backups = 0
    for sweep in range(1, max_iter + 1):
        delta = 0.0
        for s in range(n_states):
            v_new = float((R[s] + gamma * (P[s] @ V)).max())
            delta = max(delta, abs(v_new - V[s]))
            V[s] = v_new  # in-place: subsequent states this sweep see v_new
            backups += 1
        if delta < threshold:
            return V, sweep, backups
    raise RuntimeError(
        f"Gauss--Seidel VI did not converge in {max_iter} sweeps (last delta {delta:.2e})"
    )


def _predecessors(P: np.ndarray) -> list[set[int]]:
    """``preds[s]`` = states that can reach ``s`` under some action (``P[*, *, s] > 0``)."""
    n_states, n_actions, _ = P.shape
    preds: list[set[int]] = [set() for _ in range(n_states)]
    for s in range(n_states):
        for a in range(n_actions):
            for s_next in np.nonzero(P[s, a] > 0.0)[0]:
                preds[int(s_next)].add(s)
    return preds


def prioritized_sweeping(
    P: np.ndarray,
    R: np.ndarray,
    gamma: float,
    theta: float = 1e-10,
    max_backups: int = 10_000_000,
    v_init: np.ndarray | None = None,
) -> tuple[np.ndarray, int, int]:
    """Model-based prioritized sweeping (Moore & Atkeson, 1993; Chapter 2).

    Maintains a max-priority queue keyed by each state's Bellman residual
    ``|(T* V)(s) - V(s)|``. Pops the largest-residual state, backs it up, then
    re-evaluates and re-queues only that state's *predecessors* (the states whose
    backup depends on it). Only the latest entry of a state counts: older ones carry
    an out-of-date residual and are skipped on pop (lazy deletion). Terminates when
    every residual is at most ``theta``, which gives
    ``||V - v_*||_inf <= theta / (1 - gamma)`` (Chapter 2): for sup-norm accuracy
    ``eps``, pass ``theta = eps * (1 - gamma)``.

    Returns
    -------
    (V, updates, evaluations) : tuple
        Converged values, the number of value updates, and the number of residual
        evaluations. An evaluation computes one full backup ``(T* V)(s)``, so it
        costs as much as a state backup of synchronous VI. The method makes one for
        every state at the start and one for every predecessor of an updated state.

    Raises
    ------
    RuntimeError
        If ``max_backups`` updates leave a residual above ``theta``.
    """
    n_states, _ = dp.validate_mdp(P, R, gamma)
    V = np.zeros(n_states) if v_init is None else np.array(v_init, dtype=float)
    preds = _predecessors(P)
    evaluations = 0
    latest = [0] * n_states  # number of the latest evaluation of each state
    # (-residual, evaluation number, state, backed-up value); ties go first come, first served
    heap: list[tuple[float, int, int, float]] = []

    def evaluate(s: int) -> None:
        """Queue ``s`` at its current residual; every older entry of ``s`` goes stale."""
        nonlocal evaluations
        evaluations += 1
        latest[s] = evaluations
        q_max = float((R[s] + gamma * (P[s] @ V)).max())
        residual = abs(q_max - V[s])
        if residual > theta:
            heapq.heappush(heap, (-residual, evaluations, s, q_max))

    for s in range(n_states):
        evaluate(s)

    updates = 0
    while heap:
        neg_residual, number, s, q_max = heapq.heappop(heap)
        if number != latest[s]:
            continue  # stale entry: the residual of s has been re-evaluated since
        if updates == max_backups:
            raise RuntimeError(
                f"prioritized sweeping did not converge in {max_backups} updates "
                f"(residual {-neg_residual:.2e} above theta {theta:.2e})"
            )
        V[s] = q_max
        updates += 1
        for s_pred in preds[s]:
            evaluate(s_pred)
    return V, updates, evaluations


def save_value_heatmap(values: np.ndarray, n_rows: int, n_cols: int, path: Path) -> None:
    """Save a heatmap of the value function (optional; needs matplotlib).

    Written for the learner running ``--plot`` locally; ch02 is intentionally
    figure-free, so this artifact is not committed or embedded in the chapter.
    """
    import matplotlib.pyplot as plt  # lazy: only when --plot is requested

    fig, ax = plt.subplots(figsize=(4, 4))
    grid = values.reshape(n_rows, n_cols)
    im = ax.imshow(grid, cmap="viridis")
    for r in range(n_rows):
        for c in range(n_cols):
            ax.text(c, r, f"{grid[r, c]:.2f}", ha="center", va="center", color="w", fontsize=7)
    ax.set_title(r"Gridworld optimal value $v_*$")
    fig.colorbar(im, ax=ax)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=120, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=int, default=8)
    parser.add_argument("--cols", type=int, default=8)
    parser.add_argument("--slip", type=float, default=0.2)
    parser.add_argument("--gamma", type=float, default=0.95)
    parser.add_argument("--plot", action="store_true", help="save a value heatmap (matplotlib)")
    args = parser.parse_args()

    P, R = gridworld_mdp(args.rows, args.cols, slip=args.slip)
    n_states = P.shape[0]
    goal = n_states - 1

    # Correctness: run every method to tight accuracy and confirm one fixed point.
    pi = dp.policy_iteration(P, R, args.gamma)
    vi = dp.value_iteration(P, R, args.gamma, tol=1e-10)
    gs_values, gs_sweeps, _ = gauss_seidel_value_iteration(P, R, args.gamma, tol=1e-10)
    ps_values, _, _ = prioritized_sweeping(P, R, args.gamma, theta=1e-10)
    agree = (
        np.allclose(vi.values, gs_values, atol=1e-6)
        and np.allclose(vi.values, ps_values, atol=1e-6)
        and np.allclose(vi.values, pi.values, atol=1e-6)
    )
    print(f"Stochastic gridworld {args.rows}x{args.cols}, slip={args.slip}, gamma={args.gamma}")
    print(
        f"  synchronous VI: {vi.n_iter} sweeps   Gauss--Seidel: {gs_sweeps} sweeps   "
        f"policy iter.: {pi.n_iter} iters"
    )
    print(f"  all methods agree on v_* (tight): {agree}")

    # Work to reach a target accuracy. On this grid prioritized sweeping makes fewer value
    # updates, but it evaluates the residual of every predecessor after each update, and one
    # such evaluation costs as much as one synchronous backup.
    print("\n  work to reach target accuracy (synchronous backups vs prioritized sweeping):")
    for eps in (1e-1, 1e-2, 1e-3, 1e-6):
        vi_e = dp.value_iteration(P, R, args.gamma, tol=eps)
        _, ps_u, ps_e = prioritized_sweeping(P, R, args.gamma, theta=eps * (1.0 - args.gamma))
        print(
            f"    eps={eps:.0e}:  sync {vi_e.n_iter * n_states:>7}   "
            f"prioritized {ps_u:>7} updates, {ps_e:>7} evaluations"
        )

    v_grid = vi.values.reshape(args.rows, args.cols)
    print("\noptimal value v_* (grid):")
    print(np.array2string(v_grid, precision=3, suppress_small=True))
    print("\ngreedy policy (arrows, * = goal):")
    print(render_policy(vi.policy, args.rows, args.cols, goal))

    if args.plot:
        out = (
            Path(__file__).resolve().parents[3]
            / "guides/web/public/figures/ch02/gridworld-v-star.png"
        )
        save_value_heatmap(vi.values, args.rows, args.cols, out)
        print(f"\nsaved value heatmap to {out}")


if __name__ == "__main__":
    main()
