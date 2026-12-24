"""Tests for the rl_and_control scripts (sync_to_kb, build_graph_export, check_env_lock).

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
import check_env_lock  # noqa: E402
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
        assert (
            new_line
            == "| Bellman 1957 | Dynamic Programming | Foundational | 1957 | `[downloaded]` |"
        )

    def test_preserves_arxiv_link_in_id_cell(self):
        line = (
            "| [1707.06347](https://arxiv.org/abs/1707.06347) | PPO | x | 2017 | `[downloaded]` |"
        )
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


# ---------------------------------------------------------------------------
# build_graph_export.refresh_overlay
# ---------------------------------------------------------------------------


class TestRefreshOverlay:
    @staticmethod
    def _node(node_id, **data):
        return {"id": node_id, "type": "source", "label": "", "data": data}

    @staticmethod
    def _row(arxiv_id, paper, status="in-kb"):
        return {
            "arxiv_id": arxiv_id,
            "paper": paper,
            "section": "2. New",
            "key_finding": "new finding",
            "status": status,
            "year": 2018,
        }

    def _graph(self):
        old = {"section": "1. Old", "key_finding": "old finding", "paper_index_status": "in-kb"}
        return {
            "metadata": {},
            "nodes": [
                self._node("kept", arxiv_id="1111.11111", kb_status="ingested", **old),
                self._node(
                    "no-arxiv",
                    title="Deterministic  Policy &amp; Gradient",
                    kb_status="ingested",
                    **old,
                ),
                self._node("wrong-paper", arxiv_id="2222.22222", kb_status="ingested", **old),
                self._node("anchor", arxiv_id="3333.33333", kb_status="ingested"),
            ],
            "edges": [
                {"id": "e:1", "source": "kept", "target": "wrong-paper"},
                {"id": "e:2", "source": "kept", "target": "anchor"},
            ],
        }

    def _rows(self):
        return [
            self._row("1111.11111", "Kept (A et al.)"),
            self._row(None, "Deterministic Policy & Gradient (B et al.)"),
            self._row("4444.44444", "Added later (C et al.)"),
            self._row("5555.55555", "Not held (D et al.)", status="needed"),
        ]

    def test_updates_curated_nodes_by_arxiv_id_or_title(self):
        graph = self._graph()
        refreshed, _, _ = build_graph_export.refresh_overlay(graph, self._rows())
        by_id = {n["id"]: n["data"] for n in graph["nodes"]}
        assert refreshed == 2
        for node_id in ("kept", "no-arxiv"):
            assert by_id[node_id]["key_finding"] == "new finding"
            assert by_id[node_id]["section"] == "2. New"
            assert by_id[node_id]["paper_index_year"] == 2018

    def test_drops_a_curated_node_that_left_the_index_with_its_edges(self):
        graph = self._graph()
        _, dropped, _ = build_graph_export.refresh_overlay(graph, self._rows())
        assert dropped == ["wrong-paper"]
        assert [n["id"] for n in graph["nodes"]] == ["kept", "no-arxiv", "anchor"]
        assert [e["id"] for e in graph["edges"]] == ["e:2"]
        assert graph["metadata"]["node_count"] == 3
        assert graph["metadata"]["edge_count"] == 1
        assert graph["metadata"]["overlay_node_count"] == 2
        assert graph["metadata"]["sections"] == ["2. New"]

    def test_leaves_nodes_that_never_came_from_the_index(self):
        graph = self._graph()
        build_graph_export.refresh_overlay(graph, self._rows())
        anchor = next(n for n in graph["nodes"] if n["id"] == "anchor")
        assert anchor["data"] == {"arxiv_id": "3333.33333", "kb_status": "ingested"}

    def test_reports_held_papers_without_a_node(self):
        _, _, missing = build_graph_export.refresh_overlay(self._graph(), self._rows())
        assert missing == ["4444.44444"]


# ---------------------------------------------------------------------------
# build_graph_export.short_label  (ported from enrich-citation-graph.mjs)
# ---------------------------------------------------------------------------


class TestShortLabel:
    def test_no_authors_returns_year(self):
        assert build_graph_export.short_label([], 2015) == "2015"
        assert build_graph_export.short_label(None, 2015) == "2015"

    def test_no_authors_no_year_returns_question_mark(self):
        assert build_graph_export.short_label([], None) == "?"
        assert build_graph_export.short_label(None, "") == "?"

    def test_single_author_surname_and_year(self):
        assert build_graph_export.short_label(["Richard S. Sutton"], 2018) == "Sutton 2018"
        # multi-token name → last token is the surname
        assert build_graph_export.short_label(["R. E. Kalman"], 1960) == "Kalman 1960"

    def test_two_authors_ampersand(self):
        assert (
            build_graph_export.short_label(["Christopher J. C. H. Watkins", "Peter Dayan"], 1992)
            == "Watkins & Dayan 1992"
        )

    def test_three_or_more_authors_et_al(self):
        assert (
            build_graph_export.short_label(
                ["Volodymyr Mnih", "Koray Kavukcuoglu", "David Silver"], 2013
            )
            == "Mnih et al. 2013"
        )

    def test_single_author_missing_year_has_no_trailing_space(self):
        assert build_graph_export.short_label(["Sutton"], None) == "Sutton"

    def test_surname_particles_are_kept(self):
        assert (
            build_graph_export.short_label(["John N. Tsitsiklis", "Benjamin Van Roy"], 1997)
            == "Tsitsiklis & Van Roy 1997"
        )
        assert (
            build_graph_export.short_label(
                ["Hado van Hasselt", "Arthur Guez", "David Silver"], 2016
            )
            == "van Hasselt et al. 2016"
        )

    def test_particle_only_name_is_returned_whole(self):
        assert build_graph_export.short_label(["Van Roy"], 1997) == "Van Roy 1997"


# ---------------------------------------------------------------------------
# build_graph_export.apply_overrides_and_labels
# ---------------------------------------------------------------------------


class TestApplyOverridesAndLabels:
    @staticmethod
    def _graph(nodes):
        return {"nodes": nodes, "edges": []}

    def test_partial_override_authors_only_leaves_other_fields(self):
        g = self._graph(
            [{"id": "source:uuid:x", "label": "old", "data": {"title": "Keep", "year": 2017}}]
        )
        applied, junk, unmatched = build_graph_export.apply_overrides_and_labels(
            g, {"source:uuid:x": {"authors": ["Dimitri P. Bertsekas"]}}
        )
        node = g["nodes"][0]
        assert applied == 1 and junk == [] and unmatched == []
        assert node["data"]["authors"] == ["Dimitri P. Bertsekas"]
        assert node["data"]["title"] == "Keep"  # untouched
        assert node["data"]["year"] == 2017  # untouched
        assert node["label"] == "Bertsekas 2017"  # recomputed

    def test_dpg_clears_arxiv_id_and_sets_url(self):
        g = self._graph(
            [
                {
                    "id": "source:arxiv:1406.2199",
                    "label": "wrong",
                    "data": {
                        "title": "Two-Stream Convolutional Networks",
                        "arxiv_id": "1406.2199",
                        "year": 2014,
                    },
                }
            ]
        )
        override = {
            "source:arxiv:1406.2199": {
                "title": "Deterministic Policy Gradient Algorithms",
                "authors": ["David Silver", "Guy Lever", "Nicolas Heess"],
                "year": 2014,
                "arxiv_id": None,
                "url": "https://proceedings.mlr.press/v32/silver14.html",
            }
        }
        applied, junk, _ = build_graph_export.apply_overrides_and_labels(g, override)
        data = g["nodes"][0]["data"]
        assert applied == 1 and junk == []
        assert "arxiv_id" not in data  # cleared (None)
        assert data["title"] == "Deterministic Policy Gradient Algorithms"
        assert data["url"] == "https://proceedings.mlr.press/v32/silver14.html"
        assert g["nodes"][0]["label"] == "Silver et al. 2014"

    def test_truthy_arxiv_id_is_set_not_cleared(self):
        g = self._graph([{"id": "n", "label": "", "data": {}}])
        build_graph_export.apply_overrides_and_labels(g, {"n": {"arxiv_id": "1234.5678"}})
        assert g["nodes"][0]["data"]["arxiv_id"] == "1234.5678"

    def test_filename_junk_title_is_flagged(self):
        g = self._graph(
            [
                {
                    "id": "source:arxiv:1312.5602",
                    "label": "",
                    "data": {"title": "1312.5602", "arxiv_id": "1312.5602"},
                }
            ]
        )
        _, junk, _ = build_graph_export.apply_overrides_and_labels(g, {})
        assert junk == ["1312.5602"]

    def test_unmatched_override_key_reported_as_stale(self):
        g = self._graph([{"id": "present", "label": "", "data": {"year": 2020}}])
        applied, _, unmatched = build_graph_export.apply_overrides_and_labels(
            g, {"present": {"year": 2021}, "absent": {"year": 1999}}
        )
        assert applied == 1
        assert unmatched == ["absent"]

    def test_labels_recomputed_for_nodes_without_override(self):
        g = self._graph(
            [{"id": "n1", "label": "stale", "data": {"authors": ["Jane Roe"], "year": 2001}}]
        )
        build_graph_export.apply_overrides_and_labels(g, {})
        assert g["nodes"][0]["label"] == "Roe 2001"

    def test_empty_dict_override_counts_as_matched(self):
        # An empty override dict means "this node id is curated, apply nothing" —
        # it must count as applied and NOT be reported as stale/unmatched (mirrors
        # the JS truthiness of {} in the original enrich script).
        g = self._graph([{"id": "n", "label": "", "data": {"year": 2009}}])
        applied, _, unmatched = build_graph_export.apply_overrides_and_labels(g, {"n": {}})
        assert applied == 1
        assert unmatched == []
        assert g["nodes"][0]["label"] == "2009"  # label still recomputed


# ---------------------------------------------------------------------------
# build_graph_export.load_overrides
# ---------------------------------------------------------------------------


class TestLoadOverrides:
    def test_ignores_underscore_doc_keys(self, tmp_path):
        p = tmp_path / "ov.json"
        p.write_text('{"_comment": "doc", "source:uuid:x": {"year": 2000}}')
        ov = build_graph_export.load_overrides(p)
        assert ov == {"source:uuid:x": {"year": 2000}}

    def test_missing_file_returns_empty(self, tmp_path):
        assert build_graph_export.load_overrides(tmp_path / "nope.json") == {}

    def test_repo_overrides_file_has_dpg_correction(self):
        ov = build_graph_export.load_overrides()  # references/graph_overrides.json
        assert "_comment" not in ov  # doc keys stripped
        assert len(ov) >= 8  # floor: the curated overrides (grows if more are added)
        dpg = ov["source:arxiv:1406.2199"]
        assert dpg["arxiv_id"] is None
        assert dpg["title"] == "Deterministic Policy Gradient Algorithms"
        # Issue #4: the override re-keys identity off the bogus arXiv id onto the uuid.
        assert dpg["id"] == "source:uuid:aa2dfe22-94b1-45ac-99dc-201bf8219472"


# ---------------------------------------------------------------------------
# build_graph_export.apply_id_remaps  (Issue #4)
# ---------------------------------------------------------------------------


class TestApplyIdRemaps:
    def test_renames_node_and_rewrites_both_edge_endpoints(self):
        graph = {
            "nodes": [
                {"id": "source:arxiv:1406.2199", "data": {}},
                {"id": "source:arxiv:1509.02971", "data": {"arxiv_id": "1509.02971"}},
            ],
            "edges": [
                {
                    "id": "e:1",
                    "source": "source:arxiv:1509.02971",
                    "target": "source:arxiv:1406.2199",
                },
                {
                    "id": "e:2",
                    "source": "source:arxiv:1406.2199",
                    "target": "source:arxiv:1509.02971",
                },
            ],
        }
        renames = build_graph_export.apply_id_remaps(
            graph, {"source:arxiv:1406.2199": {"id": "source:uuid:dpg"}}
        )
        assert renames == {"source:arxiv:1406.2199": "source:uuid:dpg"}
        assert graph["nodes"][0]["id"] == "source:uuid:dpg"
        assert graph["edges"][0]["target"] == "source:uuid:dpg"  # incoming remapped
        assert graph["edges"][1]["source"] == "source:uuid:dpg"  # outgoing remapped
        assert graph["edges"][0]["source"] == "source:arxiv:1509.02971"  # untouched

    def test_override_without_id_field_is_noop(self):
        graph = {"nodes": [{"id": "source:arxiv:1406.2199", "data": {}}], "edges": []}
        renames = build_graph_export.apply_id_remaps(
            graph, {"source:arxiv:1406.2199": {"arxiv_id": None}}
        )
        assert renames == {}
        assert graph["nodes"][0]["id"] == "source:arxiv:1406.2199"

    def test_remap_to_same_id_is_noop(self):
        graph = {"nodes": [{"id": "n", "data": {}}], "edges": []}
        assert build_graph_export.apply_id_remaps(graph, {"n": {"id": "n"}}) == {}

    def test_collision_with_another_node_raises(self):
        graph = {
            "nodes": [
                {"id": "source:arxiv:1406.2199", "data": {}},
                {"id": "source:uuid:dpg", "data": {}},
            ],
            "edges": [],
        }
        with pytest.raises(ValueError, match="collision"):
            build_graph_export.apply_id_remaps(
                graph, {"source:arxiv:1406.2199": {"id": "source:uuid:dpg"}}
            )


# ---------------------------------------------------------------------------
# build_graph_export.check_id_arxiv_consistency  (Issue #4 guard)
# ---------------------------------------------------------------------------


class TestCheckIdArxivConsistency:
    def test_flags_arxiv_id_with_cleared_data(self):
        graph = {"nodes": [{"id": "source:arxiv:1406.2199", "data": {}}]}
        assert build_graph_export.check_id_arxiv_consistency(graph) == ["source:arxiv:1406.2199"]

    def test_flags_arxiv_id_data_mismatch(self):
        graph = {"nodes": [{"id": "source:arxiv:1406.2199", "data": {"arxiv_id": "1509.02971"}}]}
        assert build_graph_export.check_id_arxiv_consistency(graph) == ["source:arxiv:1406.2199"]

    def test_aligned_arxiv_id_passes(self):
        graph = {"nodes": [{"id": "source:arxiv:1509.02971", "data": {"arxiv_id": "1509.02971"}}]}
        assert build_graph_export.check_id_arxiv_consistency(graph) == []

    def test_uuid_node_passes(self):
        graph = {"nodes": [{"id": "source:uuid:dpg", "data": {}}]}
        assert build_graph_export.check_id_arxiv_consistency(graph) == []


# ---------------------------------------------------------------------------
# Issue #4 end-to-end: DPG identity survives the full curation pipeline
# ---------------------------------------------------------------------------


class TestIssue4DpgIdentity:
    def test_data_override_plus_id_remap_yield_clean_uuid_node(self):
        # The node as research-kb emits it: wrong arxiv-keyed id + stale arxiv data.
        graph = {
            "nodes": [
                {
                    "id": "source:arxiv:1406.2199",
                    "label": "wrong",
                    "data": {
                        "title": "Two-Stream Convolutional Networks",
                        "arxiv_id": "1406.2199",
                        "year": 2014,
                    },
                }
            ],
            "edges": [
                {
                    "id": "e:1",
                    "source": "source:arxiv:1312.5602",
                    "target": "source:arxiv:1406.2199",
                }
            ],
        }
        overrides = {
            "source:arxiv:1406.2199": {
                "id": "source:uuid:aa2dfe22-94b1-45ac-99dc-201bf8219472",
                "title": "Deterministic Policy Gradient Algorithms",
                "authors": ["David Silver", "Guy Lever", "Nicolas Heess"],
                "year": 2014,
                "arxiv_id": None,
                "url": "https://proceedings.mlr.press/v32/silver14.html",
            }
        }
        # Data pass first (keyed by old id), then identity remap.
        applied, junk, unmatched = build_graph_export.apply_overrides_and_labels(graph, overrides)
        renames = build_graph_export.apply_id_remaps(graph, overrides)
        assert (applied, junk, unmatched) == (1, [], [])
        assert renames == {
            "source:arxiv:1406.2199": "source:uuid:aa2dfe22-94b1-45ac-99dc-201bf8219472"
        }
        node = graph["nodes"][0]
        assert node["id"] == "source:uuid:aa2dfe22-94b1-45ac-99dc-201bf8219472"
        assert "arxiv_id" not in node["data"]
        assert node["label"] == "Silver et al. 2014"
        assert graph["edges"][0]["target"] == "source:uuid:aa2dfe22-94b1-45ac-99dc-201bf8219472"
        # The guard is clean — the #4 bug cannot silently reappear on re-export.
        assert build_graph_export.check_id_arxiv_consistency(graph) == []


# ---------------------------------------------------------------------------
# check_env_lock — CI's proof that the CPU-torch install still equals uv.lock
# ---------------------------------------------------------------------------

# The shapes `uv export --no-hashes --no-header --no-annotate` emits, plus the lines
# the parser must skip.
EXPORT_SAMPLE = """\
-e .
# a comment
Gymnasium==1.2.2
nvidia-cublas==13.1.1.3 ; platform_machine == 'x86_64' and sys_platform == 'linux'
stable_baselines3==2.8.0
torch==2.12.0
    # via stable-baselines3
"""


class TestCheckEnvLock:
    def test_parse_pins_reads_pins_and_skips_the_rest(self) -> None:
        assert check_env_lock.parse_pins(EXPORT_SAMPLE) == {
            "gymnasium": "1.2.2",
            "nvidia-cublas": "13.1.1.3",
            "stable-baselines3": "2.8.0",
            "torch": "2.12.0",
        }

    def test_local_version_label_matches_its_base_pin(self) -> None:
        assert check_env_lock.compare({"torch": "2.12.0+cpu"}, {"torch": "2.12.0"}) == []

    def test_version_mismatch_is_reported(self) -> None:
        assert check_env_lock.compare({"torch": "2.15.0+cpu"}, {"torch": "2.12.0"}) == [
            "torch: installed 2.15.0+cpu, locked 2.12.0"
        ]

    def test_unlocked_distribution_is_reported(self) -> None:
        assert check_env_lock.compare({"rich": "14.0"}, {}) == [
            "rich==14.0 is installed but not in the lock"
        ]

    def test_cuda_package_fails_even_when_the_lock_pins_it(self) -> None:
        # The full export pins torch's CUDA dependencies; installing one means the CPU
        # route failed, so the pin must not excuse it.
        pins = check_env_lock.parse_pins(EXPORT_SAMPLE)
        problems = check_env_lock.compare({"nvidia-cublas": "13.1.1.3"}, pins)
        assert len(problems) == 1 and "CUDA package" in problems[0]

    @pytest.fixture
    def cpu_view(self, monkeypatch: pytest.MonkeyPatch) -> dict[str, str]:
        """This interpreter's real distributions minus CUDA ones (the local .venv may
        hold the GPU torch build; CI's will not)."""
        real = check_env_lock.installed_distributions()
        view = {n: v for n, v in real.items() if not n.startswith(check_env_lock.CUDA_PREFIXES)}
        monkeypatch.setattr(check_env_lock, "installed_distributions", lambda: dict(view))
        return view

    def test_main_passes_when_every_distribution_matches(
        self, cpu_view: dict[str, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        pins = tmp_path / "constraints.txt"
        pins.write_text("".join(f"{n}=={v.split('+')[0]}\n" for n, v in cpu_view.items()))
        assert check_env_lock.main(["check_env_lock.py", str(pins)]) == 0
        assert f"ok ({len(cpu_view)} distributions match uv.lock)" in capsys.readouterr().out

    def test_main_fails_on_a_drifted_pin(
        self, cpu_view: dict[str, str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        name = sorted(cpu_view)[0]
        lines = [f"{n}=={v.split('+')[0]}" for n, v in cpu_view.items() if n != name]
        pins = tmp_path / "constraints.txt"
        pins.write_text("\n".join(lines + [f"{name}==0.0.0.dev0"]) + "\n")
        assert check_env_lock.main(["check_env_lock.py", str(pins)]) == 1
        err = capsys.readouterr().err
        assert "1 difference(s)" in err and f"{name}: installed" in err

    def test_main_rejects_bad_invocation_and_empty_pin_file(self, tmp_path: Path) -> None:
        assert check_env_lock.main(["check_env_lock.py"]) == 2
        empty = tmp_path / "empty.txt"
        empty.write_text("# nothing pinned\n")
        assert check_env_lock.main(["check_env_lock.py", str(empty)]) == 1
