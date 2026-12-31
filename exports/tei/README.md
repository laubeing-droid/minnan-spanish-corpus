# TEI P5 XML Export — `minnan-spanish-corpus` (1592–1838)

This directory contains XML well-formed **TEI P5 XML** (`http://www.tei-c.org/ns/1.0`) representations generated deterministically from the 19 sealed historical sources and joined non-destructively with exact-record-bound Wave 8 overlays (`docs/qa_cross_audit/wave8_overlay_patches.jsonl`).

## Validation & Scope Boundaries (A19)

- **XML Well-Formedness Only (NOT yet Relax NG `tei_all.rng` validated)**: All TEI P5 XML files in this directory have been verified as **XML well-formed via Python `xml.etree.ElementTree`** (`tests/test_cldf_tei_export.py`), and **have NOT been validated against Relax NG `tei_all.rng`**.
- **`01_DHS_Hispanico_Sinicum.xml` Scope**: `01_DHS_Hispanico_Sinicum.xml` is **representative-folio indexed only** (`folio-indexed-representative`, preserving every `<pb>` page marker, all exact-bound Wave 8 `<app>` nodes, and sampled head/tail entries per page to stay within the `<= 15 MB` Git footprint budget) — it is **NOT** a full-book TEI transcription.
- **Image Binding**: `<pb facs="pXXXX"/>` coordinates refer to local PDF page indices; external archival image versions/IIIF URIs are **not permanently bound**.
- **Sibling CLDF 1.2 Export Status**: The companion `exports/cldf/` package has passed internal Python CSVW/referential integrity tests (`tests/test_cldf_tei_export.py`), and **has NOT yet been validated with external `pycldf validate`**.
- **Exact-Record Overlay Binding (A02)**: Only `EXACT_UNIQUE_BOUND` Wave 8 patches (315 bound; 24 `AMBIGUOUS_UNBOUND` strictly refused) are emitted in `<app type="wave8-overlay">` nodes; all Wave 8 overlays are AI visual-crop annotations (`ai_visual_crop_unverified_by_human_expert`).

## Architecture

- `corpus_teiHeader.xml`: Master `<teiCorpus>` header indexing all 19 historical texts with bibliographic shelfmarks, manuscript/print descriptions, language inventory (`<langUsage>`), diplomatic transcription rules, and Wave 8 Overlay editorial principles.
- `<book_id>.xml` (19 files): Per-book `<TEI>` documents with full `<teiHeader>` (`<msDesc>`, archival shelfmark, SHA-256 content anchor) and `<text><body>` organized by physical page (`<pb ed="pdf" facs="pXXXX"/>`).
- **Critical Apparatus for Wave 8 Overlay**: Every patched entry preserves the sealed diplomatic ink inside `<rdg type="diplomatic">` alongside the visually audited Wave 8 reading inside `<lem resp="#wave8-qa">` within `<app type="wave8-overlay">`.
- **Repository Footprint Budget**: Total XML size is `11,955,658` bytes (strictly `<= 15 MB`).

## File Inventory

| File | Mode | Pages | Bytes |
| --- | --- | ---: | ---: |
| `corpus_teiHeader.xml` | `corpus-header` | 5,753 (indexed) | 19,525 |
| `01_DHS_Hispanico_Sinicum.xml` | `folio-indexed-representative` | 1103 | 839,336 |
| `02_UB_Ms1027.xml` | `full` | 122 | 188,158 |
| `22_AUST_Tomo211.xml` | `full` | 10 | 66,043 |
| `20_Angelica_Ms60.xml` | `full` | 169 | 216,201 |
| `19_BnF_Chinois9276.xml` | `full` | 178 | 182,651 |
| `HAB_14vols.xml` | `full` | 461 | 500,111 |
| `18_BNE_R33396.xml` | `full` | 164 | 197,291 |
| `17_BNE_MSS6040.xml` | `full` | 315 | 421,445 |
| `21_ONB_Sin282A_131DA152.xml` | `full` | 559 | 538,087 |
| `B02_ONB_101F7281.xml` | `full` | 677 | 783,936 |
| `B03_BAV_RiservaV73_1593.xml` | `full` | 62 | 57,677 |
| `B05_AUST_Tomo214Bis.xml` | `full` | 10 | 69,258 |
| `B06_AUST_Tomo216.xml` | `full` | 20 | 222,707 |
| `B08_Bayer_1730_v1.xml` | `full` | 402 | 870,182 |
| `B08_Bayer_1730_v2.xml` | `full` | 410 | 785,957 |
| `B09_Diaz_1643_Leiden.xml` | `full` | 251 | 2,854,858 |
| `B09_Diaz_1643_SBB.xml` | `full` | 612 | 1,811,050 |
| `B10_Varo_1703.xml` | `full` | 147 | 583,736 |
| `B12_Dyer_1838.xml` | `full` | 81 | 747,449 |

## Regeneration & Validation

```bash
python literature/tools/export_cldf_tei.py
python -m unittest -v tests/test_cldf_tei_export.py
```
