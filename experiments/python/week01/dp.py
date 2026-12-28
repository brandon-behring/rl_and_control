"""Tabular dynamic programming on a finite MDP: the Bellman operators, value
iteration, and policy iteration.

Companion to Chapter 1 (Week 1) of the rl_and_control guide. Everything here
operates on a *generic* finite MDP given as plain NumPy arrays, with no
environment dependency — the canonical FrozenLake showcase lives in the sibling
``frozenlake.py``. The Bellman optimality operator is exposed as an explicit
function (``bellman_optimality_operator``), as the roadmap's Week-1 task asks.

MDP representation
------------------
``P`` : ndarray, shape (S, A, S)
    Transition kernel, ``P[s, a, s2] = Pr(s2 | s, a)``. Each ``P[s, a, :]`` sums to 1.
``R`` : ndarray, shape (S, A)
    Expected immediate reward ``r(s, a) = E[R_{t+1} | S_t=s, A_t=a]``.
``gamma`` : float in [0, 1)
    Discount factor. The strict upper bound makes the Bellman operators
    gamma-contractions (Chapter 1, Theorem 1.3).

References
----------
Sutton & Barto, *Reinforcement Learning: An Introduction*, 2nd ed., Ch. 3-4
(http://incompleteideas.net/book/the-book-2nd.html); Howard, *Dynamic Programming
and Markov Processes* (1960) for policy iteration. Original implementation (not
ported); released with the guide.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

__all__ = [
    "validate_mdp",
    "action_values",
    "bellman_optimality_operator",
    "bellman_expectation_operator",
    "value_iteration",
    "policy_evaluation",
    "policy_improvement",
    "policy_iteration",
    "VIResult",
    "PIResult",
]


@dataclass
class VIResult:
    """Result of :func:`value_iteration`.

    Attributes
    ----------
    values : ndarray, shape (S,)
        The converged value vector, an estimate of the optimal value v_*.
    policy : ndarray of int, shape (S,)
        A greedy (optimal) deterministic policy: ``policy[s]`` is the chosen action.
    n_iter : int
        Number of operator sweeps performed.
    residuals : list of float
        Per-sweep sup-norm Bellman residual ``||V_{k+1} - V_k||_inf``; geometrically
        decreasing by the contraction property (Chapter 1, Theorem 1.3).
    """

    values: np.ndarray
    policy: np.ndarray
    n_iter: int
    residuals: list[float]


@dataclass
class PIResult:
    """Result of :func:`policy_iteration`."""

    values: np.ndarray
    policy: np.ndarray
    n_iter: int


def validate_mdp(P: np.ndarray, R: np.ndarray, gamma: float) -> tuple[int, int]:
    """Validate MDP arrays and return ``(n_states, n_actions)``.

    Fails fast (raises) rather than silently producing wrong values — transition
    rows that do not sum to 1, mismatched shapes, or ``gamma`` outside ``[0, 1)``
    would otherwise yield a non-contraction or an ill-posed linear solve.

    Raises
    ------
    ValueError
        If shapes are inconsistent, rows of ``P`` do not sum to 1, or
        ``gamma`` is not in ``[0, 1)``.
    """
    if P.ndim != 3 or P.shape[0] != P.shape[2]:
        raise ValueError(f"P must have shape (S, A, S); got {P.shape}")
    n_states, n_actions, _ = P.shape
    if R.shape != (n_states, n_actions):
        raise ValueError(f"R must have shape {(n_states, n_actions)}; got {R.shape}")
    if not 0.0 <= gamma < 1.0:
        raise ValueError(f"gamma must lie in [0, 1); got {gamma}")
    row_sums = P.sum(axis=2)
    if not np.allclose(row_sums, 1.0, atol=1e-8):
        worst = float(np.abs(row_sums - 1.0).max())
        raise ValueError(f"each P[s, a, :] must sum to 1; max deviation {worst:.2e}")
    if np.any(P < -1e-12):
        raise ValueError("P must be nonnegative")
    return n_states, n_actions


def action_values(V: np.ndarray, P: np.ndarray, R: np.ndarray, gamma: float) -> np.ndarray:
    """One-step action values ``Q[s, a] = r(s, a) + gamma * sum_s' P[s,a,s'] V[s']``.

    Returns an ``(S, A)`` array. This is the inner quantity both Bellman operators
    are built from.
    """
    return R + gamma * (P @ V)


def bellman_optimality_operator(
    V: np.ndarray, P: np.ndarray, R: np.ndarray, gamma: float
) -> tuple[np.ndarray, np.ndarray]:
    """Apply the Bellman optimality operator T* (Chapter 1, Def. 1.6).

    ``(T* V)(s) = max_a [ r(s, a) + gamma * sum_s' P[s,a,s'] V[s'] ]``.

    Returns
    -------
    (T_star_V, greedy_policy) : tuple of ndarray
        The updated value vector and the argmax (greedy) action per state.
    """
    Q = action_values(V, P, R, gamma)
    return Q.max(axis=1), Q.argmax(axis=1)


def _as_stochastic(policy: np.ndarray, n_actions: int) -> np.ndarray:
    """Coerce a deterministic policy (int array, shape (S,)) to a stochastic one
    (shape (S, A)); pass a stochastic policy through unchanged."""
    policy = np.asarray(policy)
    if policy.ndim == 1:
        onehot = np.zeros((policy.shape[0], n_actions))
        onehot[np.arange(policy.shape[0]), policy] = 1.0
        return onehot
    return policy


def bellman_expectation_operator(
    V: np.ndarray, policy: np.ndarray, P: np.ndarray, R: np.ndarray, gamma: float
) -> np.ndarray:
    """Apply the Bellman expectation operator T^pi (Chapter 1, Def. 1.4).

    ``policy`` may be deterministic (int array, shape (S,)) or stochastic
    (shape (S, A)). Returns the updated value vector, shape (S,).
    """
    n_actions = P.shape[1]
    pi = _as_stochastic(policy, n_actions)
    Q = action_values(V, P, R, gamma)
    return (pi * Q).sum(axis=1)


def value_iteration(
    P: np.ndarray,
    R: np.ndarray,
    gamma: float,
    tol: float = 1e-10,
    max_iter: int = 100_000,
) -> VIResult:
    """Value iteration: iterate T* to its unique fixed point v_* (Cor. 1.1).

    Uses the *certified* stopping rule: it halts when the Bellman residual
    ``||V_{k+1} - V_k||_inf < tol * (1 - gamma) / gamma``, which guarantees
    ``||V - v_*||_inf < tol`` for the returned ``V = V_{k+1}`` (Chapter 1,
    Exercise 5). For ``gamma = 0`` one sweep is exact.

    Parameters
    ----------
    tol : float
        Target sup-norm accuracy ``epsilon`` on the returned values.

    Raises
    ------
    RuntimeError
        If ``max_iter`` sweeps are exhausted before the residual bound is met.
    """
    n_states, _ = validate_mdp(P, R, gamma)
    threshold = tol * (1.0 - gamma) / gamma if gamma > 0.0 else np.inf
    V = np.zeros(n_states)
    residuals: list[float] = []
    policy = np.zeros(n_states, dtype=int)
    for k in range(1, max_iter + 1):
        V_new, policy = bellman_optimality_operator(V, P, R, gamma)
        residual = float(np.abs(V_new - V).max())
        residuals.append(residual)
        V = V_new
        if residual < threshold:
            return VIResult(values=V, policy=policy, n_iter=k, residuals=residuals)
    raise RuntimeError(
        f"value iteration did not converge in {max_iter} sweeps "
        f"(last residual {residuals[-1]:.2e}, threshold {threshold:.2e})"
    )


def policy_evaluation(
    policy: np.ndarray,
    P: np.ndarray,
    R: np.ndarray,
    gamma: float,
    method: str = "solve",
    tol: float = 1e-12,
    max_iter: int = 100_000,
) -> np.ndarray:
    """Evaluate ``policy`` exactly: the fixed point of T^pi (Chapter 1, Def. 1.4).

    With ``method="solve"`` (default) it solves the linear system
    ``(I - gamma * P_pi) v_pi = r_pi`` directly; with ``method="iterative"`` it
    applies T^pi until one sweep changes no value by ``tol`` or more. Returns
    ``v_pi``, shape (S,).

    Raises
    ------
    RuntimeError
        If ``method="iterative"`` has not converged after ``max_iter`` sweeps.
    """
    n_states, n_actions = validate_mdp(P, R, gamma)
    pi = _as_stochastic(policy, n_actions)
    P_pi = np.einsum("sa,sat->st", pi, P)  # (S, S) policy-induced transition matrix
    r_pi = (pi * R).sum(axis=1)  # (S,) policy-induced expected reward
    if method == "solve":
        return np.linalg.solve(np.eye(n_states) - gamma * P_pi, r_pi)
    if method == "iterative":
        V = np.zeros(n_states)
        for _ in range(max_iter):
            V_new = r_pi + gamma * (P_pi @ V)
            if np.abs(V_new - V).max() < tol:
                return V_new
            V = V_new
        raise RuntimeError(f"policy evaluation did not converge in {max_iter} sweeps")
    raise ValueError(f"method must be 'solve' or 'iterative'; got {method!r}")


def policy_improvement(V: np.ndarray, P: np.ndarray, R: np.ndarray, gamma: float) -> np.ndarray:
    """Greedy policy improvement: ``policy[s] = argmax_a Q(s, a)`` (Thm. 1.4)."""
    return action_values(V, P, R, gamma).argmax(axis=1)


def policy_iteration(
    P: np.ndarray, R: np.ndarray, gamma: float, max_iter: int = 10_000, tol: float = 1e-9
) -> PIResult:
    """Policy iteration (Howard, 1960): alternate exact evaluation and greedy
    improvement until the policy is greedy for its own value (Chapter 1, Theorem 1.4).

    On a finite MDP this reaches an *exact* optimum in finitely many iterations.

    Termination is tie-robust: we stop once the incumbent policy is already greedy
    with respect to its own value function (every action's value within ``tol`` of
    the best), which is exactly the Bellman optimality condition. Comparing the
    argmax policy for identity instead can loop forever when optimal actions tie,
    because rounding can keep switching the argmax between them -- this happens on
    the symmetric, slippery FrozenLake dynamics.

    Raises
    ------
    RuntimeError
        If the policy does not stabilize within ``max_iter`` iterations.
    """
    n_states, _ = validate_mdp(P, R, gamma)
    policy = np.zeros(n_states, dtype=int)
    for k in range(1, max_iter + 1):
        V = policy_evaluation(policy, P, R, gamma)
        Q = action_values(V, P, R, gamma)
        incumbent_gap = Q.max(axis=1) - Q[np.arange(n_states), policy]
        if np.all(incumbent_gap <= tol):
            return PIResult(values=V, policy=policy, n_iter=k)
        policy = Q.argmax(axis=1)
    raise RuntimeError(f"policy iteration did not stabilize in {max_iter} iterations")
