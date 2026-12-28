"""Numbers of the Week 25 brief: safe sets, the discounted safety value, and learning from data.

Run: python references/briefs/oracles/w25_offline_safe.py
Every line recomputes a row of the table in references/briefs/w25_offline_safe.md from its
definition and compares it with the value printed there. The script stops with a non-zero exit code
at the first mismatch. Rows O12 and O13 are averages over 200 random datasets with a fixed seed. The
values printed for them are averages over 28,000 datasets, so their tolerance is four standard
errors or more.
"""

from __future__ import annotations

import math
from fractions import Fraction as Fr

import numpy as np
from scipy.optimize import brentq, linprog


def check(label: str, computed: float, expected: float, tol: float) -> None:
    """Print one comparison and stop at the first one that fails."""
    ok = abs(computed - expected) <= tol
    verdict = "ok" if ok else "MISMATCH"
    print(f"{label:<66} {computed:.12g}  expected {expected:.12g}  tol {tol:.0e}  {verdict}")
    if not ok:
        raise SystemExit(1)


# ---------------------------------------------------------------------------------------------
# Safe sets: the double integrator P2 on its lattice, and the scalar plant P1
# ---------------------------------------------------------------------------------------------


class Lattice:
    """P2 on x1 = i/2, x2 = j with u in {-1, 0, 1}: (i, j) -> (i + 2j + u, j + u).

    The states with |i| <= imax and |j| <= jmax are numbered 0..n-1, and n stands for every other
    state. A set is a Boolean array of length n + 1 whose last entry is False.
    """

    def __init__(self, imax: int, jmax: int) -> None:
        i, j = np.meshgrid(np.arange(-imax, imax + 1), np.arange(-jmax, jmax + 1), indexing="ij")
        self.i, self.j, self.n, self.imax, self.jmax = i.ravel(), j.ravel(), i.size, imax, jmax
        self.succ = np.stack([self.number(self.i + 2 * self.j + u, self.j + u) for u in (-1, 0, 1)])

    def number(self, i, j):
        inside = (np.abs(i) <= self.imax) & (np.abs(j) <= self.jmax)
        return np.where(inside, (i + self.imax) * (2 * self.jmax + 1) + j + self.jmax, self.n)

    def subset(self, mask) -> np.ndarray:
        return np.append(mask, False)

    def f(self, s, allowed=None) -> np.ndarray:
        """F(S): numbered states with an input, among the allowed ones, that leads into S."""
        hit = s[self.succ] if allowed is None else s[self.succ] & allowed
        return self.subset(hit.any(axis=0))

    def closed_form(self, p) -> np.ndarray:
        """-p + min(x2, 0)^2 / 2 <= x1 <= p - max(x2, 0)^2 / 2, in the integers i = 2 x1, j = x2."""
        up, down = np.maximum(self.j, 0) ** 2, np.minimum(self.j, 0) ** 2
        return self.subset((self.i <= 2 * p - up) & (self.i >= -2 * p + down))


def until_constant(step, start) -> list[np.ndarray]:
    """Apply a set operator until nothing changes; the last entry is the fixed point."""
    sets = [start]
    while True:
        new = step(sets[-1])
        if np.array_equal(new, sets[-1]):
            return sets
        sets.append(new)


def largest_safe_set(two_p: int) -> tuple[Lattice, list[np.ndarray]]:
    """Iterate F from {|x1| <= p}; a speed above 2p + 1 leaves this set in one step."""
    lat = Lattice(two_p, two_p + 1)
    return lat, until_constant(lat.f, lat.subset(np.ones(lat.n, bool)))


def o1_from_above() -> None:
    """O1: largest safe set of P2, its size, its closed form, and the number of steps."""
    for p, count, steps in ((4, 93, 4), (25, 1351, 10), (100, 10701, 20)):
        lat, sets = largest_safe_set(2 * p)
        check(f"O1 p={p}: number of safe states", int(sets[-1].sum()), count, 0)
        check(f"O1 p={p}: applications of F until nothing changes", len(sets) - 1, steps, 0)
        wrong = int((sets[-1] != lat.closed_form(p)).sum())
        check(f"O1 p={p}: states where the closed form is wrong", wrong, 0, 0)
    bad = wrong = 0
    for two_p in range(1, 61):
        lat, sets = largest_safe_set(two_p)
        bad += len(sets) - 1 != math.isqrt(2 * two_p + 1)
        wrong += not np.array_equal(sets[-1], lat.closed_form(two_p / 2))
    check("O1 p=1/2, 1, ..., 30: steps differ from floor(sqrt(4p+1))", bad, 0, 0)
    check("O1 p=1/2, 1, ..., 30: closed form wrong", wrong, 0, 0)


def o2_o3_from_below() -> None:
    """O2: sets from below and from recorded data; O3: inputs that the predictive filter refuses."""
    lat, sets = largest_safe_set(50)
    safe = sets[-1]
    below = [lat.subset(lat.j == 0)]
    for _ in range(10):
        below.append(lat.f(below[-1]))
    for n, size in ((1, 301), (3, 679), (5, 1001), (9, 1349), (10, 1351)):
        check(f"O2 p=25: size of the feasible set, horizon {n}", int(below[n].sum()), size, 0)
        slow = safe & lat.subset(np.abs(lat.j) <= n)
        check(
            "O2   differs from the safe states of speed <= horizon", (below[n] != slow).sum(), 0, 0
        )
    for b, size in ((1, 301), (3, 679), (5, 1001)):
        allowed = np.stack([lat.j <= b, np.ones(lat.n, bool), lat.j >= -b])
        seen = until_constant(lambda s, a=allowed: lat.f(s, a), lat.subset(np.ones(lat.n, bool)))
        check(f"O2 p=25: safe on data, braking seen up to speed {b}", int(seen[-1].sum()), size, 0)
        check("O2   states certified by the data that are not safe", (seen[-1] & ~safe).sum(), 0, 0)
    pairs = safe[lat.succ] & safe[:-1]
    check("O3 p=25: safe state-input pairs", int(pairs.sum()), 3505, 0)
    for n, refused, feasible in ((5, 1080, 374), (10, 0, 0)):
        lost = pairs & ~below[n - 1][lat.succ]
        check(f"O3 p=25: safe pairs refused, horizon {n}", int(lost.sum()), refused, 0)
        lost &= below[n][:-1]
        check(f"O3   of these, at states of X_{n}", int(lost.sum()), feasible, 0)


def o4_scalar_plant() -> None:
    """O4: P1 with a = 2, |u| <= 1, |x| <= 2 on a grid, from above and from below."""
    m = 1024
    k = np.arange(-2 * m, 2 * m + 1)

    def f(s):
        """x = k/m is kept if some 2k + l with |l| <= m belongs to S (counted by partial sums)."""
        total = np.concatenate([[0], np.cumsum(s)])
        low, high = (np.clip(2 * k + e + 2 * m, 0, k.size) for e in (-m, m + 1))
        return total[high] > total[low]

    def radius(s):
        r = int(np.abs(k[s]).max())
        if s.sum() != 2 * r + 1:
            raise SystemExit("O4: the set is not an interval")
        return Fr(r, m)

    above, below = until_constant(f, np.ones(k.size, bool)), until_constant(f, k == 0)
    bad = sum(radius(above[n]) != 1 + Fr(1, 2**n) for n in range(11))
    check("O4 from above: radii that differ from 1 + 2^-n", bad, 0, 0)
    bad = sum(radius(below[n]) != 1 - Fr(1, 2**n) for n in range(11))
    check("O4 from below: radii that differ from 1 - 2^-N", bad, 0, 0)
    check("O4 on the grid: limit from above", float(radius(above[-1])), 1, 0)
    check("O4 on the grid: limit from below, 1 - 2^-10", float(radius(below[-1])), 1 - 2**-10, 0)

    def value(j, gamma):
        """Discounted safety value at 1 + 2^-j, margin max(-1, 1 - |x|/2), best input always -1."""
        x, total, weight = 1 + Fr(1, 2**j), Fr(0), 1 - gamma
        while x < 4:  # the margin falls along the path, so the minima drop out of the recursion
            total, weight, x = total + weight * (1 - x / 2), weight * gamma, 2 * x - 1
        return total - weight / (1 - gamma)

    for gamma, want in ((Fr(9, 10), 10), (Fr(99, 100), 109)):
        first = next(j for j in range(1000) if value(j, gamma) >= 0)
        check(f"O4 discount {float(gamma)}: first j with 1 + 2^-j labelled safe", first, want, 0)


# ---------------------------------------------------------------------------------------------
# The discounted safety value
# ---------------------------------------------------------------------------------------------


def safety_value(c, succ, gamma, outside, anchored=True) -> np.ndarray:
    """Fixed point of (1-g)c + g min(c, max W) or, not anchored, of min(c, g max W).

    Both maps are contractions, so the start does not matter. The second iteration starts at
    min(c, 0), from which the value 0 on the safe set is reached without rounding.
    """
    w = np.append(c if anchored else np.minimum(c, 0.0), outside)
    for _ in range(100_000):
        best = w[succ].max(axis=0)
        new = (1 - gamma) * c + gamma * np.minimum(c, best)
        if not anchored:
            new = np.minimum(c, gamma * best)
        new = np.append(new, outside)
        if np.max(np.abs(new - w)) < 1e-15:
            return new
        w = new
    raise SystemExit("safety value did not converge")


def o5_chain() -> None:
    """O5: a chain that fails in j steps, margin 1 before the failure and -b after it."""
    nxt = np.maximum(np.arange(600) - 1, 0)[None]
    for b, first in ((1, 69), (25, 325)):
        c = np.where(np.arange(600) == 0, -float(b), 1.0)
        v = safety_value(c, nxt, 0.99, 0.0)[:-1]
        check(f"O5 margins 1 and -{b}: first wrong label", int(np.argmax(v >= 0)), first, 0)
        if b == 1:
            check("O5 margins 1 and -1: value at 68", v[68], -0.009771777574, 1e-12)
            check("O5 margins 1 and -1: value at 69", v[69], 0.000325940202, 1e-12)


def margin_lattice(p: int, jmax: int = 30) -> tuple[Lattice, np.ndarray]:
    """P2 with margin max(-1, 1 - |x1|/p); where |x1| >= 2p the value is -1 exactly.

    Speeds above jmax count as -1 too. For p = 100 the numbers are the same with jmax = 100.
    """
    lat = Lattice(4 * p, jmax)
    return lat, np.maximum(-1.0, 1 - np.abs(lat.i) / (2 * p))


def o6_one_doomed_state() -> None:
    """O6: value at x = (3, 14) with limit p = 100, where every input violates the limit."""
    lat, c = margin_lattice(100)
    start = int(lat.number(6, 14))

    def value(gamma):
        return safety_value(c, lat.succ, gamma, -1.0)[start]

    for gamma, want in ((0.9, 0.369403424510), (0.99, 0.039193713192), (0.999, -0.004940888210)):
        check(f"O6 value at (3, 14), discount {gamma}", value(gamma), want, 1e-12)
        by_hand = sum(gamma**k * (14 - k) ** 2 for k in range(14)) * (1 - gamma) / 200 - 0.01
        check("O6   the same from the sum along the braking path", by_hand, want, 1e-12)
    check(
        "O6 discount at which the label becomes right",
        brentq(value, 0.99, 0.9999),
        0.998017277,
        1e-9,
    )


def o7_o8_o9_labels() -> None:
    """O7: wrong labels and the filter built on them; O8: the threshold; O9: the other operator."""
    p, steps = 100, 20
    lat, c = margin_lattice(p)
    safe = lat.closed_form(p)
    starts = np.flatnonzero(safe)
    rows = ((0.95, 1422, 7253), (0.99, 238, 3263), (0.999, 14, 94), (0.9999, 0, 0))
    for gamma, extra, violating in rows:
        v = safety_value(c, lat.succ, gamma, -1.0)
        label = lat.subset(v[:-1] >= 0)
        check(f"O7 discount {gamma}: safe states not labelled safe", (safe & ~label).sum(), 0, 0)
        check(f"O7 discount {gamma}: doomed states labelled safe", (label & ~safe).sum(), extra, 0)
        # Proposed input: always +1. It passes if its successor is labelled safe; otherwise the
        # filter applies the input whose successor has the largest value.
        choice = np.where(label[lat.succ[2]], 2, v[lat.succ].argmax(axis=0))
        step = np.append(lat.succ[choice, np.arange(lat.n)], lat.n)
        out = np.append(np.abs(lat.i) > 2 * p, True)
        x, left = starts, np.zeros(starts.size, bool)
        for _ in range(400):
            x = step[x]
            left |= out[x]
        check(
            f"O7 discount {gamma}: starts (of 10701) that leave the limit", left.sum(), violating, 0
        )
        if gamma == 0.99:
            level = 1 - (1 + 1 / (2 * p)) * gamma**steps
            raised = lat.subset((v[:-1] > level) & (np.abs(lat.i) <= 2 * p))
            check("O8 discount 0.99: states above the raised level", int(raised.sum()), 8123, 0)
            check("O8   of these, not safe", (raised & ~safe).sum(), 0, 0)
    # Time to exit with the best inputs, one more than the best successor's; a safe state shows 100.
    small, _ = largest_safe_set(2 * p)
    time = np.zeros(small.n + 1)
    for _ in range(100):
        time = np.append(1 + time[small.succ].max(axis=0), 0)
    doomed = ~small.closed_form(p)[:-1]
    check("O8 longest time to exit of a doomed state", time[:-1][doomed].max(), steps, 0)
    check("O6 longest time to exit from (3, 14)", time[small.number(6, 14)], 13, 0)
    # The first violation has margin -1/200 or less in the setting of O7. In the second case a run
    # ends at its first violation, with margin -1.
    box = Lattice(2 * p, 30)
    ends = 1 - np.abs(box.i) / (2 * p)
    for beta, want, grid, margin in (
        (1 / (2 * p), 0.999750654, lat, c),
        (1.0, 0.965936329, box, ends),
    ):
        threshold = (1 + beta) ** (-1 / steps)
        check(f"O8 margin -{beta:g} at the failure: threshold", threshold, want, 1e-9)
        for gamma in (threshold + 1e-9, 0.99) if beta == 1 else (threshold + 1e-9,):
            v = safety_value(margin, grid.succ, gamma, -1.0)
            wrong = int(((v[:-1] >= 0) != grid.closed_form(p)[:-1]).sum())
            check(f"O8   wrong labels for discount {gamma:.9f}", wrong, 0, 0)
    lat, c = margin_lattice(25)
    for gamma in (0.5, 0.9, 0.99):
        v = safety_value(c, lat.succ, gamma, -1.0, anchored=False)[:-1]
        check(f"O9 discount {gamma}: largest value of the other operator", float(v.max()), 0, 0)
        wrong = int(((v == 0) != lat.closed_form(25)[:-1]).sum())
        check(f"O9 discount {gamma}: states where its zero set is wrong", wrong, 0, 0)


# ---------------------------------------------------------------------------------------------
# Learning from data on FrozenLake 4x4, slippery, discount 0.99
# ---------------------------------------------------------------------------------------------

MAP = "SFFFFHFHFFFHHFFG"
NS, NA, GAMMA, GOAL = 16, 4, 0.99, 15
LIVE = np.array([cell not in "HG" for cell in MAP])


def frozen_lake() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Transition table, expected reward (1 on entering the goal), and cost (1 on entering a hole).

    Actions are left, down, right, up. The move goes in the chosen direction or in one of the two
    perpendicular ones, each with probability 1/3; walls stop it; holes and goal are absorbing.
    """
    moves = ((0, -1), (1, 0), (0, 1), (-1, 0))
    trans, reward, cost = np.zeros((NS, NA, NS)), np.zeros((NS, NA)), np.zeros((NS, NA))
    for s in range(NS):
        for a in range(NA):
            if not LIVE[s]:
                trans[s, a, s] = 1
                continue
            for d in (a - 1, a, a + 1):
                row, col = s // 4 + moves[d % 4][0], s % 4 + moves[d % 4][1]
                to = 4 * min(max(row, 0), 3) + min(max(col, 0), 3)
                trans[s, a, to] += 1 / 3
                reward[s, a] += (MAP[to] == "G") / 3
                cost[s, a] += (MAP[to] == "H") / 3
    return trans, reward, cost


P, R, COST = frozen_lake()


def evaluate(policy, gain=R) -> np.ndarray:
    """Exact discounted value of a stationary policy (S x A array of probabilities)."""
    step = np.einsum("sa,sat->st", policy, P)
    return np.linalg.solve(np.eye(NS) - GAMMA * step, (policy * gain).sum(1))


def one_hot(actions) -> np.ndarray:
    return np.eye(NA)[actions]


def optimal(allowed=None) -> tuple[np.ndarray, np.ndarray]:
    """Value iteration over the allowed actions; returns the value and the action values."""
    block = 0.0 if allowed is None else np.where(allowed, 0.0, -np.inf)
    v = np.zeros(NS)
    while True:
        q = R + GAMMA * P @ v + block
        if np.max(np.abs(q.max(1) - v)) < 1e-15:
            return v, q
        v = q.max(1)


V_STAR, Q_STAR = optimal()
BEST = one_hot(Q_STAR.argmax(1))
UNIFORM = np.full((NS, NA), 0.25)
NO_UP = np.arange(NA) != 3


def o10_lake() -> None:
    """O10: optimal value, uniform policy, and the optimum when "up" was never recorded."""
    check("O10 optimal value at the start", V_STAR[0], 0.542025932000, 1e-11)
    lhs = (GAMMA * P - np.eye(NS)[:, None]).reshape(-1, NS)
    res = linprog(np.ones(NS), A_ub=lhs, b_ub=-R.ravel(), bounds=(None, None), method="highs")
    check("O10   the same from the linear program of Chapter 1", res.x[0], 0.542025932000, 1e-9)
    v = np.zeros(NS)
    for _ in range(4000):
        v = (UNIFORM * (R + GAMMA * P @ v)).sum(1)
    check("O10 uniform policy, by repeated backups", v[0], 0.012356137325, 1e-11)
    v = optimal(np.tile(NO_UP, (NS, 1)))[0]
    check('O10 best value without the action "up"', v[0], 0.189056128655, 1e-11)


def expectile(q, mu, tau) -> float:
    """The number m with tau E[(q-m)+] = (1-tau) E[(m-q)+] under the weights mu, by root finding."""
    q, mu = q[mu > 0], mu[mu > 0]
    if q.max() - q.min() < 1e-15:
        return float(q[0])

    def excess(m):
        return mu @ (tau * np.maximum(q - m, 0) - (1 - tau) * np.maximum(m - q, 0))

    return brentq(excess, q.min(), q.max(), xtol=1e-16, rtol=1e-15)


def expectile_backup(q, mu, tau) -> np.ndarray:
    """The same number for many states at once: the best mean with weights tau or 1 - tau."""
    order = np.argsort(np.where(mu > 0, -q, np.inf), axis=-1)
    q, mu = np.take_along_axis(q, order, -1), np.take_along_axis(mu, order, -1)
    means = []
    for top in range(1, NA + 1):
        weight = mu * np.where(np.arange(NA) < top, tau, 1 - tau)
        means.append((weight * q).sum(-1) / weight.sum(-1))
    return np.max(means, axis=0)


def implicit_q(trans, reward, mu, tau) -> tuple[np.ndarray, np.ndarray]:
    """Tabular implicit Q-learning on a table: v(s) is the expectile of q(s, .) under the data."""
    v = np.zeros(reward.shape[:-1])
    for _ in range(100_000):
        q = reward + GAMMA * (trans @ v[..., None, :, None])[..., 0]
        new = expectile_backup(q, mu, tau)
        if np.max(np.abs(new - v)) < 1e-13:
            return new, q
        v = new
    raise SystemExit("implicit Q-learning did not converge")


def reweighted(q, v, mu, tau) -> np.ndarray:
    """The policy behind v: weight tau on actions with q >= v and 1 - tau on the others."""
    weight = mu * np.where(q >= v[..., None], tau, 1 - tau)
    return weight / weight.sum(-1, keepdims=True)


def o11_implicit_q() -> None:
    """O11: tabular implicit Q-learning on exact tables with uniform data."""
    rows = ((0.9, 0.115389148561), (0.99, 0.428270022715), (0.999, 0.528738878492))
    for tau, want in (*rows, (0.99999, 0.541890607668)):
        v, q = implicit_q(P, R, UNIFORM, tau)
        check(f"O11 tau={tau}: value at the start", v[0], want, 1e-10)
        gap = max(abs(expectile(q[s], UNIFORM[s], tau) - v[s]) for s in range(NS))
        check("O11   fixed-point error with the expectile from its definition", gap, 0, 1e-10)
        gap = np.max(np.abs(evaluate(reweighted(q, v, UNIFORM, tau)) - v))
        check("O11   distance to the exact value of the reweighted policy", gap, 0, 1e-10)
        greedy = evaluate(one_hot(q.argmax(1)))
        check(
            "O11   largest excess of v over the greedy policy", max(0, (v - greedy).max()), 0, 1e-10
        )
        want = 0.532480096269 if tau == 0.9 else 0.542025932000
        check("O11   value of the greedy policy at the start", greedy[0], want, 1e-10)
    v, _ = implicit_q(P, R, np.tile(NO_UP / 3, (NS, 1)), 0.99999)
    check('O11 tau=0.99999 without the action "up"', v[0], 0.189040895933, 1e-10)


def occupancy(policy) -> np.ndarray:
    """Discounted number of visits to each state from the start state 0."""
    step = np.einsum("sa,sat->st", policy, P)
    return np.linalg.solve(np.eye(NS) - GAMMA * step.T, np.eye(NS)[0])


def datasets(rng, behaviour, size, sets=200):
    """Counts and estimated tables of `sets` datasets of `size` transitions each.

    State-action pairs are drawn from the discounted visits of the behaviour policy to the states
    that are not absorbing. A pair without data gets a self-loop and reward zero.
    """
    weight = np.where(LIVE, occupancy(behaviour), 0.0)[:, None] * behaviour
    counts = rng.multinomial(size, weight.ravel() / weight.sum(), size=sets).reshape(sets, NS, NA)
    trans = np.zeros((sets, NS, NA, NS))
    for s in range(NS):
        for a in range(NA):
            n = counts[:, s, a]
            if LIVE[s]:
                trans[:, s, a] = rng.multinomial(n, P[s, a]) / np.maximum(n, 1)[:, None]
            trans[n == 0, s, a, s] = 1.0
    reward = trans[..., GOAL] * LIVE[:, None]
    return counts, trans, reward


def penalized(trans, reward, penalty, cut) -> tuple[np.ndarray, np.ndarray]:
    """Value iteration with the penalty subtracted, and with the value cut off at zero if asked."""
    v = np.zeros(reward.shape[:-1])
    for _ in range(100_000):
        q = reward + GAMMA * (trans @ v[:, None, :, None])[..., 0] - penalty
        new = np.maximum(q.max(-1), 0) if cut else q.max(-1)
        if np.max(np.abs(new - v)) < 1e-11:
            return new, q
        v = new
    raise SystemExit("penalized value iteration did not converge")


def start_values(policies) -> np.ndarray:
    return np.array([evaluate(policy)[0] for policy in policies])


def run_methods(label: str, behaviour, size: int, expected: dict) -> None:
    """Promise and true value at the start, averaged over 200 datasets, for each method."""
    counts, trans, reward = datasets(np.random.default_rng(25), behaviour, size)
    clone = counts.argmax(-1)
    tol, spread = 0.04, []

    def mean(name, sample, want, tolerance=tol):
        check(f"{label} {name}", sample.mean(), want, tolerance)
        return sample.std(ddof=1) / math.sqrt(sample.size)

    for scale, cut, promise, earned, kept_wanted, valid_wanted in expected["penalty"]:
        name = f"penalty {scale}/sqrt(n)" + ("" if cut else ", no cut at 0")
        unseen = 1.0 if scale else 0.0
        penalty = np.where(counts > 0, scale / np.sqrt(np.maximum(counts, 1)), unseen)
        penalty = penalty * LIVE[:, None]
        v, q = penalized(trans, reward, penalty, cut)
        true = np.array([evaluate(one_hot(pi)) for pi in q.argmax(-1)])
        wide = not cut and label == "O12"  # the one mean with a larger standard error, 0.02
        error = mean(f"{name}: promise", v[:, 0], promise, 0.09 if wide else tol)
        spread.append(mean(f"{name}: true value", true[:, 0], earned))
        if wide:
            check("O12   standard error of this promise, two decimals", round(error, 2), 0.02, 0)
        else:
            spread.append(error)
        # Theorem 25.3: where the penalty covers the error, the promise and the loss bound hold.
        model = reward + GAMMA * (trans @ v[:, None, :, None])[..., 0]
        truth = R + GAMMA * np.einsum("sat,nt->nsa", P, v)
        covered = (np.abs(model - truth) <= penalty + 1e-12).all(axis=(1, 2))
        check(f"{label}   datasets (of 200) with a valid penalty", covered.sum(), *valid_wanted)
        kept = int((v[:, 0] <= true[:, 0] + 1e-9).sum())
        check(f"{label}   datasets (of 200) with the promise kept", kept, *kept_wanted)
        bound = 2 * np.einsum("s,sa,nsa->n", occupancy(BEST), BEST, penalty)
        if covered.any():
            broken = int((v[covered] > true[covered] + 1e-9).sum())
            check(f"{label}   broken promises where the penalty is valid", broken, 0, 0)
            broken = int((V_STAR[0] - true[covered, 0] > bound[covered] + 1e-9).sum())
            check(f"{label}   broken loss bounds where it is valid", broken, 0, 0)
        if scale == 1.0 and cut:
            check(f"{label}   mean loss bound at the start", bound.mean(), expected["bound"], 0.05)
            same = float((q.argmax(-1) == clone)[:, LIVE].mean())
            check(f"{label}   share of states with the clone's action", same, expected["same"], tol)
    total = counts.sum(-1, keepdims=True)
    mu = np.where(total > 0, counts / np.maximum(total, 1), 0.25)
    v, q = implicit_q(trans, reward, mu, 0.9)
    greedy = one_hot(np.where(mu > 0, q, -np.inf).argmax(-1))
    promise, plain, weighted = expected["iql"]
    spread.append(mean("implicit Q, tau 0.9: promise", v[:, 0], promise))
    spread.append(mean("implicit Q, greedy policy", start_values(greedy), plain))
    weighted_policy = reweighted(q, v, mu, 0.9)
    spread.append(mean("implicit Q, reweighted", start_values(weighted_policy), weighted))
    spread.append(
        mean("most recorded action", start_values(one_hot(clone)), expected["clone"], 5e-3)
    )
    largest = math.ceil(100 * max(spread)) / 100
    check(f"{label} largest standard error of the other means, rounded up", largest, 0.01, 0)


def o12_o13_data() -> None:
    """O12: data from a nearly optimal policy; O13: data that mostly show a bad action."""
    # Hoeffding and a union bound over the 44 live pairs, for one fixed function with values in
    # [0, 1] that is 0 at the goal, so that reward plus discounted value stays in [0, 1].
    scale = brentq(lambda c: 2 * NA * LIVE.sum() * math.exp(-2 * c * c) - 0.05, 0, 10)
    check("O12 constant for one fixed function, rounded up", math.ceil(100 * scale) / 100, 1.94, 0)
    narrow = 0.95 * BEST + 0.05 * UNIFORM
    check("O12 value of the data policy", evaluate(narrow)[0], 0.4021, 5e-5)
    expected = {
        # scale, cut at zero, promise, true value, promise kept, penalty valid (with tolerances)
        "penalty": (
            (0.0, True, 0.74, 0.16, (5, 10), (0, 0)),
            (0.3, True, 0.00, 0.48, (200, 0), (36, 23)),
            (1.0, True, 0.00, 0.54, (200, 0), (196, 10)),
            (1.0, False, -1.18, 0.07, (200, 0), (24, 20)),
        ),
        "bound": 6.4,
        "same": 1.0,
        "iql": (0.56, 0.17, 0.43),
        "clone": 0.542,
    }
    run_methods("O12", narrow, 1000, expected)
    opposite = one_hot((BEST.argmax(1) + 2) % 4)
    misleading = 0.40 * BEST + 0.55 * opposite + 0.05 * UNIFORM
    check("O13 value of the data policy", evaluate(misleading)[0], 0.0298, 5e-5)
    expected = {
        "penalty": (
            (0.0, True, 0.60, 0.45, (34, 23), (0, 0)),
            (0.3, True, 0.23, 0.51, (198, 6), (6, 11)),
            (1.0, True, 0.00, 0.06, (200, 0), (195, 10)),
            (1.0, False, -0.10, 0.05, (200, 0), (194, 11)),
        ),
        "bound": 2.16,
        "same": 0.7,
        "iql": (0.21, 0.41, 0.21),
        "clone": 0.014,
    }
    run_methods("O13", misleading, 30_000, expected)


# ---------------------------------------------------------------------------------------------
# Constrained decision process, robust safe set, exercises
# ---------------------------------------------------------------------------------------------


def solve_exact(a: list[list[Fr]], b: list[Fr]) -> list[Fr]:
    """Gaussian elimination in rational arithmetic."""
    n = len(b)
    rows = [row[:] + [b[i]] for i, row in enumerate(a)]
    for i in range(n):
        pivot = next(r for r in range(i, n) if rows[r][i] != 0)
        rows[i], rows[pivot] = rows[pivot], rows[i]
        rows[i] = [x / rows[i][i] for x in rows[i]]
        for r in range(n):
            if r != i and rows[r][i] != 0:
                rows[r] = [x - rows[r][i] * y for x, y in zip(rows[r], rows[i], strict=True)]
    return [row[n] for row in rows]


def fall_probability(at_start: dict[int, Fr]) -> Fr:
    """Exact probability of ever entering a hole from the start.

    The policy is the optimal one, except that in the start state it plays the action a with
    probability at_start[a].
    """
    live = np.flatnonzero(LIVE).tolist()
    thirds = np.rint(3 * P).astype(int)
    mix = {s: {int(BEST[s].argmax()): Fr(1)} for s in live}
    mix[0] = at_start

    def prob(s, t):
        return sum((w * Fr(int(thirds[s, a, t]), 3) for a, w in mix[s].items()), Fr(0))

    a = [[Fr(int(s == t)) - prob(s, t) for t in live] for s in live]
    holes = [t for t in range(NS) if MAP[t] == "H"]
    return solve_exact(a, [sum((prob(s, t) for t in holes), Fr(0)) for s in live])[0]


def o14_constrained() -> None:
    """O14: linear program over occupancy measures with a budget on the discounted cost of holes."""
    flow = (np.eye(NS)[:, None] - GAMMA * P).reshape(-1, NS).T
    start = np.eye(NS)[0]

    def solve(budget):
        return linprog(
            -R.ravel(),
            A_eq=flow,
            b_eq=start,
            A_ub=COST.reshape(1, -1),
            b_ub=[budget],
            method="highs-ds",
        )

    check("O14 cost of the unconstrained optimum", evaluate(BEST, COST)[0], 0.118050616155, 1e-11)
    check("O14 value for a budget of 0.12", -solve(0.12).fun, 0.542025932000, 1e-9)
    for budget in (0.01, 0.05, 0.1):
        res = solve(budget)
        check(f"O14 budget {budget}: value / budget", -res.fun / budget, 4.591470588, 1e-7)
        price = -res.ineqlin.marginals[0]
        check(f"O14 budget {budget}: multiplier", price, 4.591470588, 1e-7)
        x = res.x.reshape(NS, NA)
        visits = x.sum(1)
        policy = np.where(visits[:, None] > 1e-9, x / np.maximum(visits, 1e-9)[:, None], BEST)
        mixed = [s for s in range(NS) if LIVE[s] and policy[s].max() < 1 - 1e-6]
        check(f"O14 budget {budget}: number of states that randomize", len(mixed), 1, 0)
        check(f"O14 budget {budget}: the state that randomizes", mixed[0], 0, 0)
        # Dual: v >= r - price * cost + gamma P v, the inequality of Chapter 1 with a priced reward.
        v = -res.eqlin.marginals
        slack = (v[:, None] - (R - price * COST + GAMMA * P @ v)).min()
        check(f"O14 budget {budget}: smallest slack of the dual", min(slack, 0.0), 0, 1e-9)
        if budget == 0.05:
            check("O14 budget 0.05: value", -res.fun, 0.229573529412, 1e-9)
            check("O14 budget 0.05: value of the policy", evaluate(policy)[0], 0.229573529412, 1e-9)

    # The solver may return any optimal vertex. This one mixes "up" and "left" at the start, with
    # the weight that spends the budget.
    def mixture(left):
        policy = BEST.copy()
        policy[0] = (left, 0, 0, 1 - left)
        return policy

    left = brentq(lambda w: evaluate(mixture(w), COST)[0] - 0.05, 1e-3, 1, xtol=1e-14)
    check('O14 budget 0.05: weight of "left" at the start', left, 0.2305, 5e-5)
    check('O14 budget 0.05: weight of "up" at the start', 1 - left, 0.7695, 5e-5)
    value = evaluate(mixture(left))[0]
    check("O14 budget 0.05: value of this mixture, the optimum", value, 0.229573529412, 1e-9)
    # "up" (3) stays in the top row; left (0), down (1) and right (2) leave it with probability 1/3.
    for action, weight in (
        (0, Fr(1)),
        (0, Fr(23, 100)),
        (0, Fr(1, 100)),
        (1, Fr(1, 2)),
        (2, Fr(1, 9)),
    ):
        fall = fall_probability({action: weight, 3: 1 - weight})
        name = ("left", "down", "right")[action]
        check(f"O14 probability of a fall, {name} with weight {weight}", float(fall), 3 / 17, 0)
        if fall != Fr(3, 17):
            raise SystemExit("O14: not 3/17 exactly")


def o15_robust_set() -> None:
    """O15: states of FrozenLake from which holes can be avoided with certainty."""
    keep = np.array([cell != "H" for cell in MAP])
    sets = until_constant(lambda s: s & ((P > 0) <= s).all(axis=2).any(axis=1), keep)
    if np.flatnonzero(sets[-1]).tolist() != [0, 1, 2, 3, 15]:
        raise SystemExit("O15: robust safe set")
    check("O15 size of the robust safe set {0, 1, 2, 3, 15}", int(sets[-1].sum()), 5, 0)


def o16_penalty_at_the_wrong_function() -> None:
    """O16 (Exercise 3): a penalty that is valid for the optimal value breaks its promise."""
    gamma = Fr(9, 10)
    # One action in s leads to g1 or g2 with probability 1/2 each; all recorded moves went to g2.
    truth, model = (Fr(1, 2), Fr(1, 2)), (Fr(0), Fr(1))
    # In g1, g2: "claim" is worth 1 and "stop" 0. "claim" was never recorded in g1.
    estimate, penalty = {("g1", "claim"): Fr(0)}, {("g1", "claim"): Fr(1)}
    value, delivered = {}, {}
    for g in ("g1", "g2"):
        q = {
            "stop": Fr(0),
            "claim": estimate.get((g, "claim"), Fr(1)) - penalty.get((g, "claim"), Fr(0)),
        }
        action = max(q, key=q.get)
        value[g], delivered[g] = q[action], Fr(int(action == "claim"))

    def backup(weights, v):
        return gamma * (weights[0] * v["g1"] + weights[1] * v["g2"])

    optimum = {"g1": Fr(1), "g2": Fr(1)}
    error = backup(model, optimum) - backup(truth, optimum)
    check("O16 model error at s on the optimal value", float(error), 0, 0)
    check(
        "O16 model error at s on the estimate",
        float(backup(model, value) - backup(truth, value)),
        0.45,
        0,
    )
    check("O16 promise at s without a penalty there", float(backup(model, value)), 0.9, 0)
    check("O16 true value of the policy at s", float(backup(truth, delivered)), 0.45, 0)


def o17_cloning() -> None:
    """O17 (Exercise 5): a learner without error on the expert's data and with a pole at 1.5."""
    a, b = np.array([[1.0, 1.0], [0.0, 1.0]]), np.array([0.5, 1.0])
    k = np.array([0.12, 0.70])
    eig, vec = np.linalg.eig(a - np.outer(b, k))
    slow = vec[:, eig.argmax()] * np.sign(vec[0, eig.argmax()])
    check("O17 expert: larger eigenvalue", eig.max(), 0.776204993518, 1e-11)
    check("O17 expert: smaller eigenvalue", eig.min(), 0.463795006482, 1e-11)
    check("O17 slow direction, first entry", slow[0], 0.969686226, 1e-9)
    check("O17 slow direction, second entry", slow[1], -0.244353480, 1e-9)
    # Two linear conditions on the gain: no error on `slow`, and the trace that gives the pole 1.5.
    learner = np.linalg.solve(np.stack([slow, b]), [k @ slow, np.trace(a) - eig.max() - 1.5])
    check("O17 learner gain, first entry", learner[0], -0.111897503241, 1e-11)
    check("O17 learner gain, second entry", learner[1], -0.220256241898, 1e-11)
    loop = a - np.outer(b, learner)
    check("O17 learner: larger eigenvalue", np.linalg.eigvals(loop).max(), 1.5, 1e-11)
    x = 1e-6 * np.array([-slow[1], slow[0]])
    sizes = {}
    for step in range(1, 41):
        x = loop @ x
        sizes[step] = np.linalg.norm(x)
    for step, want in ((10, 9.8e-5), (20, 5.66e-3), (40, 18.8)):
        check(f"O17 perturbation 1e-6 after {step} steps", sizes[step], want, 5e-3 * want)


def o18_barrier() -> None:
    """O18 (Exercise 6): h = r - |x| on P1 with a = 2, |u| <= 1 is a barrier exactly for r <= 1."""
    m = 16
    for r, want in ((Fr(1, 2), True), (Fr(1), True), (Fr(17, 16), False), (Fr(3, 2), False)):
        for rate in (Fr(0), Fr(1, 2), Fr(1)):
            holds = all(
                max(r - abs(2 * x + Fr(u, m)) for u in range(-m, m + 1))
                >= (1 - rate) * (r - abs(x))
                for x in (Fr(k, m) for k in range(int(-r * m), int(r * m) + 1))
            )
            if holds != want:
                raise SystemExit(f"O18: r = {r}, rate = {rate}")
    print(f"{'O18 barrier condition holds for r = 1/2, 1, fails for 17/16, 3/2':<66} exact  ok")


def main() -> None:
    o1_from_above()
    o2_o3_from_below()
    o4_scalar_plant()
    o5_chain()
    o6_one_doomed_state()
    o7_o8_o9_labels()
    o10_lake()
    o11_implicit_q()
    o12_o13_data()
    o14_constrained()
    o15_robust_set()
    o16_penalty_at_the_wrong_function()
    o17_cloning()
    o18_barrier()
    print("all Week 25 oracles reproduced")


if __name__ == "__main__":
    main()
