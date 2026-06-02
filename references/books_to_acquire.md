# Books to Acquire

Complete book reference for the RL and Control Theory curriculum.
Organized by availability and priority.

**Last updated**: 2026-06-02

> **On-disk audit (2026-06-02).** A full machine inventory (research-kb toolkit + filesystem,
> page-count-verified) shows the control/RL curriculum is **essentially fully owned** — see the
> per-week matrix in [`reading_inventory.md`](reading_inventory.md). The genuine acquisition
> collapses to **one book (~$45): Kellett & Braun for Week 14**; everything previously listed as
> a buy (Bertsekas *RL+OC* 2019, Lewis, Rawlings, Ioannou-Sun, Slotine, …) is on disk. The FREE
> entries below are also already downloaded under `research-kb/fixtures/`.

**Status key**: `[owned]` on disk / in research-kb | `[free]` free PDF available | `[to-buy]` must purchase

---

## Priority Key

| Priority | Meaning | Action |
|----------|---------|--------|
| **P1** | Blocks primary curriculum weeks | Acquire immediately |
| **P2** | Needed for specific weeks or enrichment | Acquire before reaching the relevant week |
| **P3** | Background enrichment | Nice-to-have |

---

## FREE -- Download Now

### Reinforcement Learning: An Introduction

| Field | Value |
|-------|-------|
| **Authors** | Richard S. Sutton, Andrew G. Barto |
| **Edition** | 2nd edition |
| **Publisher** | MIT Press |
| **Year** | 2018 |
| **ISBN-13** | 978-0-262-03924-6 |
| **Priority** | **P1** |
| **Status** | `[owned]` already in research-kb |
| **Free PDF** | http://incompleteideas.net/book/the-book-2nd.html |
| **Why needed** | THE canonical RL textbook. Covers bandits, MDPs, TD learning, policy gradient, function approximation. Every RL week references this. |
| **Relevant weeks** | 1--10 |

### A Course in Reinforcement Learning

| Field | Value |
|-------|-------|
| **Authors** | Dimitri P. Bertsekas |
| **Edition** | 2nd edition |
| **Publisher** | Athena Scientific |
| **Year** | 2025 |
| **Priority** | **P1** |
| **Status** | `[free]` |
| **Free PDF** | https://www.mit.edu/~dimitrib/RLCOURSECOMPLETE%202ndEDITION.pdf |
| **Why needed** | Mathematical companion to Sutton/Barto. Rigorous treatment of Bellman equations, contraction mappings, convergence proofs. Bertsekas brings the optimization perspective that Sutton/Barto intentionally omits. |
| **Relevant weeks** | 1--10 |

### Lessons from AlphaZero for Optimal, Model Predictive, and Adaptive Control

| Field | Value |
|-------|-------|
| **Authors** | Dimitri P. Bertsekas |
| **Edition** | 1st edition |
| **Publisher** | Athena Scientific |
| **Year** | 2022 |
| **ISBN-13** | 978-1-886529-17-5 |
| **Priority** | **P2** |
| **Status** | `[free]` |
| **Free PDF** | https://web.mit.edu/dimitrib/www/LessonsfromAlphazero.pdf |
| **Why needed** | Bridges MCTS/AlphaZero planning with MPC and adaptive control. Key reference for the RL-control unification weeks. |
| **Relevant weeks** | 19 |

### Abstract Dynamic Programming

| Field | Value |
|-------|-------|
| **Authors** | Dimitri P. Bertsekas |
| **Edition** | 3rd edition |
| **Publisher** | Athena Scientific |
| **Year** | 2022 |
| **ISBN-13** | 978-1-886529-47-2 |
| **Priority** | **P3** |
| **Status** | `[free]` |
| **Free PDF** | http://www.mit.edu/~dimitrib/AbstractDP_ED3_TEXT_2021.pdf |
| **Why needed** | Broadest treatment of DP: semicontractive models, total cost problems, abstract operator theory. Enrichment for anyone wanting the deepest mathematical foundations. |
| **Relevant weeks** | Enrichment |

### Model Predictive Control: Theory, Computation, and Design

| Field | Value |
|-------|-------|
| **Authors** | James B. Rawlings, David Q. Mayne, Moritz M. Diehl |
| **Edition** | 2nd edition |
| **Publisher** | Nob Hill Publishing |
| **Year** | 2022 |
| **ISBN-13** | 978-0-975937-78-5 |
| **Priority** | **P1** |
| **Status** | `[free]` |
| **Free PDF** | https://sites.engineering.ucsb.edu/~jbraw/mpc/MPC-book-2nd-edition-5th-printing.pdf |
| **Why needed** | Definitive MPC textbook. Covers stability guarantees, recursive feasibility, robust MPC, economic MPC. Essential for understanding how control theory solves the planning problem that RL approximates. |
| **Relevant weeks** | 15--16 |

### Optimal Control

| Field | Value |
|-------|-------|
| **Authors** | Frank L. Lewis, Draguna Vrabie, Vassilis L. Syrmos |
| **Edition** | 3rd edition |
| **Publisher** | Wiley |
| **Year** | 2012 |
| **ISBN-13** | 978-0-470-63349-6 |
| **Priority** | **P1** |
| **Status** | `[free]` |
| **Free PDF** | https://lewisgroup.uta.edu/FL%20books/Lewis%20optimal%20control%203rd%20edition%202012.pdf |
| **Why needed** | Comprehensive optimal control: LQR, LQG, Pontryagin maximum principle, HJB equation. Direct bridge between control-theoretic and RL formulations of the same problems. |
| **Relevant weeks** | 13 |

### Feedback Systems: An Introduction for Scientists and Engineers

| Field | Value |
|-------|-------|
| **Authors** | Karl Johan Astrom, Richard M. Murray |
| **Edition** | 2nd edition |
| **Publisher** | Princeton University Press |
| **Year** | 2021 |
| **ISBN-13** | 978-0-691-13576-2 |
| **Priority** | **P1** |
| **Status** | `[free]` VERIFY if already in research-kb |
| **Free PDF** | https://www.cds.caltech.edu/~murray/books/AM08/pdf/am08-complete_04Mar10.pdf |
| **Why needed** | First principles of feedback: stability, frequency response, robustness, PID. Foundation for everything in the control half of the curriculum. |
| **Relevant weeks** | 11--12 |

### Feedback Control Theory

| Field | Value |
|-------|-------|
| **Authors** | John C. Doyle, Bruce A. Francis, Allen R. Tannenbaum |
| **Edition** | 1st edition |
| **Publisher** | Macmillan |
| **Year** | 1992 |
| **ISBN-13** | 978-0-02-330011-0 |
| **Priority** | **P2** |
| **Status** | `[free]` |
| **Free PDF** | https://www.control.utoronto.ca/people/profs/francis/dft.pdf |
| **Why needed** | Concise treatment of H-infinity, small gain theorem, robust stability. Bridge to modern robust control without the full Zhou/Doyle/Glover weight. |
| **Relevant weeks** | 18 |

### Calculus of Variations and Optimal Control Theory

| Field | Value |
|-------|-------|
| **Authors** | Daniel Liberzon |
| **Publisher** | UIUC lecture notes |
| **Priority** | **P2** |
| **Status** | `[free]` |
| **Free PDF** | https://liberzon.csl.illinois.edu/teaching/cvoc.pdf |
| **Why needed** | Clean derivation of Euler-Lagrange, Pontryagin, and HJB from first principles. Supplements the optimal control week with rigorous variational foundations. |
| **Relevant weeks** | 13 (supplement) |

### Adaptive Control: Stability, Convergence, and Robustness

| Field | Value |
|-------|-------|
| **Authors** | Petros A. Ioannou, Jing Sun |
| **Publisher** | Originally Prentice Hall |
| **Year** | 1996 |
| **Priority** | **P2** |
| **Status** | `[free]` |
| **Free PDF** | https://my.ece.utah.edu/~bodson/acscr/acscr.pdf |
| **Why needed** | Systematic treatment of MRAC, self-tuning regulators, Lyapunov-based adaptive laws. The adaptive control chapter depends on this. |
| **Relevant weeks** | 17 |

### Robust Adaptive Control

| Field | Value |
|-------|-------|
| **Authors** | Petros A. Ioannou, Jing Sun |
| **Publisher** | Prentice Hall |
| **Priority** | **P3** |
| **Status** | `[free]` |
| **Free PDF** | https://flyingv.ucsd.edu/krstic/teaching/282/ioannousun.pdf |
| **Why needed** | Extended treatment focusing on robustness modifications: dead-zone, sigma-modification, projection. Supplements the main Ioannou/Sun text. |
| **Relevant weeks** | 17 (supplement) |

### Algorithms for Reinforcement Learning

| Field | Value |
|-------|-------|
| **Authors** | Csaba Szepesvari |
| **Publisher** | Morgan & Claypool |
| **Year** | 2010 |
| **ISBN-13** | 978-1-608454-92-1 |
| **Priority** | **P2** |
| **Status** | `[free]` |
| **Free PDF** | https://sites.ualberta.ca/~szepesva/papers/RLAlgsInMDPs.pdf |
| **Why needed** | Compact, mathematical treatment of RL algorithms. Convergence proofs for TD, Q-learning, policy gradient in ~100 pages. Good second reference after Sutton/Barto. |
| **Relevant weeks** | 1--10 (mathematical RL) |

### Algorithms for Decision Making

| Field | Value |
|-------|-------|
| **Authors** | Mykel J. Kochenderfer, Tim A. Wheeler |
| **Publisher** | MIT Press |
| **Year** | 2022 |
| **Priority** | **P2** |
| **Status** | `[free]` web-only |
| **Free URL** | https://algorithmsbook.com/ |
| **Why needed** | Broad coverage: MDPs, POMDPs, game theory, multiagent. Excellent Julia code examples. Bridges decision theory and RL. |
| **Relevant weeks** | 1--2, enrichment |

### Underactuated Robotics

| Field | Value |
|-------|-------|
| **Authors** | Russ Tedrake |
| **Publisher** | MIT (course notes) |
| **Priority** | **P2** |
| **Status** | `[free]` web-only |
| **Free URL** | https://underactuated.csail.mit.edu/ |
| **Why needed** | Trajectory optimization, LQR, Lyapunov analysis applied to real robotic systems. THE bridge course between control theory and RL, with interactive notebooks. |
| **Relevant weeks** | 11--16 (bridge course) |

---

## Already Owned (in research-kb)

Verified on disk 2026-06-02 (page counts via `pdfinfo`). Paths relative to
`~/Claude/research-kb/fixtures/` unless noted. Full per-week mapping: [`reading_inventory.md`](reading_inventory.md).

| Title (pages) | Authors | On-disk location |
|-------|---------|------|
| Reinforcement Learning: An Introduction 2e (548p) | Sutton, Barto | `library_books/reinforcement_learning/sutton_barto_rl_intro_2e_2018.pdf` |
| A Course in Reinforcement Learning 2e (2025, 521p) | Bertsekas | `library_books/reinforcement_learning/bertsekas_course_in_rl_2e_2025.pdf` |
| Reinforcement Learning and Optimal Control (2019 draft, 268p) | Bertsekas | `library_books/reinforcement_learning/bertsekas_rl_optimal_control_2019.pdf` |
| Dynamic Programming and Optimal Control, Vol I (281p) | Bertsekas | `library_books/reinforcement_learning/bertsekas_dynamic_programming_vol1_2005.pdf` |
| Abstract Dynamic Programming 3e; Lessons from AlphaZero | Bertsekas | `library_books/reinforcement_learning/bertsekas_{abstract_dp_3e,lessons_from_alphazero}.pdf` |
| Algorithms for Reinforcement Learning (98p) | Szepesvári | `library_books/reinforcement_learning/szepesvari_algorithms_for_rl.pdf` |
| Feedback Systems 2e (573p) | Åström, Murray | `textbooks/feedback_systems_astrom_murray_2020.pdf` |
| Mathematical Control Theory (1998, 544p) | Sontag | `textbooks/sontag_mathematical_control_theory_1998.pdf` |
| Linear System Theory and Design (1999, 350p) | Chen | `library_books/…Chen - Linear System Theory and Design…(1999).pdf` |
| Optimal Control 3e (553p) | Lewis, Vrabie, Syrmos | `library_books/lewis_vrabie_syrmos_optimal_control_3e.pdf` |
| Model Predictive Control 2e (821p) | Rawlings, Mayne, Diehl | `library_books/rawlings_mayne_diehl_mpc_2e.pdf` |
| Robust Adaptive Control (834p) + Adaptive Control (196p) | Ioannou, Sun | `library_books/ioannou_sun_{robust_adaptive_control,adaptive_control}.pdf` |
| Feedback Control Theory (219p) | Doyle, Francis, Tannenbaum | `library_books/doyle_francis_tannenbaum_feedback_control.pdf` |
| Calculus of Variations and Optimal Control (254p) | Liberzon | `library_books/optimization/…Liberzon…(2012).pdf` |
| Applied Nonlinear Control (1991, 476p) | Slotine, Li | `~/Downloads/Applied Nonlinear Control…Slotine…(1991).pdf` *(queued for KB ingestion)* |
| A Course in Robust Control Theory | Dullerud, Paganini | `library_books/…Dullerud…(2010).pdf` |
| Nonlinear Dynamics and Chaos | Strogatz | `library_books/…Strogatz…(2018).pdf` |
| Adaptive DP (Liu); Robust ADP (Yu-Jiang); Machine Learning Control (Duriez/Brunton/Noack) | various | `library_books/…` |

---

## To Buy — the genuine acquisition (≈ $45)

The 2026-06-02 on-disk audit ([`reading_inventory.md`](reading_inventory.md)) shows the curriculum
is essentially fully provisioned from owned material. **The only genuine book gap is Week 14
(nonlinear control):** Khalil circulates only as a scan, and a clean modern primary + a peer are
absent. (Bertsekas *RL and Optimal Control* 2019 — previously listed here as a ~$90 P1 buy — is
**owned**; see "Already Owned".)

### Introduction to Nonlinear Control — W14 primary, ACQUIRE

| Field | Value |
|-------|-------|
| **Authors** | Christopher M. Kellett, Philipp Braun |
| **Title** | Introduction to Nonlinear Control: Stability, Control Design, and Estimation |
| **Publisher** | Princeton University Press |
| **Year** | 2023 |
| **ISBN-13** | 9780691240480 |
| **Est. Cost** | **~$45 (clean PDF ebook)** |
| **Priority** | **P1 — the one genuine buy** |
| **Why needed** | Clean modern replacement for the scan-only Khalil. Dedicated Lyapunov / feedback-linearization / sliding-mode chapters + ISS, adaptive, MPC, observers; pairs with the MPC/RL weeks ahead. |
| **Relevant weeks** | 14 (primary) |

### Nonlinear Systems: Analysis, Stability, and Control — W14 peer, ACQUIRE

| Field | Value |
|-------|-------|
| **Authors** | Shankar Sastry |
| **Publisher** | Springer (Interdisciplinary Applied Mathematics 10) |
| **Year** | 1999 |
| **ISBN-13** | 978-0-387-98513-8 (SpringerLink DOI 10.1007/978-1-4757-3108-8) |
| **Est. Cost** | free with institutional/library access (SpringerLink), else ~$70 |
| **Priority** | **P1 — peer** |
| **Why needed** | The classic Khalil peer: rigorous geometric nonlinear control (Lyapunov, feedback linearization, sliding mode, zero dynamics). Clean Springer ebook. Not on disk. |
| **Relevant weeks** | 14 (peer) |

---

## Optional — classics whose content is already owned (no purchase needed)

Each below is a fine classic, but the curriculum's need is already met by an owned text (see
"Already Owned" / [`reading_inventory.md`](reading_inventory.md)). Listed for reference; acquire
only if you specifically want that treatment.

| Title | Author(s) | ISBN-13 | Wk | Owned substitute |
|-------|-----------|---------|----|------------------|
| Nonlinear Systems 3e (2002) — *scan-only* | Khalil | 978-0-13-067389-3 | 14 | Superseded as primary by Kellett-Braun (clean); owned Slotine + Sontag |
| Applied Nonlinear Control (1991) | Slotine, Li | 978-0-13-040890-7 | 14 | **Owned** (`~/Downloads`, queued for KB ingestion) |
| Adaptive Control (Dover 2008) | Åström, Wittenmark | 978-0-486-46278-3 | 17 | Owned Ioannou-Sun (×2) + Liu / Yu-Jiang ADP |
| Optimal Control Theory (Dover 2004) | Kirk | 978-0-486-43484-1 | 13/16 | Owned Liberzon + Macki-Strauss + Troutman + Francis Clarke |
| Optimal Control and Estimation (Dover 1994) | Stengel | 978-0-486-68200-6 | 13 | Owned Lewis + Åström-Murray (LQG / Kalman) |
| Markov Decision Processes (Wiley 2005) | Puterman | 978-0-471-72782-8 | 1–2 | Owned Bertsekas *Course in RL* + DP&OC Vol I |
| Neuro-Dynamic Programming (1996) | Bertsekas, Tsitsiklis | 978-1-886529-10-6 | enrich | Owned Bertsekas *RL+OC* + *A Course in RL* |
| Robust and Optimal Control (1996) / Essentials of Robust Control (1998) | Zhou, Doyle, (Glover) | 978-0-13-456567-5 / 978-0-13-790874-1 | 18 | Owned Dullerud-Paganini + Doyle-Francis-Tannenbaum |

---

## Acquisition Order

The on-disk audit (2026-06-02) collapsed the buy-list to essentially one book:

1. **Now (free / already owned):** all FREE downloads + the "Already Owned" set — the entire
   W1–13, W15–28 book spine is in hand (see [`reading_inventory.md`](reading_inventory.md)).
2. **Before W14:** **Kellett & Braun, *Introduction to Nonlinear Control*** (~$45, clean ebook) —
   the one genuine purchase. Optionally **Sastry** (free via SpringerLink/library, else ~$70).
3. **As wanted (optional):** the classics in the "Optional" table above — none required
   (substitutes owned).

---

## Cost Summary

| Category | Items | Cost |
|----------|-------|------|
| Free / already owned (verified on disk 2026-06-02) | 30+ | $0 |
| **To buy — W14 nonlinear control (Kellett-Braun)** | **1** | **≈ $45** |
| W14 peer (Sastry) | 1 | $0 with library access, else ~$70 |
| Optional classics (substitutes owned) | 8 | $0 needed |
| **Genuine must-buy** | **1** | **≈ $45** |

_Was ~$570 / 10 books before the audit; the overlap with the owned library was the difference._
