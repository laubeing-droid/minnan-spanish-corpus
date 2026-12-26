# CLDF 1.2 Export — `minnan-spanish-corpus` (1592–1838)

This directory contains a deterministic, Frictionless CSVW / **CLDF 1.2 Wordlist** package derived read-only from the 18 sealed historical sources indexed in `corpus_index/corpus_manifest.json` and joined non-destructively with `docs/qa_cross_audit/wave8_overlay_patches.jsonl`.

## Files

| File | Role | Rows / Entries |
| --- | --- | ---: |
| `cldf-metadata.json` | Frictionless CSVW + CLDF 1.2 metadata descriptor | 3 tables |
| `languages.csv` | Historical & contact language varieties (Glottocodes, ISO 639-3, geo coordinates) | 6 |
| `parameters.csv` | Normalized lexicographical concepts & Hanzi/gloss headwords | 33378 |
| `forms.csv` | Attested historical forms (`Form` raw ink preserved + `Overlay_Form` & `Verdict_Status`) | 90408 |
| `sources.bib` | BibTeX bibliographic records & archival shelfmarks for all 18 primary sources | 18 |

## Language Inventory (`languages.csv`)

| Language_ID | Name | Glottocode | ISO 639-3 | Attested Forms |
| --- | --- | --- | --- | ---: |
| `nan-x-zhangzhou-17c` | Early Zhangzhou Hokkien (17th-18th c.) | `minn1241` | `nan` | 23556 |
| `nan-x-manila-16c` | Manila Sangley Hokkien (late 16th-early 17th c.) | `minn1241` | `nan` | 4509 |
| `cmn-x-guanhua-17c` | Late-Ming / Early-Qing Guanhua Mandarin (17th-18th c.) | `mand1415` | `cmn` | 39270 |
| `nan-x-zhangzhou-1838` | 1838 Zhangzhou Hokkien (Dyer, Malacca) | `minn1241` | `nan` | 2716 |
| `spa-x-17c` | Early Modern Spanish (Golden Age / Manila Dominican) | `stan1288` | `spa` | 18086 |
| `lat-x-18c` | Neo-Latin (17th-18th c. Sinological & Missionary) | `lati1261` | `lat` | 2271 |

## Diplomatic Fidelity & Wave 8 Overlay Separation

- `Form` **always** retains the sealed diplomatic raw-ink transcription verbatim.
- `Overlay_Form` and `Overlay_Patch_ID` are populated only when a Wave 8 visually verified patch applies (`docs/qa_cross_audit/wave8_overlay_patches.jsonl`), leaving `Form` untouched.
- `Verdict_Status` breakdown across `forms.csv`: `CORRECTED`: 121, `VERIFIED_ILLEGIBLE`: 3, `VERIFIED_VARIANT`: 38, `raw`: 90246.

## Regeneration Command

```bash
python literature/tools/export_cldf_tei.py
python -m unittest -v tests/test_cldf_tei_export.py
```
