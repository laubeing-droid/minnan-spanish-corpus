# COMP_02: Dual-Manuscript Comparative Edition — Francisco Díaz (comp. c. 1640–1643) Leiden `Acad. 229` × Kraków/Berlin `Berol. Ms. sin. 13` (`SBB PPN3358707539`) [Round-2 Unified Edition]

**Edition Architecture:** Non-destructive diplomatic base + globally unique canonical `record_id`s (`0` collisions) + Wave 8A+8B `EXACT_UNIQUE_BOUND` visual overlay (`66` patches: `40` Leiden, `26` SBB; `0` ambiguous patches attached; `adjudicator_source: ai_visual_crop_unverified_by_human_expert`). Full paired-instance collation, unique-Hanzi inventories, and the complete `character_normalization_log` are published in [`COMP_02_DIAZ_1643_LEIDEN_VS_SBB.json`](COMP_02_DIAZ_1643_LEIDEN_VS_SBB.json).

> **Witness Identity Correction (A08):** Staatsbibliothek zu Berlin `Ms. sin. 13` (`PPN3358707539`) and Biblioteka Jagiellońska (Kraków) `Berol. Ms. sin. 13` are the **EXACT SAME physical manuscript** (now housed at Biblioteka Jagiellońska, Kraków, as part of the WWII Berlinka holdings, digitized by SBB). Per Cecchetti & Tola, it is an undated late-17th-century manuscript copy of a compilation dated c. 1640–1643. Kraków `Berol. Ms. sin. 13` is **never** treated as an uncollated outgroup.

> **Stemmatic Boundary (A10):** Cross-manuscript lexical and orthographic divergences are presented as evidence for a **relative stemmatic hypothesis**, not a deductive proof against direct derivation or intermediate editorial contamination. Independent ink collation with genuine external witnesses (e.g. Oxford Bodleian manuscripts) remains required.

## 1. Dual-Regime Collation Summary (Strict Unicode `Script=Han` vs. Normalized Round-2)

| Metric | Strict `Script=Han` Raw | Strict `Script=Han` Post-W8AB | Normalized R2 Raw | Normalized R2 Post-W8AB |
| --- | ---: | ---: | ---: | ---: |
| Leiden `Acad. 229` body entries (total `7,939`) | 7,903 | 7,904 | 7,923 | 7,923 |
| Leiden excluded entries | 36 | 35 | 16 | 16 |
| Kraków/Berlin `Berol. Ms. sin. 13` body entries (total `7,171`) | 7,139 | 7,139 | 7,157 | 7,157 |
| Kraków/Berlin excluded entries | 32 | 32 | 14 | 14 |
| Leiden unique Hanzi | 6,564 | 6,568 | 6,577 | 6,580 |
| Kraków/Berlin unique Hanzi | 6,160 | 6,160 | 6,175 | 6,175 |
| **Shared unique Hanzi** | **5,700** | **5,736** | **5,718** | **5,754** |
| Leiden-only unique Hanzi | 864 | 832 | 859 | 826 |
| Kraków/Berlin-only unique Hanzi | 460 | 424 | 457 | 421 |
| **Union unique Hanzi** | **7,024** | **6,992** | **7,034** | **7,001** |

- **Paired entry instances (Normalized R2 Post-W8AB):** **6,535** (`1,300` high-agreement `rom>=0.75 & gloss>=0.50`; `1,154` rom divergences `rom<0.55 & gloss>=0.50`; `934` gloss divergences `rom>=0.80 & gloss<0.25`; `4` remaining Hanzi-slip candidates).
- **Exact-binding note (A02):** `W8-011` (`窔→宎`) is bound exclusively to `B09_Diaz_1643_Leiden:p0077:entry:7` (leaving `entry:11` untouched), and `W8-170` (`麽→麼`) is bound exclusively to `B09_Diaz_1643_SBB:p0424:entry:c2r4` (leaving `c3r2` untouched, so `麽` remains in SBB-only unique Hanzi).

## 2. Complete Character Normalization Log (68 Non-Strict Entries — Zero Black-Box Drift)

| Source | Canonical `record_id` | Page | Raw Hanzi | Post-W8AB Hanzi | Normalized R2 | Rule | Included in R2 |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0003:entry:9` | p.3 | `竈 / 灶` | `竈 / 灶` | `竈` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0004:entry:20` | p.4 | `磔 / 矺` | `磔 / 矺` | `磔` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0004:entry:29` | p.4 | `讁 / 謫` | `讁 / 謫` | `讁` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0005:entry:19` | p.5 | `瞪 / 瞠` | `瞪 / 瞠` | `瞪` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0007:entry:7` | p.7 | `凄 / 淒` | `凄 / 淒` | `凄` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0008:entry:12` | p.8 | `蹌蹌` | `蹌蹌` | `—` | `excluded_multi_char_compound` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0009:entry:13` | p.9 | `蹐 / 踏` | `蹐 / 踏` | `蹐` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0010:entry:5` | p.10 | `漸 / 游` | `漸 / 游` | `漸` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0010:entry:7` | p.10 | `遷 / 迁 / 遞` | `遷 / 迁 / 遞` | `遷` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0011:entry:1` | p.11 | `鰍 / 鰌` | `鰍 / 鰌` | `鰍` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0011:entry:4` | p.11 | `□` | `□` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0012:entry:2` | p.12 | `□` | `□` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0012:entry:26` | p.12 | `尋 / 斧` | `尋 / 斧` | `尋` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0015:entry:16` | p.15 | `□` | `□` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0015:entry:26` | p.15 | `□` | `□` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0017:entry:33` | p.17 | `眥 / 睚` | `眦` | `眦` | `strict_single_han` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0018:entry:37` | p.18 | `□` | `□` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0019:entry:5` | p.19 | `棕 / 椶` | `棕 / 椶` | `棕` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0019:entry:7` | p.19 | `總 / 摠 / 緫` | `總 / 摠 / 緫` | `總` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0019:entry:18` | p.19 | `悤 / 匆` | `悤 / 匆` | `悤` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0019:entry:22` | p.19 | `息 / 囱 / 窗` | `息 / 囱 / 窗` | `息` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0022:entry:5` | p.22 | `□` | `□` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0022:entry:19` | p.22 | `鱨 / 鲿` | `鱨 / 鲿` | `鱨` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0025:entry:13` | p.25 | `鼂 / 晁` | `鼂 / 晁` | `鼂` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0025:entry:18` | p.25 | `赭 / 赤` | `赭 / 赤` | `赭` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0025:entry:33` | p.25 | `靼 / 韃 / 蟄 / 掣` | `靼 / 韃 / 蟄 / 掣` | `靼` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0042:entry:11` | p.42 | `` | `` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0045:entry:25` | p.45 | `艴色` | `艴色` | `—` | `excluded_multi_char_compound` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0121:entry:19` | p.121 | `[Inserted Chinese leaf, side A]` | `[Inserted Chinese leaf, side A]` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0122:entry:1` | p.122 | `[Inserted Chinese leaf, side B]` | `[Inserted Chinese leaf, side B]` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0154:entry:36` | p.154 | `徘徊` | `徘徊` | `—` | `excluded_multi_char_compound` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0157:entry:3` | p.157 | `炮烙` | `炮烙` | `—` | `excluded_multi_char_compound` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0181:entry:27` | p.181 | `[unclear: 忄+雙]` | `[unclear: 忄+雙]` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0189:entry:25` | p.189 | `[鼠+召]` | `[鼠+召]` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0193:entry:28` | p.193 | `[扌+墯]` | `[扌+墯]` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_Leiden` | `B09_Diaz_1643_Leiden:p0204:entry:18` | p.204 | `[?]攫` | `[?]攫` | `攫` | `strip_question_bracket_marker` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0008:entry:c1r1` | p.8 | `□` | `□` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0009:entry:c2r2` | p.9 | `□` | `□` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0052:c1:r3:e3` | p.52 | `麁[?]` | `麁[?]` | `麁` | `strip_question_bracket_marker` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0119:c2:r2:e6` | p.119 | `川 巛` | `川 巛` | `川` | `split_space_take_first_headword` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0121:c1:r3:e3` | p.121 | `[業刂]` | `[業刂]` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0147:c1:r1:e1` | p.147 | `磚[?]` | `磚[?]` | `磚` | `strip_question_bracket_marker` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0149:c2:r1:e5` | p.149 | `砰[?]` | `砰[?]` | `砰` | `strip_question_bracket_marker` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0154:c2:r1:e5` | p.154 | `⿰魚噩` | `⿰魚噩` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0155:c1:r2:e2` | p.155 | `⿰口咢` | `⿰口咢` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0155:c3:r3:e11` | p.155 | `⿰糸畏` | `⿰糸畏` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0156:c1:r3:e3` | p.156 | `圍 圍` | `圍 圍` | `圍` | `split_space_take_first_headword` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0157:c2:r4:e8` | p.157 | `⿰骨丸` | `⿰骨丸` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0167:c3:r3:e11` | p.167 | `昊 暤` | `昊 暤` | `昊` | `split_space_take_first_headword` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0169:c1:r2:e2` | p.169 | `⿰言幸` | `⿰言幸` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0170:c1:r3:e3` | p.170 | `⿱曰子` | `⿱曰子` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0173:c2:r4:e8` | p.173 | `糸 系` | `糸 系` | `糸` | `split_space_take_first_headword` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0232:c2:r2:e6` | p.232 | `业 業` | `业 業` | `业` | `split_space_take_first_headword` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0279:c1:r4:e4` | p.279 | `月 肉` | `月 肉` | `月` | `split_space_take_first_headword` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0281:c1:r1:e1` | p.281 | `蘂 木` | `蘂 木` | `蘂` | `split_space_take_first_headword` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0281:c2:r1:e5` | p.281 | `睿 壡` | `睿 壡` | `睿` | `split_space_take_first_headword` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0291:c1:r2:e2` | p.291 | `格 挌` | `格 挌` | `格` | `split_space_take_first_headword` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0296:c2:r2:e6` | p.296 | `冦 寇` | `冦 寇` | `冦` | `split_space_take_first_headword` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0356:entry:c2r2` | p.356 | `□(馬+匡)` | `□(馬+匡)` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0361:entry:c1r2` | p.361 | `□(木+魁)` | `□(木+魁)` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0372:entry:c3r2` | p.372 | `□(日+良)` | `□(日+良)` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0381:c3:r1:e9` | p.381 | `黎[?]` | `黎[?]` | `黎` | `strip_question_bracket_marker` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0390:c2:r1:e5` | p.390 | `疁[?]` | `疁[?]` | `疁` | `strip_question_bracket_marker` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0428:c2:r1:e5` | p.428 | `羙 / 美` | `羙 / 美` | `羙` | `split_slash_take_first_headword` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0430:c2:r2:e6` | p.430 | `□` | `□` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0441:c1:r3:e3` | p.441 | `□` | `□` | `—` | `excluded_placeholder_or_ids` | NO |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0509:c1:r2:e2` | p.509 | `湏 須` | `湏 須` | `湏` | `split_space_take_first_headword` | YES |
| `B09_Diaz_1643_SBB` | `B09_Diaz_1643_SBB:p0544:c3:r1:e9` | p.544 | `𠊱[?]` | `𠊱[?]` | `𠊱` | `strip_question_bracket_marker` | YES |

## 3. Wave 8A+8B Exact-Bound Overlay Layer (66 Patches)

| Patch ID | Canonical `target_record_id` | Field | Status | Raw Diplomatic | Curated Overlay |
| --- | --- | --- | --- | --- | --- |
| `W8-011` | `B09_Diaz_1643_Leiden:p0077:entry:7` | `hanzi` | `CORRECTED` | `窔` | `宎` |
| `W8-012` | `B09_Diaz_1643_Leiden:p0025:entry:32` | `hanzi` | `CORRECTED` | `懾` | `慴` |
| `W8-013` | `B09_Diaz_1643_Leiden:p0080:entry:26` | `hanzi` | `CORRECTED` | `灩` | `灧` |
| `W8-014` | `B09_Diaz_1643_Leiden:p0122:entry:10` | `hanzi` | `CORRECTED` | `褌` | `裩` |
| `W8-015` | `B09_Diaz_1643_Leiden:p0130:entry:19` | `hanzi` | `CORRECTED` | `盠` | `盭` |
| `W8-016` | `B09_Diaz_1643_Leiden:p0159:entry:24` | `hanzi` | `CORRECTED` | `鞸` | `鞁` |
| `W8-017` | `B09_Diaz_1643_Leiden:p0033:entry:35` | `hanzi` | `CORRECTED` | `譖` | `讚` |
| `W8-018` | `B09_Diaz_1643_Leiden:p0096:entry:9` | `hanzi` | `CORRECTED` | `橰` | `槁` |
| `W8-019` | `B09_Diaz_1643_Leiden:p0106:entry:32` | `hanzi` | `CORRECTED` | `譣` | `謇` |
| `W8-020` | `B09_Diaz_1643_Leiden:p0120:entry:28` | `hanzi` | `CORRECTED` | `䯻` | `鬠` |
| `W8-021` | `B09_Diaz_1643_SBB:p0281:c1:r2:e2` | `hanzi` | `CORRECTED` | `鋭` | `銳` |
| `W8-022` | `B09_Diaz_1643_SBB:p0228:c1:r2:e2` | `hanzi` | `CORRECTED` | `幺` | `么` |
| `W8-023` | `B09_Diaz_1643_SBB:p0413:entry:c2r2` | `hanzi` | `CORRECTED` | `黙` | `默` |
| `W8-024` | `B09_Diaz_1643_Leiden:p0191:entry:30` | `hanzi` | `CORRECTED` | `巓` | `巔` |
| `W8-025` | `B09_Diaz_1643_Leiden:p0084:entry:29` | `hanzi` | `CORRECTED` | `棫` | `稢` |
| `W8-081` | `B09_Diaz_1643_Leiden:p0027:entry:20` | `entries[19].gloss` | `CORRECTED` | `maf` | `mas` |
| `W8-082` | `B09_Diaz_1643_Leiden:p0090:entry:18` | `entries[17].gloss` | `CORRECTED` | `def Ciencia.` | `de Sciencia.` |
| `W8-083` | `B09_Diaz_1643_Leiden:p0176:entry:33` | `entries[32].gloss` | `CORRECTED` | `fiēn` | `siēn` |
| `W8-084` | `B09_Diaz_1643_Leiden:p0097:entry:12` | `entries[11].gloss` | `CORRECTED` | `enclluase` | `exellente` |
| `W8-085` | `B09_Diaz_1643_Leiden:p0155:entry:26` | `entries[25].gloss` | `CORRECTED` | `poúen` | `pouán` |
| `W8-086` | `B09_Diaz_1643_SBB:p0176:c1:r3:e3` | `entries[2].gloss` | `CORRECTED` | `ingnre.` | `in gñre.` |
| `W8-087` | `B09_Diaz_1643_SBB:p0051:c2:r1:e5` | `entries[4].gloss` | `VERIFIED_VARIANT` | `instrmento` | `instrmento` |
| `W8-088` | `B09_Diaz_1643_SBB:p0454:entry:c1r2` | `entries[1].gloss_text` | `CORRECTED` | `satisffho` | `satisfho` |
| `W8-089` | `B09_Diaz_1643_SBB:p0104:c3:r2:e10` | `entries[9].gloss` | `CORRECTED` | `afir,marlo` | `afir=marlo` |
| `W8-149` | `B09_Diaz_1643_Leiden:p0104:entry:3` | `hanzi` | `CORRECTED` | `暾` | `曒` |
| `W8-150` | `B09_Diaz_1643_SBB:p0238:c2:r4:e8` | `hanzi` | `CORRECTED` | `塩` | `盐` |
| `W8-151` | `B09_Diaz_1643_Leiden:p0150:entry:14` | `hanzi` | `CORRECTED` | `陧` | `臲` |
| `W8-152` | `B09_Diaz_1643_SBB:p0440:c3:r4:e12` | `hanzi` | `CORRECTED` | `隉` | `臲` |
| `W8-153` | `B09_Diaz_1643_Leiden:p0064:entry:16` | `hanzi` | `VERIFIED_VARIANT` | `蜎` | `蜎` |
| `W8-154` | `B09_Diaz_1643_Leiden:p0059:entry:36` | `hanzi` | `CORRECTED` | `獶` | `獡` |
| `W8-155` | `B09_Diaz_1643_SBB:p0179:c1:r2:e2` | `hanzi` | `CORRECTED` | `𤠔` | `獡` |
| `W8-156` | `B09_Diaz_1643_Leiden:p0128:entry:29` | `hanzi` | `CORRECTED` | `𧱟` | `䝏` |
| `W8-157` | `B09_Diaz_1643_SBB:p0379:c1:r3:e3` | `hanzi` | `CORRECTED` | `𧱈` | `䝏` |
| `W8-158` | `B09_Diaz_1643_SBB:p0089:c1:r1:e1` | `hanzi` | `VERIFIED_VARIANT` | `謉` | `謉` |
| `W8-159` | `B09_Diaz_1643_Leiden:p0157:entry:2` | `hanzi` | `CORRECTED` | `𠰹` | `炰` |
| `W8-160` | `B09_Diaz_1643_SBB:p0342:c3:r4:e12` | `hanzi` | `CORRECTED` | `罥` | `羂` |
| `W8-161` | `B09_Diaz_1643_SBB:p0390:c2:r4:e8` | `hanzi` | `CORRECTED` | `栁` | `桺` |
| `W8-162` | `B09_Diaz_1643_Leiden:p0186:entry:28` | `hanzi` | `CORRECTED` | `鞀` | `鼗` |
| `W8-163` | `B09_Diaz_1643_SBB:p0289:c3:r4:e12` | `hanzi` | `CORRECTED` | `稾` | `槀` |
| `W8-164` | `B09_Diaz_1643_SBB:p0388:c2:r3:e7` | `hanzi` | `CORRECTED` | `蘞` | `蘝` |
| `W8-165` | `B09_Diaz_1643_Leiden:p0116:entry:6` | `hanzi` | `CORRECTED` | `鞈` | `韐` |
| `W8-166` | `B09_Diaz_1643_SBB:p0446:c1:r1:e1` | `hanzi` | `CORRECTED` | `衄` | `衂` |
| `W8-167` | `B09_Diaz_1643_Leiden:p0138:entry:13` | `hanzi` | `CORRECTED` | `痲` | `痳` |
| `W8-168` | `B09_Diaz_1643_SBB:p0439:c3:r2:e10` | `hanzi` | `CORRECTED` | `囓` | `齧` |
| `W8-169` | `B09_Diaz_1643_SBB:p0295:c1:r2:e2` | `hanzi` | `CORRECTED` | `耉` | `耇` |
| `W8-170` | `B09_Diaz_1643_SBB:p0424:entry:c2r4` | `hanzi` | `CORRECTED` | `麽` | `麼` |
| `W8-171` | `B09_Diaz_1643_Leiden:p0098:entry:6` | `hanzi` | `CORRECTED` | `褠` | `鞲` |
| `W8-172` | `B09_Diaz_1643_Leiden:p0017:entry:33` | `hanzi` | `CORRECTED` | `眥 / 睚` | `眦` |
| `W8-173` | `B09_Diaz_1643_Leiden:p0145:entry:24` | `hanzi` | `CORRECTED` | `氀` | `氁` |
| `W8-174` | `B09_Diaz_1643_Leiden:p0111:entry:19` | `hanzi` | `CORRECTED` | `鞫` | `諊` |
| `W8-175` | `B09_Diaz_1643_Leiden:p0111:entry:20` | `hanzi` | `CORRECTED` | `髺` | `𩭼` |
| `W8-176` | `B09_Diaz_1643_Leiden:p0138:entry:5` | `hanzi` | `CORRECTED` | `圞` | `圝` |
| `W8-177` | `B09_Diaz_1643_SBB:p0387:c3:r3:e11` | `hanzi` | `CORRECTED` | `蘞` | `蘝` |
| `W8-178` | `B09_Diaz_1643_SBB:p0080:c2:r4:e8` | `hanzi` | `CORRECTED` | `掣` | `制` |
| `W8-179` | `B09_Diaz_1643_SBB:p0499:c2:r4:e8` | `hanzi` | `VERIFIED_VARIANT` | `瀟` | `瀟` |
| `W8-180` | `B09_Diaz_1643_SBB:p0597:c1:r3:e3` | `hanzi` | `VERIFIED_VARIANT` | `哂` | `哂` |
| `W8-280` | `B09_Diaz_1643_Leiden:p0210:entry:6` | `entries[5].gloss` | `VERIFIED_VARIANT` | `p̃gtando.` | `p̃gtando.` |
| `W8-281` | `B09_Diaz_1643_Leiden:p0192:entry:32` | `entries[31].gloss` | `CORRECTED` | `fíng` | `fuén` |
| `W8-282` | `B09_Diaz_1643_Leiden:p0160:entry:27` | `entries[26].gloss` | `CORRECTED` | `Empldr` | `Exemplar` |
| `W8-283` | `B09_Diaz_1643_Leiden:p0211:entry:28` | `entries[27].gloss` | `CORRECTED` | `escnt.to` | `esent.ᵈᵒ` |
| `W8-284` | `B09_Diaz_1643_Leiden:p0172:entry:31` | `entries[30].gloss` | `CORRECTED` | `fiú` | `fú` |
| `W8-285` | `B09_Diaz_1643_Leiden:p0204:entry:25` | `entries[24].gloss` | `CORRECTED` | `aute` | `auec` |
| `W8-286` | `B09_Diaz_1643_Leiden:p0042:entry:12` | `entries[11].gloss` | `CORRECTED` | `qtiebra.` | `= tierra.` |
| `W8-287` | `B09_Diaz_1643_Leiden:p0094:entry:9` | `entries[8].gloss` | `CORRECTED` | `Enlcuet` | `Enleuer` |
| `W8-288` | `B09_Diaz_1643_SBB:p0470:entry:c3r3` | `entries[10].gloss_text` | `CORRECTED` | `dr̃cho` | `desho` |
| `W8-289` | `B09_Diaz_1643_SBB:p0451:entry:c1r3` | `entries[2].gloss_text` | `VERIFIED_VARIANT` | `Fīm` | `Fīm` |

## 4. Systematic Orthographic & Tone-Mark Comparison (Post-W8AB Paired Instances)

| Feature | Count | Share of Paired Instances |
| --- | ---: | ---: |
| Identical base syllable (after stripping tone marks & case) | 1,831 | 28.0% |
| Exact character-for-character identical romanization | 475 | 7.3% |
| Leiden lowercase initial vs Kraków/Berlin Title-case initial | 1,609 | 24.6% |
| Both manuscripts Title-case initial | 1,461 | 22.4% |
| Both manuscripts lowercase initial | 3 | 0.0% |
| Final `-y` in Leiden vs `-i` in Kraków/Berlin | 480 | 7.3% |
| Final `-i` in Leiden vs `-y` in Kraków/Berlin | 0 | 0.0% |
| Final `-ng` in Leiden vs Portuguese `-m` in Kraków/Berlin | 576 | 8.8% |
| Kraków/Berlin carries an interlinear/later Latin gloss layer | 858 | 13.1% |

## 5. Remaining Hanzi-Slip Candidates Post-W8AB (4 Pairs)

| Gloss Sim | Norm Rom | Leiden Hanzi (`record_id`) | Kraków/Berlin Hanzi (`record_id`) | Leiden Gloss | Kraków/Berlin Gloss |
| ---: | --- | --- | --- | --- | --- |
| 1.00 | `cien` | `殲` (`B09_Diaz_1643_Leiden:p0009:entry:23`) | `𣒃` (`B09_Diaz_1643_SBB:p0035:c2:r1:e5`) | □ |  |
| 1.00 | `co` | `糳` (`B09_Diaz_1643_Leiden:p0015:entry:6`) | `笮` (`B09_Diaz_1643_SBB:p0048:c2:r4:e8`) | 米精也 |  |
| 1.00 | `co` | `糳` (`B09_Diaz_1643_Leiden:p0015:entry:6`) | `踧` (`B09_Diaz_1643_SBB:p0050:c1:r1:e1`) | 米精也 |  |
| 0.92 | `cheu` | `魗` (`B09_Diaz_1643_Leiden:p0028:entry:43`) | `謉` (`B09_Diaz_1643_SBB:p0089:c1:r1:e1`) | Aborrecerlo hecharlo de si. | Aborrecer, hechar de si, |

