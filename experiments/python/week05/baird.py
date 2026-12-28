"""Baird's counterexample: the deadly triad made to diverge.

Companion to Chapter 5 (Week 5). Reproduces Baird's counterexample as Sutton & Barto
present it (Section 11.2, Figures 11.1 and 11.2): seven states, an eight-dimensional linear
feature map, zero reward everywhere (so the exact solution ``theta = 0`` has zero error), a
target policy that always takes the "solid" action (to the seventh state), and off-policy
semi-gradient updates with uniform state weighting. The update of one sweep is the linear
map ``theta <- (I + alpha A) theta``. For ``gamma > 15/17`` the matrix ``A`` has an
eigenvalue with positive real part, so the weights diverge. The features can represent
every value function, so the projection plays no part: the step itself is unstable.

One sweep adds up the updates of the seven states. With step size ``alpha`` it is therefore
7 times as large as the averaged update ``theta <- theta + alpha (b - A_mu theta)`` of the
chapter, and ``A = -7 A_mu`` (here ``b = 0``).

Run::

    PYTHONPATH=. python experiments/python/week05/baird.py
    PYTHONPATH=. python experiments/python/week05/baird.py --plot   # regenerate the figure

Reference: Sutton & Barto, *Reinforcement Learning*, 2nd ed., Section 11.2, Figs 11.1-11.2;
Baird (1995), "Residual Algorithms." Original implementation (not ported).
"""

from __future__ import annotations

import numpy as np

N_STATES = 7  # states 0..5 are "upper"; state 6 is the "lower" state
N_FEATURES = 8
LOWER = 6


def baird_features() -> np.ndarray:
    """The 7x8 feature matrix of Baird's counterexample.

    Upper state ``j`` (0..5): a 2 in component ``j`` and a 1 in the shared last
    component. Lower state: a 1 in component 6 and a 2 in the shared last component.
    """
    Phi = np.zeros((N_STATES, N_FEATURES))
    for j in range(6):
        Phi[j, j] = 2.0
        Phi[j, N_FEATURES - 1] = 1.0
    Phi[LOWER, LOWER] = 1.0
    Phi[LOWER, N_FEATURES - 1] = 2.0
    return Phi


def update_matrix(Phi: np.ndarray, gamma: float) -> np.ndarray:
    """Expected off-policy semi-gradient update matrix ``A`` (uniform state weighting).

    The target policy always moves to the lower state, so the TD error at state ``s`` is
    ``delta(s) = (gamma * Phi[LOWER] - Phi[s]) @ theta`` and the swept update is
    ``sum_s delta(s) Phi[s] = A theta`` with ``A = sum_s Phi[s] (gamma Phi[LOWER] - Phi[s])^T``.
    """
    target_feat = gamma * Phi[LOWER]
    return sum(np.outer(Phi[s], target_feat - Phi[s]) for s in range(N_STATES))


def run_baird(
    gamma: float = 0.99,
    alpha: float = 0.01,
    n_iter: int = 1000,
    theta0: np.ndarray | None = None,
    target_update: int = 1,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Iterate the expected off-policy semi-gradient update (it diverges at the defaults).

    ``target_update = C`` computes the bootstrap target from a copy of the weights that is
    refreshed every ``C`` sweeps, as the target network of Chapter 6 does. ``C = 1`` is
    plain semi-gradient TD.

    Returns
    -------
    (thetas, norms, A) : tuple
        Per-iteration weight vectors ``(n_iter+1, 8)``, their L2 norms ``(n_iter+1,)``,
        and the update matrix ``A``.
    """
    Phi = baird_features()
    A = update_matrix(Phi, gamma)
    if theta0 is None:
        theta0 = np.ones(N_FEATURES)
        theta0[LOWER] = 10.0  # the standard Sutton & Barto starting weights
    B = gamma * np.outer(Phi.sum(axis=0), Phi[LOWER])  # the bootstrap part of A
    theta = theta0.astype(float)
    thetas = [theta.copy()]
    for k in range(n_iter):
        if k % target_update == 0:
            frozen = theta
        theta = theta + alpha * (A @ theta + B @ (frozen - theta))
        thetas.append(theta.copy())
    thetas = np.array(thetas)
    norms = np.linalg.norm(thetas, axis=1)
    return thetas, norms, A


def save_divergence_figure(path) -> None:
    """Render the committed divergence figure (eight weight trajectories)."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    thetas, norms, _ = run_baird(n_iter=1000)
    fig, ax = plt.subplots(figsize=(6, 4))
    for k in range(N_FEATURES):
        ax.plot(np.abs(thetas[:, k]) + 1e-12, lw=1.0, alpha=0.7)
    ax.plot(norms, "k--", lw=1.6, label=r"$\|\theta\|_2$")
    ax.set_yscale("log")
    ax.set_xlabel("sweep")
    ax.set_ylabel("weight magnitude (log scale)")
    ax.set_title(r"Baird's counterexample: off-policy semi-gradient TD diverges ($\gamma=0.99$)")
    ax.legend(loc="upper left")
    from pathlib import Path

    Path(path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=120, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    import argparse
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true", help="regenerate the committed figure")
    args = parser.parse_args()

    _thetas, norms, A = run_baird()
    eigs = np.linalg.eigvals(A)
    print("Baird's counterexample (off-policy semi-gradient TD, gamma=0.99):")
    print(f"  max real eigenvalue of A = {eigs.real.max():+.4f}  (>0 => divergence)")
    print(
        f"  ||theta|| : {norms[0]:.2f} (start) -> {norms[-1]:.3e} (after {len(norms) - 1} sweeps)"
    )
    print(f"  growth factor = {norms[-1] / norms[0]:.3e}")

    if args.plot:
        out = (
            Path(__file__).resolve().parents[3]
            / "guides/web/public/figures/ch05/baird-divergence.png"
        )
        save_divergence_figure(out)
        print(f"\nsaved divergence figure to {out}")


if __name__ == "__main__":
    main()
