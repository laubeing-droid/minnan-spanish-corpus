# Journal Submission Packages (`PAPER_01`–`PAPER_05`)

This directory contains publication-grade Word (`.docx`) and compile-ready XeLaTeX + BibTeX (`.tex` + `.bib`) submission packages deterministically exported from `docs/papers/PAPER_01..05*.md` via `literature/tools/export_papers_submission.py`.

## 1. Manuscript-to-Journal Mapping

| Paper ID | Source Manuscript | Language Variant | Tables | BibTeX Refs | Recommended Target Journals |
| --- | --- | --- | ---: | ---: | --- |
| **PAPER_01** | `PAPER_01_MANILA_TRILOGY_PHONETIC_LOANS.md` | Simplified Chinese + English Abstract | 10 | 68 | *T'oung Pao* / *Asia Major* / 《历史语言研究所集刊》 / *Monumenta Serica* |
| **PAPER_02** | `PAPER_02_DIAZ_1643_STEMMA_5733_HANZI.md` | Simplified Chinese + English Abstract | 13 | 28 | *Historiographia Linguistica* / *Bulletin of Chinese Linguistics* / 《中国语文》 |
| **PAPER_03** | `PAPER_03_ANGELICA_BNF_PARALLEL_ANCHORING.md` | Traditional Chinese + English Abstract | 7 | 35 | 《清華學報》(*Tsing Hua Journal of Chinese Studies*) / *Language and Linguistics* / 《漢學研究》 |
| **PAPER_04** | `PAPER_04_EARLY_HOKKIEN_TONES_ORTHOGRAPHY_1620_1838.md` | Simplified Chinese + English Abstract | 9 | 46 | *Diachronica* / *Journal of Chinese Linguistics* / *Journal of East Asian Linguistics* |
| **PAPER_05** | `PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md` | Simplified Chinese + English Abstract (Double-Blind Ready) | 7 | 44 | *Digital Scholarship in the Humanities (DSH)* / *JDMDH* / 《数字人文》 |

## 2. Word (`.docx`) Viewing & Typography Notes

- **Page Geometry**: A4 (`210 mm × 297 mm`), standard `2.54 cm` margins on all four sides.
- **Typography**: `SimSun` (宋体) / `SimHei` (黑体) / `KaiTi` (楷体) for East Asian text paired with `Times New Roman` for Latin/IPA text (`10.5 pt` body, `1.35×` line spacing, 2-character Chinese first-line indent, hanging-indent Reference entries).
- **Headers & Footers**: First page suppresses running header; pages 2+ display the shortened manuscript title with a subtle rule; all pages include a centered XML `PAGE` number field.
- **Academic Three-Line Tables (三线表)**: Every table uses OOXML `1.5 pt` (`sz="12"`) top and bottom borders, `0.75 pt` (`sz="6"`) header bottom border, zero vertical borders, zero internal horizontal borders, `w:tblHeader` repeating headers, and `w:cantSplit` row protection.
- **Unicode & CJK Ext-B**: All IPA symbols, combining tone diacritics, and CJK Extension B characters (e.g., `𠿢`, `𦛨`, `𠽋`, `𧱟`, `𠰹`) are preserved losslessly in UTF-8. For optimal Ext-B glyph rendering on Windows/macOS, ensure `SimSun-ExtB` or `BabelStone Han` is installed.

## 3. XeLaTeX + BibTeX Compilation Instructions

All five `.tex` files use `\documentclass[11pt,a4paper]{ctexart}` with `xeCJK`, `fontspec`, `booktabs`, `longtable`, `array`, `geometry`, `amsmath`, `amssymb`, `natbib`, and `hyperref`. They compile cleanly on **TeX Live 2022+** or **Overleaf** (set Compiler to **XeLaTeX**).

```bash
# Compile any paper (example: PAPER_01)
cd docs/papers/submission_packages
xelatex PAPER_01.tex
bibtex PAPER_01
xelatex PAPER_01.tex
xelatex PAPER_01.tex
```

> **Font fallback tip**: To enable explicit CJK Extension B fallback (`SimSun-ExtB` / `BabelStone Han`) or custom IPA serif fonts (`Charis SIL` / `Brill`), uncomment the three font lines in the preamble of `PAPER_XX.tex`.

## 4. Exact File Inventory & SHA-256 Checksums (15 Exported Artifacts)

| File | Format | Bytes | SHA-256 |
| --- | :---: | ---: | --- |
| `PAPER_01.docx` | DOCX | 115,668 | `244b0af9a43ba0fbe58b3cf460a2e8afb9decfff88f07721cb958be094dfcc5d` |
| `PAPER_01.tex` | XeLaTeX | 107,120 | `e1124008b07972c3a16fe7259233cd3226ca35403e95e25213c41134b1fbcbef` |
| `PAPER_01.bib` | BibTeX | 28,017 | `feae05ab23620e8dd0e7aa03d004458da1810dca4c7a74741536f32918d3f110` |
| `PAPER_02.docx` | DOCX | 110,076 | `e7db4290e680eb35b5cf10e82ab5a8c038152e66e8f1b8571c2313eb22583b11` |
| `PAPER_02.tex` | XeLaTeX | 108,222 | `9fdec866cdf48d7a48a84e1089ed4062c3ef2bfe278200e900ffb39ff1e08976` |
| `PAPER_02.bib` | BibTeX | 12,736 | `0b5e969cdbb8bbfe33e459d7c9e7aa84f2c12d305acb1005ea51d5feb1d51658` |
| `PAPER_03.docx` | DOCX | 99,550 | `699454af469b91af19a09a8075bafa936a1d5ca294a6b17d082453c270529939` |
| `PAPER_03.tex` | XeLaTeX | 90,286 | `37dc6071c983d333970356babee9d43c6d2ec577d2cbf80262e90c1ccf5527ee` |
| `PAPER_03.bib` | BibTeX | 16,189 | `3c1c9b450cde97751482a04deb193607a8d84674092f03d6eb615d2b18212f2f` |
| `PAPER_04.docx` | DOCX | 113,164 | `b533670c56ec38349d751369ad19f9dfdd81a937d60ad55c415aeec077674231` |
| `PAPER_04.tex` | XeLaTeX | 103,441 | `4f705f2c3e686ff90ca55fb25434970cb5dcc946c5a69790f6566e3162d921d9` |
| `PAPER_04.bib` | BibTeX | 22,124 | `ee6a9500e6aaf502207edcf927a1d9c863b7a833fc1011c84736f94efe949bb0` |
| `PAPER_05.docx` | DOCX | 111,741 | `65eb73844cdd30a7c21d909fdf51b8225f0eb7bef7c40dfd7e0be827df90e891` |
| `PAPER_05.tex` | XeLaTeX | 105,544 | `12f33044abeed459df594bdb444361aae19488c2fda976ce3dcfb6ae24f04976` |
| `PAPER_05.bib` | BibTeX | 19,793 | `d0e6d35fb249133c5508ee7bab0e228fd1e663e2e75dae436db7845cafe782ce` |

- **Total exported files**: `15` (`5 .docx + 5 .tex + 5 .bib`), combined `1,163,671` bytes.
- **Encoding invariant**: Every `.tex`, `.bib`, and `.md` file is UTF-8 without BOM and LF-only (`cr=0`).
- **Privacy & copyright invariant**: Zero personal emails, zero local filesystem paths, zero copyright images, and zero restricted third-party teacher-text leaks.
