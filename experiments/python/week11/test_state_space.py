"""Mathematical-correctness tests for the Week-11 state-space companion.

These assert correctness against closed forms and the chapter's claims, not just that
the code runs: the mass-spring-damper transfer function equals 1/(m s^2 + c s + k); the
SS->TF->SS round-trip preserves the frequency response; the step response settles to the
DC gain H(0)=1/k; exact ZOH equals the matrix exponential while Euler is its first-order
truncation; and the transfer function is invariant under a state-similarity transform
(Prop. 11.1).

Run::

    PYTHONPATH=. pytest experiments/python/week11/test_state_space.py -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import control
import numpy as np
import pytest
import scipy.linalg as sla

sys.path.insert(0, str(Path(__file__).resolve().parent))
from state_space import (  # noqa: E402
    discretize_euler,
    discretize_zoh,
    freq_response,
    mass_spring_damper,
)

pytestmark = pytest.mark.tier1

M, C, K = 1.0, 0.4, 2.0


def test_msd_transfer_function_matches_analytic() -> None:
    sysm = mass_spring_damper(M, C, K)
    for w in (0.1, 0.5, 1.0, 3.0):
        s = 1j * w
        analytic = 1.0 / (M * s**2 + C * s + K)
        assert np.isclose(freq_response(sysm, w), analytic, atol=1e-9)


def test_ss_tf_roundtrip_preserves_response() -> None:
    sysm = mass_spring_damper(M, C, K)
    tf = control.ss2tf(sysm)
    sys2 = control.tf2ss(tf)
    for w in (0.1, 1.0, 5.0):
        assert np.isclose(freq_response(sysm, w), freq_response(sys2, w), atol=1e-8)


def test_step_final_value_is_dc_gain() -> None:
    sysm = mass_spring_damper(M, C, K)
    assert np.isclose(control.dcgain(sysm), 1.0 / K, atol=1e-9)
    t, y = control.step_response(sysm, T=np.linspace(0, 80, 4000))
    assert np.isclose(y[-1], 1.0 / K, atol=1e-2)  # underdamped, settled by t=80


def test_zoh_equals_matrix_exponential() -> None:
    sysm = mass_spring_damper(M, C, K)
    A = np.asarray(sysm.A)
    dt = 0.05
    assert np.allclose(discretize_zoh(A, dt), sla.expm(A * dt))
    dsys = control.c2d(sysm, dt, method="zoh")  # python-control's ZOH must agree
    assert np.allclose(np.asarray(dsys.A), sla.expm(A * dt), atol=1e-9)


def test_euler_is_first_order_truncation_of_zoh() -> None:
    A = np.asarray(mass_spring_damper(M, C, K).A)
    # Small step: Euler ~ ZOH to O(dt^2); large step: they diverge (Euler drops curvature).
    assert np.allclose(discretize_euler(A, 1e-3), discretize_zoh(A, 1e-3), atol=1e-5)
    assert not np.allclose(discretize_euler(A, 0.5), discretize_zoh(A, 0.5), atol=1e-2)


def test_transfer_function_invariant_under_similarity() -> None:
    # Prop 11.1: x = T z leaves H(s) unchanged.
    sysm = mass_spring_damper(M, C, K)
    A, B, Cm, D = (np.asarray(sysm.A), np.asarray(sysm.B), np.asarray(sysm.C), np.asarray(sysm.D))
    rng = np.random.default_rng(0)
    T = rng.normal(size=(2, 2))
    while abs(np.linalg.det(T)) < 1e-2:
        T = rng.normal(size=(2, 2))
    Ti = np.linalg.inv(T)
    sys2 = control.ss(Ti @ A @ T, Ti @ B, Cm @ T, D)
    for w in (0.1, 1.0, 5.0):
        assert np.isclose(freq_response(sysm, w), freq_response(sys2, w), atol=1e-7)
