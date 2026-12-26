# Phase 2 Complete Diplomatic Transcription Delivery: HAB `Cod. Guelf. 91.2 Extrav.` (All 14 Volumes / 461 Pages)

- **Source Group**: Book 3 / Group 2 — Herzog August Bibliothek (HAB Wolfenbüttel) `Cod. Guelf. 91.2 Extrav.` (《奧古斯特公爵圖書館菲律賓唐人手稿》, early 17th-century Manila / Moluccas / Cebu / Oton overseas Minnan Chinese manuscripts, upgraded to lossless HAB `max/` 300 dpi scans)
- **Full Track 2 Scope**: **14 / 14 volumes**, **461 / 461 physical PDF pages** (0 gaps, 0 duplicates, 100% valid JSON, 0 placeholders, strictly UTF-8 LF-only `cr=0` without BOM)
- **P-04 Boundary Compliance**: Strict 100% adherence (`0` occurrences of DHS `source_M` / `source_R` or synthetic Romanization/Tâi-lô/IPA layers). All Chinese-character phonetic glosses (`phonetic_hanzi`) in Vol 01, Vol 12, Vol 13, and Vol 14 are transcribed diplomatically in Layer 1, with Spanish/Tagalog/Japanese/Malay cognate hints isolated in `external_gloss_note` / `notes`.
- **Previously Committed Batch A Reference**: Detailed phonetic & paleographic notes for Vol 12, Vol 01, and Vol 04 remain in [HAB_VOL12_01_04_SUMMARY.md](HAB_VOL12_01_04_SUMMARY.md) (untouched).

---

## 1. Final Deliverable Inventory & SHA-256 Verification Table

> Note: Raw shard files (`_part_*.jsonl`) remain in `literature/workspace_p2_hab/` untouched for provenance/audit and are omitted from final git commits; only the 5 merged `diplomatic_*.jsonl` files and summary markdowns constitute the final delivery set.

| Deliverable (`literature/workspace_p2_hab/`) | Volumes Covered | Pages / Lines | Diplomatic Hanzi Lines | Bilingual / Glossary Entries | Unclear Spans | Bytes | Hygiene | SHA-256 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `diplomatic_vol12_huabu.jsonl` | Vol 12 (`14_HAB_91.2_Extrav_12`) | 28 | 227 | 790 | 17 | 155,562 | UTF-8, LF-only (`cr=0`), no BOM | `ae8fda91eb12e07de01823abaabe20af3026ec1a3bad5aec41c28977c5a7a915` |
| `diplomatic_vol01_vol04.jsonl` | Vol 01, Vol 04 (`03`, `06`) | 34 | 233 | 72 | 145 | 50,650 | UTF-8, LF-only (`cr=0`), no BOM | `1cc36de1bc3c249b008a7770aa4de748697f2eccec7961c134492680f1477417` |
| `diplomatic_vol02_03_05_06.jsonl` | Vol 02, Vol 03, Vol 05, Vol 06 (`04`, `05`, `07`, `08`) | 142 | 1,119 | 0 | 116 | 131,961 | UTF-8, LF-only (`cr=0`), no BOM | `70d0832c204aaf15a7c1d846f4aec954c1b7f03999e1179ef943e37b33361111` |
| `diplomatic_vol07_to_11_14.jsonl` | Vol 07–11, Vol 14 (`09`–`13`, `16`) | 89 | 250 | 45 | 56 | 62,403 | UTF-8, LF-only (`cr=0`), no BOM | `1831ee269153f4a4b2633bdd5a358daa6d8efe88a283ac6bca3bbd3d4a22a681` |
| `diplomatic_vol13.jsonl` | Vol 13 (`15_HAB_91.2_Extrav_13`) | 168 | 896 | 1,253 | 323 | 196,655 | UTF-8, LF-only (`cr=0`), no BOM | `2b15edf7c19dc36b9e4dd0d80c89b1e34a35f8d87df6499be134984d1f84a743` |
| **Total (All 14 Volumes)** | **Vol 01 – Vol 14 (`03`–`16`)** | **461** | **2,725** | **2,160** | **657** | **597,231** | **100% valid JSON, 0 gaps, 0 dupes, P-04 clean** | — |

---

## 2. Per-Volume Quantitative Rollup & Content Synopsis

| Vol | `source_id` | Target File | Pages | Hanzi Lines | Glossary / Bilingual Entries | Unclear Spans | Primary Contents |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| 01 | `03_HAB_91.2_Extrav_01` | `diplomatic_vol01_vol04.jsonl` | 23 | 209 | 72 | 142 | 《利數簿》 merchant ledgers (`f.1v–15r`), loose Hokkien–Spanish glossary (`f.1r`, `2v`), 19-entry Minnan–Japanese glossary (`f.8v`), Latin/Dutch archival note (`f.3r`) |
| 02 | `04_HAB_91.2_Extrav_02` | `diplomatic_vol02_03_05_06.jsonl` | 34 | 155 | 0 | 26 | Commercial sugar & textile ledgers (`f.16r–42v`: `白糖`, `夏布`, `北布`, `青長布`, `乂` shorthand) |
| 03 | `05_HAB_91.2_Extrav_03` | `diplomatic_vol02_03_05_06.jsonl` | 20 | 97 | 0 | 5 | Cloth & silk partnership valuation ledger (`f.43r–53v`: `連青`, `北白布`, `家機布`, `官布`, `烏被`) |
| 04 | `06_HAB_91.2_Extrav_04` | `diplomatic_vol01_vol04.jsonl` | 11 | 24 | 0 | 3 | Two overseas Hokkien letters (`f.54r–57v`): Chen Qisheng from Moluccas (`米鹿国`) to Oton (`惡党`, VOC `紅毛赤鬚番` anchor) & Hu Xuan from Cebu (`霧`) |
| 05 | `07_HAB_91.2_Extrav_05` | `diplomatic_vol02_03_05_06.jsonl` | 43 | 33 | 0 | 11 | Remittance & royal-tax / customs ledger (`f.58r–92v`, 180° inverted written spreads: `報王餉`, `納王錢`, `送風`) + European archival note + 32 blank leaves |
| 06 | `08_HAB_91.2_Extrav_06` | `diplomatic_vol02_03_05_06.jsonl` | 45 | 834 | 0 | 74 | Dense 32-spread commercial account ledger (`f.93r–130v`), highest Hanzi line density among the HAB ledger volumes |
| 07 | `09_HAB_91.2_Extrav_07` | `diplomatic_vol07_to_11_14.jsonl` | 24 | 37 | 0 | 14 | Cover title + sparse merchant account ledger (`f.131r–147v`) with 14 blank spreads |
| 08 | `10_HAB_91.2_Extrav_08` | `diplomatic_vol07_to_11_14.jsonl` | 17 | 59 | 0 | 24 | 90° CCW rotated commercial account ledger (`f.148r–156v`: `三叔數`, cloth & silver settlements) |
| 09 | `11_HAB_91.2_Extrav_09` | `diplomatic_vol07_to_11_14.jsonl` | 12 | 32 | 0 | 2 | Two 180° inverted overseas Hokkien letters (`f.157r–161v`), including a Luzon (`呂宋`) merchant letter mentioning Haicang (`海滄黃立渠`) and Moluccas (`米落`) |
| 10 | `12_HAB_91.2_Extrav_10` | `diplomatic_vol07_to_11_14.jsonl` | 14 | 59 | 0 | 7 | Raw-silk (`系`) and powder (`粉`) purchase & weight ledger (`f.162r–168v`, 0° upright) |
| 11 | `13_HAB_91.2_Extrav_11` | `diplomatic_vol07_to_11_14.jsonl` | 12 | 11 | 0 | 4 | Pocket ledger (`f.169r–173v`, 1 written rear leaf `f.173v` recording cloth withdrawals with `[勾銷]` marks) |
| 12 | `14_HAB_91.2_Extrav_12` | `diplomatic_vol12_huabu.jsonl` | 28 | 227 | 790 | 17 | 《佛郎机化人話簿》 (`f.174r–194v`): 12 thematic Hokkien–Spanish glossary sections + 49 commercial dialogues + envelope to Manila Capitán Yangshi |
| 13 | `15_HAB_91.2_Extrav_13` | `diplomatic_vol13.jsonl` | 168 | 896 | 1,253 | 323 | Massive bilingual/phonetic miscellany (`f.195r–277v`): continuous Minnan phonetic transcriptions of Spanish texts (`180°` inverted) + extensive 90° CCW Hokkien–Spanish bilingual glossaries & phrasebooks + `經驗方` medical recipes (`p161`) |
| 14 | `16_HAB_91.2_Extrav_14` | `diplomatic_vol07_to_11_14.jsonl` | 10 | 52 | 45 | 5 | Body-part & numeral contact glossary (`f.277r`: 45 entries, e.g. `頭 何老`, `面 木巧`, `耳 里牙`) + two printed woodblock medical leaves (`f.278r`, `f.279r`: 《診要經終篇》/《疾診尺篇》) |
| **Total** | **14 volumes** | **5 JSONL files** | **461** | **2,725** | **2,160** | **657** | **Complete `Cod. Guelf. 91.2 Extrav.` diplomatic corpus** |

---

## 3. QA Audit Receipts & Verification Summary

- **Batch A (Vol 12, Vol 01, Vol 04 — 62 pages)**: High-resolution 300 dpi visual transcription & cross-part glyph harmonization (`朥` vs `勝`, `寺`, Latin slip `exercitia`, Vol 01 `f.8v` Minnan–Japanese glossary); previously verified and committed.
- **Wave 0 Mechanical Breakpoint Check (`prep-wave0`)**: Vol 03 (`20p`), Vol 05 (`43p`), and Vol 07–11 + Vol 14 (`89p`) = `152p` passed 100% JSON validity, exact page coverage, 0 duplicates, 0 gaps, and 0 placeholders.
- **Independent Visual Blind Spot-Check QA (`qa-wave1` & `qa-wave2`)**: All newly transcribed Wave 1–3 HAB shards — Vol 02 (`_part_vol02_01_17.jsonl`, `_part_vol02_18_34.jsonl`), Vol 06 (`_part_vol06_01_22.jsonl`, `_part_vol06_23_45.jsonl`), and all 8 shards of Vol 13 (`_part_vol13_001_024.jsonl` through `_part_vol13_157_168.jsonl`) — passed independent `qa-wave1` / `qa-wave2` review with **`QA_PASS`** status (0 structural defects, LF-only UTF-8, blind spot-check divergence strictly within **0–5%**, e.g. `hab-v13-w1` ~0–1%, `hab-v13-w3` ~1–3%, `hab-v13-w6` ~1–2%).
- **Final 14-Volume Cross-Check (`merge-hab`)**:
  - Exact page coverage: **461 / 461** across all 14 `source_id`s (`03_HAB_91.2_Extrav_01` through `16_HAB_91.2_Extrav_14`), strictly sorted by `(source_id, pdf_page)`.
  - Structural integrity: **0** JSON parse errors, **0** missing pages, **0** duplicate `(source_id, pdf_page)` pairs, **0** placeholders (note: 2 occurrences of Spanish *todo* in glosses verified non-placeholder), **0** P-04 boundary violations.
  - File hygiene: All 5 `diplomatic_*.jsonl` files and this summary verified strictly UTF-8, LF-only (`cr=0`), no BOM.
