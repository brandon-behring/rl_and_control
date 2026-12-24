"""Mathematical-correctness tests for the Week-11 state-space companion.

These assert correctness against closed forms and the chapter's claims, not just that
the code runs: the mass-spring-damper transfer function equals 1/(m s^2 + c s + k) for two
plants; the poles, damping ratio and step peak have their closed-form values; the
SS->TF->SS round-trip preserves the frequency response and returns other matrices; a hidden
growing mode leaves no trace in the transfer function; the step response settles to the DC
gain H(0)=1/k; exact ZOH equals the matrix exponential while Euler is its first-order
truncation and is stable only for steps below c/k; and the transfer function is invariant
under a state-similarity transform (Prop. 11.1).

Every comparison sets ``rtol=0``: numpy's default relative tolerance (1e-5) would otherwise
be looser than the absolute one that the test states.

Run::

    PYTHONPATH=. pytest experiments/python/week11/test_state_space.py -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import control
import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from state_space import (  # noqa: E402
    discretize_euler,
    discretize_zoh,
    freq_response,
    mass_spring_damper,
    transfer_function,
    zoh_pair,
)

pytestmark = pytest.mark.tier1

M, C, K = 1.0, 0.4, 2.0
# The second plant has m != 1, so a lost factor 1/m shows up.
PLANTS = ((M, C, K), (2.0, 0.3, 5.0))


def _matrices(sysm: control.StateSpace) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    return np.asarray(sysm.A), np.asarray(sysm.B), np.asarray(sysm.C), np.asarray(sysm.D)


def _rho(A: np.ndarray) -> float:
    return float(np.max(np.abs(np.linalg.eigvals(A))))


@pytest.mark.parametrize("m, c, k", PLANTS)
def test_msd_transfer_function_matches_analytic(m: float, c: float, k: float) -> None:
    sysm = mass_spring_damper(m, c, k)
    tf = transfer_function(sysm)
    for w in (0.1, 0.5, 1.0, 3.0):
        s = 1j * w
        analytic = 1.0 / (m * s**2 + c * s + k)
        assert np.isclose(freq_response(sysm, w), analytic, rtol=0, atol=1e-9)
        assert np.isclose(freq_response(tf, w), analytic, rtol=0, atol=1e-9)


def test_poles_damping_ratio_and_step_peak() -> None:
    # Poles -0.2 +/- 1.4i: minus the real part is the decay rate, the imaginary part the
    # damped frequency, and the modulus sqrt(k/m) the natural frequency.
    sysm = mass_spring_damper(M, C, K)
    poles = np.sort_complex(np.asarray(sysm.poles()))
    assert np.allclose(poles, [-0.2 - 1.4j, -0.2 + 1.4j], rtol=0, atol=1e-12)
    assert np.allclose(np.abs(poles), np.sqrt(K / M), rtol=0, atol=1e-12)  # 1.4142
    zeta = C / (2.0 * np.sqrt(M * K))
    assert np.isclose(zeta, -poles[0].real / abs(poles[0]), rtol=0, atol=1e-12)
    assert round(zeta, 2) == 0.14
    # Underdamped second-order step: peak (1/k)(1 + exp(-pi zeta / sqrt(1 - zeta^2))) = 0.819.
    _, y = control.step_response(sysm, T=np.linspace(0, 20, 4001))
    peak = (1.0 + np.exp(-np.pi * zeta / np.sqrt(1.0 - zeta**2))) / K
    assert np.isclose(np.max(y), peak, rtol=0, atol=1e-5)
    assert np.isclose(peak, 0.819, rtol=0, atol=5e-4)


def test_ss_tf_roundtrip_preserves_response() -> None:
    # The plant is minimal, so what comes back is the same system in other coordinates.
    sysm = mass_spring_damper(M, C, K)
    sys2 = control.tf2ss(transfer_function(sysm))
    for w in (0.1, 1.0, 5.0):
        assert np.isclose(freq_response(sysm, w), freq_response(sys2, w), rtol=0, atol=1e-8)
    A, B, Cm, _ = _matrices(sysm)
    A2, B2, Cm2, _ = _matrices(sys2)
    assert not np.allclose(A2, A, rtol=0, atol=1e-2)  # different matrices ...
    T = np.hstack([B, A @ B]) @ np.linalg.inv(np.hstack([B2, A2 @ B2]))
    assert np.allclose(np.linalg.solve(T, A @ T), A2, rtol=0, atol=1e-9)  # ... x = T z
    assert np.allclose(np.linalg.solve(T, B), B2, rtol=0, atol=1e-9)
    assert np.allclose(Cm @ T, Cm2, rtol=0, atol=1e-9)


def test_hidden_growing_mode_leaves_no_trace_in_the_transfer_function() -> None:
    # Two realizations of 1/(s+1) that no change of coordinates connects: their dimensions
    # differ, and the second contains the mode e^{2t}, which the input never excites.
    one = control.ss([[-1.0]], [[1.0]], [[1.0]], [[0.0]])
    two = control.ss(np.diag([-1.0, 2.0]), [[1.0], [0.0]], [[1.0, 1.0]], [[0.0]])
    for w in (0.1, 1.0, 5.0):
        assert np.isclose(freq_response(one, w), 1.0 / (1j * w + 1.0), rtol=0, atol=1e-12)
        assert np.isclose(freq_response(two, w), 1.0 / (1j * w + 1.0), rtol=0, atol=1e-12)
    assert np.max(np.real(two.poles())) == 2.0


def test_step_final_value_is_dc_gain() -> None:
    sysm = mass_spring_damper(M, C, K)
    assert np.isclose(control.dcgain(sysm), 1.0 / K, rtol=0, atol=1e-9)
    t, y = control.step_response(sysm, T=np.linspace(0, 80, 4000))
    assert np.isclose(y[-1], 1.0 / K, rtol=0, atol=1e-2)  # underdamped, settled by t=80


def test_zoh_pair_matches_closed_forms_and_python_control() -> None:
    A, B, _, _ = _matrices(mass_spring_damper(M, C, K))
    for dt in (0.05, 0.5):
        # Closed form of exp(A t) for the poles -a +/- iw:
        # e^{-a t} [cos(wt) I + (sin(wt)/w)(A + a I)].
        a, w = 0.2, 1.4
        Ad = np.exp(-a * dt) * (
            np.cos(w * dt) * np.eye(2) + np.sin(w * dt) / w * (A + a * np.eye(2))
        )
        Bd = np.linalg.solve(A, (Ad - np.eye(2)) @ B)  # the integral, for invertible A
        Ad_c, Bd_c = zoh_pair(A, B, dt)
        assert np.allclose(discretize_zoh(A, dt), Ad, rtol=0, atol=1e-12)
        assert np.allclose(Ad_c, Ad, rtol=0, atol=1e-12)
        assert np.allclose(Bd_c, Bd, rtol=0, atol=1e-12)
        dsys = control.c2d(mass_spring_damper(M, C, K), dt, method="zoh")
        assert np.allclose(np.asarray(dsys.A), Ad_c, rtol=0, atol=1e-9)
        assert np.allclose(np.asarray(dsys.B), Bd_c, rtol=0, atol=1e-9)
    # Singular A: at dt = 1 the double integrator becomes the discrete plant of Weeks 13, 15.
    Ad_i, Bd_i = zoh_pair(np.array([[0.0, 1.0], [0.0, 0.0]]), np.array([[0.0], [1.0]]), 1.0)
    assert np.allclose(Ad_i, [[1.0, 1.0], [0.0, 1.0]], rtol=0, atol=1e-12)
    assert np.allclose(Bd_i, [[0.5], [1.0]], rtol=0, atol=1e-12)


def test_euler_is_first_order_truncation_of_zoh() -> None:
    A = np.asarray(mass_spring_damper(M, C, K).A)
    # Small step: Euler ~ ZOH to O(dt^2); large step: they diverge (Euler drops curvature).
    assert np.allclose(discretize_euler(A, 1e-3), discretize_zoh(A, 1e-3), rtol=0, atol=1e-5)
    assert not np.allclose(discretize_euler(A, 0.5), discretize_zoh(A, 0.5), rtol=0, atol=1e-2)
    # Halving the step from 0.01 to 0.005 divides the per-step error by 4 (3.9994 measured).
    # A rule that also kept the second-order term would give 8.
    err = [np.linalg.norm(discretize_euler(A, dt) - discretize_zoh(A, dt)) for dt in (0.01, 0.005)]
    assert np.isclose(err[0] / err[1], 4.0, rtol=0, atol=1e-2)


def test_euler_is_stable_only_below_c_over_k() -> None:
    # |1 + lam dt|^2 = 1 - (c/m) dt + (k/m) dt^2 for the complex pole pair, which is below 1
    # exactly when dt < c/k = 0.2. ZOH maps lam to exp(lam dt) and is stable at every step.
    A = np.asarray(mass_spring_damper(M, C, K).A)
    for dt in (0.05, 0.19, 0.2, 0.21, 0.5, 5.0):
        closed_form = np.sqrt(1.0 - (C / M) * dt + (K / M) * dt**2)
        assert np.isclose(_rho(discretize_euler(A, dt)), closed_form, rtol=0, atol=1e-12)
        assert np.isclose(_rho(discretize_zoh(A, dt)), np.exp(-0.2 * dt), rtol=0, atol=1e-12)
        assert _rho(discretize_zoh(A, dt)) < 1.0
    limit = C / K
    assert _rho(discretize_euler(A, 0.95 * limit)) < 1.0 < _rho(discretize_euler(A, 1.05 * limit))
    # At the limit one oscillation period 2 pi / 1.4 still takes about 22 steps.
    assert round(2.0 * np.pi / 1.4 / limit) == 22


def test_transfer_function_invariant_under_similarity() -> None:
    # Prop 11.1: x = T z leaves H(s) unchanged.
    sysm = mass_spring_damper(M, C, K)
    A, B, Cm, D = _matrices(sysm)
    rng = np.random.default_rng(0)
    T = rng.normal(size=(2, 2))
    while abs(np.linalg.det(T)) < 1e-2:
        T = rng.normal(size=(2, 2))
    Ti = np.linalg.inv(T)
    sys2 = control.ss(Ti @ A @ T, Ti @ B, Cm @ T, D)
    for w in (0.1, 1.0, 5.0):
        assert np.isclose(freq_response(sysm, w), freq_response(sys2, w), rtol=0, atol=1e-7)
