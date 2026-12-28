# rl_and_control/scripts/

Pipeline scripts for the `rl_and_control` → `research-kb` →
`brandon-behring.dev` integration. Produces the merged citation graph
JSON consumed at `brandon-behring.dev/lab/research-graph/`.

## Scripts

| Script | Purpose |
|---|---|
| `sync_to_kb.py` | Parse `references/paper_index.md`, subprocess research-kb's `ingest_rl_subset.py` for `[downloaded]` arxiv papers, update statuses in paper_index.md to `[in-kb]` (in-place). |
| `build_graph_export.py` | Parse `references/paper_index.md`, subprocess `research-kb graph export`, merge overlay metadata (section, key_finding), apply node-id curation overrides from `references/graph_overrides.json` + recompute short display labels, write `exports/rl_citation_graph.json`. |
| `backfill_anchor_aliases.py` | One-shot, idempotent research-kb maintenance (2026-05-25): adds canonical-title `metadata.aliases` and year fixes to the anchor sources (Sutton-Barto, Sutton PG, Bertsekas RL&OC, DP&OC Vol. 1) so `research-kb graph export --role anchor.rl_optimal_control` resolves their citations. Run from research-kb: `cd ~/Claude/research-kb && uv run python ~/Claude/rl_and_control/scripts/backfill_anchor_aliases.py`. No make target; re-run only if the anchors are re-ingested. |
| `check-bibkeys.mjs` · `check-xref-labels.mjs` · `check-roadmap-lines.mjs` | Guide content linters behind `make lint` (bibkey format and `<Cite>` resolution; Theorem/Figure id format; chapter `roadmap_lines` vs `roadmap.md`). |
| `generate-status.mjs` | Regenerates `docs/STATUS.md` (`make status-snapshot`) and enforces its 14-day freshness gate (`make status-check`). |

## Makefile targets

```bash
make sync-to-kb            # Run sync; will MODIFY paper_index.md statuses
make sync-to-kb-dry-run    # Show what would change without writing
make graph-export          # Regenerate exports/rl_citation_graph.json
make graph-refresh         # Re-apply paper_index.md to the committed graph
make script-test           # Run unit tests on the parsers
```

`make graph-export` does not run at present, because research-kb no longer has
the command that it calls. Until it has one, run `make graph-refresh` after the
index changes. It updates section, finding, status and year of the curated nodes, drops a node
whose paper has left the index, and prints the held papers that have no node.
The nodes and edges themselves date from the export of 2026-06-10.

## End-to-end pipeline (when you've curated new papers)

Assume you've added new entries to `paper_index.md` with status
`[downloaded]` and the matching PDFs are placed at
`~/Claude/research-kb/fixtures/papers/arxiv/<arxiv_id>.pdf`.

```bash
# 1. Sync ingestion state (rl_and_control → research-kb).
#    Reads paper_index.md, triggers research-kb ingestion, updates statuses.
make sync-to-kb-dry-run    # preview
make sync-to-kb            # commit changes; review with `git diff` before commit

# 2. If sources lack metadata.arxiv_id (one-time, then idempotent),
#    backfill in research-kb:
cd ~/Claude/research-kb
uv run python scripts/backfill_arxiv_id_metadata.py

# 3. Extract citations from PDFs (if not already done; slow, ~3s/paper):
uv run python scripts/extract_citations.py --type paper

# 4. Match citations to source rows + build the graph:
uv run python scripts/build_citation_graph.py --skip-pagerank

# 5. Refresh the merged graph JSON for the website:
cd ~/Claude/rl_and_control
make graph-refresh         # `make graph-export` does not run at present, see above

# 6. Refresh the website's copy:
cp exports/rl_citation_graph.json ~/Claude/brandon-behring.dev/src/data/

# 7. Rebuild the site (or `npm run dev` for local preview):
cd ~/Claude/brandon-behring.dev
npm run build
```

If steps 2-4 are already done (or if no new sources were ingested), you
can skip them and just run steps 5-7.

**Curation overrides** — non-arXiv classics whose KB titles are
filename-junk, textbook metadata, and the DPG arXiv-id correction — live in
`references/graph_overrides.json` (keyed by node id; partial overrides
allowed). `build_graph_export.py` applies them and recomputes each node's
short display label in step 5, so `brandon-behring.dev` consumes the JSON
verbatim (no post-export step).

## Architecture notes

- **research-kb stores primary sources only** — paper PDFs + their
  extracted citations + concept graph. It does NOT know about
  rl_and_control's curation overlay (sections, key findings, statuses).
- **rl_and_control owns the curation overlay** via `paper_index.md` —
  this is the source of truth for which papers belong in the graph and
  how they're grouped.
- **The merge happens here in `build_graph_export.py`**: it calls
  research-kb for primary-source data, then layers the curation overlay
  on top.
- **brandon-behring.dev is a pure consumer** — reads the committed JSON
  and renders with Cytoscape.js.

This README is the record of that split (the original design notes were session
plan files outside the repo and are not kept).
