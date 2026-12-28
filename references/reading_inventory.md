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
- **The one *book* gap, Week 14 (nonlinear control), is closed:** **Kellett & Braun**
  (Princeton 2023, clean primary) and **Sastry** (Springer, a scan) were acquired
  2026-06-02; Kellett-Braun and Slotine are MinerU-ingested (see Notes).
- **Week 17 (adaptive)** lists Åström-Wittenmark (absent) but is fully covered by owned
  **Ioannou-Sun** *Robust Adaptive Control* + Liu/Jiang ADP. **Sastry-Bodson** (1989) is also on
  disk, as a scan without a text layer, so it is not searchable.
- **Per-week papers** are fetched just-in-time. W1–13's are in research-kb under
  `papers/other/` (the byte-identical repo-root copies were removed 2026-12-05). The key
  W20–25 arXiv readings (Gros-Zanon, PETS/MBPO, PlaNet/Dreamer, TD-MPC, Drama/R2I/S4WM,
  IQL/CQL, Reiter) are already `[in-kb]` in `paper_index.md`; W26's JEPA paper is
  `papers/other/lecun_jepa_2022.pdf`. The non-arXiv W16-21 papers (Grüne 2013/2019,
  DGKF, Dyna) are also in research-kb with text. Seven classics have only a record there, without
  text: Bellman 1957, Howard 1960, Feldbaum, Pontryagin et al. 1962, Bar-Shalom & Tse 1974, Zames
  1981 and Mayne 2014 (checked 2026-12-24).

Paths below are relative to `~/Claude/research-kb/fixtures/` unless noted. `[KB]` = also
indexed/searchable in research-kb. Page counts from `pdfinfo`.

## Part I — RL foundations (W1–10)

| Wk | Topic | Key book readings | On disk? |
|----|-------|-------------------|----------|
| 1 | MDPs & DP | Sutton/Barto Ch 3–4; Bertsekas *Course in RL* Ch 1 | ✅ `library_books/reinforcement_learning/sutton_barto_rl_intro_2e_2018.pdf` (548p) [KB]; `…/bertsekas_course_in_rl_2e_2025.pdf` (521p) [KB] |
| 2 | VI/PI/async DP | Sutton/Barto Ch 4; Bertsekas Ch 1.3 | ✅ same |
| 3 | Monte Carlo | Sutton/Barto Ch 5; Bertsekas Ch 2.1 | ✅ same |
| 4 | TD / SARSA / Q | Sutton/Barto Ch 6–7; Watkins 1992 | ✅ books; paper `papers/other/watkins_qlearning_1992.pdf` |
| 5 | Function approx / deadly triad | Sutton/Barto Ch 9, 11; Baird 1995 | ✅ books; Baird cited (verified URL) |
| 6 | DQN family | Mnih 2015; Double/Dueling/PER/Rainbow | papers — JIT (cited, verified) |
| 7 | Policy gradient | Williams 1992; Sutton 2000; S/B Ch 13 | ✅ book; papers `papers/other/sutton_pg_1999.pdf`, `papers/other/kakade_npg_2001.pdf` |
| 8 | AC / GAE / PPO / TRPO | Konda-Tsitsiklis 2000; TRPO; GAE; PPO | paper `papers/other/konda_actorcritic_2000.pdf`; rest cited/verified |
| 9 | Off-policy continuous | DDPG; TD3; SAC; DPG; Todorov 2006 | papers — JIT (cited, verified); Todorov: valid 8-page PDF at `papers/other/todorov_linearly_solvable_2006.pdf`, not yet ingested (`paper_index` `[downloaded]`); the former repo-root copy of that name was an HTML homepage, removed 2026-12-05 |
| 10 | RL robotics survey | Lee/Miki/Radosavovic/Kaufmann/Degrave | acquired (CLAUDE.md); arXiv/Nature OA |

## Part II — Control theory (W11–18)

| Wk | Topic | Key book readings | On disk? |
|----|-------|-------------------|----------|
| 11 | State-space / TFs | Åström/Murray Ch 2–3, 8; Hespanha notes; python-control docs | ✅ `textbooks/feedback_systems_astrom_murray_2020.pdf` (573p) [KB]; Hespanha notes + python-control docs free online |
| 12 | Stability / ctrb / obsv | Åström/Murray Ch 4–5; Sontag Ch 3–4; Chen Ch 5–6 | ✅ Åström-Murray; `textbooks/sontag_mathematical_control_theory_1998.pdf` (544p) [KB]; `library_books/…Chen - Linear System Theory and Design…(1999).pdf` (350p) |
| 13 | LQR / LQG | Lewis/Vrabie/Syrmos Ch 3–4; Hespanha notes; Kalman 1960; Doyle 1978 | ✅ `library_books/lewis_vrabie_syrmos_optimal_control_3e.pdf` (553p); papers `papers/other/kalman_optimal_control_1960.pdf`, `papers/other/kalman_filtering_1960.pdf`, `doyle_lqg_margins_1978.pdf` |
| **14** | **Nonlinear control** | **Khalil; Slotine/Li; Åström/Murray nonlinear** | ✅ **Kellett & Braun** (primary; acquired 2026-06-02, MinerU-ingested) + Slotine (MinerU re-extracted 2026-06-03) + Sontag + Åström-Murray; Sastry acquired as a scan (human-read only); Khalil scan-only (optional). Free: ETH-Zürich NLSC notes |
| 15 | MPC fundamentals | Rawlings/Mayne/Diehl; Mayne 2000; OSQP/CasADi | ✅ `library_books/rawlings_mayne_diehl_mpc_2e.pdf` (821p); solver docs free |
| 16 | Nonlinear / economic MPC | CasADi; acados; economic MPC; Grüne | ✅ Rawlings; Liberzon `library_books/optimization/…Calculus of Variations and Optimal Control…(2012).pdf` (254p); solver docs free |
| 17 | Adaptive control | Åström/Wittenmark; Ioannou/Sun; Annaswamy 2023 | ⚠️ Åström-Wittenmark absent **but covered** by ✅ `library_books/ioannou_sun_robust_adaptive_control.pdf` (834p) + Liu/Yu-Jiang ADP; also Sastry/Bodson 1989 as `ioannou_sun_adaptive_control.pdf` (misnamed; 196 double-page scans, no text layer) |
| 18 | Robust control | Doyle/Francis/Tannenbaum; H∞ notes | ✅ `library_books/doyle_francis_tannenbaum_feedback_control.pdf` (219p); Dullerud-Paganini *Robust Control* owned |

## Part III — Convergence (W19–28)

| Wk | Topic | Key book readings | On disk? |
|----|-------|-------------------|----------|
| 19 | DP unification | Bertsekas RL+OC; IFAC 2024; Grüne 2019 | ✅ `library_books/reinforcement_learning/bertsekas_rl_optimal_control_2019.pdf` (268p, draft) + `bertsekas_course_in_rl_2e_2025.pdf` (521p); `papers/other/bertsekas_mpc_rl_ifac_2024.pdf` [KB] |
| 20 | RL-tuned MPC (Gros-Zanon) | Gros-Zanon 2020; Kordabad 2024; Reiter survey | papers `[in-kb]` (Gros-Zanon, Reiter) |
| 21 | Model-based RL | Dyna; PETS; MBPO; MBRL survey | PETS, MBPO, Dyna (Sutton 1991) `[in-kb]` |
| 22 | World models / decision-aware | PlaNet; DreamerV2/V3; value-aware (VAML) | PlaNet, Dreamer `[in-kb]`; ✅ `papers/other/farahmand_vaml_2017.pdf`, `papers/other/farahmand_itervaml_2018.pdf` |
| 23 | TD-MPC / differentiable MPC | TD-MPC(2); diff-MPC; AC-MPC; BP-MPC | papers `[in-kb]` |
| 24 | SSM world models | Drama; R2I; S4WM; Dreamer; post_transformers | papers `[in-kb]`; bridges to `post_transformers` repo |
| 25 | Offline / safe RL | Offline survey; IQL/CQL; CLF/CBF; predictive safety | IQL, CQL `[in-kb]`; rest JIT |
| 26 | Representation / arithmetic | JEPA; representation-learning; robotics deploy | `papers/other/lecun_jepa_2022.pdf` (the former repo-root `lecun_path_ami_2022.pdf` was a 146-byte HTML 403 page, removed 2026-12-05) |
| 27 | Capstone | `notes/project_ideas.md` + selected dossier | internal |
| 28 | Research directions | `notes/rl_mpc_synthesis.md` + capstone report | internal |

## Genuinely missing (the entire acquisition need)

| Title | Week | Status | Action |
|-------|------|--------|--------|
| Kellett & Braun, *Introduction to Nonlinear Control* (Princeton 2023, ISBN 9780691240480) | 14 | **ACQUIRED 2026-06-02** | ✅ clean born-digital (verified); ch14 cites it. MinerU-ingested 2026-06-03 (source `722218f5`; #3 closed) |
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
