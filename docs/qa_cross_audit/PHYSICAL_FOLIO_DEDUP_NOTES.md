# Physical Folio Deduplication Notes (A04 Remediation)

- **Registry JSON**: `docs/qa_cross_audit/physical_folio_dedup_map.json`
- **Audit Reference**: `docs/papers/AUDIT_20261231_INDEPENDENT_EVIDENCE_REVIEW.md` (Item **A04**)
- **Raw Diplomatic Policy**: **Zero raw scan records are deleted or mutated.** All 559 pages of `diplomatic_21_ONB_Sin282A_131DA152.jsonl` remain intact as archival digitization records.

## 1. Why Digital Calibration Rescans Must Be Separated from Physical Re-binding Duplicates

In `21_ONB_Sin282A_131DA152` (1606 *Memorial de la vida christiana en lengua china*, 《新刊僚氏正教便览》, ONB Sin 282-A, 559 digital PDF pages), two fundamentally different types of page duplication occur and **must never be conflated**:

### A. Digital Calibration Rescans (`EXCLUDE_FROM_BODY_STATS: digital_calibration_rescan`)

These two pages are **modern digitization artifacts** created by the Austrian National Library (ONB) scanner operator placing a color calibration chart over an open spread of the book at the start of the PDF:

| Digital PDF Page | Diplomatic `folio_label` | `section_type` | Canonical Body Page | Canonical Folio | Verification Evidence | Action |
|---:|:---|:---|---:|:---|:---|:---|
| `p.1` | `上廿四（校准尺拍摄页，左下铅笔241）` | `calibration_color_chart` | `p.492` | `上廿四 (241v)` | 6 visible cols = cols 4–9 of `p.492` (5/6 cols verbatim identical; 1-char variant `眾事`/`罪事`). | **`EXCLUDE_FROM_BODY_STATS`** |
| `p.2` | `上廿三（校准尺拍摄页，右下铅笔242）` | `calibration_color_chart` | `p.493` | `上廿三 (242r)` | 6/6 visible cols = cols 1–6 of `p.493` (100% verbatim identical). | **`EXCLUDE_FROM_BODY_STATS`** |

- **Impact on A04**: Including `p.1` and `p.2` in body token counts previously injected 9 duplicate citations (including 3 duplicate `僚氏` tokens in the `DIOS` cluster) into `DB_02_MANILA_TRILOGY_SOUND_MATRIX.json` and inflated the Manila Trilogy page count by conflating 1,400 raw digital image pages with unique textual folios.
- **Rule**: All body token counts, phonetic loanword matrices, phonological ratios, and significance tests **MUST** exclude `p.1` and `p.2` (`exclude_from_body_stats_pages: [1, 2]`).

### B. Genuine Physical Re-binding Duplicate Leaves (`FLAG_PHYSICAL_DUPLICATE: physical_rebinding_duplicate`)

Within the physical ONB Sin 282-A codex itself, four consecutive woodblock leaves (8 page-faces) in the `下四十七`–`下四十` (`89r`–`96v`) gathering were bound in duplicate during historical re-binding (confirmed present in both the ONB official scan `131DA152` and the Google Books scan `10353A27`):

| Duplicate PDF Page | Duplicate `folio_label` | Canonical PDF Page | Canonical `folio_label` | Normalized Char Match | Action |
|---:|:---|---:|:---|---:|:---|
| `p.189` | `下四十七 (90r, duplicate of 89r)` | `p.187` | `下四十七 (89r)` | `100.0%` (125/125) | `FLAG_PHYSICAL_DUPLICATE` |
| `p.190` | `下四十六 (90v, duplicate of 89v)` | `p.188` | `下四十六 (89v)` | `100.0%` (129/129) | `FLAG_PHYSICAL_DUPLICATE` |
| `p.193` | `下四十五 (92r, duplicate of 91r)` | `p.191` | `下四十五 (91r)` | `100.0%` (135/135) | `FLAG_PHYSICAL_DUPLICATE` |
| `p.194` | `下四十四 (92v, duplicate of 91v)` | `p.192` | `下四十四 (91v)` | `100.0%` (107/107) | `FLAG_PHYSICAL_DUPLICATE` |
| `p.197` | `下四十三 (94r, duplicate of 93r)` | `p.195` | `下四十三 (93r)` | `100.0%` (120/120) | `FLAG_PHYSICAL_DUPLICATE` |
| `p.198` | `下四十二 (94v, duplicate of 93v)` | `p.196` | `下四十二 (93v)` | `100.0%` (110/110) | `FLAG_PHYSICAL_DUPLICATE` |
| `p.201` | `下四十乙 (96)` | `p.199` | `下四十一 (95r)` | `96.9%` (128/129) | `FLAG_PHYSICAL_DUPLICATE` |
| `p.202` | `下四十a (96))` | `p.200` | `下四十 (95v)` | `96.9%` (129/130) | `FLAG_PHYSICAL_DUPLICATE` |

- **Rule**: Downstream statistical analyses (such as `DB_02` and Paper 1) **MUST** distinguish:
  1. **Raw digital image pages** (`559` in `21_ONB_Sin282A_131DA152`);
  2. **Physical codex pages excluding digital calibration rescans** (excluding `p.1`, `p.2`);
  3. **Unique textual folio faces** (additionally excluding the 8 physical re-binding duplicate faces `p.189–190`, `p.193–194`, `p.197–198`, `p.201–202`, so repeated woodblock impressions are not double-counted as independent linguistic tokens in frequency or Fisher tests).

## 2. Companion Manila Trilogy & 1593 Witness Audit Summary

| Book ID | Total Digital Pages | Digital Calibration Rescans | Physical Re-binding Duplicate Faces |
|:---|---:|---:|---:|
| `18_BNE_R33396` (1593 《实录》) | 164 | 0 | 0 |
| `21_ONB_Sin282A_131DA152` (1606 《便览》) | 559 | **2** (`p.1`, `p.2`) | **8** (`p.189–190`, `p.193–194`, `p.197–198`, `p.201–202`) |
| `B02_ONB_101F7281` (1607 《格物穷理便览》) | 677 | 0 | 0 |
| `B03_BAV_RiservaV73_1593` (1593 《基督教教义》) | 62 | 0 | 0 |
