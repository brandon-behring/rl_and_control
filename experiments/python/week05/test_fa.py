"""Mathematical-correctness tests for the Week-5 function-approximation companion.

These assert the chapter's two poles, against the Week-1 exact solver:

* on-policy semi-gradient TD and LSTD converge to the analytic ``v_pi`` with
  tabular-complete features, and to the *same* projected fixed point with reduced
  features (Prop. 5.1);
* off-policy semi-gradient TD on Baird's counterexample diverges, and its update
  matrix has an eigenvalue with positive real part (the divergence mechanism).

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
from baird import baird_features, run_baird, update_matrix  # noqa: E402
from fa import lstd, semi_gradient_td  # noqa: E402
from randomwalk import random_walk_mdp, uniform_policy  # noqa: E402

pytestmark = pytest.mark.tier1

GAMMA = 0.95
NONTERMINAL = [1, 2, 3, 4, 5]


def _polynomial_features(n_states: int) -> np.ndarray:
    """[1, x, x^2] features with x = state / (n_states - 1) -- d=3 < |S| (genuine FA)."""
    x = np.arange(n_states) / (n_states - 1)
    return np.stack([np.ones(n_states), x, x**2], axis=1)


@pytest.mark.tier2
def test_onpolicy_semigrad_td_recovers_v_pi_tabular() -> None:
    # With tabular-complete (one-hot) features the projection error is zero, so
    # semi-gradient TD converges to the exact v_pi (Prop. 5.1) and stays bounded.
    P, R, terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    v_exact = dp.policy_evaluation(policy, P, R, GAMMA)
    Phi = np.eye(P.shape[0])
    theta = semi_gradient_td(Phi, P, R, policy, GAMMA, terminals, 20_000, np.random.default_rng(0))
    V = Phi @ theta
    assert np.abs(V[NONTERMINAL] - v_exact[NONTERMINAL]).max() < 0.05
    assert np.linalg.norm(theta) < 100.0  # bounded -- the on-policy contrast to Baird


@pytest.mark.tier2
def test_lstd_recovers_v_pi_tabular() -> None:
    # LSTD solves the TD fixed point directly; with one-hot features it is v_pi exactly.
    P, R, terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    v_exact = dp.policy_evaluation(policy, P, R, GAMMA)
    Phi = np.eye(P.shape[0])
    theta = lstd(Phi, P, R, policy, GAMMA, terminals, 5000, np.random.default_rng(0))
    assert np.abs((Phi @ theta)[NONTERMINAL] - v_exact[NONTERMINAL]).max() < 0.02


@pytest.mark.tier2  # 19s measured: 60k semi-gradient TD steps
def test_semigrad_td_matches_lstd_with_reduced_features() -> None:
    # Genuine function approximation (d=3 < |S|): semi-gradient TD and LSTD converge to
    # the SAME projected fixed point, so their value predictions agree.
    P, R, terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    Phi = _polynomial_features(P.shape[0])
    theta_td = semi_gradient_td(
        Phi, P, R, policy, GAMMA, terminals, 60_000, np.random.default_rng(1)
    )
    theta_lstd = lstd(Phi, P, R, policy, GAMMA, terminals, 20_000, np.random.default_rng(2))
    v_td = (Phi @ theta_td)[NONTERMINAL]
    v_lstd = (Phi @ theta_lstd)[NONTERMINAL]
    assert np.abs(v_td - v_lstd).max() < 0.1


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


def test_baird_update_matrix_has_unstable_eigenvalue() -> None:
    # The divergence mechanism (Exercise 3): A has an eigenvalue with positive real
    # part, so I + alpha A expands for any alpha > 0.
    A = update_matrix(baird_features(), gamma=0.99)
    assert np.max(np.linalg.eigvals(A).real) > 0.0
