#!/usr/bin/env python3
"""Unit tests for the 17th-18th c. Spanish/Latin -> Modern Plain-Chinese Derived Gloss Layer (Schema v2.0.0).

Verifies:
  1. 17th-c. Spanish orthography & abbreviation expansion (ſ/ç/x/q̃/pã/tpõ/nr̃o/Xpõ/cª/q.f.).
  2. 17th-18th c. Latin grammatical/lexicographical abbreviations (v.g./i.e./etc./sc./cap./fol./ton./lit./Chin.).
  3. Curated bilingual domain lexicon scale (>= 1,200 core lemmas) and validity.
  4. Strict non-mutation of raw diplomatic ink (`raw_western` verbatim preservation).
  5. A01 remediation: 0 duplicate `record_id`s across ALL 12 derived JSONL files;
     `B09_Diaz_1643_SBB` has 7,092 rows with 7,092 unique `record_id`s (`0` duplicates),
     and p.26 「蹌」「牆」「翔」 & 「斨」「檣」「嬙」 each have distinct `record_id`s and
     their own exact Spanish/Chinese glosses.
  6. A03 remediation: honest layered schema on EVERY record (`raw_western`, `expanded_western`,
     `lexical_hints_unreviewed`, `candidate_translation`, `human_verified_translation=None`,
     `translation_tier`, `verification_status="machine_unverified"`, `zh_gloss_plain`),
     NO deprecated `lexicon_exact` / `hanzi_anchored` labels, and all A03 counterexamples:
     `Para ti.`, `No quiero.`, `No es licito.`, `No tener.`, `No le creere.`,
     `Sombrero.` vs `帽匠`, and `Como sombrero de nipa`.
  7. UTF-8 without BOM and LF-only (`cr=0`) across all generated artifacts and scripts.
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
VALID_TIERS = {
    "candidate_phrase_unverified",
    "lexical_hint_only",
    "hanzi_parallel_unverified",
    "hanzi_spanish_mismatch_flagged",
    "structural_only",
    "unknown",
}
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
    "lexical_hints_unreviewed",
    "candidate_translation",
    "human_verified_translation",
    "translation_tier",
    "verification_status",
    "zh_gloss_plain",
    "gloss_confidence",
    "gloss_provenance",
}


class TestWesternExpansion(unittest.TestCase):
    """Verify deterministic 17th-c. Spanish and 17th-18th c. Latin expansion without mutating raw ink."""

    def test_spanish_17c_abbreviations_and_orthography(self) -> None:
        raw = "q̃ pã el tpõ de nr̃o Xpõ en cª vil baxa con coraçon y paxaros del ſangley en parian"
        res = bdg.expand_western_text(raw, lang_hint="es")

        self.assertEqual(res["raw_western"], raw)
        exp = res["expanded_western"]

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


class TestDerivedLayerArtifactsAndA01Uniqueness(unittest.TestCase):
    """Verify generated JSONLs, manifest, README, schema v2.0.0, 0 duplicate IDs, and LF-only encoding."""

    def test_manifest_and_all_12_books_present(self) -> None:
        self.assertTrue(MANIFEST_PATH.exists(), "GLOSS_LAYER_MANIFEST.json missing")
        self.assertTrue(README_PATH.exists(), "README.md missing")

        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema_version"], "2.0.0")
        self.assertTrue(manifest["read_only_sealed_sources"])
        self.assertFalse(manifest["raw_ink_mutated"])
        self.assertTrue(manifest["zero_visual_tokens"])
        self.assertEqual(manifest["verification_status"], "machine_unverified")
        self.assertEqual(manifest["human_verified_count"], 0)
        self.assertEqual(manifest["corpus_totals"]["books_processed"], 12)
        self.assertEqual(manifest["corpus_totals"]["duplicate_record_ids"], 0)
        self.assertEqual(
            manifest["corpus_totals"]["unique_record_ids"],
            manifest["corpus_totals"]["total_western_records"],
        )

        expected_books = {cfg.book_id for cfg in bdg.TARGET_BOOKS}
        actual_books = {b["book_id"] for b in manifest["books"]}
        self.assertEqual(actual_books, expected_books)

        for b in manifest["books"]:
            out_path = REPO_ROOT / b["output_file"]
            self.assertTrue(out_path.exists(), f"Missing derived JSONL: {out_path}")
            self.assertGreater(b["output_bytes"], 0)
            self.assertEqual(b["duplicate_record_ids"], 0)
            self.assertEqual(b["unique_record_ids"], b["total_western_records"])
            self.assertEqual(b["human_verified_count"], 0)

    def test_all_created_files_utf8_no_bom_lf_only(self) -> None:
        files_to_check = [
            TOOLS_DIR / "western_zh_lexicon.py",
            TOOLS_DIR / "build_derived_glosses.py",
            REPO_ROOT / "tests" / "test_derived_glosses.py",
            MANIFEST_PATH,
            README_PATH,
            REPO_ROOT / "docs" / "qa_cross_audit" / "physical_folio_dedup_map.json",
            REPO_ROOT / "docs" / "qa_cross_audit" / "PHYSICAL_FOLIO_DEDUP_NOTES.md",
            REPO_ROOT / "literature" / "workspace_ext_b03_doctrina1593" / "B03_SEAL_RECEIPT.md",
            REPO_ROOT / "literature" / "workspace_ext_b03_doctrina1593" / "B03_VATICAN_SPOT_CHECK_LIST.md",
        ] + sorted(DERIVED_DIR.glob("gloss_*.jsonl"))

        for fp in files_to_check:
            raw_bytes = fp.read_bytes()
            self.assertFalse(raw_bytes.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM found in {fp}")
            self.assertEqual(raw_bytes.count(b"\r"), 0, f"CR byte found in {fp}")
            raw_bytes.decode("utf-8")

    def test_zero_duplicate_record_ids_and_honest_schema_across_all_12_files(self) -> None:
        global_ids: set[str] = set()
        for cfg in bdg.TARGET_BOOKS:
            path = DERIVED_DIR / f"gloss_{cfg.book_id}.jsonl"
            file_ids: set[str] = set()
            row_count = 0
            with path.open("r", encoding="utf-8") as fh:
                for line in fh:
                    rec = json.loads(line)
                    row_count += 1
                    rid = rec["record_id"]
                    self.assertNotIn(rid, file_ids, f"Duplicate record_id in {cfg.book_id}: {rid}")
                    self.assertNotIn(rid, global_ids, f"Cross-book duplicate record_id: {rid}")
                    file_ids.add(rid)
                    global_ids.add(rid)

                    self.assertTrue(REQUIRED_FIELDS.issubset(rec.keys()))
                    self.assertEqual(rec["book_id"], cfg.book_id)
                    self.assertRegex(rid, r"^[^:]+:p\d{4}:.+$")
                    self.assertIn(rec["translation_tier"], VALID_TIERS)
                    self.assertEqual(rec["gloss_confidence"], rec["translation_tier"])
                    self.assertNotIn(rec["gloss_confidence"], ("lexicon_exact", "hanzi_anchored"))
                    self.assertEqual(rec["verification_status"], "machine_unverified")
                    self.assertIsNone(rec["human_verified_translation"])
                    self.assertTrue(rec["zh_gloss_plain"].strip())
                    self.assertTrue(
                        CJK_RE.search(rec["zh_gloss_plain"]),
                        f"Missing Chinese characters in zh_gloss_plain: {rid}",
                    )
                    self.assertTrue(rec["gloss_provenance"].strip())
            self.assertGreater(row_count, 0)
            if cfg.book_id == "B09_Diaz_1643_SBB":
                self.assertEqual(row_count, 7092)
                self.assertEqual(len(file_ids), 7092)


class TestA01AndA03Counterexamples(unittest.TestCase):
    """Explicit regression tests for ALL A01 and A03 audit counterexamples."""

    def _load_book_records(self, book_id: str) -> dict[str, dict]:
        path = DERIVED_DIR / f"gloss_{book_id}.jsonl"
        out: dict[str, dict] = {}
        with path.open("r", encoding="utf-8") as fh:
            for line in fh:
                obj = json.loads(line)
                out[obj["record_id"]] = obj
        return out

    def test_a01_sbb_p26_six_distinct_entries(self) -> None:
        sbb = self._load_book_records("B09_Diaz_1643_SBB")
        p26_recs = [r for r in sbb.values() if r["pdf_page"] == 26]
        by_hanzi = {r["hanzi_anchor"]: r for r in p26_recs if r["hanzi_anchor"] in {"蹌", "牆", "翔", "斨", "檣", "嬙"}}
        self.assertEqual(set(by_hanzi.keys()), {"蹌", "牆", "翔", "斨", "檣", "嬙"})

        # All 6 MUST have distinct record_ids
        rids = [by_hanzi[h]["record_id"] for h in ("蹌", "牆", "翔", "斨", "檣", "嬙")]
        self.assertEqual(len(set(rids)), 6)

        # Verify each has its OWN exact Spanish raw text and distinct Chinese lexical hints
        self.assertIn("Andar a pressa", by_hanzi["蹌"]["raw_western"])
        self.assertIn("Pared tapia", by_hanzi["牆"]["raw_western"])
        self.assertIn("Volar, las aves", by_hanzi["翔"]["raw_western"])
        self.assertIn("Lança", by_hanzi["斨"]["raw_western"])
        self.assertIn("Arbol de navio", by_hanzi["檣"]["raw_western"])
        self.assertIn("Muger", by_hanzi["嬙"]["raw_western"])

        self.assertIn("墙", by_hanzi["牆"]["zh_gloss_plain"])
        self.assertIn("飞翔", by_hanzi["翔"]["zh_gloss_plain"])
        self.assertIn("女人", by_hanzi["嬙"]["zh_gloss_plain"])

    def test_a03_bnf_negation_and_dative_counterexamples(self) -> None:
        bnf = self._load_book_records("19_BnF_Chinois9276")

        para_ti = bnf["19_BnF_Chinois9276:p0090:entry:3"]
        self.assertEqual(para_ti["raw_western"], "Para ti.")
        self.assertEqual(para_ti["translation_tier"], "candidate_phrase_unverified")
        self.assertEqual(para_ti["candidate_translation"], "给你／对你")
        self.assertIn("给你／对你", para_ti["zh_gloss_plain"])
        self.assertIsNone(para_ti["human_verified_translation"])

        no_quiero = bnf["19_BnF_Chinois9276:p0078:entry:1"]
        self.assertEqual(no_quiero["raw_western"], "No quiero.")
        self.assertEqual(no_quiero["translation_tier"], "candidate_phrase_unverified")
        self.assertEqual(no_quiero["candidate_translation"], "我不要／不愿意")
        self.assertNotEqual(no_quiero["zh_gloss_plain"], "不、没有")

        no_licito = bnf["19_BnF_Chinois9276:p0084:entry:15"]
        self.assertEqual(no_licito["raw_western"], "No es licito.")
        self.assertEqual(no_licito["translation_tier"], "candidate_phrase_unverified")
        self.assertEqual(no_licito["candidate_translation"], "不合法／不被允许")
        self.assertNotEqual(no_licito["zh_gloss_plain"], "不、没有")

        no_tener = bnf["19_BnF_Chinois9276:p0076:entry:14"]
        self.assertEqual(no_tener["raw_western"], "No tener.")
        self.assertEqual(no_tener["translation_tier"], "candidate_phrase_unverified")
        self.assertEqual(no_tener["candidate_translation"], "没有／不拥有")

    def test_a03_mingxin_negation_and_long_clause_counterexamples(self) -> None:
        mx = self._load_book_records("17_BNE_MSS6040")

        no_creere = mx["17_BNE_MSS6040:p0041:es_line:11"]
        self.assertEqual(no_creere["raw_western"], "no le creere.")
        self.assertEqual(no_creere["translation_tier"], "candidate_phrase_unverified")
        self.assertEqual(no_creere["candidate_translation"], "我不相信他")
        self.assertNotEqual(no_creere["zh_gloss_plain"], "不、没有")

        coord = mx["17_BNE_MSS6040:p0007:es_line:7"]
        self.assertEqual(coord["translation_tier"], "lexical_hint_only")
        self.assertIsNone(coord["candidate_translation"])
        self.assertTrue(coord["zh_gloss_plain"].startswith("[词级提示·未审]"))

    def test_a03_angelica_sombrero_mismatch_and_nipa(self) -> None:
        ang = self._load_book_records("20_Angelica_Ms60")

        sombrero = ang["20_Angelica_Ms60:p0060:entry:1"]
        self.assertEqual(sombrero["raw_western"], "Sombrero.")
        self.assertEqual(sombrero["hanzi_anchor"], "帽匠")
        self.assertEqual(sombrero["translation_tier"], "hanzi_spanish_mismatch_flagged")
        self.assertIsNone(sombrero["candidate_translation"])
        self.assertIn("汉西义项不合", sombrero["zh_gloss_plain"])
        self.assertIn("帽匠", sombrero["zh_gloss_plain"])
        self.assertIn("帽子", sombrero["zh_gloss_plain"])

        nipa = ang["20_Angelica_Ms60:p0024:entry:7"]
        self.assertEqual(nipa["raw_western"], "como sombrero de nipa")
        self.assertEqual(nipa["hanzi_anchor"], "笠")
        self.assertEqual(nipa["translation_tier"], "hanzi_parallel_unverified")
        self.assertIn("水椰叶/尼帕棕榈叶", nipa["lexical_hints_unreviewed"])
        self.assertIn("水椰叶", nipa["candidate_translation"])

    def test_representative_books_integrity(self) -> None:
        mx = self._load_book_records("17_BNE_MSS6040")
        sample = mx["17_BNE_MSS6040:p0010:es_line:2"]
        self.assertEqual(sample["raw_western"], "Guarde nos Dios al Rey nrõ S.ʳ y a V. A.")
        self.assertIn("n[uest]ro", sample["expanded_western"])
        self.assertIn("S[eño]r", sample["expanded_western"])
        self.assertIn("天主", sample["zh_gloss_plain"])
        self.assertEqual(sample["translation_tier"], "lexical_hint_only")

        varo = self._load_book_records("B10_Varo_1703")
        shelf = varo["B10_Varo_1703:p0011:es_line:1"]
        self.assertEqual(shelf["translation_tier"], "structural_only")
        self.assertIn("中文写本", shelf["zh_gloss_plain"])

        bayer_v1 = self._load_book_records("B08_Bayer_1730_v1")
        rec_v1 = bayer_v1["B08_Bayer_1730_v1:p0010:la_line:1"]
        self.assertEqual(rec_v1["raw_western"], "faſtidium et ſatietatem pariam.")
        self.assertEqual(rec_v1["expanded_western"], "fastidium et satietatem pariam.")
        self.assertIn("厌倦", rec_v1["zh_gloss_plain"])
        self.assertEqual(rec_v1["translation_tier"], "lexical_hint_only")

        bayer_v2 = self._load_book_records("B08_Bayer_1730_v2")
        vol_line = bayer_v2["B08_Bayer_1730_v2:p0011:la_line:1"]
        self.assertEqual(vol_line["translation_tier"], "structural_only")
        self.assertIn("第II卷", vol_line["zh_gloss_plain"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
