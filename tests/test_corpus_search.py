#!/usr/bin/env python3
"""Unit and integration tests for literature/tools/corpus_search.py."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS_DIR = REPO_ROOT / "literature" / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import corpus_search as cs  # noqa: E402
import hanzi_variants as hv  # noqa: E402


class CorpusSearchUnitTests(unittest.TestCase):
    def test_normalization_helpers(self) -> None:
        self.assertEqual(cs.normalize_latin("lâng"), "lang")
        self.assertEqual(cs.normalize_latin("oān  moǎ̃"), "oan moa")
        self.assertEqual(cs.normalize_latin("  Diòs  "), "dios")
        self.assertEqual(cs.normalize_hanzi("完 全"), "完全")
        self.assertEqual(cs.parse_year_range("1592-1650"), (1592, 1650))
        self.assertEqual(cs.parse_year_range("1650-1592"), (1592, 1650))
        self.assertEqual(cs.parse_year_range("1643"), (1643, 1643))

    def test_wave8_overlay_preserves_raw_diplomatic(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data_dir = root / "mini"
            data_dir.mkdir(parents=True)
            jsonl_path = data_dir / "diplomatic_mini.jsonl"
            page = {
                "source_id": "MINI_1620",
                "pdf_page": 7,
                "folio_label": "fol. 4r",
                "section_type": "dictionary_entries",
                "entries": [
                    {
                        "row_idx": 1,
                        "hanzi": "人",
                        "romanization_raw": "lâng",
                        "spanish_gloss": "hombre, persona",
                    },
                    {
                        "row_idx": 2,
                        "hanzi": "天",
                        "romanization_raw": "thī",
                        "spanish_gloss": "cielo, Dios",
                    },
                ],
            }
            jsonl_path.write_text(json.dumps(page, ensure_ascii=False) + "\n", encoding="utf-8")

            overlay_path = root / "wave8_overlay_patches.jsonl"
            patch = {
                "patch_id": "W8-0001",
                "source_id": "MINI_1620",
                "pdf_page": 7,
                "entry_ref": "entry:1",
                "overlay_text": "人 | lâng (verified W8) | hombre",
                "overlay_status": "verified_overlay",
            }
            overlay_path.write_text(json.dumps(patch, ensure_ascii=False) + "\n", encoding="utf-8")

            spec = cs.BookSpec(
                book_id="MINI_1620",
                title="Mini Test Book",
                year=1620,
                year_display="1620",
                language_scope="Hokkien-Spanish",
                glob_patterns=("mini/diplomatic_*.jsonl",),
            )
            res = cs.search_corpus(
                repo_root=root,
                rom="lang",
                overlay_path=overlay_path,
                registry=(spec,),
            )
            self.assertEqual(res["total_matches"], 1)
            hit = res["results"][0]
            self.assertEqual(hit["diplomatic_line"], "人 | lâng | hombre, persona")
            self.assertEqual(hit["overlay_text"], "人 | lâng (verified W8) | hombre")
            self.assertEqual(hit["overlay_status"], "verified_overlay")
            self.assertEqual(hit["overlay_patch_id"], "W8-0001")

            # Search by text appearing only in overlay_text
            res_overlay = cs.search_corpus(
                repo_root=root,
                gloss="verified W8",
                overlay_path=overlay_path,
                registry=(spec,),
            )
            self.assertEqual(res_overlay["total_matches"], 1)

            # Unpatched entry stays raw
            res_raw = cs.search_corpus(
                repo_root=root,
                gloss="Dios",
                overlay_path=overlay_path,
                registry=(spec,),
            )
            self.assertEqual(res_raw["total_matches"], 1)
            self.assertEqual(res_raw["results"][0]["overlay_status"], "raw")
            self.assertIsNone(res_raw["results"][0]["overlay_text"])

    def test_sqlite_fts5_cache_parity(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data_dir = root / "mini"
            data_dir.mkdir(parents=True)
            jsonl_path = data_dir / "diplomatic_mini.jsonl"
            page = {
                "source_id": "MINI_1604",
                "pdf_page": 12,
                "folio_label": "p. 12",
                "section_type": "lexical",
                "entries": [
                    {
                        "row_idx": 1,
                        "hanzi": "僚 氏",
                        "romanization_raw": "diò sī",
                        "spanish_gloss": "Dios nuestro Señor",
                    },
                    {
                        "row_idx": 2,
                        "hanzi": "人",
                        "romanization_raw": "lâng",
                        "spanish_gloss": "persona",
                    },
                ],
            }
            jsonl_path.write_text(json.dumps(page, ensure_ascii=False) + "\n", encoding="utf-8")
            spec = cs.BookSpec(
                book_id="MINI_1604",
                title="Mini Lexical Book",
                year=1604,
                year_display="1604",
                language_scope="Hokkien-Spanish",
                glob_patterns=("mini/diplomatic_*.jsonl",),
            )
            db_path = root / "cache.db"
            manifest_path = root / "manifest.json"
            readme_path = root / "README.md"
            manifest = cs.build_manifest(
                repo_root=root,
                manifest_path=manifest_path,
                readme_path=readme_path,
                overlay_path=None,
                db_path=db_path,
                registry=(spec,),
            )
            self.assertEqual(manifest["total_pages_indexed"], 1)
            self.assertEqual(manifest["total_records_indexed"], 2)
            self.assertTrue(db_path.exists())

            direct = cs.search_corpus(
                repo_root=root, hanzi="僚氏", rom="dio", gloss="dios", registry=(spec,)
            )
            cached = cs.search_corpus(
                repo_root=root, hanzi="僚氏", rom="dio", gloss="dios", db_path=db_path, registry=(spec,)
            )
            self.assertEqual(direct["total_matches"], 1)
            self.assertEqual(cached["total_matches"], 1)
            self.assertEqual(cached["backend"], "sqlite")
            self.assertEqual(direct["results"][0]["record_id"], cached["results"][0]["record_id"])
            self.assertEqual(direct["results"][0]["canonical_section"], "BODY_LEXICON")
            self.assertEqual(cached["results"][0]["canonical_section"], "BODY_LEXICON")
            self.assertEqual(direct["results"][0]["raw_section_type"], "lexical")
            self.assertEqual(cached["results"][0]["raw_section_type"], "lexical")

            # Verify --section filtering parity between direct scan and SQLite cache
            sec_direct = cs.search_corpus(
                repo_root=root, rom="lang", section="BODY_LEXICON", registry=(spec,)
            )
            sec_cached = cs.search_corpus(
                repo_root=root, rom="lang", section="BODY_LEXICON", db_path=db_path, registry=(spec,)
            )
            self.assertEqual(sec_direct["total_matches"], 1)
            self.assertEqual(sec_cached["total_matches"], 1)

            sec_miss_direct = cs.search_corpus(
                repo_root=root, rom="lang", section="BODY_GRAMMAR", registry=(spec,)
            )
            sec_miss_cached = cs.search_corpus(
                repo_root=root, rom="lang", section="BODY_GRAMMAR", db_path=db_path, registry=(spec,)
            )
            self.assertEqual(sec_miss_direct["total_matches"], 0)
            self.assertEqual(sec_miss_cached["total_matches"], 0)

    def test_canonical_section_taxonomy_resolution(self) -> None:
        taxonomy = cs.load_section_taxonomy()
        self.assertGreaterEqual(len(taxonomy), 200)
        for raw_label, cat in taxonomy.items():
            self.assertIn(cat, cs.CANONICAL_SECTIONS, f"Invalid category {cat} for {raw_label}")
            self.assertEqual(cs.resolve_canonical_section(raw_label, taxonomy), cat)

        self.assertEqual(cs.normalize_section_filter("body_lexicon"), "BODY_LEXICON")
        self.assertEqual(cs.normalize_section_filter("BODY_GRAMMAR"), "BODY_GRAMMAR")
        with self.assertRaises(ValueError):
            cs.normalize_section_filter("NOT_A_SECTION")

    def test_dhs_v2_m4_and_tone_lock_synthetic(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dhs_dir = root / "literature" / "workspace_m2_dhs834"
            m4_dir = dhs_dir / "v2_corpus" / "m4_resolutions"
            adj_dir = dhs_dir / "v2_corpus" / "adjudications"
            m4_dir.mkdir(parents=True)
            adj_dir.mkdir(parents=True)

            # Synthetic DHS page p0041 (pre-421 Mandarin R domain) with 3 entries
            page_41 = {
                "pdf_page": 41,
                "historical_folio": 12,
                "layout_mode": "4_COLUMN_STANDARD",
                "page_header": "A. ante. C.",
                "entries": [
                    {
                        "position": 1,
                        "source_L": "acabar",
                        "source_H": "完 滿",
                        "source_M": "oān moǎ̃",
                        "source_R": "nguân moàn",
                        "tone_marks_M": ["T05 (平橫)", "T04 (凹角)+上標n"],
                        "tone_marks_R": ["T03 (尖頂帽)", "T02 (降斜)"],
                    },
                    {
                        "position": 2,
                        "source_L": "apretar",
                        "source_H": "壓",
                        "source_M": "âb",
                        "source_R": "līg",
                        "tone_marks_M": ["T03 (尖頂帽)"],
                        "tone_marks_R": ["T05 (平橫)"],
                    },
                    {
                        "position": 3,
                        "source_L": "blanco",
                        "source_H": "白",
                        "source_M": "bǎg",
                        "source_R": "",
                        "tone_marks_M": ["T04 (凹角)"],
                        "tone_marks_R": [],
                    },
                ],
            }
            (dhs_dir / "blind_read_p0041.json").write_text(
                json.dumps(page_41, ensure_ascii=False) + "\n", encoding="utf-8"
            )

            # Synthetic M4 dirty tone resolution for p0041 pos 1
            dirty_row = {
                "pdf_page": 41,
                "folio": 12,
                "position": 1,
                "resolved_tone_marks_M": ["T05 (平橫)", "T02 (降斜)"],
                "resolved_tone_marks_R": ["T03 (尖頂帽)", "T02 (降斜)"],
            }
            (m4_dir / "m4_dirty_tone_14p.jsonl").write_text(
                json.dumps(dirty_row, ensure_ascii=False) + "\n", encoding="utf-8"
            )

            # Synthetic ADJ43 ruling for p0041 pos 3 (must NEVER ingest teacher_short_ref or crop_file)
            adj_payload = {
                "rulings": [
                    {
                        "adj_id": "ADJ-TEST-0001",
                        "pdf_page": "p0041",
                        "line": "L03",
                        "teacher_record_id": "UST_SYNTH_L003",
                        "teacher_short_ref": "DO_NOT_INGEST_TEACHER_TEXT",
                        "crop_file": "should_not_appear.png",
                        "manuscript_ink": "bǎg",
                        "tailo_modern": "ba̍k",
                        "verdict": "MANUSCRIPT_WINS",
                        "confidence": "HIGH",
                        "dispute_category": "test_case",
                    }
                ]
            }
            (adj_dir / "DHS_ADJ_43_SPECIALIST_RULINGS_20261223.json").write_text(
                json.dumps(adj_payload, ensure_ascii=False) + "\n", encoding="utf-8"
            )

            dhs_spec = cs.CORPUS_REGISTRY[0]
            db_path = root / "dhs_cache.db"
            manifest = cs.build_manifest(
                repo_root=root,
                manifest_path=root / "manifest.json",
                readme_path=root / "README.md",
                overlay_path=None,
                db_path=db_path,
                registry=(dhs_spec,),
            )
            self.assertEqual(manifest["dhs_v2_m4_integration"]["matched_dhs_records"], 2)
            self.assertEqual(manifest["dhs_v2_m4_integration"]["adjudicated_dhs_records"], 1)
            self.assertTrue(manifest["dhs_v2_m4_integration"]["zero_ust_teacher_text"])

            res = cs.search_corpus(repo_root=root, source="DHS", registry=(dhs_spec,), limit=10)
            res_db = cs.search_corpus(
                repo_root=root, source="DHS", db_path=db_path, registry=(dhs_spec,), limit=10
            )
            self.assertEqual(res["total_matches"], 3)
            self.assertEqual(res_db["total_matches"], 3)
            by_ref = {r["entry_ref"]: r for r in res["results"]}
            by_ref_db = {r["entry_ref"]: r for r in res_db["results"]}

            # Pos 1: M4 dirty tone resolved T05->阳平(TL5), T02->上声(TL2); R uses separate Mandarin table
            r1 = by_ref["pos:1"]
            self.assertEqual(r1["raw_section_type"], "4_COLUMN_STANDARD")
            self.assertEqual(r1["canonical_section"], "BODY_LEXICON")
            self.assertEqual(r1["dhs_m4_status"], "TONE_RESOLVED")
            self.assertEqual(r1["tone_category"], ["阳平(TL5)", "上声(TL2)"])
            self.assertEqual(r1["tone_mark_decoded"]["hokkien_M_source"], "m4_resolved")
            self.assertTrue(r1["tone_mark_decoded"]["mandarin_R_domain"])
            self.assertEqual(
                [x["tone_category"] for x in r1["tone_mark_decoded"]["mandarin_R"]],
                ["官话阳平", "官话上声"],
            )
            self.assertEqual(by_ref_db["pos:1"]["tone_category"], r1["tone_category"])
            self.assertEqual(by_ref_db["pos:1"]["dhs_m4_status"], "TONE_RESOLVED")

            # Pos 2: Guardrail #1 (-b/-g stop coda): T03+âb -> T06 阴入(TL4); Mandarin R T05+līg -> 官话入声
            r2 = by_ref["pos:2"]
            self.assertEqual(r2["dhs_m4_status"], "v1_only")
            self.assertIsNone(r2["dhs_m4_resolution"])
            self.assertEqual(r2["tone_category"], ["阴入(TL4)"])
            self.assertTrue(r2["tone_mark_decoded"]["hokkien_M"][0]["stop_coda_split"])
            self.assertEqual(r2["tone_mark_decoded"]["mandarin_R"][0]["tone_category"], "官话入声")

            # Pos 3: ADJ43 ruling attached with ZERO teacher_short_ref / .png leakage; T04+bǎg -> 阳入(TL8)
            r3 = by_ref["pos:3"]
            self.assertEqual(r3["dhs_m4_status"], "ADJUDICATED_MANUSCRIPT_WINS")
            self.assertEqual(r3["dhs_m4_resolution"]["adjudication"]["adj_id"], "ADJ-TEST-0001")
            self.assertEqual(r3["tone_category"], ["阳入(TL8)"])
            serialized = json.dumps(r3, ensure_ascii=False)
            self.assertNotIn("DO_NOT_INGEST_TEACHER_TEXT", serialized)
            self.assertNotIn("UST_SYNTH_L003", serialized)
            self.assertNotIn(".png", serialized)

    def test_hanzi_variant_equivalence_table_and_canonicalization(self) -> None:
        stats = hv.variant_stats()
        self.assertGreaterEqual(stats["equivalence_groups"], 300)
        self.assertGreaterEqual(stats["mapped_characters"], 650)

        # Core Trad <-> Simp pairs
        for a, b in (
            ("寶", "宝"),
            ("鑑", "鉴"),
            ("覽", "览"),
            ("實", "实"),
            ("錄", "录"),
            ("無", "无"),
            ("極", "极"),
            ("媽", "妈"),
            ("窮", "穷"),
            ("藥", "药"),
            ("醫", "医"),
            ("語", "语"),
            ("辭", "辞"),
        ):
            self.assertEqual(hv.canonicalize_hanzi(a), hv.canonicalize_hanzi(b), f"{a} vs {b}")

        # Ming/Qing woodblock & corpus-attested historical variants
        for grp in (
            ("為", "爲", "为"),
            ("錢", "銭", "钱"),
            ("裏", "裡", "里"),
            ("眾", "衆", "众"),
            ("船", "舡"),
            ("鐵", "鉄", "铁"),
            ("膀", "臘", "腊"),
            ("尞", "僚"),
            ("丗", "世", "卅"),
            ("啞", "唖", "哑"),
            ("佛", "仏"),
        ):
            canon_set = {hv.canonicalize_hanzi(c) for c in grp}
            self.assertEqual(len(canon_set), 1, f"Expected single equivalence class for {grp}")

        self.assertEqual(hv.canonicalize_hanzi("明心宝鉴"), hv.canonicalize_hanzi("明心寶鑑"))
        self.assertEqual(hv.canonicalize_hanzi("妈祖"), hv.canonicalize_hanzi("媽祖"))
        self.assertEqual(hv.canonicalize_hanzi("无极"), hv.canonicalize_hanzi("無極"))

        # Synthetic search verifying raw untouched ink + --exact opt-out
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data_dir = root / "mini"
            data_dir.mkdir(parents=True)
            page = {
                "source_id": "MINI_1592",
                "pdf_page": 1,
                "folio_label": "fol. 1r",
                "section_type": "lexical",
                "entries": [
                    {
                        "row_idx": 1,
                        "hanzi": "明心寶鑑",
                        "romanization_raw": "Beng Sim Po Cam",
                        "spanish_gloss": "Espejo rico",
                    },
                    {
                        "row_idx": 2,
                        "hanzi": "舡",
                        "romanization_raw": "chūn",
                        "spanish_gloss": "nauio",
                    },
                ],
            }
            (data_dir / "diplomatic_mini.jsonl").write_text(
                json.dumps(page, ensure_ascii=False) + "\n", encoding="utf-8"
            )
            spec = cs.BookSpec(
                book_id="MINI_1592",
                title="Mini Mingxin",
                year=1592,
                year_display="1592",
                language_scope="Chinese-Spanish",
                glob_patterns=("mini/diplomatic_*.jsonl",),
            )
            res_fuzzy = cs.search_corpus(repo_root=root, hanzi="明心宝鉴", registry=(spec,))
            self.assertEqual(res_fuzzy["total_matches"], 1)
            # Raw ink MUST remain untouched Traditional
            self.assertEqual(res_fuzzy["results"][0]["hanzi"], "明心寶鑑")
            self.assertIn("明心寶鑑", res_fuzzy["results"][0]["diplomatic_line"])

            res_exact = cs.search_corpus(
                repo_root=root, hanzi="明心宝鉴", exact=True, registry=(spec,)
            )
            self.assertEqual(res_exact["total_matches"], 0)

            res_boat = cs.search_corpus(repo_root=root, hanzi="船", registry=(spec,))
            self.assertEqual(res_boat["total_matches"], 1)
            self.assertEqual(res_boat["results"][0]["hanzi"], "舡")

    def test_hanzi_variant_sqlite_parity(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data_dir = root / "mini"
            data_dir.mkdir(parents=True)
            page = {
                "source_id": "MINI_1606",
                "pdf_page": 3,
                "folio_label": "fol. 3a",
                "section_type": "lexical",
                "entries": [
                    {"row_idx": 1, "hanzi": "無極天主", "romanization_raw": "bô quig", "spanish_gloss": "Dios"},
                    {"row_idx": 2, "hanzi": "媽祖", "romanization_raw": "ma cho", "spanish_gloss": "deidad"},
                    {"row_idx": 3, "hanzi": "銭", "romanization_raw": "çhi", "spanish_gloss": "dinero"},
                ],
            }
            (data_dir / "diplomatic_mini.jsonl").write_text(
                json.dumps(page, ensure_ascii=False) + "\n", encoding="utf-8"
            )
            spec = cs.BookSpec(
                book_id="MINI_1606",
                title="Mini Parity Book",
                year=1606,
                year_display="1606",
                language_scope="Chinese-Hokkien",
                glob_patterns=("mini/diplomatic_*.jsonl",),
            )
            db_path = root / "v2_cache.db"
            cs.build_manifest(
                repo_root=root,
                manifest_path=root / "manifest.json",
                readme_path=root / "README.md",
                overlay_path=None,
                db_path=db_path,
                registry=(spec,),
            )

            for q, expected_ink in (("无极", "無極天主"), ("妈祖", "媽祖"), ("钱", "銭")):
                d = cs.search_corpus(repo_root=root, hanzi=q, registry=(spec,))
                s = cs.search_corpus(repo_root=root, hanzi=q, db_path=db_path, registry=(spec,))
                self.assertEqual(d["total_matches"], 1)
                self.assertEqual(s["total_matches"], 1)
                self.assertEqual(s["backend"], "sqlite")
                self.assertEqual(d["results"][0]["hanzi"], expected_ink)
                self.assertEqual(s["results"][0]["hanzi"], expected_ink)

                # --exact opt-out parity
                de = cs.search_corpus(repo_root=root, hanzi=q, exact=True, registry=(spec,))
                se = cs.search_corpus(
                    repo_root=root, hanzi=q, exact=True, db_path=db_path, registry=(spec,)
                )
                self.assertEqual(de["total_matches"], 0)
                self.assertEqual(se["total_matches"], 0)

    def test_tailo_fuzzy_expansion_rules_and_sqlite_parity(self) -> None:
        # Verify core 17th-c. Spanish/Dyer candidate generation for canonical Tâi-lô / POJ forms
        checks = {
            "khit": ("quit", "quir", "khit"),
            "tsia": ("chia", "tsia", "cia"),
            "tshiu": ("chiu", "tshiu", "tsiu"),
            "kāng": ("cang", "cam", "kang"),
            "guan": ("guan", "goan", "guam"),
            "bô": ("bo", "vo"),
            "tiⁿ": ("ti", "tin", "tim"),
            "lâng": ("lang", "lam"),
            "thinn": ("thi", "thin", "thim"),
            "tsúi": ("chuy", "chui", "tsui"),
            "lang5": ("lang", "lam"),
            "ko͘": ("co", "ko"),
        }
        for q, expected_cands in checks.items():
            exp = cs.expand_tailo_syllable(q)
            for cand in expected_cands:
                self.assertIn(cand, exp["candidates"], f"Missing {cand} in expansion of {q}")

        # Synthetic corpus test + SQLite parity
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data_dir = root / "mini"
            data_dir.mkdir(parents=True)
            page = {
                "source_id": "MINI_1626",
                "pdf_page": 5,
                "folio_label": "fol. 5r",
                "section_type": "lexical",
                "entries": [
                    {"row_idx": 1, "hanzi": "水", "romanization_raw": "chúy", "spanish_gloss": "agua"},
                    {"row_idx": 2, "hanzi": "人", "romanization_raw": "lâm", "spanish_gloss": "hombre"},
                    {"row_idx": 3, "hanzi": "天", "romanization_raw": "thī", "spanish_gloss": "cielo"},
                    {"row_idx": 4, "hanzi": "乞", "romanization_raw": "quîr", "spanish_gloss": "pedir"},
                    {"row_idx": 5, "hanzi": "我", "romanization_raw": "gòan", "spanish_gloss": "yo"},
                    {"row_idx": 6, "hanzi": "無", "romanization_raw": "vô", "spanish_gloss": "no hay"},
                ],
            }
            (data_dir / "diplomatic_mini.jsonl").write_text(
                json.dumps(page, ensure_ascii=False) + "\n", encoding="utf-8"
            )
            spec = cs.BookSpec(
                book_id="MINI_1626",
                title="Mini Tailo Book",
                year=1626,
                year_display="1626",
                language_scope="Spanish-Hokkien",
                glob_patterns=("mini/diplomatic_*.jsonl",),
            )
            db_path = root / "tailo_cache.db"
            cs.build_manifest(
                repo_root=root,
                manifest_path=root / "manifest.json",
                readme_path=root / "README.md",
                overlay_path=None,
                db_path=db_path,
                registry=(spec,),
            )

            for tq, expected_hz in (
                ("tsúi", "水"),
                ("lâng", "人"),
                ("thinn", "天"),
                ("khit", "乞"),
                ("guan", "我"),
                ("bô", "無"),
            ):
                d = cs.search_corpus(repo_root=root, tailo=tq, registry=(spec,))
                s = cs.search_corpus(repo_root=root, tailo=tq, db_path=db_path, registry=(spec,))
                self.assertEqual(d["total_matches"], 1, f"Direct failed for {tq}")
                self.assertEqual(s["total_matches"], 1, f"SQLite failed for {tq}")
                self.assertEqual(d["results"][0]["hanzi"], expected_hz)
                self.assertEqual(s["results"][0]["hanzi"], expected_hz)

    def test_with_gloss_lazy_join_preserves_raw_ink(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data_dir = root / "mini"
            gloss_dir = root / "glosses"
            data_dir.mkdir(parents=True)
            gloss_dir.mkdir(parents=True)
            page = {
                "source_id": "MINI_1604",
                "pdf_page": 3,
                "folio_label": "p. 2",
                "section_type": "lexical",
                "entries": [
                    {"row_idx": 1, "hanzi": "金", "romanization_raw": "Quim.", "spanish_gloss": "Oro."},
                    {"row_idx": 2, "hanzi": "木", "romanization_raw": "Bac.", "spanish_gloss": "Madera."},
                ],
            }
            (data_dir / "diplomatic_mini.jsonl").write_text(
                json.dumps(page, ensure_ascii=False) + "\n", encoding="utf-8"
            )
            gloss_row = {
                "record_id": "MINI_1604:p0003:entry:1",
                "book_id": "MINI_1604",
                "expanded_western": "Oro (expanded).",
                "zh_gloss_plain": "黄金（原书对应汉字：金）",
                "gloss_confidence": "hanzi_anchored",
                "gloss_provenance": "hanzi_anchor+lexicon_exact:es(oro)",
            }
            (gloss_dir / "gloss_MINI_1604.jsonl").write_text(
                json.dumps(gloss_row, ensure_ascii=False) + "\n", encoding="utf-8"
            )
            spec = cs.BookSpec(
                book_id="MINI_1604",
                title="Mini Gloss Book",
                year=1604,
                year_display="1604",
                language_scope="Hokkien-Spanish",
                glob_patterns=("mini/diplomatic_*.jsonl",),
            )

            res = cs.search_corpus(
                repo_root=root,
                source="MINI_1604",
                with_gloss=True,
                gloss_dir=gloss_dir,
                registry=(spec,),
            )
            self.assertEqual(res["total_matches"], 2)
            self.assertEqual(res["gloss_joined_count"], 1)
            by_ref = {r["entry_ref"]: r for r in res["results"]}
            r1 = by_ref["entry:1"]
            self.assertEqual(r1["diplomatic_line"], "金 | Quim. | Oro.")
            self.assertEqual(r1["expanded_western"], "Oro (expanded).")
            self.assertEqual(r1["zh_gloss_plain"], "黄金（原书对应汉字：金）")
            self.assertEqual(r1["gloss_confidence"], "hanzi_anchored")
            # Unmatched record gets None without error
            self.assertIsNone(by_ref["entry:2"]["zh_gloss_plain"])

    def test_publication_exports_xlsx_bibtex_chicago_synthetic(self) -> None:
        import openpyxl

        payload = {
            "backend": "direct_scan",
            "query": {"hanzi": "僚氏", "exact": False, "with_gloss": True},
            "total_matches": 2,
            "returned": 2,
            "gloss_joined_count": 1,
            "results": [
                {
                    "record_id": "02_UB_Ms1027:p0026:example:2",
                    "book_id": "02_UB_Ms1027",
                    "book_title": "《漳州话语法》 Arte de la Lengua Chio Chiu (UB Ms. 1027)",
                    "year": 1620,
                    "year_display": "c. 1620",
                    "source_id": "02_UB_Ms1027",
                    "pdf_page": 26,
                    "folio_label": "fol. 1v",
                    "canonical_section": "BODY_GRAMMAR",
                    "entry_ref": "example:2",
                    "hanzi": "船",
                    "romanization": "chun",
                    "gloss": "nauio",
                    "diplomatic_line": "船 | chun | nauio",
                    "overlay_status": "raw",
                    "overlay_text": None,
                    "dhs_m4_status": None,
                    "tone_category": None,
                    "expanded_western": "navío",
                    "zh_gloss_plain": "大船、海船（原书对应汉字：船）",
                },
                {
                    "record_id": "03_HAB_91.2_Extrav_01:p0010:hanzi_line:1",
                    "book_id": "HAB_14vols",
                    "book_title": "《奥古斯特公爵图书馆菲律宾唐人手稿》14册",
                    "year": 1600,
                    "year_display": "c. 1600-1620s",
                    "source_id": "03_HAB_91.2_Extrav_01",
                    "pdf_page": 10,
                    "folio_label": "fol. 5r",
                    "canonical_section": "BODY_COMMERCIAL_FOLKLIFE",
                    "entry_ref": "hanzi_line:1",
                    "hanzi": "舡",
                    "romanization": "",
                    "gloss": "",
                    "diplomatic_line": "舡",
                    "overlay_status": "raw",
                    "overlay_text": None,
                    "dhs_m4_status": None,
                    "tone_category": None,
                    "expanded_western": None,
                    "zh_gloss_plain": None,
                },
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            xlsx_p = cs.export_results_xlsx(payload, root / "out.xlsx")
            bib_p = cs.export_results_bibtex(payload, root / "out.bib")
            chi_p = cs.export_results_chicago(payload, root / "out_chicago.txt")

            # Verify XLSX
            wb = openpyxl.load_workbook(xlsx_p)
            self.assertEqual(wb.sheetnames, ["Search Results", "Query Summary"])
            ws = wb["Search Results"]
            self.assertEqual(ws.max_row, 3)
            self.assertEqual(ws.cell(1, 1).value, "#")
            self.assertEqual(ws.cell(2, 12).value, "船")
            self.assertEqual(ws.cell(2, 21).value, "大船、海船（原书对应汉字：船）")
            self.assertIn("Ms. 1027", ws.cell(2, 7).value)
            self.assertIn("Cod. Guelf. 91.2 Extrav. 01", ws.cell(3, 7).value)

            # Verify BibTeX shelfmarks & LF-only
            bib_bytes = bib_p.read_bytes()
            self.assertNotIn(b"\r", bib_bytes)
            self.assertFalse(bib_bytes.startswith(b"\xef\xbb\xbf"))
            bib_txt = bib_bytes.decode("utf-8")
            self.assertIn("@misc{ub1027,", bib_txt)
            self.assertIn("Shelfmark: Ms. 1027", bib_txt)
            self.assertIn("@misc{hab91_2,", bib_txt)
            self.assertIn("Shelfmark: Cod. Guelf. 91.2 Extrav. 01--14", bib_txt)

            # Verify Chicago footnotes & LF-only
            chi_bytes = chi_p.read_bytes()
            self.assertNotIn(b"\r", chi_bytes)
            self.assertFalse(chi_bytes.startswith(b"\xef\xbb\xbf"))
            chi_txt = chi_bytes.decode("utf-8")
            self.assertIn("1. Melchor de Mançano", chi_txt)
            self.assertIn("[source_id: 02_UB_Ms1027]", chi_txt)
            self.assertIn("Ms. 1027", chi_txt)
            self.assertIn("fol. 1v (p. 26, example:2)", chi_txt)
            self.assertIn("[source_id: 03_HAB_91.2_Extrav_01]", chi_txt)
            self.assertIn("Cod. Guelf. 91.2 Extrav. 01", chi_txt)


class CorpusSearchIntegrationTests(unittest.TestCase):
    def test_manifest_generated_and_l12_compliant(self) -> None:
        manifest_path = REPO_ROOT / "corpus_index" / "corpus_manifest.json"
        readme_path = REPO_ROOT / "corpus_index" / "CORPUS_INDEX_README.md"
        self.assertTrue(manifest_path.exists(), "corpus_manifest.json must exist")
        self.assertTrue(readme_path.exists(), "CORPUS_INDEX_README.md must exist")

        raw_manifest = manifest_path.read_text(encoding="utf-8")
        for forbidden in ("UST.md", "m4_assembled", "_external_refs", ".png", ".jpg", ".pdf"):
            self.assertNotIn(forbidden, raw_manifest)

        manifest = json.loads(raw_manifest)
        self.assertTrue(manifest["l12_copyright_compliant"])
        self.assertEqual(manifest["book_count"], 19)
        self.assertEqual(manifest["total_pages_indexed"], 5753)
        self.assertGreater(manifest["total_records_indexed"], 50000)
        self.assertEqual(manifest["section_taxonomy_file"], "docs/qa_cross_audit/section_type_taxonomy.json")
        self.assertEqual(
            sum(manifest["canonical_section_counts"].values()),
            manifest["total_records_indexed"],
        )
        m4_meta = manifest["dhs_v2_m4_integration"]
        self.assertTrue(m4_meta["zero_ust_teacher_text"])
        self.assertEqual(m4_meta["tone_mapping_lock"], "APPROVED_LOCKED_20261223")
        self.assertGreater(m4_meta["matched_dhs_records"], 3900)
        self.assertEqual(m4_meta["adjudications_loaded"], 43)
        self.assertGreater(m4_meta["tone_decoded_dhs_records"], 20000)
        for book in manifest["books"]:
            self.assertGreater(book["pages_indexed"], 0, f"{book['book_id']} has 0 pages")
            self.assertGreater(book["records_indexed"], 0, f"{book['book_id']} has 0 records")
            self.assertEqual(
                sum(book["canonical_section_counts"].values()),
                book["records_indexed"],
            )

    def test_lf_only_no_cr(self) -> None:
        targets = [
            REPO_ROOT / "literature" / "tools" / "corpus_search.py",
            REPO_ROOT / "corpus_index" / "corpus_manifest.json",
            REPO_ROOT / "corpus_index" / "CORPUS_INDEX_README.md",
            REPO_ROOT / "tests" / "test_corpus_search.py",
            REPO_ROOT / "docs" / "qa_cross_audit" / "section_type_taxonomy.json",
            REPO_ROOT / "docs" / "qa_cross_audit" / "SECTION_TYPE_TAXONOMY.md",
        ]
        for path in targets:
            data = path.read_bytes()
            self.assertNotIn(b"\r", data, f"CR byte found in {path}")
            self.assertFalse(data.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM found in {path}")

    def test_smoke_hanzi_liaoshi(self) -> None:
        res = cs.search_corpus(hanzi="僚氏", limit=5)
        self.assertGreater(res["total_matches"], 0)
        hit = res["results"][0]
        for key in ("book_title", "year", "source_id", "pdf_page", "folio_label", "diplomatic_line", "overlay_status"):
            self.assertIn(key, hit)

    def test_smoke_b03_doctrina_1593(self) -> None:
        res = cs.search_corpus(hanzi="美里矧", limit=10)
        self.assertGreater(res["total_matches"], 0)
        b03_hits = [r for r in res["results"] if r["book_id"] == "B03_BAV_RiservaV73_1593"]
        self.assertGreater(len(b03_hits), 0)
        self.assertEqual(b03_hits[0]["canonical_section"], "BODY_DOCTRINE_PROSE")

        res_title = cs.search_corpus(gloss="Keng yong", source="B03", limit=5)
        self.assertGreater(res_title["total_matches"], 0)
        self.assertEqual(res_title["results"][0]["book_id"], "B03_BAV_RiservaV73_1593")
        self.assertEqual(res_title["results"][0]["canonical_section"], "FRONT_MATTER")

    def test_smoke_rom_lang(self) -> None:
        res = cs.search_corpus(rom="lang", limit=5)
        self.assertGreater(res["total_matches"], 0)

    def test_smoke_gloss_dios(self) -> None:
        res = cs.search_corpus(gloss="Dios", limit=5)
        self.assertGreater(res["total_matches"], 0)

    def test_source_and_year_range_filters(self) -> None:
        res_hab = cs.search_corpus(source="03_HAB_91.2_Extrav_01", limit=3)
        self.assertGreater(res_hab["total_matches"], 0)
        for r in res_hab["results"]:
            self.assertEqual(r["source_id"], "03_HAB_91.2_Extrav_01")

        res_early = cs.search_corpus(gloss="Dios", year_range=(1592, 1610), limit=5)
        self.assertGreater(res_early["total_matches"], 0)
        for r in res_early["results"]:
            self.assertGreaterEqual(r["year"], 1592)
            self.assertLessEqual(r["year"], 1610)

    def test_cli_json_output(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "literature" / "tools" / "corpus_search.py"),
                "--hanzi",
                "僚氏",
                "--source",
                "UB_Ms1027",
                "--limit",
                "3",
                "--json",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        payload = json.loads(proc.stdout)
        self.assertGreater(payload["total_matches"], 0)
        self.assertLessEqual(payload["returned"], 3)
        self.assertEqual(payload["results"][0]["book_id"], "02_UB_Ms1027")
        self.assertIn("canonical_section", payload["results"][0])
        self.assertIn("raw_section_type", payload["results"][0])
        # Guardrail #4: non-DHS books must not receive DHS tone annotations
        self.assertIsNone(payload["results"][0]["tone_category"])
        self.assertIsNone(payload["results"][0]["tone_mark_decoded"])
        self.assertIsNone(payload["results"][0]["dhs_m4_status"])

    def test_cli_section_filter_and_dhs_m4_integration(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "literature" / "tools" / "corpus_search.py"),
                "--hanzi",
                "完滿",
                "--source",
                "DHS",
                "--section",
                "BODY_LEXICON",
                "--limit",
                "5",
                "--json",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["query"]["section"], "BODY_LEXICON")
        self.assertGreaterEqual(payload["total_matches"], 1)
        hit = payload["results"][0]
        self.assertEqual(hit["canonical_section"], "BODY_LEXICON")
        self.assertEqual(hit["raw_section_type"], "4_COLUMN_STANDARD")
        self.assertEqual(hit["dhs_m4_status"], "TONE_RESOLVED")
        self.assertEqual(hit["tone_category"], ["阳平(TL5)", "上声(TL2)"])
        self.assertEqual(hit["tone_mark_decoded"]["mapping_lock"], "APPROVED_LOCKED_20261223")
        self.assertTrue(hit["tone_mark_decoded"]["mandarin_R_domain"])
        self.assertEqual(
            [x["tone_category"] for x in hit["tone_mark_decoded"]["mandarin_R"]],
            ["官话阳平", "官话上声"],
        )

        # Filtering DHS by a non-matching canonical section must yield 0 hits
        res_zero = cs.search_corpus(hanzi="完滿", source="DHS", section="BODY_GRAMMAR", limit=5)
        self.assertEqual(res_zero["total_matches"], 0)

        # Real DHS adjudication record (p0712 pos:20 不值錢, ADJ-2026-0003)
        res_adj = cs.search_corpus(hanzi="不值錢", source="DHS", section="BODY_LEXICON", limit=5)
        self.assertGreaterEqual(res_adj["total_matches"], 1)
        adj_hits = [r for r in res_adj["results"] if r["pdf_page"] == 712 and r["entry_ref"] == "pos:20"]
        self.assertEqual(len(adj_hits), 1)
        adj_rec = adj_hits[0]
        self.assertEqual(adj_rec["dhs_m4_status"], "ADJUDICATED_MANUSCRIPT_WINS")
        self.assertEqual(adj_rec["dhs_m4_resolution"]["adjudication"]["adj_id"], "ADJ-2026-0003")
        self.assertFalse(adj_rec["tone_mark_decoded"]["mandarin_R_domain"])
        raw_json = json.dumps(adj_rec, ensure_ascii=False)
        for forbidden in ("UST.md", "UST_F0678", "teacher_short_ref", ".png"):
            self.assertNotIn(forbidden, raw_json)

    def test_section_taxonomy_artifact_consistency(self) -> None:
        tax_path = REPO_ROOT / "docs" / "qa_cross_audit" / "section_type_taxonomy.json"
        md_path = REPO_ROOT / "docs" / "qa_cross_audit" / "SECTION_TYPE_TAXONOMY.md"
        self.assertTrue(tax_path.exists())
        self.assertTrue(md_path.exists())
        tax = json.loads(tax_path.read_text(encoding="utf-8"))
        self.assertTrue(tax["derived_layer_only"])
        self.assertFalse(tax["raw_sealed_sources_modified"])
        self.assertEqual(tax["book_count"], 19)
        self.assertEqual(tax["total_pages_scanned"], 5753)
        self.assertEqual(tax["total_records_scanned"], 107308)
        self.assertEqual(len(tax["canonical_categories"]), 8)
        self.assertEqual(
            sum(c["records"] for c in tax["canonical_categories"]),
            tax["total_records_scanned"],
        )
        self.assertEqual(
            sum(c["pages"] for c in tax["canonical_categories"]),
            tax["total_pages_scanned"],
        )

    def test_integration_hanzi_simp_to_trad_and_exact_optout(self) -> None:
        # Simplified queries MUST hit raw Traditional ink in the real corpus
        for simp, expected_trad in (
            ("妈祖", "媽祖"),
            ("无极", "無極"),
            ("明心宝鉴", "明心寶鑑"),
        ):
            res_fuzzy = cs.search_corpus(hanzi=simp, limit=5)
            self.assertGreater(res_fuzzy["total_matches"], 0, f"Expected hits for {simp}")
            # Raw ink returned untouched
            self.assertTrue(
                any(expected_trad in cs.normalize_hanzi(r["hanzi"]) for r in res_fuzzy["results"]),
                f"Expected raw traditional ink {expected_trad} for query {simp}",
            )
            res_exact = cs.search_corpus(hanzi=simp, exact=True, limit=5)
            self.assertEqual(res_exact["total_matches"], 0, f"--exact should not match {simp}")

    def test_integration_tailo_fuzzy_cross_corpus(self) -> None:
        # Modern Tâi-lô / POJ queries retrieve 17th-c. Spanish-Hokkien & Dyer attestations
        for tq in ("khit", "tsúi", "tshiu", "bô", "lâng", "thinn"):
            res = cs.search_corpus(tailo=tq, limit=0)
            self.assertGreater(res["total_matches"], 0, f"No tailo hits for {tq}")
            books = {r["book_id"] for r in res["results"]}
            self.assertGreaterEqual(len(books), 4, f"Expected cross-corpus hits for {tq}, got {books}")

        # Verify CLI --tailo flag works standalone
        proc = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "literature" / "tools" / "corpus_search.py"),
                "--tailo",
                "tsúi",
                "--source",
                "DHS",
                "--limit",
                "3",
                "--json",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        payload = json.loads(proc.stdout)
        self.assertGreater(payload["total_matches"], 0)
        self.assertEqual(payload["query"]["tailo"], "tsúi")
        self.assertIn("tailo_candidates", payload["query"])

    def test_integration_with_gloss_real_corpus(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "literature" / "tools" / "corpus_search.py"),
                "--hanzi",
                "船",
                "--source",
                "UB_Ms1027",
                "--with-gloss",
                "--limit",
                "5",
                "--json",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        payload = json.loads(proc.stdout)
        self.assertGreater(payload["total_matches"], 0)
        self.assertTrue(payload["query"]["with_gloss"])
        self.assertGreater(payload["gloss_joined_count"], 0)
        joined_hits = [r for r in payload["results"] if r.get("zh_gloss_plain")]
        self.assertGreater(len(joined_hits), 0)
        self.assertTrue(joined_hits[0]["expanded_western"])
        self.assertTrue(joined_hits[0]["diplomatic_line"])

        # Also test Angelica_Ms60 gloss join via simplified query 钱 -> 銭
        res_ang = cs.search_corpus(
            hanzi="钱", source="Angelica_Ms60", with_gloss=True, limit=5
        )
        self.assertGreater(res_ang["total_matches"], 0)
        self.assertGreater(res_ang["gloss_joined_count"], 0)
        self.assertTrue(any(r.get("zh_gloss_plain") for r in res_ang["results"]))

    def test_integration_cli_exports_xlsx_bibtex_chicago(self) -> None:
        import openpyxl

        cldf_bib = (REPO_ROOT / "exports" / "cldf" / "sources.bib").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            xlsx_path = root / "dios_results.xlsx"
            bib_path = root / "dios_sources.bib"
            chi_path = root / "dios_chicago.txt"
            proc = subprocess.run(
                [
                    sys.executable,
                    str(REPO_ROOT / "literature" / "tools" / "corpus_search.py"),
                    "--gloss",
                    "Dios",
                    "--source",
                    "UB_Ms1027",
                    "--with-gloss",
                    "--limit",
                    "5",
                    "--json",
                    "--export-xlsx",
                    str(xlsx_path),
                    "--export-bibtex",
                    str(bib_path),
                    "--export-chicago",
                    str(chi_path),
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=True,
            )
            payload = json.loads(proc.stdout)
            self.assertGreater(payload["returned"], 0)
            self.assertTrue(xlsx_path.exists())
            self.assertTrue(bib_path.exists())
            self.assertTrue(chi_path.exists())

            wb = openpyxl.load_workbook(xlsx_path)
            self.assertEqual(wb.sheetnames, ["Search Results", "Query Summary"])
            self.assertEqual(wb["Search Results"].max_row, payload["returned"] + 1)

            bib_bytes = bib_path.read_bytes()
            self.assertNotIn(b"\r", bib_bytes)
            bib_txt = bib_bytes.decode("utf-8")
            self.assertIn("Shelfmark: Ms. 1027", bib_txt)
            # Confirm exact shelfmark parity with exports/cldf/sources.bib
            self.assertIn("Shelfmark: Ms. 1027", cldf_bib)

            chi_bytes = chi_path.read_bytes()
            self.assertNotIn(b"\r", chi_bytes)
            chi_txt = chi_bytes.decode("utf-8")
            self.assertIn("[source_id: 02_UB_Ms1027]", chi_txt)
            self.assertIn("Arte de la Lengua Chio Chiu", chi_txt)

    def test_v2_manifest_schema_and_hanzi_variants_lf_only(self) -> None:
        manifest = json.loads(
            (REPO_ROOT / "corpus_index" / "corpus_manifest.json").read_text(encoding="utf-8")
        )
        self.assertEqual(manifest["schema_version"], "2.0.0")
        self.assertEqual(manifest["overlay_patch_count"], 339)
        v2 = manifest["search_engine_v2"]
        self.assertGreaterEqual(v2["hanzi_variant_groups"], 300)
        self.assertTrue(v2["tailo_fuzzy_normalization"])
        self.assertEqual(v2["export_formats"], ["xlsx", "bibtex", "chicago"])
        self.assertEqual(v2["derived_gloss_layer"]["books_covered"], 12)
        self.assertEqual(v2["derived_gloss_layer"]["total_western_records"], 52304)

        hv_bytes = (REPO_ROOT / "literature" / "tools" / "hanzi_variants.py").read_bytes()
        self.assertNotIn(b"\r", hv_bytes)
        self.assertFalse(hv_bytes.startswith(b"\xef\xbb\xbf"))


if __name__ == "__main__":
    unittest.main()
