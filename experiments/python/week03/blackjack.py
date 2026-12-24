"""Monte Carlo control on Blackjack-v1 — the canonical Sutton & Barto MC showcase.

Companion to Chapter 3 (Week 3). On-policy first-visit Monte Carlo control with an
epsilon-soft policy, learning an action-value table from sampled Blackjack episodes
with no model of the dealer's dynamics. Gymnasium is a core dependency of the
companion environment, but only this showcase and its test use it: the other tests in
``test_mc.py`` run on the random-walk MDP with an exact oracle.

Run::

    PYTHONPATH=. python experiments/python/week03/blackjack.py
    PYTHONPATH=. python experiments/python/week03/blackjack.py --episodes 1000000

References: Sutton & Barto, *Reinforcement Learning*, 2nd ed., §5.1–5.4 (Blackjack is
their running MC example). Original implementation (not ported).
"""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

# Same-directory import of the companion core, robust to how the script is launched.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from mc import first_visit_returns  # noqa: E402


def mc_control(
    n_episodes: int = 500_000,
    epsilon: float = 0.05,
    gamma: float = 1.0,
    seed: int = 0,
) -> tuple[dict, dict]:
    """On-policy first-visit MC control with an epsilon-soft policy on Blackjack-v1.

    Returns
    -------
    (Q, policy) : tuple of dict
        ``Q[state]`` is the action-value array; ``policy[state]`` the greedy action
        (``0 = stick``, ``1 = hit``). States are Gymnasium's
        ``(player_sum, dealer_card, usable_ace)`` tuples.

    Raises
    ------
    ImportError
        If Gymnasium, a core dependency, is not installed.
    """
    try:
        import gymnasium as gym
    except ImportError as exc:  # pragma: no cover - broken install only
        raise ImportError(
            "blackjack.mc_control requires Gymnasium, a core dependency: run `uv sync --extra dev`"
        ) from exc

    env = gym.make("Blackjack-v1", natural=False, sab=False)
    n_actions = int(env.action_space.n)
    Q: dict = defaultdict(lambda: np.zeros(n_actions))
    counts: dict = defaultdict(lambda: np.zeros(n_actions, dtype=int))
    rng = np.random.default_rng(seed)
    obs, _ = env.reset(seed=seed)

    for _ in range(n_episodes):
        obs, _ = env.reset()
        episode: list[tuple[tuple, int, float]] = []
        done = False
        while not done:
            state = obs
            if rng.random() < epsilon:
                action = int(rng.integers(n_actions))  # explore
            else:
                action = int(np.argmax(Q[state]))  # exploit
            obs, reward, terminated, truncated, _ = env.step(action)
            done = terminated or truncated
            episode.append((state, action, float(reward)))

        steps = [((state, action), reward) for state, action, reward in episode]
        for (state, action), g in first_visit_returns(steps, gamma).items():
            counts[state][action] += 1
            Q[state][action] += (g - Q[state][action]) / counts[state][action]
    env.close()

    policy = {state: int(np.argmax(q)) for state, q in Q.items()}
    return Q, policy


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--episodes", type=int, default=500_000)
    parser.add_argument("--epsilon", type=float, default=0.05)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    Q, policy = mc_control(args.episodes, epsilon=args.epsilon, seed=args.seed)
    print(f"Blackjack-v1 MC control: {args.episodes} episodes, epsilon={args.epsilon}")
    print(f"  learned action-values for {len(Q)} states")

    # Sample basic-strategy check: hard 20 (no usable ace) should stick vs any dealer.
    stick_on_20 = [policy.get((20, d, False), None) for d in range(1, 11)]
    print(f"  greedy action on player-sum 20, no usable ace, dealer 1..10: {stick_on_20}")
    print("  (0 = stick, 1 = hit; basic strategy sticks on 20 — expect all 0)")


if __name__ == "__main__":
    main()
