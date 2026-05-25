#!/usr/bin/env python3
"""Backfill metadata.aliases (+ year/title corrections) on anchor sources in research-kb.

Anchors are sources that should be selectable via `--role anchor.rl_optimal_control`
in `research-kb graph export` and that GROBID-extracted citation strings should
resolve to. Their DB titles are filename slugs; this script adds the canonical
titles (as they appear in the corpus) to `metadata.aliases` so the hardened
matcher (research-kb commit 6fcf97f) can resolve citations to them.

Alias strings were discovered by sampling actual corpus citations on 2026-05-25.
Year/title corrections come from the same sampling pass:

- Sutton & Barto: source year was NULL; corpus cites it as year=1998.
- Sutton Pg: source year was 1999; corpus cites it as year=2000 (canonical
  publication year of the proceedings paper).
- Bertsekas RL&OC: source title was the PDF filename "Dmitri Bertsekas - …";
  citations use "Reinforcement Learning and Optimal Control" with year=2019.
- Bertsekas DP&OC Vol.1: source year was 2005, but the book has multiple
  editions cited as 1995/2005/2007/2012/2017. Setting year=NULL lets the
  matcher accept any edition year (the priority-3 SQL allows
  `year IS NULL OR year = $2`).

Idempotent: re-running merges metadata, dedups aliases, no-ops if already done.

Run:
    cd ~/Claude/research-kb && uv run python ~/Claude/rl_and_control/scripts/backfill_anchor_aliases.py
"""

import asyncio
import json
import sys
from pathlib import Path
from uuid import UUID

# Path bootstrapping (mirror research-kb's scripts/* convention).
RKB_ROOT = Path("/home/brandon_behring/Claude/research-kb")
sys.path.insert(0, str(RKB_ROOT / "packages" / "storage" / "src"))
sys.path.insert(0, str(RKB_ROOT / "packages" / "contracts" / "src"))
sys.path.insert(0, str(RKB_ROOT / "packages" / "common" / "src"))

from research_kb_storage import (  # noqa: E402
    DatabaseConfig,
    SourceStore,
    close_connection_pool,
    get_connection_pool,
)


# Each entry: uuid, new_title (or None to leave), new_year (or 'unchanged'),
# new_aliases (always merged into existing, dedup), extra metadata.
# 'unchanged' is the year sentinel so we can distinguish "set NULL" from "skip".
_UNCHANGED = object()

ANCHOR_PATCHES = [
    {
        "label": "Bertsekas — Reinforcement Learning and Optimal Control (2019)",
        "uuid": "fb0b20ac-254d-4ae4-98cf-a270ed15a5a5",
        "new_title": "Reinforcement Learning and Optimal Control",
        "new_year": 2019,
        "new_aliases": [],  # title now matches exactly; no alias needed
        "extra_metadata": {"isbn": "978-1-886529-39-7"},
    },
    {
        "label": "Kalman — Filter 1960",
        "uuid": "9ff4349b-11de-47b4-a3b7-19adc04d0970",
        "new_title": None,
        "new_year": _UNCHANGED,
        "new_aliases": [
            "A new approach to linear filtering and prediction problems",
        ],
        "extra_metadata": {"doi": "10.1115/1.3662552"},
    },
    {
        # Added in 2026-05-25 follow-up: corpus sample revealed the OC paper
        # is cited as "Contributions to the theory of optimal control" 1960.
        "label": "Kalman — Optimal Control 1960",
        "uuid": "036ec0aa-4a4f-498a-ba75-b3c24f2255ea",
        "new_title": None,
        "new_year": _UNCHANGED,
        "new_aliases": [
            "Contributions to the theory of optimal control",
        ],
        "extra_metadata": {},
    },
    {
        "label": "Sutton & Barto — RL: An Introduction",
        "uuid": "34bc15ba-66aa-46f9-80b5-f4d38b3cde1f",
        "new_title": None,
        "new_year": 1998,  # corpus citation year; 2nd ed 2018 might miss, that's OK
        "new_aliases": [
            "Introduction to reinforcement learning",
            "Reinforcement Learning: An Introduction",
        ],
        "extra_metadata": {},
    },
    {
        "label": "Sutton — Policy Gradient Methods 2000",
        "uuid": "485af9e5-7f42-4b8c-b9f1-fa5b6b790b13",
        "new_title": None,
        "new_year": 2000,  # corpus has it as 2000 (proceedings year)
        "new_aliases": [
            "Policy gradient methods for reinforcement learning with function approximation",
        ],
        "extra_metadata": {},
    },
    {
        "label": "Watkins & Dayan — Q-learning 1992",
        "uuid": "1780be3f-c5f0-457f-8b7d-b23bec517cf1",
        "new_title": None,
        "new_year": _UNCHANGED,
        "new_aliases": ["Q-learning"],
        "extra_metadata": {},
    },
    {
        "label": "Bertsekas — Dynamic Programming and Optimal Control",
        "uuid": "fd904023-8bdf-4112-97e1-2d22eb087254",
        "new_title": None,
        # Multiple editions cited (1995/2005/2007/2012/2017). Setting year=NULL
        # lets the matcher's year-tolerant clause (`OR year IS NULL`) accept any.
        "new_year": None,
        "new_aliases": ["Dynamic Programming and Optimal Control"],
        "extra_metadata": {},
    },
]


async def apply_patch(conn, patch: dict) -> dict:
    """Apply one patch idempotently; return what changed."""
    uuid = UUID(patch["uuid"])

    # Fetch current row.
    existing = await conn.fetchrow(
        "SELECT id, title, year, metadata FROM sources WHERE id = $1",
        uuid,
    )
    if existing is None:
        return {"status": "skipped_not_found"}

    current_meta = existing["metadata"] or {}
    if isinstance(current_meta, str):  # defensive: asyncpg may return raw JSON
        current_meta = json.loads(current_meta)
    current_aliases = list(current_meta.get("aliases") or [])
    current_aliases_lc = {a.lower() for a in current_aliases}

    # Merge aliases (dedup case-insensitively).
    merged_aliases = list(current_aliases)
    for a in patch["new_aliases"]:
        if a.lower() not in current_aliases_lc:
            merged_aliases.append(a)
            current_aliases_lc.add(a.lower())

    # Update title if requested.
    new_title = patch["new_title"] if patch["new_title"] is not None else existing["title"]

    # Update year if requested (distinguishing 'set NULL' from 'unchanged').
    if patch["new_year"] is _UNCHANGED:
        new_year = existing["year"]
    else:
        new_year = patch["new_year"]

    # Build merged metadata. Preserve existing keys; overlay new fields;
    # merge aliases as a list; merge extra_metadata.
    merged_meta = dict(current_meta)
    merged_meta["aliases"] = merged_aliases
    for k, v in patch["extra_metadata"].items():
        merged_meta[k] = v

    # Skip update if nothing actually changes (idempotency).
    no_change = (
        new_title == existing["title"]
        and new_year == existing["year"]
        and merged_meta == current_meta
    )
    if no_change:
        return {"status": "noop"}

    # Apply.
    await conn.set_type_codec(
        "jsonb",
        encoder=json.dumps,
        decoder=json.loads,
        schema="pg_catalog",
    )
    await conn.execute(
        """
        UPDATE sources
        SET title = $1, year = $2, metadata = $3, updated_at = now()
        WHERE id = $4
        """,
        new_title,
        new_year,
        merged_meta,
        uuid,
    )
    return {
        "status": "updated",
        "title_changed": new_title != existing["title"],
        "year_changed": new_year != existing["year"],
        "aliases_added": len(merged_aliases) - len(current_aliases),
    }


async def main():
    config = DatabaseConfig()
    pool = await get_connection_pool(config)

    print(f"Backfilling {len(ANCHOR_PATCHES)} anchor sources…\n")
    for patch in ANCHOR_PATCHES:
        async with pool.acquire() as conn:
            result = await apply_patch(conn, patch)
        print(f"  {patch['label']:<55} {patch['uuid']}  →  {result}")

    # Final sanity: re-list anchors via SourceStore (uses the role primitive).
    print("\nAnchors carrying anchor.rl_optimal_control:")
    rows = await SourceStore.list_by_role("anchor.rl_optimal_control")
    for s in rows:
        aliases = (s.metadata or {}).get("aliases") or []
        print(f"  {str(s.id)[:8]}  {s.title[:45]:<45}  year={s.year}  aliases={len(aliases)}")

    await close_connection_pool()


if __name__ == "__main__":
    asyncio.run(main())
