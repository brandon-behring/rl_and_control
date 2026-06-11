"""Mathematical-correctness tests for the Week-14 nonlinear-control companion.

These assert the chapter's claims, not merely that the code runs:

- the mechanical energy is a Lyapunov function for the damped pendulum
  (``V_dot = -d omega^2 <= 0``) and *fails* for the anti-damped one;
- the damped pendulum's energy decreases monotonically and the state converges
  (LaSalle's invariance principle);
- feedback linearization makes the nonlinear closed loop *equal* the chosen linear
  system, with the prescribed closed-loop poles;
- sliding-mode control reaches the surface in finite time (bounded by ``|s0|/eta``),
  stays in the boundary layer, and drives the state to the origin.

Run::

    PYTHONPATH=. pytest experiments/python/week14/test_nonlinear.py -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nonlinear import (  # noqa: E402
    Pendulum,
    energy,
    energy_rate,
    energy_rate_numeric,
    feedback_linearizing_control,
    lyapunov_certifies_stability,
    reaching_time,
    simulate,
    simulate_linear,
    sliding_mode_control,
    sliding_surface,
    target_closed_loop,
)

pytestmark = pytest.mark.tier1

DAMPED = Pendulum(d=0.2)
ANTIDAMPED = Pendulum(d=-0.2)


# ── 1. Lyapunov direct method ───────────────────────────────────────────────


def test_energy_rate_matches_analytic_and_numeric() -> None:
    # V_dot = grad V . f equals the closed form -d*omega^2 at sampled states.
    for phi in (-1.5, -0.3, 0.4, 2.0):
        for omega in (-2.0, -0.5, 1.0):
            analytic = energy_rate(phi, omega, DAMPED.a, DAMPED.d)
            assert np.isclose(analytic, -DAMPED.d * omega**2)
            assert np.isclose(analytic, energy_rate_numeric(phi, omega, DAMPED), atol=1e-9)


def test_energy_is_positive_definite_locally() -> None:
    assert energy(0.0, 0.0, DAMPED.a) == 0.0
    for phi, omega in ((0.3, 0.0), (0.0, 0.5), (-0.4, -0.2)):
        assert energy(phi, omega, DAMPED.a) > 0.0


def test_lyapunov_certifies_damped_not_antidamped() -> None:
    # The discriminator: V_dot <= 0 everywhere for d>0, but not for d<0.
    assert lyapunov_certifies_stability(DAMPED) is True
    assert lyapunov_certifies_stability(ANTIDAMPED) is False


@pytest.mark.tier2  # 8000-step ODE simulation
def test_damped_pendulum_energy_decreases_and_converges() -> None:
    # LaSalle: energy is non-increasing and the state settles to the origin. Use a
    # well-damped pendulum (zeta ~ 0.16) so 40 s of simulation reaches the origin.
    pend = Pendulum(d=1.0)
    x0 = np.array([2.0, 0.0])  # released from 2 rad off hanging
    dt, steps = 0.005, 8000
    traj = simulate(lambda x, _u: pend.deriv_hanging(x), lambda _x: 0.0, x0, dt, steps)
    energies = np.array([energy(p, w, pend.a) for p, w in traj])
    assert np.all(np.diff(energies) <= 1e-7)  # monotonically non-increasing (V_dot <= 0)
    assert np.linalg.norm(traj[-1]) < 1e-2  # converges to the origin


# ── 2. Feedback linearization ───────────────────────────────────────────────


@pytest.mark.tier2  # 1500-step ODE simulation
def test_feedback_linearization_equals_target_linear_system() -> None:
    # The nonlinear closed loop must reproduce x_dot = [[0,1],[-k1,-k2]] x exactly.
    k1, k2 = 4.0, 4.0
    pend = Pendulum(d=0.3)
    x0 = np.array([0.6, -0.4])
    dt, steps = 0.002, 1500
    nl = simulate(
        pend.deriv_upright, lambda x: feedback_linearizing_control(x, pend, k1, k2), x0, dt, steps
    )
    lin = simulate_linear(target_closed_loop(k1, k2), x0, dt, steps)
    assert np.allclose(nl, lin, atol=1e-6)  # exact cancellation of the nonlinearity


def test_feedback_linearization_places_poles() -> None:
    k1, k2 = 6.0, 5.0
    poles = np.linalg.eigvals(target_closed_loop(k1, k2))
    expected = np.roots([1.0, k2, k1])  # lambda^2 + k2 lambda + k1
    assert np.allclose(np.sort_complex(poles), np.sort_complex(expected))
    assert np.all(poles.real < 0.0)  # chosen Hurwitz


@pytest.mark.tier2  # 3000-step ODE simulation
def test_feedback_linearization_stabilizes_upright() -> None:
    pend = Pendulum(d=0.3)
    traj = simulate(
        pend.deriv_upright,
        lambda x: feedback_linearizing_control(x, pend, 4.0, 4.0),
        np.array([0.8, 0.0]),
        0.002,
        3000,
    )
    assert np.linalg.norm(traj[-1]) < 1e-3


# ── 3. Sliding-mode control ─────────────────────────────────────────────────


@pytest.mark.tier2  # 4000-step ODE simulation
def test_sliding_mode_reaches_surface_in_bounded_time() -> None:
    pend = Pendulum(d=0.1)
    lam, eta, boundary = 3.0, 8.0, 0.02
    x0 = np.array([0.7, 0.0])
    dt, steps = 0.002, 4000
    traj = simulate(
        pend.deriv_upright,
        lambda x: sliding_mode_control(x, pend, lam, eta, boundary),
        x0,
        dt,
        steps,
    )
    s0 = abs(sliding_surface(x0, lam))
    t_reach = reaching_time(traj, lam, dt, boundary)
    assert t_reach <= s0 / eta + 5 * dt  # finite-time reaching bound |s0|/eta
    # once reached, the surface stays inside the boundary layer thereafter
    k_reach = int(round(t_reach / dt))
    s_after = np.array([sliding_surface(x, lam) for x in traj[k_reach:]])
    assert np.max(np.abs(s_after)) <= 1.5 * boundary


@pytest.mark.tier2  # 6000-step ODE simulation
def test_sliding_mode_drives_state_to_origin() -> None:
    pend = Pendulum(d=0.1)
    traj = simulate(
        pend.deriv_upright,
        lambda x: sliding_mode_control(x, pend, 3.0, 8.0),
        np.array([0.7, 0.0]),
        0.002,
        6000,
    )
    assert np.linalg.norm(traj[-1]) < 5e-2  # boundary-layer SMC: small residual set


@pytest.mark.tier2  # 5000-step ODE simulation
def test_sliding_mode_robust_to_matched_parameter_error() -> None:
    # Controller built with a *wrong* gravity estimate still reaches the surface, because
    # the gravity term enters through the same channel as the control (matched uncertainty).
    true_pend = Pendulum(d=0.1)
    wrong_pend = Pendulum(d=0.1, length=1.3)  # controller thinks a = g/1.3, plant is a = g/1.0
    lam, eta, boundary = 3.0, 12.0, 0.02
    x0 = np.array([0.6, 0.0])
    dt, steps = 0.002, 5000
    traj = simulate(
        true_pend.deriv_upright,
        lambda x: sliding_mode_control(x, wrong_pend, lam, eta, boundary),
        x0,
        dt,
        steps,
    )
    assert reaching_time(traj, lam, dt, boundary) < np.inf
    assert np.linalg.norm(traj[-1]) < 1e-1
