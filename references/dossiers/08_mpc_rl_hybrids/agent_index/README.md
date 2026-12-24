# MPC + RL Hybrids — Research Synthesis

<!-- AGENT-INDEX: this folder is a self-contained reference for methods that combine model predictive control with reinforcement learning. Read this README first. -->

**Purpose:** Index the primary literature on hybrid MPC+RL methods so future agents grounding control-and-RL reasoning don't have to re-derive the corpus. Designed for dual consumption — humans reading directly and future LLM agents grounding adjacent project work in this literature.
**Primary intended consumer:** future Claude Code / LLM agents working in `rl_and_control/` adjacent material (worksheet 8 of `evidence_matrix.md`, the synthesis essay at `notes/rl_mpc_synthesis.md`, course-curriculum material that touches on TD-MPC or safe-RL-by-MPC).
**Self-containedness guarantee:** this folder has no hard dependence on sibling files outside itself. Move it elsewhere and it still works.
**Scope:** 2005-2025; covers the five sub-areas declared in `../research_plan.md` (RL-tuned MPC, TD-MPC family, differentiable MPC, safe-RL-via-MPC, theory bridges).
**Coverage:** 19 entries across 5 topic files; structured 5-bullet entries (Source / Code / Mechanism / Result / Status).
**Last updated:** 2026-12-24.

## ⚠️ Scope boundary

This folder is the **MPC+RL hybrid** method family — methods that explicitly combine *online optimization* (MPC) with a *learned* component (value function, dynamics, cost, policy). It is NOT:

- **Pure model-free RL** (DQN, PPO, SAC, REINFORCE) — see `../02_dqn_family/` and `../03_policy_gradient_ac/`.
- **Pure online MPC with no learning** (linear/nonlinear MPC, OSQP/qpOASES/IPOPT/acados/HPIPM) — see `../04_linear_mpc/` and `../05_nonlinear_mpc/`.
- **Model-based RL whose main subject is the learned model** (Dyna, PETS, MBPO, Dreamer) — see `../07_model_based_rl/`. Dyna, MBPO and Dreamer have no online optimization at decision time; PETS runs MPC with the cross-entropy method at every step and is kept there because its contribution is the probabilistic ensemble model. TD-MPC is included here because it runs MPPI at every control step.
- **Decision-aware model learning theory** (MuZero, VAML, VaGraM, value equivalence) — see `../09_decision_aware/`. TD-MPC is cited there too as a decision-aware example; the formal value-equivalence proofs live there.
- **Adaptive control** (MRAC, self-tuning regulators, dual control) — see `../10_adaptive_control/`.

**Cross-vol overlap convention:** when a paper is methodologically relevant to multiple dossiers (e.g., differentiable MPC overlaps with both this folder and `../07_model_based_rl/`), the primary location is by claim_family in `bib_ledger.yml`. **Do NOT duplicate entries across dossiers** — duplicates are tracked here in the scope-boundary callout, not in the synthesis files.

## How this is organized

Sub-section anchors use a per-file letter prefix (`## A1.` in file 01, `## B1.` in file 02, etc.). Lookup recipes in this README reference these anchors.

| File | Topic | When to read |
|---|---|---|
| `01_rl_tuned_mpc.md` | RL-tuned parametric MPC, Gros-Zanon line (anchors A1./A2./A3.) | Looking for "tune MPC parameters with RL signal" papers; closed-loop policy optimization through MPC. |
| `02_td_mpc_family.md` | TD-MPC, LOOP, POLO, MPPI (anchors B1./B2./B3.) | Looking for "MPC with learned terminal value" papers; continuous-control SOTA via planning + value learning. |
| `03_differentiable_mpc.md` | Differentiable MPC, OptNet, cvxpylayers (anchors C1./C2./C3.) | Looking for "backprop through MPC" papers; end-to-end imitation or cost learning through optimization. |
| `04_safe_rl_via_mpc.md` | Robust-MPC safe RL, predictive safety filters (anchors D1./D2.) | Looking for "MPC as safety projection for RL" papers; constraint-guaranteed learning. |
| `05_theory_bridges.md` | Bertsekas Newton method, MPC-MDP equivalence, surveys (anchors E1./E2.) | Looking for theoretical framing of how MPC and RL relate; surveys of the whole family. |

## Lookup recipes

Routes by question type. Each points to a specific file and section anchor.

- **"What's the foundational result that an MPC with a wrong model can still be optimal?"** → `01_rl_tuned_mpc.md` § A1 (Gros & Zanon 2020).
- **"What's the formal equivalence between MDP and OCP optimality criteria?"** → `01_rl_tuned_mpc.md` § A1 (Kordabad, Zanon & Gros 2024).
- **"What's the original TD-MPC paper?"** → `02_td_mpc_family.md` § B1 (Hansen, Wang & Su, ICML 2022).
- **"What's the scaled-up TD-MPC2 system?"** → `02_td_mpc_family.md` § B1 (Hansen, Su & Wang, ICLR 2024).
- **"What predates TD-MPC with the same architecture?"** → `02_td_mpc_family.md` § B2 (LOOP, Sikchi et al. 2022; POLO, Lowrey et al. 2019).
- **"What's MPPI / how does TD-MPC do its inference-time planning?"** → `02_td_mpc_family.md` § B3 (Williams, Aldrich & Theodorou 2015).
- **"How do I backpropagate through an MPC solve?"** → `03_differentiable_mpc.md` § C1 (Amos et al. 2018 NeurIPS).
- **"How do I embed a QP / convex program as a layer in PyTorch?"** → `03_differentiable_mpc.md` § C2 (OptNet 2017; cvxpylayers 2019).
- **"How do I use MPC to make RL safe?"** → `04_safe_rl_via_mpc.md` § D1 (Zanon & Gros 2021) or § D2 (Wabersich & Zeilinger 2021).
- **"What's the Newton's method interpretation of one-step lookahead?"** → `05_theory_bridges.md` § E1 (Bertsekas 2022 AlphaZero monograph; Bertsekas 2024 IFAC).
- **"Where's the modern survey of MPC+RL combinations?"** → `05_theory_bridges.md` § E2 (Reiter et al. 2025).
- **"Was anyone bridging MPC and RL before deep RL?"** → `05_theory_bridges.md` § E2 (Negenborn et al. 2005).
- **"What's MPCritic?"** → `01_rl_tuned_mpc.md` § A3 (Lawrence, Banker & Mesbah 2025).
- **"What's BP-MPC?"** → `01_rl_tuned_mpc.md` § A2 (Zuliani, Balta & Lygeros 2025; arXiv 2023).
- **"Which differentiable-MPC solver can I use today?"** → `03_differentiable_mpc.md` § C3 (status of 2026-12-24).
- **"What's the difference between TD-MPC and LOOP?"** → `02_td_mpc_family.md` § B1-B2 (LOOP introduces Actor Regularized Control; TD-MPC plans in the latent space of its decoder-free TOLD model).

## Glossary

Canonical term + aliases + one-line definition. Resolves ambiguous lookups without forcing the reader to search.

- **MPC** (Model Predictive Control, also Receding Horizon Control): at each timestep, solve an open-loop optimal control problem over a finite horizon, apply only the first control, then re-solve at the next timestep.
- **NMPC** / **EMPC**: nonlinear MPC / economic MPC (cost is a general performance objective, not just tracking error). EMPC is structurally aligned with RL's cumulative-reward objective.
- **TD-MPC**: Hansen-Wang-Su 2022 algorithm; jointly trains latent dynamics, reward, value, and policy by TD targets and plans by MPPI at inference. See `02_td_mpc_family.md` § B1.
- **TOLD** (Task-Oriented Latent Dynamics): TD-MPC's whole learned model, with five parts (encoder, latent dynamics, reward, value, policy) and no decoder. See `02_td_mpc_family.md` § B1.
- **MPPI** (Model Predictive Path Integral): sampling-based MPC using importance-weighted noisy rollouts on GPU. See `02_td_mpc_family.md` § B3 (Williams et al. 2015).
- **Differentiable MPC**: backpropagating through the KKT conditions of the MPC's optimization fixed point to train cost / dynamics / policy end-to-end. See `03_differentiable_mpc.md` § C1.
- **Predictive Safety Filter (PSF)**: a small MPC that changes an RL action as little as possible, so that a predicted backup plan into a verified terminal safe set exists; if no plan is found, the problem is solved again with a shorter horizon, and in the end the terminal safety controller takes over. See `04_safe_rl_via_mpc.md` § D2.
- **Robust MPC safe-RL**: robust linear MPC keeps the closed loop inside its constraints during learning, as long as every new disturbance lies in the estimated uncertainty set. See `04_safe_rl_via_mpc.md` § D1 (Zanon & Gros 2021).
- **Bellman residual**: the difference between the value function on both sides of the Bellman optimality equation. RL-tuned MPC uses it as a learning signal; a small residual does not guarantee a good policy.
- **Newton step on Bellman**: Bertsekas's 2022/2024 framing — one-step lookahead at value function J̃ produces an updated value that is one Newton-method step toward the Bellman fixed point J*. Superlinear convergence is proven in the 2022 book for the one-dimensional linear-quadratic problem and, locally, for finitely many states and controls (Appendix A).
- **Off-line training + on-line play**: Bertsekas's unifying architecture; off-line learns a base policy / cost-to-go, on-line refines it by lookahead. Matches AlphaZero, TD-Gammon, and MPC.

## Verification & limits

- Citations resolved as of 2026-05-17. The current status of each entry is the `status:` field of `../bib_ledger.yml`.
- The Bertsekas 2022 monograph and the 2024 IFAC paper share substantial content; both are listed because each is the canonical citation in its own venue (book vs. conference proceedings).
- TD-MPC2 (ICLR 2024) is a fast-moving system; check `tdmpc2.com` for the latest checkpoint and benchmark numbers — quantitative claims here track the arXiv v2 (March 2024).
- The Reiter et al. survey is published: Annual Reviews in Control 61, 101045 (2026). The notes here were made from the arXiv version of 2025.
- This synthesis is a snapshot. The MPC+RL hybrid field is highly active in 2024-2026; new methods every quarter.

**Independent audit, round 1 (2026-05-17):** A complementary-scope review pass focused on primary-source URLs + venue accuracy. Prior rounds covered none. Findings: 0 dropped, 2 corrected, 4 flagged. CORRECTs: (1) MPCritic venue "AAMAS 2025" → "CDC 2025" (clear factual fix); (2) Bertsekas arXiv 2108.10315 was withdrawn 2023 — entry retains arXiv URL with this audit-trail noting the withdrawal (canonical reference is the 2022 Athena Scientific book). FLAGs deferred to R2: BP-MPC "IEEE TAC 2025" not confirmed on arXiv; LOOP "Best Paper Finalist" not on arXiv; Reiter 2025 ARC acceptance forward-looking; MPPI JGCD vs IJRR journal version. 12/19 entries SPOT-CHECK PASSED on arXiv primaries.

**Independent audit, round 2 (2026-05-17):** Mechanism-completeness pass via meta-audit. Prior rounds: R1 (URLs + venue accuracy). Findings on Topic 08: 0 dropped, 0 corrected, 1 flagged → APPLIED. Sampled entries (Gros-Zanon 2020, TD-MPC, TD-MPC2, Differentiable MPC). FLAG applied inline: Gros-Zanon 2020 mechanism qualified — the specific RL algorithm classes (Q-learning vs policy gradient) and the "minimize Bellman error" tuning criterion are §IV body-level claims; abstract speaks generically of RL function approximation. Now marked `(unverified body claim)`. Recommendation: clean — stop here.

**Independent audit, round 4 (2026-05-18) — R1 deferred FLAGs follow-up:** Direct WebFetch verification of the 4 R1-deferred venue claims. Findings: 2 corrected, 2 sustained. APPLIED CORRECTs: (1) BP-MPC display venue and ledger venue softened — IEEE TAC 2025 acceptance is NOT on arXiv landing for 2312.15521 (no journal-reference field), so claim re-tagged "arXiv 2023 (IEEE TAC acceptance unconfirmed)"; (2) LOOP "Best Paper Finalist" removed from display name and result text — arXiv comments confirm CoRL 2021 only; the Best Paper Finalist claim lives on author pages and is now tagged `(unverified body claim)` rather than asserted. SUSTAINED: Reiter et al. 2025 ARC venue still "to appear, ARC 2026" with existing `(post-2025; recheck)` flag — arXiv has no journal-reference yet but the venue claim is forward-looking, not factually wrong. MPPI JGCD 40(2):344-357 2017 also sustained — arXiv landing doesn't show the journal-ref field but the claim is widely-attested standard citation. Recommendation: clean — stop here for this topic.

## Attribution

Synthesized from a research dossier maintained by the research_toolkit (`~/Claude/research_toolkit/`). URLs link to primary sources (arXiv, GitHub, conference proceedings, Athena Scientific). No local file paths are referenced.
