#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit tests for DHS v2 M4 overlay release assembler (m4_assemble_release.py).
Verifies:
  1. Zero mutation of M2 v2_page_pNNNN.json & V2_MANIFEST.json (SHA-256 unchanged);
  2. Multi-track overlay merging (supplement + ROW_ADDED, structural ROW_SPLIT, lr3_teacher_only,
     r_boundary, r_overflow, dirty_tone, lr1_l, lr1_r, uncovered_entries + ink_qa_witness);
  3. Exact provenance SHA-256 matching on every assembled page and manifest;
  4. L12-clean pure summary receipt (ZERO UST text, ZERO forbidden L12 keys, LF-only);
  5. Idempotent assembly (running twice yields byte-for-byte identical pages, manifest & summary);
  6. Negative tests: refuses L12 forbidden keys, refuses CRLF overlays, refuses overwriting v2_pages_dir,
     and --require-complete fails when a track is incomplete.
"""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V2_TOOLS = ROOT / "literature" / "workspace_m2_dhs834" / "v2_tools"
if str(V2_TOOLS) not in sys.path:
    sys.path.insert(0, str(V2_TOOLS))

import m4_assemble_release as asm  # noqa: E402
import m4_gatekeeper as gk  # noqa: E402


def _write_jsonl(path: Path, rows: list[dict], newline: str = "\n") -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = (newline.join(json.dumps(r, ensure_ascii=False) for r in rows) + newline).encode("utf-8")
    path.write_bytes(raw)
    return hashlib.sha256(raw).hexdigest()


def _collect_keys(obj: object) -> set[str]:
    keys: set[str] = set()
    if isinstance(obj, dict):
        for k, v in obj.items():
            keys.add(str(k))
            keys |= _collect_keys(v)
    elif isinstance(obj, list):
        for item in obj:
            keys |= _collect_keys(item)
    return keys


def _collect_strings(obj: object) -> list[str]:
    out: list[str] = []
    if isinstance(obj, str):
        out.append(obj)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            out.append(str(k))
            out.extend(_collect_strings(v))
    elif isinstance(obj, list):
        for item in obj:
            out.extend(_collect_strings(item))
    return out


class TestM4Assembler(unittest.TestCase):
    def _seed_mini_corpus(self, base: Path) -> dict[str, Path]:
        v2_dir = base / "pages"
        qdir = base / "queues"
        rdir = base / "m4_resolutions"
        ink_dir = base / "ink_reads"
        out_dir = base / "m4_assembled"
        summary_path = base / "reports" / "M4_RELEASE_SUMMARY.json"
        v2_manifest = base / "V2_MANIFEST.json"

        # M2 pages: p0030 (supplement), p0101 (teacher_only + lr1_l + dirty_tone), p0901 (structural split)
        asm.write_lf_json(
            v2_dir / "v2_page_p0030.json",
            {
                "schema_version": "v2_page_v1",
                "pdf_page": 30,
                "entries": [
                    {
                        "v1_page": 30,
                        "v1_position": 1,
                        "diplomatic_manuscript": {"v1_L": "Abil", "v1_H": "", "v1_M": "ti", "v1_R": "", "v1_tone_marks_M": []},
                        "teacher_normalized": None,
                        "active_v2_fields": {"L": "Abil", "H": "", "M": "ti", "R": ""},
                    }
                ],
            },
        )
        asm.write_lf_json(
            v2_dir / "v2_page_p0101.json",
            {
                "schema_version": "v2_page_v1",
                "pdf_page": 101,
                "entries": [
                    {
                        "v1_page": 101,
                        "v1_position": 1,
                        "diplomatic_manuscript": {
                            "v1_L": "old_L",
                            "v1_H": "古",
                            "v1_M": "còu",
                            "v1_R": "ku",
                            "v1_tone_marks_M": ["無號/輕聲"],
                            "v1_tone_marks_R": ["T02 (降斜)"],
                        },
                        "teacher_normalized": {
                            "record_id": "UST_F0072_L001",
                            "H": "古",
                            "romanization_joined": "còu",
                            "ipa_joined": "kou³",
                        },
                        "active_v2_fields": {"L": "old_L", "H": "古", "M": "còu", "IPA": "kou³", "R": "ku"},
                    },
                    {
                        "v1_page": 101,
                        "v1_position": None,
                        "diplomatic_manuscript": {},
                        "teacher_normalized": {
                            "record_id": "UST_F0072_L004",
                            "H": "继",
                            "romanization_joined": "quêy",
                            "ipa_joined": "kue⁵",
                        },
                        "active_v2_fields": {"L": "", "H": "继", "M": "quêy", "IPA": "kue⁵", "R": ""},
                    },
                ],
            },
        )
        asm.write_lf_json(
            v2_dir / "v2_page_p0901.json",
            {
                "schema_version": "v2_page_v1",
                "pdf_page": 901,
                "entries": [
                    {
                        "v1_page": 901,
                        "v1_position": 1,
                        "diplomatic_manuscript": {"v1_L": "merged", "v1_H": "AB", "v1_M": "a b", "v1_R": "[残]"},
                        "teacher_normalized": None,
                        "active_v2_fields": {"L": "merged", "H": "AB", "M": "a b", "R": "[残]"},
                    }
                ],
            },
        )
        asm.write_lf_json(
            v2_manifest,
            {"total_v2_pages": 3, "v1_entries_total": 3, "aligned_rows_total": 4},
        )

        # Queues
        _write_jsonl(qdir / "UNCOVERED_PAGES_QUEUE.jsonl", [{"pdf_page": 30, "folio": 1, "position": 1}])
        _write_jsonl(qdir / "R_BOUNDARY_FOLIO421_QUEUE.jsonl", [])
        _write_jsonl(qdir / "DIRTY_TONE_LEGACY_QUEUE.jsonl", [{"pdf_page": 101, "folio": 72, "position": 1}])
        _write_jsonl(qdir / "R_OVERFLOW_AUDIT_QUEUE.jsonl", [{"pdf_page": 901, "folio": 863, "position": 1}])
        _write_jsonl(
            qdir / "STRUCTURAL_ALIGN_QUEUE.jsonl",
            [{"pdf_page": 901, "folio": 863, "v1_position": 1, "kind": "PAGE_RETRY_EXHAUSTED"}],
        )
        _write_jsonl(
            qdir / "LR_HIGH_RISK_QUEUE.jsonl",
            [
                {"pdf_page": 101, "folio": 72, "position": 1, "reasons": ["LR1_L_UNCERTAIN_OR_EMPTY"]},
                {
                    "pdf_page": 101,
                    "folio": 72,
                    "position": None,
                    "teacher_record_id": "UST_F0072_L004",
                    "reasons": ["LR3_TEACHER_ONLY_ROW_MISSING_LR"],
                },
            ],
        )
        _write_jsonl(qdir / "UNCOVERED_ENTRIES_QUEUE.jsonl", [])

        # Overlays
        _write_jsonl(
            rdir / "m4_supplement_p0030_0035.jsonl",
            [
                {
                    "pdf_page": 30,
                    "folio": 1,
                    "position": 1,
                    "ink_L": "Abil ink",
                    "ink_M": "tî",
                    "tone_marks_M": ["T03 (尖頂帽)"],
                    "verdict": "INK_CORRECTED",
                },
                {
                    "pdf_page": 30,
                    "folio": 1,
                    "position": 2,
                    "ink_L": "Added line",
                    "ink_M": "bō",
                    "tone_marks_M": ["T05 (平橫)"],
                    "verdict": "ROW_ADDED",
                },
            ],
        )
        _write_jsonl(
            rdir / "m4_dirty_tone_14p.jsonl",
            [
                {
                    "pdf_page": 101,
                    "folio": 72,
                    "position": 1,
                    "resolved_tone_marks_M": ["T02 (降斜)"],
                    "resolved_tone_marks_R": ["T02 (降斜)"],
                    "verification_source": "tile+ink_qa",
                }
            ],
        )
        _write_jsonl(
            rdir / "m4_lr1_l_high_risk_p0041_0250.jsonl",
            [{"pdf_page": 101, "folio": 72, "position": 1, "ink_L": "nuevo_L", "verdict": "INK_CORRECTED"}],
        )
        _write_jsonl(
            rdir / "m4_lr3_teacher_only.jsonl",
            [
                {
                    "pdf_page": 101,
                    "folio": 72,
                    "teacher_record_id": "UST_F0072_L004",
                    "ink_L": "continuar",
                    "ink_M": "quêy",
                    "ink_R": "kî",
                    "tone_marks_R": ["T03 (尖頂帽)"],
                    "verdict": "TEACHER_ONLY_MAPPED",
                }
            ],
        )
        _write_jsonl(
            rdir / "m4_structural_todo_8p.jsonl",
            [
                {
                    "pdf_page": 901,
                    "folio": 863,
                    "position": 1,
                    "v1_position": 1,
                    "teacher_record_id": "UST_F0863_L001",
                    "ink_L": "row1",
                    "ink_H": "甲",
                    "ink_M": "câ",
                    "ink_R": "",
                    "verdict": "ROW_SPLIT",
                },
                {
                    "pdf_page": 901,
                    "folio": 863,
                    "position": 2,
                    "v1_position": 1,
                    "teacher_record_id": "UST_F0863_L002",
                    "ink_L": "row2",
                    "ink_H": "乙",
                    "ink_M": "îr",
                    "ink_R": "",
                    "verdict": "ROW_SPLIT",
                },
            ],
        )
        _write_jsonl(
            rdir / "m4_r_overflow_audit_1263.jsonl",
            [
                {
                    "pdf_page": 901,
                    "folio": 863,
                    "position": 1,
                    "classification": "DAMAGE_OR_EMPTY_MARKER",
                    "visual_verdict": None,
                }
            ],
        )

        # Ink QA witness
        _write_jsonl(
            ink_dir / "read_p0101.jsonl",
            [
                {"type": "coverage", "pdf_page": 101, "strips": ["p0101_s1.png"]},
                {"pdf_page": 101, "line": 1, "ink": "còu .", "verdict": "ok"},
            ],
        )

        return {
            "v2_dir": v2_dir,
            "v2_manifest": v2_manifest,
            "qdir": qdir,
            "rdir": rdir,
            "ink_dir": ink_dir,
            "out_dir": out_dir,
            "summary": summary_path,
        }

    def test_assembly_provenance_l12_clean_and_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = self._seed_mini_corpus(Path(td))
            before_m2_shas = {f.name: asm.sha256_file(f) for f in sorted(p["v2_dir"].glob("*.json"))}
            before_mf_sha = asm.sha256_file(p["v2_manifest"])

            s1 = asm.assemble_release(
                v2_pages_dir=p["v2_dir"],
                v2_manifest_path=p["v2_manifest"],
                resolutions_dir=p["rdir"],
                queues_dir=p["qdir"],
                ink_reads_dir=p["ink_dir"],
                out_assembled_dir=p["out_dir"],
                out_summary_path=p["summary"],
            )

            # 1. Zero mutation of M2 files
            after_m2_shas = {f.name: asm.sha256_file(f) for f in sorted(p["v2_dir"].glob("*.json"))}
            self.assertEqual(before_m2_shas, after_m2_shas)
            self.assertEqual(before_mf_sha, asm.sha256_file(p["v2_manifest"]))

            # 2. Conservation & multi-track merge checks
            c = s1["conservation"]
            self.assertEqual(c["assembled_pages"], 3)
            self.assertEqual(c["original_v2_entries_total"], 4)
            self.assertEqual(c["m4_added_or_split_entries"], 2)  # p0030 ROW_ADDED + p0901 ROW_SPLIT pos 2
            self.assertEqual(c["assembled_entries_total"], 6)
            self.assertEqual(c["m4_records_unmatched"], 0)
            self.assertEqual(s1["non_canonical_tone_violations"], 0)

            # Verify p0101 multi-track overlap (dirty_tone + lr1_l + ink_witness) & teacher_only
            p101 = json.loads((p["out_dir"] / "v2_m4_p0101.json").read_text("utf-8"))
            e0 = p101["entries"][0]
            self.assertEqual(e0["active_m4_fields"]["L"], "nuevo_L")
            self.assertEqual(e0["active_m4_fields"]["tone_marks_M"], ["T02 (降斜)"])
            self.assertEqual(e0["ink_qa_witness"]["ink"], "còu .")
            self.assertEqual(
                sorted(e0["m4_overlay_resolutions"].keys()),
                ["dirty_tone_14p", "lr1_l_high_risk"],
            )
            e1 = p101["entries"][1]
            self.assertEqual(e1["active_m4_fields"]["L"], "continuar")
            self.assertEqual(e1["active_m4_fields"]["R"], "kî")
            self.assertEqual(e1["active_m4_fields"]["H"], "继")  # preserved teacher D4 H

            # Verify p0901 split + overflow clear
            p901 = json.loads((p["out_dir"] / "v2_m4_p0901.json").read_text("utf-8"))
            self.assertEqual(len(p901["entries"]), 2)
            self.assertEqual(p901["entries"][0]["active_m4_fields"]["H"], "甲")
            self.assertEqual(p901["entries"][0]["active_m4_fields"]["R"], "")
            self.assertEqual(p901["entries"][1]["m4_row_origin"], "M4_STRUCTURAL_SPLIT")
            self.assertEqual(p901["entries"][1]["active_m4_fields"]["H"], "乙")

            # Verify provenance SHA matches overlay file on disk
            sup_sha = asm.sha256_file(p["rdir"] / "m4_supplement_p0030_0035.jsonl")
            self.assertEqual(s1["overlay_file_sha256s"]["m4_supplement_p0030_0035.jsonl"], sup_sha)
            p30 = json.loads((p["out_dir"] / "v2_m4_p0030.json").read_text("utf-8"))
            self.assertEqual(p30["m4_assembly"]["source_overlay_sha256s"]["m4_supplement_p0030_0035.jsonl"], sup_sha)

            # 3. L12-clean pure summary receipt (LF-only, 0 forbidden keys, only ASCII or canonical tone codes)
            self.assertEqual(s1["folio_boundary_shifts_annotated"], 10)
            self.assertEqual(len(s1["folio_boundary_shifts"]), 10)
            self.assertEqual(len(asm._shifts_for_page(823)), 1)
            self.assertEqual(asm._shifts_for_page(823)[0]["page_role"], "TEACHER_PAGE")
            self.assertEqual(asm._shifts_for_page(824)[0]["page_role"], "PHYSICAL_PAGE")
            raw_sum = p["summary"].read_bytes()
            self.assertEqual(raw_sum.count(b"\r\n"), 0)
            self.assertFalse(_collect_keys(s1) & gk.FORBIDDEN_TEACHER_KEYS)
            for s in _collect_strings(s1):
                self.assertTrue(
                    s.isascii() or s in gk.CANONICAL_TONE_CODES,
                    f"Non-ASCII/non-canonical-tone string leaked into M4_RELEASE_SUMMARY.json: {s!r}",
                )

            # 4. Idempotence: second run produces byte-for-byte identical outputs
            snap1 = {f.name: f.read_bytes() for f in sorted(p["out_dir"].glob("*.json"))}
            sum1_bytes = p["summary"].read_bytes()
            asm.assemble_release(
                v2_pages_dir=p["v2_dir"],
                v2_manifest_path=p["v2_manifest"],
                resolutions_dir=p["rdir"],
                queues_dir=p["qdir"],
                ink_reads_dir=p["ink_dir"],
                out_assembled_dir=p["out_dir"],
                out_summary_path=p["summary"],
            )
            snap2 = {f.name: f.read_bytes() for f in sorted(p["out_dir"].glob("*.json"))}
            self.assertEqual(snap1, snap2)
            self.assertEqual(sum1_bytes, p["summary"].read_bytes())

    def test_negative_guards_l12_crlf_overwrite_and_require_complete(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = self._seed_mini_corpus(Path(td))

            # Refuse overwriting v2_pages_dir
            with self.assertRaises(ValueError):
                asm.assemble_release(
                    v2_pages_dir=p["v2_dir"],
                    v2_manifest_path=p["v2_manifest"],
                    resolutions_dir=p["rdir"],
                    queues_dir=p["qdir"],
                    out_assembled_dir=p["v2_dir"],
                    out_summary_path=p["summary"],
                )

            # --require-complete fails when not all 10 tracks are complete
            with self.assertRaises(RuntimeError):
                asm.assemble_release(
                    v2_pages_dir=p["v2_dir"],
                    v2_manifest_path=p["v2_manifest"],
                    resolutions_dir=p["rdir"],
                    queues_dir=p["qdir"],
                    out_assembled_dir=p["out_dir"],
                    out_summary_path=p["summary"],
                    require_complete=True,
                )

            # Reject L12 forbidden teacher_H key in overlay
            _write_jsonl(
                p["rdir"] / "m4_lr1_l_high_risk_p0041_0250.jsonl",
                [{"pdf_page": 101, "folio": 72, "position": 1, "ink_L": "x", "teacher_H": "LEAK", "verdict": "INK_CORRECTED"}],
            )
            with self.assertRaises(ValueError):
                asm.assemble_release(
                    v2_pages_dir=p["v2_dir"],
                    v2_manifest_path=p["v2_manifest"],
                    resolutions_dir=p["rdir"],
                    queues_dir=p["qdir"],
                    out_assembled_dir=p["out_dir"],
                    out_summary_path=p["summary"],
                )

            # Reject CRLF overlay
            _write_jsonl(
                p["rdir"] / "m4_lr1_l_high_risk_p0041_0250.jsonl",
                [{"pdf_page": 101, "folio": 72, "position": 1, "ink_L": "x", "verdict": "INK_CORRECTED"}],
                newline="\r\n",
            )
            with self.assertRaises(ValueError):
                asm.assemble_release(
                    v2_pages_dir=p["v2_dir"],
                    v2_manifest_path=p["v2_manifest"],
                    resolutions_dir=p["rdir"],
                    queues_dir=p["qdir"],
                    out_assembled_dir=p["out_dir"],
                    out_summary_path=p["summary"],
                )


if __name__ == "__main__":
    unittest.main()
