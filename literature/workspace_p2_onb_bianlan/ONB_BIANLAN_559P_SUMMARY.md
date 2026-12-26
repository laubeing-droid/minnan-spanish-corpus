# Phase 2 Diplomatic Transcription Summary: `21_ONB_Sin282A_131DA152` 《新刊僚氏正教便覽》 (*Memorial de la vida christiana en lengua china*, 1606 Binondoc, 559/559 Pages)

- **Primary Source Provenance**: Österreichische Nationalbibliothek (ÖNB) official high-resolution digitization **`131DA152`** (`AC07987397` / shelfmark `Sin 282-A ALT SIN`, order `LZ 2067/2026`) — Fr. Domingo de Nieva, O.P. (巴禮羅明敖黎石媽), **《新刊僚氏正教便覽》** (*Memorial de la vida christiana en lengua china*, Binondoc / Manila, 1606; 559 physical PDF pages).
- **Secondary Diff Reference**: ÖNB Google-Books scan **`10353A27`** (580 PDF pages) is preserved untouched as a 21-page structural diff reference. Per `prep-wave0`'s zero-token diff profile, the +21-page surplus in `10353A27` consists of **7 extra blank/flyleaf/tail pages** plus **~14 extra paratext/split camera shots**; `131DA152` is the sole diplomatic transcription witness.
- **Delivery Scope**: **559 / 559 physical PDF pages** (`p001–p559`, 0 gaps, 0 duplicates), merged from all 23 QA-verified shards (`_part_0001_0025.jsonl` through `_part_0551_0559.jsonl`).
- **P-04 Boundary Compliance**: Strict 100% adherence. Diplomatic Layer 1 transcription preserves 1606 Binondoc woodblock Hanzi forms (including Ming vernacular variants, woodblock iteration marks `匕`/`々`, and Hokkien doctrinal/onomastic transliterations such as `僚氏`, `西士奇兀实道`, `山啞愚实珎`, `奇尼实典儒`, `施能鞘`, `高弗勝黎`) and 1606 Manila movable-type Spanish front matter verbatim without injecting DHS `source_M`/`source_R`, `T00–T99` tone codes, or synthetic Romanization/IPA layers.

---

## 1. Deliverable Inventory & Quantitative Rollup

| Deliverable | Scope | Lines / Pages | Hanzi Columns (`diplomatic_hanzi_lines`) | Hanzi Chars | Spanish Lines (`spanish_lines`) | Unclear Spans | Encoding / Hygiene |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| `literature/workspace_p2_onb_bianlan/diplomatic_21_ONB_Sin282A_131DA152.jsonl` | `21_ONB_Sin282A_131DA152` (`p001–p559`) | 559 lines (551 text-bearing pages) | 4,802 columns across 536 pages | 71,818 raw / 71,809 non-ws / 67,086 CJK | 158 lines across 15 pages (5,405 chars) | 212 (across 123 pages) | UTF-8, LF-only (`cr=0`), 0 backslashes, 0 placeholders, P-04 clean |
| `literature/workspace_p2_onb_bianlan/ONB_BIANLAN_559P_SUMMARY.md` | Delivery catalog, reverse-bound structure, anomalies & QA receipts | — | — | — | — | — | UTF-8, LF-only (`cr=0`) |

- **Merged JSONL Size**: `465,355` bytes (`LF=559`, `CR=0`)
- **Merged JSONL SHA-256**: `7f07aaf6ac143326a4bdadf43176b81da0eacfa3fcdfab000431f7fb1ce91295`
- **Schema Integrity**: All 559 JSONL records share an identical 9-key schema (`source_id`, `pdf_page`, `folio_label`, `section_type`, `chapter_heading`, `diplomatic_hanzi_lines`, `spanish_lines`, `unclear_spans`, `notes`), with `source_id == "21_ONB_Sin282A_131DA152"` on 559/559 lines.
- **Shard Retention Note**: All 23 source shards (`_part_0001_0025.jsonl` through `_part_0551_0559.jsonl`) remain untouched in `literature/workspace_p2_onb_bianlan/` for local traceability; only `diplomatic_21_ONB_Sin282A_131DA152.jsonl` and `ONB_BIANLAN_559P_SUMMARY.md` are staged for commit.

---

## 2. Reverse-Bound Physical Structure & Binding Anomalies (559 Pages)

Because this European-bound codex opens left-to-right from the Spanish front matter while the Chinese woodblock leaves are bound in reverse reading order (from the end of 卷之下 back to the opening of the Preface), the PDF sequence progresses as follows:

| PDF Pages | Physical Folio Range | Structural Unit | Diplomatic Scope & Notes |
| --- | --- | --- | --- |
| `p001–p010` | Calibration shots, covers, spine, flyleaves | **Calibration & Western Binding Paratext** | `p001–p002` ÖNB color calibration charts (TE263 placed over `上廿四`/`上廿三`); `p003–p006` covers, spine, front pastedown; `p007–p010` flyleaves (`p010` carries modern librarian pencil title notes `Memorial de la vida ...` / `Hsin k'an Liao shih ...`). |
| `p011–p018` | `1r–4v` (pencil `1–4)`) | **Spanish 1606 Front Matter** | Movable-type European title page (`p011`: *MEMORIAL DE LA VIDA CHRISTIANA EN LENGVA CHINA*), Aprobación of Fr. Francisco de Herrera (`p012–p013`), Licencias of Gov. Don Pedro de Acuña (`p013–p014`), Archbishop Fr. Miguel de Benavides (`p015`), and Fr. Miguel de S. Iacintho (`p016`), and Nieva's Dedicatoria to Bishop Fr. Diego de Soria (`p016–p018`). |
| `p019` | `5r` (pencil `5`) | **Blank Woodblock Grid** | Blank 9-column single-border woodblock grid page separating Spanish front matter from Chinese text. |
| `p020–p280` | `下一百卅一` → `下一a` (pencil `5)–135)`) | **卷之下 (Lower Volume, Reverse-Bound)** | Begins at lower-volume finale `下卷尾（送數珠道理）` (`p020`, `下一百卅一`) and runs backward through Rosary mysteries, Confraternity rules, Indulgences, and Eucharist/Communion prayers & instructions to the opening page `新刊僚氏正教便覽卷之下` (`p280`, `下一a`). |
| `p281` | `blank_ruled` (pencil `136`) | **Blank Ruled Verso** | Blank 9-column ruled woodblock verso of `上一百廿九a`, facing `下一a`. |
| `p282–p538` | `上一百廿九a` → `上一a` (pencil `136)–264)`) | **卷之上 (Upper Volume, Reverse-Bound)** | Begins at upper-volume colophon `新刊僚氏正教便覽上卷終` (`p282`, `上一百廿九a`) and runs backward to the opening page `第一篇中極有妙道教人奉事天主劝人為善凡五章；第一章解釋地獄中刑法乃天主創以罰惡者` (`p538`, `上一a`). |
| `p539–p550` | `目錄` (pencil `265–270)`) | **上/下卷目錄 (Table of Contents, Reverse-Bound)** | Runs backward from `下卷目錄終` (`p539`) through `下卷目錄` and `上卷目錄` to the opening of `上卷目錄` (`p550`). |
| `p551–p554` | `序二b` → `序一a` (pencil `270'–271'`) | **序 (Preface, Reverse-Bound)** | Runs backward from closing page `序二b` (`p551`) to opening page `序一a` (`p554`: `巴礼 罗明敖黎石媽新刊僚氏正教便覧`). |
| `p555–p559` | Rear flyleaves, endpaper, back pastedown | **Rear Binding Paratext** | Blank flyleaves (`p555–p556`), annotated back flyleaf & endpaper (`p557–p558`), marbled back pastedown with ÖNB shelfmark label (`p559`). |

### Physical Binding Anomalies Recorded in Transcription

1. **Duplicate Bound Woodblock Leaves (`p187–p198`, 3 consecutive duplicated leaves)**:
   - Leaf 89 (`p187–p188`, `下四十七`/`下四十六`) is physically duplicated as Leaf 90 (`p189–p190`).
   - Leaf 91 (`p191–p192`, `下四十五`/`下四十四`) is physically duplicated as Leaf 92 (`p193–p194`).
   - Leaf 93 (`p195–p196`, `下四十三`/`下四十二`) is physically duplicated as Leaf 94 (`p197–p198`).
   All six physical leaves are transcribed verbatim as bound.
2. **Duplicate / Inserted Folio `下廿二前` (`p238`, pencil `114v`)**:
   - Top woodblock folio label `下廿二` spans `p236–p238`; `p238` carries outer left margin mark `下前` (`下廿二前b`), bridging `下廿一a` (`p239`) to `下廿二a` (`p237`).
3. **Upper-Volume Binding Jump Skipping `ff. 121–128` (`p282–p283`)**:
   - `p282` (`上一百廿九a`, pencil `136)`, colophon `新刊僚氏正教便覽上卷終`) is followed immediately in the binding by `p283` (`上乙百二十b`, pencil `137`, on `施能鞘` / *Silencio*), omitting eight leaves (`上卷 ff. 121–128`) in the physical ÖNB exemplar.

---

## 3. `section_type` Frequency Breakdown (559 Pages)

| `section_type` | Pages | `section_type` | Pages |
| --- | ---: | --- | ---: |
| `body` | 160 | `calibration_color_chart` | 2 |
| `body_text` | 155 | `indulgences_intro` | 2 |
| `hanzi_woodblock_body` | 81 | `chapter_opening` | 2 |
| `body_text_with_heading` | 28 | `blank_flyleaf` | 2 |
| `main_text` | 25 | `front_cover` | 1 |
| `eucharist_communion_instruction` | 18 | `back_cover` | 1 |
| `table_of_contents` | 12 | `spine` | 1 |
| `rosary_mysteries` | 11 | `front_pastedown` | 1 |
| `spanish_front_matter` | 7 | `spanish_title_page` | 1 |
| `indulgences_exposition` | 7 | `blank_woodblock_grid` | 1 |
| `body_with_item_heading` | 7 | `rosary_instruction` | 1 |
| `eucharist_communion_prayer` | 7 | `blank_ruled` | 1 |
| `preface` | 5 | `colophon` | 1 |
| `flyleaf` | 4 | `chapter_heading` | 1 |
| `confraternity_rules` | 4 | `back_flyleaf` | 1 |
| `chapter_start` | 4 | `back_endpaper` | 1 |
| `chapter_heading_and_body` | 3 | `back_pastedown` | 1 |
| **Total** | **559** | | |

---

## 4. QA Audit Receipts

- **Blind Spot-Check Coverage**: `qa-wave1`, `qa-wave2`, and `qa-wave3` independent blind spot-checks **PASS** across **all 23 shards** (`_part_0001_0025` through `_part_0551_0559`, covering 100% of `p001–p559`).
- **Divergence Rate**: `0–2%` character-level divergence against ÖNB `131DA152` high-resolution plates across both 1606 Manila movable-type Spanish front matter and 9-column vertical Binondoc woodblock Hanzi.
- **Post-Merge Verification (`merge-onb`)**:
  - Exact line count: `559` lines, strictly ordered `pdf_page` `1..559` (`0` gaps, `0` duplicates).
  - JSON validity: `559/559` lines parsed cleanly; uniform 9-key schema; `0` placeholders; `0` raw backslashes; `0` P-04 boundary violations.
  - Quantitative totals: `4,802` Hanzi columns (`71,818` raw chars / `71,809` non-ws / `67,086` CJK across `536` pages); `158` Spanish lines (`5,405` chars across `15` pages); `212` `unclear_spans` across `123` pages; `551/559` text-bearing pages.
  - Encoding hygiene: UTF-8, LF-only (`CR=0`, `LF=559` for JSONL; `CR=0` for summary Markdown).
  - SHA-256 (`diplomatic_21_ONB_Sin282A_131DA152.jsonl`): `7f07aaf6ac143326a4bdadf43176b81da0eacfa3fcdfab000431f7fb1ce91295`.
