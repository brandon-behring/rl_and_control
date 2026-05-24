#!/usr/bin/env python3
"""Sync ``references/paper_index.md`` ingestion state with research-kb.

Workflow:
    1. Parse ``references/paper_index.md`` → extract rows at the configured
       ``--status-from`` (default: ``downloaded``) with arxiv IDs.
    2. Subprocess research-kb's ``scripts/ingest_rl_subset.py
       --arxiv-ids <list> --summary-out <json>``.
    3. Read the summary JSON.
    4. For each successfully-ingested (or skipped-because-already-in-KB)
       arxiv ID, rewrite the row's status cell to ``--status-to``
       (default: ``in-kb``).
    5. With ``--dry-run``, print the proposed status diff but don't write.

Per the planning doc (D11 subprocess CLI; D12 in-place edit + dry-run;
defensive regex parser).

Env vars:
    RESEARCH_KB_PATH    Path to ``~/Claude/research-kb``
                        (default: ``../research-kb`` sibling of this repo).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PAPER_INDEX = REPO_ROOT / "references" / "paper_index.md"

# Defensive markdown-table-row regex. Matches both arxiv-linked and
# plain-text reference cells with a `[status]` cell. Trailing tag cells
# (e.g. ``\`[also: post_transformers]\``) are captured in `status_extra`
# so rewrites preserve them.
ROW_RE = re.compile(
    r"^\|\s*"                                  # leading pipe + ws
    r"(?P<id_cell>.+?)"                        # ID/Reference cell
    r"\s*\|\s*(?P<paper>.+?)"                  # Paper cell
    r"\s*\|\s*(?P<finding>.+?)"                # Key Finding cell
    r"\s*\|\s*(?P<year>\d{4})"                 # Year (4 digits)
    r"\s*\|\s*"
    r"`\[(?P<status>[a-z+-]+)\]`"              # primary status cell
    r"(?P<status_extra>.*?)"                   # any extra tags on same cell
    r"\s*\|\s*$"
)

# Extract arxiv ID if id_cell is `[XXXX.XXXXX](https://arxiv.org/abs/...)`.
ARXIV_LINK_RE = re.compile(
    r"\[(?P<aid>\d{4}\.\d{4,5})\]\(https://arxiv\.org/abs/\d{4}\.\d{4,5}\)"
)


def parse_paper_index(text: str) -> list[dict]:
    """Parse a paper_index.md text into a list of row dicts.

    Each dict has: ``line_number`` (1-indexed), ``raw_line``, ``id_cell``,
    ``arxiv_id`` (or None for non-arxiv rows like Bellman 1957),
    ``status``, ``status_extra``, ``year``.

    Lines that don't match the table-row pattern are skipped (headers,
    separator rows, section headings, blank lines).
    """
    rows: list[dict] = []
    for i, line in enumerate(text.splitlines(), start=1):
        m = ROW_RE.match(line)
        if not m:
            continue
        id_cell = m.group("id_cell").strip()
        arxiv_match = ARXIV_LINK_RE.search(id_cell)
        rows.append(
            {
                "line_number": i,
                "raw_line": line,
                "id_cell": id_cell,
                "arxiv_id": arxiv_match.group("aid") if arxiv_match else None,
                "status": m.group("status"),
                "status_extra": m.group("status_extra").strip(),
                "year": int(m.group("year")),
            }
        )
    return rows


def update_status_in_line(line: str, new_status: str) -> str:
    r"""Rewrite a single paper_index.md row to have a new status.

    Only touches the FIRST ``\`[<status>]\``-style cell; all surrounding
    content (id, title, finding, year, secondary tag cells) is preserved
    byte-for-byte.
    """
    return re.sub(r"`\[[a-z+-]+\]`", f"`[{new_status}]`", line, count=1)


def find_research_kb_path() -> Path:
    """Locate research-kb repo via env var or sibling fallback."""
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


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sync paper_index.md ingestion state with research-kb."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print proposed status diff; don't write paper_index.md.",
    )
    parser.add_argument(
        "--status-from",
        default="downloaded",
        help="Only sync rows currently at this status (default: downloaded).",
    )
    parser.add_argument(
        "--status-to",
        default="in-kb",
        help="Target status after successful ingestion (default: in-kb).",
    )
    parser.add_argument(
        "--no-ingest",
        action="store_true",
        help="Skip the subprocess ingestion step; just inspect paper_index.md "
        "and report what WOULD change if research-kb confirmed those papers are present.",
    )
    args = parser.parse_args()

    if not PAPER_INDEX.exists():
        sys.exit(f"paper_index.md not found: {PAPER_INDEX}")

    rows = parse_paper_index(PAPER_INDEX.read_text())
    candidates = [r for r in rows if r["status"] == args.status_from and r["arxiv_id"]]

    if not candidates:
        print(f"No rows at status [{args.status_from}] with an arxiv ID. Nothing to do.")
        return

    arxiv_ids = [r["arxiv_id"] for r in candidates]
    print(f"Found {len(candidates)} rows at status [{args.status_from}] with arxiv IDs.")

    if args.no_ingest:
        # Without ingestion, assume all candidates "would" be ingested.
        in_kb_now = set(arxiv_ids)
    else:
        research_kb_path = find_research_kb_path()
        with tempfile.TemporaryDirectory() as tmpdir:
            tmpdir_path = Path(tmpdir)
            ids_file = tmpdir_path / "arxiv_ids.txt"
            ids_file.write_text("\n".join(arxiv_ids) + "\n")
            summary_file = tmpdir_path / "summary.json"

            cmd = [
                "uv",
                "run",
                "python",
                "scripts/ingest_rl_subset.py",
                "--arxiv-ids",
                str(ids_file),
                "--summary-out",
                str(summary_file),
            ]
            print(f"\n→ Running in {research_kb_path}:\n   {' '.join(cmd)}")
            result = subprocess.run(cmd, cwd=research_kb_path)
            if result.returncode != 0:
                sys.exit(f"ingest_rl_subset.py exited with code {result.returncode}")

            if not summary_file.exists():
                sys.exit(f"Expected summary file not written: {summary_file}")

            summary = json.loads(summary_file.read_text())

        # success + skipped both count as "in KB now"
        success_arxiv = {r["arxiv_id"] for r in summary["results"]["success"]}
        skipped_arxiv = {r["arxiv_id"] for r in summary["results"]["skipped"]}
        failed_arxiv = {r["arxiv_id"] for r in summary["results"]["failed"]}
        in_kb_now = success_arxiv | skipped_arxiv

        print("\nIngestion summary:")
        print(f"  success: {len(success_arxiv)}")
        print(f"  skipped (already in KB): {len(skipped_arxiv)}")
        print(f"  failed: {len(failed_arxiv)}")
        if failed_arxiv:
            for r in summary["results"]["failed"]:
                print(f"    - {r['arxiv_id']}: {r.get('error', '')[:80]}")

    to_update = [r for r in candidates if r["arxiv_id"] in in_kb_now]
    if not to_update:
        print("\nNo status updates to make.")
        return

    print(
        f"\nProposed status updates ({len(to_update)} rows): "
        f"[{args.status_from}] → [{args.status_to}]"
    )
    for r in to_update[:20]:
        print(f"  L{r['line_number']:>4}: {r['arxiv_id']}")
    if len(to_update) > 20:
        print(f"  ... and {len(to_update) - 20} more")

    if args.dry_run:
        print("\n--dry-run: not writing.")
        return

    # Rewrite paper_index.md line-by-line, preserving everything except the
    # first `[status]` cell of matching rows.
    raw_text = PAPER_INDEX.read_text()
    lines = raw_text.splitlines(keepends=True)
    update_by_line = {r["line_number"]: r for r in to_update}

    for line_num, _row in update_by_line.items():
        idx = line_num - 1
        ends_with_newline = lines[idx].endswith("\n")
        original = lines[idx].rstrip("\n")
        new_line = update_status_in_line(original, args.status_to)
        lines[idx] = new_line + ("\n" if ends_with_newline else "")

    PAPER_INDEX.write_text("".join(lines))
    print(f"\n✓ Wrote {PAPER_INDEX} ({len(to_update)} rows updated)")


if __name__ == "__main__":
    main()
