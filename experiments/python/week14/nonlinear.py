"""Week-14 companion: nonlinear control on the pendulum.

Three design methods, each paired with a *mathematically checkable* property the tests
assert (not merely "the code runs"):

1. **Lyapunov direct method** — the mechanical energy is a Lyapunov function for the
   damped pendulum about its hanging equilibrium: ``V_dot = -d*omega**2 <= 0`` certifies
   stability, and LaSalle's invariance principle upgrades it to asymptotic stability. The
   same energy *fails* to certify the anti-damped (``d < 0``) pendulum — the method
   discriminates stable from unstable.
2. **Feedback linearization** (computed torque) — a control that exactly cancels the
   gravity and damping nonlinearities, so the nonlinear closed loop *equals* a chosen
   linear system ``theta_ddot = -k1*theta - k2*omega``.
3. **Sliding-mode control** — a sliding surface ``s = omega + lam*theta`` reached in
   finite time (bounded by ``|s0| / eta`` for an exact model, and by
   ``|s0| / (eta - sup|delta|)`` when a matched error adds ``delta`` to ``s_dot``) and then
   maintained inside a boundary layer, driving the state to the origin.

Two angle conventions are used, each documented at its function:

- *Hanging* convention ``phi`` (measured from straight down) for the Lyapunov analysis,
  where the origin ``phi = 0`` is the open-loop-*stable* equilibrium.
- *Upright* convention ``theta`` (measured from straight up) for the control demos, where
  the origin ``theta = 0`` is open-loop *unstable* and needs feedback.

Dynamics (upright):  ``theta_ddot = a*sin(theta) - d*omega + b*u``, with ``a = g/l > 0``
(so small ``theta`` grows — upright is unstable) and ``b = 1/(m*l**2)``.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

GRAVITY = 9.81

Array = NDArray[np.float64]
Controller = Callable[[Array], float]


@dataclass(frozen=True)
class Pendulum:
    """Simple pendulum parameters.

    Parameters
    ----------
    m, length, g : float
        Mass (kg), length (m), gravitational acceleration (m/s^2).
    d : float
        Viscous damping coefficient (1/s). Positive damping dissipates energy.
    """

    m: float = 1.0
    length: float = 1.0
    d: float = 0.2
    g: float = GRAVITY

    def __post_init__(self) -> None:
        if self.m <= 0 or self.length <= 0:
            raise ValueError(
                f"mass and length must be positive, got m={self.m}, length={self.length}"
            )

    @property
    def a(self) -> float:
        """Gravity coefficient ``g / length`` (> 0; upright equilibrium is unstable)."""
        return self.g / self.length

    @property
    def b(self) -> float:
        """Input coefficient ``1 / (m * length**2)``."""
        return 1.0 / (self.m * self.length**2)

    # ── dynamics ────────────────────────────────────────────────────────────

    def deriv_upright(self, x: Array, u: float) -> Array:
        """State derivative with ``theta`` measured from upright (origin unstable)."""
        theta, omega = float(x[0]), float(x[1])
        return np.array([omega, self.a * np.sin(theta) - self.d * omega + self.b * u])

    def deriv_hanging(self, x: Array) -> Array:
        """Unforced derivative with ``phi`` measured from hanging (origin stable)."""
        phi, omega = float(x[0]), float(x[1])
        return np.array([omega, -self.a * np.sin(phi) - self.d * omega])


# ── 1. Lyapunov direct method ───────────────────────────────────────────────


def energy(phi: float, omega: float, a: float) -> float:
    """Mechanical energy ``V = 1/2 omega^2 + a (1 - cos phi)`` of the hanging pendulum.

    ``V`` is positive definite about ``(phi, omega) = (0, 0)`` (zero only there, locally),
    so it is a candidate Lyapunov function.
    """
    return 0.5 * omega**2 + a * (1.0 - np.cos(phi))


def energy_rate(phi: float, omega: float, a: float, d: float) -> float:
    """Analytic ``V_dot`` along the hanging-pendulum flow: ``grad V . f = -d omega^2``.

    The gravity terms cancel, leaving only the damping dissipation. Hence ``V_dot <= 0``
    iff ``d >= 0`` — positive damping certifies stability; ``d < 0`` does not.
    """
    return -d * omega**2


def energy_rate_numeric(phi: float, omega: float, pend: Pendulum) -> float:
    """``grad V . f`` computed numerically, to cross-check :func:`energy_rate`."""
    grad_v = np.array([pend.a * np.sin(phi), omega])  # d/dphi, d/domega of energy
    f = pend.deriv_hanging(np.array([phi, omega]))
    return float(grad_v @ f)


def lyapunov_certifies_stability(pend: Pendulum, n_samples: int = 400) -> bool:
    """Return ``True`` iff ``V_dot = -d omega^2 <= 0`` on a grid of states.

    This checks only the sign of ``V_dot``; Theorem 14.1 also needs ``V`` positive definite
    about the hanging origin. The damped pendulum (``d > 0``) passes, the anti-damped one
    (``d < 0``) fails. ``True`` certifies that the hanging origin is stable. It says nothing
    about the unstable upright equilibrium ``phi = pi``, which lies on the grid too.
    """
    grid = np.linspace(-np.pi, np.pi, n_samples)
    return all(energy_rate(phi, omega, pend.a, pend.d) <= 1e-12 for phi in grid for omega in grid)


# ── 2. Feedback linearization (computed torque) ─────────────────────────────


def feedback_linearizing_control(x: Array, pend: Pendulum, k1: float, k2: float) -> float:
    """Computed-torque control imposing ``theta_ddot = -k1 theta - k2 omega``.

    With ``u = (1/b)(-a sin theta + d omega + v)`` and ``v = -k1 theta - k2 omega`` the
    gravity and damping terms cancel exactly, so the closed loop is the *chosen* linear
    system with companion matrix ``[[0, 1], [-k1, -k2]]``.
    """
    theta, omega = float(x[0]), float(x[1])
    v = -k1 * theta - k2 * omega
    return (-pend.a * np.sin(theta) + pend.d * omega + v) / pend.b


def target_closed_loop(k1: float, k2: float) -> Array:
    """The linear system ``[[0, 1], [-k1, -k2]]`` that feedback linearization imposes."""
    return np.array([[0.0, 1.0], [-k1, -k2]])


# ── 3. Sliding-mode control ─────────────────────────────────────────────────


def _sat(z: float) -> float:
    """Saturation: ``clip(z, -1, 1)`` — a continuous boundary-layer sign approximation."""
    return float(np.clip(z, -1.0, 1.0))


def sliding_surface(x: Array, lam: float) -> float:
    """First-order sliding variable ``s = omega + lam theta`` (``lam > 0``)."""
    return float(x[1]) + lam * float(x[0])


def sliding_mode_control(
    x: Array, pend: Pendulum, lam: float, eta: float, boundary: float = 0.02
) -> float:
    """Sliding-mode control enforcing the reaching law ``s_dot = -eta sat(s / boundary)``.

    On the surface ``s = 0`` the reduced dynamics ``omega = -lam theta`` drive the state
    to the origin; off the surface, ``|s|`` shrinks at rate ``eta`` until it enters the
    boundary layer, so the reaching time is bounded by ``|s(0)| / eta`` if ``pend`` is the
    true plant. Inside the layer ``s`` decays exponentially at rate ``eta / boundary``. A
    matched error that adds ``delta`` to ``s_dot`` changes the bound to
    ``|s(0)| / (eta - sup|delta|)``, for ``eta > sup|delta|``.
    """
    theta, omega = float(x[0]), float(x[1])
    s = omega + lam * theta
    # s_dot = a sin theta - d omega + b u + lam omega ; set equal to -eta sat(s/boundary)
    return (-pend.a * np.sin(theta) + (pend.d - lam) * omega - eta * _sat(s / boundary)) / pend.b


# ── integrator + simulation ─────────────────────────────────────────────────


def simulate(
    deriv: Callable[[Array, float], Array],
    controller: Controller,
    x0: Array,
    dt: float,
    steps: int,
) -> Array:
    """RK4-integrate the closed loop ``x_dot = deriv(x, controller(x))``.

    The controller is evaluated *at every RK4 stage* (faithful continuous-time feedback),
    not frozen across the step — so a feedback-linearizing controller reproduces its
    target linear field exactly rather than up to a zero-order-hold error. Returns the
    ``(steps + 1, 2)`` trajectory.
    """
    x = np.asarray(x0, dtype=float).copy()
    traj = np.empty((steps + 1, x.size))
    traj[0] = x

    def field(state: Array) -> Array:
        return deriv(state, controller(state))

    for k in range(steps):
        k1 = field(x)
        k2 = field(x + 0.5 * dt * k1)
        k3 = field(x + 0.5 * dt * k2)
        k4 = field(x + dt * k3)
        x = x + (dt / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
        traj[k + 1] = x
    return traj


def simulate_linear(a_cl: Array, x0: Array, dt: float, steps: int) -> Array:
    """RK4-integrate the linear system ``x_dot = a_cl @ x``; return the ``(steps+1, 2)`` path."""
    return simulate(lambda x, _u: a_cl @ x, lambda _x: 0.0, x0, dt, steps)


def reaching_time(traj: Array, lam: float, dt: float, boundary: float) -> float:
    """First time ``|s| <= boundary`` along ``traj`` (np.inf if never reached)."""
    for k, x in enumerate(traj):
        if abs(sliding_surface(x, lam)) <= boundary:
            return k * dt
    return float("inf")


def _demo() -> None:
    """Print a short demonstration of all three controllers."""
    pend = Pendulum()
    print(f"pendulum a=g/l={pend.a:.3f}, b=1/(ml^2)={pend.b:.3f}, d={pend.d}")
    print(f"Lyapunov certifies damped (d>0): {lyapunov_certifies_stability(pend)}")
    print(
        f"Lyapunov certifies anti-damped (d<0): "
        f"{lyapunov_certifies_stability(Pendulum(d=-0.2))}"
    )

    x0 = np.array([0.5, 0.0])
    fl = simulate(
        pend.deriv_upright,
        lambda x: feedback_linearizing_control(x, pend, 4.0, 4.0),
        x0,
        0.005,
        1200,
    )
    print(f"feedback linearization final state: {fl[-1]}")

    sm = simulate(
        pend.deriv_upright,
        lambda x: sliding_mode_control(x, pend, lam=3.0, eta=8.0),
        x0,
        0.005,
        1200,
    )
    print(
        f"sliding mode final state: {sm[-1]}, "
        f"reach time: {reaching_time(sm, 3.0, 0.005, 0.02):.3f}s"
    )


if __name__ == "__main__":
    _demo()
