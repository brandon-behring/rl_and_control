# RL and Control Theory — Root Makefile
#
# Two families of targets:
#   1. Guide content gate (validate + lint + status) — mirrored byte-identically
#      across local dev, pre-commit, and CI (.github/workflows/validate.yml).
#   2. Python tests + research-kb pipeline (sync_to_kb, graph export).
#
# The Astro/MDX guide lives in guides/web/; node lint/status scripts live in
# scripts/ and run from the repo root (node builtins only — no npm deps needed).

GUIDE := guides/web

.PHONY: help \
	validate build-bib build-labels build dev \
	status-snapshot status-check check-bibkeys check-xrefs lint check \
	test script-test sync-to-kb sync-to-kb-dry-run graph-export clean

# Default — print available targets.
help:
	@echo "rl_and_control Makefile targets"
	@echo ""
	@echo "  Guide content gate:"
	@echo "    validate        - book-scaffold content validation (guides/web)"
	@echo "    build-bib       - regenerate src/data/references.json from bibliography.bib"
	@echo "    build-labels    - regenerate src/data/labels.json from chapter id= attributes"
	@echo "    build           - full Astro static build"
	@echo "    dev             - Astro dev server (http://localhost:4321)"
	@echo "    status-snapshot - regenerate docs/STATUS.md"
	@echo "    status-check    - exit 1 if docs/STATUS.md is >14 days stale"
	@echo "    check-bibkeys   - bibkey format + <Cite> resolution"
	@echo "    check-xrefs     - <Theorem id=> / <Figure id=> format + duplicates"
	@echo "    lint            - check-bibkeys + check-xrefs"
	@echo "    check           - lint + status-check + build (the gate; build catches MDX/KaTeX)"
	@echo ""
	@echo "  Code + pipeline:"
	@echo "    test            - Python/JAX pytest suites (experiments/)"
	@echo "    script-test     - unit tests for scripts/ parsers"
	@echo "    sync-to-kb      - sync paper_index.md ingestion state with research-kb"
	@echo "    graph-export    - build citation graph JSON for brandon-behring.dev"
	@echo "    clean           - remove guide build artifacts"

# ---- Guide content gate ---------------------------------------------------

# `npm run validate` auto-runs the `prevalidate` hook (build:bib + build:labels)
# so a fresh checkout regenerates the gitignored src/data/*.json before validating.
validate:
	cd $(GUIDE) && npm run validate

build-bib:
	cd $(GUIDE) && npm run build:bib

build-labels:
	cd $(GUIDE) && npm run build:labels

build:
	cd $(GUIDE) && npm run build

dev:
	cd $(GUIDE) && npm run dev

status-snapshot:
	node scripts/generate-status.mjs

status-check:
	node scripts/generate-status.mjs --check

check-bibkeys:
	node scripts/check-bibkeys.mjs

check-xrefs:
	node scripts/check-xref-labels.mjs

lint: check-bibkeys check-xrefs

# The content gate. CI runs exactly this; pre-commit routes through the same
# targets. Python tests are intentionally separate (heavier, env-dependent).
#
# `build` (full astro build) is the last gate because schema `validate` alone
# does NOT catch MDX/KaTeX render errors — only a build does. `build`'s prebuild
# re-runs bib/labels/validate, so it subsumes the standalone validate; cheap
# linters and the staleness check run first to fail fast before the ~4-6s build.
check: lint status-check build
	@echo ""
	@echo "make check: all gates passed"

# ---- Code + research-kb pipeline ------------------------------------------

# Python/JAX tests (run once experiments are implemented).
test:
	.venv/bin/python -m pytest experiments/python/ experiments/jax/ -v

# Unit tests for scripts/ (sync_to_kb, build_graph_export parser logic).
script-test:
	python3 -m pytest tests/test_scripts.py -v

# Sync paper_index.md ingestion state with research-kb. Review via git diff.
sync-to-kb:
	python3 scripts/sync_to_kb.py

sync-to-kb-dry-run:
	python3 scripts/sync_to_kb.py --dry-run

# Build the merged citation graph JSON for brandon-behring.dev.
graph-export:
	python3 scripts/build_graph_export.py

# Remove guide build artifacts (LaTeX archive is left untouched).
clean:
	rm -rf $(GUIDE)/dist $(GUIDE)/.astro $(GUIDE)/dist-pdf
