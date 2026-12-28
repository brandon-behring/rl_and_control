"""Numbers of the brief for Weeks 21 and 22: model-based RL and decision-aware model learning.

Run: python references/briefs/oracles/w21-22_model_based_rl.py [--full]
Every line recomputes a value from its definition and compares it with the value printed in
references/briefs/w21-22_model_based_rl.md; O1 to O17 are the rows of the tables there. The script
stops with a non-zero exit code at the first mismatch. Counts and averages that depend on random
numbers use fixed seeds, and their tolerance is about three standard errors, so another generator
passes as well. Row O17, the sweep over 2,880 learned controllers, takes 15 to 40 s more and
runs only with --full.
"""

from __future__ import annotations

import itertools
import math
import random
import sys
import time
from fractions import Fraction as Fr
from functools import partial

import numpy as np
from scipy.linalg import solve_discrete_are
from scipy.optimize import brentq, minimize_scalar


def check(label: str, computed: float, expected: float, tol: float) -> None:
    """Print one comparison and stop at the first one that fails."""
    ok = abs(computed - expected) <= tol
    print(
        f"{label:<66} {computed:.10g}  expected {expected:.10g}  tol {tol:.0e}  "
        f"{'ok' if ok else 'MISMATCH'}"
    )
    if not ok:
        raise SystemExit(1)


def exact(label: str, computed, expected) -> None:
    """The same for exact rationals, words and tuples."""
    ok = computed == expected
    print(f"{label:<66} {computed}  exact  {'ok' if ok else f'MISMATCH, expected {expected}'}")
    if not ok:
        raise SystemExit(1)


# ------------------------------------------------------------------ model error in a finite MDP


def random_kernels(rng, states: int, actions: int) -> tuple[np.ndarray, np.ndarray]:
    """A random kernel p[s, a, s'] and a model at a random distance from it."""
    alpha = np.full(states, 0.3)
    p = rng.dirichlet(alpha, size=(states, actions))
    mix = rng.random()
    return p, (1 - mix) * p + mix * rng.dirichlet(alpha, size=(states, actions))


def values(p_pi: np.ndarray, r_pi: np.ndarray, gamma: float) -> np.ndarray:
    """Value of a policy from its state matrix, by a linear solve."""
    return np.linalg.solve(np.eye(len(r_pi)) - gamma * p_pi, r_pi)


def variation(p: np.ndarray, q: np.ndarray) -> float:
    """Largest total variation distance between corresponding rows."""
    return float(0.5 * np.abs(p - q).sum(-1).max())


def o1_identity() -> None:
    """O1: Theorem 21.1 and its two limits on 300 random problems."""
    rng = np.random.default_rng(0)
    worst = np.zeros(3)
    for _ in range(300):
        states, actions = int(rng.integers(2, 8)), int(rng.integers(2, 5))
        gamma = float(rng.choice([0.3, 0.9, 0.99]))
        p, model = random_kernels(rng, states, actions)
        pi = rng.dirichlet(np.ones(actions), size=states)
        r_pi = (pi * rng.normal(size=(states, actions))).sum(1)
        true, wrong = (np.einsum("sa,sat->st", pi, k) for k in (p, model))
        v, v_hat = values(true, r_pi, gamma), values(wrong, r_pi, gamma)
        guess, depth = 5 * rng.normal(size=states), int(rng.integers(0, 13))
        rollout = guess
        for _ in range(depth):
            rollout = r_pi + gamma * wrong @ rollout
        rhs = gamma**depth * np.linalg.matrix_power(wrong, depth) @ (v - guess)
        for t in range(depth):
            rhs = rhs + gamma ** (t + 1) * np.linalg.matrix_power(wrong, t) @ (true - wrong) @ v
        first = gamma * values(wrong, (true - wrong) @ v, gamma)
        second = gamma * values(true, (true - wrong) @ v_hat, gamma)
        scale = 1 + max(abs(v).max(), abs(v_hat).max(), abs(guess).max())
        gaps = (v - rollout - rhs, v - v_hat - first, v - v_hat - second)
        worst = np.maximum(worst, [abs(g).max() / scale for g in gaps])
    for name, value in zip(
        ("N steps", "limit, value of the truth", "limit, value of the model"), worst, strict=True
    ):
        check(f"O1 identity, {name}: largest residual", value, 0.0, 1e-12)


def o1_latent() -> None:
    """O1: the same identity for a latent model behind an encoder, on 300 random problems."""
    rng = np.random.default_rng(5)
    worst = 0.0
    for _ in range(300):
        states, latent, gamma = 8, int(rng.integers(2, 6)), float(rng.choice([0.3, 0.9, 0.99]))
        code = rng.integers(0, latent, size=states)  # the encoder: state -> latent state
        true, r_pi = rng.dirichlet(np.ones(states), size=states), rng.normal(size=states)
        model, r_model = rng.dirichlet(np.ones(latent), size=latent), rng.normal(size=latent)
        v, v_hat = values(true, r_pi, gamma), values(model, r_model, gamma)
        forcing = r_pi - r_model[code] + gamma * (true @ v_hat[code] - (model @ v_hat)[code])
        gap = v - v_hat[code] - values(true, forcing, gamma)
        worst = max(worst, abs(gap).max() / (1 + abs(v).max() + abs(v_hat).max()))
    check("O1 identity, latent model: largest residual", worst, 0.0, 1e-12)


def o2_simulation_lemma() -> None:
    """O2: the best constant in Corollary 21.1, by propagating the two-state example."""
    cases = ((0.9, 0.1, 5.263158, 4.736842, 9), (0.99, 0.01, 50.251256, 49.748744, 99))
    for gamma, eps, v_hat, gap, classical in cases:
        predicted, alive = 0.0, 1.0
        for t in range(6000):
            predicted += gamma**t * alive
            alive -= eps * alive
        check(f"O2 gamma={gamma}, eps={eps}: value in the model", predicted, v_hat, 5e-7)
        check(f"O2 gamma={gamma}, eps={eps}: error", 1 / (1 - gamma) - predicted, gap, 5e-7)
        check("O2   classical bound", gamma * eps / (1 - gamma) ** 2, classical, 1e-9)
    rng = np.random.default_rng(1)
    excess = 0.0
    for _ in range(2000):
        states, gamma = int(rng.integers(2, 7)), float(rng.choice([0.3, 0.9, 0.99]))
        p, model = (k[:, 0] for k in random_kernels(rng, states, 1))
        reward, eps = rng.random(states), variation(p, model)
        gap = abs(values(p, reward, gamma) - values(model, reward, gamma)).max()
        bound = gamma * eps / ((1 - gamma) * (1 - gamma * (1 - eps)))
        excess = max(excess, gap - bound)
    check("O2 2,000 random problems: largest excess over the bound", excess, 0.0, 1e-10)


def branched_return(start, data, model_steps, reward, gamma: float) -> float:
    """Reward of time t after (t - N)+ steps of `data` and then min(t, N) model steps."""
    total, dist = 0.0, start
    for t, step in enumerate(model_steps):
        total += gamma**t * float(dist @ reward)
        dist = dist @ step
    occupancy = np.linalg.solve(np.eye(len(start)) - gamma * data.T, start)
    for step in model_steps:
        occupancy = occupancy @ step
    return total + gamma ** len(model_steps) * float(occupancy @ reward)


def leave(prob: float) -> np.ndarray:
    """Two states: the first is left for good with this probability per step."""
    return np.array([[1 - prob, prob], [0.0, 1.0]])


def depth_gap(errors, shift: float, gamma: float) -> float:
    """Error of the branched return in the example where the first state pays 1 and is kept."""
    start, reward = np.array([1.0, 0.0]), np.array([1.0, 0.0])
    steps = [leave(e) for e in errors]
    return 1 / (1 - gamma) - branched_return(start, leave(shift), steps, reward, gamma)


def depth_bound(errors, shift: float, gamma: float) -> float:
    """D(N) of Proposition 21.1 with r_max = 1, summed term by term."""
    total, common = 0.0, 1.0
    for t in range(6000):
        total += gamma**t * (1 - common)
        common *= 1 - (errors[t] if t < len(errors) else shift)
    return total


def o3_rollout_depth() -> None:
    """O3: the bound D(N) of Proposition 21.1; an example attains it, random problems respect it."""
    table = {
        (0.1, 0.05): (90.372, 88.810, 85.431, 83.210, 83.193),
        (0.05, 0.1): (84.025, 86.540, 90.067, 90.826, 90.826),
    }
    difference = 0.0
    for (shift, err), row in table.items():
        for depth, want in zip((1, 5, 20, 100, 1500), row, strict=True):
            bound = depth_bound([err] * depth, shift, 0.99)
            check(f"O3 shift {shift}, model error {err}: D({depth})", bound, want, 6e-4)
            difference = max(difference, abs(bound - depth_gap([err] * depth, shift, 0.99)))
    check("O3 two-state example against D(N): largest difference", difference, 0.0, 1e-9)
    rng = np.random.default_rng(2)
    excess = 0.0
    for _ in range(300):
        states, actions = int(rng.integers(2, 6)), int(rng.integers(2, 4))
        gamma = float(rng.choice([0.5, 0.9]))
        p, model = random_kernels(rng, states, actions)
        old = rng.dirichlet(np.ones(actions), size=states)
        mix = 0.4 * rng.random()
        new = (1 - mix) * old + mix * rng.dirichlet(np.ones(actions), size=states)
        data, true, wrong = (
            np.einsum("sa,sat->st", a, k) for a, k in ((old, p), (new, p), (new, model))
        )
        reward, start = (new * rng.random((states, actions))).sum(1), rng.dirichlet(np.ones(states))
        target = float(start @ values(true, reward, gamma))
        for depth in range(1, 9):
            got = branched_return(start, data, [wrong] * depth, reward, gamma)
            bound = depth_gap([variation(true, wrong)] * depth, variation(old, new), gamma)
            excess = max(excess, abs(target - got) - bound)
    check("O3 300 random problems, N = 1..8: largest excess over D(N)", excess, 0.0, 1e-10)


def o4_stopping_rule() -> None:
    """O4: best depth by direct search and by the rule, and the exception at N = 0."""
    for c0, c1, want in ((0.02, 0.0021, 15), (0.01, 0.013, 4), (0.06, 0.01, 1)):
        errors = [min(1.0, c0 + c1 * j) for j in range(60)]
        gaps = [depth_gap(errors[:depth], 0.05, 0.99) for depth in range(1, 60)]
        exact(f"O4 shift 0.05, e_j = {c0} + {c1}(j-1): best N", 1 + int(np.argmin(gaps)), want)
        stop = next(depth for depth in range(1, 60) if errors[depth] >= 0.05)
        exact("O4   first N >= 1 with e_{N+1} >= shift", stop, want)
    # At N = 0 the data policy also chooses the action that earns the reward: it leaves, and is not
    # paid, with probability 0.1 per step.
    occupancy = np.linalg.solve(np.eye(2) - 0.9 * leave(0.1).T, np.array([1.0, 0.0]))
    check("O4 gamma=0.9, shift 0.1, error 0.15: gap at N = 0", 10 - 0.9 * occupancy[0], 5.263, 5e-4)
    check(
        "O4 gamma=0.9, shift 0.1, error 0.15: gap at N = 1",
        depth_gap([0.15], 0.1, 0.9),
        4.974,
        5e-4,
    )


def o5_published_depth() -> None:
    """O5: minimizer of the published penalty, and the same penalty with min(t, k) kept."""
    gamma, shift, err = 0.99, 0.1, 0.05
    k = np.arange(2001)
    before = gamma ** (k + 1) * shift / (1 - gamma) ** 2 + gamma**k * shift / (1 - gamma)
    printed = 2 * (before + k * err / (1 - gamma))
    exact("O5 published penalty: best k", int(printed.argmin()), 69)
    first = next(int(j) for j in k if gamma**j * shift <= err)
    exact("O5   first k with gamma^k eps_pi <= eps_m", first, 69)
    check("O5 published penalty at its minimum (r_max = 1)", printed.min(), 1689.7, 0.05)
    check("O5 largest possible return (r_max = 1)", 1 / (1 - gamma), 100, 1e-9)
    # Theorem 4.1 without policy shift: the penalty 2 gamma eps / (1 - gamma)^2 against the
    # largest return.
    limit = brentq(lambda e: 2 * gamma * e / (1 - gamma) ** 2 - 1 / (1 - gamma), 0, 1, xtol=1e-15)
    check("O5 full rollouts: largest model error that leaves any guarantee", limit, 0.00505, 1e-6)
    t = np.arange(6000)
    kept = [2 * (before[j] + err * (gamma**t * np.minimum(t, j)).sum()) for j in range(0, 2001, 20)]
    check("O5 with min(t, k) kept, k = 0", kept[0], 2000, 1e-6)
    check("O5 with min(t, k) kept, k = 2000", kept[-1], 990, 1e-3)
    exact("O5 with min(t, k) kept: decreasing in k", bool(np.all(np.diff(kept) < 0)), True)


# ------------------------------------------------------------------ which errors matter


def solve_exact(a, b):
    """Gauss-Jordan elimination with fractions."""
    rows = [list(map(Fr, row)) + [Fr(x)] for row, x in zip(a, b, strict=True)]
    for i in range(len(rows)):
        pivot = next(k for k in range(i, len(rows)) if rows[k][i] != 0)
        rows[i], rows[pivot] = rows[pivot], rows[i]
        rows[i] = [x / rows[i][i] for x in rows[i]]
        for k in range(len(rows)):
            if k != i:
                rows[k] = [x - rows[k][i] * y for x, y in zip(rows[k], rows[i], strict=True)]
    return tuple(row[-1] for row in rows)


def kick_values(action: str, landing) -> tuple:
    """Values of -1, 0, 1 when state 0 always holds or always kicks; `landing` is the kick's row."""
    gamma = Fr(9, 10)
    rows = [(0, 1, 0), (0, 1, 0) if action == "hold" else landing, (0, 1, 0)]
    a = [[int(i == j) - gamma * rows[i][j] for j in range(3)] for i in range(3)]
    return solve_exact(a, (0, 1 if action == "hold" else Fr(11, 10), 0))


def o6_kick() -> None:
    """O6: the kick example in exact arithmetic."""
    truth = (Fr(1, 2), 0, Fr(1, 2))
    v = kick_values("hold", truth)
    exact("O6 values of -1, 0, 1 when holding", tuple(map(str, v)), ("9", "10", "9"))
    exact("O6 value of 0 when kicking", kick_values("kick", truth)[1], Fr(110, 19))
    loss = v[1] - kick_values("kick", truth)[1]
    exact("O6 loss of kicking, and its share", (str(loss), str(loss / v[1])), ("80/19", "8/19"))
    want = {-1: (2, 0, "1/2", "hold", 10), 0: (1, 1, "1", "kick", 11), 1: (2, 0, "1/2", "hold", 10)}
    for state, row in want.items():
        guess = tuple(int(j - 1 == state) for j in range(3))
        squared = sum(p * (j - 1 - state) ** 2 for j, p in enumerate(truth))
        value_error = (sum(p * x for p, x in zip(truth, v, strict=True)) - v[state + 1]) ** 2
        distance = sum(abs(p - q) for p, q in zip(truth, guess, strict=True)) / 2
        promise = {a: kick_values(a, guess)[1] for a in ("hold", "kick")}
        best = max(promise, key=promise.get)
        got = (int(squared), int(value_error), str(distance), best, int(promise[best]))
        exact(f"O6 predict {state:+d}: squared, value, TV error, choice, promise", got, row)
        mean = sum(p * (j - 1) for j, p in enumerate(truth))
        exact(
            "O6   squared error minus the squared error of the mean",
            squared - (mean - state) ** 2,
            1,
        )
        if state:
            same = all(kick_values(a, guess) == kick_values(a, truth) for a in promise)
            exact("O6   the model is right about both policies", same, True)
    # The value-aware fit to the current iterate, from V = 0; ties go to the least-squares answer.
    value, choices = [Fr(0)] * 3, []
    for _ in range(12):
        errors = [(value[j] - (value[0] + value[2]) / 2) ** 2 for j in (1, 0, 2)]
        landing = (1, 0, 2)[errors.index(min(errors))]
        hold, kick = 1 + Fr(9, 10) * value[1], Fr(11, 10) + Fr(9, 10) * value[landing]
        choices.append("hold" if hold > kick else "kick")
        value = [Fr(9, 10) * value[1], max(hold, kick), Fr(9, 10) * value[1]]
    kicks = [k for k, choice in enumerate(choices, 1) if choice == "kick"]
    exact("O6 fitted to V_k, 12 iterations: those that kick", kicks, [1])


def optimal_values(p: np.ndarray, reward: np.ndarray, gamma: float) -> np.ndarray:
    """Value iteration to rounding error."""
    v = np.zeros(len(reward))
    for _ in range(5000):
        new = (reward + gamma * p @ v).max(1)
        if abs(new - v).max() < 1e-14:
            break
        v = new
    return v


def o7_two_successors() -> None:
    """O7: a model whose every transition leads to one of two states has the right v_*."""
    rng = np.random.default_rng(3)
    error, distance, same = 0.0, 0.0, True
    for _ in range(200):
        p = rng.dirichlet(np.ones(6), size=(6, 3))
        reward = rng.random((6, 3))
        v = optimal_values(p, reward, 0.9)
        weight = (p @ v - v.min()) / (v.max() - v.min())
        model = np.zeros_like(p)
        model[:, :, v.argmax()] = weight
        model[:, :, v.argmin()] += 1 - weight
        v_model = optimal_values(model, reward, 0.9)
        error = max(error, abs(v - v_model).max())
        distance = max(distance, variation(p, model))
        greedy = [(reward + 0.9 * k @ w).argmax(1) for k, w in ((p, v), (model, v_model))]
        same = same and bool(np.all(greedy[0] == greedy[1]))
    check("O7 two-successor models: largest error of v_*", error, 0.0, 1e-11)
    exact("O7 two-successor models: same optimal policy", same, True)
    check("O7 two-successor models: largest TV distance", distance, 0.997, 0.005)


TWO_MODE = np.array([[2.0, 0.0, 1.0], [0.0, 0.5, 0.0]])  # [A B]


def loop_radii(models: np.ndarray) -> np.ndarray:
    """Multiplier of the true two-mode loop under the optimal gain of each model [A B]."""
    a, b, cost = models[:, :, :2], models[:, :, 2:], np.diag([1.0, 0.0])
    x = np.broadcast_to(cost, a.shape)
    for _ in range(3000):
        xb = np.swapaxes(b, 1, 2) @ x
        gain = (xb @ a) / (1.25 + xb @ b)
        new = cost + np.swapaxes(a, 1, 2) @ x @ (a - b @ gain)
        if abs(new - x).max() < 1e-12 * (1 + abs(x).max()):
            break
        x = new
    return abs(np.linalg.eigvals(TWO_MODE[:, :2] - TWO_MODE[:, 2:] @ gain)).max(1)


def o8_two_mode() -> None:
    """O8: least squares against the value-aware fit, for rank-one models of the two-mode plant."""
    plant = solve_discrete_are(TWO_MODE[:, :2], TWO_MODE[:, 2:], np.diag([1.0, 0]), [[1.25]])
    check("O8 optimal value 5 x_1^2", plant[0, 0], 5, 1e-9)
    check(
        "O8 multiplier of the optimal x_1 loop",
        2 - 2 * plant[0, 0] / (1.25 + plant[0, 0]),
        0.4,
        1e-9,
    )
    controlled = np.array([[2.0, 0.0, 1.0], [0.0, 0.0, 0.0]])
    for s, err_ls, err_value, mu_ls in (
        (4.4, 4.84, 4.84, 0.5),
        (4.5, 5, 5.0625, 2),
        (5, 5, 6.25, 2),
    ):
        root = np.diag([1.0, s, 1.0])  # square root of the covariance of (x_1, x_2, u)
        u, sv, vt = np.linalg.svd(TWO_MODE @ root, full_matrices=False)
        fit = sv[0] * np.outer(u[:, 0], vt[0]) @ np.linalg.inv(root)
        errors = [float((((TWO_MODE - m) @ root) ** 2).sum()) for m in (fit, controlled)]
        check(f"O8 s={s}: squared error, least squares", errors[0], err_ls, 1e-9)
        check(f"O8 s={s}: squared error, value-aware", errors[1], err_value, 1e-9)
        radii = loop_radii(np.array([fit, controlled]))
        check(f"O8 s={s}: spectral radius, least squares", radii[0], mu_ls, 1e-9)
        check(f"O8 s={s}: spectral radius, value-aware", radii[1], 0.5, 1e-9)
    for samples, want in ((50, 271), (200, 363), (1000, 400)):
        rng = np.random.default_rng(0)
        z = rng.normal(size=(400, samples, 3)) * [1, 5, 1]
        y = z @ TWO_MODE.T + rng.normal(size=(400, samples, 2))
        cov = np.swapaxes(z, 1, 2) @ z / samples
        full = np.swapaxes(np.linalg.solve(cov, np.swapaxes(z, 1, 2) @ y / samples), 1, 2)
        lead = np.linalg.svd(full @ np.linalg.cholesky(cov), full_matrices=False)[0][:, :, :1]
        fits = (lead @ np.swapaxes(lead, 1, 2) @ full, full * np.array([[1.0], [0.0]]))
        unstable = [int((loop_radii(m) >= 1).sum()) for m in fits]
        tol = 3 * math.sqrt(400 * 0.25) if want < 400 else 4
        check(
            f"O8 s=5, {samples} noisy samples: least squares unstable, of 400",
            unstable[0],
            want,
            tol,
        )
        check(f"O8 s=5, {samples} noisy samples: value-aware unstable, of 400", unstable[1], 0, 5)


def o8_rare_failures() -> None:
    """O8: share of unstable loops for the value-aware fit with 50 samples, from 40,000 fits.

    Only the fitted equation x_1+ = a x_1 + c x_2 + b u matters: the gain on x_1 follows from the
    scalar Riccati equation of a and b, and the true loop has the multipliers 2 - gain and 1/2.
    """
    rng = np.random.default_rng(1)
    z = rng.normal(size=(40000, 50, 3)) * [1, 5, 1]
    y = 2 * z[:, :, 0] + z[:, :, 2] + rng.normal(size=(40000, 50))
    across = np.swapaxes(z, 1, 2)
    a, _, b = np.linalg.solve(across @ z, across @ y[:, :, None])[:, :, 0].T
    p = np.ones(len(a))
    for _ in range(300):
        p = 1 + 1.25 * a**2 * p / (1.25 + b**2 * p)
    share = float((abs(2 - a * b * p / (1.25 + b**2 * p)) >= 1).mean())
    check("O8 s=5, 50 noisy samples: value-aware unstable, share of 40,000", share, 0.003, 0.001)


# ------------------------------------------------------------------ type of the closed loop


def cubic(x, gain: float):
    """x+ = 2x + x^3 + u, with the u that cancels 2x in a model of input gain `gain`."""
    return 2 * x + x**3 - (2 / gain) * x


def one_step_error(gain: float) -> float:
    """Mean squared error of the model's next state, over states in [-1, 1] and inputs -1 and 1."""
    x, u = np.meshgrid(np.linspace(-1, 1, 41), [-1.0, 1.0])
    return float(np.mean(((2 * x + x**3 + u) - (2 * x + x**3 + gain * u)) ** 2))


def slope(f, x: float, h: float = 1e-5) -> float:
    """Central difference."""
    return (f(x + h) - f(x - h)) / (2 * h)


def attractor(gain: float, burn: int = 20000, keep: int = 4000) -> tuple[list[float], int]:
    """Orbit after a transient, and its period (0 if none up to 64)."""
    x = 0.1
    for _ in range(burn):
        x = cubic(x, gain)
        if abs(x) > 1e6:
            return [], -1
    orbit = [x]
    for _ in range(keep):
        orbit.append(cubic(orbit[-1], gain))
    period = next((n for n in range(1, 65) if abs(orbit[n] - x) < 1e-7), 0)
    return orbit[: period or None], period


def o9_loop_types() -> None:
    """O9: borders between the regimes of the cubic plant, and four models, from the map alone."""
    check(
        "O9 border: 0 loses stability",
        brentq(lambda g: slope(lambda x: cubic(x, g), 0) + 1, 0.6, 1),
        2 / 3,
        1e-9,
    )
    check(
        "O9 border: 0 repels",
        brentq(lambda g: slope(lambda x: cubic(x, g), 0) - 1, 1.5, 3),
        2,
        1e-8,
    )

    def symmetric(g: float) -> float:
        x = brentq(lambda y: cubic(y, g) + y, 0.5, 1.4)
        return slope(lambda y: cubic(cubic(y, g), g), x)

    check(
        "O9 border: symmetric cycle splits",
        brentq(lambda g: symmetric(g) - 1, 0.45, 0.6),
        0.5,
        1e-7,
    )

    def one_sided(g: float) -> float:
        x = brentq(lambda y: cubic(cubic(y, g), g) - y, 1.16, 1.5)
        return slope(lambda y: cubic(cubic(y, g), g), x)

    border = brentq(lambda g: one_sided(g) + 1, 0.466, 0.479)
    check("O9 border: period doubling, 2(sqrt 5 - 2)", border, 2 * (math.sqrt(5) - 2), 1e-7)

    def escape(g: float) -> float:
        edge = brentq(lambda y: cubic(y, g) - y, 1.2, 4)
        peak = minimize_scalar(
            lambda y: cubic(y, g), bounds=(0, edge), method="bounded", options={"xatol": 1e-10}
        )
        return -peak.fun - edge

    check("O9 border: orbits escape", brentq(escape, 0.3, 0.5), 0.4, 1e-8)

    wants = {
        Fr(3, 5): (0.16, 2, -math.log(3)),
        Fr(10, 7): (9 / 49, 1, math.log(0.6)),
        Fr(8, 5): (0.36, 1, math.log(0.75)),
    }
    for gain, (error, period, exponent) in wants.items():
        g = float(gain)
        orbit, found = attractor(g)
        rate = float(np.mean([math.log(abs(slope(partial(cubic, gain=g), y))) for y in orbit]))
        check(f"O9 input gain {gain}: one-step error", one_step_error(g), error, 1e-12)
        exact(f"O9 input gain {gain}: period of the attractor", found, period)
        check(f"O9 input gain {gain}: Lyapunov exponent per step", rate, exponent, 1e-6)
    # At 2/5 the interval [-2, 2] is mapped onto itself without a margin, so rounding could let an
    # orbit out: average over many clipped orbits, and look for a period just above 2/5.
    x = np.random.default_rng(4).uniform(-1.9, 1.9, 4000)
    logs = []
    for t in range(700):
        x = np.clip(cubic(x, 0.4), -2, 2)
        if t >= 100:
            logs.append(np.log(np.abs(slope(partial(cubic, gain=0.4), x))).mean())
    check("O9 input gain 2/5: one-step error", one_step_error(0.4), 0.36, 1e-12)
    check("O9 input gain 2/5: Lyapunov exponent per step", float(np.mean(logs)), math.log(3), 5e-3)
    exact("O9 input gain 0.4005: period up to 64 (0: none)", attractor(0.4005)[1], 0)
    check(
        "O9 input gain 3/5: amplitude of the cycle", max(attractor(0.6)[0]), 1 / math.sqrt(3), 1e-9
    )
    exact(
        "O9 periods at 0.55, 0.48, 0.47",
        tuple(attractor(g)[1] for g in (0.55, 0.48, 0.47)),
        (2, 2, 4),
    )
    inside, outside = 0.5, 0.8
    while outside - inside > 1e-12:
        x = middle = (inside + outside) / 2
        while 1e-9 < abs(x) < 1e3:
            x = cubic(x, 10 / 7)
        inside, outside = (middle, outside) if abs(x) < 1 else (inside, middle)
    check("O9 input gain 10/7: edge of the basin of 0", inside, math.sqrt(2 / 5), 1e-9)
    exact(
        "O9 input gains 2.01 and 0.39: orbit leaves",
        (attractor(2.01)[1], attractor(0.39)[1]),
        (-1, -1),
    )


def o10_loop_cost() -> None:
    """O10: average cost x^2 on the attractor, and the budget of Corollary 21.2 at the origin."""
    for excess in (0.01, 0.1, 0.5):
        orbit = attractor(2 / (3 + excess), burn=200000)[0]
        name = f"O10 mu = -1 - {excess}: average of x^2 on the attractor"
        check(name, float(np.mean(np.square(orbit))), excess, 1e-9)

    def model_cost(x: float) -> float:
        total = 0.0
        while abs(x) > 1e-12:
            total, x = total + x * x, x**3
        return total

    for gain, want in ((Fr(3, 5), Fr(16, 9)), (Fr(10, 7), Fr(9, 25))):
        x = 1e-3
        ratio = (model_cost(cubic(x, float(gain))) - model_cost(x**3)) / x**2
        check(
            f"O10 input gain {gain}: model error over stage cost near 0", ratio, float(want), 1e-5
        )


# ------------------------------------------------------------------ Dyna on the mazes


def maze(walls, start, goal):
    """Successor table of a 6 x 9 grid (up, down, left, right); a wall cell is isolated."""

    def move(r, c, dr, dc):
        t = (r + dr, c + dc)
        open_ = (r, c) not in walls and t not in walls and 0 <= t[0] < 6 and 0 <= t[1] < 9
        return 9 * t[0] + t[1] if open_ else 9 * r + c

    ways = ((-1, 0), (1, 0), (0, -1), (0, 1))
    table = [[move(r, c, *way) for way in ways] for r in range(6) for c in range(9)]
    return table, 9 * start[0] + start[1], 9 * goal[0] + goal[1]


DYNA = maze({(1, 2), (2, 2), (3, 2), (4, 5), (0, 7), (1, 7), (2, 7)}, (2, 0), (0, 8))
OPEN_RIGHT = maze({(3, c) for c in range(8)}, (5, 3), (0, 8))
OPEN_LEFT = maze({(3, c) for c in range(1, 9)}, (5, 3), (0, 8))
OPEN_BOTH = maze({(3, c) for c in range(1, 8)}, (5, 3), (0, 8))
GAMMA = 0.95


def maze_values(table, goal: int, known=None) -> list[float]:
    """In-place value iteration, on all transitions or on the remembered ones only."""
    v = [0.0] * len(table)
    while True:
        change = 0.0
        for s in range(len(table)):
            if s == goal:
                continue
            q = [
                1.0 if t == goal else GAMMA * v[t]
                for a, t in enumerate(table[s])
                if known is None or (s, a) in known
            ]
            new = max(q, default=0.0)
            change, v[s] = max(change, abs(new - v[s])), new
        if change == 0.0:
            return v


def shortest_path(table, start: int, goal: int, known) -> int:
    """Length of the shortest path along remembered transitions, by breadth-first search."""
    seen, front, length = {start}, [start], 0
    while goal not in seen:
        front = [table[s][a] for s in front for a in range(4) if (s, a) in known]
        front = [t for t in dict.fromkeys(front) if t not in seen]
        seen.update(front)
        length += 1
    return length


def dyna_q(env, planning: int, episodes: int, seed: int) -> tuple[list[int], dict]:
    """Tabular Dyna-Q (Sutton and Barto, section 8.2), step size 0.1, exploration 0.1."""
    table, start, goal = env
    uniform = random.Random(seed).random
    q = [[0.0] * 4 for _ in table]
    known: dict = {}  # remembered transitions, (state, action) -> successor
    tried: dict = {}  # visited state -> actions taken there
    visited: list = []
    lengths = []
    for _ in range(episodes):
        s, steps = start, 0
        while s != goal:
            row = q[s]
            if uniform() < 0.1:
                a = int(4 * uniform())
            else:
                top = max(row)
                ties = [i for i in range(4) if row[i] == top]
                a = ties[int(len(ties) * uniform())]
            t = table[s][a]
            row[a] += 0.1 * ((1.0 if t == goal else GAMMA * max(q[t])) - row[a])
            if s not in tried:
                tried[s] = []
                visited.append(s)
            if (s, a) not in known:
                known[s, a] = t
                tried[s].append(a)
            for _ in range(planning):
                x = visited[int(len(visited) * uniform())]
                b = tried[x][int(len(tried[x]) * uniform())]
                y = known[x, b]
                q[x][b] += 0.1 * ((1.0 if y == goal else GAMMA * max(q[y])) - q[x][b])
            s, steps = t, steps + 1
        lengths.append(steps)
    return lengths, known


def o11_dyna_planning() -> None:
    """O11: what planning to convergence computes on all or on the remembered transitions."""
    table, start, goal = DYNA
    check("O11 maze: optimal value of the start", maze_values(table, goal)[start], 0.513342, 5e-7)
    every = {(s, a) for s in range(54) for a in range(4)}
    exact("O11 maze: shortest path", shortest_path(table, start, goal, every), 14)
    worst, lengths = 0.0, []
    for seed in range(200):
        known = dyna_q(DYNA, 0, 1, seed)[1]
        lengths.append(shortest_path(table, start, goal, known))
        planned = maze_values(table, goal, known)[start]
        worst = max(worst, abs(planned - GAMMA ** (lengths[-1] - 1)))
    check("O11 after one episode, 200 seeds: |V(S) - 0.95^(L-1)|", worst, 0.0, 1e-12)
    exact("O11   shortest remembered path: smallest of the 200", min(lengths), 14)
    check("O11   shortest remembered path: largest of the 200", max(lengths), 22, 4)
    check("O11   seeds with L = 14", lengths.count(14), 124, 21)


def o11_damped_planning() -> None:
    """O11: planning with step size 0.1: error after a round of updates over the error before it."""
    table, _, goal = DYNA
    known = dyna_q(DYNA, 0, 1, 0)[1]
    limit = maze_values(table, goal, known)

    def backup(q, t: int) -> float:
        return 1.0 if t == goal else GAMMA * max(q[t])

    target = {(s, a): 1.0 if t == goal else GAMMA * limit[t] for (s, a), t in known.items()}
    q, shuffle, worst = [[0.0] * 4 for _ in table], random.Random(0).shuffle, 0.0
    before = max(target.values())
    for _ in range(100):
        pairs = list(known)
        shuffle(pairs)
        for s, a in pairs:
            q[s][a] += 0.1 * (backup(q, known[s, a]) - q[s][a])
        after = max(abs(q[s][a] - x) for (s, a), x in target.items())
        worst, before = max(worst, after / before), after
    exact("O11 step size 0.1: error after a round at most 0.995 of it", worst <= 0.995, True)
    loop = 0.0  # one state that returns to itself and pays 1: its value is 20
    ratios = []
    for _ in range(20):
        new = loop + 0.1 * (1 + GAMMA * loop - loop)
        ratios.append((20 - new) / (20 - loop))
        loop = new
    check("O11   the same for one state that returns to itself", max(ratios), 0.995, 1e-12)


def o12_learning_curves() -> None:
    """O12: steps in episodes 2 to 50 for 0, 5 and 50 planning updates per step, 100 seeds."""
    for planning, want, error in ((0, 4019, 93), (5, 1024, 8), (50, 845, 7)):
        totals = [sum(dyna_q(DYNA, planning, 50, seed)[0][1:]) for seed in range(100)]
        check(
            f"O12 {planning} planning updates: mean steps", float(np.mean(totals)), want, 3 * error
        )
        spread = float(np.std(totals, ddof=1)) / 10
        check("O12   standard error of this mean", spread, error, 0.25 * error)
    table, start, goal = DYNA
    walk = np.zeros((54, 54))
    for s in range(54):
        for t in table[s]:
            walk[s, t] += 0.25
    inside = [s for s in range(54) if s != goal and any(t != s for t in table[s])]
    fundamental = np.linalg.inv(np.eye(len(inside)) - walk[np.ix_(inside, inside)])
    mean = fundamental.sum(1)
    square = (2 * fundamental - np.eye(len(inside))) @ mean
    i = inside.index(start)
    check("O12 first episode, uniform random walk: mean steps", mean[i], 868.7, 0.05)
    deviation = math.sqrt(square[i] - mean[i] ** 2)
    check("O12   standard deviation", deviation, 789.2, 0.05)
    check("O12   standard error of a mean of 30 runs", deviation / math.sqrt(30), 144, 0.5)
    still = np.linalg.matrix_power(walk[np.ix_(inside, inside)], 1699).sum(1)
    check("O12   probability of 1,700 steps or more", still[i], 0.128, 5e-4)


def follow(table, goal: int, policy) -> tuple[np.ndarray, np.ndarray]:
    """State matrix and reward of a deterministic policy; the goal is absorbing and pays nothing."""
    p, r = np.zeros((54, 54)), np.zeros(54)
    for s in range(54):
        t = table[s][policy[s]]
        if s != goal:
            r[s], p[s, t] = float(t == goal), 1.0
    return p, r


def o13_changed_mazes() -> None:
    """O13: the old model's optimal policy in the changed maze, and the error on its own path."""
    cases = {
        "path blocked": (OPEN_RIGHT, OPEN_LEFT, 0.630249, 0.0, 0.463291),
        "shortcut opened": (OPEN_LEFT, OPEN_BOTH, 0.463291, 0.463291, 0.630249),
    }
    for name, (old, new, promised, earned, possible) in cases.items():
        (table, start, goal), changed = old, new[0]
        v = maze_values(table, goal)
        policy = [
            max(range(4), key=lambda a: float(t[a] == goal) or GAMMA * v[t[a]]) for t in table
        ]
        (p_model, r_model), (p_true, r_true) = (follow(m, goal, policy) for m in (table, changed))
        v_model, v_true = values(p_model, r_model, GAMMA), values(p_true, r_true, GAMMA)
        check(f"O13 {name}: value promised by the model", v_model[start], promised, 5e-7)
        check(f"O13 {name}: value earned", v_true[start], earned, 5e-7)
        check(f"O13 {name}: value possible", maze_values(changed, goal)[start], possible, 5e-7)
        own_path = GAMMA * values(p_true, (p_true - p_model) @ v_model, GAMMA)[start]
        check(
            f"O13 {name}: model error on the policy's own path", own_path, earned - promised, 1e-6
        )


# ------------------------------------------------------------------ exercises


def p1_gain(gain: float, value: float | None = None) -> float:
    """Gain on x+ = 2x + u, cost x^2 + u^2, designed with input gain `gain` and value p x^2."""
    p = value if value is not None else 0.0
    if value is None:
        for _ in range(400):
            p = 1 + 4 * p / (1 + gain * gain * p)
    return 2 * gain * p / (1 + gain * gain * p)


def o14_wrong_input_gain() -> None:
    """O14: P1 with a = 2: stable designs, and two errors that are harmless one at a time."""
    low = brentq(lambda g: p1_gain(g) - 3, 0.3, 1)
    high = brentq(lambda g: p1_gain(g) - 1, 1.2, 2.5)
    check("O14 smallest stable input gain, (sqrt 91 - 8)/3", low, (math.sqrt(91) - 8) / 3, 1e-9)
    check("O14 largest stable input gain, sqrt 3", high, math.sqrt(3), 1e-9)
    check("O14 value 6/5 x^2, right gain: multiplier", 2 - p1_gain(1, 1.2), 10 / 11, 1e-12)
    check("O14 input gain 5/3, its own value: multiplier", 2 - p1_gain(5 / 3), 0.966111, 5e-7)
    check("O14 both errors: multiplier", 2 - p1_gain(5 / 3, 1.2), 14 / 13, 1e-12)


def o15_coin() -> None:
    """O15: one-sample value-aware loss for a coin that wins with probability 3/5."""
    win = Fr(3, 5)
    grid = [Fr(i, 100) for i in range(101)]

    def outcomes(theta):
        """Weights of (model sample, real sample) for a model that wins with probability theta."""
        return [
            ((x, y), (theta if x else 1 - theta) * (win if y else 1 - win))
            for x, y in itertools.product((0, 1), repeat=2)
        ]

    def loss(theta):
        return sum(w * (x - y) ** 2 for (x, y), w in outcomes(theta))

    def corrected(theta):
        variance = sum(w * (x - theta) ** 2 for (x, _), w in outcomes(theta))
        return loss(theta) - variance

    got = tuple(str(loss(t)) for t in (Fr(0), win, Fr(1)))
    exact("O15 one-sample loss at 0, 3/5, 1", got, ("3/5", "12/25", "2/5"))
    exact("O15 minimizer of the one-sample loss", min(grid, key=loss), Fr(1))
    exact("O15 minimizer after subtracting the model's variance", min(grid, key=corrected), win)
    exact("O15 loss of the gamble against the sure 4/5", Fr(4, 5) - win, Fr(1, 5))


# ------------------------------------------------------------------ learned pendulum models

STEP, TORQUE, STAGE = 0.05, 2.0, np.array([1.0, 0.1])
KINDS = ("linear", "physics", "cubic", "random")


def pendulum(th, om, act, u, lag: float):
    """Upright pendulum with the constants of Gymnasium and a first-order lag in the actuator."""
    keep = math.exp(-STEP / lag) if lag > 0 else 0.0
    act = keep * act + (1 - keep) * np.clip(u, -TORQUE, TORQUE)
    om = np.clip(om + STEP * (15 * np.sin(th) + 3 * act), -8, 8)
    return th + STEP * om, om, act


def episodes(rng, count: int, hold: int, lag: float) -> tuple[np.ndarray, np.ndarray]:
    """20 steps from random states near the top; the torque is redrawn every `hold` steps."""
    th, om, act = rng.uniform(-0.6, 0.6, count), rng.uniform(-2, 2, count), np.zeros(count)
    states, inputs = [np.stack([th, om], -1)], []
    for t in range(20):
        if t % hold == 0:
            u = rng.uniform(-TORQUE, TORQUE, count)
        th, om, act = pendulum(th, om, act, u, lag)
        states.append(np.stack([th, om], -1))
        inputs.append(u)
    return np.array(states), np.array(inputs)


def features(kind: str, x: np.ndarray, u: np.ndarray, net) -> np.ndarray:
    """Regressors of the four model classes."""
    th, om, u = x[..., 0], x[..., 1], np.clip(u, -TORQUE, TORQUE)
    one, s = np.ones_like(th), np.sin(th)
    if kind == "random":
        return np.cos(np.stack([s, np.cos(th), om, u], -1) @ net[0] + net[1])
    if kind == "cubic":
        z, powers = (s, om / 3, u / 2), itertools.combinations_with_replacement
        products = [
            np.prod([z[i] for i in c], axis=0) for d in (1, 2, 3) for c in powers(range(3), d)
        ]
        return np.stack([one, *products], -1)
    return np.stack([one, th if kind == "linear" else s, om, u], -1)


def fit_model(kind: str, data, noise: float, rng):
    """Ridge regression of the state change on one data set; returns the one-step prediction."""
    states, inputs = data
    x, y, u = states[:-1].reshape(-1, 2), states[1:].reshape(-1, 2), inputs.ravel()
    y = y + noise * rng.normal(size=y.shape) * [0.05, 1.0]
    scale = np.array([[1.0], [1.0], [0.35], [0.7]])
    net = (rng.normal(size=(4, 200)) * scale, rng.uniform(0, 2 * math.pi, 200))
    f = features(kind, x, u, net)
    ridge = (1e-6 if kind == "random" else 1e-7) * len(f) * np.eye(f.shape[1])
    coef = np.linalg.solve(f.T @ f + ridge, f.T @ (y - x))
    return lambda state, action: state + features(kind, state, action, net) @ coef


def learned_models(lag: float) -> dict:
    """192 models at one lag: linearization at the top, errors after 1 and 20 steps on tests."""
    tests = [episodes(np.random.default_rng(100 + hold), 60, hold, lag) for hold in (1, 4, 10)]
    out = {"a": [], "b": [], "one": [], "long": [], "linear": []}
    design = itertools.product(KINDS, (3, 10, 30, 100), (1, 4, 10), (0.0, 0.05), (0, 1))
    for kind, count, hold, noise, seed in design:
        rng = np.random.default_rng([KINDS.index(kind), count, hold, int(100 * noise), seed])
        model = fit_model(kind, episodes(rng, count, hold, lag), noise, rng)
        out["one"].append(
            np.mean([((model(x[:-1], u) - x[1:]) ** 2 @ STAGE).mean() for x, u in tests])
        )
        ends = []
        for x, u in tests:
            state = x[0]
            for t in range(20):
                state = np.clip(model(state, u[t]), [-50, -8], [50, 8])
            ends.append(((state - x[-1]) ** 2 @ STAGE).mean())
        out["long"].append(np.mean(ends))
        h = 1e-4 * np.eye(3)
        jac = np.stack([(model(d[:2], d[2]) - model(-d[:2], -d[2])) / 2e-4 for d in h], -1)
        out["a"].append(jac[:, :2])
        out["b"].append(jac[:, 2:])
        out["linear"].append(kind == "linear")
    return {key: np.array(value) for key, value in out.items()}


def run_loops(models: dict, lag: float, weight: float) -> tuple[np.ndarray, np.ndarray]:
    """LQR gain of each model on the true pendulum: is the upright state lost, and the return."""
    gains = []
    for a, b in zip(models["a"], models["b"], strict=True):
        p = solve_discrete_are(a, b, np.diag(STAGE), [[weight]])
        gains.append(np.linalg.solve(weight + b.T @ p @ b, b.T @ p @ a)[0])
    k = np.array(gains)
    grid = np.array(list(itertools.product(np.linspace(-0.5, 0.5, 13), np.linspace(-1.5, 1.5, 11))))
    grid = grid[abs(grid[:, 0] + grid[:, 1] / math.sqrt(15)) < 0.3]
    th, om = (np.tile(grid[:, i], (len(k), 1)) for i in (0, 1))
    act, total, far = np.zeros_like(th), np.zeros_like(th), np.zeros_like(th)
    for t in range(1200):
        u = np.clip(-k[:, :1] * th - k[:, 1:] * om, -TORQUE, TORQUE)
        if t < 200:
            wrapped = (th + math.pi) % (2 * math.pi) - math.pi
            total -= wrapped**2 + 0.1 * om**2 + 0.001 * u**2
        th, om, act = pendulum(th, om, act, u, lag)
        if t >= 1000:
            far = np.maximum(far, abs(th))
    return (far < 1e-3).mean(1) < 0.5, total.mean(1)


def setting(models: dict, lag: float, weight: float) -> dict:
    """Counts of one setting, and what explains the return where one-step errors overlap."""
    lost, score = run_loops(models, lag, weight)
    one, long_run = np.log10(models["one"]), np.log10(np.maximum(models["long"], 1e-12))
    band = (one >= one[lost].min()) & (one <= one[~lost].max())

    def explained(x) -> float:
        return float(np.corrcoef(x[band], score[band])[0, 1] ** 2)

    return {
        "lost": int(lost.sum()),
        "linear": int((lost & models["linear"]).sum()),
        "rank": 1 + int(np.argmax(lost[np.argsort(one)])),
        "band": int(band.sum()),
        "type": explained(lost.astype(float)),
        "one": explained(one),
        "long": explained(long_run),
    }


def o16_pendulum_setting() -> None:
    """O16: 192 learned pendulum models with an actuator lag of 0.1 s and input weight 0.01."""
    got = setting(learned_models(0.1), 0.1, 0.01)
    check("O16 loops that lose the upright state, of 192", got["lost"], 63, 9)
    check("O16   of these with the linear model, of 48", got["linear"], 48, 3)
    check("O16   rank of the best of them by one-step error", got["rank"], 112, 15)
    check("O16 models in the overlap of one-step errors", got["band"], 78, 12)
    check("O16 variance of the return explained by the loop type", got["type"], 0.64, 0.1)
    check("O16   by the one-step error", got["one"], 0.01, 0.05)
    check("O16   by the 20-step error", got["long"], 0.30, 0.1)


def o17_pendulum_sweep() -> None:
    """O17: all 15 settings, 5 lags times 3 input weights, 2,880 controllers."""
    rows = []
    for lag in (0.0, 0.05, 0.1, 0.15, 0.2):
        models = learned_models(lag)
        for weight in (0.001, 0.01, 0.1):
            rows.append(setting(models, lag, weight))
            print(f"O17 lag {lag}, input weight {weight}: {rows[-1]}")
    for key, want, tol in (("lost", 735, 60), ("linear", 508, 30)):
        check(f"O17 {key}, all settings", sum(row[key] for row in rows), want, tol)
    best = min(row["rank"] for row in rows)
    check("O17 rank of the best lost model by one-step error, all settings", best, 97, 15)
    for key, median, low, high in (
        ("type", 0.78, 0.31, 0.97),
        ("one", 0.02, 0.00, 0.36),
        ("long", 0.30, 0.01, 0.79),
    ):
        column = [row[key] for row in rows]
        check(f"O17 share explained by {key}: median", float(np.median(column)), median, 0.1)
        check("O17   smallest of the 15 settings", min(column), low, 0.15)
        check("O17   largest of the 15 settings", max(column), high, 0.15)


def main() -> None:
    rows = (
        o1_identity,
        o1_latent,
        o2_simulation_lemma,
        o3_rollout_depth,
        o4_stopping_rule,
        o5_published_depth,
        o6_kick,
        o7_two_successors,
        o8_two_mode,
        o8_rare_failures,
        o9_loop_types,
        o10_loop_cost,
        o11_dyna_planning,
        o11_damped_planning,
        o12_learning_curves,
        o13_changed_mazes,
        o14_wrong_input_gain,
        o15_coin,
        o16_pendulum_setting,
    )
    seconds: dict = {}
    for row in rows:
        began, label = time.perf_counter(), row.__name__.split("_")[0].upper()
        row()
        seconds[label] = seconds.get(label, 0.0) + time.perf_counter() - began
    if "--full" in sys.argv[1:]:
        o17_pendulum_sweep()
        print("all oracles of Weeks 21 and 22 reproduced")
    else:
        print("O17 the sweep over 2,880 controllers: NOT run here, 15 to 40 s more with --full")
        print("all other oracles of Weeks 21 and 22 reproduced")
    slow = ", ".join(f"{label} {s:.1f} s" for label, s in seconds.items() if s >= 1)
    print(f"rows O1 to O16 took {sum(seconds.values()):.0f} s; slowest: {slow}")


if __name__ == "__main__":
    main()
