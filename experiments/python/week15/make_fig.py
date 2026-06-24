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

REPO_ROOT = Path(__file__).resolve().parents[3]
JULIA_PROJECT = REPO_ROOT / "experiments" / "julia"
EXPORT_SCRIPT = JULIA_PROJECT / "week15" / "figure_data.jl"
OUT_PATH = REPO_ROOT / "guides" / "web" / "public" / "figures" / "ch15" / "mpc-trajectory.png"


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
        elif parts[0] == "X":
            states.append((float(parts[2]), float(parts[3]), float(parts[4])))
    if P is None or c is None or V is None or not states:
        raise RuntimeError(f"incomplete export from {EXPORT_SCRIPT}:\n{result.stdout}")
    arr = np.array(states)
    return {"P": P, "c": c, "V": V, "x1": arr[:, 0], "x2": arr[:, 1], "lyap": arr[:, 2]}


def ellipse_points(P: np.ndarray, c: float, n: int = 400) -> tuple[np.ndarray, np.ndarray]:
    """Boundary of {x : x' P x = c} for a 2x2 SPD P."""
    vals, vecs = np.linalg.eigh(P)
    theta = np.linspace(0.0, 2.0 * np.pi, n)
    unit = np.vstack([np.cos(theta), np.sin(theta)])
    scaled = vecs @ (np.sqrt(c / vals)[:, None] * unit)
    return scaled[0], scaled[1]


def main() -> None:
    data = export_trajectory()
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

    steps_v = np.arange(1, len(data["V"]) + 1)
    steps_l = np.arange(len(data["lyap"]))
    ax_decay.plot(steps_v, data["V"], "-o", color="tab:blue", ms=3, label=r"MPC value $V_N(x_k)$")
    ax_decay.plot(
        steps_l, data["lyap"], "-s", color="tab:orange", ms=3, label=r"terminal cost $x_k^T P x_k$"
    )
    ax_decay.set_xlabel("step $k$")
    ax_decay.set_ylabel("value")
    ax_decay.set_yscale("log")
    ax_decay.set_title("Monotone decrease (Lyapunov)")
    ax_decay.legend(fontsize=8, loc="best")
    ax_decay.grid(alpha=0.3)

    fig.tight_layout()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PATH, dpi=120, bbox_inches="tight")
    print(f"wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
