# Canonical `section_type` Taxonomy (Derived Layer Only)

Deterministic, read-only mapping of all raw `section_type` / `layout_mode` labels across all 18 sealed corpus sources (1592–1838) into 8 canonical structural categories. No raw diplomatic JSON/JSONL files are modified; every indexed record preserves `raw_section_type` untouched alongside the derived `canonical_section` field.

- **Machine-readable mapping**: `docs/qa_cross_audit/section_type_taxonomy.json`
- **Books scanned**: `18`
- **Total pages scanned**: `5,691`
- **Total records scanned**: `106,756`
- **Distinct raw labels mapped**: `268` (`231` emitting records + `37` zero-record non-text/cover/blank labels; `0` unmapped)

## 1. Per-Category Summary

| Canonical Category | Raw Labels | Pages | Records | Record Share | Scope |
| --- | ---: | ---: | ---: | ---: | --- |
| `FRONT_MATTER` | 34 | 284 | 6,526 | 6.11% | Title pages, half-titles, prefaces, dedications, approbations, licenses, tables of contents, introductions, epistolae, and provenance front matter. |
| `BODY_LEXICON` | 35 | 2,380 | 52,347 | 49.03% | Dictionaries, vocabularies, bilingual glossaries, zazi lexicons, phrasebook glossaries, and lexical character plates. |
| `BODY_GRAMMAR` | 42 | 276 | 11,820 | 11.07% | Grammars (Arte de la Lengua Chio Chiu / Mandarina / Sangley, Bayer Grammatica), phonology and tone treatises, syllabaries, classifier and numeral paradigms. |
| `BODY_DOCTRINE_PROSE` | 46 | 1,467 | 18,859 | 17.67% | Doctrinal treatises, catechisms, confessionaries, theological/devotional prose, woodblock doctrinal texts, commentaries, and doctrinal diagrams. |
| `BODY_LITERARY_BILINGUAL` | 14 | 392 | 5,718 | 5.36% | Literary, classical, and bilingual parallel texts (Beng Sim Po Cam, Ta Hio, Vita Confucii, Xiaojing leaf), conversational dialogues, verse, and phonetic narratives. |
| `BODY_COMMERCIAL_FOLKLIFE` | 12 | 99 | 1,778 | 1.67% | Account ledgers, correspondence/envelopes, medical texts and recipes, calendar, watches, currency, and measures tables. |
| `INDEX_APPENDIX` | 18 | 83 | 9,490 | 8.89% | Radical indexes and tables, back indexes, colophons, errata, bound-in reviews, manuscript notes, inserted slips, and paratextual appendices. |
| `BLANK_COVER_NONTEXT` | 67 | 710 | 218 | 0.20% | Blank leaves/versos, showthrough/bleedthrough pages, covers, bindings, spines, pastedowns, endpapers, flyleaves, color charts, digitization targets, and duplicate scans. |
| **TOTAL** | **268** | **5,691** | **106,756** | **100.00%** | All 18 sealed corpus sources |

## 2. Per-Book Canonical Record Counts

| Book ID | Raw Labels | Pages | Total Recs | FRONT | LEXICON | GRAMMAR | DOCTRINE | LITERARY | COMM/FOLK | INDEX/APP | BLANK/COV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `01_DHS_Hispanico_Sinicum` | 3 | 1,103 | 21,235 | 0 | 21,235 | 0 | 0 | 0 | 0 | 0 | 0 |
| `02_UB_Ms1027` | 21 | 122 | 1,370 | 1 | 0 | 1,207 | 0 | 0 | 140 | 0 | 22 |
| `22_AUST_Tomo211` | 8 | 10 | 555 | 3 | 0 | 309 | 243 | 0 | 0 | 0 | 0 |
| `20_Angelica_Ms60` | 9 | 169 | 1,077 | 0 | 810 | 0 | 0 | 267 | 0 | 0 | 0 |
| `19_BnF_Chinois9276` | 14 | 178 | 1,039 | 0 | 884 | 0 | 0 | 155 | 0 | 0 | 0 |
| `HAB_14vols` | 25 | 461 | 4,885 | 5 | 3,078 | 0 | 0 | 149 | 1,638 | 14 | 1 |
| `18_BNE_R33396` | 21 | 164 | 1,748 | 31 | 0 | 0 | 1,672 | 1 | 0 | 20 | 24 |
| `17_BNE_MSS6040` | 14 | 315 | 4,122 | 169 | 0 | 0 | 0 | 3,925 | 0 | 0 | 28 |
| `21_ONB_Sin282A_131DA152` | 34 | 559 | 5,201 | 305 | 0 | 0 | 4,857 | 0 | 0 | 7 | 32 |
| `B02_ONB_101F7281` | 31 | 677 | 6,273 | 384 | 0 | 0 | 5,870 | 0 | 0 | 2 | 17 |
| `B05_AUST_Tomo214Bis` | 3 | 10 | 476 | 6 | 464 | 0 | 0 | 0 | 0 | 0 | 6 |
| `B06_AUST_Tomo216` | 5 | 20 | 2,006 | 16 | 1,981 | 0 | 0 | 0 | 0 | 0 | 9 |
| `B08_Bayer_1730_v1` | 49 | 402 | 11,729 | 5,367 | 377 | 4,482 | 1,438 | 0 | 0 | 16 | 49 |
| `B08_Bayer_1730_v2` | 36 | 410 | 11,602 | 120 | 5,943 | 0 | 4,214 | 1,221 | 0 | 104 | 0 |
| `B09_Diaz_1643_Leiden` | 13 | 251 | 14,582 | 0 | 7,939 | 0 | 0 | 0 | 0 | 6,637 | 6 |
| `B09_Diaz_1643_SBB` | 13 | 612 | 7,179 | 6 | 7,171 | 0 | 0 | 0 | 0 | 2 | 0 |
| `B10_Varo_1703` | 19 | 147 | 7,110 | 63 | 0 | 5,185 | 565 | 0 | 0 | 1,285 | 12 |
| `B12_Dyer_1838` | 18 | 81 | 4,567 | 50 | 2,465 | 637 | 0 | 0 | 0 | 1,403 | 12 |
| **TOTAL (18 books)** | **268** | **5,691** | **106,756** | **6,526** | **52,347** | **11,820** | **18,859** | **5,718** | **1,778** | **9,490** | **218** |

## 3. Complete Deterministic Raw-to-Canonical Mapping (`268` Labels)

### `FRONT_MATTER` (34 labels, 284 pages, 6,526 records)

| Raw `section_type` / `layout_mode` | Pages | Records | Books |
| --- | ---: | ---: | --- |
| `preface` | 167 | 4,578 | `21_ONB_Sin282A_131DA152`, `B02_ONB_101F7281`, `B08_Bayer_1730_v1` |
| `dedication` | 21 | 423 | `B08_Bayer_1730_v1`, `B08_Bayer_1730_v2` |
| `epistola` | 12 | 305 | `B08_Bayer_1730_v1` |
| `title_page` | 12 | 195 | `17_BNE_MSS6040`, `B02_ONB_101F7281`, `B05_AUST_Tomo214Bis`, `B06_AUST_Tomo216`, `B08_Bayer_1730_v1`, `B08_Bayer_1730_v2`, `B10_Varo_1703`, `B12_Dyer_1838` |
| `spanish_front_matter` | 7 | 136 | `21_ONB_Sin282A_131DA152` |
| `table_of_contents` | 12 | 109 | `21_ONB_Sin282A_131DA152` |
| `dedication_spanish` | 4 | 92 | `17_BNE_MSS6040` |
| `spanish_approbation` | 3 | 82 | `B02_ONB_101F7281` |
| `spanish_dedication` | 3 | 77 | `B02_ONB_101F7281` |
| `propositio_clavis_sinicae` | 2 | 48 | `B08_Bayer_1730_v1` |
| `preface_spanish` | 3 | 47 | `17_BNE_MSS6040` |
| `manuscript_provenance_note` | 2 | 42 | `B10_Varo_1703` |
| `praefatio` | 2 | 40 | `B08_Bayer_1730_v1` |
| `front_matter_errata_and_plate_index` | 2 | 32 | `B08_Bayer_1730_v1` |
| `section_title` | 2 | 32 | `B08_Bayer_1730_v1` |
| `ad_lectorem` | 1 | 31 | `B08_Bayer_1730_v1` |
| `spanish_license_and_approbation` | 1 | 31 | `B02_ONB_101F7281` |
| `introduction` | 2 | 29 | `B12_Dyer_1838` |
| `epistola_body` | 1 | 28 | `B08_Bayer_1730_v1` |
| `spanish_license` | 1 | 25 | `B02_ONB_101F7281` |
| `half_title` | 3 | 24 | `B08_Bayer_1730_v1`, `B08_Bayer_1730_v2` |
| `PROVENANCE_NOTE` | 2 | 23 | `18_BNE_R33396` |
| `epistola_title` | 1 | 22 | `B08_Bayer_1730_v1` |
| `spanish_title_page` | 2 | 19 | `21_ONB_Sin282A_131DA152`, `B02_ONB_101F7281` |
| `preface_hanzi` | 3 | 18 | `17_BNE_MSS6040` |
| `introduction_and_treatise_start` | 1 | 10 | `B12_Dyer_1838` |
| `TITLE_COVER` | 1 | 8 | `18_BNE_R33396` |
| `front_matter_note` | 1 | 6 | `B09_Diaz_1643_SBB` |
| `COVER_TITLE` | 3 | 5 | `HAB_14vols` |
| `title_verso` | 2 | 5 | `B08_Bayer_1730_v1`, `B10_Varo_1703` |
| `ARCHIVAL_COVER_AND_TITLE_LABEL` | 1 | 3 | `22_AUST_Tomo211` |
| `TITLE_AND_PROVENANCE` | 1 | 1 | `02_UB_Ms1027` |
| `FRONT_MATTER_TITLE_DEDICATION` | 2 | 0 | `19_BnF_Chinois9276`, `20_Angelica_Ms60` |
| `SHELFMARK_AND_PROVENANCE_NOTE` | 1 | 0 | `20_Angelica_Ms60` |

### `BODY_LEXICON` (35 labels, 2,380 pages, 52,347 records)

| Raw `section_type` / `layout_mode` | Pages | Records | Books |
| --- | ---: | ---: | --- |
| `DHS_4COL_BILINGUAL` | 1,082 | 20,673 | `01_DHS_Hispanico_Sinicum` |
| `dictionary_entries` | 238 | 5,290 | `B05_AUST_Tomo214Bis`, `B09_Diaz_1643_Leiden`, `B09_Diaz_1643_SBB` |
| `dictionary` | 275 | 4,620 | `B09_Diaz_1643_Leiden`, `B09_Diaz_1643_SBB` |
| `dictionary_body` | 115 | 3,633 | `B06_AUST_Tomo216`, `B09_Diaz_1643_Leiden`, `B09_Diaz_1643_SBB` |
| `dictionary_spread` | 50 | 1,926 | `B09_Diaz_1643_Leiden` |
| `dictionary_entry` | 150 | 1,800 | `B09_Diaz_1643_SBB` |
| `ZAZI_LEXICON_PRIMARY` | 107 | 1,694 | `19_BnF_Chinois9276`, `20_Angelica_Ms60` |
| `BILINGUAL_GLOSSARY` | 64 | 1,596 | `HAB_14vols` |
| `vocabulary` | 26 | 1,318 | `B12_Dyer_1838` |
| `lexicon_entries` | 25 | 1,222 | `B08_Bayer_1730_v2` |
| `lexicon_sinicum_latine_explicatum` | 25 | 1,202 | `B08_Bayer_1730_v2` |
| `lexicon_latin_explication` | 25 | 1,192 | `B08_Bayer_1730_v2` |
| `lexicon` | 25 | 1,172 | `B08_Bayer_1730_v2` |
| `vocabulary_table` | 21 | 1,070 | `B12_Dyer_1838` |
| `GLOSSARY_THEMATIC` | 9 | 928 | `HAB_14vols` |
| `hanzi_plate` | 21 | 418 | `B08_Bayer_1730_v1`, `B08_Bayer_1730_v2` |
| `DHS_2COL_SUPPLEMENT_NO_HANZI` | 11 | 373 | `01_DHS_Hispanico_Sinicum` |
| `lexicon_sinicum_text` | 8 | 352 | `B08_Bayer_1730_v2` |
| `lexicon_entry` | 11 | 307 | `B08_Bayer_1730_v2` |
| `PHRASEBOOK_GLOSSARY` | 14 | 278 | `HAB_14vols` |
| `dictionary_body_with_section_header` | 2 | 244 | `B06_AUST_Tomo216` |
| `4_COLUMN_STANDARD` | 10 | 189 | `01_DHS_Hispanico_Sinicum` |
| `plate` | 18 | 158 | `B08_Bayer_1730_v1`, `B08_Bayer_1730_v2` |
| `character_plate` | 13 | 123 | `B08_Bayer_1730_v2` |
| `lexicon_sinicum_plate` | 11 | 115 | `B08_Bayer_1730_v2` |
| `GLOSSARY_AND_DIALOGUES` | 1 | 96 | `HAB_14vols` |
| `HOKKIEN_SPANISH_GLOSSARY` | 5 | 92 | `HAB_14vols` |
| `HOKKIEN_SPANISH_PHRASEBOOK` | 6 | 83 | `HAB_14vols` |
| `vocabulary_and_index` | 1 | 77 | `B12_Dyer_1838` |
| `plate_hanzi_table` | 4 | 38 | `B08_Bayer_1730_v2` |
| `dictionary_entries_and_insert` | 2 | 36 | `B09_Diaz_1643_Leiden` |
| `hanzi_vocabulary_plate` | 2 | 17 | `B08_Bayer_1730_v2` |
| `dictionary_entries_colophon` | 1 | 6 | `B09_Diaz_1643_SBB` |
| `MIXED_GLOSSARY_AND_NOTE` | 1 | 5 | `HAB_14vols` |
| `hanzi_vocabulary_and_illustration_plate` | 1 | 4 | `B08_Bayer_1730_v2` |

### `BODY_GRAMMAR` (42 labels, 276 pages, 11,820 records)

| Raw `section_type` / `layout_mode` | Pages | Records | Books |
| --- | ---: | ---: | --- |
| `grammar_text` | 94 | 4,281 | `B08_Bayer_1730_v1`, `B10_Varo_1703` |
| `grammar_body` | 45 | 2,591 | `B08_Bayer_1730_v1`, `B10_Varo_1703` |
| `NUMERAL_TABLE` | 13 | 387 | `02_UB_Ms1027` |
| `grammar_wordlist` | 7 | 344 | `B08_Bayer_1730_v1` |
| `GRAMMAR_PROSE_AND_EXAMPLES` | 16 | 328 | `02_UB_Ms1027` |
| `syllabary` | 2 | 300 | `B08_Bayer_1730_v1` |
| `CLASSIFIER_TABLE` | 14 | 282 | `02_UB_Ms1027` |
| `ARTE_SANGLEY_GRAMMAR` | 3 | 235 | `22_AUST_Tomo211` |
| `grammar_paradigm` | 6 | 234 | `B08_Bayer_1730_v1` |
| `grammar_chapter_start` | 6 | 215 | `B08_Bayer_1730_v1` |
| `grammar_adverbs` | 5 | 206 | `B08_Bayer_1730_v1` |
| `grammar_conjugations` | 5 | 206 | `B08_Bayer_1730_v1` |
| `grammar_body_manuscript` | 4 | 204 | `B10_Varo_1703` |
| `GRAMMAR_PROSE_AND_TABLE` | 11 | 190 | `02_UB_Ms1027` |
| `grammar_pronouns` | 4 | 183 | `B08_Bayer_1730_v1` |
| `tone_treatise_and_examples` | 3 | 150 | `B12_Dyer_1838` |
| `tone_examples_and_treatise` | 3 | 144 | `B12_Dyer_1838` |
| `syllabary_and_grammar` | 1 | 135 | `B08_Bayer_1730_v1` |
| `grammar_nouns` | 3 | 107 | `B08_Bayer_1730_v1` |
| `tone_treatise` | 5 | 95 | `B12_Dyer_1838` |
| `manuscript_table` | 1 | 93 | `B10_Varo_1703` |
| `manuscript_replacement` | 2 | 81 | `B10_Varo_1703` |
| `grammar_text_duplicate_scan` | 2 | 76 | `B08_Bayer_1730_v1` |
| `ARTE_SANGLEY_GRAMMAR_CONCLUSION` | 1 | 74 | `22_AUST_Tomo211` |
| `phonology_loanwords` | 2 | 67 | `B08_Bayer_1730_v1` |
| `tones` | 2 | 64 | `B08_Bayer_1730_v1` |
| `tone_examples_tables` | 1 | 63 | `B12_Dyer_1838` |
| `tone_table_and_examples` | 1 | 59 | `B12_Dyer_1838` |
| `grammar_numerals` | 1 | 51 | `B08_Bayer_1730_v1` |
| `phonology_and_tones` | 1 | 51 | `B08_Bayer_1730_v1` |
| `phonology_rules` | 1 | 44 | `B08_Bayer_1730_v1` |
| `grammar_comparison` | 1 | 40 | `B08_Bayer_1730_v1` |
| `grammar_conjunctions` | 1 | 36 | `B08_Bayer_1730_v1` |
| `tone_comparison_tables` | 1 | 30 | `B12_Dyer_1838` |
| `tone_treatise_exceptions` | 1 | 30 | `B12_Dyer_1838` |
| `tones_and_minnan_note` | 1 | 29 | `B08_Bayer_1730_v1` |
| `tones_diagram` | 1 | 29 | `B08_Bayer_1730_v1` |
| `tone_treatise_tables` | 1 | 28 | `B12_Dyer_1838` |
| `tones_introduction` | 1 | 19 | `B12_Dyer_1838` |
| `tones_introduction_and_vocabulary` | 1 | 19 | `B12_Dyer_1838` |
| `GRAMMAR_TABLE` | 1 | 16 | `02_UB_Ms1027` |
| `PROLOGUE_AND_GRAMMAR_TEXT` | 1 | 4 | `02_UB_Ms1027` |

### `BODY_DOCTRINE_PROSE` (46 labels, 1,467 pages, 18,859 records)

| Raw `section_type` / `layout_mode` | Pages | Records | Books |
| --- | ---: | ---: | --- |
| `body` | 721 | 7,355 | `21_ONB_Sin282A_131DA152`, `B02_ONB_101F7281`, `B08_Bayer_1730_v1` |
| `body_text` | 193 | 2,705 | `21_ONB_Sin282A_131DA152`, `B08_Bayer_1730_v1`, `B08_Bayer_1730_v2` |
| `commentary` | 51 | 1,657 | `B08_Bayer_1730_v2` |
| `main_text` | 69 | 806 | `21_ONB_Sin282A_131DA152`, `B02_ONB_101F7281`, `B08_Bayer_1730_v2` |
| `hanzi_woodblock_body` | 81 | 804 | `21_ONB_Sin282A_131DA152` |
| `WOODBLOCK_TEXT_PRIMARY` | 60 | 767 | `18_BNE_R33396` |
| `commentary_prose` | 25 | 740 | `B08_Bayer_1730_v2` |
| `chapter_start` | 20 | 702 | `21_ONB_Sin282A_131DA152`, `B02_ONB_101F7281`, `B08_Bayer_1730_v1`, `B08_Bayer_1730_v2`, `B10_Varo_1703` |
| `table_and_text` | 10 | 303 | `B08_Bayer_1730_v2` |
| `MAIN_TEXT_HANZI` | 20 | 281 | `18_BNE_R33396` |
| `body_text_with_heading` | 28 | 280 | `21_ONB_Sin282A_131DA152` |
| `MAIN_TEXT` | 20 | 248 | `18_BNE_R33396` |
| `BODY_TEXT` | 20 | 232 | `18_BNE_R33396` |
| `body_prose` | 25 | 225 | `B02_ONB_101F7281` |
| `prayer_interlinear` | 7 | 199 | `B08_Bayer_1730_v1` |
| `chapter_opening` | 7 | 171 | `21_ONB_Sin282A_131DA152`, `B08_Bayer_1730_v2` |
| `eucharist_communion_instruction` | 18 | 165 | `21_ONB_Sin282A_131DA152` |
| `FOLDOUT_DIAGRAM_PRIMARY` | 4 | 110 | `18_BNE_R33396` |
| `rosary_mysteries` | 11 | 101 | `21_ONB_Sin282A_131DA152` |
| `hanzi_body` | 11 | 99 | `B02_ONB_101F7281` |
| `body_with_item_heading` | 7 | 70 | `21_ONB_Sin282A_131DA152` |
| `section_start` | 7 | 70 | `B02_ONB_101F7281` |
| `indulgences_exposition` | 7 | 64 | `21_ONB_Sin282A_131DA152` |
| `eucharist_communion_prayer` | 7 | 63 | `21_ONB_Sin282A_131DA152` |
| `CATECHISM_QA_DIALOGUE` | 1 | 57 | `22_AUST_Tomo211` |
| `CATECHISM_DOCTRINAL_LISTS` | 1 | 55 | `22_AUST_Tomo211` |
| `CATECHISM_PRAYERS_REZO_VAGO` | 1 | 54 | `22_AUST_Tomo211` |
| `chapter_heading_and_body` | 5 | 50 | `21_ONB_Sin282A_131DA152`, `B02_ONB_101F7281` |
| `body_with_hanzi` | 2 | 50 | `B08_Bayer_1730_v1` |
| `body_with_diagram` | 2 | 49 | `B08_Bayer_1730_v1` |
| `body_diagram` | 4 | 46 | `B02_ONB_101F7281` |
| `CONFESIONARIO_INTERROGATION_V2` | 1 | 39 | `22_AUST_Tomo211` |
| `CONFESIONARIO_INTERROGATION_V1` | 1 | 38 | `22_AUST_Tomo211` |
| `confraternity_rules` | 4 | 37 | `21_ONB_Sin282A_131DA152` |
| `TITLE_AND_MAIN_TEXT` | 1 | 23 | `18_BNE_R33396` |
| `illustrated_text` | 2 | 20 | `B02_ONB_101F7281` |
| `chapter_title` | 2 | 19 | `B02_ONB_101F7281` |
| `indulgences_intro` | 2 | 18 | `21_ONB_Sin282A_131DA152` |
| `diagram` | 2 | 15 | `B02_ONB_101F7281` |
| `CHAPTER_START` | 1 | 11 | `18_BNE_R33396` |
| `illustration_diagram` | 1 | 11 | `B02_ONB_101F7281` |
| `body_with_section_heading` | 1 | 10 | `B02_ONB_101F7281` |
| `chapter_heading` | 1 | 10 | `21_ONB_Sin282A_131DA152` |
| `creed` | 1 | 10 | `B02_ONB_101F7281` |
| `illustrated_body` | 1 | 10 | `B02_ONB_101F7281` |
| `rosary_instruction` | 1 | 10 | `21_ONB_Sin282A_131DA152` |

### `BODY_LITERARY_BILINGUAL` (14 labels, 392 pages, 5,718 records)

| Raw `section_type` / `layout_mode` | Pages | Records | Books |
| --- | ---: | ---: | --- |
| `spanish_translation` | 144 | 3,013 | `17_BNE_MSS6040` |
| `hanzi_text` | 144 | 863 | `17_BNE_MSS6040` |
| `parallel_text` | 9 | 423 | `B08_Bayer_1730_v2` |
| `CONVERSATIONAL_PHRASES_PRIMARY` | 58 | 422 | `19_BnF_Chinois9276`, `20_Angelica_Ms60` |
| `vita_confucii` | 13 | 366 | `B08_Bayer_1730_v2` |
| `interlinear_gloss` | 5 | 255 | `B08_Bayer_1730_v2` |
| `ta_hio_text` | 4 | 177 | `B08_Bayer_1730_v2` |
| `DIALOGUES` | 2 | 96 | `HAB_14vols` |
| `PHONETIC_TEXT` | 5 | 40 | `HAB_14vols` |
| `chapter_1_spanish` | 2 | 37 | `17_BNE_MSS6040` |
| `LOOSE_SLIP_VERSE` | 2 | 13 | `HAB_14vols` |
| `chapter_1_hanzi` | 2 | 12 | `17_BNE_MSS6040` |
| `PARATEXT_SONNET_SPANISH` | 1 | 1 | `18_BNE_R33396` |
| `INSERTED_CHINESE_LEAF_XIAOJING` | 1 | 0 | `19_BnF_Chinois9276` |

### `BODY_COMMERCIAL_FOLKLIFE` (12 labels, 99 pages, 1,778 records)

| Raw `section_type` / `layout_mode` | Pages | Records | Books |
| --- | ---: | ---: | --- |
| `ACCOUNT_LEDGER` | 79 | 1,463 | `HAB_14vols` |
| `LETTER` | 5 | 56 | `HAB_14vols` |
| `CALENDAR_TABLE` | 2 | 46 | `02_UB_Ms1027` |
| `MEDICAL_TEXT` | 2 | 42 | `HAB_14vols` |
| `TIME_AND_WATCHES_TABLE` | 2 | 42 | `02_UB_Ms1027` |
| `MIXED_ACCOUNT_AND_GLOSSARY` | 1 | 39 | `HAB_14vols` |
| `WATCHES_AND_CURRENCY_MEASURES_TABLE` | 1 | 27 | `02_UB_Ms1027` |
| `MEDICAL_RECIPES` | 2 | 23 | `HAB_14vols` |
| `CLASSIFIER_AND_CALENDAR_TABLE` | 1 | 17 | `02_UB_Ms1027` |
| `MEDICAL_RECIPE` | 1 | 10 | `HAB_14vols` |
| `MEASURES_TABLE` | 1 | 8 | `02_UB_Ms1027` |
| `LETTER_ENVELOPE` | 2 | 5 | `HAB_14vols` |

### `INDEX_APPENDIX` (18 labels, 83 pages, 9,490 records)

| Raw `section_type` / `layout_mode` | Pages | Records | Books |
| --- | ---: | ---: | --- |
| `radical_index_spread` | 15 | 3,287 | `B09_Diaz_1643_Leiden` |
| `radical_index` | 16 | 3,066 | `B09_Diaz_1643_Leiden` |
| `index` | 10 | 1,403 | `B12_Dyer_1838` |
| `bound_in_review` | 12 | 1,032 | `B10_Varo_1703` |
| `radical_table` | 2 | 282 | `B09_Diaz_1643_Leiden` |
| `manuscript_notes` | 3 | 233 | `B10_Varo_1703` |
| `hanzi_radical_plate` | 5 | 61 | `B08_Bayer_1730_v2` |
| `colophon` | 4 | 45 | `21_ONB_Sin282A_131DA152`, `B02_ONB_101F7281`, `B08_Bayer_1730_v1`, `B10_Varo_1703` |
| `errata` | 1 | 43 | `B08_Bayer_1730_v2` |
| `WOODBLOCK_COLOPHON_PRIMARY` | 1 | 14 | `18_BNE_R33396` |
| `MISCELLANEOUS_NOTES` | 1 | 13 | `HAB_14vols` |
| `PARATEXT_NOTE_SPANISH` | 6 | 6 | `18_BNE_R33396` |
| `inserted_slip` | 1 | 2 | `B09_Diaz_1643_SBB` |
| `marginalia_and_blank` | 1 | 2 | `B09_Diaz_1643_Leiden` |
| `MISCELLANEOUS_NOTE` | 1 | 1 | `HAB_14vols` |
| `BOUND_APPENDIX_LETTER` | 2 | 0 | `20_Angelica_Ms60` |
| `BOUND_APPENDIX_LETTER_ENVELOPE` | 1 | 0 | `20_Angelica_Ms60` |
| `EUROPEAN_NOTE` | 1 | 0 | `HAB_14vols` |

### `BLANK_COVER_NONTEXT` (67 labels, 710 pages, 218 records)

| Raw `section_type` / `layout_mode` | Pages | Records | Books |
| --- | ---: | ---: | --- |
| `duplicate_scan` | 3 | 48 | `B08_Bayer_1730_v1` |
| `library_flyleaf` | 3 | 24 | `17_BNE_MSS6040` |
| `cover` | 10 | 23 | `B05_AUST_Tomo214Bis`, `B08_Bayer_1730_v2`, `B09_Diaz_1643_Leiden`, `B09_Diaz_1643_SBB`, `B10_Varo_1703`, `B12_Dyer_1838` |
| `binding_cover` | 4 | 15 | `17_BNE_MSS6040`, `B02_ONB_101F7281`, `B06_AUST_Tomo216` |
| `calibration_color_chart` | 2 | 12 | `21_ONB_Sin282A_131DA152` |
| `FOLDOUT_VERSO_SHOWTHROUGH` | 8 | 8 | `18_BNE_R33396` |
| `BLANK_ENDPAPER` | 14 | 7 | `02_UB_Ms1027` |
| `flyleaf` | 10 | 7 | `21_ONB_Sin282A_131DA152`, `B02_ONB_101F7281` |
| `front_cover` | 1 | 7 | `21_ONB_Sin282A_131DA152` |
| `manuscript_flyleaf` | 1 | 7 | `B10_Varo_1703` |
| `COVER_OR_BLANK` | 23 | 6 | `02_UB_Ms1027` |
| `endpaper` | 10 | 5 | `B02_ONB_101F7281`, `B08_Bayer_1730_v1`, `B08_Bayer_1730_v2`, `B10_Varo_1703` |
| `microfilm_title_card` | 1 | 5 | `B06_AUST_Tomo216` |
| `MODERN_FLYLEAF` | 1 | 4 | `18_BNE_R33396` |
| `blank` | 49 | 3 | `17_BNE_MSS6040`, `B08_Bayer_1730_v1`, `B08_Bayer_1730_v2`, `B09_Diaz_1643_Leiden`, `B09_Diaz_1643_SBB`, `B10_Varo_1703` |
| `BLANK_FLYLEAF` | 14 | 3 | `02_UB_Ms1027`, `18_BNE_R33396` |
| `BLANK_RULED_GRID` | 7 | 3 | `02_UB_Ms1027` |
| `back_endpaper` | 1 | 3 | `21_ONB_Sin282A_131DA152` |
| `back_pastedown` | 1 | 3 | `21_ONB_Sin282A_131DA152` |
| `endpaper_notes` | 1 | 3 | `B09_Diaz_1643_Leiden` |
| `BLANK_GRID` | 2 | 2 | `02_UB_Ms1027` |
| `MODERN_FLYLEAF_BLANK` | 2 | 2 | `18_BNE_R33396` |
| `PARATEXT_SHELFMARK_ENDPAPER` | 2 | 2 | `18_BNE_R33396` |
| `PARATEXT_VERSO_SHOWTHROUGH` | 2 | 2 | `18_BNE_R33396` |
| `back_flyleaf` | 1 | 2 | `21_ONB_Sin282A_131DA152` |
| `color_target` | 1 | 2 | `B02_ONB_101F7281` |
| `BLANK` | 163 | 1 | `HAB_14vols` |
| `blank_verso` | 52 | 1 | `17_BNE_MSS6040`, `B02_ONB_101F7281`, `B08_Bayer_1730_v1`, `B08_Bayer_1730_v2`, `B10_Varo_1703` |
| `COVER_OR_BINDING` | 3 | 1 | `02_UB_Ms1027` |
| `VERSO_SHOWTHROUGH` | 2 | 1 | `18_BNE_R33396` |
| `BINDING_COVER` | 1 | 1 | `18_BNE_R33396` |
| `DUPLICATE_RESHOOT_WITH_COLOR_CHART` | 1 | 1 | `02_UB_Ms1027` |
| `LIBRARY_STAMP_ENDPAPER` | 1 | 1 | `02_UB_Ms1027` |
| `SIGNATURE_ENDPAPER` | 1 | 1 | `02_UB_Ms1027` |
| `WOODBLOCK_VERSO_BLANK_SHOWTHROUGH` | 1 | 1 | `18_BNE_R33396` |
| `front_pastedown` | 1 | 1 | `21_ONB_Sin282A_131DA152` |
| `BLANK_VERSO_BLEEDTHROUGH` | 83 | 0 | `19_BnF_Chinois9276` |
| `TRANSLUCENT_SHOWTHROUGH_DUPLICATE` | 79 | 0 | `20_Angelica_Ms60` |
| `HAB_BINDING_COVER` | 52 | 0 | `HAB_14vols` |
| `HAB_LICENSE` | 28 | 0 | `HAB_14vols` |
| `BLANK_LEAF` | 12 | 0 | `19_BnF_Chinois9276`, `HAB_14vols` |
| `blank_leaf` | 9 | 0 | `B10_Varo_1703` |
| `blank_flyleaf` | 6 | 0 | `17_BNE_MSS6040`, `21_ONB_Sin282A_131DA152` |
| `binding_edge` | 5 | 0 | `B02_ONB_101F7281`, `B09_Diaz_1643_SBB` |
| `blank_plate_verso` | 5 | 0 | `B08_Bayer_1730_v1`, `B08_Bayer_1730_v2` |
| `blank_ruled` | 5 | 0 | `21_ONB_Sin282A_131DA152`, `B09_Diaz_1643_Leiden` |
| `BLANK_VERSO` | 3 | 0 | `19_BnF_Chinois9276` |
| `blank_page` | 2 | 0 | `B08_Bayer_1730_v1`, `B08_Bayer_1730_v2` |
| `endpaper_note` | 2 | 0 | `B09_Diaz_1643_SBB` |
| `spine` | 2 | 0 | `21_ONB_Sin282A_131DA152`, `B09_Diaz_1643_SBB` |
| `BACK_MATTER_BINDING_COVER` | 1 | 0 | `19_BnF_Chinois9276` |
| `BACK_MATTER_PASTEDOWN` | 1 | 0 | `19_BnF_Chinois9276` |
| `BINDING_FRONT_COVER` | 1 | 0 | `19_BnF_Chinois9276` |
| `BINDING_INSIDE_FRONT_COVER` | 1 | 0 | `19_BnF_Chinois9276` |
| `BLANK_LEAF_WITH_TRANSFER` | 1 | 0 | `19_BnF_Chinois9276` |
| `BLANK_NUMBERED_RECTO` | 1 | 0 | `19_BnF_Chinois9276` |
| `FLYLEAF_FRONT` | 1 | 0 | `19_BnF_Chinois9276` |
| `MODERN_BACK_COVER` | 1 | 0 | `20_Angelica_Ms60` |
| `MODERN_PUBLISHER_COVER` | 1 | 0 | `20_Angelica_Ms60` |
| `back_cover` | 1 | 0 | `21_ONB_Sin282A_131DA152` |
| `binding_spine` | 1 | 0 | `B02_ONB_101F7281` |
| `blank_cover` | 1 | 0 | `B08_Bayer_1730_v2` |
| `blank_with_showthrough` | 1 | 0 | `B02_ONB_101F7281` |
| `blank_woodblock_grid` | 1 | 0 | `21_ONB_Sin282A_131DA152` |
| `color_chart` | 1 | 0 | `B09_Diaz_1643_SBB` |
| `digitization_target` | 1 | 0 | `B10_Varo_1703` |
| `rear_pastedown` | 1 | 0 | `17_BNE_MSS6040` |
