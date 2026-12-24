# DQN Family — Research Synthesis

<!-- AGENT-INDEX: this folder is a self-contained reference for deep Q-network family algorithms (DQN, Double DQN, Dueling, Prioritized Replay, C51, QR-DQN, IQN, NoisyNet, Rainbow, Ape-X, R2D2). Read this README first. -->

**Purpose:** index the canonical primary sources for deep value-based RL on discrete actions, from the 2013/2015 Atari DQN origin through Rainbow and distributed variants. Designed for dual consumption — humans (reading directly) and future LLM agents (grounding reasoning in this literature).
**Primary intended consumer:** Claude Code / LLM agents grounding RL coursework, lecture notes, code review, or curriculum decisions in primary sources. Secondary consumers: humans working through the rl_and_control curriculum's DQN-family weeks.
**Self-containedness guarantee:** this folder has no hard dependence on sibling files outside itself. Move it elsewhere and it still works.
**Scope:** 2012-2021 primary publications + canonical reference implementations. Discrete-action deep value learning only.
**Coverage:** 18 entries across 3 topic files; structured 5-bullet entries (Source / Code / Mechanism / Result / Status).
**Last updated:** 2026-12-24.

## ⚠️ Scope boundary

This folder covers **deep value-based RL on discrete actions**: the DQN line and its descendants. It does NOT cover:

- **Policy gradient & actor-critic methods** — REINFORCE, A2C, A3C, TRPO, PPO, SAC. See `03_policy_gradient_ac/` for that material.
- **Model-based RL** — Dyna, PETS, MBPO, Dreamer, MuZero (despite MuZero using a DQN-like value head, its model-learning core puts it in `07_model_based_rl/` and decision-aware in `09_decision_aware/`).
- **Continuous-action variants of DQN** — NAF (Normalized Advantage Function), Wire-Fitting, CDQN are out-of-scope; they overlap with policy-gradient territory.
- **Multi-agent Q-learning** — MADDPG, QMIX, VDN; downstream specialization.
- **Offline / batch DQN** — Conservative Q-Learning (CQL), BCQ, IQL, Fitted Q-Iteration. Distinct data-collection axis; covered in offline-RL literature.
- **Tabular Q-learning convergence theory** — Watkins 1989/1992, Tsitsiklis 1994. Sits in `01_tabular_dp/` and adjacent tabular-model-free literature.

**Cross-vol overlap convention:** when an entry is methodologically relevant to multiple research dossiers, pick ONE primary location based on claim_family and reference adjacency. **Do NOT duplicate entries across dossiers.**

## How this is organized

Sub-section anchors use a per-file letter prefix (`## A1.` in file 01, `## B1.` in file 02, `## C1.` in file 03). Lookup recipes below reference these anchors.

| File | Topic | When to read |
|---|---|---|
| `01_origin_and_corrections.md` | Origin DQN (A1) + Double DQN (A2) + Dueling (A3) + Prioritized Replay (A4) | Start here for the foundational DQN line |
| `02_distributional_exploration_integration.md` | Distributional methods (B1: C51, QR-DQN, IQN) + NoisyNet (B2) + Rainbow (B3) | Read for the second wave of DQN refinements |
| `03_benchmarks_scaling_pedagogy.md` | ALE benchmark (C1) + Ape-X / R2D2 distributed scaling (C2) + reproducibility + reference implementations + textbook (C3) | Read for evaluation protocol, distributed scaling, and reproducibility |

## Lookup recipes

Routes by question type. Each points to a specific file and section anchor.

- **"What's the original DQN paper?"** → `01_origin_and_corrections.md` § A1 (Mnih et al. 2013 *Playing Atari with Deep Reinforcement Learning*; arXiv:1312.5602). For the scaled Nature version, same § A1 (Mnih et al. 2015).
- **"Where did experience replay + target network come from?"** → `01_origin_and_corrections.md` § A1 — experience replay in deep Q-learning comes from Mnih 2013, the separate target network from Mnih 2015.
- **"How do I correct Q-overestimation in DQN?"** → `01_origin_and_corrections.md` § A2 (Double DQN, van Hasselt et al. 2016). Decouples action selection from action evaluation in the bootstrap target.
- **"What's the dueling architecture?"** → `01_origin_and_corrections.md` § A3 (Wang et al. 2016). Factors Q into V(s) + A(s,a).
- **"How does prioritized replay work?"** → `01_origin_and_corrections.md` § A4 (Schaul et al. 2016). Samples transitions by TD-error magnitude with importance-sampling correction.
- **"What's distributional RL? Where's C51?"** → `02_distributional_exploration_integration.md` § B1 (Bellemare et al. 2017). Learn the return distribution as a 51-atom categorical instead of a scalar mean.
- **"How does QR-DQN differ from C51?"** → `02_distributional_exploration_integration.md` § B1 (Dabney et al. 2018, AAAI). Learns quantiles via the Wasserstein-minimizing quantile-regression loss; removes the fixed support range.
- **"What's IQN?"** → `02_distributional_exploration_integration.md` § B1 (Dabney et al. 2018, ICML). Implicit-quantile network conditioned on a sampled tau ∈ U[0,1].
- **"How does NoisyNet replace epsilon-greedy?"** → `02_distributional_exploration_integration.md` § B2 (Fortunato et al. 2018). Adds learned Gaussian noise to network weights; perturbation strength itself trained via gradient descent.
- **"What's Rainbow? What does it combine?"** → `02_distributional_exploration_integration.md` § B3 (Hessel et al. 2018). Integrates 6 extensions: Double, Dueling, Prioritized, multi-step, C51, NoisyNet.
- **"Which DQN extension matters most in Rainbow?"** → `02_distributional_exploration_integration.md` § B3 — see Rainbow ablation; prioritized replay and multi-step removal cause the largest median-score drops.
- **"What's the Arcade Learning Environment?"** → `03_benchmarks_scaling_pedagogy.md` § C1 (Bellemare et al. 2013, JAIR).
- **"What are sticky actions? Why use them?"** → `03_benchmarks_scaling_pedagogy.md` § C1 (Machado et al. 2018). Stochastic action-repeat that breaks memorization-based exploits.
- **"How does distributed DQN scale? What's Ape-X?"** → `03_benchmarks_scaling_pedagogy.md` § C2 (Horgan et al. 2018). Actor/learner separation with distributed prioritized replay.
- **"What's R2D2?"** → `03_benchmarks_scaling_pedagogy.md` § C2 (Kapturowski et al. 2019). Recurrent (LSTM) Q-network on top of the Ape-X architecture, with burn-in for hidden-state staleness.
- **"What library should I use to run DQN/Rainbow?"** → `03_benchmarks_scaling_pedagogy.md` § C3 — Dopamine (Google research framework, JAX/TF) or Stable-Baselines3 (PyTorch practitioner standard).
- **"Why are deep-RL results so hard to reproduce?"** → `03_benchmarks_scaling_pedagogy.md` § C3 (Henderson et al. 2018).
- **"Where's DQN in Sutton & Barto?"** → `03_benchmarks_scaling_pedagogy.md` § C3 (Sutton & Barto 2018). Chapter 9 = value FA; Chapter 11 = off-policy + deadly triad; §16.5 = DQN case study.

## Glossary

- **ALE** (Arcade Learning Environment): Stella-emulator-based RL interface to hundreds of Atari 2600 games, of which 57 are the usual benchmark set. Bellemare et al. (2013, JAIR).
- **Atari-57**: the conventional 57-game subset of ALE, used since 2015 (for example in the Dueling paper).
- **C51**: the original distributional DQN, predicting a categorical distribution over 51 atoms. Bellemare et al. (2017). Name from the atom count.
- **Deadly triad**: function approximation + off-policy + bootstrapping. The configuration in which value-based RL is known to potentially diverge. Sutton & Barto Ch 11.
- **Double DQN**: DQN variant that uses the online network for action selection but the target network for action evaluation in the bootstrap target. Reduces maximization bias. van Hasselt et al. (2016).
- **DQN**: Deep Q-Network. The Mnih architecture for off-policy Q-learning from pixels: a CNN with experience replay (2013), to which the 2015 version adds a target network.
- **Dueling DQN**: architectural variant that factors Q(s,a) = V(s) + A(s,a). Wang et al. (2016).
- **Experience replay**: storing past transitions in a buffer and sampling minibatches for gradient updates. Decorrelates updates, makes off-policy DQN tractable.
- **IQN** (Implicit Quantile Network): distributional method conditioned on a sampled quantile fraction tau ∈ U[0,1]. Dabney et al. (2018, ICML).
- **NoisyNet**: parameter-space exploration via learned Gaussian noise on network weights. Fortunato et al. (2018).
- **Prioritized Replay**: replay sampling weighted by absolute TD error with importance-sampling correction. Schaul et al. (2016).
- **QR-DQN** (Quantile-Regression DQN): distributional variant learning a set of quantiles via the QR loss. Dabney et al. (2018, AAAI).
- **Rainbow**: the integrated 6-extension DQN agent: Double + Dueling + Prioritized + multi-step + C51 + NoisyNet. Hessel et al. (2018).
- **Sticky actions**: stochasticity protocol where the previous action repeats with 25% probability. Breaks memorization-based exploits. Machado et al. (2018).
- **Target network**: a periodically-updated copy of the Q-network used in the bootstrap target. Stabilizes deep Q-learning.

## Verification & limits

- Citations resolved as of 2026-05-17.
- The current status of each entry is the `status:` field of `../bib_ledger.yml`; `/dossier-audit` upgrades an entry to `verified` after confirmation against the primary source.
- This synthesis is a snapshot of the DQN-family canon through ~2021. Subsequent variants (BBF, MEME, beyond-Rainbow scaling work) are deliberately out-of-scope; they extend the family but their canonical status is still settling.

**Independent audit, round 1 (2026-05-17):** A complementary-scope review
pass focused on primary-source URLs + venue accuracy. Prior rounds covered
none. Findings: 0 dropped, 1 corrected, 0 flagged (1 paywall observation
on Mnih 2015 Nature — expected, no action). The CORRECT swapped Mnih
2013's venue from "NeurIPS Deep Learning Workshop 2013" to "NIPS Deep
Learning Workshop 2013" (NIPS was renamed to NeurIPS in 2018; the 2013
workshop was officially NIPS). 18/18 entries spot-check passed against
arXiv / JAIR / JMLR / OpenReview sources. Recommendation: clean — stop
here for this focus. Next-round candidate: claim-level body-text
verification of the "X of Y Atari games" claims (e.g. Wang 2016 Dueling,
Kapturowski 2019 R2D2) currently flagged as unverified body claims.

**Independent audit, round 2 (2026-05-17):** Mechanism-completeness pass via meta-audit covering all 10 topics. Prior rounds: R1 (URLs + venue accuracy). Findings on Topic 02: 0 dropped, 0 corrected, 0 flagged. Sampled entries (PER, NoisyNet, Rainbow): all mechanism descriptions verified against abstracts. PER's "41 of 49 games" SOTA claim confirmed verbatim in abstract; NoisyNet & Rainbow mechanism specifics are body-level but uncontradicted. Recommendation: clean — stop here.

## Attribution

Synthesized from a research dossier maintained by the research_toolkit (`~/Claude/research_toolkit/`). URLs link to primary sources (arXiv, JAIR, Nature, JMLR, OpenReview, GitHub). No local file paths are referenced.
