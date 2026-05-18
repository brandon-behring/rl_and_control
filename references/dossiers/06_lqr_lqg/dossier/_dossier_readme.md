# Dossier — Linear Quadratic Regulator (LQR) and LQG Control

Compiled: 2026-05-17
Source ledger: [`../bib_ledger.yml`](../bib_ledger.yml)
Research plan: [`../research_plan.md`](../research_plan.md)

## Stats

- Total entries: **16**
- Topic files: 4

## Entries per claim_family

| claim_family | count |
|---|---|
| foundation | 4 |
| algorithm | 2 |
| rl_benchmark | 6 |
| pedagogy | 4 |

## Topic files

| File | Sub-sections | Entries |
|---|---|---|
| [`01_foundations_classical_lqr_lqg.md`](01_foundations_classical_lqr_lqg.md) | A1 LQR origin · A2 Kalman filter (discrete + Kalman-Bucy) · A3 LQG / separation principle | 4 |
| [`02_riccati_algorithms.md`](02_riccati_algorithms.md) | B1 Schur ARE solver · B2 System level synthesis | 2 |
| [`03_lqr_rl_benchmark.md`](03_lqr_rl_benchmark.md) | C1 Survey / framing · C2 Model-based sample complexity · C3 Policy gradient on LQR · C4 Lower bounds | 6 |
| [`04_textbook_canon.md`](04_textbook_canon.md) | D1 Kwakernaak / Anderson-Moore · D2 Lewis / Bertsekas | 4 |

## Status note

All 16 entries are currently `status: unverified` in the ledger. The
audit phase (`/dossier-audit`) is responsible for WebFetch confirmation
and the upgrade to `status: verified`.

Two entries (`kalman1961control`, `kwakernaak1972linear`) lack DOIs and
canonical arXiv handles — `kalman1961control` is the Boletín de la
Sociedad Matemática Mexicana paper (Mexican mathematical society
journal, pre-DOI era); `kwakernaak1972linear` is a 1972 Wiley textbook
linked via Internet Archive. Both are flagged for human-eye verification
during audit.
