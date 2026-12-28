"""Temporal-difference learning: TD(0) and n-step prediction, SARSA, and Q-learning.

Companion to Chapter 4 (Week 4). All of them form the TD error from sampled transitions
on a generic finite, episodic MDP ``(P, R, terminals)`` — no model is used in the
update, only the sampled successor — and the Week-1 ``dp`` solvers provide the exact
oracle the tests check against. SARSA bootstraps off the sampled next action
(on-policy); Q-learning bootstraps off the greedy action (off-policy).

Step-size / exploration schedules: by default the control methods use the fixed
``alpha`` and ``epsilon`` passed in, which is the regime that exposes the on-/off-policy
gap on the cliff. At a fixed ``epsilon`` SARSA estimates the fixed point that
``epsilon_greedy_fixed_point`` computes exactly from the model. With ``anneal=True``
they use visit-count step sizes ``alpha = 1 / N(s, a)`` and lower ``epsilon`` linearly to
0 over the run. This is a finite-run stand-in for a GLIE schedule (greedy in the limit
with infinite exploration). The convergence of SARSA to the optimal values is a statement
about the GLIE limit, and a finite annealed run can stop well short of it.

Run::

    PYTHONPATH=. pytest experiments/python/week04/test_td.py -q
    PYTHONPATH=. python experiments/python/week04/td.py --nstep   # error against n

Original implementation (not ported); released with the guide.
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np


def _sample_step(
    P: np.ndarray, R: np.ndarray, s: int, a: int, rng: np.random.Generator
) -> tuple[float, int]:
    """Sample ``(reward, next_state)`` for taking action ``a`` in state ``s``."""
    s_next = int(rng.choice(P.shape[0], p=P[s, a]))
    return float(R[s, a]), s_next


def _epsilon_greedy(Q: np.ndarray, s: int, epsilon: float, rng: np.random.Generator) -> int:
    """Epsilon-greedy action at ``s`` w.r.t. action-value table ``Q``."""
    if rng.random() < epsilon:
        return int(rng.integers(Q.shape[1]))
    return int(np.argmax(Q[s]))


def td0_prediction(
    P: np.ndarray,
    R: np.ndarray,
    policy: np.ndarray,
    gamma: float,
    terminals: Sequence[int],
    n_episodes: int,
    rng: np.random.Generator,
    alpha: float | None = None,
    start: int | None = None,
    max_steps: int = 10_000,
    V0: np.ndarray | None = None,
) -> np.ndarray:
    """TD(0) prediction of ``v_pi`` (Chapter 4, Prop. 4.1).

    With ``alpha=None`` uses a visit-count step size ``1 / N(s)`` (Robbins--Monro), so
    the estimate converges to ``v_pi``. The start values fade slowly when ``gamma`` is near
    1: on the five-state walk like ``N(s) ** -0.18`` at ``gamma = 0.95`` (Exercise 4). Pass
    a float for a fixed step size. ``V0`` gives the starting values (default zero).
    """
    n_states = R.shape[0]
    terminal_set = set(terminals)
    nonterminal = [s for s in range(n_states) if s not in terminal_set]
    V = np.zeros(n_states) if V0 is None else np.array(V0, dtype=float)
    visits = np.zeros(n_states, dtype=int)
    for _ in range(n_episodes):
        s = int(rng.choice(nonterminal)) if start is None else int(start)
        for _step in range(max_steps):
            if s in terminal_set:
                break
            a = int(rng.choice(R.shape[1], p=policy[s]))
            reward, s_next = _sample_step(P, R, s, a, rng)
            visits[s] += 1
            step = (1.0 / visits[s]) if alpha is None else alpha
            bootstrap = 0.0 if s_next in terminal_set else gamma * V[s_next]
            V[s] += step * (reward + bootstrap - V[s])
            s = s_next
    return V


def nstep_td_prediction(
    P: np.ndarray,
    R: np.ndarray,
    policy: np.ndarray,
    gamma: float,
    terminals: Sequence[int],
    n: int,
    n_episodes: int,
    rng: np.random.Generator,
    alpha: float,
    start: int | None = None,
    max_steps: int = 10_000,
    V0: np.ndarray | None = None,
) -> np.ndarray:
    """n-step TD prediction with a fixed step size (Chapter 4, Exercise 5).

    Each visited state moves toward its n-step return ``G_{t:t+n}``. ``n = 1`` is TD(0),
    and an ``n`` at least as long as every episode is constant-step Monte Carlo. The
    policy is fixed, so sampling an episode first and then updating its states in order
    gives the same values as updating online. Returns the value table after each episode,
    shape ``(n_episodes, S)``.
    """
    n_states = R.shape[0]
    terminal_set = set(terminals)
    nonterminal = [s for s in range(n_states) if s not in terminal_set]
    V = np.zeros(n_states) if V0 is None else np.array(V0, dtype=float)
    history = np.empty((n_episodes, n_states))
    for episode in range(n_episodes):
        states = [int(rng.choice(nonterminal)) if start is None else int(start)]
        rewards: list[float] = []
        while states[-1] not in terminal_set and len(rewards) < max_steps:
            a = int(rng.choice(R.shape[1], p=policy[states[-1]]))
            reward, s_next = _sample_step(P, R, states[-1], a, rng)
            rewards.append(reward)
            states.append(s_next)
        for t, s in enumerate(states[:-1]):
            end = min(t + n, len(rewards))
            G = 0.0 if states[end] in terminal_set else V[states[end]]
            for k in reversed(range(t, end)):
                G = rewards[k] + gamma * G
            V[s] += alpha * (G - V[s])
        history[episode] = V
    return history


def nstep_rms_errors(
    ns: Sequence[int],
    alpha: float,
    v_exact: np.ndarray,
    P: np.ndarray,
    R: np.ndarray,
    policy: np.ndarray,
    gamma: float,
    terminals: Sequence[int],
    n_episodes: int = 10,
    n_runs: int = 200,
) -> dict[int, float]:
    """RMS error of n-step TD for each ``n``, averaged over episodes and over runs.

    Run ``i`` uses seed ``i`` for every ``n``, so all of them see the same episodes.
    """
    live = [s for s in range(R.shape[0]) if s not in set(terminals)]
    errors = {}
    for n in ns:
        total = 0.0
        for seed in range(n_runs):
            V = nstep_td_prediction(
                P, R, policy, gamma, terminals, n, n_episodes, np.random.default_rng(seed), alpha
            )
            total += np.sqrt(((V - v_exact)[:, live] ** 2).mean(axis=1)).mean()
        errors[n] = total / n_runs
    return errors


def epsilon_greedy_fixed_point(
    P: np.ndarray, R: np.ndarray, gamma: float, epsilon: float, tol: float = 1e-12
) -> np.ndarray:
    """The action values that SARSA estimates at a fixed ``epsilon`` (Chapter 4, the cliff).

    Iterates the expected SARSA target for a policy that is epsilon-greedy in ``Q``
    itself: ``Q(s, a) <- R(s, a) + gamma sum_s' P(s'|s, a) [(1 - epsilon) max Q(s', .) +
    epsilon mean Q(s', .)]``. The map is a gamma-contraction. Its fixed point is the
    action-value function of the best policy among those that explore with probability
    ``epsilon``; ``epsilon = 0`` gives ``q_*``. Terminal states must be absorbing with
    zero reward.
    """
    Q = np.zeros_like(R)
    while True:
        v = (1.0 - epsilon) * Q.max(axis=1) + epsilon * Q.mean(axis=1)
        Q_new = R + gamma * P @ v
        if np.abs(Q_new - Q).max() <= tol:
            return Q_new
        Q = Q_new


def sarsa(
    P: np.ndarray,
    R: np.ndarray,
    gamma: float,
    terminals: Sequence[int],
    n_episodes: int,
    rng: np.random.Generator,
    start: int,
    alpha: float = 0.5,
    epsilon: float = 0.1,
    anneal: bool = False,
    max_steps: int = 10_000,
) -> np.ndarray:
    """SARSA: on-policy TD control (Chapter 4, Prop. 4.2). Returns the action-value Q."""
    n_states, n_actions = R.shape
    terminal_set = set(terminals)
    Q = np.zeros((n_states, n_actions))
    counts = np.zeros((n_states, n_actions), dtype=int)
    for episode in range(n_episodes):
        eps = epsilon * (1.0 - episode / n_episodes) if anneal else epsilon
        s = start
        a = _epsilon_greedy(Q, s, eps, rng)
        for _step in range(max_steps):
            reward, s_next = _sample_step(P, R, s, a, rng)
            done = s_next in terminal_set
            a_next = _epsilon_greedy(Q, s_next, eps, rng) if not done else 0
            counts[s, a] += 1
            step = (1.0 / counts[s, a]) if anneal else alpha
            target = reward + (0.0 if done else gamma * Q[s_next, a_next])
            Q[s, a] += step * (target - Q[s, a])
            if done:
                break
            s, a = s_next, a_next
    return Q


def q_learning(
    P: np.ndarray,
    R: np.ndarray,
    gamma: float,
    terminals: Sequence[int],
    n_episodes: int,
    rng: np.random.Generator,
    start: int,
    alpha: float = 0.5,
    epsilon: float = 0.1,
    anneal: bool = False,
    max_steps: int = 10_000,
) -> np.ndarray:
    """Q-learning: off-policy TD control (Watkins & Dayan, 1992). Returns Q.

    The target uses ``max_a Q(s', a)`` (the sampled Bellman optimality backup), so Q
    converges to the optimal action-value regardless of the exploratory behaviour.
    """
    n_states, n_actions = R.shape
    terminal_set = set(terminals)
    Q = np.zeros((n_states, n_actions))
    counts = np.zeros((n_states, n_actions), dtype=int)
    for episode in range(n_episodes):
        eps = epsilon * (1.0 - episode / n_episodes) if anneal else epsilon
        s = start
        for _step in range(max_steps):
            a = _epsilon_greedy(Q, s, eps, rng)
            reward, s_next = _sample_step(P, R, s, a, rng)
            done = s_next in terminal_set
            counts[s, a] += 1
            step = (1.0 / counts[s, a]) if anneal else alpha
            target = reward + (0.0 if done else gamma * Q[s_next].max())
            Q[s, a] += step * (target - Q[s, a])
            if done:
                break
            s = s_next
    return Q


def main() -> None:
    import argparse
    import sys
    from pathlib import Path

    here = Path(__file__).resolve()
    sys.path.insert(0, str(here.parents[1] / "week01"))
    sys.path.insert(0, str(here.parents[1] / "week03"))
    import dp  # noqa: E402
    from randomwalk import random_walk_mdp, uniform_policy  # noqa: E402

    parser = argparse.ArgumentParser(description="n-step TD on the five-state random walk.")
    parser.add_argument("--nstep", action="store_true", help="sweep n at each --alpha")
    parser.add_argument("--alpha", type=float, nargs="+", default=[0.05, 0.4])
    parser.add_argument("--gamma", type=float, default=0.95)
    parser.add_argument("--runs", type=int, default=200)
    args = parser.parse_args()
    if not args.nstep:
        parser.error("nothing to do: pass --nstep")

    P, R, terminals = random_walk_mdp(5)
    policy = uniform_policy(P.shape[0])
    v_exact = dp.policy_evaluation(policy, P, R, args.gamma)
    ns = [1, 2, 4, 8, 16, 10_000]
    print(f"RMS error over the first 10 episodes, gamma={args.gamma}, {args.runs} runs")
    print("  alpha  " + "  ".join(f"{'MC' if n == ns[-1] else f'n={n}':>5}" for n in ns))
    for alpha in args.alpha:
        errors = nstep_rms_errors(
            ns, alpha, v_exact, P, R, policy, args.gamma, terminals, n_runs=args.runs
        )
        print(f"  {alpha:5.2f}  " + "  ".join(f"{errors[n]:5.3f}" for n in ns))


if __name__ == "__main__":
    main()
