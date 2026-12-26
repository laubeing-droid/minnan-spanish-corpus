#!/usr/bin/env python3
"""Unit tests for the 17th-18th c. Spanish/Latin -> Modern Plain-Chinese Derived Gloss Layer.

Verifies:
  1. 17th-c. Spanish orthography & abbreviation expansion (ſ/ç/x/q̃/pã/tpõ/nr̃o/Xpõ/cª/q.f.).
  2. 17th-18th c. Latin grammatical/lexicographical abbreviations (v.g./i.e./etc./sc./cap./fol./ton./lit./Chin.).
  3. Curated bilingual domain lexicon scale (>= 1,200 core lemmas) and validity.
  4. Strict non-mutation of raw diplomatic ink (`raw_western` verbatim preservation).
  5. Schema integrity, `record_id` format, confidence enum, UTF-8 without BOM, and LF-only (`cr=0`)
     across all generated derived JSONL files, manifest, README, and tool scripts.
  6. Real-corpus plain-Chinese coverage on sample records from Mingxin (`17_BNE_MSS6040`),
     Angelica (`20_Angelica_Ms60`), Díaz (`B09_Diaz_1643_Leiden` & `B09_Diaz_1643_SBB`),
     Varo (`B10_Varo_1703`), and Bayer (`B08_Bayer_1730_v1` & `B08_Bayer_1730_v2`).
"""

from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = REPO_ROOT / "literature" / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import build_derived_glosses as bdg  # noqa: E402
import western_zh_lexicon as lex  # noqa: E402

DERIVED_DIR = REPO_ROOT / "derived_layers" / "spanish_latin_zh_glosses"
MANIFEST_PATH = DERIVED_DIR / "GLOSS_LAYER_MANIFEST.json"
README_PATH = DERIVED_DIR / "README.md"

CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
VALID_CONFIDENCES = {"hanzi_anchored", "lexicon_exact", "token_gloss", "structural"}
REQUIRED_FIELDS = {
    "record_id",
    "book_id",
    "source_id",
    "pdf_page",
    "folio_label",
    "entry_ref",
    "source_file",
    "language_hint",
    "hanzi_anchor",
    "romanization",
    "raw_western",
    "expanded_western",
    "abbreviations_expanded",
    "zh_gloss_plain",
    "gloss_confidence",
    "gloss_provenance",
}


class TestWesternExpansion(unittest.TestCase):
    """Verify deterministic 17th-c. Spanish and 17th-18th c. Latin expansion without mutating raw ink."""

    def test_spanish_17c_abbreviations_and_orthography(self) -> None:
        raw = "q̃ pã el tpõ de nr̃o Xpõ en cª vil baxa con coraçon y paxaros del ſangley en parian"
        res = bdg.expand_western_text(raw, lang_hint="es")

        # Raw ink must never be mutated
        self.assertEqual(res["raw_western"], raw)
        exp = res["expanded_western"]

        # Verify required 17th-c. Spanish expansions: ſ/ç/x/q̃/pã/tpõ/nr̃o/Xpõ/cª
        self.assertIn("q[ue]", exp)
        self.assertIn("p[ar]a", exp)
        self.assertIn("t[iem]po", exp)
        self.assertIn("n[uest]ro", exp)
        self.assertIn("[Crist]o", exp)
        self.assertIn("c[os]a", exp)
        self.assertIn("baja", exp)
        self.assertIn("corazón", exp)
        self.assertIn("pájaros", exp)
        self.assertNotIn("ſ", exp)
        self.assertIn("sangley", exp)

        # Verify Manila Sangley loanwords passed through spanish_17c_expander.py
        lw_terms = {lw["term"] for lw in res["loanwords_detected"]}
        self.assertIn("sangley", lw_terms)
        self.assertIn("parian", lw_terms)

    def test_latin_17_18c_abbreviations_and_long_s(self) -> None:
        raw = "faſtidium v.g. i.e. etc. sc. cap. 3 fol. 12 ton. 1 lit. Chin. vt vnum"
        res = bdg.expand_western_text(raw, lang_hint="la")

        self.assertEqual(res["raw_western"], raw)
        exp = res["expanded_western"]
        self.assertIn("fastidium", exp)
        self.assertIn("v[erbi] g[ratia]", exp)
        self.assertIn("i[d] e[st]", exp)
        self.assertIn("et c[etera]", exp)
        self.assertIn("sc[ilicet]", exp)
        self.assertIn("cap[ut]", exp)
        self.assertIn("fol[ium]", exp)
        self.assertIn("ton[us]", exp)
        self.assertIn("lit[tera]", exp)
        self.assertIn("Chin[ensis]", exp)
        self.assertIn("ut", exp)
        self.assertIn("unum", exp)

    def test_cedilla_preserves_chinese_tone_romanization(self) -> None:
        raw = "çào Temprano por la manã. coraçon"
        res = bdg.expand_western_text(raw, lang_hint="es_la")
        self.assertIn("çào", res["expanded_western"])
        self.assertIn("mañ[an]a", res["expanded_western"])
        self.assertIn("corazón", res["expanded_western"])


class TestCuratedLexicon(unittest.TestCase):
    """Verify curated bilingual domain glossary scale and integrity."""

    def test_lexicon_exceeds_minimum_1200_lemmas(self) -> None:
        stats = lex.lexicon_summary()
        self.assertGreaterEqual(stats["unique_single_lemmas"], 1200)
        self.assertGreaterEqual(stats["spanish_lemmas"], 800)
        self.assertGreaterEqual(stats["latin_lemmas"], 400)
        self.assertGreaterEqual(stats["multiword_phrases"], 100)

    def test_all_lexicon_values_contain_chinese(self) -> None:
        for k, v in lex.SPANISH_ZH_LEXICON.items():
            self.assertTrue(CJK_RE.search(v), f"Spanish lemma {k!r} missing Chinese gloss: {v!r}")
        for k, v in lex.LATIN_ZH_LEXICON.items():
            self.assertTrue(CJK_RE.search(v), f"Latin lemma {k!r} missing Chinese gloss: {v!r}")
        for k, v in lex.PHRASE_ZH_GLOSSARY.items():
            self.assertTrue(CJK_RE.search(v), f"Phrase {k!r} missing Chinese gloss: {v!r}")


class TestDerivedLayerArtifacts(unittest.TestCase):
    """Verify generated JSONLs, manifest, README, schema integrity, and LF-only encoding."""

    def test_manifest_and_all_12_books_present(self) -> None:
        self.assertTrue(MANIFEST_PATH.exists(), "GLOSS_LAYER_MANIFEST.json missing")
        self.assertTrue(README_PATH.exists(), "README.md missing")

        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        self.assertTrue(manifest["read_only_sealed_sources"])
        self.assertFalse(manifest["raw_ink_mutated"])
        self.assertTrue(manifest["zero_visual_tokens"])
        self.assertEqual(manifest["corpus_totals"]["books_processed"], 12)
        self.assertGreater(manifest["corpus_totals"]["total_western_records"], 50000)

        expected_books = {cfg.book_id for cfg in bdg.TARGET_BOOKS}
        actual_books = {b["book_id"] for b in manifest["books"]}
        self.assertEqual(actual_books, expected_books)

        for b in manifest["books"]:
            out_path = REPO_ROOT / b["output_file"]
            self.assertTrue(out_path.exists(), f"Missing derived JSONL: {out_path}")
            self.assertGreater(b["output_bytes"], 0)
            self.assertEqual(b["total_plain_zh_coverage_pct"], 100.0)

    def test_all_created_files_utf8_no_bom_lf_only(self) -> None:
        files_to_check = [
            TOOLS_DIR / "western_zh_lexicon.py",
            TOOLS_DIR / "build_derived_glosses.py",
            REPO_ROOT / "tests" / "test_derived_glosses.py",
            MANIFEST_PATH,
            README_PATH,
        ] + sorted(DERIVED_DIR.glob("gloss_*.jsonl"))

        for fp in files_to_check:
            raw_bytes = fp.read_bytes()
            self.assertFalse(raw_bytes.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM found in {fp}")
            self.assertEqual(raw_bytes.count(b"\r"), 0, f"CR byte found in {fp}")
            # Confirm valid UTF-8 decoding
            raw_bytes.decode("utf-8")

    def test_schema_and_record_id_integrity_across_books(self) -> None:
        for cfg in bdg.TARGET_BOOKS:
            path = DERIVED_DIR / f"gloss_{cfg.book_id}.jsonl"
            with path.open("r", encoding="utf-8") as fh:
                checked = 0
                for line in fh:
                    rec = json.loads(line)
                    self.assertTrue(REQUIRED_FIELDS.issubset(rec.keys()))
                    self.assertEqual(rec["book_id"], cfg.book_id)
                    self.assertRegex(rec["record_id"], r"^[^:]+:p\d{4}:.+$")
                    self.assertIn(rec["gloss_confidence"], VALID_CONFIDENCES)
                    self.assertTrue(rec["zh_gloss_plain"].strip())
                    self.assertTrue(
                        CJK_RE.search(rec["zh_gloss_plain"]),
                        f"Missing Chinese characters in zh_gloss_plain: {rec['record_id']}",
                    )
                    self.assertTrue(rec["gloss_provenance"].strip())
                    checked += 1
                    if checked >= 50:
                        break
                self.assertGreater(checked, 0)


class TestFiveRepresentativeBooks(unittest.TestCase):
    """Verify non-mutation and plain-Chinese coverage on Mingxin, Angelica, Díaz, Varo, and Bayer."""

    def _load_records_by_id(self, book_id: str, limit: int = 500) -> dict:
        path = DERIVED_DIR / f"gloss_{book_id}.jsonl"
        out = {}
        with path.open("r", encoding="utf-8") as fh:
            for i, line in enumerate(fh):
                if i >= limit:
                    break
                obj = json.loads(line)
                out[obj["record_id"]] = obj
        return out

    def test_mingxin_sample_records(self) -> None:
        recs = self._load_records_by_id("17_BNE_MSS6040", limit=300)
        sample = recs.get("17_BNE_MSS6040:p0010:es_line:2")
        self.assertIsNotNone(sample)
        self.assertEqual(sample["raw_western"], "Guarde nos Dios al Rey nrõ S.ʳ y a V. A.")
        self.assertIn("n[uest]ro", sample["expanded_western"])
        self.assertIn("S[eño]r", sample["expanded_western"])
        self.assertIn("天主", sample["zh_gloss_plain"])
        self.assertEqual(sample["gloss_confidence"], "token_gloss")

    def test_angelica_hanzi_anchored_records(self) -> None:
        recs = self._load_records_by_id("20_Angelica_Ms60", limit=100)
        gold = recs.get("20_Angelica_Ms60:p0003:entry:1")
        self.assertIsNotNone(gold)
        self.assertEqual(gold["raw_western"], "Oro.")
        self.assertEqual(gold["hanzi_anchor"], "金")
        self.assertEqual(gold["gloss_confidence"], "hanzi_anchored")
        self.assertIn("黄金", gold["zh_gloss_plain"])
        self.assertIn("金", gold["zh_gloss_plain"])

    def test_diaz_leiden_and_sbb_hanzi_anchored_records(self) -> None:
        leiden = self._load_records_by_id("B09_Diaz_1643_Leiden", limit=400)
        rec_l = leiden.get("B09_Diaz_1643_Leiden:p0010:entry:1")
        self.assertIsNotNone(rec_l)
        self.assertEqual(rec_l["hanzi_anchor"], "賤")
        self.assertEqual(rec_l["gloss_confidence"], "hanzi_anchored")
        self.assertIn("c[os]a", rec_l["expanded_western"])
        self.assertIn("baja", rec_l["expanded_western"])
        self.assertIn("便宜", rec_l["zh_gloss_plain"])

        sbb = self._load_records_by_id("B09_Diaz_1643_SBB", limit=200)
        rec_s = sbb.get("B09_Diaz_1643_SBB:p0010:entry:c1r2")
        self.assertIsNotNone(rec_s)
        self.assertEqual(rec_s["hanzi_anchor"], "攢")
        self.assertEqual(rec_s["gloss_confidence"], "hanzi_anchored")
        self.assertIn("痛苦、刑罚", rec_s["zh_gloss_plain"])
        self.assertIn("钱财", rec_s["zh_gloss_plain"])

    def test_varo_1703_spanish_grammar_and_archival_handling(self) -> None:
        recs = self._load_records_by_id("B10_Varo_1703", limit=500)
        # Check archival shelfmark handling
        shelf = recs.get("B10_Varo_1703:p0011:es_line:1")
        self.assertIsNotNone(shelf)
        self.assertEqual(shelf["gloss_confidence"], "structural")
        self.assertIn("中文写本", shelf["zh_gloss_plain"])

        # Confirm Spanish grammar prose lines achieve plain-Chinese coverage
        prose = [r for r in recs.values() if r["gloss_confidence"] in ("lexicon_exact", "token_gloss")]
        self.assertGreater(len(prose), 50)

    def test_bayer_1730_v1_and_v2_latin_expansion_and_gloss(self) -> None:
        v1 = self._load_records_by_id("B08_Bayer_1730_v1", limit=300)
        rec_v1 = v1.get("B08_Bayer_1730_v1:p0010:la_line:1")
        self.assertIsNotNone(rec_v1)
        self.assertEqual(rec_v1["raw_western"], "faſtidium et ſatietatem pariam.")
        self.assertEqual(rec_v1["expanded_western"], "fastidium et satietatem pariam.")
        self.assertIn("厌倦", rec_v1["zh_gloss_plain"])
        self.assertIn(rec_v1["gloss_confidence"], ("lexicon_exact", "token_gloss"))

        v2 = self._load_records_by_id("B08_Bayer_1730_v2", limit=500)
        # Verify Lexicon Sinicum Latin glosses resolve cleanly (e.g. long-s, u/v, est/sub)
        semantic_v2 = [r for r in v2.values() if r["gloss_confidence"] in ("lexicon_exact", "token_gloss")]
        self.assertGreater(len(semantic_v2), 50)
        # Verify structural Tom. II heading
        vol_line = v2.get("B08_Bayer_1730_v2:p0011:la_line:1")
        self.assertIsNotNone(vol_line)
        self.assertEqual(vol_line["gloss_confidence"], "structural")
        self.assertIn("第II卷", vol_line["zh_gloss_plain"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
