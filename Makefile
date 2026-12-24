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
	status-snapshot status-check check-bibkeys check-xrefs check-roadmap-lines \
	fix-roadmap-lines lint check \
	test test-unit test-integration test-validation test-watch test-julia \
	script-test figures sync-to-kb sync-to-kb-dry-run graph-export graph-refresh clean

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
	@echo "    check-roadmap-lines - chapter roadmap_lines match their roadmap.md section"
	@echo "    fix-roadmap-lines   - rewrite drifted roadmap_lines (spine chapters)"
	@echo "    lint            - check-bibkeys + check-xrefs + check-roadmap-lines"
	@echo "    check           - lint + status-check + build (the gate; build catches MDX/KaTeX)"
	@echo ""
	@echo "  Code + pipeline:"
	@echo "    test            - full Python/JAX pytest suites (experiments/)"
	@echo "    test-unit       - tier1 only (~seconds; the pre-commit gate)"
	@echo "    test-integration- tier1+tier2 (~2min; the pre-push/CI gate)"
	@echo "    test-validation - tier1+tier2+tier3 (~10min; nightly)"
	@echo "    test-watch      - auto-rerun tier1 on save (pytest-watcher)"
	@echo "    test-julia      - Julia companion suites (experiments/julia)"
	@echo "    figures         - regenerate every committed guide figure (ch15 needs Julia)"
	@echo "    script-test     - unit tests for scripts/ parsers"
	@echo "    sync-to-kb      - sync paper_index.md ingestion state with research-kb"
	@echo "    graph-export    - build citation graph JSON for brandon-behring.dev"
	@echo "    graph-refresh   - re-apply paper_index.md to that JSON (no research-kb call)"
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

# Every roadmap.md edit shifts the line numbers below it; this keeps each chapter's
# roadmap_lines frontmatter honest (audit 2026-12-05 F11).
check-roadmap-lines:
	node scripts/check-roadmap-lines.mjs

fix-roadmap-lines:
	node scripts/check-roadmap-lines.mjs --fix

lint: check-bibkeys check-xrefs check-roadmap-lines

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

# Python/JAX tests. Tier taxonomy (tier1..tier4) is enforced in
# experiments/conftest.py — every companion test must carry a tier marker.
test:
	.venv/bin/python -m pytest experiments -v

# Tier markers COMPOSE (a module-level tier1 plus a per-test tier3 leaves both on
# the item), so gate selections must exclude the higher tiers explicitly. Keep
# these expressions in sync with .github/workflows/{tests,nightly}.yml.
TIER1_EXPR := tier1 and not (tier2 or tier3 or tier4)
TIER12_EXPR := (tier1 or tier2) and not (tier3 or tier4)
TIER123_EXPR := (tier1 or tier2 or tier3) and not tier4

test-unit:
	.venv/bin/python -m pytest experiments -m "$(TIER1_EXPR)" -q

test-integration:
	.venv/bin/python -m pytest experiments -m "$(TIER12_EXPR)" -q

test-validation:
	.venv/bin/python -m pytest experiments -m "$(TIER123_EXPR)" -q

# TDD watch mode — reruns tier1 on every save.
test-watch:
	.venv/bin/ptw experiments -- -m "$(TIER1_EXPR)" -q

# Julia companion suites (shared env at experiments/julia/Project.toml).
test-julia:
	julia --project=experiments/julia experiments/julia/runtests.jl

# Regenerate every committed guide figure from its companion script. Each caption
# names the test that pins its numbers (STYLE.md §6, §8); ch15 needs Julia.
figures:
	PYTHONPATH=. .venv/bin/python experiments/python/week01/frozenlake.py --plot
	PYTHONPATH=. .venv/bin/python experiments/python/week05/baird.py --plot
	PYTHONPATH=. .venv/bin/python experiments/python/week11/state_space.py --plot
	.venv/bin/python experiments/python/week15/make_fig.py

# Unit tests for scripts/ (sync_to_kb, build_graph_export parser logic).
script-test:
	.venv/bin/python -m pytest tests/test_scripts.py -v

# Sync paper_index.md ingestion state with research-kb. Review via git diff.
sync-to-kb:
	python3 scripts/sync_to_kb.py

sync-to-kb-dry-run:
	python3 scripts/sync_to_kb.py --dry-run

# Build the merged citation graph JSON for brandon-behring.dev.
graph-export:
	python3 scripts/build_graph_export.py

graph-refresh:
	python3 scripts/build_graph_export.py --refresh-overlay

# Remove guide build artifacts (LaTeX archive is left untouched).
clean:
	rm -rf $(GUIDE)/dist $(GUIDE)/.astro $(GUIDE)/dist-pdf
