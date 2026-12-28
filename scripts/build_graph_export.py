#!/usr/bin/env python3
"""Build the rl-citation-graph JSON for brandon-behring.dev consumption.

Workflow:
    1. Parse ``references/paper_index.md`` → for each row with an arxiv ID
       and an ingested status (``[in-kb]`` or ``[ingested]``), record the
       arxiv ID, section heading, key_finding, year, status.
    2. Subprocess ``research-kb graph export --arxiv-ids <list> --output <raw>``
       to fetch primary-source nodes + intra-set citation edges.
    3. Merge: enrich each KB node's ``data`` with the paper_index.md
       overlay (section, key_finding, paper_index_status).
    4. Pass through edges unchanged.
    5. For rows that are in paper_index.md but NOT in the KB output
       (e.g., ``[downloaded]`` still pending ingestion), add isolated
       nodes with ``data.kb_status = "not_ingested"`` so visitors see
       the full curated list, not just what's ingested.
    6. Write to ``exports/rl_citation_graph.json``.

``--refresh-overlay`` skips step 2: it re-applies the current paper index to the
committed JSON and drops nodes whose paper has left the index. Nodes and edges
stay those of the last full export, so papers added since then are listed on
stderr and not drawn.

Per the planning doc:
    D4 — merge in rl_and_control (this script).
    D5 — research-kb stays primary-sources-only; this script overlays
         curation metadata.
    D11 — subprocess CLI for research-kb invocation.

Env vars:
    RESEARCH_KB_PATH    Path to research-kb (default: sibling ``../research-kb``).
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PAPER_INDEX = REPO_ROOT / "references" / "paper_index.md"
DEFAULT_OUTPUT = REPO_ROOT / "exports" / "rl_citation_graph.json"
OVERRIDES_PATH = REPO_ROOT / "references" / "graph_overrides.json"

ROW_RE = re.compile(
    r"^\|\s*"
    r"(?P<id_cell>.+?)"
    r"\s*\|\s*(?P<paper>.+?)"
    r"\s*\|\s*(?P<finding>.+?)"
    r"\s*\|\s*(?P<year>\d{4})"
    r"\s*\|\s*"
    r"`\[(?P<status>[a-z+-]+)\]`"
    r"(?P<status_extra>.*?)"
    r"\s*\|\s*$"
)
ARXIV_LINK_RE = re.compile(r"\[(?P<aid>\d{4}\.\d{4,5})\]\(https://arxiv\.org/abs/\d{4}\.\d{4,5}\)")
SECTION_RE = re.compile(r"^##\s+(?P<num>[\w.+-]+?)\.?\s+(?P<title>.+?)\s*$")


def parse_paper_index_with_sections(text: str) -> list[dict]:
    """Parse paper_index.md and attach the current H2 section to each row."""
    rows: list[dict] = []
    current_section = ""
    for i, line in enumerate(text.splitlines(), start=1):
        section_match = SECTION_RE.match(line)
        if section_match:
            num = section_match.group("num").rstrip(".")
            title = section_match.group("title").strip()
            current_section = f"{num}. {title}"
            continue
        row_match = ROW_RE.match(line)
        if not row_match:
            continue
        id_cell = row_match.group("id_cell").strip()
        arxiv_match = ARXIV_LINK_RE.search(id_cell)
        rows.append(
            {
                "line_number": i,
                "section": current_section,
                "id_cell": id_cell,
                "arxiv_id": arxiv_match.group("aid") if arxiv_match else None,
                "paper": row_match.group("paper").strip(),
                "key_finding": row_match.group("finding").strip(),
                "year": int(row_match.group("year")),
                "status": row_match.group("status"),
            }
        )
    return rows


def find_research_kb_path() -> Path:
    env_path = os.environ.get("RESEARCH_KB_PATH")
    if env_path:
        p = Path(env_path).expanduser().resolve()
        if not p.exists():
            sys.exit(f"RESEARCH_KB_PATH does not exist: {p}")
        return p
    fallback = (REPO_ROOT / ".." / "research-kb").resolve()
    if fallback.exists():
        return fallback
    sys.exit(
        f"research-kb not found at {fallback}; set RESEARCH_KB_PATH to point at the repo root."
    )


def run_graph_export(
    research_kb_path: Path,
    arxiv_ids: list[str],
    topic_label: str,
    role: str | None = "anchor.rl_optimal_control",
) -> dict:
    """Subprocess research-kb's `graph export` and return the parsed JSON dict.

    Args:
        arxiv_ids: arXiv identifiers from paper_index.md.
        topic_label: human-readable topic label embedded in output metadata.
        role: optional metadata.roles selector. When non-empty, the export
            unions arxiv-selected sources with role-tagged sources (e.g.
            pre-arxiv classical anchors like Bellman 1957 that lack an arxiv
            id). Pass None to disable. Default ``anchor.rl_optimal_control``
            picks up the 13 anchor classics carrying that role tag
            (see ~/Claude/rl_and_control/scripts/backfill_anchor_aliases.py).
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir_path = Path(tmpdir)
        ids_file = tmpdir_path / "arxiv_ids.txt"
        ids_file.write_text("\n".join(arxiv_ids) + "\n")
        raw_file = tmpdir_path / "raw_graph.json"

        cmd = [
            "uv",
            "run",
            "research-kb",
            "graph",
            "export",
            "--arxiv-ids",
            str(ids_file),
            "--output",
            str(raw_file),
            "--format",
            "generic-node-link",
            "--schema-version",
            "1.0",
            "--topic-label",
            topic_label,
        ]
        if role:
            cmd.extend(["--role", role])
        print(f"→ Running in {research_kb_path}:\n   {' '.join(cmd)}")
        result = subprocess.run(cmd, cwd=research_kb_path)
        if result.returncode != 0:
            sys.exit(f"research-kb graph export exited with code {result.returncode}")
        if not raw_file.exists():
            sys.exit(f"Expected raw graph file not written: {raw_file}")
        return json.loads(raw_file.read_text())


def merge_overlay(raw_graph: dict, overlay_by_arxiv: dict[str, dict]) -> dict:
    """Enrich the KB-emitted graph with paper_index.md overlay metadata.

    - For each KB node, add overlay fields (section, key_finding,
      paper_index_status) to its `data`.
    - For each overlay arxiv ID not present in the KB graph, append an
      isolated node with `kb_status: "not_ingested"`.
    - Edges pass through unchanged.
    - Metadata is augmented with overlay-derived counts.
    """
    kb_arxiv_ids = set()
    for node in raw_graph.get("nodes", []):
        aid = node.get("data", {}).get("arxiv_id")
        if not aid:
            continue
        kb_arxiv_ids.add(aid)
        overlay = overlay_by_arxiv.get(aid)
        if overlay:
            node["data"]["section"] = overlay["section"]
            node["data"]["key_finding"] = overlay["key_finding"]
            node["data"]["paper_index_status"] = overlay["status"]
            node["data"]["paper_index_year"] = overlay["year"]

    missing_in_kb = [aid for aid in overlay_by_arxiv if aid not in kb_arxiv_ids]
    for aid in missing_in_kb:
        overlay = overlay_by_arxiv[aid]
        raw_graph["nodes"].append(
            {
                "id": f"source:arxiv:{aid}",
                "type": "source",
                "label": overlay["paper"],
                "data": {
                    "arxiv_id": aid,
                    "kb_status": "not_ingested",
                    "section": overlay["section"],
                    "key_finding": overlay["key_finding"],
                    "paper_index_status": overlay["status"],
                    "paper_index_year": overlay["year"],
                    "year": overlay["year"],
                },
            }
        )

    metadata = raw_graph.setdefault("metadata", {})
    metadata["node_count"] = len(raw_graph["nodes"])
    metadata["overlay_source"] = "rl_and_control/references/paper_index.md"
    metadata["overlay_node_count"] = len(overlay_by_arxiv)
    metadata["overlay_added_not_ingested"] = len(missing_in_kb)
    metadata["sections"] = sorted(
        {ov["section"] for ov in overlay_by_arxiv.values() if ov["section"]}
    )
    return raw_graph


def refresh_overlay(graph: dict, rows: list[dict]) -> tuple[int, list[str], list[str]]:
    """Re-apply the paper index to an existing graph, in place, without research-kb.

    A curated node (one that carries ``paper_index_status``) takes section, finding,
    status and year from its current row. The row is found by arXiv id, or by title
    for a node without one (an override clears the id of a paper that is not on
    arXiv). A curated node without a row is dropped with its edges: the index no
    longer lists that paper. Nodes that never came from the index stay untouched.

    Returns ``(refreshed, dropped_ids, missing_ids)``; ``missing_ids`` are arXiv ids of
    ``[in-kb]`` rows that have no node, which only a full export can add.
    """
    by_arxiv = {r["arxiv_id"]: r for r in rows if r["arxiv_id"]}
    refreshed = 0
    dropped: list[str] = []
    for node in graph["nodes"]:
        data = node["data"]
        if "paper_index_status" not in data:
            continue
        row = by_arxiv.get(data.get("arxiv_id"))
        if row is None and not data.get("arxiv_id") and data.get("title"):
            title = _norm_ws(data["title"]).lower()
            row = next((r for r in rows if _norm_ws(r["paper"]).lower().startswith(title)), None)
        if row is None:
            dropped.append(node["id"])
            continue
        data["section"] = row["section"]
        data["key_finding"] = row["key_finding"]
        data["paper_index_status"] = row["status"]
        data["paper_index_year"] = row["year"]
        refreshed += 1

    gone = set(dropped)
    graph["nodes"] = [n for n in graph["nodes"] if n["id"] not in gone]
    graph["edges"] = [
        e for e in graph["edges"] if e["source"] not in gone and e["target"] not in gone
    ]
    kept = {n["data"].get("arxiv_id") for n in graph["nodes"]}
    missing = sorted(a for a, r in by_arxiv.items() if r["status"] == "in-kb" and a not in kept)

    metadata = graph["metadata"]
    curated = [n["data"] for n in graph["nodes"] if "paper_index_status" in n["data"]]
    ingested = sum(n["data"].get("kb_status") == "ingested" for n in graph["nodes"])
    metadata["node_count"] = len(graph["nodes"])
    metadata["edge_count"] = len(graph["edges"])
    metadata["ingested_count"] = ingested
    metadata["not_ingested_count"] = len(graph["nodes"]) - ingested
    metadata["overlay_node_count"] = len(curated)
    metadata["sections"] = sorted({d["section"] for d in curated if d["section"]})
    return refreshed, dropped, missing


def load_overrides(path: Path = OVERRIDES_PATH) -> dict[str, dict]:
    """Load node-id-keyed curation overrides (see references/graph_overrides.json).

    Keys beginning with ``_`` (e.g. ``_comment``) are documentation and ignored.
    A missing file yields empty overrides — the export still succeeds, just
    without the curation overlay.
    """
    if not path.exists():
        print(
            f"⚠ overrides file not found: {path} (skipping curation overlay)",
            file=sys.stderr,
        )
        return {}
    raw = json.loads(path.read_text())
    return {k: v for k, v in raw.items() if not k.startswith("_")}


def _norm_ws(s: object) -> str:
    """Decode HTML entities and collapse whitespace (mirrors enrich.mjs normWs)."""
    return re.sub(r"\s+", " ", html.unescape(str(s))).strip()


# Nobiliary/locative particles that belong to the surname ('Benjamin Van Roy' → 'Van Roy').
_SURNAME_PARTICLES = {
    "van",
    "von",
    "de",
    "der",
    "den",
    "del",
    "della",
    "da",
    "di",
    "la",
    "le",
    "ter",
    "ten",
}


def _surname(name: str) -> str:
    """Surname of a normalized name ('R. E. Kalman' → 'Kalman'), keeping particles ('Van Roy')."""
    parts = [p for p in _norm_ws(name).split(" ") if p]
    if not parts:
        return name
    i = len(parts) - 1
    while i > 0 and parts[i - 1].rstrip(".").lower() in _SURNAME_PARTICLES:
        i -= 1
    return " ".join(parts[i:])


def short_label(authors: list | None, year: object) -> str:
    """Short author-year display label ('Mnih et al. 2013'), ported from enrich.mjs.

    0 authors → the year (or '?'); 1 → 'Surname Y'; 2 → 'A & B Y'; 3+ → 'A et al. Y'.
    """
    y = "" if year is None else year
    if not authors:
        return str(y) if y else "?"
    if len(authors) == 1:
        return f"{_surname(authors[0])} {y}".strip()
    if len(authors) == 2:
        return f"{_surname(authors[0])} & {_surname(authors[1])} {y}".strip()
    return f"{_surname(authors[0])} et al. {y}".strip()


_JUNK_TITLE_RE = re.compile(r"^(arxiv:)?\d{4}\.\d{4,5}$", re.IGNORECASE)


def apply_overrides_and_labels(
    graph: dict, overrides: dict[str, dict]
) -> tuple[int, list[str], list[str]]:
    """Apply curation overrides + recompute short labels on every node, in place.

    Mirrors the deleted brandon-behring.dev enrich-citation-graph.mjs:
      - For a node whose id is in ``overrides``, set any present
        title/authors/year/url/doi; for ``arxiv_id`` set-if-truthy else delete
        (clears a wrong/absent id so the detail panel links via url/doi).
      - Recompute ``node["label"]`` from the (possibly overridden) authors/year.
      - Flag any node still carrying a filename-junk title (e.g. ``1312.5602``).

    Returns ``(applied, still_junk, unmatched_override_keys)``.
    """
    applied = 0
    still_junk: list[str] = []
    used_keys: set[str] = set()
    for node in graph.get("nodes", []):
        data = node.setdefault("data", {})
        override = overrides.get(node["id"])
        if override is not None:
            used_keys.add(node["id"])
            for field in ("title", "authors", "year", "url", "doi"):
                if field in override:
                    data[field] = override[field]
            if "arxiv_id" in override:
                if override["arxiv_id"]:
                    data["arxiv_id"] = override["arxiv_id"]
                else:
                    data.pop("arxiv_id", None)
            applied += 1
        node["label"] = short_label(data.get("authors"), data.get("year"))
        title = data.get("title")
        if title and _JUNK_TITLE_RE.match(str(title).strip()):
            still_junk.append(data.get("arxiv_id") or node["id"])
    unmatched = [k for k in overrides if k not in used_keys]
    return applied, still_junk, unmatched


def apply_id_remaps(graph: dict, overrides: dict[str, dict]) -> dict[str, str]:
    """Rewrite node ids per an override's ``id`` field; remap edge endpoints. In place.

    A curation override may carry an ``id`` field to correct a node's *identity*
    (not just its data) — e.g. re-keying the DPG node off the bogus
    ``source:arxiv:1406.2199`` onto its ``source:uuid:<source_id>`` (research-kb
    ingested it under a wrong arXiv id; see references/graph_overrides.json).

    The data-field pass (:func:`apply_overrides_and_labels`) is keyed by the *old*
    id, so it must run first; this runs after it. Every edge ``source``/``target``
    referencing a renamed id is rewritten so the node does not orphan its citations.

    Returns ``{old_id: new_id}``. Raises ``ValueError`` if a target id already
    belongs to a different node (never silently merge two distinct nodes).
    """
    nodes = graph.get("nodes", [])
    existing_ids = {node["id"] for node in nodes}
    renames: dict[str, str] = {}
    for node in nodes:
        override = overrides.get(node["id"])
        if not override:
            continue
        new_id = override.get("id")
        if not new_id or new_id == node["id"]:
            continue
        if new_id in existing_ids:
            raise ValueError(
                f"id remap collision: {node['id']} → {new_id} already exists as another node"
            )
        renames[node["id"]] = new_id
        existing_ids.discard(node["id"])
        existing_ids.add(new_id)
        node["id"] = new_id
    if renames:
        for edge in graph.get("edges", []):
            if edge.get("source") in renames:
                edge["source"] = renames[edge["source"]]
            if edge.get("target") in renames:
                edge["target"] = renames[edge["target"]]
    return renames


_ARXIV_NODE_ID_RE = re.compile(r"^source:arxiv:(\d{4}\.\d{4,5})$")


def check_id_arxiv_consistency(graph: dict) -> list[str]:
    """Return ids of nodes whose ``source:arxiv:<n>`` id disagrees with ``data.arxiv_id``.

    Guards the Issue #4 bug class: a node id that asserts an arXiv number the node no
    longer owns (e.g. an override cleared ``data.arxiv_id`` but the id string was never
    re-keyed). A ``source:uuid:`` id, or a ``source:arxiv:<n>`` id whose data still
    carries the matching ``<n>``, is consistent and not reported.
    """
    offending: list[str] = []
    for node in graph.get("nodes", []):
        match = _ARXIV_NODE_ID_RE.match(node["id"])
        if match and node.get("data", {}).get("arxiv_id") != match.group(1):
            offending.append(node["id"])
    return offending


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build merged RL citation graph JSON for brandon-behring.dev."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Output JSON path (default: {DEFAULT_OUTPUT}).",
    )
    parser.add_argument(
        "--topic-label",
        default="RL and optimal control",
        help="Human-readable topic label for the graph metadata.",
    )
    parser.add_argument(
        "--include-status",
        nargs="+",
        default=["in-kb", "ingested", "in-kb+kg", "downloaded"],
        help="Statuses to include in the graph (default: in-kb ingested in-kb+kg downloaded).",
    )
    parser.add_argument(
        "--refresh-overlay",
        action="store_true",
        help="Re-apply paper_index.md to the existing output file; research-kb is not called.",
    )
    args = parser.parse_args()

    if not PAPER_INDEX.exists():
        sys.exit(f"paper_index.md not found: {PAPER_INDEX}")

    rows = parse_paper_index_with_sections(PAPER_INDEX.read_text())

    if args.refresh_overlay:
        graph = json.loads(args.output.read_text())
        refreshed, dropped, missing = refresh_overlay(graph, rows)
        args.output.write_text(json.dumps(graph, indent=2, ensure_ascii=False) + "\n")
        print(
            f"✓ Refreshed {refreshed} curated node(s) in {args.output}: "
            f"{len(graph['nodes'])} nodes, {len(graph['edges'])} edges"
        )
        if dropped:
            print(f"  Dropped, no longer in the index: {dropped}", file=sys.stderr)
        if missing:
            print(
                f"  In the index, not in the graph (needs a full export): {missing}",
                file=sys.stderr,
            )
        return

    # Build overlay: arxiv_id → overlay dict, for rows we want included.
    included_statuses = set(args.include_status)
    overlay_by_arxiv: dict[str, dict] = {}
    for r in rows:
        if not r["arxiv_id"]:
            continue
        if r["status"] not in included_statuses:
            continue
        overlay_by_arxiv[r["arxiv_id"]] = {
            "section": r["section"],
            "key_finding": r["key_finding"],
            "status": r["status"],
            "year": r["year"],
            "paper": r["paper"],
        }

    if not overlay_by_arxiv:
        sys.exit(
            f"No paper_index.md rows match the included statuses {args.include_status}. "
            "Nothing to export."
        )

    print(
        f"Overlay built: {len(overlay_by_arxiv)} arxiv-tagged rows from paper_index.md "
        f"(statuses: {sorted(included_statuses)})"
    )

    # Subprocess research-kb to fetch primary-source nodes + edges.
    research_kb_path = find_research_kb_path()
    arxiv_ids = sorted(overlay_by_arxiv.keys())
    raw_graph = run_graph_export(research_kb_path, arxiv_ids, args.topic_label)

    print(
        f"\nKB returned: {len(raw_graph.get('nodes', []))} nodes, "
        f"{len(raw_graph.get('edges', []))} edges"
    )

    merged = merge_overlay(raw_graph, overlay_by_arxiv)

    overrides = load_overrides()
    applied, still_junk, unmatched = apply_overrides_and_labels(merged, overrides)
    merged["metadata"]["overrides_source"] = "references/graph_overrides.json"
    merged["metadata"]["overrides_applied"] = applied
    print(f"Curation: {applied} override(s) applied, " f"{len(merged['nodes'])} labels recomputed.")
    if unmatched:
        print(
            f"  ⚠ {len(unmatched)} override key(s) matched no node (stale?): {unmatched}",
            file=sys.stderr,
        )

    renames = apply_id_remaps(merged, overrides)
    merged["metadata"]["id_remaps_applied"] = len(renames)
    if renames:
        print(f"Identity: {len(renames)} node id(s) re-keyed: {renames}")

    inconsistent = check_id_arxiv_consistency(merged)
    if inconsistent:
        sys.exit(
            f"✗ {len(inconsistent)} node(s) carry a source:arxiv: id that no longer matches "
            f"their data.arxiv_id — add an id-remap override (references/graph_overrides.json): "
            f"{inconsistent}"
        )

    n_nodes = len(merged.get("nodes", []))
    n_edges = len(merged.get("edges", []))
    n_overlay_added = merged["metadata"]["overlay_added_not_ingested"]
    n_sections = len(merged["metadata"]["sections"])

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(merged, indent=2, ensure_ascii=False) + "\n")
    print(
        f"\n✓ Wrote {args.output}\n"
        f"  {n_nodes} nodes "
        f"({n_nodes - n_overlay_added} from KB + {n_overlay_added} overlay-only not_ingested)\n"
        f"  {n_edges} edges\n"
        f"  {n_sections} sections"
    )
    if still_junk:
        print(
            f"\n⚠ {len(still_junk)} node(s) still carry filename-junk titles "
            f"(not covered by research-kb#20): {still_junk}",
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
