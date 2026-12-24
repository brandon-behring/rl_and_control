"""Linear-quadratic regulation (LQR) and the LQG separation principle.

Companion to Chapter 13 (Week 13). LQR is exact dynamic programming: the finite-horizon
backward Riccati recursion is Chapter 1's value iteration on a quadratic value function,
and the infinite-horizon gain solves an algebraic Riccati equation. This module builds the
recursion, the discrete/continuous ARE gains (scipy + python-control cross-check), a
closed-loop cost simulator, the guaranteed margins of the discrete-time LQR loop, and Doyle's
example showing LQG forfeits LQR's gain margin.

Run::

    PYTHONPATH=. pytest experiments/python/week13/test_lqr.py -q
    PYTHONPATH=. python experiments/python/week13/lqr.py --doyle

References: Lewis, Vrabie & Syrmos, *Optimal Control*, 3rd ed.; Bertsekas, *Dynamic
Programming and Optimal Control*, Vol. I; Doyle (1978), "Guaranteed Margins for LQG
Regulators." Original implementation (not ported).
"""

from __future__ import annotations

import numpy as np
from scipy.linalg import solve_continuous_are, solve_discrete_are

# --- finite-horizon Riccati recursion -------------------------------------------


def riccati_recursion(
    A: np.ndarray, B: np.ndarray, Q: np.ndarray, R: np.ndarray, QN: np.ndarray, N: int
) -> tuple[list[np.ndarray], list[np.ndarray]]:
    """Backward finite-horizon Riccati recursion (Theorem 13.1).

    Returns ``(P_list, K_list)`` with ``P_list[k]`` the cost-to-go matrix at step ``k``
    (length ``N+1``, ``P_list[N] = QN``) and ``K_list[k]`` the gain in ``u_k = -K_list[k] x_k``
    (length ``N``).
    """
    P_list: list[np.ndarray] = [np.zeros_like(A)] * (N + 1)
    K_list: list[np.ndarray] = [np.zeros((B.shape[1], A.shape[0]))] * N
    P_list[N] = np.asarray(QN, dtype=float)
    for k in range(N - 1, -1, -1):
        P_next = P_list[k + 1]
        gain = np.linalg.solve(R + B.T @ P_next @ B, B.T @ P_next @ A)
        P_list[k] = Q + A.T @ P_next @ A - A.T @ P_next @ B @ gain
        K_list[k] = gain
    return P_list, K_list


def dare_gain(
    A: np.ndarray, B: np.ndarray, Q: np.ndarray, R: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Infinite-horizon discrete LQR: solve the DARE, return ``(P, K)`` (Theorem 13.2).

    ``K = (R + B^T P B)^{-1} B^T P A`` and the closed loop ``A - B K`` is Schur.
    """
    P = solve_discrete_are(A, B, Q, R)
    K = np.linalg.solve(R + B.T @ P @ B, B.T @ P @ A)
    return P, K


def care_gain(
    A: np.ndarray, B: np.ndarray, Q: np.ndarray, R: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Infinite-horizon continuous LQR: solve the CARE, return ``(P, K)``.

    ``K = R^{-1} B^T P`` and the closed loop ``A - B K`` is Hurwitz.
    """
    P = solve_continuous_are(A, B, Q, R)
    K = np.linalg.solve(R, B.T @ P)
    return P, K


def closed_loop_cost(
    A: np.ndarray, B: np.ndarray, Q: np.ndarray, R: np.ndarray, K: np.ndarray, x0, steps: int
) -> float:
    """Total discrete LQR stage cost of the loop ``u = -K x`` from ``x0`` over ``steps`` steps.

    For the infinite-horizon optimal ``K`` and large ``steps`` this converges to
    ``x0^T P x0`` (the optimal cost-to-go) — the check of Theorem 13.1 / Exercise 3.
    """
    x = np.asarray(x0, dtype=float).reshape(-1, 1)
    A_cl = A - B @ K
    total = 0.0
    for _ in range(steps):
        u = -K @ x
        total += float((x.T @ Q @ x + u.T @ R @ u).item())
        x = A_cl @ x
    return total


def spectral_abscissa(M: np.ndarray) -> float:
    """Max real part of eig(M) — continuous-time stability iff < 0 (Hurwitz)."""
    return float(np.max(np.real(np.linalg.eigvals(M))))


def spectral_radius(M: np.ndarray) -> float:
    """Max modulus of eig(M) — discrete-time stability iff < 1 (Schur)."""
    return float(np.max(np.abs(np.linalg.eigvals(M))))


def discrete_lqr_margins(B: np.ndarray, R: np.ndarray, P: np.ndarray) -> tuple[float, float, float]:
    """Guaranteed margins ``(beta_lo, beta_hi, phase)`` of a discrete LQR loop with one input.

    With ``alpha**2 = R / (R + B^T P B)``, the loop ``A - beta B K`` is Schur for every
    ``1/(1 + alpha) < beta < 1/(1 - alpha)`` and for every phase shift ``beta = exp(i theta)``
    with ``|theta| < phase = 2 arcsin(alpha / 2)`` radians (Prop. 13.1(ii)). These bounds hold
    for every plant with this ``alpha``; the exact margins of one loop can be wider.
    """
    if B.shape[1] != 1:
        raise ValueError(f"the bound is for a single input, got {B.shape[1]} inputs")
    alpha = float(np.sqrt(R[0, 0] / (R + B.T @ P @ B)[0, 0]))
    beta_hi = 1.0 / (1.0 - alpha) if alpha < 1.0 else float("inf")
    return 1.0 / (1.0 + alpha), beta_hi, 2.0 * float(np.arcsin(alpha / 2.0))


# --- Doyle (1978): LQG has no guaranteed margins --------------------------------


def doyle_plant() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Doyle's 1978 continuous-time example plant ``(A, B, C)``."""
    A = np.array([[1.0, 1.0], [0.0, 1.0]])
    B = np.array([[0.0], [1.0]])
    C = np.array([[1.0, 0.0]])
    return A, B, C


def doyle_gains(q: float = 1e6, sigma: float = 1e6) -> tuple[np.ndarray, np.ndarray]:
    """LQR gain ``K`` and Kalman gain ``L`` for Doyle's example.

    Cost ``Q = q [[1,1],[1,1]]``, ``R = 1``; process noise ``W = sigma [[1,1],[1,1]]``,
    measurement noise ``V = 1``. Large ``q``/``sigma`` drive the LQG gain margin to zero,
    while the LQR loop keeps the guaranteed ``(1/2, inf)`` margin of continuous time
    (Prop. 13.1(i)). In closed form ``K = f [1, 1]`` with ``f = 2 + sqrt(4 + q)`` and
    ``L = d [1, 1]^T`` with ``d = 2 + sqrt(4 + sigma)``.
    """
    A, B, C = doyle_plant()
    M = np.array([[1.0, 1.0], [1.0, 1.0]])
    one = np.array([[1.0]])
    _, K = care_gain(A, B, q * M, one)
    # Dual ARE for the steady-state Kalman filter: Sigma solves the CARE on (A^T, C^T, W, V).
    Sigma = solve_continuous_are(A.T, C.T, sigma * M, one)
    L = Sigma @ C.T  # measurement noise V = 1
    return K, L


def lqg_closed_loop(beta: float, K: np.ndarray, L: np.ndarray) -> np.ndarray:
    """Continuous LQG closed loop with input-gain perturbation ``beta`` (state ``[x; xhat]``).

    A gain error ``beta`` sits between the controller and the plant, so the *plant* sees
    ``-beta B K xhat`` while the Kalman filter is driven by the *commanded* control
    ``-K xhat`` (what the controller knows it sent). Hence ``beta`` multiplies only the
    top-right block; the observer block stays ``A - B K - L C``. At ``beta = 1`` the system
    is similar to ``block-diag(A - B K, A - L C)`` — the separation principle — so both
    spectra are Hurwitz; the off-diagonal coupling for ``beta != 1`` is what can destabilize.
    """
    A, B, C = doyle_plant()
    return np.block([[A, -beta * B @ K], [L @ C, A - B @ K - L @ C]])


def lqg_gain_interval(K: np.ndarray, L: np.ndarray) -> tuple[float, float]:
    """Exact interval of gain errors ``beta`` for which Doyle's LQG loop is Hurwitz.

    With ``K = f [1, 1]`` and ``L = d [1, 1]^T`` the closed loop has the characteristic polynomial
    ``s^4 + a s^3 + (m + 2) s^2 + (a + 2(beta - 1) df) s + 1 + (1 - beta) df``, where
    ``a = d + f - 4`` and ``m = (d - 2)(f - 2)``. For ``q, sigma > 0`` the Routh-Hurwitz test
    then gives the two ends below. The upper end is where the constant term vanishes.
    """
    f, d = float(K[0, 0]), float(L[0, 0])
    a, m = d + f - 4.0, (d - 2.0) * (f - 2.0)
    root = float(np.sqrt((a + 2.0 * m) ** 2 + 16.0 * m))
    return 1.0 - 2.0 * a * m / (d * f * (a + 2.0 * m + root)), 1.0 + 1.0 / (d * f)


def gain_margin_scan(betas) -> list[tuple[float, float, float]]:
    """For each ``beta``, the spectral abscissa of the LQR and LQG loops (Hurwitz iff < 0)."""
    A, B, _ = doyle_plant()
    K, L = doyle_gains()
    rows = []
    for beta in betas:
        lqr = spectral_abscissa(A - beta * B @ K)
        lqg = spectral_abscissa(lqg_closed_loop(beta, K, L))
        rows.append((beta, lqr, lqg))
    return rows


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--doyle", action="store_true", help="run the Doyle LQG margin demo")
    args = parser.parse_args()

    A = np.array([[1.0, 1.0], [0.0, 1.0]])
    B = np.array([[0.5], [1.0]])
    Q = np.eye(2)
    R = np.array([[1.0]])
    P, K = dare_gain(A, B, Q, R)
    print("discrete LQR (double integrator):")
    print(f"  gain K = {K.ravel()}")
    print(f"  closed-loop spectral radius = {spectral_radius(A - B @ K):.4f}  (Schur if < 1)")
    beta_lo, beta_hi, phase = discrete_lqr_margins(B, R, P)
    print(
        f"  guaranteed margins: {beta_lo:.4f} < beta < {beta_hi:.4f}, "
        f"phase >= {np.degrees(phase):.1f} deg (discrete time, one input)"
    )

    if args.doyle:
        print("\nDoyle (1978), continuous time: LQR tolerates every beta > 1/2; LQG does not.")
        print(f"{'beta':>8}  {'LQR abscissa':>14}  {'LQG abscissa':>14}")
        for beta, lqr, lqg in gain_margin_scan([0.5, 0.998, 0.9995, 1.0, 1.0001, 2.0]):
            print(f"{beta:>8.4f}  {lqr:>14.4f}  {lqg:>14.4f}")
        lqg_lo, lqg_hi = lqg_gain_interval(*doyle_gains())
        print(f"LQG loop stable for {lqg_lo:.6f} < beta < {lqg_hi:.9f}")


if __name__ == "__main__":
    main()
