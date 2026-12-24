"""Numbers on the electives after Week 28 and on the eight additions to Part I.

Run: python references/briefs/oracles/electives.py
Every line recomputes a value from its definition and compares it with the value printed in
references/briefs/electives.md. The script stops with a non-zero exit code at the first mismatch.
Chapter sizes and line counts in that file are estimates, so they are not checked here.
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction as Fr
from functools import cache

import numpy as np
from scipy.linalg import solve_discrete_are, solve_discrete_lyapunov
from scipy.optimize import brentq, linprog, minimize, minimize_scalar, root
from scipy.stats import nct, norm, t

PHI = (1 + math.sqrt(5)) / 2


def check(label: str, computed: float, expected: float, tol: float) -> None:
    """Print one comparison and stop at the first one that fails."""
    ok = abs(computed - expected) <= tol
    print(
        f"{label:<58} {computed:.12g}  expected {expected:.12g}  tol {tol:.0e}  {'ok' if ok else 'MISMATCH'}"
    )
    if not ok:
        raise SystemExit(1)


def check_exact(label: str, computed, expected) -> None:
    """Compare exact values (fractions, integers, tuples of them) and stop at a mismatch."""
    ok = computed == expected
    text = ", ".join(map(str, computed)) if isinstance(computed, tuple) else str(computed)
    print(f"{label:<58} {text}  exact  {'ok' if ok else 'MISMATCH'}")
    if not ok:
        raise SystemExit(1)


def bisect(holds, lo: float, hi: float, steps: int = 60) -> float:
    """Boundary between lo, where holds(lo) is true, and hi, where it is false."""
    for _ in range(steps):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if holds(mid) else (lo, mid)
    return (lo + hi) / 2


# --------------------------------------------------------------------------------------------
# E-A: multi-agent games
# --------------------------------------------------------------------------------------------


def ring_cost(k, a: float, i: int):
    """Cost of player i in the three-player game from x = 1, by simulating the loop."""
    x, total = 1.0, 0.0
    for _ in range(300):
        u = [-gain * x for gain in k]
        total += x * x / 18 + u[i] ** 2 + u[(i + 1) % 3] ** 2 / 4
        x = a * x + sum(u)
    return total


def ring_field_simulated(k, a: float):
    """Gradient play times D^2/2: the own-gain derivatives come from complex steps."""
    d = 1 - (a - sum(k)) ** 2
    out = []
    for i in range(3):
        shifted = [complex(v) for v in k]
        shifted[i] += 1e-30j
        out.append(-ring_cost(shifted, a, i).imag / 1e-30 * d * d / 2)
    return np.array(out)


def ring_field(k, a: float):
    """The same field from the formula -(k_i D - mu s_i) of Theorem A."""
    mu = a - k[0] - k[1] - k[2]
    d = 1 - mu * mu
    return np.array(
        [-(k[i] * d - mu * (1 / 18 + k[i] ** 2 + k[(i + 1) % 3] ** 2 / 4)) for i in range(3)]
    )


def jacobian(f, x, h: float = 1e-5):
    """Central differences of a vector field."""
    x = np.asarray(x, dtype=float)
    return np.array([(f(x + h * e) - f(x - h * e)) / (2 * h) for e in np.eye(len(x))]).T


def transverse_eigenvalue(a: float, field=ring_field) -> complex:
    """The eigenvalue with positive imaginary part at the symmetric equilibrium."""
    k = root(lambda v: ring_field(np.full(3, v[0]), a)[:1], [a / 5], tol=1e-14).x[0]
    values = np.linalg.eigvals(jacobian(lambda v: field(v, a), np.full(3, k)))
    return complex(values[np.argmax(values.imag)])


def a1_equilibrium() -> None:
    """A1: at a = 7/4 the gains are 1/3, the cost is 4/9 and a pair of eigenvalues is imaginary."""
    a, k = 1.75, np.full(3, 1 / 3)
    largest = np.abs(ring_field_simulated(k, a)).max()
    check("A1: own gradients at k = 1/3, a = 7/4", largest, 0.0, 1e-14)
    check("A1: cost of each player from x = 1", ring_cost(k, a, 0), 4 / 9, 1e-14)
    values = np.linalg.eigvals(jacobian(lambda v: ring_field_simulated(v, a), k))
    order = np.argsort(values.real)
    check("A1: real eigenvalue", values[order[0]].real, -91 / 48, 1e-8)
    pair = values[order[1:]]
    check("A1: real part of the pair", float(np.abs(pair.real).max()), 0.0, 1e-8)
    check("A1: imaginary part of the pair", float(pair.imag.max()), math.sqrt(3) / 16, 1e-8)
    up, down = transverse_eigenvalue(a + 1e-3), transverse_eigenvalue(a - 1e-3)
    check("Theorem A(c): crossing speed", (up.real - down.real) / 2e-3, 25 / 91, 1e-5)


def cubic_coefficient(a: float, k) -> complex:
    """Coefficient c of z' = lambda z + c z |z|^2; the field is a cubic polynomial, so the
    second and third derivatives follow from finitely many values without error."""

    def field(h):
        return ring_field(np.asarray(k) + h, a)

    def second(u, v):
        return (field(u + v) - field(u - v) - field(v - u) + field(-u - v)) / 4

    def third(u, v, w):
        signs = itertools.product((1, -1), repeat=3)
        return sum(p * q * r * field(p * u + q * v + r * w) for p, q, r in signs) / 8

    jac = jacobian(lambda v: ring_field(v, a), k)
    values, vectors = np.linalg.eig(jac)
    j = int(np.argmax(values.imag))
    lam, v = values[j], vectors[:, j] / vectors[0, j]
    left = v.conj() / 3  # the Jacobian is circulant, so left and right eigenvectors agree
    mixed = np.linalg.solve(-jac, second(v, v.conj()))
    double = np.linalg.solve(2 * lam * np.eye(3) - jac, second(v, v))
    total = third(v, v, v.conj()) + 2 * second(v, mixed) + second(v.conj(), double)
    return complex(left @ total) / 2


def a2_cycle() -> None:
    """A2: size of the periodic orbit at a = 1.76, by simulation and from the normal form."""
    c = cubic_coefficient(1.75, np.full(3, 1 / 3))
    check("Theorem A(c): real part of the cubic coefficient", c.real, -3555 / 728, 1e-6)
    predicted = 4 * math.sqrt(25 / 91 * 0.01 / -c.real)
    check("A2: peak-to-peak gain from the normal form", predicted, 0.0949, 5e-5)
    a, q, rho, dt = 1.76, 1 / 18, 1 / 4, 0.1

    def field(x, y, z):
        mu = a - x - y - z
        d = 1 - mu * mu
        xx, yy, zz = x * x, y * y, z * z
        return (
            mu * (q + xx + rho * yy) - x * d,
            mu * (q + yy + rho * zz) - y * d,
            mu * (q + zz + rho * xx) - z * d,
        )

    for start in (0.02, 0.2):  # one start inside the orbit and one outside
        k = (1 / 3 + start, 1 / 3, 1 / 3 - start / 2)
        low, high = math.inf, -math.inf
        steps = 60000
        for n in range(steps):
            f1 = field(*k)
            f2 = field(*(v + dt / 2 * f for v, f in zip(k, f1, strict=True)))
            f3 = field(*(v + dt / 2 * f for v, f in zip(k, f2, strict=True)))
            f4 = field(*(v + dt * f for v, f in zip(k, f3, strict=True)))
            k = tuple(
                v + dt / 6 * (p + 2 * r + 2 * s + w)
                for v, p, r, s, w in zip(k, f1, f2, f3, f4, strict=True)
            )
            if n > steps - 2000:
                low, high = min(low, k[0]), max(high, k[0])
        label = f"A2: peak-to-peak gain, simulation from {start}"
        check(label, high - low, 0.0955, 6e-5)
    equal = np.full(3, 0.2)  # a start with equal gains hides the orbit
    for _ in range(4000):
        equal = equal + dt * np.array(field(*equal))
    check("A2: spread of the gains after a start from equal gains", np.ptp(equal), 0.0, 1e-12)
    check("A2: own gradients there", np.abs(ring_field(equal, a)).max(), 0.0, 1e-12)


def a2_unique() -> None:
    """A2: at a = 1.76 a search from 400 starts finds one equilibrium with a stable loop."""
    a, found = 1.76, []
    rng = np.random.default_rng(0)
    for _ in range(400):
        k = rng.uniform(-4, 4, size=3)
        k += (a - rng.uniform(-1, 1) - k.sum()) / 3
        sol = root(lambda v: ring_field(v, a), k, tol=1e-13)
        good = np.abs(ring_field(sol.x, a)).max() < 1e-10 and abs(a - sol.x.sum()) < 1
        if good and not any(np.abs(sol.x - other).max() < 1e-6 for other in found):
            found.append(sol.x)
    check_exact("A2: number of equilibria found at a = 1.76", len(found), 1)


def equilibria_at(beta: float) -> list[np.ndarray]:
    """All gains with beta k_i = 1/18 + k_i^2 + k_(i+1)^2/4, where beta = 1/mu - mu. Each equation
    gives k_i from k_(i+1) up to the sign of a root; going around the ring must return to k_0."""
    start, found = np.linspace(0, beta, 400_001), []
    for signs in itertools.product((1, -1), repeat=3):

        def around(k, signs=signs):
            trail = []
            for sign in signs:
                k = (beta + sign * np.sqrt(beta**2 - 2 / 9 - k * k)) / 2
                trail.append(k)
            return trail

        with np.errstate(invalid="ignore"):
            gap = around(start)[-1] - start
            for j in np.flatnonzero(gap[:-1] * gap[1:] < 0):
                k = brentq(lambda v, f=around: f(v)[-1] - v, start[j], start[j + 1], xtol=1e-13)
                found.append(np.array(around(k)))
    return found


def a2_unequal_gains() -> None:
    """Theorem A(c): equilibria with unequal gains need beta^2 > 845/18, and then a > 10."""
    edge = math.sqrt(845 / 18)
    counts = tuple(len(equilibria_at(edge + shift)) for shift in (-0.002, 0.002))
    check_exact("Theorem A(c): equilibria just below and above the edge", counts, (2, 8))
    for beta in (edge + 0.002, 7.0, 10.0, 1000.0):
        unequal = [k for k in equilibria_at(beta) if np.ptp(k) > 1e-3]
        mu = (math.sqrt(beta * beta + 4) - beta) / 2
        least = min(k.sum() for k in unequal) + mu
        if len(unequal) != 6 or least <= 10:
            raise SystemExit(f"Theorem A(c): unequal gains at beta = {beta} with a = {least}")
        label = f"Theorem A(c): least a, unequal gains, beta = {beta:.4g}"
        print(f"{label:<58} {least:.6g}  expected > 10  ok")
    check("Theorem A(c): least mean gain over beta", (least - mu) / 3 / beta, 20 / 39, 1e-5)


def game_backup(p, a: float):
    """One step of backward induction: every player minimizes against the others' inputs."""
    u = np.linalg.solve(np.eye(3) + np.outer(p, np.ones(3)), -a * p)
    nxt = a + u.sum()
    return np.array(
        [1 / 18 + u[i] ** 2 + u[(i + 1) % 3] ** 2 / 4 + p[i] * nxt**2 for i in range(3)]
    )


def a3_backward_induction() -> None:
    """A3: backward induction in the same game stops converging at a = 1.729704."""

    def contracts(a: float) -> bool:
        p = np.zeros(3)
        for _ in range(400):
            p = game_backup(p, a)
            p = np.full(3, p.mean())
        jac = jacobian(lambda v: game_backup(v, a), p)
        return bool(np.abs(np.linalg.eigvals(jac)).max() < 1)

    check(
        "A3: backward induction converges below a", bisect(contracts, 1.6, 1.9, 40), 1.729704, 5e-7
    )
    for a, want in ((1.71, 0.0), (1.75, 0.1)):
        p = np.array([0.4, 0.5, 0.45])
        for _ in range(6000):
            p = game_backup(p, a)
        if (np.ptp(p) > 0.01) != (want > 0):
            raise SystemExit(f"A3: unexpected limit at a = {a}")
        print(f"{f'A3: spread of the three costs after 6000 steps, a={a}':<58} {np.ptp(p):.3g}  ok")


def zero_sum(j, g):
    """Saddle point of the one-state game at value j: the backup and the chosen pair."""
    stage, go_on = ((0, -g), (g, -g)), ((0, g), (g, g))
    entry = [[stage[r][c] + go_on[r][c] * j for c in (0, 1)] for r in (0, 1)]
    row = min((0, 1), key=lambda r: max(entry[r]))
    col = max((0, 1), key=lambda c: min(entry[0][c], entry[1][c]))
    if not (entry[row][col] == max(entry[row]) == min(entry[0][col], entry[1][col])):
        raise SystemExit("A4: no saddle point in pure strategies")
    return entry[row][col], stage[row][col] / (1 - go_on[row][col])


def a4_zero_sum() -> None:
    """A4: policy iteration cycles in a zero-sum game with one state, value iteration does not."""
    g = Fr(3, 4)
    points = [Fr(n, 8) for n in range(-40, 41)]
    game = tuple(zero_sum(j, g)[0] for j in points)
    operator = tuple(min(max(Fr(0), g * (j - 1)), g * (j + 1)) for j in points)
    check_exact("A4: the operator is the value of the matrix game", game == operator, True)
    values, sweeps = [Fr(2)], [Fr(2)]
    for _ in range(5):
        values.append(zero_sum(values[-1], g)[1])
        sweeps.append(zero_sum(sweeps[-1], g)[0])
    check_exact("A4: policy iteration from 2, discount 3/4", tuple(values[1:]), (-3, 3, -3, 3, -3))
    check_exact("A4: value iteration from 2", tuple(sweeps[1:4]), (Fr(3, 4), 0, 0))
    for g, want in ((Fr(49, 100), True), (Fr(51, 100), False)):
        j = Fr(2)
        for _ in range(50):
            j = zero_sum(j, g)[1]
        check_exact(f"A4: policy iteration reaches 0 at discount {g}", j == 0, want)


def a5_printed_games() -> None:
    """A5: gradient-play eigenvalues of the two games printed in arXiv 1907.03712, eq. (5)."""
    s0 = (np.outer([1, 1], [1, 1]) + np.outer([1, 1.1], [1, 1.1])) / 2
    b = [np.array([[1.0], [1.0]]), np.array([[0.0], [1.0]])]
    q = [np.diag([0.01, 1.0]), np.diag([1.0, 0.147])]
    games = (
        ([[0.588, 0.028], [0.570, 0.056]], (4.9242, 0.0471, 0.0063, 0.0001)),
        ([[0.511, 0.064], [0.533, 0.993]], (5.5551, 0.1285, -0.0081, -0.0081)),
    )
    for number, (a, want) in enumerate(games, start=1):
        a = np.array(a)

        def gradient(x, a=a):
            k = [x[:2][None], x[2:][None]]
            loop = a - b[0] @ k[0] - b[1] @ k[1]
            if np.abs(np.linalg.eigvals(loop)).max() >= 1:
                return np.full(4, 1e3)
            sigma, out = solve_discrete_lyapunov(loop, s0), []
            for i in (0, 1):
                p = solve_discrete_lyapunov(loop.T, q[i] + 0.01 * k[i].T @ k[i])
                out.append((2 * (0.01 * k[i] - b[i].T @ p @ loop) @ sigma).ravel())
            return np.concatenate(out)

        rng = np.random.default_rng(0)
        for _ in range(200):
            sol = root(gradient, rng.normal(size=4), tol=1e-12)
            if sol.success and np.abs(gradient(sol.x)).max() < 1e-9:
                break
        values = np.linalg.eigvals(jacobian(gradient, sol.x, 1e-6))
        for got, expected in zip(sorted(values.real, reverse=True), want, strict=True):
            check(f"A5: printed game {number}, real part of an eigenvalue", got, expected, 6e-5)


def theorem_a_identities() -> None:
    """Theorem A(a) and (b): the potential and the divergence, on 200 random games."""
    rng = np.random.default_rng(1)
    worst_potential = worst_divergence = 0.0
    for trial in range(200):
        n = 2 + trial % 4
        b, q = rng.normal(size=n), rng.uniform(0.1, 2, size=n)
        r = rng.uniform(0.0, 2, size=(n, n)) + 0.1 * np.eye(n)
        k = rng.normal(size=n)
        a = float(b @ k) + rng.uniform(-0.9, 0.9)

        for i in range(n):
            z = k.astype(complex)
            z[i] += 1e-30j
            mu, muz = a - b @ k, a - b @ z
            potential = np.log(q + np.diag(r) * z * z).sum() - np.log(1 - muz**2)
            log_cost = np.log((q[i] + r[i, i] * z[i] * z[i]) / (1 - muz**2))
            worst_potential = max(worst_potential, abs((log_cost - potential).imag / 1e-30))
            field = r[i, i] * z[i] * (1 - muz**2) - b[i] * muz * (q[i] + r[i] @ (z * z))
            claimed = r[i, i] * (1 - mu**2) + b[i] ** 2 * (q[i] + r[i] @ (k * k))
            worst_divergence = max(worst_divergence, abs(field.imag / 1e-30 - claimed))
    check("Theorem A(a): potential, largest error", worst_potential, 0.0, 1e-10)
    check("Theorem A(b): divergence, largest error", worst_divergence, 0.0, 1e-10)


# --------------------------------------------------------------------------------------------
# E-C: hierarchy and time
# --------------------------------------------------------------------------------------------


def option_problem(rng, n: int = 6, g: float = 0.9):
    """Bellman operators of a random problem, without and with one random option."""
    p, r = rng.dirichlet(np.full(n, 0.5), size=(2, n)), rng.normal(size=(2, n))
    choice, stop = rng.integers(2, size=n), rng.uniform(0.1, 1.0, size=n)
    p_option, r_option = p[choice, np.arange(n)], r[choice, np.arange(n)]
    until_stop = np.eye(n) - g * p_option * (1 - stop)

    def primitive(v):
        return (r + g * p @ v).max(axis=0)

    def with_option(v):
        followed = np.linalg.solve(until_stop, r_option + g * p_option @ (stop * v))
        return np.maximum(primitive(v), followed)

    return primitive, with_option


def theorem_c() -> None:
    """Theorem C on 100 random problems with a random option, from below and from above."""
    rng = np.random.default_rng(2)
    worst = largest_gap = 0.0
    for _ in range(100):
        primitive, with_option = option_problem(rng)
        best = np.zeros(6)
        for _ in range(500):
            best = primitive(best)
        worst = max(worst, np.abs(with_option(best) - best).max())
        for sign in (-1, 1):
            v = w = best + sign * rng.uniform(0, 10, size=6)
            for _ in range(15):
                v, w = primitive(v), with_option(w)
                beyond = max((sign * (best - w)).max(), (sign * (best - v)).max())
                worst = max(worst, (v - w).max(), beyond)
                largest_gap = max(largest_gap, (w - v).max())
    if largest_gap < 0.1:
        raise SystemExit("Theorem C: the options never changed an iterate, so the test is empty")
    check("Theorem C: largest violation, 100 random problems", worst, 0.0, 1e-10)


def chain_sweep(v, option: bool):
    """One sweep on the chain: step to the goal or away, and optionally walk to the goal."""
    n, g = len(v), 0.9
    out = []
    for d in range(1, n + 1):
        toward = 1.0 if d == 1 else g * v[d - 2]
        away = g * v[min(d, n - 1)]
        out.append(max(toward, away, g ** (d - 1) if option else -math.inf))
    return out


def c1_c2_chain() -> None:
    """C1, C2: eight states in a row, with and without the option of walking to the goal."""
    best = [0.9 ** (d - 1) for d in range(1, 9)]
    for option, want in ((False, 8), (True, 1)):
        v, sweeps = [0.0] * 8, 0
        while max(abs(x - y) for x, y in zip(v, best, strict=True)) > 1e-14:
            v, sweeps = chain_sweep(v, option), sweeps + 1
        check_exact(f"C1: sweeps from 0, option {option}", sweeps, want)
        v = [10.0] * 8
        for want_error in (8.5217, 7.6217, 6.8117):
            v = chain_sweep(v, option)
            error = max(abs(x - y) for x, y in zip(v, best, strict=True))
            check(f"C2: error from 10, option {option}", error, want_error, 5e-5)


def plan_cost(m: int) -> float:
    """Average cost on P1 with a = 1 and unit noise, with a new optimal plan every m steps."""
    k = 1 / PHI
    mult = 1 - k
    z = m / (1 - mult ** (2 * m))  # second moment of the state when a plan is made
    return sum((1 + k * k) * mult ** (2 * j) * z + j for j in range(m)) / m


def c3_price() -> None:
    """C3: the best number of steps between decisions when each decision has a price."""
    for m in (1, 2, 5):
        check(f"C3: average cost, steps per plan m = {m}", plan_cost(m), PHI + (m - 1) / 2, 1e-12)
    for quarter in range(1, 80):
        price = Fr(quarter, 4)
        totals = {m: Fr(m - 1, 2) + price / m for m in range(1, 40)}
        least = min(totals.values())
        winners = {m for m, value in totals.items() if value == least}
        rule = {m for m in totals if m * (m - 1) <= 2 * price <= m * (m + 1)}
        if winners != rule:
            raise SystemExit(f"C3: the rule fails at price {price}")
    print(f"{'C3: best m for 79 prices agrees with the rule':<58} exact  ok")
    for m in (2, 3):
        check(f"C3: total cost at price 3 with m = {m}", plan_cost(m) + 3 / m, 3.618034, 5e-7)


def c4_wrong_model() -> None:
    """C4: factor on the state per plan of m moves when the plan comes from a wrong model."""
    cases = ((0.5, 3.0, (-2.2033, -1.9038, -1.1899, -0.6656)), (1.0, 2.0, (-0.6180, -1.2361)))
    for a, model, expected in cases:
        p = 1.0
        for _ in range(500):
            p = 1 + model * model * p / (1 + p)
        k = model * p / (1 + p)
        for m, want in enumerate(expected, start=1):
            x = predicted = 1.0
            for _ in range(m):
                u = -k * predicted
                x, predicted = a * x + u, model * predicted + u
            check(f"C4: a = {a}, model {model}, plans of m = {m}", x, want, 5e-5)


# --------------------------------------------------------------------------------------------
# E-D: sim-to-real
# --------------------------------------------------------------------------------------------


def step_cost(k: float, a: float, b: float, r: float = 1.0) -> float:
    """Average cost per step of u = -kx on x+ = ax + bu + w with unit noise and q = 1."""
    mult = a - b * k
    return (1 + r * k * k) / (1 - mult * mult) if abs(mult) < 1 else math.inf


def d1_thresholds() -> None:
    """D1: the width that one gain, the nominal gain and a linear controller tolerate, a = 2."""

    def one_gain(delta: float, a: float) -> bool:
        worst = minimize_scalar(
            lambda k: max(abs(a - (1 - delta) * k), abs(a - (1 + delta) * k)),
            bounds=(0, 3 * a),
            method="bounded",
            options={"xatol": 1e-13},
        )
        return worst.fun < 1

    circle = np.exp(1j * np.linspace(0, math.pi, 2001))
    for a in (1.2, 2.0, 3.0):  # D1 has a = 2; the others test the general limit 1/a
        edge = bisect(lambda delta, a=a: one_gain(delta, a), 0.1, 0.9)
        check(f"D1, Theorem D(a): one gain works below delta, a = {a}", edge, 1 / a, 1e-6)
        gains = np.linspace(a - 0.99, a + 0.99, 199)
        norms = [np.abs(k / (circle - a + k)).max() for k in gains]
        check(f"Small gain: gain with the least norm, a = {a}", gains[np.argmin(norms)], a, 1e-9)
        check(f"Small gain: that norm, so the limit is 1/a, a = {a}", min(norms), a, 1e-9)

    def nominal(delta: float) -> bool:
        return max(abs(2 - (1 - delta) * PHI), abs(2 - (1 + delta) * PHI)) < 1

    check("D1: the nominal gain works below delta", bisect(nominal, 0.1, 0.9), 0.381966, 5e-7)
    # Every linear controller gives x_N = p(b) x_0 with deg p <= N and p(0) = 2^N. The linear
    # program below finds the p with the smallest maximum over the interval of b.
    for delta, bounds in ((0.8, (1.6, 1.882353, 1.969231)), (0.6, (1.2, 0.878049, 0.591781))):
        for n, want in enumerate(bounds, start=1):
            check(
                f"D1: least worst case after {n} steps, delta = {delta}",
                least_worst_case(2.0, delta, n),
                want,
                1e-4,
            )
    check("D1: radius of the memory controller at delta = 4/5", memory_radius(0.8), 1.0, 1e-6)
    for a in (1.2, 3.0):  # the general limit 2a/(1 + a^2)
        radius = memory_radius(2 * a / (1 + a * a), a)
        check(f"Theorem D(b): radius at the limit, a = {a}", radius, 1.0, 1e-6)


def least_worst_case(a: float, delta: float, n: int) -> float:
    """min over polynomials p with p(0) = a^n, degree n, of max |p| on [1 - delta, 1 + delta]."""
    grid = np.cos(np.linspace(0, math.pi, 601))
    basis = np.polynomial.chebyshev.chebvander(grid, n)
    at_zero = np.polynomial.chebyshev.chebvander(np.array([-1 / delta]), n)
    ones = np.ones((len(grid), 1))
    solution = linprog(
        c=[0.0] * (n + 1) + [1.0],
        A_ub=np.block([[basis, -ones], [-basis, -ones]]),
        b_ub=np.zeros(2 * len(grid)),
        A_eq=np.hstack([at_zero, [[0.0]]]),
        b_eq=[a**n],
        bounds=[(None, None)] * (n + 2),
        method="highs",
    )
    return float(solution.fun)


def memory_radius(delta: float, a: float = 2.0) -> float:
    """Largest spectral radius over b of u_t = -k x_t + c u_(t-1) with the gains of Theorem D."""
    s = delta / (1 + math.sqrt(1 - delta * delta))
    k, c = a * (1 + s * s), a * s * s
    radii = [
        np.abs(np.linalg.eigvals([[a - b * k, b * c], [-k, c]])).max()
        for b in np.linspace(1 - delta, 1 + delta, 81)
    ]
    if max(radii) - min(radii) > 1e-6:
        raise SystemExit("D: the radius is not the same on the whole interval")
    return float(max(radii))


def d1_memory_gains() -> None:
    """Theorem D(b) at a = 2, delta = 3/5: gains 20/9 and 2/9, multiplier 2/3 for every plant."""
    s = Fr(3, 5) / (1 + Fr(4, 5))
    check_exact("Theorem D(b): s, k, c at delta = 3/5", (s, 2 * (1 + s * s), 2 * s * s), D_GAINS)
    check("Theorem D(b): spectral radius at delta = 3/5", memory_radius(0.6), 2 / 3, 1e-6)
    weak, strong = Fr(1, 10), Fr(19, 10)  # delta = 9/10, beyond the limit 4/5 for the interval
    after = tuple((2 - b * 2 / weak) * (2 - b * 2 / strong) for b in (weak, strong))
    check_exact("Theorem D(b): two end plants, their gains in turn", after, (0, 0))


D_GAINS = (Fr(1, 3), Fr(20, 9), Fr(2, 9))


def d2_wide() -> None:
    """D2: delta = 0.49, average cost per step of one gain, one remembered input, a known plant."""
    plants = (0.51, 1.49)
    single = minimize_scalar(
        lambda k: sum(step_cost(k, 2, b) for b in plants) / 2,
        bounds=(1 / 0.51 + 1e-9, 3 / 1.49 - 1e-9),
        method="bounded",
        options={"xatol": 1e-13},
    )
    check("D2: one gain", single.fun, 117.67, 5e-3)

    def with_memory(gains) -> float:
        k, c = gains
        total = 0.0
        for b in plants:
            loop = np.array([[2 - b * k, b * c], [-k, c]])  # state (x_t, u_(t-1))
            if np.abs(np.linalg.eigvals(loop)).max() >= 0.99999:
                return 1e6
            cov = solve_discrete_lyapunov(loop, np.diag([1.0, 0.0]))
            total += cov[0, 0] + cov[1, 1]
        return total / 2

    s = 0.49 / (1 + math.sqrt(1 - 0.49**2))
    start = [2 * (1 + s * s), 2 * s * s]
    fit = minimize(
        with_memory, start, method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-10}
    )
    check("D2: one gain and one remembered input", fit.fun, 14.008, 5e-4)
    known = 0.0
    for b in plants:
        known += minimize_scalar(
            lambda k, b=b: step_cost(k, 2, b), bounds=(1 / b + 1e-9, 3 / b - 1e-9), method="bounded"
        ).fun
    check("D2: plant known", known / 2, 7.681, 5e-4)


def d3_hidden_instability() -> None:
    """D3: a discount of 0.95 hides that the tuned gain is unstable on both plants, delta = 0.51."""

    def training_cost(k: float) -> float:
        total = 0.0
        for b in (0.49, 1.51):
            ratio = 0.95 * (2 - b * k) ** 2
            total += (1 + k * k) / (1 - ratio) if ratio < 1 else math.inf
        return total / 2

    top = 1 / math.sqrt(0.95)
    fit = minimize_scalar(
        training_cost,
        bounds=((2 - top) / 0.49 + 1e-9, (2 + top) / 1.51 - 1e-9),
        method="bounded",
        options={"xatol": 1e-13},
    )
    check("D3: discounted training cost", fit.fun, 399.68, 5e-3)
    check("D3: multiplier on the weak plant", 2 - 0.49 * fit.x, 1.0209, 6e-5)
    check("D3: multiplier on the strong plant", 2 - 1.51 * fit.x, -1.0171, 6e-5)


def lqr_gain(a, b, r):
    """Gain of the scalar problem with q = 1, from the positive root of the Riccati equation."""
    half = (b * b + a * a * r - r) / 2
    p = (half + np.sqrt(half * half + b * b * r)) / (b * b)
    return a * b * p / (r + b * b * p)


def tuned_gain(lo: float, hi: float, loop, r: float) -> float:
    """Gain with the least average cost when loop(k) runs uniformly between two multipliers."""

    def average(k: float) -> float:
        first, last = loop(k)
        width = last - first
        return (1 + r * k * k) * (math.atanh(last) - math.atanh(first)) / width

    return float(minimize_scalar(average, bounds=(lo, hi), method="bounded").x)


ESTIMATES = norm.ppf((np.arange(4001) + 0.5) / 4001)  # 4001 equally likely standard errors


def d4_unknown_input_gain() -> None:
    """D4: a = 2, true b = 1, r = 1, standard error 1/sqrt(40): estimate or 95 percent interval."""
    error = 1 / math.sqrt(40)
    best = step_cost(PHI, 2, 1)
    identify, randomize = [], []
    for estimate in 1 + error * ESTIMATES:
        identify.append(step_cost(float(lqr_gain(2, estimate, 1)), 2, 1) - best)
        low, high = estimate - 1.96 * error, estimate + 1.96 * error
        left, right = 1 / low + 1e-9, 3 / high - 1e-9
        if left < right:
            k = tuned_gain(left, right, lambda k, b0=low, b1=high: (b0 * k - 2, b1 * k - 2), 1.0)
            randomize.append(step_cost(k, 2, 1) - best)
    check("D4: median extra cost, estimate", float(np.median(identify)), 0.151, 6e-4)
    check("D4: median extra cost, interval", float(np.median(randomize)), 0.246, 6e-4)
    check("D4: share of intervals without a gain", 1 - len(randomize) / 4001, 0.008, 5e-4)


def d5_unknown_pole() -> None:
    """D5: true a = 1.05, b = 1, r = 1000, standard error 1/sqrt(200): the same comparison."""
    error = 1 / math.sqrt(200)
    best = step_cost(float(lqr_gain(1.05, 1, 1000)), 1.05, 1, 1000)
    identify, randomize = [], []
    for estimate in 1.05 + error * ESTIMATES:
        gain = float(lqr_gain(estimate, 1, 1000))
        identify.append(step_cost(gain, 1.05, 1, 1000) - best)
        low, high = estimate - 1.96 * error, estimate + 1.96 * error
        k = tuned_gain(
            high - 1 + 1e-9, low + 1 - 1e-9, lambda k, a0=low, a1=high: (a0 - k, a1 - k), 1000.0
        )
        randomize.append(step_cost(k, 1.05, 1, 1000) - best)
    for name, costs, unstable, median in (
        ("estimate", identify, 0.313, 61.1),
        ("interval", randomize, 0.018, 61.7),
    ):
        share = float(np.mean(np.isinf(costs)))
        check(f"D5: probability of an unstable loop, {name}", share, unstable, 6e-4)
        check(f"D5: median extra cost, {name}", float(np.median(costs)), median, 0.05)


# --------------------------------------------------------------------------------------------
# Choosing the next measurement
# --------------------------------------------------------------------------------------------


def mean(successes: int, failures: int) -> Fr:
    """Posterior mean of one arm under a uniform prior."""
    return Fr(successes + 1, successes + failures + 2)


def after(state, arm: int, success: bool):
    """Counts (s1, f1, s2, f2) after one more pull."""
    new = list(state)
    new[2 * arm + (0 if success else 1)] += 1
    return tuple(new)


@cache
def best_arm(state, left: int) -> Fr:
    """Expected posterior mean of the arm chosen after `left` more pulls, chosen optimally."""
    means = mean(*state[:2]), mean(*state[2:])
    if left == 0:
        return max(means)
    return max(
        m * best_arm(after(state, arm, True), left - 1)
        + (1 - m) * best_arm(after(state, arm, False), left - 1)
        for arm, m in enumerate(means)
    )


def measurement() -> None:
    """M1, M2: value of the arm chosen after n pulls, and the gain of one more pull."""
    fresh = (0, 0, 0, 0)
    want = (Fr(1, 2), Fr(7, 12), Fr(7, 12), Fr(11, 18), Fr(37, 60), Fr(5, 8), Fr(113, 180))
    got = tuple(best_arm(fresh, n) for n in range(7))
    check_exact("M1: value after 0 to 6 measurements", got, want)
    for name, state in (("success", (1, 0, 0, 0)), ("failure", (0, 1, 0, 0))):
        gains = tuple(best_arm(state, n) - best_arm(state, 0) for n in (1, 2))
        check_exact(f"M2: gain of one and of two more pulls after a {name}", gains, (0, Fr(1, 36)))


@cache
def collected(state, left: int, rule: str) -> Fr:
    """Expected number of successes in the pulls that are left, under a rule."""
    if left == 0:
        return Fr(0)
    means = mean(*state[:2]), mean(*state[2:])
    values = [
        m * (1 + collected(after(state, arm, True), left - 1, rule))
        + (1 - m) * collected(after(state, arm, False), left - 1, rule)
        for arm, m in enumerate(means)
    ]
    if rule == "optimal":
        return max(values)
    ties = [arm for arm in (0, 1) if means[arm] == max(means)]
    if rule == "fewest pulls":
        pulls = sum(state[:2]), sum(state[2:])
        ties = [arm for arm in ties if pulls[arm] == min(pulls[i] for i in ties)]
    return sum(values[arm] for arm in ties) / len(ties)


def m3_greedy() -> None:
    """M3: what the greedy rule loses when the successes themselves are the goal."""
    fresh = (0, 0, 0, 0)

    def loss(pulls: int, rule: str) -> Fr:
        return collected(fresh, pulls, "optimal") - collected(fresh, pulls, rule)

    first = next(n for n in range(1, 12) if loss(n, "random ties") > 0)
    check_exact("M3: first loss, random ties", (first, loss(first, "random ties")), (4, Fr(1, 360)))
    first = next(n for n in range(1, 12) if loss(n, "fewest pulls") > 0)
    check_exact("M3: first loss, fewest pulls", (first, loss(first, "fewest pulls")), M3_FEWEST)


M3_FEWEST = (9, Fr(1, 1260))


# --------------------------------------------------------------------------------------------
# KL control
# --------------------------------------------------------------------------------------------


def penalized_optimum(reward, reference):
    """max over distributions of E[reward] - KL(distribution | reference), and its maximizer."""
    reward, reference = np.asarray(reward, float), np.asarray(reference, float)

    def loss(theta):
        weights = np.exp(theta - theta.max())
        weights /= weights.sum()
        return float(weights @ np.log(weights / reference) - weights @ reward)

    fit = minimize(loss, np.zeros(len(reward)), method="BFGS", options={"gtol": 1e-9})
    weights = np.exp(fit.x - fit.x.max())
    return -fit.fun, weights / weights.sum()


def k1_two_backups() -> None:
    """K1: one decision and one random step, with the action or with the outcome also tilted."""
    outcome = np.array([[0.5, 0.5], [0.9, 0.1]])  # row: action; column: next state
    reward, value, half = np.array([1.0, 0.0]), np.array([0.0, 3.0]), np.array([0.5, 0.5])
    policy_only, policy = penalized_optimum(reward + outcome @ value, half)
    check("K1: only the action is chosen", policy_only, 1.911936, 5e-7)
    check("K1: probability of the first action", policy[0], 0.900250, 2e-6)
    pairs, _ = penalized_optimum(
        (reward[:, None] + value).ravel(), (half[:, None] * outcome).ravel()
    )
    check("K1: the outcome is chosen too", pairs, 2.758958, 5e-7)
    first = math.log((math.exp(5 / 2) + math.exp(3 / 10)) / 2)
    second = math.log((math.e * (1 + math.exp(3)) / 2 + (9 + math.exp(3)) / 10) / 2)
    check("K1: the closed form of the first value", first, policy_only, 1e-9)
    check("K1: the closed form of the second value", second, pairs, 1e-9)


def k2_start() -> None:
    """K2: tilting transitions but not the start misses the tilted law of the final state."""
    step, reward = np.array([[0.9, 0.1], [0.1, 0.9]]), np.array([0.0, 1.0])
    paths = 0.5 * step * np.exp(reward)
    check("K2: final state 1 under the tilted law", paths[:, 1].sum() / paths.sum(), 0.731059, 5e-7)
    controlled = step * np.exp(reward)
    controlled /= controlled.sum(axis=1, keepdims=True)
    reached = 0.5 * controlled[:, 1].sum()
    check("K2: final state 1 with a fixed start", float(reached), 0.596350, 5e-7)


# --------------------------------------------------------------------------------------------
# Additions to Part I
# --------------------------------------------------------------------------------------------


def i1_natural_gradient() -> None:
    """I1: one natural-gradient step on the two-state problem P4 from the uniform policy."""
    g = 0.9
    nxt = np.array([[0, 1], [1, 0]])  # states A, B; actions stay, switch
    reward = np.array([[0.0, 0.0], [1.0, 0.0]])
    start = np.array([0.5, 0.5])

    def softmax(theta):
        weights = np.exp(theta)
        return weights / weights.sum(axis=1, keepdims=True)

    def transition(pi):
        p = np.zeros((2, 2), dtype=pi.dtype)
        for s, a in itertools.product((0, 1), (0, 1)):
            p[s, nxt[s, a]] += pi[s, a]
        return p

    def value(theta):
        pi = softmax(theta)
        return np.linalg.solve(np.eye(2) - g * transition(pi), (pi * reward).sum(axis=1))

    theta = np.zeros((2, 2))
    check("I1: value of A under the uniform policy", value(theta)[0], 9 / 4, 1e-12)
    best = np.zeros(2)
    for _ in range(600):
        best = (reward + g * best[nxt]).max(axis=1)
    check("I1: optimal value of A", best[0], 9.0, 1e-12)
    grad = np.zeros(4)
    for j in range(4):
        shifted = theta.astype(complex).ravel()
        shifted[j] += 1e-30j
        grad[j] = (start @ value(shifted.reshape(2, 2))).imag / 1e-30
    pi = softmax(theta)
    visits = (1 - g) * np.linalg.solve(np.eye(2) - g * transition(pi).T, start)
    fisher = np.zeros((4, 4))
    for s, a in itertools.product((0, 1), (0, 1)):
        score = np.zeros((2, 2))
        score[s] = -pi[s]
        score[s, a] += 1
        fisher += visits[s] * pi[s, a] * np.outer(score.ravel(), score.ravel())
    direction = (np.linalg.pinv(fisher) @ grad).reshape(2, 2)
    for eta, want in ((0.01, 2.5238), (0.1, 5.4249), (1.0, 8.9900)):
        new = value(theta + eta * direction)[0]
        check(f"I1: value of A after one step, eta = {eta}", new, want, 5e-5)


def exact_cost(k):
    """Exact cost matrix of u = -kx on P2, from the linear Lyapunov equation in fractions."""
    a, b = ((Fr(1), Fr(1)), (Fr(0), Fr(1))), (Fr(1, 2), Fr(1))
    loop = [[a[i][j] - b[i] * k[j] for j in (0, 1)] for i in (0, 1)]
    pairs = [(0, 0), (0, 1), (1, 1)]
    rows = []
    for i, j in pairs:
        row = [Fr(0)] * 3
        for p, q in itertools.product((0, 1), (0, 1)):
            row[pairs.index((min(p, q), max(p, q)))] -= loop[p][i] * loop[q][j]
        row[pairs.index((i, j))] += 1
        rows.append(row + [(1 if i == j else 0) + k[i] * k[j]])
    for i in range(3):  # Gauss-Jordan elimination
        pivot = next(r for r in range(i, 3) if rows[r][i] != 0)
        rows[i], rows[pivot] = rows[pivot], rows[i]
        rows[i] = [v / rows[i][i] for v in rows[i]]
        for r in range(3):
            if r != i:
                rows[r] = [x - rows[r][i] * y for x, y in zip(rows[r], rows[i], strict=True)]
    p11, p12, p22 = (row[3] for row in rows)
    p = ((p11, p12), (p12, p22))
    bp = [b[0] * p[0][j] + b[1] * p[1][j] for j in (0, 1)]
    weight = 1 + bp[0] * b[0] + bp[1] * b[1]
    greedy = tuple(sum(bp[i] * a[i][j] for i in (0, 1)) / weight for j in (0, 1))
    return p, greedy


def i2_policy_gradient() -> None:
    """I2: a preconditioned gradient step on P2 with step 1/2 and with step 1."""
    a, b = np.array([[1.0, 1.0], [0.0, 1.0]]), np.array([[0.5], [1.0]])

    def cost(k):
        loop = a - b @ k[None]
        return float(np.trace(solve_discrete_lyapunov(loop.T, np.eye(2) + np.outer(k, k))))

    k0 = np.array([0.5, 1.0])
    grad = np.array([(cost(k0 + e) - cost(k0 - e)) / 2e-5 for e in 1e-5 * np.eye(2)])
    loop = a - b @ k0[None]
    p = solve_discrete_lyapunov(loop.T, np.eye(2) + np.outer(k0, k0))
    direction = grad @ np.linalg.inv(solve_discrete_lyapunov(loop, np.eye(2)))
    direction /= 1 + (b.T @ p @ b).item()
    start, (matrix, greedy) = (Fr(1, 2), Fr(1)), exact_cost((Fr(1, 2), Fr(1)))
    check_exact("I2: cost of K = (1/2, 1)", matrix[0][0] + matrix[1][1], Fr(241, 48))
    for eta, want_gain, want_cost in (
        (Fr(1, 2), (Fr(7, 16), Fr(33, 32)), Fr(223635, 45136)),
        (Fr(1), (Fr(3, 8), Fr(17, 16)), Fr(241, 48)),
    ):
        exact = tuple(x - 2 * eta * (x - y) for x, y in zip(start, greedy, strict=True))
        check_exact(f"I2: gain after a step with eta = {eta}", exact, want_gain)
        numeric = k0 - float(eta) * direction
        gap = max(abs(x - float(y)) for x, y in zip(numeric, want_gain, strict=True))
        check(f"I2: the same step from a numerical gradient, eta = {eta}", gap, 0.0, 1e-8)
        new = exact_cost(exact)[0]
        check_exact(f"I2: its cost, eta = {eta}", new[0][0] + new[1][1], want_cost)
        if eta == 1:
            check_exact("I2: the same cost matrix as before the step", new, matrix)
    optimum = float(np.trace(solve_discrete_are(a, b, np.eye(2), np.eye(1))))
    check("I2: optimal cost", optimum, 4.9546, 5e-5)


def i3_ridge() -> None:
    """I3: ridge term that makes the averaged TD update stable, on Baird's counterexample."""
    features = np.zeros((7, 8))
    features[range(6), range(6)] = 2
    features[:6, 7] = 1
    features[6, 6], features[6, 7] = 1, 2
    g = 0.99
    bound = g * g * (features**2).sum(axis=1).max() / 4
    check("I3: ridge that is enough for every distribution", bound, 1.2251, 5e-5)
    matrix = features.T @ (features - g * features[6]) / 7
    needed = bisect(
        lambda eta: np.linalg.eigvals(matrix + eta * np.eye(8)).real.min() < 0, 0.0, 2.0
    )
    check("I3: ridge that Baird's example needs", needed, 0.2393, 5e-5)
    rng = np.random.default_rng(3)
    lowest = math.inf
    for _ in range(500):
        n, dim = int(rng.integers(2, 9)), int(rng.integers(1, 6))
        phi = rng.normal(size=(n, dim))
        joint = rng.dirichlet(np.full(n * n, 0.05)).reshape(n, n)  # any law of (s, s')
        size = (phi**2).sum(axis=1).max()
        a_mu = phi.T @ np.diag(joint.sum(axis=1)) @ phi - g * phi.T @ joint @ phi
        shifted = a_mu + g * g * size / 4 * np.eye(dim)
        lowest = min(lowest, np.linalg.eigvalsh((shifted + shifted.T) / 2).min())
    check("I3: smallest eigenvalue at the bound, if negative", min(lowest, 0.0), 0.0, 1e-12)


def i4_seeds() -> None:
    """I4: seeds per arm for a difference of one standard deviation, and three-seed error bars."""

    def power(n: int) -> float:
        cut = t.ppf(0.975, 2 * n - 2)
        shift = math.sqrt(n / 2)
        return float(nct.sf(cut, 2 * n - 2, shift) + nct.cdf(-cut, 2 * n - 2, shift))

    enough = next(n for n in range(2, 99) if power(n) >= 0.8)
    check_exact("I4: seeds per arm for 80 percent power", enough, 17)
    check("I4: power with 20 seeds per arm", power(20), 0.87, 5e-3)
    check("I4: coverage of mean +- one standard error, 3 seeds", 1 - 2 * t.sf(1, 2), 0.577, 5e-4)


def main() -> None:
    a1_equilibrium()
    a2_cycle()
    a2_unique()
    a2_unequal_gains()
    a3_backward_induction()
    a4_zero_sum()
    a5_printed_games()
    theorem_a_identities()
    theorem_c()
    c1_c2_chain()
    c3_price()
    c4_wrong_model()
    d1_thresholds()
    d1_memory_gains()
    d2_wide()
    d3_hidden_instability()
    d4_unknown_input_gain()
    d5_unknown_pole()
    measurement()
    m3_greedy()
    k1_two_backups()
    k2_start()
    i1_natural_gradient()
    i2_policy_gradient()
    i3_ridge()
    i4_seeds()
    print("all elective oracles reproduced")


if __name__ == "__main__":
    main()
