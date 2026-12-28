"""Numbers of the Week 20 brief: MPC on a wrong model, with a cost that makes it optimal.

Run: python references/briefs/oracles/w20_rl_tuned_mpc.py
The functions follow the rows O1 to O12 of the tables in references/briefs/w20_rl_tuned_mpc.md.
Each value is recomputed from its definition and compared with the printed one. The script stops
with a non-zero exit code at the first mismatch.

Plants: Example 20.1 is x+ = x + u with the model x+ = 2x + u. Example 20.2 is P1 with a = 2 and
the model a = 1. Example 20.3 is P2 with the input matrix beta B and the model input matrix B.
"""

from __future__ import annotations

import math
from fractions import Fraction as Fr

import numpy as np
from scipy.linalg import solve_discrete_are, solve_discrete_lyapunov
from scipy.optimize import brentq, least_squares, minimize, root

PHI = (1 + math.sqrt(5)) / 2
A = np.array([[1.0, 1.0], [0.0, 1.0]])
B = np.array([[0.5], [1.0]])
I2, ONE = np.eye(2), np.eye(1)


def check(label: str, computed: float, expected: float, tol: float) -> None:
    """Print one comparison and stop at the first one that fails."""
    ok = abs(computed - expected) <= tol
    print(
        f"{label:<72} {computed:.11g}  expected {expected:.11g}  tol {tol:.0e}  "
        f"{'ok' if ok else 'MISMATCH'}"
    )
    if not ok:
        raise SystemExit(1)


def claim(label: str, holds: bool) -> None:
    """Print one exact statement or inequality and stop if it is false."""
    print(f"{label:<72} {'ok' if holds else 'MISMATCH'}")
    if not holds:
        raise SystemExit(1)


def radius(matrix: np.ndarray) -> float:
    """Largest modulus of an eigenvalue."""
    return float(np.abs(np.linalg.eigvals(matrix)).max())


def riccati(a, b, q, r, g: float = 1.0, cross=None) -> tuple[np.ndarray, np.ndarray]:
    """Value matrix P and gain K of u = -Kx for discount g; cross is the block of 2 x'(cross)u."""
    root_g = math.sqrt(g)
    p = solve_discrete_are(root_g * a, root_g * b, q, r, s=cross)
    linear = g * b.T @ p @ a + (0 if cross is None else cross.T)
    return p, np.linalg.solve(r + g * b.T @ p @ b, linear)


def loop_cost(k: np.ndarray, beta: float, g: float = 1.0) -> float:
    """Discounted cost of u = -Kx on the true plant (A, beta B), averaged over x ~ N(0, I)."""
    closed = math.sqrt(g) * (A - beta * B @ k)
    if radius(closed) >= 1:
        return math.inf
    return float(np.trace(solve_discrete_lyapunov(closed.T, I2 + k.T @ k)))


def optimum(beta: float, g: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
    """Value matrix and gain of the true plant (A, beta B) with cost |x|^2 + u^2."""
    return riccati(A, beta * B, I2, ONE, g)


# ---------------------------------------------------------------------------------------------
# Finite processes
# ---------------------------------------------------------------------------------------------


def policy_iteration(p: np.ndarray, cost: np.ndarray, g: float) -> tuple[np.ndarray, np.ndarray]:
    """Optimal value and action value of a finite process, by exact linear solves."""
    states = np.arange(len(cost))
    policy = cost.argmin(1)
    while True:
        v = np.linalg.solve(np.eye(len(cost)) - g * p[states, policy], cost[states, policy])
        q = cost + g * p @ v
        better = q.argmin(1)
        if (q[states, better] >= q[states, policy] - 1e-13).all():
            return v, q
        policy = better


def o1_o2_finite_processes() -> None:
    """O1 (Theorem 20.1) and O2 (Proposition 20.2) on 400 random processes with random models."""
    rng = np.random.default_rng(20)
    matched_error, largest, compared = 0.0, 0.0, 0
    for trial in range(400):
        n, m = int(rng.integers(2, 8)), int(rng.integers(2, 5))
        g = float(rng.uniform(0.3, 0.95))
        states = np.arange(n)
        truth = rng.dirichlet(np.full(n, 0.5), size=(n, m))
        model = rng.dirichlet(np.full(n, 0.5), size=(n, m))
        if trial % 5 == 0:  # a model that ignores state and action
            model = np.zeros((n, m, n))
            model[:, :, 0] = 1.0
        elif trial % 5 < 3:  # a model that is partly right
            mix = rng.uniform()
            model = mix * truth + (1 - mix) * model
        cost = rng.normal(size=(n, m))
        v, q = policy_iteration(truth, cost, g)
        error = (truth - model) @ v  # the model-error operator applied to the optimal value
        matched, w = cost + g * error, v
        for _ in range(25):
            action_value = matched + g * model @ w
            w = action_value.min(1)
            matched_error = max(matched_error, np.abs(action_value - q).max(), np.abs(w - v).max())
        eps, w = (error.max() - error.min()) / 2, v
        for horizon in range(1, 61):
            action_value = cost + g * model @ w
            w = action_value.min(1)
            if horizon in (1, 2, 5, 60):
                pick = action_value.argmin(1)
                own = np.linalg.solve(np.eye(n) - g * truth[states, pick], cost[states, pick])
                bound = 2 * g * eps * (1 - g**horizon) / (1 - g) ** 2
                largest = max(largest, float((own - v).max() - 1e-11) / bound)
                compared += 1
    check(
        "O1 matched cost: largest error of value and action value, N <= 25", matched_error, 0, 1e-12
    )
    claim(
        f"O2 unmodified cost: loss/bound at most {largest:.2f} in {compared} cases",
        largest < 1 and compared == 1600,
    )


def least(table: dict, state: str) -> Fr:
    """Smallest entry of a table of action values over the actions of one state."""
    return min(value for (at, _), value in table.items() if at == state)


def o1_infinite_values() -> None:
    """O1: Theorem 20.1 with discount 1 and infinite values, on random shortest-path problems.

    Costs are integers, so floating-point arithmetic is exact. State 0 is the goal.
    """
    rng = np.random.default_rng(2020)
    holds, inside, beyond_c = True, 0, 0
    for _ in range(300):
        n, m = int(rng.integers(3, 8)), int(rng.integers(2, 4))
        states = np.arange(n)
        truth, model = rng.integers(0, n, size=(2, n, m))
        cost = rng.integers(1, 10, size=(n, m)).astype(float)
        truth[0], model[0], cost[0] = 0, 0, 0.0
        lost = n - int(rng.integers(0, 3))  # the states from here on never reach the goal
        if lost < n:
            truth[lost:] = rng.integers(lost, n, size=(n - lost, m))
        v = np.where(states == 0, 0.0, np.inf)
        for _ in range(n):
            v = (cost + v[truth]).min(1)
        q = cost + v[truth]
        best, reached = q.argmin(1), np.isfinite(v[model])
        matched = np.where(reached, q - np.where(reached, v[model], 0), np.inf)
        always = np.isfinite(v)  # the model's path under the optimal policy stays finite for ever
        for _ in range(n):
            always = np.isfinite(v) & (reached & always[model])[states, best]
        member, w = np.isfinite(v), v
        for _ in range(8):
            ends_inside = reached & member[model]  # the hypothesis of (c)
            action_value = matched + np.where(reached, w[model], 0)
            w = action_value.min(1)
            member = np.isfinite(v) & ends_inside[states, best]
            chosen = (action_value == w[:, None]) & member[:, None]
            holds &= bool((action_value >= q).all() and (w >= v).all())  # (a)
            holds &= bool((action_value[states, best] == v)[member].all())  # (b)
            holds &= bool((w == v)[member].all() and (q == v[:, None])[chosen].all())  # (b)
            holds &= bool((action_value == q)[ends_inside].all())  # (c)
            inside += int(member.sum())
            beyond_c += int(((action_value != q) & reached & ~ends_inside)[always].sum())
    claim(f"O1 shortest paths: (a), (b), (c) hold, {inside} cases inside S_N", holds)
    claim("O1 shortest paths: a finite expected value alone does not give (c)", beyond_c > 0)


def o2_bound_is_attained() -> None:
    """O2: the three-state process in the proof of Proposition 20.2 attains the bound, exactly."""
    for g in (Fr(1, 2), Fr(9, 10), Fr(99, 100)):
        for horizon in (1, 2, 5, 40):
            eta = g * (1 - g**horizon) / (1 - g)  # with epsilon = 1
            cost = {("w", 1): Fr(0), ("w", 2): 2 * eta, ("L", 1): Fr(-1), ("H", 1): Fr(1)}
            model = {("w", 1): "H", ("w", 2): "L", ("L", 1): "L", ("H", 1): "H"}
            v = {"w": Fr(0), "L": Fr(-1), "H": Fr(1)}  # in truth every action leads to w
            q = {pair: cost[pair] + g * v["w"] for pair in cost}
            error = [v["w"] - v[model[pair]] for pair in cost]
            exact = all(least(q, x) == v[x] for x in v) and max(error) - min(error) == 2
            w = dict(v)
            for _ in range(horizon):
                scheme = {pair: cost[pair] + g * w[model[pair]] for pair in cost}
                w = {x: least(scheme, x) for x in v}
            tie = scheme["w", 1] == scheme["w", 2]
            loss = cost["w", 2] / (1 - g) - v["w"]  # the second action at every step
            bound = 2 * g * (1 - g**horizon) / (1 - g) ** 2
            claim(
                f"O2 discount {g}, N = {horizon}: a tie at w, and the loss is the bound",
                exact and tie and loss == bound,
            )


def o1_constant_model() -> None:
    """O1: P4 as a cost problem (staying in B costs -1), with a model that always predicts A."""
    g = Fr(9, 10)
    cost = {("A", "stay"): 0, ("A", "switch"): 0, ("B", "stay"): -1, ("B", "switch"): 0}
    after = {("A", "stay"): "A", ("A", "switch"): "B", ("B", "stay"): "B", ("B", "switch"): "A"}
    v = {"A": Fr(-9), "B": Fr(-10)}
    q = {pair: cost[pair] + g * v[after[pair]] for pair in cost}
    claim("O1 P4: the optimal costs are -9 and -10", all(least(q, x) == v[x] for x in v))
    claim(
        "O1 P4: the true action values are -8.1, -9, -10, -8.1",
        [*q.values()] == [Fr(-81, 10), -9, -10, Fr(-81, 10)],
    )
    matched = {pair: q[pair] - g * v["A"] for pair in q}
    claim(
        "O1 P4, matched costs 0, -9/10, -19/10, 0",
        [*matched.values()] == [0, Fr(-9, 10), Fr(-19, 10), 0],
    )
    w = dict(v)
    for _ in range(3):
        scheme = {pair: matched[pair] + g * w["A"] for pair in q}
        w = {x: least(scheme, x) for x in v}
        claim("O1 P4: the scheme returns the true action value", scheme == q)


# ---------------------------------------------------------------------------------------------
# Scalar examples
# ---------------------------------------------------------------------------------------------


def o3_example_1() -> None:
    """O3: Example 20.1, cost x^2 + 2u^2, exact fractions; both fixed points, drift, discount."""

    def cost(x, u):
        return x * x + 2 * u * u

    p = Fr(0)
    for _ in range(40):
        p = 1 + p - p * p / (2 + p)
    check("O3 truth: P by value iteration", float(p), 2, 1e-12)

    def matched(x, u):
        return cost(x, u) + 2 * Fr(x + u) ** 2 - 2 * Fr(2 * x + u) ** 2

    xx, uu = matched(1, 0), matched(0, 1)
    xu = (matched(1, 1) - xx - uu) / 2
    claim("O3 matched cost -5x^2 - 4xu + 2u^2", (xx, xu, uu) == (-5, -2, 2))

    def model_step(value):
        return xx + 4 * value - (xu + 2 * value) ** 2 / (uu + value)

    def model_gain(value):
        return (xu + 2 * value) / (uu + value)

    claim(
        "O3 fixed points 2 and 7 of the model's Riccati map",
        all(model_step(Fr(s)) == s for s in (2, 7)),
    )
    claim("O3 their gains 1/2 and 4/3", [model_gain(Fr(s)) for s in (2, 7)] == [Fr(1, 2), Fr(4, 3)])
    for value, slope in ((2, Fr(9, 4)), (7, Fr(4, 9))):
        h = Fr(1, 10**6)
        numeric = (model_step(value + h) - model_step(value - h)) / (2 * h)
        check(f"O3 slope at {value}: difference quotient", float(numeric), float(slope), 1e-9)
    x, total = 1.0, 0.0
    for _ in range(80):
        u = -4 / 3 * x
        total, x = total + cost(x, u), x + u
    check(
        "O3 cost of the gain 4/3 on the truth, relative to the optimum", total / 2, 41 / 16, 1e-12
    )
    value = 2.01
    for _ in range(80):
        value = model_step(value)
    check("O3 terminal weight 2.01, long horizon: value", float(value), 7, 1e-12)
    value, horizon = 1.99, 1
    while uu + value > 0:
        value, horizon = model_step(value), horizon + 1
    check("O3 terminal weight 1.99: first horizon with an unbounded problem", horizon, 8, 0)

    def discounted_value(g):
        value = 0.0
        for _ in range(3000):
            value = 1 + g * value - (g * value) ** 2 / (2 + g * value)
        return value

    def excess(g):
        value = g * discounted_value(g)
        return g * (2 - value / (2 + value)) ** 2 - 1

    check(
        "O3 discount below which the matched value attracts",
        brentq(excess, 0.1, 0.9),
        0.2969409,
        5e-8,
    )
    for g, returns in ((0.29, True), (0.30, False)):
        matched_value = discounted_value(g)
        s, value = g * matched_value, matched_value + 0.01
        for _ in range(5000):  # the matched cost is (1 - 3s)x^2 - 2s xu + 2u^2
            value = 1 - 3 * s + 4 * g * value - (2 * g * value - s) ** 2 / (2 + g * value)
        word = "returns to" if returns else "leaves"
        claim(
            f"O3 discount {g}: iteration from 0.01 above {word} the matched value",
            (abs(value - matched_value) < 1e-6) == returns,
        )


def o4_state_constraint() -> None:
    """O4: Example 20.1 with |x| <= 1: horizon 1 from x = 0.9, and the action value at (0, 1/2)."""
    for horizon in (1, 2, 5):  # the largest start whose model orbit under u = -x/2 stays in [-1, 1]
        x = Fr(1)
        for _ in range(horizon):
            x = x / (2 - Fr(1, 2))
        claim(f"O4 radius of S_{horizon} is (2/3)^{horizon}", x == Fr(2, 3) ** horizon)
    # On [-1, 1] the optimal value is 2x^2: the unconstrained loop x+ = x/2 stays inside.
    x = 0.9
    u = np.linspace(-x - 1, 1 - x, 200001)  # the true successor stays in [-1, 1]
    total = x * x + 2 * u * u + 2 * (x + u) ** 2
    check("O4 truth, x = 0.9: optimal input", u[total.argmin()], -0.45, 1e-5)
    check("O4 truth, x = 0.9: optimal value", total.min(), 1.62, 1e-9)
    total = np.where(np.abs(2 * x + u) <= 1 + 1e-12, total, np.inf)  # so does the model's
    check("O4 horizon 1, x = 0.9: first input", u[total.argmin()], -0.8, 1.1e-5)
    check("O4 horizon 1, x = 0.9: value", total.min(), 2.11, 2e-5)

    def matched(x, u):
        return x * x + 2 * u * u + 2 * (x + u) ** 2 - 2 * (2 * x + u) ** 2

    def rollout(inputs):
        states = [0.0]
        for v in (0.5, *inputs):
            states.append(2 * states[-1] + v)
        return np.array(states)

    def scheme(inputs):
        states, moves = rollout(inputs), (0.5, *inputs)
        return sum(matched(s, v) for s, v in zip(states, moves, strict=False)) + 2 * states[-1] ** 2

    def slack(inputs):
        states = rollout(inputs)
        true_next = states[:-1] + np.array([0.5, *inputs])
        return np.concatenate([1 - states, 1 + states, 1 - true_next, 1 + true_next])

    options = {"ftol": 1e-15, "maxiter": 500}
    found = minimize(
        scheme,
        [-0.5, -0.5],
        method="SLSQP",
        options=options,
        constraints={"type": "ineq", "fun": slack},
    )
    check(
        "O4 horizon 3 at (0, 1/2): action value minus the true one", found.fun - 1.0, 1 / 52, 1e-9
    )


def o5_example_2() -> None:
    """O5: Example 20.2, truth x+ = 2x + u, model x+ = x + u, cost x^2 + u^2."""
    s5 = math.sqrt(5)
    p = float(riccati(2 * ONE, ONE, ONE, ONE)[0][0, 0])

    def matched(x, u, storage=0.0):
        rotated = storage * x * x - storage * (x + u) ** 2
        return x * x + u * u + p * (2 * x + u) ** 2 - p * (x + u) ** 2 + rotated

    def blocks(storage):
        xx, uu = matched(1, 0, storage), matched(0, 1, storage)
        return np.array([[xx, (matched(1, 1, storage) - xx - uu) / 2], [0, uu]])

    for storage, want in ((0.0, (7 + 3 * s5, 2 + s5, 1.0)), (-2.0, (7 + 3 * s5, 4 + s5, 3.0))):
        m = blocks(storage)
        for name, got, expected in zip(
            ("xx", "xu", "uu"), (m[0, 0], m[0, 1], m[1, 1]), want, strict=True
        ):
            check(f"O5 storage {storage:g} x^2: coefficient {name}", got, expected, 1e-11)
        det = m[0, 0] * m[1, 1] - m[0, 1] ** 2
        check(f"O5 storage {storage:g} x^2: determinant", det, s5 if storage else -(2 + s5), 1e-10)
    for edge in (-1.0, -(2 + s5)):  # between these two storage coefficients the cost is definite
        m = blocks(edge)
        check(f"O5 storage {edge:.4g} x^2: determinant", m[0, 0] * m[1, 1] - m[0, 1] ** 2, 0, 1e-10)
    m = blocks(-2.0)
    gain = riccati(ONE, ONE, m[:1, :1], m[1:, 1:], cross=m[:1, 1:])[1][0, 0]
    check("O5 infinite-horizon gain of the definite cost on the model", gain, PHI, 1e-9)
    check("O5 matched cost of u = -4x, per x^2", matched(1.0, -4.0), 7 - 5 * s5, 1e-11)
    gains = [
        riccati(ONE, ONE, q * ONE, r * ONE)[1][0, 0]
        for q in np.geomspace(1e-4, 1e4, 25)
        for r in np.geomspace(1e-4, 1e4, 25)
    ]
    claim("O5 weights without cross term: every gain below 1, true loop above 1", max(gains) < 1)


# ---------------------------------------------------------------------------------------------
# Example 20.3: the double integrator with the input matrix beta B
# ---------------------------------------------------------------------------------------------


def matched_cost(beta: float, g: float) -> np.ndarray:
    """Matrix of the matched stage cost in (x, u), from its definition."""
    p = optimum(beta, g)[0]
    truth, model = np.hstack([A, beta * B]), np.hstack([A, B])
    return np.eye(3) + g * truth.T @ p @ truth - g * model.T @ p @ model


def weights_for(k: np.ndarray, g: float) -> tuple[float, np.ndarray, float]:
    """Weights (Q, r) whose infinite-horizon gain on the model is k, with the largest least eigenvalue.

    The value matrix X must satisfy g A'XB = K'(r + g B'XB). Scale r + g B'XB to 1. That leaves one
    free number in X, and Q = X + K'K - g A'XA is affine in it, so the least eigenvalue is concave.
    """
    c1, c2 = np.linalg.solve(g * A.T, k.T).ravel()

    def q_of(t):
        x = np.array([[2 * (c1 - t), t], [t, c2 - t / 2]])
        return x + k.T @ k - g * A.T @ x @ A, x

    lo, hi, ratio = -50.0, 50.0, (math.sqrt(5) - 1) / 2
    for _ in range(120):
        one, two = hi - ratio * (hi - lo), lo + ratio * (hi - lo)
        if np.linalg.eigvalsh(q_of(one)[0])[0] < np.linalg.eigvalsh(q_of(two)[0])[0]:
            lo = one
        else:
            hi = two
    q, x = q_of((lo + hi) / 2)
    return float(np.linalg.eigvalsh(q)[0]), q, float(1 - g * (B.T @ x @ B)[0, 0])


def frequency_margin(k: np.ndarray, g: float) -> float:
    """Minimum over |z| = 1 of |chi_loop|^2 - (det loop / det A) |chi_open|^2."""
    z = np.exp(1j * np.linspace(0, math.pi, 4001))
    loop, plant = math.sqrt(g) * (A - B @ k), math.sqrt(g) * A
    chi_loop = np.abs(z**2 - np.trace(loop) * z + np.linalg.det(loop)) ** 2
    chi_open = np.abs(z**2 - np.trace(plant) * z + np.linalg.det(plant)) ** 2
    return float((chi_loop - np.linalg.det(loop) / np.linalg.det(plant) * chi_open).min())


def o6_ranges() -> None:
    """O6: ranges of beta for the untuned gain, for a definite cost, and for weights alone."""
    for g, want in ((1.0, 1.9446439), (0.9, 2.0641419)):
        k0, scale = optimum(1.0, g)[1], math.sqrt(g)
        edge = brentq(lambda b, k=k0, c=scale: c * radius(A - b * B @ k) - 1, 1.5, 3, xtol=1e-13)
        check(f"O6 g={g:g}: the untuned gain has finite cost up to beta =", edge, want, 5e-8)
        below, above = loop_cost(k0, edge - 1e-3, g), loop_cost(k0, edge + 1e-3, g)
        claim(f"O6 g={g:g}: finite just below, infinite just above", below < math.inf == above)
    edge = brentq(lambda b: radius(A - B @ optimum(b)[1]) - 1, 0.2, 0.8, xtol=1e-13)
    check("O6 g=1: a definite cost with cross term exists above beta =", edge, 0.3539132, 5e-8)
    for b, grows in ((edge - 0.01, True), (edge + 0.01, False)):
        p = optimum(b)[0]
        m = matched_cost(b, 1.0)
        start = x = p + 1e-7 * np.ones((2, 2))
        for _ in range(60):  # value iteration on the model, from a slightly wrong terminal cost
            s = m[:2, 2:] + A.T @ x @ B
            x = m[:2, :2] + A.T @ x @ A - s @ s.T / (m[2, 2] + (B.T @ x @ B)[0, 0])
        moved = np.abs(x - p).max() > np.abs(start - p).max()
        word = "grows" if grows else "decays"
        claim(f"O6 g=1, beta={b:.4f}: a small error of the terminal cost {word}", moved == grows)
    for g, want in ((1.0, (0.9171414, 1.4612873)), (0.9, (0.9027475, 1.5869294))):
        for side, lo, hi, expected in (
            ("from", 0.6, 0.999, want[0]),
            ("up to", 1.001, 2.5, want[1]),
        ):
            edge = brentq(
                lambda b, g=g: np.linalg.eigvalsh(matched_cost(b, g))[0], lo, hi, xtol=1e-13
            )
            check(
                f"O6 g={g:g}: the matched cost is semidefinite {side} beta =", edge, expected, 5e-8
            )
    table = {
        1.0: (0.7549920, 1.2396697),
        0.95: (0.7330075, 1.2709509),
        0.9: (0.7074123, 1.3094670),
        0.8: (0.6408124, 1.4195399),
    }
    for g, (low, high) in table.items():
        edge = brentq(lambda b, g=g: np.linalg.det(A - B @ optimum(b, g)[1]), 0.4, 0.95, xtol=1e-13)
        check(f"O6 g={g:g}: weights suffice above beta =", edge, low, 5e-8)
        edge = brentq(lambda b, g=g: weights_for(optimum(b, g)[1], g)[0], 1.05, 1.7, xtol=1e-12)
        check(f"O6 g={g:g}: weights suffice up to beta =", edge, high, 5e-8)
        inside = np.linspace(low + 1e-5, high - 1e-5, 12)
        ok = all(frequency_margin(optimum(b, g)[1], g) > -1e-9 for b in inside)
        ok &= frequency_margin(optimum(high + 1e-3, g)[1], g) < 0
        claim(f"O6 g={g:g}: the frequency criterion gives the same upper end", ok)
    for b in np.linspace(0.76, 1.235, 9):
        k = optimum(b)[1]
        _, q, r = weights_for(k, 1.0)
        if np.abs(riccati(A, B, q, r * ONE)[1] - k).max() > 1e-8:
            raise SystemExit(f"O6: weights at beta = {b}")


def o6_criterion() -> None:
    """O6: the frequency criterion in both directions, on random models with 1 to 4 states."""
    rng = np.random.default_rng(6)
    circle = np.exp(1j * np.linspace(0, math.pi, 2001))

    def compare(a, b, k):
        """Characteristic polynomials of loop and model, d, and the difference on the circle."""
        loop, plant = np.real(np.poly(a - b @ k)), np.real(np.poly(a))
        d = loop[-1] / plant[-1]
        gap = np.abs(np.polyval(loop, circle)) ** 2 - d * np.abs(np.polyval(plant, circle)) ** 2
        return loop, plant, d, gap

    lowest = 0.0
    for _ in range(300):
        n, g = int(rng.integers(1, 5)), rng.uniform(0.3, 1.0)
        a, b = rng.normal(size=(n, n)), rng.normal(size=(n, 1))
        h = rng.normal(size=(n, int(rng.integers(1, n + 1))))
        k = riccati(a, b, h @ h.T, rng.uniform(0.1, 3.0) * ONE, g)[1]
        d, gap = compare(math.sqrt(g) * a, math.sqrt(g) * b, k)[2:]
        lowest = min(lowest, d, gap.min() / gap.max())
    claim("O6 criterion: every gain from 300 random weights satisfies it", lowest > -1e-9)
    worst, used = 0.0, 0
    while used < 300:
        n = int(rng.integers(1, 5))
        a, b = rng.normal(size=(n, n)), rng.normal(size=(n, 1))
        reach = np.hstack([np.linalg.matrix_power(a, i) @ b for i in range(n)])
        roots = list(rng.uniform(-0.95, 0.95, size=n % 2))  # of a random stable loop
        while len(roots) < n:
            root_pair = rng.uniform(0.05, 0.95) * np.exp(1j * rng.uniform(0, math.pi))
            roots += [root_pair, root_pair.conjugate()]
        wanted = np.real(np.poly(roots))
        k = np.linalg.solve(reach.T, np.eye(n)[-1])[None] @ sum(
            c * np.linalg.matrix_power(a, n - i) for i, c in enumerate(wanted)
        )
        loop, plant, d, gap = compare(a, b, k)
        if np.linalg.cond(reach) > 1e3 or d <= 0 or gap.min() < 1e-3:
            continue
        # The weights of the proof: r = d, Q = C'C, |c|^2 = gap and C(zI - A)^{-1}B = c/plant.
        laurent = np.convolve(loop, loop[::-1]) - d * np.convolve(plant, plant[::-1])
        inner = sorted(np.roots(laurent[1:-1]), key=abs)[: n - 1]
        c = np.atleast_1d(np.real(np.poly(inner)))
        c = c * math.sqrt(laurent[n] / (c @ c))
        response = np.zeros(n)
        for i in range(n):
            response[i] = c[i] - plant[1 : i + 1] @ response[:i][::-1]
        row = np.linalg.solve(reach.T, response)
        found = riccati(a, b, np.outer(row, row), d * ONE)[1]
        worst, used = max(worst, np.abs(found - k).max() / (1 + np.abs(k).max())), used + 1
    check("O6 criterion: weights built for 300 random loops, error of the gain", worst, 0, 1e-9)


def best_weights(beta: float) -> float:
    """Least cost over all gains that weights without a cross term can produce on the model, g = 1.

    With d and t the determinant and trace of A - BK, the gains are 0 < d < 1, 4 sqrt(d) - 1 - d
    <= t < 1 + d. The search refines a grid on this set around its best point.
    """
    box = np.array([[0.0, 1.0], [0.0, 1.0]])
    best = math.inf
    for _ in range(12):
        d, s = np.meshgrid(*(np.linspace(*side, 121) for side in box), indexing="ij")
        d = np.clip(d, 1e-14, 1 - 1e-12)
        low = 4 * np.sqrt(d) - 1 - d
        t = low + s * (1 + d - low)
        k1, k2 = d - t + 1, (3 - t - d) / 2
        a11, a12 = 1 - beta * k1 / 2, 1 - beta * k2 / 2
        a21, a22 = -beta * k1, 1 - beta * k2
        det, tr = a11 * a22 - a12 * a21, a11 + a22
        stable = (np.abs(det) < 1) & (np.abs(tr) < 1 + det)
        rows = [
            [1 - a11**2, -2 * a11 * a21, -(a21**2)],
            [-a11 * a12, 1 - a11 * a22 - a12 * a21, -a21 * a22],
            [-(a12**2), -2 * a12 * a22, 1 - a22**2],
        ]
        system = np.stack([np.stack(row, -1) for row in rows], -2)
        system[~stable] = np.eye(3)
        right = np.stack([1 + k1**2, k1 * k2, 1 + k2**2], -1)[..., None]
        value = np.linalg.solve(system, right)[..., 0]
        total = np.where(stable, value[..., 0] + value[..., 2], np.inf)
        i, j = np.unravel_index(total.argmin(), total.shape)
        best = min(best, float(total[i, j]))
        step = (box[:, 1] - box[:, 0]) / 120
        centre = box[:, 0] + step * (i, j)
        box = np.clip(np.stack([centre - 4 * step, centre + 4 * step], -1), 0, 1)
    return best


def o7_loss_table() -> None:
    """O7: cost relative to the optimum at g = 1, untuned and with the best weights."""
    k0 = optimum(1.0)[1]
    table = {
        2.0: (math.inf, 1.0605),
        1.5: (1.2289, 1.0093),
        1.2: (1.0286, 1.0),
        0.9: (1.0071, 1.0),
        0.7: (1.0718, 1.0028),
        0.5: (1.2464, 1.0695),
        0.3: (1.6921, 1.2991),
    }
    for beta, (untuned, tuned) in table.items():
        least = float(np.trace(optimum(beta)[0]))
        plain = loop_cost(k0, beta) / least
        if math.isinf(untuned):
            claim(f"O7 beta={beta}: the untuned gain is unstable", math.isinf(plain))
        else:
            check(f"O7 beta={beta}: untuned", plain, untuned, 5.1e-5)
        best = best_weights(beta) / least
        check(f"O7 beta={beta}: best weights without cross term", best, tuned, 5.1e-5)

        def direct(w, beta=beta, least=least):
            """The same loss as a function of the weights, through the model's Riccati equation."""
            half = np.array([[w[0], 0.0], [w[1], w[2]]])
            try:
                k = riccati(A, B, half @ half.T + 1e-9 * I2, math.exp(min(w[3], 20)) * ONE)[1]
            except (np.linalg.LinAlgError, ValueError):
                return 1e6
            return min(loop_cost(k, beta) / least, 1e6)

        options = {"maxiter": 1500, "maxfev": 1500, "xatol": 1e-7, "fatol": 1e-11}
        starts = ([1.0, 0.0, 1.0, 0.0], [1.0, 1.0, 0.5, 2.0 if beta > 1 else -4.0])
        found = min(minimize(direct, s, method="Nelder-Mead", options=options).fun for s in starts)
        claim(
            f"O7 beta={beta}: direct search over weights ends at {found:.5f}",
            -1e-7 < found - best < 2e-3,
        )


def o8_structure() -> None:
    """O8: Propositions 20.3 (a) and 20.4 on random problems, and the one-step scheme on P2."""
    rng, worst = np.random.default_rng(5), 0.0
    for _ in range(300):
        n, m, g = int(rng.integers(1, 4)), int(rng.integers(1, 3)), rng.uniform(0.3, 1.0)
        a, a_hat = rng.normal(size=(2, n, n))
        b, b_hat = rng.normal(size=(2, n, m))
        x = rng.normal(size=(n, n))
        x = x + x.T  # any symmetric matrix, of any sign
        p, k = riccati(a, b, np.eye(n), np.eye(m), g)
        bend = np.eye(m) + g * b.T @ p @ b
        model = np.hstack([a_hat, b_hat])
        shift = np.hstack([k, np.eye(m)])  # v = u + Kx
        square = shift.T @ bend @ shift
        stage = square - g * model.T @ x @ model
        stage[:n, :n] += x
        total = stage + g * model.T @ x @ model  # stage cost plus terminal cost x'Xx
        gain = np.linalg.solve(total[n:, n:], total[n:, :n])
        value = total[:n, :n] - total[:n, n:] @ gain
        size = 1 + np.abs(square).max()  # the terms that cancel have this size
        worst = max(worst, np.abs(gain - k).max() / size, np.abs(value - x).max() / size)
    check("O8 any symmetric X: one step returns X and K, relative error", worst, 0, 1e-13)
    for beta in (0.76, 0.9, 1.5, 2.0, 4.0):
        target = optimum(beta)[1]
        k = target @ np.linalg.inv(A)
        kappa = (k @ B)[0, 0]
        f = k.T @ k / (kappa * (1 - kappa))
        gain = np.linalg.solve(ONE + B.T @ f @ B, B.T @ f @ A)
        check(f"O8 beta={beta}: error of the one-step gain", np.abs(gain - target).max(), 0, 1e-12)
        claim(f"O8 beta={beta}: 0 < kappa < min(1, 1/beta)", 0 < kappa < min(1, 1 / beta))
    worst = 0.0
    rng = np.random.default_rng(1)
    for _ in range(
        300
    ):  # the determinant inequality for random weights, terminal costs and horizons
        g, r = rng.uniform(0.3, 1.0), rng.uniform(0.1, 3.0)
        h1, h2 = rng.normal(size=(2, 2, 2))
        q, x = h1 @ h1.T, h2 @ h2.T
        for _ in range(int(rng.integers(1, 9))):
            k = np.linalg.solve(r * ONE + g * B.T @ x @ B, g * B.T @ x @ A)
            x = q + g * A.T @ x @ (A - B @ k)
        d = np.linalg.det(A - B @ k)
        worst = max(worst, d - 1, -d)
    claim("O8 det(A - BK) in (0, 1] for 300 random weights and horizons", worst < 1e-12)


# ---------------------------------------------------------------------------------------------
# Learning on Example 20.3, discount 0.9: weights theta = (q11, q12, q22, r)
# ---------------------------------------------------------------------------------------------

G9 = 0.9
UPPER = np.triu_indices(3)
DOUBLE = np.where(UPPER[0] == UPPER[1], 1.0, 2.0)


def action_value(theta) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Matrix of the scheme's action value in (x, u), its value matrix, and its gain."""
    q = np.array([[theta[0], theta[1]], [theta[1], theta[2]]])
    p, k = riccati(A, B, q, theta[3] * ONE, G9)
    model = np.hstack([A, B])
    h = G9 * model.T @ p @ model
    h[:2, :2] += q
    h[2, 2] += theta[3]
    return h, p, k


def bellman_target(p: np.ndarray, beta: float) -> np.ndarray:
    """Matrix of cost plus discounted value at the true successor."""
    truth = np.hstack([A, beta * B])
    return np.eye(3) + G9 * truth.T @ p @ truth


def gram(cov: np.ndarray) -> np.ndarray:
    """Matrix G with E[(z'Xz)(z'Yz)] = x'Gy for z ~ N(0, cov) and upper-triangle vectors x, y."""
    basis = []
    for i, j in zip(*UPPER, strict=True):
        e = np.zeros((3, 3))
        e[i, j] = e[j, i] = 1.0
        basis.append(e)
    return np.array(
        [
            [2 * np.trace(x @ cov @ y @ cov) + np.trace(x @ cov) * np.trace(y @ cov) for y in basis]
            for x in basis
        ]
    )


def jacobian(theta, h: float = 1e-5) -> np.ndarray:
    """Derivative of the action value (upper triangle) with respect to the four weights."""
    steps = h * np.eye(4)
    return np.array(
        [(action_value(theta + s)[0] - action_value(theta - s)[0])[UPPER] / (2 * h) for s in steps]
    ).T


def pull(new, old, beta: float, metric: np.ndarray) -> np.ndarray:
    """E[(target(old) - Q(new)) grad Q(new)]: zero in `new` after one sweep of fitted Q iteration."""
    target = bellman_target(action_value(old)[1], beta)
    return jacobian(new).T @ metric @ (target - action_value(new)[0])[UPPER]


def mean_update(theta, beta: float, metric: np.ndarray) -> np.ndarray:
    """E[delta grad Q], the averaged semi-gradient update of Q-learning."""
    return pull(theta, theta, beta, metric)


def unpack(w) -> np.ndarray:
    """Weights from square-root coordinates, so that Q >= 0 and r >= 0."""
    return np.array([w[0] ** 2, w[0] * w[1], w[1] ** 2 + w[2] ** 2, w[3] ** 2])


def pack(theta) -> np.ndarray:
    """Square-root coordinates of weights with q11 > 0."""
    w0 = math.sqrt(theta[0])
    w1 = theta[1] / w0
    return np.array([w0, w1, math.sqrt(max(theta[2] - w1**2, 1e-14)), math.sqrt(theta[3])])


def fit(target: np.ndarray, start, metric: np.ndarray) -> np.ndarray:
    """Weights whose action value is closest to the target in the norm of the data."""
    half = np.linalg.cholesky(metric).T

    def gap(w):
        return half @ (action_value(unpack(w))[0][UPPER] - target)

    return unpack(least_squares(gap, pack(start), xtol=1e-14, ftol=1e-14, gtol=1e-14).x)


def fitted_q(start, beta: float, metric: np.ndarray, sweeps: int) -> np.ndarray:
    """Fitted Q iteration with exact expectations."""
    theta = np.asarray(start, dtype=float)
    for _ in range(sweeps):
        theta, old = fit(bellman_target(action_value(theta)[1], beta)[UPPER], theta, metric), theta
        if np.abs(theta - old).max() < 1e-10:
            break
    return theta


def fitted_q_samples(beta: float, k0: np.ndarray, count: int, seed: int) -> np.ndarray:
    """Fitted Q iteration from observed transitions (x, u, cost, x+) only."""
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(count, 2))
    u = -x @ k0.T + 0.3 * rng.normal(size=(count, 1))
    cost, after = (x**2).sum(1) + u[:, 0] ** 2, x @ A.T + beta * u @ B.T
    z = np.hstack([x, u])
    features = z[:, UPPER[0]] * z[:, UPPER[1]] * DOUBLE
    metric = features.T @ features / count
    theta = np.array([1.0, 0.0, 1.0, 1.0])
    for _ in range(12):
        p = action_value(theta)[1]
        labels = cost + G9 * np.einsum("ij,jk,ik->i", after, p, after)
        target = np.linalg.solve(metric, features.T @ labels / count)
        theta = fit(target, theta, metric)
    return theta


def data_sets() -> tuple[np.ndarray, dict[str, np.ndarray]]:
    """Untuned gain, and the Gram matrices of data near its policy and of broad data."""
    k0 = optimum(1.0, G9)[1]
    near = np.block([[I2, -k0.T], [-k0, k0 @ k0.T + 0.09]])
    return k0, {"near": gram(near), "broad": gram(np.eye(3))}


def o9_q_learning() -> None:
    """O9: stationary points of Q-learning at beta = 1.2, two data distributions."""
    beta = 1.2
    least = float(np.trace(optimum(beta, G9)[0]))
    k0, metrics = data_sets()
    check(
        "O9 untuned: cost relative to the optimum", loop_cost(k0, beta, G9) / least, 1.0216, 5.1e-5
    )
    for name, k, want in (
        ("optimal", optimum(beta, G9)[1], (0.3732, 0.8723)),
        ("untuned", k0, (0.4092, 0.9897)),
    ):
        for i in (0, 1):
            check(f"O9 {name}: gain entry {i + 1}", k[0, i], want[i], 5.1e-5)
    margin, q, r = weights_for(optimum(beta, G9)[1], G9)
    exact = np.array([q[0, 0], q[0, 1], q[1, 1], r])
    ratio = loop_cost(action_value(exact)[2], beta, G9) / least
    claim(
        "O9 definite weights that give the optimal gain exist",
        margin > 0 and abs(ratio - 1) < 1e-10,
    )
    table = {
        "near": ((0.3656, 0.8508), 1.0007, 0.300, -0.213),
        "broad": ((0.2301, 0.7359), 1.0790, 0.831, 3.323),
    }
    for name, (gain, want, factor, growth) in table.items():
        metric = metrics[name]
        theta = fitted_q(exact, beta, metric, 200)  # it starts at the optimal weights
        for i, entry in enumerate(gain):
            got = action_value(theta)[2][0, i]
            check(f"O9 {name}: gain entry {i + 1} at the limit of fitted Q", got, entry, 5.1e-5)
        found = root(mean_update, theta * 1.02, args=(beta, metric), options={"xtol": 1e-11}).x
        check(
            f"O9 {name}: distance to the root of E[delta grad Q]",
            np.abs(found - theta).max(),
            0,
            1e-6,
        )
        ratio = loop_cost(action_value(theta)[2], beta, G9) / least
        check(f"O9 {name}: cost relative to the optimum", ratio, want, 5.1e-5)
        by_old, by_new = np.zeros((4, 4)), np.zeros((4, 4))
        for i, e in enumerate(1e-4 * np.eye(4)):
            up, down = pull(theta, theta + e, beta, metric), pull(theta, theta - e, beta, metric)
            by_old[:, i] = (up - down) / 2e-4
            up, down = pull(theta + e, theta, beta, metric), pull(theta - e, theta, beta, metric)
            by_new[:, i] = (up - down) / 2e-4
        top = np.linalg.eigvals(by_old + by_new).real.max()
        check(f"O9 {name}: largest real part, averaged incremental update", top, growth, 6e-4)
        rate = radius(np.linalg.solve(by_new, by_old))
        check(f"O9 {name}: contraction factor of fitted Q iteration", rate, factor, 6e-4)
        sweep = np.array(
            [
                fitted_q(theta + e, beta, metric, 1) - fitted_q(theta - e, beta, metric, 1)
                for e in 1e-2 * np.eye(4)
            ]
        ).T
        check(f"O9 {name}: the same factor from single sweeps", radius(sweep / 2e-2), factor, 1e-3)
    ratios = [
        loop_cost(action_value(fitted_q_samples(beta, k0, 500, seed))[2], beta, G9) / least
        for seed in range(6)
    ]
    claim(
        f"O9 near, 500 sampled transitions, 6 seeds: at most {max(ratios):.4f}", max(ratios) < 1.002
    )


def o10_residual_minimizer() -> None:
    """O10: weights that minimize the mean squared Bellman residual, broad data, beta = 1.2."""
    beta = 1.2
    least = float(np.trace(optimum(beta, G9)[0]))
    metric = data_sets()[1]["broad"]
    half = np.linalg.cholesky(metric).T

    def residual(w):
        h, p, _ = action_value(unpack(w))
        return half @ (bellman_target(p, beta) - h)[UPPER]

    def rank_one(w):
        return np.array([w[0], w[1], 0.0, w[2]])

    # The minimum lies on the boundary of the cone, where the state weight has rank one. There the
    # square-root coordinates of `unpack` converge slowly, so the search uses rank-one weights.
    rng = np.random.default_rng(3)
    starts = [np.array([1.0, 0.0, 1.0])] + [rng.normal(size=3) + (0, 0, 1.5) for _ in range(7)]
    tight = {"xtol": 1e-15, "ftol": 1e-15, "gtol": 1e-14}
    runs = [least_squares(lambda w: residual(rank_one(w)), s, **tight) for s in starts]
    runs.sort(key=lambda run: run.cost)
    theta, loss = unpack(rank_one(runs[0].x)), 2 * runs[0].cost
    agree = sum(2 * run.cost - loss < 1e-9 for run in runs)
    check(f"O10 least mean squared residual ({agree} of 8 starts)", loss, 2.986194, 6e-7)
    gain = action_value(theta)[2]
    check(
        "O10 cost of its gain relative to the optimum",
        loop_cost(gain, beta, G9) / least,
        86.93,
        5e-3,
    )
    check("O10 its gain, first entry", gain[0, 0], -0.0243, 5.1e-5)
    check("O10 its gain, second entry", gain[0, 1], 0.4475, 5.1e-5)
    z = np.array([-theta[1], theta[0]]) / math.hypot(theta[0], theta[1])
    inward = 1e-5 * np.outer(z, z)
    moved = pack(theta + np.array([inward[0, 0], inward[0, 1], inward[1, 1], 0.0]))
    rises = (residual(moved) ** 2).sum() > loss + 1e-7
    claim("O10 the residual rises when the state weight gets full rank", rises)
    full = [least_squares(residual, [*s[:2], 1.0, s[2]], max_nfev=60).cost for s in starts[:4]]
    claim("O10 no search over full-rank weights ends below it", 2 * min(full) > loss)
    plain = (residual(np.array([1.0, 0.0, 1.0, 1.0])) ** 2).sum()
    check("O10 mean squared residual of the untuned weights", plain, 11.7323, 6e-5)


def o11_identification() -> None:
    """O11: without noise, three transitions identify the plant and six determine a quadratic Q."""
    rng = np.random.default_rng(4)
    for beta in (0.3, 1.2, 2.0):
        z = rng.normal(size=(3, 3))
        after = z[:, :2] @ A.T + beta * z[:, 2:] @ B.T
        fitted = np.linalg.lstsq(z, after, rcond=None)[0].T
        k = riccati(fitted[:, :2], fitted[:, 2:], I2, ONE, G9)[1]
        ratio = loop_cost(k, beta, G9) / float(np.trace(optimum(beta, G9)[0]))
        check(f"O11 beta={beta}: identify from 3 transitions: cost over optimum", ratio, 1, 1e-9)
        z = rng.normal(size=(6, 3))
        after = z[:, :2] @ A.T + beta * z[:, 2:] @ B.T
        features, p = z[:, UPPER[0]] * z[:, UPPER[1]] * DOUBLE, np.zeros((2, 2))
        for _ in range(400):  # fitted Q iteration with all six quadratic monomials
            labels = (z**2).sum(1) + G9 * np.einsum("ij,jk,ik->i", after, p, after)
            h = np.zeros((3, 3))
            h[UPPER] = np.linalg.solve(features, labels)
            h = h + h.T - np.diag(np.diag(h))
            p = h[:2, :2] - np.outer(h[:2, 2], h[:2, 2]) / h[2, 2]
        ratio = loop_cost(h[2:, :2] / h[2, 2], beta, G9) / float(np.trace(optimum(beta, G9)[0]))
        check(f"O11 beta={beta}: full quadratic Q from 6 transitions", ratio, 1, 1e-9)


def o12_saddle() -> None:
    """O12: output feedback z+ = fz + gy, u = hz on x+ = 0.9x + u + w, y = x + v, unit variances."""
    a = 0.9

    def average_cost(f, g, h):
        loop = np.array([[a, h], [g, f]])
        if radius(loop) >= 1:
            return 1e6
        s = solve_discrete_lyapunov(loop, np.diag([1.0, g * g]))
        return float(s[0, 0] + h * h * s[1, 1])

    check("O12 cost of the zero controller", average_cost(0, 0, 0), 100 / 19, 1e-12)
    e = 1e-4
    for f, want in ((0.0, 44.8753463), (0.5, 81.5915387)):
        gg = average_cost(f, e, 0) + average_cost(f, -e, 0) - 2 * average_cost(f, 0, 0)
        hh = average_cost(f, 0, e) + average_cost(f, 0, -e) - 2 * average_cost(f, 0, 0)
        gh = sum(s * t * average_cost(f, s * e, t * e) for s in (1, -1) for t in (1, -1))
        check(f"O12 f={f}: mixed second derivative in (g, h)", gh / (4 * e * e), want, 1e-6)
        check(f"O12 f={f}: pure second derivatives", abs(gg) + abs(hh), 0, 1e-12)
        slope = max(
            abs(average_cost(f, e, 0) - average_cost(f, -e, 0)),
            abs(average_cost(f, 0, e) - average_cost(f, 0, -e)),
        )
        check(f"O12 f={f}: first derivatives", slope, 0, 1e-12)
    options = {"xatol": 1e-11, "fatol": 1e-13, "maxiter": 5000, "maxfev": 5000}
    found = min(
        minimize(lambda c: average_cost(*c), s, method="Nelder-Mead", options=options).fun
        for s in ([0.1, 0.5, -0.5], [-0.2, 0.3, -0.6])
    )
    p, k = riccati(a * ONE, ONE, ONE, ONE)  # by symmetry p is also the prediction variance
    lqg = p[0, 0] + k[0, 0] ** 2 * (1 + p[0, 0]) * p[0, 0]
    check("O12 least cost, by search", found, 2.5494276, 5e-8)
    check("O12 least cost, by separation (one-step predictor)", lqg, 2.5494276, 5e-8)


def main() -> None:
    o1_o2_finite_processes()
    o1_infinite_values()
    o1_constant_model()
    o2_bound_is_attained()
    o3_example_1()
    o4_state_constraint()
    o5_example_2()
    o6_ranges()
    o6_criterion()
    o7_loss_table()
    o8_structure()
    o9_q_learning()
    o10_residual_minimizer()
    o11_identification()
    o12_saddle()
    print("all Week 20 oracles reproduced")


if __name__ == "__main__":
    main()
