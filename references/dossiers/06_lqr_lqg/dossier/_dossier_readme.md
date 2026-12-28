# Dossier — Linear Quadratic Regulator (LQR) and LQG Control

Compiled: 2026-05-17
Source ledger: [`../bib_ledger.yml`](../bib_ledger.yml)
Research plan: [`../research_plan.md`](../research_plan.md)

## Stats

- Total entries: **17**
- Topic files: 4

## Entries per claim_family

| claim_family | count |
|---|---|
| foundation | 5 |
| algorithm | 2 |
| rl_benchmark | 6 |
| pedagogy | 4 |

## Topic files

| File | Sub-sections | Entries |
|---|---|---|
| [`01_foundations_classical_lqr_lqg.md`](01_foundations_classical_lqr_lqg.md) | A1 LQR origin · A2 Kalman filter (discrete + Kalman-Bucy) · A3 LQG / separation principle · A4 Margins of LQG | 5 |
| [`02_riccati_algorithms.md`](02_riccati_algorithms.md) | B1 Schur ARE solver · B2 System level synthesis | 2 |
| [`03_lqr_rl_benchmark.md`](03_lqr_rl_benchmark.md) | C1 Survey / framing · C2 Model-based sample complexity · C3 Policy gradient on LQR · C4 Lower bounds | 6 |
| [`04_textbook_canon.md`](04_textbook_canon.md) | D1 Kwakernaak / Anderson-Moore · D2 Lewis / Bertsekas | 4 |

## Status note

The current status of each entry is the `status:` field of `../bib_ledger.yml`.
The audit phase (`/dossier-audit`) upgrades an entry to `status: verified` after
confirmation against the primary source.

Two entries (`kalman1961control`, `kwakernaak1972linear`) lack DOIs and
canonical arXiv handles — `kalman1961control` is the Boletín de la
Sociedad Matemática Mexicana paper (Mexican mathematical society
journal, pre-DOI era); `kwakernaak1972linear` is a 1972 Wiley textbook
linked via Internet Archive. Both are flagged for human-eye verification
during audit.
