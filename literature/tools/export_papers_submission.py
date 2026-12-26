#!/usr/bin/env python3
"""Publication-grade Word (.docx) and XeLaTeX (.tex + .bib) submission exporter.

Parses `docs/papers/PAPER_01..05*.md` (strictly read-only) via a clean Markdown
block + inline AST parser and generates:

  docs/papers/submission_packages/
    - PAPER_01.docx .. PAPER_05.docx   (A4, 2.54 cm margins, SimSun + Times New Roman,
                                        running header + PAGE footer, hanging-indent refs,
                                        true academic three-line tables [三线表])
    - PAPER_01.tex  .. PAPER_05.tex    (Compile-ready XeLaTeX `ctexart` + `booktabs`
                                        `longtable` + `natbib` + clean math/escaping)
    - PAPER_01.bib  .. PAPER_05.bib    (Syntactically valid BibTeX entries parsed from
                                        each manuscript's verified References section)
    - README.md                        (Submission guide, target journals, compile
                                        instructions, and exact SHA-256 inventory)

Design invariants:
  - Zero external dependencies beyond `python-docx` (stdlib for AST, LaTeX, BibTeX).
  - Strictly read-only over `docs/papers/PAPER_01..05*.md` and all corpus files.
  - Never reads images or restricted local files; never emits personal emails.
  - All text outputs (`.tex`, `.bib`, `.md`) are UTF-8 without BOM, LF-only (`cr=0`).
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PAPERS_DIR = REPO_ROOT / "docs" / "papers"
DEFAULT_OUTPUT_DIR = DEFAULT_PAPERS_DIR / "submission_packages"


@dataclass(frozen=True)
class PaperSpec:
    paper_id: str
    source_filename: str
    short_running_title: str
    target_journals: str
    language_variant: str


PAPER_SPECS: Tuple[PaperSpec, ...] = (
    PaperSpec(
        paper_id="PAPER_01",
        source_filename="PAPER_01_MANILA_TRILOGY_PHONETIC_LOANS.md",
        short_running_title="1593–1607 马尼拉汉文木刻三部曲西闽对音与早期闽南语音系",
        target_journals="*T'oung Pao* / *Asia Major* / 《历史语言研究所集刊》 / *Monumenta Serica*",
        language_variant="Simplified Chinese + English Abstract",
    ),
    PaperSpec(
        paper_id="PAPER_02",
        source_filename="PAPER_02_DIAZ_1643_STEMMA_5733_HANZI.md",
        short_running_title="迪亚斯（1643）《汉西辞典》双本全量对勘与道明会官闽音系考",
        target_journals="*Historiographia Linguistica* / *Bulletin of Chinese Linguistics* / 《中国语文》",
        language_variant="Simplified Chinese + English Abstract",
    ),
    PaperSpec(
        paper_id="PAPER_03",
        source_filename="PAPER_03_ANGELICA_BNF_PARALLEL_ANCHORING.md",
        short_running_title="羅馬安吉利卡 Ms. 60 與巴黎法圖 Chinois 9276 計算校勘與譜系考",
        target_journals="《清華學報》(*Tsing Hua Journal of Chinese Studies*) / *Language and Linguistics* / 《漢學研究》",
        language_variant="Traditional Chinese + English Abstract",
    ),
    PaperSpec(
        paper_id="PAPER_04",
        source_filename="PAPER_04_EARLY_HOKKIEN_TONES_ORTHOGRAPHY_1620_1838.md",
        short_running_title="早期闽南语的音系、声调、正字法与虚词演变（1592–1838）",
        target_journals="*Diachronica* / *Journal of Chinese Linguistics* / *Journal of East Asian Linguistics*",
        language_variant="Simplified Chinese + English Abstract",
    ),
    PaperSpec(
        paper_id="PAPER_05",
        source_filename="PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md",
        short_running_title="短命多轨并行代理、交叉互证审计与非破坏性覆层计算史学方法论",
        target_journals="*Digital Scholarship in the Humanities (DSH)* / *JDMDH* / 《数字人文》",
        language_variant="Simplified Chinese + English Abstract (Double-Blind Ready)",
    ),
)


# ---------------------------------------------------------------------------
# Block AST definitions
# ---------------------------------------------------------------------------


@dataclass
class Block:
    pass


@dataclass
class HeadingBlock(Block):
    level: int
    text: str


@dataclass
class ParagraphBlock(Block):
    text: str
    role: str = "body"  # body | subtitle | front_meta | keywords | table_caption | table_note | english_abstract | abstract_body


@dataclass
class HorizontalRuleBlock(Block):
    pass


@dataclass
class CodeBlock(Block):
    lang: str
    lines: List[str]


@dataclass
class DisplayMathBlock(Block):
    latex: str


@dataclass
class BlockquoteBlock(Block):
    paragraphs: List[str]


@dataclass
class TableBlock(Block):
    headers: List[str]
    alignments: List[str]  # "left" | "center" | "right"
    rows: List[List[str]]


@dataclass
class ListItemBlock(Block):
    ordered: bool
    marker: str
    text: str
    indent: int = 0
    is_reference: bool = False
    ref_category: str = ""


@dataclass
class ParsedDocument:
    title: str
    subtitle: str
    blocks: List[Block]
    table_count: int
    reference_items: List[Tuple[str, str]]  # (category, raw_text)


# ---------------------------------------------------------------------------
# Inline AST definitions
# ---------------------------------------------------------------------------


@dataclass
class InlineToken:
    kind: str  # text | math | code | linebreak | url
    text: str
    bold: bool = False
    italic: bool = False
    superscript: bool = False
    subscript: bool = False


# ---------------------------------------------------------------------------
# Markdown Block Parser
# ---------------------------------------------------------------------------

HEADING_RE = re.compile(r"^(#{1,4})\s+(.*?)\s*$")
HR_RE = re.compile(r"^(\-{3,}|\*{3,}|_{3,})\s*$")
FENCE_RE = re.compile(r"^```(\S*)\s*$")
TABLE_SEP_RE = re.compile(r"^\|[\s:\-\|]+\|$")
ORDERED_LIST_RE = re.compile(r"^(\s*)(\d+)\.\s+(.*)$")
BULLET_LIST_RE = re.compile(r"^(\s*)[-*+]\s+(.*)$")
REF_HEADING_RE = re.compile(r"^(参考文献|參考文獻)")
TABLE_CAPTION_RE = re.compile(
    r"^(?:\*{1,2})?(?:表|图|圖)\s*\d+\s*[：:]"
)
TABLE_NOTE_RE = re.compile(r"^(?:\*{1,2})?(?:注|註)[：:]")
KEYWORDS_RE = re.compile(r"^\*\*(?:关键词|關鍵詞|Keywords)\*\*[：:]")
FRONT_META_RE = re.compile(r"^\*\*(?:投稿目标|双盲匿名说明|数据与合规声明)\*\*[：:]")


def split_markdown_table_row(line: str) -> List[str]:
    """Split a Markdown pipe-table row into cell strings, respecting multi-backtick spans and escapes."""
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    cells: List[str] = []
    buf: List[str] = []
    code_ticks = 0
    i = 0
    n = len(stripped)
    while i < n:
        ch = stripped[i]
        if ch == "\\" and i + 1 < n and stripped[i + 1] == "|" and code_ticks == 0:
            buf.append("|")
            i += 2
            continue
        if ch == "`":
            j = i
            while j < n and stripped[j] == "`":
                j += 1
            run_len = j - i
            if code_ticks == 0:
                code_ticks = run_len
            elif run_len == code_ticks:
                code_ticks = 0
            buf.append(stripped[i:j])
            i = j
            continue
        if ch == "|" and code_ticks == 0:
            cells.append("".join(buf).strip())
            buf = []
            i += 1
            continue
        buf.append(ch)
        i += 1
    cells.append("".join(buf).strip())
    return cells


def parse_table_alignments(sep_line: str) -> List[str]:
    raw_cells = split_markdown_table_row(sep_line)
    aligns: List[str] = []
    for cell in raw_cells:
        c = cell.strip()
        if c.startswith(":") and c.endswith(":"):
            aligns.append("center")
        elif c.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")
    return aligns


def is_cjk_dominant(text: str) -> bool:
    cjk = sum(1 for ch in text if "\u4e00" <= ch <= "\u9fff" or "\u3400" <= ch <= "\u4dbf")
    latin = sum(1 for ch in text if "A" <= ch <= "Z" or "a" <= ch <= "z")
    return cjk >= latin


def parse_markdown_document(markdown_text: str) -> ParsedDocument:
    """Parse a full academic Markdown manuscript into a typed block AST."""
    lines = markdown_text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    blocks: List[Block] = []
    title = ""
    subtitle = ""
    table_count = 0
    reference_items: List[Tuple[str, str]] = []

    in_references = False
    current_ref_category = "General"
    current_section = ""

    i = 0
    n = len(lines)
    while i < n:
        raw = lines[i]
        stripped = raw.strip()

        if not stripped:
            i += 1
            continue

        # Fenced code block
        fm = FENCE_RE.match(stripped)
        if fm:
            lang = fm.group(1)
            code_lines: List[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            if i < n:
                i += 1  # consume closing fence
            blocks.append(CodeBlock(lang=lang, lines=code_lines))
            continue

        # Display math block (single-line or multi-line $$...$$)
        if stripped.startswith("$$"):
            if stripped.endswith("$$") and len(stripped) > 4:
                blocks.append(DisplayMathBlock(latex=stripped[2:-2].strip()))
                i += 1
                continue
            math_lines: List[str] = []
            first_rest = stripped[2:].strip()
            if first_rest:
                math_lines.append(first_rest)
            i += 1
            while i < n and not lines[i].strip().endswith("$$"):
                math_lines.append(lines[i].strip())
                i += 1
            if i < n:
                end_rest = lines[i].strip()[:-2].strip()
                if end_rest:
                    math_lines.append(end_rest)
                i += 1
            blocks.append(DisplayMathBlock(latex="\n".join(math_lines).strip()))
            continue

        # Horizontal rule
        if HR_RE.match(stripped):
            blocks.append(HorizontalRuleBlock())
            i += 1
            continue

        # Heading
        hm = HEADING_RE.match(stripped)
        if hm:
            level = len(hm.group(1))
            htext = hm.group(2).strip()
            if level == 1 and not title:
                title = htext
                blocks.append(HeadingBlock(level=1, text=htext))
            elif level == 2 and not subtitle and len(blocks) == 1 and not is_cjk_dominant(htext):
                # PAPER_02 uses `## English Title` directly below `# Chinese Title`
                subtitle = htext
                blocks.append(ParagraphBlock(text=htext, role="subtitle"))
            else:
                if level == 2:
                    current_section = htext
                    if REF_HEADING_RE.match(htext):
                        in_references = True
                        current_ref_category = htext
                    else:
                        in_references = False
                elif level == 3 and in_references:
                    current_ref_category = htext
                blocks.append(HeadingBlock(level=level, text=htext))
            i += 1
            continue

        # Pipe table
        if stripped.startswith("|") and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1].strip()):
            headers = split_markdown_table_row(raw)
            alignments = parse_table_alignments(lines[i + 1])
            num_cols = max(len(headers), len(alignments))
            if len(headers) < num_cols:
                headers.extend([""] * (num_cols - len(headers)))
            if len(alignments) < num_cols:
                alignments.extend(["left"] * (num_cols - len(alignments)))
            rows: List[List[str]] = []
            i += 2
            while i < n and lines[i].strip().startswith("|"):
                row_cells = split_markdown_table_row(lines[i])
                if len(row_cells) < num_cols:
                    row_cells.extend([""] * (num_cols - len(row_cells)))
                elif len(row_cells) > num_cols:
                    row_cells = row_cells[:num_cols]
                rows.append(row_cells)
                i += 1
            blocks.append(TableBlock(headers=headers, alignments=alignments, rows=rows))
            table_count += 1
            continue

        # Blockquote
        if stripped.startswith(">"):
            quote_paras: List[str] = []
            curr_para: List[str] = []
            while i < n and lines[i].strip().startswith(">"):
                qline = lines[i].strip()[1:].lstrip()
                if not qline:
                    if curr_para:
                        quote_paras.append(" ".join(curr_para))
                        curr_para = []
                else:
                    curr_para.append(qline)
                i += 1
            if curr_para:
                quote_paras.append(" ".join(curr_para))
            blocks.append(BlockquoteBlock(paragraphs=quote_paras))
            continue

        # Ordered list item
        om = ORDERED_LIST_RE.match(raw)
        if om:
            indent = len(om.group(1))
            marker = om.group(2)
            item_text = om.group(3).strip()
            i += 1
            # Continuation lines indented more than the marker
            while (
                i < n
                and lines[i].strip()
                and not HEADING_RE.match(lines[i].strip())
                and not ORDERED_LIST_RE.match(lines[i])
                and not BULLET_LIST_RE.match(lines[i])
                and not HR_RE.match(lines[i].strip())
                and not lines[i].strip().startswith("|")
                and not lines[i].strip().startswith(">")
                and not lines[i].strip().startswith("```")
                and lines[i].startswith("  ")
            ):
                item_text += " " + lines[i].strip()
                i += 1
            blocks.append(
                ListItemBlock(
                    ordered=True,
                    marker=marker,
                    text=item_text,
                    indent=indent,
                    is_reference=in_references,
                    ref_category=current_ref_category if in_references else "",
                )
            )
            if in_references:
                reference_items.append((current_ref_category, item_text))
            continue

        # Unordered bullet list item
        bm = BULLET_LIST_RE.match(raw)
        if bm:
            indent = len(bm.group(1))
            item_text = bm.group(2).strip()
            i += 1
            while (
                i < n
                and lines[i].strip()
                and not HEADING_RE.match(lines[i].strip())
                and not ORDERED_LIST_RE.match(lines[i])
                and not BULLET_LIST_RE.match(lines[i])
                and not HR_RE.match(lines[i].strip())
                and not lines[i].strip().startswith("|")
                and not lines[i].strip().startswith(">")
                and not lines[i].strip().startswith("```")
                and lines[i].startswith("  ")
            ):
                item_text += " " + lines[i].strip()
                i += 1
            blocks.append(
                ListItemBlock(
                    ordered=False,
                    marker="•",
                    text=item_text,
                    indent=indent,
                )
            )
            continue

        # Regular paragraph (splitting explicit two-space hard line breaks in front matter)
        if FRONT_META_RE.match(stripped):
            blocks.append(ParagraphBlock(text=stripped.rstrip(), role="front_meta"))
            i += 1
            continue

        para_lines: List[str] = [stripped]
        i += 1
        while i < n:
            nxt = lines[i]
            nstrip = nxt.strip()
            if (
                not nstrip
                or HEADING_RE.match(nstrip)
                or HR_RE.match(nstrip)
                or FENCE_RE.match(nstrip)
                or nstrip.startswith("$$")
                or nstrip.startswith(">")
                or ORDERED_LIST_RE.match(nxt)
                or BULLET_LIST_RE.match(nxt)
                or (nstrip.startswith("|") and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1].strip()))
                or FRONT_META_RE.match(nstrip)
            ):
                break
            para_lines.append(nstrip)
            i += 1

        para_text = " ".join(para_lines)
        role = "body"
        if (
            not subtitle
            and len(blocks) == 1
            and isinstance(blocks[0], HeadingBlock)
            and blocks[0].level == 1
            and not is_cjk_dominant(para_text)
        ):
            # Strip outer **...** on English subtitle if present
            if para_text.startswith("**") and para_text.endswith("**") and para_text.count("**") == 2:
                subtitle = para_text[2:-2].strip()
                para_text = subtitle
            else:
                subtitle = para_text
            role = "subtitle"
        elif KEYWORDS_RE.match(para_text):
            role = "keywords"
        elif TABLE_CAPTION_RE.match(para_text):
            role = "table_caption"
        elif TABLE_NOTE_RE.match(para_text):
            role = "table_note"
        elif current_section.lower() == "abstract" or para_text.startswith("**English Abstract**"):
            role = "english_abstract"
        elif current_section.startswith("摘要") or para_text.startswith("**中文摘要**"):
            role = "abstract_body"

        blocks.append(ParagraphBlock(text=para_text, role=role))

    return ParsedDocument(
        title=title,
        subtitle=subtitle,
        blocks=blocks,
        table_count=table_count,
        reference_items=reference_items,
    )


# ---------------------------------------------------------------------------
# Inline Markdown Tokenizer (CommonMark-flanking aware, handles nested */**)
# ---------------------------------------------------------------------------

URL_RE = re.compile(r"https?://[^\s<>)\]]+")


def _is_punct_or_space(ch: str) -> bool:
    if not ch or ch.isspace():
        return True
    cat = unicodedata.category(ch)
    return cat.startswith(("P", "S", "Z"))


def _find_closing_stars(text: str, start: int, count: int) -> int:
    """Find matching closing `*` or `**` starting at `start`, skipping code/math/escapes."""
    i = start
    n = len(text)
    marker = "*" * count
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            i += 2
            continue
        if ch == "`":
            ticks = 1
            while i + ticks < n and text[i + ticks] == "`":
                ticks += 1
            close = text.find("`" * ticks, i + ticks)
            i = (close + ticks) if close != -1 else (i + ticks)
            continue
        if ch == "$" and (i + 1 >= n or text[i + 1] != "$"):
            close = text.find("$", i + 1)
            if close != -1:
                i = close + 1
                continue
        if text.startswith(marker, i):
            prev_ch = text[i - 1] if i > 0 else " "
            if count == 1:
                # Skip any `**` (run of exactly 2 stars) regardless of flanking whitespace,
                # so nested bold `**6**` inside outer italic `*...*` never prematurely closes italic.
                if i + 1 < n and text[i + 1] == "*":
                    if i + 2 < n and text[i + 2] == "*":
                        # `***` closes italic+bold together if right-flanking
                        if not prev_ch.isspace():
                            return i
                        i += 3
                        continue
                    i += 2
                    continue
            # Right-flanking: not preceded by whitespace
            if not prev_ch.isspace():
                return i
        i += 1
    return -1


def parse_inline_markdown(
    text: str,
    *,
    bold: bool = False,
    italic: bool = False,
) -> List[InlineToken]:
    """Parse inline Markdown into flat styled tokens with ZERO raw syntax leaks."""
    tokens: List[InlineToken] = []
    buf: List[str] = []

    def flush_text() -> None:
        if buf:
            s = "".join(buf)
            # Split URLs out only when not inside code/math
            pos = 0
            for m in URL_RE.finditer(s):
                if m.start() > pos:
                    tokens.append(
                        InlineToken(kind="text", text=s[pos : m.start()], bold=bold, italic=italic)
                    )
                url_str = m.group(0)
                trailing = ""
                while url_str and url_str[-1] in ".,;:)":
                    trailing = url_str[-1] + trailing
                    url_str = url_str[:-1]
                tokens.append(InlineToken(kind="url", text=url_str, bold=bold, italic=italic))
                if trailing:
                    tokens.append(InlineToken(kind="text", text=trailing, bold=bold, italic=italic))
                pos = m.end()
            if pos < len(s):
                tokens.append(InlineToken(kind="text", text=s[pos:], bold=bold, italic=italic))
            buf.clear()

    i = 0
    n = len(text)
    while i < n:
        ch = text[i]

        # HTML <br> / <br/> line break
        if text[i : i + 4].lower() == "<br>":
            flush_text()
            tokens.append(InlineToken(kind="linebreak", text="\n", bold=bold, italic=italic))
            i += 4
            continue
        if text[i : i + 5].lower() == "<br/>":
            flush_text()
            tokens.append(InlineToken(kind="linebreak", text="\n", bold=bold, italic=italic))
            i += 5
            continue

        # Escaped statistical significance stars (\*\*\* or \*\*) -> typographic superscript asterisks
        if text.startswith(r"\*\*\*", i):
            flush_text()
            tokens.append(
                InlineToken(kind="sig_stars", text="∗∗∗", bold=bold, italic=False, superscript=True)
            )
            i += 6
            continue
        if text.startswith(r"\*\*", i):
            flush_text()
            tokens.append(
                InlineToken(kind="sig_stars", text="∗∗", bold=bold, italic=False, superscript=True)
            )
            i += 4
            continue

        # Backslash escape (e.g. \*, \_, \[, \], \\)
        if ch == "\\" and i + 1 < n and text[i + 1] in r"\`*_{}[]()#+-.!|<>":
            buf.append(text[i + 1])
            i += 2
            continue

        # Inline code span (`...` or ``...``)
        if ch == "`":
            ticks = 1
            while i + ticks < n and text[i + ticks] == "`":
                ticks += 1
            # Guard against orphaned typo closing backtick in source (e.g., `《p.255–256` + "`" + " 十一")
            prev_ch = text[i - 1] if i > 0 else " "
            next_ch = text[i + ticks] if i + ticks < n else " "
            if ticks == 1 and prev_ch.isalnum() and next_ch.isspace():
                i += 1
                continue
            close = text.find("`" * ticks, i + ticks)
            if close != -1:
                flush_text()
                code_str = text[i + ticks : close]
                if ticks > 1 and code_str.startswith(" ") and code_str.endswith(" ") and len(code_str) >= 2:
                    code_str = code_str[1:-1]
                tokens.append(InlineToken(kind="code", text=code_str, bold=bold, italic=italic))
                i = close + ticks
                continue
            buf.append(ch)
            i += 1
            continue

        # Inline math ($...$)
        if ch == "$" and (i + 1 < n and text[i + 1] != "$"):
            close = text.find("$", i + 1)
            if close != -1 and "\n" not in text[i + 1 : close]:
                math_content = text[i + 1 : close]
                if math_content and not math_content[0].isspace() and not math_content[-1].isspace():
                    flush_text()
                    tokens.append(InlineToken(kind="math", text=math_content, bold=bold, italic=italic))
                    i = close + 1
                    continue
            buf.append(ch)
            i += 1
            continue

        # Bold+Italic (***...***)
        if text.startswith("***", i) and not bold and not italic:
            next_ch = text[i + 3] if i + 3 < n else " "
            if not next_ch.isspace():
                # First try exact ***...***
                close3 = _find_closing_stars(text, i + 3, 3)
                # Also check if this is **(*...* ...)** like ***-k* 100.0%**
                close2 = _find_closing_stars(text, i + 2, 2)
                if close3 != -1 and (close2 == -1 or close3 <= close2):
                    flush_text()
                    inner = text[i + 3 : close3]
                    tokens.extend(parse_inline_markdown(inner, bold=True, italic=True))
                    i = close3 + 3
                    continue
                if close2 != -1:
                    flush_text()
                    inner = text[i + 2 : close2]
                    tokens.extend(parse_inline_markdown(inner, bold=True, italic=italic))
                    i = close2 + 2
                    continue

        # Bold (**...**)
        if text.startswith("**", i) and not bold:
            next_ch = text[i + 2] if i + 2 < n else " "
            if not next_ch.isspace():
                close2 = _find_closing_stars(text, i + 2, 2)
                if close2 != -1:
                    flush_text()
                    inner = text[i + 2 : close2]
                    tokens.extend(parse_inline_markdown(inner, bold=True, italic=italic))
                    i = close2 + 2
                    continue

        # Italic (*...*)
        if ch == "*" and not italic and not text.startswith("**", i):
            next_ch = text[i + 1] if i + 1 < n else " "
            prev_ch = text[i - 1] if i > 0 else " "
            # Left-flanking rule: next_ch must not be whitespace; and if prev_ch is alphanumeric
            # and next_ch is punctuation/space, this is a trailing footnote asterisk (e.g. `2*` or `AUST 214Bis*`)
            is_trailing_marker = (not _is_punct_or_space(prev_ch)) and _is_punct_or_space(next_ch)
            if not next_ch.isspace() and not is_trailing_marker:
                close1 = _find_closing_stars(text, i + 1, 1)
                if close1 != -1:
                    flush_text()
                    inner = text[i + 1 : close1]
                    tokens.extend(parse_inline_markdown(inner, bold=bold, italic=True))
                    i = close1 + 1
                    continue

        buf.append(ch)
        i += 1

    flush_text()
    return tokens


# ---------------------------------------------------------------------------
# LaTeX Math -> Styled Unicode Word Runs
# ---------------------------------------------------------------------------

LATEX_MATH_SYMBOLS: Dict[str, str] = {
    r"\times": "×",
    r"\cdot": "·",
    r"\pm": "±",
    r"\ge": "≥",
    r"\geq": "≥",
    r"\le": "≤",
    r"\leq": "≤",
    r"\neq": "≠",
    r"\ne": "≠",
    r"\approx": "≈",
    r"\equiv": "≡",
    r"\infty": "∞",
    r"\in": "∈",
    r"\cup": "∪",
    r"\cap": "∩",
    r"\to": "→",
    r"\rightarrow": "→",
    r"\leftrightarrow": "↔",
    r"\dots": "…",
    r"\ldots": "…",
    r"\cdots": "⋯",
    r"\chi": "χ",
    r"\kappa": "κ",
    r"\phi": "φ",
    r"\varphi": "φ",
    r"\alpha": "α",
    r"\beta": "β",
    r"\gamma": "γ",
    r"\delta": "δ",
    r"\omega": "ω",
    r"\Omega": "Ω",
    r"\sigma": "σ",
    r"\mu": "μ",
    r"\lambda": "λ",
    r"\pi": "π",
    r"\;": " ",
    r"\,": " ",
    r"\:": " ",
    r"\!": "",
    r"\ ": " ",
    r"\{": "{",
    r"\}": "}",
    r"\mid": "|",
}

LATEX_CMD_RE = re.compile(r"\\([A-Za-z]+|[^A-Za-z\s])")


def _extract_braced(s: str, pos: int) -> Tuple[str, int]:
    """Extract balanced `{...}` starting at `pos`."""
    if pos >= len(s) or s[pos] != "{":
        return (s[pos], pos + 1) if pos < len(s) else ("", pos)
    depth = 0
    i = pos
    while i < len(s):
        if s[i] == "{":
            depth += 1
        elif s[i] == "}":
            depth -= 1
            if depth == 0:
                return s[pos + 1 : i], i + 1
        i += 1
    return s[pos + 1 :], len(s)


def latex_math_to_runs(
    expr: str,
    *,
    bold: bool = False,
    italic_vars: bool = True,
    superscript: bool = False,
    subscript: bool = False,
) -> List[InlineToken]:
    """Convert LaTeX math `$...$` / `$$...$$` cleanly into styled Unicode InlineTokens."""
    out: List[InlineToken] = []

    def emit(txt: str, *, it: bool = False, sup: bool = superscript, sub: bool = subscript) -> None:
        if not txt:
            return
        out.append(
            InlineToken(
                kind="text",
                text=txt,
                bold=bold,
                italic=it,
                superscript=sup,
                subscript=sub,
            )
        )

    i = 0
    n = len(expr)
    while i < n:
        ch = expr[i]

        # Grouping braces used for spacing/thousands like {,}
        if ch == "{":
            inner, nxt = _extract_braced(expr, i)
            out.extend(
                latex_math_to_runs(
                    inner,
                    bold=bold,
                    italic_vars=italic_vars,
                    superscript=superscript,
                    subscript=subscript,
                )
            )
            i = nxt
            continue

        # Superscript
        if ch == "^":
            inner, nxt = _extract_braced(expr, i + 1)
            out.extend(
                latex_math_to_runs(
                    inner,
                    bold=bold,
                    italic_vars=False,
                    superscript=True,
                    subscript=False,
                )
            )
            i = nxt
            continue

        # Subscript
        if ch == "_":
            inner, nxt = _extract_braced(expr, i + 1)
            out.extend(
                latex_math_to_runs(
                    inner,
                    bold=bold,
                    italic_vars=False,
                    superscript=False,
                    subscript=True,
                )
            )
            i = nxt
            continue

        # LaTeX command
        if ch == "\\":
            m = LATEX_CMD_RE.match(expr, i)
            if m:
                cmd = m.group(0)
                i = m.end()
                if cmd in (r"\text", r"\mathrm", r"\operatorname"):
                    while i < n and expr[i].isspace():
                        i += 1
                    inner, nxt = _extract_braced(expr, i)
                    emit(inner, it=False)
                    i = nxt
                    continue
                if cmd == r"\frac":
                    while i < n and expr[i].isspace():
                        i += 1
                    num, i = _extract_braced(expr, i)
                    while i < n and expr[i].isspace():
                        i += 1
                    den, i = _extract_braced(expr, i)
                    emit("(", it=False)
                    out.extend(latex_math_to_runs(num, bold=bold, superscript=superscript, subscript=subscript))
                    emit(") / (", it=False)
                    out.extend(latex_math_to_runs(den, bold=bold, superscript=superscript, subscript=subscript))
                    emit(")", it=False)
                    continue
                if cmd in (r"\left", r"\right"):
                    continue
                if cmd in LATEX_MATH_SYMBOLS:
                    sym = LATEX_MATH_SYMBOLS[cmd]
                    is_greek_var = cmd in (r"\chi", r"\kappa", r"\phi", r"\varphi", r"\alpha", r"\beta", r"\omega")
                    emit(sym, it=is_greek_var and italic_vars)
                    continue
                # Fallback: emit command name cleanly without raw backslash
                emit(m.group(1), it=False)
                continue

        # ASCII minus sign -> typographic minus in math
        if ch == "-":
            emit("−", it=False)
            i += 1
            continue

        # Single Latin variable letter -> italic
        if ch.isalpha() and ord(ch) < 128:
            j = i
            while j < n and expr[j].isalpha() and ord(expr[j]) < 128:
                j += 1
            word = expr[i:j]
            # Multi-letter math identifiers like `df`, `OR`, `CI` stay upright if >2 chars or all-caps
            use_it = italic_vars and (len(word) <= 2 and not word.isupper())
            emit(word, it=use_it)
            i = j
            continue

        # Operators / digits / punctuation
        emit(ch, it=False)
        i += 1

    return out


# ---------------------------------------------------------------------------
# Word (.docx) Exporter
# ---------------------------------------------------------------------------


def _set_run_fonts(
    run,
    *,
    latin_font: str = "Times New Roman",
    east_asia_font: str = "SimSun",
    size_pt: Optional[float] = None,
    bold: Optional[bool] = None,
    italic: Optional[bool] = None,
    color_rgb: Optional[Tuple[int, int, int]] = None,
    superscript: bool = False,
    subscript: bool = False,
) -> None:
    if size_pt is not None:
        run.font.size = Pt(size_pt)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color_rgb is not None:
        run.font.color.rgb = RGBColor(*color_rgb)
    if superscript:
        run.font.superscript = True
    if subscript:
        run.font.subscript = True

    run.font.name = latin_font
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), latin_font)
    rFonts.set(qn("w:hAnsi"), latin_font)
    rFonts.set(qn("w:cs"), latin_font)
    rFonts.set(qn("w:eastAsia"), east_asia_font)


def _add_page_number_field(paragraph) -> None:
    """Insert a genuine Word XML `PAGE` field into a footer paragraph."""
    run_begin = paragraph.add_run()
    _set_run_fonts(run_begin, size_pt=9.5, color_rgb=(0x44, 0x44, 0x44))
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    run_begin._r.append(fld_begin)

    run_instr = paragraph.add_run()
    _set_run_fonts(run_instr, size_pt=9.5, color_rgb=(0x44, 0x44, 0x44))
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    run_instr._r.append(instr)

    run_sep = paragraph.add_run()
    _set_run_fonts(run_sep, size_pt=9.5, color_rgb=(0x44, 0x44, 0x44))
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    run_sep._r.append(fld_sep)

    run_end = paragraph.add_run()
    _set_run_fonts(run_end, size_pt=9.5, color_rgb=(0x44, 0x44, 0x44))
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run_end._r.append(fld_end)


def _set_paragraph_bottom_border(paragraph, *, color: str = "888888", sz: str = "4") -> None:
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), sz)
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), color)
    pBdr.append(bottom)
    pPr.append(pBdr)


def _set_paragraph_left_border_and_shading(
    paragraph,
    *,
    border_color: str = "888888",
    sz: str = "12",
    fill: str = "F9F9F9",
) -> None:
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), sz)
    left.set(qn("w:space"), "8")
    left.set(qn("w:color"), border_color)
    pBdr.append(left)
    pPr.append(pBdr)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{fill}"/>')
    pPr.append(shd)


def _set_paragraph_box_shading(paragraph, *, fill: str = "F6F6F6", border_color: str = "CCCCCC") -> None:
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    for side in ("top", "bottom", "left", "right"):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "4")
        el.set(qn("w:color"), border_color)
        pBdr.append(el)
    pPr.append(pBdr)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{fill}"/>')
    pPr.append(shd)


def _is_pure_ascii(s: str) -> bool:
    return all(ord(ch) < 128 for ch in s)


def _append_inline_tokens_to_paragraph(
    paragraph,
    tokens: Sequence[InlineToken],
    *,
    size_pt: float = 10.5,
    east_asia_font: str = "SimSun",
    base_color: Tuple[int, int, int] = (0x11, 0x11, 0x11),
    base_bold: bool = False,
    base_italic: bool = False,
) -> None:
    for tok in tokens:
        if tok.kind == "linebreak":
            r = paragraph.add_run()
            r.add_break()
            continue

        if tok.kind == "math":
            math_runs = latex_math_to_runs(tok.text, bold=base_bold or tok.bold)
            for mr in math_runs:
                r = paragraph.add_run(mr.text)
                _set_run_fonts(
                    r,
                    latin_font="Times New Roman",
                    east_asia_font=east_asia_font,
                    size_pt=size_pt,
                    bold=mr.bold,
                    italic=mr.italic,
                    color_rgb=base_color,
                    superscript=mr.superscript,
                    subscript=mr.subscript,
                )
            continue

        if tok.kind == "code":
            # Use Consolas only for pure ASCII technical identifiers; keep Times New Roman + SimSun
            # for linguistic/IPA/CJK-ExtB tokens so diacritics and CJK Extension B render cleanly.
            latin_f = "Consolas" if _is_pure_ascii(tok.text) else "Times New Roman"
            code_size = max(size_pt - 0.5, 7.0) if latin_f == "Consolas" else size_pt
            r = paragraph.add_run(tok.text)
            _set_run_fonts(
                r,
                latin_font=latin_f,
                east_asia_font=east_asia_font,
                size_pt=code_size,
                bold=base_bold or tok.bold,
                italic=base_italic or tok.italic,
                color_rgb=(0x22, 0x22, 0x22) if latin_f == "Consolas" else base_color,
            )
            continue

        if tok.kind == "url":
            r = paragraph.add_run(tok.text)
            _set_run_fonts(
                r,
                latin_font="Times New Roman",
                east_asia_font=east_asia_font,
                size_pt=size_pt,
                bold=base_bold or tok.bold,
                italic=base_italic or tok.italic,
                color_rgb=(0x11, 0x44, 0x88),
            )
            continue

        r = paragraph.add_run(tok.text)
        _set_run_fonts(
            r,
            latin_font="Times New Roman",
            east_asia_font=east_asia_font,
            size_pt=size_pt,
            bold=base_bold or tok.bold,
            italic=base_italic or tok.italic,
            color_rgb=base_color,
            superscript=tok.superscript,
            subscript=tok.subscript,
        )


def _apply_three_line_table_xml(table, num_cols: int, col_widths_cm: Sequence[float]) -> None:
    """Apply true academic three-line table (三线表) OOXML styling.

    - Top border: 1.5 pt (`sz="12"`)
    - Header bottom border: 0.75 pt (`sz="6"`)
    - Table bottom border: 1.5 pt (`sz="12"`)
    - ZERO vertical borders, ZERO internal horizontal borders
    - Repeating header row (`w:tblHeader`) + `w:cantSplit` on every row
    """
    tblPr = table._tbl.tblPr

    # Table-level borders: top=12, bottom=12, left/right/insideH/insideV=none
    old_borders = tblPr.find(qn("w:tblBorders"))
    if old_borders is not None:
        tblPr.remove(old_borders)
    tbl_borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '  <w:top w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
        '  <w:bottom w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
        '  <w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '  <w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '  <w:insideH w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '  <w:insideV w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        "</w:tblBorders>"
    )
    tblPr.append(tbl_borders)

    # Cell padding (subtle academic spacing)
    old_mar = tblPr.find(qn("w:tblCellMar"))
    if old_mar is not None:
        tblPr.remove(old_mar)
    pad_lr = "45" if num_cols >= 9 else "70"
    tbl_mar = parse_xml(
        f'<w:tblCellMar {nsdecls("w")}>'
        '  <w:top w:w="45" w:type="dxa"/>'
        '  <w:bottom w:w="45" w:type="dxa"/>'
        f'  <w:left w:w="{pad_lr}" w:type="dxa"/>'
        f'  <w:right w:w="{pad_lr}" w:type="dxa"/>'
        "</w:tblCellMar>"
    )
    tblPr.append(tbl_mar)

    # Set table width to 100% of printable text width (15.92 cm = 9026 dxa)
    old_w = tblPr.find(qn("w:tblW"))
    if old_w is not None:
        tblPr.remove(old_w)
    tbl_w = OxmlElement("w:tblW")
    tbl_w.set(qn("w:w"), "9026")
    tbl_w.set(qn("w:type"), "dxa")
    tblPr.append(tbl_w)

    # Auto-fit layout
    old_layout = tblPr.find(qn("w:tblLayout"))
    if old_layout is not None:
        tblPr.remove(old_layout)
    tbl_layout = OxmlElement("w:tblLayout")
    tbl_layout.set(qn("w:type"), "autofit")
    tblPr.append(tbl_layout)

    # Per-row properties and header bottom border (`sz="6"`)
    for row_idx, row in enumerate(table.rows):
        trPr = row._tr.get_or_add_trPr()
        cant_split = OxmlElement("w:cantSplit")
        trPr.append(cant_split)
        if row_idx == 0:
            tbl_header = OxmlElement("w:tblHeader")
            trPr.append(tbl_header)

        for col_idx, cell in enumerate(row.cells):
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            tcPr = cell._tc.get_or_add_tcPr()
            # Explicit column width hint
            width_dxa = int(round(col_widths_cm[col_idx] * 567))
            old_tcw = tcPr.find(qn("w:tcW"))
            if old_tcw is not None:
                tcPr.remove(old_tcw)
            tcw = OxmlElement("w:tcW")
            tcw.set(qn("w:w"), str(width_dxa))
            tcw.set(qn("w:type"), "dxa")
            tcPr.append(tcw)

            if row_idx == 0:
                tc_borders = parse_xml(
                    f'<w:tcBorders {nsdecls("w")}>'
                    '  <w:top w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
                    '  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
                    '  <w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
                    '  <w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
                    "</w:tcBorders>"
                )
                tcPr.append(tc_borders)


def _compute_column_widths(headers: Sequence[str], rows: Sequence[Sequence[str]], total_width: float) -> List[float]:
    """Compute proportional column widths with sensible floor and ceiling."""
    num_cols = len(headers)
    scores: List[float] = []
    for c in range(num_cols):
        lengths = [len(re.sub(r"[`*]", "", headers[c]))]
        for r in rows[:40]:
            if c < len(r):
                lengths.append(len(re.sub(r"[`*]", "", r[c])))
        # Use 80th percentile + capped mean to avoid one giant cell starving other columns
        lengths.sort()
        p80 = lengths[int(0.8 * (len(lengths) - 1))] if lengths else 4
        avg = sum(lengths) / max(len(lengths), 1)
        score = max(min(0.6 * p80 + 0.4 * avg, 42.0), 3.5)
        scores.append(score)
    total_score = sum(scores) or 1.0
    min_w = max(total_width / (num_cols * 2.2), 0.85)
    raw_widths = [max(total_width * (s / total_score), min_w) for s in scores]
    scale = total_width / sum(raw_widths)
    return [w * scale for w in raw_widths]


def export_docx(parsed: ParsedDocument, spec: PaperSpec, output_path: Path) -> None:
    """Render a ParsedDocument to a publication-grade A4 Word (.docx) manuscript."""
    doc = Document()

    # Configure A4 page & 2.54 cm margins
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.54)
    section.right_margin = Cm(2.54)
    section.header_distance = Cm(1.25)
    section.footer_distance = Cm(1.25)
    section.different_first_page_header_footer = True

    # Running header (pages 2+)
    header_p = section.header.paragraphs[0]
    header_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hr_run = header_p.add_run(spec.short_running_title)
    _set_run_fonts(hr_run, size_pt=8.5, color_rgb=(0x55, 0x55, 0x55))
    _set_paragraph_bottom_border(header_p, color="999999", sz="4")

    # Centered PAGE number footer (both first page and subsequent pages)
    for footer in (section.first_page_footer, section.footer):
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _add_page_number_field(fp)

    # Base Normal style
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(0x11, 0x11, 0x11)
    rPr = normal.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")
    rFonts.set(qn("w:cs"), "Times New Roman")
    rFonts.set(qn("w:eastAsia"), "SimSun")

    # Document metadata
    doc.core_properties.title = parsed.title
    doc.core_properties.comments = f"{spec.paper_id} — Journal Submission Manuscript"

    align_map = {
        "left": WD_ALIGN_PARAGRAPH.LEFT,
        "center": WD_ALIGN_PARAGRAPH.CENTER,
        "right": WD_ALIGN_PARAGRAPH.RIGHT,
    }

    blocks = parsed.blocks
    for idx, blk in enumerate(blocks):
        if isinstance(blk, HorizontalRuleBlock):
            # Subtle decorative divider only in front matter (skip redundant HRs between numbered sections)
            if idx < 12:
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(6)
                _set_paragraph_bottom_border(p, color="CCCCCC", sz="4")
            continue

        if isinstance(blk, HeadingBlock):
            p = doc.add_paragraph()
            pf = p.paragraph_format
            pf.keep_with_next = True
            if blk.level == 1:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                pf.space_before = Pt(4)
                pf.space_after = Pt(6)
                pf.line_spacing = 1.25
                tokens = parse_inline_markdown(blk.text)
                _append_inline_tokens_to_paragraph(
                    p, tokens, size_pt=16.0, east_asia_font="SimHei", base_bold=True
                )
            elif blk.level == 2:
                # Center Abstract / 摘要 headings; left-align section headings
                if blk.text in ("摘要", "Abstract", "摘要（Abstract）"):
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    pf.space_before = Pt(10)
                    pf.space_after = Pt(4)
                else:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    pf.space_before = Pt(14)
                    pf.space_after = Pt(5)
                pf.line_spacing = 1.25
                tokens = parse_inline_markdown(blk.text)
                _append_inline_tokens_to_paragraph(
                    p, tokens, size_pt=13.0, east_asia_font="SimHei", base_bold=True
                )
            elif blk.level == 3:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                pf.space_before = Pt(10)
                pf.space_after = Pt(4)
                pf.line_spacing = 1.25
                tokens = parse_inline_markdown(blk.text)
                _append_inline_tokens_to_paragraph(
                    p, tokens, size_pt=11.5, east_asia_font="SimHei", base_bold=True
                )
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                pf.space_before = Pt(8)
                pf.space_after = Pt(3)
                pf.line_spacing = 1.25
                tokens = parse_inline_markdown(blk.text)
                _append_inline_tokens_to_paragraph(
                    p, tokens, size_pt=10.5, east_asia_font="SimSun", base_bold=True
                )
            continue

        if isinstance(blk, ParagraphBlock):
            p = doc.add_paragraph()
            pf = p.paragraph_format
            tokens = parse_inline_markdown(blk.text)

            if blk.role == "subtitle":
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                pf.space_before = Pt(0)
                pf.space_after = Pt(10)
                pf.line_spacing = 1.2
                pf.keep_with_next = True
                _append_inline_tokens_to_paragraph(
                    p, tokens, size_pt=11.5, east_asia_font="SimSun", base_bold=True
                )
            elif blk.role == "front_meta":
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                pf.space_before = Pt(1)
                pf.space_after = Pt(2)
                pf.line_spacing = 1.2
                _append_inline_tokens_to_paragraph(
                    p, tokens, size_pt=9.5, east_asia_font="SimSun", base_color=(0x33, 0x33, 0x33)
                )
            elif blk.role == "keywords":
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                pf.left_indent = Cm(0.5)
                pf.right_indent = Cm(0.5)
                pf.space_before = Pt(3)
                pf.space_after = Pt(8)
                pf.line_spacing = 1.25
                _append_inline_tokens_to_paragraph(p, tokens, size_pt=9.5, east_asia_font="SimSun")
            elif blk.role in ("abstract_body", "english_abstract"):
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                pf.left_indent = Cm(0.5)
                pf.right_indent = Cm(0.5)
                pf.space_before = Pt(2)
                pf.space_after = Pt(4)
                pf.line_spacing = 1.28
                if blk.role == "abstract_body" and not blk.text.startswith("**"):
                    pf.first_line_indent = Pt(19)
                _append_inline_tokens_to_paragraph(p, tokens, size_pt=9.5, east_asia_font="SimSun")
            elif blk.role == "table_caption":
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                # If followed immediately by a table, keep caption attached to table
                next_is_table = idx + 1 < len(blocks) and isinstance(blocks[idx + 1], TableBlock)
                if next_is_table:
                    pf.space_before = Pt(10)
                    pf.space_after = Pt(4)
                    pf.keep_with_next = True
                else:
                    pf.space_before = Pt(4)
                    pf.space_after = Pt(10)
                pf.line_spacing = 1.2
                _append_inline_tokens_to_paragraph(
                    p, tokens, size_pt=9.5, east_asia_font="SimHei", base_bold=next_is_table
                )
            elif blk.role == "table_note":
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                pf.space_before = Pt(2)
                pf.space_after = Pt(8)
                pf.line_spacing = 1.18
                _append_inline_tokens_to_paragraph(
                    p, tokens, size_pt=8.5, east_asia_font="SimSun", base_color=(0x33, 0x33, 0x33)
                )
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                pf.line_spacing = 1.35
                pf.space_before = Pt(0)
                pf.space_after = Pt(4)
                if is_cjk_dominant(blk.text):
                    pf.first_line_indent = Pt(21)  # 2-character Chinese academic indent
                _append_inline_tokens_to_paragraph(p, tokens, size_pt=10.5, east_asia_font="SimSun")
            continue

        if isinstance(blk, DisplayMathBlock):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.2
            runs = latex_math_to_runs(blk.latex)
            _append_inline_tokens_to_paragraph(p, runs, size_pt=10.0, east_asia_font="SimSun")
            continue

        if isinstance(blk, BlockquoteBlock):
            for q_idx, qpara in enumerate(blk.paragraphs):
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                pf = p.paragraph_format
                pf.left_indent = Cm(0.75)
                pf.right_indent = Cm(0.4)
                pf.space_before = Pt(3 if q_idx == 0 else 1)
                pf.space_after = Pt(4 if q_idx == len(blk.paragraphs) - 1 else 2)
                pf.line_spacing = 1.25
                _set_paragraph_left_border_and_shading(p)
                tokens = parse_inline_markdown(qpara)
                _append_inline_tokens_to_paragraph(
                    p, tokens, size_pt=9.5, east_asia_font="KaiTi", base_color=(0x22, 0x22, 0x22)
                )
            continue

        if isinstance(blk, CodeBlock):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            pf = p.paragraph_format
            pf.left_indent = Cm(0.35)
            pf.right_indent = Cm(0.35)
            pf.space_before = Pt(6)
            pf.space_after = Pt(6)
            pf.line_spacing = 1.12
            pf.keep_together = True
            _set_paragraph_box_shading(p)
            for l_idx, cline in enumerate(blk.lines):
                if l_idx > 0:
                    p.add_run().add_break()
                r = p.add_run(cline)
                _set_run_fonts(
                    r,
                    latin_font="Consolas",
                    east_asia_font="SimSun",
                    size_pt=8.0,
                    color_rgb=(0x1F, 0x1F, 0x1F),
                )
            continue

        if isinstance(blk, ListItemBlock):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            pf = p.paragraph_format
            tokens = parse_inline_markdown(blk.text)

            if blk.is_reference:
                # Hanging-indent Reference entry
                pf.left_indent = Cm(0.85)
                pf.first_line_indent = Cm(-0.85)
                pf.space_before = Pt(0)
                pf.space_after = Pt(3)
                pf.line_spacing = 1.22
                marker_run = p.add_run(f"[{blk.marker}] ")
                _set_run_fonts(marker_run, size_pt=9.5, east_asia_font="SimSun")
                _append_inline_tokens_to_paragraph(p, tokens, size_pt=9.5, east_asia_font="SimSun")
            else:
                extra_cm = 0.55 if blk.indent >= 2 else 0.0
                pf.left_indent = Cm(0.85 + extra_cm)
                pf.first_line_indent = Cm(-0.55)
                pf.space_before = Pt(1)
                pf.space_after = Pt(3)
                pf.line_spacing = 1.3
                prefix = f"{blk.marker}. " if blk.ordered else "• "
                mrun = p.add_run(prefix)
                _set_run_fonts(mrun, size_pt=10.5, east_asia_font="SimSun", bold=blk.ordered)
                _append_inline_tokens_to_paragraph(p, tokens, size_pt=10.5, east_asia_font="SimSun")
            continue

        if isinstance(blk, TableBlock):
            num_cols = len(blk.headers)
            col_widths_cm = _compute_column_widths(blk.headers, blk.rows, total_width=15.92)
            cell_font_pt = 8.5 if num_cols <= 5 else (8.0 if num_cols <= 8 else 7.2)

            table = doc.add_table(rows=1 + len(blk.rows), cols=num_cols)
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            table.autofit = True

            # Header row
            hdr_cells = table.rows[0].cells
            for c_idx, htext in enumerate(blk.headers):
                p = hdr_cells[c_idx].paragraphs[0]
                p.alignment = align_map.get(blk.alignments[c_idx], WD_ALIGN_PARAGRAPH.LEFT)
                p.paragraph_format.space_before = Pt(1)
                p.paragraph_format.space_after = Pt(1)
                p.paragraph_format.line_spacing = 1.12
                tokens = parse_inline_markdown(htext)
                _append_inline_tokens_to_paragraph(
                    p, tokens, size_pt=cell_font_pt, east_asia_font="SimHei", base_bold=True
                )

            # Data rows
            for r_idx, rdata in enumerate(blk.rows):
                rcells = table.rows[r_idx + 1].cells
                for c_idx, ctext in enumerate(rdata):
                    p = rcells[c_idx].paragraphs[0]
                    p.alignment = align_map.get(blk.alignments[c_idx], WD_ALIGN_PARAGRAPH.LEFT)
                    p.paragraph_format.space_before = Pt(1)
                    p.paragraph_format.space_after = Pt(1)
                    p.paragraph_format.line_spacing = 1.12
                    tokens = parse_inline_markdown(ctext)
                    _append_inline_tokens_to_paragraph(
                        p, tokens, size_pt=cell_font_pt, east_asia_font="SimSun"
                    )

            _apply_three_line_table_xml(table, num_cols, col_widths_cm)

            # Add slight breathing room after table if next block is not a caption/note
            nxt_blk = blocks[idx + 1] if idx + 1 < len(blocks) else None
            if not (isinstance(nxt_blk, ParagraphBlock) and nxt_blk.role in ("table_caption", "table_note")):
                spacer = doc.add_paragraph()
                spacer.paragraph_format.space_before = Pt(0)
                spacer.paragraph_format.space_after = Pt(4)
                spacer.paragraph_format.line_spacing = 1.0
            continue

    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(output_path))


# ---------------------------------------------------------------------------
# XeLaTeX (.tex) Exporter
# ---------------------------------------------------------------------------

LATEX_SPECIAL_MAP = {
    "\\": r"\textbackslash{}",
    "{": r"\{",
    "}": r"\}",
    "$": r"\$",
    "&": r"\&",
    "%": r"\%",
    "#": r"\#",
    "_": r"\_",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
    "<": r"\textless{}",
    ">": r"\textgreater{}",
}


def escape_latex_text(text: str) -> str:
    """Escape LaTeX special characters outside math mode while preserving Unicode."""
    out: List[str] = []
    for ch in text:
        if ch in LATEX_SPECIAL_MAP:
            out.append(LATEX_SPECIAL_MAP[ch])
        else:
            out.append(ch)
    return "".join(out)


def render_inline_latex(text: str, *, in_table_cell: bool = False) -> str:
    """Render inline Markdown AST to clean XeLaTeX with preserved `$...$` math."""
    tokens = parse_inline_markdown(text)
    parts: List[str] = []
    for tok in tokens:
        if tok.kind == "linebreak":
            parts.append(r"\newline " if in_table_cell else r"\\ ")
            continue
        if tok.kind == "sig_stars":
            n_stars = len(tok.text)
            parts.append("$^{" + (r"\ast" * n_stars) + "}$")
            continue
        if tok.kind == "math":
            parts.append(f"${tok.text}$")
            continue
        if tok.kind == "url":
            parts.append(f"\\url{{{tok.text}}}")
            continue
        if tok.kind == "code":
            escaped = escape_latex_text(tok.text)
            frag = f"\\texttt{{{escaped}}}"
            if tok.bold:
                frag = f"\\textbf{{{frag}}}"
            if tok.italic:
                frag = f"\\textit{{{frag}}}"
            parts.append(frag)
            continue

        escaped = escape_latex_text(tok.text)
        frag = escaped
        if tok.bold and tok.italic:
            frag = f"\\textbf{{\\textit{{{frag}}}}}"
        elif tok.bold:
            frag = f"\\textbf{{{frag}}}"
        elif tok.italic:
            frag = f"\\textit{{{frag}}}"
        parts.append(frag)
    return "".join(parts)


def _format_longtable_colspec(
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
    alignments: Sequence[str],
) -> str:
    """Generate wrapped `p{...}` column specs fitting cleanly within A4 text width."""
    num_cols = len(headers)
    # Usable width on A4 with 2.54cm margins = 15.92 cm; leave room for 2*num_cols*tabcolsep
    tabcolsep_cm = 0.11 if num_cols >= 8 else 0.18
    usable_cm = max(15.92 - 2.0 * num_cols * tabcolsep_cm, 9.0)
    widths = _compute_column_widths(headers, rows, total_width=usable_cm)
    specs: List[str] = []
    for w, al in zip(widths, alignments):
        if al == "right":
            specs.append(f">{{\\RaggedLeft\\arraybackslash}}p{{{w:.2f}cm}}")
        elif al == "center":
            specs.append(f">{{\\Centering\\arraybackslash}}p{{{w:.2f}cm}}")
        else:
            specs.append(f">{{\\RaggedRight\\arraybackslash}}p{{{w:.2f}cm}}")
    return "".join(specs)


def export_xelatex(parsed: ParsedDocument, spec: PaperSpec, output_path: Path) -> None:
    """Render a ParsedDocument to a compile-ready XeLaTeX `.tex` manuscript."""
    out: List[str] = []
    out.append(r"% !TEX program = xelatex")
    out.append(f"% {spec.paper_id}: Compile-ready XeLaTeX submission manuscript")
    out.append(
        f"% Build command: xelatex {spec.paper_id}.tex && bibtex {spec.paper_id} "
        f"&& xelatex {spec.paper_id}.tex && xelatex {spec.paper_id}.tex"
    )
    out.append(r"% Recommended fonts on TeX Live / Overleaf for full CJK + IPA + CJK Ext-B coverage:")
    out.append(r"%   Latin/IPA: Times New Roman / Charis SIL / Brill / Linux Libertine O")
    out.append(r"%   CJK + Ext-B: SimSun / Songti SC / Noto Serif CJK SC (+ BabelStone Han / SimSun-ExtB)")
    out.append(r"\documentclass[11pt,a4paper]{ctexart}")
    out.append(r"\usepackage[a4paper,margin=2.54cm]{geometry}")
    out.append(r"\usepackage{fontspec}")
    out.append(r"\usepackage{xeCJK}")
    out.append(r"\usepackage{amsmath,amssymb}")
    out.append(r"\usepackage{booktabs}")
    out.append(r"\usepackage{longtable}")
    out.append(r"\usepackage{array}")
    out.append(r"\usepackage{ragged2e}")
    out.append(r"\usepackage{fancyhdr}")
    out.append(r"\usepackage{setspace}")
    out.append(r"\usepackage{xcolor}")
    out.append(r"\usepackage[round,authoryear]{natbib}")
    out.append(r"\usepackage[hidelinks,unicode]{hyperref}")
    out.append("")
    out.append(r"% Uncomment below to pin explicit system/Overleaf fonts with CJK Ext-B & IPA fallback:")
    out.append(r"% \setmainfont{Times New Roman}")
    out.append(r"% \setCJKmainfont{SimSun}[AutoFakeBold=2.5]")
    out.append(r"% \setCJKfallbackfamilyfont{\CJKrmdefault}{SimSun-ExtB}")
    out.append(r"\onehalfspacing")
    out.append(r"\pagestyle{fancy}")
    out.append(r"\fancyhf{}")
    out.append(f"\\fancyhead[R]{{\\footnotesize\\color{{gray}} {escape_latex_text(spec.short_running_title)}}}")
    out.append(r"\fancyfoot[C]{\small\thepage}")
    out.append(r"\renewcommand{\headrulewidth}{0.4pt}")
    out.append("")
    out.append(f"\\title{{\\textbf{{{render_inline_latex(parsed.title)}}}" + (
        f"\\\\[0.5em]\\large\\textit{{{render_inline_latex(parsed.subtitle)}}}" if parsed.subtitle else ""
    ) + "}")
    out.append(r"\author{[Anonymized Author / Submission Manuscript]}")
    out.append(r"\date{}")
    out.append("")
    out.append(r"\begin{document}")
    out.append(r"\maketitle")
    out.append(r"\thispagestyle{plain}")
    out.append("")

    # Track open list stack so nested lists close cleanly
    list_stack: List[Tuple[str, int]] = []  # (env_name: "itemize"|"enumerate", indent)

    def close_lists_to(target_depth: int = 0) -> None:
        while len(list_stack) > target_depth:
            env, _ = list_stack.pop()
            out.append(f"\\end{{{env}}}")
            out.append("")

    in_references = False
    for idx, blk in enumerate(parsed.blocks):
        # Skip H1 title and immediate subtitle already placed in \maketitle
        if isinstance(blk, HeadingBlock) and blk.level == 1:
            continue
        if isinstance(blk, ParagraphBlock) and blk.role == "subtitle":
            continue

        # Detect References heading -> switch to BibTeX bibliography
        if isinstance(blk, HeadingBlock) and blk.level == 2 and REF_HEADING_RE.match(blk.text):
            close_lists_to(0)
            in_references = True
            out.append(f"% References managed via {spec.paper_id}.bib (BibTeX)")
            out.append(r"\nocite{*}")
            out.append(r"\bibliographystyle{plainnat}")
            out.append(f"\\bibliography{{{spec.paper_id}}}")
            out.append("")
            continue

        if in_references:
            # All reference subheadings and items are exported into PAPER_XX.bib
            continue

        if isinstance(blk, ListItemBlock):
            env = "enumerate" if blk.ordered else "itemize"
            # Close deeper lists
            while list_stack and list_stack[-1][1] > blk.indent:
                popped_env, _ = list_stack.pop()
                out.append(f"\\end{{{popped_env}}}")
            # Switch list type at same indent if needed
            if list_stack and list_stack[-1][1] == blk.indent and list_stack[-1][0] != env:
                popped_env, _ = list_stack.pop()
                out.append(f"\\end{{{popped_env}}}")
            if not list_stack or list_stack[-1][1] < blk.indent:
                out.append(f"\\begin{{{env}}}")
                list_stack.append((env, blk.indent))
            out.append(f"  \\item {render_inline_latex(blk.text)}")
            continue

        close_lists_to(0)

        if isinstance(blk, HorizontalRuleBlock):
            if idx < 12:
                out.append(r"\noindent\rule{\textwidth}{0.4pt}")
                out.append("")
            continue

        if isinstance(blk, HeadingBlock):
            cmd = {2: "section*", 3: "subsection*", 4: "subsubsection*"}.get(blk.level, "paragraph*")
            out.append(f"\\{cmd}{{{render_inline_latex(blk.text)}}}")
            out.append("")
            continue

        if isinstance(blk, ParagraphBlock):
            rendered = render_inline_latex(blk.text)
            if blk.role == "table_caption":
                out.append(f"\\begin{{center}}\\small\\textbf{{{rendered}}}\\end{{center}}")
                out.append("")
            elif blk.role == "table_note":
                out.append(f"{{\\footnotesize\\noindent {rendered}\\par}}")
                out.append("")
            elif blk.role == "keywords":
                out.append(f"\\noindent {rendered}")
                out.append("")
            elif blk.role == "front_meta":
                out.append(f"\\noindent {{\\small {rendered}}}\\\\")
            else:
                out.append(rendered)
                out.append("")
            continue

        if isinstance(blk, DisplayMathBlock):
            out.append(r"\[")
            out.append(blk.latex)
            out.append(r"\]")
            out.append("")
            continue

        if isinstance(blk, BlockquoteBlock):
            out.append(r"\begin{quote}")
            for q_idx, qpara in enumerate(blk.paragraphs):
                if q_idx > 0:
                    out.append("")
                out.append(render_inline_latex(qpara))
            out.append(r"\end{quote}")
            out.append("")
            continue

        if isinstance(blk, CodeBlock):
            out.append(r"{\footnotesize")
            out.append(r"\begin{verbatim}")
            for cline in blk.lines:
                out.append(cline)
            out.append(r"\end{verbatim}")
            out.append(r"}")
            out.append("")
            continue

        if isinstance(blk, TableBlock):
            num_cols = len(blk.headers)
            colspec = _format_longtable_colspec(blk.headers, blk.rows, blk.alignments)
            font_cmd = r"\scriptsize" if num_cols >= 9 else (r"\footnotesize" if num_cols >= 6 else r"\small")
            sep_pt = "3pt" if num_cols >= 8 else "5pt"
            hdr_line = " & ".join(
                f"\\textbf{{{render_inline_latex(h, in_table_cell=True)}}}" for h in blk.headers
            )

            out.append("{")
            out.append(font_cmd)
            out.append(f"\\setlength{{\\tabcolsep}}{{{sep_pt}}}")
            out.append(f"\\begin{{longtable}}{{{colspec}}}")
            out.append(r"\toprule")
            out.append(f"{hdr_line} \\\\")
            out.append(r"\midrule")
            out.append(r"\endfirsthead")
            out.append(r"\toprule")
            out.append(f"{hdr_line} \\\\")
            out.append(r"\midrule")
            out.append(r"\endhead")
            out.append(r"\midrule")
            out.append(
                f"\\multicolumn{{{num_cols}}}{{r}}{{\\footnotesize\\itshape (Continued on next page)}} \\\\"
            )
            out.append(r"\endfoot")
            out.append(r"\bottomrule")
            out.append(r"\endlastfoot")
            for row in blk.rows:
                row_line = " & ".join(render_inline_latex(cell, in_table_cell=True) for cell in row)
                out.append(f"{row_line} \\\\")
            out.append(r"\end{longtable}")
            out.append("}")
            out.append("")
            continue

    close_lists_to(0)
    out.append(r"\end{document}")
    out.append("")

    content = "\n".join(out)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)


# ---------------------------------------------------------------------------
# BibTeX (.bib) Exporter
# ---------------------------------------------------------------------------

CJK_SURNAME_ROMAN: Dict[str, str] = {
    "陳": "chen",
    "陈": "chen",
    "高田": "takata",
    "洪": "ang",
    "吳": "wu",
    "吴": "wu",
    "李": "lee",
    "鄭": "cheng",
    "郑": "cheng",
    "楊": "yang",
    "杨": "yang",
    "黃": "huang",
    "黄": "huang",
    "謝": "xie",
    "谢": "xie",
    "馬": "ma",
    "马": "ma",
    "連": "lien",
    "连": "lien",
    "劉": "liu",
    "刘": "liu",
    "石崎": "ishizaki",
    "周": "zhou",
    "丁": "ting",
    "肖": "xiao",
    "甘": "campbell",
    "杜": "douglas",
    "麥": "medhurst",
    "麦": "medhurst",
    "臺": "dyer",
    "台": "dyer",
    "千葉": "chiba",
    "大岩本": "oiwamoto",
    "金": "trigault",
}

DOI_RE = re.compile(r"(?:DOI:\s*`?|https?://doi\.org/)(10\.\d{4,9}/[^\s`,;)]+)", re.I)
ISBN_RE = re.compile(r"ISBN\s*`?([0-9X\-]{10,17})`?", re.I)
YEAR_RE = re.compile(r"\b(1[5-9]\d{2}|20[0-2]\d)\b")
PAGES_RE = re.compile(r"(?:pp\.?\s*|页\s*|頁\s*|:\s*)(\[?\d+\]?[–\-—]\[?\d+\]?|[ivxlcdm]+[–\-—][ivxlcdm]+)", re.I)


def _strip_md(text: str) -> str:
    """Remove Markdown formatting tokens cleanly for plain BibTeX fields."""
    toks = parse_inline_markdown(text)
    return "".join(t.text if t.kind != "linebreak" else " " for t in toks).strip()


def _escape_bib(text: str, *, is_raw_id: bool = False) -> str:
    """Escape text safely for BibTeX values while guaranteeing balanced braces."""
    # Remove any unbalanced raw braces first by replacing literal { }
    s = text.replace("{", "(").replace("}", ")")
    if is_raw_id:
        return s.strip()
    s = s.replace("\\", r"\textbackslash ")
    s = s.replace("&", r"\&")
    s = s.replace("%", r"\%")
    s = s.replace("#", r"\#")
    s = s.replace("_", r"\_")
    return s.strip()


def _strip_accents(s: str) -> str:
    return "".join(ch for ch in unicodedata.normalize("NFKD", s) if not unicodedata.combining(ch))


def _make_citekey(author: str, year: str, title: str, used: Dict[str, int]) -> str:
    """Create a deterministic, unique ASCII BibTeX citekey."""
    base = ""
    # Prefer leading ASCII surname/word in accent-stripped author
    a_clean = re.sub(r"[\[\]\(\)（）\*`]", " ", author).strip()
    a_ascii = _strip_accents(a_clean)
    m_ascii = re.match(r"^([A-Za-z][A-Za-z'\- ]{1,25}?)(?:,|&|and|\.|\(|$|\s+[\u4e00-\u9fff])", a_ascii)
    if m_ascii:
        raw_token = m_ascii.group(1).strip()
        ascii_only = re.sub(r"[^a-zA-Z]", "", raw_token).lower()
        if len(ascii_only) >= 2:
            base = ascii_only[:18]

    if not base:
        # Check CJK surname mapping
        for cjk_prefix, rom in CJK_SURNAME_ROMAN.items():
            if a_clean.startswith(cjk_prefix):
                base = rom
                break

    if not base:
        # Fallback: extract first ASCII word from accent-stripped author or title
        words = re.findall(r"[A-Za-z]{3,}", _strip_accents(f"{author} {title}"))
        base = words[0].lower()[:16] if words else "ref"

    yr = year if re.match(r"^\d{4}$", year) else "nd"
    candidate = f"{base}{yr}"
    if candidate not in used:
        used[candidate] = 1
        return candidate
    count = used[candidate]
    used[candidate] = count + 1
    suffix = chr(ord("a") + ((count - 1) % 26))
    if count > 26:
        suffix = f"_{count}"
    return f"{candidate}{suffix}"


def _parse_single_reference(
    raw_ref: str,
    category: str,
    used_keys: Dict[str, int],
) -> Dict[str, str]:
    """Parse one numbered reference line into a structured BibTeX entry dict."""
    plain = _strip_md(raw_ref)

    # Extract DOI, ISBN, URL
    doi_m = DOI_RE.search(raw_ref)
    doi = doi_m.group(1).rstrip(".,;)`") if doi_m else ""
    isbn_m = ISBN_RE.search(raw_ref)
    isbn = isbn_m.group(1).strip() if isbn_m else ""
    url_m = URL_RE.search(plain)
    url = url_m.group(0).rstrip(".,;)") if url_m and not doi else ""

    # Extract year
    ym = YEAR_RE.search(plain)
    year = ym.group(1) if ym else "n.d."

    # Extract author (usually wrapped in **...** at start of entry)
    author = ""
    rest = raw_ref
    bold_m = re.match(r"^\*\*(.+?)\*\*\s*(.*)$", raw_ref)
    if bold_m:
        author_raw = _strip_md(bold_m.group(1)).rstrip(":：,")
        if author_raw.endswith(".") and not re.search(r"\b(?:O\.P|S\.J|O\.F\.M|Jr|Sr|ed|eds)\.$", author_raw):
            author_raw = author_raw[:-1]
        # If year is embedded inside bold author like `高田時雄（2009）` or `Bayer, T. S. (1730)`
        yr_in_auth = re.search(r"[（(](?:[^）)]*?(1[5-9]\d{2}|20[0-2]\d)[^）)]*)[）)]$", author_raw)
        if yr_in_auth:
            year = yr_in_auth.group(1)
            author_raw = author_raw[: yr_in_auth.start()].strip().rstrip(".,，、")
        author = author_raw
        rest = bold_m.group(2).strip()
        # Strip leading year block `(1966).` / `（2009）.` / `2018.` / `：`
        rest = re.sub(r"^[（(][^）)]{2,30}[）)]\s*[.。：:]*\s*", "", rest)
        rest = re.sub(r"^(?:c\.\s*)?(?:1[5-9]\d{2}|20[0-2]\d)(?:[–\-/](?:1[5-9]\d{2}|20[0-2]\d))?\.?\s*", "", rest)
        rest = rest.lstrip("：:.").strip()
    else:
        # Archival entry without bold author (e.g. PAPER_05 Section III)
        parts = re.split(r"[，,]", plain, maxsplit=1)
        author = parts[0].strip() if len(parts) > 1 and len(parts[0]) < 45 else "Archival Source"
        rest = plain

    # Detect archival/primary category
    is_primary_cat = any(
        kw in category
        for kw in ("原始", "档案", "檔案", "善本", "原典", "Primary", "Archival")
    )
    is_manuscript = any(
        kw in plain
        for kw in (
            "Manuscript",
            "shelfmark",
            "BNE ",
            "ÖNB ",
            "BnF ",
            "HAB ",
            "AUST ",
            "Ang. lat.",
            "Acad. 229",
            "Ms. sin.",
            "Ms. 1027",
            "Add. 25317",
            "Add. MS",
            "Cod. Guelf.",
            "Chinois 9276",
            "Fondo Antico",
            "Libros ",
            "Tomo 211",
            "MSS/6040",
            "R/33396",
        )
    )

    # Extract title
    title = ""
    journal = ""
    booktitle = ""
    entry_type = "book"

    q_title = re.search(r'"([^"]+)"|〈([^〉]+)〉|“([^”]+)”', rest)
    if q_title:
        title = _strip_md(q_title.group(1) or q_title.group(2) or q_title.group(3)).rstrip(".")
        after_title = rest[q_title.end() :].strip().lstrip(".,，。 ")
        is_incoll = bool(
            re.search(
                r"\bIn\s+|收入|收於|载|載|Proceedings|Conference|研讨会|研討會|Festschrift|Handbook|Companion",
                after_title,
                re.I,
            )
        )
        # Extract italicized or 《...》 container
        cont_m = re.search(r"\*([^*]+)\*|《([^》]+)》", after_title)
        container = _strip_md(cont_m.group(1) or cont_m.group(2)) if cont_m else ""
        if is_incoll:
            entry_type = "incollection"
            booktitle = container or _strip_md(after_title[:120])
        else:
            entry_type = "article"
            journal = container or _strip_md(after_title[:100])
    else:
        it_title = re.search(r"\*([^*]+)\*|《([^》]+)》", rest)
        if it_title:
            title = _strip_md(it_title.group(1) or it_title.group(2))
        else:
            title = _strip_md(rest).split(".")[0][:140]
        if is_primary_cat or is_manuscript or "TEI Consortium" in plain or "Citation File Format" in plain:
            entry_type = "misc"
        else:
            entry_type = "book"

    if not title:
        title = plain[:120]
    if not author:
        author = "Anonymous"

    pages_m = PAGES_RE.search(plain)
    pages = pages_m.group(1) if pages_m else ""

    citekey = _make_citekey(author, year, title, used_keys)
    entry: Dict[str, str] = {
        "_type": entry_type,
        "_key": citekey,
        "author": _escape_bib(author),
        "year": _escape_bib(year),
        "title": "{" + _escape_bib(title) + "}",
    }
    if journal:
        entry["journal"] = _escape_bib(journal)
    if booktitle:
        entry["booktitle"] = _escape_bib(booktitle)
    if pages:
        entry["pages"] = _escape_bib(pages.replace("–", "--").replace("—", "--"))
    if doi:
        entry["doi"] = _escape_bib(doi, is_raw_id=True)
    if isbn:
        entry["isbn"] = _escape_bib(isbn, is_raw_id=True)
    if url:
        entry["url"] = _escape_bib(url, is_raw_id=True)
    if entry_type == "misc":
        entry["howpublished"] = _escape_bib(category)
    entry["note"] = _escape_bib(plain)
    return entry


def export_bibtex(parsed: ParsedDocument, spec: PaperSpec, output_path: Path) -> int:
    """Export all verified references from a ParsedDocument to a valid `.bib` file."""
    used_keys: Dict[str, int] = {}
    entries: List[Dict[str, str]] = []
    for cat, raw_ref in parsed.reference_items:
        entries.append(_parse_single_reference(raw_ref, cat, used_keys))

    lines: List[str] = [
        f"% BibTeX bibliography for {spec.paper_id}",
        f"% Source: docs/papers/{spec.source_filename}",
        f"% Total entries: {len(entries)}",
        "",
    ]
    field_order = (
        "author",
        "year",
        "title",
        "journal",
        "booktitle",
        "pages",
        "doi",
        "isbn",
        "url",
        "howpublished",
        "note",
    )
    for ent in entries:
        lines.append(f"@{ent['_type']}{{{ent['_key']},")
        present = [(k, ent[k]) for k in field_order if k in ent and ent[k]]
        for idx, (k, val) in enumerate(present):
            comma = "," if idx < len(present) - 1 else ""
            lines.append(f"  {k} = {{{val}}}{comma}")
        lines.append("}")
        lines.append("")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    return len(entries)


# ---------------------------------------------------------------------------
# Submission Package Orchestrator & README Generator
# ---------------------------------------------------------------------------


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


@dataclass
class ExportRecord:
    spec: PaperSpec
    docx_path: Path
    tex_path: Path
    bib_path: Path
    table_count: int
    bib_count: int
    docx_bytes: int
    docx_sha256: str
    tex_bytes: int
    tex_sha256: str
    bib_bytes: int
    bib_sha256: str


def write_submission_readme(records: Sequence[ExportRecord], output_dir: Path) -> Path:
    """Write `docs/papers/submission_packages/README.md` with full inventory & build guide."""
    lines: List[str] = [
        "# Journal Submission Packages (`PAPER_01`–`PAPER_05`)",
        "",
        "This directory contains publication-grade Word (`.docx`) and compile-ready XeLaTeX + BibTeX (`.tex` + `.bib`) submission packages deterministically exported from `docs/papers/PAPER_01..05*.md` via `literature/tools/export_papers_submission.py`.",
        "",
        "## 1. Manuscript-to-Journal Mapping",
        "",
        "| Paper ID | Source Manuscript | Language Variant | Tables | BibTeX Refs | Recommended Target Journals |",
        "| --- | --- | --- | ---: | ---: | --- |",
    ]
    for rec in records:
        lines.append(
            f"| **{rec.spec.paper_id}** | `{rec.spec.source_filename}` | {rec.spec.language_variant} | "
            f"{rec.table_count} | {rec.bib_count} | {rec.spec.target_journals} |"
        )

    lines.extend(
        [
            "",
            "## 2. Word (`.docx`) Viewing & Typography Notes",
            "",
            "- **Page Geometry**: A4 (`210 mm × 297 mm`), standard `2.54 cm` margins on all four sides.",
            "- **Typography**: `SimSun` (宋体) / `SimHei` (黑体) / `KaiTi` (楷体) for East Asian text paired with `Times New Roman` for Latin/IPA text (`10.5 pt` body, `1.35×` line spacing, 2-character Chinese first-line indent, hanging-indent Reference entries).",
            "- **Headers & Footers**: First page suppresses running header; pages 2+ display the shortened manuscript title with a subtle rule; all pages include a centered XML `PAGE` number field.",
            "- **Academic Three-Line Tables (三线表)**: Every table uses OOXML `1.5 pt` (`sz=\"12\"`) top and bottom borders, `0.75 pt` (`sz=\"6\"`) header bottom border, zero vertical borders, zero internal horizontal borders, `w:tblHeader` repeating headers, and `w:cantSplit` row protection.",
            "- **Unicode & CJK Ext-B**: All IPA symbols, combining tone diacritics, and CJK Extension B characters (e.g., `𠿢`, `𦛨`, `𠽋`, `𧱟`, `𠰹`) are preserved losslessly in UTF-8. For optimal Ext-B glyph rendering on Windows/macOS, ensure `SimSun-ExtB` or `BabelStone Han` is installed.",
            "",
            "## 3. XeLaTeX + BibTeX Compilation Instructions",
            "",
            "All five `.tex` files use `\\documentclass[11pt,a4paper]{ctexart}` with `xeCJK`, `fontspec`, `booktabs`, `longtable`, `array`, `geometry`, `amsmath`, `amssymb`, `natbib`, and `hyperref`. They compile cleanly on **TeX Live 2022+** or **Overleaf** (set Compiler to **XeLaTeX**).",
            "",
            "```bash",
            "# Compile any paper (example: PAPER_01)",
            "cd docs/papers/submission_packages",
            "xelatex PAPER_01.tex",
            "bibtex PAPER_01",
            "xelatex PAPER_01.tex",
            "xelatex PAPER_01.tex",
            "```",
            "",
            "> **Font fallback tip**: To enable explicit CJK Extension B fallback (`SimSun-ExtB` / `BabelStone Han`) or custom IPA serif fonts (`Charis SIL` / `Brill`), uncomment the three font lines in the preamble of `PAPER_XX.tex`.",
            "",
            "## 4. Exact File Inventory & SHA-256 Checksums (15 Exported Artifacts)",
            "",
            "| File | Format | Bytes | SHA-256 |",
            "| --- | :---: | ---: | --- |",
        ]
    )

    total_bytes = 0
    for rec in records:
        for path, fmt, size, digest in (
            (rec.docx_path, "DOCX", rec.docx_bytes, rec.docx_sha256),
            (rec.tex_path, "XeLaTeX", rec.tex_bytes, rec.tex_sha256),
            (rec.bib_path, "BibTeX", rec.bib_bytes, rec.bib_sha256),
        ):
            total_bytes += size
            lines.append(f"| `{path.name}` | {fmt} | {size:,} | `{digest}` |")

    lines.extend(
        [
            "",
            f"- **Total exported files**: `15` (`5 .docx + 5 .tex + 5 .bib`), combined `{total_bytes:,}` bytes.",
            "- **Encoding invariant**: Every `.tex`, `.bib`, and `.md` file is UTF-8 without BOM and LF-only (`cr=0`).",
            "- **Privacy & copyright invariant**: Zero personal emails, zero local filesystem paths, zero copyright images, and zero restricted third-party teacher-text leaks.",
            "",
        ]
    )

    readme_path = output_dir / "README.md"
    with readme_path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    return readme_path


def export_all_papers(
    papers_dir: Path = DEFAULT_PAPERS_DIR,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
) -> List[ExportRecord]:
    """Export all 5 manuscripts to `.docx`, `.tex`, `.bib`, plus `README.md`."""
    output_dir.mkdir(parents=True, exist_ok=True)
    records: List[ExportRecord] = []

    for spec in PAPER_SPECS:
        src_path = papers_dir / spec.source_filename
        if not src_path.is_file():
            raise FileNotFoundError(f"Missing source manuscript: {src_path}")

        md_text = src_path.read_text(encoding="utf-8")
        parsed = parse_markdown_document(md_text)

        docx_path = output_dir / f"{spec.paper_id}.docx"
        tex_path = output_dir / f"{spec.paper_id}.tex"
        bib_path = output_dir / f"{spec.paper_id}.bib"

        export_docx(parsed, spec, docx_path)
        export_xelatex(parsed, spec, tex_path)
        bib_count = export_bibtex(parsed, spec, bib_path)

        records.append(
            ExportRecord(
                spec=spec,
                docx_path=docx_path,
                tex_path=tex_path,
                bib_path=bib_path,
                table_count=parsed.table_count,
                bib_count=bib_count,
                docx_bytes=docx_path.stat().st_size,
                docx_sha256=sha256_file(docx_path),
                tex_bytes=tex_path.stat().st_size,
                tex_sha256=sha256_file(tex_path),
                bib_bytes=bib_path.stat().st_size,
                bib_sha256=sha256_file(bib_path),
            )
        )

    write_submission_readme(records, output_dir)
    return records


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Export docs/papers/PAPER_01..05*.md to Word (.docx) + XeLaTeX (.tex/.bib)."
    )
    parser.add_argument("--papers-dir", type=Path, default=DEFAULT_PAPERS_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args(argv)

    records = export_all_papers(papers_dir=args.papers_dir, output_dir=args.output_dir)
    for rec in records:
        print(
            f"{rec.spec.paper_id}: tables={rec.table_count} refs={rec.bib_count} "
            f"docx={rec.docx_bytes}B tex={rec.tex_bytes}B bib={rec.bib_bytes}B"
        )
    print(f"Exported {len(records) * 3} submission artifacts + README.md -> {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
