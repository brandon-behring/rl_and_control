"""Recompute every number of the Week 23 brief (TD-MPC and differentiable MPC).

Run: python references/briefs/oracles/w23_tdmpc_differentiable_mpc.py

One function per row of the tables in references/briefs/w23_tdmpc_differentiable_mpc.md. The plant
is the double integrator P2 with lookahead 2, |u| <= 1 and Q = P_f = I, unless a row says otherwise.
Plans are computed in exact rational arithmetic from simulated costs and certified by the optimality
conditions at the bounds; their derivatives are difference quotients of the exact plan. Row O16
needs four solver libraries: the script names it and does not cover it. The script stops with a
non-zero exit code at the first mismatch.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from fractions import Fraction as Fr
from functools import reduce
from itertools import product

import numpy as np
from numpy.polynomial.hermite_e import hermegauss
from numpy.polynomial.legendre import leggauss
from scipy.linalg import solve_discrete_are
from scipy.optimize import lsq_linear

A = np.array([[1.0, 1.0], [0.0, 1.0]])
B = np.array([[0.5], [1.0]])
EYE = np.eye(2)
SWITCH = Fr(149, 58)
STEP = Fr(1, 10**7)


def check(label: str, computed: float, expected: float, tol: float) -> None:
    """Print one comparison and stop at the first one that fails."""
    ok = abs(computed - expected) <= tol
    print(
        f"{label:<60} {float(computed):.12g}  expected {float(expected):.12g}  "
        f"tol {tol:.0e}  {'ok' if ok else 'MISMATCH'}"
    )
    if not ok:
        raise SystemExit(1)


def exact(label: str, computed: object, expected: object) -> None:
    """Print one comparison of rational numbers (or tuples of them) without any tolerance."""

    def show(value: object) -> str:
        return f"({', '.join(map(str, value))})" if isinstance(value, tuple) else str(value)

    ok = computed == expected
    print(
        f"{label:<60} {show(computed)}  expected {show(expected)}  exact  "
        f"{'ok' if ok else 'MISMATCH'}"
    )
    if not ok:
        raise SystemExit(1)


# ---------------------------------------------------------------- the lookahead on P2, exactly


def cost(x: Sequence, u: Sequence, r=Fr(1), p=Fr(1)):
    """Simulate P2 from x under the inputs u: stage cost |x|^2 + r u^2, terminal cost p |x|^2."""
    x1, x2 = x
    total = 0
    for v in u:
        total += x1 * x1 + x2 * x2 + r * v * v
        x1, x2 = x1 + x2 + v / 2, x2 + v
    return total + p * (x1 * x1 + x2 * x2)


def slope(x: Sequence, u: Sequence, r=Fr(1), p=Fr(1)) -> list:
    """Gradient of the cost in the two inputs; a central difference is exact for a quadratic."""
    out = []
    for i in (0, 1):
        up, down = list(u), list(u)
        up[i] += 1
        down[i] -= 1
        out.append((cost(x, up, r, p) - cost(x, down, r, p)) / 2)
    return out


def plan(x: Sequence, r=Fr(1), p=Fr(1), bound=Fr(1)) -> tuple:
    """The plan for N = 2: the only input pair that satisfies the optimality conditions.

    For each guess of the saturated inputs, make the slope of the free inputs zero, then accept the
    pair if it respects the bounds and the slope at each saturated input points outward.
    """
    for signs in product((0, -1, 1), repeat=2):
        u = [bound * s for s in signs]
        free = [i for i in (0, 1) if signs[i] == 0]
        g = slope(x, u, r, p)
        if free:
            columns = []
            for j in free:
                moved = list(u)
                moved[j] += 1
                columns.append([a - b for a, b in zip(slope(x, moved, r, p), g, strict=True)])
            if len(free) == 1:
                u[free[0]] -= g[free[0]] / columns[0][free[0]]
            else:
                (h00, h10), (h01, h11) = columns
                det = h00 * h11 - h01 * h10
                u = [(-g[0] * h11 + g[1] * h01) / det, (-g[1] * h00 + g[0] * h10) / det]
            g = slope(x, u, r, p)
        inside = all(abs(v) <= bound for v in u)
        if inside and all(g[i] * s <= 0 for i, s in enumerate(signs)):
            return tuple(u), cost(x, u, r, p), tuple(g), signs
    raise SystemExit("no plan found")


def rate(fn: Callable, side: int = 0):
    """Derivative at 0 in exact arithmetic: central (side 0) or one-sided of second order."""
    h = STEP
    if side == 0:
        return (fn(h) - fn(-h)) / (2 * h)
    return side * (-3 * fn(Fr(0)) + 4 * fn(side * h) - fn(2 * side * h)) / (2 * h)


def curvature(fn: Callable, side: int):
    """One-sided second derivative at 0, of second order in the step."""
    h = STEP
    return (2 * fn(Fr(0)) - 5 * fn(side * h) + 4 * fn(2 * side * h) - fn(3 * side * h)) / h**2


def o1_condensed_cost() -> None:
    """O1: the simulated cost is the printed quadratic form at 200 rational points."""
    rng, agree = np.random.default_rng(0), 0
    for _ in range(200):
        a, r, u0, u1 = (Fr(int(k), 7) for k in rng.integers(-40, 41, 4))
        form = (r + Fr(9, 2)) * u0**2 + 2 * Fr(7, 4) * u0 * u1 + (r + Fr(5, 4)) * u1**2
        form += 2 * (2 * a * u0 + a / 2 * u1) + 3 * a**2
        if form == cost((a, Fr(0)), (u0, u1), r):
            agree += 1
    exact("O1 points where form and simulated cost are equal", agree, 200)
    exact("O1 det H at r = 1", (1 + Fr(9, 2)) * (1 + Fr(5, 4)) - Fr(7, 4) ** 2, Fr(149, 16))


TABLE = {
    1: ((Fr(-58, 149), Fr(12, 149)), Fr(337, 149), (Fr(2424, 22201), Fr(-2680, 22201))),
    3: ((Fr(-1), Fr(1, 9)), Fr(737, 36), (Fr(0), Fr(-4, 81))),
    5: ((Fr(-1), Fr(-1, 3)), Fr(241, 4), (Fr(0), Fr(4, 27))),
    10: ((Fr(-1), Fr(-1)), Fr(1045, 4), (Fr(0), Fr(0))),
}
VALUE_RATE = {1: Fr(3508, 22201), 3: Fr(82, 81), 5: Fr(10, 9), 10: Fr(2)}


def o2_plans_and_values() -> None:
    """O2: plan and value from (a, 0) for a = 1, 3, 5, 10."""
    for a, (u, value, _) in TABLE.items():
        got = plan((Fr(a), Fr(0)))
        exact(f"O2 a = {a}: plan", got[0], u)
        exact(f"O2 a = {a}: value", got[1], value)


def o3_rates() -> None:
    """O3: derivatives in the input weight r at r = 1, by difference quotients of the exact plan."""
    for a, (_, _, du) in TABLE.items():
        x = (Fr(a), Fr(0))
        for i in (0, 1):
            got = rate(lambda e, x=x, i=i: plan(x, 1 + e)[0][i])
            check(f"O3 a = {a}: du_{i}/dr", got, du[i], 1e-12)
        check(f"O3 a = {a}: dV/dr", rate(lambda e, x=x: plan(x, 1 + e)[1]), VALUE_RATE[a], 1e-12)


def o4_switch() -> None:
    """O4: at a = 149/58 the first input reaches its bound; one-sided derivatives in r."""
    x = (SWITCH, Fr(0))
    u, value, g, _ = plan(x)
    exact("O4 plan at the switch", u, (Fr(-1), Fr(6, 29)))
    exact("O4 slope in u_0 there (multiplier zero)", g[0], Fr(0))
    exact("O4 value there", value, Fr(50213, 3364))
    wanted = {-1: (Fr(0), Fr(-8, 87)), 1: (Fr(1212, 4321), Fr(-1340, 4321))}
    bend = {-1: Fr(-32, 841), 1: Fr(-86376, 125309)}
    for side, name in ((-1, "r < 1"), (1, "r > 1")):
        for i in (0, 1):
            got = rate(lambda e, i=i: plan(x, 1 + e)[0][i], side)
            check(f"O4 du_{i}/dr from {name}", got, wanted[side][i], 1e-12)
        got = rate(lambda e: plan(x, 1 + e)[1], side)
        check(f"O4 dV/dr from {name}", got, Fr(877, 841), 1e-12)
        got = curvature(lambda e: plan(x, 1 + e)[1], side)
        check(f"O4 second derivative of V from {name}", got, bend[side], 1e-6)
    u, _, g, _ = plan((Fr(8), Fr(0)))
    exact("O4 second switch, a = 8: plan", u, (Fr(-1), Fr(-1)))
    exact("O4 second switch, a = 8: slopes at the bounds", g, (Fr(35, 2), Fr(0)))
    for side, name, want in ((-1, "r < 1", Fr(0)), (1, "r > 1", Fr(4, 9))):
        got = rate(lambda e: plan((Fr(8), Fr(0)), 1 + e)[0][1], side)
        check(f"O4 second switch, a = 8: du_1/dr from {name}", got, want, 1e-12)
    for i, want in enumerate((0.140245, -0.201034)):
        got = rate(lambda e, i=i: plan(x, 1 + e)[0][i])
        check(f"O4 central difference of u_{i}", got, want, 5e-7)
        check(
            f"O4 ... is the mean of the two sides, u_{i}",
            got,
            sum(wanted[s][i] for s in (-1, 1)) / 2,
            1e-6,
        )


def o5_multipliers() -> None:
    """O5: the multiplier of a bound is minus the derivative of the value in the bound."""
    for a, total in ((3, Fr(25, 18)), (5, Fr(47, 6)), (10, Fr(55, 2))):
        x = (Fr(a), Fr(0))
        _, _, g, signs = plan(x)
        exact(f"O5 a = {a}: sum of multipliers", sum(abs(g[i]) for i in (0, 1) if signs[i]), total)
        got = -rate(lambda e, x=x: plan(x, bound=1 + e)[1])
        check(f"O5 a = {a}: -dV/d(bound)", got, total, 1e-12)


# ---------------------------------------------------------------- the adjoint, any lookahead


def condense(a, b, q, r, pf, n):
    """H and F with cost u'Hu + 2(F x)'u + const over n stacked scalar inputs."""
    phi = np.vstack([np.linalg.matrix_power(a, t + 1) for t in range(n)])
    gam = np.zeros((2 * n, n))
    for t in range(n):
        for k in range(t + 1):
            gam[2 * t : 2 * t + 2, k] = (np.linalg.matrix_power(a, t - k) @ b)[:, 0]
    w = np.kron(np.eye(n), q)
    w[-2:, -2:] = pf
    w = (w + w.T) / 2
    return gam.T @ w @ gam + r * np.eye(n), gam.T @ w @ phi


def box_plan(h, g):
    """min u'Hu + 2g'u over |u_i| <= 1 by SciPy's active-set least squares."""
    low = np.linalg.cholesky(h)
    rhs = -np.linalg.solve(low, g)
    return lsq_linear(low.T, rhs, bounds=(-1.0, 1.0), method="bvls", tol=1e-15).x


def adjoint(a, b, q, r, pf, free, c):
    """min w'Hw + c'w with the saturated inputs frozen at zero, by one affine Riccati pass."""
    s_mat, s_vec, gains = pf.copy(), np.zeros(2), []
    for t in reversed(range(len(c))):
        m = r + (b.T @ s_mat @ b)[0, 0]
        row, off = (b.T @ s_mat @ a)[0], (b.T @ s_vec)[0] + c[t] / 2
        k, k0 = (row / m, off / m) if free[t] else (0 * row, 0.0)
        s_mat, s_vec = q + a.T @ s_mat @ a - np.outer(row, k), a.T @ s_vec - k * off
        gains.append((k, k0))
    x, w = np.zeros(2), []
    for k, k0 in reversed(gains):
        w.append(-k @ x - k0)
        x = a @ x + b[:, 0] * w[-1]
    return np.array(w)


def o6_adjoint() -> None:
    """O6: one more linear-quadratic solve gives the gradient of a loss in every parameter."""
    w = adjoint(A, B, EYE, 1.0, EYE, (False, True), np.array([0.0, 1.0]))
    check("O6 a = 3, loss u_1: w_0", w[0], 0.0, 1e-15)
    check("O6 a = 3, loss u_1: w_1", w[1], -2 / 9, 1e-15)
    check("O6 a = 3: 2 w'u = du_1/dr", 2 * w @ np.array([-1.0, 1 / 9]), -4 / 81, 1e-15)

    n, c = 10, np.cos(np.arange(10.0))  # the loss is the sum of cos(k) u_k
    base = [A, B, EYE, np.array([[1.0]]), 2 * EYE, np.array([[10.0], [0.0]])]

    def data(theta):
        a, b, q, r, pf, x0 = theta
        h, f = condense(a, b, q, r[0, 0], pf, n)
        return h, f @ x0[:, 0]

    u = box_plan(*data(base))
    free = np.abs(u) < 1 - 1e-9
    w = adjoint(A, B, EYE, 1.0, 2 * EYE, free, c)
    worst, largest, count, h = 0.0, 0.0, 0, 1e-6
    for j, leaf in enumerate(base):
        for index in np.ndindex(leaf.shape):
            sides = []
            for sign in (1, -1):
                theta = [entry.copy() for entry in base]
                theta[j][index] += sign * h
                sides.append(data(theta))
            (h1, g1), (h0, g0) = sides
            by_adjoint = 2 * w @ ((h1 - h0) @ u + g1 - g0) / (2 * h)
            by_difference = c @ (box_plan(h1, g1) - box_plan(h0, g0)) / (2 * h)
            worst, count = max(worst, abs(by_adjoint - by_difference)), count + 1
            largest = max(largest, abs(by_adjoint))
    check("O6 N = 10: number of saturated inputs", int((~free).sum()), 4, 0)
    check("O6 N = 10: number of parameter entries", count, 17, 0)
    check("O6 N = 10: largest entry of the gradient", largest, 51.5, 0.05)
    check("O6 N = 10: largest error of the adjoint gradient", worst, 0.0, 1e-6)


# ---------------------------------------------------------------- learning the input weight


def fit(route: str, states: Sequence[float], start: float = 0.25, steps: int = 12) -> tuple:
    """Gauss-Newton on r from values or plans that were computed with r = 1."""

    def residual(r: float) -> tuple[np.ndarray, np.ndarray]:
        errors, slopes = [], []
        for a in states:
            x = (a, 0.0)
            u, value, _, signs = plan(x, r, 1.0, 1.0)
            u1, value1, _, _ = plan(x, 1.0, 1.0, 1.0)
            if route == "value":
                errors.append(value - value1)
                slopes.append(u[0] ** 2 + u[1] ** 2)
                continue
            free = [i for i in (0, 1) if signs[i] == 0]
            du = np.zeros(2)
            if free:
                h = np.array([[r + 4.5, 1.75], [1.75, r + 1.25]])
                du[free] = np.linalg.solve(h[np.ix_(free, free)], -np.array(u)[free])
            errors.extend(np.array(u) - np.array(u1))
            slopes.extend(du)
        return np.array(errors), np.array(slopes)

    path = [start]
    for _ in range(steps):
        e, d = residual(path[-1])
        if not d.any():
            break
        path.append(max(path[-1] - float(d @ e) / float(d @ d), 1e-3))
    e, d = residual(path[-1])
    return path, float(e @ e) / len(states), bool(d.any())


def o7_learning() -> None:
    """O7: which route finds r = 1 from the start r = 1/4, for three sets of start states."""
    sets = {
        "1 to 6": ((1.0, 2.0, 3.0, 4.0, 5.0, 6.0), 0.908747, 1.0, 0.0),
        "7, 7.5": ((7.0, 7.5), 0.965278, 0.25, 5 / 162),
        "9 to 12": ((9.0, 10.0, 11.0, 12.0), 1.0, 0.25, 0.0),
    }
    for name, (states, first, by_plan, plan_error) in sets.items():
        path, _, _ = fit("value", states)
        check(f"O7 a = {name}: first step from values", path[1], first, 5e-7)
        check(f"O7 a = {name}: r learned from values", path[-1], 1.0, 1e-10)
        rises = all(b >= a for a, b in zip(path[1:-1], path[2:], strict=True) if 1 - a > 1e-9)
        exact(f"O7 a = {name}: from values r rises after the first step", rises, True)
        path, error, alive = fit("plan", states)
        if alive:
            check(f"O7 a = {name}: first step from plans", path[1], 0.757854, 5e-7)
        check(f"O7 a = {name}: r learned from plans", path[-1], by_plan, 1e-10)
        check(f"O7 a = {name}: mean squared error of the plans", error, plan_error, 1e-12)
        exact(f"O7 a = {name}: derivative of the plans is not zero", alive, by_plan == 1.0)


# ---------------------------------------------------------------- sampling


def path_integral(step, state_cost, x0, n, nodes, weights, alpha, nominal=None, sigma=1.0):
    """Soft value, mean plan and effective fraction from the definition, by product quadrature.

    With `nominal`, the samples come from N(nominal, sigma^2) and carry the density ratio to the
    base law N(0, sigma^2); without it they come from the law that the nodes belong to.
    """
    grids = np.meshgrid(*[nodes] * n, indexing="ij")
    prob = reduce(np.multiply.outer, [weights] * n)
    log_ratio = np.zeros(prob.shape)
    if nominal is not None:
        moved = [sigma * z + v for z, v in zip(grids, nominal, strict=True)]
        log_ratio = sum((z**2 - (u / sigma) ** 2) / 2 for z, u in zip(grids, moved, strict=True))
        grids = moved
    x = np.broadcast_to(np.asarray(x0, float), (*prob.shape, len(x0)))
    total = np.zeros(prob.shape)
    for u in grids:
        total = total + state_cost(x)
        x = step(x, u)
    w = np.exp(log_ratio - (total + state_cost(x)) / alpha)
    first, second = (prob * w).sum(), (prob * w * w).sum()
    mean = [float((prob * w * u).sum() / first) for u in grids]
    return -alpha * math.log(first), mean, first**2 / second


def soft_bellman(step, state_cost, x, n, nodes, weights, alpha):
    """The same value by the backward recursion, one integral per step."""
    x = np.asarray(x, float)
    if n == 0:
        return state_cost(x)
    after = step(x[..., None, :], nodes)
    tail = soft_bellman(step, state_cost, after, n - 1, nodes, weights, alpha)
    return state_cost(x) - alpha * np.log((weights * np.exp(-tail / alpha)).sum(-1))


def gauss(count: int = 100) -> tuple[np.ndarray, np.ndarray]:
    """Quadrature nodes and weights for N(0, 1)."""
    nodes, weights = hermegauss(count)
    return nodes, weights / weights.sum()


def p2_step(x, u):
    """One step of P2 for arrays of states and inputs."""
    x1, x2 = x[..., 0], x[..., 1]
    return np.stack(np.broadcast_arrays(x1 + x2 + u / 2, x2 + u), axis=-1)


def squared_norm(x):
    """State cost |x|^2, also used as the terminal cost."""
    return (x**2).sum(-1)


def soft_riccati(n: int, alpha: float, x: np.ndarray, pf: np.ndarray = EYE) -> float:
    """Soft value of P2 with state costs only and inputs drawn from N(0, 1)."""
    r, s, constant = alpha / 2, pf, 0.0
    for _ in range(n):
        m = r + (B.T @ s @ B)[0, 0]
        k = (B.T @ s @ A) / m
        constant += alpha / 2 * math.log(m / r)
        s = EYE + A.T @ s @ A - m * k.T @ k
    return float(x @ s @ x) + constant


def o8_soft_solve() -> None:
    """O8: sampling law N(0, 1), temperature 2, state costs only: the plan of O2 is the mean."""
    nodes, weights = gauss()
    value, mean, _ = path_integral(p2_step, squared_norm, (1.0, 0.0), 2, nodes, weights, 2.0)
    want = 337 / 149 + math.log(149 / 16)
    check("O8 soft value, printed decimals", want, 4.493102550, 5e-10)
    check("O8 soft value by integrating over all plans", value, want, 1e-9)
    got = soft_bellman(p2_step, squared_norm, (1.0, 0.0), 2, nodes, weights, 2.0)
    check("O8 soft value by the soft Bellman recursion", float(got), want, 1e-9)
    check("O8 mean of u_0 from (1, 0)", mean[0], -58 / 149, 1e-9)
    check("O8 mean of u_1 from (1, 0)", mean[1], 12 / 149, 1e-9)
    _, mean, _ = path_integral(p2_step, squared_norm, (0.0, 1.0), 2, nodes, weights, 2.0)
    check("O8 mean of u_0 from (0, 1)", mean[0], -142 / 149, 1e-9)


def o9_effective_fraction() -> None:
    """O9: effective fraction of the samples, by integration, for two centers of the samples."""
    nodes, weights = gauss()
    start, best = (1.0, 0.0), (-58 / 149, 12 / 149)
    half = path_integral(p2_step, squared_norm, start, 2, nodes, weights, 1.0)[0]
    full, _, fraction = path_integral(p2_step, squared_norm, start, 2, nodes, weights, 2.0)
    check("O9 centered at zero", fraction, 0.464875890, 5e-10)
    check("O9 ... by the two soft values", math.exp(-(full - half)), fraction, 1e-9)
    _, mean, fraction = path_integral(p2_step, squared_norm, start, 2, nodes, weights, 2.0, best)
    check("O9 centered at the plan", fraction, 8 * math.sqrt(91) / 149, 1e-9)
    check("O9 centered at the plan, printed decimals", fraction, 0.512182122, 5e-10)
    check("O9 the mean does not depend on the center", mean[0], best[0], 1e-9)
    for alpha in (0.5, 1.0, 4.0):
        law = {"nominal": best, "sigma": math.sqrt(alpha / 2)}
        got = path_integral(p2_step, squared_norm, start, 2, nodes, weights, alpha, **law)[2]
        check(f"O9 centered at the plan, same R, temperature {alpha}", got, fraction, 1e-9)


def centered_fraction(n: int) -> float:
    """Effective fraction when the samples are centered at the plan (start state zero)."""
    origin = np.zeros(2)
    return math.exp(-(soft_riccati(n, 2.0, origin) - soft_riccati(n, 1.0, origin)))


def o10_against_lookahead() -> None:
    """O10: the centered fraction against N, its limit per step, the proved bound, and Q = 0."""
    table = {1: 0.831479, 2: 0.512182, 3: 0.279656, 5: 0.0787786, 10: 0.00324817, 20: 5.517e-06}
    nodes, weights = gauss(60)
    for n, want in table.items():
        got = centered_fraction(n)
        check(f"O10 N = {n}", got, want, 6e-10 if n == 20 else 6e-7 if n < 5 else 6e-8)
        y = np.linalg.eigvalsh(condense(A, B, EYE, 0.0, EYE, n)[0])
        by_spectrum = float(np.prod(np.sqrt(1 + 2 * y) / (1 + y)))
        check(f"O10 N = {n}, by the eigenvalues", by_spectrum, got, 1e-11)
        if n <= 3:
            by_quadrature = path_integral(
                p2_step, squared_norm, (0.0, 0.0), n, nodes, weights, 2.0
            )[2]
            check(f"O10 N = {n}, by integration", by_quadrature, got, 1e-7)
    m1, m2 = (
        1 + (B.T @ solve_discrete_are(A, B, scale * EYE, np.eye(1)) @ B)[0, 0] for scale in (1, 2)
    )
    check("O10 limiting factor per step", math.sqrt(m2) / m1, 0.528453712, 5e-10)
    check(
        "O10 ... as a ratio, N = 40",
        centered_fraction(40) / centered_fraction(39),
        0.528453712,
        1e-8,
    )
    low = (B.T @ B)[0, 0] / (1 + np.linalg.norm(A, 2)) ** 2  # y_0 of the proof with q_0 = R = 1
    factor = math.sqrt(1 + 2 * low) / (1 + low)
    check("O10 factor of the proved bound", factor, 0.988033, 5e-7)
    holds = 0
    for n in range(1, 31):
        smallest = np.linalg.eigvalsh(condense(A, B, EYE, 0.0, EYE, n)[0])[0]
        holds += int(smallest >= low and centered_fraction(n) <= factor**n)
    exact("O10 lookaheads up to 30 for which the proved bound holds", holds, 30)
    half, unit, last = np.diag([0.5, 0.0]), np.array([[1.0], [0.0]]), np.diag([1.0, 0.0])
    y = np.linalg.eigvalsh(condense(half, unit, 0 * EYE, 0.0, last, 40)[0])
    got = float(np.prod(np.sqrt(1 + 2 * y) / (1 + y)))
    check("O10 x+ = x/2 + u with Q = 0: fraction at N = 40", got, math.sqrt(33) / 7, 1e-10)
    check("O10 ... printed decimals", got, 0.820652, 5e-7)


# ---------------------------------------------------------------- rows that exercises ask for


def o11_one_step() -> None:
    """O11: P1 with one step, a = b = r = p = 1: the gain, and what saturation does to it."""

    def total(x, u, p):
        return x * x + u * u + p * (x + u) ** 2

    def move(x, p, bound=None):
        slope0 = (total(x, Fr(1), p) - total(x, Fr(-1), p)) / 2
        bend = total(x, Fr(1), p) + total(x, Fr(-1), p) - 2 * total(x, Fr(0), p)
        u = -slope0 / bend
        return u if bound is None else max(-bound, min(bound, u))

    exact("O11 gain K", -move(Fr(1), Fr(1)), Fr(1, 2))
    check("O11 dK/dp", rate(lambda e: -move(Fr(1), 1 + e)), Fr(1, 4), 1e-12)
    x, bound = Fr(4), Fr(1)
    exact("O11 saturated input from x = 4", move(x, Fr(1), bound), Fr(-1))
    exact("O11 its derivative in p", rate(lambda e: move(x, 1 + e, bound)), Fr(0))
    got = rate(lambda e: total(x, move(x, 1 + e, bound), 1 + e))
    exact("O11 dV/dp there", got, Fr(9))


def o12_identity() -> None:
    """O12: the two-value formula for the fraction on x+ = x + sin x + u, u uniform on [-1, 1]."""
    nodes, weights = leggauss(40)
    weights = weights / 2

    def step(x, u):
        return x + np.sin(x) + np.asarray(u)[..., None]

    full, _, fraction = path_integral(step, squared_norm, (0.3,), 3, nodes, weights, 0.5)
    check("O12 fraction by its definition", fraction, 0.169854639, 5e-10)
    values = [
        float(soft_bellman(step, squared_norm, (0.3,), 3, nodes, weights, alpha))
        for alpha in (0.5, 0.25)
    ]
    check("O12 soft value: recursion against integral", values[0], full, 1e-10)
    check(
        "O12 fraction by two soft values", math.exp(-4 * (values[0] - values[1])), fraction, 1e-10
    )


def o13_hypotheses() -> None:
    """O13: four small problems in which one hypothesis is missing."""
    grid = [Fr(k, 100) for k in range(-100, 101)]

    def corner(theta):
        return min(theta * u for u in grid)

    exact("O13 ties: slopes of V on the two sides", (rate(corner, -1), rate(corner, 1)), (1, -1))
    minimizers = tuple(min(grid, key=lambda u, t=t: t * u) for t in (-STEP, STEP))
    exact("O13 no curvature: the minimizer jumps", minimizers, (Fr(1), Fr(-1)))

    def runaway(u, theta):
        return u**2 * (1 - theta * u) ** 2 - theta**2 * abs(u)

    for theta in (Fr(1, 100), Fr(-1, 100)):
        exact(
            f"O13 no compactness: J(1/t, t) at t = {theta}", runaway(1 / theta, theta), -abs(theta)
        )
    jump = tuple(
        min((z for z in grid if g * z <= 0), key=lambda z: (z - 1) ** 2)
        for g in (-STEP, Fr(0), STEP)
    )
    exact("O13 dependent rows: minimizer for g < 0, = 0, > 0", jump, (Fr(1), Fr(1), Fr(0)))


def o14_other_objectives() -> None:
    """O14: a cost that is 0 or 2 with probability 1/2, temperature 1."""

    def soft(costs):
        return -math.log(sum(math.exp(-c) for c in costs) / len(costs))

    check("O14 exponential average of the gamble", soft((0, 2)), 0.566219, 5e-7)
    check("O14 soft value one step earlier, discount 0.9", 0.9 * soft((0, 2)), 0.509597, 5e-7)
    check("O14 path weights with the discounted cost", soft((0, 1.8)), 0.540170, 5e-7)


def o15_smoothing() -> None:
    """O15: derivative of the plan of a log barrier at the switch, against the blending formula."""
    kappa = 0.3

    def free_plan(a, r):
        return np.linalg.solve([[r + 4.5, 1.75], [1.75, r + 1.25]], [-2 * a, -a / 2])

    def saturated_plan(a, r):
        return np.array([-1.0, (1.75 - a / 2) / (r + 1.25)])

    def barrier_plan(a, r):
        lo, hi = 1e-12, 50.0
        h = np.array([[r + 4.5, 1.75], [1.75, r + 1.25]])

        def first_slope(s):
            u0 = s - 1
            u1 = -(a / 2 + 1.75 * u0) / h[1, 1]
            return 2 * (h[0, 0] * u0 + h[0, 1] * u1 + 2 * a) - kappa / s, u1

        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if first_slope(mid)[0] > 0 else (mid, hi)
        return np.array([lo - 1, first_slope(lo)[1]])

    a0, e = 149 / 58, 1e-5
    beta = 2.25 / (149 / 16)
    violation = -free_plan(a0, 1.0)[0] - 1
    weight = (1 + violation / math.sqrt(violation**2 + 2 * kappa * beta)) / 2
    check("O15 weight of the saturated side at the switch", weight, 0.5, 1e-12)

    def d(fn, which):
        up, down = ((a0 + e, 1.0), (a0 - e, 1.0)) if which == "a" else ((a0, 1 + e), (a0, 1 - e))
        return (fn(*up) - fn(*down)) / (2 * e)

    expected = {
        "a": ((-0.194631, -0.070843), (-0.194631, -0.070843)),
        "r": ((0.103335, -0.106518), (0.140245, -0.201034)),
    }
    for which, (true, formula) in expected.items():
        got = d(barrier_plan, which)
        blend = (1 - weight) * d(free_plan, which) + weight * d(saturated_plan, which)
        for i in (0, 1):
            check(f"O15 du_{i}/d{which} of the barrier plan", got[i], true[i], 1e-6)
            check(f"O15 du_{i}/d{which} by the formula", blend[i], formula[i], 1e-6)


# ---------------------------------------------------------------- printed tables of two papers

# arXiv:2612.04799, Table 2: final scores on 11 HumanoidBench tasks with hands (balance_simple,
# crawl, maze, pole, run, sit_hard, sit_simple, slide, stair, stand, walk).
SCORES_LI = {
    "TD-MPC2": "28.45 890.05 197.01 183.21 55.38 468.54 639.18 126.93 63.72 696.81 604.75",
    "TD-M(PC)2": "381.65 709.08 350.09 773.35 830.52 705.07 930.36 906.72 277.22 921.45 942.96",
    "BMPC": "594.70 777.05 309.08 564.71 192.43 477.04 662.49 415.15 295.60 721.35 628.34",
    "BOOM": "542.35 853.01 350.54 871.69 803.42 722.33 905.84 807.12 269.26 919.88 893.02",
}
# arXiv:2601.21306, Table 10: the printed mean, then the 13 tasks that it averages (balance_hard,
# balance_simple, crawl, hurdle, maze, pole, run, sit_hard, sit_simple, slide, stair, stand, walk).
SCORES_CHANG = {
    "TD-MPC2": (216, "66 93 958 44 136 139 65 369 177 104 59 296 308"),
    "TD-M(PC)2": (438, "64 100 958 179 136 821 542 748 177 448 116 296 921"),
    "BMPC": (375, "69 278 717 127 317 499 109 465 502 331 230 620 705"),
    "BOOM": (232, "69 87 717 50 284 184 45 421 727 156 59 397 299"),
}


def o17_printed_averages() -> None:
    """O17: per-task gains and mean scores of three variants, relative to TD-MPC2."""

    def numbers(text: str) -> np.ndarray:
        return np.array([float(entry) for entry in text.split()])

    base = numbers(SCORES_LI["TD-MPC2"])
    gains = {"TD-M(PC)2": 377.7, "BMPC": 281.3, "BOOM": 421.9}
    ratios = {"TD-M(PC)2": 1.95, "BMPC": 1.43, "BOOM": 2.01}
    for name, gain in gains.items():
        scores = numbers(SCORES_LI[name])
        check(
            f"O17 Li et al., {name}: mean gain, percent",
            100 * (scores / base - 1).mean(),
            gain,
            0.05,
        )
        check(
            f"O17 Li et al., {name}: ratio of means",
            scores.mean() / base.mean(),
            ratios[name],
            5e-3,
        )
    printed, rows = SCORES_CHANG["TD-MPC2"]
    mean = numbers(rows).mean()
    check("O17 Chang et al., TD-MPC2: mean of the rows as printed", mean, printed, 0.5)
    wanted = {"TD-M(PC)2": (2.03, 1.96), "BMPC": (1.74, 1.77), "BOOM": (1.07, 1.24)}
    for name, (by_print, by_rows) in wanted.items():
        value, rows = SCORES_CHANG[name]
        check(f"O17 Chang et al., {name}: ratio of printed means", value / printed, by_print, 5e-3)
        check(
            f"O17 Chang et al., {name}: ratio from the rows",
            numbers(rows).mean() / mean,
            by_rows,
            5e-3,
        )


def main() -> None:
    o1_condensed_cost()
    o2_plans_and_values()
    o3_rates()
    o4_switch()
    o5_multipliers()
    o6_adjoint()
    o7_learning()
    o8_soft_solve()
    o9_effective_fraction()
    o10_against_lookahead()
    o11_one_step()
    o12_identity()
    o13_hypotheses()
    o14_other_objectives()
    o15_smoothing()
    o17_printed_averages()
    print("O16 not covered: it needs the libraries jaxopt, cvxpylayers, qpth and qpax")
    print("all other rows of the Week 23 brief reproduced")


if __name__ == "__main__":
    main()
