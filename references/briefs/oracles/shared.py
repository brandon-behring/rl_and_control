"""Numbers on the two shared plants of the week briefs, and the three facts several weeks use.

Run: python references/briefs/oracles/shared.py
Every line recomputes a value from its definition and compares it with the value printed in
references/briefs/README.md. The script stops with a non-zero exit code at the first mismatch.
"""

from __future__ import annotations

import math
from fractions import Fraction as Fr

import numpy as np
from scipy.linalg import solve_discrete_are, solve_discrete_lyapunov

PHI = (1 + math.sqrt(5)) / 2


def check(label: str, computed: float, expected: float, tol: float) -> None:
    """Print one comparison and stop at the first one that fails."""
    ok = abs(computed - expected) <= tol
    print(
        f"{label:<58} {computed:.12g}  expected {expected:.12g}  tol {tol:.0e}  {'ok' if ok else 'MISMATCH'}"
    )
    if not ok:
        raise SystemExit(1)


def riccati_scalar(p, a, b=1, q=1, r=1, g=1):
    """One step of the scalar Riccati map with discount g."""
    return q + g * a * a * p - (g * a * b * p) ** 2 / (r + g * b * b * p)


def gain_scalar(p, a, b=1, r=1, g=1):
    """Gain K of u = -Kx for the quadratic value p x^2."""
    return g * a * b * p / (r + g * b * b * p)


def simulate_cost(a: float, k: float, steps: int = 400) -> float:
    """Undiscounted cost of u = -kx on x+ = ax + u from x = 1, by simulation."""
    x, total = 1.0, 0.0
    for _ in range(steps):
        u = -k * x
        total += x * x + u * u
        x = a * x + u
    return total


def p1() -> None:
    """P1: x+ = ax + u with cost x^2 + u^2."""
    for a, p_exact, k_exact in ((1, PHI, 1 / PHI), (2, 2 + math.sqrt(5), PHI)):
        p = 0.0
        for _ in range(200):
            p = riccati_scalar(p, a)
        k = gain_scalar(p, a)
        check(f"P1 a={a}: P by value iteration", p, p_exact, 1e-12)
        check(f"P1 a={a}: P by simulating the loop", simulate_cost(a, k), p_exact, 1e-12)
        check(f"P1 a={a}: K", k, k_exact, 1e-12)
        check(f"P1 a={a}: closed-loop multiplier a - K = phi^-2", a - k, PHI**-2, 1e-12)
        # Kalman predictor with unit noises: iterate update and prediction of the error variance.
        sigma = 0.0
        for _ in range(200):
            sigma = a * a * (sigma - sigma**2 / (sigma + 1)) + 1
        check(f"P1 a={a}: variance of the Kalman predictor = P", sigma, p_exact, 1e-12)
        check(
            f"P1 a={a}: gain of the Kalman predictor = K", a * sigma / (sigma + 1), k_exact, 1e-12
        )


def p1_horizon() -> None:
    """P1, a = 2: multiplier of the receding-horizon loop without terminal cost, N = 1..6."""
    expected = [Fr(2), Fr(1), Fr(1, 2), Fr(2, 5), Fr(5, 13), Fr(13, 34)]
    p = Fr(0)
    for n, want in enumerate(expected, start=1):
        got = 2 - gain_scalar(p, 2)
        if got != want:
            raise SystemExit(f"P1 horizon {n}: {got} != {want}")
        print(f"{f'P1 a=2, horizon N={n}: loop multiplier':<58} {got}  exact")
        p = riccati_scalar(p, 2)


def p2() -> None:
    """P2: double integrator of chapters 13 and 15; gain, trace of P, and stale information."""
    a = np.array([[1.0, 1.0], [0.0, 1.0]])
    b = np.array([[0.5], [1.0]])
    q, r = np.eye(2), np.eye(1)
    p = solve_discrete_are(a, b, q, r)
    k = np.linalg.solve(r + b.T @ p @ b, b.T @ p @ a)
    check("P2: K_1", k[0, 0], 0.434483, 5e-7)
    check("P2: K_2", k[0, 1], 1.028466, 5e-7)
    closed = a - b @ k
    # The same trace from the cost of the closed loop, without the Riccati equation.
    p_lyap = solve_discrete_lyapunov(closed.T, q + k.T @ r @ k)
    check("P2: tr P from the closed-loop cost", float(np.trace(p_lyap)), 4.954584418273, 1e-9)
    # Fact 2: average cost with a delay of d steps, against a stationary covariance.
    pbar = p.copy()
    for d, want in enumerate((4.954584, 11.557754, 23.895126, 43.966702)):
        check(f"P2: J_{d} by the recursion Q + A'PA", float(np.trace(pbar)), want, 5e-7)
        check(f"P2: J_{d} by the stationary covariance", delayed_cost(a, b, q, r, k, d), want, 5e-7)
        pbar = q + a.T @ pbar @ a


def delayed_cost(a, b, q, r, k, d: int) -> float:
    """Average cost of u_t = -K E[x_t | x_(t-d)] with unit noise, from a Lyapunov equation.

    The predictor error is e_t = sum_{i<d} A^i w_(t-1-i), and x_t = xhat_t + e_t, where xhat_t
    is driven by A^d w_(t-1-d) and follows the closed loop. The two parts are independent.
    """
    n = a.shape[0]
    closed = a - b @ k
    err = sum(
        (np.linalg.matrix_power(a, i) @ np.linalg.matrix_power(a, i).T for i in range(d)),
        np.zeros((n, n)),
    )
    ad = np.linalg.matrix_power(a, d)
    pred = solve_discrete_lyapunov(closed, ad @ ad.T)
    return float(np.trace(q @ (pred + err)) + np.trace(k.T @ r @ k @ pred))


def open_loop_cov(a, steps: int):
    """Covariance of the state after `steps` open-loop steps with unit noise."""
    cov = np.zeros_like(a)
    for _ in range(steps):
        cov = a @ cov @ a.T + np.eye(a.shape[0])
    return cov


def fact2_plans() -> None:
    """Fact 2: plans of m steps, and a blind plan of N steps, on P2 with unit noise."""
    a = np.array([[1.0, 1.0], [0.0, 1.0]])
    b = np.array([[0.5], [1.0]])
    q, r = np.eye(2), np.eye(1)
    p = solve_discrete_are(a, b, q, r)
    k = np.linalg.solve(r + b.T @ p @ b, b.T @ p @ a)
    closed = a - b @ k
    delays = [delayed_cost(a, b, q, r, k, d) for d in range(5)]
    for m in (2, 3, 5):
        # Covariance of the state at the moments when a new plan is made.
        z = solve_discrete_lyapunov(np.linalg.matrix_power(closed, m), open_loop_cov(a, m))
        total = 0.0
        for j in range(m):
            nominal = np.linalg.matrix_power(closed, j)
            nominal = nominal @ z @ nominal.T
            total += np.trace(q @ (nominal + open_loop_cov(a, j)) + k.T @ r @ k @ nominal)
        check(f"P2: a new plan every {m} steps", float(total) / m, sum(delays[:m]) / m, 1e-9)
    noise = sum(np.trace(q @ open_loop_cov(a, t)) for t in range(4))
    noise += np.trace(p @ open_loop_cov(a, 4))
    check("P2: blind plan of 4 steps, cost of the noise", float(noise), sum(delays[:4]), 1e-9)


def moebius(p, a, b, q, r, s, g):
    """Scalar Riccati map with cross term s and discount g."""
    return q + g * a * a * p - (s + g * a * b * p) ** 2 / (r + g * b * b * p)


def moebius_slope(p, a, b, r, s, g):
    """g mu^2, with mu = a - bK the multiplier of the loop that p defines."""
    return g * (a - b * (s + g * a * b * p) / (r + g * b * b * p)) ** 2


def fact1() -> None:
    """Fact 1: F'(P) = gamma mu^2, and the slopes at the two fixed points multiply to one."""
    rng = np.random.default_rng(0)
    worst_slope = worst_product = 0.0
    used = 0
    for _ in range(4000):
        a, b, s = rng.normal(size=3)
        q, r, g = rng.uniform(0.2, 3.0), rng.uniform(0.2, 3.0), rng.uniform(0.3, 1.0)
        # Fixed points: g b^2 P^2 + (r - g b^2 q - g a^2 r + 2 g a b s) P + s^2 - q r = 0.
        c2 = g * b * b
        c1 = r - g * b * b * q - g * a * a * r + 2 * g * a * b * s
        disc = c1 * c1 - 4 * c2 * (s * s - q * r)
        if abs(b) < 0.1 or disc < 1e-3:
            continue
        roots = [(-c1 + sign * math.sqrt(disc)) / (2 * c2) for sign in (1, -1)]
        if min(abs(r + c2 * root) for root in roots) < 1e-3:
            continue
        used += 1
        h = 1e-6 * (1 + abs(roots[0]))
        up, down = (moebius(roots[0] + e, a, b, q, r, s, g) for e in (h, -h))
        slopes = [moebius_slope(root, a, b, r, s, g) for root in roots]
        worst_slope = max(worst_slope, abs((up - down) / (2 * h) - slopes[0]) / (1 + slopes[0]))
        worst_product = max(worst_product, abs(slopes[0] * slopes[1] - 1))
    check(f"Fact 1: slope, relative error, {used} problems", worst_slope, 0.0, 1e-6)
    check("Fact 1: product of the two slopes minus one", worst_product, 0.0, 1e-8)


def fact1_uses() -> None:
    """Fact 1 at work: a cycle, attenuation level (P1, a = 1), a fold, and the discount threshold."""
    # Week 16 at a = 1/2: x+ = (x + u) / 2, quadratic part of the cost (x + u/3)(2u - x).
    a, b, q, s, r = Fr(1, 2), Fr(1, 2), Fr(-1), Fr(5, 6), Fr(2, 3)
    double = -(r - b * b * q - a * a * r + 2 * a * b * s) / (2 * b * b)
    disc = (r - b * b * q - a * a * r + 2 * a * b * s) ** 2 - 4 * b * b * (s * s - q * r)
    loop = a - b * (s + a * b * double) / (r + b * b * double)
    if (double, disc, loop) != (Fr(-7, 3), 0, -1) or moebius(double, a, b, q, r, s, 1) != double:
        raise SystemExit("Week 16 double Riccati solution")
    print(f"{'Week 16 a=1/2: double Riccati solution, multiplier':<58} {double}, {loop}  exact")
    # Game Riccati equation P = 1 + P / (1 + (1 - 1/g2) P) at g2 = 21/5.
    g2, p = Fr(21, 5), Fr(7, 4)
    lam = 1 + (1 - 1 / g2) * p
    if 1 + p / lam != p or p / lam != Fr(3, 4):
        raise SystemExit("game Riccati values")
    print(f"{'P1 a=1, attenuation^2 = 21/5: P, K':<58} {p}, {p / lam}  exact")
    # Norm of the closed loop from w to (x, u), by a frequency sweep.
    mu, k = 0.25, 0.75
    w = np.linspace(0, math.pi, 200001)
    norm = np.max(np.sqrt(1 + k * k) / np.abs(np.exp(1j * w) - mu))
    check("P1 a=1: norm of the closed loop", float(norm), 5 / 3, 1e-9)
    # Smallest level with the largest gain 1 + a^2, for a = 1 and a = 2, by bisection.
    for a in (1, 2):
        check(f"P1 a={a}: smallest attenuation^2 = 1 + a^2", smallest_level(a), 1 + a * a, 1e-6)
    # Fold: a = 1/2, b = d = q = 1, r = 8.
    check("Fold plant: smallest attenuation^2", smallest_level(0.5, r=8.0), 8 / 3, 1e-6)
    # Discount threshold: the undiscounted loop of the discounted optimum is marginal at 1/3.
    lo, hi = 0.05, 0.99
    for _ in range(60):
        g = (lo + hi) / 2
        p = 0.0
        for _ in range(4000):
            p = riccati_scalar(p, 2, g=g)
        lo, hi = (g, hi) if 2 - gain_scalar(p, 2, g=g) > 1 else (lo, g)
    check("P1 a=2: discount below which the loop is unstable", hi, 1 / 3, 1e-9)


def smallest_level(a: float, r: float = 1.0) -> float:
    """Smallest g2 for which value iteration from zero stays admissible and converges."""

    def feasible(g2: float) -> bool:
        p = 0.0
        for _ in range(200000):
            if p >= g2:
                return False
            new = 1 + a * a * p / (1 + (1 / r - 1 / g2) * p)
            if new < 0:
                return False
            if abs(new - p) < 1e-14 * (1 + p):
                return True
            p = new
        return p < g2

    lo, hi = 1.0, 50.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if feasible(mid) else (mid, hi)
    return hi


def main() -> None:
    p1()
    p1_horizon()
    p2()
    fact2_plans()
    fact1()
    fact1_uses()
    for d, want in enumerate((PHI, PHI + 1, PHI + 2)):
        one = np.eye(1)
        k = np.array([[1 / PHI]])
        check(f"P1 a=1: J_{d} = phi + {d}", delayed_cost(one, one, one, one, k, d), want, 1e-9)
    print("all shared oracles reproduced")


if __name__ == "__main__":
    main()
