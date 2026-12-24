"""Linear value-function approximation: semi-gradient TD(0), LSTD, and their exact limits.

Companion to Chapter 5 (Week 5). Both operate on a generic finite, episodic MDP
``(P, R, terminals)`` with an arbitrary feature matrix ``Phi`` (shape ``(S, d)``), so
``V_theta(s) = Phi[s] @ theta``. The estimate uses no model in the update (only the
sampled successor); the Week-1 ``dp.policy_evaluation`` provides the exact ``v_pi``
oracle, and with tabular-complete (one-hot) features the TD fixed point *is* ``v_pi``.
``projection_matrix`` and ``expected_td_update`` build the chapter's exact objects from a
known chain, for the fixed point and for the stability of the averaged update.

Run::

    PYTHONPATH=. pytest experiments/python/week05/test_fa.py -q

Original implementation (not ported); released with the guide.
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np


def _nonterminal(n_states: int, terminals: Sequence[int]) -> list[int]:
    terminal_set = set(terminals)
    return [s for s in range(n_states) if s not in terminal_set]


def projection_matrix(Phi: np.ndarray, mu: np.ndarray) -> np.ndarray:
    """``Pi_mu``: the projection onto the span of ``Phi`` in the ``mu``-weighted norm (Def. 5.2)."""
    D = np.diag(mu)
    return Phi @ np.linalg.pinv(Phi.T @ D @ Phi) @ Phi.T @ D


def expected_td_update(
    Phi: np.ndarray, P_pi: np.ndarray, r_pi: np.ndarray, mu: np.ndarray, gamma: float
) -> tuple[np.ndarray, np.ndarray]:
    """``(A_mu, b)`` of the averaged semi-gradient update ``theta <- theta + alpha (b - A_mu theta)``.

    States are drawn from ``mu`` and successors from the chain ``P_pi`` of the target policy.
    The TD fixed point solves ``A_mu theta = b``. For small ``alpha`` the iteration is stable
    when every eigenvalue of ``A_mu`` has positive real part, apart from the zero eigenvalues
    of weight directions that ``Phi`` maps to zero.
    """
    D = np.diag(mu)
    return Phi.T @ D @ (np.eye(len(mu)) - gamma * P_pi) @ Phi, Phi.T @ D @ r_pi


def semi_gradient_td(
    Phi: np.ndarray,
    P: np.ndarray,
    R: np.ndarray,
    policy: np.ndarray,
    gamma: float,
    terminals: Sequence[int],
    n_episodes: int,
    rng: np.random.Generator,
    alpha: float = 0.05,
    start: int | None = None,
    max_steps: int = 10_000,
    average: bool = True,
) -> np.ndarray:
    """On-policy semi-gradient TD(0) for linear ``V_theta`` (Chapter 5, Def. 5.1).

    Uses a constant step size with Polyak--Ruppert averaging (the mean of ``theta`` over
    the second half of episodes). Averaging removes the noise of the constant step, but
    successive transitions are dependent, so an offset of order ``alpha`` from the on-policy
    TD fixed point remains, however many episodes are run: 0.014 at ``alpha = 0.05`` on the
    random walk with tabular-complete features, for which the fixed point is ``v_pi``. Set
    ``average=False`` to return the final (unaveraged) iterate. Returns the weight
    vector ``theta`` of length ``d = Phi.shape[1]``.
    """
    n_states, n_actions = R.shape
    terminal_set = set(terminals)
    nonterminal = _nonterminal(n_states, terminals)
    theta = np.zeros(Phi.shape[1])
    theta_sum = np.zeros(Phi.shape[1])
    n_avg = 0
    burn_in = n_episodes // 2
    for episode in range(n_episodes):
        s = int(rng.choice(nonterminal)) if start is None else int(start)
        for _step in range(max_steps):
            if s in terminal_set:
                break
            a = int(rng.choice(n_actions, p=policy[s]))
            s_next = int(rng.choice(n_states, p=P[s, a]))
            reward = float(R[s, a])
            v_s = Phi[s] @ theta
            v_next = 0.0 if s_next in terminal_set else Phi[s_next] @ theta
            delta = reward + gamma * v_next - v_s
            theta = theta + alpha * delta * Phi[s]
            s = s_next
        if average and episode >= burn_in:
            theta_sum += theta
            n_avg += 1
    return theta_sum / n_avg if (average and n_avg > 0) else theta


def lstd(
    Phi: np.ndarray,
    P: np.ndarray,
    R: np.ndarray,
    policy: np.ndarray,
    gamma: float,
    terminals: Sequence[int],
    n_episodes: int,
    rng: np.random.Generator,
    start: int | None = None,
    max_steps: int = 10_000,
) -> np.ndarray:
    """Least-squares TD (Chapter 5, Extend): solve the linear TD fixed point directly.

    Accumulates ``A = sum_t phi(s_t)(phi(s_t) - gamma phi(s_{t+1}))^T`` and
    ``b = sum_t phi(s_t) r_{t+1}`` from sampled transitions, then returns
    ``theta = A^{-1} b`` (least-squares solve for robustness). As the data grow it converges
    to the on-policy TD fixed point. It has no step size, hence not the offset of
    :func:`semi_gradient_td`. On finite data with one-hot features it returns the exact
    values of the empirical chain, whose transition probabilities are the observed
    frequencies.
    """
    n_states, n_actions = R.shape
    terminal_set = set(terminals)
    nonterminal = _nonterminal(n_states, terminals)
    d = Phi.shape[1]
    A = np.zeros((d, d))
    b = np.zeros(d)
    for _ in range(n_episodes):
        s = int(rng.choice(nonterminal)) if start is None else int(start)
        for _step in range(max_steps):
            if s in terminal_set:
                break
            a = int(rng.choice(n_actions, p=policy[s]))
            s_next = int(rng.choice(n_states, p=P[s, a]))
            reward = float(R[s, a])
            phi_s = Phi[s]
            phi_next = np.zeros(d) if s_next in terminal_set else Phi[s_next]
            A += np.outer(phi_s, phi_s - gamma * phi_next)
            b += phi_s * reward
            s = s_next
    theta, *_ = np.linalg.lstsq(A, b, rcond=None)
    return theta
