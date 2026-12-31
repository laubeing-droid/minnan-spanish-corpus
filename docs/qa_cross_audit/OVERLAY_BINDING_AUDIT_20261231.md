# Wave 8 Overlay Binding Audit Receipt (2026-12-31, A02 Remediation)

## Summary

- **Total Wave 8 patches audited**: `339` (`W8-001`..`W8-339`)
- **`EXACT_UNIQUE_BOUND`**: `315` patches (bound to `314` unique records)
- **`AMBIGUOUS_UNBOUND` (refused automatic attachment)**: `24` patches
- **Formerly multi-hit patches resolved to single exact record**: `16`
- **Over-attachment reconciliation**: legacy `339 patches -> 342 records` (page-wildcard fallback) -> hardened `315 bound patches -> 314 unique overlaid records` (`0` multi-record attachments, `0` wrong-entry attachments)
- **Adjudicator provenance (`adjudicator_source`)**: `ai_visual_crop_unverified_by_human_expert` (no claim of human expert sign-off)

## Key Audit Counterexamples Verified

- **`W8-011`** (`B09_Diaz_1643_Leiden` p.77, `old_text='窔'`): legacy wildcard hit `2` entries (`entry:7, entry:11`); now strictly bound ONLY to **`B09_Diaz_1643_Leiden:p0077:entry:7`** (`entry:7`, method=`reason_quoted_context('Lugar obscuro de...')`, snippet=`窔 | yào | Lugar obscuro de la Casa. retrete.`).
- **`W8-170`** (`B09_Diaz_1643_SBB` p.424, `old_text='麽'`): legacy wildcard hit `2` entries (`entry:c2r4, entry:c3r2`); now strictly bound ONLY to **`B09_Diaz_1643_SBB:p0424:entry:c2r4`** (`entry:c2r4`, method=`reason_col_row(c2r4)`, snippet=`麽 | Mô | Como? Xín mò. Que cossa? que ay? que quieres? Yaō. ^. Una nadada. | hic [above 'a`).

## All Formerly Multi-Hit Patches Resolved (`16` Patches)

| Patch ID | Source | Page | Field | Old Text | Legacy Hits | Bound `record_id` | Method |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| `W8-007` | `20_Angelica_Ms60` | 42 | `romanization_raw` | `Pee` | 2 (`entry:4, entry:9`) | `20_Angelica_Ms60:p0042:entry:4` | `reason_quoted_context('父 Padre.')` |
| `W8-010` | `20_Angelica_Ms60` | 147 | `romanization_raw` | `hu` | 4 (`entry:3, entry:7, entry:18, entry:19`) | `20_Angelica_Ms60:p0147:entry:3` | `reason_quoted_context('魚 pescado')` |
| `W8-011` | `B09_Diaz_1643_Leiden` | 77 | `hanzi` | `窔` | 2 (`entry:7, entry:11`) | `B09_Diaz_1643_Leiden:p0077:entry:7` | `reason_quoted_context('Lugar obscuro de...')` |
| `W8-075` | `22_AUST_Tomo211` | 6 | `hokkien_lines[2]` | `S.P.J.` | 4 (`pair:2, hokkien_line:3, hokkien_line:42, es_line:3`) | `22_AUST_Tomo211:p0006:hokkien_line:3` | `field_and_old_text_unique` |
| `W8-076` | `22_AUST_Tomo211` | 3 | `hokkien_lines[6]` | `S.p.t.` | 3 (`hokkien_line:7, hokkien_line:19, es_line:5`) | `22_AUST_Tomo211:p0003:hokkien_line:7` | `field_and_old_text_unique` |
| `W8-078` | `02_UB_Ms1027` | 25 | `diplomatic_text` | `chincheo` | 2 (`example:2, diplomatic_text`) | `02_UB_Ms1027:p0025:diplomatic_text` | `field_and_old_text_unique` |
| `W8-094` | `B10_Varo_1703` | 49 | `spanish_lines[25]` | `uino` | 2 (`rom_ex:9, es_line:26`) | `B10_Varo_1703:p0049:es_line:26` | `field_and_old_text_unique` |
| `W8-095` | `B10_Varo_1703` | 102 | `spanish_lines[9]` | `vine` | 2 (`rom_ex:6, es_line:10`) | `B10_Varo_1703:p0102:es_line:10` | `field_and_old_text_unique` |
| `W8-170` | `B09_Diaz_1643_SBB` | 424 | `hanzi` | `麽` | 2 (`entry:c2r4, entry:c3r2`) | `B09_Diaz_1643_SBB:p0424:entry:c2r4` | `reason_col_row(c2r4)` |
| `W8-181` | `18_BNE_R33396` | 58 | `diplomatic_hanzi_lines` | `礼音氏` | 2 (`loanword:7, hanzi_line:10`) | `18_BNE_R33396:p0058:hanzi_line:10` | `field_and_old_text_unique` |
| `W8-210` | `B02_ONB_101F7281` | 467 | `diplomatic_hanzi_lines` | `西士如` | 2 (`chapter_heading, hanzi_line:5`) | `B02_ONB_101F7281:p0467:hanzi_line:5` | `field_and_old_text_unique` |
| `W8-217` | `B02_ONB_101F7281` | 488 | `diplomatic_hanzi_lines` | `西士死` | 2 (`chapter_heading, hanzi_line:6`) | `B02_ONB_101F7281:p0488:hanzi_line:6` | `field_and_old_text_unique` |
| `W8-219` | `18_BNE_R33396` | 16 | `diplomatic_hanzi_lines` | `嗃呣𠵸` | 2 (`loanword:2, hanzi_line:3`) | `18_BNE_R33396:p0016:hanzi_line:3` | `field_and_old_text_unique` |
| `W8-252` | `B06_AUST_Tomo216` | 8 | `romanization_entries[16]` | `Fòng` | 8 (`rom_entry:17, rom_entry:18, rom_entry:19, rom_entry:20, rom_entry:21, rom_entry:22, rom_entry:23, rom_entry:25`) | `B06_AUST_Tomo216:p0008:rom_entry:17` | `field_and_old_text_unique` |
| `W8-258` | `02_UB_Ms1027` | 40 | `hokkien_examples[7].hokkien_rom` | `di sy` | 2 (`example:8, diplomatic_text`) | `02_UB_Ms1027:p0040:example:8` | `field_and_old_text_unique` |
| `W8-260` | `02_UB_Ms1027` | 79 | `hokkien_examples[11].hokkien_rom` | `vì` | 2 (`example:12, diplomatic_text`) | `02_UB_Ms1027:p0079:example:12` | `field_and_old_text_unique` |

## Unbound Patches Refused Automatic Attachment (`24` Patches)

These patches do not match a single record's verbatim `old_text` (page-level column-count audits, blank folio confirmation, cross-column/multi-line spans, or scanner artifacts). Under A02 hardening they are preserved in `wave8_overlay_patches.jsonl` with `binding_status: "AMBIGUOUS_UNBOUND"` and refused automatic attachment.

| Patch ID | Source | Page | Status | Reason Code | Old Text |
| --- | --- | ---: | --- | --- | --- |
| `W8-030` | `18_BNE_R33396` | 16 | `VERIFIED_VARIANT` | `no_single_record_old_text_match` | `民希版` |
| `W8-044` | `21_ONB_Sin282A_131DA152` | 401 | `VERIFIED_VARIANT` | `no_single_record_old_text_match` | `西啞氏` |
| `W8-049` | `B02_ONB_101F7281` | 524 | `CORRECTED` | `no_single_record_old_text_match` | `西士部兀实道曰。我等何嘗見飢寒渴者。咱本頭西士 / 部兀实道答曰。` |
| `W8-051` | `18_BNE_R33396` | 21 | `VERIFIED_VARIANT` | `page_level_column_count_audit` | `8 cols (expected 10)` |
| `W8-052` | `18_BNE_R33396` | 64 | `VERIFIED_VARIANT` | `page_level_column_count_audit` | `9 cols (expected 10)` |
| `W8-053` | `18_BNE_R33396` | 141 | `VERIFIED_VARIANT` | `page_level_column_count_audit` | `9 cols (expected 10)` |
| `W8-055` | `21_ONB_Sin282A_131DA152` | 145 | `VERIFIED_VARIANT` | `page_level_column_count_audit` | `8 cols (expected 9)` |
| `W8-058` | `B02_ONB_101F7281` | 632 | `VERIFIED_VARIANT` | `page_level_column_count_audit` | `8 cols (expected 9)` |
| `W8-059` | `B02_ONB_101F7281` | 658 | `VERIFIED_VARIANT` | `page_level_column_count_audit` | `8 cols (expected 9)` |
| `W8-060` | `B02_ONB_101F7281` | 661 | `VERIFIED_VARIANT` | `page_level_column_count_audit` | `10 cols (expected 9)` |
| `W8-097` | `17_BNE_MSS6040` | 17 | `VERIFIED_ILLEGIBLE` | `no_single_record_old_text_match` | `[margen] Este Conch□ / es el gran □ / losopho y □ / gran mae` |
| `W8-104` | `17_BNE_MSS6040` | 235 | `VERIFIED_ILLEGIBLE` | `no_single_record_old_text_match` | `[margin] estos proximos s□ / padre y madre h□ / mayor y meno` |
| `W8-105` | `17_BNE_MSS6040` | 239 | `VERIFIED_ILLEGIBLE` | `no_single_record_old_text_match` | `[margin] mecanicos o los □ / que se adquieren □` |
| `W8-107` | `17_BNE_MSS6040` | 195 | `VERIFIED_VARIANT` | `blank_page_zero_records` | `` |
| `W8-139` | `19_BnF_Chinois9276` | 144 | `CORRECTED` | `no_single_record_old_text_match` | `` |
| `W8-140` | `19_BnF_Chinois9276` | 158 | `CORRECTED` | `no_single_record_old_text_match` | `` |
| `W8-197` | `21_ONB_Sin282A_131DA152` | 135 | `VERIFIED_VARIANT` | `no_single_record_old_text_match` | `山碓媽厘唖` |
| `W8-199` | `B02_ONB_101F7281` | 618 | `VERIFIED_VARIANT` | `no_single_record_old_text_match` | `一氏卑尼厨` |
| `W8-200` | `21_ONB_Sin282A_131DA152` | 24 | `VERIFIED_VARIANT` | `no_single_record_old_text_match` | `西士上` |
| `W8-202` | `21_ONB_Sin282A_131DA152` | 477 | `VERIFIED_VARIANT` | `no_single_record_old_text_match` | `西士人` |
| `W8-204` | `B02_ONB_101F7281` | 399 | `VERIFIED_VARIANT` | `no_single_record_old_text_match` | `西僚氏` |
| `W8-206` | `B02_ONB_101F7281` | 445 | `VERIFIED_VARIANT` | `no_single_record_old_text_match` | `西士令` |
| `W8-212` | `B02_ONB_101F7281` | 468 | `VERIFIED_VARIANT` | `no_single_record_old_text_match` | `西士封` |
| `W8-218` | `B02_ONB_101F7281` | 534 | `VERIFIED_VARIANT` | `no_single_record_old_text_match` | `西士第` |
