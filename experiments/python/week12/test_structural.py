"""Mathematical-correctness tests for the Week-12 structural-properties companion.

These assert the chapter's claims, not merely that the code runs: the stability tests
agree with the eigenvalues; the Lyapunov solution is symmetric positive definite iff A is
Hurwitz, with zero residual; the Kalman rank conditions classify the
controllable/observable examples and their rank-deficient duals; the controllability
Gramian solves its Lyapunov equation and is positive definite iff controllable; and
controllability is transpose-dual to observability (Prop. 12.1).

Run::

    PYTHONPATH=. pytest experiments/python/week12/test_structural.py -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from structural import (  # noqa: E402
    controllability_gramian,
    controllability_matrix,
    damped_oscillator,
    is_controllable,
    is_hurwitz,
    is_observable,
    is_positive_definite,
    is_schur,
    lyapunov_solve,
    observability_matrix,
    uncontrollable_pair,
    unobservable_pair,
    unstable_system,
)

try:
    import control  # noqa: E402  # optional cross-check library

    _HAVE_CONTROL = True
except ImportError:  # pragma: no cover
    _HAVE_CONTROL = False

pytestmark = pytest.mark.tier1


def test_hurwitz_and_schur_match_eigenvalues() -> None:
    A_stable = np.array([[-1.0, 2.0], [0.0, -3.0]])  # eigenvalues -1, -3
    assert is_hurwitz(A_stable)  # both Re < 0 -> stable flow
    assert not is_schur(A_stable)  # |-3| > 1 -> unstable map
    A_schur = np.array([[0.5, 0.1], [0.0, -0.3]])  # |eig| = 0.5, 0.3 < 1
    assert is_schur(A_schur)
    assert is_hurwitz(np.diag([-0.5, -0.3]))
    assert not is_hurwitz(unstable_system())  # eigenvalues 1, 2


def test_lyapunov_certifies_hurwitz() -> None:
    A, _, _ = damped_oscillator()
    Q = np.eye(2)
    P = lyapunov_solve(A, Q)
    assert np.allclose(P, P.T)  # symmetric
    assert is_positive_definite(P)  # Hurwitz -> P > 0
    assert np.allclose(A.T @ P + P @ A, -Q, atol=1e-10)  # residual zero


def test_lyapunov_fails_for_unstable() -> None:
    A = unstable_system()  # eigenvalues 1, 2 (no zero-sum pair, so P is unique)
    P = lyapunov_solve(A, np.eye(2))
    assert np.allclose(A.T @ P + P @ A, -np.eye(2), atol=1e-10)  # still solves it
    assert not is_positive_definite(P)  # but P is not PD -> A not Hurwitz


def test_controllability_rank_conditions() -> None:
    A, B, _ = damped_oscillator()
    assert is_controllable(A, B)
    assert np.linalg.matrix_rank(controllability_matrix(A, B)) == 2
    A_u, B_u = uncontrollable_pair()
    assert not is_controllable(A_u, B_u)
    assert np.linalg.matrix_rank(controllability_matrix(A_u, B_u)) == 1


def test_observability_rank_conditions() -> None:
    A, _, C = damped_oscillator()
    assert is_observable(A, C)
    assert np.linalg.matrix_rank(observability_matrix(A, C)) == 2
    A_o, C_o = unobservable_pair()
    assert not is_observable(A_o, C_o)
    assert np.linalg.matrix_rank(observability_matrix(A_o, C_o)) == 1


def test_duality_observability_is_dual_controllability() -> None:
    rng = np.random.default_rng(0)
    A = rng.normal(size=(3, 3))
    B = rng.normal(size=(3, 2))
    # Prop 12.1: O(A^T, B^T) = C(A, B)^T exactly.
    assert np.allclose(observability_matrix(A.T, B.T), controllability_matrix(A, B).T)
    # And the structural verdicts coincide.
    assert is_controllable(A, B) == is_observable(A.T, B.T)


def test_gramian_solves_lyapunov_and_tracks_controllability() -> None:
    A, B, _ = damped_oscillator()
    W_c = controllability_gramian(A, B)
    assert np.allclose(A @ W_c + W_c @ A.T, -B @ B.T, atol=1e-10)
    assert is_positive_definite(W_c)  # controllable Hurwitz -> W_c > 0
    A_u, B_u = uncontrollable_pair()  # stable but uncontrollable
    W_u = controllability_gramian(A_u, B_u)
    assert np.allclose(A_u @ W_u + W_u @ A_u.T, -B_u @ B_u.T, atol=1e-10)
    assert not is_positive_definite(W_u)  # singular Gramian -> not controllable


def test_gramian_rejects_unstable_system() -> None:
    with pytest.raises(ValueError):
        controllability_gramian(unstable_system(), np.array([[1.0], [1.0]]))


def test_numerical_rank_depends_on_tolerance_convention() -> None:
    # Exercise 6: (A, eps*B) is controllable for every eps > 0. numpy's DEFAULT rank
    # tolerance is relative (sigma_max * max(m,n) * eps_machine), hence scale-invariant,
    # so it reports full rank at every eps; a FIXED absolute tolerance reads the
    # down-scaled controllability matrix as rank-deficient.
    A = np.array([[0.0, 1.0], [-2.0, -0.4]])
    big = controllability_matrix(A, np.array([[0.0], [1.0]]))
    tiny = controllability_matrix(A, np.array([[0.0], [1e-12]]))
    assert np.linalg.matrix_rank(big) == 2
    assert np.linalg.matrix_rank(tiny) == 2  # relative default: scale-invariant
    assert np.linalg.matrix_rank(tiny, tol=1e-9) < 2  # absolute threshold flips


@pytest.mark.skipif(not _HAVE_CONTROL, reason="python-control not installed")
def test_cross_check_against_python_control() -> None:
    A, B, C = damped_oscillator()
    assert np.allclose(controllability_matrix(A, B), control.ctrb(A, B))
    assert np.allclose(observability_matrix(A, C), control.obsv(A, C))
    A_u, B_u = uncontrollable_pair()
    lib_controllable = np.linalg.matrix_rank(control.ctrb(A_u, B_u)) == 2
    assert lib_controllable == is_controllable(A_u, B_u)  # both say "uncontrollable"
