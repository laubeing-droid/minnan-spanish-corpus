# ÖNB Sin. 282 21-Page Diff Locator (`10353A27` 580p vs `131DA152` 559p)

## Executive Verdict

- **`CANDIDATE_UNIQUE_TEXT_PAGE` in `10353A27`**: **`0` pages (`[]`)** — **NO Wave 8 visual inspection required.**
- **Exact Reconciliation (`580 - 559 = +21`)**:
  - **553** monotonically aligned 1:1 physical pages (550/553 matched with **50–208** SIFT RANSAC affine inliers; median **162**; the only 3 pairs below 50 inliers are blank flyleaves `A5↔B9`, `A575↔B555`, `A576↔B556`).
  - **1** out-of-order 1:1 physical match: `A580` (`10353A27` back cover at end) ↔ `B4` (`131DA152` `back_cover` placed at front). Total shared physical pages = **554**.
  - **`+24` `DUPLICATE_SCAN`** pages in `10353A27` (3 scanner operator backtracking/re-scan blocks: `A131` + `A132–A140` + `A143–A148` [16p], `A232–A235` [4p], `A244–A247` [4p]; every single one verified with **190–242** self-SIFT inliers against another `10353A27` page AND **123–196** cross-SIFT inliers against `131DA152`).
  - **`+2` `BLANK_OR_FLYLEAF`** pages in `10353A27`: `A141–A142` (recto & verso of a solid cyan-blue archival separator slip inserted mid-batch; `RGB ≈ (15, 113, 157)`, `sat ≈ 0.90`, `ink_density = 0.000`, `edge_energy = 0.74–0.82`).
  - **`-3` `BINDING_OR_COLORBAR`** pages unique to `131DA152`: `B1–B2` (ÖNB TE263 calibration color charts) and `B5` (leather spine).
  - **`-2` `UNIQUE_TEXT_IN_131DA152_MISSING_FROM_10353A27`**: **`B380`** (`上八十（左下铅笔185)）`) and **`B381`** (`上七十九（右下铅笔186）`) — `10353A27` **skipped** this physical opening (jumping directly from `A401 = B379` to `A402 = B382`; high-res SIFT confirms `≤ 6` inliers anywhere in `10353A27`).
  - **Check**: `+24 + 2 - 3 - 2 = +21` (`580 - 559 = 21`). **`131DA152` (559p) is strictly more complete than `10353A27` (580p).**

## Contiguous Monotonic Alignment Segments

| # | `10353A27` Range | `131DA152` Range | Pages | Offset (`A - B`) | `131DA152` Folio Span |
|---:|:---|:---|---:|---:|:---|
| 1 | `A1–A1` | `B3–B3` | 1 | -2 | `front_cover` → `front_cover` |
| 2 | `A2–A130` | `B6–B134` | 129 | -4 | `front_pastedown` → `下七十四（左下铅笔62)）` |
| 3 | `A149–A231` | `B135–B217` | 83 | +14 | `下七十三（右下铅笔63）` → `下卅二b (104)` |
| 4 | `A236–A243` | `B218–B225` | 8 | +18 | `下卅二a (104))` → `下廿八b (108)` |
| 5 | `A248–A401` | `B226–B379` | 154 | +22 | `下廿八b (pencil 108v)` → `上八十（右下铅笔185）` |
| 6 | `A402–A579` | `B382–B559` | 178 | +20 | `上七十九（左下铅笔186)）` → `back_pastedown` |

## All 27 Monotonic-Unmatched Pages in `10353A27` (580p)

| `10353A27` Page | Classification | Block | Duplicate of `A` (inliers) | Global `131DA152` Match (inliers) | `131DA152` Folio | Ink / Edge / Sat |
|---:|:---|:---|:---|:---|:---|:---|
| `A131` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A149` (218) | `B135` (160) | `下七十三（右下铅笔63）` | `ink=0.192`, `edge=20.06`, `sat=0.41` |
| `A132` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A116` (242) | `B120` (154) | `下八十一a` | `ink=0.262`, `edge=24.06`, `sat=0.43` |
| `A133` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A117` (212) | `B121` (146) | `下八十b` | `ink=0.250`, `edge=22.38`, `sat=0.43` |
| `A134` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A118` (227) | `B122` (156) | `下八十a` | `ink=0.215`, `edge=21.00`, `sat=0.43` |
| `A135` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A119` (218) | `B123` (123) | `下七十九b` | `ink=0.161`, `edge=16.50`, `sat=0.42` |
| `A136` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A120` (236) | `B124` (177) | `下七十九a` | `ink=0.236`, `edge=21.95`, `sat=0.42` |
| `A137` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A121` (236) | `B125` (155) | `下七十八b` | `ink=0.207`, `edge=19.28`, `sat=0.43` |
| `A138` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A122` (213) | `B126` (154) | `下七十八（左下铅笔58)）` | `ink=0.215`, `edge=20.81`, `sat=0.41` |
| `A139` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A123` (224) | `B127` (158) | `下七十七（右下铅笔59）` | `ink=0.207`, `edge=20.28`, `sat=0.42` |
| `A140` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A124` (207) | `B128` (138) | `下七十七（左下铅笔59)）` | `ink=0.189`, `edge=19.52`, `sat=0.37` |
| `A141` | `BLANK_OR_FLYLEAF` | DUP_BLOCK_1 (A131-A148) | — | — | — (archival blue slip) | `ink=0.000`, `edge=0.82`, `sat=0.90` |
| `A142` | `BLANK_OR_FLYLEAF` | DUP_BLOCK_1 (A131-A148) | — | — | — (archival blue slip) | `ink=0.000`, `edge=0.74`, `sat=0.91` |
| `A143` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A125` (225) | `B129` (163) | `下七十六（右下铅笔60）` | `ink=0.218`, `edge=20.26`, `sat=0.33` |
| `A144` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A126` (216) | `B130` (126) | `下七十六（左下铅笔60)）` | `ink=0.155`, `edge=18.26`, `sat=0.41` |
| `A145` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A127` (238) | `B131` (179) | `下七十五（右下铅笔61）` | `ink=0.203`, `edge=20.24`, `sat=0.40` |
| `A146` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A128` (209) | `B132` (160) | `下七十五（左下铅笔61)）` | `ink=0.216`, `edge=20.13`, `sat=0.42` |
| `A147` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A129` (208) | `B133` (128) | `下七十四（右下铅笔62）` | `ink=0.241`, `edge=21.94`, `sat=0.44` |
| `A148` | `DUPLICATE_SCAN` | DUP_BLOCK_1 (A131-A148) | `A130` (230) | `B134` (132) | `下七十四（左下铅笔62)）` | `ink=0.208`, `edge=22.14`, `sat=0.41` |
| `A232` | `DUPLICATE_SCAN` | DUP_BLOCK_2 (A232-A235) | `A236` (212) | `B218` (155) | `下卅二a (104))` | `ink=0.247`, `edge=20.65`, `sat=0.39` |
| `A233` | `DUPLICATE_SCAN` | DUP_BLOCK_2 (A232-A235) | `A237` (219) | `B219` (161) | `下卅一b (105)` | `ink=0.198`, `edge=17.82`, `sat=0.39` |
| `A234` | `DUPLICATE_SCAN` | DUP_BLOCK_2 (A232-A235) | `A230` (190) | `B216` (157) | `下卅三a (103))` | `ink=0.226`, `edge=22.98`, `sat=0.40` |
| `A235` | `DUPLICATE_SCAN` | DUP_BLOCK_2 (A232-A235) | `A231` (208) | `B217` (133) | `下卅二b (104)` | `ink=0.172`, `edge=19.09`, `sat=0.40` |
| `A244` | `DUPLICATE_SCAN` | DUP_BLOCK_3 (A244-A247) | `A248` (193) | `B226` (173) | `下廿八b (pencil 108v)` | `ink=0.213`, `edge=20.02`, `sat=0.38` |
| `A245` | `DUPLICATE_SCAN` | DUP_BLOCK_3 (A244-A247) | `A249` (221) | `B227` (158) | `下廿七a (pencil 109)` | `ink=0.244`, `edge=22.53`, `sat=0.39` |
| `A246` | `DUPLICATE_SCAN` | DUP_BLOCK_3 (A244-A247) | `A250` (234) | `B228` (196) | `下廿七b (pencil 109v)` | `ink=0.240`, `edge=20.13`, `sat=0.39` |
| `A247` | `DUPLICATE_SCAN` | DUP_BLOCK_3 (A244-A247) | `A251` (220) | `B229` (176) | `下廿六a (pencil 110)` | `ink=0.257`, `edge=20.80`, `sat=0.39` |
| `A580` | `BINDING_OR_COLORBAR` | BACK_COVER_REORDERED | — | `B4` (24) | `back_cover` | `ink=0.000`, `edge=2.56`, `sat=0.86` |

## All 6 Monotonic-Unmatched Pages in `131DA152` (559p)

| `131DA152` Page | Classification | Section Type | Folio Label | Notes |
|---:|:---|:---|:---|:---|
| `B1` | `BINDING_OR_COLORBAR` | `calibration_color_chart` | `上廿四（校准尺拍摄页，左下铅笔241）` | ÖNB TE263 scan calibration color chart placed over folio; absent from 10353A27. |
| `B2` | `BINDING_OR_COLORBAR` | `calibration_color_chart` | `上廿三（校准尺拍摄页，右下铅笔242）` | ÖNB TE263 scan calibration color chart placed over folio; absent from 10353A27. |
| `B4` | `BINDING_OR_COLORBAR` | `back_cover` | `back_cover` | Back cover placed at front of 131DA152; corresponds out-of-order to 10353A27 p.580. |
| `B5` | `BINDING_OR_COLORBAR` | `spine` | `spine` | Gilt-tooled leather spine; not scanned in 10353A27. |
| `B380` | `UNIQUE_TEXT_IN_131DA152_MISSING_FROM_10353A27` | `hanzi_woodblock_body` | `上八十（左下铅笔185)）` | Full woodblock text page present in 131DA152 (上八十（左下铅笔185)）, 9 cols) but SKIPPED during 10353A27 scanning (10353A27 jumps directly from p.401=B379 to p.402=B382; high-res SIFT max inliers anywhere in 10353A27 <= 6). |
| `B381` | `UNIQUE_TEXT_IN_131DA152_MISSING_FROM_10353A27` | `hanzi_woodblock_body` | `上七十九（右下铅笔186）` | Full woodblock text page present in 131DA152 (上七十九（右下铅笔186）, 9 cols) but SKIPPED during 10353A27 scanning (10353A27 jumps directly from p.401=B379 to p.402=B382; high-res SIFT max inliers anywhere in 10353A27 <= 6). |

## Classification Totals (`10353A27` Unmatched)

- `DUPLICATE_SCAN`: **24**
- `BLANK_OR_FLYLEAF`: **2** (`A141`, `A142`)
- `BINDING_OR_COLORBAR`: **1** (`A580` ↔ out-of-order `B4`)
- `CANDIDATE_UNIQUE_TEXT_PAGE`: **0** (`[]`)

## Method & Reproducibility

- **Zero-visual-token engineering**: No images were read with vision; all comparisons used PyMuPDF (`fitz`) grayscale/RGB rasters, Pillow thumbnails/profiles, and OpenCV SIFT (`nfeatures=350`, CLAHE, 480px) + RANSAC `estimateAffinePartial2D` + monotonic Needleman-Wunsch DP.
- **Why SIFT+RANSAC was essential**: `131DA152` scans include wide black scanner-bed margins (`bdark ≈ 0.45–0.52`, aspect `0.68`) whereas `10353A27` is tightly cropped to the woodblock frame (`aspect ≈ 0.75`, ~1.35× zoom + slight skew). SIFT+RANSAC affine matching is invariant to crop, scale, skew, and illumination, separating true matches (median **162** inliers) from non-matches (`≤ 8` inliers) by >20×.
