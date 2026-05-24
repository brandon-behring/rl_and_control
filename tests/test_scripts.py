"""Tests for the rl_and_control scripts (sync_to_kb, build_graph_export).

Focuses on the defensive markdown-table parsers and the status-rewriting
logic — the bug-prone parts of the rl_and_control → research-kb pipeline.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

# Add scripts/ to sys.path so the test file can import the modules.
SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import build_graph_export  # noqa: E402
import sync_to_kb  # noqa: E402


# ---------------------------------------------------------------------------
# sync_to_kb.parse_paper_index
# ---------------------------------------------------------------------------


SAMPLE_TABLE = """\
# Paper Index

## 1. DP/MPC Foundations

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| Bellman 1957 | Dynamic Programming (Princeton UP) | Foundational | 1957 | `[needed]` |
| [1811.00168](https://arxiv.org/abs/1811.00168) | Generalized LQR (Stanford) | Convex LQR | 2022 | `[downloaded]` |

## 2. RL Foundations

| ID/Reference | Paper | Key Finding | Year | Status |
|--------------|-------|-------------|------|--------|
| [1707.06347](https://arxiv.org/abs/1707.06347) | PPO (Schulman et al.) | Clipped surrogate | 2017 | `[downloaded]` |
| [2502.20168](https://arxiv.org/abs/2502.20168) | Diffusion policy | Diffusion control | 2025 | `[downloaded]` `[also: post_transformers]` |
"""


class TestSyncToKbParser:
    def test_parses_arxiv_rows(self):
        rows = sync_to_kb.parse_paper_index(SAMPLE_TABLE)
        assert len(rows) == 4  # 1 needed (Bellman) + 3 downloaded
        arxiv_rows = [r for r in rows if r["arxiv_id"]]
        assert len(arxiv_rows) == 3
        assert arxiv_rows[0]["arxiv_id"] == "1811.00168"
        assert arxiv_rows[1]["arxiv_id"] == "1707.06347"
        assert arxiv_rows[2]["arxiv_id"] == "2502.20168"

    def test_parses_non_arxiv_rows_with_none_arxiv_id(self):
        rows = sync_to_kb.parse_paper_index(SAMPLE_TABLE)
        bellman = [r for r in rows if "Bellman" in r["id_cell"]][0]
        assert bellman["arxiv_id"] is None
        assert bellman["status"] == "needed"
        assert bellman["year"] == 1957

    def test_status_extra_captures_cross_reference_tag(self):
        rows = sync_to_kb.parse_paper_index(SAMPLE_TABLE)
        # 2502.20168 has a `[also: post_transformers]` secondary tag
        row = [r for r in rows if r["arxiv_id"] == "2502.20168"][0]
        assert "also: post_transformers" in row["status_extra"]
        assert row["status"] == "downloaded"  # primary status unchanged

    def test_ignores_section_headings_and_blank_lines(self):
        # Section headings, header rows, and blank lines should not become rows
        rows = sync_to_kb.parse_paper_index(SAMPLE_TABLE)
        statuses = {r["status"] for r in rows}
        assert statuses == {"needed", "downloaded"}


# ---------------------------------------------------------------------------
# sync_to_kb.update_status_in_line
# ---------------------------------------------------------------------------


class TestUpdateStatusInLine:
    def test_basic_status_replacement(self):
        line = "| Bellman 1957 | Dynamic Programming | Foundational | 1957 | `[needed]` |"
        new_line = sync_to_kb.update_status_in_line(line, "downloaded")
        assert new_line == "| Bellman 1957 | Dynamic Programming | Foundational | 1957 | `[downloaded]` |"

    def test_preserves_arxiv_link_in_id_cell(self):
        line = "| [1707.06347](https://arxiv.org/abs/1707.06347) | PPO | x | 2017 | `[downloaded]` |"
        new_line = sync_to_kb.update_status_in_line(line, "in-kb")
        assert "[1707.06347](https://arxiv.org/abs/1707.06347)" in new_line
        assert "`[in-kb]`" in new_line
        assert "`[downloaded]`" not in new_line

    def test_only_replaces_first_status_cell(self):
        # A row with both primary status and a cross-reference tag
        line = "| [2502.20168](https://arxiv.org/abs/2502.20168) | Diffusion | x | 2025 | `[downloaded]` `[also: post_transformers]` |"
        new_line = sync_to_kb.update_status_in_line(line, "in-kb")
        # Primary [downloaded] → [in-kb]
        assert "`[in-kb]`" in new_line
        # Secondary [also: post_transformers] tag preserved
        assert "`[also: post_transformers]`" in new_line
        # Original [downloaded] gone
        assert "`[downloaded]`" not in new_line


# ---------------------------------------------------------------------------
# build_graph_export.parse_paper_index_with_sections
# ---------------------------------------------------------------------------


class TestBuildGraphExportParser:
    def test_assigns_current_section_to_rows(self):
        rows = build_graph_export.parse_paper_index_with_sections(SAMPLE_TABLE)
        # Bellman is in section 1
        bellman = [r for r in rows if "Bellman" in r["id_cell"]][0]
        assert bellman["section"] == "1. DP/MPC Foundations"
        # 1811.00168 (Generalized LQR) is also in section 1
        lqr = [r for r in rows if r["arxiv_id"] == "1811.00168"][0]
        assert lqr["section"] == "1. DP/MPC Foundations"
        # 1707.06347 (PPO) is in section 2
        ppo = [r for r in rows if r["arxiv_id"] == "1707.06347"][0]
        assert ppo["section"] == "2. RL Foundations"

    def test_section_format_has_no_double_dot(self):
        rows = build_graph_export.parse_paper_index_with_sections(SAMPLE_TABLE)
        sections = {r["section"] for r in rows}
        # No double-dot artifacts
        assert not any(".." in s for s in sections)
        # Sections look like "1. DP/MPC Foundations"
        assert "1. DP/MPC Foundations" in sections
        assert "2. RL Foundations" in sections

    def test_includes_key_finding_and_year(self):
        rows = build_graph_export.parse_paper_index_with_sections(SAMPLE_TABLE)
        ppo = [r for r in rows if r["arxiv_id"] == "1707.06347"][0]
        assert ppo["key_finding"] == "Clipped surrogate"
        assert ppo["year"] == 2017
        assert ppo["paper"] == "PPO (Schulman et al.)"


# ---------------------------------------------------------------------------
# build_graph_export.merge_overlay
# ---------------------------------------------------------------------------


class TestMergeOverlay:
    def test_enriches_kb_node_with_overlay(self):
        raw_graph = {
            "schema_version": "1.0",
            "graph_type": "citation",
            "metadata": {},
            "nodes": [
                {
                    "id": "source:arxiv:1707.06347",
                    "type": "source",
                    "label": "PPO",
                    "data": {"arxiv_id": "1707.06347", "kb_status": "ingested"},
                }
            ],
            "edges": [],
        }
        overlay = {
            "1707.06347": {
                "section": "2. RL Foundations",
                "key_finding": "Clipped surrogate",
                "status": "in-kb",
                "year": 2017,
                "paper": "PPO (Schulman et al.)",
            }
        }
        merged = build_graph_export.merge_overlay(raw_graph, overlay)
        node = merged["nodes"][0]
        assert node["data"]["section"] == "2. RL Foundations"
        assert node["data"]["key_finding"] == "Clipped surrogate"
        assert node["data"]["paper_index_status"] == "in-kb"

    def test_adds_isolated_nodes_for_overlay_only_papers(self):
        raw_graph = {
            "schema_version": "1.0",
            "graph_type": "citation",
            "metadata": {},
            "nodes": [],
            "edges": [],
        }
        overlay = {
            "1312.5602": {
                "section": "2. RL Foundations",
                "key_finding": "DQN",
                "status": "downloaded",
                "year": 2015,
                "paper": "Human-Level Control",
            }
        }
        merged = build_graph_export.merge_overlay(raw_graph, overlay)
        assert len(merged["nodes"]) == 1
        node = merged["nodes"][0]
        assert node["id"] == "source:arxiv:1312.5602"
        assert node["data"]["kb_status"] == "not_ingested"
        assert node["data"]["section"] == "2. RL Foundations"
        assert merged["metadata"]["overlay_added_not_ingested"] == 1

    def test_metadata_records_sections_and_counts(self):
        raw_graph = {
            "schema_version": "1.0",
            "graph_type": "citation",
            "metadata": {"node_count": 0, "edge_count": 0},
            "nodes": [],
            "edges": [],
        }
        overlay = {
            "a.b": {
                "section": "1. Foundations",
                "key_finding": "x",
                "status": "downloaded",
                "year": 2020,
                "paper": "Foo",
            },
            "c.d": {
                "section": "2. Methods",
                "key_finding": "y",
                "status": "downloaded",
                "year": 2021,
                "paper": "Bar",
            },
        }
        merged = build_graph_export.merge_overlay(raw_graph, overlay)
        assert merged["metadata"]["sections"] == ["1. Foundations", "2. Methods"]
        assert merged["metadata"]["overlay_node_count"] == 2
        assert merged["metadata"]["overlay_added_not_ingested"] == 2
