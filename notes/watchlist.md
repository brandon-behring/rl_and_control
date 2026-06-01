# Watchlist — RL + control + convergence

Forward-looking monitoring registry: where new work that matters to this
curriculum shows up, how often to check, and what action a hit triggers. Distinct
from `references/wish_list.md` (a static backlog) and the dossiers (point-in-time
evidence). Patterned on `post_transformers/notes/watchlist.md`; kept to one screen.

**Refresh cadence:** quarterly, aligned to the major deadline cycle
(NeurIPS ~May, ICLR ~Sep, ICML ~Jan, L4DC/CDC/IFAC mid-year). On refresh, update
the changelog and re-scan the sources below.

## Changelog

- 2026-06-01 — created (Phase 0). Baseline.

## Sources & cadence

| Source | What to watch | Cadence |
|---|---|---|
| arXiv `cs.LG`, `eess.SY`, `math.OC` | RL/control convergence, MPC/RL hybrids, model-based RL, safe RL | monthly skim |
| Venues: NeurIPS, ICML, ICLR, L4DC, CDC, IFAC WC | accepted papers in the method families | per deadline |
| Authors: Bertsekas; Gros & Zanon; Recht; Levine; Hafner (Dreamer); Rawlings/Mayne; Sutton/Barto | new drafts / talks | quarterly |
| GitHub: CleanRL, Stable-Baselines3, Brax, acados, CasADi, TD-MPC2, `mpc-reinforcement-learning` | releases, API shifts that affect experiments/ | quarterly (releases) |

## Topical gaps to monitor (priority)

- **P1** — differentiable-MPC / TD-MPC line (W23): fast-moving; track TD-MPC2 + successors.
- **P1** — Gros-Zanon RL-tuned-MPC line (W20): the convergence thesis's load-bearing evidence.
- **P2** — SSM world models for control (W24 bridge to `post_transformers`): Drama, R2I, S4WM updates.
- **P2** — offline/safe RL (W25): CBF/predictive-safety-filter advances.

## Action triggers

- A new result that *changes a roadmap week's framing* → note in the relevant
  `references/dossiers/*/` and flag in the next audit.
- A library API break affecting `experiments/` → file a tracked GitHub issue.
- A newly-acquirable blocked textbook/paper (see CLAUDE.md "Known Issues") → update the blocker row.
