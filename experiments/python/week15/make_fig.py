"""Render the ch15 MPC figure from the Julia companion's exported trajectory.

The data is produced by ``experiments/julia/week15/figure_data.jl`` (run as a
subprocess) so the figure cannot drift from the tested Julia dynamics — this
script only parses and plots. No plotting dependency is added to the Julia env
(R9). Output: ``guides/web/public/figures/ch15/mpc-trajectory.png``.

Usage (from the repo root)::

    python experiments/python/week15/make_fig.py
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.figure import Figure

REPO_ROOT = Path(__file__).resolve().parents[3]
JULIA_PROJECT = REPO_ROOT / "experiments" / "julia"
EXPORT_SCRIPT = JULIA_PROJECT / "week15" / "figure_data.jl"
OUT_PATH = REPO_ROOT / "guides" / "web" / "public" / "figures" / "ch15" / "mpc-trajectory.png"
U_MAX = 1.0  # the input bound in figure_data.jl
STEPS_SHOWN = 10  # right panel: the bound is active in the first steps only


def export_trajectory() -> dict:
    """Run the Julia exporter and parse its line-oriented output."""
    result = subprocess.run(
        ["julia", f"--project={JULIA_PROJECT}", str(EXPORT_SCRIPT)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    P = None
    c = None
    V = None
    U = None
    states: list[tuple[float, float, float]] = []
    for line in result.stdout.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "P":
            P = np.array([[float(parts[1]), float(parts[2])], [float(parts[3]), float(parts[4])]])
        elif parts[0] == "c":
            c = float(parts[1])
        elif parts[0] == "V":
            V = np.array([float(v) for v in parts[1:]])
        elif parts[0] == "U":
            U = np.array([float(v) for v in parts[1:]])
        elif parts[0] == "X":
            states.append((float(parts[2]), float(parts[3]), float(parts[4])))
    if P is None or c is None or V is None or U is None or not states:
        raise RuntimeError(f"incomplete export from {EXPORT_SCRIPT}:\n{result.stdout}")
    arr = np.array(states)
    return {"P": P, "c": c, "V": V, "U": U, "x1": arr[:, 0], "x2": arr[:, 1], "lyap": arr[:, 2]}


def ellipse_points(P: np.ndarray, c: float, n: int = 400) -> tuple[np.ndarray, np.ndarray]:
    """Boundary of {x : x' P x = c} for a 2x2 SPD P."""
    vals, vecs = np.linalg.eigh(P)
    theta = np.linspace(0.0, 2.0 * np.pi, n)
    unit = np.vstack([np.cos(theta), np.sin(theta)])
    scaled = vecs @ (np.sqrt(c / vals)[:, None] * unit)
    return scaled[0], scaled[1]


def draw(data: dict) -> Figure:
    """Phase plane (left); the MPC value and the terminal cost at each state x_k (right).

    ``V[k]``, ``U[k]`` and ``lyap[k]`` all belong to the state ``x_k``, so the three are drawn
    at step ``k``, starting from 0.
    """
    fig, (ax_phase, ax_decay) = plt.subplots(1, 2, figsize=(11, 4.2))

    ex, ey = ellipse_points(data["P"], data["c"])
    ax_phase.plot(ex, ey, color="tab:orange", lw=1.5, label=r"terminal region $\Omega$")
    ax_phase.plot(
        data["x1"], data["x2"], "-o", color="tab:blue", ms=3, lw=1.2, label="closed-loop trajectory"
    )
    ax_phase.scatter(
        [data["x1"][0]], [data["x2"][0]], color="tab:blue", zorder=5, label="start $x_0$"
    )
    ax_phase.scatter([0], [0], color="black", marker="x", zorder=5, label="origin")
    ax_phase.set_xlabel("$x_1$ (position)")
    ax_phase.set_ylabel("$x_2$ (velocity)")
    ax_phase.set_title("Closed-loop trajectory and terminal region")
    ax_phase.legend(fontsize=8, loc="best")
    ax_phase.grid(alpha=0.3)
    ax_phase.set_aspect("equal", adjustable="datalim")

    # The curves coincide once no bound is active, so the value gets the larger open marker.
    steps_v = np.arange(len(data["V"]))
    steps_l = np.arange(len(data["lyap"]))
    for i, k in enumerate(np.flatnonzero(np.abs(data["U"]) >= U_MAX - 1e-6)):
        label = "input at the bound" if i == 0 else None
        ax_decay.axvspan(k - 0.5, k + 0.5, color="0.9", lw=0, zorder=0, label=label)
    ax_decay.plot(
        steps_v,
        data["V"],
        "-o",
        color="tab:blue",
        ms=8,
        mfc="none",
        lw=1.2,
        label=r"MPC value $V_N(x_k)$",
    )
    ax_decay.plot(
        steps_l, data["lyap"], "-s", color="tab:orange", ms=3, label=r"terminal cost $x_k^T P x_k$"
    )
    ax_decay.set_xlim(-0.5, STEPS_SHOWN + 0.5)
    ax_decay.set_xlabel("step $k$")
    ax_decay.set_ylabel("value")
    ax_decay.set_title(f"MPC value and terminal cost, first {STEPS_SHOWN} steps")
    ax_decay.legend(fontsize=8, loc="best")
    ax_decay.grid(alpha=0.3)

    fig.tight_layout()
    return fig


def main() -> None:
    fig = draw(export_trajectory())
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PATH, dpi=120, bbox_inches="tight")
    print(f"wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
