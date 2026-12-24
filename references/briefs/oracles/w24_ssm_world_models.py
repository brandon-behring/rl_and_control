"""Recompute every number of the Week 24 brief (state-space world models).

One function per row of the table "Numbers the companion must reproduce" in
`references/briefs/w24_ssm_world_models.md`. Each row is computed from its definition by a route that
does not use the closed form it is compared with. Rows O11 to O16, the trained networks, need JAX
and hours of one core; the script names them and does not cover them.

    python references/briefs/oracles/w24_ssm_world_models.py
"""

from __future__ import annotations

from fractions import Fraction
from math import sqrt

import numpy as np
from scipy.linalg import solve_discrete_are, solve_sylvester

PHI = (1 + sqrt(5)) / 2

# The rotation plant: x+ = A x + B u + w, y = first state + v.
A_ROT = np.array([[0.9, 0.2], [-0.2, 0.9]])
B_ROT = np.array([[1.0], [0.0]])
C_ROT = np.array([[1.0, 0.0]])
W_ROT = np.diag([23 / 40, 3 / 40])
SIGMA_ROT = np.diag([1.0, 0.5])
L_ROT = np.array([[0.45], [-0.10]])

# Arbitrary measurements that drive a recurrence before it runs on its own predictions.
DATA = (1.0, -2.0, 0.5, 3.0)


def check(label: str, computed: float, expected: float, tol: float) -> None:
    """Print one comparison and stop at the first one that fails."""
    ok = abs(computed - expected) <= tol
    print(
        f"{label:<66} {computed:.10g}  expected {expected:.10g}  tol {tol:.0e}  "
        f"{'ok' if ok else 'MISMATCH'}"
    )
    if not ok:
        raise SystemExit(1)


def radius(matrix: np.ndarray) -> float:
    """Largest modulus of an eigenvalue."""
    return float(max(abs(np.linalg.eigvals(matrix))))


def random_matrix(rng: np.random.Generator, size: int, spectral_radius: float) -> np.ndarray:
    """Gaussian matrix, scaled to the given spectral radius."""
    matrix = rng.normal(size=(size, size))
    return matrix * spectral_radius / radius(matrix)


def predictor_step(
    a: np.ndarray, c: np.ndarray, w: np.ndarray, v: np.ndarray, sigma: np.ndarray
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Innovation covariance, gain and next error covariance of the Kalman predictor."""
    omega = c @ sigma @ c.T + v
    gain = a @ sigma @ c.T @ np.linalg.inv(omega)
    following = a @ sigma @ a.T + w - gain @ omega @ gain.T
    # With one output the antisymmetric rounding error e obeys e -> a e a^T, which grows if a has two
    # eigenvalues whose product exceeds one in modulus; so symmetrize.
    return omega, gain, (following + following.T) / 2


def steady_predictor(
    a: np.ndarray, c: np.ndarray, w: np.ndarray, v: np.ndarray, steps: int = 3000
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Iterate the covariance recursion from the identity."""
    sigma = np.eye(len(a))
    for _ in range(steps):
        sigma = predictor_step(a, c, w, v, sigma)[2]
    omega, gain, _ = predictor_step(a, c, w, v, sigma)
    return sigma, omega, gain


def lqr_gain(a: np.ndarray, b: np.ndarray, q: np.ndarray, r: float = 1.0) -> np.ndarray:
    """LQR gain from the stabilizing solution of the Riccati equation."""
    p = solve_discrete_are(a, b, q, np.array([[r]]))
    return np.linalg.solve(np.array([[r]]) + b.T @ p @ b, b.T @ p @ a)


def imagined_outputs(a_h: np.ndarray, b_h: np.ndarray, c_h: np.ndarray, steps: int) -> np.ndarray:
    """Drive a recurrence with DATA from h = 0, then feed it its own predictions and return them."""
    h = np.zeros((len(a_h), 1))
    for y in DATA:
        h = a_h @ h + b_h * y
    outputs = np.zeros(steps)
    for k in range(steps):
        outputs[k] = (c_h @ h)[0, 0]
        h = a_h @ h + b_h * outputs[k]
    return outputs


def poles_of_sequence(outputs: np.ndarray, order: int) -> np.ndarray:
    """Fit the linear recursion of the given order to a sequence and return its poles."""
    past = [outputs[order - 1 - i : len(outputs) - 1 - i] for i in range(order)]
    fitted = np.linalg.lstsq(np.column_stack(past), outputs[order:], rcond=None)[0]
    return np.roots(np.r_[1.0, -fitted])


def o1_least_squares() -> None:
    """Row O1: on P2 the recursion equals one least-squares solve for all states."""
    a, c = np.array([[1.0, 1.0], [0.0, 1.0]]), np.array([[1.0, 0.0]])
    w, v = 0.1 * np.eye(2), np.eye(1)
    data = [1.0, 2.0, 2.0, 4.0, 3.0, 5.0, 7.0, 6.0]
    x, sigma, cost = np.zeros((2, 1)), np.eye(2), 0.0
    for y in data:
        omega, gain, following = predictor_step(a, c, w, v, sigma)
        innovation = y - (c @ x)[0, 0]
        cost += innovation**2 / omega[0, 0]
        x, sigma = a @ x + gain * innovation, following
    # All nine states at once: prior, measurements and dynamics as rows of one linear system.
    size, half = 2 * (len(data) + 1), np.eye(2) / sqrt(0.1)
    rows, rhs = [np.eye(2, size)], [np.zeros(2)]
    for t, y in enumerate(data):
        measure, move = np.zeros((1, size)), np.zeros((2, size))
        measure[:, 2 * t : 2 * t + 2] = c
        move[:, 2 * t : 2 * t + 2], move[:, 2 * t + 2 : 2 * t + 4] = -half @ a, half
        rows += [measure, move]
        rhs += [np.array([y]), np.zeros(2)]
    system, target = np.vstack(rows), np.concatenate(rhs)
    states, residual, _, _ = np.linalg.lstsq(system, target, rcond=None)
    check("O1 predicted position at t = 8, recursion", x[0, 0], 7.429640, 1e-6)
    check("O1 predicted position at t = 8, one least-squares solve", states[-2], x[0, 0], 1e-10)
    check("O1 predicted velocity at t = 8, one least-squares solve", states[-1], 0.810037, 1e-6)
    check("O1 least-squares minimum", residual[0], 5.048165, 1e-6)
    check("O1 sum of normalized squared innovations", cost, residual[0], 1e-10)
    covariance = np.linalg.inv(system.T @ system)[-2:, -2:]
    check("O1 error covariance, largest difference", np.abs(covariance - sigma).max(), 0.0, 1e-10)
    _, _, gain = steady_predictor(a, c, w, v)
    check("O1 steady gain, position", gain[0, 0], 0.783524, 1e-6)
    check("O1 steady gain, velocity", gain[1, 0], 0.205395, 1e-6)
    check("O1 steady data-driven radius", radius(a - gain @ c), 0.649516, 1e-6)


def o2_three_loops_on_p1() -> None:
    """Row O2: covariance, gain and the three loops on P1 with unit noise."""
    for a, sigma_exact, gain_exact in ((1.0, PHI, 1 / PHI), (2.0, 2 + sqrt(5), PHI)):
        one = np.eye(1)
        plant = np.array([[a]])
        sigma, _, gain = steady_predictor(plant, one, one, one, 200)
        name = f"O2 a = {a:.0f}:"
        check(f"{name} error covariance", sigma[0, 0], sigma_exact, 1e-12)
        check(f"{name} predictor gain", gain[0, 0], gain_exact, 1e-12)
        data_driven = plant - gain
        check(f"{name} data-driven pole", data_driven[0, 0], 0.381966, 1e-6)
        free = poles_of_sequence(imagined_outputs(data_driven, gain, one, 12), 1)
        check(f"{name} pole of the imagined outputs", free[0].real, a, 1e-10)
        k = lqr_gain(plant, one, one)
        loop = np.block([[plant, -k], [gain, data_driven - k]])
        # A double eigenvalue: compare trace and determinant, which are well conditioned.
        check(f"{name} closed loop, half the trace", np.trace(loop) / 2, PHI**-2, 1e-10)
        check(f"{name} closed loop, determinant", np.linalg.det(loop), PHI**-4, 1e-10)


def o3_rotation_plant() -> None:
    """Row O3: exact steady predictor of the rotation plant and the poles of its three loops."""
    f = Fraction
    a = ((f(9, 10), f(1, 5)), (f(-1, 5), f(9, 10)))
    sigma, w = (f(1), f(1, 2)), (f(23, 40), f(3, 40))
    omega = sigma[0] + 1
    gain = [a[i][0] * sigma[0] / omega for i in range(2)]
    error = f(0)
    for i in range(2):
        for j in range(2):
            image = sum(a[i][k] * sigma[k] * a[j][k] for k in range(2))
            following = image + (w[i] if i == j else 0) - gain[i] * omega * gain[j]
            error = max(error, abs(following - (sigma[i] if i == j else 0)))
    check("O3 exact residual of the covariance equation", float(error), 0.0, 0.0)
    check("O3 exact gain, first entry", float(gain[0] - f(9, 20)), 0.0, 0.0)
    check("O3 exact gain, second entry", float(gain[1] + f(1, 10)), 0.0, 0.0)
    found, reached_omega, reached = steady_predictor(A_ROT, C_ROT, W_ROT, np.eye(1))
    check("O3 iterated covariance, difference", np.abs(found - SIGMA_ROT).max(), 0.0, 1e-12)
    check("O3 iterated innovation covariance", reached_omega[0, 0], 2.0, 1e-12)
    check("O3 iterated gain, difference", np.abs(reached - L_ROT).max(), 0.0, 1e-12)
    data_driven = A_ROT - reached @ C_ROT
    poles = np.sort(np.linalg.eigvals(data_driven).real)
    check("O3 data-driven pole, small", poles[0], 0.5, 1e-10)
    check("O3 data-driven pole, large", poles[1], 0.85, 1e-10)
    free = poles_of_sequence(imagined_outputs(data_driven, reached, C_ROT, 30), 2)
    check("O3 poles of the imagined outputs, real part", free[0].real, 0.9, 1e-10)
    check("O3 poles of the imagined outputs, imaginary part", abs(free[0].imag), 0.2, 1e-10)
    k = lqr_gain(A_ROT, B_ROT, C_ROT.T @ C_ROT)
    loop = np.block([[A_ROT, -B_ROT @ k], [reached @ C_ROT, data_driven - B_ROT @ k]])
    expected = (0.388737, 0.5, 0.85, 0.883721)
    for value, target in zip(np.sort(np.linalg.eigvals(loop).real), expected, strict=True):
        check("O3 closed-loop pole", value, target, 1e-6)


def o4_one_step_loss() -> None:
    """Row O4: expected one-step loss of the last-value predictor, by formula and by covariances."""
    joint = np.block([[A_ROT, np.zeros((2, 1))], [C_ROT, np.zeros((1, 1))]])
    noise = np.zeros((3, 3))
    noise[:2, :2], noise[2, 2] = W_ROT, 1.0
    moment = np.zeros((3, 3))
    moment[:2, :2] = SIGMA_ROT
    read = np.array([1.0, 0.0, -1.0])
    direct = []
    for _ in range(400):
        direct.append(read @ moment @ read + 1.0)
        moment = joint @ moment @ joint.T + noise
    # The least possible loss at every t: variance of y_t given y_0, ..., y_(t-1), from the joint
    # covariance of the outputs when the state starts with the steady error covariance.
    size, state, joint_y = 31, SIGMA_ROT.copy(), np.eye(31)
    for i in range(size):
        ahead = state[:, :1]
        for j in range(i, size):
            joint_y[j, i] += ahead[0, 0]
            joint_y[i, j] = joint_y[j, i]
            ahead = A_ROT @ ahead
        state = A_ROT @ state @ A_ROT.T + W_ROT
    least = np.diag(np.linalg.cholesky(joint_y)) ** 2
    check("O4 least loss at t = 0 to 30, largest gap to 2", np.abs(least - 2.0).max(), 0.0, 1e-10)
    # Formula of Theorem 24.2: the innovation covariance times 1 + the sum of D_i^2.
    omega = steady_predictor(A_ROT, C_ROT, W_ROT, np.eye(1))[1][0, 0]
    observer = A_ROT - L_ROT @ C_ROT
    power = [np.linalg.matrix_power(A_ROT, i) for i in range(400)]
    best = [(C_ROT @ np.linalg.matrix_power(observer, i) @ L_ROT)[0, 0] for i in range(400)]
    delta = [(1.0 if i == 0 else 0.0) - best[i] for i in range(400)]
    carry = [(C_ROT @ power[i] @ L_ROT)[0, 0] for i in range(400)]
    formula, total = [omega], omega
    for n in range(399):
        d = delta[n] + sum(delta[j] * carry[n - 1 - j] for j in range(n))
        total += omega * d * d
        formula.append(total)
    for t, expected in ((0, 2.0), (1, 2.605), (2, 2.61345), (3, 2.6245505), (399, 2.693607)):
        check(f"O4 loss of the last-value predictor at t = {t}", direct[t], expected, 1e-6)
        check(f"O4 the same from the formula, t = {t}", formula[t], direct[t], 1e-10)


def o4_random_plants() -> None:
    """Row O4: the loss formula of Theorem 24.2 on random plants, unstable ones included."""
    rng, power, worst = np.random.default_rng(4), np.linalg.matrix_power, 0.0
    for _ in range(40):
        n, outputs, order = (int(rng.integers(1, top)) for top in (4, 3, 5))
        a, c = random_matrix(rng, n, rng.uniform(0.3, 1.4)), rng.normal(size=(outputs, n))
        roots = [rng.normal(size=(k, k)) for k in (n, outputs)]
        w, v = (root @ root.T + 0.05 * np.eye(len(root)) for root in roots)
        sigma, omega, gain = steady_predictor(a, c, w, v)
        a_h = random_matrix(rng, order, rng.uniform(0.3, 1.3))
        b_h, c_h = rng.normal(size=(order, outputs)), rng.normal(size=(outputs, order))
        # Second moments of (x, h), propagated directly.
        zero = np.zeros((n, order))
        joint = np.block([[a, zero], [b_h @ c, a_h]])
        noise = np.block([[w, zero], [zero.T, b_h @ v @ b_h.T]])
        moment, read = np.zeros((n + order, n + order)), np.hstack([c, -c_h])
        moment[:n, :n] = sigma
        delta = [c_h @ power(a_h, i) @ b_h - c @ power(a - gain @ c, i) @ gain for i in range(12)]
        formula = np.trace(omega)
        for t in range(12):
            direct = np.trace(read @ moment @ read.T + v)
            worst = max(worst, abs(direct - formula) / direct)
            d = delta[t] + sum(delta[j] @ c @ power(a, t - 1 - j) @ gain for j in range(t))
            formula += np.trace(d @ omega @ d.T)
            moment = joint @ moment @ joint.T + noise
    check("O4 40 random plants, largest relative gap of the formula", worst, 0.0, 1e-10)


def o5_every_horizon() -> None:
    """Row O5: k-step errors of the fed-back predictor against the projection on 200 outputs."""
    stationary = np.zeros((2, 2))
    for _ in range(2000):
        stationary = A_ROT @ stationary @ A_ROT.T + W_ROT
    lags = 240
    cov = [(C_ROT @ np.linalg.matrix_power(A_ROT, j) @ stationary)[0, 0] for j in range(lags)]
    cov[0] += 1.0
    size = 200
    toeplitz = np.array([[cov[abs(i - j)] for j in range(size)] for i in range(size)])
    expected = {1: 2.0, 2: 2.405, 4: 2.894271, 8: 3.061046, 16: 3.364292, 32: 3.474991}
    error, fed_back = SIGMA_ROT.copy(), {}
    for k in range(1, 33):
        fed_back[k] = error[0, 0] + 1.0
        error = A_ROT @ error @ A_ROT.T + W_ROT
    for k, target in expected.items():
        cross = np.array(cov[k : k + size])
        projection = cov[0] - cross @ np.linalg.solve(toeplitz, cross)
        check(f"O5 error of the fed-back predictor at k = {k}", fed_back[k], target, 1e-6)
        check(f"O5 best linear {k}-step error from 200 outputs", projection, fed_back[k], 1e-9)
    check("O5 variance of the output", cov[0], 3.481735, 1e-6)
    # A model class that is too small: predict y(t + k - 1) by theta^k y(t - 1), least mean error
    # over the first `horizon` steps. The candidates are the real roots of the derivative.
    for horizon, best_theta in ((1, 0.613180), (4, 0.698078)):
        slope = np.zeros(2 * horizon)
        for k in range(1, horizon + 1):
            slope[2 * k - 1] += 2 * k * cov[0]
            slope[k - 1] -= 2 * k * cov[k]
        roots = np.roots(slope[::-1])
        real = roots[np.abs(roots.imag) < 1e-9].real

        def loss(theta: float, steps: int) -> float:
            powers = [theta**k for k in range(1, steps + 1)]
            terms = [cov[0] * (1 + p * p) - 2 * p * cov[k + 1] for k, p in enumerate(powers)]
            return float(np.mean(terms))

        theta = min(real, key=lambda z: loss(float(z), horizon))
        check(f"O5 one-lag model, best theta for {horizon} step(s)", theta, best_theta, 1e-6)


def lag_model(mu: float) -> np.ndarray:
    """Coefficients of the three-lag model that is exact on noise-free data, spare root mu."""
    return -np.polymul([1.0, -1.8, 0.85], [1.0, -mu])[1:]


def random_exact_model(
    rng: np.random.Generator, start_scored: bool = False
) -> tuple[np.ndarray, ...]:
    """Random plant (A, C) and the best exact model (A_h, B_h, C_h) of Proposition 24.1, part 2.

    Best means least energy of the impulse response (sensor noise), or, with start_scored, least sum
    of the squared errors that follow h_0 = 0 when x_0 has the covariance I and there is no noise.
    Returns A, C, A_h, B_h, C_h and the matrix T with T A = A_h T + B_h C and C_h T = C.
    """
    n = int(rng.integers(1, 4))
    order = n + int(rng.integers(1, 4))
    a = random_matrix(rng, n, rng.uniform(0.5, 1.5))
    a_h = random_matrix(rng, order, rng.uniform(0.3, 0.9))
    b_h, c = rng.normal(size=(order, 1)), rng.normal(size=(1, n))
    transform = solve_sylvester(-a_h, a, b_h @ c)
    # Minimize C_h X C_h^T subject to C_h T = C, with X the Gramian of (A_h, B_h) or, because the
    # state error starts at -T x_0, of (A_h, T).
    first = transform if start_scored else b_h
    gramian, term = np.zeros((order, order)), first @ first.T
    for _ in range(600):
        gramian, term = gramian + term, a_h @ term @ a_h.T
    weighted = np.linalg.solve(gramian, transform)
    c_h = np.linalg.solve(transform.T @ weighted, c.T).T @ weighted.T
    return a, c, a_h, b_h, c_h, transform


def largest_spare_pole(a: np.ndarray, free: np.ndarray) -> float:
    """Largest modulus among the eigenvalues of `free` that are left after removing those of `a`."""
    left = list(np.linalg.eigvals(free))
    for pole in np.linalg.eigvals(a):
        left.pop(int(np.argmin([abs(z - pole) for z in left])))
    return float(max(abs(z) for z in left))


def o6_noise_free_training() -> None:
    """Row O6: exact three-lag models with any spare root; least squares picks a stable one."""
    exact = (Fraction(31, 10), Fraction(-319, 100), Fraction(221, 200))
    x, seen, worst = (Fraction(1), Fraction(2)), [], Fraction(0)
    for _ in range(25):
        seen.append(x[0])
        x = (Fraction(9, 10) * x[0] + x[1] / 5, -x[0] / 5 + Fraction(9, 10) * x[1])
    for t in range(3, 25):
        worst = max(worst, abs(seen[t] - sum(exact[i] * seen[t - 1 - i] for i in range(3))))
    check("O6 exact residual of the model with spare root 13/10", float(worst), 0.0, 0.0)
    roots = np.roots([1.0] + [-float(value) for value in exact])
    check("O6 its free-running radius", float(max(abs(roots))), 1.3, 1e-10)
    # Minimum-norm least squares on noise-free data from two initial states.
    rows, targets = [], []
    for start in (np.array([1.0, 0.0]), np.array([0.3, -1.0])):
        y, state = [], start
        for _ in range(12):
            y.append(state[0])
            state = A_ROT @ state
        rows += [[y[t - 1], y[t - 2], y[t - 3]] for t in range(3, 12)]
        targets += y[3:12]
    found = np.linalg.lstsq(np.array(rows), np.array(targets), rcond=1e-10)[0]
    check("O6 spare root of the minimum-norm model", found[0] - 1.8, -1332 / 1985, 1e-9)
    # The same model as the limit of training with sensor noise of standard deviation 1e-4.
    gram = np.array(rows).T @ np.array(rows) / len(rows)
    ridge = np.linalg.solve(
        gram + 1e-8 * np.eye(3), np.array(rows).T @ np.array(targets) / len(rows)
    )
    spare = min(np.roots(np.r_[1.0, -ridge]), key=lambda z: z.real)
    check("O6 spare root with sensor noise 1e-4", spare.real, -0.671033, 1e-5)
    rng = np.random.default_rng(24)
    for name, start_scored in (("least energy", False), ("start scored", True)):
        unstable = 0
        for _ in range(300):
            a, _, a_h, b_h, c_h, _ = random_exact_model(rng, start_scored)
            unstable += largest_spare_pole(a, a_h + b_h @ c_h) >= 1.0
        check(f"O6 300 random models, {name}: unstable spare poles", unstable, 0, 0.0)


def lag_matrices(mu: float, eps: float) -> tuple[np.ndarray, ...]:
    """A_h, B_h, B_u and C_h of the three-lag model, with the last entry of B_u wrong by eps."""
    b_u = np.polymul([1.0, -0.9], [1.0, -mu]) + np.array([0.0, 0.0, eps])
    b_h, c_h = lag_model(mu).reshape(3, 1), np.array([[1.0, 0.0, 0.0]])
    return np.diag([1.0, 1.0], 1), b_h, b_u.reshape(3, 1), c_h


def imagined_error(mu: float, eps: float, steps: int) -> float:
    """Root mean square error of the last of `steps` imagined outputs for white inputs.

    Plant and model start at rest and everything is linear, so the squared errors that follow unit
    impulses at the different times add up.
    """
    shift, b_h, b_u, c_h = lag_matrices(mu, eps)
    driven, total = 6, 0.0
    for impulse in range(driven + steps):
        x, h, error = np.zeros((2, 1)), np.zeros((3, 1)), 0.0
        for t in range(driven + steps):
            y, prediction, u = (C_ROT @ x)[0, 0], (c_h @ h)[0, 0], float(t == impulse)
            error = y - prediction
            h = shift @ h + b_h * (y if t < driven else prediction) + b_u * u
            x = A_ROT @ x + B_ROT * u
        total += error**2
    return sqrt(total)


def lag_loop(mu: float, eps: float) -> tuple[float, float, np.ndarray]:
    """Design on the three-lag model, run on the plant: radius on model, on plant, and gain."""
    shift, b_h, b_u, c_h = lag_matrices(mu, eps)
    own = shift + b_h @ c_h
    k = lqr_gain(own, b_u, c_h.T @ c_h)
    loop = np.block([[A_ROT, -B_ROT @ k], [b_h @ C_ROT, shift - b_u @ k]])
    return radius(own - b_u @ k), radius(loop), k


def o7_two_models_one_error() -> None:
    """Row O7: equal one-step errors, different rollouts and different loops on the plant."""
    eps = 1e-3
    for mu, name, at_16, model_radius, plant_radius, gain_norm, tol in (
        (1.3, "spare root 1.3", 678.885, 0.885760, 1.221467, 2355.15, 1e-1),
        (-1332 / 1985, "spare root -0.671", 4.7358, 0.883099, 0.883598, 1.05452, 1e-5),
    ):
        one_step = imagined_error(mu, eps, 1)
        check(f"O7 {name}: one-step error / eps", one_step / eps, 1.0, 1e-9)
        ratio = imagined_error(mu, eps, 16) / one_step
        check(f"O7 {name}: 16-step over one-step error", ratio, at_16, at_16 * 1e-5)
        on_model, on_plant, k = lag_loop(mu, eps)
        check(f"O7 {name}: radius of the loop on the model", on_model, model_radius, 1e-5)
        check(f"O7 {name}: radius of the loop on the plant", on_plant, plant_radius, 1e-5)
        check(f"O7 {name}: norm of the gain", float(np.linalg.norm(k)), gain_norm, tol)
    check("O7 spare root 1.1: radius of the loop on the plant", lag_loop(1.1, eps)[1], 0.8528, 1e-3)
    # Exact model with a stable spare root: the design equals the LQR of the plant.
    mu = -1332 / 1985
    transform = solve_sylvester(-np.diag([1.0, 1.0], 1), A_ROT, lag_model(mu)[:, None] @ C_ROT)
    difference = lag_loop(mu, 0.0)[2] @ transform - lqr_gain(A_ROT, B_ROT, C_ROT.T @ C_ROT)
    check("O7 exact model: gain times T minus LQR gain", np.abs(difference).max(), 0.0, 1e-9)
    # The same on random plants, with the poles of the loop that Proposition 24.2 predicts.
    rng, gain_gap, pole_gap = np.random.default_rng(7), 0.0, 0.0
    for _ in range(100):
        a, c, a_h, b_h, c_h, transform = random_exact_model(rng)
        b = rng.normal(size=(len(a), 1))
        k, k_h = lqr_gain(a, b, c.T @ c), lqr_gain(a_h + b_h @ c_h, transform @ b, c_h.T @ c_h)
        gain_gap = max(gain_gap, np.abs(k_h @ transform - k).max() / (1 + np.abs(k).max()))
        loop = np.block([[a, -b @ k_h], [b_h @ c, a_h - transform @ b @ k_h]])
        predicted = np.polymul(np.poly(a - b @ k), np.poly(a_h))
        pole_gap = max(pole_gap, np.abs(np.poly(loop) - predicted).max() / abs(predicted).max())
    check("O7 100 random exact models: gain times T minus LQR gain", gain_gap, 0.0, 1e-6)
    check("O7 100 random exact models: characteristic polynomial", pole_gap, 0.0, 1e-6)
    # Exact model with spare root 1.3: the input cannot move it (left eigenvector annihilates B_u).
    own = np.diag([1.0, 1.0], 1) + lag_model(1.3)[:, None] @ np.array([[1.0, 0.0, 0.0]])
    values, vectors = np.linalg.eig(own.T)
    left = vectors[:, int(np.argmax(values.real))].real
    left /= left[2]
    b_u = np.polymul([1.0, -0.9], [1.0, -1.3])
    check("O7 exact model: input acting on the spare mode 1.3", float(left @ b_u), 0.0, 1e-12)
    # The design with the wrong entry: input per unit of that mode, left eigenvector (1.69, 1.3, 1).
    values, vectors = np.linalg.eig(own)
    right = vectors[:, int(np.argmax(values.real))].real
    per_unit = float((lag_loop(1.3, eps)[2] @ right)[0] / (left @ right))
    check("O7 spare root 1.3: input per unit of the spare mode", per_unit, 998.722, 1e-2)


def o8_hidden_mode() -> None:
    """Row O8: when the plant has a mode the sensor does not see, imagination does not have it."""
    a, c = np.diag([0.5, 0.9]), np.array([[1.0, 0.0]])
    _, omega, gain = steady_predictor(a, c, np.eye(2), np.eye(1))
    observer = a - gain @ c
    kept = observer[0, 0]
    check("O8 one-state recurrence, A_h", kept, 0.234436, 1e-6)
    check("O8 one-state recurrence, B_h C_h", gain[0, 0], 0.265564, 1e-6)
    gap = max(
        abs((c @ np.linalg.matrix_power(observer, i) @ gain)[0, 0] - kept**i * gain[0, 0])
        for i in range(30)
    )
    check("O8 its impulse response minus that of the predictor", gap, 0.0, 1e-14)
    free = poles_of_sequence(imagined_outputs(observer[:1, :1], gain[:1], np.eye(1), 12), 1)
    check("O8 pole of its imagined outputs", free[0].real, 0.5, 1e-10)
    check("O8 smallest one-step loss", omega[0, 0], 2.132782, 1e-6)


def o9_missing_measurements() -> None:
    """Row O9: P1 with a = 1 and unit noise when half of the measurements are missing."""

    def limit(gain: float) -> float:
        variance = 1.0
        for _ in range(4000):
            variance = 0.5 * ((1 - gain) ** 2 * variance + gain**2) + 0.5 * variance + 1.0
        return variance

    grid = np.linspace(0.70, 0.76, 601)
    values = [limit(g) for g in grid]
    best = int(np.argmin(values))
    check("O9 best constant gain with a gate", float(grid[best]), sqrt(3) - 1, 1e-4)
    check("O9 its mean squared error", limit(sqrt(3) - 1), 1 + sqrt(3), 1e-10)
    # The Kalman predictor: enumerate the last 20 arrival patterns.
    sigma = np.array([2.0])
    for _ in range(20):
        sigma = np.concatenate([sigma + 1.0, sigma + 1.0 - sigma**2 / (sigma + 1.0)])
    check("O9 mean covariance of the Kalman predictor", float(sigma.mean()), 2.70127, 1e-4)
    # Zeros instead of a gate: second moments of (state, error) for the same gain.
    gain, xx, xe, ee = sqrt(3) - 1, 0.0, 0.0, 0.0
    history = []
    for t in range(1, 2001):
        # e+ = (1 - L) e + L (1 - theta) x + w - L theta v,  x+ = x + w,  theta = 0 or 1.
        ee = (
            (1 - gain) ** 2 * ee
            + 2 * (1 - gain) * gain * 0.5 * xe
            + gain**2 * 0.5 * xx
            + 1.0
            + 0.5 * gain**2
        )
        xe = (1 - gain) * xe + gain * 0.5 * xx + 1.0
        xx += 1.0
        if t in (1000, 2000):
            history.append(ee)
    check("O9 without the gate: growth from t = 1000 to 2000", history[1] / history[0], 2.0, 1e-2)
    # No process noise (a = 1, W = 0): the gain is 1/(t + 2).
    sigma_t, gains = 1.0, []
    for _ in range(50):
        gains.append(sigma_t / (sigma_t + 1.0))
        sigma_t = sigma_t - sigma_t**2 / (sigma_t + 1.0)
    check("O9 gain at t = 49 when W = 0", gains[49], 1 / 51, 1e-14)
    check("O9 error covariance at t = 50 when W = 0", sigma_t, 1 / 51, 1e-14)


def duffing_step(x: np.ndarray, u: float) -> np.ndarray:
    """One Runge-Kutta step of length 0.1 of the forced Duffing oscillator."""

    def field(z: np.ndarray) -> np.ndarray:
        return np.array([z[1], -0.5 * z[1] - z[0] * (z[0] ** 2 - 1.0) + u])

    h = 0.1
    k1 = field(x)
    k2 = field(x + h / 2 * k1)
    k3 = field(x + h / 2 * k2)
    k4 = field(x + h * k3)
    return x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def o10_duffing_plant() -> None:
    """Row O10: multipliers of the sampled Duffing plant at its equilibria."""

    def multipliers(point: np.ndarray) -> np.ndarray:
        d = 1e-6
        columns = [
            (duffing_step(point + d * e, 0.0) - duffing_step(point - d * e, 0.0)) / (2 * d)
            for e in np.eye(2)
        ]
        return np.linalg.eigvals(np.column_stack(columns))

    saddle = np.sort(multipliers(np.zeros(2)).real)
    check("O10 saddle, unstable multiplier", saddle[1], 1.0812, 1e-4)
    check("O10 saddle, stable multiplier", saddle[0], 0.8798, 1e-4)
    check(
        "O10 wells, modulus of the multipliers",
        abs(multipliers(np.array([1.0, 0.0]))[0]),
        0.9753,
        1e-4,
    )


def main() -> None:
    o1_least_squares()
    o2_three_loops_on_p1()
    o3_rotation_plant()
    o4_one_step_loss()
    o4_random_plants()
    o5_every_horizon()
    o6_noise_free_training()
    o7_two_models_one_error()
    o8_hidden_mode()
    o9_missing_measurements()
    o10_duffing_plant()
    for label, content in (
        ("O11", "four trained models, five seeds each"),
        ("O12", "the second training program"),
        ("O13", "training for 1,000 steps"),
        ("O14", "training with sensor noise"),
        ("O15", "training with another warm-up"),
        ("O16", "the third training program"),
    ):
        print(f"{label} {content}: NOT covered here, needs training in JAX")
    print("rows O1 to O10 of Week 24 reproduced")


if __name__ == "__main__":
    main()
