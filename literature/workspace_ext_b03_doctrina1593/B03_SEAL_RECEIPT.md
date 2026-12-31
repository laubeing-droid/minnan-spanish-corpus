# B03 Seal Receipt — 1593 《基督教教義》 (*Doctrina Christiana*)

- **Source ID**: `B03_BAV_RiservaV73_1593`
- **Original Witness**: *Doctrina Christiana en letra y lengua China* (Manila: Keng Yong, 1593), unique copy at Biblioteca Apostolica Vaticana (`BAV Riserva.V.73`), Public Domain (1593).
- **Auditor & Sealer**: `qa-b03` (Independent Blind Visual QA)
- **QA Verdict**: **`QA_B03_PASS`** (6-page blind divergence **`0.58%`** total chars / **`0.65%`** Hanzi, well below `< 5%` threshold)

## Sealed Deliverable & Integrity Checksums

| Artifact | Path | Format / Encoding | SHA-256 |
|:---|:---|:---|:---|
| Sealed Full Text | `literature/workspace_ext_b03_doctrina1593/B03_Doctrina_1593_full.jsonl` | UTF-8 (no BOM), LF-only (`cr=0`), 62 JSONL lines, 48,259 bytes | `da285caf3a601ad7048fd5c413c1c2a30aa9ff04c8f0afc178728dee2dc99649` |
| Local Reference PDF | *(strictly local, not in git)* | 1951 UST facsimile PDF of `BAV Riserva.V.73` | `55fd6f4365aceac47fe12b463ced3fdfebf1f7610d6e39dcfdf683c577d0e921` |
| Vatican Spot-Check List | `literature/workspace_ext_b03_doctrina1593/B03_VATICAN_SPOT_CHECK_LIST.md` | UTF-8 (no BOM), LF-only (`cr=0`) | *(companion report)* |

## Corpus Inventory

- **Woodblock Pages**: **62** (`reading_order` `1..62`, unique `pdf_page` `259` title → `255` f.1r → … → `135` f.31r; 0 duplicates, 62/62 valid JSON lines)
  - 1 woodblock title page (`p.259`, 6 Spanish title lines, 0 Hanzi columns)
  - 61 woodblock doctrine body pages (`p.255` f.1r through `p.135` f.31r)
- **Hanzi Columns (`hanzi_cols`)**: **546** (60 × 9-column pages + 1 × 6-column final page `f.31r`)
- **Total Characters in `hanzi_cols`** (incl. punctuation `。`/`○` and `□`): **8,508**
- **Hanzi Count** (CJK Unified Ideographs + Ext A/B + `々`, excl. punctuation & `□`): **7,439**
- **Remaining Unclear `□` Count**: **7** (`1` on `f.11v` / `p.214` col 7; `6` on `f.30v` / `p.138` cols 5, 6, 9 — all 7 classified as `original_woodblock_damage`; see `B03_VATICAN_SPOT_CHECK_LIST.md`)

## Independent Blind Visual QA (6 Pages = 2 per Batch + Both Unclear Pages)

All 6 tiles were inspected at `MediaResolution="high"` (with zoomed glyph crops on every disputed or unclear position) against `_part_01.jsonl`, `_part_02.jsonl`, and `_part_03.jsonl`. All 5 genuine visual misreads caught during QA were corrected in `B03_Doctrina_1593_full.jsonl`:

| Batch | PDF Page | Folio | Reading Order | Total Chars | Hanzi Chars | Diff Chars | Divergence (Total) | Divergence (Hanzi) | QA Fixes Applied in Sealed File |
|:---|---:|:---|---:|---:|---:|---:|---:|---:|:---|
| `_part_01` | `p.255` | `1r (乙)` | 2 | 136 | 118 | 1 | `0.74%` | `0.85%` | Col 8: `卜迷阮心怖。` → `卜迷阮心拵。` (`忄+存`, Hokkien *tsūn* 'when') |
| `_part_01` | `p.230` | `7v` | 15 | 115 | 96 | 0 | `0.00%` | `0.00%` | None (`找厝。` verified verbatim on woodblock) |
| `_part_02` | `p.214` | `11v` | 23 | 173 | 144 | 1 | `0.58%` | `0.69%` | Col 3: `牽古時浄道人` → `牽古時得道人` (carved as Ming variant `淂`); Col 7 `□` confirmed `original_woodblock_damage` |
| `_part_02` | `p.195` | `16r (拾六)` | 32 | 167 | 140 | 2 | `1.20%` | `1.43%` | Col 4: `有一浄道人。` → `有一得道人。`; Col 5: `浄道婦人。` → `得道婦人。` (both carved as Ming variant `淂`) |
| `_part_03` | `p.155` | `26r (貳十六)` | 52 | 147 | 137 | 1 | `0.68%` | `0.73%` | Col 4: `山呀勝迷` → `山呀朥迷` (carved as `月+劳`, Hokkien *lâ* for San Gabriel) |
| `_part_03` | `p.138` | `30v` | 61 | 131 | 129 | 0 | `0.00%` | `0.00%` | None (all 6 `□` in cols 5, 6, 9 confirmed `original_woodblock_damage`) |
| **Total** | **6 pages** | — | — | **869** | **764** | **5** | **`0.58%`** | **`0.65%`** | **5 genuine misreads fixed; PASS (`< 5%`)** |

## L12 Copyright & Scope Compliance Statement

- **ONLY** the **1593 Public-Domain woodblock text** (title page `p.259` + 61 Hokkien/Chinese woodblock doctrine pages `p.255`–`p.135`, photographed from `BAV Riserva.V.73`) has been transcribed and sealed in `B03_Doctrina_1593_full.jsonl`.
- **ZERO** text from the 1951 University of Santo Tomas (UST) Spanish introduction, critical apparatus, or modern Spanish translation has been copied into this workspace or any git-tracked file; the 1951 UST PDF remains strictly local.
- All sealed files have been verified UTF-8 (no BOM), LF-only (`cr=0`), with no personal email addresses and no git commit/push performed.
