#!/usr/bin/env python3
"""Full-corpus read-only indexer and 3-way search CLI (1592-1838).

Indexes all sealed, git-committed, L12-safe diplomatic JSON/JSONL corpus files
without modifying any raw diplomatic source or reading any gitignored/copyright
material (such as UST.md, m4_assembled/, _external_refs/, or page images).

Supports:
  - `--build`: scans all sealed diplomatic files (read-only), optionally joins
    Wave 8 overlay patches (`docs/qa_cross_audit/wave8_overlay_patches.jsonl`),
    and writes compact LF-only `corpus_index/corpus_manifest.json` and
    `corpus_index/CORPUS_INDEX_README.md`.
  - `--db <path>` / `--build-cache`: optional local SQLite3 FTS5 acceleration
    database (kept out of git so the repository stays lean).
  - 3-way query CLI: `--hanzi`, `--rom`, `--gloss`, `--source`, `--year-range`,
    `--limit`, `--json`, `--overlay`.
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
from typing import Any, Dict, Iterable, Iterator, List, Optional, Sequence, Tuple


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MANIFEST_PATH = REPO_ROOT / "corpus_index" / "corpus_manifest.json"
DEFAULT_README_PATH = REPO_ROOT / "corpus_index" / "CORPUS_INDEX_README.md"
DEFAULT_OVERLAY_PATH = REPO_ROOT / "docs" / "qa_cross_audit" / "wave8_overlay_patches.jsonl"
DEFAULT_CACHE_DB_PATH = REPO_ROOT / "corpus_index" / ".cache" / "corpus_fts5.db"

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
        title="Vocabulario Chino-Español del dialecto de Emuy (AUST Tomo 216)",
        year=1650,
        year_display="17th-19th c.",
        language_scope="Hokkien-Spanish",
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
) -> Dict[str, Any]:
    record_id = f"{source_id}:p{pdf_page:04d}:{entry_ref}"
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
        "entry_ref": entry_ref,
        "hanzi": hanzi,
        "romanization": romanization,
        "gloss": gloss,
        "diplomatic_line": diplomatic_line,
        "source_file": source_file,
        "overlay_text": None,
        "overlay_status": "raw",
        "overlay_patch_id": None,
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
) -> List[Dict[str, Any]]:
    """Extract searchable records from a single diplomatic page JSON object."""
    source_id = _clean_str(page.get("source_id")) or spec.book_id
    try:
        pdf_page = int(page.get("pdf_page", 0))
    except (TypeError, ValueError):
        pdf_page = 0
    folio_label = _extract_folio_label(page)
    section_type = _clean_str(page.get("section_type")) or _clean_str(page.get("layout_mode"))
    records: List[Dict[str, Any]] = []

    # 1. DHS blind_read_p*.json (4-column L/H/M/R)
    if spec.format_kind == "dhs_json":
        entries = page.get("entries") or []
        for idx, ent in enumerate(entries, start=1):
            if not isinstance(ent, dict):
                continue
            pos = ent.get("position", idx)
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
                records.append(
                    _make_record(
                        spec, source_id, pdf_page, folio_label, section_type,
                        f"pos:{pos}", src_h, rom, src_l, raw, source_file,
                    )
                )
        return records

    # 2. B12_Dyer_1838
    if spec.book_id == "B12_Dyer_1838":
        for idx, item in enumerate(page.get("entries") or [], start=1):
            records.extend(
                _extract_dyer_entry(
                    item, idx, spec, source_id, pdf_page, folio_label, section_type, source_file
                )
            )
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
            ref_id = _clean_str(ent.get("pos")) or _clean_str(ent.get("row_idx")) or _clean_str(ent.get("row")) or str(idx)
            raw = _join_nonempty([hanzi, rom, gloss], sep=" | ")
            if raw:
                records.append(
                    _make_record(
                        spec, source_id, pdf_page, folio_label, section_type,
                        f"entry:{ref_id}", hanzi, rom, gloss, raw, source_file,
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

    return records


def load_overlay_patches(overlay_path: Optional[Path]) -> Dict[str, List[Dict[str, Any]]]:
    """Load optional Wave 8 overlay patches into a lookup dict (key -> list of patches).

    Supports keying by:
      - `record_id`
      - `(source_id, pdf_page, entry_ref)` -> `f"{source_id}:p{pdf_page:04d}:{entry_ref}"`
      - `(source_id, pdf_page, position)` -> `f"{source_id}:p{pdf_page:04d}:pos:{position}"`
      - page-level `(source_id, pdf_page)` -> `f"{source_id}:p{pdf_page:04d}:*"`
    """
    patches: Dict[str, List[Dict[str, Any]]] = {}
    if not overlay_path or not overlay_path.exists():
        return patches
    with overlay_path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            if not isinstance(obj, dict):
                continue
            keys: List[str] = []
            if obj.get("record_id"):
                keys.append(str(obj["record_id"]))
            src = _clean_str(obj.get("source_id") or obj.get("book_id"))
            if src and obj.get("pdf_page") is not None:
                pg = int(obj["pdf_page"])
                if obj.get("entry_ref"):
                    keys.append(f"{src}:p{pg:04d}:{obj['entry_ref']}")
                elif obj.get("position") is not None:
                    keys.append(f"{src}:p{pg:04d}:pos:{obj['position']}")
                else:
                    keys.append(f"{src}:p{pg:04d}:*")
            for k in keys:
                patches.setdefault(k, []).append(obj)
    return patches


def _patch_matches_record(patch: Dict[str, Any], record: Dict[str, Any]) -> bool:
    """Return True if a page-level Wave 8 patch applies to this specific record."""
    old_text = _clean_str(patch.get("old_text"))
    if not old_text:
        return record.get("entry_ref", "").endswith(":1")
    if old_text.startswith("[MISSING"):
        m = re.search(r"before\s+([^\]]+)\]", old_text)
        if m:
            anchor = normalize_hanzi(m.group(1))
            if anchor and anchor in normalize_hanzi(record["diplomatic_line"]):
                return True
        return record.get("entry_ref", "").endswith(":1")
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
    """Attach Wave 8 overlay metadata without mutating original diplomatic text."""
    if not patches:
        return record
    exact_candidates = (
        patches.get(record["record_id"])
        or patches.get(f"{record['book_id']}:p{record['pdf_page']:04d}:{record['entry_ref']}")
    )
    matched_patches: List[Dict[str, Any]] = []
    if exact_candidates:
        matched_patches.extend(exact_candidates)
    else:
        page_candidates = (
            patches.get(f"{record['source_id']}:p{record['pdf_page']:04d}:*")
            or patches.get(f"{record['book_id']}:p{record['pdf_page']:04d}:*")
            or []
        )
        for p in page_candidates:
            if _patch_matches_record(p, record):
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


def iter_all_records(
    repo_root: Path = REPO_ROOT,
    registry: Sequence[BookSpec] = CORPUS_REGISTRY,
    overlay_path: Optional[Path] = None,
    source_filter: Optional[str] = None,
    year_range: Optional[Tuple[int, int]] = None,
) -> Iterator[Dict[str, Any]]:
    patches = load_overlay_patches(overlay_path)
    src_q = source_filter.strip().lower() if source_filter else None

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

        for rel, page in iter_book_pages(spec, repo_root):
            page_source_id = _clean_str(page.get("source_id")) or spec.book_id
            if src_q is not None and not book_matches_src:
                if src_q not in page_source_id.lower():
                    continue
            for rec in extract_page_records(spec, page, rel):
                yield apply_overlay(rec, patches)


def _sha256_files(paths: Sequence[Path]) -> str:
    h = hashlib.sha256()
    for p in paths:
        h.update(p.name.encode("utf-8"))
        h.update(b"\x00")
        h.update(p.read_bytes())
        h.update(b"\x00")
    return h.hexdigest()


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
                record_id TEXT NOT NULL,
                book_id TEXT NOT NULL,
                book_title TEXT NOT NULL,
                year INTEGER NOT NULL,
                year_display TEXT NOT NULL,
                source_id TEXT NOT NULL,
                pdf_page INTEGER NOT NULL,
                folio_label TEXT NOT NULL,
                section_type TEXT NOT NULL,
                entry_ref TEXT NOT NULL,
                hanzi TEXT NOT NULL,
                hanzi_norm TEXT NOT NULL,
                romanization TEXT NOT NULL,
                rom_norm TEXT NOT NULL,
                gloss TEXT NOT NULL,
                gloss_norm TEXT NOT NULL,
                diplomatic_line TEXT NOT NULL,
                source_file TEXT NOT NULL,
                overlay_text TEXT,
                overlay_status TEXT NOT NULL,
                overlay_patch_id TEXT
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

        count = 0
        batch: List[Tuple[Any, ...]] = []
        fts_batch: List[Tuple[Any, ...]] = []
        for rec in records:
            count += 1
            h_norm = normalize_hanzi(rec["hanzi"])
            r_norm = normalize_latin(rec["romanization"])
            g_norm = normalize_latin(rec["gloss"])
            o_norm = normalize_latin(rec["overlay_text"] or "")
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
                    rec["entry_ref"],
                    rec["hanzi"],
                    h_norm,
                    rec["romanization"],
                    r_norm,
                    rec["gloss"],
                    g_norm,
                    rec["diplomatic_line"],
                    rec["source_file"],
                    rec["overlay_text"],
                    rec["overlay_status"],
                    rec["overlay_patch_id"],
                )
            )
            fts_batch.append((count, h_norm, r_norm, g_norm, o_norm))
            if len(batch) >= 2000:
                conn.executemany(
                    "INSERT INTO records VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    batch,
                )
                conn.executemany(
                    "INSERT INTO records_fts(rowid, hanzi_norm, rom_norm, gloss_norm, overlay_norm) VALUES (?,?,?,?,?)",
                    fts_batch,
                )
                batch.clear()
                fts_batch.clear()
        if batch:
            conn.executemany(
                "INSERT INTO records VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                batch,
            )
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
) -> Dict[str, Any]:
    """Scan all sealed diplomatic files (read-only) and emit manifest + README."""
    patches = load_overlay_patches(overlay_path)
    books_meta: List[Dict[str, Any]] = []
    all_records_for_db: List[Dict[str, Any]] = []
    total_pages = 0
    total_records = 0
    total_overlaid = 0
    total_files = 0

    for spec in registry:
        files = resolve_book_files(spec, repo_root)
        page_count = 0
        rec_count = 0
        overlaid_count = 0
        sub_sources: set[str] = set()
        for rel, page in iter_book_pages(spec, repo_root):
            page_count += 1
            src_id = _clean_str(page.get("source_id")) or spec.book_id
            sub_sources.add(src_id)
            for rec in extract_page_records(spec, page, rel):
                rec = apply_overlay(rec, patches)
                rec_count += 1
                if rec["overlay_status"] != "raw":
                    overlaid_count += 1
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
                "content_sha256": _sha256_files(files),
            }
        )

    if db_path is not None:
        build_sqlite_cache(db_path, all_records_for_db)

    years = [b["year"] for b in books_meta if b["pages_indexed"] > 0]
    manifest: Dict[str, Any] = {
        "schema_version": "1.0.0",
        "l12_copyright_compliant": True,
        "read_only_sealed_sources": True,
        "year_span": f"{min(years)}-{max(years)}" if years else "",
        "book_count": len(books_meta),
        "total_source_files": total_files,
        "total_pages_indexed": total_pages,
        "total_records_indexed": total_records,
        "overlay_file": (
            overlay_path.relative_to(repo_root).as_posix()
            if overlay_path and overlay_path.exists() and overlay_path.is_relative_to(repo_root)
            else None
        ),
        "overlay_patch_count": len({id(p) for plist in patches.values() for p in plist}),
        "total_overlaid_records": total_overlaid,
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
    lines: List[str] = [
        "# Full-Corpus Read-Only Index (`corpus_index/`)",
        "",
        "Zero-bloat, L12-compliant read-only index over all sealed diplomatic",
        "corpus files committed in this repository (1592–1838).",
        "",
        "## Summary",
        "",
        f"- **Books indexed**: `{manifest['book_count']}`",
        f"- **Year span**: `{manifest['year_span']}`",
        f"- **Source files**: `{manifest['total_source_files']}`",
        f"- **Total pages indexed**: `{manifest['total_pages_indexed']}`",
        f"- **Total searchable records**: `{manifest['total_records_indexed']}`",
        f"- **Wave 8 overlay patches active**: `{manifest['overlay_patch_count']}` (`{manifest['total_overlaid_records']}` overlaid records)",
        "- **L12 Compliance**: Reads ONLY git-committed diplomatic files; NEVER reads `UST.md`, `m4_assembled/`, `_external_refs/`, or page images.",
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
            "# Rebuild corpus_manifest.json + CORPUS_INDEX_README.md (read-only over sealed files)",
            "python literature/tools/corpus_search.py --build",
            "",
            "# Optional: build local SQLite FTS5 cache (kept untracked in corpus_index/.cache/)",
            "python literature/tools/corpus_search.py --build --build-cache",
            "",
            "# 3-way searches (Hanzi / Romanization / Spanish-Latin-English Gloss)",
            "python literature/tools/corpus_search.py --hanzi 僚氏",
            "python literature/tools/corpus_search.py --rom lang --year-range 1592-1650",
            "python literature/tools/corpus_search.py --gloss Dios --source DHS --json",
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
    limit: int = 25,
) -> Dict[str, Any]:
    """Query prebuilt SQLite3 database with exact substring/diacritic parity."""
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    try:
        clauses: List[str] = []
        params: List[Any] = []
        if year_range is not None:
            clauses.append("year BETWEEN ? AND ?")
            params.extend([year_range[0], year_range[1]])
        if source:
            sq = f"%{source.strip().lower()}%"
            clauses.append("(LOWER(book_id) LIKE ? OR LOWER(source_id) LIKE ?)")
            params.extend([sq, sq])
        if hanzi:
            hq = f"%{normalize_hanzi(hanzi)}%"
            clauses.append("(hanzi_norm LIKE ? OR REPLACE(COALESCE(overlay_text, ''), ' ', '') LIKE ?)")
            params.extend([hq, hq])
        if rom:
            rq = f"%{normalize_latin(rom)}%"
            clauses.append("(rom_norm LIKE ? OR LOWER(COALESCE(overlay_text, '')) LIKE ?)")
            params.extend([rq, rq])
        if gloss:
            gq = f"%{normalize_latin(gloss)}%"
            clauses.append("(gloss_norm LIKE ? OR LOWER(COALESCE(overlay_text, '')) LIKE ?)")
            params.extend([gq, gq])

        where_sql = (" WHERE " + " AND ".join(clauses)) if clauses else ""
        sql = f"SELECT * FROM records{where_sql}"
        scored: List[Tuple[int, int, str, Dict[str, Any]]] = []
        for row in conn.execute(sql, params):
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
                "entry_ref": row["entry_ref"],
                "hanzi": row["hanzi"],
                "romanization": row["romanization"],
                "gloss": row["gloss"],
                "diplomatic_line": row["diplomatic_line"],
                "source_file": row["source_file"],
                "overlay_text": row["overlay_text"],
                "overlay_status": row["overlay_status"],
                "overlay_patch_id": row["overlay_patch_id"],
            }
            sc = _match_and_score(rec, hanzi, rom, gloss)
            if sc is not None:
                scored.append((sc, rec["year"], rec["record_id"], rec))
        scored.sort(key=lambda t: (t[0], t[1], t[2]))
        total = len(scored)
        results = [t[3] for t in (scored[:limit] if limit > 0 else scored)]
        return {
            "backend": "sqlite",
            "total_matches": total,
            "returned": len(results),
            "results": results,
        }
    finally:
        conn.close()


def search_corpus(
    repo_root: Path = REPO_ROOT,
    hanzi: Optional[str] = None,
    rom: Optional[str] = None,
    gloss: Optional[str] = None,
    source: Optional[str] = None,
    year_range: Optional[Tuple[int, int]] = None,
    limit: int = 25,
    overlay_path: Optional[Path] = DEFAULT_OVERLAY_PATH,
    db_path: Optional[Path] = None,
    registry: Sequence[BookSpec] = CORPUS_REGISTRY,
) -> Dict[str, Any]:
    """Run a 3-way search across the sealed corpus (SQLite cache or direct scan)."""
    if db_path is not None and db_path.exists():
        res = search_sqlite(
            db_path=db_path,
            hanzi=hanzi,
            rom=rom,
            gloss=gloss,
            source=source,
            year_range=year_range,
            limit=limit,
        )
        res["query"] = {
            "hanzi": hanzi,
            "rom": rom,
            "gloss": gloss,
            "source": source,
            "year_range": f"{year_range[0]}-{year_range[1]}" if year_range else None,
        }
        return res

    scored: List[Tuple[int, int, str, Dict[str, Any]]] = []
    for rec in iter_all_records(
        repo_root=repo_root,
        registry=registry,
        overlay_path=overlay_path,
        source_filter=source,
        year_range=year_range,
    ):
        sc = _match_and_score(rec, hanzi, rom, gloss)
        if sc is not None:
            scored.append((sc, rec["year"], rec["record_id"], rec))

    scored.sort(key=lambda t: (t[0], t[1], t[2]))
    total = len(scored)
    results = [t[3] for t in (scored[:limit] if limit > 0 else scored)]
    return {
        "backend": "direct_scan",
        "query": {
            "hanzi": hanzi,
            "rom": rom,
            "gloss": gloss,
            "source": source,
            "year_range": f"{year_range[0]}-{year_range[1]}" if year_range else None,
        },
        "total_matches": total,
        "returned": len(results),
        "results": results,
    }


def format_text_results(payload: Dict[str, Any]) -> str:
    lines: List[str] = [
        f"Matches: {payload['total_matches']} (showing {payload['returned']}, backend={payload['backend']})"
    ]
    for i, r in enumerate(payload["results"], start=1):
        folio = r["folio_label"] or "-"
        status = r["overlay_status"]
        lines.append(
            f"[{i}] {r['source_id']} ({r['year_display']}) | p.{r['pdf_page']} | {folio} | {r['entry_ref']} | status={status}"
        )
        lines.append(f"    Book: {r['book_title']}")
        lines.append(f"    Diplomatic: {r['diplomatic_line']}")
        if r.get("overlay_text"):
            lines.append(f"    Overlay ({status}): {r['overlay_text']}")
    return "\n".join(lines)


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Full-corpus read-only indexer & 3-way search CLI (1592-1838)."
    )
    parser.add_argument(
        "--build",
        action="store_true",
        help="Build corpus_index/corpus_manifest.json and CORPUS_INDEX_README.md (read-only).",
    )
    parser.add_argument(
        "--build-cache",
        action="store_true",
        help="When used with --build, also build local SQLite FTS5 cache at corpus_index/.cache/corpus_fts5.db.",
    )
    parser.add_argument("--db", type=Path, default=None, help="Optional SQLite FTS5 cache path.")
    parser.add_argument("--overlay", type=Path, default=DEFAULT_OVERLAY_PATH, help="Optional Wave 8 overlay JSONL path.")
    parser.add_argument("--hanzi", type=str, default=None, help="Hanzi substring query.")
    parser.add_argument("--rom", type=str, default=None, help="Romanization query (diacritic- & case-insensitive).")
    parser.add_argument("--gloss", type=str, default=None, help="Spanish/Latin/English gloss query.")
    parser.add_argument("--source", type=str, default=None, help="Filter by book_id, source_id, or alias.")
    parser.add_argument("--year-range", type=str, default=None, help="Year range filter, e.g. 1592-1650.")
    parser.add_argument("--limit", type=int, default=25, help="Max results to return (0 = unlimited). Default: 25.")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")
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
            print(
                f"Built corpus manifest: {manifest['book_count']} books, "
                f"{manifest['total_pages_indexed']} pages, "
                f"{manifest['total_records_indexed']} records "
                f"(overlay patches={manifest['overlay_patch_count']})."
            )
        return 0

    if not any([args.hanzi, args.rom, args.gloss, args.source, args.year_range]):
        parser.print_help()
        return 1

    yr = parse_year_range(args.year_range)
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
        limit=args.limit,
        overlay_path=args.overlay,
        db_path=db_target,
    )
    if args.as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(format_text_results(payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
