"""Mathematical-correctness tests for the Week-13 LQR/LQG companion.

These assert the chapter's claims, not merely that the code runs: the algebraic Riccati
equations are solved (zero residual) and the gains match python-control; the finite-horizon
Riccati recursion converges to the infinite-horizon ARE solution; the simulated optimal
closed-loop cost equals the value function x0^T P x0; the optimal closed loop is
Schur/Hurwitz; and Doyle's margin result -- full-state LQR keeps a [1/2, inf) gain margin
while the LQG output-feedback loop is destabilized by a small gain perturbation.

Run::

    PYTHONPATH=. pytest experiments/python/week13/test_lqr.py -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lqr import (  # noqa: E402
    care_gain,
    closed_loop_cost,
    dare_gain,
    doyle_gains,
    doyle_plant,
    lqg_closed_loop,
    riccati_recursion,
    spectral_abscissa,
    spectral_radius,
)

try:
    import control  # noqa: E402  # optional cross-check library

    _HAVE_CONTROL = True
except ImportError:  # pragma: no cover
    _HAVE_CONTROL = False

pytestmark = pytest.mark.tier1

# discrete double integrator (controllable; Q = I detectable -> DARE well-posed)
A_D = np.array([[1.0, 1.0], [0.0, 1.0]])
B_D = np.array([[0.5], [1.0]])
Q_D = np.eye(2)
R_D = np.array([[1.0]])

# continuous double integrator for the CARE checks
A_C = np.array([[0.0, 1.0], [0.0, 0.0]])
B_C = np.array([[0.0], [1.0]])


def test_dare_residual_zero() -> None:
    P, K = dare_gain(A_D, B_D, Q_D, R_D)
    rhs = (
        Q_D
        + A_D.T @ P @ A_D
        - A_D.T @ P @ B_D @ np.linalg.solve(R_D + B_D.T @ P @ B_D, B_D.T @ P @ A_D)
    )
    assert np.allclose(P, rhs, atol=1e-9)  # P solves the DARE (Theorem 13.2)
    assert np.allclose(P, P.T)
    assert np.allclose(K, np.linalg.solve(R_D + B_D.T @ P @ B_D, B_D.T @ P @ A_D))


def test_care_residual_zero() -> None:
    P, K = care_gain(A_C, B_C, np.eye(2), R_D)
    residual = A_C.T @ P + P @ A_C - P @ B_C @ np.linalg.solve(R_D, B_C.T @ P) + np.eye(2)
    assert np.allclose(residual, 0.0, atol=1e-9)
    assert np.allclose(K, np.linalg.solve(R_D, B_C.T @ P))  # K = R^{-1} B^T P


def test_finite_horizon_converges_to_are() -> None:
    P_inf, K_inf = dare_gain(A_D, B_D, Q_D, R_D)
    P_list, K_list = riccati_recursion(A_D, B_D, Q_D, R_D, Q_D, 100)
    assert np.allclose(P_list[0], P_inf, atol=1e-8)  # backward recursion -> ARE
    assert np.allclose(K_list[0], K_inf, atol=1e-8)  # converges to the stationary gain


def test_optimal_cost_equals_value_function() -> None:
    P, K = dare_gain(A_D, B_D, Q_D, R_D)
    for x0 in ([1.0, 0.0], [1.0, -1.0], [-2.0, 3.0]):
        sim = closed_loop_cost(A_D, B_D, Q_D, R_D, K, x0, steps=600)
        val = float(np.asarray(x0) @ P @ np.asarray(x0))
        assert np.isclose(sim, val, rtol=1e-6)  # optimal cost = x0^T P x0


def test_closed_loop_is_stable() -> None:
    _, K_d = dare_gain(A_D, B_D, Q_D, R_D)
    assert spectral_radius(A_D - B_D @ K_d) < 1.0  # discrete: Schur
    _, K_c = care_gain(A_C, B_C, np.eye(2), R_D)
    assert spectral_abscissa(A_C - B_C @ K_c) < 0.0  # continuous: Hurwitz


def test_riccati_iterates_are_symmetric_psd() -> None:
    P_list, _ = riccati_recursion(A_D, B_D, Q_D, R_D, Q_D, 40)
    for P in P_list:
        assert np.allclose(P, P.T)
        assert np.min(np.linalg.eigvalsh(0.5 * (P + P.T))) > -1e-9  # PSD cost-to-go


def test_lqr_keeps_gain_margin() -> None:
    # Prop 13.1: full-state LQR stays stable for every beta >= 1/2 (Doyle plant).
    A, B, _ = doyle_plant()
    K, _ = doyle_gains()
    for beta in (0.5, 1.0, 2.0, 5.0):
        assert spectral_abscissa(A - beta * B @ K) < 0.0


def test_lqg_loses_gain_margin() -> None:
    # Doyle 1978: LQG is stable at the nominal beta = 1 (separation principle) but a
    # +-10% input-gain perturbation destabilizes it -- no guaranteed margin.
    K, L = doyle_gains()
    assert spectral_abscissa(lqg_closed_loop(1.0, K, L)) < 0.0  # nominal: stable
    assert spectral_abscissa(lqg_closed_loop(0.9, K, L)) > 0.0  # -10%: unstable
    assert spectral_abscissa(lqg_closed_loop(1.1, K, L)) > 0.0  # +10%: unstable


@pytest.mark.skipif(not _HAVE_CONTROL, reason="python-control not installed")
def test_gains_match_python_control() -> None:
    _, K_d = dare_gain(A_D, B_D, Q_D, R_D)
    assert np.allclose(K_d, control.dlqr(A_D, B_D, Q_D, R_D)[0], atol=1e-7)
    _, K_c = care_gain(A_C, B_C, np.eye(2), R_D)
    assert np.allclose(K_c, control.lqr(A_C, B_C, np.eye(2), R_D)[0], atol=1e-7)
