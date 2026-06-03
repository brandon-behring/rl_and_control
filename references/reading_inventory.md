# Reading Inventory — owned vs. missing, per week

Cross-references every week's `roadmap.md` readings against what is **actually on this
machine**, so the acquisition list reflects reality rather than a stale curation.

**Audited 2026-06-02** via the research-kb toolkit (`research_kb_list_sources` / `stats`
/ `search` / `literature_review`) + filesystem enumeration of the book stores
(`~/Claude/research-kb/fixtures/library_books/<topic>/` and `fixtures/textbooks/`,
`~/Downloads`). Every "owned" textbook below was page-count-verified with `pdfinfo`
(complete books, not partial scans).

## Bottom line

- **The control/RL curriculum is essentially fully provisioned from owned material.**
- **The only genuine *book* gap is Week 14 (nonlinear control):** Khalil / Sastry /
  Kellett-Braun are absent. Even there, owned **Slotine** + **Sontag** + **Åström-Murray**
  nonlinear sections + the free **ETH-Zürich notes** cover most of it; the chosen clean
  modern primary to acquire is **Kellett & Braun (Princeton 2023, ~$45)**, with **Sastry**
  (Springer) as a peer.
- **Week 17 (adaptive)** lists Åström-Wittenmark (absent) but is fully covered by owned
  **Ioannou-Sun** (×2) + Liu/Jiang ADP.
- **Per-week papers** are fetched just-in-time; W1–13's are already on disk under
  `rl_and_control/*.pdf`; W20–26's (Gros-Zanon, Dyna/PETS/MBPO, PlaNet/Dreamer, TD-MPC,
  Drama/R2I/S4WM, IQL/CQL, CLF/CBF, JEPA) are arXiv-fetchable when reached.

Paths below are relative to `~/Claude/research-kb/fixtures/` unless noted. `[KB]` = also
indexed/searchable in research-kb. Page counts from `pdfinfo`.

## Part I — RL foundations (W1–10)

| Wk | Topic | Key book readings | On disk? |
|----|-------|-------------------|----------|
| 1 | MDPs & DP | Sutton/Barto Ch 3–4; Bertsekas *Course in RL* Ch 1 | ✅ `library_books/reinforcement_learning/sutton_barto_rl_intro_2e_2018.pdf` (548p) [KB]; `…/bertsekas_course_in_rl_2e_2025.pdf` (521p) [KB] |
| 2 | VI/PI/async DP | Sutton/Barto Ch 4; Bertsekas Ch 1.3 | ✅ same |
| 3 | Monte Carlo | Sutton/Barto Ch 5; Bertsekas Ch 2.1 | ✅ same |
| 4 | TD / SARSA / Q | Sutton/Barto Ch 6–7; Watkins 1992 | ✅ books; paper `rl_and_control/watkins_qlearning_1992.pdf` |
| 5 | Function approx / deadly triad | Sutton/Barto Ch 9, 11; Baird 1995 | ✅ books; Baird cited (verified URL) |
| 6 | DQN family | Mnih 2015; Double/Dueling/PER/Rainbow | papers — JIT (cited, verified) |
| 7 | Policy gradient | Williams 1992; Sutton 2000; S/B Ch 13 | ✅ book; papers `sutton_pg_1999.pdf`, `kakade_npg_2001.pdf` |
| 8 | AC / GAE / PPO / TRPO | Konda-Tsitsiklis 2000; TRPO; GAE; PPO | paper `konda_actorcritic_2000.pdf`; rest cited/verified |
| 9 | Off-policy continuous | DDPG; TD3; SAC; DPG | papers — JIT (cited, verified) |
| 10 | RL robotics survey | Lee/Miki/Radosavovic/Kaufmann/Degrave | acquired (CLAUDE.md); arXiv/Nature OA |

## Part II — Control theory (W11–18)

| Wk | Topic | Key book readings | On disk? |
|----|-------|-------------------|----------|
| 11 | State-space / TFs | Åström/Murray Ch 2–3, 8; Hespanha notes; python-control docs | ✅ `textbooks/feedback_systems_astrom_murray_2020.pdf` (573p) [KB]; Hespanha notes + python-control docs free online |
| 12 | Stability / ctrb / obsv | Åström/Murray Ch 4–5; Sontag Ch 3–4; Chen Ch 5–6 | ✅ Åström-Murray; `textbooks/sontag_mathematical_control_theory_1998.pdf` (544p) [KB]; `library_books/…Chen - Linear System Theory and Design…(1999).pdf` (350p) |
| 13 | LQR / LQG | Lewis/Vrabie/Syrmos Ch 3–4; Hespanha notes; Kalman 1960; Doyle 1978 | ✅ `library_books/lewis_vrabie_syrmos_optimal_control_3e.pdf` (553p); papers `kalman_optimal_control_1960.pdf`, `kalman_filtering_1960.pdf`, `doyle_lqg_margins_1978.pdf` |
| **14** | **Nonlinear control** | **Khalil; Slotine/Li; Åström/Murray nonlinear** | ⚠️ **Khalil ABSENT** (scan-only). Owned: Slotine `~/Downloads/Applied Nonlinear Control…Slotine…(1991).pdf` (476p, *to ingest*); Sontag; Åström-Murray. **Acquire: Kellett & Braun (Princeton 2023, ~$45) primary; Sastry (Springer 1999) peer.** Free: ETH-Zürich NLSC notes |
| 15 | MPC fundamentals | Rawlings/Mayne/Diehl; Mayne 2000; OSQP/CasADi | ✅ `library_books/rawlings_mayne_diehl_mpc_2e.pdf` (821p); solver docs free |
| 16 | Nonlinear / economic MPC | CasADi; acados; economic MPC; Grüne | ✅ Rawlings; Liberzon `library_books/optimization/…Calculus of Variations and Optimal Control…(2012).pdf` (254p); solver docs free |
| 17 | Adaptive control | Åström/Wittenmark; Ioannou/Sun; Annaswamy 2023 | ⚠️ Åström-Wittenmark absent **but covered** by ✅ `library_books/ioannou_sun_robust_adaptive_control.pdf` (834p) + `ioannou_sun_adaptive_control.pdf` (196p) + Liu/Yu-Jiang ADP |
| 18 | Robust control | Doyle/Francis/Tannenbaum; H∞ notes | ✅ `library_books/doyle_francis_tannenbaum_feedback_control.pdf` (219p); Dullerud-Paganini *Robust Control* owned |

## Part III — Convergence (W19–28)

| Wk | Topic | Key book readings | On disk? |
|----|-------|-------------------|----------|
| 19 | DP unification | Bertsekas RL+OC; IFAC 2024; Grüne 2019 | ✅ `library_books/reinforcement_learning/bertsekas_rl_optimal_control_2019.pdf` (268p, draft) + `bertsekas_course_in_rl_2e_2025.pdf` (521p); `rl_and_control/bertsekas_mpc_rl_ifac_2024.pdf` [KB] |
| 20 | RL-tuned MPC (Gros-Zanon) | Gros-Zanon 2020; Kordabad 2024; Reiter survey | papers — JIT (arXiv) |
| 21 | Model-based RL | Dyna; PETS; MBPO; MBRL survey | papers — JIT (arXiv) |
| 22 | World models / decision-aware | PlaNet; DreamerV2/V3; value-aware (VAML) | papers — JIT; ✅ `textbooks/farahmand_vaml_2017.pdf`, `farahmand_itervaml_2018.pdf` |
| 23 | TD-MPC / differentiable MPC | TD-MPC(2); diff-MPC; AC-MPC; BP-MPC | papers — JIT (arXiv) |
| 24 | SSM world models | Drama; R2I; S4WM; Dreamer; post_transformers | papers — JIT; bridges to `post_transformers` repo |
| 25 | Offline / safe RL | Offline survey; IQL/CQL; CLF/CBF; predictive safety | papers — JIT (arXiv) |
| 26 | Representation / arithmetic | JEPA; representation-learning; robotics deploy | papers — JIT; `rl_and_control/lecun_path_ami_2022.pdf` |
| 27 | Capstone | `notes/project_ideas.md` + selected dossier | internal |
| 28 | Research directions | `notes/rl_mpc_synthesis.md` + capstone report | internal |

## Genuinely missing (the entire acquisition need)

| Title | Week | Status | Action |
|-------|------|--------|--------|
| Kellett & Braun, *Introduction to Nonlinear Control* (Princeton 2023, ISBN 9780691240480) | 14 | **ACQUIRED 2026-06-02** | ✅ clean born-digital (verified); ch14 cites it. KB-ingest backlogged (#3, MinerU) |
| Sastry, *Nonlinear Systems* (Springer 1999, ISBN 978-0-387-98513-8) | 14 | **ACQUIRED 2026-06-02** | ⚠️ but a SCAN (no text layer); human-read backup; fetch born-digital SpringerLink PDF for search |
| Khalil, *Nonlinear Systems* 3e (2002) | 14 | scan-only | Optional classic; superseded as primary by Kellett-Braun |
| Isidori / Vidyasagar (nonlinear control) | 14 | absent | Optional enrichment (Kellett-Braun + Sastry + Slotine suffice) |
| Åström-Wittenmark *Adaptive Control* (Dover 2008) | 17 | absent | Optional — owned Ioannou-Sun covers W17 |
| Kirk / Puterman / Stengel / Bryson-Ho / Neuro-DP | 13/16/19/21 | absent | Optional — owned Liberzon/Macki/Troutman/Clarke + Bertsekas cover the content |

**Net genuine purchase outstanding: $0.** Both W14 texts acquired 2026-06-02 (Kellett-Braun clean,
Sastry scan); everything else is owned or free.

## Notes

- **Slotine** was ingested 2026-06-02 (Docling) then **RE-EXTRACTED with MinerU 2026-06-03** (domain
  `reinforcement_learning`, source `a2be75f0`): 911→**1,433 chunks**, formula-gaps **450→0**, **820
  chunks now carry `$$` LaTeX equations**, all embedded. A "sliding mode / feedback linearization"
  search now returns Slotine 5/5 *with the math* — closing the gap the earlier lit-review flagged.
  (The MinerU venv was never absent — only a dangling interpreter symlink from VS Code-snap revision
  churn; fixed durably 2026-06-03 by repointing it to a non-snap CPython-3.12.) **Kellett-Braun**
  (clean) and **Sastry** (scan) were acquired 2026-06-02. **Kellett-Braun was INGESTED via MinerU
  2026-06-03** (source `722218f5`, 2,295 chunks, 1,539 `$$`-LaTeX chunks, 0 gaps, embedded; an ISS /
  converse-Lyapunov search returns it cleanly — the MS-Print-to-PDF / no-ToUnicode prose came through
  fine via MinerU's vision pipeline). **Issue #3 CLOSED.** Sastry (scan) stays human-read-only.
- **Control-theory spine bulk-ingested via MinerU 2026-06-03** (domain `reinforcement_learning`, all
  **whole-book** — the two ~800-pp books did NOT need splitting, refuting the OOM assumption; 10,252 chunks /
  6,792 `$$`-LaTeX, all embedded, KB-wide NULL=0): **Lewis/Vrabie/Syrmos *Optimal Control 3e*** (W13;
  1,937 chunks / 1,327 eq), **Rawlings/Mayne/Diehl *MPC 2e*** (W15–16; 2,948 / 1,616),
  **Ioannou-Sun *Robust Adaptive Control*** (W17; 3,266 / 2,327), **Doyle-Francis-Tannenbaum *Feedback
  Control*** (W18; 696 / 518), **Dullerud-Paganini *Robust Control Theory*** (W18; 1,405 / 1,004). This
  dated entry is the authoritative ingestion record (supersedes any stale per-week `[KB]` table markers).
- **Ingest-status check = DB `sources` title-OR-authors scan, NOT semantic search** (which false-negatived
  Chen and Clarke). Already-ingested (no action): Chen (`dynamical_systems`), Liberzon, Macki-Strauss,
  Troutman, Liu ADP, Yu-Jiang Robust ADP, Lebedev-Cloud, Francis Clarke (`analysis`, 3 parts). Genuinely
  not-on-disk: Neuro-DP. Papers (JIT, not ingested as books): farahmand VAML.
- **Citations extracted 2026-06-03** for all 7 recent control texts (Slotine, Kellett, + the 5) via GROBID
  (~**1,389 citations** after filtering; graph → **28 corpus edges**: 25 textbook→textbook, 3 textbook→paper).
  Per book: Rawlings **417** (111 mis-parsed proposition/example entries filtered out), Slotine 342, Ioannou
  244, Kellett 176, Lewis 156, Doyle-FT 52, **Dullerud 2 — left as-is: it uses per-chapter "Notes and
  References" (not one consolidated bibliography), so GROBID can't aggregate it and a single bib-page slice
  won't help (would need ~8 per-chapter slices; low value)**. **GROBID lessons:** (1) client
  `REQUEST_TIMEOUT=60s` (`grobid_client.py:22`) times out `processFulltextDocument` on 800-pp textbooks
  (Rawlings needs 77s) → bump to ~300s; (2) `processReferences` is NOT a shortcut (same biblStruct list, and
  on a theorem-heavy textbook it mis-parses numbered Propositions/Assumptions as references → filter by
  requiring year/authors); (3) per-chapter-reference books (Dullerud) would need per-chapter slices, rarely worth it.
- **Infra (2026-06-03):** a reboot mid-batch broke BOTH the MinerU venv and research-kb's main `.venv` — same
  VS Code-snap-revision dangling-symlink cause — both repointed to non-snap CPython (durable). Check both
  after any reboot.
- Citations are added to `guides/web/bibliography.bib` and verified just-in-time as each
  chapter is authored (per the per-week playbook) — this inventory tracks *holdings*, not
  citations.
- See `references/books_to_acquire.md` for the full registry (FREE / Already Owned / To Buy).
