# COMP_01: Parallel Comparative Edition — Rome `20_Angelica_Ms60` × Paris `19_BnF_Chinois9276` [Round-2 Unified Edition]

**Edition Architecture:** Unified Round-2 machine-verifiable parallel edition built on non-destructive diplomatic JSONLs + globally unique canonical `record_id`s (`1,077` Angelica, `1,039` BnF; `0` collisions) + Wave 8A+8B `EXACT_UNIQUE_BOUND` overlay layer (`34` bound patches applied: `15` Rome, `19` Paris; `2` `AMBIGUOUS_UNBOUND` patches refused: `W8-139`, `W8-140`; `adjudicator_source: ai_visual_crop_unverified_by_human_expert`). Full machine-readable collation is in [`COMP_01_ANGELICA_VS_BNF.json`](COMP_01_ANGELICA_VS_BNF.json).

## 1. Corpus, Denominator & Row-Mapping Summary (A11 Reconciliation)

| Metric | Count | Denominator / Notes |
| --- | ---: | --- |
| Rome `20_Angelica_Ms60` entries (`unique_record_ids`) | 1,077 | 169 pages; contains Hanzi anchors |
| Paris `19_BnF_Chinois9276` entries (`unique_record_ids`) | 1,039 | 178 pages; Hanzi-free sister copy |
| **Total collation rows** | **1,080** | `100%` coverage of both witnesses (`1:1`: 1033, `1:N_line_split`: 6, `unpaired`: 41) |
| Strict 1:1 paired rows | 1,036 | `99.71%` of `1,039` raw Paris rows |
| Explicit 1:N split-line / OCR-column-split continuation rows | 3 | `C01-0858` (→`C01-0828`), `C01-1015` (→`C01-1010`), `C01-1080` (→`C01-1079`) |
| **Total Paris rows anchored to Rome Hanzi** | **1,039** | **`100.00%`** of `1,039` Paris rows; **`0`** independent Paris-only lemmas |
| `MATCHED_HIGH_AGREEMENT` | 1,021 | Includes `241` rows with `ink_divergence_within_high_agreement=true` (see §2) |
| `MATCHED_ROM_DIVERGENCE` (`rom_sim < 0.72`) | 10 | Screening subset only (includes `C01-1005` where `W8-140` is `AMBIGUOUS_UNBOUND`) |
| `MATCHED_GLOSS_DIVERGENCE` (`gloss_sim < 0.65`) | 4 | Screening subset only (includes `C01-0944` where `W8-139` is `AMBIGUOUS_UNBOUND`) |
| `MATCHED_BOTH_DIVERGENCE` | 1 | `C01-1014` (`雨`) |
| `MATCHED_LINE_SPLIT_CONTINUATION` | 2 | `C01-0858`, `C01-1080` |
| `MATCHED_COLUMN_SPLIT_OCR_ARTIFACT` | 1 | `C01-1015` |
| `ANGELICA_ONLY` (`unpaired`) | 41 | 39 unromanized Hanzi-only cells + 2 romanized entries (`C01-1036`, `C01-1073`) |
| Wave 8A+8B exact-bound patches applied | 34 | `17` `CORRECTED`, `15` `VERIFIED_VARIANT`, `2` `VERIFIED_ILLEGIBLE` |
| Wave 8A+8B `AMBIGUOUS_UNBOUND` patches refused | 2 | `W8-139` (BnF p.144), `W8-140` (BnF p.158) — empty `old_text` |

## 2. Similarity Algorithm & High-Agreement Ink Divergences (A12 Remediation)

- **Exact Similarity Formula:** `difflib.SequenceMatcher(None, norm_a, norm_b).ratio() = 2 * M / (len(norm_a) + len(norm_b))`, where `M` is the sum of lengths of **all** non-overlapping matching blocks returned by `SequenceMatcher.get_matching_blocks()` (**NOT** longest common contiguous substring!). Strings are normalized via NFD diacritic stripping, lowercasing, and punctuation removal.
- **Critical Threshold Caveat:** The **`15`** low-threshold divergence rows (`MATCHED_ROM_DIVERGENCE` + `MATCHED_GLOSS_DIVERGENCE` + `MATCHED_BOTH_DIVERGENCE`) are **ONLY a screening subset**, NEVER the total count of real ink divergences! Across the **`1021`** `MATCHED_HIGH_AGREEMENT` pairs, **`241`** still exhibit non-identical normalized romanization or gloss strings (`ink_divergence_within_high_agreement = true`), including two key stemmatic witnesses:

| Collation ID | Hanzi | Rome `record_id` | Rome Rom / Gloss | Paris `record_id` | Paris Rom / Gloss | Sim (R/G) | Flag & Significance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `C01-0676` | 乞尔 | `20_Angelica_Ms60:p0080:entry:3` | `Qhú lu.` / `Para tí.` | `19_BnF_Chinois9276:p0090:entry:3` | `Qhít lu.` / `Para ti.` | 0.7692 / 1.0000 | `ink_divergence_within_high_agreement=true` (Key Trennfehler candidate: Rome p.80 r3 'Qhú lu.' vs Paris p.90 r3 'Qhít lu.' (rom_similarity=0.7692 >= 0.72, so auto-classified MATCHED_HIGH_AGREEMENT despite real -ú vs -ít ink divergence).) |
| `C01-0526` | 帽匠 | `20_Angelica_Ms60:p0060:entry:1` | `Cho bo Sai hu` / `Sombrero.` | `19_BnF_Chinois9276:p0070:entry:1` | `Cho bo sai hu.` / `Sonbrerero.` | 1.0000 / 0.7778 | `ink_divergence_within_high_agreement=true` (Real lexical gloss divergence: Rome p.60 r1 'Sombrero.' ('hat') vs Paris p.70 r1 'Sonbrerero.' ('hatmaker') (gloss_similarity=0.8421 >= 0.65, so auto-classified MATCHED_HIGH_AGREEMENT despite real ink divergence).) |

## 3. Explicit 1:N Split-Line & Column-Split Mappings (Formerly `BNF_ONLY`: 3 Rows → 0 Independent Paris Lemmas)

| Child ID | `row_mapping_type` | Status | Parent ID | Parent Rome `record_id` | Paris `record_id` | Hanzi Anchor | Paris Rom / Gloss | Resolution |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `C01-0858` | `1:N_line_split` | `MATCHED_LINE_SPLIT_CONTINUATION` | `C01-0828` | `20_Angelica_Ms60:p0114:entry:5` | `19_BnF_Chinois9276:p0124:entry:5` | 尋来我看 | `Chue*` / `Buscar.` | Paris BnF p.124 r5 ('Chue*' / 'Buscar.') + p.124 r6 ('Laí goa qhoa.' / 'venga yo uer', C01-0828) jointly correspond to single Rome entry p.114 r5 ('尋来我看' / 'Chue laí goa qhoa' / 'Buscar. uenga yo uer'). |
| `C01-1015` | `1:N_line_split` | `MATCHED_COLUMN_SPLIT_OCR_ARTIFACT` | `C01-1010` | `20_Angelica_Ms60:p0147:entry:7` | `19_BnF_Chinois9276:p0158:entry:5` | 口 | `` / `boca.` | Paris BnF p.158 r5 ('boca.' with empty rom) is an OCR column-split fragment of col 3 '口' (paired with p.158 r6 'huy.' / 'boca.', C01-1010, patched by W8-002); not an independent Paris lemma. |
| `C01-1080` | `1:N_line_split` | `MATCHED_LINE_SPLIT_CONTINUATION` | `C01-1079` | `20_Angelica_Ms60:p0164:entry:6` | `19_BnF_Chinois9276:p0176:entry:7` | 尔問伊看要若錢了亦未 | `Diao ya bue.` / `` | Paris BnF p.176 r7 ('Diao ya bue.') continues p.176 r6 ('Lu muy y cua ay xoa chïy', C01-1079), jointly corresponding to single Rome final entry p.164 r6 ('尔問伊看要若錢了亦未' / 'lu muy y cua ay zoa. chiy. diao ya bue.'). |

## 4. Low-Threshold Divergences Post-W8AB Exact-Bound (15 Pairs)

| ID | Status | Hanzi | Rome `record_id` | Rome Rom | Paris Rom | Rome Gloss | Paris Gloss | Paris `record_id` | Sim (R/G) | W8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `C01-0475` | `MATCHED_GLOSS_DIVERGENCE` | 億 | `20_Angelica_Ms60:p0054:entry:3` | `Ec.` | `Ec.` | 100000 / 100 Veses 100[墨迹不明] | 100000. | `19_BnF_Chinois9276:p0064:entry:3` | 1.00/0.44 | W8-132 |
| `C01-0497` | `MATCHED_ROM_DIVERGENCE` | 熟 | `20_Angelica_Ms60:p0056:entry:5` | `Sec.` | `See` | Cozido. | Cozido. | `19_BnF_Chinois9276:p0066:entry:5` | 0.67/1.00 | W8-133 |
| `C01-0669` | `MATCHED_ROM_DIVERGENCE` | 莫吉 | `20_Angelica_Ms60:p0078:entry:9` | `Bo [墨迹不明]` | `Bo quig.` | No es menester. | No es menester. | `19_BnF_Chinois9276:p0088:entry:9` | 0.44/1.00 | W8-008 |
| `C01-0807` | `MATCHED_ROM_DIVERGENCE` | 攪擾 | `20_Angelica_Ms60:p0110:entry:7` | `Cuíau Tíau` | `Quian Zíau.` | estoruar. | ostoruar. | `19_BnF_Chinois9276:p0120:entry:7` | 0.70/0.88 | W8-134 |
| `C01-0830` | `MATCHED_ROM_DIVERGENCE` | 逃避 | `20_Angelica_Ms60:p0114:entry:7` | `To cíam.` | `To phía / ciaru.` | Esconderse | Esconder. se | `19_BnF_Chinois9276:p0124:entry:8` | 0.57/0.95 | W8-135 |
| `C01-0871` | `MATCHED_ROM_DIVERGENCE` | 幾過 | `20_Angelica_Ms60:p0122:entry:5` | `Cuí cue` | `Cuí ene.` | Cuantas vezes. | Cuantas vezes. | `19_BnF_Chinois9276:p0132:entry:5` | 0.71/1.00 | W8-137 |
| `C01-0895` | `MATCHED_ROM_DIVERGENCE` | 留宿 | `20_Angelica_Ms60:p0126:entry:11` | `Lau hia` | `Lau sua` | Ospedar. | ospedar. | `19_BnF_Chinois9276:p0136:entry:11` | 0.71/1.00 | W8-138 |
| `C01-0944` | `MATCHED_GLOSS_DIVERGENCE` | 是乜人 | `20_Angelica_Ms60:p0134:entry:10` | `Ci mí lang` | `Cí sí mi lang` | Sí |  | `19_BnF_Chinois9276:p0144:entry:8` | 0.87/0.00 |  |
| `C01-0958` | `MATCHED_ROM_DIVERGENCE` | 乱 | `20_Angelica_Ms60:p0138:entry:9` | `loam` | `lvan` | En vano. | En vano. | `19_BnF_Chinois9276:p0148:entry:9` | 0.50/1.00 | W8-001 |
| `C01-1005` | `MATCHED_ROM_DIVERGENCE` | 病 | `20_Angelica_Ms60:p0147:entry:2` | `sin cov.` | `` | mano | mano. | `19_BnF_Chinois9276:p0158:entry:1` | 0.00/1.00 |  |
| `C01-1014` | `MATCHED_BOTH_DIVERGENCE` | 雨 | `20_Angelica_Ms60:p0147:entry:11` | `hoo,` | `koco` | llovẽ |  | `19_BnF_Chinois9276:p0158:entry:9` | 0.57/0.00 | W8-142 |
| `C01-1033` | `MATCHED_GLOSS_DIVERGENCE` | 告狀 | `20_Angelica_Ms60:p0150:entry:2` | `co çhun` | `co çhun` | presento peticion / pido pleito | presente* prono pudo pluto | `19_BnF_Chinois9276:p0162:entry:2` | 1.00/0.62 |  |
| `C01-1039` | `MATCHED_GLOSS_DIVERGENCE` | 柴脚拘 | `20_Angelica_Ms60:p0150:entry:8` | `çha qha cu` | `çha qha cu` |  | torm.to | `19_BnF_Chinois9276:p0162:entry:7` | 1.00/0.00 |  |
| `C01-1040` | `MATCHED_ROM_DIVERGENCE` | 拘項 | `20_Angelica_Ms60:p0150:entry:9` | `cu am` | `Cu thau am` |  |  | `19_BnF_Chinois9276:p0162:entry:8` | 0.67/— | W8-005 |
| `C01-1052` | `MATCHED_ROM_DIVERGENCE` | 待伊来 | `20_Angelica_Ms60:p0154:entry:6` | `tai i lai` | `tai` | espera | upera | `19_BnF_Chinois9276:p0166:entry:6` | 0.50/0.73 | W8-148 |

## 5. Wave 8A+8B Exact-Bound Overlay Layer (34 Applied, 2 Refused)

| Patch ID | Canonical `target_record_id` | Collation ID | Field | Status | Raw Diplomatic | Curated Overlay |
| --- | --- | --- | --- | --- | --- | --- |
| `W8-001` | `19_BnF_Chinois9276:p0148:entry:9` | `C01-0958` | `romanization_raw` | `CORRECTED` | `Svan` | `lvan` |
| `W8-002` | `19_BnF_Chinois9276:p0158:entry:6` | `C01-1010` | `spanish_gloss` | `CORRECTED` | `sĭncor.` | `boca.` |
| `W8-003` | `20_Angelica_Ms60:p0112:entry:1` | `C01-0812` | `romanization_raw` | `CORRECTED` | `Sou` | `Pom` |
| `W8-004` | `20_Angelica_Ms60:p0148:entry:1` | `C01-1025` | `romanization_raw` | `VERIFIED_VARIANT` | `tamo bong eng` | `tamo bong eng` |
| `W8-005` | `20_Angelica_Ms60:p0150:entry:9` | `C01-1040` | `romanization_raw` | `VERIFIED_VARIANT` | `cu am` | `cu am` |
| `W8-006` | `20_Angelica_Ms60:p0150:entry:5` | `C01-1036` | `romanization_raw` | `VERIFIED_VARIANT` | `ca` | `ca` |
| `W8-007` | `20_Angelica_Ms60:p0042:entry:4` | `C01-0370` | `romanization_raw` | `CORRECTED` | `Pee` | `Pœ` |
| `W8-008` | `20_Angelica_Ms60:p0078:entry:9` | `C01-0669` | `romanization_raw` | `VERIFIED_ILLEGIBLE` | `Bo [墨迹不明]` | `Bo [墨迹不明]` |
| `W8-009` | `20_Angelica_Ms60:p0110:entry:10` | `C01-0810` | `romanization_raw` | `CORRECTED` | `Ha.` | `He.` |
| `W8-010` | `20_Angelica_Ms60:p0147:entry:3` | `C01-1006` | `romanization_raw` | `CORRECTED` | `hu` | `xu` |
| `W8-092` | `20_Angelica_Ms60:p0152:entry:4` | `C01-1044` | `entries[3].spanish_gloss` | `VERIFIED_VARIANT` | `tp̃õ` | `tp̃õ` |
| `W8-093` | `19_BnF_Chinois9276:p0170:entry:3` | `C01-1060` | `entries[2].spanish_gloss` | `CORRECTED` | `*vgti` | `*vsti` |
| `W8-131` | `20_Angelica_Ms60:p0003:entry:8` | `C01-0008` | `romanization_raw` | `CORRECTED` | `Sĕa` | `Sĕe` |
| `W8-132` | `20_Angelica_Ms60:p0054:entry:3` | `C01-0475` | `spanish_gloss` | `VERIFIED_ILLEGIBLE` | `100000 / 100 Veses 100[墨迹不明]` | `100000 / 100 Veses 100[墨迹不明]` |
| `W8-133` | `19_BnF_Chinois9276:p0066:entry:5` | `C01-0497` | `romanization_raw` | `VERIFIED_VARIANT` | `See` | `See` |
| `W8-134` | `19_BnF_Chinois9276:p0120:entry:7` | `C01-0807` | `spanish_gloss` | `CORRECTED` | `ostornar.` | `ostoruar.` |
| `W8-135` | `19_BnF_Chinois9276:p0124:entry:8` | `C01-0830` | `romanization_raw` | `CORRECTED` | `To phía` | `To phía / ciaru.` |
| `W8-136` | `19_BnF_Chinois9276:p0124:entry:5` | `C01-0858` | `romanization_raw` | `VERIFIED_VARIANT` | `Chue*` | `Chue*` |
| `W8-137` | `19_BnF_Chinois9276:p0132:entry:5` | `C01-0871` | `romanization_raw` | `VERIFIED_VARIANT` | `Cuí ene.` | `Cuí ene.` |
| `W8-138` | `19_BnF_Chinois9276:p0136:entry:11` | `C01-0895` | `romanization_raw` | `VERIFIED_VARIANT` | `Lau sua` | `Lau sua` |
| `W8-141` | `19_BnF_Chinois9276:p0158:entry:4` | `C01-1009` | `romanization_raw` | `CORRECTED` | `Uosoí / yan` | `yan` |
| `W8-142` | `19_BnF_Chinois9276:p0158:entry:9` | `C01-1014` | `romanization_raw` | `VERIFIED_VARIANT` | `koco` | `koco` |
| `W8-143` | `20_Angelica_Ms60:p0147:entry:19` | `C01-1023` | `romanization_raw` | `CORRECTED` | `hue` | `xue` |
| `W8-144` | `20_Angelica_Ms60:p0148:entry:6` | `C01-1030` | `spanish_gloss` | `CORRECTED` | `[墨迹不明]` | `puesto` |
| `W8-145` | `19_BnF_Chinois9276:p0160:entry:6` | `C01-1030` | `spanish_gloss` | `CORRECTED` | `pueglo.` | `puesto.` |
| `W8-146` | `19_BnF_Chinois9276:p0162:entry:1` | `C01-1032` | `spanish_gloss` | `CORRECTED` | `ono pet.` | `pet.ᵒⁿ` |
| `W8-147` | `19_BnF_Chinois9276:p0164:entry:4` | `C01-1044` | `spanish_gloss` | `CORRECTED` | `no gasto 1 ps.` | `no gasto tp̃õ` |
| `W8-148` | `19_BnF_Chinois9276:p0166:entry:6` | `C01-1052` | `romanization_raw` | `VERIFIED_VARIANT` | `tai` | `tai` |
| `W8-270` | `19_BnF_Chinois9276:p0172:entry:6` | `C01-1068` | `entries[5].spanish_gloss` | `VERIFIED_VARIANT` | `Conqte dio.` | `Conqte dio.` |
| `W8-271` | `19_BnF_Chinois9276:p0100:entry:6` | `C01-0739` | `entries[5].spanish_gloss` | `VERIFIED_VARIANT` | `Tu qeres qtos días menester. Que dias lo abra menester?` | `Tu qeres qtos días menester. Que dias lo abra menester?` |
| `W8-272` | `19_BnF_Chinois9276:p0114:entry:3` | `C01-0783` | `entries[2].spanish_gloss` | `CORRECTED` | `tu si niegas y ombre no dartormto.` | `tu si niegas y ombre no dar tormᵗᵒ.` |
| `W8-273` | `19_BnF_Chinois9276:p0128:entry:5` | `C01-0850` | `entries[4].spanish_gloss` | `VERIFIED_VARIANT` | `Par Barato enprego.` | `Par Barato enprego.` |
| `W8-274` | `20_Angelica_Ms60:p0158:entry:5` | `C01-1062` | `entries[4].spanish_gloss` | `VERIFIED_VARIANT` | `Por amor del pobre aora p̃dona le basta.` | `Por amor del pobre aora p̃dona le basta.` |
| `W8-275` | `20_Angelica_Ms60:p0118:entry:9` | `C01-0854` | `entries[8].spanish_gloss` | `VERIFIED_VARIANT` | `Blanq̃ar manta.` | `Blanq̃ar manta.` |

### Refused `AMBIGUOUS_UNBOUND` Patches (A02 Hardening)

- `W8-139` (`19_BnF_Chinois9276` p.144, `spanish_gloss`, `old_text=''` → `'sí'`): `AMBIGUOUS_UNBOUND` — Refused automatic attachment under A02 exact-binding policy (empty old_text cannot uniquely bind to a single record without manual record_id assignment).
- `W8-140` (`19_BnF_Chinois9276` p.158, `romanization_raw`, `old_text=''` → `'sĭncor.'`): `AMBIGUOUS_UNBOUND` — Refused automatic attachment under A02 exact-binding policy (empty old_text cannot uniquely bind to a single record without manual record_id assignment).

## 6. Systematic Orthographic Comparison (1,036 Strict 1:1 Pairs)

| Feature | Count | Share of 1,036 Pairs |
| --- | ---: | ---: |
| Exact character-for-character identical romanization | 501 | 48.4% |
| Identical after normalizing case/diacritics/punctuation | 407 | 39.3% |
| Trailing period in both Rome & Paris | 585 | 56.5% |
| Trailing period in Paris BnF only | 167 | 16.1% |
| Trailing period in Rome Angelica only | 70 | 6.8% |
| Non-ASCII diacritics/ligatures in Rome romanization | 464 | 44.8% |
| Non-ASCII diacritics/ligatures in Paris romanization | 471 | 45.5% |
| Cedilla (`ç`/`Ç`) present in either witness | 33 | 3.2% |

