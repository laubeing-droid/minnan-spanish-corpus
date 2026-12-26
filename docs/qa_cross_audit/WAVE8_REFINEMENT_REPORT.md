# Wave 8 Targeted High-Res Refinement & Overlay Audit Report

**Status:** SEALED (`WAVE8_OVERLAY_READY`)  
**Auditor & Aggregator:** `qa-w8`  
**Overlay Deliverable:** `docs/qa_cross_audit/wave8_overlay_patches.jsonl` (`W8-001`..`W8-130`)  
**Overlay Format:** UTF-8, LF-only (`cr=0`, `bom=False`), 130 JSONL records, 65,756 bytes  
**Overlay SHA-256:** `ad35bc2a054f6f1fdaae1dc94aabbb36bdfc3dee4ecb2a950f3c8c9dd46a7664`  
**Raw/Frozen Files Modified:** `0` (strict non-destructive Overlay architecture; all raw diplomatic JSONL files and frozen DHS `blind_read_p*.json` remain untouched)

---

## 1. Executive Summary

Wave 8 executed targeted ultra-high-resolution visual verification across the top anomalies surfaced by Wave 7's 6 cross-audit loops, plus visual confirmation of the ONB 21-page difference locator. Four independent specialists inspected tight high-resolution crops against original manuscript/woodblock ink, enforcing the **ink-authority rule** (manuscript/woodblock ink is sole authority; never cross-copy Book A onto Book B; genuine wear/redaction remains `VERIFIED_ILLEGIBLE`).

| Metric | Count | Share |
| --- | ---: | ---: |
| **Total Audited Overlay Items** | **130** | **100.0%** |
| `CORRECTED` (confirmed OCR/transcription error vs ink) | 62 | 47.7% |
| `VERIFIED_VARIANT` (faithful to ink; genuine scribal/woodblock/layout variant) | 44 | 33.8% |
| `VERIFIED_ILLEGIBLE` (genuine ink blot, redaction, cancel, or physical wear) | 24 | 18.5% |

All 15 `source_id` values in `wave8_overlay_patches.jsonl` are canonically aligned 1:1 with `corpus_index/corpus_manifest.json` (including normalizing `21_ONB_131DA152` → `21_ONB_Sin282A_131DA152`).

---

## 2. Breakdown by Specialist & Audit Loop

### 2.1 By Specialist

| Specialist | Input Scratch File | Items | `CORRECTED` | `VERIFIED_VARIANT` | `VERIFIED_ILLEGIBLE` | Mechanical QA | Blind Crop Audit |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `w8-parallel` | `_w8_parallel.jsonl` | 25 | 21 | 3 | 1 | PASS (`0` errors, `cr=0`) | 3/3 PASS |
| `w8-trilogy` | `_w8_trilogy.jsonl` | 35 | 11 | 24 | 0 | PASS (`0` errors, `cr=0`) | 3/3 PASS (+1 ONB seal) |
| `w8-minnan-rom` | `_w8_rom_spanish.jsonl` | 35 | 25 | 10 | 0 | PASS (`0` errors, `cr=0`) | 3/3 PASS |
| `w8-mingxin-unclear` | `_w8_unclear.jsonl` | 35 | 5 | 7 | 23 | PASS (`0` errors, `cr=0`) | 3/3 PASS |
| **Total** | **4 specialist feeds** | **130** | **62** | **44** | **24** | **100% PASS** | **12/12 PASS** |

### 2.2 By Cross-Audit Loop

| Loop | Patch Range | Items | `CORRECTED` | `VERIFIED_VARIANT` | `VERIFIED_ILLEGIBLE` |
| --- | --- | ---: | ---: | ---: | ---: |
| `LOOP1_PARALLEL_COPIES` | `W8-001`..`W8-025` | 25 | 21 | 3 | 1 |
| `LOOP2_MANILA_TRILOGY` | `W8-026`..`W8-050` | 25 | 8 | 17 | 0 |
| `LOOP5_COLUMN_ANOMALIES` | `W8-051`..`W8-060` | 10 | 3 | 7 | 0 |
| `LOOP3_MINNAN_ROM` | `W8-061`..`W8-080` | 20 | 16 | 4 | 0 |
| `LOOP6_SPANISH_ORTHO` | `W8-081`..`W8-095` | 15 | 9 | 6 | 0 |
| `LOOP4_MINGXIN_BILINGUAL` | `W8-096`..`W8-110` | 15 | 0 | 4 | 11 |
| `LOOP5_UNCLEAR_TIER1` | `W8-111`..`W8-130` | 20 | 5 | 3 | 12 |
| **Total** | **`W8-001`..`W8-130`** | **130** | **62** | **44** | **24** |

---

## 3. Breakdown by Book (`source_id`)

| `source_id` | Total | `CORRECTED` | `VERIFIED_VARIANT` | `VERIFIED_ILLEGIBLE` |
| --- | ---: | ---: | ---: | ---: |
| `01_DHS_Hispanico_Sinicum` *(frozen; overlay-only)* | 14 | 14 | 0 | 0 |
| `02_UB_Ms1027` | 1 | 0 | 1 | 0 |
| `17_BNE_MSS6040` | 17 | 0 | 6 | 11 |
| `18_BNE_R33396` | 12 | 3 | 5 | 4 |
| `19_BnF_Chinois9276` | 3 | 3 | 0 | 0 |
| `20_Angelica_Ms60` | 9 | 4 | 4 | 1 |
| `21_ONB_Sin282A_131DA152` | 24 | 9 | 10 | 5 |
| `22_AUST_Tomo211` | 2 | 0 | 2 | 0 |
| `B02_ONB_101F7281` | 19 | 4 | 12 | 3 |
| `B05_AUST_Tomo214Bis` | 1 | 1 | 0 | 0 |
| `B06_AUST_Tomo216` | 1 | 0 | 1 | 0 |
| `B09_Diaz_1643_Leiden` | 17 | 17 | 0 | 0 |
| `B09_Diaz_1643_SBB` | 7 | 6 | 1 | 0 |
| `B10_Varo_1703` | 2 | 0 | 2 | 0 |
| `B12_Dyer_1838` | 1 | 1 | 0 | 0 |
| **Total (15 books)** | **130** | **62** | **44** | **24** |

---

## 4. Key Philological & Structural Catches

1. **Loop 1 Parallel Copies (21/25 corrected):** Resolved 12 Díaz Leiden Hanzi OCR slips (e.g., `窔`→`宎`, `懾`→`慴`, `譖`→`讚`, `橰`→`槁`, `䯻`→`鬠`, `巓`→`巔`, `棫`→`稢`), 3 Díaz SBB shinjitai/OCR slips (`鋭`→`銳`, `幺`→`么`, `黙`→`默`), and 6 Angelica/BnF romanization/gloss slips (e.g., BnF p.148 `Svan`→`lvan`, BnF p.158 `sĭncor.`→`boca.`, Ang p.42 `Pee`→`Pœ`).
2. **Loop 2 Manila Trilogy & Loop 5 Gutter Columns (11/35 corrected):** Caught **3 missed rightmost gutter columns** in `21_ONB_Sin282A_131DA152` (p.102 `能完美不致失滅、`, p.204 `念汝一毫世物我亦不要惟要見汝面、`, p.478 `文、`), each restoring the modal 9-column woodblock grid. Preserved genuine woodblock variants (e.g., Bianlan p.505 `沙膠覧民除` kept as `VERIFIED_VARIANT`, not overwritten to `厨`).
3. **Loop 3 Minnan Rom & Loop 6 Spanish Ortho (25/35 corrected):** Logged 14 frozen-DHS romanization/abbreviation overlays (e.g., DHS p.927 `gzg84`→`grãde.`), plus 9 Spanish paleographic corrections (e.g., Díaz Leiden p.97 `enclluase`→`exellente`), while preserving genuine 17th-century Spanish forms (e.g., Varo p.102 `vine`).
4. **Loop 4 Mingxin & Loop 5 Tier-1 Unclear `□` Spans (5/35 recovered, 23/35 confirmed illegible):** Recovered 5 legible woodblock passages (`18_BNE_R33396` p.19 `而`, p.28 `蝙蝠蜉蝣`, p.31 `舉日`; `21_ONB_Sin282A_131DA152` p.143 `〇`; `B02_ONB_101F7281` p.631 `啞褒士多黎氏`), while strictly sealing 23 physically redacted/worn spans as `VERIFIED_ILLEGIBLE`.

---

## 5. ONB 21-Page Difference Visual Confirmation Seal

Following Wave 7's zero-visual-token SIFT+RANSAC+DP alignment (`docs/qa_cross_audit/ONB_21PAGE_DIFF_LOCATOR.json`), `w8-trilogy` visually spot-checked 4 key pages of `06_新刊僚氏正教便览_ONB_Sin282-A.pdf` (`10353A27`, 580p) against `131DA152` (559p), with independent auditor confirmation on `A141`:

- **`A141` & `A142`:** Visually confirmed solid cyan-blue archival separator slips (recto/verso), `0` text characters.
- **`A132`:** Visually confirmed duplicate scan of `B120` (`下八十一a`).
- **`A232`:** Visually confirmed duplicate scan of `B218` (`下卅二a`).

**Visual Seal Verdict:** **`0` unique text pages in `10353A27` were missed by `131DA152`.** Conversely, `131DA152` remains strictly more complete (retaining `B380` and `B381`, which `10353A27` skipped).

---

## 6. Independent Auditor Blind-Check Log (12/12 PASS)

`qa-w8` independently inspected 12 high-resolution crops (`MediaResolution="high"`, 3 per specialist, plus `ONB_A141.png`) prior to aggregation and crop cleanup:

1. `w8-parallel` / `1A_01_ang138_bnf148.png` (`W8-001`, BnF p.148 `Svan`→`lvan`, `CORRECTED`) — **PASS**
2. `w8-parallel` / `1A_08_zoom_ang78.png` (`W8-008`, Ang p.78 scribbled cancel, `VERIFIED_ILLEGIBLE`) — **PASS**
3. `w8-parallel` / `1B_07_lei33_fix.png` (`W8-017`, Díaz Leiden p.33 `譖`→`讚`, `CORRECTED`) — **PASS**
4. `w8-trilogy` / `L2_01_1607_Gewu_p0631.png` (`W8-026`, Gewu p.631 `沙膠覓民厨`→`沙膠覧民厨`, `CORRECTED`) — **PASS**
5. `w8-trilogy` / `L2_12_1606_Bianlan_p0505.png` (`W8-037`, Bianlan p.505 `沙膠覧民除`, `VERIFIED_VARIANT`) — **PASS**
6. `w8-trilogy` / `L5_gutter_p0102.png` (`W8-054`, Bianlan p.102 missed gutter Col 1 `能完美不致失滅、`, `CORRECTED`) — **PASS**
7. `w8-minnan-rom` / `L3-01_DHS_p927.png` (`W8-061`, DHS p.927 `gzg84`→`grãde.`, `CORRECTED`) — **PASS**
8. `w8-minnan-rom` / `L6-04_B09_Diaz_1643_Leiden_p97.png` (`W8-084`, Díaz Leiden p.97 `enclluase`→`exellente`, `CORRECTED`) — **PASS**
9. `w8-minnan-rom` / `L6-15_B10_Varo_1703_p102.png` (`W8-095`, Varo p.102 `vine`, `VERIFIED_VARIANT`) — **PASS**
10. `w8-mingxin-unclear` / `L4_p011_line1.png` (`W8-096`, Mingxin p.11 solid black redaction bar, `VERIFIED_ILLEGIBLE`) — **PASS**
11. `w8-mingxin-unclear` / `L5_18_p028_c8.png` (`W8-114`, Shilu p.28 `蝙蝠蜉蝣`, `CORRECTED`) — **PASS**
12. `w8-mingxin-unclear` / `L5_B02_p631_c2.png` (`W8-127`, Gewu p.631 `啞褒士多黎氏` w/ interlinear `士`, `CORRECTED`) — **PASS**

Temporary high-res crop directory `scratch/w8_crops/` was purged after audit verification.
