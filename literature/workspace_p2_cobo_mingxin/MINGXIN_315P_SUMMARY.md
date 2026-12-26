# Phase 2 Diplomatic Transcription Summary: `17_BNE_MSS6040` 《明心寶鑑》 (*Beng Sim Po Cam*, 315/315 Pages)

- **Source Record**: Biblioteca Nacional de España (BNE) `MSS/6040` — *Libro Chino intitulado Beng Sim Po Cam* (**《新刋圖相校訛音釋明心寶鑑》**; Spanish translation *Rico espejo del buen corazón* by Fr. Juan Cobo, O.P., Manila Parián, ca. 1592; presented to Prince Philip [future Philip III] by Fr. Miguel de Benavides, O.P., Madrid, 23 December 1595). Earliest known translation of a Chinese classical text into a European language.
- **Delivery Scope**: **315 / 315 physical PDF pages** (`p001–p315`, 0 gaps, 0 duplicates), merged from all 14 QA-verified shards (`_part_0001_0020.jsonl` through `_part_0291_0315.jsonl`).
- **P-04 Boundary Compliance**: Strict 100% adherence. Diplomatic Layer 1 transcription preserves 16th-century Spanish manuscript orthography (long-s `ß`, nasal tildes `q̃`/`õ`/`ẽ`/`ũ`, cedillas `ç`, abbreviations `V. A.`, `nrõ`, `xp̃na`, Hokkien romanizations such as `Beng Sim Po Cam`, `Conchu`, `Benchu`, `Keegũ`) and Ming-era Hanzi scribal forms verbatim without injecting DHS `source_M`/`source_R`, `T00–T99` tone codes, or synthetic Romanization/IPA layers.

---

## 1. Deliverable Inventory & Quantitative Rollup

| Deliverable | Scope | Lines / Pages | Spanish Lines (`spanish_lines`) | Hanzi Columns (`diplomatic_hanzi_lines`) | Hanzi Chars | Unclear Spans | Encoding / Hygiene |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| `literature/workspace_p2_cobo_mingxin/diplomatic_17_BNE_MSS6040.jsonl` | `17_BNE_MSS6040` (`p001–p315`) | 315 lines (307 text-bearing pages) | 3,229 lines across 158 pages (162,598 chars) | 893 columns across 149 pages | 19,043 raw / 18,521 non-ws / 18,498 CJK | 22 (across 11 pages) | UTF-8, LF-only (`cr=0`), 0 backslashes, 0 placeholders, P-04 clean |
| `literature/workspace_p2_cobo_mingxin/MINGXIN_315P_SUMMARY.md` | Delivery catalog, 20-chapter map & QA receipts | — | — | — | — | — | UTF-8, LF-only (`cr=0`) |

- **Merged JSONL Size**: `346,035` bytes (`LF=315`, `CR=0`)
- **Merged JSONL SHA-256**: `407614e3ef91236e4e7b91484c4dff23dc338d6e59e8dc8c0861ff189c25e522`
- **Schema Integrity**: All 315 JSONL records share an identical 8-key schema (`source_id`, `pdf_page`, `folio_label`, `section_type`, `spanish_lines`, `diplomatic_hanzi_lines`, `unclear_spans`, `notes`), with `source_id == "17_BNE_MSS6040"` on 315/315 lines.
- **Shard Retention Note**: All 14 source shards (`_part_0001_0020.jsonl` through `_part_0291_0315.jsonl`) remain untouched in `literature/workspace_p2_cobo_mingxin/` for local traceability and are omitted from git commits in favor of `diplomatic_17_BNE_MSS6040.jsonl` + `MINGXIN_315P_SUMMARY.md`.

---

## 2. Structural & `section_type` Breakdown (315 Pages)

### 2.1 Manuscript Progression (Paratext, 20 Bilingual Chapters & Colophon)

| PDF Pages | Folios | Structural Unit | Verbatim Diplomatic Headings & Notes |
| --- | --- | --- | --- |
| `p001–p006` | `binding` – `fol. 1v` | Binding, Library Flyleaves & Title Page | Red leather spine `LIBRO / CHINO / Mss / 6040`; BNE shelfmarks (`Q. 239`, `V.ª - 15-8`, `C. 8 - 2`); title page `fol. 1r` (`p005`): *LIBRO CHINO intitulado Beng Sim Po Cam* (`Tiene 153 folios`); blank verso `fol. 1v` (`p006`). |
| `p007–p010` | `fol. 2r–3v` | **Benavides 1595 Dedication** | *AL PRINCIPE Don Phelippe. N. S.ʳ* — signed `Fray Miguel De Benavides`, dated `Madrid. 23 de Diciembre. 1595` (Convento de Santo Tomás de Madrid). |
| `p011–p016` | `fol. 4r–6v` | **Bilingual Preface** | Interleaved Spanish (`p011, 013, 015`) and 6-column vertical Hanzi (`p012, 014, 016`): *Libro □ intitulado Beng. sim pocam...* / `夫為人在世生居中國稟三才之德為萬物之靈`. |
| `p017–p043` | `fol. 7r–20r` | **Cap. 1 · 継善篇第一** | *Cap. primero. De que sea siempre de yr Juntando virtud á virtud* / `新刋圖相校訛音釋明心寶鑑上卷` · `継善篇第一凡四十四條` (`p018`). |
| `p043–p052` | `fol. 20r–24v` | **Cap. 2 · 天理篇第二** | *Cap. 2º. Dela RaZon de el cielo.* / `天理篇第二凡十九條` (`p044`). |
| `p051–p056` | `fol. 24r–26v` | **Cap. 3 · 順命篇第三** | *Cap. 3º. De la predestinacion y preffiniciõ De las cosas.* / `順命篇第三凡十五條` (`p052`). |
| `p055–p064` | `fol. 26r–30v` | **Cap. 4 · 孝行篇第四** | *Cap. 4º. De la honrra que se deue haZer a los padres.* / `孝行篇第四凡十九條` (`p056`). |
| `p063–p099` | `fol. 30r–48r` | **Cap. 5 · 正己篇第五** | *Cap. 5.º De la rectitud que cada vno a de guardar.* / `正己篇第五` (`p064`). |
| `p088–p106` | `fol. 42v–51v` | **Cap. 6 · 安分篇第六** | Hanzi heading `安分篇第六凡十八條` begins `p088` (`42v`); Spanish heading *Cap. 6. De la conformidad con el proprio estado.* begins `p099` (`48r`). |
| `p105–p133` | `fol. 51r–65r` | **Cap. 7 · 存心篇第七** | *Cap. 7. Del dictamen de la raZon.* / `存心篇第七八十二條` (`p106`). |
| `p133–p142` | `fol. 65r–69v` | **Cap. 8 · 戒性篇第八** | *Cap. 8. De como deuen los hombres refrenar sus condiciones naturales.* / `戒性篇第八凡十三條` (`p134`). |
| `p141–p153` | `fol. 69r–75r` | **Cap. 9 · 博學篇第九** | *Cap. 9 . De como se deue estudiar con mucha diligençia no tratando de otra coßa &a* / `博學篇第九凡二十二條` (`p142`). |
| `p153–p165` | `fol. 75r–81r` | **Cap. 10 · 訓子篇第十** | *Cap. 10. De la doctrina que se deue dar ala familia.* / `訓子篇第十凡十七條` (`p154`). |
| `p165–p247` | `fol. 81r–122r` | **Cap. 11 · 省心篇第十一** | *Cap. 11. De la consideracion q̃ los hõbres deuen tener en las coßas.* / `省心篇第十一凡一百五十二條` (`p166`). Includes blank foliated leaf `fol. 96r–96v` (`p195–p196`). |
| `p247–p262` | `fol. 122r–129v` | **Cap. 12 · 立教篇第十二** | *Cap. 12. Dela doctrina que se deue de enseñar.* / `立教篇第十二` (`p248`). |
| `p261–p272` | `fol. 129r–134v` | **Cap. 13 · 治政篇第十三** | Catch-heading `cap. 13.` (`p261`), full heading *Cap. 13. Dela rectitud que se a de tener en el gouierno.* (`p263`) / `治政篇第十三` (`p264`). |
| `p271–p280` | `fol. 134r–138v` | **Cap. 14 · 治家篇第十四** | *Cap. 14. Del gouierno domestico.* / `治家篇第十四` (`p272`). |
| `p279–p282` | `fol. 138r–139v` | **Cap. 15 · 安義篇第十五** | *Cap. 15.* (`p279`) / `安義篇第十五` (`p280`). |
| `p281–p289` | `fol. 139r–143r` | **Cap. 16 · 遵禮篇第十六** | *Cap. 16. Trata de como se deue guardar el orden.* / `遵禮篇第十六` (`p282`). |
| `p289–p291` | `fol. 143r–144r` | **Cap. 17 · 存心篇第十七** | *Cap. 17.* (`p289`) / `存心篇第十七` (`p290`, manuscript scribal title for standard `存信篇`). |
| `p291–p298` | `fol. 144r–147v` | **Cap. 18 · 言語篇第十八** | *Cap. 18. Delas palabras.* / `言語篇第十八` (`p292`). |
| `p297–p305` | `fol. 147r–151r` | **Cap. 19 · 交友篇第十九** | *Cap. 19. Delos amigos que sean de tener.* / `交友篇第十九` (`p298`). |
| `p305–p310` | `fol. 151r–153v` | **Cap. 20 · 婦行篇第二十 & Colophon** | *Cap. 20. De las cosas que requiere tener vna muoer* / `婦行篇第二十` (`p306`). Bilingual colophon on `fol. 153r–153v` (`p309–p310`): *Fin del libro intitulado Rico espejo / Del buen coracon* and `明心寶監下卷終` (diplomatic `監` for `鑑`). |
| `p311–p315` | `rear_flyleaf_1r` – `rear_pastedown` | Rear Flyleaves & Pastedown | Four blank laid-paper rear flyleaf faces (`p311–p314`) and blank rear pastedown against red leather turn-in (`p315`). |

### 2.2 `section_type` Frequency Rollup

| `section_type` | Pages | Page Ranges |
| --- | ---: | --- |
| `spanish_translation` | 144 | Odd pages `21–193`, `197–309` |
| `hanzi_text` | 144 | Even pages `22–194`, `198–310` |
| `dedication_spanish` | 4 | `7–10` |
| `blank_flyleaf` | 4 | `311–314` |
| `library_flyleaf` | 3 | `2–4` |
| `preface_spanish` | 3 | `11, 13, 15` |
| `preface_hanzi` | 3 | `12, 14, 16` |
| `chapter_1_spanish` | 2 | `17, 19` |
| `chapter_1_hanzi` | 2 | `18, 20` |
| `blank` | 2 | `195–196` (`fol. 96r–96v`) |
| `binding_cover` | 1 | `1` |
| `title_page` | 1 | `5` |
| `blank_verso` | 1 | `6` |
| `rear_pastedown` | 1 | `315` |
| **Total** | **315** | **`1–315`** |

---

## 3. QA Audit Receipts

- **Blind Spot-Check Coverage**: `qa-wave1` and `qa-wave2` independent blind spot-checks **PASS** across **all 14 shards** (`_part_0001_0020`, `_part_0021_0040`, `_part_0041_0062`, `_part_0063_0084`, `_part_0085_0106`, `_part_0107_0128`, `_part_0129_0150`, `_part_0151_0172`, `_part_0173_0194`, `_part_0195_0218`, `_part_0219_0242`, `_part_0243_0266`, `_part_0267_0290`, `_part_0291_0315`).
- **Divergence Rate**: `0–0.1%` character-level divergence against high-resolution plates across both Spanish paleography and 6-column vertical Ming Hanzi.
- **Post-Merge Verification (`merge-mingxin`)**:
  - Exact line count: `315` lines, strictly ordered `pdf_page` `1..315` (`0` gaps, `0` duplicates).
  - JSON validity: `315/315` lines parsed cleanly; uniform 8-key schema; `0` placeholders; `0` P-04 boundary violations.
  - Quantitative totals: `3,229` Spanish lines (`162,598` chars across `158` pages); `893` Hanzi columns (`19,043` raw chars / `18,521` non-ws / `18,498` CJK across `149` pages); `22` `unclear_spans` across `11` pages; `307/315` text-bearing pages.
  - Encoding hygiene: UTF-8, LF-only (`CR=0`, `LF=315`), `0` raw backslashes.
  - SHA-256 (`diplomatic_17_BNE_MSS6040.jsonl`): `407614e3ef91236e4e7b91484c4dff23dc338d6e59e8dc8c0861ff189c25e522`.
