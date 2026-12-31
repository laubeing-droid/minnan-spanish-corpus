# Journal Submission Packages (`PAPER_01`–`PAPER_05`)

This directory contains publication-grade Word (`.docx`) and compile-ready XeLaTeX + BibTeX (`.tex` + `.bib`) submission packages deterministically exported from `docs/papers/PAPER_01..05*.md` via `literature/tools/export_papers_submission.py`.

## 1. Manuscript-to-Journal Mapping

| Paper ID | Source Manuscript | Language Variant | Tables | BibTeX Refs | Recommended Target Journals |
| --- | --- | --- | ---: | ---: | --- |
| **PAPER_01** | `PAPER_01_MANILA_TRILOGY_PHONETIC_LOANS.md` | Simplified Chinese + English Abstract | 10 | 70 | *T'oung Pao* / *Asia Major* / 《历史语言研究所集刊》 / *Monumenta Serica* |
| **PAPER_02** | `PAPER_02_DIAZ_1643_STEMMA_5733_HANZI.md` | Simplified Chinese + English Abstract | 13 | 30 | *Historiographia Linguistica* / *Bulletin of Chinese Linguistics* / 《中国语文》 |
| **PAPER_03** | `PAPER_03_ANGELICA_BNF_PARALLEL_ANCHORING.md` | Traditional Chinese + English Abstract | 7 | 37 | 《清華學報》(*Tsing Hua Journal of Chinese Studies*) / *Language and Linguistics* / 《漢學研究》 |
| **PAPER_04** | `PAPER_04_EARLY_HOKKIEN_TONES_ORTHOGRAPHY_1620_1838.md` | Simplified Chinese + English Abstract | 9 | 48 | *Diachronica* / *Journal of Chinese Linguistics* / *Journal of East Asian Linguistics* |
| **PAPER_05** | `PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md` | Simplified Chinese + English Abstract (Double-Blind Ready) | 7 | 49 | *Digital Scholarship in the Humanities (DSH)* / *JDMDH* / 《数字人文》 |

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
| `PAPER_01.docx` | DOCX | 124,046 | `e51705c32fd4b39a490f0768ad71b7c64bad21e6c4900c8fdbe130892949786f` |
| `PAPER_01.tex` | XeLaTeX | 119,849 | `f17fc2c5bc81f02dee87c61442e92ce79a49aa721f3c8953a3ce6b72950d0653` |
| `PAPER_01.bib` | BibTeX | 29,554 | `71c24b6f152a9ab46a3997786ea9f42b718cf415b7bcf170a64102f4b1245764` |
| `PAPER_02.docx` | DOCX | 116,873 | `95f67794f7443b86e0bd25495702ad40facead29470133fdc8b6b55634dd97ce` |
| `PAPER_02.tex` | XeLaTeX | 120,890 | `56009e813d86a266f8834eb8c8a09011cb3d9c7bee9e6ac14b5bf1e98a396e20` |
| `PAPER_02.bib` | BibTeX | 14,206 | `30b2f939c9baf7e348d9f23a6fffa28a880de3eb121fd50db91749538e8aa254` |
| `PAPER_03.docx` | DOCX | 106,384 | `d4e78320ce27e1804f8eea018873dc41cfb063984cbcea57ceb9768e8dde6580` |
| `PAPER_03.tex` | XeLaTeX | 99,763 | `ae1971b00f8c79b7b5c8dede9a4c2bb28a45e061bf599d24ff3eb9e9f2c617a2` |
| `PAPER_03.bib` | BibTeX | 17,474 | `3eebf292b26c2b5ebe1659ebf5c76d818433cb18610c76fe7a7934d84e0790bb` |
| `PAPER_04.docx` | DOCX | 118,869 | `2db3d01368c0f31530025b52b753d5b2449f82142686edbdbfcf427947d03d0e` |
| `PAPER_04.tex` | XeLaTeX | 112,149 | `93033fe10439164ac307f92ae9a91247096b2d2d7f687ca854c8620fbc24a39e` |
| `PAPER_04.bib` | BibTeX | 23,720 | `4d50696a8bb24f3349c404862e98045ea0cbbcea0eb34dcaba456d165ac904f0` |
| `PAPER_05.docx` | DOCX | 120,398 | `6bd97ac39cd34d6df99409f375d7c3521a4d057e3b52303d69dbe948d1d98c9a` |
| `PAPER_05.tex` | XeLaTeX | 118,245 | `6134d09296f605ad23dbe31799a8dfacd66ea149a42a5ef4f550b2db9f0af721` |
| `PAPER_05.bib` | BibTeX | 23,849 | `7669114e0a3b6de12908837a6779a8926e753919764121bd0f26b2edaf699209` |

- **Total exported files**: `15` (`5 .docx + 5 .tex + 5 .bib`), combined `1,266,269` bytes.
- **Encoding invariant**: Every `.tex`, `.bib`, and `.md` file is UTF-8 without BOM and LF-only (`cr=0`).
- **Privacy & copyright invariant**: Zero personal emails, zero local filesystem paths, zero copyright images, and zero restricted third-party teacher-text leaks.
