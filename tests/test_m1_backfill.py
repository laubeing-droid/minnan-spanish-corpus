#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit & live-artifact tests for DHS v2 D7 M1 hollow Core backfill (m4_m1_backfill.py).
Verifies:
  (a) Frozen DHS_p0835_1140_M1_FULL_5762.json SHA-256 is untouched;
  (b) architect_gatekeeper.py remains 1,103/1,103 PASS;
  (c) Zero placeholder `sio¹ hue⁵` or `sio-huê` left on backfilled rows;
  (d) M1_V2_BACKFILL_RECEIPT.json has ZERO UST.md verbatim text (L12 clean) and is LF-only;
  (e) Synthetic unit test covers non-hollow preservation, backfill + provenance + ink witness,
      duplicate anchor collision, and unresolved_unaligned handling.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V2_TOOLS = ROOT / "literature" / "workspace_m2_dhs834" / "v2_tools"
if str(V2_TOOLS) not in sys.path:
    sys.path.insert(0, str(V2_TOOLS))

import m4_m1_backfill as bf  # noqa: E402

FORBIDDEN_L12_KEYS = {"teacher_H", "teacher_M", "teacher_raw_line", "teacher_text", "ipa_raw"}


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


class TestM1Backfill(unittest.TestCase):
    def test_synthetic_backfill_preserves_non_hollow_and_clears_placeholders(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            m1_path = base / "DHS_M1_FROZEN.json"
            q_path = base / "QUEUE.json"
            v2_dir = base / "v2_pages"
            reads_dir = base / "reads"
            out_bf = base / "DHS_M1_BACKFILLED.json"
            out_rc = base / "RECEIPT.json"

            non_hollow = {
                "entry_id": "DHS0835-11",
                "layer_0_visual_anchor": {"page_pdf": 835, "page_folio": 797, "position_in_page": 11},
                "layer_1_diplomatic_raw": {"source_L": "L11", "source_H": "相會", "source_M": "sio hue", "source_R": ""},
                "layer_3_historical_phonology": {
                    "dhs_tone_class": ["T01 (升斜)", "T04 (凹角)"],
                    "reconstructed_17th_c_hokkien": "sio¹ hue⁶",
                },
                "layer_4_modern_tai_lo": {"tai_lo_standard": "sio-huē", "hanzi_standard": "相會"},
            }
            hollow_ok = {
                "entry_id": "DHS0835-01",
                "layer_0_visual_anchor": {"page_pdf": 835, "page_folio": 797, "position_in_page": 1},
                "layer_1_diplomatic_raw": {"source_L": "preguntar", "source_H": "", "source_M": "", "source_R": ""},
                "layer_3_historical_phonology": {
                    "dhs_tone_class": ["T01 (升斜)", "T05 (平橫)"],
                    "reconstructed_17th_c_hokkien": "sio¹ hue⁵",
                },
                "layer_4_modern_tai_lo": {"tai_lo_standard": "sio-huê", "hanzi_standard": ""},
            }
            hollow_dup = {
                "entry_id": "D01",
                "layer_0_visual_anchor": {"page_pdf": 835, "page_folio": 797, "position_in_page": 1},
                "layer_1_diplomatic_raw": {"source_L": "", "source_H": "", "source_M": "", "source_R": ""},
                "layer_3_historical_phonology": {"dhs_tone_class": [], "reconstructed_17th_c_hokkien": "sio¹ hue⁵"},
                "layer_4_modern_tai_lo": {"tai_lo_standard": "sio-huê", "hanzi_standard": ""},
            }
            hollow_no_teacher = {
                "entry_id": "DHS0835-02",
                "layer_0_visual_anchor": {"page_pdf": 835, "page_folio": 797, "position_in_page": 2},
                "layer_1_diplomatic_raw": {"source_L": "x", "source_H": "", "source_M": "", "source_R": ""},
                "layer_3_historical_phonology": {"dhs_tone_class": [], "reconstructed_17th_c_hokkien": "sio¹ hue⁵"},
                "layer_4_modern_tai_lo": {"tai_lo_standard": "sio-huê", "hanzi_standard": ""},
            }

            bf.write_lf_json(m1_path, {"metadata": {}, "entries": [non_hollow, hollow_ok, hollow_dup, hollow_no_teacher]})
            bf.write_lf_json(q_path, {"total_entries": 3, "pages": {"835": []}})
            bf.write_lf_json(
                v2_dir / "v2_page_p0835.json",
                {
                    "pdf_page": 835,
                    "entries": [
                        {
                            "v1_position": 1,
                            "diplomatic_manuscript": {"v1_tone_marks_M": ["T04 (凹角)"]},
                            "teacher_normalized": {
                                "record_id": "UST_F0797_L001",
                                "H": "問",
                                "romanization_joined": "muŷⁿ",
                                "ipa_joined": "muĩ⁶",
                            },
                            "hm_resolution_status": "ADOPTED_TEACHER_PER_D4",
                            "alignment_method": "ATTEMPT_1_EXACT_POS_1TO1",
                        },
                        {
                            "v1_position": 2,
                            "diplomatic_manuscript": {},
                            "teacher_normalized": None,
                            "hm_resolution_status": "TEACHER_UNCOVERED_ENTRY_PENDING_VISUAL",
                        },
                    ],
                },
            )
            reads_dir.mkdir(parents=True, exist_ok=True)
            (reads_dir / "read_p0835.jsonl").write_bytes(
                (
                    json.dumps({"type": "coverage", "pdf_page": 835, "strips": ["p0835_s1.png"]}) + "\n"
                    + json.dumps({"pdf_page": 835, "line": 1, "ink": "muŷⁿ .", "verdict": "ok"}) + "\n"
                ).encode("utf-8")
            )

            m1_sha_before = bf.sha256_file(m1_path)
            rc = bf.run_backfill(
                m1_master_path=m1_path,
                hollow_queue_path=q_path,
                v2_pages_dir=v2_dir,
                ink_reads_dir=reads_dir,
                out_backfilled_path=out_bf,
                out_receipt_path=out_rc,
                verify_architect_gatekeeper=False,
            )
            self.assertEqual(bf.sha256_file(m1_path), m1_sha_before)
            self.assertEqual(rc["counts"]["total"], 4)
            self.assertEqual(rc["counts"]["untouched_disambiguated"], 1)
            self.assertEqual(rc["counts"]["backfilled_from_teacher"], 1)
            self.assertEqual(rc["counts"]["unresolved_unaligned"], 2)
            self.assertEqual(rc["counts"]["remaining_placeholder_on_backfilled"], 0)
            self.assertEqual(rc["unresolved_breakdown"]["DUPLICATE_M1_ANCHOR_COLLISION"], 1)

            out_doc = json.loads(out_bf.read_text("utf-8"))
            self.assertEqual(out_doc["entries"][0], non_hollow)
            e1 = out_doc["entries"][1]
            self.assertEqual(e1["layer_1_diplomatic_raw"]["source_H"], "問")
            self.assertEqual(e1["layer_1_diplomatic_raw"]["source_M"], "muŷⁿ")
            self.assertEqual(e1["layer_3_historical_phonology"]["reconstructed_17th_c_hokkien"], "muĩ⁶")
            self.assertEqual(e1["layer_4_modern_tai_lo"]["tai_lo_standard"], "")
            self.assertEqual(e1["legacy_m1_placeholder_raw"]["reconstructed_17th_c_hokkien"], "sio¹ hue⁵")
            self.assertEqual(e1["backfill_provenance"]["teacher_record_id"], "UST_F0797_L001")
            self.assertEqual(e1["backfill_provenance"]["ink_witness"]["ink"], "muŷⁿ .")

            # Receipt must be LF-only and L12 clean
            rc_bytes = out_rc.read_bytes()
            self.assertEqual(rc_bytes.count(b"\r\n"), 0)
            self.assertNotIn("muŷⁿ", rc_bytes.decode("utf-8"))
            self.assertNotIn("muĩ⁶", rc_bytes.decode("utf-8"))
            self.assertFalse(_collect_keys(rc) & FORBIDDEN_L12_KEYS)

    def test_live_backfill_artifacts_and_architect_gatekeeper(self) -> None:
        """Verify live generated backfill file & receipt satisfy all D7 + L12 + gatekeeper invariants."""
        self.assertTrue(bf.DEFAULT_OUT_BACKFILLED.is_file(), "Run m4_m1_backfill.py first")
        self.assertTrue(bf.DEFAULT_OUT_RECEIPT.is_file(), "Run m4_m1_backfill.py first")

        # (a) Source M1 master SHA-256 matches receipt and is unchanged
        rc_bytes = bf.DEFAULT_OUT_RECEIPT.read_bytes()
        self.assertEqual(rc_bytes.count(b"\r\n"), 0)
        rc = json.loads(rc_bytes.decode("utf-8"))
        self.assertEqual(bf.sha256_file(bf.DEFAULT_M1_MASTER), rc["sources"]["m1_master_sha256"])
        self.assertTrue(rc["sources"]["m1_master_sha256_unchanged"])
        self.assertEqual(bf.sha256_file(bf.DEFAULT_OUT_BACKFILLED), rc["output"]["backfilled_sha256"])

        # (b) architect_gatekeeper.py still 1,103/1,103 PASS
        proc = subprocess.run(
            [sys.executable, "-X", "utf8", str(ROOT / "architect_gatekeeper.py")],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("1103/1103", proc.stdout)
        self.assertTrue(rc["architect_gatekeeper_unaffected"])

        # (c) 0 placeholder `sio¹ hue⁵` or `sio-huê` left on backfilled rows, conservation = 5,762
        out_doc = json.loads(bf.DEFAULT_OUT_BACKFILLED.read_text("utf-8"))
        entries = out_doc["entries"]
        self.assertEqual(len(entries), 5762)
        bf_rows = [e for e in entries if (e.get("backfill_provenance") or {}).get("status") == "BACKFILLED_FROM_TEACHER"]
        self.assertEqual(len(bf_rows), rc["counts"]["backfilled_from_teacher"])
        for e in bf_rows:
            self.assertNotEqual(
                (e["layer_3_historical_phonology"].get("reconstructed_17th_c_hokkien") or "").strip(),
                bf.PLACEHOLDER_IPA,
            )
            self.assertNotEqual(
                (e["layer_4_modern_tai_lo"].get("tai_lo_standard") or "").strip(),
                bf.PLACEHOLDER_TAILO,
            )
            self.assertIn("legacy_m1_placeholder_raw", e)
            self.assertTrue(e["backfill_provenance"].get("v2_page_sha256"))
            self.assertTrue(e["backfill_provenance"].get("teacher_record_id"))

        self.assertEqual(
            rc["counts"]["untouched_disambiguated"]
            + rc["counts"]["backfilled_from_teacher"]
            + rc["counts"]["unresolved_unaligned"],
            5762,
        )

        # (d) Receipt has ZERO UST verbatim text and ZERO forbidden L12 keys
        self.assertFalse(_collect_keys(rc) & FORBIDDEN_L12_KEYS)
        rc_text = rc_bytes.decode("utf-8")
        # Receipt must contain purely ASCII metadata/counts/SHAs (no CJK Hanzi or IPA diacritics from UST.md)
        self.assertTrue(rc_text.isascii(), "M1_V2_BACKFILL_RECEIPT.json should be pure ASCII (zero UST text)")


if __name__ == "__main__":
    unittest.main()
