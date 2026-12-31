#!/usr/bin/env python3
"""Unit and integration tests for CLDF 1.2, TEI P5 XML, CITATION.cff, and .zenodo.json exports."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS_DIR = REPO_ROOT / "literature" / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import corpus_search as cs  # noqa: E402
import export_cldf_tei as exp  # noqa: E402

CLDF_DIR = REPO_ROOT / "exports" / "cldf"
TEI_DIR = REPO_ROOT / "exports" / "tei"
CITATION_PATH = REPO_ROOT / "CITATION.cff"
ZENODO_PATH = REPO_ROOT / ".zenodo.json"

TEI_NS = "{http://www.tei-c.org/ns/1.0}"
CLDF_ID_RE = re.compile(r"^[A-Za-z0-9_\-]+$")
GLOTTOCODE_RE = re.compile(r"^[a-z]{4}[0-9]{4}$")
ISO639P3_RE = re.compile(r"^[a-z]{3}$")
BIB_ENTRY_RE = re.compile(r"^@[a-zA-Z]+\{([^,\s]+),", re.MULTILINE)
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")

REQUIRED_LANGUAGES = {
    "nan-x-zhangzhou-17c",
    "nan-x-manila-16c",
    "cmn-x-guanhua-17c",
    "nan-x-zhangzhou-1838",
    "spa-x-17c",
    "lat-x-18c",
}


class CldfPackageTests(unittest.TestCase):
    def test_cldf_metadata_json_and_csv_schema_match(self) -> None:
        meta_path = CLDF_DIR / "cldf-metadata.json"
        self.assertTrue(meta_path.is_file(), "Missing exports/cldf/cldf-metadata.json")
        meta = json.loads(meta_path.read_text(encoding="utf-8"))

        self.assertIn("http://www.w3.org/ns/csvw", meta.get("@context", []))
        self.assertEqual(
            meta.get("dc:conformsTo"),
            "http://cldf.clld.org/v1.0/terms.rdf#Wordlist",
        )
        self.assertEqual(meta.get("dc:source"), "sources.bib")
        self.assertIn("tables", meta)
        tables = {t["url"]: t for t in meta["tables"]}
        self.assertEqual(set(tables.keys()), {"forms.csv", "languages.csv", "parameters.csv"})

        # Verify each declared CSV exists and its header matches tableSchema columns in exact order
        for url, table_desc in tables.items():
            csv_path = CLDF_DIR / url
            self.assertTrue(csv_path.is_file(), f"Missing CLDF table: {url}")
            declared_cols = [c["name"] for c in table_desc["tableSchema"]["columns"]]
            with csv_path.open("r", encoding="utf-8", newline="") as fh:
                reader = csv.reader(fh)
                header = next(reader)
            self.assertEqual(header, declared_cols, f"Header mismatch in {url}")

        # Verify required foreign keys on forms.csv
        fks = tables["forms.csv"]["tableSchema"].get("foreignKeys", [])
        fk_pairs = {(tuple(fk["columnReference"]), fk["reference"]["resource"]) for fk in fks}
        self.assertIn((("Language_ID",), "languages.csv"), fk_pairs)
        self.assertIn((("Parameter_ID",), "parameters.csv"), fk_pairs)

        # Verify README exists
        self.assertTrue((CLDF_DIR / "README.md").is_file())

    def test_cldf_languages_parameters_sources_and_referential_integrity(self) -> None:
        # 1. languages.csv
        lang_ids = set()
        with (CLDF_DIR / "languages.csv").open("r", encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                lid = row["ID"]
                self.assertRegex(lid, CLDF_ID_RE)
                self.assertNotIn(lid, lang_ids, f"Duplicate Language_ID: {lid}")
                lang_ids.add(lid)
                self.assertRegex(row["Glottocode"], GLOTTOCODE_RE)
                self.assertRegex(row["ISO639P3code"], ISO639P3_RE)
                lat = float(row["Latitude"])
                lon = float(row["Longitude"])
                self.assertGreaterEqual(lat, -90.0)
                self.assertLessEqual(lat, 90.0)
                self.assertGreaterEqual(lon, -180.0)
                self.assertLessEqual(lon, 180.0)
        self.assertTrue(REQUIRED_LANGUAGES.issubset(lang_ids))

        # 2. parameters.csv
        param_ids = set()
        with (CLDF_DIR / "parameters.csv").open("r", encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                pid = row["ID"]
                self.assertRegex(pid, CLDF_ID_RE)
                self.assertNotIn(pid, param_ids, f"Duplicate Parameter_ID: {pid}")
                param_ids.add(pid)
                self.assertTrue(row["Name"].strip())
        self.assertGreater(len(param_ids), 1000)

        # 3. sources.bib (all 19 primary sources present)
        bib_text = (CLDF_DIR / "sources.bib").read_text(encoding="utf-8")
        bib_keys = set(BIB_ENTRY_RE.findall(bib_text))
        self.assertEqual(len(bib_keys), 19, f"Expected 19 BibTeX entries, got {len(bib_keys)}")
        for spec in cs.CORPUS_REGISTRY:
            self.assertIn(exp.SOURCE_BIBS[spec.book_id].bib_key, bib_keys)

        # 4. forms.csv referential integrity + non-destructive Wave 8 overlay checks
        form_ids = set()
        seen_langs = set()
        corrected_count = 0
        overlaid_count = 0
        with (CLDF_DIR / "forms.csv").open("r", encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            for col in (
                "ID",
                "Language_ID",
                "Parameter_ID",
                "Form",
                "Overlay_Form",
                "Hanzi",
                "Gloss",
                "Source",
                "Page",
                "Verdict_Status",
            ):
                self.assertIn(col, reader.fieldnames or [])
            for row in reader:
                fid = row["ID"]
                self.assertRegex(fid, CLDF_ID_RE)
                self.assertNotIn(fid, form_ids, f"Duplicate Form ID: {fid}")
                form_ids.add(fid)

                self.assertIn(row["Language_ID"], lang_ids)
                seen_langs.add(row["Language_ID"])
                self.assertIn(row["Parameter_ID"], param_ids)
                self.assertTrue(row["Form"].strip(), f"Empty Form on {fid}")
                self.assertTrue(row["Page"].strip(), f"Empty Page on {fid}")

                for src_ref in row["Source"].split(";"):
                    src_key = src_ref.split("[", 1)[0].strip()
                    self.assertIn(src_key, bib_keys, f"Unknown Source {src_key} on {fid}")

                status = row["Verdict_Status"]
                self.assertIn(status, {"raw", "CORRECTED", "VERIFIED_VARIANT", "VERIFIED_ILLEGIBLE"})
                if status != "raw":
                    overlaid_count += 1
                    self.assertTrue(row["Overlay_Form"].strip(), f"Missing Overlay_Form on {fid}")
                    if status == "CORRECTED":
                        corrected_count += 1
                        self.assertNotEqual(
                            row["Form"],
                            row["Overlay_Form"],
                            f"CORRECTED row {fid} must preserve raw Form distinct from Overlay_Form",
                        )

        self.assertGreater(len(form_ids), 10000)
        self.assertEqual(seen_langs, REQUIRED_LANGUAGES, "All 6 historical languages must be attested in forms.csv")
        self.assertGreater(overlaid_count, 20)
        self.assertGreater(corrected_count, 20)


class TeiPackageTests(unittest.TestCase):
    def test_all_tei_xml_files_well_formed_and_within_budget(self) -> None:
        self.assertTrue(TEI_DIR.is_dir(), "Missing exports/tei/")
        self.assertTrue((TEI_DIR / "README.md").is_file(), "Missing exports/tei/README.md")

        xml_files = sorted(TEI_DIR.glob("*.xml"))
        self.assertEqual(len(xml_files), 20, f"Expected 20 XML files (header + 19 books), got {len(xml_files)}")

        total_bytes = 0
        total_app_nodes = 0
        header_targets = set()

        for xml_path in xml_files:
            total_bytes += xml_path.stat().st_size
            tree = ET.parse(xml_path)
            root = tree.getroot()
            self.assertTrue(
                root.tag.startswith(TEI_NS),
                f"{xml_path.name} root element not in TEI P5 namespace: {root.tag}",
            )

            if xml_path.name == "corpus_teiHeader.xml":
                self.assertEqual(root.tag, f"{TEI_NS}teiCorpus")
                self.assertIsNotNone(root.find(f"{TEI_NS}teiHeader"))
                bibls = root.findall(f".//{TEI_NS}listBibl/{TEI_NS}bibl")
                self.assertEqual(len(bibls), 19, "corpus_teiHeader.xml must index all 19 books")
                for b in bibls:
                    ptr = b.find(f"{TEI_NS}ptr")
                    self.assertIsNotNone(ptr)
                    header_targets.add(ptr.attrib["target"])
                langs = {el.attrib["ident"] for el in root.findall(f".//{TEI_NS}langUsage/{TEI_NS}language")}
                self.assertTrue(REQUIRED_LANGUAGES.issubset(langs))
            else:
                self.assertEqual(root.tag, f"{TEI_NS}TEI", f"Unexpected root tag in {xml_path.name}")
                self.assertIsNotNone(root.find(f"{TEI_NS}teiHeader"))
                body = root.find(f"{TEI_NS}text/{TEI_NS}body")
                self.assertIsNotNone(body, f"Missing <text><body> in {xml_path.name}")
                pbs = body.findall(f".//{TEI_NS}pb")
                self.assertGreater(len(pbs), 0, f"No <pb> page markers in {xml_path.name}")
                if xml_path.name == "B03_BAV_RiservaV73_1593.xml":
                    self.assertEqual(len(pbs), 62, "B03 TEI export must contain all 62 woodblock pages")

                for app in body.findall(f".//{TEI_NS}app"):
                    total_app_nodes += 1
                    self.assertEqual(app.attrib.get("type"), "wave8-overlay")
                    self.assertIsNotNone(app.find(f"{TEI_NS}rdg"))
                    self.assertIsNotNone(app.find(f"{TEI_NS}lem"))

        expected_book_xmls = {f"{spec.book_id}.xml" for spec in cs.CORPUS_REGISTRY}
        self.assertEqual(header_targets, expected_book_xmls)
        self.assertLessEqual(total_bytes, 15 * 1024 * 1024, f"TEI XML footprint exceeded 15 MB: {total_bytes}")
        self.assertGreater(total_app_nodes, 50, "Expected Wave 8 <app> critical apparatus nodes in TEI exports")


class CitationAndZenodoTests(unittest.TestCase):
    def test_citation_cff_validity(self) -> None:
        self.assertTrue(CITATION_PATH.is_file(), "Missing root CITATION.cff")
        text = CITATION_PATH.read_text(encoding="utf-8")
        self.assertRegex(text, r"(?m)^cff-version:\s*1\.2\.0\s*$", "Missing cff-version: 1.2.0")
        self.assertIn('family-names: "Liu"', text)
        self.assertIn('given-names: "Weibin"', text)
        self.assertIn("license: MIT", text)
        self.assertIn("https://github.com/laubeing-droid/minnan-spanish-corpus", text)
        self.assertRegex(text, r"(?m)^title:\s*.+", "Missing title in CITATION.cff")
        self.assertRegex(text, r"(?m)^message:\s*.+", "Missing message in CITATION.cff")
        self.assertIsNone(EMAIL_RE.search(text), "Personal email leaked in CITATION.cff")

    def test_zenodo_json_validity(self) -> None:
        self.assertTrue(ZENODO_PATH.is_file(), "Missing root .zenodo.json")
        data = json.loads(ZENODO_PATH.read_text(encoding="utf-8"))
        for key in ("title", "description", "keywords", "creators", "license", "related_identifiers"):
            self.assertIn(key, data, f"Missing required Zenodo key: {key}")
        self.assertEqual(data["license"], "MIT")
        self.assertTrue(any(c.get("name") == "Liu, Weibin" for c in data["creators"]))
        self.assertGreaterEqual(len(data["keywords"]), 5)
        self.assertTrue(
            any(
                rid.get("identifier") == "https://github.com/laubeing-droid/minnan-spanish-corpus"
                for rid in data["related_identifiers"]
            )
        )
        raw_text = ZENODO_PATH.read_text(encoding="utf-8")
        self.assertIsNone(EMAIL_RE.search(raw_text), "Personal email leaked in .zenodo.json")


class HygieneAndDeterminismTests(unittest.TestCase):
    def _all_deliverable_files(self) -> list[Path]:
        files = [
            REPO_ROOT / "literature" / "tools" / "export_cldf_tei.py",
            REPO_ROOT / "tests" / "test_cldf_tei_export.py",
            CITATION_PATH,
            ZENODO_PATH,
        ]
        files.extend(sorted(CLDF_DIR.iterdir()))
        files.extend(sorted(TEI_DIR.iterdir()))
        return [f for f in files if f.is_file()]

    def test_utf8_no_bom_lf_only_and_zero_leaks(self) -> None:
        forbidden_token = "UST" + ".md"
        for fpath in self._all_deliverable_files():
            raw = fpath.read_bytes()
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM detected in {fpath}")
            self.assertNotIn(b"\r", raw, f"CR (CRLF) detected in {fpath}")
            text = raw.decode("utf-8")
            self.assertNotIn(forbidden_token, text, f"Forbidden token leaked in {fpath}")
            self.assertIsNone(EMAIL_RE.search(text), f"Personal email leaked in {fpath}")

    def test_deterministic_export_on_synthetic_corpus(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data_dir = root / "mini"
            data_dir.mkdir(parents=True)
            jsonl_path = data_dir / "diplomatic_p0001.jsonl"
            page = {
                "source_id": "20_Angelica_Ms60",
                "pdf_page": 42,
                "folio_label": "fol. 21r",
                "section_type": "dictionary_entries",
                "entries": [
                    {"row_idx": 1, "hanzi": "父", "romanization_raw": "Pee", "spanish_gloss": "Padre."},
                    {"row_idx": 2, "hanzi": "金", "romanization_raw": "Quim.", "spanish_gloss": "Oro."},
                ],
            }
            jsonl_path.write_text(json.dumps(page, ensure_ascii=False) + "\n", encoding="utf-8")

            overlay_path = root / "overlay.jsonl"
            patch = {
                "patch_id": "W8-007",
                "source_id": "20_Angelica_Ms60",
                "pdf_page": 42,
                "field": "romanization_raw",
                "old_text": "Pee",
                "new_text": "Pœ",
                "status": "CORRECTED",
            }
            overlay_path.write_text(json.dumps(patch, ensure_ascii=False) + "\n", encoding="utf-8")

            manifest_path = root / "manifest.json"
            manifest = {
                "book_count": 1,
                "year_span": "1604",
                "total_pages_indexed": 1,
                "total_records_indexed": 2,
                "overlay_patch_count": 1,
                "books": [
                    {
                        "book_id": "20_Angelica_Ms60",
                        "pages_indexed": 1,
                        "records_indexed": 2,
                        "overlaid_records": 1,
                        "content_sha256": "0" * 64,
                    }
                ],
            }
            manifest_path.write_text(json.dumps(manifest) + "\n", encoding="utf-8")

            spec = cs.BookSpec(
                book_id="20_Angelica_Ms60",
                title="Dictionarium Sino-Hispanicum (Angelica Ms. 60)",
                year=1604,
                year_display="1604",
                language_scope="Hokkien-Spanish",
                glob_patterns=("mini/diplomatic_*.jsonl",),
            )

            run1_cldf, run1_tei = root / "r1_cldf", root / "r1_tei"
            run2_cldf, run2_tei = root / "r2_cldf", root / "r2_tei"

            exp.export_all(root, manifest_path, overlay_path, run1_cldf, run1_tei, registry=(spec,))
            exp.export_all(root, manifest_path, overlay_path, run2_cldf, run2_tei, registry=(spec,))

            for sub1, sub2 in ((run1_cldf, run2_cldf), (run1_tei, run2_tei)):
                f1 = sorted(p.name for p in sub1.iterdir())
                f2 = sorted(p.name for p in sub2.iterdir())
                self.assertEqual(f1, f2)
                for name in f1:
                    h1 = hashlib.sha256((sub1 / name).read_bytes()).hexdigest()
                    h2 = hashlib.sha256((sub2 / name).read_bytes()).hexdigest()
                    self.assertEqual(h1, h2, f"Non-deterministic output in {name}")

            # Verify diplomatic Form='Pee' preserved alongside Overlay_Form='Pœ'
            with (run1_cldf / "forms.csv").open("r", encoding="utf-8", newline="") as fh:
                rows = list(csv.DictReader(fh))
            self.assertEqual(len(rows), 2)
            patched = next(r for r in rows if r["Hanzi"] == "父")
            self.assertEqual(patched["Form"], "Pee")
            self.assertEqual(patched["Overlay_Form"], "Pœ")
            self.assertEqual(patched["Verdict_Status"], "CORRECTED")
            self.assertEqual(patched["Overlay_Patch_ID"], "W8-007")


if __name__ == "__main__":
    unittest.main()
