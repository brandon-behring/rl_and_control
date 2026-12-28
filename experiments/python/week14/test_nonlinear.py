"""Mathematical-correctness tests for the Week-14 nonlinear-control companion.

These assert the chapter's claims, not merely that the code runs:

- the mechanical energy is a Lyapunov function for the damped pendulum
  (``V_dot = -d omega^2 <= 0``) and *fails* for the anti-damped one;
- the damped pendulum's energy decreases monotonically and a release from rest short of
  the upright position converges to the origin (LaSalle's invariance principle), while a
  fast start goes over the top and settles at another equilibrium;
- in discrete time, positive definiteness and strict decrease alone do not give stability;
- feedback linearization makes the nonlinear closed loop *equal* the chosen linear
  system, with the prescribed closed-loop poles;
- sliding-mode control reaches the surface in finite time (bounded by ``|s0|/eta`` for the
  exact model and by ``|s0|/(eta - sup|delta|)`` under a matched error ``delta``), stays in
  the boundary layer, and drives the state to the origin.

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


def test_pendulum_coefficients() -> None:
    # a = g/l and b = 1/(m l^2); every other test has m = l = 1, where 1/(m l) would pass.
    pend = Pendulum(m=2.0, length=0.5)
    assert pend.a == pytest.approx(19.62)
    assert pend.b == pytest.approx(2.0)


def test_lyapunov_certifies_damped_not_antidamped() -> None:
    # The discriminator: V_dot <= 0 everywhere for d>0, but not for d<0.
    assert lyapunov_certifies_stability(DAMPED) is True
    assert lyapunov_certifies_stability(ANTIDAMPED) is False


@pytest.mark.tier2  # 8000-step ODE simulation
@pytest.mark.parametrize(
    ("x0", "limit"),
    [
        ((2.0, 0.0), 0.0),  # released from rest, below the energy 2a of the upright position
        ((3.0, 0.0), 0.0),
        ((0.0, 10.0), 2.0 * np.pi),  # starts above it: over the top once, another equilibrium
    ],
)
def test_damped_pendulum_energy_decreases_and_converges(
    x0: tuple[float, float], limit: float
) -> None:
    # LaSalle: energy is non-increasing and the state settles at an equilibrium, which is the
    # origin when the energy starts below that of the upright position. Use a well-damped
    # pendulum (zeta ~ 0.16) so 40 s of simulation reaches it.
    pend = Pendulum(d=1.0)
    dt, steps = 0.005, 8000
    traj = simulate(lambda x, _u: pend.deriv_hanging(x), lambda _x: 0.0, np.array(x0), dt, steps)
    energies = np.array([energy(p, w, pend.a) for p, w in traj])
    assert np.all(np.diff(energies) <= 1e-7)  # monotonically non-increasing (V_dot <= 0)
    assert (energies[0] < 2.0 * pend.a) == (limit == 0.0)
    assert np.linalg.norm(traj[-1] - [limit, 0.0]) < 1e-6


def test_discrete_decrease_alone_does_not_give_stability() -> None:
    # The example after Theorem 14.3: V is positive definite and halves at every step, but the
    # orbit jumps away from the origin, because V has no class-K lower bound.
    def f(x: float) -> float:
        if x == 0.0:
            return 0.0
        return 2.0 / x if abs(x) <= 1.0 else 2.0 * x

    def v(x: float) -> float:
        return 0.0 if x == 0.0 else min(abs(x), 1.0 / abs(x))

    for x in (-30.0, -1.0, -0.2, 1e-3, 0.7, 1.0, 1.5, 40.0):
        assert v(x) > 0.0
        assert v(f(x)) == pytest.approx(0.5 * v(x), rel=1e-12)
    orbit = [0.1]
    for _ in range(10):
        orbit.append(f(orbit[-1]))
    assert orbit[1:4] == pytest.approx([20.0, 40.0, 80.0], rel=1e-12)
    assert np.all(np.diff(orbit) > 0.0) and orbit[-1] > 1e4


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


def test_sliding_mode_enforces_the_boundary_layer_law() -> None:
    # s_dot = -eta sat(s / Phi): half the full rate at s = Phi/2, the full rate outside.
    pend = Pendulum(m=2.0, length=0.5, d=0.1)
    lam, eta, boundary = 3.0, 8.0, 0.02
    for theta in (-0.7, 0.2):
        for s, expected in (
            (0.5 * boundary, -0.5 * eta),
            (-0.5 * boundary, 0.5 * eta),
            (boundary, -eta),
            (3.0, -eta),
            (-3.0, eta),
        ):
            x = np.array([theta, s - lam * theta])
            theta_dot, omega_dot = pend.deriv_upright(
                x, sliding_mode_control(x, pend, lam, eta, boundary)
            )
            assert omega_dot + lam * theta_dot == pytest.approx(expected, rel=1e-9)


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
    assert np.linalg.norm(traj[-1]) < 1e-12  # exact model: no residual set at the origin


@pytest.mark.tier2  # 5000-step ODE simulation
@pytest.mark.parametrize(("delta", "t_expected"), [(4.0, 0.520), (6.0, 1.040)])
def test_matched_disturbance_changes_the_reaching_bound(delta: float, t_expected: float) -> None:
    # Exercise 4: with a constant matched disturbance s_dot = -eta sat(s/Phi) + delta. The layer
    # is reached at (|s0| - Phi)/(eta - delta): after |s0|/eta, within |s0|/(eta - delta). Then
    # s settles at delta Phi/eta instead of 0, and theta at s/lam.
    pend = Pendulum(d=0.1)
    lam, eta, boundary = 3.0, 8.0, 0.02
    x0 = np.array([0.7, 0.0])
    dt, steps = 0.002, 5000
    traj = simulate(
        lambda x, u: pend.deriv_upright(x, u) + np.array([0.0, delta]),
        lambda x: sliding_mode_control(x, pend, lam, eta, boundary),
        x0,
        dt,
        steps,
    )
    s0 = abs(sliding_surface(x0, lam))
    t_reach = reaching_time(traj, lam, dt, boundary)
    assert t_reach == pytest.approx(t_expected, abs=2 * dt)
    assert s0 / eta < t_reach <= s0 / (eta - delta)
    s_end = delta * boundary / eta
    assert sliding_surface(traj[-1], lam) == pytest.approx(s_end, rel=1e-6)
    assert traj[-1][0] == pytest.approx(s_end / lam, rel=1e-6)


@pytest.mark.tier2  # 10000-step ODE simulation
def test_sliding_mode_robust_to_matched_parameter_error() -> None:
    # Controller built with a *wrong* gravity estimate still reaches the surface, because the
    # gravity error (a - a_hat) sin(theta) enters through the same channel as the control
    # (matched uncertainty). Only g is wrong, so the input gain is right.
    true_pend = Pendulum(d=0.1)
    wrong_pend = Pendulum(d=0.1, g=true_pend.g / 1.3)
    lam, eta, boundary = 3.0, 12.0, 0.02
    x0 = np.array([0.6, 0.0])
    dt, steps = 0.001, 10000
    traj = simulate(
        true_pend.deriv_upright,
        lambda x: sliding_mode_control(x, wrong_pend, lam, eta, boundary),
        x0,
        dt,
        steps,
    )
    s0 = abs(sliding_surface(x0, lam))
    t_reach = reaching_time(traj, lam, dt, boundary)
    longer_bound = s0 / (eta - (true_pend.a - wrong_pend.a))
    assert s0 / eta == pytest.approx(0.150, abs=1e-12)
    assert longer_bound == pytest.approx(0.185, abs=5e-4)
    assert t_reach == pytest.approx(0.165, abs=1e-3)  # after |s0|/eta, within the longer bound
    assert s0 / eta < t_reach <= longer_bound
    assert np.linalg.norm(traj[-1]) < 1e-9  # the error vanishes at the origin: no residual set
