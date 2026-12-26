# B02 — 1607《新刊格物窮理便覽》(*Símbolo de la fe*) Diplomatic Transcription Summary

## Deliverable

- **Source ID**: `B02_ONB_101F7281`
- **Title**: Tomás Mayor O.P. (巴礼 哆媽氏), 《新刊格物窮理便覽》 (*Símbolo de la fe, en lengua y letra china*, Binondo / Manila, 1607)
- **Provenance**: Österreichische Nationalbibliothek (ÖNB), Digital ID `101F7281` / Catalogue `AC09640290` / Shelfmark `Sin 267-A ALT SIN` (formerly `159424-A`, barcode `+Z173272100`) / LZ `2067/2026`
- **Merged File**: `literature/workspace_ext_b02_gewu/diplomatic_B02_ONB_101F7281_677p.jsonl`
- **Coverage**: `677 / 677` PDF pages (`pdf_page` 1–677, 0 gaps, 0 duplicates, 677/677 valid JSON)
- **Encoding / Line Endings**: UTF-8, strictly LF-only (`cr=0`)
- **Byte Size**: `700,436` bytes
- **SHA-256**: `d64bac85c71cf2e0194f863217c898896fff3ffe23aebb129787728e0418f789`
- **Editorial Placeholders**: `0`

## Codicological & 3-Juan Structure

| Unit | PDF Pages | Notes |
|---|---:|---|
| Binding, endpapers & front flyleaves | 1–11 | Covers, spine, red-stained edges, pastedown/endpaper, 3 flyleaves (ÖNB labels & barcode `+Z173272100`) |
| Chinese title page & blank verso | 12–13 | Woodblock cross title page 《新刊格物窮理便覧》 |
| Preface (序) | 14–29 | Woodblock `序1a–8v` (16 pp.), 《巴礼 哆媽氏新刊格物窮理録便覧 序》 |
| **Juan 1 (上卷)** | 30–272 | Woodblock `乙`–`乙百二十二` (pencil `9r–130r`, 243 pp.); opens `首章事理`, includes cosmological/anatomical diagrams, closes `上卷終` (p. 272) |
| **Juan 2 (第二卷)** | 273–534 | Pencil `130v–261r` (262 pp., shares p. 534 transition); opens `第二卷解始祖人元歷代鑑紀章第一 凡七節`, concludes with `淨水人常念的经` (Creed, pp. 533–534) |
| **Juan 3 (第三卷)** | 534–661 | Woodblock `二百五十三`–`三百二十六v` (pencil `261r–324'`, 128 pp.); `第三卷凡三章` (Ch. 1 p. 534, Ch. 2 p. 606, Ch. 3 p. 625) |
| Blank leaf (show-through) | 662 | Pencil `325r` |
| **Rear-bound 1607 Spanish Front Matter** | 663–671 | Bound in reverse Chinese order (`325'–329'`, 9 pp.): Dedication by `Fray Tho. Mayor.` (pp. 665→663), Approbations & Licenses (Binondoc/Manila, Nov 1606–1607, pp. 666–670), and 1607 Spanish Title Page *SIMBOLO DELA FE, EN LENGVA Y LETRA CHINA.* (p. 671) |
| Rear flyleaves, endpapers & color target | 672–677 | Rear flyleaves/endpapers (pp. 672–676) and IMAGO color separation target (p. 677) |

## Corpus Statistics

- **Pages with Hanzi**: `649`
- **Total Hanzi Columns (`diplomatic_hanzi_lines`)**: `5,807`
- **Total Hanzi Characters**: `133,196` total chars (`133,183` non-whitespace; `118,716` CJK ideographs)
- **Pages with Spanish / Latin-script lines**: `16` (9 rear-bound 1607 Spanish front-matter pages + 7 binding/flyleaf/target label pages)
- **Total Spanish / Latin-script Lines (`spanish_lines`)**: `240` (`12,294` chars)
- **Unclear Spans (`unclear_spans`)**: `47` spans across `37` pages

### `section_type` Breakdown (677 pages)

| `section_type` | Pages | `section_type` | Pages |
|---|---:|---|---:|
| `body` | 529 | `illustrated_text` | 2 |
| `main_text` | 39 | `diagram` | 2 |
| `body_prose` | 25 | `chapter_title` | 2 |
| `preface` | 16 | `chapter_heading_and_body` | 2 |
| `hanzi_body` | 11 | `binding_spine` | 1 |
| `section_start` | 7 | `title_page` | 1 |
| `flyleaf` | 6 | `blank_verso` | 1 |
| `endpaper` | 4 | `illustrated_body` | 1 |
| `chapter_start` | 4 | `illustration_diagram` | 1 |
| `body_diagram` | 4 | `colophon` | 1 |
| `binding_edge` | 3 | `body_with_section_heading` | 1 |
| `spanish_dedication` | 3 | `creed` | 1 |
| `spanish_approbation` | 3 | `blank_with_showthrough` | 1 |
| `binding_cover` | 2 | `spanish_license` | 1 |
| `spanish_license_and_approbation` | 1 | `spanish_title_page` | 1 |
| `color_target` | 1 | **Total** | **677** |

## QA & Verification Receipts

- **Independent QA**: `qa-w5-2` & `qa-w5-3` — **ALL 28 shards `QA_PASS`** (`_part_0001_0025.jsonl` through `_part_0651_0664.jsonl` and `_part_0665_0677.jsonl`), `0–1.7%` divergence across sampled pages.
- **Merge Integrity**: Exact `677` JSONL lines sorted strictly by `pdf_page` `1..677`; `677/677` valid JSON; `0` gaps, `0` duplicates, `0` placeholders; UTF-8 LF-only (`cr=0`).
- **Schema Keys (uniform across all 677 records)**: `source_id`, `pdf_page`, `folio_label`, `section_type`, `chapter_heading`, `diplomatic_hanzi_lines`, `spanish_lines`, `unclear_spans`, `notes`.
- **Source Shards**: All 28 `_part_*.jsonl` files preserved untouched.
