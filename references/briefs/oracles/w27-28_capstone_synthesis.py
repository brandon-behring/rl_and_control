"""Oracles for the brief of Weeks 27 and 28 (references/briefs/w27-28_capstone_synthesis.md).

Every row of the brief's table "Numbers the companion must reproduce" is recomputed from its
definition. Run: python references/briefs/oracles/w27-28_capstone_synthesis.py [--full]
One line per number; the exit code is 1 at the first mismatch. Costs are minimized. P1 and P2 are
the plants of references/briefs/README.md. The second part of O13 (20 s) loads the script of Weeks
21 and 22 and runs only with --full.
"""

import importlib.util
import itertools
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np
from scipy import stats
from scipy.linalg import expm, solve_continuous_are, solve_continuous_lyapunov, solve_discrete_are
from scipy.optimize import brentq

PHI = (1 + math.sqrt(5)) / 2
P1_UNIT = (np.array([[1.0]]), np.array([[1.0]]))
P1_FAST = (np.array([[2.0]]), np.array([[1.0]]))
P2 = (np.array([[1.0, 1.0], [0.0, 1.0]]), np.array([[0.5], [1.0]]))


def check(label: str, computed: float, expected: float, tol: float) -> None:
    """Print one comparison and stop at the first one that fails."""
    ok = abs(computed - expected) <= tol
    print(
        f"{label:<66} {computed:.12g}  expected {expected:.12g}  "
        f"tol {tol:.0e}  {'ok' if ok else 'MISMATCH'}"
    )
    if not ok:
        raise SystemExit(1)


def exact(label: str, computed, expected) -> None:
    """The same for exact values: fractions, counts and infinity."""
    ok = computed == expected
    print(f"{label:<66} {computed}  expected {expected}  exact  {'ok' if ok else 'MISMATCH'}")
    if not ok:
        raise SystemExit(1)


# ------------------------------------------------------------------------- the price of latency


def optimal(plant) -> tuple[np.ndarray, np.ndarray]:
    """Riccati solution and gain for Q = I, R = 1."""
    a, b = plant
    p = solve_discrete_are(a, b, np.eye(len(a)), np.eye(1))
    return p, np.linalg.solve(1 + b.T @ p @ b, b.T @ p @ a)


def least_cost(plant, d: int) -> float:
    """Least average cost of any policy that sees x(t-d) and its own past inputs, for W = I.

    The state is (x(t-d), u(t-d), ..., u(t-1)); a new input enters at the end of the queue.
    """
    a, b = plant
    n = len(a)
    f, g, q = np.zeros((n + d, n + d)), np.zeros((n + d, 1)), np.zeros((n + d, n + d))
    f[:n, :n], q[:n, :n] = a, np.eye(n)
    if d == 0:
        g[:n] = b
    else:
        f[:n, n : n + 1] = b
        f[n : n + d - 1, n + 1 : n + d] = np.eye(d - 1)
        g[-1] = 1
    return float(np.trace(solve_discrete_are(f, g, q, np.eye(1))[:n, :n]))


def loop_cost(plant, age, period: int, ignore: bool = False, steps: int = 240) -> float:
    """Average cost over the last period of a loop whose input at time t uses x(t - age(t)).

    Every variable is stored as its vector of coefficients with respect to the noises
    w(0), w(1), ..., so expectations are sums of squares and nothing is random. The controller
    predicts the present state from its model and its past inputs, or ignores the age.
    """
    a, b = plant
    n, k = len(a), optimal(plant)[1]
    x, u = [np.zeros((n, n * steps))], []
    for t in range(steps):
        s = max(t - age(t), 0)
        estimate = x[s]
        if not ignore:
            for j in range(s, t):
                estimate = a @ estimate + b @ u[j]
        u.append(-k @ estimate)
        new = a @ x[t] + b @ u[t]
        new[:, n * t : n * (t + 1)] += np.eye(n)
        x.append(new)
    last = range(steps - period, steps)
    return sum((x[t] ** 2).sum() + (u[t] ** 2).sum() for t in last) / period


def multipliers(plant, k: np.ndarray, d: int) -> np.ndarray:
    """Eigenvalues of the loop u(t) = -K x(t-d), on the state (x(t), x(t-1), ..., x(t-d))."""
    a, b = plant
    n = len(a)
    f = np.zeros((n * (d + 1), n * (d + 1)))
    f[:n, :n] = a
    f[:n, n * d :] -= b @ k
    f[n:, : n * d] += np.eye(n * d)
    return np.linalg.eigvals(f)


def radius(plant, k: np.ndarray, d: int) -> float:
    """Spectral radius of the same loop."""
    return float(np.abs(multipliers(plant, k, d)).max())


def o1_price_of_latency() -> None:
    """O1: J_d as the least cost over all policies, and as the cost of the predicting loop."""
    fast = [2 + math.sqrt(5) + (7 + 3 * math.sqrt(5)) * (4**d - 1) / 3 for d in range(4)]
    rows = (
        ("P1, a = 1", P1_UNIT, [PHI + d for d in range(4)], 1e-8),
        ("P1, a = 2", P1_FAST, fast, 1e-6),
        ("P2", P2, [4.954584, 11.557754, 23.895126, 43.966702], 1e-6),
    )
    for name, plant, expected, tol in rows:
        for d, value in enumerate(expected):
            check(f"O1 {name}, d = {d}: least cost", least_cost(plant, d), value, tol)
            attained = loop_cost(plant, lambda t, d=d: d, 1, steps=120)
            check("O1   cost of the gain on the predicted state", attained, value, tol)
    j = [least_cost(P2, d) for d in range(3)]
    check("O1 P2: J_1 / J_0", j[1] / j[0], 2.333, 1e-3)
    check("O1 P2: J_2 / J_0", j[2] / j[0], 4.823, 1e-3)


def o2_schedules() -> None:
    """O2: a solver busy for d periods that restarts at once; one plan every m steps."""
    for d in (1, 2, 3):  # the plan in force was computed from the state one block earlier
        cost = loop_cost(P1_UNIT, lambda t, d=d: d + t % d, d, steps=60 * d)
        check(f"O2 P1, a = 1, solver busy for {d} periods", cost, PHI + (3 * d - 1) / 2, 1e-9)
    busy = loop_cost(P2, lambda t: 2 + t % 2, 2)
    check("O2 P2, solver busy for 2 periods", busy, 33.930914, 1e-6)
    check("O2   the same over J_1", busy / least_cost(P2, 1), 2.936, 1e-3)
    for m in (2, 5):
        cost = loop_cost(P1_UNIT, lambda t, m=m: t % m, m, steps=60 * m)
        check(f"O2 P1, a = 1, a plan every {m} steps", cost, PHI + (m - 1) / 2, 1e-9)


def o3_ignored_delay() -> None:
    """O3: the loop whose controller ignores d steps: radius, multipliers, cost, growth."""
    k = optimal(P1_UNIT)[1]
    for d, value in ((1, PHI**-0.5), (2, 1.0), (3, 1.070177)):
        check(f"O3 P1, a = 1, d = {d}: radius", radius(P1_UNIT, k, d), value, 1e-6)
    fast = radius(P1_FAST, optimal(P1_FAST)[1], 1)
    check("O3 P1, a = 2, d = 1: radius", fast, math.sqrt(PHI), 1e-9)
    check("O3   the same number", fast, 1.272020, 1e-6)
    check("O3 P2, d = 1: radius", radius(P2, optimal(P2)[1], 1), 1.197699, 1e-6)
    roots = sorted(multipliers(P1_UNIT, k, 2), key=lambda z: z.real)
    check("O3 P1, a = 1, d = 2: real multiplier", roots[0].real, -1 / PHI, 1e-9)
    check("O3   argument of the pair over pi", abs(np.angle(roots[2])) / math.pi, 0.2, 1e-9)
    one = loop_cost(P1_UNIT, lambda t: 1, 1, ignore=True)
    check("O3 P1, a = 1, d = 1: average cost", one, PHI + 2, 1e-9)
    response = [1.0, 1.0, 1.0]  # x(t+1) = x(t) - K x(t-2) + w(t): answer to one unit kick
    while len(response) < 200:
        response.append(response[-1] - k[0, 0] * response[-3])
    growth = sum(r**2 for r in response[100:200]) / 100
    check("O3 P1, a = 1, d = 2: growth of the variance per step", growth, 0.607571, 1e-6)
    check("O3   closed form 2 / (13 - 6 phi)", growth, 2 / (13 - 6 * PHI), 1e-9)


def o4_critical_gain() -> None:
    """O4: largest gain that survives d ignored steps on P1 with a = 1, by bisection."""

    def size(k: float, d: int) -> float:
        return radius(P1_UNIT, np.array([[k]]), d)

    for d in range(6):
        limit = brentq(lambda k, d=d: size(k, d) - 1, 0.05, 3, xtol=1e-13)
        closed = 2 * math.sin(math.pi / (2 * (2 * d + 1)))
        check(f"O4 critical gain, d = {d}", limit, closed, 1e-6)
        if d == 2:
            check("O4   at d = 2 it is the optimal gain", limit, 1 / PHI, 1e-6)
        above = min(size(k, d) for k in np.linspace(closed + 1e-3, 4, 400))
        exact("O4   unstable at 400 larger gains up to 4", above > 1, True)


def o5_one_ignored_step() -> None:
    """O5: which plants x+ = a x + u keep a stable optimal loop when one step is ignored."""

    def excess(a: float) -> float:
        plant = (np.array([[a]]), np.array([[1.0]]))
        return radius(plant, optimal(plant)[1], 1) - 1

    limit = brentq(excess, 1.05, 1.95, xtol=1e-12)
    check("O5 largest a", limit, math.sqrt(2), 1e-8)
    p, k = optimal((np.array([[limit]]), np.array([[1.0]])))
    check("O5   gain there", k[0, 0], 1, 1e-7)
    check("O5   Riccati solution there", p[0, 0], 1 + math.sqrt(2), 1e-7)


def o5_any_gain() -> None:
    """O5: some gain tolerates d ignored steps just below a = 1 + 1/d and none just above."""
    for d in (1, 2, 3, 4):
        for shift, possible in ((-0.02, True), (0.02, False)):
            a = 1 + 1 / d + shift
            plant = (np.array([[a]]), np.array([[1.0]]))
            gains = np.concatenate((np.linspace(-3, 3, 1501), a - 1 + np.linspace(0, 0.02, 201)))
            best = min(radius(plant, np.array([[k]]), d) for k in gains)
            exact(f"O5 a gain works, d = {d}, a = {a:.4f} (radius {best:.4f})", best < 1, possible)


def o6_square() -> None:
    """O6: on P1 the cost with one step of delay is the square of the cost without delay."""
    for a in (0.5, 1.0, 1.7, 3.0):
        plant = (np.array([[a]]), np.array([[1.0]]))
        zero, one = (least_cost(plant, d) for d in (0, 1))
        check(f"O6 J_1 / J_0^2 at a = {a}", one / zero**2, 1, 1e-8)
    two = least_cost(P1_UNIT, 2) / least_cost(P1_UNIT, 0)
    check("O6 J_2 / J_0 at a = 1", two, math.sqrt(5), 1e-8)


def o7_delay_margin() -> None:
    """O7: phase margin over crossover frequency of the loop transfer K (zI - A)^-1 B."""
    rows = (
        ("P1, a = 1", P1_UNIT, 36.0, 72.0, 2.0),
        ("P1, a = 2", P1_FAST, 53.45, 29.77, 0.557),
        ("P2", P2, 65.53, 39.06, 0.596),
    )
    for name, plant, crossover, margin, steps in rows:
        a, b = plant
        k = optimal(plant)[1]

        def loop(w: float, a=a, b=b, k=k) -> complex:
            shifted = np.exp(1j * w) * np.eye(len(a)) - a
            return complex((k @ np.linalg.solve(shifted, b))[0, 0])

        grid = np.linspace(1e-3, math.pi, 2000)
        size = np.array([abs(loop(w)) for w in grid]) - 1
        cross = np.nonzero(np.diff(np.sign(size)))[0]
        exact(f"O7 {name}: number of crossover frequencies", len(cross), 1)
        w = brentq(lambda v, f=loop: abs(f(v)) - 1, grid[cross[0]], grid[cross[0] + 1], xtol=1e-14)
        phase = (np.angle(loop(w)) + math.pi) % (2 * math.pi)
        tol = 1e-8 if plant is P1_UNIT else 5e-3
        check("O7   crossover, degrees per step", math.degrees(w), crossover, tol)
        check("O7   phase margin, degrees", math.degrees(phase), margin, tol)
        check("O7   delay margin, steps", phase / w, steps, min(tol, 5e-4))


def o8_wrong_input_gain() -> None:
    """O8: largest true input gain, over the modelled one, that the predicting loop tolerates."""
    k = 1 / PHI

    def size(beta: float, d: int) -> float:
        # State (x(t), ..., x(t-d), u(t-1), ..., u(t-d)); u = -K (x(t-d) + all stored inputs).
        f = np.zeros((2 * d + 1, 2 * d + 1))
        rule = np.zeros(2 * d + 1)
        rule[d:] = -k
        f[0, 0] = 1
        f[0] += beta * rule
        for i in range(d):
            f[i + 1, i] = 1
            f[d + 1 + i] = rule if i == 0 else np.eye(2 * d + 1)[d + i]
        return float(np.abs(np.linalg.eigvals(f)).max())

    for d, value in ((0, 2 * PHI), (1, PHI**2)):
        limit = brentq(lambda beta, d=d: size(beta, d) - 1, 1.1, 5, xtol=1e-13)
        check(f"O8 P1, a = 1, largest input gain, d = {d}", limit, value, 1e-8)


# --------------------------------------------------------------------------- the fair benchmark


def network(sizes: tuple[int, ...]) -> tuple[int, int]:
    """Multiply-adds (one per weight, no biases) and activations of one evaluation."""
    return sum(np.zeros((m, n)).size for n, m in itertools.pairwise(sizes)), sum(sizes[1:-1])


def o9_operation_counts() -> None:
    """O9: work per decision, counted from the arrays that each controller stores."""
    a, b = P2
    horizon = 10
    p, k = optimal(P2)
    powers = [np.linalg.matrix_power(a, i) for i in range(horizon + 1)]
    free, forced = np.vstack(powers[1:]), np.zeros((2 * horizon, horizon))
    for i, j in itertools.product(range(horizon), repeat=2):
        if j <= i:
            forced[2 * i : 2 * i + 2, j : j + 1] = powers[i - j] @ b
    weight = np.eye(2 * horizon)
    weight[-2:, -2:] = p
    inverse = np.linalg.inv(forced.T @ weight @ forced + np.eye(horizon))
    linear = forced.T @ weight @ free
    gap = np.abs((inverse @ linear)[0] - k[0]).max()
    check("O9 first input of the plan minus the LQR input", gap, 0, 1e-9)
    policy, model = network((2, 64, 64, 1)), network((3, 64, 64, 2))
    exact("O9 LQR gain", k.size, 2)
    exact("O9 plan of 10 inputs, inverse stored", linear.size + inverse.size, 120)
    exact("O9 policy network: multiply-adds, activations", policy, (4288, 128))
    exact("O9 learned model, one step", model, (4416, 128))
    exact("O9 one rollout of 20 steps", tuple(20 * n for n in model), (88320, 2560))
    batch = tuple(512 * 20 * n for n in model)
    exact("O9 512 rollouts of 20 steps", batch, (45219840, 1310720))
    check("O9   in evaluations of the policy", batch[0] / policy[0], 10546, 0.5)


# ----------------------------------------------------------------------------------- statistics


def o10_racing_statistics() -> None:
    """O10: is a mean difference of 0.036 s, or 10 of 10 against 85 %, resolved?"""
    n, s1, s2, gap = 20, 0.10, 0.17, 5.804 - 5.768
    v1, v2 = s1**2 / n, s2**2 / n
    t, df = gap / math.sqrt(v1 + v2), (v1 + v2) ** 2 / (v1**2 / (n - 1) + v2**2 / (n - 1))
    check("O10 Welch t for 20 laps each", t, 0.816, 1e-3)
    check("O10 degrees of freedom", df, 30.7, 0.05)
    check("O10 p-value, two-sided", 2 * stats.t.sf(t, df), 0.42, 1e-3)
    laps, z = 2, stats.norm.ppf(0.975) + stats.norm.ppf(0.8)
    while gap / math.sqrt((s1**2 + s2**2) / laps) < z:
        laps += 1
    exact("O10 laps per side for 80 % power", laps, 236)
    check("O10 chance of 10 of 10 at a true rate of 85 %", 0.85**10, 0.197, 1e-3)


def o11_design_of_option_4() -> None:
    """O11: the rule 26 of 40 in three of four settings, and the settings themselves."""

    def at_least(k: int, n: int, p: Fr) -> Fr:
        return sum(math.comb(n, j) * p**j * (1 - p) ** (n - j) for j in range(k, n + 1))

    one = [at_least(26, 40, p) for p in (Fr(1, 2), Fr(7, 10))]
    check("O11 at least 26 of 40 if half of the seeds win", float(one[0]), 0.0403, 1e-4)
    check("O11 at least 26 of 40 if 70 % win", float(one[1]), 0.807, 1e-3)
    all_four = [float(at_least(3, 4, p)) for p in one]
    check("O11 support by luck, half win in all four settings", all_four[0], 2.5e-4, 1e-5)
    check("O11 support if 70 % win in all four settings", all_four[1], 0.831, 1e-3)
    for a, h, value in (
        (Fr(4, 5), Fr(1, 20), "1024/3125"),
        (Fr(1), Fr(1, 100), "4/25"),
        (Fr(1), Fr(1, 20), "4/5"),
        (Fr(6, 5), Fr(1, 100), "5184/15625"),
        (Fr(6, 5), Fr(1, 20), "5184/3125"),
    ):
        exact(f"O11 16 a^4 h at a = {float(a)}, h = {float(h)}", str(16 * a**4 * h), value)


def o11_certainty_equivalence() -> None:
    """O11: loss of certainty equivalence with the exact filter at a = 1, h = 1/20, simulated."""
    rng = np.random.default_rng(28)
    a, h, chains, steps, total = 1.0, 0.05, 4000, 4000, 0.0
    x, odds, sign = np.zeros(chains), np.zeros(chains), rng.choice([-1.0, 1.0], chains)
    for t in range(steps + 200):
        u = -a * x * np.where(odds >= 0, 1.0, -1.0)
        new = a * x + sign * u + rng.standard_normal(chains)
        seen = odds + 2 * u * (new - a * x)  # log-odds of b = 1 after the new measurement
        odds = np.logaddexp(math.log(1 - h) + seen, math.log(h))
        odds -= np.logaddexp(math.log(h) + seen, math.log(1 - h))
        sign = np.where(rng.random(chains) < h, -sign, sign)
        x = new
        total += float((x**2).mean()) if t >= 200 else 0.0
    check("O11 loss of certainty equivalence, 1.6e7 steps", total / steps - 1, 0.873, 0.015)


def o12_cost_of_the_options() -> None:
    """O12: processor hours of the four options from the measured time per run, days, and power."""
    memory, belief = (142 / 7.8e6, 223 / 7.8e6), (133 / 2.05e7, 205 / 2.05e7)  # seconds per step
    total = [0.0, 0.0]
    for label, seconds, low, high in (
        ("option 1, 400 runs of 5,000 steps", [400 * s for s in (34, 70)], 3.8, 7.8),
        ("option 1, 400 runs of 20,000 steps", [1600 * s for s in (34, 70)], 15.1, 31.1),
        ("option 2, 1,210 models", [2 * (170 + 435) * 10.4] * 2, 3.5, 3.5),
        ("option 3, 1,600 models", [4 * 400 * 10.4] * 2, 4.6, 4.6),
        ("option 4, 160 runs with memory", [160e8 * s for s in memory], 80.9, 127.1),
        ("option 4, 160 runs with the belief", [160e8 * s for s in belief], 28.8, 44.4),
        (
            "option 4, tuning",
            [72 * 2e7 * (m + b) for m, b in zip(memory, belief, strict=True)],
            9.9,
            15.4,
        ),
    ):
        check(f"O12 {label}: hours, low", seconds[0] / 3600, low, 0.05)
        check("O12   high", seconds[1] / 3600, high, 0.05)
        if "option 4" in label:
            total = [t + s / 3600 for t, s in zip(total, seconds, strict=True)]
    check("O12 option 4, all: hours, low, to the nearest ten", total[0], 120, 5)
    check("O12   high", total[1], 190, 5)
    arms = (
        ("option 2, state-space networks", 14 / 60, 7 / 60, 170, 0.81),
        ("option 2, gated networks", 6 / 60, 3 / 60, 435, 0.80),
        ("option 3", 7 / 120, 0.02, 400, 0.80),
    )
    for label, p, q, n, expected in arms:
        mean = (p + q) / 2
        noise = stats.norm.ppf(0.975) * math.sqrt(2 * mean * (1 - mean) / n)
        spread = math.sqrt((p * (1 - p) + q * (1 - q)) / n)
        power = stats.norm.cdf((p - q - noise) / spread)
        name = f"O12 {label}: power, {n} models, {100 * p:.1f} % against {100 * q:.1f} %"
        check(name, power, expected, 5e-3)
    # First test of option 2: lost loops per seed 0 to 9, over 12 cells of 2 architectures.
    one_step, many_steps = (0, 0, 0, 4, 2, 6, 0, 8, 0, 0), (0, 0, 0, 0, 0, 2, 0, 5, 0, 0)
    exact(
        "O12 first test: lost with the one-step and the 16-step loss",
        (sum(one_step), sum(many_steps)),
        (20, 7),
    )
    gain = [x - y for x, y in zip(one_step, many_steps, strict=True)]
    signs = list(itertools.product((1, -1), repeat=len(gain)))
    extreme = sum(
        abs(sum(s * g for s, g in zip(row, gain, strict=True))) >= sum(gain) for row in signs
    )
    exact(
        "O12   two-sided sign-flip test, the seed as the unit", str(Fr(extreme, len(signs))), "1/8"
    )
    check("O12 option 2 as recorded: days, 135 h twice as slow", 135 * 2 / 24, 11.25, 1e-9)
    check("O12   200 h four times as slow", 200 * 4 / 24, 33.3, 0.05)
    check("O12 option 3 as recorded: days, 150 runs of 2.7 h", 150 * 2.7 / 24, 16.9, 0.05)


def o13_near_best_loops(full: bool) -> None:
    """O13: what 0 of 2 says; with --full, loops near the best cost in a repeated experiment."""
    check("O13 0 of 2: upper end of the 95 % interval", 1 - 0.025**0.5, 0.842, 1e-3)
    if not full:
        print("O13 near-best loops of the repeated pendulum experiment: NOT run here, use --full")
        return
    sys.dont_write_bytecode = True  # an oracle writes no files
    path = Path(__file__).with_name("w21-22_model_based_rl.py")
    spec = importlib.util.spec_from_file_location("model_based_rl", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    lost_all, near, near_lost, cheapest = 0, 0, 0, math.inf
    for lag in (0.0, 0.05, 0.1, 0.15, 0.2):
        models = module.learned_models(lag)
        for weight in (0.001, 0.01, 0.1):
            lost, score = module.run_loops(models, lag, weight)
            ratio = score / score.max()  # a score is minus a cost, so this is cost over best cost
            lost_all += int(lost.sum())
            near += int((ratio <= 1.02).sum())
            near_lost += int((lost & (ratio <= 1.02)).sum())
            cheapest = min(cheapest, float(ratio[lost].min()))
    check("O13 repeat: lost loops, of 2,880", lost_all, 735, 60)
    check("O13 repeat: loops within 2 % of the best cost", near, 1402, 60)
    exact("O13   of these lost", near_lost, 0)
    check("O13 repeat: cost of the cheapest lost loop over the best", cheapest, 1.05, 0.03)


# ------------------------------------------------------------------------------- representation


def expert(a: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """LQR for dx = (A x + u) dt + dw, unit weights: Riccati solution, loop, covariance."""
    eye = np.eye(len(a))
    p = solve_continuous_are(a, eye, eye, eye)
    return p, a - p, solve_continuous_lyapunov(a - p, -eye)


def lqr_cost(a: np.ndarray, k: np.ndarray) -> float:
    """Average cost of u = -K x, infinite if the loop is not stable."""
    if np.linalg.eigvals(a - k).real.max() >= -1e-12:
        return math.inf
    x = solve_continuous_lyapunov(a - k, -np.eye(len(a)))
    return float(np.trace(x) + np.trace(k @ x @ k.T))


def o14_two_modes() -> None:
    """O14: the plant [[1/6, 7/12], [7/12, 1/6]]: numbers of its two modes and three costs."""
    a = np.array([[1 / 6, 7 / 12], [7 / 12, 1 / 6]])
    unstable, stable = np.array([1.0, 1.0]) / math.sqrt(2), np.array([1.0, -1.0]) / math.sqrt(2)
    p, loop, cov = expert(a)
    check("O14 growth rate of the unstable mode", unstable @ a @ unstable, 3 / 4, 1e-12)
    check("O14 growth rate of the stable mode", stable @ a @ stable, -5 / 12, 1e-12)
    for i, j, value in ((0, 0, 4 / 3), (0, 1, 2 / 3)):
        check(f"O14 P[{i}, {j}]", p[i, j], value, 1e-10)
    for i, j, value in ((0, 0, 28 / 65), (0, 1, -2 / 65)):
        check(
            f"O14 covariance of the state under optimal control [{i}, {j}]", cov[i, j], value, 1e-10
        )
    q, mirrored, same = expert(-a)
    check("O14 loops of A and -A", np.abs(loop - mirrored).max(), 0, 1e-10)
    check("O14 covariances of A and -A", np.abs(cov - same).max(), 0, 1e-10)
    check("O14 P(-A) P(A) - I", np.abs(q @ p - np.eye(2)).max(), 0, 1e-10)
    action, later = p @ cov @ p.T, expm(loop) @ cov
    for name, mode, variance, repeat, acted in (
        ("unstable", unstable, 2 / 5, math.exp(-5 / 4), 8 / 5),
        ("stable", stable, 6 / 13, math.exp(-13 / 12), 8 / 39),
    ):
        got = mode @ cov @ mode
        check(f"O14 {name} mode: variance", got, variance, 1e-10)
        check(
            "O14   correlation with itself after one time unit",
            mode @ later @ mode / got,
            repeat,
            1e-10,
        )
        check("O14   variance of the action", mode @ action @ mode, acted, 1e-10)
    check("O14 cost of the optimal controller", lqr_cost(a, p), 8 / 3, 1e-10)
    only = [np.outer(m, m) @ p for m in (unstable, stable)]
    check("O14 cost if it acts on the unstable mode only", lqr_cost(a, only[0]), 16 / 5, 1e-10)
    exact("O14 cost if it acts on the stable mode only", lqr_cost(a, only[1]), math.inf)


def o14_best_latent() -> None:
    """O14: the best one-dimensional latent z = e.x, by searches over the direction e."""
    a = np.diag([3 / 4, -5 / 12])
    _, loop, cov = expert(a)
    step = expm(loop)
    angles = np.linspace(0, math.pi, 1801)[:-1]
    left, repeat = [], []
    for e in np.stack([np.cos(angles), np.sin(angles)], 1):
        gain = step @ cov @ e / (e @ cov @ e)  # best linear prediction of the later state from z
        left.append(np.trace(step @ cov @ step.T) - (e @ cov @ e) * gain @ gain)
        repeat.append((e @ step @ cov @ e / (e @ cov @ e)) ** 2)
    check("O14 best direction to predict the state, degrees", 0.1 * np.argmin(left), 90, 1e-6)
    check("O14 best direction to predict itself, degrees", 0.1 * np.argmax(repeat), 90, 1e-6)
    center, width = np.array([math.pi / 2, 0.0, 0.0]), np.array([math.pi / 2, 12.0, 12.0])
    for _ in range(14):  # u = -g (e.x): grid over the angle of e and both gains, refined
        axes = [c + w * np.linspace(-1, 1, 41) for c, w in zip(center, width, strict=True)]
        angle, g1, g2 = (v.ravel() for v in np.meshgrid(*axes, indexing="ij"))
        c, s = np.cos(angle), np.sin(angle)
        f11, f12, f21, f22 = a[0, 0] - g1 * c, -g1 * s, -g2 * c, a[1, 1] - g2 * s
        trace, det = f11 + f22, f11 * f22 - f12 * f21
        good = (trace < -1e-9) & (det > 1e-9)
        c, s, f11, f12, f21, f22 = (v[good] for v in (c, s, f11, f12, f21, f22))
        zero = np.zeros_like(c)
        lyapunov = np.array(
            [[2 * f11, 2 * f12, zero], [f21, f11 + f22, f12], [zero, 2 * f21, 2 * f22]]
        )
        right = np.stack([-1 + zero, zero, -1 + zero], -1)[..., None]
        x11, x12, x22 = np.linalg.solve(np.moveaxis(lyapunov, -1, 0), right)[..., 0].T
        latent = c * c * x11 + 2 * c * s * x12 + s * s * x22
        cost = x11 + x22 + (g1[good] ** 2 + g2[good] ** 2) * latent
        best = int(np.argmin(cost))
        center, width = np.array([v[good][best] for v in (angle, g1, g2)]), width / 2.5
    check("O14 least cost of u = -g (e.x) over g and e", cost[best], 16 / 5, 1e-6)
    check("O14   |sine| of the angle to the unstable mode", abs(math.sin(center[0])), 0, 1e-3)


def o15_ranking() -> None:
    """O15: 40 random symmetric A with 5 modes: the d modes that each criterion keeps."""
    rng = np.random.default_rng(26)
    wrong = {
        "prediction of the state": 0,
        "prediction of the latent state": 0,
        "prediction of the action": 0,
        "cost of a mode": 0,
    }
    for _ in range(40):
        a = rng.normal(size=(5, 5))
        a = (a + a.T) / 2
        rates, modes = np.linalg.eigh(a)
        p, loop, cov = expert(a)
        root = np.linalg.cholesky(cov)
        for d in range(1, 5):
            for name, target, key in (
                ("prediction of the state", expm(0.7 * loop), -np.abs(rates)),
                ("prediction of the action", p, rates),
            ):
                # Best rank-d approximation of target * x: right singular vectors, undone by root.
                right = np.linalg.svd(target @ root)[2][:d]
                encoder = np.linalg.qr(np.linalg.solve(root.T, right.T))[0]
                keep = modes[:, np.argsort(-key)[:d]]
                wrong[name] += np.abs(encoder @ encoder.T - keep @ keep.T).max() > 1e-6
            # The latent state predicts itself: y = root^-1 x has unit covariance, and z = V^T y with
            # orthonormal V has the correlations V^T C V, largest on the leading eigenvectors of C.
            c = np.linalg.solve(root, np.linalg.solve(root, (expm(0.7 * loop) @ cov).T).T)
            best = np.linalg.eigh((c + c.T) / 2)[1][:, -d:]
            encoder = np.linalg.qr(np.linalg.solve(root.T, best))[0]
            keep = modes[:, np.argsort(np.abs(rates))[:d]]
            bad = np.abs(encoder @ encoder.T - keep @ keep.T).max() > 1e-6
            other = np.linalg.qr(rng.normal(size=(5, d)))[0]  # and no random V predicts better
            bad |= (np.abs(other.T @ c @ other) ** 2).sum() > (np.abs(best.T @ c @ best) ** 2).sum()
            wrong["prediction of the latent state"] += bad
        for rate, mode in zip(rates, modes.T, strict=True):
            loss = lqr_cost(a, p - np.outer(mode, mode) @ p) - np.trace(p)
            mu = rate + math.sqrt(rate**2 + 1)
            closed = mu**2 / (2 * abs(rate)) if rate < 0 else math.inf
            wrong["cost of a mode"] += not (loss == closed or abs(loss / closed - 1) < 1e-6)
    for name, count in wrong.items():
        exact(f"O15 violations, {name}", int(count), 0)


def not_covered() -> None:
    """Rows of the table that this script cannot recompute."""
    for line in (
        "O16 first pendulum experiment, 240 recurrent models, learning pilot: NOT run here (hours)",
        "O17 run times in Julia and PyTorch: NOT asserted (one machine, one day)",
    ):
        print(line)


def main() -> None:
    """Run all rows in the order of the table."""
    o1_price_of_latency()
    o2_schedules()
    o3_ignored_delay()
    o4_critical_gain()
    o5_one_ignored_step()
    o5_any_gain()
    o6_square()
    o7_delay_margin()
    o8_wrong_input_gain()
    o9_operation_counts()
    o10_racing_statistics()
    o11_design_of_option_4()
    o11_certainty_equivalence()
    o12_cost_of_the_options()
    o13_near_best_loops("--full" in sys.argv[1:])
    o14_two_modes()
    o14_best_latent()
    o15_ranking()
    not_covered()


if __name__ == "__main__":
    main()
