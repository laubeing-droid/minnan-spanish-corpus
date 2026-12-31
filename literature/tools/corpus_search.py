#!/usr/bin/env python3
"""Full-corpus read-only indexer and v2 search CLI (1592-1838).

Indexes all sealed, git-committed, L12-safe diplomatic JSON/JSONL corpus files
without modifying any raw diplomatic source or reading any gitignored/copyright
material (such as UST.md, m4_assembled/, _external_refs/, or page images).

Supports:
  - `--build`: scans all sealed diplomatic files (read-only), optionally joins
    Wave 8 overlay patches (`docs/qa_cross_audit/wave8_overlay_patches.jsonl`),
    canonical section taxonomy (`docs/qa_cross_audit/section_type_taxonomy.json`),
    and DHS v2 M4 resolution/adjudication metadata + APPROVED_LOCKED tone decoding,
    and writes compact LF-only `corpus_index/corpus_manifest.json` (v2.0.0) and
    `corpus_index/CORPUS_INDEX_README.md`.
  - `--db <path>` / `--build-cache`: optional local SQLite3 FTS5 acceleration
    database (kept out of git so the repository stays lean).
  - Multi-way query CLI:
      * `--hanzi` (Trad/Simp/Historical Variant equivalence on by default; `--exact` opt-out)
      * `--rom` (diacritic- & case-insensitive romanization search)
      * `--tailo` (fuzzy modern Tâi-lô/POJ <-> 17th-c. Spanish-Hokkien & Dyer expansion)
      * `--gloss` (Spanish/Latin/English gloss search)
      * `--with-gloss` (lazy join of `derived_layers/spanish_latin_zh_glosses/*.jsonl` on `record_id`)
      * `--source`, `--section`, `--year-range`, `--limit`, `--json`, `--overlay`
  - Publication exports:
      * `--export-xlsx <path>` (styled openpyxl workbook)
      * `--export-bibtex <path>` (BibTeX matching `exports/cldf/sources.bib` shelfmarks)
      * `--export-chicago <path>` (Chicago-style footnotes with source_id, shelfmark, folio/page)
"""

from __future__ import annotations

import argparse
import glob
import hashlib
import json
import os
import re
import sqlite3
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, Iterator, List, Optional, Sequence, Set, Tuple

_TOOLS_DIR = Path(__file__).resolve().parent
if str(_TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(_TOOLS_DIR))

import hanzi_variants as hv  # noqa: E402


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MANIFEST_PATH = REPO_ROOT / "corpus_index" / "corpus_manifest.json"
DEFAULT_README_PATH = REPO_ROOT / "corpus_index" / "CORPUS_INDEX_README.md"
DEFAULT_OVERLAY_PATH = REPO_ROOT / "docs" / "qa_cross_audit" / "wave8_overlay_patches.jsonl"
DEFAULT_TAXONOMY_PATH = REPO_ROOT / "docs" / "qa_cross_audit" / "section_type_taxonomy.json"
DEFAULT_GLOSS_DIR = REPO_ROOT / "derived_layers" / "spanish_latin_zh_glosses"
DEFAULT_GLOSS_MANIFEST_PATH = DEFAULT_GLOSS_DIR / "GLOSS_LAYER_MANIFEST.json"
DEFAULT_DHS_M4_DIR = (
    REPO_ROOT / "literature" / "workspace_m2_dhs834" / "v2_corpus" / "m4_resolutions"
)
DEFAULT_DHS_ADJ_PATH = (
    REPO_ROOT
    / "literature"
    / "workspace_m2_dhs834"
    / "v2_corpus"
    / "adjudications"
    / "DHS_ADJ_43_SPECIALIST_RULINGS_20261223.json"
)
DEFAULT_CACHE_DB_PATH = REPO_ROOT / "corpus_index" / ".cache" / "corpus_fts5.db"

CANONICAL_SECTIONS: Tuple[str, ...] = (
    "FRONT_MATTER",
    "BODY_LEXICON",
    "BODY_GRAMMAR",
    "BODY_DOCTRINE_PROSE",
    "BODY_LITERARY_BILINGUAL",
    "BODY_COMMERCIAL_FOLKLIFE",
    "INDEX_APPENDIX",
    "BLANK_COVER_NONTEXT",
)

DHS_BOOK_ID = "01_DHS_Hispanico_Sinicum"
DHS_TONE_MAPPING_LOCK = "APPROVED_LOCKED_20261223"
DHS_SPORADIC_MANDARIN_POST421_PAGES = frozenset({459, 572, 591, 621})
DHS_STOP_CODA_RE = re.compile(r"[pbtrkgc]$")
DHS_TONE_CODE_RE = re.compile(r"T06/T07|T0[0-7]|T99")
DHS_BRACKET_TAG_RE = re.compile(r"\[[^\]]*\]|〔[^〕]*〕")
DHS_SYLLABLE_TOKEN_RE = re.compile(r"[a-z]+")

# APPROVED_LOCKED DHS Hokkien M-column 7-tone mapping (docs/TONE_MARKS.md +
# docs/rsi_records/DHS_TONE_MAPPING_AUDIT_SIGN_OFF_20261223.md).
# Guardrail #4: NEVER apply to non-DHS books or to Mandarin R-column.
DHS_HOKKIEN_M_TONE_TABLE: Dict[str, Dict[str, Any]] = {
    "T01": {"glyph": "／", "tone_category": "阴平", "tailo_tone": 1, "dhs_tone_num": 1, "label": "阴平(TL1)"},
    "T02": {"glyph": "＼", "tone_category": "上声", "tailo_tone": 2, "dhs_tone_num": 3, "label": "上声(TL2)"},
    "T03": {"glyph": "∧", "tone_category": "阴去", "tailo_tone": 3, "dhs_tone_num": 5, "label": "阴去(TL3)"},
    "T04": {"glyph": "∨", "tone_category": "阳去", "tailo_tone": 7, "dhs_tone_num": 6, "label": "阳去(TL7)"},
    "T05": {"glyph": "―", "tone_category": "阳平", "tailo_tone": 5, "dhs_tone_num": 2, "label": "阳平(TL5)"},
    "T06": {"glyph": "人/λ", "tone_category": "阴入", "tailo_tone": 4, "dhs_tone_num": 7, "label": "阴入(TL4)"},
    "T07": {"glyph": "×", "tone_category": "阳入", "tailo_tone": 8, "dhs_tone_num": 8, "label": "阳入(TL8)"},
    "T06/T07": {"glyph": "×", "tone_category": "入声", "tailo_tone": None, "dhs_tone_num": None, "label": "入声(T06/T07)"},
    "T00": {"glyph": "", "tone_category": "无标号", "tailo_tone": None, "dhs_tone_num": None, "label": "无标号(T00)"},
    "T99": {"glyph": "¿", "tone_category": "污损难辨", "tailo_tone": None, "dhs_tone_num": None, "label": "污损难辨(T99)"},
}

# APPROVED_LOCKED DHS Mandarin R-column 4-mark / 5-tone mapping (Guardrail #2 & #3).
DHS_MANDARIN_R_TONE_TABLE: Dict[str, Dict[str, Any]] = {
    "T04": {"glyph": "∨", "tone_category": "官话阴平", "label": "官话阴平"},
    "T03": {"glyph": "∧", "tone_category": "官话阳平", "label": "官话阳平"},
    "T02": {"glyph": "＼", "tone_category": "官话上声", "label": "官话上声"},
    "T05": {"glyph": "―", "tone_category": "官话去入", "label": "官话去入"},
    "T00": {"glyph": "", "tone_category": "无标号", "label": "无标号(T00)"},
    "T99": {"glyph": "¿", "tone_category": "污损难辨", "label": "污损难辨(T99)"},
}

_M4_STATUS_PRIORITY: Dict[str, int] = {
    "ADJUDICATED_MANUSCRIPT_WINS": 10,
    "ADJUDICATED_TEACHER_WINS": 11,
    "ADJUDICATED_ORTHOGRAPHIC_VARIANT_EQUIVALENT": 12,
    "COLUMN_SHIFT_RESTORED": 20,
    "ROW_SPLIT": 21,
    "ROW_MERGED": 22,
    "INK_CORRECTED": 30,
    "TONE_RESOLVED": 35,
    "CONFIRMED_SPORADIC_POST421_MANDARIN": 40,
    "V1_ONLY_CONFIRMED": 45,
    "V1_CONFIRMED": 46,
    "ALIGNED": 47,
    "CUTOFF_BLANK": 50,
    "BLANK_CONFIRMED": 51,
    "CONFIRMED_NO_MANDARIN_BLANK_R": 60,
    "CONFIRMED_NO_MANDARIN_HOKKIEN_OVERFLOW": 61,
    "CONFIRMED_NO_MANDARIN_MARGIN_SUBCOL": 62,
    "CONFIRMED_NO_MANDARIN_NON_CHINESE_GLOSS": 63,
    "CONFIRMED_NO_MANDARIN_SPANISH_OVERFLOW": 64,
    "HOKKIEN_ALT_READING_OVERFLOW": 70,
    "SPANISH_GLOSS_OVERFLOW": 71,
    "DAMAGE_OR_EMPTY_MARKER": 72,
    "HANZI_OR_PUNCT_NOISE": 73,
    "NEEDS_VISUAL_SPOTCHECK": 74,
    "UNCLEAR": 80,
}

CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\U00020000-\U0002ebef]")
WHITESPACE_RE = re.compile(r"\s+")


@dataclass(frozen=True)
class BookSpec:
    book_id: str
    title: str
    year: int
    year_display: str
    language_scope: str
    glob_patterns: Tuple[str, ...]
    aliases: Tuple[str, ...] = ()
    format_kind: str = "jsonl"  # "dhs_json" or "jsonl"


CORPUS_REGISTRY: Tuple[BookSpec, ...] = (
    BookSpec(
        book_id="01_DHS_Hispanico_Sinicum",
        title="《西班牙—华语辞典》 Dictionario Hispánico Sinicum (UST Manila)",
        year=1626,
        year_display="c. 1626-1642",
        language_scope="Spanish-Hokkien-Mandarin",
        glob_patterns=("literature/workspace_m2_dhs834/blind_read_p*.json",),
        aliases=("DHS", "01_DHS", "AUST_Tomo215"),
        format_kind="dhs_json",
    ),
    BookSpec(
        book_id="02_UB_Ms1027",
        title="《漳州话语法》 Arte de la Lengua Chio Chiu (UB Ms. 1027)",
        year=1620,
        year_display="c. 1620",
        language_scope="Spanish-Hokkien",
        glob_patterns=("literature/workspace_p2_ub1027/diplomatic_*.jsonl",),
        aliases=("UB_Ms1027", "Arte_Chio_Chiu"),
    ),
    BookSpec(
        book_id="22_AUST_Tomo211",
        title="《漳州话天主教教理问答 / 生理人语法》残页 (AUST Folletos Tomo 211)",
        year=1716,
        year_display="c. 1716-1720",
        language_scope="Spanish-Hokkien",
        glob_patterns=("literature/workspace_p2_aust211/diplomatic_*.jsonl",),
        aliases=("AUST_Tomo211", "22_AUST_Tomo211_fragments"),
    ),
    BookSpec(
        book_id="20_Angelica_Ms60",
        title="《华语—西班牙语辞典》罗马本 Dictionarium Sino-Hispanicum (Angelica Ms. 60)",
        year=1604,
        year_display="1604",
        language_scope="Hokkien-Spanish",
        glob_patterns=("literature/workspace_p2_angelica60/diplomatic_*.jsonl",),
        aliases=("Angelica_Ms60", "20_Angelica_Ms60_DSH"),
    ),
    BookSpec(
        book_id="19_BnF_Chinois9276",
        title="《华语—西班牙语辞典》巴黎平行本 Dictionarium Sino-Hispanicum (BnF Chinois 9276)",
        year=1604,
        year_display="1604",
        language_scope="Hokkien-Spanish",
        glob_patterns=("literature/workspace_p2_bnf9276/diplomatic_*.jsonl",),
        aliases=("BnF_Chinois9276", "19_BnF_Chinois9276_Paris"),
    ),
    BookSpec(
        book_id="HAB_14vols",
        title="《奥古斯特公爵图书馆菲律宾唐人手稿》14册 (HAB Cod. Guelf. 91.2 Extrav. 01-14)",
        year=1600,
        year_display="c. 1600-1620s",
        language_scope="Hokkien-Chinese-Spanish",
        glob_patterns=("literature/workspace_p2_hab/diplomatic_*.jsonl",),
        aliases=("HAB", "90_HAB_group", "HAB_91.2_Extrav"),
    ),
    BookSpec(
        book_id="18_BNE_R33396",
        title="《无极天主正教真传实录》 Bian zhengjiao zhenchuan shilu (Juan Cobo, BNE R/33396)",
        year=1593,
        year_display="1593",
        language_scope="Chinese-Hokkien",
        glob_patterns=("literature/workspace_p2_cobo_shilu/diplomatic_18_BNE_R33396.jsonl",),
        aliases=("18_BNE_R33396_Shilu", "Shilu", "Cobo_Shilu"),
    ),
    BookSpec(
        book_id="17_BNE_MSS6040",
        title="《明心宝鉴》汉西对译 Beng Sim Po Cam (Juan Cobo, BNE MSS/6040)",
        year=1592,
        year_display="c. 1592",
        language_scope="Chinese-Spanish",
        glob_patterns=("literature/workspace_p2_cobo_mingxin/diplomatic_17_BNE_MSS6040.jsonl",),
        aliases=("17_BNE_MSS6040_Mingxin", "Mingxin", "Cobo_Mingxin"),
    ),
    BookSpec(
        book_id="21_ONB_Sin282A_131DA152",
        title="《新刊僚氏正教便览》 Memorial de la vida christiana en lengua china (Domingo de Nieva, ONB Sin 282-A)",
        year=1606,
        year_display="1606",
        language_scope="Chinese-Hokkien-Spanish",
        glob_patterns=("literature/workspace_p2_onb_bianlan/diplomatic_21_ONB_Sin282A_131DA152.jsonl",),
        aliases=("21_ONB_Sin282A", "ONB_Sin282A", "Bianlan"),
    ),
    BookSpec(
        book_id="B02_ONB_101F7281",
        title="《新刊格物穷理便览》 Símbolo de la fe en lengua y letra china (Tomás Mayor, ONB 101.F.7281)",
        year=1607,
        year_display="1607",
        language_scope="Chinese-Hokkien-Spanish",
        glob_patterns=("literature/workspace_ext_b02_gewu/diplomatic_B02_ONB_101F7281_677p.jsonl",),
        aliases=("B02", "Gewu"),
    ),
    BookSpec(
        book_id="B03_BAV_RiservaV73_1593",
        title="1593 汉文《基督教教義》(Doctrina Christiana en letra y lengua China, BAV Riserva.V.73)",
        year=1593,
        year_display="1593",
        language_scope="Chinese-Hokkien-Spanish",
        glob_patterns=("literature/workspace_ext_b03_doctrina1593/B03_Doctrina_1593_full.jsonl",),
        aliases=("B03", "Doctrina_1593", "BAV_RiservaV73"),
    ),
    BookSpec(
        book_id="B05_AUST_Tomo214Bis",
        title="Vocabulario Español-Chino del dialecto de Emuy con letras romanas (AUST Tomo 214 Bis)",
        year=1650,
        year_display="17th-19th c.",
        language_scope="Spanish-Hokkien",
        glob_patterns=("literature/workspace_ext_b05_aust214bis/diplomatic_B05_AUST_Tomo214Bis_10p.jsonl",),
        aliases=("B05", "AUST_Tomo214Bis"),
    ),
    BookSpec(
        book_id="B06_AUST_Tomo216",
        title="Vocabulario de la Lengua Española y China (AUST Libros Tomo 216, 20p sample; cf. Döhla 2025 VLEC Libros 216 [214 bis])",
        year=1650,
        year_display="17th-19th c.",
        language_scope="Spanish-Hokkien",
        glob_patterns=("literature/workspace_ext_b06_aust216/diplomatic_B06_AUST_Tomo216_20p.jsonl",),
        aliases=("B06", "AUST_Tomo216"),
    ),
    BookSpec(
        book_id="B08_Bayer_1730_v1",
        title="Museum Sinicum, Vol. 1 (T. S. Bayer, St. Petersburg)",
        year=1730,
        year_display="1730",
        language_scope="Latin-Chinese-Hokkien",
        glob_patterns=("literature/workspace_ext_b08_bayer1730/diplomatic_B08_Bayer_1730_v1_402p.jsonl",),
        aliases=("B08_v1", "Bayer_v1"),
    ),
    BookSpec(
        book_id="B08_Bayer_1730_v2",
        title="Museum Sinicum, Vol. 2 (T. S. Bayer, St. Petersburg)",
        year=1730,
        year_display="1730",
        language_scope="Latin-Chinese-Hokkien",
        glob_patterns=("literature/workspace_ext_b08_bayer1730/diplomatic_B08_Bayer_1730_v2_410p.jsonl",),
        aliases=("B08_v2", "Bayer_v2"),
    ),
    BookSpec(
        book_id="B09_Diaz_1643_Leiden",
        title="Vocabulario de letra China con la explicacion Castellana (Francisco Díaz, Leiden Ms.)",
        year=1643,
        year_display="1643",
        language_scope="Mandarin-Spanish",
        glob_patterns=("literature/workspace_ext_b09_diaz_leiden/diplomatic_B09_Diaz_1643_Leiden_251p.jsonl",),
        aliases=("B09_Leiden", "Diaz_Leiden"),
    ),
    BookSpec(
        book_id="B09_Diaz_1643_SBB",
        title="Vocabulario de letra China con la explicacion Castellana (Francisco Díaz, SBB Berlin Ms.)",
        year=1643,
        year_display="1643",
        language_scope="Mandarin-Spanish-Latin",
        glob_patterns=("literature/workspace_ext_b09_diaz_sbb/diplomatic_B09_Diaz_1643_SBB_612p.jsonl",),
        aliases=("B09_SBB", "Diaz_SBB"),
    ),
    BookSpec(
        book_id="B10_Varo_1703",
        title="Arte de la lengua Mandarina (Francisco Varo, Canton)",
        year=1703,
        year_display="1703",
        language_scope="Spanish-Mandarin",
        glob_patterns=("literature/workspace_ext_b10_varo1703/diplomatic_B10_Varo_1703_147p.jsonl",),
        aliases=("B10", "Varo_1703"),
    ),
    BookSpec(
        book_id="B12_Dyer_1838",
        title="A Vocabulary of the Hok-këèn Dialect & Treatise on the Hok-këèn Tones (Samuel Dyer, Malacca)",
        year=1838,
        year_display="1838",
        language_scope="English-Hokkien",
        glob_patterns=("literature/workspace_ext_b12_dyer1838/diplomatic_B12_Dyer_1838_81p.jsonl",),
        aliases=("B12", "Dyer_1838"),
    ),
)


def normalize_latin(text: str) -> str:
    """Fold diacritics and case for romanization and Western-language glosses."""
    if not text:
        return ""
    decomposed = unicodedata.normalize("NFD", text)
    stripped = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    return WHITESPACE_RE.sub(" ", stripped).strip().lower()


def normalize_hanzi(text: str) -> str:
    """Compact CJK text by removing spaces for resilient Hanzi substring lookup."""
    if not text:
        return ""
    return WHITESPACE_RE.sub("", text)


def canonicalize_hanzi_text(text: str) -> str:
    """Fold Traditional/Simplified/Historical Hanzi variants into canonical form."""
    if not text:
        return ""
    return hv.canonicalize_hanzi(text)


# ---------------------------------------------------------------------------
# Fuzzy Tâi-lô / POJ <-> 17th-c. Spanish-Hokkien & Dyer Query Normalization
# ---------------------------------------------------------------------------

TAILO_INITIALS: Tuple[str, ...] = (
    "tsh",
    "chh",
    "ts",
    "ch",
    "kh",
    "ph",
    "th",
    "ng",
    "k",
    "p",
    "t",
    "b",
    "g",
    "h",
    "j",
    "l",
    "m",
    "n",
    "s",
)

TAILO_CODAS: Tuple[str, ...] = ("ng", "m", "n", "p", "t", "k", "h")

TAILO_SYLLABLE_SPLIT_RE = re.compile(r"[\s\-]+")
TAILO_TRAILING_TONE_RE = re.compile(r"[1-9]+$")


def _normalize_for_tailo_match(text: str) -> str:
    """Fold diacritics, ligatures, and case for 17th-c. Hokkien romanization matching."""
    if not text:
        return ""
    s = (
        text.replace("\u0153", "oe")
        .replace("\u0152", "oe")
        .replace("\u00e6", "ae")
        .replace("\u00c6", "ae")
        .replace("\u207f", "")
    )
    return normalize_latin(s)


def normalize_tailo_syllable(raw_syl: str) -> Tuple[str, bool]:
    """Normalize a modern Tâi-lô / POJ syllable to (ascii_base, is_nasal)."""
    s = raw_syl.strip().lower()
    if not s:
        return "", False
    # Detect POJ superscript n or combining tilde before stripping diacritics
    nfd = unicodedata.normalize("NFD", s)
    is_nasal = "\u207f" in nfd or "\u0303" in nfd
    # POJ open-o (o + U+0358) -> oo
    nfd = nfd.replace("o\u0358", "oo")
    # Strip combining marks and superscript n
    base = "".join(
        ch for ch in nfd if unicodedata.category(ch) != "Mn" and ch != "\u207f"
    )
    # Strip optional trailing numeric tone (e.g., lang5, tsui2, thinn1)
    base = TAILO_TRAILING_TONE_RE.sub("", base)
    # Keep only ASCII letters
    base = re.sub(r"[^a-z]", "", base)
    # Detect Tâi-lô -nn nasalization suffix (e.g., thinn, tinn, suann, kuann)
    if len(base) >= 3 and base.endswith("nn"):
        is_nasal = True
        base = base[:-2]
    return base, is_nasal


def _split_tailo_parts(base: str) -> Tuple[str, str, str]:
    """Split a cleaned Tâi-lô/POJ syllable into (initial, nucleus, coda)."""
    if not base:
        return "", "", ""
    # Syllabic nasals (m, ng, hm, hng)
    if base in ("m", "ng"):
        return "", base, ""
    if base in ("hm", "hng"):
        return "h", base[1:], ""

    init = ""
    rest = base
    for cand in TAILO_INITIALS:
        if rest.startswith(cand) and len(rest) > len(cand):
            # Guard: do not strip 'n' from 'ng' or 'm'/'ng' if no vowel remains
            rem = rest[len(cand) :]
            if any(v in rem for v in "aeiouy") or rem in ("ng", "m"):
                init = cand
                rest = rem
                break

    coda = ""
    nuc = rest
    for cand in TAILO_CODAS:
        if nuc.endswith(cand) and len(nuc) > len(cand):
            rem = nuc[: -len(cand)]
            if any(v in rem for v in "aeiouy"):
                coda = cand
                nuc = rem
                break

    return init, nuc, coda


def expand_tailo_syllable(raw_syl: str) -> Dict[str, Any]:
    """Expand a modern Tâi-lô/POJ syllable into 17th-c. Spanish/Dyer candidates."""
    base, is_nasal = normalize_tailo_syllable(raw_syl)
    if not base:
        return {"base": "", "is_nasal": False, "primary": [], "candidates": []}

    init, nuc, coda = _split_tailo_parts(base)
    first_v = nuc[0] if nuc else ""

    # 1. Initial consonant expansions (primary first, extended second)
    init_primary: List[str]
    init_ext: List[str] = []

    if init in ("tsh", "chh"):
        init_primary = ["ch", "tsh", "ts", "c"]
        init_ext = ["tz", "ttz", "z"]
    elif init in ("ts", "ch"):
        init_primary = ["ch", "ts", "c"]
        init_ext = ["tz", "z"]
    elif init == "kh":
        if first_v in ("e", "i", "y"):
            init_primary = ["qu", "kh", "k", "qh"]
            init_ext = ["q", "c"]
        else:
            init_primary = ["c", "kh", "k", "qu"]
            init_ext = ["qh", "q", "ch"]
    elif init == "k":
        if first_v in ("e", "i", "y"):
            init_primary = ["qu", "k", "q"]
            init_ext = ["c", "kh"]
        else:
            init_primary = ["c", "k", "qu"]
            init_ext = ["q", "g"]
    elif init == "ph":
        init_primary = ["ph", "p"]
        init_ext = ["b"]
    elif init == "th":
        init_primary = ["th", "t"]
        init_ext = ["d"]
    elif init == "p":
        init_primary = ["p", "ph"]
        init_ext = ["b"]
    elif init == "t":
        init_primary = ["t", "th"]
        init_ext = ["d"]
    elif init == "b":
        init_primary = ["b", "v"]
        init_ext = ["u", "m"]
    elif init == "g":
        if first_v in ("e", "i", "y"):
            init_primary = ["gu", "g", "ng"]
            init_ext = ["q"]
        else:
            init_primary = ["g", "gu", "ng"]
            init_ext = ["go"]
    elif init == "ng":
        init_primary = ["ng", "g", "gu"]
        init_ext = ["n"]
    elif init == "j":
        init_primary = ["j", "x", "g", "z"]
        init_ext = ["y", "l"]
    elif init == "l":
        init_primary = ["l", "d"]
        init_ext = ["r", "n"]
    elif init == "s":
        init_primary = ["s", "x", "c"]
        init_ext = ["ss"]
    elif init == "h":
        init_primary = ["h", "x"]
        init_ext = ["f"]
    elif init == "m":
        init_primary = ["m", "b"]
        init_ext = []
    elif init == "n":
        init_primary = ["n", "l"]
        init_ext = []
    else:
        init_primary = [""]
        if first_v == "i":
            init_ext = ["y"]
        elif first_v == "u":
            init_ext = ["v", "w"]

    # 2. Nucleus / medial expansions
    nuc_map: Dict[str, Tuple[List[str], List[str]]] = {
        "ua": (["ua", "oa"], ["va", "wa"]),
        "oa": (["oa", "ua"], ["va", "wa"]),
        "ue": (["ue", "oe"], ["ve", "we"]),
        "oe": (["oe", "ue"], ["ve", "we"]),
        "ui": (["ui", "uy"], ["oi", "oy"]),
        "iu": (["iu", "iw"], ["eu", "io"]),
        "ia": (["ia", "ya"], ["ea"]),
        "io": (["io", "yo"], ["eo"]),
        "iau": (["iau", "iao"], ["yau", "yao"]),
        "ai": (["ai", "ay"], []),
        "au": (["au", "ao"], ["aw"]),
        "oo": (["o", "oo"], ["ou", "u"]),
        "o": (["o", "oo"], ["oe", "ou", "u"]),
        "e": (["e", "ee"], ["ae", "ei", "ie"]),
        "i": (["i", "y"], ["ii", "ee", "ie"]),
        "u": (["u", "v"], ["uu", "o"]),
        "a": (["a"], ["aa"]),
        "ng": (["ng", "ung", "eng"], ["m", "im"]),
        "m": (["m", "um"], ["em", "im"]),
    }
    if nuc in nuc_map:
        nuc_primary, nuc_ext = nuc_map[nuc]
    else:
        # Handle POJ/Tâi-lô medial variants dynamically (e.g., uai/oai, ian/ien, ik/ek)
        nuc_primary = [nuc]
        nuc_ext = []
        if nuc.startswith("ua"):
            nuc_primary.append("oa" + nuc[2:])
        elif nuc.startswith("oa"):
            nuc_primary.append("ua" + nuc[2:])
        if nuc.endswith("i") and len(nuc) >= 2:
            nuc_ext.append(nuc[:-1] + "y")

    # POJ <-> Tâi-lô i/e interchange before velar codas (-k/-ng)
    if coda in ("k", "ng") and nuc == "i":
        nuc_primary = ["i", "e"]
        nuc_ext = ["ie", "y"]
    elif coda in ("k", "ng") and nuc == "e":
        nuc_primary = ["e", "i"]
        nuc_ext = ["ee", "ie"]

    # 3. Coda & nasalization expansions
    if is_nasal:
        if coda:
            coda_primary = [coda, "", "n", "m"]
            coda_ext = ["nn", "ng"]
        else:
            coda_primary = ["", "n", "m", "nn"]
            coda_ext = ["ng"]
    elif coda == "ng":
        coda_primary = ["ng", "m", "n"]
        coda_ext = []
    elif coda == "n":
        coda_primary = ["n", "m"]
        coda_ext = []
    elif coda == "m":
        coda_primary = ["m", "n"]
        coda_ext = ["ng"]
    elif coda == "t":
        coda_primary = ["t", "r", "d"]
        coda_ext = ["c", "g"]
    elif coda == "k":
        coda_primary = ["c", "g", "k"]
        coda_ext = ["ch", "q"]
    elif coda == "p":
        coda_primary = ["p", "b"]
        coda_ext = []
    elif coda == "h":
        coda_primary = ["", "h"]
        coda_ext = ["c", "g", "t"]
    else:
        coda_primary = [""]
        coda_ext = []

    def _combine(inits: Sequence[str], nucs: Sequence[str], codas: Sequence[str]) -> List[str]:
        out: List[str] = []
        seen: Set[str] = set()
        for ii in inits:
            for nn in nucs:
                # Avoid impossible double-u after qu-/gu- or double-o after go-
                if ii in ("qu", "gu") and nn.startswith("u"):
                    stem = ii + nn[1:] if len(nn) > 1 else ii
                elif ii == "go" and nn.startswith("o"):
                    stem = ii + nn[1:] if len(nn) > 1 else ii
                elif ii == "y" and nn.startswith("i"):
                    stem = "y" + nn[1:] if len(nn) > 1 else "y"
                else:
                    stem = ii + nn
                for cc in codas:
                    cand = stem + cc
                    if cand and cand not in seen:
                        seen.add(cand)
                        out.append(cand)
        return out

    primary = _combine(init_primary, nuc_primary, coda_primary)
    if base not in primary:
        primary.insert(0, base)
    if is_nasal and (base + "nn") not in primary:
        primary.append(base + "nn")

    all_cands = list(primary)
    seen_all = set(all_cands)
    for cand in _combine(
        init_primary + init_ext, nuc_primary + nuc_ext, coda_primary + coda_ext
    ):
        if cand not in seen_all:
            seen_all.add(cand)
            all_cands.append(cand)

    return {
        "base": base,
        "is_nasal": is_nasal,
        "primary": primary,
        "candidates": all_cands,
    }


def compile_tailo_query(query: str) -> Optional[Dict[str, Any]]:
    """Compile a modern Tâi-lô / POJ query into expanded 17th-c. matching regexes."""
    if not query or not query.strip():
        return None
    raw_tokens = [tok for tok in TAILO_SYLLABLE_SPLIT_RE.split(query.strip()) if tok]
    syllables: List[Dict[str, Any]] = []
    for tok in raw_tokens:
        exp = expand_tailo_syllable(tok)
        if exp["base"]:
            syllables.append(exp)
    if not syllables:
        return None

    def _seq_regex(cand_lists: Sequence[Sequence[str]], allow_fused: bool = False) -> re.Pattern[str]:
        parts = [
            "(?:" + "|".join(re.escape(c) for c in sorted(cl, key=len, reverse=True)) + ")"
            for cl in cand_lists
        ]
        sep = r"[^a-z]*" if allow_fused else r"[^a-z]+"
        joined = sep.join(parts)
        return re.compile(rf"(?<![a-z]){joined}(?![a-z])")

    exact_lists = [[s["base"]] + ([s["base"] + "nn"] if s["is_nasal"] else []) for s in syllables]
    primary_lists = [s["primary"] for s in syllables]
    all_lists = [s["candidates"] for s in syllables]

    return {
        "raw_query": query.strip(),
        "bases": [s["base"] for s in syllables],
        "candidates_per_syllable": all_lists,
        "primary_per_syllable": primary_lists,
        "exact_re": _seq_regex(exact_lists, allow_fused=False),
        "primary_re": _seq_regex(primary_lists, allow_fused=False),
        "all_re": _seq_regex(all_lists, allow_fused=len(syllables) > 1),
    }


# ---------------------------------------------------------------------------
# Authoritative Bibliographic & Shelfmark Metadata (matching exports/cldf/sources.bib)
# ---------------------------------------------------------------------------

BOOK_BIBLIO_META: Dict[str, Dict[str, Any]] = {
    "01_DHS_Hispanico_Sinicum": {
        "bib_key": "dhs1626",
        "entry_type": "misc",
        "bib_author": "{Dominican Missionaries in Manila}",
        "bib_title": "{Dictionario Hisp\\'anico Sinicum}",
        "bib_year": "1626--1642",
        "bib_address": "Manila",
        "bib_howpublished": "Archivo de la Universidad de Santo Tom\\'as (AUST), Manila; Shelfmark: Libros, Tomo 215",
        "bib_note": "Archival manuscript at AUST Manila, Libros Tomo 215; diplomatic blind-read transcription (1,103 sealed pages). Shelfmark: Libros, Tomo 215.",
        "chicago_author": "Dominican Missionaries in Manila",
        "chicago_title": "Dictionario Hispánico Sinicum",
        "chicago_year": "c. 1626–1642",
        "chicago_place": "Manila",
        "institution": "Archivo de la Universidad de Santo Tomás (AUST), Manila",
        "shelfmark": "Libros, Tomo 215",
        "is_print": False,
    },
    "02_UB_Ms1027": {
        "bib_key": "ub1027",
        "entry_type": "misc",
        "bib_author": "Man{\\c c}ano, Melchor de and {Dominican Missionaries in Manila}",
        "bib_title": "{Arte de la Lengua Chio Chiu}",
        "bib_year": "1620",
        "bib_address": "Manila",
        "bib_howpublished": "CRAI Biblioteca de Fons Antic, Universitat de Barcelona; Shelfmark: Ms. 1027",
        "bib_note": "CRAI Universitat de Barcelona Ms. 1027; earliest surviving systematic grammar of Zhangzhou Hokkien (122 pages). Shelfmark: Ms. 1027.",
        "chicago_author": "Melchor de Mançano and Dominican Missionaries in Manila",
        "chicago_title": "Arte de la Lengua Chio Chiu",
        "chicago_year": "c. 1620",
        "chicago_place": "Manila",
        "institution": "CRAI Biblioteca de Fons Antic, Universitat de Barcelona",
        "shelfmark": "Ms. 1027",
        "is_print": False,
    },
    "22_AUST_Tomo211": {
        "bib_key": "aust211",
        "entry_type": "misc",
        "bib_author": "{Dominican Missionaries in Manila}",
        "bib_title": "{Fragmentos de Doctrina Cristiana en Lengua Chio Chiu y Arte de la Lengua Sangley}",
        "bib_year": "1716--1720",
        "bib_address": "Manila",
        "bib_howpublished": "Archivo de la Universidad de Santo Tom\\'as (AUST), Manila; Shelfmark: Folletos, Tomo 211",
        "bib_note": "AUST Manila Folletos Tomo 211; Hokkien Catholic catechism and Sangley grammatical fragments (10 pages). Shelfmark: Folletos, Tomo 211.",
        "chicago_author": "Dominican Missionaries in Manila",
        "chicago_title": "Fragmentos de Doctrina Cristiana en Lengua Chio Chiu y Arte de la Lengua Sangley",
        "chicago_year": "c. 1716–1720",
        "chicago_place": "Manila",
        "institution": "Archivo de la Universidad de Santo Tomás (AUST), Manila",
        "shelfmark": "Folletos, Tomo 211",
        "is_print": False,
    },
    "20_Angelica_Ms60": {
        "bib_key": "angelica60",
        "entry_type": "misc",
        "bib_author": "Chirino, Pedro and {Manila Sangley Scribes}",
        "bib_title": "{Dictionarium Sino-Hispanicum (Rome Copy)}",
        "bib_year": "1604",
        "bib_address": "Manila",
        "bib_howpublished": "Biblioteca Angelica, Rome; Shelfmark: Mss. Fondo Antico 60",
        "bib_note": "Biblioteca Angelica Rome Ms. 60; parallel witness to BnF Chinois 9276 (169 pages). Shelfmark: Mss. Fondo Antico 60.",
        "chicago_author": "Pedro Chirino and Manila Sangley Scribes",
        "chicago_title": "Dictionarium Sino-Hispanicum (Rome Copy)",
        "chicago_year": "1604",
        "chicago_place": "Manila",
        "institution": "Biblioteca Angelica, Rome",
        "shelfmark": "Mss. Fondo Antico 60",
        "is_print": False,
    },
    "19_BnF_Chinois9276": {
        "bib_key": "bnf9276",
        "entry_type": "misc",
        "bib_author": "{Manila Dominican / Jesuit Workshop}",
        "bib_title": "{Dictionarium Sino-Hispanicum (Paris Copy)}",
        "bib_year": "1604",
        "bib_address": "Manila",
        "bib_howpublished": "Biblioth\\`eque nationale de France, Paris; Shelfmark: Chinois 9276",
        "bib_note": "BnF Paris Chinois 9276; Hanzi-free parallel witness to Biblioteca Angelica Ms. 60 (178 pages). Shelfmark: Chinois 9276.",
        "chicago_author": "Manila Dominican / Jesuit Workshop",
        "chicago_title": "Dictionarium Sino-Hispanicum (Paris Copy)",
        "chicago_year": "1604",
        "chicago_place": "Manila",
        "institution": "Bibliothèque nationale de France, Paris",
        "shelfmark": "Chinois 9276",
        "is_print": False,
    },
    "HAB_14vols": {
        "bib_key": "hab91_2",
        "entry_type": "misc",
        "bib_author": "{Manila Sangley Community Scribes}",
        "bib_title": "{Manila Chinese Manuscripts (14 Volumes)}",
        "bib_year": "1600--1625",
        "bib_address": "Manila",
        "bib_howpublished": "Herzog August Bibliothek (HAB), Wolfenb\\\"uttel; Shelfmark: Cod. Guelf. 91.2 Extrav. 01--14",
        "bib_note": "HAB Wolfenbuettel Cod. Guelf. 91.2 Extrav. vols. 01-14; secular Sangley Chinese manuscripts (461 pages). Shelfmark: Cod. Guelf. 91.2 Extrav. 01--14.",
        "chicago_author": "Manila Sangley Community Scribes",
        "chicago_title": "Manila Chinese Manuscripts (14 Volumes)",
        "chicago_year": "c. 1600–1625",
        "chicago_place": "Manila",
        "institution": "Herzog August Bibliothek (HAB), Wolfenbüttel",
        "shelfmark": "Cod. Guelf. 91.2 Extrav. 01–14",
        "is_print": False,
    },
    "18_BNE_R33396": {
        "bib_key": "cobo1593",
        "entry_type": "book",
        "bib_author": "Cobo, Juan",
        "bib_title": "{Bian zhengjiao zhenchuan shilu (Apolog\\'ia de la verdadera religi\\'on)}",
        "bib_year": "1593",
        "bib_address": "Manila (Pari\\'an)",
        "bib_howpublished": "Biblioteca Nacional de Espa\\~na (BNE), Madrid; Shelfmark: R/33396",
        "bib_note": "BNE Madrid R/33396; earliest surviving Chinese woodblock book printed in the Philippines (164 pages). Shelfmark: R/33396.",
        "chicago_author": "Juan Cobo",
        "chicago_title": "Bian zhengjiao zhenchuan shilu (Apología de la verdadera religión)",
        "chicago_year": "1593",
        "chicago_place": "Manila (Parián)",
        "institution": "Biblioteca Nacional de España (BNE), Madrid",
        "shelfmark": "R/33396",
        "is_print": True,
    },
    "17_BNE_MSS6040": {
        "bib_key": "cobo1592",
        "entry_type": "misc",
        "bib_author": "Cobo, Juan",
        "bib_title": "{Beng Sim Po Cam (Espejo rico del claro coraz\\'on)}",
        "bib_year": "1592",
        "bib_address": "Manila",
        "bib_howpublished": "Biblioteca Nacional de Espa\\~na (BNE), Madrid; Shelfmark: MSS/6040",
        "bib_note": "BNE Madrid MSS/6040; earliest known translation of a Chinese classic into a European language (315 pages). Shelfmark: MSS/6040.",
        "chicago_author": "Juan Cobo",
        "chicago_title": "Beng Sim Po Cam (Espejo rico del claro corazón)",
        "chicago_year": "c. 1592",
        "chicago_place": "Manila",
        "institution": "Biblioteca Nacional de España (BNE), Madrid",
        "shelfmark": "MSS/6040",
        "is_print": False,
    },
    "21_ONB_Sin282A_131DA152": {
        "bib_key": "nieva1606",
        "entry_type": "book",
        "bib_author": "Nieva, Domingo de",
        "bib_title": "{Xinkan Liaoshi Zhengjiao Bianlan (Memorial de la vida christiana en lengua china)}",
        "bib_year": "1606",
        "bib_address": "Binondo, Manila",
        "bib_howpublished": "\\\"Osterreichische Nationalbibliothek (\\\"ONB), Vienna; Shelfmark: Sin 282-A (131DA152)",
        "bib_note": "ONB Vienna Sin 282-A; Chinese adaptation of Luis de Granada's Memorial with Hokkien phonetic transliterations (559 pages). Shelfmark: Sin 282-A (131DA152).",
        "chicago_author": "Domingo de Nieva",
        "chicago_title": "Xinkan Liaoshi Zhengjiao Bianlan (Memorial de la vida christiana en lengua china)",
        "chicago_year": "1606",
        "chicago_place": "Binondo, Manila",
        "institution": "Österreichische Nationalbibliothek (ÖNB), Vienna",
        "shelfmark": "Sin 282-A (131DA152)",
        "is_print": True,
    },
    "B02_ONB_101F7281": {
        "bib_key": "mayor1607",
        "entry_type": "book",
        "bib_author": "Mayor, Tom\\'as",
        "bib_title": "{Xinkan Gewu Qiongli Bianlan (S\\'imbolo de la fe en lengua y letra china)}",
        "bib_year": "1607",
        "bib_address": "Binondo, Manila",
        "bib_howpublished": "\\\"Osterreichische Nationalbibliothek (\\\"ONB), Vienna; Shelfmark: 101.F.7281",
        "bib_note": "ONB Vienna 101.F.7281; third volume of the Manila Pedro de Vera Chinese woodblock trilogy (677 pages). Shelfmark: 101.F.7281.",
        "chicago_author": "Tomás Mayor",
        "chicago_title": "Xinkan Gewu Qiongli Bianlan (Símbolo de la fe en lengua y letra china)",
        "chicago_year": "1607",
        "chicago_place": "Binondo, Manila",
        "institution": "Österreichische Nationalbibliothek (ÖNB), Vienna",
        "shelfmark": "101.F.7281",
        "is_print": True,
    },
    "B03_BAV_RiservaV73_1593": {
        "bib_key": "doctrina1593",
        "entry_type": "book",
        "bib_author": "{Dominican Missionaries in Manila (Keng Yong press)}",
        "bib_title": "{Doctrina Christiana en letra y lengua China (1593 汉文《基督教教義》)}",
        "bib_year": "1593",
        "bib_address": "Manila (Pari\\'an)",
        "bib_howpublished": "Biblioteca Apostolica Vaticana (via 1951 UST Press facsimile); Shelfmark: BAV Riserva.V.73",
        "bib_note": "Biblioteca Apostolica Vaticana Riserva.V.73 (via 1951 UST Press facsimile); earliest surviving Hokkien vernacular Catholic catechism woodblock print (62 pages). Shelfmark: BAV Riserva.V.73.",
        "chicago_author": "Dominican Missionaries in Manila (Keng Yong press)",
        "chicago_title": "Doctrina Christiana en letra y lengua China (1593 汉文《基督教教義》)",
        "chicago_year": "1593",
        "chicago_place": "Manila (Parián)",
        "institution": "Biblioteca Apostolica Vaticana (via 1951 UST Press facsimile)",
        "shelfmark": "BAV Riserva.V.73",
        "is_print": True,
    },
    "B05_AUST_Tomo214Bis": {
        "bib_key": "aust214bis",
        "entry_type": "misc",
        "bib_author": "{Dominican Missionaries in Fujian and Manila}",
        "bib_title": "{Vocabulario Espa\\~nol-Chino del dialecto de Emuy con letras romanas}",
        "bib_year": "1650--1850",
        "bib_address": "Manila / Fujian",
        "bib_howpublished": "Archivo de la Universidad de Santo Tom\\'as (AUST), Manila; Shelfmark: Tomo 214 Bis",
        "bib_note": "AUST Manila Tomo 214 Bis; Spanish-to-Hokkien romanized vocabulary (10 pages). Shelfmark: Tomo 214 Bis.",
        "chicago_author": "Dominican Missionaries in Fujian and Manila",
        "chicago_title": "Vocabulario Español-Chino del dialecto de Emuy con letras romanas",
        "chicago_year": "17th–19th c.",
        "chicago_place": "Manila / Fujian",
        "institution": "Archivo de la Universidad de Santo Tomás (AUST), Manila",
        "shelfmark": "Tomo 214 Bis",
        "is_print": False,
    },
    "B06_AUST_Tomo216": {
        "bib_key": "aust216",
        "entry_type": "misc",
        "bib_author": "{Dominican Missionaries in Fujian and Manila}",
        "bib_title": "{Vocabulario de la Lengua Espa\\~nola y China (AUST Libros Tomo 216, 20p sample; cf. D\\\"ohla 2025 VLEC Libros 216 [214 bis])}",
        "bib_year": "1650--1850",
        "bib_address": "Manila / Fujian",
        "bib_howpublished": "Archivo de la Universidad de Santo Tom\\'as (AUST), Manila; Shelfmark: Libros, Tomo 216",
        "bib_note": "AUST Manila Libros Tomo 216; Spanish-to-Hokkien romanized vocabulary (20p sample; cf. D\\\"ohla 2025 VLEC Libros 216 [214 bis]). Shelfmark: Libros, Tomo 216.",
        "chicago_author": "Dominican Missionaries in Fujian and Manila",
        "chicago_title": "Vocabulario de la Lengua Española y China (AUST Libros Tomo 216, 20p sample; cf. Döhla 2025 VLEC Libros 216 [214 bis])",
        "chicago_year": "17th–19th c.",
        "chicago_place": "Manila / Fujian",
        "institution": "Archivo de la Universidad de Santo Tomás (AUST), Manila",
        "shelfmark": "Libros, Tomo 216",
        "is_print": False,
    },
    "B08_Bayer_1730_v1": {
        "bib_key": "bayer1730v1",
        "entry_type": "book",
        "bib_author": "Bayer, Theophilus Siegfried",
        "bib_title": "{Museum Sinicum, in quo Sinicae linguae et litteraturae ratio explicatur, Vol. 1}",
        "bib_year": "1730",
        "bib_address": "St. Petersburg",
        "bib_howpublished": "Typographia Academiae Imperatoriae, St. Petersburg; Shelfmark: 1730 Print, Vol. 1",
        "bib_note": "St. Petersburg 1730 first edition, Vol. 1; includes Grammatica Sinica and Chincheo Hokkien materials (402 pages). Shelfmark: 1730 Print, Vol. 1.",
        "chicago_author": "Theophilus Siegfried Bayer",
        "chicago_title": "Museum Sinicum, in quo Sinicae linguae et litteraturae ratio explicatur, Vol. 1",
        "chicago_year": "1730",
        "chicago_place": "St. Petersburg",
        "institution": "Typographia Academiae Imperatoriae, St. Petersburg",
        "shelfmark": "1730 Print, Vol. 1",
        "is_print": True,
    },
    "B08_Bayer_1730_v2": {
        "bib_key": "bayer1730v2",
        "entry_type": "book",
        "bib_author": "Bayer, Theophilus Siegfried",
        "bib_title": "{Museum Sinicum, in quo Sinicae linguae et litteraturae ratio explicatur, Vol. 2}",
        "bib_year": "1730",
        "bib_address": "St. Petersburg",
        "bib_howpublished": "Typographia Academiae Imperatoriae, St. Petersburg; Shelfmark: 1730 Print, Vol. 2",
        "bib_note": "St. Petersburg 1730 first edition, Vol. 2; includes Lexicon Sinicum and Diatribae Sinicae (410 pages). Shelfmark: 1730 Print, Vol. 2.",
        "chicago_author": "Theophilus Siegfried Bayer",
        "chicago_title": "Museum Sinicum, in quo Sinicae linguae et litteraturae ratio explicatur, Vol. 2",
        "chicago_year": "1730",
        "chicago_place": "St. Petersburg",
        "institution": "Typographia Academiae Imperatoriae, St. Petersburg",
        "shelfmark": "1730 Print, Vol. 2",
        "is_print": True,
    },
    "B09_Diaz_1643_Leiden": {
        "bib_key": "diaz1643leiden",
        "entry_type": "misc",
        "bib_author": "D\\'iaz, Francisco",
        "bib_title": "{Vocabulario de letra China con la explicacion Castellana (Leiden Manuscript)}",
        "bib_year": "1643",
        "bib_address": "Fujian / Manila",
        "bib_howpublished": "Leiden University Libraries; Shelfmark: Acad. 229",
        "bib_note": "Leiden University Libraries Acad. 229; Late-Ming Guanhua Mandarin-Spanish dictionary (251 pages). Shelfmark: Acad. 229.",
        "chicago_author": "Francisco Díaz",
        "chicago_title": "Vocabulario de letra China con la explicacion Castellana (Leiden Manuscript)",
        "chicago_year": "1643",
        "chicago_place": "Fujian / Manila",
        "institution": "Leiden University Libraries",
        "shelfmark": "Acad. 229",
        "is_print": False,
    },
    "B09_Diaz_1643_SBB": {
        "bib_key": "diaz1643sbb",
        "entry_type": "misc",
        "bib_author": "D\\'iaz, Francisco",
        "bib_title": "{Vocabulario de letra China con la explicacion Castellana (Berlin SBB Manuscript)}",
        "bib_year": "1643",
        "bib_address": "Fujian / Manila",
        "bib_howpublished": "Staatsbibliothek zu Berlin -- Preu{\\ss}ischer Kulturbesitz; Shelfmark: Ms. Sin. 13 (PPN3358707539)",
        "bib_note": "Staatsbibliothek zu Berlin Ms. Sin. 13; parallel witness to Leiden Acad. 229 with Latin annotations (612 pages). Shelfmark: Ms. Sin. 13 (PPN3358707539).",
        "chicago_author": "Francisco Díaz",
        "chicago_title": "Vocabulario de letra China con la explicacion Castellana (Berlin SBB Manuscript)",
        "chicago_year": "1643",
        "chicago_place": "Fujian / Manila",
        "institution": "Staatsbibliothek zu Berlin – Preußischer Kulturbesitz",
        "shelfmark": "Ms. Sin. 13 (PPN3358707539)",
        "is_print": False,
    },
    "B10_Varo_1703": {
        "bib_key": "varo1703",
        "entry_type": "book",
        "bib_author": "Varo, Francisco",
        "bib_title": "{Arte de la lengua Mandarina}",
        "bib_year": "1703",
        "bib_address": "Canton (Guangzhou)",
        "bib_howpublished": "Canton Woodblock Edition (ed. Pedro de la Pi\\~nuela); Shelfmark: Canton 1703 Print",
        "bib_note": "Canton 1703 first printed grammar of Mandarin Chinese in a European language (147 pages). Shelfmark: Canton 1703 Print.",
        "chicago_author": "Francisco Varo",
        "chicago_title": "Arte de la lengua Mandarina",
        "chicago_year": "1703",
        "chicago_place": "Canton (Guangzhou)",
        "institution": "Canton Woodblock Edition (ed. Pedro de la Piñuela)",
        "shelfmark": "Canton 1703 Print",
        "is_print": True,
    },
    "B12_Dyer_1838": {
        "bib_key": "dyer1838",
        "entry_type": "book",
        "bib_author": "Dyer, Samuel",
        "bib_title": "{A Vocabulary of the Hok-k\\\"e\\`en Dialect as Spoken in the County of Tsheang-tshew, to Which Is Prefixed a Treatise on the Hok-k\\\"e\\`en Tones}",
        "bib_year": "1838",
        "bib_address": "Malacca",
        "bib_howpublished": "Anglo-Chinese College Press, Malacca; Shelfmark: Malacca 1838 Print",
        "bib_note": "Anglo-Chinese College Press, Malacca 1838; early 19th-century Zhangzhou Hokkien benchmark (81 pages). Shelfmark: Malacca 1838 Print.",
        "chicago_author": "Samuel Dyer",
        "chicago_title": "A Vocabulary of the Hok-këèn Dialect as Spoken in the County of Tsheang-tshew, to Which Is Prefixed a Treatise on the Hok-këèn Tones",
        "chicago_year": "1838",
        "chicago_place": "Malacca",
        "institution": "Anglo-Chinese College Press, Malacca",
        "shelfmark": "Malacca 1838 Print",
        "is_print": True,
    },
}


def get_biblio_meta(book_id: str, fallback_title: str = "", fallback_year: str = "") -> Dict[str, Any]:
    """Return authoritative bibliographic metadata for a book_id (with safe fallback)."""
    meta = BOOK_BIBLIO_META.get(book_id)
    if meta is not None:
        return meta
    safe_key = re.sub(r"[^a-z0-9_]+", "", book_id.lower()) or "unknown_source"
    title_str = fallback_title or book_id
    year_str = fallback_year or "n.d."
    return {
        "bib_key": safe_key,
        "entry_type": "misc",
        "bib_author": "{Unknown}",
        "bib_title": "{" + title_str + "}",
        "bib_year": year_str,
        "bib_address": "",
        "bib_howpublished": f"Corpus source {book_id}",
        "bib_note": f"Corpus ID: {book_id}.",
        "chicago_author": "Anonymous",
        "chicago_title": title_str,
        "chicago_year": year_str,
        "chicago_place": "",
        "institution": "Corpus Archive",
        "shelfmark": book_id,
        "is_print": False,
    }


def _resolve_record_shelfmark(rec: Dict[str, Any], meta: Dict[str, Any]) -> str:
    shelfmark = meta["shelfmark"]
    if rec.get("book_id") == "HAB_14vols":
        m = re.search(r"Extrav_(\d+)", rec.get("source_id") or "")
        if m:
            return f"Cod. Guelf. 91.2 Extrav. {m.group(1)}"
    return shelfmark


def _write_utf8_lf(path: Path, text: str) -> Path:
    """Write UTF-8 (no BOM) with strictly LF line endings (`cr=0`)."""
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(normalized.encode("utf-8"))
    return path


def _clean_str(val: Any) -> str:
    if val is None:
        return ""
    if isinstance(val, str):
        return val.strip()
    if isinstance(val, (int, float)):
        return str(val)
    if isinstance(val, list):
        parts = [_clean_str(x) for x in val]
        return " ; ".join(p for p in parts if p)
    if isinstance(val, dict):
        parts = [f"{k}: {_clean_str(v)}" for k, v in val.items() if _clean_str(v)]
        return " | ".join(parts)
    return str(val).strip()


def _join_nonempty(parts: Iterable[str], sep: str = " | ") -> str:
    seen: List[str] = []
    for p in parts:
        p = p.strip()
        if p and p not in seen:
            seen.append(p)
    return sep.join(seen)


def _extract_folio_label(page: Dict[str, Any]) -> str:
    for key in (
        "folio_label",
        "folio_or_label",
        "folio_header",
        "page_header",
        "historical_folio",
        "page_footer_printed",
    ):
        val = _clean_str(page.get(key))
        if val:
            if key == "historical_folio":
                header = _clean_str(page.get("page_header"))
                return f"fol.{val} ({header})" if header else f"fol.{val}"
            return val
    return ""


def load_section_taxonomy(taxonomy_path: Optional[Path] = DEFAULT_TAXONOMY_PATH) -> Dict[str, str]:
    """Load deterministic raw_section_type -> canonical_section mapping."""
    if taxonomy_path is None or not taxonomy_path.exists():
        return {}
    data = json.loads(taxonomy_path.read_text(encoding="utf-8"))
    mapping = data.get("raw_to_canonical")
    if isinstance(mapping, dict):
        return {str(k): str(v) for k, v in mapping.items()}
    return {}


def normalize_section_filter(section: Optional[str]) -> Optional[str]:
    """Normalize and validate `--section` filter against the 8 canonical categories."""
    if not section:
        return None
    norm = section.strip().upper()
    if norm not in CANONICAL_SECTIONS:
        valid = ", ".join(CANONICAL_SECTIONS)
        raise ValueError(f"Unknown canonical section '{section}'. Valid categories: {valid}")
    return norm


def resolve_canonical_section(
    raw_section_type: str,
    taxonomy: Optional[Dict[str, str]] = None,
) -> str:
    """Deterministically map raw section_type/layout_mode to one of 8 canonical categories."""
    raw = (raw_section_type or "").strip()
    if taxonomy and raw in taxonomy:
        return taxonomy[raw]
    low = raw.lower()
    if not low or any(
        tok in low
        for tok in (
            "blank",
            "cover",
            "binding",
            "flyleaf",
            "endpaper",
            "pastedown",
            "spine",
            "showthrough",
            "bleedthrough",
            "color_chart",
            "color_target",
            "digitization_target",
            "microfilm",
            "duplicate_scan",
        )
    ):
        if "cover_title" in low or "title_cover" in low or "archival_cover_and_title" in low:
            return "FRONT_MATTER"
        if "marginalia" in low:
            return "INDEX_APPENDIX"
        if "grammar_text_duplicate_scan" in low:
            return "BODY_GRAMMAR"
        return "BLANK_COVER_NONTEXT"
    if any(
        tok in low
        for tok in (
            "radical_index",
            "radical_table",
            "radical_plate",
            "colophon",
            "errata",
            "appendix",
            "bound_in_review",
            "inserted_slip",
            "manuscript_notes",
            "miscellaneous_note",
            "paratext_note",
            "european_note",
        )
    ) or low == "index":
        if "front_matter" in low:
            return "FRONT_MATTER"
        if "dictionary_entries_colophon" in low:
            return "BODY_LEXICON"
        return "INDEX_APPENDIX"
    if any(
        tok in low
        for tok in (
            "account",
            "ledger",
            "medical",
            "calendar",
            "measures",
            "watches",
            "currency",
            "letter",
        )
    ):
        return "BODY_COMMERCIAL_FOLKLIFE"
    if any(
        tok in low
        for tok in (
            "grammar",
            "tone",
            "phonology",
            "syllabary",
            "classifier",
            "numeral",
            "arte_",
            "manuscript_replacement",
            "manuscript_table",
        )
    ):
        if "introduction_and_treatise" in low:
            return "FRONT_MATTER"
        return "BODY_GRAMMAR"
    if any(
        tok in low
        for tok in (
            "lexicon",
            "lexical",
            "dictionary",
            "vocab",
            "glossary",
            "phrasebook",
            "zazi",
            "dhs_",
            "4_column",
            "plate",
        )
    ):
        return "BODY_LEXICON"
    if any(
        tok in low
        for tok in (
            "parallel",
            "interlinear",
            "dialogue",
            "conversational",
            "verse",
            "sonnet",
            "translation",
            "confucii",
            "ta_hio",
            "xiaojing",
            "hanzi_text",
            "chapter_1_",
            "phonetic_text",
        )
    ):
        if "catechism" in low or "prayer" in low:
            return "BODY_DOCTRINE_PROSE"
        return "BODY_LITERARY_BILINGUAL"
    if any(
        tok in low
        for tok in (
            "preface",
            "praefatio",
            "title",
            "dedication",
            "approbation",
            "license",
            "introduction",
            "contents",
            "epistola",
            "front_matter",
            "provenance",
            "ad_lectorem",
            "propositio",
        )
    ):
        if "title_and_main_text" in low or "chapter_title" in low:
            return "BODY_DOCTRINE_PROSE"
        return "FRONT_MATTER"
    return "BODY_DOCTRINE_PROSE"


def _m4_track_name(filename: str) -> str:
    stem = Path(filename).stem
    for prefix in (
        "m4_lr1_l_high_risk",
        "m4_lr1_r_pre421",
        "m4_supplement",
        "m4_uncovered_entries",
    ):
        if stem.startswith(prefix):
            return prefix
    return stem


def _select_primary_m4_status(statuses: Sequence[str]) -> str:
    if not statuses:
        return "v1_only"
    return min(statuses, key=lambda s: (_M4_STATUS_PRIORITY.get(s, 99), s))


def load_dhs_m4_resolutions(
    m4_dir: Optional[Path] = DEFAULT_DHS_M4_DIR,
    adj_path: Optional[Path] = DEFAULT_DHS_ADJ_PATH,
) -> Tuple[Dict[Tuple[int, int], Dict[str, Any]], Dict[str, Any]]:
    """Load DHS v2 M4 resolutions + ADJ43 rulings (L12-pure: ZERO UST.md text).

    Reads only manuscript-ink fields and resolution verdicts/classifications.
    Never reads UST.md, m4_assembled/, teacher_short_ref, teacher_record_id,
    or image/crop paths.
    """
    resolutions: Dict[Tuple[int, int], Dict[str, Any]] = {}
    stats: Dict[str, Any] = {
        "m4_files_loaded": 0,
        "m4_rows_loaded": 0,
        "m4_rows_skipped_no_position": 0,
        "adjudications_loaded": 0,
        "unique_keys_indexed": 0,
        "tone_mapping_lock": DHS_TONE_MAPPING_LOCK,
        "zero_ust_teacher_text": True,
    }

    def _ensure_entry(key: Tuple[int, int]) -> Dict[str, Any]:
        ent = resolutions.get(key)
        if ent is None:
            ent = {"tracks": [], "statuses": []}
            resolutions[key] = ent
        return ent

    def _add_unique(lst: List[str], val: str) -> None:
        if val and val not in lst:
            lst.append(val)

    if m4_dir is not None and m4_dir.exists():
        for path in sorted(m4_dir.glob("*.jsonl")):
            # Exclude teacher-only rows lacking v1 blind_read position keys
            if path.name == "m4_lr3_teacher_only.jsonl":
                with path.open("r", encoding="utf-8") as fh:
                    stats["m4_rows_skipped_no_position"] += sum(1 for ln in fh if ln.strip())
                continue
            track = _m4_track_name(path.name)
            file_rows = 0
            with path.open("r", encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if not line:
                        continue
                    obj = json.loads(line)
                    if not isinstance(obj, dict):
                        continue
                    pg_raw = obj.get("pdf_page")
                    pos_raw = obj.get("position")
                    if pg_raw is None or pos_raw is None:
                        stats["m4_rows_skipped_no_position"] += 1
                        continue
                    try:
                        key = (int(pg_raw), int(pos_raw))
                    except (TypeError, ValueError):
                        stats["m4_rows_skipped_no_position"] += 1
                        continue
                    file_rows += 1
                    ent = _ensure_entry(key)
                    _add_unique(ent["tracks"], track)

                    # Status extraction per track schema
                    if track == "m4_dirty_tone_14p":
                        _add_unique(ent["statuses"], "TONE_RESOLVED")
                        if isinstance(obj.get("resolved_tone_marks_M"), list):
                            ent["resolved_tone_marks_M"] = list(obj["resolved_tone_marks_M"])
                        if isinstance(obj.get("resolved_tone_marks_R"), list):
                            ent["resolved_tone_marks_R"] = list(obj["resolved_tone_marks_R"])
                    elif track == "m4_r_overflow_audit_1263":
                        cls = _clean_str(obj.get("classification"))
                        vv = _clean_str(obj.get("visual_verdict"))
                        if cls:
                            ent["r_overflow_classification"] = cls
                        if vv:
                            ent["r_visual_verdict"] = vv
                            _add_unique(ent["statuses"], vv)
                        elif cls:
                            _add_unique(ent["statuses"], cls)
                    elif track == "m4_r_boundary_p0455":
                        rst = _clean_str(obj.get("r_status")) or "CUTOFF_BLANK"
                        _add_unique(ent["statuses"], rst)
                        if "ink_R" in obj:
                            ent["ink_R"] = _clean_str(obj.get("ink_R"))
                        if isinstance(obj.get("tone_marks_R"), list):
                            ent["resolved_tone_marks_R"] = list(obj["tone_marks_R"])
                    else:
                        verdict = _clean_str(obj.get("verdict"))
                        if verdict:
                            _add_unique(ent["statuses"], verdict)
                        for col_key in ("ink_L", "ink_H", "ink_M", "ink_R"):
                            if col_key in obj and obj.get(col_key) is not None:
                                val = _clean_str(obj.get(col_key))
                                if val or col_key not in ent:
                                    ent[col_key] = val
                        if isinstance(obj.get("tone_marks_M"), list):
                            ent["resolved_tone_marks_M"] = list(obj["tone_marks_M"])
                        if isinstance(obj.get("tone_marks_R"), list):
                            ent["resolved_tone_marks_R"] = list(obj["tone_marks_R"])

                    # For ROW_SPLIT rows where position > v1_position, record split linkage
                    v1_pos_raw = obj.get("v1_position")
                    if track == "m4_structural_todo_8p" and v1_pos_raw is not None:
                        try:
                            v1_pos_int = int(v1_pos_raw)
                        except (TypeError, ValueError):
                            v1_pos_int = key[1]
                        if v1_pos_int != key[1]:
                            parent = _ensure_entry((key[0], v1_pos_int))
                            _add_unique(parent["tracks"], track)
                            verdict = _clean_str(obj.get("verdict"))
                            if verdict:
                                _add_unique(parent["statuses"], verdict)
                            parent["split_children_count"] = parent.get("split_children_count", 0) + 1
            if file_rows:
                stats["m4_files_loaded"] += 1
                stats["m4_rows_loaded"] += file_rows

    if adj_path is not None and adj_path.exists():
        adj_data = json.loads(adj_path.read_text(encoding="utf-8"))
        for ruling in adj_data.get("rulings") or []:
            if not isinstance(ruling, dict):
                continue
            pg_str = _clean_str(ruling.get("pdf_page")).lstrip("pP")
            line_str = _clean_str(ruling.get("line"))
            if not pg_str.isdigit():
                continue
            pg_int = int(pg_str)
            positions = [int(m) for m in re.findall(r"L(\d+)", line_str)]
            if not positions:
                continue
            verdict = _clean_str(ruling.get("verdict"))
            # L12 purity: strictly manuscript-ink & philological fields only;
            # NEVER read teacher_short_ref, teacher_record_id, crop_file, or prose notes.
            adj_payload = {
                "adj_id": _clean_str(ruling.get("adj_id")),
                "verdict": verdict,
                "confidence": _clean_str(ruling.get("confidence")),
                "dispute_category": _clean_str(ruling.get("dispute_category")),
                "manuscript_ink": _clean_str(ruling.get("manuscript_ink")),
                "tailo_modern": _clean_str(ruling.get("tailo_modern")),
            }
            stats["adjudications_loaded"] += 1
            for pos_int in positions:
                ent = _ensure_entry((pg_int, pos_int))
                _add_unique(ent["tracks"], "adj43_specialist_ruling")
                if verdict:
                    _add_unique(ent["statuses"], f"ADJUDICATED_{verdict}")
                ent["adjudication"] = adj_payload

    for ent in resolutions.values():
        ent["tracks"].sort()
        ent["statuses"] = sorted(
            ent["statuses"], key=lambda s: (_M4_STATUS_PRIORITY.get(s, 99), s)
        )
        ent["primary_status"] = _select_primary_m4_status(ent["statuses"])

    stats["unique_keys_indexed"] = len(resolutions)
    return resolutions, stats


def _extract_tone_codes(raw_marks: Any) -> List[Tuple[str, str]]:
    """Parse tone_marks_M / tone_marks_R into [(canonical_code, raw_token), ...].

    Handles standard lists (`["T05 (平橫)"]`), legacy char-split lists
    (`["T","0","5",...]`), and combined/annotated tokens.
    """
    if not raw_marks:
        return []
    if isinstance(raw_marks, str):
        items = [raw_marks]
    elif isinstance(raw_marks, list):
        str_items = [str(x).strip() for x in raw_marks if str(x).strip()]
        if not str_items:
            return []
        # Repair legacy char-by-char split strings (e.g. ["T", "9", "9", ","])
        if len(str_items) >= 3 and all(len(s) == 1 for s in str_items):
            joined = "".join(str_items)
            codes = DHS_TONE_CODE_RE.findall(joined)
            if codes:
                return [(c, joined) for c in codes]
            if joined in ("[空]", "〔空〕"):
                return []
            return [("NON_STANDARD", joined)]
        items = str_items
    else:
        return []

    out: List[Tuple[str, str]] = []
    for item in items:
        if item in ("[空]", "〔空〕", "空"):
            continue
        found = DHS_TONE_CODE_RE.findall(item)
        if found:
            for c in found:
                out.append((c, item))
        else:
            out.append(("NON_STANDARD", item))
    return out


def _extract_roman_syllables(text: str) -> List[str]:
    if not text:
        return []
    cleaned = DHS_BRACKET_TAG_RE.sub(" ", text)
    folded = normalize_latin(cleaned)
    return DHS_SYLLABLE_TOKEN_RE.findall(folded)


def _is_dhs_mandarin_r_domain(
    pdf_page: int,
    position: int,
    m4_res: Optional[Dict[str, Any]],
) -> bool:
    """Enforce Guardrail #2 & #3: Mandarin R-column applies to p<=455 (pos<=11 on p455)
    plus the 4 confirmed post-421 sporadic Mandarin recurrence pages."""
    if pdf_page < 455:
        return True
    if pdf_page == 455:
        if m4_res and "CUTOFF_BLANK" in (m4_res.get("statuses") or []):
            return False
        return position <= 11
    if pdf_page in DHS_SPORADIC_MANDARIN_POST421_PAGES:
        if m4_res and m4_res.get("r_visual_verdict") == "CONFIRMED_SPORADIC_POST421_MANDARIN":
            return True
        if pdf_page == 572:
            return True
    return False


def decode_dhs_tones(
    pdf_page: int,
    position: int,
    source_m: str,
    source_r: str,
    raw_tone_marks_m: Any,
    raw_tone_marks_r: Any,
    m4_res: Optional[Dict[str, Any]],
) -> Tuple[List[str], Dict[str, Any]]:
    """Decode DHS tone marks under APPROVED_LOCKED mapping + all 4 guardrails."""
    # 1. Hokkien M-column (prefer M4 resolved tone marks if available)
    if m4_res and "resolved_tone_marks_M" in m4_res:
        m_source = "m4_resolved"
        m_raw_list = m4_res["resolved_tone_marks_M"]
    else:
        m_source = "v1_blind_read"
        m_raw_list = raw_tone_marks_m

    m_rom = source_m
    if m4_res:
        adj = m4_res.get("adjudication")
        if isinstance(adj, dict) and adj.get("manuscript_ink"):
            m_rom = adj["manuscript_ink"]
        elif m4_res.get("ink_M"):
            m_rom = m4_res["ink_M"]

    m_codes = _extract_tone_codes(m_raw_list)
    m_syllables = _extract_roman_syllables(m_rom)
    m_aligned = len(m_syllables) == len(m_codes) and len(m_codes) > 0

    hokkien_decoded: List[Dict[str, Any]] = []
    tone_categories: List[str] = []
    for idx, (code, raw_tok) in enumerate(m_codes):
        has_stop = bool(m_aligned and DHS_STOP_CODA_RE.search(m_syllables[idx]))
        if code == "T03" and has_stop:
            # Guardrail #1: T03 (∧/人) + stop coda (-p/-b/-t/-r/-k/-g/-c) -> T06 阴入 (TL4)
            info = DHS_HOKKIEN_M_TONE_TABLE["T06"]
            item = {
                "code": "T06",
                "raw_code": "T03",
                "raw": raw_tok,
                "glyph": info["glyph"],
                "tone_category": info["tone_category"],
                "tailo_tone": info["tailo_tone"],
                "dhs_tone_num": info["dhs_tone_num"],
                "stop_coda_split": True,
            }
            label = info["label"]
        elif code == "T04" and has_stop:
            # Guardrail #1: T04 (∨) + stop coda (-p/-b/-t/-r/-k/-g/-c) -> T07 阳入 (TL8)
            info = DHS_HOKKIEN_M_TONE_TABLE["T07"]
            item = {
                "code": "T07",
                "raw_code": "T04",
                "raw": raw_tok,
                "glyph": info["glyph"],
                "tone_category": info["tone_category"],
                "tailo_tone": info["tailo_tone"],
                "dhs_tone_num": info["dhs_tone_num"],
                "stop_coda_split": True,
            }
            label = info["label"]
        elif code == "T00" and has_stop:
            # Guardrail #2: T00 is never light tone; with stop coda -> Yinru T06 candidate
            item = {
                "code": "T00",
                "raw": raw_tok,
                "glyph": "",
                "tone_category": "无标号(阴入候选T06)",
                "tailo_tone": None,
                "dhs_tone_num": None,
                "stop_coda_candidate": True,
            }
            label = "无标号(阴入候选T06)"
        elif code in DHS_HOKKIEN_M_TONE_TABLE:
            info = DHS_HOKKIEN_M_TONE_TABLE[code]
            item = {
                "code": code,
                "raw": raw_tok,
                "glyph": info["glyph"],
                "tone_category": info["tone_category"],
                "tailo_tone": info["tailo_tone"],
                "dhs_tone_num": info["dhs_tone_num"],
            }
            label = info["label"]
        else:
            item = {
                "code": "NON_STANDARD",
                "raw": raw_tok,
                "glyph": "",
                "tone_category": "非规范待校",
                "tailo_tone": None,
                "dhs_tone_num": None,
            }
            label = "非规范待校"
        hokkien_decoded.append(item)
        tone_categories.append(label)

    # 2. Mandarin R-column (strictly isolated table per Guardrail #2 & #3)
    mandarin_domain = _is_dhs_mandarin_r_domain(pdf_page, position, m4_res)
    if m4_res and "resolved_tone_marks_R" in m4_res:
        r_source = "m4_resolved"
        r_raw_list = m4_res["resolved_tone_marks_R"]
    else:
        r_source = "v1_blind_read"
        r_raw_list = raw_tone_marks_r

    mandarin_decoded: List[Dict[str, Any]] = []
    if mandarin_domain:
        r_rom = m4_res.get("ink_R") if (m4_res and m4_res.get("ink_R")) else source_r
        r_codes = _extract_tone_codes(r_raw_list)
        r_syllables = _extract_roman_syllables(r_rom)
        r_aligned = len(r_syllables) == len(r_codes) and len(r_codes) > 0
        for idx, (code, raw_tok) in enumerate(r_codes):
            has_stop = bool(r_aligned and DHS_STOP_CODA_RE.search(r_syllables[idx]))
            if code == "T05" and has_stop:
                mandarin_decoded.append(
                    {
                        "code": "T05",
                        "raw": raw_tok,
                        "glyph": "―",
                        "tone_category": "官话入声",
                        "stop_coda_ru": True,
                    }
                )
            elif code in DHS_MANDARIN_R_TONE_TABLE:
                info = DHS_MANDARIN_R_TONE_TABLE[code]
                mandarin_decoded.append(
                    {
                        "code": code,
                        "raw": raw_tok,
                        "glyph": info["glyph"],
                        "tone_category": info["tone_category"],
                    }
                )
            else:
                mandarin_decoded.append(
                    {
                        "code": code,
                        "raw": raw_tok,
                        "glyph": "",
                        "tone_category": "官话非标准待校",
                    }
                )

    decoded_payload: Dict[str, Any] = {
        "mapping_lock": DHS_TONE_MAPPING_LOCK,
        "hokkien_M_source": m_source,
        "hokkien_M": hokkien_decoded,
        "mandarin_R_domain": mandarin_domain,
        "mandarin_R_source": r_source if mandarin_domain else None,
        "mandarin_R": mandarin_decoded,
    }
    return tone_categories, decoded_payload


def _make_record(
    spec: BookSpec,
    source_id: str,
    pdf_page: int,
    folio_label: str,
    section_type: str,
    entry_ref: str,
    hanzi: str,
    romanization: str,
    gloss: str,
    diplomatic_line: str,
    source_file: str,
    canonical_section: Optional[str] = None,
    dhs_m4_status: Optional[str] = None,
    dhs_m4_resolution: Optional[Dict[str, Any]] = None,
    tone_category: Optional[List[str]] = None,
    tone_mark_decoded: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    record_id = f"{source_id}:p{pdf_page:04d}:{entry_ref}"
    resolved_cat = canonical_section or resolve_canonical_section(section_type)
    return {
        "record_id": record_id,
        "book_id": spec.book_id,
        "book_title": spec.title,
        "year": spec.year,
        "year_display": spec.year_display,
        "source_id": source_id,
        "pdf_page": pdf_page,
        "folio_label": folio_label,
        "section_type": section_type,
        "raw_section_type": section_type,
        "canonical_section": resolved_cat,
        "entry_ref": entry_ref,
        "hanzi": hanzi,
        "romanization": romanization,
        "gloss": gloss,
        "diplomatic_line": diplomatic_line,
        "source_file": source_file,
        "overlay_text": None,
        "overlay_status": "raw",
        "overlay_patch_id": None,
        "dhs_m4_status": dhs_m4_status,
        "dhs_m4_resolution": dhs_m4_resolution,
        "tone_category": tone_category,
        "tone_mark_decoded": tone_mark_decoded,
    }


def _extract_dyer_entry(
    item: Any,
    idx: int,
    spec: BookSpec,
    source_id: str,
    pdf_page: int,
    folio_label: str,
    section_type: str,
    source_file: str,
) -> List[Dict[str, Any]]:
    records: List[Dict[str, Any]] = []
    if isinstance(item, str):
        s = item.strip()
        if not s:
            return records
        hanzi = "".join(CJK_RE.findall(s))
        records.append(
            _make_record(
                spec, source_id, pdf_page, folio_label, section_type,
                f"entry:{idx}", hanzi, s, s, s, source_file,
            )
        )
        return records
    if not isinstance(item, dict):
        return records

    # Nested examples/pairs/rows in tone treatise or vocabulary tables
    sub_emitted = False
    for sub_key in ("examples", "pairs", "rows"):
        sub_list = item.get(sub_key)
        if isinstance(sub_list, list) and sub_list:
            for j, sub in enumerate(sub_list, start=1):
                if isinstance(sub, dict):
                    rom = _join_nonempty(
                        [
                            _clean_str(sub.get(k))
                            for k in ("roman", "romanization", "headword", "form", "now_written", "medhurst")
                        ]
                    )
                    gloss = _join_nonempty(
                        [
                            _clean_str(sub.get(k))
                            for k in ("gloss", "english", "description", "note", "text")
                        ]
                    )
                    raw = _join_nonempty([rom, gloss], sep=" — ") or _clean_str(sub)
                    hanzi = "".join(CJK_RE.findall(raw))
                    records.append(
                        _make_record(
                            spec, source_id, pdf_page, folio_label, section_type,
                            f"entry:{idx}.{sub_key}:{j}", hanzi, rom, gloss, raw, source_file,
                        )
                    )
                    sub_emitted = True
                elif isinstance(sub, (str, list)):
                    raw = _clean_str(sub)
                    if raw:
                        hanzi = "".join(CJK_RE.findall(raw))
                        records.append(
                            _make_record(
                                spec, source_id, pdf_page, folio_label, section_type,
                                f"entry:{idx}.{sub_key}:{j}", hanzi, raw, raw, raw, source_file,
                            )
                        )
                        sub_emitted = True

    if sub_emitted:
        return records

    rom = _join_nonempty(
        [
            _clean_str(item.get(k))
            for k in ("roman", "romanization", "headword", "form", "now_written", "medhurst", "pair")
        ]
    )
    gloss = _join_nonempty(
        [
            _clean_str(item.get(k))
            for k in ("gloss", "english", "description", "note", "text", "comparison")
        ]
    )
    raw = _join_nonempty([rom, gloss], sep=" — ") or _clean_str(item)
    hanzi = "".join(CJK_RE.findall(raw))
    if raw:
        records.append(
            _make_record(
                spec, source_id, pdf_page, folio_label, section_type,
                f"entry:{idx}", hanzi, rom, gloss, raw, source_file,
            )
        )
    return records


def extract_page_records(
    spec: BookSpec,
    page: Dict[str, Any],
    source_file: str,
    taxonomy: Optional[Dict[str, str]] = None,
    dhs_m4_resolutions: Optional[Dict[Tuple[int, int], Dict[str, Any]]] = None,
) -> List[Dict[str, Any]]:
    """Extract searchable records from a single diplomatic page JSON object."""
    source_id = _clean_str(page.get("source_id")) or spec.book_id
    try:
        pdf_page = int(page.get("pdf_page", 0))
    except (TypeError, ValueError):
        pdf_page = 0
    folio_label = _extract_folio_label(page)
    section_type = _clean_str(page.get("section_type")) or _clean_str(page.get("layout_mode"))
    canonical_section = resolve_canonical_section(section_type, taxonomy)
    records: List[Dict[str, Any]] = []

    # 1. DHS blind_read_p*.json (4-column L/H/M/R) + derived v2 M4 & tone lock
    if spec.format_kind == "dhs_json":
        entries = page.get("entries") or []
        for idx, ent in enumerate(entries, start=1):
            if not isinstance(ent, dict):
                continue
            pos = ent.get("position", idx)
            try:
                pos_int = int(pos)
            except (TypeError, ValueError):
                pos_int = idx
            src_l = _clean_str(ent.get("source_L"))
            src_h = _clean_str(ent.get("source_H"))
            src_m = _clean_str(ent.get("source_M"))
            src_r = _clean_str(ent.get("source_R"))
            rom = _join_nonempty([src_m, src_r], sep=" / ")
            raw = _join_nonempty(
                [
                    f"L:{src_l}" if src_l else "",
                    f"H:{src_h}" if src_h else "",
                    f"M:{src_m}" if src_m else "",
                    f"R:{src_r}" if src_r else "",
                ],
                sep=" | ",
            )
            if raw:
                m4_res = (
                    dhs_m4_resolutions.get((pdf_page, pos_int))
                    if dhs_m4_resolutions is not None
                    else None
                )
                m4_status = m4_res["primary_status"] if m4_res else "v1_only"
                m4_payload = (
                    {k: v for k, v in m4_res.items() if k != "primary_status"}
                    if m4_res
                    else None
                )
                tone_cat, tone_decoded = decode_dhs_tones(
                    pdf_page=pdf_page,
                    position=pos_int,
                    source_m=src_m,
                    source_r=src_r,
                    raw_tone_marks_m=ent.get("tone_marks_M"),
                    raw_tone_marks_r=ent.get("tone_marks_R"),
                    m4_res=m4_res,
                )
                records.append(
                    _make_record(
                        spec,
                        source_id,
                        pdf_page,
                        folio_label,
                        section_type,
                        f"pos:{pos}",
                        src_h,
                        rom,
                        src_l,
                        raw,
                        source_file,
                        canonical_section=canonical_section,
                        dhs_m4_status=m4_status,
                        dhs_m4_resolution=m4_payload,
                        tone_category=tone_cat,
                        tone_mark_decoded=tone_decoded,
                    )
                )
        return records

    # 2. B12_Dyer_1838
    if spec.book_id == "B12_Dyer_1838":
        for idx, item in enumerate(page.get("entries") or [], start=1):
            for rec in _extract_dyer_entry(
                item, idx, spec, source_id, pdf_page, folio_label, section_type, source_file
            ):
                rec["canonical_section"] = canonical_section
                records.append(rec)
        return records

    # 3. Structured dictionary entries (Angelica, BnF, Diaz Leiden, Diaz SBB)
    entries = page.get("entries")
    if isinstance(entries, list) and entries:
        for idx, ent in enumerate(entries, start=1):
            if isinstance(ent, str):
                s = ent.strip()
                if s:
                    hanzi = "".join(CJK_RE.findall(s))
                    records.append(
                        _make_record(
                            spec, source_id, pdf_page, folio_label, section_type,
                            f"entry:{idx}", hanzi, s, s, s, source_file,
                        )
                    )
                continue
            if not isinstance(ent, dict):
                continue
            hanzi = _join_nonempty([_clean_str(ent.get("hanzi"))])
            rom = _join_nonempty(
                [
                    _clean_str(ent.get(k))
                    for k in (
                        "romanization_raw",
                        "romanization",
                        "headword_rom",
                        "headword",
                        "syllable",
                        "alt_headword",
                        "alt_romanization",
                        "alt_pronunciation",
                    )
                ]
            )
            gloss = _join_nonempty(
                [
                    _clean_str(ent.get(k))
                    for k in (
                        "spanish_gloss",
                        "gloss",
                        "gloss_es",
                        "gloss_text",
                        "gloss_la_interlinear",
                        "latin_gloss",
                        "later_gloss",
                        "interlinear_or_marginal",
                        "interlinear_notes",
                        "marginalia",
                        "text",
                    )
                ]
            )
            col_val = _clean_str(ent.get("col"))
            row_val = _clean_str(ent.get("row"))
            pos_val = _clean_str(ent.get("pos"))
            row_idx_val = _clean_str(ent.get("row_idx"))
            if col_val and row_val:
                entry_ref = f"c{col_val}:r{row_val}:e{idx}"
            elif pos_val:
                entry_ref = f"entry:{pos_val}"
            elif row_idx_val:
                entry_ref = f"entry:{row_idx_val}"
            elif row_val:
                entry_ref = f"entry:{row_val}"
            else:
                entry_ref = f"entry:{idx}"
            raw = _join_nonempty([hanzi, rom, gloss], sep=" | ")
            if raw:
                records.append(
                    _make_record(
                        spec, source_id, pdf_page, folio_label, section_type,
                        entry_ref, hanzi, rom, gloss, raw, source_file,
                    )
                )

    # 4. UB_Ms1027 hokkien_examples + diplomatic_text
    hokkien_examples = page.get("hokkien_examples")
    if isinstance(hokkien_examples, list):
        for idx, ex in enumerate(hokkien_examples, start=1):
            if not isinstance(ex, dict):
                continue
            hanzi = _clean_str(ex.get("hanzi_if_any"))
            rom = _clean_str(ex.get("hokkien_rom"))
            gloss = _clean_str(ex.get("spanish_gloss"))
            raw = _join_nonempty([hanzi, rom, gloss], sep=" | ")
            if raw:
                records.append(
                    _make_record(
                        spec, source_id, pdf_page, folio_label, section_type,
                        f"example:{idx}", hanzi, rom, gloss, raw, source_file,
                    )
                )
    diplomatic_text = _clean_str(page.get("diplomatic_text"))
    if diplomatic_text:
        hanzi = "".join(CJK_RE.findall(diplomatic_text))
        records.append(
            _make_record(
                spec, source_id, pdf_page, folio_label, section_type,
                "diplomatic_text", hanzi, diplomatic_text, diplomatic_text, diplomatic_text, source_file,
            )
        )

    # 5. AUST_Tomo211 bilingual_pairs + hokkien_lines
    bilingual_pairs = page.get("bilingual_pairs")
    if isinstance(bilingual_pairs, list):
        for idx, bp in enumerate(bilingual_pairs, start=1):
            if not isinstance(bp, dict):
                continue
            rom = _clean_str(bp.get("hokkien_rom"))
            gloss = _join_nonempty([_clean_str(bp.get("spanish_or_latin")), _clean_str(bp.get("gloss_note"))])
            raw = _join_nonempty([rom, gloss], sep=" | ")
            if raw:
                records.append(
                    _make_record(
                        spec, source_id, pdf_page, folio_label, section_type,
                        f"pair:{idx}", "", rom, gloss, raw, source_file,
                    )
                )
    for idx, line in enumerate(page.get("hokkien_lines") or [], start=1):
        s = _clean_str(line)
        if s:
            records.append(
                _make_record(
                    spec, source_id, pdf_page, folio_label, section_type,
                    f"hokkien_line:{idx}", "".join(CJK_RE.findall(s)), s, "", s, source_file,
                )
            )

    # 6. HAB bilingual_or_glossary_entries
    hab_entries = page.get("bilingual_or_glossary_entries")
    if isinstance(hab_entries, list):
        for idx, he in enumerate(hab_entries, start=1):
            if isinstance(he, str):
                s = he.strip()
                if s:
                    records.append(
                        _make_record(
                            spec, source_id, pdf_page, folio_label, section_type,
                            f"glossary:{idx}", "".join(CJK_RE.findall(s)), s, s, s, source_file,
                        )
                    )
                continue
            if not isinstance(he, dict):
                continue
            hanzi = _join_nonempty(
                [_clean_str(he.get(k)) for k in ("headword_zh", "hanzi", "chinese", "phonetic_hanzi")]
            )
            rom = _join_nonempty([_clean_str(he.get(k)) for k in ("phonetic", "phonetic_spanish")])
            gloss = _join_nonempty([_clean_str(he.get(k)) for k in ("external_gloss_note", "phonetic_spanish")])
            raw = _join_nonempty([hanzi, rom, gloss], sep=" | ")
            if raw:
                records.append(
                    _make_record(
                        spec, source_id, pdf_page, folio_label, section_type,
                        f"glossary:{idx}", hanzi, rom, gloss, raw, source_file,
                    )
                )

    # 7. B05 / B06 romanization_entries
    rom_entries = page.get("romanization_entries")
    if isinstance(rom_entries, list):
        for idx, re_item in enumerate(rom_entries, start=1):
            if isinstance(re_item, dict):
                rom = _clean_str(re_item.get("romanization"))
                gloss = _clean_str(re_item.get("spanish"))
                raw = _join_nonempty([rom, gloss], sep=" | ")
                if raw:
                    records.append(
                        _make_record(
                            spec, source_id, pdf_page, folio_label, section_type,
                            f"rom_entry:{idx}", "", rom, gloss, raw, source_file,
                        )
                    )
            else:
                s = _clean_str(re_item)
                if s:
                    records.append(
                        _make_record(
                            spec, source_id, pdf_page, folio_label, section_type,
                            f"rom_entry:{idx}", "".join(CJK_RE.findall(s)), s, "", s, source_file,
                        )
                    )

    # 8. Bayer / Varo romanization_examples & Cobo minnan_or_loanword_terms
    for key_name, prefix in (
        ("romanization_examples", "rom_ex"),
        ("minnan_or_loanword_terms", "loanword"),
    ):
        for idx, val in enumerate(page.get(key_name) or [], start=1):
            s = _clean_str(val)
            if s:
                hanzi = "".join(CJK_RE.findall(s))
                records.append(
                    _make_record(
                        spec, source_id, pdf_page, folio_label, section_type,
                        f"{prefix}:{idx}", hanzi, s, s, s, source_file,
                    )
                )

    # 9. Line-based Hanzi, Spanish, and Latin streams
    chapter_heading = _clean_str(page.get("chapter_heading"))
    if chapter_heading:
        hanzi = "".join(CJK_RE.findall(chapter_heading))
        records.append(
            _make_record(
                spec, source_id, pdf_page, folio_label, section_type,
                "chapter_heading", hanzi, chapter_heading if not hanzi else "", chapter_heading, chapter_heading, source_file,
            )
        )

    for key_name, prefix in (
        ("diplomatic_hanzi_lines", "hanzi_line"),
        ("hanzi_lines", "hanzi_line"),
        ("hanzi_cols", "hanzi_col"),
    ):
        for idx, line in enumerate(page.get(key_name) or [], start=1):
            s = _clean_str(line)
            if s:
                records.append(
                    _make_record(
                        spec, source_id, pdf_page, folio_label, section_type,
                        f"{prefix}:{idx}", s, "", "", s, source_file,
                    )
                )

    for key_name, prefix in (
        ("spanish_lines", "es_line"),
        ("latin_lines", "la_line"),
    ):
        for idx, line in enumerate(page.get(key_name) or [], start=1):
            s = _clean_str(line)
            if s:
                hanzi = "".join(CJK_RE.findall(s))
                records.append(
                    _make_record(
                        spec, source_id, pdf_page, folio_label, section_type,
                        f"{prefix}:{idx}", hanzi, s, s, s, source_file,
                    )
                )

    seen_refs: Dict[str, int] = {}
    for rec in records:
        rec["canonical_section"] = canonical_section
        ref = rec["entry_ref"]
        if ref in seen_refs:
            seen_refs[ref] += 1
            new_ref = f"{ref}:e{seen_refs[ref]}"
            rec["entry_ref"] = new_ref
            rec["record_id"] = f"{rec['source_id']}:p{rec['pdf_page']:04d}:{new_ref}"
        else:
            seen_refs[ref] = 1
    return records


def load_overlay_patches_with_stats(
    overlay_path: Optional[Path],
) -> Tuple[Dict[str, List[Dict[str, Any]]], Dict[str, int]]:
    """Load Wave 8 overlay patches into an exact-record-only lookup dict plus audit stats.

    A02 hardening:
      - Page-wildcard (`:*`) fallback is REMOVED.
      - Patches MUST specify an exact record key (`target_record_id`, `record_id`,
        or `(source_id, pdf_page, target_entry_ref|entry_ref|position)`).
      - If `binding_status` is present and != `EXACT_UNIQUE_BOUND`, the patch is
        refused for automatic attachment and counted in `unbound_refused`.
    """
    patches: Dict[str, List[Dict[str, Any]]] = {}
    stats: Dict[str, int] = {
        "total_patches": 0,
        "exact_unique_bound": 0,
        "ambiguous_unbound": 0,
        "unbound_refused": 0,
    }
    if not overlay_path or not overlay_path.exists():
        return patches, stats
    with overlay_path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            if not isinstance(obj, dict):
                continue
            stats["total_patches"] += 1
            bstatus = obj.get("binding_status")
            if bstatus is not None and bstatus != "EXACT_UNIQUE_BOUND":
                stats["ambiguous_unbound"] += 1
                stats["unbound_refused"] += 1
                continue
            keys: List[str] = []
            for rk in ("target_record_id", "record_id"):
                val = _clean_str(obj.get(rk))
                if val and val not in keys:
                    keys.append(val)
            src = _clean_str(obj.get("source_id") or obj.get("book_id"))
            if src and obj.get("pdf_page") is not None:
                pg = int(obj["pdf_page"])
                ref_val = _clean_str(obj.get("target_entry_ref") or obj.get("entry_ref"))
                if ref_val:
                    k = f"{src}:p{pg:04d}:{ref_val}"
                    if k not in keys:
                        keys.append(k)
                elif obj.get("position") is not None:
                    k = f"{src}:p{pg:04d}:pos:{obj['position']}"
                    if k not in keys:
                        keys.append(k)
            if not keys:
                stats["unbound_refused"] += 1
                continue
            stats["exact_unique_bound"] += 1
            for k in keys:
                patches.setdefault(k, []).append(obj)
    return patches, stats


def load_overlay_patches(overlay_path: Optional[Path]) -> Dict[str, List[Dict[str, Any]]]:
    """Load Wave 8 overlay patches into an exact-record-only lookup dict."""
    patches, _ = load_overlay_patches_with_stats(overlay_path)
    return patches


def _patch_matches_record(patch: Dict[str, Any], record: Dict[str, Any]) -> bool:
    """Verify exact old_text and binding_status for an exact-record-bound patch."""
    bstatus = patch.get("binding_status")
    if bstatus is not None and bstatus != "EXACT_UNIQUE_BOUND":
        return False
    old_text = _clean_str(patch.get("old_text"))
    if not old_text:
        # Synthetic/legacy exact-keyed patch without old_text (already matched by exact record_id)
        return "old_text" not in patch
    if old_text.startswith("[MISSING"):
        m = re.search(r"before\s+([^\]]+)\]", old_text)
        if m:
            anchor = normalize_hanzi(m.group(1))
            if anchor and anchor in normalize_hanzi(record["diplomatic_line"]):
                return True
        return False
    raw_hay = record["diplomatic_line"]
    if old_text in raw_hay:
        return True
    old_hz = normalize_hanzi(old_text)
    if old_hz and CJK_RE.search(old_hz) and old_hz in normalize_hanzi(raw_hay):
        return True
    old_lat = normalize_latin(old_text)
    if old_lat and old_lat in normalize_latin(raw_hay):
        return True
    return False


def apply_overlay(record: Dict[str, Any], patches: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    """Attach exact-record-bound Wave 8 overlay metadata without mutating original diplomatic text."""
    if not patches:
        return record
    exact_candidates = (
        patches.get(record["record_id"])
        or patches.get(f"{record['book_id']}:p{record['pdf_page']:04d}:{record['entry_ref']}")
        or []
    )
    if not exact_candidates:
        return record
    matched_patches: List[Dict[str, Any]] = []
    seen_ids: Set[int] = set()
    for p in exact_candidates:
        if id(p) in seen_ids:
            continue
        if _patch_matches_record(p, record):
            seen_ids.add(id(p))
            matched_patches.append(p)
    if not matched_patches:
        return record
    patch = matched_patches[0]
    overlay_texts = [
        _clean_str(
            p.get("overlay_text")
            or p.get("patched_text")
            or p.get("corrected_text")
            or p.get("new_text")
            or p.get("replacement")
        )
        for p in matched_patches
    ]
    overlay_text = _join_nonempty(overlay_texts, sep=" ; ")
    overlay_status = _clean_str(patch.get("overlay_status") or patch.get("status")) or "overlaid"
    patch_ids = [_clean_str(p.get("patch_id") or p.get("id")) for p in matched_patches]
    patch_id = _join_nonempty(patch_ids, sep=",") or None
    record = dict(record)
    record["overlay_text"] = overlay_text or None
    record["overlay_status"] = overlay_status
    record["overlay_patch_id"] = patch_id
    return record


def resolve_book_files(spec: BookSpec, repo_root: Path) -> List[Path]:
    paths: List[Path] = []
    for pattern in spec.glob_patterns:
        matched = sorted(glob.glob(str(repo_root / pattern)))
        paths.extend(Path(m) for m in matched)
    return paths


def iter_book_pages(spec: BookSpec, repo_root: Path) -> Iterator[Tuple[str, Dict[str, Any]]]:
    for path in resolve_book_files(spec, repo_root):
        rel = path.relative_to(repo_root).as_posix()
        if spec.format_kind == "dhs_json":
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                yield rel, data
            elif isinstance(data, list):
                for item in data:
                    if isinstance(item, dict):
                        yield rel, item
        else:
            with path.open("r", encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if not line:
                        continue
                    obj = json.loads(line)
                    if isinstance(obj, dict):
                        yield rel, obj


def _resolve_default_dhs_paths(
    repo_root: Path,
    dhs_m4_dir: Optional[Path],
    dhs_adj_path: Optional[Path],
) -> Tuple[Optional[Path], Optional[Path]]:
    if dhs_m4_dir is None:
        cand = repo_root / "literature" / "workspace_m2_dhs834" / "v2_corpus" / "m4_resolutions"
        dhs_m4_dir = cand if cand.exists() else None
    if dhs_adj_path is None:
        cand_adj = (
            repo_root
            / "literature"
            / "workspace_m2_dhs834"
            / "v2_corpus"
            / "adjudications"
            / "DHS_ADJ_43_SPECIALIST_RULINGS_20261223.json"
        )
        dhs_adj_path = cand_adj if cand_adj.exists() else None
    return dhs_m4_dir, dhs_adj_path


def iter_all_records(
    repo_root: Path = REPO_ROOT,
    registry: Sequence[BookSpec] = CORPUS_REGISTRY,
    overlay_path: Optional[Path] = None,
    source_filter: Optional[str] = None,
    year_range: Optional[Tuple[int, int]] = None,
    section_filter: Optional[str] = None,
    taxonomy_path: Optional[Path] = DEFAULT_TAXONOMY_PATH,
    dhs_m4_dir: Optional[Path] = None,
    dhs_adj_path: Optional[Path] = None,
) -> Iterator[Dict[str, Any]]:
    patches = load_overlay_patches(overlay_path)
    taxonomy = load_section_taxonomy(taxonomy_path)
    sec_norm = normalize_section_filter(section_filter)
    src_q = source_filter.strip().lower() if source_filter else None
    resolved_m4_dir, resolved_adj_path = _resolve_default_dhs_paths(
        repo_root, dhs_m4_dir, dhs_adj_path
    )
    dhs_m4_cache: Optional[Dict[Tuple[int, int], Dict[str, Any]]] = None

    for spec in registry:
        if year_range is not None:
            y_lo, y_hi = year_range
            if not (y_lo <= spec.year <= y_hi):
                continue

        spec_tokens = [spec.book_id.lower()] + [a.lower() for a in spec.aliases]
        book_matches_src = src_q is None or any(src_q in tok for tok in spec_tokens)
        # HAB_14vols contains per-volume source_ids (03_HAB_... to 16_HAB_...)
        may_match_subsource = src_q is not None and spec.book_id == "HAB_14vols"
        if not book_matches_src and not may_match_subsource:
            continue

        if spec.format_kind == "dhs_json" and dhs_m4_cache is None:
            dhs_m4_cache, _ = load_dhs_m4_resolutions(resolved_m4_dir, resolved_adj_path)

        for rel, page in iter_book_pages(spec, repo_root):
            page_source_id = _clean_str(page.get("source_id")) or spec.book_id
            if src_q is not None and not book_matches_src:
                if src_q not in page_source_id.lower():
                    continue
            for rec in extract_page_records(
                spec,
                page,
                rel,
                taxonomy=taxonomy,
                dhs_m4_resolutions=dhs_m4_cache if spec.format_kind == "dhs_json" else None,
            ):
                if sec_norm is not None and rec["canonical_section"] != sec_norm:
                    continue
                yield apply_overlay(rec, patches)


def _sha256_files(paths: Sequence[Path]) -> str:
    h = hashlib.sha256()
    for p in paths:
        h.update(p.name.encode("utf-8"))
        h.update(b"\x00")
        h.update(p.read_bytes())
        h.update(b"\x00")
    return h.hexdigest()


def _load_gloss_layer_summary(repo_root: Path) -> Optional[Dict[str, Any]]:
    """Read compact summary from GLOSS_LAYER_MANIFEST.json if present (read-only)."""
    manifest_path = repo_root / "derived_layers" / "spanish_latin_zh_glosses" / "GLOSS_LAYER_MANIFEST.json"
    if not manifest_path.exists():
        return None
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    totals = data.get("corpus_totals") or {}
    return {
        "manifest_file": "derived_layers/spanish_latin_zh_glosses/GLOSS_LAYER_MANIFEST.json",
        "schema_version": data.get("schema_version", "2.0.0"),
        "books_covered": int(totals.get("books_processed", len(data.get("books") or []))),
        "total_western_records": int(totals.get("total_western_records", 0)),
        "verification_status": data.get("verification_status", "machine_unverified"),
        "human_verified_count": int(totals.get("human_verified_count", 0)),
        "candidate_translation_count": int(totals.get("candidate_translation_count", 0)),
        "lexical_hint_count": int(totals.get("lexical_hint_count", 0)),
        "hint_coverage_pct_not_accuracy": totals.get(
            "hint_coverage_pct_not_accuracy", totals.get("semantic_gloss_coverage_pct")
        ),
    }


def load_glosses_for_records(
    records: Sequence[Dict[str, Any]],
    gloss_dir: Optional[Path] = DEFAULT_GLOSS_DIR,
) -> Dict[str, Dict[str, Any]]:
    """Lazily load derived plain-Chinese gloss records matching `record_id`.

    Reads only the per-book JSONL file(s) (`gloss_<book_id>.jsonl`) needed for
    the returned result set, pre-filtering lines before JSON parsing.
    """
    if not records or gloss_dir is None or not gloss_dir.exists():
        return {}

    ids_by_book: Dict[str, Set[str]] = {}
    for rec in records:
        rid = rec.get("record_id")
        bid = rec.get("book_id")
        if rid and bid:
            ids_by_book.setdefault(str(bid), set()).add(str(rid))

    matched: Dict[str, Dict[str, Any]] = {}
    scanned_files: Set[Path] = set()

    def _scan_file(path: Path, wanted: Set[str]) -> None:
        if not wanted or not path.exists() or path in scanned_files:
            return
        scanned_files.add(path)
        remaining = set(wanted)
        # Fast pre-check before json.loads
        with path.open("r", encoding="utf-8") as fh:
            for line in fh:
                if not remaining:
                    break
                if not any(rid in line for rid in remaining):
                    continue
                line = line.strip()
                if not line:
                    continue
                obj = json.loads(line)
                rid = obj.get("record_id")
                if rid in remaining:
                    matched[rid] = obj
                    remaining.discard(rid)

    unmatched_books: List[Tuple[str, Set[str]]] = []
    for bid, wanted in sorted(ids_by_book.items()):
        book_file = gloss_dir / f"gloss_{bid}.jsonl"
        if book_file.exists():
            _scan_file(book_file, wanted)
        else:
            unmatched_books.append((bid, wanted))

    # Fallback for custom/synthetic gloss_dir filenames in unit tests
    if unmatched_books:
        known_corpus_ids = {spec.book_id for spec in CORPUS_REGISTRY}
        fallback_wanted: Set[str] = set()
        for bid, wanted in unmatched_books:
            if bid not in known_corpus_ids:
                fallback_wanted.update(wanted)
        if fallback_wanted:
            for cand_file in sorted(gloss_dir.glob("*.jsonl")):
                if cand_file not in scanned_files:
                    _scan_file(cand_file, fallback_wanted - set(matched.keys()))

    return matched


def attach_derived_glosses(
    results: List[Dict[str, Any]],
    gloss_dir: Optional[Path] = DEFAULT_GLOSS_DIR,
) -> int:
    """Attach derived plain-Chinese gloss fields in-place without mutating raw ink."""
    gloss_map = load_glosses_for_records(results, gloss_dir=gloss_dir)
    joined_count = 0
    for rec in results:
        g = gloss_map.get(rec["record_id"])
        if g is not None:
            joined_count += 1
            rec["expanded_western"] = g.get("expanded_western")
            rec["zh_gloss_plain"] = g.get("zh_gloss_plain")
            rec["gloss_confidence"] = g.get("gloss_confidence")
            rec["gloss_provenance"] = g.get("gloss_provenance")
        else:
            rec["expanded_western"] = None
            rec["zh_gloss_plain"] = None
            rec["gloss_confidence"] = None
            rec["gloss_provenance"] = None
    return joined_count


def build_sqlite_cache(
    db_path: Path,
    records: Iterable[Dict[str, Any]],
) -> int:
    """Build a local SQLite3 + FTS5 index for fast repeated queries."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    if db_path.exists():
        db_path.unlink()
    conn = sqlite3.connect(str(db_path))
    try:
        conn.execute("PRAGMA journal_mode=OFF")
        conn.execute("PRAGMA synchronous=OFF")
        conn.execute(
            """
            CREATE TABLE records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                record_id TEXT NOT NULL UNIQUE,
                book_id TEXT NOT NULL,
                book_title TEXT NOT NULL,
                year INTEGER NOT NULL,
                year_display TEXT NOT NULL,
                source_id TEXT NOT NULL,
                pdf_page INTEGER NOT NULL,
                folio_label TEXT NOT NULL,
                section_type TEXT NOT NULL,
                raw_section_type TEXT NOT NULL,
                canonical_section TEXT NOT NULL,
                entry_ref TEXT NOT NULL,
                hanzi TEXT NOT NULL,
                hanzi_norm TEXT NOT NULL,
                hanzi_canon TEXT NOT NULL,
                romanization TEXT NOT NULL,
                rom_norm TEXT NOT NULL,
                gloss TEXT NOT NULL,
                gloss_norm TEXT NOT NULL,
                diplomatic_line TEXT NOT NULL,
                source_file TEXT NOT NULL,
                overlay_text TEXT,
                overlay_status TEXT NOT NULL,
                overlay_patch_id TEXT,
                dhs_m4_status TEXT,
                dhs_m4_resolution_json TEXT,
                tone_category_json TEXT,
                tone_mark_decoded_json TEXT
            )
            """
        )
        conn.execute(
            """
            CREATE VIRTUAL TABLE records_fts USING fts5(
                hanzi_norm,
                rom_norm,
                gloss_norm,
                overlay_norm,
                content='records',
                content_rowid='id',
                tokenize='unicode61 remove_diacritics 2'
            )
            """
        )
        conn.execute("CREATE INDEX idx_records_book_year ON records(book_id, year)")
        conn.execute("CREATE INDEX idx_records_source ON records(source_id)")
        conn.execute("CREATE INDEX idx_records_canonical_section ON records(canonical_section)")
        conn.execute("CREATE INDEX idx_records_hanzi_canon ON records(hanzi_canon)")

        count = 0
        batch: List[Tuple[Any, ...]] = []
        fts_batch: List[Tuple[Any, ...]] = []
        insert_sql = "INSERT INTO records VALUES (" + ",".join("?" for _ in range(29)) + ")"
        for rec in records:
            count += 1
            h_norm = normalize_hanzi(rec["hanzi"])
            h_canon = canonicalize_hanzi_text(rec["hanzi"])
            r_norm = normalize_latin(rec["romanization"])
            g_norm = normalize_latin(rec["gloss"])
            o_norm = normalize_latin(rec["overlay_text"] or "")
            m4_json = (
                json.dumps(rec["dhs_m4_resolution"], ensure_ascii=False)
                if rec.get("dhs_m4_resolution") is not None
                else None
            )
            tc_json = (
                json.dumps(rec["tone_category"], ensure_ascii=False)
                if rec.get("tone_category") is not None
                else None
            )
            td_json = (
                json.dumps(rec["tone_mark_decoded"], ensure_ascii=False)
                if rec.get("tone_mark_decoded") is not None
                else None
            )
            batch.append(
                (
                    count,
                    rec["record_id"],
                    rec["book_id"],
                    rec["book_title"],
                    rec["year"],
                    rec["year_display"],
                    rec["source_id"],
                    rec["pdf_page"],
                    rec["folio_label"],
                    rec["section_type"],
                    rec["raw_section_type"],
                    rec["canonical_section"],
                    rec["entry_ref"],
                    rec["hanzi"],
                    h_norm,
                    h_canon,
                    rec["romanization"],
                    r_norm,
                    rec["gloss"],
                    g_norm,
                    rec["diplomatic_line"],
                    rec["source_file"],
                    rec["overlay_text"],
                    rec["overlay_status"],
                    rec["overlay_patch_id"],
                    rec.get("dhs_m4_status"),
                    m4_json,
                    tc_json,
                    td_json,
                )
            )
            fts_batch.append((count, h_norm, r_norm, g_norm, o_norm))
            if len(batch) >= 2000:
                conn.executemany(insert_sql, batch)
                conn.executemany(
                    "INSERT INTO records_fts(rowid, hanzi_norm, rom_norm, gloss_norm, overlay_norm) VALUES (?,?,?,?,?)",
                    fts_batch,
                )
                batch.clear()
                fts_batch.clear()
        if batch:
            conn.executemany(insert_sql, batch)
            conn.executemany(
                "INSERT INTO records_fts(rowid, hanzi_norm, rom_norm, gloss_norm, overlay_norm) VALUES (?,?,?,?,?)",
                fts_batch,
            )
        conn.commit()
        return count
    finally:
        conn.close()


def build_manifest(
    repo_root: Path = REPO_ROOT,
    manifest_path: Path = DEFAULT_MANIFEST_PATH,
    readme_path: Path = DEFAULT_README_PATH,
    overlay_path: Optional[Path] = DEFAULT_OVERLAY_PATH,
    db_path: Optional[Path] = None,
    registry: Sequence[BookSpec] = CORPUS_REGISTRY,
    taxonomy_path: Optional[Path] = DEFAULT_TAXONOMY_PATH,
    dhs_m4_dir: Optional[Path] = None,
    dhs_adj_path: Optional[Path] = None,
) -> Dict[str, Any]:
    """Scan all sealed diplomatic files (read-only) and emit manifest (v2.0.0) + README."""
    patches, overlay_stats = load_overlay_patches_with_stats(overlay_path)
    taxonomy = load_section_taxonomy(taxonomy_path)
    resolved_m4_dir, resolved_adj_path = _resolve_default_dhs_paths(
        repo_root, dhs_m4_dir, dhs_adj_path
    )
    has_dhs = any(spec.format_kind == "dhs_json" for spec in registry)
    dhs_m4_map: Dict[Tuple[int, int], Dict[str, Any]] = {}
    dhs_m4_stats: Dict[str, Any] = {
        "m4_files_loaded": 0,
        "m4_rows_loaded": 0,
        "m4_rows_skipped_no_position": 0,
        "adjudications_loaded": 0,
        "unique_keys_indexed": 0,
        "matched_dhs_records": 0,
        "adjudicated_dhs_records": 0,
        "tone_decoded_dhs_records": 0,
        "mandarin_r_decoded_dhs_records": 0,
        "tone_mapping_lock": DHS_TONE_MAPPING_LOCK,
        "zero_ust_teacher_text": True,
    }
    if has_dhs:
        dhs_m4_map, loaded_stats = load_dhs_m4_resolutions(resolved_m4_dir, resolved_adj_path)
        dhs_m4_stats.update(loaded_stats)

    books_meta: List[Dict[str, Any]] = []
    all_records_for_db: List[Dict[str, Any]] = []
    seen_record_ids: Set[str] = set()
    patch_hit_counts: Dict[str, int] = {}
    total_pages = 0
    total_records = 0
    total_overlaid = 0
    total_files = 0
    corpus_section_counts: Dict[str, int] = {c: 0 for c in CANONICAL_SECTIONS}

    for spec in registry:
        files = resolve_book_files(spec, repo_root)
        page_count = 0
        rec_count = 0
        overlaid_count = 0
        sub_sources: set[str] = set()
        book_section_counts: Dict[str, int] = {c: 0 for c in CANONICAL_SECTIONS}
        for rel, page in iter_book_pages(spec, repo_root):
            page_count += 1
            src_id = _clean_str(page.get("source_id")) or spec.book_id
            sub_sources.add(src_id)
            for rec in extract_page_records(
                spec,
                page,
                rel,
                taxonomy=taxonomy,
                dhs_m4_resolutions=dhs_m4_map if spec.format_kind == "dhs_json" else None,
            ):
                rid = rec["record_id"]
                if rid in seen_record_ids:
                    raise ValueError(f"Duplicate record_id detected during build: {rid}")
                seen_record_ids.add(rid)
                rec = apply_overlay(rec, patches)
                rec_count += 1
                cat = rec["canonical_section"]
                book_section_counts[cat] = book_section_counts.get(cat, 0) + 1
                corpus_section_counts[cat] = corpus_section_counts.get(cat, 0) + 1
                if rec["overlay_status"] != "raw":
                    overlaid_count += 1
                    for pid in (rec.get("overlay_patch_id") or "").split(","):
                        pid = pid.strip()
                        if pid:
                            patch_hit_counts[pid] = patch_hit_counts.get(pid, 0) + 1
                if spec.format_kind == "dhs_json":
                    if rec.get("dhs_m4_resolution") is not None:
                        dhs_m4_stats["matched_dhs_records"] += 1
                        if "adjudication" in rec["dhs_m4_resolution"]:
                            dhs_m4_stats["adjudicated_dhs_records"] += 1
                    td = rec.get("tone_mark_decoded")
                    if isinstance(td, dict):
                        if td.get("hokkien_M"):
                            dhs_m4_stats["tone_decoded_dhs_records"] += 1
                        if td.get("mandarin_R"):
                            dhs_m4_stats["mandarin_r_decoded_dhs_records"] += 1
                if db_path is not None:
                    all_records_for_db.append(rec)

        total_files += len(files)
        total_pages += page_count
        total_records += rec_count
        total_overlaid += overlaid_count

        books_meta.append(
            {
                "book_id": spec.book_id,
                "title": spec.title,
                "year": spec.year,
                "year_display": spec.year_display,
                "language_scope": spec.language_scope,
                "aliases": list(spec.aliases),
                "sub_source_ids": sorted(sub_sources),
                "glob_patterns": list(spec.glob_patterns),
                "file_count": len(files),
                "pages_indexed": page_count,
                "records_indexed": rec_count,
                "overlaid_records": overlaid_count,
                "canonical_section_counts": book_section_counts,
                "content_sha256": _sha256_files(files),
            }
        )

    multi_attached = {pid: cnt for pid, cnt in patch_hit_counts.items() if cnt > 1}
    if multi_attached:
        raise ValueError(f"Overlay patch attached to multiple records: {multi_attached}")
    if len(seen_record_ids) != total_records:
        raise ValueError(
            f"record_id uniqueness assertion failed: unique={len(seen_record_ids)} != total={total_records}"
        )

    if db_path is not None:
        build_sqlite_cache(db_path, all_records_for_db)

    years = [b["year"] for b in books_meta if b["pages_indexed"] > 0]
    gloss_summary = _load_gloss_layer_summary(repo_root)
    hv_stats = hv.variant_stats()
    overlay_attached_patches = len(patch_hit_counts)
    overlay_refused = overlay_stats["total_patches"] - overlay_attached_patches
    manifest: Dict[str, Any] = {
        "schema_version": "2.0.0",
        "l12_copyright_compliant": True,
        "read_only_sealed_sources": True,
        "year_span": f"{min(years)}-{max(years)}" if years else "",
        "book_count": len(books_meta),
        "total_source_files": total_files,
        "total_pages_indexed": total_pages,
        "total_records_indexed": total_records,
        "unique_record_ids": len(seen_record_ids),
        "record_id_collisions": 0,
        "overlay_file": (
            overlay_path.relative_to(repo_root).as_posix()
            if overlay_path and overlay_path.exists() and overlay_path.is_relative_to(repo_root)
            else None
        ),
        "overlay_patch_count": overlay_stats["total_patches"],
        "overlay_exact_unique_bound": overlay_stats["exact_unique_bound"],
        "overlay_ambiguous_unbound": overlay_stats["ambiguous_unbound"],
        "overlay_attached_patches": overlay_attached_patches,
        "overlay_refused_patches": overlay_refused,
        "total_overlaid_records": total_overlaid,
        "section_taxonomy_file": (
            taxonomy_path.relative_to(repo_root).as_posix()
            if taxonomy_path and taxonomy_path.exists() and taxonomy_path.is_relative_to(repo_root)
            else None
        ),
        "canonical_section_counts": corpus_section_counts,
        "dhs_v2_m4_integration": dhs_m4_stats,
        "search_engine_v2": {
            "hanzi_variant_module": "literature/tools/hanzi_variants.py",
            "hanzi_variant_groups": hv_stats["equivalence_groups"],
            "hanzi_variant_mapped_chars": hv_stats["mapped_characters"],
            "hanzi_variant_default_enabled": True,
            "tailo_fuzzy_normalization": True,
            "derived_gloss_layer": gloss_summary,
            "export_formats": ["xlsx", "bibtex", "chicago"],
        },
        "books": books_meta,
    }

    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_text = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    manifest_path.write_bytes(manifest_text.encode("utf-8"))

    if readme_path is not None:
        readme_path.parent.mkdir(parents=True, exist_ok=True)
        readme_text = render_readme(manifest)
        readme_path.write_bytes(readme_text.encode("utf-8"))

    return manifest


def render_readme(manifest: Dict[str, Any]) -> str:
    v2_info = manifest.get("search_engine_v2") or {}
    gloss_info = v2_info.get("derived_gloss_layer") or {}
    lines: List[str] = [
        "# Full-Corpus Read-Only Index (`corpus_index/`)",
        "",
        "Zero-bloat, L12-compliant read-only index over all sealed diplomatic",
        "corpus files committed in this repository (1592–1838).",
        "",
        "## Summary",
        "",
        f"- **Schema version**: `{manifest.get('schema_version', '2.0.0')}`",
        f"- **Books indexed**: `{manifest['book_count']}`",
        f"- **Year span**: `{manifest['year_span']}`",
        f"- **Source files**: `{manifest['total_source_files']}`",
        f"- **Total pages indexed**: `{manifest['total_pages_indexed']}`",
        f"- **Total searchable records**: `{manifest['total_records_indexed']}`",
        f"- **Wave 8 overlay patches active**: `{manifest['overlay_patch_count']}` (`{manifest['total_overlaid_records']}` overlaid records)",
        f"- **Canonical section taxonomy**: `{manifest.get('section_taxonomy_file') or 'built-in'}` (8 canonical categories)",
        f"- **DHS v2 M4 & Tone-Lock**: `{manifest.get('dhs_v2_m4_integration', {}).get('matched_dhs_records', 0)}` matched DHS records, "
        f"`{manifest.get('dhs_v2_m4_integration', {}).get('adjudicated_dhs_records', 0)}` specialist-adjudicated records, "
        f"`{manifest.get('dhs_v2_m4_integration', {}).get('tone_decoded_dhs_records', 0)}` tone-decoded DHS records "
        f"(`{manifest.get('dhs_v2_m4_integration', {}).get('tone_mapping_lock', DHS_TONE_MAPPING_LOCK)}`)",
        f"- **Search Engine v2**: `{v2_info.get('hanzi_variant_groups', 0)}` Hanzi Trad/Simp/Historical variant groups "
        f"(`{v2_info.get('hanzi_variant_mapped_chars', 0)}` characters), fuzzy `--tailo` Hokkien query expansion, "
        f"lazy `--with-gloss` join (`{gloss_info.get('books_covered', 0)}` books / `{gloss_info.get('total_western_records', 0)}` plain-Chinese gloss records), "
        f"and XLSX/BibTeX/Chicago publication exports",
        "- **L12 Compliance**: Reads ONLY git-committed diplomatic files and L12-pure M4 manuscript-ink resolutions; NEVER reads `UST.md`, `m4_assembled/`, `_external_refs/`, or page images.",
        "",
        "## Indexed Books",
        "",
        "| Book ID | Year | Language Scope | Files | Pages | Records | Title |",
        "| --- | ---: | --- | ---: | ---: | ---: | --- |",
    ]
    for b in manifest["books"]:
        lines.append(
            f"| `{b['book_id']}` | {b['year_display']} | {b['language_scope']} | "
            f"{b['file_count']} | {b['pages_indexed']} | {b['records_indexed']} | {b['title']} |"
        )
    lines.extend(
        [
            "",
            "## CLI Usage",
            "",
            "```bash",
            "# Rebuild corpus_manifest.json (v2.0.0) + CORPUS_INDEX_README.md (read-only over sealed files)",
            "python literature/tools/corpus_search.py --build",
            "",
            "# Optional: build local SQLite FTS5 cache (kept untracked in corpus_index/.cache/)",
            "python literature/tools/corpus_search.py --build --build-cache",
            "",
            "# Trad/Simp/Historical Hanzi variant search (default ON; use --exact for strict ink-only)",
            "python literature/tools/corpus_search.py --hanzi 妈祖",
            "python literature/tools/corpus_search.py --hanzi 明心宝鉴 --limit 10",
            "python literature/tools/corpus_search.py --hanzi 僚氏 --exact",
            "",
            "# Fuzzy modern Tâi-lô / POJ -> 17th-c. Spanish-Hokkien & Dyer query",
            "python literature/tools/corpus_search.py --tailo tsúi --limit 15",
            "python literature/tools/corpus_search.py --tailo khit --source DHS",
            "",
            "# Lazy Plain-Chinese derived gloss join + publication exports (XLSX / BibTeX / Chicago)",
            "python literature/tools/corpus_search.py --hanzi 船 --source UB_Ms1027 --with-gloss",
            "python literature/tools/corpus_search.py --gloss Dios --with-gloss --limit 25 \\",
            "  --export-xlsx out.xlsx --export-bibtex out.bib --export-chicago out_chicago.txt",
            "```",
            "",
            "## Wave 8 Overlay Traceability",
            "",
            "If `docs/qa_cross_audit/wave8_overlay_patches.jsonl` is present, `corpus_search.py`",
            "joins correction patches read-only at query/build time while preserving the original",
            "`diplomatic_line` untouched alongside `overlay_text` and `overlay_status`.",
            "",
        ]
    )
    return "\n".join(lines)


def _match_and_score(
    rec: Dict[str, Any],
    hanzi_q: Optional[str],
    rom_q: Optional[str],
    gloss_q: Optional[str],
    exact: bool = False,
    tailo_spec: Optional[Dict[str, Any]] = None,
) -> Optional[int]:
    """Return relevance score (lower is better) if record matches all active queries, else None."""
    score = 0
    overlay_raw = rec.get("overlay_text") or ""

    if hanzi_q:
        hq = normalize_hanzi(hanzi_q)
        h_field = normalize_hanzi(rec["hanzi"])
        h_overlay = normalize_hanzi(overlay_raw)
        if hq in h_field:
            score += 0 if hq == h_field else 1
        elif not exact:
            hq_canon = canonicalize_hanzi_text(hanzi_q)
            h_field_canon = canonicalize_hanzi_text(rec["hanzi"])
            if hq_canon and hq_canon in h_field_canon:
                score += 2 if hq_canon == h_field_canon else 3
            elif hq in h_overlay:
                score += 4
            elif hq_canon and hq_canon in canonicalize_hanzi_text(overlay_raw):
                score += 5
            else:
                return None
        elif hq in h_overlay:
            score += 2
        else:
            return None

    if rom_q:
        rq = normalize_latin(rom_q)
        r_field = normalize_latin(rec["romanization"])
        r_overlay = normalize_latin(overlay_raw)
        if rq in r_field:
            if r_field == rq:
                score += 0
            elif re.search(rf"(?<![a-z0-9]){re.escape(rq)}(?![a-z0-9])", r_field):
                score += 1
            else:
                score += 3
        elif rq in r_overlay:
            score += 4
        else:
            return None

    if tailo_spec is not None:
        r_tailo = _normalize_for_tailo_match(rec["romanization"])
        o_tailo = _normalize_for_tailo_match(overlay_raw)
        if r_tailo and tailo_spec["exact_re"].search(r_tailo):
            score += 0
        elif r_tailo and tailo_spec["primary_re"].search(r_tailo):
            score += 1
        elif r_tailo and tailo_spec["all_re"].search(r_tailo):
            score += 2
        elif o_tailo and tailo_spec["all_re"].search(o_tailo):
            score += 3
        else:
            return None
        # Rank genuine Hokkien lexicon/grammar entries ahead of pure Spanish/Latin prose lines
        ref = rec.get("entry_ref") or ""
        if ref.startswith(("es_line:", "la_line:")):
            score += 4

    if gloss_q:
        gq = normalize_latin(gloss_q)
        g_field = normalize_latin(rec["gloss"])
        g_overlay = normalize_latin(overlay_raw)
        if gq in g_field:
            if re.search(rf"(?<![a-z0-9]){re.escape(gq)}(?![a-z0-9])", g_field):
                score += 0
            else:
                score += 2
        elif gq in g_overlay:
            score += 3
        else:
            return None

    return score


def parse_year_range(spec: Optional[str]) -> Optional[Tuple[int, int]]:
    if not spec:
        return None
    s = spec.strip()
    if "-" in s:
        parts = s.split("-", 1)
        lo, hi = int(parts[0].strip()), int(parts[1].strip())
        if lo > hi:
            lo, hi = hi, lo
        return (lo, hi)
    y = int(s)
    return (y, y)


def search_sqlite(
    db_path: Path,
    hanzi: Optional[str] = None,
    rom: Optional[str] = None,
    gloss: Optional[str] = None,
    source: Optional[str] = None,
    year_range: Optional[Tuple[int, int]] = None,
    section: Optional[str] = None,
    limit: int = 25,
    exact: bool = False,
    tailo: Optional[str] = None,
    with_gloss: bool = False,
    gloss_dir: Optional[Path] = DEFAULT_GLOSS_DIR,
) -> Dict[str, Any]:
    """Query prebuilt SQLite3 database with exact v2 direct-scan parity."""
    sec_norm = normalize_section_filter(section)
    tailo_spec = compile_tailo_query(tailo) if tailo else None
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    try:
        cols = {row[1] for row in conn.execute("PRAGMA table_info(records)")}
        has_hanzi_canon = "hanzi_canon" in cols

        clauses: List[str] = []
        params: List[Any] = []
        if year_range is not None:
            clauses.append("year BETWEEN ? AND ?")
            params.extend([year_range[0], year_range[1]])
        if source:
            sq = f"%{source.strip().lower()}%"
            clauses.append("(LOWER(book_id) LIKE ? OR LOWER(source_id) LIKE ?)")
            params.extend([sq, sq])
        if sec_norm is not None:
            clauses.append("canonical_section = ?")
            params.append(sec_norm)
        if hanzi:
            if exact or not has_hanzi_canon:
                if exact:
                    hq = f"%{normalize_hanzi(hanzi)}%"
                    clauses.append("(hanzi_norm LIKE ? OR REPLACE(COALESCE(overlay_text, ''), ' ', '') LIKE ?)")
                    params.extend([hq, hq])
            else:
                hq_canon = f"%{canonicalize_hanzi_text(hanzi)}%"
                hq_raw = f"%{normalize_hanzi(hanzi)}%"
                clauses.append("(hanzi_canon LIKE ? OR hanzi_norm LIKE ? OR overlay_text IS NOT NULL)")
                params.extend([hq_canon, hq_raw])
        if rom:
            rq = f"%{normalize_latin(rom)}%"
            clauses.append("(rom_norm LIKE ? OR LOWER(COALESCE(overlay_text, '')) LIKE ?)")
            params.extend([rq, rq])
        if tailo_spec is not None:
            first_cands = tailo_spec["candidates_per_syllable"][0]
            if len(first_cands) <= 40:
                like_parts = ["rom_norm LIKE ?" for _ in first_cands]
                like_parts.append("overlay_text IS NOT NULL")
                clauses.append("(" + " OR ".join(like_parts) + ")")
                params.extend([f"%{c}%" for c in first_cands])
        if gloss:
            gq = f"%{normalize_latin(gloss)}%"
            clauses.append("(gloss_norm LIKE ? OR LOWER(COALESCE(overlay_text, '')) LIKE ?)")
            params.extend([gq, gq])

        where_sql = (" WHERE " + " AND ".join(clauses)) if clauses else ""
        sql = f"SELECT * FROM records{where_sql}"
        scored: List[Tuple[int, int, str, Dict[str, Any]]] = []
        for row in conn.execute(sql, params):
            m4_raw = row["dhs_m4_resolution_json"]
            tc_raw = row["tone_category_json"]
            td_raw = row["tone_mark_decoded_json"]
            rec = {
                "record_id": row["record_id"],
                "book_id": row["book_id"],
                "book_title": row["book_title"],
                "year": row["year"],
                "year_display": row["year_display"],
                "source_id": row["source_id"],
                "pdf_page": row["pdf_page"],
                "folio_label": row["folio_label"],
                "section_type": row["section_type"],
                "raw_section_type": row["raw_section_type"],
                "canonical_section": row["canonical_section"],
                "entry_ref": row["entry_ref"],
                "hanzi": row["hanzi"],
                "romanization": row["romanization"],
                "gloss": row["gloss"],
                "diplomatic_line": row["diplomatic_line"],
                "source_file": row["source_file"],
                "overlay_text": row["overlay_text"],
                "overlay_status": row["overlay_status"],
                "overlay_patch_id": row["overlay_patch_id"],
                "dhs_m4_status": row["dhs_m4_status"],
                "dhs_m4_resolution": json.loads(m4_raw) if m4_raw else None,
                "tone_category": json.loads(tc_raw) if tc_raw else None,
                "tone_mark_decoded": json.loads(td_raw) if td_raw else None,
            }
            sc = _match_and_score(
                rec,
                hanzi,
                rom,
                gloss,
                exact=exact,
                tailo_spec=tailo_spec,
            )
            if sc is not None:
                scored.append((sc, rec["year"], rec["record_id"], rec))
        scored.sort(key=lambda t: (t[0], t[1], t[2]))
        total = len(scored)
        results = [t[3] for t in (scored[:limit] if limit > 0 else scored)]
        out: Dict[str, Any] = {
            "backend": "sqlite",
            "total_matches": total,
            "returned": len(results),
            "results": results,
        }
        if with_gloss:
            out["gloss_joined_count"] = attach_derived_glosses(results, gloss_dir=gloss_dir)
        return out
    finally:
        conn.close()


def search_corpus(
    repo_root: Path = REPO_ROOT,
    hanzi: Optional[str] = None,
    rom: Optional[str] = None,
    gloss: Optional[str] = None,
    source: Optional[str] = None,
    year_range: Optional[Tuple[int, int]] = None,
    section: Optional[str] = None,
    limit: int = 25,
    overlay_path: Optional[Path] = DEFAULT_OVERLAY_PATH,
    db_path: Optional[Path] = None,
    registry: Sequence[BookSpec] = CORPUS_REGISTRY,
    taxonomy_path: Optional[Path] = DEFAULT_TAXONOMY_PATH,
    dhs_m4_dir: Optional[Path] = None,
    dhs_adj_path: Optional[Path] = None,
    exact: bool = False,
    tailo: Optional[str] = None,
    with_gloss: bool = False,
    gloss_dir: Optional[Path] = DEFAULT_GLOSS_DIR,
) -> Dict[str, Any]:
    """Run a v2 multi-way search across the sealed corpus (SQLite cache or direct scan)."""
    sec_norm = normalize_section_filter(section)
    tailo_spec = compile_tailo_query(tailo) if tailo else None

    query_meta: Dict[str, Any] = {
        "hanzi": hanzi,
        "exact": exact,
        "rom": rom,
        "tailo": tailo,
        "gloss": gloss,
        "source": source,
        "section": sec_norm,
        "year_range": f"{year_range[0]}-{year_range[1]}" if year_range else None,
        "with_gloss": with_gloss,
    }
    if tailo_spec is not None:
        query_meta["tailo_candidates"] = tailo_spec["candidates_per_syllable"]

    if db_path is not None and db_path.exists():
        res = search_sqlite(
            db_path=db_path,
            hanzi=hanzi,
            rom=rom,
            gloss=gloss,
            source=source,
            year_range=year_range,
            section=sec_norm,
            limit=limit,
            exact=exact,
            tailo=tailo,
            with_gloss=with_gloss,
            gloss_dir=gloss_dir,
        )
        res["query"] = query_meta
        return res

    scored: List[Tuple[int, int, str, Dict[str, Any]]] = []
    for rec in iter_all_records(
        repo_root=repo_root,
        registry=registry,
        overlay_path=overlay_path,
        source_filter=source,
        year_range=year_range,
        section_filter=sec_norm,
        taxonomy_path=taxonomy_path,
        dhs_m4_dir=dhs_m4_dir,
        dhs_adj_path=dhs_adj_path,
    ):
        sc = _match_and_score(
            rec,
            hanzi,
            rom,
            gloss,
            exact=exact,
            tailo_spec=tailo_spec,
        )
        if sc is not None:
            scored.append((sc, rec["year"], rec["record_id"], rec))

    scored.sort(key=lambda t: (t[0], t[1], t[2]))
    total = len(scored)
    results = [t[3] for t in (scored[:limit] if limit > 0 else scored)]
    payload: Dict[str, Any] = {
        "backend": "direct_scan",
        "query": query_meta,
        "total_matches": total,
        "returned": len(results),
        "results": results,
    }
    if with_gloss:
        payload["gloss_joined_count"] = attach_derived_glosses(results, gloss_dir=gloss_dir)
    return payload


# ---------------------------------------------------------------------------
# Publication Export Formats: Chicago Footnotes, BibTeX, Styled XLSX
# ---------------------------------------------------------------------------

_XLSX_ILLEGAL_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _sanitize_xlsx_val(val: Any) -> Any:
    if val is None:
        return ""
    if isinstance(val, (int, float)):
        return val
    s = _XLSX_ILLEGAL_CTRL_RE.sub("", str(val))
    # Prevent accidental spreadsheet formula execution for diplomatic strings starting with =, +, -, @
    if s and s[0] in ("=", "+", "-", "@") and len(s) > 1:
        return "'" + s
    return s


def format_chicago_citation(rec: Dict[str, Any], index: Optional[int] = None) -> str:
    """Format a single corpus search hit as a Chicago-style footnote citation."""
    meta = get_biblio_meta(
        rec.get("book_id", ""),
        fallback_title=rec.get("book_title", ""),
        fallback_year=rec.get("year_display", ""),
    )
    shelfmark = _resolve_record_shelfmark(rec, meta)
    author = meta["chicago_author"]
    title = meta["chicago_title"]
    place = meta["chicago_place"]
    year = meta["chicago_year"] or rec.get("year_display", "")
    institution = meta["institution"]
    source_id = rec.get("source_id") or rec.get("book_id", "")
    pdf_page = rec.get("pdf_page", 0)
    folio = rec.get("folio_label") or ""
    entry_ref = rec.get("entry_ref") or ""

    imprint = f"{place}, {year}" if place else year
    if folio:
        locator = f"{folio} (p. {pdf_page}, {entry_ref})" if entry_ref else f"{folio} (p. {pdf_page})"
    else:
        locator = f"p. {pdf_page} ({entry_ref})" if entry_ref else f"p. {pdf_page}"

    if meta.get("is_print"):
        body = (
            f"{author}, *{title}* ({imprint}), {institution}, "
            f"Shelfmark: {shelfmark} [source_id: {source_id}], {locator}."
        )
    else:
        body = (
            f"{author}, \"{title}\" ({imprint}), {institution}, "
            f"Shelfmark: {shelfmark} [source_id: {source_id}], {locator}."
        )
    if index is not None:
        return f"{index}. {body}"
    return body


def render_chicago_citations(payload: Dict[str, Any]) -> str:
    """Render Chicago-style footnote citations for a search payload (LF-only)."""
    q = payload.get("query") or {}
    active_q = ", ".join(f"{k}={v}" for k, v in q.items() if v not in (None, False, ""))
    lines: List[str] = [
        "# Chicago-Style Footnote Citations",
        f"# Query: {active_q or 'all'} | Matches: {payload.get('total_matches', 0)} (exported: {len(payload.get('results') or [])})",
        "",
    ]
    results = payload.get("results") or []
    for idx, rec in enumerate(results, start=1):
        lines.append(format_chicago_citation(rec, index=idx))
        snippet = (rec.get("diplomatic_line") or "").replace("\n", " ")
        if len(snippet) > 140:
            snippet = snippet[:137] + "..."
        lines.append(f"   Diplomatic ink: {snippet}")
        if rec.get("zh_gloss_plain"):
            lines.append(f"   Plain-Chinese gloss: {rec['zh_gloss_plain']}")
    lines.append("")
    return "\n".join(lines)


def export_results_chicago(payload: Dict[str, Any], output_path: Path) -> Path:
    """Write Chicago-style footnote citations to `output_path` (UTF-8 no-BOM, LF-only)."""
    return _write_utf8_lf(Path(output_path), render_chicago_citations(payload))


def render_bibtex(payload: Dict[str, Any]) -> str:
    """Render BibTeX entries for all cited sources in `payload`, matching exports/cldf/sources.bib."""
    results = payload.get("results") or []
    locators_by_book: Dict[str, List[str]] = {}
    book_order: List[str] = []
    fallback_info: Dict[str, Tuple[str, str]] = {}

    for rec in results:
        bid = rec.get("book_id") or "unknown"
        if bid not in locators_by_book:
            locators_by_book[bid] = []
            book_order.append(bid)
            fallback_info[bid] = (rec.get("book_title", ""), rec.get("year_display", ""))
        folio = rec.get("folio_label") or ""
        loc = f"{rec.get('source_id', bid)} p.{rec.get('pdf_page', 0)}"
        if folio:
            loc += f" ({folio})"
        if loc not in locators_by_book[bid]:
            locators_by_book[bid].append(loc)

    q = payload.get("query") or {}
    active_q = ", ".join(f"{k}={v}" for k, v in q.items() if v not in (None, False, ""))
    lines: List[str] = [
        "% BibTeX citations exported by literature/tools/corpus_search.py (v2)",
        f"% Query: {active_q or 'all'} | Matches: {payload.get('total_matches', 0)} (exported: {len(results)})",
        "% Shelfmarks aligned with exports/cldf/sources.bib",
        "",
    ]

    for bid in book_order:
        fb_title, fb_year = fallback_info[bid]
        meta = get_biblio_meta(bid, fallback_title=fb_title, fallback_year=fb_year)
        locs = locators_by_book[bid]
        loc_preview = "; ".join(locs[:10])
        if len(locs) > 10:
            loc_preview += f"; ... ({len(locs)} total locators)"
        note_str = f"{meta['bib_note']} Corpus ID: {bid}. Cited locators: {loc_preview}."
        lines.append(f"@{meta['entry_type']}{{{meta['bib_key']},")
        lines.append(f"  author = {{{meta['bib_author']}}},")
        lines.append(f"  title = {{{meta['bib_title']}}},")
        lines.append(f"  year = {{{meta['bib_year']}}},")
        if meta["bib_address"]:
            lines.append(f"  address = {{{meta['bib_address']}}},")
        lines.append(f"  howpublished = {{{meta['bib_howpublished']}}},")
        lines.append(f"  note = {{{note_str}}}")
        lines.append("}")
        lines.append("")

    return "\n".join(lines)


def export_results_bibtex(payload: Dict[str, Any], output_path: Path) -> Path:
    """Write BibTeX citations to `output_path` (UTF-8 no-BOM, LF-only)."""
    return _write_utf8_lf(Path(output_path), render_bibtex(payload))


def export_results_xlsx(payload: Dict[str, Any], output_path: Path) -> Path:
    """Export query results to a styled Excel (.xlsx) workbook via openpyxl."""
    import openpyxl
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Search Results"

    headers: List[Tuple[str, int]] = [
        ("#", 6),
        ("record_id", 28),
        ("source_id", 22),
        ("book_id", 22),
        ("book_title", 34),
        ("year", 8),
        ("shelfmark", 24),
        ("pdf_page", 10),
        ("folio_label", 16),
        ("canonical_section", 22),
        ("entry_ref", 14),
        ("hanzi", 18),
        ("romanization", 24),
        ("gloss", 34),
        ("diplomatic_line", 44),
        ("overlay_status", 15),
        ("overlay_text", 28),
        ("dhs_m4_status", 18),
        ("tone_category", 20),
        ("expanded_western", 32),
        ("zh_gloss_plain", 34),
        ("chicago_citation", 52),
    ]

    header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    zebra_fill = PatternFill(start_color="F5F8FC", end_color="F5F8FC", fill_type="solid")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    body_font = Font(name="Calibri", size=10, color="111111")
    thin_side = Side(style="thin", color="D9E1EC")
    cell_border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)

    for col_idx, (col_name, width) in enumerate(headers, start=1):
        cell = ws.cell(row=1, column=col_idx, value=col_name)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = cell_border
        ws.column_dimensions[get_column_letter(col_idx)].width = width
    ws.row_dimensions[1].height = 24

    results = payload.get("results") or []
    source_counts: Dict[str, Tuple[str, int, str, int]] = {}

    for row_idx, rec in enumerate(results, start=2):
        meta = get_biblio_meta(
            rec.get("book_id", ""),
            fallback_title=rec.get("book_title", ""),
            fallback_year=rec.get("year_display", ""),
        )
        shelfmark = _resolve_record_shelfmark(rec, meta)
        chicago = format_chicago_citation(rec, index=row_idx - 1)
        tone_str = ", ".join(rec["tone_category"]) if isinstance(rec.get("tone_category"), list) else ""

        src_id = rec.get("source_id", "")
        if src_id not in source_counts:
            source_counts[src_id] = (rec.get("book_id", ""), int(rec.get("year", 0)), shelfmark, 0)
        b_id, yr_val, sh_val, cnt_val = source_counts[src_id]
        source_counts[src_id] = (b_id, yr_val, sh_val, cnt_val + 1)

        row_values = [
            row_idx - 1,
            rec.get("record_id", ""),
            src_id,
            b_id,
            rec.get("book_title", ""),
            yr_val,
            shelfmark,
            int(rec.get("pdf_page", 0)),
            rec.get("folio_label", ""),
            rec.get("canonical_section", ""),
            rec.get("entry_ref", ""),
            rec.get("hanzi", ""),
            rec.get("romanization", ""),
            rec.get("gloss", ""),
            rec.get("diplomatic_line", ""),
            rec.get("overlay_status", ""),
            rec.get("overlay_text") or "",
            rec.get("dhs_m4_status") or "",
            tone_str,
            rec.get("expanded_western") or "",
            rec.get("zh_gloss_plain") or "",
            chicago,
        ]
        is_zebra = (row_idx % 2) == 1
        for col_idx, val in enumerate(row_values, start=1):
            c = ws.cell(row=row_idx, column=col_idx, value=_sanitize_xlsx_val(val))
            c.font = body_font
            c.border = cell_border
            c.alignment = Alignment(vertical="top", wrap_text=True)
            if is_zebra:
                c.fill = zebra_fill

    ws.freeze_panes = "A2"
    last_col_letter = get_column_letter(len(headers))
    ws.auto_filter.ref = f"A1:{last_col_letter}{max(len(results) + 1, 1)}"

    # Sheet 2: Query Summary
    ws_sum = wb.create_sheet(title="Query Summary")
    ws_sum.column_dimensions["A"].width = 24
    ws_sum.column_dimensions["B"].width = 64
    ws_sum.column_dimensions["C"].width = 22
    ws_sum.column_dimensions["D"].width = 26
    ws_sum.column_dimensions["E"].width = 12

    q_meta = payload.get("query") or {}
    summary_rows: List[Tuple[str, Any]] = [
        ("backend", payload.get("backend", "")),
        ("total_matches", payload.get("total_matches", 0)),
        ("exported_rows", len(results)),
        ("hanzi", q_meta.get("hanzi") or ""),
        ("exact_hanzi", str(bool(q_meta.get("exact", False)))),
        ("rom", q_meta.get("rom") or ""),
        ("tailo", q_meta.get("tailo") or ""),
        (
            "tailo_candidates",
            json.dumps(q_meta.get("tailo_candidates"), ensure_ascii=False)
            if q_meta.get("tailo_candidates")
            else "",
        ),
        ("gloss", q_meta.get("gloss") or ""),
        ("source", q_meta.get("source") or ""),
        ("section", q_meta.get("section") or ""),
        ("year_range", q_meta.get("year_range") or ""),
        ("with_gloss", str(bool(q_meta.get("with_gloss", False)))),
        ("gloss_joined_count", payload.get("gloss_joined_count", 0)),
    ]

    for col_i, title in enumerate(("Parameter", "Value"), start=1):
        c = ws_sum.cell(row=1, column=col_i, value=title)
        c.fill = header_fill
        c.font = header_font
        c.border = cell_border
    for r_i, (k, v) in enumerate(summary_rows, start=2):
        ck = ws_sum.cell(row=r_i, column=1, value=k)
        cv = ws_sum.cell(row=r_i, column=2, value=_sanitize_xlsx_val(v))
        ck.font = Font(name="Calibri", size=10, bold=True)
        cv.font = body_font
        ck.border = cell_border
        cv.border = cell_border

    src_start = len(summary_rows) + 4
    for col_i, title in enumerate(("source_id", "book_id", "year", "shelfmark", "hits"), start=1):
        c = ws_sum.cell(row=src_start, column=col_i, value=title)
        c.fill = header_fill
        c.font = header_font
        c.border = cell_border
    for offset, (src_id, (b_id, yr_val, sh_val, cnt_val)) in enumerate(
        sorted(source_counts.items()), start=1
    ):
        for col_i, val in enumerate((src_id, b_id, yr_val, sh_val, cnt_val), start=1):
            c = ws_sum.cell(row=src_start + offset, column=col_i, value=_sanitize_xlsx_val(val))
            c.font = body_font
            c.border = cell_border

    out_path = Path(output_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(str(out_path))
    return out_path


def format_text_results(payload: Dict[str, Any]) -> str:
    lines: List[str] = [
        f"Matches: {payload['total_matches']} (showing {payload['returned']}, backend={payload['backend']})"
    ]
    for i, r in enumerate(payload["results"], start=1):
        folio = r["folio_label"] or "-"
        status = r["overlay_status"]
        cat = r.get("canonical_section") or "-"
        lines.append(
            f"[{i}] {r['source_id']} ({r['year_display']}) | p.{r['pdf_page']} | {folio} | "
            f"{r['entry_ref']} | section={cat} | status={status}"
        )
        lines.append(f"    Book: {r['book_title']}")
        lines.append(f"    Diplomatic: {r['diplomatic_line']}")
        if r.get("overlay_text"):
            lines.append(f"    Overlay ({status}): {r['overlay_text']}")
        if r.get("expanded_western"):
            lines.append(f"    Expanded Western: {r['expanded_western']}")
        if r.get("zh_gloss_plain"):
            conf = r.get("gloss_confidence") or "-"
            lines.append(f"    Plain-Chinese Gloss ({conf}): {r['zh_gloss_plain']}")
        if r.get("dhs_m4_status") and r.get("dhs_m4_status") != "v1_only":
            lines.append(f"    DHS M4 ({r['dhs_m4_status']}): {json.dumps(r.get('dhs_m4_resolution'), ensure_ascii=False)}")
        if r.get("tone_category"):
            lines.append(f"    DHS Tone (APPROVED_LOCKED): {', '.join(r['tone_category'])}")
    return "\n".join(lines)


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Full-corpus read-only indexer & v2 search CLI (1592-1838)."
    )
    parser.add_argument(
        "--build",
        action="store_true",
        help="Build corpus_index/corpus_manifest.json (v2.0.0) and CORPUS_INDEX_README.md (read-only).",
    )
    parser.add_argument(
        "--build-cache",
        action="store_true",
        help="When used with --build, also build local SQLite FTS5 cache at corpus_index/.cache/corpus_fts5.db.",
    )
    parser.add_argument("--db", type=Path, default=None, help="Optional SQLite FTS5 cache path.")
    parser.add_argument("--overlay", type=Path, default=DEFAULT_OVERLAY_PATH, help="Optional Wave 8 overlay JSONL path.")
    parser.add_argument(
        "--hanzi",
        type=str,
        default=None,
        help="Hanzi substring query (Trad/Simp/Historical Variant expansion ON by default; pass --exact to disable).",
    )
    parser.add_argument(
        "--hanzi-fuzzy",
        action="store_true",
        default=True,
        help="Enable Trad/Simp/Historical Variant Hanzi equivalence (enabled by default).",
    )
    parser.add_argument(
        "--exact",
        action="store_true",
        default=False,
        help="Opt out of Trad/Simp/Historical Variant Hanzi expansion (strict raw-ink matching).",
    )
    parser.add_argument("--rom", type=str, default=None, help="Romanization query (diacritic- & case-insensitive).")
    parser.add_argument(
        "--tailo",
        type=str,
        default=None,
        help="Modern Tâi-lô / POJ query auto-expanded into 17th-c. Spanish-Hokkien & Dyer spellings.",
    )
    parser.add_argument("--gloss", type=str, default=None, help="Spanish/Latin/English gloss query.")
    parser.add_argument(
        "--with-gloss",
        action="store_true",
        default=False,
        help="Lazily join derived plain-Chinese glosses (`derived_layers/spanish_latin_zh_glosses/*.jsonl`) on record_id.",
    )
    parser.add_argument(
        "--gloss-dir",
        type=Path,
        default=DEFAULT_GLOSS_DIR,
        help="Optional override directory for derived plain-Chinese gloss JSONLs.",
    )
    parser.add_argument("--source", type=str, default=None, help="Filter by book_id, source_id, or alias.")
    parser.add_argument(
        "--section",
        type=str,
        default=None,
        help=f"Filter by canonical section category ({', '.join(CANONICAL_SECTIONS)}).",
    )
    parser.add_argument("--year-range", type=str, default=None, help="Year range filter, e.g. 1592-1650.")
    parser.add_argument("--limit", type=int, default=25, help="Max results to return (0 = unlimited). Default: 25.")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")
    parser.add_argument("--export-xlsx", type=Path, default=None, help="Export query results to styled Excel (.xlsx).")
    parser.add_argument("--export-bibtex", type=Path, default=None, help="Export cited sources to BibTeX (.bib).")
    parser.add_argument("--export-chicago", type=Path, default=None, help="Export Chicago-style footnote citations.")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    if args.build:
        db_target = args.db or (DEFAULT_CACHE_DB_PATH if args.build_cache else None)
        manifest = build_manifest(
            repo_root=REPO_ROOT,
            manifest_path=DEFAULT_MANIFEST_PATH,
            readme_path=DEFAULT_README_PATH,
            overlay_path=args.overlay,
            db_path=db_target,
        )
        if args.as_json:
            print(json.dumps(manifest, ensure_ascii=False, indent=2))
        else:
            m4_info = manifest.get("dhs_v2_m4_integration", {})
            v2_info = manifest.get("search_engine_v2", {})
            print(
                f"Built corpus manifest v{manifest['schema_version']}: {manifest['book_count']} books, "
                f"{manifest['total_pages_indexed']} pages, "
                f"{manifest['total_records_indexed']} records "
                f"(overlay patches={manifest['overlay_patch_count']}, "
                f"dhs_m4_matched={m4_info.get('matched_dhs_records', 0)}, "
                f"dhs_tone_decoded={m4_info.get('tone_decoded_dhs_records', 0)}, "
                f"hanzi_variant_groups={v2_info.get('hanzi_variant_groups', 0)})."
            )
        return 0

    if not any([args.hanzi, args.rom, args.tailo, args.gloss, args.source, args.section, args.year_range]):
        parser.print_help()
        return 1

    yr = parse_year_range(args.year_range)
    sec_norm = normalize_section_filter(args.section)
    db_target = args.db
    if db_target is None and DEFAULT_CACHE_DB_PATH.exists():
        db_target = DEFAULT_CACHE_DB_PATH

    payload = search_corpus(
        repo_root=REPO_ROOT,
        hanzi=args.hanzi,
        rom=args.rom,
        gloss=args.gloss,
        source=args.source,
        year_range=yr,
        section=sec_norm,
        limit=args.limit,
        overlay_path=args.overlay,
        db_path=db_target,
        exact=args.exact,
        tailo=args.tailo,
        with_gloss=args.with_gloss,
        gloss_dir=args.gloss_dir,
    )

    exported_paths: Dict[str, str] = {}
    if args.export_xlsx is not None:
        exported_paths["xlsx"] = str(export_results_xlsx(payload, args.export_xlsx))
    if args.export_bibtex is not None:
        exported_paths["bibtex"] = str(export_results_bibtex(payload, args.export_bibtex))
    if args.export_chicago is not None:
        exported_paths["chicago"] = str(export_results_chicago(payload, args.export_chicago))

    if exported_paths:
        payload["exports"] = exported_paths

    if args.as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(format_text_results(payload))
        for fmt, pstr in exported_paths.items():
            print(f"Exported {fmt}: {pstr}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
