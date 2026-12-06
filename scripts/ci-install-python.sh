#!/usr/bin/env bash
# ci-install-python.sh — install the locked Python environment, with PyTorch's CPU wheel.
#
# uv.lock resolves torch from PyPI, whose Linux wheel bundles ~3 GB of CUDA libraries.
# CI has no GPU, so it installs the same torch version from PyPI's CPU index instead,
# and pins everything else to the lock (audit 2026-12-05 F14: CI used to float every
# version with `pip install -e .`):
#   1. export the lock twice: in full (constraints), and with torch and its CUDA-only
#      dependencies pruned (requirements);
#   2. install the requirements plus torch, with the full export as constraints, so
#      torch resolves to `<locked version>+cpu` and its other dependencies stay pinned;
#   3. prove the result equals the lock (scripts/check_env_lock.py).
#
# Usage: bash scripts/ci-install-python.sh — inside an activated, empty virtualenv (in CI,
# astral-sh/setup-uv with `activate-environment: true`). A system interpreter is refused:
# it carries tooling the lock does not list, which the step-3 check would reject.
set -euo pipefail

: "${VIRTUAL_ENV:?ci-install-python.sh: activate a virtualenv first (setup-uv activate-environment: true)}"
cd "$(dirname "$0")/.."
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

export_args=(--locked --no-hashes --no-emit-project --no-header --no-annotate
    --extra dev --extra jax)
uv export "${export_args[@]}" -o "$work/constraints.txt" >/dev/null
uv export "${export_args[@]}" --prune torch -o "$work/requirements.txt" >/dev/null

uv pip install --torch-backend cpu \
    -r "$work/requirements.txt" -c "$work/constraints.txt" torch

python scripts/check_env_lock.py "$work/constraints.txt"
