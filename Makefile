# RL and Control Theory — Root Makefile
# Convenience targets for testing, guide building, and the research-kb
# integration pipeline (sync_to_kb + graph export for brandon-behring.dev).

.PHONY: test guide check clean sync-to-kb sync-to-kb-dry-run graph-export script-test

# Run all Python tests
test:
	.venv/bin/python -m pytest experiments/python/ experiments/jax/ -v

# Run unit tests for scripts/ (sync_to_kb, build_graph_export parser logic)
script-test:
	python3 -m pytest tests/test_scripts.py -v

# Build guide (fast single-pass)
guide:
	$(MAKE) -C guides pilot

# Run tests + check guide build
check: test script-test
	$(MAKE) -C guides check

# Sync paper_index.md ingestion state with research-kb (writes paper_index.md).
# Triggers ingest_rl_subset.py for [downloaded] arxiv papers, then updates
# their status to [in-kb] in paper_index.md. Review via `git diff` before commit.
sync-to-kb:
	python3 scripts/sync_to_kb.py

# Dry-run: show what sync_to_kb WOULD change without writing.
sync-to-kb-dry-run:
	python3 scripts/sync_to_kb.py --dry-run

# Build the merged citation graph JSON for brandon-behring.dev.
# Reads paper_index.md, calls research-kb's `graph export` CLI, merges
# overlay metadata, writes to exports/rl_citation_graph.json.
graph-export:
	python3 scripts/build_graph_export.py

# Clean build artifacts
clean:
	$(MAKE) -C guides clean
