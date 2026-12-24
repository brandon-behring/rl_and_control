"""Mathematical-correctness tests for the Week-13 LQR/LQG companion.

These assert the chapter's claims, not merely that the code runs: the algebraic Riccati
equations are solved (zero residual) and the gains match python-control; the finite-horizon
policy attains the Riccati cost, which is the minimum over all input sequences; the recursion
increases from zero to the infinite-horizon ARE solution; the simulated optimal closed-loop
cost equals the value function x0^T P x0; the optimal closed loop is Schur/Hurwitz; and the
margins of Proposition 13.1 -- (1/2, inf) for full-state LQR in continuous time, a bounded
plant-dependent interval in discrete time, and no guarantee for the LQG output-feedback loop.

Run::

    PYTHONPATH=. pytest experiments/python/week13/test_lqr.py -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest
from scipy.linalg import solve_discrete_lyapunov

sys.path.insert(0, str(Path(__file__).resolve().parent))
import control  # noqa: E402  # cross-check library (core dependency)
from lqr import (  # noqa: E402
    care_gain,
    closed_loop_cost,
    dare_gain,
    discrete_lqr_margins,
    doyle_gains,
    doyle_plant,
    lqg_closed_loop,
    lqg_gain_interval,
    riccati_recursion,
    spectral_abscissa,
    spectral_radius,
)

pytestmark = pytest.mark.tier1

# discrete double integrator (controllable; Q = I detectable -> DARE well-posed)
A_D = np.array([[1.0, 1.0], [0.0, 1.0]])
B_D = np.array([[0.5], [1.0]])
Q_D = np.eye(2)
R_D = np.array([[1.0]])

# continuous double integrator for the CARE checks
A_C = np.array([[0.0, 1.0], [0.0, 0.0]])
B_C = np.array([[0.0], [1.0]])


def test_dare_residual_zero() -> None:
    P, K = dare_gain(A_D, B_D, Q_D, R_D)
    rhs = (
        Q_D
        + A_D.T @ P @ A_D
        - A_D.T @ P @ B_D @ np.linalg.solve(R_D + B_D.T @ P @ B_D, B_D.T @ P @ A_D)
    )
    assert np.allclose(P, rhs, atol=1e-9)  # P solves the DARE (Theorem 13.2)
    assert np.allclose(P, P.T)
    assert np.allclose(K, np.linalg.solve(R_D + B_D.T @ P @ B_D, B_D.T @ P @ A_D))


def test_care_residual_zero() -> None:
    P, K = care_gain(A_C, B_C, np.eye(2), R_D)
    residual = A_C.T @ P + P @ A_C - P @ B_C @ np.linalg.solve(R_D, B_C.T @ P) + np.eye(2)
    assert np.allclose(residual, 0.0, atol=1e-9)
    assert np.allclose(K, np.linalg.solve(R_D, B_C.T @ P))  # K = R^{-1} B^T P


def test_finite_horizon_policy_attains_the_minimum_cost() -> None:
    # Theorem 13.1 at finite N with a terminal weight QN != Q: the policy u_k = -K_k x_k costs
    # x0^T P_0 x0, and no input sequence costs less (dense least squares, independent of Riccati).
    N, QN = 4, np.array([[7.0, 1.0], [1.0, 3.0]])
    P_list, K_list = riccati_recursion(A_D, B_D, Q_D, R_D, QN, N)
    half = np.linalg.cholesky(QN).T

    def residual(x0: np.ndarray, inputs: np.ndarray) -> np.ndarray:
        """Stacked vector whose squared norm is the cost of ``inputs`` (here Q = I, R = 1)."""
        x, parts = x0, []
        for u in inputs:
            parts += [x, [u]]
            x = A_D @ x + B_D[:, 0] * u
        return np.concatenate([*parts, half @ x])

    for x0 in ([1.0, 0.0], [1.0, -1.0], [-2.0, 3.0]):
        start = np.asarray(x0)
        x, inputs = start, []
        for k in range(N):
            inputs.append((-K_list[k] @ x).item())
            x = A_D @ x + B_D[:, 0] * inputs[-1]
        rolled_out = float(np.sum(residual(start, np.array(inputs)) ** 2))
        free = residual(start, np.zeros(N))
        jac = np.column_stack([residual(start, e) - free for e in np.eye(N)])
        best = np.linalg.lstsq(jac, -free, rcond=None)[0]
        minimum = float(np.sum(residual(start, best) ** 2))
        value = float(start @ P_list[0] @ start)
        assert rolled_out == pytest.approx(value, rel=1e-12, abs=0.0)
        assert minimum == pytest.approx(value, rel=1e-12, abs=0.0)


def test_riccati_iterates_increase_to_the_dare_solution() -> None:
    # The proof of Theorem 13.2: from P = 0 the iterates increase and stay below the cost of
    # any stabilizing feedback; a large terminal weight leads to the same limit.
    P_inf, K = dare_gain(A_D, B_D, Q_D, R_D)
    P_list, _ = riccati_recursion(A_D, B_D, Q_D, R_D, np.zeros((2, 2)), 40)
    for longer, shorter in zip(P_list[:-1], P_list[1:], strict=True):
        assert np.min(np.linalg.eigvalsh(longer - shorter)) > -1e-12
    K_other = 1.5 * K  # stabilizing but not optimal
    A_other = A_D - B_D @ K_other
    assert spectral_radius(A_other) < 1.0
    bound = solve_discrete_lyapunov(A_other.T, Q_D + K_other.T @ R_D @ K_other)
    for P in P_list:
        assert np.min(np.linalg.eigvalsh(bound - P)) > -1e-12
    assert np.allclose(P_list[0], P_inf, atol=1e-12)
    from_above = riccati_recursion(A_D, B_D, Q_D, R_D, 1e3 * np.eye(2), 40)[0][0]
    assert np.allclose(from_above, P_inf, atol=1e-12)


def test_riccati_map_is_not_a_contraction() -> None:
    # Near P = 0 the map acts as D -> A^T D A, which fixes E = diag(0, 1). The images of 0 and
    # eps E differ by eps E / (1 + eps), so in every norm the contraction factor tends to 1.
    E = np.diag([0.0, 1.0])
    assert np.array_equal(A_D.T @ E @ A_D, E)

    def riccati_map(P: np.ndarray) -> np.ndarray:
        return riccati_recursion(A_D, B_D, Q_D, R_D, P, 1)[0][0]

    for eps in (1.0, 1e-1, 1e-2, 1e-3):
        image = riccati_map(eps * E) - riccati_map(np.zeros((2, 2)))
        assert np.allclose(image, eps / (1.0 + eps) * E, atol=1e-12)


def test_detectability_selects_the_stabilizing_solution() -> None:
    # x+ = 2x + u with q = 0 is not detectable: p = 0 and p = 3 both solve the DARE, the first
    # leaves the pole at 2, and value iteration from zero stays there.
    a, b, q, r = np.array([[2.0]]), np.array([[1.0]]), np.array([[0.0]]), np.array([[1.0]])
    for p, pole in ((0.0, 2.0), (3.0, 0.5)):
        P_list, K_list = riccati_recursion(a, b, q, r, np.array([[p]]), 1)
        assert P_list[0].item() == pytest.approx(p, abs=1e-12)
        assert (a - b @ K_list[0]).item() == pytest.approx(pole, abs=1e-12)
    assert riccati_recursion(a, b, q, r, q, 50)[0][0].item() == 0.0


def test_finite_horizon_converges_to_are() -> None:
    P_inf, K_inf = dare_gain(A_D, B_D, Q_D, R_D)
    P_list, K_list = riccati_recursion(A_D, B_D, Q_D, R_D, Q_D, 100)
    assert np.allclose(P_list[0], P_inf, atol=1e-8)  # backward recursion -> ARE
    assert np.allclose(K_list[0], K_inf, atol=1e-8)  # converges to the stationary gain


def test_optimal_cost_equals_value_function() -> None:
    P, K = dare_gain(A_D, B_D, Q_D, R_D)
    for x0 in ([1.0, 0.0], [1.0, -1.0], [-2.0, 3.0]):
        sim = closed_loop_cost(A_D, B_D, Q_D, R_D, K, x0, steps=600)
        val = float(np.asarray(x0) @ P @ np.asarray(x0))
        assert np.isclose(sim, val, rtol=1e-6)  # optimal cost = x0^T P x0


def test_cost_to_go_falls_by_the_stage_cost() -> None:
    # Exercise 3: x^T P x drops by exactly the stage cost along the optimal closed loop.
    P, K = dare_gain(A_D, B_D, Q_D, R_D)
    assert np.min(np.linalg.eigvalsh(P)) > 1.0  # Q > 0, so P > 0: a Lyapunov function
    x = np.array([-2.0, 3.0])
    for _ in range(10):
        u = -K @ x
        x_next = A_D @ x + B_D @ u
        stage = float(x @ Q_D @ x + u @ R_D @ u)
        assert float(x @ P @ x - x_next @ P @ x_next) == pytest.approx(stage, abs=1e-12)
        x = x_next
    # Detectable but not observable: the stable mode that Q does not see costs nothing.
    P_singular, _ = dare_gain(
        np.diag([0.5, 2.0]), np.array([[0.0], [1.0]]), np.diag([0.0, 1.0]), R_D
    )
    assert np.allclose(P_singular, np.diag([0.0, 2.0 + np.sqrt(5.0)]), atol=1e-9)


def test_closed_loop_is_stable() -> None:
    _, K_d = dare_gain(A_D, B_D, Q_D, R_D)
    assert spectral_radius(A_D - B_D @ K_d) < 1.0  # discrete: Schur
    _, K_c = care_gain(A_C, B_C, np.eye(2), R_D)
    assert spectral_abscissa(A_C - B_C @ K_c) < 0.0  # continuous: Hurwitz


def test_riccati_iterates_are_symmetric_psd() -> None:
    P_list, _ = riccati_recursion(A_D, B_D, Q_D, R_D, Q_D, 40)
    for P in P_list:
        assert np.allclose(P, P.T)
        assert np.min(np.linalg.eigvalsh(0.5 * (P + P.T))) > -1e-9  # PSD cost-to-go


def test_margin_identities() -> None:
    # The two identities in the proof of Prop 13.1, for complex beta on random systems.
    rng = np.random.default_rng(13)
    for _ in range(10):
        A, root = rng.normal(size=(3, 3)), rng.normal(size=(3, 3))
        Q, beta = root @ root.T, complex(*rng.normal(size=2))
        # continuous time, two inputs
        B, R = rng.normal(size=(3, 2)), np.array([[2.0, 0.5], [0.5, 1.0]])
        P, K = care_gain(A, B, Q, R)
        loop = A - beta * B @ K
        lhs = loop.conj().T @ P + P @ loop
        rhs = -Q - (2.0 * beta.real - 1.0) * K.T @ R @ K
        assert np.linalg.norm(lhs - rhs) <= 1e-9 * np.linalg.norm(rhs)
        # discrete time, one input, control weight r
        r = 0.4
        P, K = dare_gain(A, B[:, :1], Q, np.array([[r]]))
        loop = A - beta * B[:, :1] @ K
        S = r + (B[:, :1].T @ P @ B[:, :1]).item()
        lhs = loop.conj().T @ P @ loop - P
        rhs = -Q - (r * abs(beta) ** 2 - S * abs(1.0 - beta) ** 2) * K.T @ K
        assert np.linalg.norm(lhs - rhs) <= 1e-9 * np.linalg.norm(rhs)


def test_lqr_keeps_gain_margin() -> None:
    # Prop 13.1(i), continuous time: full-state LQR stays stable for every beta > 1/2 and for
    # every phase shift up to 60 degrees (Doyle plant, where beta = 1/2 is stable as well).
    A, B, _ = doyle_plant()
    K, _ = doyle_gains()
    for beta in (0.5, 1.0, 2.0, 5.0):
        assert spectral_abscissa(A - beta * B @ K) < 0.0
    for degrees in (-60.0, -30.0, 30.0, 60.0):
        assert spectral_abscissa(A - np.exp(1j * np.radians(degrees)) * B @ K) < 0.0


def test_continuous_gain_margin_at_one_half_needs_definite_q() -> None:
    # Prop 13.1(i): with Q = diag(0, 7) the optimal gain is [4, 3] and halving it leaves the
    # eigenvalues 0 and -5/2, so beta = 1/2 is excluded; with Q > 0 it is allowed.
    A, B = np.array([[0.0, 1.0], [2.0, -1.0]]), np.array([[0.0], [1.0]])
    _, K = care_gain(A, B, np.diag([0.0, 7.0]), R_D)
    assert np.allclose(K, [[4.0, 3.0]], atol=1e-9)
    assert spectral_abscissa(A - 0.5 * B @ K) == pytest.approx(0.0, abs=1e-9)
    assert spectral_abscissa(A - 0.51 * B @ K) < -1e-3
    _, K_definite = care_gain(A, B, np.diag([1.0, 7.0]), R_D)
    assert spectral_abscissa(A - 0.5 * B @ K_definite) < -1e-3


def test_discrete_lqr_margins() -> None:
    # Prop 13.1(ii) on the double integrator: guaranteed 0.697 < beta < 1.768 and 25.1 degrees,
    # against the exact margins 0 < beta < 1.945 and 39.1 degrees.
    P, K = dare_gain(A_D, B_D, Q_D, R_D)
    beta_lo, beta_hi, phase = discrete_lqr_margins(B_D, R_D, P)
    assert beta_lo == pytest.approx(0.697115149, abs=1e-9)
    assert beta_hi == pytest.approx(1.768294198, abs=1e-9)
    assert np.degrees(phase) == pytest.approx(25.0941, abs=1e-4)

    def radius(beta: complex) -> float:
        return spectral_radius(A_D - beta * B_D @ K)

    assert all(radius(beta) < 1.0 for beta in np.linspace(beta_lo, beta_hi, 25))
    assert all(radius(np.exp(1j * theta)) < 1.0 for theta in np.linspace(-phase, phase, 25))
    assert radius(1e-3) < 1.0 and radius(1.9446) < 1.0 < radius(1.9447)
    assert radius(2.0) == pytest.approx(1.0720372859950, abs=1e-12)  # no infinite gain margin
    assert radius(np.exp(1j * np.radians(39.06))) < 1.0 < radius(np.exp(1j * np.radians(39.07)))


def test_discrete_margins_use_the_control_weight() -> None:
    # Prop 13.1(ii) with R = 1/4 instead of 1: guaranteed 0.7800 < beta < 1.3927, and the loop
    # is stable up to beta = 1.6632. An alpha without R would promise stability up to 2.293.
    r = np.array([[0.25]])
    P, K = dare_gain(A_D, B_D, Q_D, r)
    beta_lo, beta_hi, _ = discrete_lqr_margins(B_D, r, P)
    assert beta_lo == pytest.approx(0.780048433, abs=1e-9)
    assert beta_hi == pytest.approx(1.392702728, abs=1e-9)
    assert spectral_radius(A_D - 1.6632 * B_D @ K) < 1.0 < spectral_radius(A_D - 1.6633 * B_D @ K)
    with pytest.raises(ValueError, match="single input"):
        discrete_lqr_margins(np.eye(2), np.eye(2), np.eye(2))


def test_discrete_gain_margin_is_bounded_at_both_ends() -> None:
    # x+ = 2x + u with q = r = 1: K is the golden ratio, and the loop is unstable both at
    # beta = 1/2 and at beta = 2, which continuous time would allow.
    a, one = np.array([[2.0]]), np.array([[1.0]])
    P, K = dare_gain(a, one, one, one)
    golden = (1.0 + np.sqrt(5.0)) / 2.0
    assert K.item() == pytest.approx(golden, abs=1e-12)
    assert spectral_radius(a - 0.5 * one @ K) == pytest.approx(1.1909830056, abs=1e-9)
    assert spectral_radius(a - 2.0 * one @ K) > 1.0
    beta_lo, beta_hi, _ = discrete_lqr_margins(one, one, P)
    assert 1.0 / golden < beta_lo < beta_hi < 3.0 / golden  # the guarantee lies inside


def test_lqg_loses_gain_margin() -> None:
    # Doyle 1978: LQG is stable at the nominal beta = 1 (separation principle) but a
    # +-10% input-gain perturbation destabilizes it -- no guaranteed margin.
    K, L = doyle_gains()
    assert spectral_abscissa(lqg_closed_loop(1.0, K, L)) < 0.0  # nominal: stable
    assert spectral_abscissa(lqg_closed_loop(0.9, K, L)) > 0.0  # -10%: unstable
    assert spectral_abscissa(lqg_closed_loop(1.1, K, L)) > 0.0  # +10%: unstable


@pytest.mark.parametrize(
    ("weight", "interval", "stable", "unstable"),
    [
        (1.0, (0.920844087, 1.055728090), (0.921, 0.93, 1.05), (0.91, 0.92, 1.056, 1.06)),
        (
            1e6,
            (0.999004986, 1.000000996),
            (0.99901, 0.9995, 1.0000009),
            (0.998, 0.999, 1.0000011, 1.0001),
        ),
    ],
)
def test_lqg_gain_interval(
    weight: float,
    interval: tuple[float, float],
    stable: tuple[float, ...],
    unstable: tuple[float, ...],
) -> None:
    # Prop 13.1(iii) and Exercise 5: the LQG loop is stable on an open interval around beta = 1
    # that shrinks to the point 1 as the weights q = sigma grow.
    K, L = doyle_gains(weight, weight)
    entry = 2.0 + np.sqrt(4.0 + weight)
    assert np.allclose(K, entry, rtol=1e-9) and np.allclose(L, entry, rtol=1e-9)
    assert lqg_gain_interval(K, L) == pytest.approx(interval, abs=1e-9)
    for beta in stable:
        assert spectral_abscissa(lqg_closed_loop(beta, K, L)) < 0.0
    for beta in unstable:
        assert spectral_abscissa(lqg_closed_loop(beta, K, L)) > 0.0


def test_lqg_characteristic_polynomial() -> None:
    # Exercise 5: with K = f [1, 1] and L = d [1, 1]^T the constant term is 1 + (1 - beta) d f.
    # Different weights keep d and f apart.
    K, L = doyle_gains(1.0, 5.0)
    f, d = K[0, 0], L[0, 0]
    for beta in (0.9, 1.0, 1.1):
        expected = [
            1.0,
            d + f - 4.0,
            (d - 2.0) * (f - 2.0) + 2.0,
            d + f - 4.0 + 2.0 * (beta - 1.0) * d * f,
            1.0 + (1.0 - beta) * d * f,
        ]
        assert np.allclose(np.poly(lqg_closed_loop(beta, K, L)), expected, atol=1e-9)


def test_gains_match_python_control() -> None:
    _, K_d = dare_gain(A_D, B_D, Q_D, R_D)
    assert np.allclose(K_d, control.dlqr(A_D, B_D, Q_D, R_D)[0], atol=1e-7)
    _, K_c = care_gain(A_C, B_C, np.eye(2), R_D)
    assert np.allclose(K_c, control.lqr(A_C, B_C, np.eye(2), R_D)[0], atol=1e-7)
