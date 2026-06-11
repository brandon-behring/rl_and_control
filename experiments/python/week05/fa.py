"""Linear value-function approximation: semi-gradient TD(0) and LSTD.

Companion to Chapter 5 (Week 5). Both operate on a generic finite, episodic MDP
``(P, R, terminals)`` with an arbitrary feature matrix ``Phi`` (shape ``(S, d)``), so
``V_theta(s) = Phi[s] @ theta``. The estimate uses no model in the update (only the
sampled successor); the Week-1 ``dp.policy_evaluation`` provides the exact ``v_pi``
oracle, and with tabular-complete (one-hot) features the TD fixed point *is* ``v_pi``.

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
    the second half of episodes), which converges robustly to the on-policy TD fixed
    point; with tabular-complete features that fixed point is ``v_pi``. Set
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
    ``theta = A^{-1} b`` (least-squares solve for robustness). Converges to the same
    on-policy fixed point as :func:`semi_gradient_td`, with no step size.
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
