"""Mathematical-correctness tests for the Week-12 structural-properties companion.

These assert the chapter's claims, not merely that the code runs: the stability tests
agree with the eigenvalues, also for complex eigenvalues and on the boundary; the Lyapunov
solution is symmetric positive definite iff A is Hurwitz, with zero residual, and its
negative eigenvalues count the unstable modes; its discrete-time counterpart does the same
for Schur matrices; the Kalman rank conditions classify the controllable/observable
examples and their rank-deficient duals; the controllability
Gramian solves its Lyapunov equation, is positive definite iff controllable, and measures
input energy; controllability is transpose-dual to observability (Prop. 12.1); and the
Riccati examples show what stabilizability and detectability of (A, Q^{1/2}) buy.

Every comparison sets ``rtol=0``: numpy's default relative tolerance (1e-5) would otherwise
be looser than the absolute one that the test states.

Run::

    PYTHONPATH=. pytest experiments/python/week12/test_structural.py -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest
from scipy.linalg import expm, solve_discrete_are, solve_discrete_lyapunov
from scipy.optimize import minimize_scalar

sys.path.insert(0, str(Path(__file__).resolve().parent))
import control  # noqa: E402  # cross-check library (core dependency)
from structural import (  # noqa: E402
    controllability_gramian,
    controllability_matrix,
    damped_oscillator,
    is_controllable,
    is_hurwitz,
    is_observable,
    is_positive_definite,
    is_schur,
    lyapunov_solve,
    observability_matrix,
    uncontrollable_pair,
    unobservable_pair,
    unstable_system,
)

pytestmark = pytest.mark.tier1


# --- stability -------------------------------------------------------------------


def test_hurwitz_and_schur_match_eigenvalues() -> None:
    A_stable = np.array([[-1.0, 2.0], [0.0, -3.0]])  # eigenvalues -1, -3
    assert is_hurwitz(A_stable)  # both Re < 0 -> stable flow
    assert not is_schur(A_stable)  # |-3| > 1 -> unstable map
    A_schur = np.array([[0.5, 0.1], [0.0, -0.3]])  # |eig| = 0.5, 0.3 < 1
    assert is_schur(A_schur)
    assert is_hurwitz(np.diag([-0.5, -0.3]))
    assert not is_hurwitz(unstable_system())  # eigenvalues 1, 2


def test_stability_tests_on_complex_and_boundary_eigenvalues() -> None:
    rotation = np.array([[0.0, -1.0], [1.0, 0.0]])  # eigenvalues +/- i, real part 0
    assert is_schur(0.9 * rotation)
    assert not is_schur(1.1 * rotation)  # |eig| = 1.1 although Re(eig) = 0
    assert not is_schur(rotation)  # on the unit circle
    assert not is_hurwitz(np.array([[0.0, 1.0], [-2.0, 0.0]]))  # undamped: on the axis


def test_boundary_mode_is_bounded_only_if_not_defective() -> None:
    double_integrator = np.array([[1.0, 1.0], [0.0, 1.0]])  # eigenvalue 1 twice, one eigenvector
    rotation = np.array([[0.0, -1.0], [1.0, 0.0]])  # eigenvalues +/- i, two eigenvectors
    assert np.linalg.matrix_rank(double_integrator - np.eye(2)) == 1
    for k in (10, 100, 1000):
        growth = np.linalg.norm(np.linalg.matrix_power(double_integrator, k), 2)
        # The largest singular value of [[1, k], [0, 1]].
        assert np.isclose(growth, (k + np.sqrt(k**2 + 4.0)) / 2.0, rtol=0, atol=1e-9)
        assert k < growth < 1.01 * k
        assert np.isclose(
            np.linalg.norm(np.linalg.matrix_power(rotation, k), 2), 1.0, rtol=0, atol=1e-12
        )


def test_lyapunov_certifies_hurwitz() -> None:
    A, _, _ = damped_oscillator()
    Q = np.eye(2)
    P = lyapunov_solve(A, Q)
    assert np.allclose(P, P.T, rtol=0, atol=1e-12)  # symmetric
    assert is_positive_definite(P)  # Hurwitz -> P > 0
    assert np.allclose(A.T @ P + P @ A, -Q, rtol=0, atol=1e-10)  # residual zero


def test_lyapunov_fails_for_unstable() -> None:
    A = unstable_system()  # eigenvalues 1, 2 (no zero-sum pair, so P is unique)
    P = lyapunov_solve(A, np.eye(2))
    assert np.allclose(A.T @ P + P @ A, -np.eye(2), rtol=0, atol=1e-10)  # still solves it
    assert np.allclose(P, np.diag([-0.5, -0.25]), rtol=0, atol=1e-12)  # negative definite
    assert not is_positive_definite(P)  # so A is not Hurwitz
    # Mixing a stable and an unstable mode is what makes P indefinite.
    P_mixed = lyapunov_solve(np.diag([1.0, -3.0]), np.eye(2))
    assert np.allclose(P_mixed, np.diag([-0.5, 1.0 / 6.0]), rtol=0, atol=1e-12)
    assert not is_positive_definite(P_mixed)


@pytest.mark.filterwarnings('ignore:Input "a" has an eigenvalue pair:RuntimeWarning')
def test_lyapunov_solver_rejects_a_zero_sum_eigenvalue_pair() -> None:
    # Undamped oscillator (+/- i sqrt(2)) and diag(1, -1): no unique solution. For the first,
    # SciPy alone returns entries near 1e15 that miss the equation by more than 1.
    undamped, mixed = np.array([[0.0, 1.0], [-2.0, 0.0]]), np.diag([1.0, -1.0])
    # Two defective matrices whose computed eigenvalues hide the pair: 0 three times (computed
    # near 7e-6) and +/- i twice (off by about 2e-8). No P solves the equation, and the residual
    # shows it. SciPy does not even warn for the second.
    nilpotent = np.array([[1.0, 1.0, 3.0], [5.0, 2.0, 6.0], [-2.0, -1.0, -3.0]])
    double_pair = np.array([[0.0, 1, 1, 0], [-1, 1, 0, 1], [0, 1, 0, 1], [1, -1, -1, -1]])
    assert not np.any(np.linalg.matrix_power(nilpotent, 3))
    assert not np.any(np.linalg.matrix_power(double_pair @ double_pair + np.eye(4), 2))
    for A in (undamped, mixed, nilpotent, double_pair):
        with pytest.raises(ValueError):
            lyapunov_solve(A, np.eye(len(A)))


def test_lyapunov_solver_accepts_a_stiff_plant() -> None:
    # Eigenvalues -1 and -1e13: the sum -2 is small next to 1e13, but it is not zero.
    P = lyapunov_solve(np.diag([-1.0, -1e13]), np.eye(2))
    assert np.allclose(P * [1.0, 1e13], 0.5 * np.eye(2), rtol=0, atol=1e-12)


def test_lyapunov_solution_is_positive_definite_iff_hurwitz() -> None:
    # Theorem 12.2 in both directions on random matrices. More precisely, the number of
    # negative eigenvalues of P is the number of unstable modes of A.
    rng = np.random.default_rng(12)
    verdicts = []
    for _ in range(60):
        A = rng.normal(size=(3, 3)) - rng.uniform(0.0, 3.0) * np.eye(3)
        eigenvalues = np.linalg.eigvals(A)
        if np.min(np.abs(eigenvalues[:, None] + eigenvalues[None, :])) < 1e-2:
            continue  # two eigenvalues sum to nearly zero: P is not unique in the limit
        P = lyapunov_solve(A, np.eye(3))
        assert np.sum(np.linalg.eigvalsh(P) < 0) == np.sum(eigenvalues.real > 0)
        assert is_positive_definite(P) == is_hurwitz(A)
        verdicts.append(is_hurwitz(A))
    assert min(np.sum(verdicts), len(verdicts) - np.sum(verdicts)) >= 10  # both kinds occur


def test_discrete_lyapunov_solution_is_positive_definite_iff_schur() -> None:
    # A'PA - P = -Q on random matrices: P > 0 exactly when A is Schur, and then P is the sum
    # of (A')^k Q A^k.
    rng = np.random.default_rng(7)
    verdicts = []
    for _ in range(60):
        A = rng.uniform(0.2, 1.0) * rng.normal(size=(3, 3))
        eigenvalues = np.linalg.eigvals(A)
        if np.min(np.abs(eigenvalues[:, None] * eigenvalues[None, :] - 1.0)) < 1e-2:
            continue  # the product of two eigenvalues is nearly one: P is not unique
        P = solve_discrete_lyapunov(A.T, np.eye(3))
        assert np.allclose(A.T @ P @ A - P, -np.eye(3), rtol=0, atol=1e-9 * np.linalg.norm(P))
        assert is_positive_definite(P) == is_schur(A)
        if is_schur(A):
            power, total = np.eye(3), np.zeros((3, 3))
            for _ in range(4000):
                total += power.T @ power
                power = power @ A
                if np.linalg.norm(power) < 1e-12:
                    break
            assert np.allclose(total, P, rtol=0, atol=1e-9 * np.linalg.norm(P))
        verdicts.append(is_schur(A))
    assert min(np.sum(verdicts), len(verdicts) - np.sum(verdicts)) >= 10  # both kinds occur


def test_policy_evaluation_on_quadratics_has_spectral_radius_rho_squared() -> None:
    # For a fixed gain, V(x) = x'Px is updated by P -> Q + A_cl' P A_cl. Its linear part has
    # spectral radius rho(A_cl)^2, so it contracts in some norm exactly when A_cl is Schur,
    # although one step can enlarge P (no sup-norm contraction as in Chapter 1).
    A_cl = np.array([[0.5, 5.0], [0.0, 0.5]])
    lifted = np.kron(A_cl.T, A_cl.T)  # vec(A_cl' P A_cl) = lifted vec(P)
    assert np.isclose(np.max(np.abs(np.linalg.eigvals(lifted))), 0.5**2, rtol=0, atol=1e-6)
    assert is_schur(A_cl) and is_schur(lifted)
    assert np.linalg.norm(A_cl.T @ np.eye(2) @ A_cl, 2) > 25.0  # one step grows the identity
    P = np.zeros((2, 2))
    for _ in range(100):
        P = np.eye(2) + A_cl.T @ P @ A_cl
    fixed_point = np.linalg.solve(np.eye(4) - lifted, np.eye(2).reshape(-1)).reshape(2, 2)
    assert np.allclose(P, fixed_point, rtol=0, atol=1e-9)
    assert not is_schur(np.kron((3.0 * A_cl).T, (3.0 * A_cl).T))  # rho 1.5: diverges


# --- controllability / observability --------------------------------------------


def test_controllability_rank_conditions() -> None:
    A, B, _ = damped_oscillator()
    assert is_controllable(A, B)
    assert np.linalg.matrix_rank(controllability_matrix(A, B)) == 2
    A_u, B_u = uncontrollable_pair()
    assert not is_controllable(A_u, B_u)
    assert np.linalg.matrix_rank(controllability_matrix(A_u, B_u)) == 1


def test_observability_rank_conditions() -> None:
    A, _, C = damped_oscillator()
    assert is_observable(A, C)
    assert np.linalg.matrix_rank(observability_matrix(A, C)) == 2
    A_o, C_o = unobservable_pair()
    assert not is_observable(A_o, C_o)
    assert np.linalg.matrix_rank(observability_matrix(A_o, C_o)) == 1


def test_hidden_mode_of_chapter_11_is_uncontrollable() -> None:
    # Two-state realization of 1/(s+1): observable but not controllable, hence not minimal.
    A, B, C = np.diag([-1.0, 2.0]), np.array([[1.0], [0.0]]), np.array([[1.0, 1.0]])
    assert is_observable(A, C)
    assert not is_controllable(A, B)


def test_duality_observability_is_dual_controllability() -> None:
    rng = np.random.default_rng(0)
    A = rng.normal(size=(3, 3))
    B = rng.normal(size=(3, 2))
    # Prop 12.1: O(A^T, B^T) = C(A, B)^T exactly.
    dual = observability_matrix(A.T, B.T)
    assert np.allclose(dual, controllability_matrix(A, B).T, rtol=0, atol=1e-12)
    # And the structural verdicts coincide.
    assert is_controllable(A, B) == is_observable(A.T, B.T)


def test_position_history_resolves_the_velocity() -> None:
    # One position reading does not fix the state, so the problem is already a POMDP. The
    # system is observable, so the history resolves it: readings 0.5 time units apart.
    A, _, C = damped_oscillator()
    A_d = expm(A * 0.5)
    x, z = np.array([1.0, 2.0]), np.array([1.0, -2.0])
    assert (C @ x)[0] == (C @ z)[0] == 1.0
    assert np.isclose((C @ A_d @ x)[0], 1.608, rtol=0, atol=5e-4)
    assert np.isclose((C @ A_d @ z)[0], -0.057, rtol=0, atol=5e-4)
    readings = np.array([(C @ x)[0], (C @ A_d @ x)[0]])
    recovered = np.linalg.solve(observability_matrix(A_d, C), readings)
    assert np.allclose(recovered, x, rtol=0, atol=1e-12)


def test_sampling_at_half_the_period_destroys_both_properties() -> None:
    # The damped oscillation has period 2 pi / 1.4. Sampled every half period, the state
    # matrix is a multiple of the identity, so (A_d, B_d) and (A_d, C) both have rank 1.
    A, B, C = damped_oscillator()
    dt = np.pi / 1.4
    assert np.isclose(dt, 2.244, rtol=0, atol=5e-4)
    A_d = expm(A * dt)
    B_d = np.linalg.solve(A, (A_d - np.eye(2)) @ B)
    assert np.allclose(A_d, -np.exp(-0.2 * dt) * np.eye(2), rtol=0, atol=1e-12)
    assert np.isclose(A_d[0, 0], -0.638, rtol=0, atol=5e-4)
    # The tolerance is explicit because the default can fail here. Rounding leaves a smallest
    # singular value near 1e-15 instead of 0, and numpy's default tolerance is about 5e-16, so
    # `is_controllable` and `is_observable` can return True. That verdict depends on rounding
    # and is not pinned.
    assert np.linalg.matrix_rank(controllability_matrix(A_d, B_d), tol=1e-9) == 1
    assert np.linalg.matrix_rank(observability_matrix(A_d, C), tol=1e-9) == 1
    assert is_controllable(A, B) and is_observable(A, C)  # the continuous plant has both
    # At the rounded step 2.244 both ranks are 2, but the singular values reveal the problem.
    A_r = expm(A * 2.244)
    B_r = np.linalg.solve(A, (A_r - np.eye(2)) @ B)
    for matrix in (controllability_matrix(A_r, B_r), observability_matrix(A_r, C)):
        assert np.linalg.matrix_rank(matrix) == 2
        largest, smallest = np.linalg.svd(matrix, compute_uv=False)
        assert 1e-6 < smallest / largest < 1e-5


# --- Gramian ---------------------------------------------------------------------


def test_gramian_solves_lyapunov_and_tracks_controllability() -> None:
    A, B, _ = damped_oscillator()
    W_c = controllability_gramian(A, B)
    assert np.allclose(A @ W_c + W_c @ A.T, -B @ B.T, rtol=0, atol=1e-10)
    assert is_positive_definite(W_c)  # controllable Hurwitz -> W_c > 0
    A_u, B_u = uncontrollable_pair()  # stable but uncontrollable
    W_u = controllability_gramian(A_u, B_u)
    assert np.allclose(A_u @ W_u + W_u @ A_u.T, -B_u @ B_u.T, rtol=0, atol=1e-10)
    assert not is_positive_definite(W_u)  # singular Gramian -> not controllable


def test_gramian_is_positive_definite_iff_controllable() -> None:
    rng = np.random.default_rng(3)
    for _ in range(20):
        # A stable block-triangular A whose third state the input reaches only through b3.
        A = np.triu(rng.normal(size=(3, 3)), 1) - np.diag(rng.uniform(0.5, 2.0, size=3))
        b = rng.uniform(0.5, 1.5, size=3)
        T = np.linalg.qr(rng.normal(size=(3, 3)))[0]  # hide the structure
        for b3, controllable in ((b[2], True), (0.0, False)):
            A_t, B_t = T @ A @ T.T, T @ np.array([[b[0]], [b[1]], [b3]])
            assert is_controllable(A_t, B_t) == controllable
            assert is_positive_definite(controllability_gramian(A_t, B_t)) == controllable


def test_gramian_verdict_and_energy_under_input_scaling() -> None:
    # W_c(A, eps B) = eps^2 W_c(A, B) and W_c(A, B) = diag(0.625, 1.25) for the oscillator:
    # lambda_min depends on the unit of the input, the verdict must not.
    A, B, _ = damped_oscillator()
    for eps in (1.0, 1e-3, 1e-5, 1e-6):
        W_c = controllability_gramian(A, eps * B)
        assert np.allclose(W_c / eps**2, np.diag([0.625, 1.25]), rtol=0, atol=1e-9)
        assert is_controllable(A, eps * B)
        assert is_positive_definite(W_c)
    # 1 / lambda_min = 1.6 is the energy of the cheapest input that brings the origin to the
    # unit state (1, 0). Check it with minimum-norm inputs held constant over steps of 0.02.
    dt, steps = 0.02, 2000
    A_d = expm(A * dt)
    reach = np.linalg.solve(A, (A_d - np.eye(2)) @ B)
    gram = np.zeros((2, 2))
    for _ in range(steps):
        gram += reach @ reach.T
        reach = A_d @ reach
    energy = dt * np.linalg.inv(gram)  # x' energy x = min sum |u_k|^2 dt over inputs to x
    assert np.isclose(energy[0, 0], 1.0 / 0.625, rtol=0, atol=1e-3)
    assert np.isclose(np.max(np.linalg.eigvalsh(energy)), 1.0 / 0.625, rtol=0, atol=1e-3)


def test_gramian_rejects_unstable_system() -> None:
    with pytest.raises(ValueError):
        controllability_gramian(unstable_system(), np.array([[1.0], [1.0]]))


def test_numerical_rank_depends_on_tolerance_convention() -> None:
    # Exercise 6: (A, eps*B) is controllable for every eps > 0. numpy's DEFAULT rank
    # tolerance is relative (sigma_max * max(m,n) * eps_machine), hence scale-invariant,
    # so it reports full rank at every eps; a FIXED absolute tolerance reads the
    # down-scaled controllability matrix as rank-deficient (2, then 1, then 0).
    A = np.array([[0.0, 1.0], [-2.0, -0.4]])
    absolute = []
    for eps in (1.0, 1e-3, 1e-6, 1e-9, 1e-12):
        ctrb = controllability_matrix(A, np.array([[0.0], [eps]]))
        assert np.linalg.matrix_rank(ctrb) == 2  # relative default: scale-invariant
        absolute.append(int(np.linalg.matrix_rank(ctrb, tol=1e-9)))
    assert absolute == [2, 2, 2, 1, 0]


def test_default_rank_misjudges_a_controllable_pair_of_order_12() -> None:
    # diag(-1, ..., -n) with a column of ones is controllable for every n: the eigenvalues are
    # distinct and the input reaches each mode. The columns A^k B become nearly parallel.
    for n, reported in ((11, 11), (12, 11)):
        A, B = -np.diag(np.arange(1.0, n + 1.0)), np.ones((n, 1))
        assert np.linalg.matrix_rank(controllability_matrix(A, B)) == reported
        # Eigenvalue-by-eigenvalue (Popov-Belevitch-Hautus) test: rank [A - lam I, B] = n.
        smallest = min(
            np.linalg.svd(np.hstack([A - lam * np.eye(n), B]), compute_uv=False)[-1]
            for lam in np.diag(A)
        )
        assert smallest > 0.4


# --- what stabilizability and detectability buy ----------------------------------


def _value_iteration(
    A: np.ndarray, B: np.ndarray, Q: np.ndarray, R: np.ndarray, sweeps: int = 100
) -> tuple[np.ndarray, np.ndarray]:
    """Riccati recursion from ``P = 0``: the limit is the optimal cost ``x'Px``."""
    P = np.zeros_like(A)
    K = np.zeros((B.shape[1], A.shape[0]))
    for _ in range(sweeps):
        K = np.linalg.solve(R + B.T @ P @ B, B.T @ P @ A)
        P = Q + A.T @ P @ (A - B @ K)
    return P, K


def test_cost_must_see_the_unstable_mode() -> None:
    one = np.eye(1)
    # x+ = 2x + u, observed exactly, cost u^2 only: the optimal policy does nothing.
    A = 2.0 * one
    assert is_observable(A, one)  # (A, C) with C = 1
    assert not is_observable(A, 0.0 * one)  # (A, Q^{1/2}) with Q = 0
    P, K = _value_iteration(A, one, 0.0 * one, one)
    assert P[0, 0] == K[0, 0] == 0.0
    assert not is_schur(A - one @ K)
    # The Riccati equation p = 4p - 4p^2 / (1 + p) has the solutions 0 and 3.
    for p in (0.0, 3.0):
        assert np.isclose(4.0 * p - 4.0 * p**2 / (1.0 + p), p, rtol=0, atol=1e-12)
    assert np.isclose(solve_discrete_are(A, one, 0.0 * one, one)[0, 0], 3.0, rtol=0, atol=1e-9)
    assert is_schur(A - one * 2.0 * 3.0 / (1.0 + 3.0))  # closed loop 1/2
    # With q = 1 the mode is seen: one nonnegative solution, 2 + sqrt(5), and it stabilizes.
    P, K = _value_iteration(A, one, one, one)
    assert np.isclose(P[0, 0], 2.0 + np.sqrt(5.0), rtol=0, atol=1e-12)
    assert is_schur(A - one @ K)


def test_observable_output_does_not_replace_a_detectable_cost() -> None:
    # (A, B) is controllable and (A, C) observable, but Q does not see the mode 1.1.
    A, B = np.diag([1.1, 0.5]), np.array([[1.0], [1.0]])
    C, Q = np.array([[1.0, 1.0]]), np.diag([0.0, 1.0])
    assert is_controllable(A, B) and is_observable(A, C)
    assert not is_observable(A, Q)  # Q^{1/2} = Q here
    P, K = _value_iteration(A, B, Q, np.eye(1))
    assert np.allclose(P, np.diag([0.0, 1.13278]), rtol=0, atol=1e-5)
    closed_loop = np.sort(np.linalg.eigvals(A - B @ K).real)
    assert np.allclose(closed_loop, [0.23444, 1.1], rtol=0, atol=1e-5)  # still unstable


def test_one_gain_for_two_plants_chapter_10_exercise_3() -> None:
    # Domain randomization in one dimension: x+ = 2x + b u with b = 1 - d or 1 + d equally
    # likely, u = -k x, stage cost x^2 + u^2 from x_0 = 1.
    def stable(k: float, b: float) -> bool:
        return is_schur(np.array([[2.0 - b * k]]))

    def average_cost(k: float, d: float) -> float:
        cost = 0.0
        for b in (1.0 - d, 1.0 + d):
            if not stable(k, b):
                return np.inf
            cost += 0.5 * (1.0 + k**2) / (1.0 - (2.0 - b * k) ** 2)
        return cost

    # The gain that is optimal for b = 1 is the golden ratio.
    _, K = _value_iteration(2.0 * np.eye(1), np.eye(1), np.eye(1), np.eye(1))
    nominal = float(K[0, 0])
    assert np.isclose(nominal, (1.0 + np.sqrt(5.0)) / 2.0, rtol=0, atol=1e-12)  # 1.618
    # It stabilizes both plants only for d < 1 - 1/nominal = 0.382.
    limit = 1.0 - 1.0 / nominal
    assert np.isclose(limit, 0.382, rtol=0, atol=5e-4)
    assert stable(nominal, 1.0 - 0.99 * limit) and stable(nominal, 1.0 + 0.99 * limit)
    assert not stable(nominal, 1.0 - 1.01 * limit)
    # Tuning the gain for the average cost saves 0.2% at d = 0.1 and 23% at d = 0.3.
    for d, saving, digits in ((0.1, 0.002, 3), (0.3, 0.23, 2)):
        window = (1.0 / (1.0 - d), 3.0 / (1.0 + d))  # gains that stabilize both plants
        best = minimize_scalar(
            average_cost, bounds=window, args=(d,), method="bounded", options={"xatol": 1e-9}
        )
        assert round(1.0 - best.fun / average_cost(nominal, d), digits) == saving
    # Some linear gain stabilizes both plants for every d < 1/2, and none does from 1/2 on.
    gains = np.linspace(0.0, 10.0, 4001)
    for d in (0.4, 0.49):
        k = 0.5 * (1.0 / (1.0 - d) + 3.0 / (1.0 + d))
        assert stable(k, 1.0 - d) and stable(k, 1.0 + d)
    for d in (0.5, 0.6):
        assert np.all(np.maximum(abs(2.0 - (1.0 - d) * gains), abs(2.0 - (1.0 + d) * gains)) >= 1)


def test_nonlinear_memoryless_policy_is_not_bound_by_the_linear_limit() -> None:
    # Chapter 10, Exercise 3 at d = 0.6, where no linear gain stabilizes both plants. This
    # policy also sees only the current state, but its gain depends on |x|: inside bands that
    # repeat in log|x| it is the gain that zeroes the weak plant, elsewhere the strong one.
    # The wrong gain multiplies x by 1.5 (weak plant) or by -6 (strong plant), and the bands
    # are placed so that the next steps meet the right gain.
    weak, strong = 0.4, 1.6

    def gain(x: float) -> float:
        in_band = np.log(abs(x)) / np.log(1.5) % 2.75 < 1.0
        return 2.0 / weak if in_band else 2.0 / strong

    for b in (weak, strong):
        for x0 in np.geomspace(1e-3, 1e3, 201):
            x = x0
            for _ in range(3):  # without noise, three steps are enough from every x0
                if x != 0.0:
                    x = 2.0 * x - b * gain(x) * x
            assert abs(x) < 1e-12 * x0


# --- cross-library ---------------------------------------------------------------


def test_cross_check_against_python_control() -> None:
    A, B, C = damped_oscillator()
    assert np.allclose(controllability_matrix(A, B), control.ctrb(A, B), rtol=0, atol=1e-12)
    assert np.allclose(observability_matrix(A, C), control.obsv(A, C), rtol=0, atol=1e-12)
    A_u, B_u = uncontrollable_pair()
    lib_controllable = np.linalg.matrix_rank(control.ctrb(A_u, B_u)) == 2
    assert lib_controllable == is_controllable(A_u, B_u)  # both say "uncontrollable"
