# Deliverables Master Catalog (2026-12-26)

**Corpus Scope:** 18 Sealed Books (1592–1838) — DHS + 7 Phase 2 Core Works (22-Source Baseline) + 10 Wave 5/6 Extended Works  
**Total Sealed Pages:** `5,691` pages across `1,129` committed diplomatic files (`23,292,855` bytes)  
**Total Indexed Records:** `106,756` searchable records (`411,525` CJK characters; `4,299,914` total diplomatic characters)  
**Wave 8 Non-Destructive Overlay:** `130` audited patches (`62 CORRECTED` / `44 VERIFIED_VARIANT` / `24 VERIFIED_ILLEGIBLE`; `129` overlaid records)  
**L12 Copyright & Hygiene Compliance:** 100% read-only over committed diplomatic JSON/JSONL files; zero raw/frozen files mutated; strictly UTF-8 LF-only (`cr=0`).

---

## 1. Master Table of All 18 Sealed Books (1592–1838)

| # | Book ID | Phase | Year | Pages | Records | CJK Chars | Total Chars | QA Audit Receipt | Wave 8 Overlays | Manifest Content SHA-256 |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| 1 | `01_DHS_Hispanico_Sinicum` | Phase 1 (M1/M2 Sealed) | c. 1626-1642 | 1,103 | 21,235 | 70,363 | 1,199,048 | M2 Gate PASS (`1,103/1,103`); Ink QA v1.2–1.3 | 14 (`C:14 / V:0 / I:0`) | `3e2029497faee8273138b813b503da65199069a7b8fb971810748ccca3bd84d7` |
| 2 | `02_UB_Ms1027` | Phase 2 (Core 22-Source) | c. 1620 | 122 | 1,370 | 6,622 | 96,811 | QA_PASS (3 sealed parts, 122/122p) | 1 (`C:0 / V:1 / I:0`) | `ea6c10c1926ac2bb8bcd8ea4c27fa6b51ae9a9dde106e539477dffd8c17bf62c` |
| 3 | `22_AUST_Tomo211` | Phase 2 (Core 22-Source) | c. 1716-1720 | 10 | 555 | 785 | 33,986 | QA_PASS (10/10p; catechism/grammar attribution corrected) | 2 (`C:0 / V:2 / I:0`) | `32138f57ff9cf1dac70138ca1809e065a244aab9946a453b5cb07976190682bf` |
| 4 | `20_Angelica_Ms60` | Phase 2 (Core 22-Source) | 1604 | 169 | 1,077 | 1,954 | 24,827 | QA_PASS (3 sealed parts, 169/169p) | 9 (`C:4 / V:4 / I:1`) | `f12d5f9bbe1d24c5257a417d2fb503b6efa240d4965b16a8f6cf94ce5ab1e6c7` |
| 5 | `19_BnF_Chinois9276` | Phase 2 (Core 22-Source) | 1604 | 178 | 1,039 | 0 | 20,072 | QA_PASS (2 sealed parts, 178/178p) | 3 (`C:3 / V:0 / I:0`) | `1cf692123b28240dae05f47c4651eeb7e4823986c084f7a3a823fe52cdd39d71` |
| 6 | `HAB_14vols` | Phase 2 (Core 22-Source) | c. 1600-1620s | 461 | 4,885 | 55,726 | 114,324 | QA_PASS (`qa-wave1`/`qa-wave2`, 0–5% div., 14 vols / 461p) | 0 | `09280091fb0ed933f427bf78d79a97d9f8de1c0b6d84a34cdbc022af2b873c8e` |
| 7 | `18_BNE_R33396` | Phase 2 (Core 22-Source) | 1593 | 164 | 1,748 | 26,598 | 31,114 | QA_PASS (`qa-wave1`, 0–1% div., 11 shards / 164p) | 12 (`C:3 / V:5 / I:4`) | `a0a4039faf3f72b642c6368c484a002a6100efd365067ef9a54e1da030fa574f` |
| 8 | `17_BNE_MSS6040` | Phase 2 (Core 22-Source) | c. 1592 | 315 | 4,122 | 18,498 | 181,641 | QA_PASS (`qa-wave1`/`qa-wave2`, 0–0.1% div., 14 shards / 315p) | 17 (`C:0 / V:6 / I:11`) | `e1e06bbc8635d555f0e9d89bdaee36f9232757f429a0ff890b962e96389293a1` |
| 9 | `21_ONB_Sin282A_131DA152` | Phase 2 (Core 22-Source) | 1606 | 559 | 5,201 | 70,316 | 81,134 | QA_PASS (`qa-wave1–3`, 0–2% div., 23 shards / 559p) | 24 (`C:9 / V:10 / I:5`) | `82cfa388b43b77a5db93b4044dc73dd1fd3538abebd796dbe7cea6f5953d77d5` |
| 10 | `B02_ONB_101F7281` | Wave 5 Extended | 1607 | 677 | 6,273 | 121,129 | 148,425 | QA_PASS (`qa-w5-2`/`qa-w5-3`, 0–1.7% div., 28 shards / 677p) | 19 (`C:4 / V:12 / I:3`) | `58d9ef5468b4e2c94b68184066e4f7e78fcf9bb912a997272aec8268a304f9ac` |
| 11 | `B05_AUST_Tomo214Bis` | Wave 5 Extended | 17th-19th c. | 10 | 476 | 0 | 10,743 | QA_PASS (`qa-w5-1`, <1% div., 10/10p) | 1 (`C:1 / V:0 / I:0`) | `f4c31b1c018c7fad9ebcf352b814461734febe923729482f66162eef7aa00f1d` |
| 12 | `B06_AUST_Tomo216` | Wave 5 Extended | 17th-19th c. | 20 | 2,006 | 0 | 25,889 | QA_PASS (`qa-w5-1`, <1% div., 20/20p) | 1 (`C:0 / V:1 / I:0`) | `6535d7983331a1bdb5ea78c908b38a969db7e92e6da38744f10d32b35408b6d1` |
| 13 | `B08_Bayer_1730_v1` | Wave 6 Extended | 1730 | 402 | 11,729 | 1,546 | 363,335 | QA_PASS (`qa-w6-4`/`qa-w6-5`, 0–1% div., 17 shards / 402p) | 0 | `d4672278b6157a4abd1d09eb06e5d32c987d6cf4b9e428c1f0ba8207c4ac36c0` |
| 14 | `B08_Bayer_1730_v2` | Wave 6 Extended | 1730 | 410 | 11,602 | 3,709 | 277,369 | QA_PASS (`qa-w6-4`/`qa-w6-5`, 0–1% div., 17 shards / 410p) | 0 | `744c7c29286cf0337f61a5ca23097d7942d12341bf8653b28c83eb1262baf8fb` |
| 15 | `B09_Diaz_1643_Leiden` | Wave 6 Extended | 1643 | 251 | 14,582 | 26,843 | 719,105 | QA_PASS (`qa-w6-1`, 0–1% div., 11 shards / 251p) | 17 (`C:17 / V:0 / I:0`) | `6f242c668c324a52d6bc3a2bad9d673339af14efd98ebea6d517d3745ed5230d` |
| 16 | `B09_Diaz_1643_SBB` | Wave 6 Extended | 1643 | 612 | 7,179 | 7,277 | 566,351 | QA_PASS (`qa-w6-2`/`qa-w6-3`, 0–1% div., 25 shards / 612p) | 7 (`C:6 / V:1 / I:0`) | `5ec3e01adba62b4c3054c1f21f9c51c2885a44123d2ecee1f73d8edccfa6505a` |
| 17 | `B10_Varo_1703` | Wave 6 Extended | 1703 | 147 | 7,110 | 159 | 273,080 | QA_PASS (`qa-w6-1`, 0–0.5% div., 6 shards / 147p) | 2 (`C:0 / V:2 / I:0`) | `e14d128406fd0621863ebcbbea73293950da2e9eafeca9c9931faa94b1241549` |
| 18 | `B12_Dyer_1838` | Wave 5 Extended | 1838 | 81 | 4,567 | 0 | 132,660 | QA_PASS (`qa-w5-1`, <1% div., 4 shards / 81p) | 1 (`C:1 / V:0 / I:0`) | `4326e75ae9eb0fa2fc1f452ed21db1f8600f96181eaebc9a86fb300f4b2c1e3f` |
| **Σ** | **18 Books** | **Phase 1 + Phase 2 + Wave 5/6** | **1592–1838** | **5,691** | **106,756** | **411,525** | **4,299,914** | **100% QA_PASS** | **130 (`C:62 / V:44 / I:24`)** | — |

> **Note on Page Totals:** The 18-book corpus totals **5,691** indexed physical pages (`1,103` DHS Phase 1 + `1,978` Phase 2 core + `2,610` Wave 5/6 extended). During the 2026-12-26 Wave 1–6 Mega-Swarm sprint alone, **~4,047** new physical pages were transcribed, independently blind-QA'd, and sealed across Phase 2 remaining books and the 10 Wave 5/6 extended volumes.

---

## 2. Exact Per-File SHA-256 Registry (All 18 Sealed Books)

| Book ID | Committed Diplomatic File(s) | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `01_DHS_Hispanico_Sinicum` | `literature/workspace_m2_dhs834/blind_read_p*.json (1103 files)` | 15,249,500 | `3e2029497faee8273138b813b503da65199069a7b8fb971810748ccca3bd84d7` |
| `02_UB_Ms1027` | `literature/workspace_p2_ub1027/diplomatic_p0001_0041.jsonl` | 80,518 | `089f7cd4c1d1f745075a2fa275a340d6f3b4179580524c08ec572bee7edb28e4` |
| `02_UB_Ms1027` | `literature/workspace_p2_ub1027/diplomatic_p0042_0082.jsonl` | 182,285 | `a02b6ccd6849e68297fe5a554e63b31e10ef102546952be0054b9536826a0db6` |
| `02_UB_Ms1027` | `literature/workspace_p2_ub1027/diplomatic_p0083_0122.jsonl` | 48,688 | `5c9963bbdad26e029967a20818bd5294d09e1fc183464e527a618e7f07b7a814` |
| `22_AUST_Tomo211` | `literature/workspace_p2_aust211/diplomatic_p0001_0010.jsonl` | 58,183 | `82e32df57491f87118be6755b143a3f40109a8cec668cdd864f4528ebad8b7f0` |
| `20_Angelica_Ms60` | `literature/workspace_p2_angelica60/diplomatic_p0001_0060.jsonl` | 82,030 | `e18341648ca7291372e454e4565faa94374c7093f6cbb8bae5472b08f7b93043` |
| `20_Angelica_Ms60` | `literature/workspace_p2_angelica60/diplomatic_p0061_0115.jsonl` | 64,824 | `192f9bbca9e0e8dfd55d39820fa8e198cc2512e8e360d8efbdce3035fd31a988` |
| `20_Angelica_Ms60` | `literature/workspace_p2_angelica60/diplomatic_p0116_0169.jsonl` | 58,427 | `b059c94849a272735e6192c9d1c4aea17b8be06affdf89e773f2c48109e70a20` |
| `19_BnF_Chinois9276` | `literature/workspace_p2_bnf9276/diplomatic_p0001_0089.jsonl` | 100,556 | `30dbb522a87b07378f42c1e578f35ee9f23d1499dc22d7ea871f2d9a30773cbf` |
| `19_BnF_Chinois9276` | `literature/workspace_p2_bnf9276/diplomatic_p0090_0178.jsonl` | 76,876 | `e8415b837230683ce045d3c9ab0d1a004c1b15a36477011e7ee3bf525bbf1ff6` |
| `HAB_14vols` | `literature/workspace_p2_hab/diplomatic_vol01_vol04.jsonl` | 50,650 | `1cc36de1bc3c249b008a7770aa4de748697f2eccec7961c134492680f1477417` |
| `HAB_14vols` | `literature/workspace_p2_hab/diplomatic_vol02_03_05_06.jsonl` | 131,961 | `70d0832c204aaf15a7c1d846f4aec954c1b7f03999e1179ef943e37b33361111` |
| `HAB_14vols` | `literature/workspace_p2_hab/diplomatic_vol07_to_11_14.jsonl` | 62,403 | `1831ee269153f4a4b2633bdd5a358daa6d8efe88a283ac6bca3bbd3d4a22a681` |
| `HAB_14vols` | `literature/workspace_p2_hab/diplomatic_vol12_huabu.jsonl` | 155,562 | `ae8fda91eb12e07de01823abaabe20af3026ec1a3bad5aec41c28977c5a7a915` |
| `HAB_14vols` | `literature/workspace_p2_hab/diplomatic_vol13.jsonl` | 196,655 | `2b15edf7c19dc36b9e4dd0d80c89b1e34a35f8d87df6499be134984d1f84a743` |
| `18_BNE_R33396` | `literature/workspace_p2_cobo_shilu/diplomatic_18_BNE_R33396.jsonl` | 188,479 | `66905d35b111de106ad8e3b592087b9222ac602770c4c1312b564f8689e693bb` |
| `17_BNE_MSS6040` | `literature/workspace_p2_cobo_mingxin/diplomatic_17_BNE_MSS6040.jsonl` | 346,035 | `407614e3ef91236e4e7b91484c4dff23dc338d6e59e8dc8c0861ff189c25e522` |
| `21_ONB_Sin282A_131DA152` | `literature/workspace_p2_onb_bianlan/diplomatic_21_ONB_Sin282A_131DA152.jsonl` | 465,355 | `7f07aaf6ac143326a4bdadf43176b81da0eacfa3fcdfab000431f7fb1ce91295` |
| `B02_ONB_101F7281` | `literature/workspace_ext_b02_gewu/diplomatic_B02_ONB_101F7281_677p.jsonl` | 700,436 | `d64bac85c71cf2e0194f863217c898896fff3ffe23aebb129787728e0418f789` |
| `B05_AUST_Tomo214Bis` | `literature/workspace_ext_b05_aust214bis/diplomatic_B05_AUST_Tomo214Bis_10p.jsonl` | 24,655 | `d218b7fb98de5f4cfd45ca1f3537eb050963e4b8dd7a6d2249a7a871b12c5d6d` |
| `B06_AUST_Tomo216` | `literature/workspace_ext_b06_aust216/diplomatic_B06_AUST_Tomo216_20p.jsonl` | 42,241 | `b6102caa3d28bc4b69fbe0e47bd3ee73eb41ba0b8604ce4cd981d73d97de3456` |
| `B08_Bayer_1730_v1` | `literature/workspace_ext_b08_bayer1730/diplomatic_B08_Bayer_1730_v1_402p.jsonl` | 563,483 | `dcc2f9c0271caf5bd540d40badff8f1012ba606d685dbf55383431d002594ab5` |
| `B08_Bayer_1730_v2` | `literature/workspace_ext_b08_bayer1730/diplomatic_B08_Bayer_1730_v2_410p.jsonl` | 502,018 | `5353e935ff184b739d74dfba59d80b98bde588a200c045f1c80361305f1c8e4c` |
| `B09_Diaz_1643_Leiden` | `literature/workspace_ext_b09_diaz_leiden/diplomatic_B09_Diaz_1643_Leiden_251p.jsonl` | 1,737,001 | `a92c443cb74a5a22beea9e7431d50dc878315465f65448aaca4087a3adba686b` |
| `B09_Diaz_1643_SBB` | `literature/workspace_ext_b09_diaz_sbb/diplomatic_B09_Diaz_1643_SBB_612p.jsonl` | 1,289,353 | `b434429dfa5e7f8bf8cd2f77e34cfc2873f30dca49ca8c12b8b56f2292fb6c3a` |
| `B10_Varo_1703` | `literature/workspace_ext_b10_varo1703/diplomatic_B10_Varo_1703_147p.jsonl` | 384,706 | `6b3b276670a2902aee22fc04dd17a4d414d9a3780d93334020f258a1ee203729` |
| `B12_Dyer_1838` | `literature/workspace_ext_b12_dyer1838/diplomatic_B12_Dyer_1838_81p.jsonl` | 449,975 | `95c4a2fde44dbda691a7de8bbcd1a2489b95a2c4decdf77041542ac99e90c2c1` |

---

## 3. Wave 7 Full-Corpus Index & 6-Loop Cross-Audit Deliverables

### 3.1 Search Engine & Read-Only Corpus Index

| Deliverable | Role | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`literature/tools/corpus_search.py`](../literature/tools/corpus_search.py) | 3-way CLI search (`--hanzi` / `--rom` / `--gloss`) + Wave 8 overlay join + SQLite FTS5 cache | 55,203 | `d12100be814a965c0aab761915c52da783906ab2b7035c6579e8a9897a7d61b4` |
| [`tests/test_corpus_search.py`](../tests/test_corpus_search.py) | Unit & integration test suite (`10/10 PASS`, LF-only & L12 compliance verified) | 10,465 | `4e832849b6cd2994199e1866c1e2b588787d426dfd5ca0304fe45ea6c2b93ad5` |
| [`corpus_index/corpus_manifest.json`](../corpus_index/corpus_manifest.json) | Machine-readable 18-book manifest (`5,691` pages, `106,756` records, `130` overlays) | 13,480 | `9d98d263d5a72dba3ce0a7804b6fc6c71164a412a13a8dea3d065773d9fec141` |
| [`corpus_index/CORPUS_INDEX_README.md`](../corpus_index/CORPUS_INDEX_README.md) | Auto-generated corpus index summary & CLI quickstart | 4,341 | `e87353165e179ea2c1d58a963645364894f7e2003353683ca27f24ee0ae266bf` |

### 3.2 Six-Loop Internal Cross-Audit & ONB 21-Page Diff Locator (`docs/qa_cross_audit/`)

| Deliverable | Audit Loop / Function | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`docs/qa_cross_audit/LOOP1_PARALLEL_COPIES.md`](../docs/qa_cross_audit/LOOP1_PARALLEL_COPIES.md) | Loop 1 Report: Parallel copies (`Angelica` × `BnF`; `Díaz Leiden` × `Díaz SBB`) | 7,874 | `1914c082b09c6f7176150b3c31ec9e17d6caa1d721155e45dc84f10f8333ff2e` |
| [`docs/qa_cross_audit/LOOP1_PARALLEL_COPIES.json`](../docs/qa_cross_audit/LOOP1_PARALLEL_COPIES.json) | Loop 1 Machine-Readable Anomaly Radar | 113,496 | `1ff0c0eb688801c5cee316a9822ca8ab9dc846744a1f835fc2b8c84351c767ff` |
| [`docs/qa_cross_audit/LOOP2_MANILA_TRILOGY.md`](../docs/qa_cross_audit/LOOP2_MANILA_TRILOGY.md) | Loop 2 Report: Manila Pedro de Vera Trilogy (`Shilu` × `Bianlan` × `Gewu`) | 8,729 | `5d744dd4ea176b9d2e1aecb003ed46126b731a9b2b3b15b056cafdff8a804970` |
| [`docs/qa_cross_audit/LOOP2_MANILA_TRILOGY.json`](../docs/qa_cross_audit/LOOP2_MANILA_TRILOGY.json) | Loop 2 Machine-Readable Anomaly Radar | 88,728 | `5d61cd8b9587d38838c6b0374a636d3bed6621e10f2a2237333ce9f2ea418c18` |
| [`docs/qa_cross_audit/LOOP3_MINNAN_ROM_RADAR.md`](../docs/qa_cross_audit/LOOP3_MINNAN_ROM_RADAR.md) | Loop 3 Report: Cross-corpus Minnan romanization anomaly radar | 11,728 | `f15b250286dfb0eb68ae556a0460a68d8801b93a11c27f575608f7fd0454798c` |
| [`docs/qa_cross_audit/LOOP3_MINNAN_ROM_RADAR.json`](../docs/qa_cross_audit/LOOP3_MINNAN_ROM_RADAR.json) | Loop 3 Machine-Readable Anomaly Radar | 99,328 | `d8ef3d056e8e2e1d88297cddd31c6279bee18e014fa9eaad8d6b6e7060a9abbb` |
| [`docs/qa_cross_audit/LOOP4_MINGXIN_BILINGUAL.md`](../docs/qa_cross_audit/LOOP4_MINGXIN_BILINGUAL.md) | Loop 4 Report: *Mingxin Baojian* (`17_BNE_MSS6040`) Hanzi–Spanish alignment radar | 9,927 | `c6d1e410d3d0de507cbeaf513fb021eca5ffdd96b6c0bbd8524c4c2ffefc61ad` |
| [`docs/qa_cross_audit/LOOP4_MINGXIN_BILINGUAL.json`](../docs/qa_cross_audit/LOOP4_MINGXIN_BILINGUAL.json) | Loop 4 Machine-Readable Anomaly Radar | 35,081 | `e92cfe5da847c7e5149b0e6b1ad751e36a3d7d8df571af81ea08f0722ec75c38` |
| [`docs/qa_cross_audit/LOOP5_STRUCTURAL_AND_UNCLEAR.md`](../docs/qa_cross_audit/LOOP5_STRUCTURAL_AND_UNCLEAR.md) | Loop 5 Report: Interior column-count anomalies & Tier-1 `□` unclear-span radar | 16,271 | `9a4889b493c708de6c35f170346115efed63bf8b426cf6710adf56a03ac20214` |
| [`docs/qa_cross_audit/LOOP5_STRUCTURAL_AND_UNCLEAR.json`](../docs/qa_cross_audit/LOOP5_STRUCTURAL_AND_UNCLEAR.json) | Loop 5 Machine-Readable Anomaly Radar | 178,834 | `714d5e0510bbf1b03ad4bd06fc0b5166063b003bd628c9bff4fa29e1d8979b23` |
| [`docs/qa_cross_audit/LOOP6_SPANISH_ORTHO_RADAR.md`](../docs/qa_cross_audit/LOOP6_SPANISH_ORTHO_RADAR.md) | Loop 6 Report: 16th–18th c. Spanish/Latin paleographic orthography radar | 11,951 | `f60e708e7a9ac66b2b0e061bc5904388697e15d2298d323a3241c419f3264bd8` |
| [`docs/qa_cross_audit/LOOP6_SPANISH_ORTHO_RADAR.json`](../docs/qa_cross_audit/LOOP6_SPANISH_ORTHO_RADAR.json) | Loop 6 Machine-Readable Anomaly Radar | 89,314 | `5c11692b097a4689e88b9c8a38ab5a5f8f39059d1eb95ce6183bb08159be91bb` |
| [`docs/qa_cross_audit/ONB_21PAGE_DIFF_LOCATOR.md`](../docs/qa_cross_audit/ONB_21PAGE_DIFF_LOCATOR.md) | ÖNB `10353A27` (580p) vs `131DA152` (559p) SIFT+RANSAC+DP alignment report | 9,454 | `ab6b063b09d880c1faf2cea5814266b822c6d89f7c39685f7b02c7e073f79505` |
| [`docs/qa_cross_audit/ONB_21PAGE_DIFF_LOCATOR.json`](../docs/qa_cross_audit/ONB_21PAGE_DIFF_LOCATOR.json) | ÖNB 21-page diff locator machine-readable alignment map | 32,068 | `76b195fee1fa5559ac9f9457b3d241d2ab2c3a97245c616ab7147da1de60d3e7` |

---

## 4. Wave 8 Non-Destructive Overlay Refinement Deliverables

Wave 8 visually verified 130 high-priority radar targets across 15 canonical books using tight high-resolution crops and 12/12 independent auditor blind checks (`qa-w8`), sealing all findings as a non-destructive Overlay layer without modifying a single byte of any raw diplomatic JSONL or frozen DHS file.

| Deliverable | Scope & Verdict Breakdown | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`docs/qa_cross_audit/wave8_overlay_patches.jsonl`](../docs/qa_cross_audit/wave8_overlay_patches.jsonl) | 130 audited patches (`W8-001`..`W8-130`): `62 CORRECTED` (47.7%), `44 VERIFIED_VARIANT` (33.8%), `24 VERIFIED_ILLEGIBLE` (18.5%) | 65,756 | `ad35bc2a054f6f1fdaae1dc94aabbb36bdfc3dee4ecb2a950f3c8c9dd46a7664` |
| [`docs/qa_cross_audit/WAVE8_REFINEMENT_REPORT.md`](../docs/qa_cross_audit/WAVE8_REFINEMENT_REPORT.md) | Full specialist & loop breakdown, ONB 21p visual seal (`0` missed text pages), 12/12 blind-check log | 8,273 | `4ebb88487cc208df845001ac65c11d933361200e18b9551d5efcecdf8e033846` |

---

## 5. Wave 9 Scholarly Comparative Editions & Documentation Deliverables

### 5.1 Scholarly Comparative Editions (`docs/comparative_editions/`)

Each comparative edition joins `docs/qa_cross_audit/wave8_overlay_patches.jsonl` as an explicit overlay layer while preserving raw diplomatic readings for full philological traceability.

| Deliverable | Scope | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`docs/comparative_editions/COMP_01_ANGELICA_VS_BNF.md`](../docs/comparative_editions/COMP_01_ANGELICA_VS_BNF.md) | Parallel Collation Digest: Rome `20_Angelica_Ms60` (1,077 entries) × Paris `19_BnF_Chinois9276` (1,039 Hanzi-free entries) | 145,473 | `57f236c122b99bf4f6cf9fa3981b7692f4814c80408ce64ac4bebcc65b06b107` |
| [`docs/comparative_editions/COMP_01_ANGELICA_VS_BNF.json`](../docs/comparative_editions/COMP_01_ANGELICA_VS_BNF.json) | Parallel Collation Dataset (JSON): Angelica × BnF | 1,273,623 | `491e04ae15cb7df8f89cd00aa289d852733bd705332df238401d8ec19affdf2f` |
| [`docs/comparative_editions/COMP_02_DIAZ_1643_LEIDEN_VS_SBB.md`](../docs/comparative_editions/COMP_02_DIAZ_1643_LEIDEN_VS_SBB.md) | Dual-Manuscript Collation Digest: Díaz 1643 Leiden `Acad. 229` × Berlin SBB `PPN3358707539` | 38,961 | `9b95961116c7a67f58f31866087734819f569173c3413c1c5198d2080ed13dbc` |
| [`docs/comparative_editions/COMP_02_DIAZ_1643_LEIDEN_VS_SBB.json`](../docs/comparative_editions/COMP_02_DIAZ_1643_LEIDEN_VS_SBB.json) | Dual-Manuscript Collation Dataset (JSON): Díaz 1643 Leiden × SBB | 6,924,252 | `6eac760bf24f3f9003ff60a781597c66a45b8ce35d6a74b9ff9f72c861a1a547` |
| [`docs/comparative_editions/COMP_03_MANILA_TRILOGY_PHONETIC_ATLAS.md`](../docs/comparative_editions/COMP_03_MANILA_TRILOGY_PHONETIC_ATLAS.md) | Manila Pedro de Vera Trilogy Phonetic Transliteration Atlas (`Shilu` 1593 × `Bianlan` 1606 × `Gewu` 1607) | *(concurrent W9 build)* | *(see `w9-comparative` receipt)* |
| [`docs/comparative_editions/COMP_03_MANILA_TRILOGY_PHONETIC_ATLAS.json`](../docs/comparative_editions/COMP_03_MANILA_TRILOGY_PHONETIC_ATLAS.json) | Manila Trilogy Phonetic Atlas Dataset (JSON) | *(concurrent W9 build)* | *(see `w9-comparative` receipt)* |

### 5.2 Methodology & Documentation Deliverables

- **Master Catalog (this document):** [`docs/DELIVERABLES_MASTER_CATALOG_20261226.md`](DELIVERABLES_MASTER_CATALOG_20261226.md)
- **Repository Root Overview:** [`README.md`](../README.md) (updated for 18-book 1592–1838 corpus, 3-way `corpus_search.py`, and Wave 8 Overlay layer)
- **RSI Methodology Record:** [`docs/rsi_records/RSI-20261226-01_MEGA_SWARM_AND_CROSS_AUDIT.md`](rsi_records/RSI-20261226-01_MEGA_SWARM_AND_CROSS_AUDIT.md)
