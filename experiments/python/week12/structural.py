"""Structural properties of linear state-space models.

Companion to Chapter 12 (Week 12). Builds on the Week-11 state-space model and answers
the questions that precede controller design: is the system internally stable (Hurwitz /
Schur, certified by the Lyapunov equation), can the input steer the whole state
(controllability), can the output reconstruct it (observability), and how the two are
bound together by transpose duality. Pure ``numpy`` + ``scipy.linalg`` for the algorithms,
cross-checked against ``python-control``.

Run::

    PYTHONPATH=. pytest experiments/python/week12/test_structural.py -q
    PYTHONPATH=. python experiments/python/week12/structural.py --scaling-demo

References: Sontag, *Mathematical Control Theory*, 2nd ed. (free at sontaglab.org);
Astrom & Murray, *Feedback Systems*, 2nd ed. Original implementation (not ported).
"""

from __future__ import annotations

import numpy as np
from scipy.linalg import solve_continuous_lyapunov

# --- stability -------------------------------------------------------------------


def is_hurwitz(A: np.ndarray, tol: float = 1e-12) -> bool:
    """Return ``True`` if every eigenvalue of ``A`` has strictly negative real part.

    Hurwitz ``A`` is exactly the condition for the continuous-time flow ``x' = A x``
    to be asymptotically stable (Theorem 12.1).
    """
    return bool(np.max(np.real(np.linalg.eigvals(A))) < -tol)


def is_schur(A: np.ndarray, tol: float = 1e-12) -> bool:
    """Return ``True`` if every eigenvalue of ``A`` lies strictly inside the unit disk.

    Schur ``A`` (spectral radius < 1) is the discrete-time asymptotic-stability
    condition for ``x_{k+1} = A x_k`` (Theorem 12.1).
    """
    return bool(np.max(np.abs(np.linalg.eigvals(A))) < 1.0 - tol)


def lyapunov_solve(A: np.ndarray, Q: np.ndarray) -> np.ndarray:
    """Solve the continuous Lyapunov equation ``A^T P + P A = -Q`` for ``P``.

    ``scipy.linalg.solve_continuous_lyapunov(a, q)`` solves ``a X + X a^H = q``; with
    ``a = A^T`` and ``q = -Q`` this is exactly ``A^T P + P A = -Q``. For Hurwitz ``A`` and
    ``Q > 0`` the unique solution ``P`` is symmetric positive definite (Theorem 12.2).

    Raises:
        ValueError: if two eigenvalues of ``A`` sum to zero. The solution is then not unique
            or does not exist, and SciPy would return an arbitrary matrix. Rounding can hide
            such a pair, above all when ``A`` is defective, so the result is checked too: a
            ``P`` that misses the equation by more than 1e-6 relative to ``Q`` is rejected.
    """
    eigenvalues = np.linalg.eigvals(A)
    smallest_sum = np.min(np.abs(np.add.outer(eigenvalues, eigenvalues)))
    if smallest_sum <= 1e-14 * np.max(np.abs(eigenvalues)):
        raise ValueError("two eigenvalues of A sum to zero: no unique Lyapunov solution")
    P = solve_continuous_lyapunov(A.T, -Q)
    if np.linalg.norm(A.T @ P + P @ A + Q) > 1e-6 * np.linalg.norm(Q):
        raise ValueError("no accurate solution: the Lyapunov equation is (nearly) singular")
    return P


def is_positive_definite(P: np.ndarray, tol: float = 1e-9) -> bool:
    """Return ``True`` if ``P`` is symmetric positive definite.

    Symmetrizes ``P`` (guarding against round-off asymmetry) and checks that its
    smallest eigenvalue exceeds ``tol`` times its largest absolute eigenvalue. The
    threshold is relative, so rescaling ``P`` does not change the verdict.
    """
    eigenvalues = np.linalg.eigvalsh(0.5 * (P + P.T))
    return bool(eigenvalues[0] > tol * np.max(np.abs(eigenvalues)))


# --- controllability / observability --------------------------------------------


def controllability_matrix(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    """Kalman controllability matrix ``[B, AB, A^2 B, ..., A^{n-1} B]`` (Theorem 12.3)."""
    n = A.shape[0]
    blocks = [B]
    for _ in range(1, n):
        blocks.append(A @ blocks[-1])
    return np.hstack(blocks)


def observability_matrix(A: np.ndarray, C: np.ndarray) -> np.ndarray:
    """Observability matrix ``[C; CA; CA^2; ...; CA^{n-1}]`` (Theorem 12.4)."""
    n = A.shape[0]
    blocks = [C]
    for _ in range(1, n):
        blocks.append(blocks[-1] @ A)
    return np.vstack(blocks)


def is_controllable(A: np.ndarray, B: np.ndarray) -> bool:
    """Return ``True`` iff ``(A, B)`` is controllable (controllability matrix has rank n).

    The rank uses numpy's default tolerance. For a nearly rank-deficient matrix rounding can
    turn the verdict either way, so look at its singular values too (Exercise 6).
    """
    return int(np.linalg.matrix_rank(controllability_matrix(A, B))) == A.shape[0]


def is_observable(A: np.ndarray, C: np.ndarray) -> bool:
    """Return ``True`` iff ``(A, C)`` is observable (observability matrix has rank n).

    The caution about rounding in ``is_controllable`` applies here too.
    """
    return int(np.linalg.matrix_rank(observability_matrix(A, C))) == A.shape[0]


def controllability_gramian(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    """Infinite-horizon controllability Gramian ``W_c`` for Hurwitz ``A``.

    Solves the Lyapunov equation ``A W_c + W_c A^T = -B B^T``. ``W_c`` is positive
    definite iff ``(A, B)`` is controllable. Raises ``ValueError`` for non-Hurwitz ``A``,
    where the infinite-horizon integral does not converge.
    """
    if not is_hurwitz(A):
        raise ValueError("controllability_gramian requires a Hurwitz (stable) A.")
    return solve_continuous_lyapunov(A, -B @ B.T)


# --- canonical examples ----------------------------------------------------------


def damped_oscillator(
    m: float = 1.0, c: float = 0.4, k: float = 2.0
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Mass-spring-damper ``(A, B, C)`` — Hurwitz, controllable, and observable.

    Shares the Week-11 plant: state ``(q, q')``, force input, position output.
    """
    A = np.array([[0.0, 1.0], [-k / m, -c / m]])
    B = np.array([[0.0], [1.0 / m]])
    C = np.array([[1.0, 0.0]])
    return A, B, C


def uncontrollable_pair() -> tuple[np.ndarray, np.ndarray]:
    """A stable diagonal ``(A, B)`` whose second mode has no input coupling (rank C = 1)."""
    A = np.array([[-1.0, 0.0], [0.0, -2.0]])
    B = np.array([[1.0], [0.0]])
    return A, B


def unobservable_pair() -> tuple[np.ndarray, np.ndarray]:
    """Transpose-dual of ``uncontrollable_pair``: a stable ``(A, C)`` with rank O = 1."""
    A = np.array([[-1.0, 0.0], [0.0, -2.0]])
    C = np.array([[1.0, 0.0]])
    return A, C


def unstable_system() -> np.ndarray:
    """A non-Hurwitz ``A`` (eigenvalues 1, 2); its Lyapunov ``P`` is negative definite."""
    return np.array([[1.0, 0.0], [0.0, 2.0]])


def _scaling_demo() -> None:
    """Numerical rank under input scaling: numpy's *default* rank tolerance is relative
    (``sigma_max * max(m, n) * eps_machine``), hence scale-invariant -- it never flips
    under uniform scaling. A *fixed absolute* tolerance reads a down-scaled controllability
    matrix as rank-deficient, although ``(A, eps*B)`` is controllable for every eps > 0.
    """
    A = np.array([[0.0, 1.0], [-2.0, -0.4]])  # damped oscillator
    abs_tol = 1e-9
    print("rank-under-scaling: (A, eps*B) is controllable for every eps > 0")
    print(f"{'eps':>8}  {'min sing val':>13}  {'rank (default)':>14}  {'rank (tol=1e-9)':>16}")
    for eps in (1.0, 1e-3, 1e-6, 1e-9, 1e-12):
        B = np.array([[0.0], [eps]])
        ctrb = controllability_matrix(A, B)
        smin = float(np.linalg.svd(ctrb, compute_uv=False).min())
        r_default = int(np.linalg.matrix_rank(ctrb))  # relative tol: scale-invariant
        r_abs = int(np.linalg.matrix_rank(ctrb, tol=abs_tol))  # absolute tol: flips
        print(f"{eps:>8.0e}  {smin:>13.3e}  {r_default:>14d}  {r_abs:>16d}")


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--scaling-demo", action="store_true", help="run the numerical rank-under-scaling demo"
    )
    args = parser.parse_args()

    A_d, B_d, C_d = damped_oscillator()
    A_u, B_u = uncontrollable_pair()
    A_o, C_o = unobservable_pair()
    systems = [
        ("damped oscillator", A_d, B_d, C_d),
        ("uncontrollable", A_u, B_u, np.array([[1.0, 1.0]])),
        ("unobservable", A_o, np.array([[1.0], [1.0]]), C_o),
    ]
    print(f"{'system':>20}  {'hurwitz':>8}  {'controllable':>12}  {'observable':>10}")
    for name, A, B, C in systems:
        hz, ct, ob = is_hurwitz(A), is_controllable(A, B), is_observable(A, C)
        print(f"{name:>20}  {str(hz):>8}  {str(ct):>12}  {str(ob):>10}")

    if args.scaling_demo:
        print()
        _scaling_demo()


if __name__ == "__main__":
    main()
