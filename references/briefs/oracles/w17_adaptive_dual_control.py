"""Numbers of the Week 17 brief: adaptive tracking, the price of an unknown sign, turn-off, lock-in.

Run: python references/briefs/oracles/w17_adaptive_dual_control.py
Every row O1 to O16 of the table in references/briefs/w17_adaptive_dual_control.md is recomputed from
its definition and compared with the printed value; the script stops with a non-zero exit code at the
first mismatch. Costs are minimized, u = -Kx, and beta is the unknown input gain. A loss is an expected
cost minus the part that no controller can avoid, which is 1 per step for noise of variance 1.
"""

from __future__ import annotations

import math
from fractions import Fraction as Fr
from itertools import pairwise

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import RectBivariateSpline
from scipy.linalg import lu_factor, lu_solve
from scipy.ndimage import map_coordinates
from scipy.optimize import brentq, minimize_scalar
from scipy.signal import lfilter
from scipy.special import dawsn, ndtr

GAUSS = 1 / math.sqrt(2 * math.pi)


def check(label: str, computed: float, expected: float, tol: float) -> None:
    """Print one comparison and stop at the first one that fails."""
    ok = abs(computed - expected) <= tol
    print(
        f"{label:<70} {computed:.12g}  expected {expected:.12g}  tol {tol:.0e}"
        f"  {'ok' if ok else 'MISMATCH'}"
    )
    if not ok:
        raise SystemExit(1)


def exact(label: str, computed, expected) -> None:
    """The same for exact values: fractions, counts and infinity."""
    ok = computed == expected
    print(f"{label:<70} {computed}  expected {expected}  exact  {'ok' if ok else 'MISMATCH'}")
    if not ok:
        raise SystemExit(1)


def holds(label: str, statement: bool, worst: float) -> None:
    """A property tested on many cases; worst is the value of the case closest to failing."""
    print(f"{label:<70} closest case {worst:.6g}  {'ok' if statement else 'MISMATCH'}")
    if not statement:
        raise SystemExit(1)


def expect(f, *cuts: float) -> float:
    """E f(z) for a standard normal z, by quadrature on pieces that end at the given cuts."""
    ends = [-9.0, *sorted(c for c in cuts if -9 < c < 9), 9.0]
    return sum(
        quad(lambda z: f(z) * math.exp(-z * z / 2) * GAUSS, lo, hi, epsabs=1e-12, limit=200)[0]
        for lo, hi in pairwise(ends)
    )


# --- model-reference adaptive control ------------------------------------------------------------


def o1_scalar_loop() -> None:
    """O1: x' = x + beta u, u = -Kx, K' = x^2 from x = 1, K = 0, for beta = 1 and for beta = -1."""

    def flow(beta):
        return lambda t, s: [s[0] - beta * s[1] * s[0], s[0] ** 2]

    def top(t, s):
        return s[1] - 1

    run = solve_ivp(
        flow(1), (0, 40), [1.0, 0.0], method="DOP853", rtol=1e-12, atol=1e-13, events=top
    )
    check("O1 beta = 1: limit of K is 1 + sqrt 2", run.y[1, -1], 1 + math.sqrt(2), 1e-9)
    check("O1 beta = 1: time of the largest x", run.t_events[0][0], 0.6232252401, 1e-9)
    check("O1 beta = 1: largest x is sqrt 2", run.y_events[0][0][0], math.sqrt(2), 1e-9)
    run = solve_ivp(flow(-1), (0, 0.9), [1.0, 0.0], method="DOP853", rtol=1e-12, atol=1e-13)
    check("O1 beta = -1: x(0.9) = 1/(1 - 0.9)", run.y[0, -1], 10, 1e-7)


def adaptive(reference, start, end, **options):
    """Slotine and Li, Example 8.3: y' = y + 3u, model x_m' = -4 x_m + 4r, adaptation gain 2."""

    def flow(t, s):
        y, model, gain, feed = s
        r, e = reference(t), y - model
        return [y + 3 * (feed * r - gain * y), 4 * (r - model), 2 * y * e, -2 * r * e]

    settings = {"method": "DOP853", "rtol": 1e-11, "atol": 1e-12} | options
    return solve_ivp(flow, (0, end), start, **settings)


def lyapunov(s) -> float:
    """V = e^2 + (3/2) |theta - theta*|^2 with theta* = (5/3, 4/3)."""
    return (s[0] - s[1]) ** 2 + 1.5 * ((s[2] - 5 / 3) ** 2 + (s[3] - 4 / 3) ** 2)


def wave(t):
    """The command 4 sin 3t."""
    return 4 * math.sin(3 * t)


def o2_two_commands() -> None:
    """O2: limits of (K, k_r) from zero for a constant and for a sinusoidal command."""
    end = adaptive(lambda t: 4.0, [0, 0, 0, 0], 40).y[:, -1]
    check("O2 r = 4: tracking error at t = 40", end[0] - end[1], 0, 1e-9)
    check("O2 r = 4: limit of K", end[2], 1.29513, 5e-6)
    check("O2 r = 4: limit of k_r", end[3], 0.96179, 5e-6)
    check("O2 r = 4: K - k_r = 1/3", end[2] - end[3], 1 / 3, 1e-9)
    check("O2 r = 4: V at the start is 41/6", lyapunov([0, 0, 0, 0]), 41 / 6, 1e-12)
    check("O2 r = 4: V at the end", lyapunov(end), 0.41413, 5e-6)
    end = adaptive(wave, [0, 0, 0, 0], 60).y[:, -1]
    check("O2 r = 4 sin 3t: limit of K is 5/3", end[2], 5 / 3, 1e-9)
    check("O2 r = 4 sin 3t: limit of k_r is 4/3", end[3], 4 / 3, 1e-9)


def time_to_quarter(offset: float) -> float:
    """Time until V is a quarter of its start, from K(0) = K* + offset, for the command 4 sin 3t."""
    start = [0, 0, 5 / 3 + offset, 4 / 3]
    level = lyapunov(start) / 4

    def quarter(t, s):
        return lyapunov(s) - level

    quarter.terminal = True
    run = adaptive(wave, start, 2000, method="LSODA", rtol=1e-9, atol=1e-11, events=quarter)
    return run.t[-1]


def o3_constant_and_variation() -> None:
    """O3: time until V is a quarter, from two starts; a command that oscillates ever faster."""
    check("O3 K(0) = K* + 1: time until V is a quarter", time_to_quarter(1), 2.2466, 5e-5)
    check("O3 K(0) = K* + 64: time until V is a quarter", time_to_quarter(64), 331.09, 5e-3)

    def faster(t):
        return 4 + 4 * math.sin((t + 20) ** 2)

    run = adaptive(faster, [0, 0, 0, 0], 80, rtol=1e-8, atol=1e-9, max_step=0.02, t_eval=[20, 80])
    check("O3 r = 4 + 4 sin (t+20)^2: V(20)", lyapunov(run.y[:, 0]), 0.0987, 1e-4)
    check("O3 r = 4 + 4 sin (t+20)^2: V(80)", lyapunov(run.y[:, 1]), 0.0471, 1e-4)
    dt = 1e-4
    t = np.arange(0, 80, dt)
    r, keep = 4 + 4 * np.sin((t + 20) ** 2), math.exp(-4 * dt)
    model = lfilter([0, 1 - keep], [1, -keep], r)  # x_m' = 4(r - x_m) with r held over each step
    sums = [np.cumsum(p) * dt for p in (model * model, model * r, r * r)]
    width = round(1 / dt)
    a, b, c = (s[2 * width :] - s[width:-width] for s in sums)
    least = ((a + c) / 2 - np.sqrt(((a - c) / 2) ** 2 + b * b)).min()
    holds(
        "O3 the same: excitation of the reference regressor, windows [t,t+1], t>=1",
        least > 3,
        least,
    )
    end = adaptive(lambda t: 4 + wave(t), [0, 0, 0, 0], 40).y[:, -1]
    holds("O3 r = 4 + 4 sin 3t: V(40) is below 1e-9", lyapunov(end) < 1e-9, lyapunov(end))


def o16_speed_limit() -> None:
    """O16: decay rates of the loop of O2 near its limit, for r = 4 sin 3t and several gains."""
    phasor = 16 / (4 + 3j)  # x_m = Im(phasor exp(3it))
    period = 2 * math.pi / 3
    slowest = {}
    for gain in (0.1, 1, 2, 5, 50, 200):

        def flow(t, flat, gain=gain):
            z = flat.reshape(3, 3)
            regressor = np.array([-(phasor * np.exp(3j * t)).imag, wave(t)])
            return np.vstack(
                [-4 * z[0] + 3 * regressor @ z[1:], -gain * np.outer(regressor, z[0])]
            ).ravel()

        run = solve_ivp(
            flow, (0, period), np.eye(3).ravel(), method="DOP853", rtol=1e-10, atol=1e-12
        )
        rates = -np.log(abs(np.linalg.eigvals(run.y[:, -1].reshape(3, 3)))) / period
        slowest[gain] = rates.min()
        if gain == 2:
            check("O16 gain 2: the three rates add up to 4", rates.sum(), 4, 1e-7)
    table = {0.1: 0.102, 1: 1.021, 2: 0.645, 5: 1.289, 50: 0.218, 200: 0.035}
    for gain, expected in table.items():
        check(f"O16 gain {gain}: slowest rate (limit 4/3)", slowest[gain], expected, 6e-4)


# --- the two-gain plant ---------------------------------------------------------------------------


def two_step_loss(a: float, x: float, v: float) -> float:
    """Loss over two steps from (x, equal odds), by Proposition 17.1: |u| = sqrt v, then L_1."""
    u = math.sqrt(v)
    later = expect(lambda z: (a * (a * x + z)) ** 2 / math.cosh(u * z))
    return (a * x) ** 2 + v + math.exp(-v / 2) * later


def two_steps(a: float) -> tuple[float, float]:
    """Best |u| and least loss over two steps from x = 0 and equal odds."""
    best = minimize_scalar(
        lambda v: two_step_loss(a, 0, v), bounds=(0, 9), method="bounded", options={"xatol": 1e-12}
    )
    return math.sqrt(best.x), best.fun


def slope_at_zero(a: float, x: float, step: float = 1e-4) -> float:
    """Derivative of the two-step loss with respect to u^2 at u = 0, by a difference quotient."""
    low, mid, high = (two_step_loss(a, x, k * step) for k in range(3))
    return (4 * mid - 3 * low - high) / (2 * step)


class TwoGain:
    """Losses on x+ = ax + beta u + w with a constant hidden beta = +1 or -1, cost (x+)^2.

    State (x, eta) with x, eta >= 0; eta is half the log-odds of beta = 1. The table holds
    cosh(eta) * loss, for which one step back is a plain Gaussian mean. The noise integral is split
    where eta + uz = 0 and where ax + z = 0, because losses have kinks there.
    """

    top_x, top_eta, bend_x, bend_eta, fine = 11.0, 9.0, 0.35, 0.25, 6

    def __init__(self, a: float, n: int = 41):
        s = np.linspace(0, 1, n)
        self.a, self.n, self.s = a, n, s
        x = self.top_x * (self.bend_x * s + (1 - self.bend_x) * s * s)
        eta = self.top_eta * (self.bend_eta * s + (1 - self.bend_eta) * s * s)
        self.x, self.eta = (g.ravel() for g in np.meshgrid(x, eta, indexing="ij"))

    @staticmethod
    def place(value, top, bend):
        """Inverse of the grid map, as a number between 0 and 1."""
        share = np.minimum(np.abs(value), top) / top
        return (np.sqrt(bend**2 + 4 * (1 - bend) * share) - bend) / (2 * (1 - bend))

    def table(self, scaled):
        """The part of cosh(eta) * loss that is not (ax)^2 / cosh(eta), on a finer grid."""
        rest = scaled - (self.a * self.x) ** 2 / np.cosh(self.eta)
        spline = RectBivariateSpline(self.s, self.s, rest.reshape(self.n, self.n), s=0)
        s = np.linspace(0, 1, self.fine * (self.n - 1) + 1)
        return spline(s, s)

    def back(self, table, u, order=20):
        """cosh(eta) * (stage loss of u + mean later loss); table None means that nothing is left."""
        mean, cosh = self.a * self.x, np.cosh(self.eta)
        now = cosh * (mean + u * np.tanh(self.eta)) ** 2 + u * u / cosh
        if table is None:
            return now
        node, weight = np.polynomial.legendre.leggauss(order)
        kink = -self.eta / np.where(u != 0, u, 1e-300)
        cuts = np.sort(np.clip(np.stack([kink, -mean, 0 * u - 8, 0 * u + 8]), -8, 8), axis=0)
        half, mid = np.diff(cuts, axis=0) / 2, (cuts[1:] + cuts[:-1]) / 2
        z = mid[..., None] + half[..., None] * node
        x, eta = mean[:, None] + z, np.abs(self.eta[:, None] + u[:, None] * z)
        size = self.fine * (self.n - 1)
        spots = [
            size * self.place(x, self.top_x, self.bend_x),
            size * self.place(eta, self.top_eta, self.bend_eta),
        ]
        later = map_coordinates(table, spots, order=1, mode="nearest", prefilter=False)
        later = later * np.exp(-np.maximum(eta - self.top_eta, 0)) + (self.a * x) ** 2 / np.cosh(
            eta
        )
        mass = half[..., None] * weight * np.exp(-z * z / 2) * GAUSS
        return now + np.exp(-u * u / 2) * (mass * later).sum((0, 2))

    def best(self, table):
        """Minimizing controls: a scan of [-(ax + 1.6), 0], then three parabola steps."""
        width = self.a * self.x + 1.6
        value, u = np.full(width.size, np.inf), np.zeros(width.size)
        for j in range(25):
            trial = -width * j / 24
            cost = self.back(table, trial, 8)
            better = cost < value
            value[better], u[better] = cost[better], trial[better]
        return refine(lambda v: self.back(table, v, 12), u, width / 24)

    def run(self, steps: int):
        """For 1 to `steps` steps from x = 0 and equal odds: losses of the optimum, of certainty
        equivalence and of one rollout step on it, and the size of the optimal first control."""
        likelier = -self.a * self.x
        optimum = rollout = self.back(None, -self.a * self.x * np.tanh(self.eta))
        simple = self.back(None, likelier)
        rows = [(optimum[0], simple[0], rollout[0], 0.0)]
        for _ in range(steps - 1):
            ahead, behind, own = self.table(optimum), self.table(simple), self.table(rollout)
            u = self.best(ahead)
            optimum = self.back(ahead, u)
            rollout = self.back(own, self.best(behind))
            simple = self.back(behind, likelier)
            rows.append((optimum[0], simple[0], rollout[0], abs(u[0])))
        return rows


def refine(cost, u, step, rounds: int = 3):
    """Parabola steps for many one-dimensional minimizations at once."""
    for _ in range(rounds):
        low, mid, high = cost(u - step), cost(u), cost(u + step)
        bend = low - 2 * mid + high
        curved = bend > 0
        shift = np.clip((low - high) / (2 * np.where(curved, bend, 1)), -1, 1)
        u = u + step * np.where(curved, shift, np.where(low < high, -1, 1))
        step = step / 3
    return u


def entropy(eta):
    """Entropy of the belief, in nats, as a function of half the log-odds."""
    return np.log(2 * np.cosh(eta)) - eta * np.tanh(eta)


def o4_two_steps() -> None:
    """O4: two steps from equal odds; the slope of the loss at u = 0 and the onset of probing."""
    for a, size, loss in ((1, 0.484061, 0.906454), (0.75, 0.176583, 0.560626)):
        u, value = two_steps(a)
        check(f"O4 a = {a}: best |u|", u, size, 1e-6)
        check(f"O4 a = {a}: loss", value, loss, 1e-6)
    check("O4 a = 0.70: best |u| is 0", two_steps(0.70)[0], 0, 1e-5)
    holds("O4 a = 0.71: best |u| is positive", two_steps(0.71)[0] > 0.01, two_steps(0.71)[0])
    for a, x in ((1, 0), (0.5, 3), (0.3, 10)):
        slope = 1 - a * a * (2 + a * a * x * x)
        check(
            f"O4 a = {a}, x = {x}: slope of the loss in u^2 at 0", slope_at_zero(a, x), slope, 1e-5
        )
    edge = brentq(lambda x: slope_at_zero(0.3, x), 5, 15)
    check("O4 a = 0.3: with two steps to go a probe pays only beyond |x|", edge, 10.06, 5e-3)


def o5_to_o7_two_gains() -> None:
    """O5: three steps. O6: four controllers. O7: the bounds of Theorem 17.4 and Lemma 17.2."""
    one, half = TwoGain(1.0).run(20), TwoGain(0.5).run(20)
    check("O4 a = 1: the recursion gives the loss of the formula", one[1][0], 0.906454, 2e-5)
    check("O5 a = 1, three steps: best |u|", one[2][3], 0.749, 1e-3)
    check("O5 a = 1, three steps: loss", one[2][0], 1.7003, 2e-4)
    check("O5 a = 1/2, two steps: best |u| is 0", half[1][3], 0, 1e-3)
    check("O5 a = 1/2, three steps: best |u|", half[2][3], 0.130, 1e-3)
    check("O5 a = 1/2, three steps: loss", half[2][0], 0.5590, 1e-4)
    names = ("optimum", "certainty equivalence", "rollout")
    for steps, rows, name, expected in (
        (10, one, "a = 1", (2.391, 4.822, 2.49)),
        (20, one, "a = 1", (2.394, 4.855, 2.49)),
        (20, half, "a = 1/2", (1.855, 2.625, 1.91)),
    ):
        for who, value, target in zip(names, rows[steps - 1][:3], expected, strict=True):
            digits = 5e-3 if who == "rollout" else 1.5e-3  # rollout moves by 1e-3 between grids
            check(f"O6 {name}, {steps} steps: {who}", value, target, digits)
    check("O6 a = 1, 20 steps: |u| of the first optimal control", one[19][3], 0.94, 0.006)
    share = (one[19][2] - one[19][0]) / (one[19][1] - one[19][0])
    check("O6 a = 1, 20 steps: excess that rollout leaves", share, 0.04, 0.005)
    for a, steps, expected in ((Fr(1), 10, Fr(45)), (Fr(1), 20, Fr(190))):
        second, loss = Fr(0), Fr(0)  # the cautious law never acts from equal odds
        for _ in range(steps):
            second = a * a * second + 1
            loss += second - 1
        exact(f"O6 a = {a}, {steps} steps: cautious law", loss, expected)
    loss = sum((1 - 0.25**t) / 0.75 - 1 for t in range(1, 21))
    check("O6 a = 1/2, 20 steps: cautious law", loss, 6.222, 5e-4)

    constant = 4 / (math.sqrt(math.e) * (1 - 1 / math.sqrt(2)))
    check("O7 a = 1: lower bound 2 log 2", 2 * entropy(0.0), 1.386294, 1e-6)
    check("O7 a = 1: upper bound 2 c", 2 * constant, 16.5666, 5e-5)
    room = min(one[19][0] - 2 * entropy(0.0), 2 * constant - one[19][1])
    holds("O7 a = 1: losses of O6 after 20 steps lie between the bounds", room > 0, room)
    worst, gap = math.inf, 0.0
    for eta in (0.0, 0.3, 1.0, 2.5):
        for u in (0.2, 0.9, 2.0):

            def later(f, size, eta=eta):
                """Mean of f(eta+) after a control of this size, by the formula of Proposition 17.1."""
                return (
                    math.exp(-size * size / 2)
                    * expect(lambda z: math.cosh(eta + size * z) * f(eta + size * z))
                    / math.cosh(eta)
                )

            drop = 2 * (entropy(eta) - later(entropy, u))
            doubt = quad(lambda v: later(lambda h: math.cosh(h) ** -2, math.sqrt(v)), 0, u * u)[0]
            gap = max(gap, abs(drop - doubt))
            worst = min(worst, u * u / math.cosh(eta) ** 2 - drop)
    check("O7 Lemma 17.2: largest error of the identity, 12 cases", gap, 0, 1e-8)
    holds("O7 Lemma 17.2: the bound on the entropy drop holds", worst > 0, worst)
    eta = np.linspace(0, 12, 4001)
    slack = math.log(2) / np.cosh(eta[1:]) - entropy(eta[1:])
    holds("O7 Lemma 17.2: entropy at most log 2 * sech", slack.min() > 0, slack.min())


# --- turn-off --------------------------------------------------------------------------------------


def log_moment(y: float) -> float:
    """E log|y + z| from its derivative exp(-y^2/2) int_0^y exp(s^2/2) ds and its value at 0."""
    rise = quad(lambda s: math.sqrt(2) * dawsn(s / math.sqrt(2)), 0, y, epsabs=1e-13)[0]
    return -(np.euler_gamma + math.log(2)) / 2 + rise


def growth(noise: float, a: float) -> float:
    """chi(a, noise) = E log|a (1 + z/noise)|."""
    return math.log(abs(a) / noise) + log_moment(noise)


def o8_critical_noise() -> None:
    """O8: the growth rate chi(a, noise) of a small estimate, and its zero in the noise."""
    direct = expect(lambda z: math.log(abs(0.9 * (1 + z / 0.55))), -0.55)
    check("O8 chi(0.9, 0.55): two routes agree", growth(0.55, 0.9), direct, 1e-9)
    for noise, value in ((0.50, 0.0726), (0.54, 0.0146), (0.56, -0.0118), (0.60, -0.0600)):
        check(
            f"O8 chi(0.9, {noise}), Table 4.1 of the 1971 report", growth(noise, 0.9), value, 5e-5
        )
    for a, value in ((0.5, 0.274999), (0.9, 0.550923), (1.0, 0.642658)):
        critical = brentq(growth, 0.1, 1.2, args=(a,))
        check(f"O8 critical noise for a = {a}", critical, value, 1e-6)


def o9_turn_off() -> None:
    """O9: the whole loop, a = 0.9, 2,000 runs of 4,000 steps from the estimate 0.1."""
    rng = np.random.default_rng(17)
    for noise, low, high in ((0.5, 0.0, 0.01), (0.6, 0.985, 1.0), (0.7, 0.999, 1.0)):
        estimate, spread = np.full(2000, 0.1), np.ones(2000)
        gain = 0.1 + rng.standard_normal(2000)
        for _ in range(4000):
            u = estimate / (estimate**2 + spread)
            y = gain * u + noise * rng.standard_normal(2000)
            scale = noise**2 + spread * u * u
            estimate = 0.9 * (estimate + spread * u / scale * (y - estimate * u))
            spread = 1 + 0.81 * noise**2 * spread / scale
            gain = 0.9 * gain + rng.standard_normal(2000)
        share = np.mean(abs(estimate) < 1e-30)
        name = f"O9 noise {noise}: share with |estimate| < 1e-30 in [{low}, {high}]"
        holds(name, low <= share <= high, share)


# --- a sign that may flip --------------------------------------------------------------------------


class Switching:
    """Loss per step on x+ = ax + beta u + w when beta = +1 or -1 flips with probability h.

    State (x, m) with x >= 0 and 0 <= m <= q = 1 - 2h, where m is the mean of beta given the data.
    The unknown is the relative value divided by 1 + x^2, constant beyond the largest x. A policy is
    evaluated by one linear system with cubic interpolation, and improved by policy iteration.
    """

    def __init__(self, a, h, nx=60, nm=21, top=1e3, dz=0.25):
        self.a, self.h, self.q, self.nx, self.nm, self.top = a, h, 1 - 2 * h, nx, nm, top
        self.rise = math.log(top) + 0.6
        x = top * np.sinh(self.rise * np.linspace(0, 1, nx)) / math.sinh(self.rise)
        m = self.q * np.sin(np.pi / 2 * np.linspace(0, 1, nm))
        self.x, self.m = (g.ravel() for g in np.meshgrid(x, m, indexing="ij"))
        self.z = np.arange(-7.5, 7.5 + dz / 2, dz)
        self.w = np.exp(-self.z**2 / 2) / np.exp(-self.z**2 / 2).sum()
        self.system = np.empty((nx * nm, nx * nm))  # one buffer for all evaluations

    def row(self, x):
        """Grid coordinate of |x|."""
        share = np.minimum(np.abs(x), self.top) * (math.sinh(self.rise) / self.top)
        return np.arcsinh(share) * ((self.nx - 1) / self.rise)

    def column(self, eta):
        """Grid coordinate of |m| = q tanh|eta|."""
        return np.arctan(np.tanh(np.abs(eta) / 2)) * (4 / np.pi * (self.nm - 1))

    def moves(self, u, stride=1):
        """Next x, artanh of the belief before the flip, probability; axes state, sign, noise."""
        sign = np.array([1.0, -1.0])[:, None]
        seen = sign * u[:, None, None] + self.z[::stride]
        eta = np.arctanh(np.clip(self.m, 0, 1 - 1e-15))[:, None, None] + u[:, None, None] * seen
        mass = self.w[::stride] / self.w[::stride].sum()
        chance = (1 + sign * self.m[:, None, None]) / 2 * mass
        return self.a * self.x[:, None, None] + seen, eta, chance

    def growth(self, u):
        """The least factor f in E (x+)^2 = 1 + f x^2 over the states with x > 0."""
        after, _, chance = self.moves(u)
        away = self.x > 0
        excess = (chance * after**2).sum((1, 2)) - 1
        return (excess[away] / self.x[away] ** 2).min()

    def stage(self, u):
        """Mean of (x+)^2 - 1."""
        return (self.a * self.x) ** 2 + 2 * self.a * self.x * u * self.m + u * u

    def evaluate(self, *controls):
        """Loss per step and relative value of a policy that draws one of the controls each time."""
        scale, cost = 1 / (1 + self.x**2), 0.0
        self.system[:] = 0
        np.fill_diagonal(self.system, 1)
        for u in controls:
            x, eta, chance = self.moves(u)
            mass = chance * (1 + x * x) * scale[:, None, None] / len(controls)
            subtract_transitions(self.system, self.row(x), self.column(eta), mass, self.nx, self.nm)
            cost = cost + self.stage(u) / len(controls)
        self.system[:, 0] = scale  # unknown 0 is the loss per step, since the value at 0 is 0
        solution = solve_in_place(self.system, scale * cost)
        loss, solution[0] = solution[0], 0.0
        return loss, solution.reshape(self.nx, self.nm)

    def one_step(self, value, u, stride=1):
        """Stage loss plus mean later value, with linear interpolation."""
        x, eta, chance = self.moves(u, stride)
        spots = [self.row(x), self.column(eta)]
        later = map_coordinates(value, spots, order=1, mode="nearest", prefilter=False)
        return self.stage(u) + (chance * later * (1 + x * x)).sum((1, 2))

    def optimum(self):
        """Policy iteration, started from the floored cautious law with a small push added."""
        drift = self.a * self.x
        u = -drift * np.maximum(self.m, self.q / 2) - (1 - self.m) / 2
        trials = [-drift * c for c in np.arange(0, 1.31, 0.1)]
        trials += [np.full(drift.size, -c) for c in np.arange(0, 3, 0.2)]
        old = math.inf
        for sweep in range(9):
            loss, value = self.evaluate(u)
            if abs(old - loss) < 1e-4 * loss:
                return loss, u.reshape(self.nx, self.nm)
            old = loss
            if sweep < 2:
                best = self.one_step(value, u)
                for trial in trials:
                    cost = self.one_step(value, trial, 2)
                    better = cost < best
                    best, u = np.where(better, cost, best), np.where(better, trial, u)
            step = (0.1 if sweep < 2 else 0.03) * (1 + drift)
            u = refine(lambda v, value=value: self.one_step(value, v), u, step)
        raise RuntimeError("policy iteration did not converge")

    def simulate(self, table, runs, steps, rng):
        """Mean of (x+)^2 - 1 for each run from x = 0; table None means certainty equivalence."""
        x, m, total = np.zeros(runs), np.zeros(runs), np.zeros(runs)
        beta = rng.choice([-1.0, 1.0], runs)
        for _ in range(steps):
            side = np.where(m >= 0, 1.0, -1.0) * np.where(x >= 0, 1.0, -1.0)
            if table is None:
                u = -self.a * np.abs(x) * side
            else:
                spots = [self.row(x), self.column(np.arctanh(np.abs(m) / self.q))]
                size = map_coordinates(table, spots, order=1, mode="nearest", prefilter=False)
                u = side * size * np.maximum(np.abs(x) / self.top, 1)
            seen = beta * u + rng.standard_normal(runs)
            x = self.a * x + seen
            total += x * x - 1
            m = self.q * np.tanh(np.arctanh(m) + u * seen) * (1 - 1e-15)
            beta = np.where(rng.random(runs) < self.h, -beta, beta)
        return total / steps


def subtract_transitions(system, row, column, mass, nx, nm):
    """Subtract the matrix that sends grid values to sums of mass * (cubic interpolation)."""
    i, along = lagrange(row, nx)
    j, across = lagrange(column, nm)
    n, flat = len(mass), system.reshape(-1)
    first = np.arange(n).reshape(-1, *[1] * (mass.ndim - 1)) * n + i * nm + j
    for p in range(4):
        for r in range(4):
            cells, weights = first + p * nm + r, mass * along[p] * across[r]
            np.subtract.at(flat, cells.ravel(), weights.ravel())


def solve_in_place(system, right):
    """Solve system * y = right without a copy of the matrix, which is overwritten."""
    return lu_solve(lu_factor(system.T, overwrite_a=True), right, trans=1)


def lagrange(t, n):
    """First index and weights of cubic interpolation on 0, ..., n - 1."""
    t = np.clip(t, 0, n - 1)
    i = np.clip(np.floor(t).astype(np.int64) - 1, 0, n - 4)
    r = t - i
    weights = (
        -(r - 1) * (r - 2) * (r - 3) / 6,
        r * (r - 2) * (r - 3) / 2,
        -r * (r - 1) * (r - 3) / 2,
        r * (r - 1) * (r - 2) / 6,
    )
    return i, weights


def o10_limits_and_drift() -> None:
    """O10: the two limits at a = 1.2; the drift inequalities in the proof of Theorem 17.7."""
    a2 = Fr(6, 5) ** 2
    exact("O10 a = 1.2: 4 a^2 h = 1 at h", 1 / (4 * a2), Fr(25, 144))
    root = 0.5 - math.sqrt(11) / 12
    check(
        "O10 a = 1.2: 4 a^2 h (1-h) = 1 at h = 1/2 - sqrt(11)/12",
        4 * 1.44 * root * (1 - root),
        1,
        1e-12,
    )
    check("O10 the same as a decimal", root, 0.223615, 5e-7)
    for h, steps in ((Fr(9, 50), 400), (Fr(11, 50), 10_000)):
        kappa = float(4 * a2 * h * (1 - h))
        stay, flip = float(1 - h), float(h)
        m1, m2 = 1.0, 2.0  # Riccati-like equations of Xue and Guo for this plant, iterated
        for _ in range(steps):
            m1, m2 = (
                1 + kappa * m1 * m2 / (stay * m1 + flip * m2),
                1 + kappa * m1 * m2 / (flip * m1 + stay * m2),
            )
        limit = 1 / (1 - kappa)
        check(
            f"O10 h = {float(h)}: published equations, both unknowns are 1/(1-kappa)",
            m1,
            limit,
            1e-6 * limit,
        )
        check(f"O10 h = {float(h)}: the second unknown", m2, limit, 1e-6 * limit)
    plant = Switching(1.2, 0.05)
    after, _, chance = plant.moves(-1.2 * plant.x)
    fourth = (chance[-1] * (after[-1] / plant.x[-1]) ** 4).sum()  # x = 1000 and the surest belief
    check("O10 (1.2, 0.05): 16 a^4 h, growth of E x^4 for the likelier sign", fourth, 1.659, 5e-4)
    for a, h, likelier in (
        (1.2, 0.17, True),
        (3.0, 0.02, True),
        (1.2, 0.18, False),
        (3.0, 0.02, False),
    ):
        name = f"O10 ({a}, {h}), {'certainty equivalence' if likelier else 'floored law'}"
        ratio, slack = drift_inequalities(a, h, likelier)
        holds(f"{name}: P(weak belief) / its bound", ratio < 1, ratio)
        holds(f"{name}: drift inequalities", slack > 0, slack)


def drift_inequalities(a, h, likelier) -> tuple[float, float]:
    """Last display in the proof of Theorem 17.7, on a grid of states with x > 0 and m >= 0.

    Returns the largest ratio of the probability of a weak belief to its bound, and the least slack
    of the two inequalities. After a step the belief is weak for noises in an interval, so the mean
    of V needs only the normal distribution function.
    """
    q = 1 - 2 * h
    floor = 1.0 if likelier else q / 2
    lowest = 1 - 1 / (2 * a * a) if likelier else math.sqrt(max(1 - 1 / (a * a), 0))
    edge = (max(lowest, 0.0 if likelier else floor) + q) / 2  # m_1 of the proof
    c = 1 - (2 * a * a * (1 - edge) if likelier else a * a * (1 - edge**2))
    if c <= 0:
        raise ValueError("the proof needs kappa_1 < 1")
    k, reach = 2 * a * a, math.atanh(edge / q)
    slope = 8 * a * reach / floor  # C_1 of the proof
    beliefs = np.concatenate([np.linspace(0, q, 101), [edge - 1e-9, edge]])
    x, m = np.meshgrid(np.geomspace(1e-3, 1e4, 281), beliefs)
    u = -a * x * (1.0 if likelier else np.maximum(m, floor))
    mean, ratio = 0.0, 0.0
    for beta in (1, -1):
        centre = a * x + beta * u
        low, high = ((side * reach - np.arctanh(m)) / u - beta * u for side in (1, -1))
        weak = ndtr(high) - ndtr(low)
        ratio = max(ratio, (weak * floor * a * x / reach).max())
        mean += (1 + beta * m) / 2 * (centre**2 + 1 + k * second_moment(centre, low, high))
    value = x * x * (1 + k * (m < edge))
    first = value - c * x * x + k * slope * x + 1 + 2 * k
    second = (1 - c / (2 * (1 + k))) * value + 1 + 2 * k + (k * slope) ** 2 / (2 * c)
    return ratio, min((first - mean).min(), (second - first).min())


def second_moment(centre, low, high):
    """E (centre + w)^2 over the event low < w < high, for a standard normal w."""
    ends = [np.clip(end, -40, 40) for end in (low, high)]
    bells = [np.exp(-end * end / 2) * GAUSS for end in ends]
    inside = ndtr(ends[1]) - ndtr(ends[0])
    edges = (2 * centre + ends[0]) * bells[0] - (2 * centre + ends[1]) * bells[1]
    return (centre * centre + 1) * inside + edges


LOSSES = {  # (a, h): 4 a^2 h, kappa; losses of the optimum, of certainty equivalence, of the floored
    # cautious law and of the best fixed gain
    (0.8, 0.05): (0.128, 0.122, 0.5235, 0.573, 0.711, 1.778),
    (1.0, 0.01): (0.04, 0.040, 0.214, 0.240, 0.258, math.inf),
    (1.0, 0.05): (0.2, 0.19, 0.760, 0.873, 1.075, math.inf),
    (1.2, 0.01): (0.058, 0.057, 0.270, 0.313, 0.314, math.inf),
    (1.2, 0.05): (0.288, 0.274, 1.063, 1.292, 1.504, math.inf),
    (1.2, 0.15): (0.864, 0.734, 5.20, 12.03, 7.13, math.inf),
    (1.2, 0.18): (1.037, 0.850, 9.91, math.inf, 13.10, math.inf),
}


def o11_to_o13_switching() -> None:
    """O11: losses per step. O12: a dither on certainty equivalence. O13: finite evaluations."""
    gains = np.linspace(-1.5, 1.5, 61).tolist()
    for (a, h), (wrong, doubt, best, simple, floored, fixed) in LOSSES.items():
        plant = Switching(a, h)
        drift, name = a * plant.x, f"O11 ({a}, {h})"
        likely, least = plant.growth(-drift), plant.growth(-drift * plant.m)
        check(f"{name}: 4 a^2 h, growth of E x^2 for the likelier sign", likely, wrong, 5e-4)
        check(f"{name}: kappa, growth of E x^2 for the cautious control", least, doubt, 5e-4)
        loss, table = plant.optimum()
        check(f"{name}: optimum", loss, best, 2e-3 * max(best, 0.5))
        if math.isfinite(simple):
            value = plant.evaluate(-drift)[0]
            check(f"{name}: certainty equivalence", value, simple, 2e-3 * simple)
        else:
            holds(f"{name}: certainty equivalence, growth factor at least 1", likely >= 1, likely)
        law = -drift * np.maximum(plant.m, plant.q / 2)
        check(f"{name}: cautious law with a floor", plant.evaluate(law)[0], floored, 2e-3 * floored)
        margin = loss - least / (1 - least)
        holds(f"{name}: optimum minus the bound kappa/(1 - kappa)", margin > 0, margin)
        if math.isfinite(fixed):
            value = min(fixed_gain(a, h, gain) for gain in gains)
            check(f"{name}: best of 61 fixed gains", value, fixed, 5e-4)
        else:
            value = 1 + min(fixed_gain(a, h, gain, 500) for gain in gains)
            holds(f"{name}: 61 fixed gains, least E x^2 after 500 steps", value >= 500, value)
        if (a, h) == (1.0, 0.05):
            for size, target in ((0.1, 0.883), (0.3, 0.963), (0.5, 1.130)):
                value = plant.evaluate(-drift + size, -drift - size)[0]
                check(f"O12 {(a, h)}: random dither of size {size}", value, target, 2e-3)
    rng = np.random.default_rng(100)
    groups = 600
    simple = plant.simulate(None, 100 * groups, 200, rng).reshape(groups, 100).mean(1)
    optimal = plant.simulate(table, 100 * groups, 200, rng).reshape(groups, 100).mean(1)
    check("O13 median of the evaluations, certainty equivalence", np.median(simple), 9.7, 0.7)
    check("O13 median of the evaluations, optimum", np.median(optimal), 7.1, 0.5)
    check(
        "O13 share with certainty equivalence below 2 * 9.91", np.mean(simple < 19.82), 0.88, 0.05
    )
    check(
        "O13 share with certainty equivalence below the optimum",
        np.mean(simple < optimal),
        0.22,
        0.06,
    )
    check("O11 (1/2, 1/20): average cost with K = 1/2", 1 + fixed_gain(0.5, 0.05, 0.5), 11, 1e-9)
    check("O11 (1/2, 1/20): average cost with K = 0", 1 + fixed_gain(0.5, 0.05, 0.0), 4 / 3, 1e-9)


def fixed_gain(a, h, gain, steps=4000) -> float:
    """E x^2 - 1 after many steps under u = -Kx, by the recursion for E x^2 and E beta x^2."""
    second = cross = 0.0
    square = a * a + gain * gain
    for _ in range(steps):
        second, cross = (
            square * second - 2 * a * gain * cross + 1,
            (1 - 2 * h) * (square * cross - 2 * a * gain * second),
        )
    return second - 1


# --- regret ----------------------------------------------------------------------------------------


def o14_lock_in(nx: int = 36, nd: int = 45, order: int = 60) -> None:
    """O14: probability that D_t = sum_(s<t) (x_s^2 - 2 x_s x_(s+1)) ever becomes negative."""
    top_x, top_d = 7.0, 80.0
    grid_x = top_x * np.linspace(0, 1, nx) ** 2
    grid_d = top_d * np.linspace(0, 1, nd) ** 3
    grid_x[0] = 1e-9
    x, d = (g.ravel() for g in np.meshgrid(grid_x, grid_d, indexing="ij"))
    node, weight = np.polynomial.legendre.leggauss(order)
    n = x.size
    last = np.minimum(8, (d + x * x) / (2 * x))  # a larger next state makes D negative
    survive, system = np.zeros(n), np.eye(n)
    for lo, hi in ((np.full(n, -8.0), np.minimum(last, 0)), (np.zeros(n), np.maximum(last, 0))):
        half = (hi - lo) / 2
        y = (hi + lo)[:, None] / 2 + half[:, None] * node
        mass = half[:, None] * weight * np.exp(-y * y / 2) * GAUSS
        after = np.maximum(d[:, None] + x[:, None] ** 2 - 2 * x[:, None] * y, 0)
        safe = after > top_d  # from there the probability of returning below 0 is negligible
        survive += (mass * safe).sum(1)
        row = np.sqrt(np.abs(y) / top_x) * (nx - 1)
        column = np.cbrt(np.minimum(after, top_d) / top_d) * (nd - 1)
        subtract_transitions(system, row, column, mass * ~safe, nx, nd)
    never = solve_in_place(system, survive).reshape(nx, nd)[:, 0]
    y = 4 + 4 * node
    i, along = lagrange(np.sqrt(y / top_x) * (nx - 1), nx)
    first = sum(never[i + p] * along[p] for p in range(4))
    locked = 1 - 2 * (4 * weight * np.exp(-y * y / 2) * GAUSS * first).sum()
    after_one = expect(lambda x: ndtr(-abs(x) / 2), 0.0)  # x_1 beyond x_0 / 2
    check("O14 wrong model chosen after one step", after_one, 0.352416, 5e-7)
    closed = 0.5 - math.atan(0.5) / math.pi
    check("O14 the same, 1/2 - arctan(1/2)/pi", after_one, closed, 1e-10)
    check("O14 wrong model kept for ever", locked, 0.5422, 6e-5)
    p = Fr(2)
    exact("O14 model (1, 1): P = 2 solves the Riccati equation", 1 + p - p * p / (2 + p), p)
    exact("O14 model (1, 1): gain", p / (2 + p), Fr(1, 2))
    variance = 1 / (1 - Fr(1, 4))
    exact("O14 average cost of the runs that keep it", variance * (1 + 2 * Fr(1, 4)), Fr(2))


def riccati(a, b, q=1.0, r=1.0):
    """Gain of the optimal regulator of x+ = ax + bu with cost q x^2 + r u^2."""
    p = 1.0
    for _ in range(500):
        p = q + a * a * p * r / (r + b * b * p)
    return a * b * p / (r + b * b * p)


def o15_hidden_direction() -> None:
    """O15: dK/db along the models with the same closed loop, and with r close to 0."""
    gain, step = riccati(1, 1), 1e-5
    slope = (riccati(1 + gain * step, 1 + step) - riccati(1 - gain * step, 1 - step)) / (2 * step)
    check("O15 a = b = q = r = 1: slope sqrt 5 - 2", slope, math.sqrt(5) - 2, 1e-8)
    check("O15 the same as a decimal", slope, 0.2360679775, 1e-8)
    gain = riccati(1, 1, r=0.0)
    slope = (riccati(1 + gain * step, 1 + step, r=0) - riccati(1 - gain * step, 1 - step, r=0)) / (
        2 * step
    )
    check("O15 a = b = q = 1, r = 0: slope 0", slope, 0, 1e-8)


def main() -> None:
    o1_scalar_loop()
    o2_two_commands()
    o3_constant_and_variation()
    o4_two_steps()
    o5_to_o7_two_gains()
    o8_critical_noise()
    o9_turn_off()
    o10_limits_and_drift()
    o11_to_o13_switching()
    o14_lock_in()
    o15_hidden_direction()
    o16_speed_limit()
    print("all Week 17 oracles reproduced")


if __name__ == "__main__":
    main()
