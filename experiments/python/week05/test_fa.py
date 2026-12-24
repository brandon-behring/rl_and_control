"""Mathematical-correctness tests for the Week-5 function-approximation companion.

These assert the chapter's two poles, against exact linear algebra and the Week-1 solver:

* on-policy, the averaged update is stable (``A_mu`` is positive definite), semi-gradient
  TD and LSTD come close to the *projected* fixed point, which is neither ``v_pi`` nor its
  projection (a constant step leaves TD an offset of order ``alpha``), and the error bound
  of Prop. 5.1 holds with a constant that is attained;
* off-policy, the averaged update can be unstable. On Baird's counterexample the projection
  is the identity and the step itself is unstable, and data from the behaviour policy show
  this only with the importance ratio; in the two-state example the projected Bellman
  operator expands. An expanding projected operator can also go with a stable step;
* with a nonlinear model even on-policy TD(0) can diverge.

Run::

    PYTHONPATH=. pytest experiments/python/week05/test_fa.py -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "week01"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "week03"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp  # noqa: E402
from baird import LOWER, baird_features, run_baird, update_matrix  # noqa: E402
from fa import expected_td_update, lstd, projection_matrix, semi_gradient_td  # noqa: E402
from randomwalk import random_walk_mdp, uniform_policy  # noqa: E402

pytestmark = pytest.mark.tier1

GAMMA = 0.95
NONTERMINAL = [1, 2, 3, 4, 5]


def _norm(x: np.ndarray, mu: np.ndarray) -> float:
    return float(np.sqrt(x @ (mu * x)))


def _walk_chain() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """``(P_pi, r_pi, mu)`` of the uniform walk on its non-terminal states.

    ``mu`` is the share of visits per state when episodes start uniformly: the expected
    visit counts solve ``eta = h + P_pi^T eta`` for the start distribution ``h``.
    """
    P, R, _terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    P_pi = np.einsum("sa,sap->sp", policy, P)[np.ix_(NONTERMINAL, NONTERMINAL)]
    eta = np.linalg.solve(np.eye(5) - P_pi.T, np.full(5, 1 / 5))
    return P_pi, (policy * R).sum(axis=1)[NONTERMINAL], eta / eta.sum()


def _baird_chain() -> tuple[np.ndarray, np.ndarray]:
    """``(P_pi, mu)``: every state moves to the lower state; all states updated equally often."""
    P_pi = np.zeros((7, 7))
    P_pi[:, LOWER] = 1.0
    return P_pi, np.full(7, 1 / 7)


def _mean_weights_at_episode_ends(Phi: np.ndarray, alpha: float) -> np.ndarray:
    """What the average of :func:`fa.semi_gradient_td` on the walk tends to, computed exactly.

    The update is linear in ``theta``. In the stationary regime the vectors
    ``m[s] = E[theta; s_t = s]`` therefore solve a linear system.
    """
    _P_pi, _r_pi, mu = _walk_chain()
    d = Phi.shape[1]
    system, constant = np.eye(5 * d).reshape(5, d, 5, d), np.zeros((5, d))
    exits = []
    for s in range(5):
        for s_next in (s - 1, s + 1):  # left and right, each with probability 1/2
            inside = 0 <= s_next < 5
            phi_next = Phi[s_next] if inside else np.zeros(d)
            matrix = np.eye(d) - alpha * np.outer(Phi[s], Phi[s] - GAMMA * phi_next)
            vector = alpha * float(s_next == 5) * mu[s] * Phi[s]  # reward 1 at the right end
            arrival = np.eye(5)[s_next] if inside else np.full(5, 1 / 5)  # or a new episode
            system[:, :, s] -= 0.5 * arrival[:, None, None] * matrix
            constant += 0.5 * np.outer(arrival, vector)
            if not inside:
                exits.append((s, matrix, vector))
    m = np.linalg.solve(system.reshape(5 * d, 5 * d), constant.ravel()).reshape(5, d)
    return sum(matrix @ m[s] + vector for s, matrix, vector in exits) / (mu[0] + mu[4])


def _random_onpolicy_chain(rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """A random chain with positive transition probabilities and its stationary distribution."""
    n = int(rng.integers(3, 7))
    P_pi = 0.95 * rng.dirichlet(np.full(n, 0.3), size=n) + 0.05 / n
    system = np.vstack([(P_pi.T - np.eye(n))[:-1], np.ones(n)])
    return P_pi, np.linalg.solve(system, np.r_[np.zeros(n - 1), 1.0])


# --- on-policy: learning on the random walk ----------------------------------------------


@pytest.mark.tier2
def test_onpolicy_semigrad_td_recovers_v_pi_tabular() -> None:
    # With tabular-complete (one-hot) features the projection error is zero, so the TD fixed
    # point is the exact v_pi (Prop. 5.1). The average ends close to it (64 seeds: within
    # 0.026, of which the offset of the constant step is 0.014) and the weights stay bounded.
    P, R, terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    v_exact = dp.policy_evaluation(policy, P, R, GAMMA)
    Phi = np.eye(P.shape[0])
    theta = semi_gradient_td(Phi, P, R, policy, GAMMA, terminals, 20_000, np.random.default_rng(0))
    V = Phi @ theta
    assert np.abs(V[NONTERMINAL] - v_exact[NONTERMINAL]).max() < 0.05
    assert np.linalg.norm(theta) < 100.0  # bounded -- the on-policy contrast to Baird


def test_a_constant_step_leaves_an_offset_proportional_to_alpha() -> None:
    # Exercise 4: more episodes do not remove the offset, a smaller step does. The averages
    # of 64 runs of semi_gradient_td at alpha = 0.05 have the mean error 0.0143 (standard
    # error 0.0006) at the last state, where this limit is 0.0136 off.
    P_pi, r_pi, _mu = _walk_chain()
    v_pi = np.linalg.solve(np.eye(5) - GAMMA * P_pi, r_pi)
    alphas = (0.05, 0.025, 0.0125)
    offsets = [_mean_weights_at_episode_ends(np.eye(5), alpha) - v_pi for alpha in alphas]
    assert np.abs(offsets[0]).argmax() == 4
    assert abs(offsets[0][4] - 0.01364) < 1e-5
    for larger, smaller in zip(offsets, offsets[1:], strict=False):
        assert abs(larger[4] / smaller[4] - 2.0) < 0.02


@pytest.mark.tier2
def test_lstd_approaches_v_pi_tabular() -> None:
    # With one-hot features the LSTD solution tends to v_pi as the data grow (Exercise 5).
    P, R, terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    v_exact = dp.policy_evaluation(policy, P, R, GAMMA)
    Phi = np.eye(P.shape[0])
    theta = lstd(Phi, P, R, policy, GAMMA, terminals, 5000, np.random.default_rng(0))
    assert np.abs((Phi @ theta)[NONTERMINAL] - v_exact[NONTERMINAL]).max() < 0.02


def test_tabular_lstd_gives_the_values_of_the_empirical_chain() -> None:
    # Exercise 5, finite data: one-hot LSTD is exact for the chain with the observed
    # frequencies, and not for the true chain. The counts replay lstd's own random draws.
    P, R, terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    counts, rewards = np.zeros((7, 7)), np.zeros(7)
    rng = np.random.default_rng(4)
    for _ in range(40):
        s = int(rng.choice(NONTERMINAL))
        while s not in terminals:
            a = int(rng.choice(2, p=policy[s]))
            s_next = int(rng.choice(7, p=P[s, a]))
            counts[s, s_next] += 1
            rewards[s] += R[s, a]
            s = s_next
    visits = counts[NONTERMINAL].sum(axis=1)
    assert visits.min() > 0
    P_hat = counts[np.ix_(NONTERMINAL, NONTERMINAL)] / visits[:, None]
    v_hat = np.linalg.solve(np.eye(5) - GAMMA * P_hat, rewards[NONTERMINAL] / visits)
    theta = lstd(np.eye(7), P, R, policy, GAMMA, terminals, 40, np.random.default_rng(4))
    assert np.abs(theta[NONTERMINAL] - v_hat).max() < 1e-10
    v_exact = dp.policy_evaluation(policy, P, R, GAMMA)[NONTERMINAL]
    assert np.abs(v_hat - v_exact).max() > 0.01


@pytest.mark.tier2
def test_td_and_lstd_reach_the_projected_fixed_point_with_reduced_features() -> None:
    # Genuine approximation: states {1, 2, 3} share one weight and {4, 5} another. The exact
    # solution of A_mu theta = b is far from v_pi and from the projection of v_pi, so the
    # learned values can be told apart from both (Def. 5.2).
    P, R, terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    Phi = np.zeros((7, 2))
    Phi[[1, 2, 3], 0] = 1.0
    Phi[[4, 5], 1] = 1.0
    P_pi, r_pi, mu = _walk_chain()
    v_pi = np.linalg.solve(np.eye(5) - GAMMA * P_pi, r_pi)
    A, b = expected_td_update(Phi[NONTERMINAL], P_pi, r_pi, mu, GAMMA)
    v_fixed = Phi[NONTERMINAL] @ np.linalg.solve(A, b)
    projection = projection_matrix(Phi[NONTERMINAL], mu)
    assert np.abs(projection @ (r_pi + GAMMA * P_pi @ v_fixed) - v_fixed).max() < 1e-12
    assert np.abs(v_fixed - v_pi).max() > 0.2
    assert np.abs(v_fixed - projection @ v_pi).max() > 0.07
    args = (Phi, P, R, policy, GAMMA, terminals)
    v_td = (Phi @ semi_gradient_td(*args, 20_000, np.random.default_rng(1)))[NONTERMINAL]
    v_lstd = (Phi @ lstd(*args, 5000, np.random.default_rng(2)))[NONTERMINAL]
    assert np.abs(v_td - v_fixed).max() < 0.04  # 96 seeds: at most 0.029 (offset 0.018)
    assert np.abs(v_lstd - v_fixed).max() < 0.02  # 96 seeds: at most 0.016


# --- on-policy: Proposition 5.1 ----------------------------------------------------------


def test_onpolicy_update_is_positive_definite_and_the_bound_holds() -> None:
    # x^T A_mu x >= (1 - gamma) ||Phi x||_mu^2 for the stationary mu, hence stability; and
    # the error is at most 1/sqrt(1 - gamma^2) times the projection error.
    rng = np.random.default_rng(0)
    for _ in range(100):
        P_pi, mu = _random_onpolicy_chain(rng)
        n, gamma = len(mu), float(rng.uniform(0.3, 0.99))
        Phi, r_pi = rng.standard_normal((n, 2)), rng.standard_normal(n)
        A, b = expected_td_update(Phi, P_pi, r_pi, mu, gamma)
        gram = Phi.T @ np.diag(mu) @ Phi
        assert np.linalg.eigvalsh((A + A.T) / 2 - (1 - gamma) * gram).min() > -1e-12
        assert np.linalg.eigvals(A).real.min() > 0.0
        v_pi = np.linalg.solve(np.eye(n) - gamma * P_pi, r_pi)
        error = _norm(Phi @ np.linalg.solve(A, b) - v_pi, mu)
        projection_error = _norm(projection_matrix(Phi, mu) @ v_pi - v_pi, mu)
        assert error <= projection_error / np.sqrt(1 - gamma**2) + 1e-10


def test_projection_error_bound_is_attained_on_a_six_cycle() -> None:
    # The constant 1/sqrt(1 - gamma^2) cannot be improved: a deterministic cycle of six
    # states and one cosine feature attain it (1.1547 at gamma = 1/2; 1/(1 - gamma) is 2).
    gamma, omega, k = 0.5, 2 * np.pi / 6, np.arange(6)
    P_pi, mu = np.roll(np.eye(6), 1, axis=1), np.full(6, 1 / 6)
    Phi = np.cos(omega * k)[:, None]
    v_pi = -gamma * np.sin(omega) * np.cos(omega * k)
    v_pi -= (1 - gamma * np.cos(omega)) * np.sin(omega * k)
    A, b = expected_td_update(Phi, P_pi, v_pi - gamma * P_pi @ v_pi, mu, gamma)
    error = _norm(Phi @ np.linalg.solve(A, b) - v_pi, mu)
    projection_error = _norm(projection_matrix(Phi, mu) @ v_pi - v_pi, mu)
    assert abs(error / projection_error - 1 / np.sqrt(1 - gamma**2)) < 1e-12


def test_step_i_holds_for_the_visit_distribution_of_an_episodic_task() -> None:
    # Row sums of at most 1 replace Jensen's inequality for a distribution, and
    # mu^T P_pi <= mu^T replaces stationarity, so P_pi is nonexpansive in ||.||_mu. The norm
    # exceeds 1 for a positive mu that is not on-policy.
    P_pi, _r_pi, mu = _walk_chain()
    assert np.array_equal(P_pi.sum(axis=1), [0.5, 1.0, 1.0, 1.0, 0.5])
    assert np.all(mu @ P_pi <= mu + 1e-15)
    root = np.sqrt(mu)
    assert np.linalg.norm(root[:, None] * P_pi / root, 2) < 1.0
    P_ergodic, stationary = _random_onpolicy_chain(np.random.default_rng(1))
    for weights, sign in ((stationary, 0), (np.arange(1.0, len(stationary) + 1), 1)):
        root = np.sqrt(weights / weights.sum())
        excess = np.linalg.norm(root[:, None] * P_ergodic / root, 2) - 1.0
        assert abs(excess) < 1e-12 if sign == 0 else excess > 1e-3


def test_with_a_table_the_update_is_stable_for_every_positive_mu() -> None:
    # Chapter 4's flow V' = D_mu (T V - V): with one-hot features off-policy weights
    # change the speed of learning, not its stability.
    rng = np.random.default_rng(2)
    for _ in range(100):
        P_pi, _stationary = _random_onpolicy_chain(rng)
        n = len(P_pi)
        mu = rng.dirichlet(np.full(n, 0.5)) + 1e-3
        A, _b = expected_td_update(np.eye(n), P_pi, np.zeros(n), mu / mu.sum(), 0.99)
        assert np.linalg.eigvals(A).real.min() > 0.0


# --- the deadly triad: two ways to diverge ------------------------------------------------


def test_baird_offpolicy_diverges() -> None:
    # The deadly triad: off-policy semi-gradient TD on Baird's counterexample blows up,
    # though the exact solution theta = 0 has zero error.
    thetas, norms, _A = run_baird(gamma=0.99, alpha=0.01, n_iter=1000)
    assert norms[-1] > 100.0 * norms[0]  # grows by orders of magnitude
    assert np.all(np.diff(norms) > 0)  # monotone divergence
    # The ch05 figure's caption (same parameters as baird.py --plot): every weight
    # component diverges, and so does the value error ||Phi theta|| (theta* = 0).
    assert np.all(np.abs(thetas[-1]) > 1e3 * np.abs(thetas[0]))
    phi = baird_features()
    assert np.linalg.norm(phi @ thetas[-1]) > 1e3 * np.linalg.norm(phi @ thetas[0])


def test_baird_eigenvalues_and_the_threshold_in_gamma() -> None:
    # Example 5.1 / Exercise 3: A = -7 A_mu, its largest eigenvalue at gamma = 0.99 is
    # 1.67, and it has an eigenvalue with positive real part exactly for gamma > 15/17.
    P_pi, mu = _baird_chain()
    A = update_matrix(baird_features(), gamma=0.99)
    A_mu, _b = expected_td_update(baird_features(), P_pi, np.zeros(7), mu, 0.99)
    assert np.abs(A + 7 * A_mu).max() < 1e-12
    eigenvalues = np.linalg.eigvals(A)
    assert abs(eigenvalues.real.max() - 1.67475) < 1e-5
    assert np.sum(np.abs(eigenvalues) < 1e-9) == 1  # 8 weights, 7 states
    for gamma, unstable in ((15 / 17 - 1e-3, False), (15 / 17 + 1e-3, True)):
        largest = np.linalg.eigvals(update_matrix(baird_features(), gamma)).real.max()
        assert (largest > 1e-6) == unstable


@pytest.mark.tier2
def test_behaviour_data_diverge_only_with_the_importance_ratio() -> None:
    # A_mu contains the successors of the target policy. Baird's behaviour policy takes the
    # solid action with probability 1/7 and otherwise moves to a random upper state, so it
    # visits all states equally often. With the ratio (7 for the solid action, 0 for the
    # other) the sampled update of Def. 5.1 diverges. Without it the successors follow the
    # behaviour policy, and the update is stable.
    Phi, (P_target, mu) = baird_features(), _baird_chain()
    smallest = [
        np.linalg.eigvals(expected_td_update(Phi, P, np.zeros(7), mu, 0.99)[0]).real.min()
        for P in (P_target, np.full((7, 7), 1 / 7))
    ]
    assert abs(smallest[0] + 1.67475 / 7) < 1e-5
    assert abs(smallest[1]) < 1e-9  # only the weight direction that Phi maps to zero
    start = run_baird(n_iter=0)[0][0]
    growth = []
    for ratios in ((7.0, 0.0), (1.0, 1.0)):
        rng = np.random.default_rng(0)
        theta, s = start, int(rng.integers(7))
        for _ in range(20_000):
            solid = rng.random() < 1 / 7
            s_next = LOWER if solid else int(rng.integers(6))
            delta = 0.99 * Phi[s_next] @ theta - Phi[s] @ theta
            theta = theta + 0.01 * ratios[0 if solid else 1] * delta * Phi[s]
            s = s_next
        growth.append(np.linalg.norm(Phi @ theta) / np.linalg.norm(Phi @ start))
    assert growth[0] > 1e10
    assert growth[1] < 0.1


def test_baird_projected_operator_is_a_contraction() -> None:
    # Divergence here is not a loss of contraction. The features represent every value
    # function, so Pi = I and V <- Pi T V converges at rate gamma, while TD diverges.
    P_pi, mu = _baird_chain()
    projection = projection_matrix(baird_features(), mu)
    assert np.abs(projection - np.eye(7)).max() < 1e-12
    thetas, _norms, _A = run_baird(gamma=0.99, alpha=0.01, n_iter=1000)
    values = baird_features() @ thetas[0]
    for _ in range(1000):
        values = projection @ (0.99 * P_pi @ values)
    assert np.abs(values).max() < 1e-3
    assert np.abs(baird_features() @ thetas[-1]).max() > 1e6


def test_two_state_projected_operator_expands() -> None:
    # Sutton & Barto Example 11.1: values theta and 2 theta, state 1 -> 2, state 2 -> 2 with
    # probability 1 - eps (else the episode ends), both states updated equally often. One
    # exact projected backup multiplies theta by gamma (6 - 4 eps) / 5.
    Phi, mu = np.array([[1.0], [2.0]]), np.array([0.5, 0.5])
    for eps in (0.0, 0.1, 0.3):
        P_pi = np.array([[0.0, 1.0], [0.0, 1.0 - eps]])
        threshold = 5 / (6 - 4 * eps)
        for gamma, expands in ((threshold - 0.01, False), (threshold + 0.01, True)):
            backup = projection_matrix(Phi, mu) @ (gamma * P_pi @ Phi)
            factor = backup[0, 0] / Phi[0, 0]
            assert np.abs(backup - factor * Phi).max() < 1e-12
            assert abs(factor - gamma * (6 - 4 * eps) / 5) < 1e-12
            assert (factor > 1.0) == expands
            A, _b = expected_td_update(Phi, P_pi, np.zeros(2), mu, gamma)
            assert (A[0, 0] < 0.0) == expands


def test_an_expanding_projected_operator_can_go_with_a_stable_step() -> None:
    # The converse of Baird. Both states move to state 2, their values are theta and
    # -2 theta, and mu = (0.95, 0.05). The projected backup multiplies theta by -1.46, but
    # A_mu = 2.833 > 0, so the averaged update converges for alpha < 2 / A_mu = 0.706.
    Phi, mu = np.array([[1.0], [-2.0]]), np.array([0.95, 0.05])
    P_pi = np.array([[0.0, 1.0], [0.0, 1.0]])
    backup = projection_matrix(Phi, mu) @ (0.99 * P_pi @ Phi)
    assert np.abs(backup + 1.46348 * Phi).max() < 1e-4
    A, _b = expected_td_update(Phi, P_pi, np.zeros(2), mu, 0.99)
    assert abs(A[0, 0] - 2.833) < 1e-12
    assert abs(1 - 0.705 * A[0, 0]) < 1.0 < abs(1 - 0.707 * A[0, 0])


def test_onpolicy_td_with_a_nonlinear_model_can_diverge() -> None:
    # Tsitsiklis & Van Roy (1997), Section X: three states, zero reward, a doubly
    # stochastic chain (so uniform weights are on-policy), and the one-parameter model
    # J(theta) = exp(theta (Q + eps I)) J(0) with J(0) orthogonal to (1, 1, 1). The averaged
    # TD(0) update of theta is at least a fixed positive amount for every theta >= 0, so
    # theta grows without bound, and ||J(theta)|| = e^(eps theta) ||J(0)|| with it, although
    # v_pi = 0.
    gamma, eps, omega = 0.9, 0.05, np.sqrt(3) / 2
    P_pi = np.array([[1, 0, 1], [1, 1, 0], [0, 1, 1]]) / 2
    Q = np.array([[2, 1, 3], [3, 2, 1], [1, 3, 2]]) / 2
    J0 = np.array([10.0, -7.0, -3.0])
    assert np.abs(P_pi.sum(axis=0) - 1.0).max() < 1e-15
    assert np.abs(Q @ Q @ J0 + omega**2 * J0).max() < 1e-12  # Q turns this plane by 90 degrees
    rate = (3 * gamma / 8 - eps * (1 - gamma / 4)) / 3
    assert rate > 0.0
    for theta in np.linspace(0.0, 60.0, 121):
        turn = np.cos(omega * theta) * J0 + np.sin(omega * theta) / omega * (Q @ J0)
        J = np.exp(eps * theta) * turn
        assert abs(np.linalg.norm(J) / np.linalg.norm(J0) / np.exp(eps * theta) - 1.0) < 1e-12
        gradient = Q @ J + eps * J  # dJ/dtheta
        td_error = gamma * P_pi @ J - J
        assert abs(gradient @ td_error / 3 / (J @ J) - rate) < 1e-12
