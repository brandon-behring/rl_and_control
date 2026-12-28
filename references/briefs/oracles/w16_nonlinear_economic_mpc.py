"""Numbers of the Week 16 brief: nonlinear and economic MPC.

Run: python references/briefs/oracles/w16_nonlinear_economic_mpc.py
Every line recomputes a row of the table in references/briefs/w16_nonlinear_economic_mpc.md from its
definition and compares it with the value printed there. The script stops with a non-zero exit code
at the first mismatch. Row O9 (iterations and solve times of Ipopt) needs Julia: the script names it
and does not cover it. Derivatives of the two sampled plants are complex steps, exact to rounding.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from fractions import Fraction as Fr

import numpy as np
from scipy.linalg import expm, solve_discrete_are, solve_discrete_lyapunov
from scipy.optimize import brentq, minimize

PHI = (1 + math.sqrt(5)) / 2
EPS = 1e-30  # size of the complex step


def check(label: str, computed: float, expected: float, tol: float) -> None:
    """Print one comparison and stop at the first one that fails."""
    ok = abs(computed - expected) <= tol
    print(
        f"{label:<66} {float(computed):.12g}  expected {float(expected):.12g}  tol {tol:.0e}  "
        f"{'ok' if ok else 'MISMATCH'}"
    )
    if not ok:
        raise SystemExit(1)


def exact(label: str, computed: tuple, expected: tuple) -> None:
    """Print one comparison of tuples of rational numbers without any tolerance."""
    ok = tuple(computed) == tuple(expected)
    got, want = (", ".join(str(value) for value in side) for side in (computed, expected))
    print(f"{label:<66} {got}  expected {want}  exact  {'ok' if ok else 'MISMATCH'}")
    if not ok:
        raise SystemExit(1)


def at_most(label: str, computed: float, bound: float) -> None:
    """Print one inequality and stop if it fails."""
    ok = computed <= bound
    print(f"{label:<66} {computed:.6g}  expected at most {bound:.3g}  {'ok' if ok else 'MISMATCH'}")
    if not ok:
        raise SystemExit(1)


def parabola_min(f: Callable[[Fr], Fr]) -> tuple[Fr, Fr]:
    """Minimizer and minimum of a convex quadratic, from its values at -1, 0 and 1."""
    low, mid, high = f(Fr(-1)), f(Fr(0)), f(Fr(1))
    curvature, slope = (low + high) / 2 - mid, (high - low) / 2
    if curvature <= 0:
        raise SystemExit("parabola_min: not convex")
    return -slope / (2 * curvature), mid - slope * slope / (4 * curvature)


# ---------------------------------------------------------------------------------------------
# Small plants
# ---------------------------------------------------------------------------------------------


def shifted_loop(
    step: Callable[[Fr, Fr], Fr], end: Callable[[Fr], bool], x: Fr, plan: tuple[Fr, ...]
) -> tuple[Fr, ...]:
    """States of the loop that applies the shifted plan at every step; the terminal input is 0."""
    states = [x]
    for _ in range(2):
        last = states[-1]
        for u in plan:
            last = step(last, u)
        if not end(last):
            raise SystemExit("shifted_loop: the plan misses the terminal set")
        states.append(step(states[-1], plan[0]))
        plan = (*plan[1:], Fr(0))
    return tuple(states)


def o1_hypotheses() -> None:
    """O1: small plants for the hypotheses of Lemma 16.1, Theorem 16.1 and Corollary 16.1."""

    def not_monotone(h: Fr) -> Fr:
        return 1 - 2 * h

    once = not_monotone(Fr(0))
    exact("O1 h -> 1 - 2h from 0: one step, two steps", (once, not_monotone(once)), (1, -1))
    p, loops = Fr(0), []
    for _ in range(3):
        u, p = parabola_min(lambda v, p=p: 1 + v * v + p * (2 + v) ** 2)
        loops.append(2 + u)
    exact("O1 P1, a = 2, F = 0: factor of the loop, N = 1, 2, 3", tuple(loops), (2, 1, Fr(1, 2)))
    for weight, factor in ((Fr(0), Fr(2)), (Fr(3), Fr(1, 2))):
        u, backup = parabola_min(lambda v, w=weight: v * v + w * (2 + v) ** 2)
        label = f"O1 x+ = 2x + u, cost u^2, F = {weight}x^2: loop, backup of F"
        exact(label, (2 + u, backup), (factor, weight))
    for theta, want in ((Fr(1, 2), Fr(5, 6)), (Fr(1), 1), (Fr(2), Fr(2, 3)), (Fr(3), 0)):
        _, margin = parabola_min(lambda v, w=theta: v * v - w + w * (2 + v) ** 2)
        exact(f"O1 the same plant: least margin of -{theta} x^2 at x = 1", (margin,), (want,))
    # x+ = u^2 + x(1 - x) on [0, 1], cost x^2 + u^2, two steps to the terminal state 0. The last
    # step u1^2 + x1(1 - x1) = 0 leaves u1 = 0 and x1 in {0, 1}, and then u0^2 = x1 - x(1 - x).
    for x in (Fr(0), Fr(1, 10), Fr(1, 2), Fr(9, 10), Fr(1)):
        plans = []
        for x1 in (Fr(0), Fr(1)):
            square = x1 - x * (1 - x)
            if 0 <= square <= 1:
                plans.append((x * x + square + x1 * x1, x1))
        want = (2 - x + 2 * x * x, Fr(1)) if 0 < x < 1 else (x, Fr(0))
        exact(f"O1 jump plant from x = {x}: value, next state", min(plans), want)
    # Corollary 16.1: a feasible first plan that is not good enough, then only shifted plans.
    for x in (Fr(1, 10), Fr(-1, 1000)):
        far = shifted_loop(lambda y, u: y + u, lambda y: y == 0, x, (Fr(5), -5 - x))
        exact(f"O1 x+ = x + u, terminal state 0, N = 2, from x = {x}", far, (x, 5 + x, 0))
        far = shifted_loop(lambda y, u: u, lambda y: True, x, (Fr(1),))
        exact(f"O1 x+ = u, terminal cost x^2, N = 1, from x = {x}", far, (x, 1, 0))


def o2_recipe() -> None:
    """O2 (Exercise 2): x+ = x/2 + x^3, cost x^2, terminal cost beta (4/3) x^2."""

    def excess(beta: Fr, x):
        weight = beta * Fr(4, 3) if isinstance(x, Fr) else float(beta) * 4 / 3
        return weight * ((x / 2 + x**3) ** 2 - x * x) + x * x

    got = tuple(excess(Fr(1), x) for x in (Fr(1, 10), Fr(1, 2)))
    exact("O2 beta = 1: F(x+) - F(x) + cost at 1/10, 1/2", got, (Fr(101, 750000), Fr(5, 48)))
    edge = brentq(lambda x: excess(Fr(21, 20), x), 0.05, 0.9, xtol=1e-14)
    check("O2 beta = 21/20: largest |x| with decrease", edge, 0.185802, 5e-7)
    check("O2 the same from x^2 + x^4 = 1/28", edge, math.sqrt((math.sqrt(8 / 7) - 1) / 2), 1e-12)


def o3_detectable() -> None:
    """O3 (Exercise 3): A = diag(1/2, 2), B = (0, 1)', Q = diag(0, 1), R = 1."""
    a, b, q = np.diag([0.5, 2.0]), np.array([[0.0], [1.0]]), np.diag([0.0, 1.0])
    p = np.eye(2)
    for _ in range(200):  # value iteration
        k = (b.T @ p @ a) / (1 + b.T @ p @ b)
        p = q + a.T @ p @ (a - b @ k)
    for (i, j), want in (((0, 0), 0.0), ((0, 1), 0.0), ((1, 1), PHI**3)):
        check(f"O3 Riccati solution, entry {i + 1}{j + 1}", p[i, j], want, 1e-12)
    check("O3 gain on the second state", k[0, 1], PHI, 1e-12)

    def margin(theta: float) -> float:
        s, ab = theta * np.diag([4 / 3, 1.0]), np.hstack([a, b])
        form = np.zeros((3, 3))
        form[:2, :2], form[2, 2] = q + s, 1.0
        return float(np.linalg.eigvalsh(form - ab.T @ s @ ab)[0])

    edge = brentq(margin, 0.1, 0.4, xtol=1e-14)
    check("O3 largest weight of a strict storage function", edge, math.sqrt(5) - 2, 1e-12)


def o5_hamiltonian() -> None:
    """O5 (Exercise 4): cost -u^2 + 2(x0 + u)^2 at x0 = 0; the optimum maximizes the Hamiltonian."""
    grid = [Fr(k, 8) for k in range(-8, 9)]
    total = {u: -u * u + 2 * u * u for u in grid}
    best = min(grid, key=total.__getitem__)
    costate = 4 * best  # slope of the terminal cost 2 x^2
    hamiltonian = {u: -u * u + costate * u for u in grid}
    top = max(grid, key=hamiltonian.__getitem__)
    exact(
        "O5 best input, costate, input with the largest Hamiltonian", (best, costate, top), (0,) * 3
    )
    exact("O5 Hamiltonian at u = 0 and u = 1", (hamiltonian[Fr(0)], hamiltonian[Fr(1)]), (0, -1))


# ---------------------------------------------------------------------------------------------
# P2 with an input bound: multipliers
# ---------------------------------------------------------------------------------------------

A2, B2 = np.array([[1.0, 1.0], [0.0, 1.0]]), np.array([0.5, 1.0])
P2 = solve_discrete_are(A2, B2[:, None], np.eye(2), np.eye(1))


def p2_plan(x0, bound: float, n: int = 20) -> tuple[float, np.ndarray, np.ndarray]:
    """Value, inputs and states of the MPC problem of P2 with terminal weight P (active sets)."""
    free, effect = [np.asarray(x0, float)], [np.zeros((2, n))]
    for k in range(n):
        push = A2 @ effect[-1]
        push[:, k] += B2
        effect.append(push)
        free.append(A2 @ free[-1])
    weights = [np.eye(2)] * n + [P2]
    hess = np.eye(n) + sum(e.T @ w @ e for e, w in zip(effect, weights, strict=True))
    slope = sum(e.T @ w @ f for e, w, f in zip(effect, weights, free, strict=True))
    active = np.zeros(n)
    for _ in range(50):
        loose = active == 0
        u = active * bound
        rhs = -(slope + hess @ u)[loose]
        u[loose] = np.linalg.solve(hess[np.ix_(loose, loose)], rhs)
        push = hess @ u + slope
        new = np.where(loose, np.where(u > bound, 1, np.where(u < -bound, -1, 0)), active)
        new = np.where(~loose & (active * push > 0), 0, new)
        if np.array_equal(new, active):
            break
        active = new
    x = np.array([f + e @ u for f, e in zip(free, effect, strict=True)])
    value = sum(z @ w @ z for z, w in zip(x, weights, strict=True)) + u @ u
    return float(value), u, x


def o4_multipliers() -> None:
    """O4: value, costate and bound multipliers of P2 at (5, 2), against difference quotients."""
    x0, h = np.array([5.0, 2.0]), 1e-4
    value, u, x = p2_plan(x0, 1.0)
    check("O4 P2 from (5, 2), N = 20, |u| <= 1: value", value, 215.666789, 5e-7)
    lam, eta = 2 * P2 @ x[-1], np.zeros(20)
    for k in reversed(range(20)):
        eta[k] = 2 * u[k] + B2 @ lam  # zero at a free input, minus the multiplier of a bound
        lam = 2 * x[k] + A2.T @ lam
    at_bound = np.abs(u) > 1 - 1e-12
    exact("O4 inputs at the bound", tuple(np.flatnonzero(at_bound)), (0, 1, 2, 3))
    at_most("O4 stationarity at the free inputs", float(np.abs(eta[~at_bound]).max()), 1e-10)
    at_most("O4 sign of the bound multipliers", float((eta * u)[at_bound].max()), 0.0)
    quotients = [
        (p2_plan(x0 + h * e, 1.0)[0] - p2_plan(x0 - h * e, 1.0)[0]) / (2 * h) for e in np.eye(2)
    ]
    for i, want in enumerate((69.198879, 161.625924)):
        check(f"O4 costate at time 0, entry {i + 1}", lam[i], want, 5e-7)
        check(f"O4 difference quotient of the value, entry {i + 1}", quotients[i], want, 2e-6)
    by_bound = (p2_plan(x0, 1 + h)[0] - p2_plan(x0, 1 - h)[0]) / (2 * h)
    check(
        "O4 minus the sum of the bound multipliers", -np.abs(eta[at_bound]).sum(), -237.912664, 1e-6
    )
    check("O4 difference quotient of the value in the bound", by_bound, -237.912664, 2e-5)
    _, u, x = p2_plan([0.3, 0.1], 1.0)
    lam, worst = 2 * P2 @ x[-1], 0.0
    for k in reversed(range(20)):
        lam = 2 * x[k] + A2.T @ lam
        worst = max(worst, float(np.abs(lam - 2 * P2 @ x[k]).max()))
    at_most("O4 no active bound: costates minus 2 P x_k", worst, 1e-10)


# ---------------------------------------------------------------------------------------------
# Pendulum swing-up: angle from the upright position, Runge-Kutta step 0.05
# ---------------------------------------------------------------------------------------------

QP, RP, UMAX, NP = np.diag([1.0, 0.1]), 0.01, 5.0, 60


def pendulum(theta, omega, u, h: float = 0.05):
    """One Runge-Kutta step of theta'' = 9.81 sin(theta) - 0.2 theta' + u; takes complex arrays."""

    def rate(t, w):
        return w, 9.81 * np.sin(t) - 0.2 * w + u

    a1, b1 = rate(theta, omega)
    a2, b2 = rate(theta + h / 2 * a1, omega + h / 2 * b1)
    a3, b3 = rate(theta + h / 2 * a2, omega + h / 2 * b2)
    a4, b4 = rate(theta + h * a3, omega + h * b3)
    return theta + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4), omega + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)


SHIFT = 1j * EPS * np.hstack([np.zeros((3, 1)), np.eye(3)])  # base point and three complex steps


def pendulum_jacobian(x, u: float) -> tuple[np.ndarray, np.ndarray]:
    """Next state and its 2 x 3 Jacobian in (theta, omega, u)."""
    out = np.array(pendulum(x[0] + SHIFT[0], x[1] + SHIFT[1], u + SHIFT[2]))
    return out[:, 0].real, out[:, 1:].imag / EPS


_, JAC = pendulum_jacobian((0.0, 0.0), 0.0)
PD = solve_discrete_are(JAC[:, :2], JAC[:, 2:], QP, np.array([[RP]]))
KP = (JAC[:, 2] @ PD @ JAC[:, :2]) / (RP + JAC[:, 2] @ PD @ JAC[:, 2])
PF = 1.05 * PD
LEVEL = UMAX**2 / (KP @ np.linalg.solve(PF, KP))


class SwingUp:
    """Cost, terminal constraint and their gradients in the inputs, for one initial state."""

    def __init__(self, x0) -> None:
        self.x0, self.key = np.array(x0, float), None

    def evaluate(self, u) -> None:
        if self.key is not None and np.array_equal(u, self.key):
            return
        x, jac = [self.x0], []
        for v in u:
            state, j = pendulum_jacobian(x[-1], v)
            x.append(state)
            jac.append(j)
        self.key, self.x = np.array(u), np.array(x)
        end = self.x[-1]
        self.cost = float(np.sum(self.x[:-1] ** 2 @ np.diag(QP)) + RP * u @ u + end @ PF @ end)
        self.slack = float(LEVEL - end @ PF @ end)
        lam, nu = 2 * PF @ end, -2 * PF @ end
        self.grad, self.slack_grad = np.empty(len(u)), np.empty(len(u))
        for k in reversed(range(len(u))):
            self.grad[k] = 2 * RP * u[k] + jac[k][:, 2] @ lam
            self.slack_grad[k] = jac[k][:, 2] @ nu
            lam = 2 * QP @ self.x[k] + jac[k][:, :2].T @ lam
            nu = jac[k][:, :2].T @ nu

    def value(self, u):
        self.evaluate(u)
        return self.cost, self.grad.copy()

    def room(self, u):
        self.evaluate(u)
        return self.slack

    def room_grad(self, u):
        self.evaluate(u)
        return self.slack_grad.copy()

    def solve(self, guess) -> tuple[float, np.ndarray]:
        found = minimize(
            self.value,
            guess,
            jac=True,
            method="SLSQP",
            bounds=[(-UMAX, UMAX)] * len(guess),
            constraints=[{"type": "ineq", "fun": self.room, "jac": self.room_grad}],
            options={"maxiter": 400, "ftol": 1e-12},
        )
        if not found.success:
            raise SystemExit(f"swing-up: {found.message}")
        u = np.clip(found.x, -UMAX, UMAX)
        return self.value(u)[0], u

    def smallest_curvature(self, u) -> float:
        """Least curvature of the Lagrangian on input changes that keep the active constraints."""
        self.evaluate(u)
        loose = np.flatnonzero(np.abs(u) < UMAX - 1e-6)
        ends_on_edge, nu = abs(self.slack) < 1e-6, 0.0
        normal = self.slack_grad[loose]
        if ends_on_edge:
            nu = normal @ self.grad[loose] / (normal @ normal)
        push = self.grad - nu * self.slack_grad
        at_bound = np.abs(u) >= UMAX - 1e-6
        if nu < 0 or np.abs(push[loose]).max() > 1e-5 or (push * u)[at_bound].max() >= 0:
            raise SystemExit("swing-up: not a KKT point with positive multipliers")
        rows = []
        for i in loose:
            sides = []
            for step in (1e-5, -1e-5):
                v = u.copy()
                v[i] += step
                self.evaluate(v)
                sides.append((self.grad - nu * self.slack_grad)[loose])
            rows.append((sides[0] - sides[1]) / 2e-5)
        hess = (np.array(rows) + np.array(rows).T) / 2
        if ends_on_edge:
            basis = np.linalg.svd(normal[None, :])[2][1:].T
            hess = basis.T @ hess @ basis
        return float(np.linalg.eigvalsh(hess)[0])


def o6_pendulum_ingredients() -> None:
    """O6: gain, terminal level, and the decrease inequality on a grid of the terminal set."""
    check("O6 gain on the angle", KP[0], 21.455420, 5e-7)
    check("O6 gain on the speed", KP[1], 6.656829, 5e-7)
    radius = np.abs(np.linalg.eigvals(JAC[:, :2] - np.outer(JAC[:, 2], KP))).max()
    check("O6 spectral radius of the linear loop", radius, 0.854002, 5e-7)
    check("O6 level of the terminal set for |u| <= 5", LEVEL, 0.908803, 5e-7)
    width = math.sqrt(LEVEL * np.linalg.inv(PF)[0, 0])
    check("O6 largest angle in the terminal set", width, 0.342474, 5e-7)
    angle = np.linspace(0, 2 * math.pi, 400, endpoint=False)
    size = np.sqrt(LEVEL) * np.linspace(0.01, 1, 60)
    ring = np.linalg.solve(np.linalg.cholesky(PF).T, np.array([np.cos(angle), np.sin(angle)]))
    x = (ring[:, :, None] * size).reshape(2, -1)
    u = -KP @ x
    y = np.array(pendulum(x[0], x[1], u))
    gap = np.sum(y * (PF @ y) - x * (PF @ x) + x * (QP @ x), axis=0) + RP * u * u
    worst = float((gap / np.sum(x * x, axis=0)).max())
    check("O6 worst (F(x+) - F(x) + cost)/|x|^2, 24,000 points", worst, -0.00765, 5e-6)


def o7_o8_swing_up() -> None:
    """O7: the warm-started loop. O8: two plans from its state after ten steps."""
    x, spent, excess = np.array([math.pi, 0.0]), 0.0, -math.inf
    value, u = SwingUp(x).solve(np.zeros(NP))
    check("O7 swing-up from hanging, |u| <= 5, N = 60: value", value, 407.1654, 5e-5)
    for step in range(1, 81):
        problem = SwingUp(x)
        problem.evaluate(u)
        paid = x @ QP @ x + RP * u[0] ** 2
        guess = np.append(u[1:], -KP @ problem.x[-1])
        spent, x, old = spent + paid, problem.x[1], value
        value, u = SwingUp(x).solve(np.clip(guess, -UMAX, UMAX))
        excess = max(excess, value - (old - paid))
        if step == 10:
            o8_two_ways(x, value, u)
    check("O7 cost of 80 closed-loop steps", spent, 407.1340, 5e-5)
    at_most("O7 worst excess over the descent inequality", excess, 1e-6)
    at_most("O7 terminal cost of the last state, inside the level", float(x @ PF @ x), LEVEL)


def o8_two_ways(x: np.ndarray, value: float, u: np.ndarray) -> None:
    """O8: from the state after ten steps, the shifted plan and the constant plan as first guess."""
    check("O8 state after ten steps: angle", x[0], 3.634177, 5e-6)
    check("O8 state after ten steps: speed", x[1], 1.534607, 5e-6)
    problem = SwingUp(x)
    other, v = problem.solve(np.zeros(NP))
    check("O8 swing out first: cost", value, 294.6244, 5e-4)
    check("O8 push back at once: cost", other, 591.1609, 5e-4)
    check("O8 first inputs: swing out first", u[0], 5.0, 1e-6)
    check("O8 first inputs: push back at once", v[0], -5.0, 1e-6)
    check(
        "O8 smallest reduced curvature, swing out first",
        problem.smallest_curvature(u),
        0.0201,
        5e-5,
    )
    check("O8 smallest reduced curvature, push back", problem.smallest_curvature(v), 0.0306, 5e-5)


# ---------------------------------------------------------------------------------------------
# Stirred tank: sampling interval 1/2, feed u in [0, 20] constant over each interval
# ---------------------------------------------------------------------------------------------

H = 0.5
BEST = np.array([0.5, 0.5])
STARTS = ((0.0, 0.0), (0.1, 0.1), (0.9, 0.1), (0.1, 0.9))


def tank(x1, x2, u):
    """Next state and stage cost above its best steady value, in closed form; takes arrays."""
    w = u / 10
    decay, rest = np.exp(-(w + 1.2) * H), w / (w + 1.2)
    shut = w == 0
    mean = np.where(shut, H, -np.expm1(-w * H) / np.where(shut, 1, w))
    missing = 1 - x1 - x2  # only washed out
    a = rest + (x1 - rest) * decay
    int1 = rest * H + (x1 - rest) * (1 - decay) / (w + 1.2)
    int2 = H - int1 - missing * mean
    return a, 1 - a - missing * np.exp(-w * H), -2 * u * int2 + u * H / 2 + 6 * H


def tank_jacobian(x, u: float) -> tuple[np.ndarray, np.ndarray]:
    """(x1+, x2+, cost) and the 3 x 3 Jacobian in (x1, x2, u)."""
    out = np.array(tank(x[0] + SHIFT[0], x[1] + SHIFT[1], u + SHIFT[2]))
    return out[:, 0].real, out[:, 1:].imag / EPS


def linear_cost(x) -> float:
    """F(x) = -10 (x1 - 1/2) - 20 (x2 - 1/2)."""
    return -10 * (x[0] - 0.5) - 20 * (x[1] - 0.5)


def storage(x, c: float = 0.0) -> float:
    """20 x2 - 5 log(1 - x1) + (c/2) (x2/(1 - x1) - 1)^2."""
    return 20 * x[1] - 5 * math.log(1 - x[0]) + c / 2 * (x[1] / (1 - x[0]) - 1) ** 2


HOLD = np.array([np.array(tank(*(BEST + e), 12.0)[:2]) - BEST for e in np.eye(2)]).T
TRACK = solve_discrete_lyapunov(HOLD.T, H * np.eye(2))  # tracking cost of holding the feed


def tank_plan(u, x0, kind: str, weight: float = 0.0) -> tuple[float, np.ndarray]:
    """Cost of a plan and its gradient in the inputs, by the adjoint recursion.

    kind "economic": integrated economic cost with the linear terminal cost; "centred": the same
    with the terminal cost weight * |x - x_s|^2; "tracking": squared deviations.
    """
    x, jac = [np.array(x0, float)], []
    for v in u:
        out, j = tank_jacobian(x[-1], v)
        x.append(out[:2])
        jac.append(np.vstack([j, out]))
    e = x[-1] - BEST
    if kind == "tracking":
        total, lam = float(e @ TRACK @ e), 2 * TRACK @ e
    elif kind == "centred":
        total, lam = float(weight * e @ e), 2 * weight * e
    else:
        total, lam = linear_cost(x[-1]), np.array([-10.0, -20.0])
    grad = np.empty(len(u))
    for k in reversed(range(len(u))):
        j = jac[k]
        if kind == "tracking":
            d = np.append(x[k] - BEST, 0.1 * (u[k] - 12))
            total += H * float(d @ d)
            slope = 2 * H * np.array([d[0], d[1], 0.1 * d[2]])
        else:
            total += float(j[3, 2])
            slope = j[2]
        grad[k] = slope[2] + j[:2, 2] @ lam
        lam = slope[:2] + j[:2, :2].T @ lam
    return total, grad


def tank_best(x0, n: int, kind: str = "economic", guess=None, weight: float = 0.0):
    """Best plan found from several first guesses: constant feeds, or the shifted plan and 12."""
    starts = [np.full(n, v) for v in (0.5, 6.0, 12.0, 19.5)] if guess is None else [guess]
    runs = []
    for start in starts + [np.full(n, 12.0)]:
        options = {"ftol": 1e-16, "gtol": 1e-11, "maxiter": 2000}
        found = minimize(
            tank_plan,
            start,
            args=(x0, kind, weight),
            jac=True,
            method="L-BFGS-B",
            bounds=[(0, 20)] * n,
            options=options,
        )
        runs.append((float(found.fun), found.x))
    return min(runs, key=lambda run: run[0])


def tank_loop(x0, n: int, kind: str = "economic", steps: int = 40, moves: int = 1, weight=0.0):
    """Economic cost of the closed loop, its states and the values of its plans."""
    x, guess, total, states, values = np.array(x0, float), None, 0.0, [np.array(x0, float)], []
    for _ in range(steps):
        value, u = tank_best(x, n, kind, guess, weight)
        values.append(value)
        for v in u[:moves]:
            out = np.array(tank(x[0], x[1], v))
            x, total = out[:2], total + float(out[2])
        states.append(x)
        guess = np.append(u[moves:], np.full(moves, 12.0))
    return total, np.array(states), values


def o10_tank_facts() -> None:
    """O10: closed form of the sampled plant, steady state, multipliers, storage identity."""
    rng = np.random.default_rng(16)
    worst_plant = worst_storage = worst_hold = 0.0
    nodes, weights = np.polynomial.legendre.leggauss(40)
    for _ in range(200):
        x1 = rng.uniform(0, 0.9)
        x, u = np.array([x1, rng.uniform(0, 2 - x1)]), rng.uniform(0, 20)
        # With a constant feed, (x1, x2, 1, cost) obeys a linear equation.
        gen = np.zeros((4, 4))
        gen[0, 0], gen[0, 2] = -u / 10 - 1.2, u / 10
        gen[1, 0], gen[1, 1] = 1.2, -u / 10
        gen[3, 1], gen[3, 2] = -2 * u, u / 2 + 6
        end = expm(H * gen) @ np.array([x[0], x[1], 1.0, 0.0])
        out = np.array(tank(x[0], x[1], u))
        worst_plant = max(worst_plant, np.abs(end[[0, 1, 3]] - out).max())
        # Cost minus increase of the storage function against the integral of the margin, c = 1.
        margin = 0.0
        for node, weight in zip(nodes, weights, strict=True):
            y = expm((node + 1) / 2 * H * gen) @ np.array([x[0], x[1], 1.0, 0.0])
            ratio = y[1] / (1 - y[0]) - 1
            rate = (6 * (1 - 2 * y[0]) ** 2 + 1.2 * y[0] * ratio**2) / (1 - y[0])
            margin += weight * H / 2 * rate
        gain = storage(out[:2], 1.0) - storage(x, 1.0)
        worst_storage = max(worst_storage, abs(float(out[2]) - gain - margin))
        out = np.array(tank(x[0], x[1], 12.0))
        worst_hold = max(worst_hold, abs(linear_cost(out) + out[2] - linear_cost(x)))
    at_most("O10 closed form of the plant against the matrix exponential", worst_plant, 1e-12)
    at_most("O10 storage identity, 200 random states and feeds", worst_storage, 1e-9)
    at_most("O10 F is the cost of holding u = 12, 200 random states", worst_hold, 1e-12)

    def steady_rate(u: Fr) -> Fr:
        w = u / 10
        return -2 * u * Fr(12, 10) / (w + Fr(12, 10)) + u / 2

    best = min((Fr(k, 10) for k in range(201)), key=steady_rate)
    exact("O10 best steady feed and its cost per minute", (best, steady_rate(best)), (12, -6))
    out, jac = tank_jacobian(BEST, 12.0)
    lam = np.linalg.solve(np.eye(2) - jac[:2, :2].T, jac[2, :2])
    check("O10 multiplier of the steady-state problem, entry 1", lam[0], -10, 1e-10)
    check("O10 multiplier of the steady-state problem, entry 2", lam[1], -20, 1e-10)
    at_most("O10 stationarity in the feed", abs(jac[2, 2] + jac[:2, 2] @ lam), 1e-12)


def o11_o12_tank_loops() -> None:
    """O11: cost of five ways to run the tank. O12: values by horizon and along a run."""
    table = {
        "hold u = 12": (15, 12, 4, -4),
        "tracking MPC, N = 8": (14.880638, 11.945935, 3.970425, -4.058986),
        "economic MPC, N = 1": (14.252956, 11.450635, 2.939120, -4.549365),
        "economic MPC, N = 8": (14.252956, 11.450612, 2.939118, -4.549388),
        "lower bound": (13.465736, 10.938933, -0.047190, -5.061067),
    }
    for i, x0 in enumerate(STARTS):
        x, held = np.array(x0), 0.0
        for _ in range(80):
            out = np.array(tank(x[0], x[1], 12.0))
            x, held = out[:2], held + float(out[2])
        got = {"hold u = 12": held, "lower bound": storage(BEST) - storage(x0)}
        for name, n, kind in (
            ("tracking MPC, N = 8", 8, "tracking"),
            ("economic MPC, N = 1", 1, "economic"),
            ("economic MPC, N = 8", 8, "economic"),
        ):
            spent, states, _ = tank_loop(x0, n, kind)
            got[name] = spent + linear_cost(states[-1])
        for name, row in table.items():
            check(f"O11 from {x0}: {name}", got[name], row[i], 1e-6)
    for n in (1, 8):
        first = tank_best((0.9, 0.1), n)[1][0]
        check(f"O11 from (0.9, 0.1): first feed of the best plan, N = {n}", first, 0.0, 1e-9)
    check("O12 W_0 = F at (0.1, 0.1)", linear_cost((0.1, 0.1)), 12, 1e-12)
    for n, want in ((1, 11.452489), (2, 11.450699), (3, 11.450617), (4, 11.450612)):
        check(f"O12 W_{n} at (0.1, 0.1)", tank_best((0.1, 0.1), n)[0], want, 1e-6)
    _, states, values = tank_loop((0.1, 0.9), 1, steps=4)
    for t, want in enumerate((-4.547511, 0.188253, -0.035947, 0.006652)):
        check(f"O12 W_1 along the loop from (0.1, 0.9), step {t}", values[t], want, 1e-6)
    level = storage(BEST)
    for t, want in enumerate((0.513556, 0.001916, 0.000066, 0.000002)):
        rotated = values[t] + storage(states[t], 1.0) - level
        check(f"O12 W_1 plus storage function, step {t}", rotated, want, 1e-6)


def o13_wrong_terminal_cost() -> None:
    """O13: where the tank settles when the terminal cost has a zero slope at the best state."""
    for weight, n, want, tol in (
        (0.0, 1, 0.625, 1e-9),
        (10.0, 1, 0.594686, 1e-6),
        (10.0, 2, 0.483783, 1e-6),
        (10.0, 4, 0.499091, 1e-6),
    ):
        _, states, _ = tank_loop(BEST, n, "centred", weight=weight)
        label = f"O13 terminal cost {weight:g}|x - x_s|^2, N = {n}: limit of x1"
        check(label, states[-1][0], want, tol)
        if weight == 0:
            rate = float(tank(states[-1][0], states[-1][1], 20.0)[2]) / H - 6
            check("O13 the same: cost per minute there, feed 20", rate, -5, 1e-8)


# ---------------------------------------------------------------------------------------------
# Flip plant: x+ = a x + (1 - a) u, cost (x + u/3)(2u - x) + (x - u)^4
# ---------------------------------------------------------------------------------------------


def flip_cost(x, u):
    """Stage cost of the flip plant."""
    return (x + u / 3) * (2 * u - x) + (x - u) ** 4


def flip_weight(a):
    """Weight p of the storage function p x^2."""
    return (4 * a + 5) / (6 * (1 - a))


def o14_flip_exact() -> None:
    """O14: identity, Riccati solutions, best cycle, and the best average by value iteration."""
    bad = 0
    for i in range(0, 20):
        a = Fr(i, 20)
        b, m, p = 1 / (1 - a), (2 * a - 1) * (a + 3) / 6, flip_weight(a)
        for x in (Fr(-7, 5), Fr(1, 3), Fr(2)):
            for u in (Fr(-9, 4), Fr(0), Fr(1, 7), Fr(3)):
                v = a * x + (1 - a) * u
                s, t = x - v, x + v
                right = m * b * b * s * s + b**4 * s**4 + t * t / 3
                bad += flip_cost(x, u) + p * (x * x - v * v) != right
    exact("O14 failures of the identity in 240 rational cases", (bad,), (0,))
    # Quadratic part: -x^2 + (5/3) x u + (2/3) u^2, so q = -1, s = 5/6, r = 2/3, b = 1 - a.
    a, b, q, s, r = Fr(1, 2), Fr(1, 2), Fr(-1), Fr(5, 6), Fr(2, 3)
    half = r - b * b * q - a * a * r + 2 * a * b * s
    discriminant = half * half - 4 * b * b * (s * s - q * r)
    p = -half / (2 * b * b)
    factor = a - b * (s + a * b * p) / (r + b * b * p)
    exact(
        "O14 a = 1/2: discriminant, Riccati solution, loop",
        (discriminant, p, factor),
        (0, Fr(-7, 3), -1),
    )
    a = Fr(1, 4)
    k = (1 + a) / (1 - a)  # the cycle x -> -x needs u = -k x
    size, average = parabola_min(lambda z: (1 - k / 3) * (-2 * k - 1) * z + (1 + k) ** 4 * z * z)
    exact(
        "O14 a = 1/4: square of the best cycle, its cost",
        (size, average),
        (Fr(39, 2048), Fr(-169, 9216)),
    )
    check("O14 a = 1/4: amplitude of the cycle", math.sqrt(size), 0.137996, 5e-7)
    check("O14 a = 1/4: average cost of the cycle", average, -0.018338, 5e-7)
    check("O14 a = 1/4: input on the cycle", float(k) * math.sqrt(size), 0.229994, 5e-7)
    grid = np.linspace(-1, 1, 801)
    x, v = np.meshgrid(grid, grid, indexing="ij")
    step = flip_cost(x, (v - 0.25 * x) / 0.75)
    values = [np.zeros(grid.size)]
    for _ in range(200):
        values.append((step + values[-1]).min(axis=1))
    mean = float((values[200] - values[100]).max()) / 100
    check("O14 a = 1/4: best average cost on a grid, value iteration", mean, average, 1e-4)


class Flip:
    """MPC for the flip plant with terminal cost -p x^2 on [-1, 1]."""

    def __init__(self, a: float, n: int) -> None:
        self.a, self.n, self.p = a, n, flip_weight(a)
        self.grid = np.linspace(-1, 1, 801)
        x, v = np.meshgrid(self.grid, self.grid, indexing="ij")
        step, self.tables = self.step(x, v), [-self.p * self.grid**2]
        for _ in range(n - 1):
            self.tables.append((step + self.tables[-1]).min(axis=1))

    def step(self, x, v):
        """Cost of the move from x to v, whose input is (v - a x)/(1 - a)."""
        return flip_cost(x, (v - self.a * x) / (1 - self.a))

    def total(self, path):
        """Cost of a plan, given by its states along the last axis."""
        return self.step(path[..., :-1], path[..., 1:]).sum(axis=-1) - self.p * path[..., -1] ** 2

    def plan(self, x0: float) -> tuple[float, float]:
        """Value and first move: dynamic programming on the grid, then descent off the grid."""
        path = [x0]
        for table in reversed(self.tables):
            path.append(self.grid[np.argmin(self.step(path[-1], self.grid) + table)])

        def value(tail):
            whole = np.append(x0, tail)
            tilt = whole + 1j * EPS * np.eye(self.n + 1)[1:]
            return self.total(whole), self.total(tilt).imag / EPS

        options = {"ftol": 0.0, "gtol": 1e-13}
        box = [(-1, 1)] * self.n
        found = minimize(value, path[1:], jac=True, method="L-BFGS-B", bounds=box, options=options)
        return float(found.fun), float(found.x[0])


def o15_flip_loops() -> None:
    """O15: closed loops from 0.9 with terminal cost -p x^2: rest for a = 3/4, cycle for a = 1/4."""
    for a, want in ((0.75, 0.0), (0.25, 0.137996)):
        for n in (1, 5):
            mpc, x, costs, rotated = Flip(a, n), 0.9, [], []
            for _ in range(150):
                value, v = mpc.plan(x)
                rotated.append(value + mpc.p * x * x)
                costs.append(mpc.step(x, v))
                x, last = v, x
            check(f"O15 a = {a}, N = {n}: size of the state after 150 steps", abs(x), want, 1e-6)
            check(f"O15 a = {a}, N = {n}: sum of the last two states", x + last, 0.0, 1e-6)
            mean = sum(costs[-20:]) / 20
            check(f"O15 a = {a}, N = {n}: average cost", mean, -0.018338 if want else 0.0, 1e-6)
            rise = max(np.diff(rotated))
            at_most(f"O15 a = {a}, N = {n}: largest rise of V_N + p x^2", rise, 1e-12)


def o16_leaving_the_steady_state() -> None:
    """O16 (Exercise 6): below a_N the best plan from x = 0 leaves it."""

    def quadratic(path, a: float) -> float:
        x, v = path[:-1], path[1:]
        u = (v - a * x) / (1 - a)
        return float(np.sum((x + u / 3) * (2 * u - x)) - flip_weight(a) * path[-1] ** 2)

    def curvature(a: float, n: int) -> float:
        unit = np.eye(n + 1)[1:]
        form = [
            [quadratic(e + f, a) - quadratic(e, a) - quadratic(f, a) for f in unit] for e in unit
        ]
        return float(np.linalg.eigvalsh(np.array(form))[0])

    for n, want in ((1, 0.390388), (2, 0.487054), (3, 0.494756)):
        edge = brentq(curvature, 0.3, 0.5 - 1e-9, args=(n,), xtol=1e-13)
        check(f"O16 N = {n}: threshold a_N", edge, want, 5e-7)
        gap = (1 - 2 * edge) * (3 + edge) - 2 * (1 - edge) ** 2 * math.tan(math.pi / (4 * n)) ** 2
        check(f"O16 N = {n}: the formula of Exercise 6 there", gap, 0.0, 1e-10)
    check("O16 N = 1: (sqrt(17) - 1)/8", (math.sqrt(17) - 1) / 8, 0.390388, 5e-7)


# ---------------------------------------------------------------------------------------------
# Several moves per plan
# ---------------------------------------------------------------------------------------------


def o17_several_moves() -> None:
    """O17 (Exercise 1): apply m moves of each plan, on P1 with noise and on the tank."""
    k = 1 / PHI
    factor = 1 - k
    averages = {}
    for m in range(1, 7):
        start = m / (1 - factor ** (2 * m))  # stationary variance when a plan is made
        known = [factor ** (2 * j) * start for j in range(m)]
        averages[m] = sum((1 + k * k) * z + j for j, z in enumerate(known)) / m
        check(
            f"O17 P1, a = 1, unit noise, {m} moves per plan", averages[m], PHI + (m - 1) / 2, 1e-12
        )
    priced = {m: value + 3 / m for m, value in averages.items()}
    low = min(priced.values())
    exact(
        "O17 price 3 per plan: best m", tuple(m for m in priced if priced[m] < low + 1e-9), (2, 3)
    )
    check("O17 price 3 per plan: least average cost", low, PHI + 2, 1e-12)
    worst = -math.inf
    for x0 in STARTS:
        x, guess = np.array(x0), None
        value, u = tank_best(x, 4)
        for _ in range(8):
            paid = 0.0
            for v in u[:2]:
                out = np.array(tank(x[0], x[1], v))
                x, paid = out[:2], paid + float(out[2])
            old, guess = value, np.append(u[2:], [12.0, 12.0])
            value, u = tank_best(x, 4, guess=guess)
            worst = max(worst, value - (old - paid))
    at_most("O17 tank, two of four moves: excess over the descent inequality", worst, 1e-9)


# ---------------------------------------------------------------------------------------------
# Terminal cost for an economic cost
# ---------------------------------------------------------------------------------------------


def o18_linear_terminal_cost() -> None:
    """O18 (Proposition 16.5): the term E on x+ = x/2 + x^2, cost x, and the slope on the tank."""

    def excess(x: Fr, eps: Fr, e: Fr) -> Fr:
        size = Fr(4, 3) * (e / 2 + eps)  # S - S/4 = E/2 + eps, and the slope is 1/(1 - 1/2) = 2
        nxt = x / 2 + x * x
        return 2 * nxt + size * nxt * nxt - 2 * x - size * x * x + x

    for eps, e, sign in ((1, 4, -1), (1, 0, 1), (3, 0, -1)):
        values = [excess(x, Fr(eps), Fr(e)) for x in (Fr(1, 100), Fr(-1, 100))]
        signs = tuple((v > 0) - (v < 0) for v in values)
        exact(f"O18 margin {eps}, E = {e}: sign of F(x+) - F(x) + cost", signs, (sign, sign))
    _, jac = tank_jacobian(BEST, 12.0)
    for gain in ((0.0, 0.0), (2.0, -3.0)):
        k = np.array(gain)
        loop = jac[:2, :2] - np.outer(jac[:2, 2], k)
        at_most(f"O18 tank, K = {gain}: spectral radius", max(abs(np.linalg.eigvals(loop))), 0.99)
        slope = np.linalg.solve(np.eye(2) - loop.T, jac[2, :2] - jac[2, 2] * k)
        for i, want in enumerate((-10, -20)):
            check(f"O18 tank, K = {gain}: slope of F, entry {i + 1}", slope[i], want, 1e-9)


def main() -> None:
    o1_hypotheses()
    o2_recipe()
    o3_detectable()
    o4_multipliers()
    o5_hamiltonian()
    o6_pendulum_ingredients()
    o7_o8_swing_up()
    print(f"{'O9 iterations and solve times of Ipopt':<66} not covered: needs Julia")
    o10_tank_facts()
    o11_o12_tank_loops()
    o13_wrong_terminal_cost()
    o14_flip_exact()
    o15_flip_loops()
    o16_leaving_the_steady_state()
    o17_several_moves()
    o18_linear_terminal_cost()
    print("all Week 16 oracles reproduced")


if __name__ == "__main__":
    main()
