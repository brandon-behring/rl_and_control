"""Tabular dynamic programming in JAX: the Bellman operators and value iteration.

JAX mirror of the Week-1 Python companion (``experiments/python/week01/dp.py``) and
the Track-2 backfill exemplar: every public name matches the NumPy implementation
one-for-one, and the parity suite (``test_dp_jax.py``) pins the two implementations
against each other at < 1e-9 (they agree to ~1e-15 in practice).

Float64 is enabled at import: the STYLE.md §8 testing bar (cross-framework parity
< 1e-9) is unreachable at JAX's float32 default, and value-iteration's certified
stopping rule ``tol*(1-gamma)/gamma`` needs the precision.

The loop uses ``jax.lax.while_loop`` so the whole iteration jit-compiles; the
residual history (a Python list in the NumPy version) is therefore not collected —
the converged residual is returned instead.

Run::

    PYTHONPATH=. pytest experiments/jax/week01/test_dp_jax.py -q

Reference: Sutton & Barto Ch. 3-4, as for the Python original. Ported from
experiments/python/week01/dp.py (this repo); released with the guide.
"""

from __future__ import annotations

from typing import NamedTuple

import jax

jax.config.update("jax_enable_x64", True)

import jax.numpy as jnp  # noqa: E402

__all__ = [
    "action_values",
    "bellman_optimality_operator",
    "bellman_expectation_operator",
    "value_iteration",
    "VIResultJax",
]


class VIResultJax(NamedTuple):
    """Result of :func:`value_iteration` (JAX). Mirrors ``dp.VIResult`` minus the
    per-sweep residual list, which a ``lax.while_loop`` cannot accumulate."""

    values: jnp.ndarray
    policy: jnp.ndarray
    n_iter: int
    residual: float


def action_values(V: jnp.ndarray, P: jnp.ndarray, R: jnp.ndarray, gamma: float) -> jnp.ndarray:
    """One-step action values ``Q[s, a] = r(s, a) + gamma * sum_s' P[s,a,s'] V[s']``."""
    return R + gamma * (P @ V)


def bellman_optimality_operator(
    V: jnp.ndarray, P: jnp.ndarray, R: jnp.ndarray, gamma: float
) -> tuple[jnp.ndarray, jnp.ndarray]:
    """Apply the Bellman optimality operator T* (Chapter 1, Def. 1.6)."""
    Q = action_values(V, P, R, gamma)
    return Q.max(axis=1), Q.argmax(axis=1)


def bellman_expectation_operator(
    V: jnp.ndarray, policy: jnp.ndarray, P: jnp.ndarray, R: jnp.ndarray, gamma: float
) -> jnp.ndarray:
    """Apply the Bellman expectation operator T^pi for a deterministic or
    stochastic policy (Chapter 1, Def. 1.4)."""
    n_actions = P.shape[1]
    pi = jax.nn.one_hot(policy, n_actions) if policy.ndim == 1 else policy
    Q = action_values(V, P, R, gamma)
    return (pi * Q).sum(axis=1)


def _validate_mdp(P: jnp.ndarray, R: jnp.ndarray, gamma: float) -> None:
    """Fail fast on malformed inputs (mirrors ``dp.validate_mdp``); host-side,
    so it runs before any traced computation."""
    if P.ndim != 3 or P.shape[0] != P.shape[2]:
        raise ValueError(f"P must have shape (S, A, S); got {P.shape}")
    if R.shape != P.shape[:2]:
        raise ValueError(f"R must have shape {P.shape[:2]}; got {R.shape}")
    if not 0.0 <= gamma < 1.0:
        raise ValueError(f"gamma must lie in [0, 1); got {gamma}")
    if not jnp.allclose(P.sum(axis=2), 1.0, atol=1e-8):
        worst = float(jnp.abs(P.sum(axis=2) - 1.0).max())
        raise ValueError(f"each P[s, a, :] must sum to 1; max deviation {worst:.2e}")
    if bool((P < -1e-12).any()):
        raise ValueError("P must be nonnegative")


def value_iteration(
    P: jnp.ndarray,
    R: jnp.ndarray,
    gamma: float,
    tol: float = 1e-10,
    max_iter: int = 100_000,
) -> VIResultJax:
    """Value iteration via ``jax.lax.while_loop`` with the certified stopping rule.

    Halts when the Bellman residual ``||V_{k+1} - V_k||_inf < tol*(1-gamma)/gamma``,
    guaranteeing ``||V - v_*||_inf < tol`` — the same rule as the NumPy original. For
    ``gamma = 0`` one sweep is exact.

    Raises
    ------
    ValueError
        If the MDP arrays are malformed or ``gamma`` is outside ``[0, 1)``.
    RuntimeError
        If ``max_iter`` sweeps are exhausted before the residual bound is met.
    """
    P = jnp.asarray(P, dtype=jnp.float64)
    R = jnp.asarray(R, dtype=jnp.float64)
    _validate_mdp(P, R, gamma)
    threshold = tol * (1.0 - gamma) / gamma if gamma > 0.0 else jnp.inf
    n_states = P.shape[0]

    def cond(state: tuple[jnp.ndarray, jnp.ndarray, jnp.ndarray]) -> jnp.ndarray:
        _V, residual, k = state
        return (residual >= threshold) & (k < max_iter)

    def body(
        state: tuple[jnp.ndarray, jnp.ndarray, jnp.ndarray],
    ) -> tuple[jnp.ndarray, jnp.ndarray, jnp.ndarray]:
        V, _residual, k = state
        V_new, _greedy = bellman_optimality_operator(V, P, R, gamma)
        return V_new, jnp.abs(V_new - V).max(), k + 1

    V0 = jnp.zeros(n_states)
    V, residual, n_iter = jax.lax.while_loop(cond, body, (V0, jnp.inf, jnp.asarray(0)))
    if int(n_iter) >= max_iter and float(residual) >= threshold:
        raise RuntimeError(
            f"value iteration did not converge in {max_iter} sweeps "
            f"(last residual {float(residual):.2e}, threshold {threshold:.2e})"
        )
    _TV, policy = bellman_optimality_operator(V, P, R, gamma)
    return VIResultJax(values=V, policy=policy, n_iter=int(n_iter), residual=float(residual))
