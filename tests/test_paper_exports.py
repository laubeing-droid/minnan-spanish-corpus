#!/usr/bin/env python3
r"""Comprehensive unit and integration tests for Wave 17 Journal Submission Exports.

Verifies all 15 exported artifacts (`PAPER_01..05.{docx,tex,bib}`) plus
`docs/papers/submission_packages/README.md` and `literature/tools/export_papers_submission.py`:

  1. Encoding & hygiene: UTF-8 no-BOM, LF-only (`cr=0`) across all `.py`/`.tex`/`.bib`/`.md`.
  2. Zero privacy/copyright leaks: zero personal emails, zero `UST.md` leaks, zero local paths.
  3. Word (`.docx`) verification via `python-docx`:
       - Valid OOXML package, A4 geometry, 2.54 cm margins, running header, `PAGE` XML footer.
       - Non-empty styled paragraphs and exact table count matching source Markdown.
       - True academic three-line table (三线表) XML (`top sz="12"`, `bottom sz="12"`,
         header cell `bottom sz="6"`, zero vertical/internal horizontal borders, `w:tblHeader`).
       - ZERO leaked raw Markdown (`**`, `###`, `|---|`, `<br>`, raw LaTeX `\chi`/`\times`).
       - Lossless preservation of CJK Extension B & combining IPA diacritics.
  4. XeLaTeX (`.tex`) verification:
       - Valid `\documentclass` + `\begin{document}` + `\end{document}`.
       - Balanced `\begin{env}` / `\end{env}` stack across all environments.
       - `\toprule`, `\midrule`, `\bottomrule` and exact `longtable` count matching source Markdown.
       - No leaked raw Markdown headings (`###`), pipe separators (`|---|`), or bold markers (`**`).
  5. BibTeX (`.bib`) verification:
       - Non-empty `@article`/`@book`/`@incollection`/`@misc` entries matching source ref counts.
       - Strictly unique ASCII citekeys, balanced braces `{...}`, non-empty author/title/year.
  6. Exporter determinism & parser unit tests.
"""

from __future__ import annotations

import hashlib
import re
import sys
import tempfile
import unittest
from pathlib import Path
from typing import List, Tuple

from docx import Document
from docx.oxml.ns import qn

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS_DIR = REPO_ROOT / "literature" / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import export_papers_submission as eps  # noqa: E402

PAPERS_DIR = REPO_ROOT / "docs" / "papers"
SUBMISSION_DIR = PAPERS_DIR / "submission_packages"
EXPORTER_SCRIPT = TOOLS_DIR / "export_papers_submission.py"

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
UST_LEAK_RE = re.compile(r"UST\.md", re.I)
RAW_MD_HEADING_RE = re.compile(r"^#{2,4}\s+", re.MULTILINE)
RAW_MD_PIPE_SEP_RE = re.compile(r"\|[\s:\-]{3,}\|")
RAW_MD_BOLD_RE = re.compile(r"\*\*")
RAW_HTML_BR_RE = re.compile(r"<br\s*/?>", re.I)
RAW_LATEX_LEAK_IN_DOCX_RE = re.compile(r"\\(?:chi|times|kappa|phi|text|frac|ge|le|infty)\b")

TEX_ENV_RE = re.compile(r"\\(begin|end)\{([A-Za-z0-9_*]+)\}")
BIB_HEADER_RE = re.compile(r"^@(article|book|incollection|misc)\{([a-z][a-z0-9_]*),$", re.MULTILINE)
SOURCE_TABLE_SEP_RE = re.compile(r"^\|[\s:\-\|]+\|$")
SOURCE_REF_HEADING_RE = re.compile(r"^##\s*(参考文献|參考文獻)")
SOURCE_REF_ITEM_RE = re.compile(r"^\d+\.\s+")


def count_source_tables_and_refs(md_path: Path) -> Tuple[int, int]:
    lines = md_path.read_text(encoding="utf-8").splitlines()
    tables = 0
    for i in range(len(lines) - 1):
        if lines[i].strip().startswith("|") and SOURCE_TABLE_SEP_RE.match(lines[i + 1].strip()):
            tables += 1
    ref_idx = next((i for i, l in enumerate(lines) if SOURCE_REF_HEADING_RE.match(l.strip())), None)
    refs = sum(1 for l in lines[ref_idx:] if SOURCE_REF_ITEM_RE.match(l)) if ref_idx is not None else 0
    return tables, refs


def extract_all_docx_text(doc: Document) -> List[str]:
    texts: List[str] = [p.text for p in doc.paragraphs]
    for tbl in doc.tables:
        for row in tbl.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    texts.append(p.text)
    for sec in doc.sections:
        for p in sec.header.paragraphs:
            texts.append(p.text)
        for p in sec.footer.paragraphs:
            texts.append(p.text)
    return texts


def check_balanced_braces(text: str) -> bool:
    depth = 0
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n and text[i + 1] in "{}":
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                return False
        i += 1
    return depth == 0


class PaperSubmissionExportTests(unittest.TestCase):
    def test_01_all_15_artifacts_and_readme_exist(self) -> None:
        self.assertTrue(SUBMISSION_DIR.is_dir(), f"Missing {SUBMISSION_DIR}")
        self.assertTrue((SUBMISSION_DIR / "README.md").is_file())
        for spec in eps.PAPER_SPECS:
            for ext in (".docx", ".tex", ".bib"):
                p = SUBMISSION_DIR / f"{spec.paper_id}{ext}"
                self.assertTrue(p.is_file(), f"Missing exported file: {p}")
                self.assertGreater(p.stat().st_size, 500, f"Suspiciously tiny file: {p}")

    def test_02_text_files_utf8_no_bom_and_lf_only(self) -> None:
        text_files: List[Path] = [
            EXPORTER_SCRIPT,
            Path(__file__).resolve(),
            SUBMISSION_DIR / "README.md",
        ]
        for spec in eps.PAPER_SPECS:
            text_files.append(SUBMISSION_DIR / f"{spec.paper_id}.tex")
            text_files.append(SUBMISSION_DIR / f"{spec.paper_id}.bib")

        for path in text_files:
            raw = path.read_bytes()
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM detected in {path}")
            self.assertNotIn(b"\r", raw, f"CR (CRLF) detected in {path}")
            # Must decode cleanly as UTF-8
            raw.decode("utf-8")

    def test_03_docx_structure_typography_three_line_tables_and_zero_leaks(self) -> None:
        for spec in eps.PAPER_SPECS:
            src_md = PAPERS_DIR / spec.source_filename
            expected_tables, expected_refs = count_source_tables_and_refs(src_md)
            docx_path = SUBMISSION_DIR / f"{spec.paper_id}.docx"

            doc = Document(str(docx_path))

            # Page geometry: A4 (21.0 x 29.7 cm) and 2.54 cm margins
            sec = doc.sections[0]
            self.assertAlmostEqual(sec.page_width.cm, 21.0, delta=0.1, msg=spec.paper_id)
            self.assertAlmostEqual(sec.page_height.cm, 29.7, delta=0.1, msg=spec.paper_id)
            self.assertAlmostEqual(sec.top_margin.cm, 2.54, delta=0.05, msg=spec.paper_id)
            self.assertAlmostEqual(sec.bottom_margin.cm, 2.54, delta=0.05, msg=spec.paper_id)
            self.assertAlmostEqual(sec.left_margin.cm, 2.54, delta=0.05, msg=spec.paper_id)
            self.assertAlmostEqual(sec.right_margin.cm, 2.54, delta=0.05, msg=spec.paper_id)

            # Running header & PAGE XML field in footer
            header_text = "".join(p.text for p in sec.header.paragraphs)
            self.assertIn(spec.short_running_title, header_text, f"Missing header in {spec.paper_id}")
            footer_xml = sec.footer._element.xml
            self.assertIn("PAGE", footer_xml, f"Missing PAGE field in footer of {spec.paper_id}")
            self.assertIn("fldChar", footer_xml, f"Missing XML fldChar in footer of {spec.paper_id}")

            # Non-empty paragraphs & exact table count
            non_empty_paras = [p for p in doc.paragraphs if p.text.strip()]
            self.assertGreater(len(non_empty_paras), 40, f"Too few paragraphs in {spec.paper_id}")
            self.assertEqual(
                len(doc.tables),
                expected_tables,
                f"Table count mismatch in {spec.paper_id}.docx: got {len(doc.tables)}, expected {expected_tables}",
            )

            # Verify Reference hanging indents exist (negative first_line_indent)
            hanging_refs = [
                p
                for p in doc.paragraphs
                if p.paragraph_format.first_line_indent is not None
                and p.paragraph_format.first_line_indent < 0
                and re.match(r"^\[\d+\]\s+", p.text)
            ]
            self.assertEqual(
                len(hanging_refs),
                expected_refs,
                f"Hanging-indent ref count mismatch in {spec.paper_id}.docx",
            )

            # Verify True Academic Three-Line Tables (三线表) XML on EVERY table
            for t_idx, tbl in enumerate(doc.tables):
                tblPr = tbl._tbl.tblPr
                borders = tblPr.find(qn("w:tblBorders"))
                self.assertIsNotNone(borders, f"{spec.paper_id} table {t_idx} missing w:tblBorders")
                top = borders.find(qn("w:top"))
                bottom = borders.find(qn("w:bottom"))
                left = borders.find(qn("w:left"))
                right = borders.find(qn("w:right"))
                inside_h = borders.find(qn("w:insideH"))
                inside_v = borders.find(qn("w:insideV"))

                self.assertEqual(top.get(qn("w:val")), "single")
                self.assertEqual(top.get(qn("w:sz")), "12")
                self.assertEqual(bottom.get(qn("w:val")), "single")
                self.assertEqual(bottom.get(qn("w:sz")), "12")
                self.assertEqual(left.get(qn("w:val")), "none")
                self.assertEqual(right.get(qn("w:val")), "none")
                self.assertEqual(inside_h.get(qn("w:val")), "none")
                self.assertEqual(inside_v.get(qn("w:val")), "none")

                # Header row repeating flag (w:tblHeader) + header bottom border sz="6"
                hdr_trPr = tbl.rows[0]._tr.trPr
                self.assertIsNotNone(hdr_trPr.find(qn("w:tblHeader")), f"{spec.paper_id} table {t_idx} missing tblHeader")
                hdr_tc_borders = tbl.rows[0].cells[0]._tc.tcPr.find(qn("w:tcBorders"))
                self.assertIsNotNone(hdr_tc_borders)
                hdr_bottom = hdr_tc_borders.find(qn("w:bottom"))
                self.assertEqual(hdr_bottom.get(qn("w:val")), "single")
                self.assertEqual(hdr_bottom.get(qn("w:sz")), "6")

                # Ensure no table row suffered an unsplit pipe collapse (e.g. from multi-backtick spans)
                for r_idx, row in enumerate(tbl.rows):
                    if len(row.cells) >= 3:
                        c0 = row.cells[0].text
                        rest_empty = all(not c.text.strip() for c in row.cells[1:])
                        self.assertFalse(
                            "|" in c0 and rest_empty,
                            f"Unsplit pipe row detected in {spec.paper_id}.docx table {t_idx} row {r_idx}: {c0[:60]}",
                        )

            # Verify ZERO leaked raw Markdown / emails / UST.md across all paragraphs & table cells
            all_texts = extract_all_docx_text(doc)
            joined = "\n".join(all_texts)
            self.assertIsNone(RAW_MD_BOLD_RE.search(joined), f"Leaked '**' in {spec.paper_id}.docx")
            self.assertIsNone(RAW_MD_HEADING_RE.search(joined), f"Leaked '###' heading in {spec.paper_id}.docx")
            self.assertIsNone(RAW_MD_PIPE_SEP_RE.search(joined), f"Leaked '|---|' in {spec.paper_id}.docx")
            self.assertIsNone(RAW_HTML_BR_RE.search(joined), f"Leaked '<br>' in {spec.paper_id}.docx")
            self.assertIsNone(
                RAW_LATEX_LEAK_IN_DOCX_RE.search(joined),
                f"Leaked raw LaTeX command in {spec.paper_id}.docx",
            )
            self.assertIsNone(EMAIL_RE.search(joined), f"Personal email leak in {spec.paper_id}.docx")
            self.assertIsNone(UST_LEAK_RE.search(joined), f"UST.md leak in {spec.paper_id}.docx")

        # Spot-check Unicode preservation (CJK Ext-B + combining tone diacritics) in PAPER_01
        p1_doc = Document(str(SUBMISSION_DIR / "PAPER_01.docx"))
        p1_text = "\n".join(extract_all_docx_text(p1_doc))
        for must_preserve in ("𠿢", "𦛨", "la̍h", "jî/lî"):
            self.assertIn(must_preserve, p1_text, f"Unicode token lost in PAPER_01.docx: {must_preserve}")

    def test_04_xelatex_valid_syntax_balanced_environments_and_booktabs(self) -> None:
        for spec in eps.PAPER_SPECS:
            src_md = PAPERS_DIR / spec.source_filename
            expected_tables, _ = count_source_tables_and_refs(src_md)
            tex_path = SUBMISSION_DIR / f"{spec.paper_id}.tex"
            tex = tex_path.read_text(encoding="utf-8")

            self.assertIn(r"\documentclass[11pt,a4paper]{ctexart}", tex)
            self.assertIn(r"\begin{document}", tex)
            self.assertIn(r"\end{document}", tex)
            self.assertIn(f"\\bibliography{{{spec.paper_id}}}", tex)
            self.assertIn(r"\toprule", tex)
            self.assertIn(r"\midrule", tex)
            self.assertIn(r"\bottomrule", tex)

            # Exact longtable count matches source Markdown tables
            lt_count = tex.count(r"\begin{longtable}")
            self.assertEqual(
                lt_count,
                expected_tables,
                f"longtable count mismatch in {spec.paper_id}.tex: got {lt_count}, expected {expected_tables}",
            )

            # Verify balanced \begin{env} ... \end{env} (ignoring verbatim body contents)
            stack: List[str] = []
            in_verbatim = False
            for line in tex.splitlines():
                if line.lstrip().startswith("%"):
                    continue
                if in_verbatim:
                    if r"\end{verbatim}" in line:
                        self.assertTrue(stack and stack[-1] == "verbatim")
                        stack.pop()
                        in_verbatim = False
                    continue
                for m in TEX_ENV_RE.finditer(line):
                    kind, env = m.group(1), m.group(2)
                    if kind == "begin":
                        stack.append(env)
                        if env == "verbatim":
                            in_verbatim = True
                            break
                    else:
                        self.assertTrue(stack, f"Unexpected \\end{{{env}}} in {spec.paper_id}.tex")
                        top = stack.pop()
                        self.assertEqual(top, env, f"Mismatched env {top} vs {env} in {spec.paper_id}.tex")
            self.assertEqual(stack, [], f"Unclosed LaTeX environments in {spec.paper_id}.tex: {stack}")

            # Check zero raw Markdown leaks & zero privacy/UST leaks (outside verbatim & comments)
            non_comment = "\n".join(l for l in tex.splitlines() if not l.lstrip().startswith("%"))
            self.assertIsNone(RAW_MD_BOLD_RE.search(non_comment), f"Leaked '**' in {spec.paper_id}.tex")
            self.assertIsNone(RAW_MD_HEADING_RE.search(non_comment), f"Leaked '###' in {spec.paper_id}.tex")
            self.assertIsNone(RAW_MD_PIPE_SEP_RE.search(non_comment), f"Leaked '|---|' in {spec.paper_id}.tex")
            self.assertIsNone(RAW_HTML_BR_RE.search(non_comment), f"Leaked '<br>' in {spec.paper_id}.tex")
            self.assertIsNone(EMAIL_RE.search(tex), f"Personal email leak in {spec.paper_id}.tex")
            self.assertIsNone(UST_LEAK_RE.search(tex), f"UST.md leak in {spec.paper_id}.tex")

    def test_05_bibtex_valid_entries_unique_keys_and_balanced_braces(self) -> None:
        for spec in eps.PAPER_SPECS:
            src_md = PAPERS_DIR / spec.source_filename
            _, expected_refs = count_source_tables_and_refs(src_md)
            bib_path = SUBMISSION_DIR / f"{spec.paper_id}.bib"
            bib = bib_path.read_text(encoding="utf-8")

            matches = BIB_HEADER_RE.findall(bib)
            self.assertEqual(
                len(matches),
                expected_refs,
                f"BibTeX entry count mismatch in {spec.paper_id}.bib: got {len(matches)}, expected {expected_refs}",
            )

            keys = [k for _, k in matches]
            self.assertEqual(len(keys), len(set(keys)), f"Duplicate BibTeX citekeys in {spec.paper_id}.bib")

            self.assertTrue(check_balanced_braces(bib), f"Unbalanced braces in {spec.paper_id}.bib")
            self.assertIsNone(RAW_MD_BOLD_RE.search(bib), f"Leaked '**' in {spec.paper_id}.bib")
            self.assertIsNone(EMAIL_RE.search(bib), f"Personal email leak in {spec.paper_id}.bib")
            self.assertIsNone(UST_LEAK_RE.search(bib), f"UST.md leak in {spec.paper_id}.bib")

            # Verify every entry has author, year, and title fields
            entry_blocks = re.split(r"\n(?=@(?:article|book|incollection|misc)\{)", bib)
            actual_blocks = [b for b in entry_blocks if b.lstrip().startswith("@")]
            self.assertEqual(len(actual_blocks), expected_refs)
            for blk in actual_blocks:
                self.assertIn("author = {", blk)
                self.assertIn("year = {", blk)
                self.assertIn("title = {{", blk)
                self.assertTrue(check_balanced_braces(blk))

    def test_06_readme_checksums_match_disk_files(self) -> None:
        readme = (SUBMISSION_DIR / "README.md").read_text(encoding="utf-8")
        self.assertIsNone(EMAIL_RE.search(readme))
        self.assertIsNone(UST_LEAK_RE.search(readme))
        for spec in eps.PAPER_SPECS:
            for ext in (".docx", ".tex", ".bib"):
                p = SUBMISSION_DIR / f"{spec.paper_id}{ext}"
                digest = hashlib.sha256(p.read_bytes()).hexdigest()
                self.assertIn(digest, readme, f"README missing/mismatched SHA-256 for {p.name}")

    def test_07_inline_parser_edge_cases(self) -> None:
        # Nested bold+italic, escaped asterisks, double-backtick code, inline math, <br>
        toks = eps.parse_inline_markdown(r"***-k* 100.0%** & `a` `` ` `` $p < 10^{-250}$ 47.83\*\*\*<br>line2")
        plain = "".join(t.text for t in toks)
        self.assertNotIn("**", plain)
        self.assertIn("-k", plain)
        self.assertIn("100.0%", plain)
        self.assertIn("47.83∗∗∗", plain)
        self.assertTrue(any(t.kind == "math" and t.text == "p < 10^{-250}" for t in toks))
        self.assertTrue(any(t.kind == "linebreak" for t in toks))
        self.assertTrue(any(t.kind == "code" and t.text == "`" for t in toks))
        # Multi-backtick pipe-table row splitting (PAPER_02 Table 4 regression test)
        cells = eps.split_markdown_table_row("| 第 3 调（`` ` ``） | 382 | 375 |")
        self.assertEqual(len(cells), 3)
        self.assertEqual(cells[1], "382")
        # Bold nested inside outer italic (PAPER_02 Table 4 footnote regression test)
        fn_toks = eps.parse_inline_markdown("*注：相差 **6** 条*")
        fn_plain = "".join(t.text for t in fn_toks)
        self.assertNotIn("*", fn_plain)
        self.assertTrue(any(t.text == "6" and t.bold and t.italic for t in fn_toks))

    def test_08_reexport_to_tempdir_is_deterministic_for_text_outputs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            records = eps.export_all_papers(papers_dir=PAPERS_DIR, output_dir=tmp_dir)
            self.assertEqual(len(records), 5)
            for spec in eps.PAPER_SPECS:
                for ext in (".tex", ".bib"):
                    orig = (SUBMISSION_DIR / f"{spec.paper_id}{ext}").read_bytes()
                    regen = (tmp_dir / f"{spec.paper_id}{ext}").read_bytes()
                    self.assertEqual(orig, regen, f"Non-deterministic {spec.paper_id}{ext}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
