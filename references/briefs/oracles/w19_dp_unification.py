"""Numbers of the Week 19 brief: one-step lookahead as a Newton step on the Bellman equation.

Run: python references/briefs/oracles/w19_dp_unification.py

Every function recomputes one row of the tables in references/briefs/w19_dp_unification.md from the
definitions (enumeration, exact linear algebra, value iteration, simulation) and compares it with the
printed value. The script stops with a non-zero exit code at the first mismatch.

Costs are minimized. P1 is x+ = 2x + u with stage cost x^2 + u^2, P2 the double integrator of
Chapters 13 and 15, P4 the two-state problem of Chapter 1, Exercise 3, in the cost form 1 - reward.
"""

from __future__ import annotations

import itertools
import math
import random
import warnings
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import eigvals, expm, solve_discrete_are, solve_discrete_lyapunov
from scipy.optimize import brentq

getcontext().prec = 60
PHI = (1 + math.sqrt(5)) / 2
SQRT5 = Decimal(5).sqrt()


# ---------------------------------------------------------------- output


def check(label: str, computed: float, expected: float, tol: float) -> None:
    """Print one comparison and stop at the first one that fails."""
    ok = abs(float(computed) - float(expected)) <= tol
    print(
        f"{label:<66} {float(computed):.12g}  expected {float(expected):.12g}"
        f"  tol {tol:.0e}  {'ok' if ok else 'MISMATCH'}"
    )
    if not ok:
        raise SystemExit(1)


def exact(label: str, computed, expected) -> None:
    """Print one comparison of integers, fractions or lists of them; no tolerance."""
    ok = computed == expected
    shown = computed
    if isinstance(computed, (list, tuple)):
        shown = ", ".join(map(str, computed)) or "none"
    print(f"{label:<66} {shown}  exact  {'ok' if ok else f'MISMATCH, expected {expected}'}")
    if not ok:
        raise SystemExit(1)


def true(label: str, condition: bool) -> None:
    """Print one yes/no statement and stop if it is false."""
    print(f"{label:<66} {'ok' if condition else 'MISMATCH'}")
    if not condition:
        raise SystemExit(1)


# ---------------------------------------------------------------- tools


def solve(matrix, rhs):
    """Solve a square linear system by Gaussian elimination in the type of its entries."""
    n = len(matrix)
    rows = [list(matrix[i]) + [rhs[i]] for i in range(n)]
    for col in range(n):
        pivot = next(i for i in range(col, n) if rows[i][col] != 0)
        rows[col], rows[pivot] = rows[pivot], rows[col]
        rows[col] = [entry / rows[col][col] for entry in rows[col]]
        for i in range(n):
            if i != col and rows[i][col] != 0:
                factor = rows[i][col]
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[col], strict=True)]
    return [row[n] for row in rows]


def matmul(x, y):
    """Product of two matrices given as lists of rows."""
    return [
        [sum(x[i][k] * y[k][j] for k in range(len(y))) for j in range(len(y[0]))]
        for i in range(len(x))
    ]


def transpose(x):
    """Transpose of a matrix given as a list of rows."""
    return [list(row) for row in zip(*x, strict=True)]


def add(x, y, scale=1):
    """x + scale * y for two matrices given as lists of rows."""
    return [[a + scale * b for a, b in zip(r, s, strict=True)] for r, s in zip(x, y, strict=True)]


def stein(closed, weight):
    """Solve X = closed^T X closed + weight exactly, as a linear system for the entries of X."""
    n = len(closed)
    index = list(itertools.product(range(n), repeat=2))
    system = [
        [Fr(int((i, j) == (k, m))) - closed[k][i] * closed[m][j] for k, m in index]
        for i, j in index
    ]
    flat = solve(system, [weight[i][j] for i, j in index])
    return [flat[n * i : n * (i + 1)] for i in range(n)]


def greedy_gain(p, a, b, r=1):
    """Gain K of u = -Kx that minimizes u'Ru + (Ax+Bu)'P(Ax+Bu), for one input."""
    bp = matmul(transpose(b), p)
    scale = r + matmul(bp, b)[0][0]
    return [[entry / scale for entry in matmul(bp, a)[0]]]


def riccati_step(p, a, b, q, r=1):
    """Riccati map, written as the cost of one step of the greedy gain followed by P."""
    k = greedy_gain(p, a, b, r)
    closed = add(a, matmul(b, k), -1)
    cost = add(q, matmul(transpose(k), [[r * k[0][j] for j in range(len(k[0]))]]))
    return add(cost, matmul(matmul(transpose(closed), p), closed))


def scalar_loop(p, a=2, b=1, r=1, g=1):
    """Multiplier of the loop that is greedy for p x^2 with discount g."""
    return a - b * (g * a * b * p) / (r + g * b * b * p)


def scalar_riccati(p, a=2, b=1, q=1, r=1, g=1):
    """Scalar Riccati map with discount g."""
    k = g * a * b * p / (r + g * b * b * p)
    return q + r * k * k + g * (a - b * k) ** 2 * p


def evaluation_root(k, a=2, b=1, q=1, r=1):
    """Root of p = q + r k^2 + (a - b k)^2 p. It is the cost of u = -kx only if |a - b k| < 1."""
    return (q + r * k * k) / (1 - (a - b * k) ** 2)


def policy_cost(k, a=2, b=1, q=1, r=1):
    """Cost coefficient of u = -kx: infinite unless the loop is stable."""
    return evaluation_root(k, a, b, q, r) if abs(a - b * k) < 1 else math.inf


def newton_step(p):
    """One Newton step for p - R(p) = 0 on P1, from R(p) = 1 + 4p/(1+p) and its derivative."""
    residual = p - (1 + 4 * p / (1 + p))
    return p - residual / (1 - 4 / (1 + p) ** 2)


def dec(x) -> Decimal:
    """A fraction or a number as a decimal of 60 digits."""
    return Decimal(x.numerator) / Decimal(x.denominator) if isinstance(x, Fr) else Decimal(x)


# ---------------------------------------------------------------- P1


def o1_constants() -> None:
    """O1: fixed points of the Riccati map of P1, squared multiplier, Newton constant."""
    p = Decimal(0)
    for _ in range(80):
        p = scalar_riccati(p)
    check("O1 p_* by value iteration", p, 2 + SQRT5, 1e-15)
    # The other fixed point repels value iteration, so iterate the inverse map q -> R^-1(q).
    other = Decimal(0)
    for _ in range(80):
        other = (other - 1) / (5 - other)
    check("O1 the negative root by the inverse map", other, 2 - SQRT5, 1e-15)
    h = Decimal(10) ** -20
    slope = (scalar_riccati(p + h) - scalar_riccati(p - h)) / (2 * h)
    check("O1 slope of the Riccati map at p_*", slope, 0.145898033750, 1e-12)
    check("O1 square of the optimal loop", scalar_loop(p) ** 2, PHI**-4, 1e-14)
    small = Decimal(10) ** -12
    excess = evaluation_root(2 - scalar_loop(p + small)) - p
    check("O1 loss / (value error)^2 for a small error", excess / small**2, 0.0326237921249, 1e-12)
    check("O1 the same constant from the two roots", slope / (p - other), 0.0326237921249, 1e-12)


def first_move(n: int) -> Fr:
    """First successor x_1 from x_0 = 1 of the n-step problem on P1 without terminal cost.

    The states x_1..x_n minimize sum_{k<n} x_k^2 + (x_{k+1} - 2 x_k)^2; solve the normal equations.
    """
    system = [[Fr(0)] * n for _ in range(n)]
    rhs = [Fr(0)] * n
    for i in range(n):  # derivative with respect to x_{i+1}
        system[i][i] += 1 + (0 if i == n - 1 else 5)
        if i > 0:
            system[i][i - 1] -= 2
        if i < n - 1:
            system[i][i + 1] -= 2
    rhs[0] = Fr(2)
    return solve(system, rhs)[0]


def o2_lookahead() -> None:
    """O2: loops and costs of N-step lookahead on P1 without terminal cost, N = 1..8."""
    loops = [first_move(n) for n in range(1, 9)]
    want = [Fr(2), Fr(1), Fr(1, 2), Fr(2, 5), Fr(5, 13), Fr(13, 34), Fr(34, 89), Fr(89, 233)]
    exact("O2 loops, N = 1..8, by the normal equations", loops, want)
    p, by_riccati = Fr(0), []
    for _ in range(8):
        by_riccati.append(scalar_loop(p))
        p = scalar_riccati(p)
    exact("O2 loops, N = 1..8, by the Riccati map", by_riccati, want)
    costs = [policy_cost(2 - c) for c in loops]
    exact(
        "O2 costs, N = 1..8",
        costs,
        [math.inf, math.inf]
        + [Fr(13, 3), Fr(89, 21), Fr(305, 72), Fr(4181, 987), Fr(28657, 6765), Fr(98209, 23184)],
    )
    for n in (3, 4):
        x, total, c = 1.0, 0.0, float(loops[n - 1])
        for _ in range(200):
            total += x * x + ((c - 2) * x) ** 2
            x *= c
        check(f"O2 cost for N = {n} by simulation", total, float(costs[n - 1]), 1e-12)
    for n in range(3, 9):  # Theorem 19.3 (e) with w(0)^2 = phi^12 and p_* - pbar = 2 sqrt 5
        omega = PHI ** (-4 * (2 * n - 1) + 12)
        extra = float(dec(costs[n - 1]) - 2 - SQRT5)
        check(
            f"O2 extra cost for N = {n}, formula of Theorem 19.3 (e)",
            2 * math.sqrt(5) * omega / (1 - omega),
            extra,
            1e-13,
        )
    ratio = [float(dec(costs[n - 1]) / (2 + SQRT5)) for n in (3, 4)]
    check("O2 cost / optimal cost, N = 3", ratio[0], 1.02296123583, 1e-11)
    check("O2 cost / optimal cost, N = 4", ratio[1], 1.00047857131, 1e-11)


def o3_newton() -> None:
    """O3: Newton's method from 3 on P1; each step is the cost of the greedy policy."""
    p, iterates = Fr(3), []
    for _ in range(4):
        by_policy = policy_cost(2 - scalar_loop(p))
        p = newton_step(p)
        if p != by_policy:
            raise SystemExit(f"Newton step {p} is not the policy cost {by_policy}")
        iterates.append(p)
    want = [Fr(13, 3), Fr(233, 55), Fr(75025, 17711), Fr(7778742049, 1836311903)]
    exact("O3 Newton from 3, equal to the greedy costs", iterates, want)
    errors = [dec(x) - 2 - SQRT5 for x in [Fr(3)] + iterates]
    for i, value in enumerate((0.0972653558335, 2.95658863847e-4, 2.8514045e-9, 2.6524799e-19), 1):
        check(f"O3 error after step {i}", errors[i], value, value * 1e-7)
    for i, value in enumerate((0.0636610, 0.0312518, 0.0326195, 0.0326238), 1):
        check(
            f"O3 error / (previous error)^2, step {i}", errors[i] / errors[i - 1] ** 2, value, 1e-7
        )


def o4_not_a_cost() -> None:
    """O4: solutions of the evaluation or Bellman equation that are not the cost of a policy."""
    p = Fr(1, 2)
    exact("O4 P1, loop that is greedy for x^2/2", scalar_loop(p), Fr(4, 3))
    trail = []
    for _ in range(3):
        trail.append(p := newton_step(p))
    exact("O4 P1, Newton from 1/2, steps 1 to 3", trail, [Fr(-13, 7), Fr(-89, 20), Fr(36445, 3161)])
    exact(
        "O4 P1, cost of the first greedy policy", policy_cost(2 - scalar_loop(Fr(1, 2))), math.inf
    )
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        root = solve_discrete_lyapunov(np.array([[4 / 3]]), np.array([[13 / 9]]))[0, 0]
    check("O4 SciPy's Lyapunov solver for this loop, without a warning", root, -13 / 7, 1e-12)
    x = dec(trail[-1])
    for value in (4.50168993709, 4.23811982873, 4.23606811472):
        x = newton_step(x)
        check("O4 P1, Newton from 1/2, next step", x, value, 1e-11)
    p, trail = Fr(0), []
    for _ in range(4):
        trail.append(p := newton_step(p))
    exact("O4 P1, Newton from 0", trail, [Fr(-1, 3), Fr(-1, 4), Fr(-13, 55), Fr(-305, 1292)])
    check("O4 P1, limit of Newton from 0", newton_step(newton_step(dec(p))), 2 - SQRT5, 1e-12)
    # x+ = 2x + u with cost u^2: p = 4p/(1+p).
    exact(
        "O4 cost u^2 only: fixed points", [p for p in range(-9, 10) if p * (1 + p) == 4 * p], [0, 3]
    )
    greedy = 2 - scalar_loop(Fr(3))
    exact("O4 cost u^2 only: cost of the policy greedy for 3x^2", policy_cost(greedy, q=0), 3)
    p = Fr(0)
    for _ in range(5):
        p = scalar_riccati(p, q=0)
    exact("O4 cost u^2 only: value iteration from 0, optimal loop", [p, scalar_loop(p)], [0, 2])


def o5_newton_basin() -> None:
    """O5: starts on P1 from which Newton's method divides by zero, and the end of its basin."""
    # The m-th step divides by zero if the loop at the (m-1)-th iterate is -1 or 1.
    # Preimages: go backward from p = 1 (loop 1) or p = -3 (loop -1) through the Newton map.
    starts, target = [], Decimal(1)
    for m in range(1, 6):
        starts.append(target if m == 1 else _start_that_fails_at(m))
    want = (1.0, 0.618033988750, 0.463976284578, 0.395839398052, 0.363898818193)
    for m, (got, value) in enumerate(zip(starts, want, strict=True), 1):
        check(f"O5 start for which step {m} divides by zero", got, value, 1e-11)
    below, above = Decimal(1) / 3 - Decimal("1e-3"), Decimal(1) / 3 + Decimal("1e-3")
    for _ in range(40):
        below, above = newton_step(below), newton_step(above)
    check("O5 Newton from 1/3 - 0.001 goes to the negative root", below, 2 - SQRT5, 1e-15)
    check("O5 Newton from 1/3 + 0.001 goes to p_*", above, 2 + SQRT5, 1e-15)
    exact("O5 Newton maps 1/3 to the pole -1 of the Riccati map", newton_step(Fr(1, 3)), -1)


def _start_that_fails_at(m: int) -> Decimal:
    """Largest start in (1/3, 1) whose (m-1)-th Newton iterate has a loop of modulus one."""

    def denominator(p: Decimal) -> Decimal:
        for _ in range(m - 1):
            p = newton_step(p)
        return (1 + p) ** 2 - 4

    # Scan downward from the start that fails one step earlier, then bisect the sign change.
    high = Decimal(1) if m == 2 else _start_that_fails_at(m - 1)
    step = (high - Decimal(1) / 3) / 400
    x = high - step
    sign = denominator(x) > 0
    while (denominator(x - step) > 0) == sign:
        x -= step
    low, high = x - step, x
    for _ in range(120):
        mid = (low + high) / 2
        low, high = (mid, high) if (denominator(mid) > 0) != sign else (low, mid)
    return high


# ---------------------------------------------------------------- finite problems


STAY, GO = 0, 1


def two_state_value(policy, g=Fr(9, 10)):
    """Discounted cost of a policy of P4 (cost 1 unless the action is 'stay' at B)."""
    cost = [Fr(1), Fr(0) if policy[1] == STAY else Fr(1)]
    succ = [0 if policy[0] == STAY else 1, 1 if policy[1] == STAY else 0]
    system = [[Fr(int(i == j)) - g * int(succ[i] == j) for j in range(2)] for i in range(2)]
    return solve(system, cost)


def two_state_backup(v, state, action, g=Fr(9, 10)):
    """Cost of an action of P4 followed by the value v."""
    cost = 0 if (state, action) == (1, STAY) else 1
    succ = state if action == STAY else 1 - state
    return cost + g * v[succ]


def two_state_greedy(v):
    """All greedy policies of P4 for the value v."""
    choices = []
    for state in range(2):
        q = [two_state_backup(v, state, action) for action in (STAY, GO)]
        choices.append([action for action in (STAY, GO) if q[action] == min(q)])
    return list(itertools.product(*choices))


def o6_two_state() -> None:
    """O6 and A2: P4 at gamma = 9/10, by enumeration of the four policies."""
    values = {policy: two_state_value(policy) for policy in itertools.product((STAY, GO), repeat=2)}
    best = [min(v[s] for v in values.values()) for s in range(2)]
    exact("O6 P4: optimal cost at A and B", best, [1, 0])
    gaps = [two_state_backup(best, 0, STAY) - best[0], two_state_backup(best, 1, GO) - best[1]]
    exact("O6 P4: gaps of 'stay' at A and 'go' at B", gaps, [Fr(9, 10), Fr(19, 10)])

    def worst_loss(v):
        return max(values[p][s] - best[s] for p in two_state_greedy(v) for s in range(2))

    def worst_loss_for(error: Fr) -> Fr:
        corners = itertools.product((-error, -error / 2, Fr(0), error / 2, error), repeat=2)
        return max(worst_loss([best[0] + x, best[1] + y]) for x, y in corners)

    errors = [Fr(1, 4), Fr(499, 1000), Fr(1, 2), Fr(1), Fr(19, 18)]
    losses = [worst_loss_for(error) for error in errors]
    exact("O6 P4: worst loss for sup error 1/4, 0.499, 1/2, 1, 19/18", losses, [0, 0, 9, 9, 10])
    exact("O6 P4: loss for a constant value (tie at A)", worst_loss([Fr(0), Fr(0)]), 9)
    v = [Fr(49, 100), Fr(51, 100)]
    exact("O6 P4: loss for V = (0.49, 0.51)", worst_loss(v), 9)
    largest = max(abs(x) for x in minus(v, best))
    exact("O6 P4: gamma times the largest error of that V", Fr(9, 10) * largest, Fr(459, 1000))
    rule = all(
        (worst_loss([Fr(i, 4), Fr(j, 4)]) == 0) == (j < i)
        for i, j in itertools.product(range(-8, 9), repeat=2)
    )
    true("A2 every greedy policy is optimal exactly if V(B) < V(A) (289 values)", rule)
    # An inexact minimization: 'stay' at A for V = (0.5001, 0.4999).
    v = [Fr(5001, 10000), Fr(4999, 10000)]
    eps = two_state_backup(v, 0, STAY) - two_state_backup(v, 0, GO)
    exact("A2 inexact step: excess of 'stay' at A", eps, Fr(18, 100000))
    span = (v[0] - best[0]) - (v[1] - best[1])
    exact(
        "A2 inexact step: loss and bound",
        [values[(0, 0)][0] - best[0], (Fr(9, 10) * abs(span) + eps) * 10],
        [9, 9],
    )
    exact("A2 the exactly greedy policy loses", worst_loss(v), 0)
    # Lookahead from F = 0 in rewards, that is F = 10 in costs.
    v, losses = [Fr(10), Fr(10)], []
    for _ in range(3):
        losses.append(worst_loss(v))
        v = [min(two_state_backup(v, s, action) for action in (STAY, GO)) for s in range(2)]
    exact("A2 lookahead from reward value 0: worst loss for N = 1, 2, 3", losses, [9, 0, 0])
    steps = next(n for n in itertools.count(1) if 2 * Fr(9, 10) ** n * 10 < Fr(9, 10))
    exact("A2 steps that the sup-norm test asks for", steps, 30)


class FiniteProblem:
    """Random finite problem with exact costs and transition probabilities."""

    def __init__(self, rng: random.Random) -> None:
        self.n, self.m = rng.choice(((3, 3), (4, 2), (2, 4)))
        self.g = rng.choice((Fr(1, 2), Fr(9, 10), Fr(19, 20)))
        self.cost = [[Fr(rng.randint(0, 6)) for _ in range(self.m)] for _ in range(self.n)]
        self.trans = [[self._row(rng) for _ in range(self.m)] for _ in range(self.n)]

    def _row(self, rng: random.Random):
        """Random probability vector with small denominators."""
        weights = [rng.choice((0, 0, 1, 2)) for _ in range(self.n)]
        if sum(weights) == 0:
            weights[rng.randrange(self.n)] = 1
        return [Fr(w, sum(weights)) for w in weights]

    def mean(self, s: int, a: int, v):
        """Expected value of v at the next state."""
        return sum(p * x for p, x in zip(self.trans[s][a], v, strict=True))

    def backup(self, s: int, a: int, v):
        """Cost of action a in state s, followed by the value v."""
        return self.cost[s][a] + self.g * self.mean(s, a, v)

    def discounted_sum(self, policy, f):
        """Sum of gamma^k P^k f for a policy: solve (I - gamma P) x = f."""
        rows = range(self.n)
        system = [
            [Fr(int(i == j)) - self.g * self.trans[i][policy[i]][j] for j in rows] for i in rows
        ]
        return solve(system, f)

    def value(self, policy):
        """Discounted cost of a policy."""
        return self.discounted_sum(policy, [self.cost[s][policy[s]] for s in range(self.n)])

    def all_greedy(self, v):
        """For each state the list of greedy actions."""
        rows = [[self.backup(s, a, v) for a in range(self.m)] for s in range(self.n)]
        return [[a for a in range(self.m) if q[a] == min(q)] for q in rows]

    def greedy(self, v):
        """One greedy policy."""
        return tuple(actions[0] for actions in self.all_greedy(v))

    def optimum(self):
        """Optimal cost and an optimal policy, by enumeration of all policies."""
        policies = itertools.product(range(self.m), repeat=self.n)
        table = {policy: self.value(policy) for policy in policies}
        best = [min(v[s] for v in table.values()) for s in range(self.n)]
        return best, next(policy for policy, v in table.items() if v == best)

    def iterate(self, v, steps):
        """Value iteration, exact."""
        for _ in range(steps):
            v = [min(self.backup(s, a, v) for a in range(self.m)) for s in range(self.n)]
        return v


def minus(x, y):
    """Difference of two vectors given as lists."""
    return [a - b for a, b in zip(x, y, strict=True)]


def threshold_test(problem: FiniteProblem, best, value, span) -> bool | None:
    """Corollary 19.1 at the smallest N that it allows, for all greedy actions; None if N > 25."""
    gaps = [
        problem.backup(s, a, best) - best[s] for s in range(problem.n) for a in range(problem.m)
    ]
    least = min((g for g in gaps if g > 0), default=None)
    if least is None:
        return None
    steps = next(n for n in itertools.count(1) if problem.g**n * span < least)
    if steps > 25:
        return None
    allowed = problem.all_greedy(problem.iterate(value, steps - 1))
    return all(problem.backup(s, a, best) == best[s] for s in range(problem.n) for a in allowed[s])


def o7_random() -> None:
    """O7: Theorems 19.1 and 19.2, Corollary 19.1, Newton step of Proposition 19.1 (a), exact."""
    rng = random.Random(19)
    worst, used, faults = Fr(0), 0, []
    for _ in range(120):
        problem = FiniteProblem(rng)
        states = range(problem.n)
        policies = list(itertools.product(range(problem.m), repeat=problem.n))
        table = {policy: problem.value(policy) for policy in policies}
        best = [min(v[s] for v in table.values()) for s in states]
        star = next(policy for policy in policies if table[policy] == best)
        for policy in rng.sample(policies, 4):
            gap = [problem.backup(s, policy[s], best) - best[s] for s in states]
            if minus(table[policy], best) != problem.discounted_sum(policy, gap):
                faults.append("Theorem 19.1")
        value = [b + Fr(rng.randint(-8, 8), rng.choice((1, 2, 5))) for b in best]
        error, greedy = minus(value, best), problem.greedy(value)
        for s in states:
            gap = problem.backup(s, greedy[s], best) - best[s]
            bound = problem.mean(s, star[s], error) - problem.mean(s, greedy[s], error)
            if not 0 <= gap <= problem.g * bound:
                faults.append("Theorem 19.2 (a)")
        span = max(error) - min(error)
        if span:
            loss = max(minus(table[greedy], best))
            worst = max(worst, loss * (1 - problem.g) / (problem.g * span))
        for steps in (2, 3):
            far = table[problem.greedy(problem.iterate(value, steps - 1))]
            if max(minus(far, best)) > problem.g**steps * span / (1 - problem.g):
                faults.append("Theorem 19.2 (c)")
        verdict = threshold_test(problem, best, value, span)
        used += verdict is not None
        if verdict is False:
            faults.append("Corollary 19.1")
        residual = [problem.backup(s, greedy[s], value) - value[s] for s in states]
        step = problem.discounted_sum(greedy, residual)
        if minus(table[greedy], value) != step:
            faults.append("Proposition 19.1 (a), Newton step")
    exact("O7 violations in 120 random finite problems", faults, [])
    exact("O7 of these, problems that test Corollary 19.1", used, 89)
    check("O7 largest loss / bound of Theorem 19.2 (b) found", worst, 0.5567, 5e-5)


def o7_o10_further() -> None:
    """O7, O10: inexact steps, the inequality of Proposition 19.1 (a), Theorem 19.4; exact."""
    rng = random.Random(20)
    faults, chosen, inexact = [], 0, 0
    for _ in range(60):
        problem = FiniteProblem(rng)
        states, g = range(problem.n), problem.g
        best, star = problem.optimum()
        value = [b + Fr(rng.randint(-8, 8), rng.choice((1, 2, 5))) for b in best]
        error, target = minus(value, best), problem.iterate(value, 1)
        eps, policy = rng.choice((Fr(1, 2), Fr(2), Fr(5))), []
        for s in states:
            good = [a for a in range(problem.m) if problem.backup(s, a, value) <= target[s] + eps]
            policy.append(rng.choice(good))
            chosen, inexact = chosen + 1, inexact + (
                problem.backup(s, policy[s], value) > target[s]
            )
            gap = problem.backup(s, policy[s], best) - best[s]
            bound = problem.mean(s, star[s], error) - problem.mean(s, policy[s], error)
            if not 0 <= gap <= g * bound + eps:
                faults.append("Theorem 19.2 (a), inexact")
        loss = max(minus(problem.value(policy), best))
        if loss > (g * (max(error) - min(error)) + eps) / (1 - g):
            faults.append("Theorem 19.2 (b), inexact")
        greedy = problem.greedy(value)
        for _ in range(5):
            other = [Fr(rng.randint(-60, 60)) for _ in states]
            left, change = problem.iterate(other, 1), minus(other, value)
            if any(left[s] > target[s] + g * problem.mean(s, greedy[s], change) for s in states):
                faults.append("Proposition 19.1 (a), inequality")
        # Theorem 19.4 needs positive stage costs: add 1 to each.
        problem.cost = [[c + 1 for c in row] for row in problem.cost]
        best, _ = problem.optimum()
        growth = max(best[s] / min(problem.cost[s]) for s in states)
        total, share = rng.choice((Fr(1, 4), Fr(1, 2), Fr(9, 10))), Fr(rng.randint(0, 4), 4)
        low, high = share * total / growth, (1 - share) * total / (growth - 1)
        beta = (1 - total) / (1 - low)
        policy = problem.greedy([b * (1 + rng.choice((-low, high))) for b in best])
        for s, cost in enumerate(problem.value(policy)):
            fall = best[s] - g * problem.mean(s, policy[s], best)
            if fall < beta * problem.cost[s][policy[s]] or beta * cost > best[s]:
                faults.append("Theorem 19.4")
    exact("O7, O10 violations in 60 further random problems", faults, [])
    exact("O7 of the actions chosen there, those that are not greedy", [chosen, inexact], [177, 54])


# ---------------------------------------------------------------- longer lookahead


A19 = [[Fr(0), Fr(3)], [Fr(0), Fr(1)]]
B19 = [[Fr(1)], [Fr(-1)]]
EYE = [[Fr(1), Fr(0)], [Fr(0), Fr(1)]]


def loop_of(p, a=A19, b=B19):
    """Closed loop A - BK of the gain that is greedy for P."""
    return add(a, matmul(b, greedy_gain(p, a, b)), -1)


def radius_exact(closed) -> Fr:
    """Spectral radius of a 2 x 2 matrix with determinant zero."""
    if closed[0][0] * closed[1][1] != closed[0][1] * closed[1][0]:
        raise SystemExit("determinant is not zero")
    return abs(closed[0][0] + closed[1][1])


def diag(p, s):
    """Diagonal 2 x 2 matrix of fractions."""
    return [[Fr(p), Fr(0)], [Fr(0), Fr(s)]]


def o8_longer_lookahead() -> None:
    """O8: x1+ = 3 x2 + u, x2+ = x2 - u, Q = I, R = 1; terminal cost x2^2."""
    p, radii, entries, costs = diag(0, 1), [], [], []
    for _ in range(7):
        closed, k = loop_of(p), greedy_gain(p, A19, B19)
        radii.append(radius_exact(closed))
        cost = stein(closed, add(EYE, matmul(transpose(k), k)))
        costs.append(cost[1][1] if radii[-1] < 1 else math.inf)
        p = riccati_step(p, A19, B19, EYE)
        entries.append(p[1][1])
        if [p[0][0], p[0][1], p[1][0]] != [1, 0, 0]:
            raise SystemExit("the Riccati iterates are not diag(1, s)")
    exact(
        "O8 loop radius, N = 1..7",
        radii,
        [Fr(1, 2), Fr(10, 7), Fr(7, 18), Fr(18, 65), Fr(65, 242), Fr(242, 903), Fr(903, 3370)],
    )
    exact(
        "O8 second entry of the N-step value, N = 1..7",
        entries,
        [
            Fr(3, 2),
            Fr(76, 7),
            Fr(289, 18),
            Fr(216, 13),
            Fr(4031, 242),
            Fr(15044, 903),
            Fr(11229, 674),
        ],
    )
    exact(
        "O8 cost from (0, 1), N = 1..5",
        costs[:5],
        [18, math.inf, Fr(934, 55), Fr(64998, 3901), Fr(905302, 54339)],
    )
    a, b = np.array(A19, float), np.array(B19, float)
    p_star = solve_discrete_are(a, b, np.eye(2), np.eye(1))
    check("O8 optimal cost from (0, 1)", p_star[1, 1], 8 + 5 * math.sqrt(3), 1e-9)
    check("O8 optimal cost from (1, 0)", p_star[0, 0], 1.0, 1e-9)
    x, total = np.array([0.0, 1.0]), 0.0
    for _ in range(200):
        u = -float(greedy_gain(diag(0, 1), A19, B19)[0][1]) * x[1]
        total += float(x @ x) + u * u
        x = a @ x + b[:, 0] * u
    check(
        "O8 extra cost for N = 1, by simulation", total - p_star[1, 1], 10 - 5 * math.sqrt(3), 1e-9
    )
    k_star = np.linalg.solve(1 + b.T @ p_star @ b, b.T @ p_star @ a)
    closed = a - b @ k_star
    check("O8 optimal loop radius", max(abs(np.linalg.eigvals(closed))), 2 - math.sqrt(3), 1e-9)
    derivative = np.kron(closed.T, closed.T)
    radius = max(abs(np.linalg.eigvals(derivative)))
    check("O8 derivative of value iteration: spectral radius", radius, 0.0717967697245, 1e-9)
    check(
        "O8 derivative of value iteration: norm at E = I",
        np.linalg.norm(closed, 2) ** 2,
        14.0,
        1e-8,
    )
    rng = np.random.default_rng(0)
    worst = 0.0
    for _ in range(2000):
        e = rng.normal(size=(2, 2))
        e = e + e.T
        worst = max(worst, np.linalg.norm(closed.T @ e @ closed, 2) / np.linalg.norm(e, 2))
    true(f"O8 no symmetric E does better than I (best of 2000: {worst:.3f})", worst <= 14 + 1e-9)
    exact(
        "O8 radius for the terminal weights (0,2), (1,29/10), (1,3)",
        [radius_exact(loop_of(diag(*w))) for w in ((0, 2), (1, Fr(29, 10)), (1, 3))],
        [Fr(1, 3), Fr(50, 49), 1],
    )


# ---------------------------------------------------------------- orders of the loss


def minimize_on_line(objective, low: float, high: float) -> float:
    """Global minimizer on [low, high]: grid of 40001 points, then golden-section refinement."""
    grid = np.linspace(low, high, 40001)
    best = int(np.argmin(objective(grid)))
    a, b = grid[max(best - 1, 0)], grid[min(best + 1, len(grid) - 1)]
    ratio = (math.sqrt(5) - 1) / 2
    for _ in range(80):
        c, d = b - ratio * (b - a), a + ratio * (b - a)
        a, b = (a, d) if objective(c) < objective(d) else (c, b)
    return (a + b) / 2


def o9_orders() -> None:
    """O9: x+ = u with cost u^2/2 and gamma = 0.9; the optimal cost is 0."""
    g = 0.9
    for omega in (1.0, 10.0, 100.0):

        def objective(u, omega=omega):
            return 0.5 * u * u + g * np.sin(omega * u) / (g * omega**2)

        u = minimize_on_line(objective, -4 / omega, 4 / omega)
        loss = sum(g**k * 0.5 * u * u for k in range(600))
        check(
            f"O9 loss / sup error, V = sin(wy)/(0.9 w^2), w = {omega:g}",
            loss * g * omega**2,
            2.45811075363,
            1e-6,
        )
    d = brentq(lambda x: x - math.cos(x), 0, 1, xtol=1e-15)
    check("O9 number d with cos d = d", d, 0.739085133215, 1e-12)
    ratios = []
    for k in range(9):
        eps = 2.0**-k
        v = brentq(lambda x, e=eps: x + g * e * math.cos(x), -2, 0, xtol=1e-16)
        ratios.append(v * v / (2 * (1 - g)) / eps**2)
    want = (2.3986, 3.3997, 3.8578, 3.9996, 4.0372, 4.0468, 4.0492, 4.0498, 4.0499)
    for k, (got, value) in enumerate(zip(ratios, want, strict=True)):
        check(f"O9 loss / eps^2, V = eps sin y, eps = 2^-{k}", got, value, 6e-5)
    # Worst case at a fixed sup error: V drops from +1 to -1 just before u = r.
    eta, eps = 1e-3, 1.0
    r = math.sqrt(4 * g * eps * (1 - eta))
    u = minimize_on_line(
        lambda x: 0.5 * x * x + g * np.interp(x, [(1 - eta) * r, r], [eps, -eps]), -3, 3
    )
    loss = 0.5 * u * u / (1 - g)
    check("O9 loss / sup error for a steep V, bound 18", loss, 17.98, 5e-3)


# ---------------------------------------------------------------- relative error


def o10_relative_error() -> None:
    """O10 and A3: relative-error theorem on P1, its sharp example, horizon estimates."""
    c = 2 + SQRT5
    check("O10 allowed relative error 1/(2C-1), C = p_*", 1 / (2 * c - 1), 0.133830541364, 1e-12)
    limit = bisect_discount(lambda e: scalar_loop((1 - e) * float(c)) < 1, 0.0, 1.0)
    check("A3 P1, V = (1 - eps) v_*: the loop is stable up to eps", limit, 0.763932022500, 1e-12)
    check("A3 the same limit as 1 - 1/C", 1 - 1 / c, 0.763932022500, 1e-12)
    # Sharp example with an error from below only: its loop multiplies x by (1 - 1/C)/(1 - eps).
    limit = bisect_discount(lambda e: (1 - 1 / float(c)) / (1 - e) < 1, 0.0, 0.9)
    check("A3 Theorem 19.4 with an error from below only: up to 1/C", limit, 0.236067977500, 1e-12)
    examples = (
        (Fr(3), Fr(1, 10), Fr(9, 5)),
        (Fr(5, 2), Fr(1, 7), Fr(2)),
        (Fr(4), Fr(1, 8), Fr(7)),
    )
    for growth, eps, want in examples:
        rho = (1 + eps) / (1 - eps) * (1 - 1 / growth)
        beta = (1 - growth * eps - (growth - 1) * eps) / (1 - eps)
        exact(f"O10 sharp example C = {growth}, eps = {eps}: 1/beta", 1 / beta, want)
        # 'always the second action': cost x/C per step, state multiplied by rho.
        x, total = 1.0, 0.0
        for _ in range(4000):
            total += x / float(growth)
            x *= float(rho)
        check(f"O10 sharp example C = {growth}, eps = {eps}: cost", total, float(want), 1e-9)
    growths, p = [], Fr(0)
    for _ in range(12):
        p = scalar_riccati(p)
        growths.append(p)  # V_k = p x^2 and inf_u l = x^2
    shrink = all(1 - dec(v) / c <= (1 - 1 / c) ** n for n, v in enumerate(growths, 1))
    true("O10 value iteration from 0: relative error at most (1 - 1/C)^n, n <= 12", shrink)
    check(
        "O10 horizon threshold for C = p_*",
        1 + c.ln() / (c.ln() - (c - 1).ln()),
        6.36116459616,
        1e-10,
    )
    by_theorem = next(n for n in range(2, 40) if c * (1 - 1 / c) ** (n - 1) < 1)
    exact("O10 smallest N with a guarantee: Corollary 19.2", by_theorem, 7)
    exact("O10 smallest N with a guarantee: Gruene's equation (23)", _gruene(growths), 6)
    loops = [abs(first_move(n)) for n in range(1, 5)]
    exact("O10 smallest N with a stable loop", 1 + next(i for i, x in enumerate(loops) if x < 1), 3)


def _gruene(growths) -> int:
    """Smallest N with a positive estimate in equation (23) of Gruene 2019."""
    for n in range(2, len(growths) + 1):
        top = bottom = Fr(1)
        for g in growths[1:n]:
            top *= g - 1
            bottom *= g
        if 1 - (growths[n - 1] - 1) * top / (bottom - top) > 0:
            return n
    raise SystemExit("no horizon found")


# ---------------------------------------------------------------- discount


def discounted_scalar(a: float, g: float) -> tuple[float, float]:
    """Riccati solution and loop multiplier for q = r = b = 1, by value iteration."""
    p = 0.0
    for _ in range(4000):
        new = 1 + g * a * a * p / (1 + g * p)
        if new == p:
            break
        p = new
    return p, a / (1 + g * p)


def bisect_discount(unstable, low: float, high: float) -> float:
    """Boundary between a discount where `unstable` holds and one where it does not."""
    state = unstable(low)
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if unstable(mid) == state else (low, mid)
    return (low + high) / 2


def o11_threshold() -> None:
    """O11 and A5: discount threshold of scalar plants with q = r = b = 1, by bisection."""
    for label, a, want in (("O11", 2.0, Fr(1, 3)), ("A5", 1.2, Fr(5, 31)), ("A5", 3.0, Fr(2, 7))):
        got = bisect_discount(lambda g, a=a: discounted_scalar(a, g)[1] > 1, 0.01, 1.0)
        check(f"{label} threshold for a = {a:g} ({want})", got, float(want), 1e-9)
    table = (
        (0.9, 4.156225470822, 0.421887264589),
        (0.4, 3.265564437075, 0.867217781463),
        (0.36, 3.114195153036, 0.942902423482),
        (1 / 3, 3.0, 1.0),
        (0.2, 2.236067977500, 1.381966011250),
    )
    for g, p, mu in table:
        got = discounted_scalar(2.0, g)
        check(f"O11 a = 2, discount {g:.4g}: p", got[0], p, 1e-11)
        check(f"O11 a = 2, discount {g:.4g}: multiplier", got[1], mu, 1e-11)
    grid = np.linspace(1.01, 8, 6991)
    values = (grid - 1) / (1 + grid * (grid - 1))
    best = int(np.argmax(values))
    check("A5 plant with the largest threshold", grid[best], 2.0, 2e-3)
    check("A5 largest threshold", values[best], 1 / 3, 1e-6)


def o12_window() -> None:
    """O12: discounts for which the optimal loop of the published two-state plant is unstable."""
    a = np.array([[-0.97, 0.0], [3.88, 0.97]])
    b = np.array([[2.0], [-1.0]])
    q, r = np.diag([2.0, 3.0]), 5.0

    def unstable(g: float) -> bool:
        p = np.zeros((2, 2))
        for _ in range(120):
            s = r + g * (b.T @ p @ b)[0, 0]
            k = g * (b.T @ p @ a) / s
            closed = a - b @ k
            p = q + r * k.T @ k + g * closed.T @ p @ closed
        half, det = np.trace(closed) / 2, np.linalg.det(closed)
        disc = half * half - det
        rad = abs(half) + math.sqrt(disc) if disc >= 0 else math.sqrt(det)
        return rad >= 1

    true("O12 the uncontrolled plant is stable", max(abs(np.linalg.eigvals(a))) < 1)
    check(
        "O12 lower end of the unstable window",
        bisect_discount(unstable, 0.001, 0.06),
        0.0199898,
        5e-8,
    )
    check(
        "O12 upper end of the unstable window",
        bisect_discount(unstable, 0.06, 0.4),
        0.1258826,
        5e-8,
    )
    true("O12 stable at 0.5 and at 0.99", not unstable(0.5) and not unstable(0.99))


# ---------------------------------------------------------------- the exact diagram


def drift(x):
    """Drift a(x) = 2x/(1+x^2) of Theorem 19.6."""
    return 2 * x / (1 + x * x)


def drift1(x):
    """First derivative of the drift."""
    return 2 * (1 - x * x) / (1 + x * x) ** 2


def drift2(x):
    """Second derivative of the drift."""
    return -4 * x * (3 - x * x) / (1 + x * x) ** 3


def one_state_variation(x: float, g: float) -> float:
    """Half the derivative of the cost when one state of the constant path x is moved."""
    return (x - drift(x)) + g * (x + (drift(x) - x) * drift1(x))


def steady_states(g: float) -> list[float]:
    """Zeros in (0, 1) of the one-state variation, by a scan and bisection."""
    grid = np.linspace(1e-6, 1 - 1e-9, 4001)
    values = one_state_variation(grid, g)
    signs = np.nonzero(np.sign(values[:-1]) != np.sign(values[1:]))[0]
    return [brentq(one_state_variation, grid[i], grid[i + 1], args=(g,), xtol=1e-15) for i in signs]


def loop_slope(x: float, g: float) -> float:
    """Slope of the optimal loop at a steady state, from value iteration for the second variation."""
    m = drift(x) - x
    curvature = 1 + drift1(x) ** 2 + m * drift2(x)
    p = 0.0
    for _ in range(5000):
        p = curvature - drift1(x) ** 2 / (1 + g * p)
    return drift1(x) / (1 + g * p)


def o13_steady_states() -> None:
    """O13: steady states of the optimal loop for the drift 2x/(1+x^2), and their stability."""
    s_f = np.roots([1, -1, 5, -1])
    s_f = float(s_f[abs(s_f.imag) < 1e-12].real[0])
    g_f = np.roots([31, 18, -1, -4])
    g_f = float(g_f[abs(g_f.imag) < 1e-12].real[0])
    check("O13 fold: discount, root of the cubic", g_f, 0.383036300777, 1e-11)
    check("O13 fold: state, root of the cubic", math.sqrt(s_f), 0.454734531928, 1e-11)
    check("O13 fold: square of the state", s_f, 0.206783, 5e-7)
    fold = bisect_discount(lambda g: len(steady_states(g)) > 0, 0.36, 0.45)
    check("O13 fold: largest discount with a steady state, by scanning", fold, g_f, 1e-6)
    pair = steady_states(g_f - 1e-6)
    check("O13 fold: the two states meet at", sum(pair) / 2, math.sqrt(s_f), 1e-5)
    x = np.linspace(1e-3, 1, 20001)
    rest, away = one_state_variation(x, g_f), np.abs(x - math.sqrt(s_f)) > 1e-3
    true("O13 at the fold every state but x_f shrinks", bool(np.all(rest[away] > 0)))
    check("O13 at the fold x_f stays", one_state_variation(math.sqrt(s_f), g_f), 0.0, 1e-12)
    want = {
        0.25: (0.754979195449,),
        0.30: (0.694339258771,),
        1 / 3: (0.643594252905582,),
        0.36: (0.262553971450, 0.587434164457),
        0.38: (0.396792647344, 0.506155908274),
    }
    for g, states in want.items():
        got = [x for x in steady_states(g) if x > 1e-3]
        exact(f"O13 number of steady states at discount {g:.4g}", len(got), len(states))
        for x, value in zip(got, states, strict=True):
            check(f"O13 steady state at discount {g:.4g}", x, value, 1e-11)
    check("O13 state at 1/3 is sqrt(sqrt(2)-1)", want[1 / 3][0], math.sqrt(math.sqrt(2) - 1), 1e-12)
    slopes = {0.36: (1.1250152, 0.6489576), 0.38: (1.1134941, 0.8662784)}
    for g, values in slopes.items():
        for x, value in zip(steady_states(g), values, strict=True):
            check(f"O13 slope of the loop at {x:.4f}, discount {g}", loop_slope(x, g), value, 1e-7)
    x = 1e-3
    near_zero = bisect_discount(lambda g: one_state_variation(x, g) > 0, 0.2, 0.5)
    check("O13 slope of the branch at the origin, in x^2", (near_zero - 1 / 3) / x**2, 4 / 9, 1e-5)
    s = np.linspace(0, 1, 20001)
    closed_form = (1 + s - s**2 - s**3) / (3 - s + 5 * s**2 + s**3)
    x = np.sqrt(s[1:-1])
    residual = np.max(np.abs(one_state_variation(x, closed_form[1:-1])))
    check("O13 formula for the branch, largest residual", residual, 0.0, 1e-13)


class GridLoop:
    """Value iteration on [-1.5, 1.5] on a uniform grid; minimizers are refined by a parabola."""

    def __init__(self, g: float, n: int = 1201) -> None:
        self.g, self.y = g, np.linspace(-1.5, 1.5, n)
        self.h = self.y[1] - self.y[0]
        square = (self.y[None, :] - drift(self.y)[:, None]) ** 2
        self.v, table = np.zeros(n), np.empty_like(square)
        for _ in range(math.ceil(math.log(1e-11) / math.log(g))):
            np.add(square, g * self.v[None, :], out=table)
            self.v = self.y**2 + self._minimum(table)[0]

    def _minimum(self, table):
        rows = np.arange(table.shape[0])
        i = np.clip(np.argmin(table, axis=1), 1, table.shape[1] - 2)
        left, mid, right = table[rows, i - 1], table[rows, i], table[rows, i + 1]
        bend = left - 2 * mid + right
        shift = 0.5 * (left - right) / bend
        return mid - 0.125 * (left - right) ** 2 / bend, self.y[i] + shift * self.h

    def step(self, x):
        """Successors of the states x under the policy that is greedy for the computed value."""
        x = np.atleast_1d(np.asarray(x, float))
        table = (self.y[None, :] - drift(x)[:, None]) ** 2 + self.g * self.v[None, :]
        return self._minimum(table)[1]


def o14_orbits() -> None:
    """O14: orbits of the optimal loop at discount 0.36 by value iteration, and the sign rule."""
    loop = GridLoop(0.36)
    starts = (0.05, 0.25, 0.28, 1.0, 3.6, 4.1, 50.0, -0.28)
    x = np.array(starts)
    for _ in range(600):
        x = loop.step(x)
    ends = (0, 0, 0.587434, 0.587434, 0.587434, 0, 0, -0.587434)
    for start, got, value in zip(starts, x, ends, strict=True):
        check(f"O14 discount 0.36, orbit from {start:g} ends at", got, value, 1e-4)
    outer = 1 / steady_states(0.36)[0]
    check("O14 outer end of the basin of the stable state", outer, 3.8087407, 1e-7)
    for g in (0.2, 1 / 3, 0.36, 0.38, 0.39, 0.6):
        loop = GridLoop(g, n=801)
        x = np.linspace(0.02, 1.0, 197)
        roots = steady_states(g) or [9.0]
        x = x[np.min([np.abs(x - r) for r in roots], axis=0) > 0.01]
        moves = loop.step(x) - x
        label = f"O14 discount {g:.4g}: |x| grows exactly where the branch formula says"
        true(label, bool(np.all((moves > 0) == (one_state_variation(x, g) < 0))))


def o15_proof_constants() -> None:
    """O15: constants in the proof of Theorem 19.6, and the two bounds that its induction carries."""
    x = np.linspace(0, 1, 200001)
    bend = np.abs(drift2(x))
    best = int(np.argmax(bend))
    check("O15 largest |a''| on [0, 1]", bend[best], 1.5 + math.sqrt(2), 1e-9)
    check("O15 it is attained at sqrt(2) - 1", x[best], math.sqrt(2) - 1, 1e-5)
    kappa = 1 / bend[best]
    check("O15 kappa = 6 - 4 sqrt(2)", kappa, 6 - 4 * math.sqrt(2), 1e-10)
    level = (1 - kappa) + kappa * drift1(1 - kappa)
    check("O15 (1 - kappa) + kappa a'(1 - kappa)", level, 0.847275, 5e-7)
    check("O15 discount up to which the bound closes", kappa / level, 0.404999, 5e-7)
    loop = GridLoop(0.4, n=801)
    x = np.linspace(0.0, 1.0, 401)
    m = drift(x) - loop.step(x)
    true("O15 discount 0.4: 0 <= a(x) - c(x) <= kappa", bool(np.all((m > -1e-6) & (m < kappa))))
    true("O15 discount 0.4: a(x) - c(x) is nondecreasing", bool(np.all(np.diff(m) >= -1e-6)))


# ---------------------------------------------------------------- average cost


def p2_plant():
    """A, B, Q, R of P2, the double integrator."""
    return np.array([[1.0, 1.0], [0.0, 1.0]]), np.array([[0.5], [1.0]]), np.eye(2), np.eye(1)


def o16_average_cost() -> None:
    """O16: (1 - gamma) times the discounted cost of P2 from x = 0 with unit noise."""
    a, b, q, r = p2_plant()
    p = solve_discrete_are(a, b, q, r)
    k = np.linalg.solve(r + b.T @ p @ b, b.T @ p @ a)
    cov = solve_discrete_lyapunov(a - b @ k, np.eye(2))
    check(
        "O16 average cost of K from the stationary covariance",
        np.trace((q + k.T @ k) @ cov),
        4.95458441827,
        1e-9,
    )
    check("O16 tr P", np.trace(p), 4.95458441827, 1e-9)
    for g, want in (
        (0.9, 4.23272592571),
        (0.99, 4.88020688400),
        (0.999, 4.94712464465),
        (0.9999, 4.95383822061),
    ):
        w = math.sqrt(g)
        p = solve_discrete_are(w * a, w * b, q, r)
        k = np.linalg.solve(r + g * b.T @ p @ b, g * b.T @ p @ a)
        # S = sum gamma^k E x_k x_k' from x_0 = 0 solves S = gamma (A-BK) S (A-BK)' + gamma/(1-gamma) W.
        s = solve_discrete_lyapunov(w * (a - b @ k), g / (1 - g) * np.eye(2))
        got = (1 - g) * np.trace((q + k.T @ k) @ s)
        check(f"O16 (1-gamma) v(0) at discount {g}", got, want, 1e-8)
        check(f"O16 gamma tr P_gamma at discount {g}", g * np.trace(p), want, 1e-8)
    # The matrices increase with the discount.
    chain = [
        solve_discrete_are(math.sqrt(g) * a, math.sqrt(g) * b, q, r)
        for g in (0.1, 0.5, 0.9, 0.99, 1.0)
    ]
    lowest = min(np.linalg.eigvalsh(y - x)[0] for x, y in itertools.pairwise(chain))
    true("O16 P_gamma increases with the discount", lowest > 0)


# ---------------------------------------------------------------- one-state game


def o17_game() -> None:
    """O17: a one-state game with discount 3/4 on which Newton-type policy iteration cycles."""

    def entries(v, g):
        return ((Fr(0), g * (v - 1)), (g * (v + 1), g * (v - 1)))

    def backup(v, g):
        t = entries(v, g)
        upper = min(max(row) for row in t)
        lower = max(min(t[0][j], t[1][j]) for j in range(2))
        if upper != lower:
            raise SystemExit("the game has no saddle point in pure strategies")
        return upper

    def policy_iteration(v, g):
        t = entries(v, g)
        row = min((0, 1), key=lambda i: max(t[i]))
        col = max((0, 1), key=lambda j: min(t[0][j], t[1][j]))
        stops = (row, col) == (0, 0)
        reward = {(0, 0): Fr(0), (1, 0): g, (0, 1): -g, (1, 1): -g}[(row, col)]
        return reward if stops else reward / (1 - g)

    g, v, trail = Fr(3, 4), Fr(2), []
    for _ in range(4):
        trail.append(v := policy_iteration(v, g))
    exact("O17 game, discount 3/4, policy iteration from 2", trail, [-3, 3, -3, 3])
    v = Fr(2)
    for _ in range(12):
        v = backup(v, g)
    exact("O17 game, value iteration from 2 reaches", v, 0)
    v = Fr(2)
    for _ in range(3):
        v = policy_iteration(v, Fr(2, 5))
    exact("O17 game, discount 2/5, policy iteration reaches", v, 0)


# ---------------------------------------------------------------- random linear plants


def o18_random_plants() -> None:
    """O18: Proposition 19.1 (b) and Theorem 19.3 (a) to (d) on 100 random plants."""
    rng = np.random.default_rng(19)
    worst = dict.fromkeys(("square", "cost", "gain", "derivative", "limit"), 0.0)

    def gain(p):
        return np.linalg.solve(r + b.T @ p @ b, b.T @ p @ a)

    def riccati(p):
        k = gain(p)
        return q + k.T @ r @ k + (a - b @ k).T @ p @ (a - b @ k)

    def record(name, x, y):
        size = max(1.0, np.abs(y).max())
        worst[name] = max(worst[name], np.abs(np.asarray(x) - np.asarray(y)).max() / size)

    for _ in range(100):
        n, m = int(rng.integers(2, 5)), int(rng.integers(1, 3))
        a, b = rng.normal(size=(n, n)), rng.normal(size=(n, m))
        a *= rng.uniform(0.5, 1.5) / max(abs(np.linalg.eigvals(a)))
        c = rng.normal(size=(int(rng.integers(1, n + 1)), n))  # Q = c'c is often singular
        q, r = c.T @ c, np.eye(m)
        p = solve_discrete_are(a, b, q, r)
        k, big = gain(p), r + b.T @ p @ b
        x, u = rng.normal(size=n), rng.normal(size=m)
        after = a @ x + b @ u
        gap = x @ q @ x + u @ r @ u + after @ p @ after - x @ p @ x
        record("square", gap, (u + k @ x) @ big @ (u + k @ x))
        e = rng.normal(size=(n, n))
        near = p + 0.05 * e @ e.T  # close to P: the greedy loop has to be stable
        kn = gain(near)
        formula = np.linalg.solve(r + b.T @ near @ b, b.T @ (near - p) @ (a - b @ k))
        record("gain", kn - k, formula)
        h, state, cost, loss = a - b @ kn, x.copy(), 0.0, 0.0
        if max(abs(np.linalg.eigvals(h))) >= 1:
            raise SystemExit("the greedy loop is not stable")
        while np.abs(state).max() > 1e-12:
            cost += state @ q @ state + (kn @ state) @ r @ (kn @ state)
            miss = (kn - k) @ state
            loss += miss @ big @ miss
            state = h @ state
        record("cost", cost, x @ p @ x + loss)
        e, step = (e + e.T) / 2, 1e-5
        slope = (riccati(near + step * e) - riccati(near - step * e)) / (2 * step)
        record("derivative", slope, h.T @ e @ h)
        value = rng.normal(size=(n, n))
        value = value @ value.T
        for _ in range(3000):
            before, value = value, riccati(value)
            if np.abs(value - before).max() < 1e-13 * np.abs(value).max():
                break
        record("limit", value, p)
    labels = {
        "square": "O18 q_* - v_* is the square in Theorem 19.3 (a)",
        "cost": "O18 cost of a gain by simulation, formula in (b)",
        "gain": "O18 greedy gain, formula in (c)",
        "limit": "O18 Riccati iterates from random matrices tend to P (d)",
        "derivative": "O18 derivative of the Riccati map, Proposition 19.1 (b)",
    }
    for name, label in labels.items():
        check(label, worst[name], 0.0, 1e-6)


# ---------------------------------------------------------------- lookahead on a nonlinear plant


class RolloutLab:
    """Drift 2x/(1+x^2) at discount g on [-2, 2]: greedy step for a value, cost of a feedback."""

    def __init__(self, g: float, n: int = 801) -> None:
        self.g, self.y = g, np.linspace(-2.0, 2.0, n)
        self.start = int(np.argmin(np.abs(self.y - 1.0)))
        self.steps = math.ceil(math.log(1e-13) / math.log(g))

    def lookahead(self, value):
        """Successors chosen by one-step lookahead with `value`, and the minimum itself."""
        z = drift(self.y)
        table = (self.y[None, :] - z[:, None]) ** 2 + self.g * value[None, :]
        best = np.clip(np.argmin(table, axis=1), 2, len(self.y) - 3)
        spline = CubicSpline(self.y, value)
        first, second = spline.derivative(1), spline.derivative(2)
        s = self.y[best].copy()
        for _ in range(8):
            s -= (2 * (s - z) + self.g * first(s)) / (2 + self.g * second(s))
            s = np.clip(s, -2.0, 2.0)
        return s, self.y**2 + (s - z) ** 2 + self.g * spline(s)

    def cost(self, successor):
        """Discounted cost of a closed loop from every grid point, by simulation."""
        x, total, weight = self.y.copy(), np.zeros_like(self.y), 1.0
        for _ in range(self.steps):
            after = successor(x)
            total += weight * (x * x + (after - drift(x)) ** 2)
            weight, x = weight * self.g, after
        return total

    def greedy_cost(self, value):
        """Cost of the policy that is greedy for `value`."""
        return self.cost(CubicSpline(self.y, self.lookahead(value)[0]))


def a6_rollout() -> None:
    """A6: repeated rollout and N-step lookahead for the drift 2x/(1+x^2), discount 0.9, x = 1."""
    lab = RolloutLab(0.9)
    value, costs = lab.cost(lambda x: 0 * x), []
    for _ in range(6):
        costs.append(value[lab.start])
        value = lab.greedy_cost(value)
    optimum = value[lab.start]
    check("A6 optimal cost from x = 1", optimum, 1.77525923, 1e-7)
    for k, want in enumerate((2.0, 1.78108, 1.775264)):
        check(
            f"A6 cost after {k} rollout steps from u = -a(x)",
            costs[k],
            want,
            1e-6 if k == 2 else 5e-6,
        )
    losses = [c - optimum for c in costs]
    for k, (want, tol) in enumerate(((0.2247, 5e-5), (0.0058, 5e-5), (4.4e-6, 5e-8))):
        check(f"A6 loss after {k} rollout steps", losses[k], want, tol)
    for k, want in ((1, 0.1153), (2, 0.1292)):
        check(f"A6 loss / (previous loss)^2, step {k}", losses[k] / losses[k - 1] ** 2, want, 5e-5)
    value = np.zeros_like(lab.y)
    for n, want in enumerate((10.0, 2.97255, 1.80808, 1.776283, 1.775286, 1.775260), 1):
        check(
            f"A6 cost of {n}-step lookahead from V = 0",
            lab.greedy_cost(value)[lab.start],
            want,
            5e-6,
        )
        value = lab.lookahead(value)[1]


# ---------------------------------------------------------------- answers of the exercises


def a1_flat_bottom() -> None:
    """A1: P1 with the terminal cost p_* max(y^2 - eta^2, 0), one-step lookahead."""
    p = 2 + math.sqrt(5)
    counts = []
    for eta in (1e-1, 1e-2, 1e-3, 1e-4):

        def successor(x, eta=eta):
            """Minimizer of (y - 2x)^2 + F(y) for x > 0: bisection on the increasing derivative."""
            low, high = 0.0, 2 * x
            for _ in range(200):
                y = (low + high) / 2
                slope = 2 * (y - 2 * x) + (2 * p * y if y > eta else 0.0)
                low, high = (low, y) if slope > 0 else (y, high)
            return (low + high) / 2

        x, steps = 1.0, 0
        while abs(x - eta) > 1e-9 * eta:
            x, steps = successor(x), steps + 1
        counts.append(steps)
        for _ in range(50):
            x = successor(x)
        stage = x * x + (successor(x) - 2 * x) ** 2
        check(f"A1 eta = {eta:g}: cost per step for ever, over eta^2", stage / eta**2, 2.0, 1e-6)
        u = successor(eta) - 2 * eta
        gap = eta**2 + u * u + p * successor(eta) ** 2 - p * eta**2
        check(f"A1 eta = {eta:g}: gap at eta, over eta^2", gap / eta**2, 2.0, 1e-6)
        x = eta / 1000
        for _ in range(60):
            x = successor(x)
        check(f"A1 eta = {eta:g}: orbit from eta/1000 ends at eta times", x / eta, 1.0, 1e-9)
    exact("A1 steps from 1 to eta = 10^-1..10^-4", counts, [3, 5, 8, 10])


def a4_policy_gradient() -> None:
    """A4: the gradient step K - eta (R+B'PB)^-1 grad J Sigma^-1 with eta = 1/2 and eta = 1."""

    def cost(k):
        return policy_cost(k)

    k, gains, costs = Fr(3, 2), [], [cost(Fr(3, 2))]
    for _ in range(3):
        p = cost(k)
        k = 2 * p / (1 + p)
        gains.append(k)
        costs.append(cost(k))
    exact(
        "A4 P1, policy iteration from 3/2: gains",
        gains,
        [Fr(13, 8), Fr(233, 144), Fr(75025, 46368)],
    )
    exact("A4 P1: costs", costs[:3], [Fr(13, 3), Fr(233, 55), Fr(75025, 17711)])
    exact("A4 P1, eta = 1 gives 7/4 with the same cost", cost(Fr(7, 4)), Fr(13, 3))
    # The gradient by finite differences: J(k) = p(k) * E x0^2, Sigma = E x0^2 / (1 - c^2).
    k0, h = 1.5, 1e-6
    gradient = (cost(k0 + h) - cost(k0 - h)) / (2 * h)
    sigma = 1 / (1 - (2 - k0) ** 2)
    direction = gradient / sigma / (1 + cost(k0))
    check("A4 P1, eta = 1/2 with a numerical gradient", k0 - 0.5 * direction, 13 / 8, 1e-8)
    check("A4 P1, eta = 1 with a numerical gradient", k0 - direction, 7 / 4, 1e-8)
    a = [[Fr(1), Fr(1)], [Fr(0), Fr(1)]]
    b = [[Fr(1, 2)], [Fr(1)]]

    def matrix_cost(k):
        return stein(add(a, matmul(b, k), -1), add(EYE, matmul(transpose(k), k)))

    k = [[Fr(1, 2), Fr(1)]]
    p = matrix_cost(k)
    new = greedy_gain(p, a, b)
    twice = add([[2 * x for x in new[0]]], k, -1)
    exact("A4 P2, greedy gain after (1/2, 1)", new[0], [Fr(7, 16), Fr(33, 32)])
    exact("A4 P2, full step after (1/2, 1)", twice[0], [Fr(3, 8), Fr(17, 16)])
    traces = [m[0][0] + m[1][1] for m in (p, matrix_cost(new), matrix_cost(twice))]
    exact("A4 P2, costs tr P", traces, [Fr(241, 48), Fr(223635, 45136), Fr(241, 48)])
    exact("A4 P2, the full step returns the same matrix", matrix_cost(twice) == p, True)


def capsule_inertia(mass: float, length: float, radius: float) -> float:
    """Inertia of a capsule about its centre, across the axis: a cylinder and two half balls."""
    cylinder, balls = radius**2 * length, 4 * radius**3 / 3  # volumes over pi
    density = mass / (cylinder + balls)
    offset = length**2 / 4 + 3 * length * radius / 8 + 2 * radius**2 / 5
    return density * (cylinder * (3 * radius**2 + length**2) / 12 + balls * offset)


def cart_pole(inertia: float, step: float, friction=(0.0, 0.0)):
    """Cart of 1 kg with a pole of 0.1 kg, its centre 0.5 m above the pivot, held force, upright.

    States: position of the cart, angle of the pole, and the rates of both. Friction: rail, pivot.
    """
    mass, arm, gravity = 0.1, 0.5, 9.81
    kinetic = np.array([[1 + mass, mass * arm], [mass * arm, inertia + mass * arm**2]])
    flow = np.zeros((5, 5))
    flow[:2, 2:4] = np.eye(2)
    flow[2:4, 1] = np.linalg.solve(kinetic, [0, mass * gravity * arm])
    flow[2:4, 2:4] = -np.linalg.solve(kinetic, np.diag(friction))
    flow[2:4, 4] = np.linalg.solve(kinetic, [1, 0])
    sampled = expm(step * flow)
    return sampled[:4, :4], sampled[:4, 4:]


def transfer_zeros(a, b) -> list[float]:
    """Zeros from the input to the first state: z for which [[A - z, B], [C, 0]] is singular."""
    n = len(a)
    pencil = np.block([[a, b], [np.eye(1, n), np.zeros((1, 1))]])
    zeros = eigvals(pencil, np.diag([1.0] * n + [0.0]))
    return sorted(z.real for z in zeros if np.isfinite(z) and abs(z) < 1e6)


def zero_by_formula(inertia: float, step: float) -> float:
    """Zero z_0 > 1 of the sampled cart-pole by the formula in the answer of Exercise 7 (b)."""
    mass, arm, gravity = 0.1, 0.5, 9.81
    moment = inertia + mass * arm**2
    swing = mass * gravity * arm / moment
    fall = (1 + mass) * mass * gravity * arm / ((1 + mass) * moment - (mass * arm) ** 2)
    sigma, growth = swing / fall, math.cosh(math.sqrt(fall) * step) - 1
    first, second = sigma * step**2 / 2, (1 - sigma) * growth / fall
    half = 1 + first * growth / (first + second)
    return half + math.sqrt(half**2 - 1)


def a7_identity() -> None:
    """A7: the identity in the answer of Exercise 7 (a), on 100 random plants with one input."""
    rng, worst = np.random.default_rng(7), 0.0
    for _ in range(100):
        n, g, r = int(rng.integers(2, 5)), rng.uniform(0.1, 0.99), rng.uniform(0.1, 2.0)
        a, b = rng.normal(size=(n, n)), rng.normal(size=(n, 1))
        c = rng.normal(size=(int(rng.integers(1, n + 1)), n))  # Q = c'c is often singular
        q, root, eye = c.T @ c, math.sqrt(g), np.eye(n)
        p = solve_discrete_are(root * a, root * b, q, np.array([[r]]))
        m = r + g * (b.T @ p @ b)[0, 0]
        closed = a - g * b @ (b.T @ p @ a) / m
        left, quotient = np.linalg.solve(eye / g - a, b), m
        for z in (1 / g, 1.0):
            quotient *= np.linalg.det(z * eye - closed) / np.linalg.det(z * eye - a)
        value = r + (left.T @ q @ np.linalg.solve(eye - a, b))[0, 0]
        worst = max(worst, abs(value - quotient) / max(1.0, abs(value)))
    check("A7 identity in (a), 100 random plants, relative error", worst, 0.0, 1e-6)


def a7_cart() -> None:
    """A7: discount at which the optimal loop of a pole on a cart has the multiplier 1."""

    def multipliers(weights, r: float, g: float):
        root, q = math.sqrt(g), np.diag(np.asarray(weights, float))
        p = solve_discrete_are(root * a, root * b, q, np.array([[r]]))
        return eigvals(a - g * b @ (b.T @ p @ a) / (r + g * (b.T @ p @ b)[0, 0]))

    carts = (
        ("Control Suite cart", capsule_inertia(0.1, 1.0, 0.045), 0.01, 3.775, 1.038469, 0.96296),
        ("second cart", 0.1 * 1.0**2 / 12, 0.02, 3.836, 1.079740, 0.92615),
    )
    for name, inertia, step, swing, zero, discount in carts:
        rate = math.sqrt(0.1 * 9.81 * 0.5 / (inertia + 0.1 * 0.5**2))
        check(f"A7 {name}: omega_0", rate, swing, 5e-4)
        a, b = cart_pole(inertia, step)
        zeros = transfer_zeros(a, b)
        above = [z for z in zeros if z > 1]
        exact(f"A7 {name}: zeros, zeros above 1", [len(zeros), len(above)], [3, 1])
        check(f"A7 {name}: zero above 1", above[0], zero, 5e-7)
        check(f"A7 {name}: the same by the formula", zero_by_formula(inertia, step), above[0], 1e-9)
        for weights, r in (((1, 1, 1, 1), 1.0), ((1, 1, 0, 10), 0.1), ((0.1, 1, 1, 0), 0.01)):

            def runs_away(g: float, weights=weights, r=r) -> bool:
                return any(m.real > 1 and abs(m.imag) < 1e-9 for m in multipliers(weights, r, g))

            got = bisect_discount(runs_away, 0.8, 0.999)
            label = f"A7 {name}, weights {weights}, {r}:"
            check(f"{label} multiplier 1 at", got, discount, 5e-6)
            check(f"{label} distance to 1/zero", got - 1 / above[0], 0.0, 1e-9)
            lower = np.linspace(0.05, got - 1e-3, 40)
            true(f"{label} a real one above 1 below it", all(runs_away(g) for g in lower))
        if name == "Control Suite cart":
            rubbed = transfer_zeros(*cart_pole(inertia, step, friction=(5e-4, 2e-6)))[-1]
            check(f"A7 {name}: shift by the friction", 1 / rubbed - 1 / above[0], 0.0, 1e-6)
    found = sorted(multipliers((1, 1, 0, 10), 0.1, 0.952), key=abs)[-1]
    check("A7 second cart, discount 0.952: real part", found.real, 1.00031, 5e-6)
    check("A7 second cart, discount 0.952: imaginary part", abs(found.imag), 0.01331, 5e-6)
    check("A7 second cart, discount 0.952: modulus", abs(found), 1.00040, 5e-6)
    largest = max(abs(multipliers((1, 1, 0, 10), 0.1, 0.96)))
    check("A7 second cart, discount 0.96: largest modulus", largest, 0.99902, 5e-6)


def main() -> None:
    """Check all rows, in the order of the tables."""
    o1_constants()
    o2_lookahead()
    o3_newton()
    o4_not_a_cost()
    o5_newton_basin()
    o6_two_state()
    o7_random()
    o7_o10_further()
    o8_longer_lookahead()
    o9_orders()
    o10_relative_error()
    o11_threshold()
    o12_window()
    o13_steady_states()
    o14_orbits()
    o15_proof_constants()
    o16_average_cost()
    o17_game()
    o18_random_plants()
    a1_flat_bottom()
    a4_policy_gradient()
    a6_rollout()
    a7_identity()
    a7_cart()
    print("all Week 19 oracles reproduced")


if __name__ == "__main__":
    main()
