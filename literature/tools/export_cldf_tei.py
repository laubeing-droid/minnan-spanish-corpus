#!/usr/bin/env python3
"""Deterministic, zero-external-dependency CLDF 1.2 & TEI-XML (P5) exporter.

Reads `corpus_index/corpus_manifest.json`, the 18 sealed diplomatic corpus
sources (strictly read-only), and the non-destructive Wave 8 overlay patch
file (`docs/qa_cross_audit/wave8_overlay_patches.jsonl`), and emits:

  1. CLDF 1.2 Wordlist / Dictionary package (`exports/cldf/`):
       - `cldf-metadata.json` (Frictionless CSVW + CLDF 1.2 descriptor)
       - `languages.csv`      (6 historical/contact varieties with Glottocodes & coordinates)
       - `sources.bib`        (BibTeX entries for all 18 primary sources + shelfmarks)
       - `parameters.csv`     (normalized lexicographical concepts / headwords)
       - `forms.csv`          (attested historical forms preserving raw diplomatic ink
                               alongside optional Wave 8 overlay readings)
       - `README.md`

  2. TEI P5 XML package (`exports/tei/`):
       - `corpus_teiHeader.xml` (master `<teiCorpus>` header indexing all 18 works)
       - `<book_id>.xml`        (18 structured TEI P5 `<TEI>` files with `<app>/<rdg>/<lem>`
                                 Wave 8 critical apparatus, kept compact <= 15 MB total)
       - `README.md`

Design invariants:
  - Pure Python 3 standard library only (zero external dependencies).
  - Strictly read-only over raw sealed JSON/JSONL files and frozen manifests.
  - Never reads images, `_external_refs/`, or excluded local copyright drafts.
  - All outputs are deterministic, UTF-8 without BOM, and LF-only (`cr=0`).
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import corpus_search as cs  # noqa: E402


REPO_ROOT = cs.REPO_ROOT
DEFAULT_MANIFEST_PATH = cs.DEFAULT_MANIFEST_PATH
DEFAULT_OVERLAY_PATH = cs.DEFAULT_OVERLAY_PATH
DEFAULT_CLDF_DIR = REPO_ROOT / "exports" / "cldf"
DEFAULT_TEI_DIR = REPO_ROOT / "exports" / "tei"

TEI_NS = "http://www.tei-c.org/ns/1.0"
XML_NS = "http://www.w3.org/XML/1998/namespace"
ET.register_namespace("", TEI_NS)

MAX_TEI_TOTAL_BYTES = 14_500_000  # Keep exports/tei/ cleanly below 15 MB

CJK_RE = cs.CJK_RE
WHITESPACE_RE = re.compile(r"\s+")
PLACEHOLDER_FORMS = frozenset(
    {"", "[空]", "[无]", "[無]", "[缺]", "—", "-", "--", "N/A", "none", "null", "[blank]"}
)
FIELD_IDX_RE = re.compile(r"^([a-zA-Z0-9_]+)\[(\d+)\](?:\.([a-zA-Z0-9_]+))?$")
EDITORIAL_BRACKET_RE = re.compile(r"\[[^\]]*\]|〔[^〕]*〕|□+")
NON_ALNUM_RE = re.compile(r"[^a-z0-9]+")


@dataclass(frozen=True)
class LanguageSpec:
    lang_id: str
    name: str
    macroarea: str
    latitude: str
    longitude: str
    glottocode: str
    iso639p3: str
    variety_period: str
    description: str


LANGUAGES: Tuple[LanguageSpec, ...] = (
    LanguageSpec(
        lang_id="nan-x-zhangzhou-17c",
        name="Early Zhangzhou Hokkien (17th-18th c.)",
        macroarea="Eurasia",
        latitude="24.5130",
        longitude="117.6470",
        glottocode="minn1241",
        iso639p3="nan",
        variety_period="17th-18th c.",
        description="Early Modern Zhangzhou-based Southern Min (lengua Chio Chiu) recorded in Dominican dictionaries, grammars, and catechisms.",
    ),
    LanguageSpec(
        lang_id="nan-x-manila-16c",
        name="Manila Sangley Hokkien (late 16th-early 17th c.)",
        macroarea="Papunesia",
        latitude="14.5995",
        longitude="120.9842",
        glottocode="minn1241",
        iso639p3="nan",
        variety_period="1592-1620s",
        description="Manila Parian Sangley Hokkien contact variety attested in early Chinese-Spanish vocabularies, woodblock imprints, and secular manuscripts.",
    ),
    LanguageSpec(
        lang_id="cmn-x-guanhua-17c",
        name="Late-Ming / Early-Qing Guanhua Mandarin (17th-18th c.)",
        macroarea="Eurasia",
        latitude="32.0603",
        longitude="118.7969",
        glottocode="mand1415",
        iso639p3="cmn",
        variety_period="1626-1730",
        description="Late-Ming and Early-Qing Southern Guanhua (Nanjing-based koiné) recorded in Dominican Mandarin lexicons, grammars, and DHS column R.",
    ),
    LanguageSpec(
        lang_id="nan-x-zhangzhou-1838",
        name="1838 Zhangzhou Hokkien (Dyer, Malacca)",
        macroarea="Eurasia",
        latitude="2.1896",
        longitude="102.2501",
        glottocode="minn1241",
        iso639p3="nan",
        variety_period="1838",
        description="Early 19th-century Zhangzhou-based Hokkien variety documented in Samuel Dyer's 1838 Malacca vocabulary and tone treatise.",
    ),
    LanguageSpec(
        lang_id="spa-x-17c",
        name="Early Modern Spanish (Golden Age / Manila Dominican)",
        macroarea="Eurasia",
        latitude="40.4168",
        longitude="-3.7038",
        glottocode="stan1288",
        iso639p3="spa",
        variety_period="1592-1720",
        description="Golden Age Castilian Spanish headwords, grammatical metalanguage, and translations in the Manila Dominican corpus.",
    ),
    LanguageSpec(
        lang_id="lat-x-18c",
        name="Neo-Latin (17th-18th c. Sinological & Missionary)",
        macroarea="Eurasia",
        latitude="41.9028",
        longitude="12.4964",
        glottocode="lati1261",
        iso639p3="lat",
        variety_period="1643-1730",
        description="Early Modern scholarly and missionary Neo-Latin glosses and grammatical descriptions in Bayer's Museum Sinicum and Diaz's Berlin manuscript.",
    ),
)


@dataclass(frozen=True)
class SourceBibSpec:
    book_id: str
    bib_key: str
    entry_type: str
    author: str
    title: str
    year: str
    year_sort: int
    institution: str
    shelfmark: str
    place: str
    medium: str
    primary_lang_id: str
    note: str


SOURCE_BIBS: Dict[str, SourceBibSpec] = {
    "01_DHS_Hispanico_Sinicum": SourceBibSpec(
        book_id="01_DHS_Hispanico_Sinicum",
        bib_key="dhs1626",
        entry_type="misc",
        author="{Dominican Missionaries in Manila}",
        title="{Dictionario Hisp\\'anico Sinicum}",
        year="1626--1642",
        year_sort=1626,
        institution="Archivo de la Universidad de Santo Tom\\'as (AUST), Manila",
        shelfmark="Libros, Tomo 215",
        place="Manila",
        medium="Manuscript dictionary (4-column Spanish, Hanzi, Hokkien, Mandarin)",
        primary_lang_id="nan-x-zhangzhou-17c",
        note="Archival manuscript at AUST Manila, Libros Tomo 215; diplomatic blind-read transcription (1,103 sealed pages).",
    ),
    "02_UB_Ms1027": SourceBibSpec(
        book_id="02_UB_Ms1027",
        bib_key="ub1027",
        entry_type="misc",
        author="Man{\\c c}ano, Melchor de and {Dominican Missionaries in Manila}",
        title="{Arte de la Lengua Chio Chiu}",
        year="1620",
        year_sort=1620,
        institution="CRAI Biblioteca de Fons Antic, Universitat de Barcelona",
        shelfmark="Ms. 1027",
        place="Manila",
        medium="Manuscript grammar of Zhangzhou Hokkien",
        primary_lang_id="nan-x-zhangzhou-17c",
        note="CRAI Universitat de Barcelona Ms. 1027; earliest surviving systematic grammar of Zhangzhou Hokkien (122 pages).",
    ),
    "22_AUST_Tomo211": SourceBibSpec(
        book_id="22_AUST_Tomo211",
        bib_key="aust211",
        entry_type="misc",
        author="{Dominican Missionaries in Manila}",
        title="{Fragmentos de Doctrina Cristiana en Lengua Chio Chiu y Arte de la Lengua Sangley}",
        year="1716--1720",
        year_sort=1716,
        institution="Archivo de la Universidad de Santo Tom\\'as (AUST), Manila",
        shelfmark="Folletos, Tomo 211",
        place="Manila",
        medium="Manuscript fragments (catechism and grammar leaves)",
        primary_lang_id="nan-x-zhangzhou-17c",
        note="AUST Manila Folletos Tomo 211; Hokkien Catholic catechism and Sangley grammatical fragments (10 pages).",
    ),
    "20_Angelica_Ms60": SourceBibSpec(
        book_id="20_Angelica_Ms60",
        bib_key="angelica60",
        entry_type="misc",
        author="Chirino, Pedro and {Manila Sangley Scribes}",
        title="{Dictionarium Sino-Hispanicum (Rome Copy)}",
        year="1604",
        year_sort=1604,
        institution="Biblioteca Angelica, Rome",
        shelfmark="Mss. Fondo Antico 60",
        place="Manila",
        medium="Manuscript Hokkien-Spanish vocabulary with Hanzi",
        primary_lang_id="nan-x-manila-16c",
        note="Biblioteca Angelica Rome Ms. 60; parallel witness to BnF Chinois 9276 (169 pages).",
    ),
    "19_BnF_Chinois9276": SourceBibSpec(
        book_id="19_BnF_Chinois9276",
        bib_key="bnf9276",
        entry_type="misc",
        author="{Manila Dominican / Jesuit Workshop}",
        title="{Dictionarium Sino-Hispanicum (Paris Copy)}",
        year="1604",
        year_sort=1604,
        institution="Biblioth\\`eque nationale de France, Paris",
        shelfmark="Chinois 9276",
        place="Manila",
        medium="Manuscript Hokkien-Spanish vocabulary (romanization and Spanish glosses)",
        primary_lang_id="nan-x-manila-16c",
        note="BnF Paris Chinois 9276; Hanzi-free parallel witness to Biblioteca Angelica Ms. 60 (178 pages).",
    ),
    "HAB_14vols": SourceBibSpec(
        book_id="HAB_14vols",
        bib_key="hab91_2",
        entry_type="misc",
        author="{Manila Sangley Community Scribes}",
        title="{Manila Chinese Manuscripts (14 Volumes)}",
        year="1600--1625",
        year_sort=1600,
        institution="Herzog August Bibliothek (HAB), Wolfenb\\\"uttel",
        shelfmark="Cod. Guelf. 91.2 Extrav. 01--14",
        place="Manila",
        medium="Manuscripts (bilingual glossaries, contracts, letters, literary texts)",
        primary_lang_id="nan-x-manila-16c",
        note="HAB Wolfenbuettel Cod. Guelf. 91.2 Extrav. vols. 01-14; secular Sangley Chinese manuscripts (461 pages).",
    ),
    "18_BNE_R33396": SourceBibSpec(
        book_id="18_BNE_R33396",
        bib_key="cobo1593",
        entry_type="book",
        author="Cobo, Juan",
        title="{Bian zhengjiao zhenchuan shilu (Apolog\\'ia de la verdadera religi\\'on)}",
        year="1593",
        year_sort=1593,
        institution="Biblioteca Nacional de Espa\\~na (BNE), Madrid",
        shelfmark="R/33396",
        place="Manila (Pari\\'an)",
        medium="Xylographic woodblock print (Pedro de Vera press)",
        primary_lang_id="nan-x-manila-16c",
        note="BNE Madrid R/33396; earliest surviving Chinese woodblock book printed in the Philippines (164 pages).",
    ),
    "17_BNE_MSS6040": SourceBibSpec(
        book_id="17_BNE_MSS6040",
        bib_key="cobo1592",
        entry_type="misc",
        author="Cobo, Juan",
        title="{Beng Sim Po Cam (Espejo rico del claro coraz\\'on)}",
        year="1592",
        year_sort=1592,
        institution="Biblioteca Nacional de Espa\\~na (BNE), Madrid",
        shelfmark="MSS/6040",
        place="Manila",
        medium="Bilingual Chinese-Spanish manuscript translation",
        primary_lang_id="spa-x-17c",
        note="BNE Madrid MSS/6040; earliest known translation of a Chinese classic into a European language (315 pages).",
    ),
    "21_ONB_Sin282A_131DA152": SourceBibSpec(
        book_id="21_ONB_Sin282A_131DA152",
        bib_key="nieva1606",
        entry_type="book",
        author="Nieva, Domingo de",
        title="{Xinkan Liaoshi Zhengjiao Bianlan (Memorial de la vida christiana en lengua china)}",
        year="1606",
        year_sort=1606,
        institution="\\\"Osterreichische Nationalbibliothek (\\\"ONB), Vienna",
        shelfmark="Sin 282-A (131DA152)",
        place="Binondo, Manila",
        medium="Xylographic woodblock print (Pedro de Vera press)",
        primary_lang_id="nan-x-manila-16c",
        note="ONB Vienna Sin 282-A; Chinese adaptation of Luis de Granada's Memorial with Hokkien phonetic transliterations (559 pages).",
    ),
    "B02_ONB_101F7281": SourceBibSpec(
        book_id="B02_ONB_101F7281",
        bib_key="mayor1607",
        entry_type="book",
        author="Mayor, Tom\\'as",
        title="{Xinkan Gewu Qiongli Bianlan (S\\'imbolo de la fe en lengua y letra china)}",
        year="1607",
        year_sort=1607,
        institution="\\\"Osterreichische Nationalbibliothek (\\\"ONB), Vienna",
        shelfmark="101.F.7281",
        place="Binondo, Manila",
        medium="Xylographic woodblock print (Pedro de Vera press)",
        primary_lang_id="nan-x-manila-16c",
        note="ONB Vienna 101.F.7281; third volume of the Manila Pedro de Vera Chinese woodblock trilogy (677 pages).",
    ),
    "B03_BAV_RiservaV73_1593": SourceBibSpec(
        book_id="B03_BAV_RiservaV73_1593",
        bib_key="doctrina1593",
        entry_type="book",
        author="{Dominican Missionaries in Manila (Keng Yong press)}",
        title="{Doctrina Christiana en letra y lengua China (1593 汉文《基督教教義》)}",
        year="1593",
        year_sort=1593,
        institution="Biblioteca Apostolica Vaticana (via 1951 UST Press facsimile)",
        shelfmark="BAV Riserva.V.73",
        place="Manila (Pari\\'an)",
        medium="Xylographic woodblock print (Keng Yong press, Pari\\'an of Manila)",
        primary_lang_id="nan-x-manila-16c",
        note="Biblioteca Apostolica Vaticana Riserva.V.73 (via 1951 UST Press facsimile); earliest surviving Hokkien vernacular Catholic catechism woodblock print (62 pages).",
    ),
    "B05_AUST_Tomo214Bis": SourceBibSpec(
        book_id="B05_AUST_Tomo214Bis",
        bib_key="aust214bis",
        entry_type="misc",
        author="{Dominican Missionaries in Fujian and Manila}",
        title="{Vocabulario Espa\\~nol-Chino del dialecto de Emuy con letras romanas}",
        year="1650--1850",
        year_sort=1650,
        institution="Archivo de la Universidad de Santo Tom\\'as (AUST), Manila",
        shelfmark="Tomo 214 Bis",
        place="Manila / Fujian",
        medium="Manuscript Spanish-Hokkien romanized vocabulary",
        primary_lang_id="nan-x-zhangzhou-17c",
        note="AUST Manila Tomo 214 Bis; Spanish-to-Hokkien romanized vocabulary (10 pages).",
    ),
    "B06_AUST_Tomo216": SourceBibSpec(
        book_id="B06_AUST_Tomo216",
        bib_key="aust216",
        entry_type="misc",
        author="{Dominican Missionaries in Fujian and Manila}",
        title="{Vocabulario de la Lengua Espa\\~nola y China (AUST Libros Tomo 216, 20p sample; cf. D\\\"ohla 2025 VLEC Libros 216 [214 bis])}",
        year="1650--1850",
        year_sort=1650,
        institution="Archivo de la Universidad de Santo Tom\\'as (AUST), Manila",
        shelfmark="Libros, Tomo 216",
        place="Manila / Fujian",
        medium="Manuscript Spanish-Hokkien romanized vocabulary (20p sample)",
        primary_lang_id="nan-x-zhangzhou-17c",
        note="AUST Manila Libros Tomo 216; Spanish-to-Hokkien romanized vocabulary (20p sample; cf. D\\\"ohla 2025 VLEC Libros 216 [214 bis]).",
    ),
    "B08_Bayer_1730_v1": SourceBibSpec(
        book_id="B08_Bayer_1730_v1",
        bib_key="bayer1730v1",
        entry_type="book",
        author="Bayer, Theophilus Siegfried",
        title="{Museum Sinicum, in quo Sinicae linguae et litteraturae ratio explicatur, Vol. 1}",
        year="1730",
        year_sort=1730,
        institution="Typographia Academiae Imperatoriae, St. Petersburg",
        shelfmark="1730 Print, Vol. 1",
        place="St. Petersburg",
        medium="Printed Latin sinological treatise with Mandarin and Hokkien (Chincheo) examples",
        primary_lang_id="lat-x-18c",
        note="St. Petersburg 1730 first edition, Vol. 1; includes Grammatica Sinica and Chincheo Hokkien materials (402 pages).",
    ),
    "B08_Bayer_1730_v2": SourceBibSpec(
        book_id="B08_Bayer_1730_v2",
        bib_key="bayer1730v2",
        entry_type="book",
        author="Bayer, Theophilus Siegfried",
        title="{Museum Sinicum, in quo Sinicae linguae et litteraturae ratio explicatur, Vol. 2}",
        year="1730",
        year_sort=1730,
        institution="Typographia Academiae Imperatoriae, St. Petersburg",
        shelfmark="1730 Print, Vol. 2",
        place="St. Petersburg",
        medium="Printed Latin sinological lexicon and treatises",
        primary_lang_id="lat-x-18c",
        note="St. Petersburg 1730 first edition, Vol. 2; includes Lexicon Sinicum and Diatribae Sinicae (410 pages).",
    ),
    "B09_Diaz_1643_Leiden": SourceBibSpec(
        book_id="B09_Diaz_1643_Leiden",
        bib_key="diaz1643leiden",
        entry_type="misc",
        author="D\\'iaz, Francisco",
        title="{Vocabulario de letra China con la explicacion Castellana (Leiden Manuscript)}",
        year="1643",
        year_sort=1643,
        institution="Leiden University Libraries",
        shelfmark="Acad. 229",
        place="Fujian / Manila",
        medium="Manuscript Mandarin-Spanish dictionary",
        primary_lang_id="cmn-x-guanhua-17c",
        note="Leiden University Libraries Acad. 229; Late-Ming Guanhua Mandarin-Spanish dictionary (251 pages).",
    ),
    "B09_Diaz_1643_SBB": SourceBibSpec(
        book_id="B09_Diaz_1643_SBB",
        bib_key="diaz1643sbb",
        entry_type="misc",
        author="D\\'iaz, Francisco",
        title="{Vocabulario de letra China con la explicacion Castellana (Berlin SBB Manuscript)}",
        year="1643",
        year_sort=1643,
        institution="Staatsbibliothek zu Berlin -- Preu{\\ss}ischer Kulturbesitz",
        shelfmark="Ms. Sin. 13 (PPN3358707539)",
        place="Fujian / Manila",
        medium="Manuscript Mandarin-Spanish dictionary with Neo-Latin interlinear glosses",
        primary_lang_id="cmn-x-guanhua-17c",
        note="Staatsbibliothek zu Berlin Ms. Sin. 13; parallel witness to Leiden Acad. 229 with Latin annotations (612 pages).",
    ),
    "B10_Varo_1703": SourceBibSpec(
        book_id="B10_Varo_1703",
        bib_key="varo1703",
        entry_type="book",
        author="Varo, Francisco",
        title="{Arte de la lengua Mandarina}",
        year="1703",
        year_sort=1703,
        institution="Canton Woodblock Edition (ed. Pedro de la Pi\\~nuela)",
        shelfmark="Canton 1703 Print",
        place="Canton (Guangzhou)",
        medium="Xylographic woodblock print grammar of Guanhua Mandarin",
        primary_lang_id="cmn-x-guanhua-17c",
        note="Canton 1703 first printed grammar of Mandarin Chinese in a European language (147 pages).",
    ),
    "B12_Dyer_1838": SourceBibSpec(
        book_id="B12_Dyer_1838",
        bib_key="dyer1838",
        entry_type="book",
        author="Dyer, Samuel",
        title="{A Vocabulary of the Hok-k\\\"e\\`en Dialect as Spoken in the County of Tsheang-tshew, to Which Is Prefixed a Treatise on the Hok-k\\\"e\\`en Tones}",
        year="1838",
        year_sort=1838,
        institution="Anglo-Chinese College Press, Malacca",
        shelfmark="Malacca 1838 Print",
        place="Malacca",
        medium="Printed English-Zhangzhou Hokkien vocabulary and tone treatise",
        primary_lang_id="nan-x-zhangzhou-1838",
        note="Anglo-Chinese College Press, Malacca 1838; early 19th-century Zhangzhou Hokkien benchmark (81 pages).",
    ),
}

DYER_NON_LEXICAL_SECTIONS = frozenset(
    {"cover", "title_page", "introduction", "introduction_and_treatise_start"}
)


def write_utf8_lf(path: Path, text: str) -> int:
    """Write UTF-8 (no BOM) with strictly LF line endings and return byte size."""
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    data = normalized.encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return len(data)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def clean_single_line(text: str) -> str:
    """Collapse newlines/tabs to single spaces without altering diplomatic tokens."""
    if not text:
        return ""
    return WHITESPACE_RE.sub(" ", text).strip()


def is_placeholder(val: str) -> bool:
    s = clean_single_line(val)
    return s in PLACEHOLDER_FORMS


def sanitize_xml_text(text: str) -> str:
    """Strip XML 1.0 illegal control characters while preserving Unicode text."""
    if not text:
        return ""
    out: List[str] = []
    for ch in text:
        cp = ord(ch)
        if cp in (0x9, 0xA, 0xD) or (0x20 <= cp <= 0xD7FF) or (0xE000 <= cp <= 0xFFFD) or (0x10000 <= cp <= 0x10FFFF):
            out.append(ch)
    return "".join(out)


def sanitize_id_token(text: str) -> str:
    """Return a strict CLDF ID token matching ^[A-Za-z0-9_-]+$."""
    token = re.sub(r"[^A-Za-z0-9_\-]", "_", text)
    token = re.sub(r"_+", "_", token).strip("_")
    return token or "id"


def clean_hanzi_headword(hanzi: str) -> str:
    """Extract clean CJK characters suitable for a lexicographical headword."""
    if not hanzi:
        return ""
    cleaned = EDITORIAL_BRACKET_RE.sub("", hanzi)
    chars = CJK_RE.findall(cleaned)
    return "".join(chars)


def normalize_concept_gloss(gloss: str) -> Tuple[str, str]:
    """Extract a clean primary gloss display string and normalized slug key."""
    if not gloss:
        return "", ""
    # Split on major clause separators to isolate primary headword gloss
    first = re.split(r"\s*[|;=]\s*|\s+/\s+", gloss, maxsplit=1)[0].strip()
    first = re.sub(r"^[\-\.,:\s]+|[\-\.,:\s]+$", "", first)
    if len(first) > 96:
        first = first[:96].rsplit(" ", 1)[0].strip() or first[:96]
    norm = cs.normalize_latin(first)
    slug = NON_ALNUM_RE.sub("_", norm).strip("_")
    return first, slug


class ParameterRegistry:
    """Deterministic registry mapping concepts/headwords to CLDF Parameter_IDs."""

    def __init__(self) -> None:
        self._by_key: Dict[str, str] = {}
        self._rows: Dict[str, Dict[str, str]] = {}

    def register(self, hanzi: str, gloss: str, fallback_form: str) -> str:
        hz = clean_hanzi_headword(hanzi)
        gl_disp, gl_slug = normalize_concept_gloss(gloss)

        if hz and len(hz) <= 8:
            key = f"hz:{hz}"
            if key not in self._by_key:
                digest = hashlib.sha1(key.encode("utf-8")).hexdigest()[:10]
                codepoints = "_".join(f"{ord(c):X}" for c in hz[:3])
                pid = sanitize_id_token(f"P_HZ_{codepoints}_{digest[:6]}")
                self._by_key[key] = pid
                self._rows[pid] = {
                    "ID": pid,
                    "Name": hz if not gl_disp else f"{hz} ({gl_disp[:48]})",
                    "Description": f"Hanzi headword concept: {hz}",
                    "Concepticon_ID": "",
                    "Hanzi_Headword": hz,
                    "Primary_Gloss": gl_disp,
                    "Concept_Kind": "hanzi_headword",
                }
            else:
                pid = self._by_key[key]
                if not self._rows[pid]["Primary_Gloss"] and gl_disp:
                    self._rows[pid]["Primary_Gloss"] = gl_disp
                    self._rows[pid]["Name"] = f"{hz} ({gl_disp[:48]})"
            return self._by_key[key]

        if gl_slug:
            key = f"gl:{gl_slug}"
            if key not in self._by_key:
                digest = hashlib.sha1(key.encode("utf-8")).hexdigest()[:10]
                prefix = gl_slug[:24]
                pid = sanitize_id_token(f"P_GL_{prefix}_{digest[:6]}")
                self._by_key[key] = pid
                self._rows[pid] = {
                    "ID": pid,
                    "Name": gl_disp or gl_slug,
                    "Description": f"Lexical gloss concept: {gl_disp or gl_slug}",
                    "Concepticon_ID": "",
                    "Hanzi_Headword": hz[:16] if hz else "",
                    "Primary_Gloss": gl_disp,
                    "Concept_Kind": "gloss_headword",
                }
            return self._by_key[key]

        fm_norm = NON_ALNUM_RE.sub("_", cs.normalize_latin(fallback_form)).strip("_") or "form"
        key = f"fm:{fm_norm}"
        if key not in self._by_key:
            digest = hashlib.sha1(key.encode("utf-8")).hexdigest()[:10]
            pid = sanitize_id_token(f"P_FM_{fm_norm[:24]}_{digest[:6]}")
            self._by_key[key] = pid
            self._rows[pid] = {
                "ID": pid,
                "Name": clean_single_line(fallback_form)[:64] or fm_norm,
                "Description": "Attested unglossed historical form headword",
                "Concepticon_ID": "",
                "Hanzi_Headword": hz[:16] if hz else "",
                "Primary_Gloss": "",
                "Concept_Kind": "form_headword",
            }
        return self._by_key[key]

    def rows(self) -> List[Dict[str, str]]:
        return [self._rows[k] for k in sorted(self._rows.keys())]


def load_overlay_index(
    overlay_path: Optional[Path],
) -> Tuple[Dict[str, List[Dict[str, Any]]], Dict[Tuple[str, int], List[Dict[str, Any]]], Dict[str, int]]:
    """Load Wave 8 overlay patches with strict A02 exact-record binding enforcement.

    Returns `(bound_by_record_id, legacy_by_page, stats)`:
      - Any patch with `binding_status` present and `!= "EXACT_UNIQUE_BOUND"` is
        strictly REFUSED (zero ambiguous overlays).
      - Bound patches with `target_record_id` / `record_id` are keyed strictly by
        exact `record_id` (no page-level fuzzy matching).
      - `legacy_by_page` is populated ONLY for synthetic/legacy patches lacking
        both `binding_status` and `target_record_id`.
    """
    by_record: Dict[str, List[Dict[str, Any]]] = {}
    legacy_by_page: Dict[Tuple[str, int], List[Dict[str, Any]]] = {}
    stats: Dict[str, int] = {
        "total_patches": 0,
        "exact_unique_bound": 0,
        "ambiguous_unbound_refused": 0,
    }
    if not overlay_path or not overlay_path.exists():
        return by_record, legacy_by_page, stats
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
                stats["ambiguous_unbound_refused"] += 1
                continue
            target_rid = cs._clean_str(obj.get("target_record_id") or obj.get("record_id"))
            if target_rid:
                stats["exact_unique_bound"] += 1
                by_record.setdefault(target_rid, []).append(obj)
                continue
            src = cs._clean_str(obj.get("source_id") or obj.get("book_id"))
            pg = obj.get("pdf_page")
            if src and pg is not None and bstatus is None:
                legacy_by_page.setdefault((src, int(pg)), []).append(obj)
            else:
                stats["ambiguous_unbound_refused"] += 1
    return by_record, legacy_by_page, stats


def _entry_ref_for_dict_entry(ent: Dict[str, Any], idx1: int, seen_refs: Dict[str, int]) -> str:
    """Compute exact A01 canonical entry_ref matching corpus_search.extract_page_records."""
    col_val = cs._clean_str(ent.get("col"))
    row_val = cs._clean_str(ent.get("row"))
    pos_val = cs._clean_str(ent.get("pos"))
    row_idx_val = cs._clean_str(ent.get("row_idx"))
    if col_val and row_val:
        ref = f"c{col_val}:r{row_val}:e{idx1}"
    elif pos_val:
        ref = f"entry:{pos_val}"
    elif row_idx_val:
        ref = f"entry:{row_idx_val}"
    elif row_val:
        ref = f"entry:{row_val}"
    else:
        ref = f"entry:{idx1}"
    if ref in seen_refs:
        seen_refs[ref] += 1
        return f"{ref}:e{seen_refs[ref]}"
    seen_refs[ref] = 1
    return ref


def match_patches_for_record(
    record_id: str,
    bound_by_record: Dict[str, List[Dict[str, Any]]],
    page_legacy_patches: Sequence[Dict[str, Any]],
    entry_idx_0: Optional[int],
    field_hints: Sequence[str],
    haystacks: Sequence[str],
) -> List[Dict[str, Any]]:
    """Match exact-record-bound Wave 8 patches (A02) with legacy synthetic fallback."""
    bound = bound_by_record.get(record_id)
    if bound:
        matched: List[Dict[str, Any]] = []
        for patch in bound:
            f_expr = cs._clean_str(patch.get("target_field") or patch.get("field"))
            m = FIELD_IDX_RE.match(f_expr)
            sub_f = (m.group(3) or m.group(1)) if m else f_expr
            if field_hints and sub_f and sub_f not in field_hints:
                # For multi-column records (e.g. DHS L/M/R), attach column-specific patch only to its column
                if sub_f in ("source_L", "source_M", "source_R"):
                    continue
            matched.append(patch)
        return matched
    if page_legacy_patches:
        return match_patches_for_entry(page_legacy_patches, entry_idx_0, field_hints, haystacks)
    return []


def match_patches_for_entry(
    page_patches: Sequence[Dict[str, Any]],
    entry_idx_0: Optional[int],
    field_hints: Sequence[str],
    haystacks: Sequence[str],
) -> List[Dict[str, Any]]:
    """Deterministically match page-level Wave 8 patches to a specific entry/form."""
    if not page_patches:
        return []
    joined_hay = " | ".join(h for h in haystacks if h)
    joined_hz = cs.normalize_hanzi(joined_hay)
    joined_lat = cs.normalize_latin(joined_hay)
    matched: List[Dict[str, Any]] = []

    for patch in page_patches:
        field_expr = cs._clean_str(patch.get("field"))
        old_text = cs._clean_str(patch.get("old_text"))
        m = FIELD_IDX_RE.match(field_expr)
        if m:
            container, idx_str, sub_field = m.group(1), m.group(2), m.group(3) or ""
            p_idx = int(idx_str)
            if entry_idx_0 is not None and p_idx != entry_idx_0:
                continue
            if field_hints:
                if sub_field:
                    if sub_field not in field_hints:
                        continue
                elif container not in field_hints:
                    continue
            matched.append(patch)
            continue

        if field_hints and field_expr and field_expr not in field_hints:
            continue

        if not old_text:
            continue
        if old_text in joined_hay:
            matched.append(patch)
            continue
        old_hz = cs.normalize_hanzi(old_text)
        if old_hz and CJK_RE.search(old_hz) and old_hz in joined_hz:
            matched.append(patch)
            continue
        old_lat = cs.normalize_latin(old_text)
        if old_lat and len(old_lat) >= 2 and old_lat in joined_lat:
            matched.append(patch)
            continue
    return matched


def compute_overlay_fields(
    raw_form: str,
    matched_patches: Sequence[Dict[str, Any]],
) -> Tuple[str, str, str]:
    """Compute (overlay_form, verdict_status, patch_ids) without mutating raw_form."""
    if not matched_patches:
        return "", "raw", ""
    statuses = [cs._clean_str(p.get("status") or p.get("overlay_status")) or "OVERLAID" for p in matched_patches]
    # Prioritize CORRECTED > VERIFIED_ILLEGIBLE > VERIFIED_VARIANT
    if "CORRECTED" in statuses:
        verdict = "CORRECTED"
    elif "VERIFIED_ILLEGIBLE" in statuses:
        verdict = "VERIFIED_ILLEGIBLE"
    else:
        verdict = statuses[0]

    patch_ids = cs._join_nonempty([cs._clean_str(p.get("patch_id") or p.get("id")) for p in matched_patches], sep=";")
    overlay_candidates: List[str] = []
    for p in matched_patches:
        field_expr = cs._clean_str(p.get("field"))
        old_t = cs._clean_str(p.get("old_text"))
        new_t = cs._clean_str(
            p.get("new_text") or p.get("overlay_text") or p.get("corrected_text") or p.get("patched_text")
        )
        if not new_t:
            continue
        if field_expr == "hanzi" or field_expr.endswith(".hanzi"):
            overlay_candidates.append(f"[hanzi] {new_t}")
        elif "gloss" in field_expr:
            overlay_candidates.append(f"[gloss] {new_t}")
        elif old_t and old_t in raw_form and old_t != new_t:
            overlay_candidates.append(raw_form.replace(old_t, new_t, 1))
        else:
            overlay_candidates.append(new_t)
    overlay_form = cs._join_nonempty(overlay_candidates, sep=" ; ")
    return clean_single_line(overlay_form), verdict, patch_ids


def format_page_coord(pdf_page: int, folio_label: str) -> str:
    base = f"p{pdf_page:04d}"
    fl = clean_single_line(folio_label)
    if fl and fl.lower() != base.lower() and fl != f"p. {pdf_page}":
        return f"{base} ({fl[:48]})"
    return base


def extract_cldf_forms(
    repo_root: Path,
    registry: Sequence[cs.BookSpec],
    bound_by_record: Dict[str, List[Dict[str, Any]]],
    legacy_by_page: Dict[Tuple[str, int], List[Dict[str, Any]]],
    param_reg: ParameterRegistry,
) -> List[Dict[str, str]]:
    """Extract CLDF forms.csv rows across the lexicographical & grammatical books."""
    rows: List[Dict[str, str]] = []
    used_ids: Dict[str, int] = {}
    seen_spanish_lemmas: set[Tuple[str, str]] = set()

    def next_unique_id(base: str) -> str:
        clean = sanitize_id_token(base)
        cnt = used_ids.get(clean, 0) + 1
        used_ids[clean] = cnt
        return clean if cnt == 1 else f"{clean}_{cnt}"

    def add_form(
        row_id_base: str,
        record_id: str,
        lang_id: str,
        raw_form: str,
        hanzi: str,
        gloss: str,
        bib_key: str,
        page_coord: str,
        matched_patches: Sequence[Dict[str, Any]],
    ) -> None:
        form_clean = clean_single_line(raw_form)
        if not form_clean or is_placeholder(form_clean):
            return
        hz_clean = "" if is_placeholder(hanzi) else clean_single_line(hanzi)
        gl_clean = "" if is_placeholder(gloss) else clean_single_line(gloss)
        overlay_form, verdict, patch_ids = compute_overlay_fields(form_clean, matched_patches)
        param_id = param_reg.register(hz_clean, gl_clean, form_clean)
        rows.append(
            {
                "ID": next_unique_id(row_id_base),
                "Record_ID": record_id,
                "Language_ID": lang_id,
                "Parameter_ID": param_id,
                "Form": form_clean,
                "Overlay_Form": overlay_form,
                "Hanzi": hz_clean,
                "Gloss": gl_clean,
                "Source": bib_key,
                "Page": page_coord,
                "Verdict_Status": verdict,
                "Overlay_Patch_ID": patch_ids,
            }
        )

    for spec in registry:
        bib = SOURCE_BIBS.get(spec.book_id)
        if bib is None:
            continue
        bib_key = bib.bib_key

        for _rel, page in cs.iter_book_pages(spec, repo_root):
            source_id = cs._clean_str(page.get("source_id")) or spec.book_id
            try:
                pdf_page = int(page.get("pdf_page", 0))
            except (TypeError, ValueError):
                pdf_page = 0
            folio_label = cs._extract_folio_label(page)
            page_coord = format_page_coord(pdf_page, folio_label)
            page_patches = (
                legacy_by_page.get((source_id, pdf_page))
                or legacy_by_page.get((spec.book_id, pdf_page))
                or []
            )

            # 1. 01_DHS_Hispanico_Sinicum (L=Spanish, H=Hanzi, M=Zhangzhou Hokkien, R=Guanhua Mandarin)
            if spec.format_kind == "dhs_json":
                for idx0, ent in enumerate(page.get("entries") or []):
                    if not isinstance(ent, dict):
                        continue
                    pos = ent.get("position", idx0 + 1)
                    rec_id = f"{source_id}:p{pdf_page:04d}:pos:{pos}"
                    src_l = cs._clean_str(ent.get("source_L"))
                    src_h = cs._clean_str(ent.get("source_H"))
                    src_m = cs._clean_str(ent.get("source_M"))
                    src_r = cs._clean_str(ent.get("source_R"))

                    if not is_placeholder(src_m):
                        mp = match_patches_for_record(
                            rec_id, bound_by_record, page_patches, idx0, ("entries", "source_M", "source_H"), (src_m, src_h, src_l)
                        )
                        add_form(
                            f"F_{bib_key}_p{pdf_page:04d}_pos{pos}_m",
                            rec_id,
                            "nan-x-zhangzhou-17c",
                            src_m,
                            src_h,
                            src_l,
                            bib_key,
                            page_coord,
                            mp,
                        )
                    if not is_placeholder(src_r):
                        mp_r = match_patches_for_record(
                            rec_id, bound_by_record, page_patches, idx0, ("entries", "source_R"), (src_r, src_h, src_l)
                        )
                        add_form(
                            f"F_{bib_key}_p{pdf_page:04d}_pos{pos}_r",
                            rec_id,
                            "cmn-x-guanhua-17c",
                            src_r,
                            src_h,
                            src_l,
                            bib_key,
                            page_coord,
                            mp_r,
                        )
                    # Canonical deduplicated Early Modern Spanish headwords (spa-x-17c)
                    if not is_placeholder(src_l):
                        norm_l = cs.normalize_latin(src_l)
                        if norm_l and (bib_key, norm_l) not in seen_spanish_lemmas:
                            seen_spanish_lemmas.add((bib_key, norm_l))
                            gloss_pair = cs._join_nonempty(
                                [
                                    "" if is_placeholder(src_m) else src_m,
                                    "" if is_placeholder(src_r) else f"Mand: {src_r}",
                                ],
                                sep=" ; ",
                            )
                            mp_l = match_patches_for_record(
                                rec_id, bound_by_record, page_patches, idx0, ("entries", "source_L"), (src_l,)
                            )
                            add_form(
                                f"F_{bib_key}_p{pdf_page:04d}_pos{pos}_es",
                                rec_id,
                                "spa-x-17c",
                                src_l,
                                src_h,
                                gloss_pair or src_l,
                                bib_key,
                                page_coord,
                                mp_l,
                            )
                continue

            # 2. 02_UB_Ms1027 (Arte de la Lengua Chio Chiu)
            if spec.book_id == "02_UB_Ms1027":
                for idx0, ex in enumerate(page.get("hokkien_examples") or []):
                    if not isinstance(ex, dict):
                        continue
                    rec_id = f"{source_id}:p{pdf_page:04d}:example:{idx0+1}"
                    rom = cs._clean_str(ex.get("hokkien_rom"))
                    hz = cs._clean_str(ex.get("hanzi_if_any"))
                    gl = cs._clean_str(ex.get("spanish_gloss"))
                    mp = match_patches_for_record(
                        rec_id,
                        bound_by_record,
                        page_patches,
                        idx0,
                        ("hokkien_examples", "hokkien_rom", "diplomatic_text"),
                        (rom, hz, gl),
                    )
                    add_form(
                        f"F_{bib_key}_p{pdf_page:04d}_ex{idx0+1}",
                        rec_id,
                        "nan-x-zhangzhou-17c",
                        rom,
                        hz,
                        gl,
                        bib_key,
                        page_coord,
                        mp,
                    )
                continue

            # 3. 22_AUST_Tomo211 (Catechism & Arte Sangley fragments)
            if spec.book_id == "22_AUST_Tomo211":
                for idx0, bp in enumerate(page.get("bilingual_pairs") or []):
                    if not isinstance(bp, dict):
                        continue
                    rec_id = f"{source_id}:p{pdf_page:04d}:pair:{idx0+1}"
                    rom = cs._clean_str(bp.get("hokkien_rom"))
                    gl = cs._join_nonempty(
                        [cs._clean_str(bp.get("spanish_or_latin")), cs._clean_str(bp.get("gloss_note"))]
                    )
                    mp = match_patches_for_record(
                        rec_id, bound_by_record, page_patches, idx0, ("bilingual_pairs", "hokkien_rom"), (rom, gl)
                    )
                    add_form(
                        f"F_{bib_key}_p{pdf_page:04d}_pair{idx0+1}",
                        rec_id,
                        "nan-x-zhangzhou-17c",
                        rom,
                        "",
                        gl,
                        bib_key,
                        page_coord,
                        mp,
                    )
                for idx0, line in enumerate(page.get("hokkien_lines") or []):
                    s = cs._clean_str(line)
                    if not s:
                        continue
                    rec_id = f"{source_id}:p{pdf_page:04d}:hokkien_line:{idx0+1}"
                    mp = match_patches_for_record(
                        rec_id, bound_by_record, page_patches, idx0, ("hokkien_lines",), (s,)
                    )
                    add_form(
                        f"F_{bib_key}_p{pdf_page:04d}_hl{idx0+1}",
                        rec_id,
                        "nan-x-zhangzhou-17c",
                        s,
                        "".join(CJK_RE.findall(s)),
                        "",
                        bib_key,
                        page_coord,
                        mp,
                    )
                continue

            # 4. 20_Angelica_Ms60 & 19_BnF_Chinois9276 (1604 Manila Sangley Hokkien dictionaries)
            if spec.book_id in ("20_Angelica_Ms60", "19_BnF_Chinois9276"):
                seen_refs: Dict[str, int] = {}
                for idx0, ent in enumerate(page.get("entries") or []):
                    if not isinstance(ent, dict):
                        continue
                    eref = _entry_ref_for_dict_entry(ent, idx0 + 1, seen_refs)
                    rec_id = f"{source_id}:p{pdf_page:04d}:{eref}"
                    hz = cs._clean_str(ent.get("hanzi"))
                    rom = cs._join_nonempty(
                        [
                            cs._clean_str(ent.get(k))
                            for k in ("romanization_raw", "romanization", "headword_rom", "headword")
                        ]
                    )
                    gl = cs._join_nonempty(
                        [cs._clean_str(ent.get(k)) for k in ("spanish_gloss", "gloss", "gloss_es")]
                    )
                    mp = match_patches_for_record(
                        rec_id,
                        bound_by_record,
                        page_patches,
                        idx0,
                        ("entries", "romanization_raw", "spanish_gloss", "hanzi"),
                        (rom, hz, gl),
                    )
                    add_form(
                        f"F_{bib_key}_p{pdf_page:04d}_e{idx0+1}",
                        rec_id,
                        "nan-x-manila-16c",
                        rom or hz,
                        hz,
                        gl,
                        bib_key,
                        page_coord,
                        mp,
                    )
                continue

            # 5. HAB_14vols (Manila Sangley bilingual/glossary entries)
            if spec.book_id == "HAB_14vols":
                for idx0, he in enumerate(page.get("bilingual_or_glossary_entries") or []):
                    rec_id = f"{source_id}:p{pdf_page:04d}:glossary:{idx0+1}"
                    if isinstance(he, str):
                        s = he.strip()
                        if s:
                            add_form(
                                f"F_{bib_key}_{source_id}_p{pdf_page:04d}_g{idx0+1}",
                                rec_id,
                                "nan-x-manila-16c",
                                s,
                                "".join(CJK_RE.findall(s)),
                                "",
                                bib_key,
                                page_coord,
                                [],
                            )
                        continue
                    if not isinstance(he, dict):
                        continue
                    hz = cs._join_nonempty(
                        [cs._clean_str(he.get(k)) for k in ("headword_zh", "hanzi", "chinese", "phonetic_hanzi")]
                    )
                    rom = cs._join_nonempty([cs._clean_str(he.get(k)) for k in ("phonetic", "phonetic_spanish")])
                    gl = cs._join_nonempty(
                        [cs._clean_str(he.get(k)) for k in ("external_gloss_note", "phonetic_spanish")]
                    )
                    add_form(
                        f"F_{bib_key}_{source_id}_p{pdf_page:04d}_g{idx0+1}",
                        rec_id,
                        "nan-x-manila-16c",
                        rom or hz,
                        hz,
                        gl,
                        bib_key,
                        page_coord,
                        [],
                    )
                continue

            # 6. 18_BNE_R33396 (Cobo 1593 Shilu Hokkien/Spanish loanword terms)
            if spec.book_id == "18_BNE_R33396":
                for idx0, term in enumerate(page.get("minnan_or_loanword_terms") or []):
                    s = cs._clean_str(term)
                    if not s:
                        continue
                    rec_id = f"{source_id}:p{pdf_page:04d}:loanword:{idx0+1}"
                    mp = match_patches_for_record(
                        rec_id, bound_by_record, page_patches, idx0, ("minnan_or_loanword_terms", "diplomatic_hanzi_lines"), (s,)
                    )
                    add_form(
                        f"F_{bib_key}_p{pdf_page:04d}_lw{idx0+1}",
                        rec_id,
                        "nan-x-manila-16c",
                        s,
                        "".join(CJK_RE.findall(s)),
                        "Manila Hokkien / Spanish loanword attestation",
                        bib_key,
                        page_coord,
                        mp,
                    )
                continue

            # 7. B05_AUST_Tomo214Bis & B06_AUST_Tomo216 (Emuy / Zhangzhou vocabularies)
            if spec.book_id in ("B05_AUST_Tomo214Bis", "B06_AUST_Tomo216"):
                for idx0, re_item in enumerate(page.get("romanization_entries") or []):
                    rec_id = f"{source_id}:p{pdf_page:04d}:rom_entry:{idx0+1}"
                    if isinstance(re_item, dict):
                        rom = cs._clean_str(re_item.get("romanization"))
                        gl = cs._clean_str(re_item.get("spanish"))
                    else:
                        rom = cs._clean_str(re_item)
                        gl = ""
                    mp = match_patches_for_record(
                        rec_id, bound_by_record, page_patches, idx0, ("romanization_entries", "romanization"), (rom, gl)
                    )
                    add_form(
                        f"F_{bib_key}_p{pdf_page:04d}_re{idx0+1}",
                        rec_id,
                        "nan-x-zhangzhou-17c",
                        rom,
                        "",
                        gl,
                        bib_key,
                        page_coord,
                        mp,
                    )
                continue

            # 8. B08_Bayer_1730_v1 & v2 (Latin Museum Sinicum with Mandarin & Chincheo Hokkien forms)
            if spec.book_id in ("B08_Bayer_1730_v1", "B08_Bayer_1730_v2"):
                sec_low = cs._clean_str(page.get("section_type")).lower()
                is_chincheo = "chincheo" in sec_low or "hokkien" in sec_low or "chio" in sec_low
                zh_lang = "nan-x-zhangzhou-17c" if is_chincheo else "cmn-x-guanhua-17c"
                for idx0, ex in enumerate(page.get("romanization_examples") or []):
                    s = cs._clean_str(ex)
                    if not s:
                        continue
                    rec_id = f"{source_id}:p{pdf_page:04d}:rom_ex:{idx0+1}"
                    if "=" in s:
                        lhs, rhs = s.split("=", 1)
                        lhs = lhs.strip()
                        rhs = rhs.strip()
                        hz = "".join(CJK_RE.findall(s))
                        if lhs:
                            add_form(
                                f"F_{bib_key}_p{pdf_page:04d}_rx{idx0+1}",
                                rec_id,
                                zh_lang,
                                lhs,
                                hz,
                                rhs,
                                bib_key,
                                page_coord,
                                [],
                            )
                        if rhs and len(rhs) <= 120:
                            add_form(
                                f"F_{bib_key}_p{pdf_page:04d}_la{idx0+1}",
                                rec_id,
                                "lat-x-18c",
                                rhs,
                                hz,
                                lhs,
                                bib_key,
                                page_coord,
                                [],
                            )
                    elif len(s) <= 80:
                        add_form(
                            f"F_{bib_key}_p{pdf_page:04d}_rx{idx0+1}",
                            rec_id,
                            zh_lang,
                            s,
                            "".join(CJK_RE.findall(s)),
                            "",
                            bib_key,
                            page_coord,
                            [],
                        )
                continue

            # 9. B09_Diaz_1643_Leiden & B09_Diaz_1643_SBB (Late-Ming Guanhua Mandarin + Neo-Latin)
            if spec.book_id in ("B09_Diaz_1643_Leiden", "B09_Diaz_1643_SBB"):
                seen_refs_diaz: Dict[str, int] = {}
                for idx0, ent in enumerate(page.get("entries") or []):
                    if not isinstance(ent, dict):
                        continue
                    eref = _entry_ref_for_dict_entry(ent, idx0 + 1, seen_refs_diaz)
                    rec_id = f"{source_id}:p{pdf_page:04d}:{eref}"
                    hz = cs._clean_str(ent.get("hanzi"))
                    rom = cs._join_nonempty(
                        [
                            cs._clean_str(ent.get(k))
                            for k in (
                                "romanization_raw",
                                "romanization",
                                "headword_rom",
                                "headword",
                                "syllable",
                                "alt_romanization",
                            )
                        ]
                    )
                    gl_es = cs._join_nonempty(
                        [
                            cs._clean_str(ent.get(k))
                            for k in ("spanish_gloss", "gloss", "gloss_es", "gloss_text")
                        ]
                    )
                    gl_la = cs._join_nonempty(
                        [
                            cs._clean_str(ent.get(k))
                            for k in ("latin_gloss", "gloss_la_interlinear")
                        ]
                    )
                    gl_all = cs._join_nonempty([gl_es, gl_la])
                    if not rom and not hz:
                        continue
                    mp = match_patches_for_record(
                        rec_id,
                        bound_by_record,
                        page_patches,
                        idx0,
                        ("entries", "hanzi", "romanization", "gloss", "gloss_text"),
                        (rom, hz, gl_all),
                    )
                    add_form(
                        f"F_{bib_key}_p{pdf_page:04d}_e{idx0+1}",
                        rec_id,
                        "cmn-x-guanhua-17c",
                        rom or hz,
                        hz,
                        gl_all,
                        bib_key,
                        page_coord,
                        mp,
                    )
                    if gl_la:
                        add_form(
                            f"F_{bib_key}_p{pdf_page:04d}_la{idx0+1}",
                            rec_id,
                            "lat-x-18c",
                            gl_la,
                            hz,
                            gl_es or rom,
                            bib_key,
                            page_coord,
                            [],
                        )
                continue

            # 10. B10_Varo_1703 (Arte de la lengua Mandarina)
            if spec.book_id == "B10_Varo_1703":
                for idx0, ex in enumerate(page.get("romanization_examples") or []):
                    s = cs._clean_str(ex)
                    if not s:
                        continue
                    rec_id = f"{source_id}:p{pdf_page:04d}:rom_ex:{idx0+1}"
                    if "=" in s:
                        lhs, rhs = s.split("=", 1)
                        form_val, gl_val = lhs.strip(), rhs.strip()
                    else:
                        form_val, gl_val = s, ""
                    mp = match_patches_for_record(
                        rec_id, bound_by_record, page_patches, idx0, ("romanization_examples", "spanish_lines"), (s,)
                    )
                    add_form(
                        f"F_{bib_key}_p{pdf_page:04d}_rx{idx0+1}",
                        rec_id,
                        "cmn-x-guanhua-17c",
                        form_val,
                        "".join(CJK_RE.findall(s)),
                        gl_val,
                        bib_key,
                        page_coord,
                        mp,
                    )
                continue

            # 11. B12_Dyer_1838 (1838 Zhangzhou Hokkien vocabulary & tone treatise)
            if spec.book_id == "B12_Dyer_1838":
                sec = cs._clean_str(page.get("section_type"))
                if sec in DYER_NON_LEXICAL_SECTIONS:
                    continue
                for idx0, item in enumerate(page.get("entries") or []):
                    if not isinstance(item, dict):
                        continue
                    sub_emitted = False
                    for sub_key in ("examples", "pairs", "rows"):
                        sub_list = item.get(sub_key)
                        if isinstance(sub_list, list) and sub_list:
                            for j, sub in enumerate(sub_list, start=1):
                                if not isinstance(sub, dict):
                                    continue
                                rec_id = f"{source_id}:p{pdf_page:04d}:entry:{idx0+1}.{sub_key}:{j}"
                                rom = cs._join_nonempty(
                                    [
                                        cs._clean_str(sub.get(k))
                                        for k in ("roman", "romanization", "headword", "form", "now_written", "medhurst")
                                    ]
                                )
                                gl = cs._join_nonempty(
                                    [
                                        cs._clean_str(sub.get(k))
                                        for k in ("gloss", "english", "description", "note", "text")
                                    ]
                                )
                                if rom:
                                    mp = match_patches_for_record(
                                        rec_id, bound_by_record, page_patches, idx0, ("entries", "romanization"), (rom, gl)
                                    )
                                    add_form(
                                        f"F_{bib_key}_p{pdf_page:04d}_e{idx0+1}_{j}",
                                        rec_id,
                                        "nan-x-zhangzhou-1838",
                                        rom,
                                        "",
                                        gl,
                                        bib_key,
                                        page_coord,
                                        mp,
                                    )
                                    sub_emitted = True
                    if sub_emitted:
                        continue
                    rec_id = f"{source_id}:p{pdf_page:04d}:entry:{idx0+1}"
                    rom = cs._join_nonempty(
                        [
                            cs._clean_str(item.get(k))
                            for k in ("roman", "romanization", "headword", "form", "now_written", "medhurst")
                        ]
                    )
                    gl = cs._join_nonempty(
                        [
                            cs._clean_str(item.get(k))
                            for k in ("gloss", "english", "description", "note", "text", "comparison")
                        ]
                    )
                    if rom:
                        mp = match_patches_for_record(
                            rec_id, bound_by_record, page_patches, idx0, ("entries", "romanization"), (rom, gl)
                        )
                        add_form(
                            f"F_{bib_key}_p{pdf_page:04d}_e{idx0+1}",
                            rec_id,
                            "nan-x-zhangzhou-1838",
                            rom,
                            "",
                            gl,
                            bib_key,
                            page_coord,
                            mp,
                        )
                continue

            # 12. 17_BNE_MSS6040, 21_ONB_Sin282A_131DA152, B02_ONB_101F7281 (narrative/catechism works)
            # Represent key Spanish heading / chapter attestations for 17_BNE_MSS6040 if not yet covered
            if spec.book_id == "17_BNE_MSS6040":
                for idx0, line in enumerate((page.get("spanish_lines") or [])[:2]):
                    s = cs._clean_str(line)
                    if not s or len(s) > 64:
                        continue
                    rec_id = f"{source_id}:p{pdf_page:04d}:es_line:{idx0+1}"
                    norm_s = cs.normalize_latin(s)
                    if norm_s and (bib_key, norm_s) not in seen_spanish_lemmas and len(seen_spanish_lemmas) < 25000:
                        seen_spanish_lemmas.add((bib_key, norm_s))
                        mp = match_patches_for_record(
                            rec_id, bound_by_record, page_patches, idx0, ("spanish_lines",), (s,)
                        )
                        add_form(
                            f"F_{bib_key}_p{pdf_page:04d}_es{idx0+1}",
                            rec_id,
                            "spa-x-17c",
                            s,
                            "",
                            "Beng Sim Po Cam (1592) Early Modern Spanish phrase",
                            bib_key,
                            page_coord,
                            mp,
                        )

    return rows


def render_csv_text(fieldnames: Sequence[str], rows: Sequence[Dict[str, str]]) -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(
        buf,
        fieldnames=list(fieldnames),
        delimiter=",",
        quotechar='"',
        quoting=csv.QUOTE_MINIMAL,
        lineterminator="\n",
        extrasaction="ignore",
    )
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
    return buf.getvalue()


def render_sources_bib(manifest: Dict[str, Any]) -> str:
    """Render clean, valid BibTeX for all primary sources with archival shelfmarks."""
    manifest_by_id = {b["book_id"]: b for b in manifest.get("books", [])}
    blocks: List[str] = [
        f"% BibTeX bibliography for minnan-spanish-corpus ({len(cs.CORPUS_REGISTRY)} sealed historical sources, 1592-1838)",
        "% Auto-generated deterministically by literature/tools/export_cldf_tei.py",
        "",
    ]
    for spec in cs.CORPUS_REGISTRY:
        bib = SOURCE_BIBS[spec.book_id]
        m_entry = manifest_by_id.get(spec.book_id, {})
        pages = m_entry.get("pages_indexed", 0)
        recs = m_entry.get("records_indexed", 0)
        sha = m_entry.get("content_sha256", "")
        note_full = (
            f"{bib.note} Shelfmark: {bib.shelfmark}. "
            f"Corpus ID: {bib.book_id} ({pages} pages, {recs} records, SHA-256: {sha[:16]})."
        )
        lines = [
            f"@{bib.entry_type}{{{bib.bib_key},",
            f"  author = {{{bib.author}}},",
            f"  title = {{{bib.title}}},",
            f"  year = {{{bib.year}}},",
            f"  address = {{{bib.place}}},",
            f"  howpublished = {{{bib.institution}; Shelfmark: {bib.shelfmark}}},",
            f"  note = {{{note_full}}}",
            "}",
            "",
        ]
        blocks.extend(lines)
    return "\n".join(blocks)


def build_cldf_metadata(manifest: Dict[str, Any], form_count: int, param_count: int) -> Dict[str, Any]:
    """Build Frictionless CSVW + CLDF 1.2 Wordlist metadata descriptor."""
    dialect = {
        "encoding": "utf-8",
        "lineTerminators": ["\n"],
        "quoteChar": '"',
        "doubleQuote": True,
        "delimiter": ",",
        "header": True,
    }
    return {
        "@context": ["http://www.w3.org/ns/csvw", {"@language": "en"}],
        "dc:conformsTo": "http://cldf.clld.org/v1.0/terms.rdf#Wordlist",
        "rdf:ID": "minnan-spanish-corpus-cldf",
        "dc:title": "minnan-spanish-corpus (1592-1838): Early Minnan-Spanish, Guanhua Mandarin, and Neo-Latin CLDF Dataset",
        "dc:description": (
            f"Cross-Linguistic Data Formats (CLDF 1.2 Wordlist) export derived deterministically from "
            f"{manifest.get('book_count', len(cs.CORPUS_REGISTRY))} sealed historical sources ({manifest.get('year_span', '1592-1838')}; "
            f"{manifest.get('total_pages_indexed', 0)} pages; {form_count} attested forms; {param_count} parameters). "
            f"Diplomatic raw ink (Form) is strictly preserved alongside non-destructive Wave 8 overlay readings (Overlay_Form)."
        ),
        "dc:creator": "Liu, Weibin",
        "dc:license": "https://opensource.org/licenses/MIT",
        "dc:source": "sources.bib",
        "dcat:accessURL": "https://github.com/laubeing-droid/minnan-spanish-corpus",
        "prov:wasGeneratedBy": [
            {
                "dc:title": "literature/tools/export_cldf_tei.py",
                "dc:description": "Zero-external-dependency deterministic CLDF 1.2 & TEI P5 exporter",
            }
        ],
        "dialect": dialect,
        "tables": [
            {
                "url": "forms.csv",
                "dc:conformsTo": "http://cldf.clld.org/v1.0/terms.rdf#FormTable",
                "dialect": dialect,
                "tableSchema": {
                    "columns": [
                        {
                            "name": "ID",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#id",
                            "datatype": {"base": "string", "format": "[a-zA-Z0-9_\\-]+"},
                            "required": True,
                        },
                        {
                            "name": "Record_ID",
                            "datatype": "string",
                            "required": True,
                            "dc:description": "Globally unique corpus record_id from corpus_search.py (A01).",
                        },
                        {
                            "name": "Language_ID",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#languageReference",
                            "datatype": "string",
                            "required": True,
                        },
                        {
                            "name": "Parameter_ID",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#parameterReference",
                            "datatype": "string",
                            "required": True,
                        },
                        {
                            "name": "Form",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#form",
                            "datatype": "string",
                            "required": True,
                            "dc:description": "Diplomatic raw ink transcription preserved verbatim without silent normalization.",
                        },
                        {
                            "name": "Overlay_Form",
                            "datatype": "string",
                            "required": False,
                            "dc:description": "Non-destructive Wave 8 high-resolution visual verification overlay reading, if patched.",
                        },
                        {
                            "name": "Hanzi",
                            "datatype": "string",
                            "required": False,
                            "dc:description": "Attested Chinese character(s) accompanying the historical form, if present in source.",
                        },
                        {
                            "name": "Gloss",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#comment",
                            "datatype": "string",
                            "required": False,
                            "dc:description": "Original Spanish, Latin, English, or bilingual gloss from the historical source.",
                        },
                        {
                            "name": "Source",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#source",
                            "datatype": "string",
                            "separator": ";",
                            "required": True,
                        },
                        {
                            "name": "Page",
                            "datatype": "string",
                            "required": True,
                            "dc:description": "Zero-padded PDF page coordinate and original folio label when attested.",
                        },
                        {
                            "name": "Verdict_Status",
                            "datatype": "string",
                            "required": True,
                            "dc:description": "Editorial verification status: raw, CORRECTED, VERIFIED_VARIANT, or VERIFIED_ILLEGIBLE.",
                        },
                        {
                            "name": "Overlay_Patch_ID",
                            "datatype": "string",
                            "required": False,
                            "dc:description": "Wave 8 overlay patch identifier(s) (e.g. W8-061) when overlaid.",
                        },
                    ],
                    "primaryKey": ["ID"],
                    "foreignKeys": [
                        {
                            "columnReference": ["Language_ID"],
                            "reference": {"resource": "languages.csv", "columnReference": ["ID"]},
                        },
                        {
                            "columnReference": ["Parameter_ID"],
                            "reference": {"resource": "parameters.csv", "columnReference": ["ID"]},
                        },
                    ],
                },
            },
            {
                "url": "languages.csv",
                "dc:conformsTo": "http://cldf.clld.org/v1.0/terms.rdf#LanguageTable",
                "dialect": dialect,
                "tableSchema": {
                    "columns": [
                        {
                            "name": "ID",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#id",
                            "datatype": {"base": "string", "format": "[a-zA-Z0-9_\\-]+"},
                            "required": True,
                        },
                        {
                            "name": "Name",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#name",
                            "datatype": "string",
                            "required": True,
                        },
                        {
                            "name": "Macroarea",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#macroarea",
                            "datatype": "string",
                            "required": True,
                        },
                        {
                            "name": "Latitude",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#latitude",
                            "datatype": {"base": "decimal", "minimum": -90, "maximum": 90},
                            "required": True,
                        },
                        {
                            "name": "Longitude",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#longitude",
                            "datatype": {"base": "decimal", "minimum": -180, "maximum": 180},
                            "required": True,
                        },
                        {
                            "name": "Glottocode",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#glottocode",
                            "datatype": {"base": "string", "format": "[a-z]{4}[0-9]{4}"},
                            "required": True,
                        },
                        {
                            "name": "ISO639P3code",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#iso639P3code",
                            "datatype": {"base": "string", "format": "[a-z]{3}"},
                            "required": True,
                        },
                        {
                            "name": "Variety_Period",
                            "datatype": "string",
                            "required": True,
                        },
                        {
                            "name": "Description",
                            "datatype": "string",
                            "required": True,
                        },
                    ],
                    "primaryKey": ["ID"],
                },
            },
            {
                "url": "parameters.csv",
                "dc:conformsTo": "http://cldf.clld.org/v1.0/terms.rdf#ParameterTable",
                "dialect": dialect,
                "tableSchema": {
                    "columns": [
                        {
                            "name": "ID",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#id",
                            "datatype": {"base": "string", "format": "[a-zA-Z0-9_\\-]+"},
                            "required": True,
                        },
                        {
                            "name": "Name",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#name",
                            "datatype": "string",
                            "required": True,
                        },
                        {
                            "name": "Description",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#description",
                            "datatype": "string",
                            "required": False,
                        },
                        {
                            "name": "Concepticon_ID",
                            "propertyUrl": "http://cldf.clld.org/v1.0/terms.rdf#concepticonReference",
                            "datatype": "string",
                            "required": False,
                        },
                        {
                            "name": "Hanzi_Headword",
                            "datatype": "string",
                            "required": False,
                        },
                        {
                            "name": "Primary_Gloss",
                            "datatype": "string",
                            "required": False,
                        },
                        {
                            "name": "Concept_Kind",
                            "datatype": "string",
                            "required": True,
                        },
                    ],
                    "primaryKey": ["ID"],
                },
            },
        ],
    }


def export_cldf_package(
    repo_root: Path,
    manifest: Dict[str, Any],
    bound_by_record: Dict[str, List[Dict[str, Any]]],
    legacy_by_page: Dict[Tuple[str, int], List[Dict[str, Any]]],
    overlay_stats: Dict[str, int],
    cldf_dir: Path,
    registry: Sequence[cs.BookSpec] = cs.CORPUS_REGISTRY,
) -> Dict[str, Any]:
    """Generate the complete CLDF 1.2 Wordlist package under `cldf_dir`."""
    cldf_dir.mkdir(parents=True, exist_ok=True)
    param_reg = ParameterRegistry()
    forms_rows = extract_cldf_forms(repo_root, registry, bound_by_record, legacy_by_page, param_reg)
    param_rows = param_reg.rows()

    lang_rows = [
        {
            "ID": lang.lang_id,
            "Name": lang.name,
            "Macroarea": lang.macroarea,
            "Latitude": lang.latitude,
            "Longitude": lang.longitude,
            "Glottocode": lang.glottocode,
            "ISO639P3code": lang.iso639p3,
            "Variety_Period": lang.variety_period,
            "Description": lang.description,
        }
        for lang in LANGUAGES
    ]

    lang_cols = [
        "ID", "Name", "Macroarea", "Latitude", "Longitude",
        "Glottocode", "ISO639P3code", "Variety_Period", "Description",
    ]
    param_cols = [
        "ID", "Name", "Description", "Concepticon_ID",
        "Hanzi_Headword", "Primary_Gloss", "Concept_Kind",
    ]
    form_cols = [
        "ID", "Record_ID", "Language_ID", "Parameter_ID", "Form", "Overlay_Form",
        "Hanzi", "Gloss", "Source", "Page", "Verdict_Status", "Overlay_Patch_ID",
    ]

    files_written: Dict[str, Dict[str, Any]] = {}

    lang_path = cldf_dir / "languages.csv"
    lang_bytes = write_utf8_lf(lang_path, render_csv_text(lang_cols, lang_rows))
    files_written["languages.csv"] = {"bytes": lang_bytes, "rows": len(lang_rows), "sha256": sha256_file(lang_path)}

    param_path = cldf_dir / "parameters.csv"
    param_bytes = write_utf8_lf(param_path, render_csv_text(param_cols, param_rows))
    files_written["parameters.csv"] = {"bytes": param_bytes, "rows": len(param_rows), "sha256": sha256_file(param_path)}

    forms_path = cldf_dir / "forms.csv"
    forms_bytes = write_utf8_lf(forms_path, render_csv_text(form_cols, forms_rows))
    files_written["forms.csv"] = {"bytes": forms_bytes, "rows": len(forms_rows), "sha256": sha256_file(forms_path)}

    bib_path = cldf_dir / "sources.bib"
    bib_bytes = write_utf8_lf(bib_path, render_sources_bib(manifest))
    files_written["sources.bib"] = {"bytes": bib_bytes, "entries": len(SOURCE_BIBS), "sha256": sha256_file(bib_path)}

    meta_obj = build_cldf_metadata(manifest, len(forms_rows), len(param_rows))
    meta_path = cldf_dir / "cldf-metadata.json"
    meta_bytes = write_utf8_lf(meta_path, json.dumps(meta_obj, ensure_ascii=False, indent=2) + "\n")
    files_written["cldf-metadata.json"] = {"bytes": meta_bytes, "sha256": sha256_file(meta_path)}

    # Count per-language and per-verdict breakdown for README
    lang_counts: Dict[str, int] = {}
    verdict_counts: Dict[str, int] = {}
    for row in forms_rows:
        lang_counts[row["Language_ID"]] = lang_counts.get(row["Language_ID"], 0) + 1
        verdict_counts[row["Verdict_Status"]] = verdict_counts.get(row["Verdict_Status"], 0) + 1

    readme_lines = [
        "# CLDF 1.2 Export — `minnan-spanish-corpus` (1592–1838)",
        "",
        f"This directory contains a deterministic, Frictionless CSVW / **CLDF 1.2 Wordlist** package derived read-only from the {len(SOURCE_BIBS)} sealed historical sources indexed in `corpus_index/corpus_manifest.json` and joined non-destructively with exact-record-bound Wave 8 overlays (`docs/qa_cross_audit/wave8_overlay_patches.jsonl`).",
        "",
        "## Validation & Scope Boundaries (A19)",
        "",
        "- **Internal Python Validation Only (NOT yet `pycldf validate`)**: This CLDF 1.2 package has passed internal Python CSVW schema and referential-integrity unit tests (`tests/test_cldf_tei_export.py`), but **has NOT yet been validated with external `pycldf validate`**.",
        "- **Sibling TEI P5 Export Status**: The companion `exports/tei/` XML files are **XML well-formed (`ElementTree`) only and have NOT been validated against Relax NG `tei_all.rng`**; `01_DHS_Hispanico_Sinicum.xml` is **representative-folio indexed only** (not full-book TEI), and archival page image versions are not permanently bound.",
        f"- **Exact-Record Overlay Binding (A02)**: Only `EXACT_UNIQUE_BOUND` Wave 8 patches ({overlay_stats.get('exact_unique_bound', 0)} bound) are eligible for attachment; `AMBIGUOUS_UNBOUND` patches ({overlay_stats.get('ambiguous_unbound_refused', 0)} refused) are strictly excluded (zero ambiguous overlays). Wave 8 patches are AI visual-crop annotations (`ai_visual_crop_unverified_by_human_expert`) and have not yet undergone final human-expert sign-off.",
        "",
        "## Files",
        "",
        "| File | Role | Rows / Entries |",
        "| --- | --- | ---: |",
        f"| `cldf-metadata.json` | Frictionless CSVW + CLDF 1.2 metadata descriptor | 3 tables |",
        f"| `languages.csv` | Historical & contact language varieties (Glottocodes, ISO 639-3, geo coordinates) | {len(lang_rows)} |",
        f"| `parameters.csv` | Normalized lexicographical concepts & Hanzi/gloss headwords | {len(param_rows)} |",
        f"| `forms.csv` | Attested historical forms (`Form` raw ink preserved + `Overlay_Form` & `Verdict_Status`) | {len(forms_rows)} |",
        f"| `sources.bib` | BibTeX bibliographic records & archival shelfmarks for all {len(SOURCE_BIBS)} primary sources | {len(SOURCE_BIBS)} |",
        "",
        "## Language Inventory (`languages.csv`)",
        "",
        "| Language_ID | Name | Glottocode | ISO 639-3 | Attested Forms |",
        "| --- | --- | --- | --- | ---: |",
    ]
    for lang in LANGUAGES:
        readme_lines.append(
            f"| `{lang.lang_id}` | {lang.name} | `{lang.glottocode}` | `{lang.iso639p3}` | {lang_counts.get(lang.lang_id, 0)} |"
        )
    readme_lines.extend(
        [
            "",
            "## Diplomatic Fidelity & Wave 8 Overlay Separation",
            "",
            "- `Form` **always** retains the sealed diplomatic raw-ink transcription verbatim.",
            "- `Overlay_Form` and `Overlay_Patch_ID` are populated only when a Wave 8 visually verified patch applies (`docs/qa_cross_audit/wave8_overlay_patches.jsonl`), leaving `Form` untouched.",
            "- `Verdict_Status` breakdown across `forms.csv`: "
            + ", ".join(f"`{k}`: {v}" for k, v in sorted(verdict_counts.items()))
            + ".",
            "",
            "## Regeneration Command",
            "",
            "```bash",
            "python literature/tools/export_cldf_tei.py",
            "python -m unittest -v tests/test_cldf_tei_export.py",
            "```",
            "",
        ]
    )
    readme_path = cldf_dir / "README.md"
    readme_bytes = write_utf8_lf(readme_path, "\n".join(readme_lines))
    files_written["README.md"] = {"bytes": readme_bytes, "sha256": sha256_file(readme_path)}

    return {
        "cldf_dir": str(cldf_dir),
        "languages_count": len(lang_rows),
        "parameters_count": len(param_rows),
        "forms_count": len(forms_rows),
        "sources_count": len(SOURCE_BIBS),
        "lang_counts": lang_counts,
        "verdict_counts": verdict_counts,
        "files": files_written,
    }


def _tei_elem(tag: str, attrib: Optional[Dict[str, str]] = None, text: Optional[str] = None) -> ET.Element:
    el = ET.Element(f"{{{TEI_NS}}}{tag}", attrib or {})
    if text is not None:
        el.text = sanitize_xml_text(text)
    return el


def _tei_sub(
    parent: ET.Element, tag: str, attrib: Optional[Dict[str, str]] = None, text: Optional[str] = None
) -> ET.Element:
    el = ET.SubElement(parent, f"{{{TEI_NS}}}{tag}", attrib or {})
    if text is not None:
        el.text = sanitize_xml_text(text)
    return el


def serialize_xml(root: ET.Element, pretty: bool = True) -> str:
    if pretty:
        ET.indent(root, space="  ")
    raw = ET.tostring(root, encoding="unicode", xml_declaration=False)
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + raw + "\n"


def build_corpus_tei_header(manifest: Dict[str, Any], book_xml_modes: Dict[str, str]) -> ET.Element:
    """Build master `<teiCorpus>` header indexing all 18 historical texts."""
    root = _tei_elem("teiCorpus", {f"{{{XML_NS}}}id": "minnan-spanish-corpus"})
    header = _tei_sub(root, "teiHeader")

    file_desc = _tei_sub(header, "fileDesc")
    title_stmt = _tei_sub(file_desc, "titleStmt")
    _tei_sub(
        title_stmt,
        "title",
        {"type": "main"},
        "minnan-spanish-corpus: Early Minnan-Spanish, Guanhua Mandarin, and Neo-Latin Historical Bilingual Corpus (1592-1838)",
    )
    resp_stmt = _tei_sub(title_stmt, "respStmt")
    _tei_sub(resp_stmt, "resp", text="Corpus compilation, diplomatic curation, and TEI P5 serialization")
    _tei_sub(resp_stmt, "persName", text="Liu, Weibin")

    edition_stmt = _tei_sub(file_desc, "editionStmt")
    _tei_sub(
        edition_stmt,
        "edition",
        text=(
            f"Version 1.0.0 — {manifest.get('book_count', len(cs.CORPUS_REGISTRY))} sealed historical works "
            f"({manifest.get('total_pages_indexed', 0)} physical pages, "
            f"{manifest.get('total_records_indexed', 0)} indexed records, "
            f"{manifest.get('overlay_patch_count', 0)} Wave 8 non-destructive overlay patches)"
        ),
    )

    pub_stmt = _tei_sub(file_desc, "publicationStmt")
    _tei_sub(pub_stmt, "publisher", text="minnan-spanish-corpus Open Research Repository")
    _tei_sub(pub_stmt, "date", {"when": "2026-12-26"}, "2026-12-26")
    avail = _tei_sub(pub_stmt, "availability", {"status": "free"})
    _tei_sub(
        avail,
        "licence",
        {"target": "https://opensource.org/licenses/MIT"},
        "MIT License for repository transcriptions, metadata, and software; underlying 16th-19th c. texts are in the public domain; modern facsimile page images are excluded for copyright reasons.",
    )
    _tei_sub(pub_stmt, "idno", {"type": "URI"}, "https://github.com/laubeing-droid/minnan-spanish-corpus")

    source_desc = _tei_sub(file_desc, "sourceDesc")
    list_bibl = _tei_sub(source_desc, "listBibl", {"type": "primary-sources"})
    manifest_by_id = {b["book_id"]: b for b in manifest.get("books", [])}
    for spec in cs.CORPUS_REGISTRY:
        bib = SOURCE_BIBS[spec.book_id]
        m_entry = manifest_by_id.get(spec.book_id, {})
        b_el = _tei_sub(
            list_bibl,
            "bibl",
            {
                f"{{{XML_NS}}}id": f"src_{bib.bib_key}",
                "n": spec.book_id,
                "subtype": book_xml_modes.get(spec.book_id, "full"),
            },
        )
        _tei_sub(b_el, "title", text=spec.title)
        _tei_sub(b_el, "author", text=bib.author.replace("{", "").replace("}", ""))
        _tei_sub(b_el, "date", {"when": str(spec.year)}, spec.year_display)
        _tei_sub(b_el, "pubPlace", text=bib.place)
        _tei_sub(b_el, "publisher", text=bib.institution)
        _tei_sub(b_el, "idno", {"type": "shelfmark"}, bib.shelfmark)
        _tei_sub(b_el, "idno", {"type": "corpus-sha256"}, m_entry.get("content_sha256", ""))
        _tei_sub(
            b_el,
            "extent",
            text=f"{m_entry.get('pages_indexed', 0)} pages; {m_entry.get('records_indexed', 0)} records; {m_entry.get('overlaid_records', 0)} overlaid records",
        )
        _tei_sub(b_el, "note", {"type": "material"}, bib.medium)
        _tei_sub(b_el, "ptr", {"type": "tei-document", "target": f"{spec.book_id}.xml"})

    enc_desc = _tei_sub(header, "encodingDesc")
    ed_decl = _tei_sub(enc_desc, "editorialDecl")
    _tei_sub(
        ed_decl,
        "p",
        {"n": "diplomatic-principle"},
        "All base readings reproduce sealed diplomatic blind-read transcriptions verbatim without silent orthographic normalization to modern Hokkien, Mandarin, or Spanish standards.",
    )
    _tei_sub(
        ed_decl,
        "p",
        {"n": "wave8-overlay-principle"},
        "Visually audited corrections and verifications from docs/qa_cross_audit/wave8_overlay_patches.jsonl are encoded non-destructively via TEI Critical Apparatus (<app type='wave8-overlay'> containing <rdg type='diplomatic'> and <lem resp='#wave8-qa'>).",
    )

    prof_desc = _tei_sub(header, "profileDesc")
    lang_usage = _tei_sub(prof_desc, "langUsage")
    for lang in LANGUAGES:
        _tei_sub(lang_usage, "language", {"ident": lang.lang_id}, f"{lang.name} (Glottocode: {lang.glottocode}; ISO 639-3: {lang.iso639p3})")

    rev_desc = _tei_sub(header, "revisionDesc")
    _tei_sub(
        rev_desc,
        "change",
        {"when": "2026-12-26"},
        "Initial deterministic TEI P5 corpus header and 18-book export generated by literature/tools/export_cldf_tei.py.",
    )
    _tei_sub(
        rev_desc,
        "change",
        {"when": "2026-12-31"},
        "Added Book #19 B03_BAV_RiservaV73_1593 (1593 Doctrina Christiana en letra y lengua China, 62 woodblock pages).",
    )
    return root


def build_book_tei_document(
    spec: cs.BookSpec,
    manifest_entry: Dict[str, Any],
    pages_records: Sequence[Tuple[int, str, str, str, List[Dict[str, Any]]]],
    compact_mode: bool = False,
) -> ET.Element:
    """Build a valid TEI P5 `<TEI>` XML document for one historical book.

    In full mode (`compact_mode=False`), emits all pages and every record.
    In folio-indexed representative mode (`compact_mode=True`), emits every
    page marker (`<pb>`) plus all Wave 8 overlaid records and evenly sampled
    representative entries per page so the repository footprint stays <= 15 MB.
    """
    bib = SOURCE_BIBS[spec.book_id]
    root = _tei_elem("TEI", {f"{{{XML_NS}}}id": sanitize_id_token(f"tei_{spec.book_id}")})
    header = _tei_sub(root, "teiHeader")
    file_desc = _tei_sub(header, "fileDesc")

    title_stmt = _tei_sub(file_desc, "titleStmt")
    _tei_sub(title_stmt, "title", text=spec.title)
    _tei_sub(title_stmt, "author", text=bib.author.replace("{", "").replace("}", ""))

    pub_stmt = _tei_sub(file_desc, "publicationStmt")
    _tei_sub(pub_stmt, "publisher", text="minnan-spanish-corpus")
    _tei_sub(pub_stmt, "date", {"when": "2026-12-26"}, "2026-12-26")
    _tei_sub(
        pub_stmt,
        "idno",
        {"type": "corpus-book-id"},
        spec.book_id,
    )
    _tei_sub(
        pub_stmt,
        "idno",
        {"type": "content-sha256"},
        manifest_entry.get("content_sha256", ""),
    )

    source_desc = _tei_sub(file_desc, "sourceDesc")
    ms_desc = _tei_sub(source_desc, "msDesc")
    ms_id = _tei_sub(ms_desc, "msIdentifier")
    _tei_sub(ms_id, "settlement", text=bib.place)
    _tei_sub(ms_id, "repository", text=bib.institution)
    _tei_sub(ms_id, "idno", text=bib.shelfmark)
    ms_contents = _tei_sub(ms_desc, "msContents")
    _tei_sub(
        ms_contents,
        "summary",
        text=(
            f"{bib.medium}. Period: {spec.year_display}. Language scope: {spec.language_scope}. "
            f"Sealed extent: {manifest_entry.get('pages_indexed', 0)} pages, "
            f"{manifest_entry.get('records_indexed', 0)} records."
        ),
    )

    enc_desc = _tei_sub(header, "encodingDesc")
    ed_decl = _tei_sub(enc_desc, "editorialDecl")
    mode_desc = (
        "Complete diplomatic transcription with Wave 8 critical apparatus (<app>/<rdg>/<lem>)."
        if not compact_mode
        else "Complete folio/page index (<pb>) with all Wave 8 overlaid records and representative entries per page to maintain a compact Git footprint; full record stream is indexed in corpus_index/corpus_manifest.json and sealed JSONL sources."
    )
    _tei_sub(ed_decl, "p", text=mode_desc)

    prof_desc = _tei_sub(header, "profileDesc")
    lang_usage = _tei_sub(prof_desc, "langUsage")
    _tei_sub(lang_usage, "language", {"ident": bib.primary_lang_id}, spec.language_scope)

    text_el = _tei_sub(root, "text", {f"{{{XML_NS}}}lang": bib.primary_lang_id})
    body = _tei_sub(text_el, "body")

    is_dict = spec.book_id in {
        "01_DHS_Hispanico_Sinicum",
        "20_Angelica_Ms60",
        "19_BnF_Chinois9276",
        "B05_AUST_Tomo214Bis",
        "B06_AUST_Tomo216",
        "B09_Diaz_1643_Leiden",
        "B09_Diaz_1643_SBB",
        "B12_Dyer_1838",
    }

    for pdf_page, folio_label, section_type, _source_id, recs in pages_records:
        div_attrib = {"type": "page", "n": str(pdf_page)}
        if section_type:
            div_attrib["subtype"] = section_type
        page_div = _tei_sub(body, "div", div_attrib)
        pb_attrib = {"n": str(pdf_page), "ed": "pdf", "facs": f"p{pdf_page:04d}"}
        if folio_label:
            pb_attrib["corresp"] = folio_label[:64]
        _tei_sub(page_div, "pb", pb_attrib)

        selected = recs
        if compact_mode and len(recs) > 4:
            # Always keep all overlaid records + first 2 and last 1 records on the page
            selected = []
            seen_idx = set()
            for idx, r in enumerate(recs):
                if r.get("overlay_status", "raw") != "raw" or idx in (0, 1, len(recs) - 1):
                    if idx not in seen_idx:
                        seen_idx.add(idx)
                        selected.append(r)

        for r in selected:
            ref = r.get("entry_ref", "")
            raw_line = clean_single_line(r.get("diplomatic_line", ""))
            hz = clean_single_line(r.get("hanzi", ""))
            rom = clean_single_line(r.get("romanization", ""))
            gl = clean_single_line(r.get("gloss", ""))
            ov_status = r.get("overlay_status", "raw")
            ov_text = clean_single_line(r.get("overlay_text") or "")
            ov_pid = r.get("overlay_patch_id") or ""

            if is_dict:
                ent_el = _tei_sub(page_div, "entry", {"n": ref})
                form_el = _tei_sub(ent_el, "form", {"type": "diplomatic"})
                if rom:
                    _tei_sub(form_el, "orth", {"type": "romanization"}, rom)
                if hz and not is_placeholder(hz):
                    _tei_sub(form_el, "orth", {"type": "hanzi"}, hz)
                if not rom and (not hz or is_placeholder(hz)) and raw_line:
                    _tei_sub(form_el, "orth", text=raw_line)
                if gl and gl != rom:
                    cit = _tei_sub(ent_el, "cit", {"type": "translation"})
                    _tei_sub(cit, "quote", text=gl)
                if ov_status != "raw":
                    app = _tei_sub(
                        ent_el,
                        "app",
                        {"type": "wave8-overlay", "subtype": ov_status, "n": ov_pid or "W8"},
                    )
                    _tei_sub(app, "rdg", {"type": "diplomatic"}, raw_line)
                    _tei_sub(app, "lem", {"resp": "#wave8-qa"}, ov_text or raw_line)
            else:
                ab_kind = ref.split(":")[0] if ":" in ref else (ref or "line")
                if ov_status != "raw":
                    ab_el = _tei_sub(page_div, "ab", {"type": ab_kind, "n": ref})
                    app = _tei_sub(
                        ab_el,
                        "app",
                        {"type": "wave8-overlay", "subtype": ov_status, "n": ov_pid or "W8"},
                    )
                    _tei_sub(app, "rdg", {"type": "diplomatic"}, raw_line)
                    _tei_sub(app, "lem", {"resp": "#wave8-qa"}, ov_text or raw_line)
                else:
                    _tei_sub(page_div, "ab", {"type": ab_kind, "n": ref}, raw_line)

    return root


def export_tei_package(
    repo_root: Path,
    manifest: Dict[str, Any],
    overlay_path: Optional[Path],
    tei_dir: Path,
    registry: Sequence[cs.BookSpec] = cs.CORPUS_REGISTRY,
    max_total_bytes: int = MAX_TEI_TOTAL_BYTES,
) -> Dict[str, Any]:
    """Generate TEI P5 corpus header + 18 per-book TEI XML files under `tei_dir`."""
    tei_dir.mkdir(parents=True, exist_ok=True)
    patches = cs.load_overlay_patches(overlay_path)
    manifest_by_id = {b["book_id"]: b for b in manifest.get("books", [])}

    # Collect per-book page streams deterministically
    book_pages: Dict[str, List[Tuple[int, str, str, str, List[Dict[str, Any]]]]] = {}
    for spec in registry:
        pages_list: List[Tuple[int, str, str, str, List[Dict[str, Any]]]] = []
        for rel, page in cs.iter_book_pages(spec, repo_root):
            source_id = cs._clean_str(page.get("source_id")) or spec.book_id
            try:
                pdf_page = int(page.get("pdf_page", 0))
            except (TypeError, ValueError):
                pdf_page = 0
            folio_label = cs._extract_folio_label(page)
            section_type = cs._clean_str(page.get("section_type")) or cs._clean_str(page.get("layout_mode"))
            recs = [cs.apply_overlay(r, patches) for r in cs.extract_page_records(spec, page, rel)]
            pages_list.append((pdf_page, folio_label, section_type, source_id, recs))
        book_pages[spec.book_id] = pages_list

    # First try full compact TEI for all 18 books; if total > max_total_bytes, switch
    # largest books to folio-indexed representative mode until cleanly <= max_total_bytes.
    book_xml_modes: Dict[str, str] = {spec.book_id: "full" for spec in registry}
    rendered_books: Dict[str, str] = {}
    for spec in registry:
        el = build_book_tei_document(spec, manifest_by_id.get(spec.book_id, {}), book_pages[spec.book_id], compact_mode=False)
        rendered_books[spec.book_id] = serialize_xml(el, pretty=False)

    total_xml_bytes = sum(len(s.encode("utf-8")) for s in rendered_books.values())
    if total_xml_bytes > max_total_bytes:
        # Downgrade largest books (by rendered XML size) one by one until <= max_total_bytes
        for bid, _sz in sorted(
            ((k, len(v.encode("utf-8"))) for k, v in rendered_books.items()),
            key=lambda kv: kv[1],
            reverse=True,
        ):
            if total_xml_bytes <= max_total_bytes:
                break
            spec = next(s for s in registry if s.book_id == bid)
            el = build_book_tei_document(spec, manifest_by_id.get(bid, {}), book_pages[bid], compact_mode=True)
            new_xml = serialize_xml(el, pretty=False)
            total_xml_bytes -= len(rendered_books[bid].encode("utf-8"))
            rendered_books[bid] = new_xml
            total_xml_bytes += len(new_xml.encode("utf-8"))
            book_xml_modes[bid] = "folio-indexed-representative"

    files_written: Dict[str, Dict[str, Any]] = {}
    header_el = build_corpus_tei_header(manifest, book_xml_modes)
    header_xml = serialize_xml(header_el, pretty=True)
    header_path = tei_dir / "corpus_teiHeader.xml"
    header_bytes = write_utf8_lf(header_path, header_xml)
    files_written["corpus_teiHeader.xml"] = {
        "bytes": header_bytes,
        "mode": "corpus-header",
        "sha256": sha256_file(header_path),
    }

    for spec in registry:
        fname = f"{spec.book_id}.xml"
        fpath = tei_dir / fname
        fbytes = write_utf8_lf(fpath, rendered_books[spec.book_id])
        files_written[fname] = {
            "bytes": fbytes,
            "mode": book_xml_modes[spec.book_id],
            "pages": len(book_pages[spec.book_id]),
            "sha256": sha256_file(fpath),
        }

    total_tei_bytes = sum(v["bytes"] for v in files_written.values())
    readme_lines = [
        "# TEI P5 XML Export — `minnan-spanish-corpus` (1592–1838)",
        "",
        f"This directory contains XML well-formed **TEI P5 XML** (`http://www.tei-c.org/ns/1.0`) representations generated deterministically from the {len(registry)} sealed historical sources and joined non-destructively with exact-record-bound Wave 8 overlays (`docs/qa_cross_audit/wave8_overlay_patches.jsonl`).",
        "",
        "## Validation & Scope Boundaries (A19)",
        "",
        "- **XML Well-Formedness Only (NOT yet Relax NG `tei_all.rng` validated)**: All TEI P5 XML files in this directory have been verified as **XML well-formed via Python `xml.etree.ElementTree`** (`tests/test_cldf_tei_export.py`), and **have NOT been validated against Relax NG `tei_all.rng`**.",
        "- **`01_DHS_Hispanico_Sinicum.xml` Scope**: `01_DHS_Hispanico_Sinicum.xml` is **representative-folio indexed only** (`folio-indexed-representative`, preserving every `<pb>` page marker, all exact-bound Wave 8 `<app>` nodes, and sampled head/tail entries per page to stay within the `<= 15 MB` Git footprint budget) — it is **NOT** a full-book TEI transcription.",
        "- **Image Binding**: `<pb facs=\"pXXXX\"/>` coordinates refer to local PDF page indices; external archival image versions/IIIF URIs are **not permanently bound**.",
        "- **Sibling CLDF 1.2 Export Status**: The companion `exports/cldf/` package has passed internal Python CSVW/referential integrity tests (`tests/test_cldf_tei_export.py`), and **has NOT yet been validated with external `pycldf validate`**.",
        "- **Exact-Record Overlay Binding (A02)**: Only `EXACT_UNIQUE_BOUND` Wave 8 patches (315 bound; 24 `AMBIGUOUS_UNBOUND` strictly refused) are emitted in `<app type=\"wave8-overlay\">` nodes; all Wave 8 overlays are AI visual-crop annotations (`ai_visual_crop_unverified_by_human_expert`).",
        "",
        "## Architecture",
        "",
        f"- `corpus_teiHeader.xml`: Master `<teiCorpus>` header indexing all {len(registry)} historical texts with bibliographic shelfmarks, manuscript/print descriptions, language inventory (`<langUsage>`), diplomatic transcription rules, and Wave 8 Overlay editorial principles.",
        f"- `<book_id>.xml` ({len(registry)} files): Per-book `<TEI>` documents with full `<teiHeader>` (`<msDesc>`, archival shelfmark, SHA-256 content anchor) and `<text><body>` organized by physical page (`<pb ed=\"pdf\" facs=\"pXXXX\"/>`).",
        "- **Critical Apparatus for Wave 8 Overlay**: Every patched entry preserves the sealed diplomatic ink inside `<rdg type=\"diplomatic\">` alongside the visually audited Wave 8 reading inside `<lem resp=\"#wave8-qa\">` within `<app type=\"wave8-overlay\">`.",
        f"- **Repository Footprint Budget**: Total XML size is `{total_tei_bytes:,}` bytes (strictly `<= 15 MB`).",
        "",
        "## File Inventory",
        "",
        "| File | Mode | Pages | Bytes |",
        "| --- | --- | ---: | ---: |",
        f"| `corpus_teiHeader.xml` | `corpus-header` | {manifest.get('total_pages_indexed', 0):,} (indexed) | {header_bytes:,} |",
    ]
    for spec in registry:
        fname = f"{spec.book_id}.xml"
        info = files_written[fname]
        readme_lines.append(f"| `{fname}` | `{info['mode']}` | {info['pages']} | {info['bytes']:,} |")
    readme_lines.extend(
        [
            "",
            "## Regeneration & Validation",
            "",
            "```bash",
            "python literature/tools/export_cldf_tei.py",
            "python -m unittest -v tests/test_cldf_tei_export.py",
            "```",
            "",
        ]
    )
    readme_path = tei_dir / "README.md"
    readme_bytes = write_utf8_lf(readme_path, "\n".join(readme_lines))
    files_written["README.md"] = {"bytes": readme_bytes, "mode": "readme", "sha256": sha256_file(readme_path)}

    return {
        "tei_dir": str(tei_dir),
        "xml_file_count": 1 + len(registry),
        "total_xml_bytes": total_tei_bytes,
        "modes": book_xml_modes,
        "files": files_written,
    }


def export_all(
    repo_root: Path = REPO_ROOT,
    manifest_path: Optional[Path] = None,
    overlay_path: Optional[Path] = None,
    cldf_dir: Optional[Path] = None,
    tei_dir: Optional[Path] = None,
    only: str = "all",
    registry: Sequence[cs.BookSpec] = cs.CORPUS_REGISTRY,
    max_tei_bytes: int = MAX_TEI_TOTAL_BYTES,
) -> Dict[str, Any]:
    m_path = manifest_path or (repo_root / "corpus_index" / "corpus_manifest.json")
    o_path = overlay_path if overlay_path is not None else (repo_root / "docs" / "qa_cross_audit" / "wave8_overlay_patches.jsonl")
    c_dir = cldf_dir or (repo_root / "exports" / "cldf")
    t_dir = tei_dir or (repo_root / "exports" / "tei")

    manifest = json.loads(m_path.read_text(encoding="utf-8"))
    bound_by_record, legacy_by_page, overlay_stats = load_overlay_index(o_path)

    result: Dict[str, Any] = {
        "manifest": str(m_path),
        "overlay": str(o_path) if o_path else None,
        "overlay_stats": overlay_stats,
    }
    if only in ("all", "cldf"):
        result["cldf"] = export_cldf_package(
            repo_root, manifest, bound_by_record, legacy_by_page, overlay_stats, c_dir, registry=registry
        )
    if only in ("all", "tei"):
        result["tei"] = export_tei_package(
            repo_root, manifest, o_path, t_dir, registry=registry, max_total_bytes=max_tei_bytes
        )
    return result


def parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Deterministic CLDF 1.2 + TEI P5 XML exporter for minnan-spanish-corpus."
    )
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT)
    parser.add_argument("--manifest", type=Path, default=None)
    parser.add_argument("--overlay", type=Path, default=None)
    parser.add_argument("--cldf-dir", type=Path, default=None)
    parser.add_argument("--tei-dir", type=Path, default=None)
    parser.add_argument("--only", choices=("all", "cldf", "tei"), default="all")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON summary to stdout.")
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = parse_args(argv)
    summary = export_all(
        repo_root=args.repo_root,
        manifest_path=args.manifest,
        overlay_path=args.overlay,
        cldf_dir=args.cldf_dir,
        tei_dir=args.tei_dir,
        only=args.only,
    )
    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        if "cldf" in summary:
            c = summary["cldf"]
            print(
                f"[CLDF] dir={c['cldf_dir']} languages={c['languages_count']} "
                f"parameters={c['parameters_count']} forms={c['forms_count']} sources={c['sources_count']}"
            )
            print(f"[CLDF] lang_counts={c['lang_counts']}")
            print(f"[CLDF] verdict_counts={c['verdict_counts']}")
        if "tei" in summary:
            t = summary["tei"]
            full_cnt = sum(1 for m in t["modes"].values() if m == "full")
            rep_cnt = sum(1 for m in t["modes"].values() if m != "full")
            print(
                f"[TEI]  dir={t['tei_dir']} xml_files={t['xml_file_count']} "
                f"total_xml_bytes={t['total_xml_bytes']:,} (full={full_cnt}, representative={rep_cnt})"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
