# Adaptive Control — Benchmark Suite

5-bullet entry for the 1 substrate in `dataset_ledger.yml`. File 01
uses the `A` anchor prefix.

## A1. Linear control benchmark suite

- **Controlgym: Large-Scale Control Environments for Benchmarking RL Algorithms** — Zhang, Mao, Mowlavi, Benosman & Başar (L4DC 2024).
  - **Source:** https://github.com/xiangyuan-zhang/controlgym
  - **Access:** direct (pip install from git); auth_required: N
  - **Schema:** 36 linear industrial control environments (chemical, mechanical, thermal). Each ships a nominal system.
  - **Size+License:** small; MIT.
  - **Tasks:** Linear plants on which adaptive controllers can be compared; the systems come from the earlier COMPleib collection (Leibfritz, 2004). Parameter uncertainty has to be added by the user.
  - **Status:** Unverified.
