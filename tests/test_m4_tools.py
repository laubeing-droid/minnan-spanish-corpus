#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit tests for DHS v2 M4 read-only gatekeeper (m4_gatekeeper.py).
Covers M4-G1 (LF/UTF-8/JSON), M4-G2 (L12 copyright firewall), M4-G3 (8 canonical tone codes),
M4-G4 (queue conservation, duplicates, ROW_ADDED, enums, required tracks, exit codes 0/1/2),
plus read-only live audit against repo queues.
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V2_TOOLS = ROOT / "literature" / "workspace_m2_dhs834" / "v2_tools"
if str(V2_TOOLS) not in sys.path:
    sys.path.insert(0, str(V2_TOOLS))

import m4_gatekeeper as gk  # noqa: E402


def _write_jsonl(path: Path, rows: list[dict], newline: str = "\n") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = newline.join(json.dumps(r, ensure_ascii=False) for r in rows) + newline
    path.write_bytes(text.encode("utf-8"))


class TestM4Gatekeeper(unittest.TestCase):
    def _seed_minimal_queues(self, qdir: Path) -> None:
        _write_jsonl(
            qdir / "UNCOVERED_PAGES_QUEUE.jsonl",
            [
                {"pdf_page": 30, "folio": 1, "position": 1, "v1_L": "A", "v1_M": "a"},
                {"pdf_page": 30, "folio": 1, "position": 2, "v1_L": "B", "v1_M": "b"},
                {"pdf_page": 36, "folio": 7, "position": 1, "v1_L": "C", "v1_M": "c"},
            ],
        )
        _write_jsonl(
            qdir / "R_BOUNDARY_FOLIO421_QUEUE.jsonl",
            [
                {"pdf_page": 455, "folio": 421, "position": 12, "v1_L": "x", "v1_R": "[空]"},
            ],
        )
        _write_jsonl(
            qdir / "DIRTY_TONE_LEGACY_QUEUE.jsonl",
            [
                {"pdf_page": 41, "folio": 12, "position": 4, "legacy_tone_marks_raw": {}},
            ],
        )
        _write_jsonl(
            qdir / "R_OVERFLOW_AUDIT_QUEUE.jsonl",
            [
                {"pdf_page": 458, "folio": 424, "position": 1, "v1_R_original": "[残]"},
            ],
        )
        _write_jsonl(
            qdir / "STRUCTURAL_ALIGN_QUEUE.jsonl",
            [
                {"pdf_page": 901, "folio": 863, "v1_position": 1, "kind": "PAGE_RETRY_EXHAUSTED"},
                {"pdf_page": 1014, "folio": 976, "v1_position": None, "kind": "V1_COLUMN_SHIFT_FULL_PAGE"},
            ],
        )
        _write_jsonl(
            qdir / "LR_HIGH_RISK_QUEUE.jsonl",
            [
                {"pdf_page": 1014, "folio": 976, "position": 1, "reasons": ["LR1_V1_COLUMN_SHIFT"]},
                {"pdf_page": 101, "folio": 72, "position": None, "teacher_record_id": "UST_F0072_L004",
                 "reasons": ["LR3_TEACHER_ONLY_ROW_MISSING_LR"]},
            ],
        )

    def test_valid_pass_with_row_added_and_teacher_id_pointer(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            qdir = base / "queues"
            rdir = base / "m4_resolutions"
            self._seed_minimal_queues(qdir)

            _write_jsonl(
                rdir / "m4_supplement_p0030_0035.jsonl",
                [
                    {
                        "pdf_page": 30, "folio": 1, "position": 1,
                        "v1_L": "A", "v1_M": "a", "ink_L": "A", "ink_M": "á",
                        "tone_marks_M": ["T01 (升斜)"],
                        "verdict": "V1_CONFIRMED", "note": "ok",
                    },
                    {
                        "pdf_page": 30, "folio": 1, "position": 2,
                        "v1_L": "B", "v1_M": "b", "ink_L": "B", "ink_M": "bà",
                        "tone_marks_M": ["T02 (降斜)"],
                        "verdict": "INK_CORRECTED", "note": "fixed",
                    },
                    {
                        "pdf_page": 30, "folio": 1, "position": 3,
                        "v1_L": "", "v1_M": "", "ink_L": "Extra", "ink_M": "câ",
                        "tone_marks_M": ["T03 (尖頂帽)"],
                        "verdict": "ROW_ADDED", "note": "missed line in v1",
                    },
                ],
            )
            _write_jsonl(
                rdir / "m4_r_boundary_p0455.jsonl",
                [
                    {
                        "pdf_page": 455, "folio": 421, "position": 12,
                        "v1_L": "x", "v1_R": "[空]", "ink_R": "",
                        "tone_marks_R": [],
                        "r_status": "CUTOFF_BLANK", "note": "blank",
                    },
                ],
            )
            _write_jsonl(
                rdir / "m4_dirty_tone_14p.jsonl",
                [
                    {
                        "pdf_page": 41, "folio": 12, "position": 4,
                        "legacy_tone_marks_M_raw": ["T04 (凹角)+上標n"],
                        "legacy_tone_marks_R_raw": ["無號/輕聲"],
                        "resolved_tone_marks_M": ["T05 (平橫)", "T04 (凹角)"],
                        "resolved_tone_marks_R": ["T00 (無標號)"],
                        "verification_source": "tile+ink_qa", "note": "cleaned",
                    },
                ],
            )
            _write_jsonl(
                rdir / "m4_r_overflow_audit_1263.jsonl",
                [
                    {
                        "pdf_page": 458, "folio": 424, "position": 1,
                        "classification": "DAMAGE_OR_EMPTY_MARKER",
                        "note": "[残]",
                    },
                ],
            )
            _write_jsonl(
                rdir / "m4_structural_todo_8p.jsonl",
                [
                    {
                        "pdf_page": 901, "folio": 863, "position": 1,
                        "ink_L": "L1", "ink_M": "M1", "ink_R": "",
                        "teacher_record_id": "UST_F0863_L001",
                        "verdict": "ALIGNED", "note": "pointer allowed",
                    },
                    {
                        "pdf_page": 1014, "folio": 976, "position": 1,
                        "ink_L": "L1", "ink_M": "M1", "ink_R": "",
                        "teacher_record_id": "UST_F0976_L001",
                        "verdict": "COLUMN_SHIFT_RESTORED", "note": "restored",
                    },
                ],
            )

            code, rep = gk.run_m4_gatekeeper(
                resolutions_dir=rdir,
                queues_dir=qdir,
                require_tracks=[
                    "supplement_p0030_0035",
                    "r_boundary_p0455",
                    "dirty_tone_14p",
                    "r_overflow_audit_1263",
                    "structural_todo_8p",
                ],
            )
            self.assertEqual(code, 0, rep)
            self.assertTrue(rep["passed"])
            sup = next(t for t in rep["tracks"] if t["track"] == "supplement_p0030_0035")
            self.assertEqual(sup["resolved"], 2)
            self.assertEqual(sup["added"], 1)

    def test_m4_g1_rejects_crlf_and_parse_error(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            qdir = base / "queues"
            rdir = base / "m4_resolutions"
            self._seed_minimal_queues(qdir)

            _write_jsonl(
                rdir / "m4_r_boundary_p0455.jsonl",
                [
                    {
                        "pdf_page": 455, "folio": 421, "position": 12,
                        "tone_marks_R": [], "r_status": "CUTOFF_BLANK",
                    }
                ],
                newline="\r\n",
            )
            code, rep = gk.run_m4_gatekeeper(resolutions_dir=rdir, queues_dir=qdir)
            self.assertEqual(code, 1)
            self.assertFalse(rep["gates"]["M4-G1_format_lf"]["passed"])

            # Corrupt JSON line
            (rdir / "m4_r_boundary_p0455.jsonl").write_bytes(b"{bad json\n")
            code2, rep2 = gk.run_m4_gatekeeper(resolutions_dir=rdir, queues_dir=qdir)
            self.assertEqual(code2, 1)
            self.assertFalse(rep2["gates"]["M4-G1_format_lf"]["passed"])

    def test_m4_g2_rejects_l12_forbidden_teacher_keys_including_nested(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            qdir = base / "queues"
            rdir = base / "m4_resolutions"
            self._seed_minimal_queues(qdir)

            for bad_key in ("teacher_H", "teacher_M", "teacher_raw_line", "teacher_text", "ipa_raw"):
                _write_jsonl(
                    rdir / "m4_r_boundary_p0455.jsonl",
                    [
                        {
                            "pdf_page": 455, "folio": 421, "position": 12,
                            "tone_marks_R": [], "r_status": "CUTOFF_BLANK",
                            "nested": {bad_key: "forbidden"},
                        }
                    ],
                )
                code, rep = gk.run_m4_gatekeeper(resolutions_dir=rdir, queues_dir=qdir)
                self.assertEqual(code, 1, f"should reject {bad_key}")
                self.assertFalse(rep["gates"]["M4-G2_l12_firewall"]["passed"])

    def test_m4_g3_rejects_non_canonical_tone_codes(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            qdir = base / "queues"
            rdir = base / "m4_resolutions"
            self._seed_minimal_queues(qdir)

            _write_jsonl(
                rdir / "m4_dirty_tone_14p.jsonl",
                [
                    {
                        "pdf_page": 41, "folio": 12, "position": 4,
                        "legacy_tone_marks_M_raw": ["T04 (凹角)+上標n"],
                        "legacy_tone_marks_R_raw": ["無號/輕聲"],
                        "resolved_tone_marks_M": ["T04 (凹角)+上標n"],
                        "resolved_tone_marks_R": ["T06[疑:T07]"],
                    }
                ],
            )
            code, rep = gk.run_m4_gatekeeper(resolutions_dir=rdir, queues_dir=qdir)
            self.assertEqual(code, 1)
            self.assertFalse(rep["gates"]["M4-G3_tone_whitelist"]["passed"])
            self.assertEqual(len(rep["gates"]["M4-G3_tone_whitelist"]["failures"]), 2)

    def test_m4_g4_rejects_duplicate_missing_and_bad_enum(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            qdir = base / "queues"
            rdir = base / "m4_resolutions"
            self._seed_minimal_queues(qdir)

            # Duplicate position 1 + missing position 2 + invalid verdict
            _write_jsonl(
                rdir / "m4_supplement_p0030_0035.jsonl",
                [
                    {
                        "pdf_page": 30, "folio": 1, "position": 1,
                        "tone_marks_M": ["T01 (升斜)"], "verdict": "V1_CONFIRMED",
                    },
                    {
                        "pdf_page": 30, "folio": 1, "position": 1,
                        "tone_marks_M": ["T01 (升斜)"], "verdict": "NOT_A_VERDICT",
                    },
                ],
            )
            code, rep = gk.run_m4_gatekeeper(resolutions_dir=rdir, queues_dir=qdir)
            self.assertEqual(code, 1)
            self.assertFalse(rep["gates"]["M4-G4_queue_conservation"]["passed"])
            sup = next(t for t in rep["tracks"] if t["track"] == "supplement_p0030_0035")
            self.assertEqual(sup["duplicates"], 1)
            self.assertEqual(sup["missing"], 1)

    def test_m4_g4_require_track_missing_exits_1_and_contract_errors_exit_2(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            qdir = base / "queues"
            rdir = base / "m4_resolutions"
            self._seed_minimal_queues(qdir)

            # Empty/nonexistent resolutions dir: default audit passes (exit 0), does NOT create rdir
            code0, rep0 = gk.run_m4_gatekeeper(resolutions_dir=rdir, queues_dir=qdir)
            self.assertEqual(code0, 0)
            self.assertFalse(rdir.exists())

            # --require-track on missing track -> exit 1
            code1, _ = gk.run_m4_gatekeeper(
                resolutions_dir=rdir, queues_dir=qdir, require_tracks=["r_boundary_p0455"]
            )
            self.assertEqual(code1, 1)

            # Unknown track -> ContractError (CLI exit 2)
            self.assertEqual(
                gk.main(["--resolutions-dir", str(rdir), "--queues-dir", str(qdir), "--require-track", "bogus"]),
                2,
            )

            # Missing queues dir -> CLI exit 2
            self.assertEqual(
                gk.main(["--resolutions-dir", str(rdir), "--queues-dir", str(base / "no_such_queues")]),
                2,
            )

    def test_live_repo_queues_read_only_audit(self) -> None:
        """Verify m4_gatekeeper runs cleanly read-only against real v2_corpus/queues."""
        code, rep = gk.run_m4_gatekeeper()
        self.assertIn(code, (0, 1))
        by_name = {t["track"]: t for t in rep["tracks"]}
        self.assertEqual(by_name["supplement_p0030_0035"]["expected"], 159)
        self.assertEqual(by_name["supplement_p0036_0040"]["expected"], 214)
        self.assertEqual(by_name["r_boundary_p0455"]["expected"], 7)
        self.assertEqual(by_name["dirty_tone_14p"]["expected"], 221)
        self.assertEqual(by_name["r_overflow_audit_1263"]["expected"], 1263)
        self.assertEqual(by_name["structural_todo_8p"]["expected"], 139)
        self.assertEqual(by_name["lr1_r_pre421"]["expected"], 480)
        self.assertEqual(by_name["lr3_teacher_only"]["expected"], 103)
        self.assertEqual(by_name["uncovered_entries"]["expected"], 599)
        self.assertEqual(by_name["lr1_l_high_risk"]["expected"], 1559)


if __name__ == "__main__":
    unittest.main()
