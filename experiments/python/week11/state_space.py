"""Linear state-space models and transfer functions.

Companion to Chapter 11 (Week 11) — the first control-theory companion (Python, on
``scipy`` + the ``python-control`` library). Builds the mass-spring-damper plant,
converts between state-space and transfer-function forms, simulates responses, and
discretizes a continuous model via exact zero-order hold (the matrix exponential) and
forward Euler.

Run::

    PYTHONPATH=. pytest experiments/python/week11/test_state_space.py -q
    PYTHONPATH=. python experiments/python/week11/state_space.py --plot

Reference: Åström & Murray, *Feedback Systems*, 2nd ed. (free at fbsbook.org).
Original implementation (not ported).
"""

from __future__ import annotations

import control
import numpy as np
from scipy.linalg import expm


def mass_spring_damper(m: float = 1.0, c: float = 0.4, k: float = 2.0) -> control.StateSpace:
    """State-space model of ``m q'' + c q' + k q = u`` with state ``(q, q')``.

    Output is position ``q``, so the transfer function is ``1 / (m s^2 + c s + k)``.
    """
    A = np.array([[0.0, 1.0], [-k / m, -c / m]])
    B = np.array([[0.0], [1.0 / m]])
    C = np.array([[1.0, 0.0]])
    D = np.array([[0.0]])
    return control.ss(A, B, C, D)


def transfer_function(sys: control.StateSpace) -> control.TransferFunction:
    """Convert a state-space model to its transfer function ``C(sI-A)^{-1}B + D``."""
    return control.ss2tf(sys)


def freq_response(sys, w: float) -> complex:
    """Evaluate the (SISO) transfer function at ``s = j w`` as a complex scalar."""
    return complex(np.asarray(sys(1j * w)).reshape(-1)[0])


def discretize_zoh(A: np.ndarray, dt: float) -> np.ndarray:
    """Exact zero-order-hold state-transition matrix ``A_d = exp(A * dt)``."""
    return expm(A * dt)


def zoh_pair(A: np.ndarray, B: np.ndarray, dt: float) -> tuple[np.ndarray, np.ndarray]:
    """Exact zero-order-hold pair ``(A_d, B_d)`` for an input held constant over ``dt``.

    ``A_d = exp(A dt)`` and ``B_d = (int_0^dt exp(A tau) dtau) B`` are the top blocks of one
    matrix exponential, ``exp([[A, B], [0, 0]] dt) = [[A_d, B_d], [0, I]]``. No inverse of
    ``A`` is needed, so ``A`` may be singular (as for the double integrator).
    """
    n, m = B.shape
    block = np.zeros((n + m, n + m))
    block[:n, :n] = A
    block[:n, n:] = B
    top = expm(block * dt)[:n]
    return top[:, :n], top[:, n:]


def discretize_euler(A: np.ndarray, dt: float) -> np.ndarray:
    """Forward-Euler state-transition matrix ``A_d ~= I + A * dt`` (first-order ZOH)."""
    return np.eye(A.shape[0]) + A * dt


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--m", type=float, default=1.0)
    parser.add_argument("--c", type=float, default=0.4)
    parser.add_argument("--k", type=float, default=2.0)
    parser.add_argument(
        "--plot", action="store_true", help="save a step-response plot (matplotlib)"
    )
    args = parser.parse_args()

    sys = mass_spring_damper(args.m, args.c, args.k)
    tf = transfer_function(sys)
    print(f"Mass-spring-damper (m={args.m}, c={args.c}, k={args.k})")
    print(f"  transfer function: {tf}")
    print(f"  poles (= eig A): {np.round(sys.poles(), 4)}")
    print(f"  DC gain H(0) = {control.dcgain(sys):.4f}  (analytic 1/k = {1.0 / args.k:.4f})")

    if args.plot:
        from pathlib import Path

        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        t, y = control.step_response(sys, T=np.linspace(0, 40, 2000))
        fig, ax = plt.subplots(figsize=(5, 3))
        ax.plot(t, y)
        ax.axhline(1.0 / args.k, ls="--", color="k", lw=0.8, label="DC gain 1/k")
        ax.set_xlabel("time")
        ax.set_ylabel("position q")
        ax.set_title("Mass-spring-damper step response")
        ax.legend()
        out = Path(__file__).resolve().parents[3] / "guides/web/public/figures/ch11/msd-step.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out, dpi=120, bbox_inches="tight")
        print(f"  saved step-response plot to {out}")


if __name__ == "__main__":
    main()
