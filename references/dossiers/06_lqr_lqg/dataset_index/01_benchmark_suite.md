# LQR / LQG — Benchmark Suite

5-bullet entry for the 1 substrate in `dataset_ledger.yml`. File 01
uses the `A` anchor prefix.

## A1. Linear control benchmark suite

- **Controlgym: Large-Scale Control Environments for Benchmarking RL Algorithms** — Zhang, Mao, Mowlavi, Benosman & Başar (L4DC 2024).
  - **Source:** https://github.com/xiangyuan-zhang/controlgym
  - **Access:** direct (pip install from git); auth_required: N
  - **Schema:** 36 linear industrial control environments (chemical, mechanical, thermal systems). Each ships nominal (A, B, C) matrices and a Q-R cost specification.
  - **Size+License:** small; MIT.
  - **Tasks:** Benchmarking LQR with model-mismatch, sample-complexity-of-LQR (Recht / Dean / Tu line), policy-gradient-for-LQR (Fazel et al. 2018).
  - **Status:** Unverified.
