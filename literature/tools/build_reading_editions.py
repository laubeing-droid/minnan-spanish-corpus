#!/usr/bin/env python3
"""Build human-readable Markdown reading editions for all 19 sealed books (1592-1838).

Strictly read-only on all raw diplomatic sources, Wave 8 overlay patches,
derived plain-Chinese glosses, and L12-pure DHS v2 M4 metadata.
NEVER reads UST.md, m4_assembled/, page images, or any gitignored material.

Outputs (UTF-8 no-BOM, LF-only, cr=0):
  - reading_editions/01_1592_明心宝鉴_Mingxin_Baojian.md ...
  - reading_editions/19_1838_B12_戴尔漳州话词汇_Dyer_1838.md
  - reading_editions/README.md
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

_TOOLS_DIR = Path(__file__).resolve().parent
if str(_TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(_TOOLS_DIR))

import corpus_search as cs  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT_DIR = REPO_ROOT / "reading_editions"

CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\U00020000-\U0002ebef]")


@dataclass(frozen=True)
class ReadingEditionSpec:
    order: int
    filename: str
    book_id: str
    zh_title: str
    orig_title: str
    year_display: str
    shelfmark: str
    language_scope: str
    raw_source_display: str
    render_mode: str  # "dhs_table", "lexicon_table", "woodblock_prose", "bilingual_prose", "hab_multi"
    is_b03: bool = False


READING_EDITIONS_PLAN: Tuple[ReadingEditionSpec, ...] = (
    ReadingEditionSpec(
        order=1,
        filename="01_1592_明心宝鉴_Mingxin_Baojian.md",
        book_id="17_BNE_MSS6040",
        zh_title="《明心宝鉴》汉西对译",
        orig_title="Beng Sim Po Cam / Espejo rico del claro corazón (Juan Cobo)",
        year_display="c. 1592",
        shelfmark="BNE Madrid MSS/6040",
        language_scope="汉—西",
        raw_source_display="literature/workspace_p2_cobo_mingxin/diplomatic_17_BNE_MSS6040.jsonl",
        render_mode="bilingual_prose",
    ),
    ReadingEditionSpec(
        order=2,
        filename="02_1593_B03_基督教教义_Doctrina_Christiana.md",
        book_id="B03_BAV_RiservaV73_1593",
        zh_title="《基督教教义》",
        orig_title="Doctrina Christiana en letra y lengua China (Manila: Keng Yong, 1593)",
        year_display="1593",
        shelfmark="BAV Riserva V.73",
        language_scope="闽南语汉字—西",
        raw_source_display="literature/workspace_ext_b03_doctrina1593/B03_Doctrina_1593_full.jsonl",
        render_mode="woodblock_prose",
        is_b03=True,
    ),
    ReadingEditionSpec(
        order=3,
        filename="03_1593_无极天主正教真传实录_Shilu.md",
        book_id="18_BNE_R33396",
        zh_title="《无极天主正教真传实录》",
        orig_title="Bian zhengjiao zhenchuan shilu (Juan Cobo, Manila 1593)",
        year_display="1593",
        shelfmark="BNE Madrid R/33396",
        language_scope="汉—闽",
        raw_source_display="literature/workspace_p2_cobo_shilu/diplomatic_18_BNE_R33396.jsonl",
        render_mode="woodblock_prose",
    ),
    ReadingEditionSpec(
        order=4,
        filename="04_1604_罗马安杰利卡辞典_Angelica_Ms60.md",
        book_id="20_Angelica_Ms60",
        zh_title="《华语—西班牙语辞典》罗马本",
        orig_title="Dictionarium Sino-Hispanicum (Pedro Chirino / Manila, 1604)",
        year_display="1604",
        shelfmark="Biblioteca Angelica Ms. 60",
        language_scope="闽—汉—西",
        raw_source_display="literature/workspace_p2_angelica60/diplomatic_*.jsonl",
        render_mode="lexicon_table",
    ),
    ReadingEditionSpec(
        order=5,
        filename="05_1604_巴黎国家图书馆辞典_BnF_Chinois9276.md",
        book_id="19_BnF_Chinois9276",
        zh_title="《华语—西班牙语辞典》巴黎平行本",
        orig_title="Dictionarium Sino-Hispanicum (Paris Copy, 1604)",
        year_display="1604",
        shelfmark="BnF Chinois 9276",
        language_scope="闽—西",
        raw_source_display="literature/workspace_p2_bnf9276/diplomatic_*.jsonl",
        render_mode="lexicon_table",
    ),
    ReadingEditionSpec(
        order=6,
        filename="06_1606_新刊僚氏正教便览_Bianlan.md",
        book_id="21_ONB_Sin282A_131DA152",
        zh_title="《新刊僚氏正教便览》",
        orig_title="Memorial de la vida christiana en lengua china (Domingo de Nieva, 1606)",
        year_display="1606",
        shelfmark="ÖNB Sin 282-A (131DA152)",
        language_scope="汉—闽—西",
        raw_source_display="literature/workspace_p2_onb_bianlan/diplomatic_21_ONB_Sin282A_131DA152.jsonl",
        render_mode="woodblock_prose",
    ),
    ReadingEditionSpec(
        order=7,
        filename="07_1607_B02_新刊格物穷理便览_Gewu.md",
        book_id="B02_ONB_101F7281",
        zh_title="《新刊格物穷理便览》",
        orig_title="Símbolo de la fe en lengua y letra china (Tomás Mayor, 1607)",
        year_display="1607",
        shelfmark="ÖNB 101.F.7281",
        language_scope="汉—闽—西",
        raw_source_display="literature/workspace_ext_b02_gewu/diplomatic_B02_ONB_101F7281_677p.jsonl",
        render_mode="woodblock_prose",
    ),
    ReadingEditionSpec(
        order=8,
        filename="08_1620_巴塞罗那闽南语语法_UB_Ms1027.md",
        book_id="02_UB_Ms1027",
        zh_title="《漳州话语法》（巴塞罗那本）",
        orig_title="Arte de la Lengua Chio Chiu (Melchor de Mançano, c. 1620)",
        year_display="c. 1620",
        shelfmark="UB CRAI Ms. 1027",
        language_scope="西—闽",
        raw_source_display="literature/workspace_p2_ub1027/diplomatic_*.jsonl",
        render_mode="bilingual_prose",
    ),
    ReadingEditionSpec(
        order=9,
        filename="09_1626_西班牙华语辞典_DHS.md",
        book_id="01_DHS_Hispanico_Sinicum",
        zh_title="《西班牙—华语辞典》",
        orig_title="Dictionario Hispánico Sinicum (Manila Dominicans, c. 1626–1642)",
        year_display="c. 1626–1642",
        shelfmark="AUST Manila Libros Tomo 215",
        language_scope="西—汉—闽—官话",
        raw_source_display="literature/workspace_m2_dhs834/blind_read_p*.json",
        render_mode="dhs_table",
    ),
    ReadingEditionSpec(
        order=10,
        filename="10_1600s_沃尔芬比特尔唐人手稿14册_HAB_14vols.md",
        book_id="HAB_14vols",
        zh_title="《沃尔芬比特尔菲律宾唐人手稿》14 册",
        orig_title="Manila Chinese Manuscripts, Vols. 01–14 (c. 1600–1620s)",
        year_display="c. 1600–1620s",
        shelfmark="HAB Cod. Guelf. 91.2 Extrav. 01–14",
        language_scope="汉—闽—西",
        raw_source_display="literature/workspace_p2_hab/diplomatic_*.jsonl",
        render_mode="hab_multi",
    ),
    ReadingEditionSpec(
        order=11,
        filename="11_1643_B09_迪亚斯官话辞典_莱顿本_Diaz_Leiden.md",
        book_id="B09_Diaz_1643_Leiden",
        zh_title="《迪亚斯官话辞典》（莱顿本）",
        orig_title="Vocabulario de letra China con la explicacion Castellana (Francisco Díaz, 1643)",
        year_display="1643",
        shelfmark="Leiden Univ. Acad. 229",
        language_scope="官话—汉—西",
        raw_source_display="literature/workspace_ext_b09_diaz_leiden/diplomatic_B09_Diaz_1643_Leiden_251p.jsonl",
        render_mode="lexicon_table",
    ),
    ReadingEditionSpec(
        order=12,
        filename="12_1643_B09_迪亚斯官话辞典_柏林本_Diaz_SBB.md",
        book_id="B09_Diaz_1643_SBB",
        zh_title="《迪亚斯官话辞典》（柏林本）",
        orig_title="Vocabulario de letra China con la explicacion Castellana (Francisco Díaz, 1643)",
        year_display="1643",
        shelfmark="SBB Berlin Ms. Sin. 13",
        language_scope="官话—汉—西—拉",
        raw_source_display="literature/workspace_ext_b09_diaz_sbb/diplomatic_B09_Diaz_1643_SBB_612p.jsonl",
        render_mode="lexicon_table",
    ),
    ReadingEditionSpec(
        order=13,
        filename="13_1703_B10_万济国官话语法_Varo_1703.md",
        book_id="B10_Varo_1703",
        zh_title="《华语官话语法》（万济国）",
        orig_title="Arte de la lengua Mandarina (Francisco Varo, Canton 1703)",
        year_display="1703",
        shelfmark="Canton 1703 Woodblock Print",
        language_scope="西—官话",
        raw_source_display="literature/workspace_ext_b10_varo1703/diplomatic_B10_Varo_1703_147p.jsonl",
        render_mode="bilingual_prose",
    ),
    ReadingEditionSpec(
        order=14,
        filename="14_1716_马尼拉闽南语语法残本_AUST_Tomo211.md",
        book_id="22_AUST_Tomo211",
        zh_title="《马尼拉闽南语语法与教理残本》",
        orig_title="Fragmentos de Doctrina Cristiana y Arte de la Lengua Sangley (c. 1716–1720)",
        year_display="c. 1716–1720",
        shelfmark="AUST Manila Folletos Tomo 211",
        language_scope="西—闽",
        raw_source_display="literature/workspace_p2_aust211/diplomatic_*.jsonl",
        render_mode="bilingual_prose",
    ),
    ReadingEditionSpec(
        order=15,
        filename="15_1700s_B05_厦门话西汉辞典样页_AUST_Tomo214Bis.md",
        book_id="B05_AUST_Tomo214Bis",
        zh_title="《厦门话西汉辞典样页》",
        orig_title="Vocabulario Español-Chino del dialecto de Emuy con letras romanas",
        year_display="17–19c",
        shelfmark="AUST Manila Tomo 214 Bis",
        language_scope="西—闽",
        raw_source_display="literature/workspace_ext_b05_aust214bis/diplomatic_B05_AUST_Tomo214Bis_10p.jsonl",
        render_mode="lexicon_table",
    ),
    ReadingEditionSpec(
        order=16,
        filename="16_1700s_B06_闽粤汉西辞典样页_AUST_Tomo216.md",
        book_id="B06_AUST_Tomo216",
        zh_title="《西班牙—华语辞典样页》（AUST Libros Tomo 216，20页）",
        orig_title="Vocabulario de la Lengua Española y China (AUST Libros Tomo 216, 20p sample; cf. Döhla 2025 VLEC Libros 216 [214 bis])",
        year_display="17–19c",
        shelfmark="AUST Manila Libros Tomo 216",
        language_scope="西—闽",
        raw_source_display="literature/workspace_ext_b06_aust216/diplomatic_B06_AUST_Tomo216_20p.jsonl",
        render_mode="lexicon_table",
    ),
    ReadingEditionSpec(
        order=17,
        filename="17_1730_B08_拜尔中国博物志_卷一_Bayer_v1.md",
        book_id="B08_Bayer_1730_v1",
        zh_title="《中国博物志》卷一（拜尔）",
        orig_title="Museum Sinicum, Vol. 1 (Theophilus Siegfried Bayer, St. Petersburg 1730)",
        year_display="1730",
        shelfmark="St. Petersburg 1730 Print, Vol. 1",
        language_scope="拉—汉—闽",
        raw_source_display="literature/workspace_ext_b08_bayer1730/diplomatic_B08_Bayer_1730_v1_402p.jsonl",
        render_mode="bilingual_prose",
    ),
    ReadingEditionSpec(
        order=18,
        filename="18_1730_B08_拜尔中国博物志_卷二_Bayer_v2.md",
        book_id="B08_Bayer_1730_v2",
        zh_title="《中国博物志》卷二（拜尔）",
        orig_title="Museum Sinicum, Vol. 2 (Theophilus Siegfried Bayer, St. Petersburg 1730)",
        year_display="1730",
        shelfmark="St. Petersburg 1730 Print, Vol. 2",
        language_scope="拉—汉—闽",
        raw_source_display="literature/workspace_ext_b08_bayer1730/diplomatic_B08_Bayer_1730_v2_410p.jsonl",
        render_mode="bilingual_prose",
    ),
    ReadingEditionSpec(
        order=19,
        filename="19_1838_B12_戴尔漳州话词汇_Dyer_1838.md",
        book_id="B12_Dyer_1838",
        zh_title="《漳州话词汇与声调论》（戴尔）",
        orig_title="A Vocabulary of the Hok-këèn Dialect & Treatise on Tones (Samuel Dyer, Malacca 1838)",
        year_display="1838",
        shelfmark="Malacca 1838 Print",
        language_scope="英—闽",
        raw_source_display="literature/workspace_ext_b12_dyer1838/diplomatic_B12_Dyer_1838_81p.jsonl",
        render_mode="lexicon_table",
    ),
)

_CORPUS_SPEC_BY_ID: Dict[str, cs.BookSpec] = {s.book_id: s for s in cs.CORPUS_REGISTRY}


def _write_utf8_lf(path: Path, text: str) -> int:
    """Write strictly UTF-8 (no BOM) with LF-only line endings (`cr=0`)."""
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    if not normalized.endswith("\n"):
        normalized += "\n"
    data = normalized.encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return len(data)


def _md_cell(text: str) -> str:
    if not text:
        return ""
    s = text.replace("\r\n", " ").replace("\n", " ").replace("\r", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return s.replace("|", "\\|")


def _md_inline(text: str) -> str:
    if not text:
        return ""
    s = text.replace("\r\n", " ").replace("\n", " ").replace("\r", " ")
    return re.sub(r"\s+", " ", s).strip()


def _format_overlay_note(rec: Dict[str, Any]) -> str:
    pid = rec.get("overlay_patch_id")
    if not pid:
        return ""
    status = (rec.get("overlay_status") or "").strip().upper()
    ov_text = _md_inline(rec.get("overlay_text") or "")
    if status == "CORRECTED" and ov_text:
        return f"[精校补丁 {pid}: {ov_text}]"
    if status:
        return f"[复核 {pid}: {status}]"
    return f"[精校补丁 {pid}: {ov_text}]" if ov_text else f"[复核 {pid}]"


def _load_book_glosses(repo_root: Path, book_id: str) -> Dict[str, str]:
    """Load honest layered machine-unverified gloss hints/candidates for a book.

    Strictly distinguishes `[候选译文·未审]` (candidate_translation) from
    `[词级提示·未审]` (lexical_hints_unreviewed) and skips structural/unknown
    placeholders so raw diplomatic text is never misrepresented as human-verified translation.
    """
    gpath = repo_root / "derived_layers" / "spanish_latin_zh_glosses" / f"gloss_{book_id}.jsonl"
    if not gpath.exists():
        return {}
    out: Dict[str, str] = {}
    with gpath.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            rid = obj.get("record_id")
            if not rid:
                continue
            tier = obj.get("translation_tier") or ""
            if tier in ("structural_only", "unknown"):
                continue
            if tier == "hanzi_spanish_mismatch_flagged":
                label = _md_inline(obj.get("zh_gloss_plain") or "")
            else:
                cand = _md_inline(obj.get("candidate_translation") or "")
                hints = _md_inline(obj.get("lexical_hints_unreviewed") or "")
                if cand:
                    label = f"[候选译文·未审] {cand}"
                elif hints:
                    label = f"[词级提示·未审] {hints}"
                else:
                    # Legacy schema fallback
                    conf = obj.get("gloss_confidence") or ""
                    prov = obj.get("gloss_provenance") or ""
                    if conf == "structural" and (
                        "unmapped_or_proper_name" in prov or "numeral_or_code" in prov
                    ):
                        continue
                    zh = _md_inline(obj.get("zh_gloss_plain") or "")
                    label = zh
            if not label:
                continue
            if len(label) > 96:
                label = label[:93].rstrip() + "…"
            out[rid] = label
    return out


def _format_dhs_m4_note(rec: Dict[str, Any]) -> str:
    """Format concise, strictly L12-pure DHS M4 metadata (ZERO UST.md teacher text)."""
    parts: List[str] = []
    status = rec.get("dhs_m4_status") or ""
    m4 = rec.get("dhs_m4_resolution") or {}
    if isinstance(m4, dict):
        adj = m4.get("adjudication")
        if isinstance(adj, dict):
            adj_id = adj.get("adj_id") or "ADJ"
            ink = _md_inline(adj.get("manuscript_ink") or "")
            tl = _md_inline(adj.get("tailo_modern") or "")
            extra = f"{ink} ({tl})" if ink and tl else (ink or tl)
            if extra:
                parts.append(f"[{adj_id}: {extra}]")
        elif status in ("INK_CORRECTED", "COLUMN_SHIFT_RESTORED", "ROW_SPLIT", "ROW_MERGED"):
            inks = [
                f"{col}={_md_inline(m4.get('ink_' + col) or '')}"
                for col in ("L", "H", "M", "R")
                if m4.get("ink_" + col)
            ]
            if inks:
                parts.append(f"[M4 {status}: {'; '.join(inks)}]")
            else:
                parts.append(f"[M4 {status}]")
    ov = _format_overlay_note(rec)
    if ov:
        parts.append(ov)
    return " ".join(parts)


def _load_b03_pages(repo_root: Path) -> List[Dict[str, Any]]:
    path = repo_root / "literature" / "workspace_ext_b03_doctrina1593" / "B03_Doctrina_1593_full.jsonl"
    pages: List[Dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            pages.append(json.loads(line))
    pages.sort(key=lambda p: (int(p.get("reading_order", 0)), -int(p.get("pdf_page", 0))))
    return pages


def _build_b03_records(
    repo_root: Path,
    patches: Dict[str, List[Dict[str, Any]]],
) -> Tuple[List[Tuple[str, int, str, str, List[Dict[str, Any]]]], int]:
    """Return list of (source_id, pdf_page, page_title, canonical_section, records) and hanzi_chars."""
    pages = _load_b03_pages(repo_root)
    rel = "literature/workspace_ext_b03_doctrina1593/B03_Doctrina_1593_full.jsonl"
    b03_spec = cs.BookSpec(
        book_id="B03_BAV_RiservaV73_1593",
        title="《基督教教义》 Doctrina Christiana en letra y lengua China (1593)",
        year=1593,
        year_display="1593",
        language_scope="Chinese-Hokkien-Spanish",
        glob_patterns=(rel,),
    )
    grouped: List[Tuple[str, int, str, str, List[Dict[str, Any]]]] = []
    hanzi_chars = 0
    for p in pages:
        src_id = cs._clean_str(p.get("source_id")) or b03_spec.book_id
        pdf_page = int(p.get("pdf_page", 0))
        ro = int(p.get("reading_order", 0))
        folio = cs._clean_str(p.get("folio_label"))
        sec = cs._clean_str(p.get("section_type")) or "woodblock_doctrine_body"
        canon = "FRONT_MATTER" if "title" in sec else "BODY_DOCTRINE_PROSE"
        recs: List[Dict[str, Any]] = []
        for idx, line in enumerate(p.get("spanish_lines") or [], start=1):
            s = cs._clean_str(line)
            if not s:
                continue
            r = cs._make_record(
                b03_spec, src_id, pdf_page, folio, sec, f"es_line:{idx}",
                "", s, s, s, rel, canonical_section=canon,
            )
            recs.append(cs.apply_overlay(r, patches))
        for idx, col in enumerate(p.get("hanzi_cols") or [], start=1):
            s = cs._clean_str(col)
            if not s:
                continue
            hanzi_chars += len(CJK_RE.findall(s))
            r = cs._make_record(
                b03_spec, src_id, pdf_page, folio, sec, f"hanzi_col:{idx}",
                s, "", "", s, rel, canonical_section=canon,
            )
            recs.append(cs.apply_overlay(r, patches))
        label = f"第 {ro} 页 (PDF p.{pdf_page:03d})" + (f" · {folio}" if folio else "")
        grouped.append((src_id, pdf_page, label, canon, recs))
    return grouped, hanzi_chars


def _collect_standard_book_pages(
    ed: ReadingEditionSpec,
    repo_root: Path,
    patches: Dict[str, List[Dict[str, Any]]],
    taxonomy: Dict[str, str],
    dhs_m4_cache: Optional[Dict[Tuple[int, int], Dict[str, Any]]],
) -> Tuple[List[Tuple[str, int, str, str, List[Dict[str, Any]]]], int]:
    """Read all pages and records for one of the 18 CORPUS_REGISTRY books."""
    spec = _CORPUS_SPEC_BY_ID[ed.book_id]
    grouped: List[Tuple[str, int, str, str, List[Dict[str, Any]]]] = []
    hanzi_chars = 0
    for rel, page in cs.iter_book_pages(spec, repo_root):
        src_id = cs._clean_str(page.get("source_id")) or spec.book_id
        try:
            pdf_page = int(page.get("pdf_page", 0))
        except (TypeError, ValueError):
            pdf_page = 0
        folio = cs._extract_folio_label(page)
        raw_sec = cs._clean_str(page.get("section_type")) or cs._clean_str(page.get("layout_mode"))
        canon = cs.resolve_canonical_section(raw_sec, taxonomy)
        raw_recs = cs.extract_page_records(
            spec,
            page,
            rel,
            taxonomy=taxonomy,
            dhs_m4_resolutions=dhs_m4_cache if spec.format_kind == "dhs_json" else None,
        )
        recs: List[Dict[str, Any]] = []
        for r in raw_recs:
            r_ov = cs.apply_overlay(r, patches)
            hanzi_chars += len(CJK_RE.findall(r_ov.get("hanzi") or ""))
            recs.append(r_ov)
        page_label = f"p.{pdf_page:04d}" + (f" · {folio}" if folio else "")
        grouped.append((src_id, pdf_page, page_label, canon, recs))
    return grouped, hanzi_chars


def _render_book_markdown(
    ed: ReadingEditionSpec,
    pages_grouped: List[Tuple[str, int, str, str, List[Dict[str, Any]]]],
    hanzi_chars: int,
    gloss_map: Dict[str, str],
) -> Tuple[str, Dict[str, Any]]:
    total_pages = len(pages_grouped)
    total_records = sum(len(recs) for _, _, _, _, recs in pages_grouped)
    overlay_records = sum(
        1 for _, _, _, _, recs in pages_grouped for r in recs if r.get("overlay_patch_id")
    )
    gloss_hits = sum(
        1 for _, _, _, _, recs in pages_grouped for r in recs if r["record_id"] in gloss_map
    )

    lines: List[str] = [
        f"# {ed.zh_title} · {ed.orig_title}",
        "",
        "> **人类直接阅读版**（由 [`literature/tools/build_reading_editions.py`](../literature/tools/build_reading_editions.py) 从封存外交底本确定性生成）。",
        "> 完整保留原稿外交字面；Wave 8 精确绑定补丁（仅挂载 `EXACT_UNIQUE_BOUND`，拒绝未绑定项；属 AI 视觉裁切复核、尚未经人类专家终审）以非破坏性 `[精校补丁 W8-NNN: ...]` 标注；西/拉文献附机辅派生 `[词级提示·未审]` / `[候选译文·未审]` 参考（零人工终审）。",
        "> 返回：[19 书阅读版总目](README.md) · [仓库首页](../README.md)",
        "",
        "| 项目 | 信息 |",
        "| --- | --- |",
        f"| 书目序号 | 第 {ed.order:02d} 部 / 共 19 部（按年代排序） |",
        f"| 文献年代 | {ed.year_display} |",
        f"| 馆藏与索书号 | {ed.shelfmark} |",
        f"| 语种范围 | {ed.language_scope} |",
        f"| 封存物理页数 | {total_pages:,} 页 |",
        f"| 收录记录数 | {total_records:,} 条 |",
        f"| 汉字字符数 | {hanzi_chars:,} 字 |",
        f"| Wave 8 精校标注 | {overlay_records:,} 条 |",
        f"| 派生词级提示（未审） | {gloss_hits:,} 条 |" if gloss_hits else "| 派生词级提示（未审） | —（以汉字/英语为主或未挂载） |",
        f"| 机器封存底本 | `{ed.raw_source_display}` |",
        "",
        "---",
        "",
    ]

    last_hab_vol = ""
    for src_id, pdf_page, page_label, canon, recs in pages_grouped:
        if ed.render_mode == "hab_multi" and src_id != last_hab_vol:
            last_hab_vol = src_id
            lines.append(f"## 卷册：`{src_id}`")
            lines.append("")

        lines.append(f"### {page_label} `{canon}`")
        lines.append("")

        if not recs:
            lines.append("*（本页为空白页、封面或无正文记录）*")
            lines.append("")
            continue

        if ed.render_mode == "dhs_table":
            lines.append("| # | 西班牙语 (L) | 汉字 (H) | 闽南语原稿音写 (M) & 声调 | 官话 (R) | 备注 / 精校 |")
            lines.append("| ---: | --- | --- | --- | --- | --- |")
            for idx, r in enumerate(recs, start=1):
                pos_label = r["entry_ref"].replace("pos:", "")
                raw_l = _md_cell(r.get("gloss") or "")
                raw_h = _md_cell(r.get("hanzi") or "")
                # Extract M and R cleanly from diplomatic_line or romanization
                m_part = ""
                r_part = ""
                for seg in (r.get("diplomatic_line") or "").split(" | "):
                    if seg.startswith("M:"):
                        m_part = seg[2:].strip()
                    elif seg.startswith("R:"):
                        r_part = seg[2:].strip()
                tones = r.get("tone_category") or []
                tone_str = " ".join(t for t in tones if t and not t.startswith("无标号"))
                m_disp = _md_cell(f"{m_part} 〔{tone_str}〕" if (m_part and tone_str) else (m_part or tone_str))
                r_disp = _md_cell(r_part)
                note = _md_cell(_format_dhs_m4_note(r))
                lines.append(f"| {pos_label or idx} | {raw_l} | {raw_h} | {m_disp} | {r_disp} | {note} |")
            lines.append("")

        elif ed.render_mode == "lexicon_table":
            has_hanzi = any(r.get("hanzi") for r in recs)
            if has_hanzi:
                lines.append("| # | 汉字 | 罗马字音写 | 原释 | 词级提示（未审） / 精校 |")
                lines.append("| ---: | --- | --- | --- | --- |")
            else:
                lines.append("| # | 罗马字音写 | 原释 | 词级提示（未审） / 精校 |")
                lines.append("| ---: | --- | --- | --- |")
            for idx, r in enumerate(recs, start=1):
                hz = _md_cell(r.get("hanzi") or "")
                rom = _md_cell(r.get("romanization") or "")
                gl = _md_cell(r.get("gloss") or "")
                if rom == gl and rom:
                    gl = ""
                note_parts: List[str] = []
                zh_g = gloss_map.get(r["record_id"])
                if zh_g:
                    note_parts.append(zh_g)
                ov = _format_overlay_note(r)
                if ov:
                    note_parts.append(ov)
                note = _md_cell(" ".join(note_parts))
                if has_hanzi:
                    lines.append(f"| {idx} | {hz} | {rom} | {gl} | {note} |")
                else:
                    lines.append(f"| {idx} | {rom} | {gl} | {note} |")
            lines.append("")

        elif ed.render_mode == "woodblock_prose":
            for r in recs:
                ref = r.get("entry_ref") or ""
                text = _md_inline(r.get("diplomatic_line") or "")
                if not text:
                    continue
                ov = _format_overlay_note(r)
                suffix = f" `{ov}`" if ov else ""
                if ref.startswith("es_line:") or ref.startswith("la_line:"):
                    zh_g = gloss_map.get(r["record_id"])
                    g_str = f" — *{zh_g}*" if zh_g else ""
                    lines.append(f"> {text}{g_str}{suffix}")
                else:
                    lines.append(f"- {text}{suffix}")
            lines.append("")

        else:
            # bilingual_prose and hab_multi
            for r in recs:
                ref = r.get("entry_ref") or ""
                text = _md_inline(r.get("diplomatic_line") or "")
                if not text:
                    continue
                ov = _format_overlay_note(r)
                zh_g = gloss_map.get(r["record_id"])
                extra_parts: List[str] = []
                if zh_g:
                    extra_parts.append(zh_g)
                if ov:
                    extra_parts.append(ov)
                extra = f" `{' | '.join(extra_parts)}`" if extra_parts else ""
                if ref == "chapter_heading":
                    lines.append(f"**{text}**{extra}")
                    lines.append("")
                else:
                    lines.append(f"- {text}{extra}")
            lines.append("")

    stats = {
        "order": ed.order,
        "filename": ed.filename,
        "book_id": ed.book_id,
        "zh_title": ed.zh_title,
        "orig_title": ed.orig_title,
        "year_display": ed.year_display,
        "shelfmark": ed.shelfmark,
        "language_scope": ed.language_scope,
        "raw_source_display": ed.raw_source_display,
        "pages": total_pages,
        "records": total_records,
        "hanzi_chars": hanzi_chars,
        "overlay_records": overlay_records,
        "gloss_hits": gloss_hits,
    }
    return "\n".join(lines), stats


def _render_index_readme(all_stats: List[Dict[str, Any]]) -> str:
    tot_pages = sum(s["pages"] for s in all_stats)
    tot_records = sum(s["records"] for s in all_stats)
    tot_hanzi = sum(s["hanzi_chars"] for s in all_stats)
    tot_bytes = sum(s["bytes"] for s in all_stats)
    tot_overlays = sum(s["overlay_records"] for s in all_stats)

    lines: List[str] = [
        "# 19 部历史文献 · 人类直接阅读版总目（1592–1838）",
        "",
        "本目录存放全库 **19 部封存历史典籍** 的**人类直接阅读版 Markdown（`.md`）**，按文献年代升序编号（`01`–`19`），可在 GitHub、VS Code 或 Obsidian 中直接点击通读。",
        "",
        f"- **典籍总数**：**19 部**（1592–1838 年，含 18 部核心/扩展全量书 + 第 19 部 1593 年 `B03`《基督教教义》）",
        f"- **物理页数**：**{tot_pages:,} 页** · **记录数**：**{tot_records:,} 条** · **汉字字符**：**{tot_hanzi:,} 字**",
        f"- **精校与译注**：非破坏性内嵌 **Wave 8A+8B 精确记录绑定精校补丁标注**（{tot_overlays:,} 处挂载，仅采纳 `EXACT_UNIQUE_BOUND`、拒绝 `AMBIGUOUS_UNBOUND`，完整保留原稿外交原墨；属 AI 视觉裁切复核、未经人类专家终审）及物理隔离机辅派生 `[词级提示·未审]` / `[候选译文·未审]`（零人工终审）；DHS 严格遵循 L12 版权合规（零 `UST.md` 泄露）",
        f"- **总文件体积**：**{tot_bytes / (1024 * 1024):.2f} MB**（全部 UTF-8 无 BOM、LF-only）",
        "- **一键重算**：`python -X utf8 literature/tools/build_reading_editions.py`",
        "- **返回首页**：[`../README.md`](../README.md)",
        "",
        "## 19 部典籍按年代一览表",
        "",
        "| 序号 | 年代 | 人类直接阅读版（`.md`） | 原馆藏索书号 | 页数 | 记录数 | 汉字数 | 体积 | 原始封存 JSONL / JSON 底本 |",
        "| :---: | :---: | --- | --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for s in all_stats:
        size_kb = s["bytes"] / 1024.0
        size_str = f"{size_kb / 1024.0:.2f} MB" if size_kb >= 1024 else f"{size_kb:.0f} KB"
        lines.append(
            f"| {s['order']:02d} | {s['year_display']} | "
            f"[{s['zh_title']}]({s['filename']}) | {s['shelfmark']} | "
            f"{s['pages']:,} | {s['records']:,} | {s['hanzi_chars']:,} | {size_str} | "
            f"`{s['raw_source_display']}` |"
        )
    lines.extend(
        [
            "",
            "## 阅读说明",
            "",
            "1. **外交原墨零篡改**：所有正文、汉字、17 世纪西/拉/英罗马字音写均逐字提取自封存底本；任何高清视觉复核修正均以 `[精校补丁 W8-NNN: 新读法]` 附注于原墨之后。",
            "2. **辞书表格化排版**：DHS（`09`）、罗马本/巴黎本（`04`/`05`）、迪亚斯官话辞典双本（`11`/`12`）、厦门话/AUST 216 西汉辞典样页（`15`/`16`）与戴尔漳州话词汇（`19`）均按页整理为 Markdown 表格，便于横向对照。",
            "3. **木刻与语法书逐页顺读**：《明心宝鉴》（`01`）、1593《基督教教义》（`02`）、《无极天主正教真传实录》（`03`）、《正教便览》（`06`）、《格物穷理便览》（`07`）、巴塞罗那语法（`08`）、沃尔芬比特尔 14 册（`10`）、万济国官话语法（`13`）、马尼拉语法残本（`14`）与拜尔《中国博物志》两卷（`17`/`18`）按页/按卷逐行排布。",
            "4. **机器检索与学术引用**：如需跨书模糊检索（繁简异体/台罗查古拼）或导出 Excel/BibTeX/Chicago 脚注，请使用 `literature/tools/corpus_search.py` 或本地离线工作台 `literature/tools/corpus_workbench_server.py`。",
        ]
    )
    return "\n".join(lines)


def build_all_reading_editions(
    repo_root: Path = REPO_ROOT,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
    include_glosses: bool = True,
) -> List[Dict[str, Any]]:
    overlay_path = repo_root / "docs" / "qa_cross_audit" / "wave8_overlay_patches.jsonl"
    taxonomy_path = repo_root / "docs" / "qa_cross_audit" / "section_type_taxonomy.json"
    patches = cs.load_overlay_patches(overlay_path)
    taxonomy = cs.load_section_taxonomy(taxonomy_path)

    m4_dir, adj_path = cs._resolve_default_dhs_paths(repo_root, None, None)
    dhs_m4_cache, _ = cs.load_dhs_m4_resolutions(m4_dir, adj_path)

    output_dir.mkdir(parents=True, exist_ok=True)
    all_stats: List[Dict[str, Any]] = []

    for ed in READING_EDITIONS_PLAN:
        if ed.is_b03:
            pages_grouped, hanzi_chars = _build_b03_records(repo_root, patches)
        else:
            pages_grouped, hanzi_chars = _collect_standard_book_pages(
                ed, repo_root, patches, taxonomy, dhs_m4_cache
            )
        gloss_map = _load_book_glosses(repo_root, ed.book_id) if include_glosses else {}
        md_text, stats = _render_book_markdown(ed, pages_grouped, hanzi_chars, gloss_map)
        out_path = output_dir / ed.filename
        byte_len = _write_utf8_lf(out_path, md_text)
        stats["bytes"] = byte_len
        all_stats.append(stats)

    readme_text = _render_index_readme(all_stats)
    _write_utf8_lf(output_dir / "README.md", readme_text)
    return all_stats


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build 19 human-readable Markdown reading editions + reading_editions/README.md"
    )
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument("--no-gloss", action="store_true", help="Skip derived plain-Chinese glosses")
    args = parser.parse_args(argv)

    stats = build_all_reading_editions(
        repo_root=args.repo_root,
        output_dir=args.output_dir,
        include_glosses=not args.no_gloss,
    )
    tot_pages = sum(s["pages"] for s in stats)
    tot_records = sum(s["records"] for s in stats)
    tot_hanzi = sum(s["hanzi_chars"] for s in stats)
    tot_bytes = sum(s["bytes"] for s in stats)
    print(
        f"Built {len(stats)} reading editions + README.md in {args.output_dir} "
        f"({tot_pages:,} pages, {tot_records:,} records, {tot_hanzi:,} Hanzi, "
        f"{tot_bytes / (1024 * 1024):.2f} MB)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
