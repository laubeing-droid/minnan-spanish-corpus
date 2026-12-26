# Deliverables Master Catalog Addendum (2026-12-27 · Items 1–16 Grand Release)

**Scope:** Complete live-verified SHA-256 & byte-size ledger for all **Waves 10–14 (Items 1–16)** deliverables, plus final live hashes for Wave 9 `COMP_03` and all `tests/test_*.py` suites.  
**Base Corpus Companion Ledger (Waves 1–9):** See [`docs/DELIVERABLES_MASTER_CATALOG_20261226.md`](DELIVERABLES_MASTER_CATALOG_20261226.md) for the exact per-file SHA-256 hashes of all **18 sealed historical books** (`5,691` pages across `1,129` diplomatic files, `23,292,855` bytes, `106,756` records), Wave 7 `LOOP1`–`LOOP6` & ÖNB 21-page locator, and Wave 9 `COMP_01`–`COMP_02`.  
**Live-Verified Files in This Addendum:** `96` files (`98,290,190` bytes total; all text deliverables verified UTF-8 no-BOM, LF-only `cr=0`).  
**Non-Destructive & L12 Integrity Guarantee:** `0` bytes modified in any sealed diplomatic JSON/JSONL or frozen file (`UST.md`, `architect_gatekeeper.py`, `v2_gatekeeper.py`, `m4_gatekeeper.py`, v1 `blind_read_p*.json`, `_external_refs/`, Qing rhymebooks); `0` personal emails; `0` local user paths.

---

## 0. Complete Items 1–16 Release Traceability Matrix

| Item | Deliverable / Capability | Wave | Primary Path(s) | Independent QA / Test Gate |
| ---: | --- | :---: | --- | --- |
| 1 | Wave 8A+8B Visual Overlay Expansion (`339` patches: `158C/126V/55I`) | W8/W10 | `docs/qa_cross_audit/wave8_overlay_patches.jsonl` | `QA_W8` `12/12` + `QA_W10` `12/12` blind visual PASS |
| 2 | Physically Isolated 17c Spanish/Latin → Plain-Chinese Gloss Layer (`52,304` recs) | W10 | `derived_layers/spanish_latin_zh_glosses/` | `test_derived_glosses.py` `13/13` PASS |
| 3 | Canonical 8-Category `section_type` Taxonomy (`268` raw labels) + DHS v2 M4 (`3,957`) & Tone Lock (`20,373`) | W10 | `docs/qa_cross_audit/section_type_taxonomy.json` · `corpus_index/corpus_manifest.json` | `test_corpus_search.py` PASS |
| 4 | Extended Academic Bibliography `REF-INDEX_08` (`29` local OA PDFs + `30` catalog refs) | W10 | `docs/bibliography_indices/REF-INDEX_08_EXT_B02_B08_B09_B10_B12.md` | 1:1 disk SHA-256 & `fitz` page parity verified |
| 5 | Empirical Audit 01: Manila Trilogy vs Piet van der Loon (1966/67) | W11 | `docs/empirical_audits/AUDIT_01_VAN_DER_LOON_MANILA_TRILOGY.{json,md}` | `QA_W11` PASS (`94/94` verbatim) |
| 6 | Empirical Audit 02: Grammars Lineage & Díaz Stemma vs Klöter | W11 | `docs/empirical_audits/AUDIT_02_GRAMMARS_LINEAGE_AND_KLOTER.{json,md}` | `QA_W11` PASS (`185/185` verbatim) |
| 7 | Empirical Audit 03: 1604–1838 Quantitative Historical Phonology & 1620 Tone Sandhi | W11 | `docs/empirical_audits/AUDIT_03_HISTORICAL_PHONOLOGY_QUANTITATIVE.{json,md}` | `QA_W11` PASS (`259/259` verbatim; `45→0` fixed) |
| 8 | Empirical Audit 04: 1592–1838 Early Hokkien Syntax & Function Words | W11 | `docs/empirical_audits/AUDIT_04_EARLY_HOKKIEN_SYNTAX_FUNCTION_WORDS.{json,md}` | `QA_W11` PASS (`385/385` verbatim; `5→0` fixed) |
| 9 | Thematic DB 01: Cross-8-Book Hokkien Diachronic Dictionary (`17,896` headwords) | W12 | `docs/thematic_databases/DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.{jsonl,csv,xlsx,md}` | `QA_W12` PASS (`16/16` verbatim; `[ref-only]` 100%) |
| 10 | Thematic DB 02: Manila Trilogy Phonetic Sound Matrix (`290` clusters / `6,009` occ.) | W12 | `docs/thematic_databases/DB_02_MANILA_TRILOGY_SOUND_MATRIX.{json,csv,md}` | `QA_W12` PASS (`15/15` verbatim; `1→0` fixed) |
| 11 | Thematic DB 03: Mandarin vs Hokkien Parallel Corpus (`3,436` Hanzi) | W12 | `docs/thematic_databases/DB_03_MANDARIN_VS_HOKKIEN_1593_1730.{jsonl,csv,md}` | `QA_W12` PASS (`15/15` verbatim) |
| 12 | Thematic DB 04: Late-Ming Manila Maritime, Folk Religion, Society & Medicine (`2,051` recs) | W12 | `docs/thematic_databases/DB_04_MANILA_CHINESE_MARITIME_FOLKLIFE_MEDICINE.{json,md}` | `QA_W12` PASS (`16/16` verbatim) |
| 13 | Search Engine v2 (`--hanzi-fuzzy` `910` groups, `--tailo`, `--with-gloss`, 3 exports) | W13 | `literature/tools/corpus_search.py` · `hanzi_variants.py` | `test_corpus_search.py` `24/24` PASS |
| 14 | Zero-CDN Offline Research Web Workbench & Local Tile Viewer | W13 | `literature/tools/corpus_workbench_server.py` · `workbench_ui/index.html` | `test_corpus_workbench.py` `10/10` PASS |
| 15 | 5 Publication-Ready Academic Manuscripts & Independent Peer-Review Audit | W14 | `docs/papers/PAPER_01..05.md` · `PEER_REVIEW_AUDIT_20261227.md` | 4-gate fact-check & peer review (`qa-w14-review`) |
| 16 | International Open-Science Standards (`CLDF 1.2`, `TEI P5 XML`, `CITATION.cff`, `.zenodo.json`) | W13 | `exports/cldf/` · `exports/tei/` · `CITATION.cff` · `.zenodo.json` | `test_cldf_tei_export.py` `7/7` PASS (synced to `339` overlays) |

---

## 1. Wave 9 Pending Seal (`COMP_03`), Wave 8A+8B Overlay, Section Taxonomy & Manifest v2.0.0

| Deliverable | Role / Scope | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`docs/comparative_editions/COMP_03_MANILA_TRILOGY_PHONETIC_ATLAS.md`](../docs/comparative_editions/COMP_03_MANILA_TRILOGY_PHONETIC_ATLAS.md) | Wave 9 Manila Pedro de Vera Trilogy Phonetic Atlas (digest; seals 2026-12-26 concurrent slot) | 46,910 | `66ce719fe0ce1f44e4c0be097a7c81ed8d134025f5317d1ca2066f147e5b5ae1` |
| [`docs/comparative_editions/COMP_03_MANILA_TRILOGY_PHONETIC_ATLAS.json`](../docs/comparative_editions/COMP_03_MANILA_TRILOGY_PHONETIC_ATLAS.json) | Wave 9 Manila Pedro de Vera Trilogy Phonetic Atlas (machine-readable JSON) | 1,699,533 | `b0fd3db015a05ead651ac60647273939460d4c5135696fc0b15d10c50d1d3b85` |
| [`docs/qa_cross_audit/wave8_overlay_patches.jsonl`](../docs/qa_cross_audit/wave8_overlay_patches.jsonl) | Wave 8A+8B unified non-destructive Overlay (`W8-001`..`W8-339`: 158C / 126V / 55I; 18 sources) | 174,948 | `a73ef97430767f3e5b62be99d8a91e2c5937f63b8c69d08ac5e6fc0ff18a6da9` |
| [`docs/qa_cross_audit/WAVE8_REFINEMENT_REPORT.md`](../docs/qa_cross_audit/WAVE8_REFINEMENT_REPORT.md) | Wave 8A+8B full refinement & blind visual QA report (`12/12 + 12/12` PASS) | 17,210 | `18e0f0c6435f6ed1633efe594289ddd0c1ed23c76bfa965a6271dc9e822e5ca5` |
| [`docs/qa_cross_audit/section_type_taxonomy.json`](../docs/qa_cross_audit/section_type_taxonomy.json) | Canonical 8-category `section_type` taxonomy mapping all `268` raw labels (`0` unmapped) | 86,956 | `c69eb26270383d9fc6e8692410a32ab4194423104b533dd33e2a9ca586303550` |
| [`docs/qa_cross_audit/SECTION_TYPE_TAXONOMY.md`](../docs/qa_cross_audit/SECTION_TYPE_TAXONOMY.md) | Canonical `section_type` taxonomy report & per-book record matrix (`5,691` pp., `106,756` recs) | 21,840 | `f2555dab6521c3bf5713c8298bf264b0ed39f78a9dc024cf43768d1a642ddc89` |
| [`corpus_index/corpus_manifest.json`](../corpus_index/corpus_manifest.json) | Schema `v2.0.0` master manifest (`18` books, `5,691` pp., `106,756` recs, `339` overlays, DHS M4 `3,957`, tone `20,373`) | 20,372 | `c1c123392d9e1fd0cb2f64a4ce2219e263d801dbccecdb04dba880647211ca95` |
| [`corpus_index/CORPUS_INDEX_README.md`](../corpus_index/CORPUS_INDEX_README.md) | Auto-generated corpus index summary & v2 CLI quickstart | 5,490 | `ced5700184ab684b4eeedeb1760689a3637685bcfed35083752e3b7bc3bae219` |

---

## 2. Physically Isolated 17c Spanish/Latin → Plain-Chinese Derived Gloss Layer (`derived_layers/spanish_latin_zh_glosses/`)

Total: `14` files (`12` per-book JSONLs covering `52,304` Western-language records + manifest + reader guide, `36,977,003` bytes). Zero raw diplomatic ink mutated.

| Deliverable | Role / Scope | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`derived_layers/spanish_latin_zh_glosses/GLOSS_LAYER_MANIFEST.json`](../derived_layers/spanish_latin_zh_glosses/GLOSS_LAYER_MANIFEST.json) | Derived gloss layer manifest (`12` books, `52,304` records, `78.72%` semantic coverage, `3,334` lemmas) | 13,865 | `74d6d9aa702f4e322a177c1e3dba560ce180e4fa116bf312848dca7cb4917419` |
| [`derived_layers/spanish_latin_zh_glosses/README.md`](../derived_layers/spanish_latin_zh_glosses/README.md) | Plain-Chinese reader guide, 4-tier `gloss_confidence` scale & reproduction instructions | 4,703 | `d67a8a305aa1082507049d486f798a1be0d3f8acb6b037fa3bbd9088efe1d27e` |
| [`derived_layers/spanish_latin_zh_glosses/gloss_02_UB_Ms1027.jsonl`](../derived_layers/spanish_latin_zh_glosses/gloss_02_UB_Ms1027.jsonl) | `02_UB_Ms1027` (`es`, `907` recs, `99.67%` semantic) | 832,024 | `126c79dfe34967b60363ce1df011ea5f6ef345b8b02ad3562eac8ab86d47456e` |
| [`derived_layers/spanish_latin_zh_glosses/gloss_17_BNE_MSS6040.jsonl`](../derived_layers/spanish_latin_zh_glosses/gloss_17_BNE_MSS6040.jsonl) | `17_BNE_MSS6040` (`es`, `3,226` recs, `98.23%` semantic) | 2,332,938 | `c2f095989042e0379e836d0c99ab3c1e86cd0b6354e5ea3712193ec1fc07032a` |
| [`derived_layers/spanish_latin_zh_glosses/gloss_19_BnF_Chinois9276.jsonl`](../derived_layers/spanish_latin_zh_glosses/gloss_19_BnF_Chinois9276.jsonl) | `19_BnF_Chinois9276` (`es`, `940` recs, `91.49%` semantic) | 522,007 | `d1c9342e3bed9389410a98901d4d0fbd282d447e560d0fd1f559641e7d900535` |
| [`derived_layers/spanish_latin_zh_glosses/gloss_20_Angelica_Ms60.jsonl`](../derived_layers/spanish_latin_zh_glosses/gloss_20_Angelica_Ms60.jsonl) | `20_Angelica_Ms60` (`es`, `940` recs, `100.00%` semantic) | 563,250 | `0ad0c0636e6578e1020a14e4ac068769b9c0b67f7757598898e308f3ea905c1c` |
| [`derived_layers/spanish_latin_zh_glosses/gloss_22_AUST_Tomo211.jsonl`](../derived_layers/spanish_latin_zh_glosses/gloss_22_AUST_Tomo211.jsonl) | `22_AUST_Tomo211` (`es_la`, `294` recs, `90.82%` semantic) | 228,367 | `b82df4b19fe8b09bb00c5be2f3a36563b1705cffc9117f78040899da3c6621c8` |
| [`derived_layers/spanish_latin_zh_glosses/gloss_B05_AUST_Tomo214Bis.jsonl`](../derived_layers/spanish_latin_zh_glosses/gloss_B05_AUST_Tomo214Bis.jsonl) | `B05_AUST_Tomo214Bis` (`es`, `474` recs, `98.52%` semantic) | 301,401 | `6694e5cf24a6e95e3d9c1ed320ce52eb8b80d1981b10ce4dafab59a2603ba353` |
| [`derived_layers/spanish_latin_zh_glosses/gloss_B06_AUST_Tomo216.jsonl`](../derived_layers/spanish_latin_zh_glosses/gloss_B06_AUST_Tomo216.jsonl) | `B06_AUST_Tomo216` (`es`, `1,018` recs, `96.56%` semantic) | 632,679 | `5b7be9e8709dd9ffe0c02099152b679f53c39f0f5226bb908ba04123dd5fe444` |
| [`derived_layers/spanish_latin_zh_glosses/gloss_B08_Bayer_1730_v1.jsonl`](../derived_layers/spanish_latin_zh_glosses/gloss_B08_Bayer_1730_v1.jsonl) | `B08_Bayer_1730_v1` (`la`, `11,343` recs, `74.72%` semantic) | 7,617,561 | `724b8a3fd6552b6df1d6a13addbfb2e53421e44b52847095757e034a04eabee6` |
| [`derived_layers/spanish_latin_zh_glosses/gloss_B08_Bayer_1730_v2.jsonl`](../derived_layers/spanish_latin_zh_glosses/gloss_B08_Bayer_1730_v2.jsonl) | `B08_Bayer_1730_v2` (`la`, `11,160` recs, `53.62%` semantic) | 7,093,578 | `4a8918a39ab86ef8ed10aafcefcfa9aab6d39eb20eb96ceb125e27c811707bce` |
| [`derived_layers/spanish_latin_zh_glosses/gloss_B09_Diaz_1643_Leiden.jsonl`](../derived_layers/spanish_latin_zh_glosses/gloss_B09_Diaz_1643_Leiden.jsonl) | `B09_Diaz_1643_Leiden` (`es_la`, `7,891` recs, `99.97%` semantic) | 6,497,725 | `00641d804a7755241f1c165b092e1ba80ec34569fa9b2032d546009a99b85507` |
| [`derived_layers/spanish_latin_zh_glosses/gloss_B09_Diaz_1643_SBB.jsonl`](../derived_layers/spanish_latin_zh_glosses/gloss_B09_Diaz_1643_SBB.jsonl) | `B09_Diaz_1643_SBB` (`es_la`, `7,092` recs, `99.99%` semantic) | 5,487,255 | `fe1d531aa854e6c45632114b39c0884155a4859c539cb6c91079e6fcc687f3a2` |
| [`derived_layers/spanish_latin_zh_glosses/gloss_B10_Varo_1703.jsonl`](../derived_layers/spanish_latin_zh_glosses/gloss_B10_Varo_1703.jsonl) | `B10_Varo_1703` (`es`, `7,019` recs, `59.01%` semantic) | 4,849,650 | `4eb3280627efdfc8c56fda654da19b2a1d411873b10f547bee018de684770022` |

---

## 3. Extended Academic Bibliography Index (`docs/bibliography_indices/`)

| Deliverable | Role / Scope | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`docs/bibliography_indices/REF-INDEX_08_EXT_B02_B08_B09_B10_B12.md`](../docs/bibliography_indices/REF-INDEX_08_EXT_B02_B08_B09_B10_B12.md) | Extended bibliography index for `B02`/`B08`/`B09`/`B10`/`B12`: `29` verified local gitignored OA PDFs (`1,012` pp., `63,147,024` B) + `30` catalog refs (`CAT-01`..`CAT-30`) | 56,679 | `a6fd1857a031fec7059b7d6e80c459442421dae5e0a93a0d9c713e48f0d72202` |

> **Local Gitignored OA PDF Companion Folder:** `literature/reference_bibliography/08_EXT_B02_B08_B09_B10_B12/` holds `29` verified legal OA PDFs (`1,012` pages, `63,147,024` bytes) excluded from Git per repository copyright/binary hygiene; exact per-PDF SHA-256 hashes are logged inside `REF-INDEX_08_EXT_B02_B08_B09_B10_B12.md`.

---

## 4. Wave 11 Four Empirical Linguistics Audits (`docs/empirical_audits/`)

Total: `8` files (`1,339,906` bytes). All 4 audits passed independent 5-gate verification (`QA_W11_PASS`: `923/923` verbatim disk citations, `0` JSON↔MD discrepancies post-`w11-fixer` `50→0` reconciliation).

| Deliverable | Role / Scope | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`docs/empirical_audits/AUDIT_01_VAN_DER_LOON_MANILA_TRILOGY.json`](../docs/empirical_audits/AUDIT_01_VAN_DER_LOON_MANILA_TRILOGY.json) | Item 5: Manila Trilogy (`1,400` pp.) empirical audit vs van der Loon (1966/67) — JSON (`94/94` verbatim) | 123,571 | `647230f977955c89ff01cc60da25ab2a2c61dd8c765a62c5b0cb12353e831c0c` |
| [`docs/empirical_audits/AUDIT_01_VAN_DER_LOON_MANILA_TRILOGY.md`](../docs/empirical_audits/AUDIT_01_VAN_DER_LOON_MANILA_TRILOGY.md) | Item 5: Manila Trilogy empirical audit report — MD | 61,996 | `9ce4fbfe91db22ac41addbfab3f4d95f60b152986e681471c9c623c76a7e1e6f` |
| [`docs/empirical_audits/AUDIT_02_GRAMMARS_LINEAGE_AND_KLOTER.json`](../docs/empirical_audits/AUDIT_02_GRAMMARS_LINEAGE_AND_KLOTER.json) | Item 6: Grammars & Díaz stemma audit vs Klöter (`185/185` verbatim) — JSON | 90,223 | `9adc71d2a8c2a28be6717a60935dadac084ed12ece841528fd9c65375c2bf07e` |
| [`docs/empirical_audits/AUDIT_02_GRAMMARS_LINEAGE_AND_KLOTER.md`](../docs/empirical_audits/AUDIT_02_GRAMMARS_LINEAGE_AND_KLOTER.md) | Item 6: Grammars & Díaz stemma audit report — MD | 79,143 | `0a6301548cc95d9c09b01a6f52b0a062df323847827773cf864497e2411c9729` |
| [`docs/empirical_audits/AUDIT_03_HISTORICAL_PHONOLOGY_QUANTITATIVE.json`](../docs/empirical_audits/AUDIT_03_HISTORICAL_PHONOLOGY_QUANTITATIVE.json) | Item 7: 1604–1838 quantitative historical phonology & live 1620 tone sandhi (`259/259` verbatim) — JSON | 453,179 | `42e14debb386b8b3b276814b513d88a539070f61a68b1302240aaa16eea7abe3` |
| [`docs/empirical_audits/AUDIT_03_HISTORICAL_PHONOLOGY_QUANTITATIVE.md`](../docs/empirical_audits/AUDIT_03_HISTORICAL_PHONOLOGY_QUANTITATIVE.md) | Item 7: Quantitative phonology report (`QA_W11` reconciled `45→0` defects) — MD | 47,879 | `f23eee452a9700a58d07d6d79d66cb606a4baf48082d4475aff248d61c7e6bfd` |
| [`docs/empirical_audits/AUDIT_04_EARLY_HOKKIEN_SYNTAX_FUNCTION_WORDS.json`](../docs/empirical_audits/AUDIT_04_EARLY_HOKKIEN_SYNTAX_FUNCTION_WORDS.json) | Item 8: 1592–1838 Early Hokkien function words & syntax (`385/385` verbatim, `QA_W11` reconciled) — JSON | 342,511 | `6c85fb8b42a9eb3aa93cd80696252a11831da25cd886c7f11eb804344c8c0402` |
| [`docs/empirical_audits/AUDIT_04_EARLY_HOKKIEN_SYNTAX_FUNCTION_WORDS.md`](../docs/empirical_audits/AUDIT_04_EARLY_HOKKIEN_SYNTAX_FUNCTION_WORDS.md) | Item 8: Early Hokkien syntax report (`QA_W11` reconciled `5→0` defects) — MD | 141,404 | `09cc0d911e5268ee7bb090738edf3bf480b95db9fb85c097f93a6c85ba2e7ccb` |

---

## 5. Wave 12 Four Thematic Historical Databases (`docs/thematic_databases/`)

Total: `12` files (`27,320,742` bytes). All 4 databases passed independent 5-gate verification (`QA_W12`: `62/62` verbatim disk citations, `0` cross-format discrepancies post-`1→0` reconciliation).

| Deliverable | Role / Scope | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`docs/thematic_databases/DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.jsonl`](../docs/thematic_databases/DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.jsonl) | Item 9: Cross-8-book diachronic Hokkien dictionary (`17,896` headwords, `2,098` multi-book) — JSONL | 12,422,973 | `98bdd61e369dae39e7f45c66c180ebe4e827ab8079f602fb47eea650973667e2` |
| [`docs/thematic_databases/DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.csv`](../docs/thematic_databases/DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.csv) | Item 9: Cross-8-book diachronic Hokkien dictionary (`17,896×16`, Campbell `[ref-only]`) — CSV | 2,375,566 | `18e3c419514454d186e6c001d9b9ff5c76387536c80c927857e0776d8239c020` |
| [`docs/thematic_databases/DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.xlsx`](../docs/thematic_databases/DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.xlsx) | Item 9: Cross-8-book diachronic Hokkien dictionary (3-sheet styled workbook) — XLSX | 2,240,503 | `7c49e1a9661fd454d3f8753b1564029f3f4ec1bf774b9010b00e35d02d20ddc9` |
| [`docs/thematic_databases/DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.md`](../docs/thematic_databases/DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.md) | Item 9: Cross-8-book diachronic Hokkien dictionary guide — MD | 29,022 | `1c117f0e35b9a1042694c2034039b127a586c552707e4f2cf9a39260fccda22e` |
| [`docs/thematic_databases/DB_02_MANILA_TRILOGY_SOUND_MATRIX.json`](../docs/thematic_databases/DB_02_MANILA_TRILOGY_SOUND_MATRIX.json) | Item 10: Manila Trilogy phonetic sound matrix (`290` clusters, `553` variants, `6,009` occurrences) — JSON | 1,806,628 | `517041a5cc16c25eea7f71f6254885b99353c3bf6c39eb6b95e5103c1a0b6559` |
| [`docs/thematic_databases/DB_02_MANILA_TRILOGY_SOUND_MATRIX.csv`](../docs/thematic_databases/DB_02_MANILA_TRILOGY_SOUND_MATRIX.csv) | Item 10: Syllable-alignment matrix (`1,076` aligned pairs) — CSV | 200,966 | `05dd74e17a99db4181b42ddfa297ec3633cde27bc8fd7723b3ca1e415f4ed635` |
| [`docs/thematic_databases/DB_02_MANILA_TRILOGY_SOUND_MATRIX.md`](../docs/thematic_databases/DB_02_MANILA_TRILOGY_SOUND_MATRIX.md) | Item 10: Manila Trilogy phonetic sound matrix digest (`QA_W12` reconciled `1→0` defect) — MD | 98,498 | `11d95b9d8f00ffdb232a38186430957bd07e2f67d852ebdae14cc7ffbc5e27b1` |
| [`docs/thematic_databases/DB_03_MANDARIN_VS_HOKKIEN_1593_1730.jsonl`](../docs/thematic_databases/DB_03_MANDARIN_VS_HOKKIEN_1593_1730.jsonl) | Item 11: Mandarin vs Hokkien parallel database (`3,436` Hanzi + `13` notes + `16` grammar) — JSONL | 5,586,350 | `e3576be21d8cc8d720011499bb81dd86ed2d44d290ac59c057212809b4922220` |
| [`docs/thematic_databases/DB_03_MANDARIN_VS_HOKKIEN_1593_1730.csv`](../docs/thematic_databases/DB_03_MANDARIN_VS_HOKKIEN_1593_1730.csv) | Item 11: Mandarin vs Hokkien parallel comparison table (`3,436×42`) — CSV | 977,735 | `d54e2ce4ef57cf67b94c7b71835d74c643a568e63c35bb42171f9bfb6b85301e` |
| [`docs/thematic_databases/DB_03_MANDARIN_VS_HOKKIEN_1593_1730.md`](../docs/thematic_databases/DB_03_MANDARIN_VS_HOKKIEN_1593_1730.md) | Item 11: Mandarin vs Hokkien parallel analysis & guide — MD | 51,228 | `cfde9cb9b4795648cc20bcee67010c23be03e83c9b62f2cccebc5c250ac6bcb4` |
| [`docs/thematic_databases/DB_04_MANILA_CHINESE_MARITIME_FOLKLIFE_MEDICINE.json`](../docs/thematic_databases/DB_04_MANILA_CHINESE_MARITIME_FOLKLIFE_MEDICINE.json) | Item 12: Late-Ming Manila maritime trade, folk religion, society & medicine (`2,051` records, 4 themes) — JSON | 1,483,514 | `f849b03609122a92175f7357f33e71e6114f50ef46f7c8f36aa792be08bf9db4` |
| [`docs/thematic_databases/DB_04_MANILA_CHINESE_MARITIME_FOLKLIFE_MEDICINE.md`](../docs/thematic_databases/DB_04_MANILA_CHINESE_MARITIME_FOLKLIFE_MEDICINE.md) | Item 12: Plain-Chinese social-history anthology & thematic index (historical philology disclaimer) — MD | 47,759 | `e1e88ddfadc79acf9d244d607781ae8e4fe8742cfb566374b0a87abb6169b169` |

---

## 6. Wave 10 & Wave 13 New / Updated Tooling & Zero-CDN Offline Workbench (`literature/tools/`)

Total: `8` core release tool/UI files (`599,265` bytes; all pure Python stdlib except optional `openpyxl` for `.xlsx` export).

| Deliverable | Role / Scope | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`literature/tools/corpus_search.py`](../literature/tools/corpus_search.py) | Search Engine v2 (`--hanzi-fuzzy`, `--tailo`, `--with-gloss`, `--section`, `--export-xlsx/bibtex/chicago`, DHS M4 + 339 overlays) | 147,756 | `e781b299e9fdc3e77b3f3b21d3635b8ea6e2aeed895ae2605d4181c1842acdb3` |
| [`literature/tools/hanzi_variants.py`](../literature/tools/hanzi_variants.py) | Zero-external-dep Trad/Simp/Ming-Qing Hanzi variant equivalence module (`910` groups / `1,943` chars) | 26,407 | `d7320b9306eb5bf43b92782fde116a58e98b11f8e6335056de85116afe0e4131` |
| [`literature/tools/build_derived_glosses.py`](../literature/tools/build_derived_glosses.py) | Deterministic 17c Spanish/Latin → plain-Chinese derived gloss layer builder | 49,446 | `8a83097f0684b671077e86837ad6fc3a4c50763cbfbb944b9cb118abeb5827ae` |
| [`literature/tools/western_zh_lexicon.py`](../literature/tools/western_zh_lexicon.py) | Curated 17c–18c Spanish (`2,463`) + Latin (`934`) bilingual domain lexicon (`3,334` unique lemmas + `150` phrases) | 128,882 | `30334d7af7dae360d176b284d30e1795aa8fbafaf63670f03b1401343a9e480d` |
| [`literature/tools/export_cldf_tei.py`](../literature/tools/export_cldf_tei.py) | Deterministic CLDF 1.2 + TEI P5 XML exporter (pure Python stdlib; auto-synced with `339` Wave 8A+8B overlays) | 94,060 | `18efb0952d5c6b1307cb7c4cad5d32ea4a0f5b85dc82fef8c318bb50b5057274` |
| [`literature/tools/corpus_workbench_server.py`](../literature/tools/corpus_workbench_server.py) | Zero-CDN offline research web workbench server (pure Python stdlib, loopback `127.0.0.1`, 7 REST routes) | 81,921 | `02777ea42d80d3acda0900225f1ec40778c3e6e05e984d4e81412f5f1f8bc9ae` |
| [`literature/tools/workbench_ui/index.html`](../literature/tools/workbench_ui/index.html) | Self-contained offline single-page archival research UI (0 external CDNs, 4 tabs, inline SVG analytics, tile modal) | 67,377 | `31e6e964a00b8c9d82b4a4c46c085ee4083427b74c03e7db6fe0aefde3df0ae5` |
| [`literature/tools/workbench_ui/README.md`](../literature/tools/workbench_ui/README.md) | Offline research web workbench launch & usage guide | 3,416 | `e51c8aade04781a232ea01c2ec2302d5686e00a649d4d6c4d3117592ea180651` |

---

## 7. Wave 13 International Open-Science Exports & Citation Metadata

### 7.1 CLDF 1.2 Wordlist Package (`exports/cldf/`, 6 files, `17,437,451` bytes)

Deterministically regenerated via `python literature/tools/export_cldf_tei.py` after Wave 8B merge (`339` overlays synced cleanly into `forms.csv`).

| Deliverable | Role / Scope | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`exports/cldf/cldf-metadata.json`](../exports/cldf/cldf-metadata.json) | Frictionless CSVW + CLDF 1.2 Wordlist metadata descriptor (3 tables) | 9,087 | `ccc817253603a0fa37cf0334bc1a5ee1e975dc120744d7b7bdfb253b8d4b8f76` |
| [`exports/cldf/languages.csv`](../exports/cldf/languages.csv) | 6 historical & contact varieties (`Glottocode` + `ISO 639-3` + geo coordinates) | 1,539 | `576aded257f2a0bfa31d03a3fb1a6b8199b2e25a846f3a2c03d66efba8794c38` |
| [`exports/cldf/parameters.csv`](../exports/cldf/parameters.csv) | Normalized lexicographical concepts & headwords (`33,378` rows) | 4,137,442 | `689b1bf230f2b6e93fbee5c75116ba756210f2480e3b3e47e3bb5a92ec144f8c` |
| [`exports/cldf/forms.csv`](../exports/cldf/forms.csv) | Attested historical forms (`90,408` rows; post-W8B refresh: `121` CORRECTED / `38` VERIFIED_VARIANT / `3` VERIFIED_ILLEGIBLE / `90,246` raw) | 13,277,865 | `1bc66e771e5c023cd1fdc966fbbd312edbe22f2bbc0452fff188aa55c7080566` |
| [`exports/cldf/sources.bib`](../exports/cldf/sources.bib) | Complete BibTeX bibliographic records & archival shelfmarks for all 18 primary sources | 9,287 | `7ad544d85b7979f77f3f39c974d480380a480c5d4c5a07229d25137af2187149` |
| [`exports/cldf/README.md`](../exports/cldf/README.md) | CLDF 1.2 package specification & deterministic regeneration guide | 2,231 | `a6589b6979afdab16a864274200d7992faddd00634848c795d301c25e9b29758` |

### 7.2 TEI P5 XML Corpus Package (`exports/tei/`, 20 files, `11,896,033` bytes; `19` XMLs = `11,893,635` bytes `<= 15 MB`)

Deterministically regenerated via `python literature/tools/export_cldf_tei.py` after Wave 8B merge (`<app type="wave8-overlay">` apparatus synced cleanly across all books).

| Deliverable | Role / Scope | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`exports/tei/01_DHS_Hispanico_Sinicum.xml`](../exports/tei/01_DHS_Hispanico_Sinicum.xml) | TEI P5 XML (`folio-indexed-representative`, `1,103` pp., `<app type="wave8-overlay">`) | 839,336 | `d86a9a79628639629aa5f353578c716c1c42ab983e1bbbcf871fbbf8c81c3007` |
| [`exports/tei/02_UB_Ms1027.xml`](../exports/tei/02_UB_Ms1027.xml) | TEI P5 XML (`full`, `02_UB_Ms1027`, `<app type="wave8-overlay">` synced to W8B) | 188,555 | `688b3f9ddc9c3b4a989e36ef3c4ee8a49c62164a63d9d7cb060c44f8032a0ed3` |
| [`exports/tei/17_BNE_MSS6040.xml`](../exports/tei/17_BNE_MSS6040.xml) | TEI P5 XML (`full`, `17_BNE_MSS6040`, `<app type="wave8-overlay">` synced to W8B) | 421,445 | `542ca39541b20aa680c1b8b95ae9def1e9820425d1271b550ad26487a6f4f514` |
| [`exports/tei/18_BNE_R33396.xml`](../exports/tei/18_BNE_R33396.xml) | TEI P5 XML (`full`, `18_BNE_R33396`, `<app type="wave8-overlay">` synced to W8B) | 197,557 | `0e561685108616d849b7114c067eac5895d148e0355dff8d04d11ece152b5d5a` |
| [`exports/tei/19_BnF_Chinois9276.xml`](../exports/tei/19_BnF_Chinois9276.xml) | TEI P5 XML (`full`, `19_BnF_Chinois9276`, `<app type="wave8-overlay">` synced to W8B) | 182,924 | `18da7f5b7b092bec26678e5e76af4394ffdd27de7ddbf4819731174f961952da` |
| [`exports/tei/20_Angelica_Ms60.xml`](../exports/tei/20_Angelica_Ms60.xml) | TEI P5 XML (`full`, `20_Angelica_Ms60`, `<app type="wave8-overlay">` synced to W8B) | 216,640 | `81ba3373ddd4b7d3ac299f4bc5520b8d77e3d4e88059cefaa86bed87f3f24f3c` |
| [`exports/tei/21_ONB_Sin282A_131DA152.xml`](../exports/tei/21_ONB_Sin282A_131DA152.xml) | TEI P5 XML (`full`, `21_ONB_Sin282A_131DA152`, `<app type="wave8-overlay">` synced to W8B) | 538,087 | `8f4c97dce319e949e923f0b067e079170adc4ae18e0d6fd309d130c49cc68a04` |
| [`exports/tei/22_AUST_Tomo211.xml`](../exports/tei/22_AUST_Tomo211.xml) | TEI P5 XML (`full`, `22_AUST_Tomo211`, `<app type="wave8-overlay">` synced to W8B) | 66,708 | `98c91f0dd30b57100ac1b3a39503becef72b98d81e488bd97810afb465589d18` |
| [`exports/tei/B02_ONB_101F7281.xml`](../exports/tei/B02_ONB_101F7281.xml) | TEI P5 XML (`full`, `B02_ONB_101F7281`, `<app type="wave8-overlay">` synced to W8B) | 784,208 | `b43474fe83a7821f4a4c9a8d5d33f886e909da77c807c50efd714663308a1d70` |
| [`exports/tei/B05_AUST_Tomo214Bis.xml`](../exports/tei/B05_AUST_Tomo214Bis.xml) | TEI P5 XML (`full`, `B05_AUST_Tomo214Bis`, `<app type="wave8-overlay">` synced to W8B) | 69,258 | `a436da1d704c6cc0176e672e1d1158124d8e9c7173c88b74ac942e8b7af66bee` |
| [`exports/tei/B06_AUST_Tomo216.xml`](../exports/tei/B06_AUST_Tomo216.xml) | TEI P5 XML (`full`, `B06_AUST_Tomo216`, `<app type="wave8-overlay">` synced to W8B) | 223,623 | `ac4498da9fe0d979de8159294ecf2798d6cfb825dac3c604906bbc81940ee0f5` |
| [`exports/tei/B08_Bayer_1730_v1.xml`](../exports/tei/B08_Bayer_1730_v1.xml) | TEI P5 XML (`full`, `B08_Bayer_1730_v1`, `<app type="wave8-overlay">` synced to W8B) | 870,182 | `b622c718c298bf4c23e709da0d6b57e4700fd13b1ec65b6a743318d74259915a` |
| [`exports/tei/B08_Bayer_1730_v2.xml`](../exports/tei/B08_Bayer_1730_v2.xml) | TEI P5 XML (`full`, `B08_Bayer_1730_v2`, `<app type="wave8-overlay">` synced to W8B) | 785,957 | `9f9a679375a3e74bc1833f87063ddc5553220d5d017a075c21168fc3fd44d4ef` |
| [`exports/tei/B09_Diaz_1643_Leiden.xml`](../exports/tei/B09_Diaz_1643_Leiden.xml) | TEI P5 XML (`full`, `B09_Diaz_1643_Leiden`, `<app type="wave8-overlay">` synced to W8B) | 2,855,039 | `95e0a11a6756ed2bc04f6fd819b5fa1fe6296039651f6378bf0adcddd8971c58` |
| [`exports/tei/B09_Diaz_1643_SBB.xml`](../exports/tei/B09_Diaz_1643_SBB.xml) | TEI P5 XML (`full`, `B09_Diaz_1643_SBB`, `<app type="wave8-overlay">` synced to W8B) | 1,804,184 | `a85264609700b23988b8346fcc0094ff5b63f61beacfa1529318c37c8cbf8dc8` |
| [`exports/tei/B10_Varo_1703.xml`](../exports/tei/B10_Varo_1703.xml) | TEI P5 XML (`full`, `B10_Varo_1703`, `<app type="wave8-overlay">` synced to W8B) | 583,998 | `d2cbc703e1bbda450bf13957f7f2489c8b67bdd57255e33f4878f13a6a8651da` |
| [`exports/tei/B12_Dyer_1838.xml`](../exports/tei/B12_Dyer_1838.xml) | TEI P5 XML (`full`, `B12_Dyer_1838`, `<app type="wave8-overlay">` synced to W8B) | 747,449 | `b01d277799b466c95ec43e4242c8bf80585ade293fac3236c0a8a4ffd046baa7` |
| [`exports/tei/corpus_teiHeader.xml`](../exports/tei/corpus_teiHeader.xml) | Master `<teiCorpus>` header indexing all 18 sealed sources (`5,691` pp.) & Wave 8 Overlay rules | 18,374 | `ef63600669a5b57ef570d68c5139b1e0a02150bef8013705c1658cccac38bf35` |
| [`exports/tei/HAB_14vols.xml`](../exports/tei/HAB_14vols.xml) | TEI P5 XML (`full`, `HAB_14vols`, `<app type="wave8-overlay">` synced to W8B) | 500,111 | `4977d7270e4d837e8a8ff955d0b69613c4a6e3c093aff2de6192db76327bcf01` |
| [`exports/tei/README.md`](../exports/tei/README.md) | TEI P5 XML package architecture, file inventory (`11,893,635` B XML) & regeneration guide | 2,398 | `d3d9e85933b38f6cc2de683db50165fd37d25e91329d2b71546c40dd5e4c021a` |

### 7.3 Root Academic Citation & Zenodo Metadata (`2` files, `3,835` bytes)

| Deliverable | Role / Scope | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`CITATION.cff`](../CITATION.cff) | CFF 1.2.0 root citation metadata (`Liu, Weibin`, zero personal emails) | 1,673 | `7238d84f392ef7a3a07595e27d3513765fdf60b67505db579fa54361b76f6187` |
| [`.zenodo.json`](../.zenodo.json) | Zenodo open-science deposit metadata (`Liu, Weibin`, L12 copyright boundary declared) | 2,162 | `e78177a61e36021354be007ad1b8cabeb6395eaa221e89b95a3da11e7281e5a4` |

---

## 8. Wave 14 Publication-Ready Academic Manuscripts & Peer Review (`docs/papers/`)

| Deliverable | Role / Scope | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`docs/papers/PAPER_01_MANILA_TRILOGY_PHONETIC_LOANS.md`](../docs/papers/PAPER_01_MANILA_TRILOGY_PHONETIC_LOANS.md) | Item 15 Paper 1: Manila Trilogy (1593–1607) Spanish→Hokkien phonetic loans & sound-value reconstruction (`11,446` CJK, 8 tables, 38 refs) | 76,950 | `9e799b38250a658dde5a7c93fd3f2156cae96c8c82c789e9557c1eb51f81428f` |
| [`docs/papers/PAPER_02_DIAZ_1643_STEMMA_5733_HANZI.md`](../docs/papers/PAPER_02_DIAZ_1643_STEMMA_5733_HANZI.md) | Item 15 Paper 2: Díaz 1643 Leiden vs SBB stemma & 5,733-Hanzi early Guanhua collation (`11,807` CJK, 11 tables, 39 refs) | 79,629 | `620ceee85cde23dfd5f016929d61a7d5c549cc8244d18ea3638f7f645f58d5fc` |
| [`docs/papers/PAPER_03_ANGELICA_BNF_PARALLEL_ANCHORING.md`](../docs/papers/PAPER_03_ANGELICA_BNF_PARALLEL_ANCHORING.md) | Item 15 Paper 3: Rome Angelica Ms. 60 × Paris BnF Chinois 9276 parallel lexicon anchoring (`9,765` CJK, 7 tables, 31 refs) | 67,520 | `98b49d2a4aa39f15a9371a5a4ce55eeb7439e74e7d7c4a05d1363f679b45f075` |
| [`docs/papers/PAPER_04_EARLY_HOKKIEN_TONES_ORTHOGRAPHY_1620_1838.md`](../docs/papers/PAPER_04_EARLY_HOKKIEN_TONES_ORTHOGRAPHY_1620_1838.md) | Item 15 Paper 4: 1604–1838 quantitative Early Hokkien tones, orthography, phonology & syntax (`12,521` CJK, 8 tables, 40 refs) | 82,563 | `be3ecb8964f6a028a1d90c463428563be98e501b810653bd45ed9c3c7fbc7c9e` |
| [`docs/papers/PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md`](../docs/papers/PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md) | Item 15 Paper 5: Mega-Swarm historical corpus engineering methodology & RSI historiography sync (`10,235` CJK, 6 tables) | 62,124 | `48fb3e5c82086aa6f17c8368c90eedce3a0e3bab76ab960e2b830fbf304cc5c8` |
| `docs/papers/PEER_REVIEW_AUDIT_20261227.md` | Wave 14 independent 4-gate fact-check & multi-perspective academic peer review audit (`qa-w14-review`) | *(concurrent W14 build)* | *(see independent QA receipt)* |

---

## 9. Complete Unit & Integration Test Suite Registry (`tests/test_*.py`, `12` files, `217,231` bytes)

| Deliverable | Role / Scope | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [`tests/test_cldf_tei_export.py`](../tests/test_cldf_tei_export.py) | Wave 13 new: CLDF 1.2 CSVW, TEI P5 XML well-formedness, `CITATION.cff` & `.zenodo.json` (`7/7` PASS) | 16,707 | `2d0f5a9d795e98189503d1661fc41423a1d1de1abbe1b550c78b9450a1473eac` |
| [`tests/test_collect_adk_verdicts.py`](../tests/test_collect_adk_verdicts.py) | DHS adjudication collector unit tests | 7,532 | `43ba02347ea8ae974c434e533bc48b1940c8df9032fc9a419ebae7a2f21c6952` |
| [`tests/test_corpus_search.py`](../tests/test_corpus_search.py) | Wave 10/13 upgraded: 3-way search v2, `339` overlays, taxonomy, DHS M4, `--tailo`, `--with-gloss`, exports (`24/24` PASS) | 48,249 | `7e56fb889938ce2b4c9490fcc2e29e3ef1d07a7cf24b47c0fdd9f2d29503d580` |
| [`tests/test_corpus_workbench.py`](../tests/test_corpus_workbench.py) | Wave 13 new: Zero-CDN offline web workbench HTTP API, tile path-traversal guard & hygiene (`10/10` PASS) | 14,543 | `0d26e5b1b70b81aeb944ff7679ff0583bddf5c0dd259ae5bf3d6f7a8c03612e5` |
| [`tests/test_derived_glosses.py`](../tests/test_derived_glosses.py) | Wave 10 new: Physically isolated 17c Spanish/Latin → plain-Chinese gloss layer suite (`13/13` PASS) | 12,917 | `92030313d913d70af3d290be2342732195131f45281c72508d43bd1eea52a7cf` |
| [`tests/test_grade_calibration.py`](../tests/test_grade_calibration.py) | Calibration grading unit tests | 2,105 | `c99a5239934233e7ce78f8cce439c280eebbb798c62fed18c3c02544188245e1` |
| [`tests/test_ink_qa_tools.py`](../tests/test_ink_qa_tools.py) | DHS Ink QA tooling unit tests | 33,198 | `1e065a6da5da78e4f575e66e670649b17de37702bb2d73be039583a90fa58293` |
| [`tests/test_m1_backfill.py`](../tests/test_m1_backfill.py) | DHS M1 backfill unit tests | 11,073 | `4ca5dfaf650560f0ac6d7bd3c338542249bfbecf36e9b3b6e91d1806358e66e0` |
| [`tests/test_m4_assembler.py`](../tests/test_m4_assembler.py) | DHS v2 M4 assembler unit tests | 18,428 | `522b53ef01ac39cd0aa6e06c70f64a318ee7805d3e129feae8762ef071822683` |
| [`tests/test_m4_tools.py`](../tests/test_m4_tools.py) | DHS v2 M4 tooling unit tests | 13,794 | `f56048d4eed30e2d090e5e38673ee5763c97c2a1d9620366c018126e22ea1e80` |
| [`tests/test_p2_prescreen.py`](../tests/test_p2_prescreen.py) | Zero-visual-token prescreener & sharder unit tests | 6,263 | `bd784bb68fd08e582cf3f7189ad5fc98aa8f7e7c0a3e0f33da5725e2b0b183b1` |
| [`tests/test_seal_and_verify.py`](../tests/test_seal_and_verify.py) | Corpus seal & verification unit tests | 32,422 | `be72e34454a180eba95d6b09ad93f0ad075ce11fe23d93d6cf88fbefec60f054` |

---

## 10. Wave 14 Final Release Closure Documents

- **Repository Root Showcase:** [`README.md`](../README.md) (updated for the complete Items 1–16 Grand Release)
- **Master Catalog Addendum (this document):** [`docs/DELIVERABLES_MASTER_CATALOG_20261227.md`](DELIVERABLES_MASTER_CATALOG_20261227.md) (pairing with [`docs/DELIVERABLES_MASTER_CATALOG_20261226.md`](DELIVERABLES_MASTER_CATALOG_20261226.md) for Waves 1–9)
- **RSI Engineering Closure Record:** [`docs/rsi_records/RSI-20261227-01_ITEMS1_16_MEGA_ZERG_CLOSURE.md`](rsi_records/RSI-20261227-01_ITEMS1_16_MEGA_ZERG_CLOSURE.md) (with explicit sync pointer to [`PAPER_05`](papers/PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md))
