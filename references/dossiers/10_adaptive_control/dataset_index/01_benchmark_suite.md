# Adaptive Control — Benchmark Suite

5-bullet entry for the 1 substrate in `dataset_ledger.yml`. File 01
uses the `A` anchor prefix.

## A1. Linear control benchmark suite

- **Controlgym: Large-Scale Control Environments for Benchmarking RL Algorithms** — Zhang, Mao, Mowlavi, Benosman & Başar (L4DC 2024).
  - **Source:** https://github.com/xiangyuan-zhang/controlgym
  - **Access:** direct (pip install from git); auth_required: N
  - **Schema:** 36 linear industrial control environments (chemical, mechanical, thermal). Each ships nominal system + uncertainty bounds, enabling adaptive controllers to be evaluated against the canonical robust-control baselines.
  - **Size+License:** small; MIT.
  - **Tasks:** Adaptive-vs-robust controller comparison on standardized linear plants. Most adaptive-control papers test on ad-hoc systems; Controlgym is the first attempt at standardization.
  - **Status:** Unverified.
