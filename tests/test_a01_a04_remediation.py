#!/usr/bin/env python3
"""Real counterexample regression tests for A01 (Global record_id uniqueness)
and A02 (Exact record-bound Wave 8 overlay patching).
"""

from __future__ import annotations

import csv
import json
import re
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS_DIR = REPO_ROOT / "literature" / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import corpus_search as cs  # noqa: E402


class A01RecordIdUniquenessTests(unittest.TestCase):
    def test_global_record_id_uniqueness_all_19_books(self) -> None:
        seen: set[str] = set()
        total = 0
        for rec in cs.iter_all_records(repo_root=REPO_ROOT, overlay_path=None):
            rid = rec["record_id"]
            self.assertNotIn(rid, seen, f"Duplicate record_id found: {rid}")
            seen.add(rid)
            total += 1
        self.assertEqual(total, 107308)
        self.assertEqual(len(seen), 107308)

    def test_counterexample_sbb_p26_six_distinct_record_ids(self) -> None:
        spec = [s for s in cs.CORPUS_REGISTRY if s.book_id == "B09_Diaz_1643_SBB"][0]
        p26_records = []
        for rel, page in cs.iter_book_pages(spec, REPO_ROOT):
            if int(page.get("pdf_page", 0)) == 26:
                p26_records = cs.extract_page_records(spec, page, rel)
                break
        self.assertEqual(len(p26_records), 12)

        by_hanzi = {r["hanzi"]: r for r in p26_records}
        targets = ["蹌", "牆", "翔", "斨", "檣", "嬙"]
        for hz in targets:
            self.assertIn(hz, by_hanzi, f"Missing expected p.26 entry {hz}")

        rids = [by_hanzi[hz]["record_id"] for hz in targets]
        self.assertEqual(len(set(rids)), 6, f"Expected 6 distinct record_ids, got {rids}")

        # Verify col & row are explicitly preserved in entry_ref & record_id
        self.assertEqual(by_hanzi["蹌"]["record_id"], "B09_Diaz_1643_SBB:p0026:c1:r1:e1")
        self.assertEqual(by_hanzi["斨"]["record_id"], "B09_Diaz_1643_SBB:p0026:c1:r2:e2")
        self.assertEqual(by_hanzi["牆"]["record_id"], "B09_Diaz_1643_SBB:p0026:c2:r1:e5")
        self.assertEqual(by_hanzi["檣"]["record_id"], "B09_Diaz_1643_SBB:p0026:c2:r2:e6")
        self.assertEqual(by_hanzi["翔"]["record_id"], "B09_Diaz_1643_SBB:p0026:c3:r1:e9")
        self.assertEqual(by_hanzi["嬙"]["record_id"], "B09_Diaz_1643_SBB:p0026:c3:r2:e10")

        # Verify distinct glosses preserved
        self.assertIn("Andar a pressa", by_hanzi["蹌"]["gloss"])
        self.assertIn("Pared tapia", by_hanzi["牆"]["gloss"])
        self.assertIn("Volar, las aves", by_hanzi["翔"]["gloss"])
        self.assertIn("Lança", by_hanzi["斨"]["gloss"])
        self.assertIn("Arbol de navio", by_hanzi["檣"]["gloss"])
        self.assertIn("Muger", by_hanzi["嬙"]["gloss"])

    def test_sqlite_schema_enforces_unique_record_id(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db_path = Path(tmp) / "dup_test.db"
            dup_rec = {
                "record_id": "TEST:p0001:entry:1",
                "book_id": "TEST",
                "book_title": "Test",
                "year": 1643,
                "year_display": "1643",
                "source_id": "TEST",
                "pdf_page": 1,
                "folio_label": "p.1",
                "section_type": "dictionary",
                "raw_section_type": "dictionary",
                "canonical_section": "BODY_LEXICON",
                "entry_ref": "entry:1",
                "hanzi": "蹌",
                "romanization": "Çiām",
                "gloss": "Andar",
                "diplomatic_line": "蹌 | Çiām | Andar",
                "source_file": "test.jsonl",
                "overlay_text": None,
                "overlay_status": "raw",
                "overlay_patch_id": None,
            }
            with self.assertRaises(sqlite3.IntegrityError):
                cs.build_sqlite_cache(db_path, [dup_rec, dict(dup_rec)])

    def test_record_id_migration_map_complete(self) -> None:
        map_path = REPO_ROOT / "corpus_index" / "record_id_migration_map.json"
        self.assertTrue(map_path.exists())
        data = json.loads(map_path.read_text(encoding="utf-8"))
        self.assertEqual(data["total_corpus_records"], 107308)
        self.assertEqual(data["unique_new_record_ids"], 107308)
        self.assertEqual(data["former_colliding_groups_resolved"], 1900)
        self.assertEqual(data["former_colliding_records_resolved"], 5700)
        self.assertEqual(
            data["migrations"]["B09_Diaz_1643_SBB:p0026:entry:1"],
            [
                "B09_Diaz_1643_SBB:p0026:c1:r1:e1",
                "B09_Diaz_1643_SBB:p0026:c2:r1:e5",
                "B09_Diaz_1643_SBB:p0026:c3:r1:e9",
            ],
        )


class A02ExactOverlayBindingTests(unittest.TestCase):
    def test_counterexample_w8_011_leiden_p77_exact_binding(self) -> None:
        patches = cs.load_overlay_patches(cs.DEFAULT_OVERLAY_PATH)
        spec = [s for s in cs.CORPUS_REGISTRY if s.book_id == "B09_Diaz_1643_Leiden"][0]
        p77_records = []
        for rel, page in cs.iter_book_pages(spec, REPO_ROOT):
            if int(page.get("pdf_page", 0)) == 77:
                p77_records = [
                    cs.apply_overlay(r, patches)
                    for r in cs.extract_page_records(spec, page, rel)
                ]
                break

        by_ref = {r["entry_ref"]: r for r in p77_records}
        e7 = by_ref["entry:7"]
        e11 = by_ref["entry:11"]

        # Both raw entries are 窔, with distinct glosses
        self.assertEqual(e7["hanzi"], "窔")
        self.assertIn("Lugar obscuro de la Casa", e7["gloss"])
        self.assertEqual(e11["hanzi"], "窔")
        self.assertIn("室東南隅", e11["gloss"])

        # W8-011 MUST attach ONLY to entry:7 and NOT entry:11
        self.assertEqual(e7["overlay_patch_id"], "W8-011")
        self.assertEqual(e7["overlay_text"], "宎")
        self.assertEqual(e7["overlay_status"], "CORRECTED")
        self.assertIsNone(e11["overlay_patch_id"])
        self.assertIsNone(e11["overlay_text"])
        self.assertEqual(e11["overlay_status"], "raw")

    def test_counterexample_w8_170_sbb_p424_exact_binding(self) -> None:
        patches = cs.load_overlay_patches(cs.DEFAULT_OVERLAY_PATH)
        spec = [s for s in cs.CORPUS_REGISTRY if s.book_id == "B09_Diaz_1643_SBB"][0]
        p424_records = []
        for rel, page in cs.iter_book_pages(spec, REPO_ROOT):
            if int(page.get("pdf_page", 0)) == 424:
                p424_records = [
                    cs.apply_overlay(r, patches)
                    for r in cs.extract_page_records(spec, page, rel)
                ]
                break

        by_ref = {r["entry_ref"]: r for r in p424_records}
        c2r4 = by_ref["entry:c2r4"]
        c3r2 = by_ref["entry:c3r2"]

        # Both raw entries are 麽
        self.assertEqual(c2r4["hanzi"], "麽")
        self.assertIn("Como?", c2r4["gloss"])
        self.assertEqual(c3r2["hanzi"], "麽")
        self.assertIn("Que ay?", c3r2["gloss"])

        # W8-170 MUST attach ONLY to entry:c2r4 and NOT entry:c3r2
        self.assertEqual(c2r4["overlay_patch_id"], "W8-170")
        self.assertEqual(c2r4["overlay_text"], "麼")
        self.assertEqual(c2r4["overlay_status"], "CORRECTED")
        self.assertIsNone(c3r2["overlay_patch_id"])
        self.assertIsNone(c3r2["overlay_text"])
        self.assertEqual(c3r2["overlay_status"], "raw")

    def test_page_wildcard_and_unbound_patches_refused(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            overlay_p = Path(tmp) / "test_overlay.jsonl"
            rows = [
                # Wildcard patch (no target_record_id, no entry_ref) -> MUST be refused
                {
                    "patch_id": "T-WILD",
                    "source_id": "B09_Diaz_1643_Leiden",
                    "pdf_page": 77,
                    "old_text": "窔",
                    "new_text": "宎",
                    "status": "CORRECTED",
                },
                # Ambiguous unbound -> MUST be refused
                {
                    "patch_id": "T-UNBOUND",
                    "source_id": "B09_Diaz_1643_Leiden",
                    "pdf_page": 77,
                    "target_record_id": "B09_Diaz_1643_Leiden:p0077:entry:7",
                    "target_entry_ref": "entry:7",
                    "old_text": "窔",
                    "new_text": "宎",
                    "status": "CORRECTED",
                    "binding_status": "AMBIGUOUS_UNBOUND",
                },
                # Exact bound but wrong old_text -> MUST be refused
                {
                    "patch_id": "T-BADOLD",
                    "source_id": "B09_Diaz_1643_Leiden",
                    "pdf_page": 77,
                    "target_record_id": "B09_Diaz_1643_Leiden:p0077:entry:7",
                    "target_entry_ref": "entry:7",
                    "old_text": "NONEXISTENT_TEXT",
                    "new_text": "宎",
                    "status": "CORRECTED",
                    "binding_status": "EXACT_UNIQUE_BOUND",
                },
            ]
            overlay_p.write_text(
                "\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n",
                encoding="utf-8",
            )
            patches, stats = cs.load_overlay_patches_with_stats(overlay_p)
            self.assertEqual(stats["total_patches"], 3)
            self.assertEqual(stats["unbound_refused"], 2)

            rec = {
                "record_id": "B09_Diaz_1643_Leiden:p0077:entry:7",
                "book_id": "B09_Diaz_1643_Leiden",
                "source_id": "B09_Diaz_1643_Leiden",
                "pdf_page": 77,
                "entry_ref": "entry:7",
                "diplomatic_line": "窔 | yào | Lugar obscuro de la Casa. retrete.",
                "overlay_text": None,
                "overlay_status": "raw",
                "overlay_patch_id": None,
            }
            out = cs.apply_overlay(rec, patches)
            self.assertEqual(out["overlay_status"], "raw")
            self.assertIsNone(out["overlay_patch_id"])

    def test_wave8_overlay_provenance_and_manifest_reconciliation(self) -> None:
        overlay_path = REPO_ROOT / "docs" / "qa_cross_audit" / "wave8_overlay_patches.jsonl"
        lines = [l for l in overlay_path.read_text(encoding="utf-8").splitlines() if l.strip()]
        self.assertEqual(len(lines), 339)

        seen_pids = set()
        bound = 0
        unbound = 0
        for line in lines:
            obj = json.loads(line)
            seen_pids.add(obj["patch_id"])
            self.assertEqual(obj["adjudicator_source"], "ai_visual_crop_unverified_by_human_expert")
            self.assertIn(obj["binding_status"], ("EXACT_UNIQUE_BOUND", "AMBIGUOUS_UNBOUND"))
            self.assertIn("target_record_id", obj)
            self.assertIn("target_entry_ref", obj)
            self.assertIn("target_field", obj)
            if obj["binding_status"] == "EXACT_UNIQUE_BOUND":
                self.assertTrue(obj["target_record_id"])
                self.assertTrue(obj["target_entry_ref"])
                bound += 1
            else:
                self.assertIsNone(obj["target_record_id"])
                unbound += 1

        self.assertEqual(len(seen_pids), 339)
        self.assertEqual(bound + unbound, 339)

        manifest = json.loads(
            (REPO_ROOT / "corpus_index" / "corpus_manifest.json").read_text(encoding="utf-8")
        )
        self.assertEqual(manifest["total_records_indexed"], 107308)
        self.assertEqual(manifest["unique_record_ids"], 107308)
        self.assertEqual(manifest["record_id_collisions"], 0)
        self.assertEqual(manifest["overlay_patch_count"], 339)
        self.assertEqual(manifest["overlay_exact_unique_bound"], bound)
        self.assertEqual(manifest["overlay_ambiguous_unbound"], unbound)
        self.assertLessEqual(manifest["total_overlaid_records"], bound)
        self.assertLessEqual(manifest["total_overlaid_records"], 339)

    def test_lf_only_no_bom_on_r1_artifacts(self) -> None:
        targets = [
            REPO_ROOT / "literature" / "tools" / "corpus_search.py",
            REPO_ROOT / "corpus_index" / "corpus_manifest.json",
            REPO_ROOT / "corpus_index" / "CORPUS_INDEX_README.md",
            REPO_ROOT / "corpus_index" / "record_id_migration_map.json",
            REPO_ROOT / "docs" / "qa_cross_audit" / "wave8_overlay_patches.jsonl",
            REPO_ROOT / "docs" / "qa_cross_audit" / "OVERLAY_BINDING_AUDIT_20261231.md",
            REPO_ROOT / "tests" / "test_a01_a04_remediation.py",
        ]
        for p in targets:
            data = p.read_bytes()
            self.assertNotIn(b"\r", data, f"CR byte found in {p}")
            self.assertFalse(data.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM found in {p}")


class R4CrossVersionRegressionTests(unittest.TestCase):
    def test_db02_zero_p1_p2_citations_and_5999_occurrences(self) -> None:
        db2_path = REPO_ROOT / "docs" / "thematic_databases" / "DB_02_MANILA_TRILOGY_SOUND_MATRIX.json"
        db2 = json.loads(db2_path.read_text(encoding="utf-8"))
        stats = db2["summary_statistics"]
        self.assertEqual(stats["total_attested_occurrences"], 5999)
        self.assertEqual(sum(stats["occurrences_by_book"].values()), 5999)
        self.assertEqual(stats["deduplicated_pages_total"], 1398)
        self.assertEqual(stats["calibration_p12_occurrences_removed"], 10)

        p12_hits = []

        def _scan_citations(obj: object, path: str) -> None:
            if isinstance(obj, dict):
                src = str(obj.get("source_id", "") or obj.get("source", "") or obj.get("book_id", ""))
                page = obj.get("pdf_page")
                if "21_ONB_Sin282A_131DA152" in src and page in (1, 2, "1", "2"):
                    p12_hits.append((path, obj))
                for k, v in obj.items():
                    if k in ("excluded_calibration_pages", "a04_deduplication_log"):
                        continue
                    _scan_citations(v, f"{path}.{k}")
            elif isinstance(obj, list):
                for idx, item in enumerate(obj):
                    _scan_citations(item, f"{path}[{idx}]")

        _scan_citations(db2["clusters"], "clusters")
        self.assertEqual(len(p12_hits), 0, f"Found p.1/p.2 citations in DB_02 clusters: {p12_hits[:5]}")

    def test_comp01_and_comp02_json_md_headline_parity(self) -> None:
        c1_json = json.loads(
            (REPO_ROOT / "docs" / "comparative_editions" / "COMP_01_ANGELICA_VS_BNF.json").read_text(
                encoding="utf-8"
            )
        )
        c1_md = (REPO_ROOT / "docs" / "comparative_editions" / "COMP_01_ANGELICA_VS_BNF.md").read_text(
            encoding="utf-8"
        )
        s1 = c1_json["summary_counts"]
        self.assertEqual(s1["total_collation_rows"], 1080)
        self.assertEqual(s1["matched_1to1_total"], 1036)
        self.assertEqual(s1["bnf_entries_anchored_with_rome_hanzi_total"], 1039)
        self.assertEqual(s1["independent_bnf_only_lemmas"], 0)
        self.assertEqual(s1["low_threshold_divergence_rows"], 15)
        self.assertEqual(s1["high_agreement_rows_with_non_identical_normalized_text"], 241)
        for token in ("1,080", "1,077", "1,039", "1,036", "1,021", "241", "15", "41", "34"):
            self.assertIn(token, c1_md, f"COMP_01.md missing headline count {token}")

        c2_json = json.loads(
            (REPO_ROOT / "docs" / "comparative_editions" / "COMP_02_DIAZ_1643_LEIDEN_VS_SBB.json").read_text(
                encoding="utf-8"
            )
        )
        c2_md = (REPO_ROOT / "docs" / "comparative_editions" / "COMP_02_DIAZ_1643_LEIDEN_VS_SBB.md").read_text(
            encoding="utf-8"
        )
        s2 = c2_json["summary_counts"]
        self.assertEqual(s2["strict_unicode_script_han_raw"]["shared_unique_hanzi"], 5700)
        self.assertEqual(s2["strict_unicode_script_han_post_w8ab"]["shared_unique_hanzi"], 5736)
        self.assertEqual(s2["normalized_round2_raw"]["shared_unique_hanzi"], 5718)
        self.assertEqual(s2["normalized_round2_post_w8ab"]["shared_unique_hanzi"], 5754)
        self.assertEqual(s2["normalized_round2_post_w8ab"]["union_unique_hanzi"], 7001)
        self.assertEqual(s2["paired_entry_instances"], 6535)
        for token in ("5,700", "5,736", "5,718", "5,754", "826", "421", "7,001", "6,535", "6,992"):
            self.assertIn(token, c2_md, f"COMP_02.md missing headline count {token}")

    def test_papers_zero_false_human_verification_or_acceptance_claims(self) -> None:
        forbidden = [
            "作者逐项人工核实",
            "终稿由作者独立审定",
            "Accept with Minor Polish",
            "均由人类研究者依据原始文献与领域标准逐项核查",
            "均经原始语料库逐项核验与人工学术审定",
            "均经作者对照原始数位影像逐一核验",
        ]
        papers = sorted((REPO_ROOT / "docs" / "papers").glob("PAPER_0[1-5]_*.md"))
        self.assertEqual(len(papers), 5)
        for paper in papers:
            text = paper.read_text(encoding="utf-8")
            for phrase in forbidden:
                self.assertNotIn(phrase, text, f"Forbidden claim '{phrase}' found in {paper.name}")

    def test_cldf_forms_valid_record_id_and_zero_ambiguous_overlays(self) -> None:
        overlay_path = REPO_ROOT / "docs" / "qa_cross_audit" / "wave8_overlay_patches.jsonl"
        ambiguous_ids = set()
        for line in overlay_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            obj = json.loads(line)
            if obj.get("binding_status") == "AMBIGUOUS_UNBOUND":
                ambiguous_ids.add(obj["patch_id"])
        self.assertEqual(len(ambiguous_ids), 24)
        self.assertIn("W8-139", ambiguous_ids)
        self.assertIn("W8-140", ambiguous_ids)

        forms_path = REPO_ROOT / "exports" / "cldf" / "forms.csv"
        self.assertTrue(forms_path.exists())
        row_count = 0
        with forms_path.open("r", encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            self.assertIsNotNone(reader.fieldnames)
            self.assertIn("Record_ID", reader.fieldnames)
            for row in reader:
                row_count += 1
                rid = (row.get("Record_ID") or "").strip()
                self.assertTrue(rid and ":" in rid, f"Invalid Record_ID at row {row_count}: {rid!r}")
                pid = (row.get("Overlay_Patch_ID") or "").strip()
                if pid:
                    self.assertNotIn(
                        pid,
                        ambiguous_ids,
                        f"Ambiguous overlay {pid} attached in CLDF forms.csv at row {row_count}",
                    )
        self.assertGreater(row_count, 90000)

    def test_remediation_matrix_covers_all_a01_to_a21(self) -> None:
        matrix_path = REPO_ROOT / "docs" / "papers" / "REMEDIATION_MATRIX_A01_A21_20261231.md"
        self.assertTrue(matrix_path.exists())
        text = matrix_path.read_text(encoding="utf-8")
        for i in range(1, 22):
            aid = f"A{i:02d}"
            self.assertRegex(
                text,
                re.compile(rf"^\|\s*`?{aid}`?\s*\|", re.MULTILINE),
                f"Remediation matrix missing table row for {aid}",
            )

    def test_lf_only_no_bom_on_r4_deliverables(self) -> None:
        targets = [
            REPO_ROOT / "docs" / "papers" / "REMEDIATION_MATRIX_A01_A21_20261231.md",
            REPO_ROOT / "docs" / "papers" / "EXPERT_VERIFICATION_QUEUE_20261231.md",
            REPO_ROOT / "README.md",
            REPO_ROOT / "README.en.md",
            REPO_ROOT / "README.es.md",
            REPO_ROOT / "tests" / "test_a01_a04_remediation.py",
        ]
        for p in targets:
            data = p.read_bytes()
            self.assertNotIn(b"\r", data, f"CR byte found in {p}")
            self.assertFalse(data.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM found in {p}")


if __name__ == "__main__":
    unittest.main()
