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
        self.assertEqual(manifest["book_count"], 18)
        self.assertEqual(manifest["total_pages_indexed"], 5691)
        self.assertGreater(manifest["total_records_indexed"], 50000)
        for book in manifest["books"]:
            self.assertGreater(book["pages_indexed"], 0, f"{book['book_id']} has 0 pages")
            self.assertGreater(book["records_indexed"], 0, f"{book['book_id']} has 0 records")

    def test_lf_only_no_cr(self) -> None:
        targets = [
            REPO_ROOT / "literature" / "tools" / "corpus_search.py",
            REPO_ROOT / "corpus_index" / "corpus_manifest.json",
            REPO_ROOT / "corpus_index" / "CORPUS_INDEX_README.md",
            REPO_ROOT / "tests" / "test_corpus_search.py",
        ]
        for path in targets:
            data = path.read_bytes()
            self.assertNotIn(b"\r", data, f"CR byte found in {path}")

    def test_smoke_hanzi_liaoshi(self) -> None:
        res = cs.search_corpus(hanzi="僚氏", limit=5)
        self.assertGreater(res["total_matches"], 0)
        hit = res["results"][0]
        for key in ("book_title", "year", "source_id", "pdf_page", "folio_label", "diplomatic_line", "overlay_status"):
            self.assertIn(key, hit)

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


if __name__ == "__main__":
    unittest.main()
