"""Numbers of the Week 18 brief: the priced linear-quadratic game and the single feedback loop.

Run: python references/briefs/oracles/w18_robust_control.py
Every row O1 to O18 of the table in references/briefs/w18_robust_control.md is recomputed from its
definition and compared with the printed value; the script stops with a non-zero exit code at the
first mismatch. The plant is x+ = Ax + Bu + Ew with stage cost x'Qx + u'Ru, the output is
z = (Q^(1/2) x, R^(1/2) u), and g2 is the squared level.
"""

from __future__ import annotations

import math
import warnings
from fractions import Fraction as Fr
from functools import cache

import numpy as np
from scipy.linalg import LinAlgWarning, expm, solve_discrete_are, solve_discrete_lyapunov
from scipy.optimize import minimize, minimize_scalar

PHI = (1 + math.sqrt(5)) / 2
ONE = np.eye(1)
A2 = np.array([[1.0, 1.0], [0.0, 1.0]])
B2 = np.array([[0.5], [1.0]])
FULL = (A2, B2, np.eye(2), np.eye(2), ONE)  # plant P2, disturbance in both states
MATCHED = (A2, B2, B2, np.eye(2), ONE)  # plant P2, disturbance through the input
UNIT = (Fr(1), Fr(1), Fr(1), Fr(1), Fr(1))  # scalar plants as (a, b, e, q, r)
FOLD = (Fr(1, 2), Fr(1), Fr(1), Fr(1), Fr(8))


def check(label: str, computed: float, expected: float, tol: float) -> None:
    """Print one comparison and stop at the first one that fails."""
    ok = abs(computed - expected) <= tol
    print(
        f"{label:<68} {computed:.12g}  expected {expected:.12g}  tol {tol:.0e}"
        f"  {'ok' if ok else 'MISMATCH'}"
    )
    if not ok:
        raise SystemExit(1)


def exact(label: str, computed, expected) -> None:
    """The same for exact values; tuples of fractions are printed as such."""
    ok = computed == expected
    shown = ", ".join(map(str, computed)) if isinstance(computed, tuple) else computed
    print(f"{label:<68} {shown}  exact  {'ok' if ok else f'MISMATCH, expected {expected}'}")
    if not ok:
        raise SystemExit(1)


def holds(label: str, statement: bool, worst: float) -> None:
    """A property tested on many cases; worst is the value of the case closest to failing."""
    print(f"{label:<68} closest case {worst:.6g}  {'ok' if statement else 'MISMATCH'}")
    if not statement:
        raise SystemExit(1)


# --- the game: one stage, value iteration, doubling -------------------------------------------


def stage(p, plant, g2):
    """Scalar stage from x = 1: value and moves (u, w), from the two stationarity equations."""
    a, b, e, q, r = plant
    m11, m12, m22 = r + b * p * b, b * p * e, e * p * e - g2
    det = m11 * m22 - m12 * m12
    u = (-b * p * a * m22 + m12 * e * p * a) / det
    w = (-m11 * e * p * a + m12 * b * p * a) / det
    after = a + b * u + e * w
    return q + r * u * u - g2 * w * w + p * after * after, u, w


def first_inadmissible(plant, g2, cap: int = 2000):
    """Index of the first iterate from zero with g2 - e^2 P <= 0."""
    p = Fr(0)
    for j in range(cap):
        if g2 - plant[2] ** 2 * p <= 0:
            return j
        p = stage(p, plant, g2)[0]
    return None


def matrices(plant):
    """A scalar plant as a tuple of 1 x 1 matrices."""
    return tuple(np.array([[float(entry)]]) for entry in plant)


def backup(p, plant, g2):
    """Matrix stage: next cost matrix, gain K of u = -Kx, and gain of the worst disturbance."""
    a, b, e, q, r = plant
    both = np.hstack([b, e])
    m = b.shape[1]
    weight = np.zeros((both.shape[1], both.shape[1]))
    weight[:m, :m], weight[m:, m:] = r, -g2 * np.eye(e.shape[1])
    cross = both.T @ p @ a
    moves = np.linalg.solve(weight + both.T @ p @ both, cross)
    new = q + a.T @ p @ a - cross.T @ moves
    return (new + new.T) / 2, moves[:m], -moves[m:]


def margin(p, plant, g2) -> float:
    """Smallest eigenvalue of g2 I - E'PE."""
    e = plant[2]
    return float(np.linalg.eigvalsh(g2 * np.eye(e.shape[1]) - e.T @ p @ e)[0])


def value_iteration(plant, g2, steps: int = 400):
    """Cost matrix, gain and worst disturbance after many backups from zero."""
    p = np.zeros_like(plant[0])
    for _ in range(steps):
        if margin(p, plant, g2) <= 0:
            raise ValueError("inadmissible iterate")
        p, k, kw = backup(p, plant, g2)
    return p, k, kw


def coupling(plant, g2):
    """The matrix G = B R^-1 B' - E E' / g2."""
    _, b, e, _, r = plant
    return b @ np.linalg.solve(r, b.T) - e @ e.T / g2


def doubled_iterates(plant, g2, count: int):
    """Iterates number 1, 2, 4, 8, ... of value iteration, by the doubling recursion."""
    a_k, g_k, h_k = plant[0], coupling(plant, g2), plant[3]
    n = len(a_k)
    yield h_k
    for _ in range(count):
        z = np.linalg.solve(np.eye(n) + g_k @ h_k, np.hstack([a_k, g_k @ a_k.T]))
        h_k, g_k, a_k = h_k + a_k.T @ h_k @ z[:, :n], g_k + a_k @ z[:, n:], a_k @ z[:, :n]
        h_k, g_k = (h_k + h_k.T) / 2, (g_k + g_k.T) / 2
        yield h_k


# --- the amplification over frequency, and its maximum ----------------------------------------


def root(weight):
    """Symmetric square root of a positive semidefinite matrix."""
    values, vectors = np.linalg.eigh(weight)
    return vectors @ np.diag(np.sqrt(np.clip(values, 0, None))) @ vectors.T


def response(theta, k, plant):
    """Transfer matrices from w to z of the loop u = -Kx at the frequencies theta."""
    a, b, e, q, r = plant
    out = np.vstack([root(q), -root(r) @ k])
    pencil = np.exp(1j * theta)[:, None, None] * np.eye(len(a)) - (a - b @ k)
    return out @ np.linalg.solve(pencil, np.broadcast_to(e.astype(complex), (len(theta), *e.shape)))


def amplification(theta, k, plant):
    """Largest singular value of these transfer matrices, frequency by frequency."""
    return np.linalg.svd(response(theta, k, plant), compute_uv=False)[:, 0]


def peak(curve, lo: float, hi: float, points: int = 257, zooms: int = 6):
    """Maximum of a function on [lo, hi] and its place: a grid, then zooms around the best point."""
    best, place = -math.inf, lo
    for _ in range(zooms):
        grid = np.linspace(lo, hi, points)
        values = curve(grid)
        i = int(np.argmax(values))
        if values[i] > best:
            best, place = float(values[i]), float(grid[i])
        lo, hi, points = grid[max(i - 1, 0)], grid[min(i + 1, points - 1)], 33
    return best, place


def radius(matrix) -> float:
    """Spectral radius."""
    return float(max(abs(np.linalg.eigvals(np.asarray(matrix)))))


def norm(k, plant) -> float:
    """H-infinity norm of the loop u = -Kx from w to z, infinite if the loop is not stable."""
    if radius(plant[0] - plant[1] @ k) >= 1:
        return math.inf
    return peak(lambda t: amplification(t, k, plant), 0.0, math.pi)[0]


# --- the smallest level ------------------------------------------------------------------------


def decide(plant, g2, cap: int = 60, eps: float = 1e-12):
    """'feasible' with a gain, 'infeasible' with an iterate, or 'undecided', for one level.

    Feasible: a stabilizing gain whose norm, computed by a sweep, is at most the level.
    Infeasible: an iterate from zero that is inadmissible or that is not above the one before it.
    """
    a, b, _, _, r = plant
    before = np.zeros_like(a)
    for step, h in enumerate(doubled_iterates(plant, g2, cap)):
        size = np.linalg.norm(h)
        if margin(h, plant, g2) < -eps * g2 or np.linalg.eigvalsh(h - before)[0] < -eps * size:
            return "infeasible", step, h
        if np.linalg.norm(h - before) <= 1e-15 * size:
            worst_loop = np.linalg.solve(np.eye(len(a)) + coupling(plant, g2) @ h, a)
            k = np.linalg.solve(r, b.T @ h @ worst_loop)
            return ("feasible" if norm(k, plant) ** 2 <= g2 * (1 + eps) else "undecided"), step, k
        before = h
    return "undecided", cap, None


def smallest_level(plant, width: float = 1e-11):
    """Bracket of the smallest squared level, starting from 0 and the squared norm of LQR.

    It stops early at a level that it cannot decide.
    """
    a, b, _, q, r = plant
    p = solve_discrete_are(a, b, q, r)
    lo, hi = 0.0, norm(np.linalg.solve(r + b.T @ p @ b, b.T @ p @ a), plant) ** 2
    while hi - lo > width * hi:
        mid = (lo + hi) / 2
        verdict, _, found = decide(plant, mid)
        if verdict == "undecided":
            break
        lo, hi = (lo, min(mid, norm(found, plant) ** 2)) if verdict == "feasible" else (mid, hi)
    return lo, hi


def least_norm(plant, start):
    """The smallest norm over all gains by direct search, without any Riccati equation."""
    x = np.array(start, dtype=float)
    for scale in (0.1, 0.03, 0.01, 1e-3, 1e-4):
        simplex = np.vstack([x, x + scale * np.eye(len(x))])
        options = {"xatol": 1e-12, "fatol": 1e-14, "maxiter": 2000, "initial_simplex": simplex}
        x = minimize(lambda v: norm(v[None, :], plant), x, method="Nelder-Mead", options=options).x
    return norm(x[None, :], plant), x


@cache
def best_for_double_integrator():
    """The gain of least norm on P2 with E = I, and this norm; rows O4 and O5 use it."""
    size, x = least_norm(FULL, [0.5, 1.2])
    return size, x[None, :]


# --- margins of a loop with one input ----------------------------------------------------------


def last_stable(loop, path, step: float = 1e-3, reach: float = 50.0) -> float:
    """Largest t such that loop(path(s)) is Schur for all s from 0 to t."""

    def stable(t):
        return radius(loop(path(t))) < 1

    good = 0.0
    while stable(good + step) and good < reach:
        good += step
    bad = good + step
    for _ in range(60):
        mid = (good + bad) / 2
        good, bad = (mid, bad) if stable(mid) else (good, mid)
    return good


def margins(loop):
    """Stable gain factors around 1 (lower and upper end) and phase margin in degrees."""
    low = 1 - last_stable(loop, lambda t: 1 - t)
    high = 1 + last_stable(loop, lambda t: 1 + t)
    return low, high, math.degrees(last_stable(loop, lambda t: np.exp(1j * t)))


def turns(values) -> float:
    """Number of counterclockwise turns around zero of a closed curve given by its points."""
    return float(np.angle(values[1:] / values[:-1]).sum() / (2 * math.pi))


# --- the rows of the table ---------------------------------------------------------------------


def o1_unit_plant() -> None:
    """O1: unit plant at the squared levels 21/5 and 10: fixed point, moves, slope, payoff."""
    for g2, p, k, w, loop, worst in (
        (Fr(21, 5), Fr(7, 4), Fr(3, 4), Fr(5, 28), Fr(1, 4), Fr(3, 7)),
        (Fr(10), Fr(5, 3), Fr(2, 3), Fr(1, 15), Fr(1, 3), Fr(2, 5)),
    ):
        name = f"O1 squared level {g2}"
        value, u, wd = stage(p, UNIT, g2)
        found = (value, -u, wd, 1 + u, 1 + u + wd)
        exact(f"{name}: P, K, w/x, loop, worst loop", found, (p, k, w, loop, worst))
        limit = value_iteration(matrices(UNIT), float(g2))[0][0, 0]
        check(f"{name}: limit of value iteration", limit, float(p), 1e-12)
        h = Fr(1, 10**6)
        slope = (stage(p + h, UNIT, g2)[0] - stage(p - h, UNIT, g2)[0]) / (2 * h)
        check(f"{name}: slope of the map at P", float(slope), float(worst**2), 1e-9)

    def payoff(rule):
        x, total = 1.0, 0.0
        for j in range(200):
            u, w = -0.75 * x, rule(j, x)
            total += x * x + u * u - 4.2 * w * w
            x = x + u + w
        return total

    check("O1 payoff of w = (5/28) x from x = 1", payoff(lambda j, x: 5 / 28 * x), 1.75, 1e-12)
    rng = np.random.default_rng(0)
    best = -math.inf
    for _ in range(500):
        noise, slope = 0.05 * rng.normal(size=200) * 0.8 ** np.arange(200), rng.uniform(0, 0.4)
        best = max(best, payoff(lambda j, x, n=noise, c=slope: c * x + n[j]))
    holds("O1 500 other disturbances earn less than 7/4", best < 1.75, best)


def o2_table() -> None:
    """O2: Example 18.1: norm, cost without disturbance and stable gain factors of four gains."""
    plant = matrices(UNIT)
    for name, k, size, cost, top in (
        ("LQR", 1 / PHI, 1.902113, PHI, 2 * PHI),
        ("squared level 10", 2 / 3, math.sqrt(13) / 2, 13 / 8, 3.0),
        ("squared level 21/5", 3 / 4, 5 / 3, 5 / 3, 8 / 3),
        ("smallest level", 1.0, math.sqrt(2), 2.0, 2.0),
    ):
        check(f"O2 {name}: norm", norm(k * ONE, plant), size, 5e-7)
        x, total = 1.0, 0.0
        for _ in range(200):
            total, x = total + (1 + k * k) * x * x, (1 - k) * x
        check(f"O2 {name}: cost from x = 1 without disturbance", total, cost, 1e-12)
        low, high, _ = margins(lambda f, k=k: [[1 - f * k]])
        check(f"O2 {name}: lower end of the stable gain factors", low, 0.0, 1e-9)
        check(f"O2 {name}: upper end of the stable gain factors", high, top, 1e-9)


def o3_first_failures() -> None:
    """O3: first inadmissible iterate below the smallest level; the cases without a hypothesis."""
    for g2, want in ((Fr(199, 100), 5), (Fr(19, 10), 3), (Fr(3, 2), 2), (Fr(1), 1)):
        exact(f"O3 unit plant, squared level {g2}", first_inadmissible(UNIT, g2), want)
    for g2, want in ((Fr(133, 50), 69), (Fr(13, 5), 19), (Fr(5, 2), 11), (Fr(2), 4)):
        exact(f"O3 fold plant, squared level {g2}", first_inadmissible(FOLD, g2), want)
    p, seen = Fr(0), []
    for _ in range(40):
        p = stage(p, UNIT, Fr(2))[0]
        seen.append(p)
    exact("O3 unit plant, squared level 2: 40 iterates below 2", max(seen) < 2, True)
    check("O3 unit plant, squared level 2: limit", float(p), 2.0, 1e-12)
    blind = (Fr(2), Fr(1), Fr(1), Fr(0), Fr(1))
    exact(
        "O3 x+ = 2x + u + w, Q = 0: value and move at P = 0", stage(Fr(0), blind, Fr(9))[:2], (0, 0)
    )
    least = least_norm(matrices(blind), [1.9])[0]
    check("O3 x+ = 2x + u + w, Q = 0: least norm of a stabilizing gain", least, 2.0, 1e-7)
    stuck = (Fr(6, 5), Fr(0), Fr(1), Fr(1), Fr(1))
    last = [first_inadmissible(stuck, Fr(10**n)) for n in range(1, 13)]
    holds("O3 x+ = 6x/5 + w fails at squared levels 10 to 10^12", None not in last, max(last))


def o4_smallest_levels() -> None:
    """O4: smallest squared levels by certified bisection and by direct minimization of the norm."""
    two = (Fr(2), Fr(1), Fr(1), Fr(1), Fr(1))
    for name, plant, start, want in (
        ("unit plant", matrices(UNIT), [0.6], 2.0),
        ("x+ = 2x + u + w", matrices(two), [1.7], 5.0),
        ("fold plant", matrices(FOLD), [0.1], 8 / 3),
        ("P2, E = I", FULL, [0.5, 1.2], 5.0426496698),
        ("P2, E = B", MATCHED, [0.5, 1.2], 4.7150940659),
    ):
        lo, hi = smallest_level(plant)
        check(f"O4 {name}: lower end of the bracket", lo, want, 1e-10 * want + 5e-11)
        check(f"O4 {name}: upper end of the bracket", hi, want, 1e-10 * want + 5e-11)
        size = best_for_double_integrator()[0] if plant is FULL else least_norm(plant, start)[0]
        check(f"O4 {name}: least squared norm over all gains", size**2, want, 1e-7)
    # With a discount, from the definition: every stage counts the cost after it 9/10 times.
    unit, lo, hi = tuple(map(float, UNIT)), 0.0, 10.0
    while hi - lo > 1e-11:
        mid, p = (lo + hi) / 2, 0.0
        for _ in range(1000):
            if mid - 0.9 * p <= 0:
                lo = mid
                break
            p = stage(0.9 * p, unit, mid)[0]
        else:
            hi = mid
    check("O4 unit plant, discount 9/10: value iteration", hi, 9 / 5, 1e-10)
    root_discount = math.sqrt(0.9)
    hi = smallest_level(matrices((root_discount,) * 3 + (1, 1)))[1]
    check("O4 the same as the game for sqrt(9/10) (A, B, E)", hi, 9 / 5, 1e-9)


def o5_double_integrator() -> None:
    """O5: P2 with E = I: gain and amplification of LQR, squared level 9 and the smallest level."""
    a, b, _, q, r = FULL
    p = solve_discrete_are(a, b, q, r)
    lqr = np.linalg.solve(r + b.T @ p @ b, b.T @ p @ a)
    p, nine, _ = value_iteration(FULL, 9.0)
    for i, j, want in ((0, 0, 2.738809), (0, 1, 1.402200), (1, 1, 2.869492)):
        check(f"O5 squared level 9: P[{i + 1}, {j + 1}]", p[i, j], want, 5e-7)
    best = best_for_double_integrator()[1]
    theta = np.linspace(0, math.pi, 2001)
    for name, k, gains, low, high in (
        ("LQR", lqr, (0.434483, 1.028466), 1.328249, 2.785106),
        ("squared level 9", nine, (0.532795, 1.168392), 1.654937, 2.491598),
        ("smallest level", best, (0.669485, 1.334742), 2.245584, 2.245584),
    ):
        curve = amplification(theta, k, FULL)
        check(f"O5 {name}: k1", k[0, 0], gains[0], 5e-7)
        check(f"O5 {name}: k2", k[0, 1], gains[1], 5e-7)
        check(f"O5 {name}: smallest amplification", curve.min(), low, 5e-7)
        check(f"O5 {name}: largest amplification", norm(k, FULL), high, 5e-7)
    loop = np.sort(np.linalg.eigvals(a - b @ best).real)
    check("O5 smallest level: loop eigenvalue 1", loop[0], 0.0, 1e-7)
    check("O5 smallest level: loop eigenvalue 2", loop[1], 0.330515, 5e-7)


def o6_matched() -> None:
    """O6: P2 with E = B at squared level 9 is LQR with the weight 9/8, with 9/8 times its gain."""
    a, b, _, q, _ = MATCHED
    p, k, _ = value_iteration(MATCHED, 9.0)
    weight = 9 / 8 * ONE
    p_lqr = solve_discrete_are(a, b, q, weight)
    k_lqr = np.linalg.solve(weight + b.T @ p_lqr @ b, b.T @ p_lqr @ a)
    check("O6 distance of the two cost matrices", np.abs(p - p_lqr).max(), 0.0, 1e-12)
    check("O6 distance of K from 9/8 of the LQR gain", np.abs(k - 9 / 8 * k_lqr).max(), 0.0, 1e-12)
    check("O6 norm", norm(k, MATCHED), 2.383879, 5e-7)


def o7_fold_plant() -> None:
    """O7: the fold plant at its smallest level, above it, and just below it."""
    value, u, w = stage(Fr(2), FOLD, Fr(8, 3))
    found = (value, -u, Fr(1, 2) + u, Fr(1, 2) + u + w, Fr(8, 3) - value)
    want = (Fr(2), Fr(1, 4), Fr(1, 4), Fr(1), Fr(2, 3))
    exact("O7 squared level 8/3: P, K, loop, worst loop, margin", found, want)
    curve = amplification(np.linspace(0, math.pi, 2001), ONE / 4, matrices(FOLD))
    check("O7 squared level 8/3: smallest amplification", curve.min(), 0.979796, 5e-7)
    check(
        "O7 squared level 8/3: largest amplification", norm(ONE / 4, matrices(FOLD)), 1.632993, 5e-7
    )
    p = (7 - math.sqrt(17)) / 2
    check("O7 squared level 4: fixed point", stage(p, FOLD, 4.0)[0], p, 1e-12)
    check("O7 squared level 4: the same in decimals", p, 1.438447, 5e-7)
    weight = 8 * 4 / (4 - 8)
    check("O7 squared level 4: input weight of the equal LQR problem", weight, -8.0, 0.0)
    lqr_map = 1 + p / 4 - (p / 2) ** 2 / (weight + p)
    check("O7 squared level 4: P in the LQR equation with it", lqr_map, p, 1e-12)
    p, steps = Fr(0), []
    for _ in range(60):
        new = stage(p, FOLD, Fr(133, 50))[0]
        p, steps = new, [*steps, float(new - p)]
    check("O7 squared level 133/50: smallest increment", min(steps), 0.003746, 5e-7)


def o8_small_gain() -> None:
    """O8: K = 3/4 on the unit plant: a static uncertainty of size 3/5, and 600 smaller ones."""
    k, delta = Fr(3, 4), (Fr(12, 25), Fr(-9, 25))
    exact("O8 squared size of (12/25, -9/25)", delta[0] ** 2 + delta[1] ** 2, Fr(9, 25))
    exact("O8 loop with w = (12/25, -9/25) z", 1 - k + delta[0] - delta[1] * k, Fr(1))
    rng = np.random.default_rng(1)
    worst, z = 0.0, np.array([[1.0], [-0.75]])
    circle = np.exp(1j * np.linspace(0, math.pi, 721))[:, None]
    for _ in range(300):
        # An uncertainty with one state of its own, scaled to a size of at most 0.5994.
        pole, gain, direct = rng.uniform(-0.95, 0.95), *rng.normal(size=(2, 1, 2))
        size = np.linalg.norm(gain / (circle - pole) + direct, axis=1).max() * (1 + 1e-4)
        c = 0.5994 / size
        joint = np.block([[0.25 + c * direct @ z, c * ONE], [gain @ z, pole * ONE]])
        worst = max(worst, radius(joint))
    holds("O8 300 linear uncertainties of size 0.5994: largest radius", worst < 1, worst)
    ratio = 0.0
    for _ in range(300):
        size, bias, x = rng.uniform(0.1, 0.45), rng.uniform(0, 1), rng.normal()
        start, total = 1.75 * x * x, 0.0
        for j in range(400):
            energy = x * x * (1 + 0.75**2)
            total += energy
            push = math.sqrt(size**2 * energy + bias * 0.5 ** (j + 1))
            x = x / 4 + math.copysign(push, x if rng.uniform() < 0.8 else -x)
        ratio = max(ratio, total * (1 - 4.2 * size**2) / (start + 4.2 * bias))
    holds("O8 bound of Theorem 18.2, 300 nonlinear uncertainties: ratio", ratio <= 1, ratio)


def o9_library() -> None:
    """O9: a general Riccati solver below the smallest level, and a controller that sees w."""

    def library(plant, g2):
        """The solver's answer; a warning counts as a refusal."""
        a, b, e, q, r = matrices(plant)
        with warnings.catch_warnings():
            warnings.simplefilter("error")
            return solve_discrete_are(a, np.hstack([b, e]), q, np.diag([r[0, 0], -g2]))[0, 0]

    refusals = (np.linalg.LinAlgError, LinAlgWarning, RuntimeWarning)

    p = max(np.roots([1, -1, -1.9 / 0.9]))
    check("O9 unit plant, squared level 19/10: fixed point", stage(p, UNIT, 1.9)[0], p, 1e-12)
    check("O9 the same in decimals", p, 2.036591, 5e-7)
    check("O9 its price margin", margin(p * ONE, matrices(UNIT), 1.9), -0.136591, 5e-7)
    try:
        check("O9 the solver returns it without a warning", library(UNIT, 1.9), p, 1e-9)
    except refusals as reason:
        print(f"O9 this version of the solver refuses instead ({type(reason).__name__})  ok")
    k = -stage(p, UNIT, 1.9)[1]
    check("O9 its gain when u moves first is P - 1", k, p - 1, 1e-12)
    check("O9 norm of this gain", norm(k * ONE, matrices(UNIT)), 1.495024, 5e-7)
    check("O9 the level", math.sqrt(1.9), 1.378405, 5e-7)

    def informed(c, d):
        """Norm of the loop u = -c x - d w on the unit plant."""
        x = (1 - d) / (np.exp(1j * np.linspace(0, math.pi, 2001)) - (1 - c))
        return float(np.sqrt(abs(x) ** 2 + abs(c * x + d) ** 2).max())

    c = p / (1 + p)
    check("O9 norm of u = -P(x + w)/(1 + P)", informed(c, c), 1.114045, 5e-7)
    check("O9 the same as sqrt(1 + 1/P^2)", informed(c, c), math.sqrt(1 + 1 / p**2), 1e-12)
    found = min(informed(c, d) for c in np.linspace(0.05, 1.95, 39) for d in np.linspace(-1, 2, 61))
    check("O9 least norm on a grid of 2379 laws u = -c x - d w", found, 1.0, 1e-9)
    try:
        bad = library(FOLD, 2.6)
        missed = abs(stage(bad, FOLD, 2.6)[0] - bad)
        holds("O9 fold plant, squared level 13/5: solver output is off by", missed > 1, missed)
    except refusals as reason:
        print(
            f"O9 fold plant, squared level 13/5: the solver refuses ({type(reason).__name__})  ok"
        )


def o10_three_loops() -> None:
    """O10: x+ = 2x + u: margins and Nyquist curves of LQR, LQG with unit noise, and the gain 2."""
    cov = 0.0
    for _ in range(200):
        cov = 1 + 4 * cov / (1 + cov)
    check("O10 gain of the Kalman predictor", 2 * cov / (1 + cov), PHI, 1e-12)
    zeta = np.exp(1j * np.linspace(0, 2 * math.pi, 100001))
    s = PHI
    lqg = s * s / ((zeta - 2) * (zeta - 2 + 2 * s))
    for name, loop, curve, low, high, phase, distance, largest, count in (
        (
            "LQR",
            lambda f: [[2 - f * s]],
            s / (zeta - 2),
            0.618034,
            1.854102,
            29.77,
            0.460655,
            2.618034,
            1,
        ),
        (
            "LQG",
            lambda f: [[2, -f * s], [s, 2 - 2 * s]],
            lqg,
            0.854102,
            1.326238,
            10.26,
            0.170820,
            6.854102,
            2,
        ),
        ("gain 2", lambda f: [[2 - 2 * f]], 2 / (zeta - 2), 0.5, 1.5, 28.96, 1 / 3, 2.0, 1),
    ):
        got = margins(loop)
        check(f"O10 {name}: lower end of the stable gain factors", got[0], low, 5e-7)
        check(f"O10 {name}: upper end of the stable gain factors", got[1], high, 5e-7)
        check(f"O10 {name}: phase margin in degrees", got[2], phase, 5e-3)
        check(f"O10 {name}: distance of L from -1", abs(1 + curve).min(), distance, 5e-7)
        check(f"O10 {name}: largest abs T", abs(curve / (1 + curve)).max(), largest, 5e-7)
        check(f"O10 {name}: turns of L around -1", turns(1 + curve), count, 1e-9)
    bound = (3 + math.sqrt(5)) ** -0.5
    check("O10 LQR: distance that Proposition 13.1 guarantees", bound, 0.437016, 5e-7)
    check("O10 gain 1/2, unstable: turns of L around -1", turns(1 + 0.5 / (zeta - 2)), 0, 1e-9)


def o11_single_loop() -> None:
    """O11: Proposition 18.1 on L = 4/(s(s+1)), and the plant 1/s without a destabilizing case."""
    size = peak(lambda w: abs(4 / (4 - w * w + 1j * w)), 0.0, 10.0)[0]
    check("O11 L = 4/(s(s+1)): largest abs T", size, 2.065591, 5e-7)
    closed = np.polyadd(np.polymul([1, 7], [1, 1, 4]), np.polymul([4], [-1, 7]))
    exact("O11 closed loop with (7-s)/(7+s)", tuple(map(int, closed)), (1, 8, 7, 56))
    exact("O11 (s^2 + 7)(s + 8)", tuple(map(int, np.polymul([1, 0, 7], [1, 8]))), (1, 8, 7, 56))
    fastest = np.roots(np.polyadd(np.polymul([1, -1], [1, 1, 4]), [0.04])).real.max()
    holds("O11 the same loop with 0.01/(s - 1): real part above 0", fastest > 0.9, fastest)
    rng = np.random.default_rng(2)
    worst = -math.inf
    for _ in range(2000):
        num, den = np.array([1.0]), np.array([1.0])
        for _ in range(rng.integers(1, 4)):
            corner = 10 ** rng.uniform(-1, 1)
            num, den = np.polymul(num, [-1, corner]), np.polymul(den, [1, corner])
        worst = max(worst, np.roots(np.polyadd(np.polymul([1, 1], den), num)).real.max())
    holds("O11 1/s with 2000 all-pass Delta, Delta(0) = 1: real parts", worst < 0, worst)


def o12_one_unstable_state() -> None:
    """O12: on x+ = ax + u with a > 1 the least norm of T over all gains is a, at K = a."""
    z = np.exp(1j * np.linspace(0, math.pi, 4001))
    for a in (1.5, 2.0, 3.0):
        found = minimize_scalar(
            lambda k, a=a: abs(k / (z - (a - k))).max(),
            bounds=(a - 0.99, a + 0.99),
            method="bounded",
            options={"xatol": 1e-12},
        )
        check(f"O12 a = {a:g}: least norm of T", found.fun, a, 1e-6)
        check(f"O12 a = {a:g}: its gain", found.x, a, 1e-6)


def o13_training() -> None:
    """O13: Example 3.2 of Zhang, Hu and Basar (2020): the first gain does not have the level."""
    check(
        "O13 norm of the gain -4.6",
        norm(-4.6 * ONE, matrices((2.7, -0.45, -0.15, 1, 1))),
        1.908422,
        5e-7,
    )
    check("O13 the level, from the price 2.0736", math.sqrt(2.0736), 1.44, 1e-12)
    fixed = (2.7 - 0.45 * 4.6, 0.0, -0.15, 1 + 4.6**2, 1.0)
    exact("O13 first inadmissible iterate of this fixed gain", first_inadmissible(fixed, 2.0736), 6)


def o14_doubling() -> None:
    """O14: doubling returns the iterates 1, 2, 4, 8, ...; near a fold it needs the order test."""
    p, wanted = Fr(0), {}
    for j in range(1, 9):
        p = wanted[j] = stage(p, UNIT, Fr(2))[0]
    got = [h[0, 0] for h in doubled_iterates(matrices(UNIT), 2.0, 3)]
    gap = max(abs(h - float(wanted[2**i])) for i, h in enumerate(got))
    check("O14 unit plant: distance of doubling from value iteration", gap, 0.0, 1e-14)
    p, plain = np.zeros((2, 2)), {}
    for j in range(1, 65):
        p = plain[j] = backup(p, FULL, 9.0)[0]
    gap = max(np.abs(h - plain[2**i]).max() for i, h in enumerate(doubled_iterates(FULL, 9.0, 6)))
    check("O14 P2, squared level 9: the same distance", gap, 0.0, 1e-12)
    seen = [h[0, 0] for h in doubled_iterates(matrices(FOLD), 2.66, 7)]
    check("O14 fold plant, squared level 133/50: iterate 64", seen[6], 2.252109, 5e-7)
    check("O14 fold plant, squared level 133/50: iterate 128", seen[7], 2.099032, 5e-7)
    verdict = decide(matrices(FOLD), 2.66)[:2]
    exact("O14 the decision rule finds this at doubling number", verdict, ("infeasible", 7))


def random_plant(rng, full: bool = False, single: bool = False):
    """A plant with one to three states and Q, R > 0; full puts a disturbance into every state."""
    n = rng.integers(1, 4)
    m, p = (1 if single else rng.integers(1, 3)), rng.integers(1, 3)
    c, d = rng.normal(size=(n, n)), rng.normal(size=(m, m))
    e = np.eye(n) if full else rng.normal(size=(n, p))
    weights = c @ c.T + 0.1 * np.eye(n), d @ d.T + 0.1 * np.eye(m)
    return (rng.normal(size=(n, n)), rng.normal(size=(n, m)), e, *weights)


def random_gain(rng, plant):
    """A stabilizing gain that does not come from the game: LQR for other weights."""
    a, b = plant[:2]
    weight = np.eye(b.shape[1]) * 10 ** rng.uniform(-1, 1)
    p = solve_discrete_are(a, b, np.eye(len(a)), weight)
    return np.linalg.solve(weight + b.T @ p @ b, b.T @ p @ a)


def payoff(p, plant, g2, x, u, w) -> float:
    """One stage of the game: cost, minus the price of w, plus x'Px after the step."""
    a, b, e, q, r = plant
    after = a @ x + b @ u + e @ w
    return x @ q @ x + u @ r @ u - g2 * w @ w + after @ p @ after


def o15_one_stage(rng) -> None:
    """O15: Lemma 18.1 on 1000 random stages: three formulas for one map, and the saddle point."""
    apart, pays = 0.0, -math.inf
    for _ in range(1000):
        plant = random_plant(rng)
        a, b, e, q, r = plant
        c = rng.normal(size=a.shape)
        p = c @ c.T
        g2 = np.linalg.eigvalsh(e.T @ p @ e)[-1] * rng.uniform(1.05, 4.0)
        new, k, kw = backup(p, plant, g2)
        theta = g2 * np.eye(e.shape[1]) - e.T @ p @ e
        tilde = p + p @ e @ np.linalg.solve(theta, e.T @ p)
        k_tilde = np.linalg.solve(r + b.T @ tilde @ b, b.T @ tilde @ a)
        first = q + a.T @ tilde @ (a - b @ k_tilde)
        second = q + a.T @ p @ np.linalg.solve(np.eye(len(a)) + coupling(plant, g2) @ p, a)
        scale = np.abs(new).max()
        apart = max(apart, np.abs(first - new).max() / scale, np.abs(second - new).max() / scale)
        x = rng.normal(size=len(a))
        u, w = -k @ x, kw @ x
        value = payoff(p, plant, g2, x, u, w)
        for _ in range(5):
            other_u, other_w = u + rng.normal(size=len(u)), w + rng.normal(size=len(w))
            pays = max(pays, payoff(p, plant, g2, x, u, other_w) - value)
            pays = max(pays, value - payoff(p, plant, g2, x, other_u, w))
    check("O15 1000 stages: relative distance of the formulas", apart, 0.0, 1e-8)
    holds("O15 10000 one-sided deviations: none pays", pays < 0, pays)


def o15_theorem(rng) -> None:
    """O15: Theorem 18.1 (ii) for the levels of 200 random gains, and (i) for the limits."""
    over, limit, down, used = -math.inf, 0.0, 0.0, 0
    while used < 200:
        plant = random_plant(rng)
        a, b, e, q, r = plant
        k = random_gain(rng, plant)
        size = norm(k, plant)
        if not size < 50:
            continue
        used += 1
        c2 = np.linalg.eigvalsh(solve_discrete_lyapunov((a - b @ k).T, q + k.T @ r @ k))[-1]
        g2 = (1.02 * size) ** 2
        p = np.zeros_like(a)
        for _ in range(300):
            before = p
            p, gain, _ = backup(p, plant, g2)
            down = max(down, -np.linalg.eigvalsh(p - before)[0] / np.abs(p).max())
        # The iterates increase, so the last one has the largest eigenvalues.
        over = max(over, np.linalg.eigvalsh(e.T @ p @ e)[-1] / size**2 - 1)
        over = max(over, np.linalg.eigvalsh(p)[-1] * (g2 - size**2) / (c2 * g2) - 1)
        limit = max(limit, radius(a - b @ gain), norm(gain, plant) / math.sqrt(g2))
    check("O15 200 plants: largest decrease of an iterate, relative", down, 0.0, 1e-9)
    holds("O15 200 plants: bounds on the iterates, relative excess", over < 0, over)
    holds("O15 200 plants: radius of the limit loop, norm over level", limit < 1, limit)


def all_pass(value, zeta):
    """Sign and pole a of +-(1 - a zeta)/(zeta - a) with this value, of modulus 1, at zeta."""
    if abs(zeta.imag) < 1e-12:
        return float((value * zeta).real), 0.0
    for sign in (1.0, -1.0):
        pole = float(((1 - sign * value * zeta) / (zeta - sign * value)).real)
        if abs(pole) < 1:
            return sign, pole
    raise ValueError(value)


def defeated_loop(k, plant):
    """Theorem 18.2 (b): the loop with the constructed uncertainty, and its point on the circle."""
    a, b, e, q, r = plant
    place = peak(lambda t: amplification(t, k, plant), 0.0, math.pi)[1]
    place = 0.0 if place < 1e-6 else math.pi if math.pi - place < 1e-6 else place
    zeta, value = np.exp(1j * place), response(np.array([place]), k, plant)[0]
    real = place in (0.0, math.pi)
    y, size, vh = np.linalg.svd(value.real if real else value)
    turn = 1.0 if real else np.exp(1j)  # a common phase, so that no entry is real by accident
    g = np.array([all_pass(c / abs(c), zeta) for c in (y[:, 0] * turn).conj()])
    f = np.array([all_pass(c / abs(c), zeta) for c in vh[0].conj() * turn])
    out = np.vstack([root(q), -root(r) @ k])
    cut = np.cumsum([len(a), len(g)])
    columns = []
    for state in np.eye(cut[1] + len(f)):
        x, sg, sf = np.split(state, cut)
        z = out @ x
        mixed = (abs(y[:, 0]) * g[:, 0]) @ (-g[:, 1] * z + (1 - g[:, 1] ** 2) * sg) / size[0]
        w = abs(vh[0]) * f[:, 0] * (-f[:, 1] * mixed + (1 - f[:, 1] ** 2) * sf)
        after = (a - b @ k) @ x + e @ w
        columns.append(np.concatenate([after, g[:, 1] * sg + z, f[:, 1] * sf + mixed]))
    return np.array(columns).T, zeta


def o15_converse(rng) -> None:
    """O15: Theorem 18.2 (b) on 100 random gains: the loop has an eigenvalue on the circle."""
    off = 0.0
    for _ in range(100):
        plant = random_plant(rng)
        joint, zeta = defeated_loop(random_gain(rng, plant), plant)
        off = max(off, abs(np.linalg.eigvals(joint) - zeta).min())
    check("O15 100 constructed uncertainties: distance of an eigenvalue", off, 0.0, 1e-6)


def o15_scalar_formulas(rng) -> None:
    """O15: the two formulas for the smallest level of a scalar plant, on 60 random plants."""
    folds, apart = 0, 0.0
    for _ in range(60):
        a, b, e = rng.uniform(-1.5, 1.5), rng.uniform(0.2, 2), rng.uniform(0.2, 2)
        q, r = rng.uniform(0.2, 2), 10 ** rng.uniform(-1, 1.5)
        plant = matrices((a, b, e, q, r))
        if q * b * b / r >= abs(a) * (1 - abs(a)):
            want = e * e * (q + a * a * r / (b * b))
        else:
            want, folds = e * e / (b * b / r + (1 - abs(a)) ** 2 / q), folds + 1
        found = minimize_scalar(
            lambda m, a=a, b=b, plant=plant: norm((a - m) / b * ONE, plant),
            bounds=(-0.999, 0.999),
            method="bounded",
            options={"xatol": 1e-11},
        )
        apart = max(apart, abs(found.fun**2 / want - 1))
    check(f"O15 60 scalar plants, {folds} folds: relative distance", apart, 0.0, 1e-6)


def o15_two_ways(rng) -> None:
    """O15: Theorem 18.3 on 40 random plants with a disturbance in every state."""
    folds, spread, circle = 0, 0.0, 0.0
    theta = np.linspace(0, math.pi, 1001)
    for _ in range(40):
        plant = random_plant(rng, full=True)
        a = plant[0]
        g2 = smallest_level(plant)[1] * (1 + 1e-10)
        h = list(doubled_iterates(plant, g2, 45))[-1]
        worst_loop = np.linalg.solve(np.eye(len(a)) + coupling(plant, g2) @ h, a)
        k = np.linalg.solve(plant[4], plant[1].T @ h @ worst_loop)
        if margin(h, plant, g2) < 1e-6 * g2:
            spread = max(spread, np.ptp(amplification(theta, k, plant)) / math.sqrt(g2))
        else:
            folds, circle = folds + 1, max(circle, 1 - radius(worst_loop))
    check(f"O15 {40 - folds} plants, loss of concavity: spread of amplification", spread, 0.0, 1e-3)
    check(f"O15 {folds} folds: distance of the worst loop from radius 1", circle, 0.0, 1e-3)


def o15_loops(rng) -> None:
    """O15: return difference of LQR on 200 plants, and Nyquist's criterion on 300 loops."""
    apart = 0.0
    for _ in range(200):
        a, b, _, q, r = random_plant(rng, single=True)
        p = solve_discrete_are(a, b, q, r)
        m = (r + b.T @ p @ b)[0, 0]
        x = np.linalg.solve(np.exp(1j * rng.uniform(0, 2 * math.pi)) * np.eye(len(a)) - a, b)
        left = m * abs(1 + (b.T @ p @ a @ x)[0, 0] / m) ** 2
        right = r[0, 0] + (x.conj().T @ q @ x)[0, 0].real
        apart = max(apart, abs(left / right - 1))
    check("O15 200 plants: return-difference identity", apart, 0.0, 1e-9)
    zeta, wrong, unstable, used = np.exp(1j * np.linspace(0, 2 * math.pi, 8001)), 0, 0, 0
    while used < 300:
        n = rng.integers(1, 4)
        a, b, k = rng.normal(size=(n, n)), rng.normal(size=(n, 1)), rng.normal(size=(1, n))
        opened, closed = abs(np.linalg.eigvals(a)), abs(np.linalg.eigvals(a - b @ k))
        if min(abs(opened - 1).min(), abs(closed - 1).min()) < 0.02:
            continue
        used += 1
        pencil = zeta[:, None, None] * np.eye(n) - a
        rhs = np.broadcast_to(b.astype(complex), (len(zeta), n, 1))
        count = turns(1 + (k @ np.linalg.solve(pencil, rhs))[:, 0, 0])
        unstable += int((closed > 1).any())
        wrong += int(abs(count - ((opened > 1).sum() - (closed > 1).sum())) > 1e-6)
    exact(f"O15 300 loops, {unstable} of them unstable: wrong counts of turns", wrong, 0)


def o15_random() -> None:
    """O15: all random tests, from one seed."""
    rng = np.random.default_rng(3)
    for test in (
        o15_one_stage,
        o15_theorem,
        o15_converse,
        o15_scalar_formulas,
        o15_two_ways,
        o15_loops,
    ):
        test(rng)


def o16_tubes() -> None:
    """O16: half-width of the error tube e+ = (1 - K)e + w with abs w <= 1, and the reserved input."""
    for name, k, want in (("LQR", 1 / PHI, PHI), ("K = 3/4", 0.75, 4 / 3), ("K = 1", 1.0, 1.0)):
        width = 0.0
        for _ in range(200):
            width = abs(1 - k) * width + 1
        check(f"O16 {name}: half-width", width, want, 1e-12)
        check(f"O16 {name}: reserved input", k * width, 1.0, 1e-12)


def o17_chain() -> None:
    """O17: two-state chain, cost 1 in state 2, discount 9/10; nature chooses the transitions."""

    def costs(p, q, g=Fr(9, 10)):
        """J1 = g(p J1 + (1-p) J2) and J2 = 1 + g(q J1 + (1-q) J2), solved exactly."""
        a11, a12, a21, a22 = 1 - g * p, -g * (1 - p), -g * q, 1 - g * (1 - q)
        det = a11 * a22 - a12 * a21
        return -a12 / det, a11 / det

    v = (0.0, 0.0)
    for _ in range(600):
        v = (
            max(0.9 * (p * v[0] + (1 - p) * v[1]) for p in (0.5, 0.9)),
            max(1 + 0.9 * (q * v[0] + (1 - q) * v[1]) for q in (0.2, 0.6)),
        )
    exact("O17 one choice per state", costs(Fr(1, 2), Fr(1, 5)), (Fr(450, 73), Fr(550, 73)))
    check("O17 robust value iteration, state 1", v[0], 450 / 73, 1e-12)
    check("O17 robust value iteration, state 2", v[1], 550 / 73, 1e-12)
    grid = [costs(Fr(1, 2) + s, Fr(3, 5) - s) for s in (Fr(j, 100) for j in range(41))]
    one, two = max(g[0] for g in grid), max(g[1] for g in grid)
    exact(
        "O17 one coupled choice: worst from state 1, at s = 0",
        (one, grid[0][0]),
        (Fr(450, 109),) * 2,
    )
    exact(
        "O17 one coupled choice: worst from state 2, at s = 2/5",
        (two, grid[40][1]),
        (Fr(190, 37),) * 2,
    )


def o18_two_plants() -> None:
    """O18: 100/(s+1) and 100/((s+1)(0.025s+1)^2): their step responses, and unit feedback."""
    plants = (np.array([1.0, 1.0]), np.polymul([1, 1], np.polymul([0.025, 1], [0.025, 1])))
    curves = []
    for den in plants:
        n = len(den) - 1
        block = np.zeros((n + 1, n + 1))  # companion form of 1/den; the last state is the input 1
        block[: n - 1, 1:n] = np.eye(n - 1)
        block[n - 1] = np.append(-den[:0:-1], 1.0) / den[0]
        step, state, curve = expm(block * 1e-3), np.eye(n + 1)[n], []
        for _ in range(8000):
            curve.append(state[0])
            state = step @ state
        curves.append(np.array(curve))
    gap = abs(curves[0] - curves[1]).max()
    check("O18 largest difference of the step responses, final value 1", gap, 0.0446, 5e-5)
    stable = tuple(bool(np.roots(np.polyadd(den, [100])).real.max() < 0) for den in plants)
    exact("O18 stable with unit feedback", stable, (True, False))


def main() -> None:
    o1_unit_plant()
    o2_table()
    o3_first_failures()
    o4_smallest_levels()
    o5_double_integrator()
    o6_matched()
    o7_fold_plant()
    o8_small_gain()
    o9_library()
    o10_three_loops()
    o11_single_loop()
    o12_one_unstable_state()
    o13_training()
    o14_doubling()
    o15_random()
    o16_tubes()
    o17_chain()
    o18_two_plants()
    print("not covered: the measurements with Julia packages in the section Companion")
    print("all Week 18 oracles reproduced")


if __name__ == "__main__":
    main()
