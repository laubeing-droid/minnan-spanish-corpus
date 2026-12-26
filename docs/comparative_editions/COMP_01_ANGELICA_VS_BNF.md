# COMP_01: Parallel Comparative Edition — Rome `20_Angelica_Ms60` × Paris `19_BnF_Chinois9276`

**Edition Architecture:** Non-destructive diplomatic base + Wave 8 high-resolution visual overlay (`docs/qa_cross_audit/wave8_overlay_patches.jsonl`). Raw diplomatic strings are preserved verbatim alongside overlay-curated readings in `COMP_01_ANGELICA_VS_BNF.json`.

## 1. Corpus & Alignment Summary

| Metric | Count | Notes |
| --- | ---: | --- |
| Rome `20_Angelica_Ms60` entries | 1077 | 169 pages; contains Hanzi anchors |
| Paris `19_BnF_Chinois9276` entries | 1039 | 178 pages; Hanzi-free sister copy |
| **Total aligned collation rows** | **1080** | 100% coverage of both witnesses |
| Matched parallel pairs (total) | 1036 | 99.71% of BnF entries aligned to Rome |
| BnF entries newly anchored with Rome Hanzi | 1036 | Non-empty Hanzi anchor mapped from Angelica |
| `MATCHED_HIGH_AGREEMENT` | 1015 | |
| `MATCHED_ROM_DIVERGENCE` | 13 | |
| `MATCHED_GLOSS_DIVERGENCE` | 7 | |
| `MATCHED_BOTH_DIVERGENCE` | 1 | |
| `MATCHED_REORDERED` | 0 | |
| `ANGELICA_ONLY` | 41 | |
| `BNF_ONLY` | 3 | |
| Wave 8 overlay patches integrated | 12 | 7 `CORRECTED`, 4 `VERIFIED_VARIANT`, 1 `VERIFIED_ILLEGIBLE` |

## 2. Wave 8 Visual Overlay Layer (12 Patches)

| Patch ID | Witness | Page / Folio / Row | Field | Status | Raw Diplomatic | Curated Overlay | Paleographic Basis |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `W8-001` | `19_BnF_Chinois9276` | p.148 (p. 69 r9) | `romanization_raw` | `CORRECTED` | `Svan` | `lvan` | High-res crop of BnF p.148 r9 ('En vano.') clearly begins with cursive lowercase 'l' (not capital 'S'; compare 'Si' upper-right), reading 'lvan' (BnF scribe copying Angelica p.138 'loam' with open-top 'v'/'o'). |
| `W8-002` | `19_BnF_Chinois9276` | p.158 (p. 74 r6) | `spanish_gloss` | `CORRECTED` | `sĭncor.` | `boca.` | High-res crop of BnF p.158 shows 'boca.' directly above 'huy.' (col 3, matching Angelica p.147 '口 chuy boca'), whereas 'sĭncor.' is the romanization of adjacent col 4 'mano.' (Angelica '病'). OCR swapped col 4 romanization into col 3 gloss. |
| `W8-003` | `20_Angelica_Ms60` | p.112 (p. 111 r1) | `romanization_raw` | `CORRECTED` | `Sou` | `Pom` | High-res crop of Angelica p.112 r1 ('咳 Mascar.') clearly shows calligraphic capital 'P' (matching 'Perdido' on left) + 'o' + 'm' = 'Pom', identical to BnF p.122 'Pom'. |
| `W8-004` | `20_Angelica_Ms60` | p.148 (p. 147 r1) | `romanization_raw` | `VERIFIED_VARIANT` | `tamo bong eng` | `tamo bong eng` | High-res crop confirms Angelica p.148 r1 ('聼風泳') reads 'tamo bong eng' (paleographic variant of BnF p.160 r1 'tano hong eng'); the Loop 1 divergence against BnF r2 'quie eng su' is a row-alignment offset (r1 vs r2). |
| `W8-005` | `20_Angelica_Ms60` | p.150 (p. 149 r9) | `romanization_raw` | `VERIFIED_VARIANT` | `cu am` | `cu am` | High-res crop confirms Angelica p.150 r9 ('拘項') faithfully reads 'cu am' (with cancelled 'sau' above 'am'); Loop 1 falsely aligned it cross-page with BnF p.144 r8 ('Cí sí mi lang') due to empty glosses. |
| `W8-006` | `20_Angelica_Ms60` | p.150 (p. 149 r5) | `romanization_raw` | `VERIFIED_VARIANT` | `ca` | `ca` | High-res crop confirms Angelica p.150 r5 ('絞') reads 'ca' and BnF p.162 r7 ('çha qha cu') reads 'çha qha cu'; the floating gloss 'tormᵗᵒ' sits between '脚 qha' and '絞 ca' in Angelica, causing Loop 1 to align Angelica r5 with BnF r7. |
| `W8-007` | `20_Angelica_Ms60` | p.42 (p. 41 r4) | `romanization_raw` | `CORRECTED` | `Pee` | `Pœ` | High-res crop of Angelica p.42 ('父 Padre.') clearly reads 'Pœ' (o+e ligature, matching BnF p.52 'Pœ.'); OCR confused it with adjacent '伯 Pee' ('fr. mayor prĩs.') to its left. |
| `W8-008` | `20_Angelica_Ms60` | p.78 (p. 77 r9) | `romanization_raw` | `VERIFIED_ILLEGIBLE` | `Bo [墨迹不明]` | `Bo [墨迹不明]` | 3x high-res zoom of Angelica p.78 r9 ('莫吉 No es menester.') confirms the syllable left of '吉' is heavily scribbled/cancelled over in dark ink (likely originally 'quig.' matching BnF p.88 'Bo quig.', but genuinely obliterated in Angelica ink). |
| `W8-009` | `20_Angelica_Ms60` | p.110 (p. 109 r10) | `romanization_raw` | `CORRECTED` | `Ha.` | `He.` | High-res crop of Angelica p.110 r10 ('哮 Asma.') clearly shows lowercase 'e' loop ('He.', matching BnF p.120 'He'), not 'Ha.'. |
| `W8-010` | `20_Angelica_Ms60` | p.147 (p. 146 r3) | `romanization_raw` | `CORRECTED` | `hu` | `xu` | High-res crop of Angelica p.147 r3 ('魚 pescado') clearly shows crossed 'x' + 'u' = 'xu' (matching 'x' in 'xua' under '火' on the same page and BnF p.158 'xu'), not 'hu'. |
| `W8-092` | `20_Angelica_Ms60` | p.152 (p. 151 r4) | `entries[3].spanish_gloss` | `VERIFIED_VARIANT` | `tp̃õ` | `tp̃õ` | High-res crop of 莫挨延 ('no gastes tp̃õ') confirms authentic 17c Spanish paleographic abbreviation 'tp̃õ' (for 'tiempo') written clearly beside 延. |
| `W8-093` | `19_BnF_Chinois9276` | p.170 (p. 80 r3) | `entries[2].spanish_gloss` | `CORRECTED` | `*vgti` | `*vsti` | High-res crop of bottom center column ('ven der / *vsti / do' with scribe footnote '* f. l. vestido.') shows clear long-s + 't' ligature ('*vsti'), misread as '*vgti'. |

## 3. Systematic Orthographic & Paleographic Comparison (Matched Pairs)

| Feature | Count | Share of Matched Pairs |
| --- | ---: | ---: |
| Exact character-for-character identical romanization | 499 | 48.2% |
| Identical after normalizing case/diacritics/punctuation | 401 | 38.7% |
| Trailing period in both Rome & Paris | 584 | 56.4% |
| Trailing period in Paris BnF only | 167 | 16.1% |
| Trailing period in Rome Angelica only | 71 | 6.9% |
| Non-ASCII diacritics/ligatures in Rome romanization | 464 | 44.8% |
| Non-ASCII diacritics/ligatures in Paris romanization | 472 | 45.6% |
| Cedilla (`ç`/`Ç`) present in either witness | 33 | 3.2% |

## 4. Romanization, Gloss & Reordering Divergences (Post-Overlay: 21 Pairs)

| ID | Type | Hanzi (Rome) | Rome Ref | Rome Rom | Paris Rom | Rome Gloss | Paris Gloss | BnF Ref | Sim (R/G) | W8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `C01-0008` | `ROM_DIVERGENCE` | 鉎 | p.3 r8 | `Sĕa` | `Sĕe` | Azero | Azero. | p.10 r8 | 0.67/1.00 |  |
| `C01-0475` | `GLOSS_DIVERGENCE` | 億 | p.54 r3 | `Ec.` | `Ec.` | 100000 / 100 Veses 100[墨迹不明] | 100000. | p.64 r3 | 1.00/0.46 |  |
| `C01-0497` | `ROM_DIVERGENCE` | 熟 | p.56 r5 | `Sec.` | `See` | Cozido. | Cozido. | p.66 r5 | 0.67/1.00 |  |
| `C01-0669` | `ROM_DIVERGENCE` | 莫吉 | p.78 r9 | `Bo [墨迹不明]` | `Bo quig.` | No es menester. | No es menester. | p.88 r9 | 0.44/1.00 | W8-008 |
| `C01-0807` | `ROM_DIVERGENCE` | 攪擾 | p.110 r7 | `Cuíau Tíau` | `Quian Zíau.` | estoruar. | ostornar. | p.120 r7 | 0.70/0.75 |  |
| `C01-0830` | `ROM_DIVERGENCE` | 逃避 | p.114 r7 | `To cíam.` | `To phía` | Esconderse | Esconder. se | p.124 r8 | 0.71/0.95 |  |
| `C01-0871` | `ROM_DIVERGENCE` | 幾過 | p.122 r5 | `Cuí cue` | `Cuí ene.` | Cuantas vezes. | Cuantas vezes. | p.132 r5 | 0.71/1.00 |  |
| `C01-0895` | `ROM_DIVERGENCE` | 留宿 | p.126 r11 | `Lau hia` | `Lau sua` | Ospedar. | ospedar. | p.136 r11 | 0.71/1.00 |  |
| `C01-0944` | `GLOSS_DIVERGENCE` | 是乜人 | p.134 r10 | `Ci mí lang` | `Cí sí mi lang` | Sí |  | p.144 r8 | 0.87/0.00 |  |
| `C01-0958` | `ROM_DIVERGENCE` | 乱 | p.138 r9 | `loam` | `lvan` | En vano. | En vano. | p.148 r9 | 0.50/1.00 | W8-001 |
| `C01-1005` | `ROM_DIVERGENCE` | 病 | p.147 r2 | `sin cov.` | `` | mano | mano. | p.158 r1 | 0.00/1.00 |  |
| `C01-1009` | `ROM_DIVERGENCE` | 言 | p.147 r6 | `yan` | `Uosoí / yan` | prabra | prabra | p.158 r4 | 0.50/1.00 |  |
| `C01-1014` | `BOTH_DIVERGENCE` | 雨 | p.147 r11 | `hoo,` | `koco` | llovẽ |  | p.158 r9 | 0.57/0.00 |  |
| `C01-1023` | `ROM_DIVERGENCE` | 火 | p.147 r19 | `hue` | `xue/` |  |  | p.158 r12 | 0.67/— |  |
| `C01-1030` | `GLOSS_DIVERGENCE` | 做案 | p.148 r6 | `çho an` | `çho an` | [墨迹不明] | pueglo. | p.160 r6 | 1.00/0.00 |  |
| `C01-1032` | `GLOSS_DIVERGENCE` | 作狀 | p.150 r1 | `çho çhunc` | `çho çhunc` | petᵒⁿ | ono pet. | p.162 r1 | 1.00/0.60 |  |
| `C01-1033` | `GLOSS_DIVERGENCE` | 告狀 | p.150 r2 | `co çhun` | `co çhun` | presento peticion / pido pleito | presente* prono pudo pluto | p.162 r2 | 1.00/0.63 |  |
| `C01-1039` | `GLOSS_DIVERGENCE` | 柴脚拘 | p.150 r8 | `çha qha cu` | `çha qha cu` |  | torm.to | p.162 r7 | 1.00/0.00 |  |
| `C01-1040` | `ROM_DIVERGENCE` | 拘項 | p.150 r9 | `cu am` | `Cu thau am` |  |  | p.162 r8 | 0.67/— | W8-005 |
| `C01-1044` | `GLOSS_DIVERGENCE` | 莫挨延 | p.152 r4 | `bo ei ien` | `bo ci ien` | no gastes tp̃õ | no gasto 1 ps. | p.164 r4 | 0.89/0.62 | W8-092 |
| `C01-1052` | `ROM_DIVERGENCE` | 待伊来 | p.154 r6 | `tai i lai` | `tai` | espera | upera | p.166 r6 | 0.50/0.73 |  |

## 5. Unique Entries (Rome-Only: 41 | Paris-Only: 3)

### 5.1 Rome `20_Angelica_Ms60` Unique Entries (41)

| ID | Section | Page / Folio / Row | Hanzi | Romanization | Spanish Gloss | W8 |
| --- | --- | --- | --- | --- | --- | --- |
| `C01-0351` | `ZAZI_LEXICON_PRIMARY` | p.41 (p. 40 r5) | 鳥之 | `` |  |  |
| `C01-0857` | `CONVERSATIONAL_PHRASES_PRIMARY` | p.118 (p. 117 r12) | 鑄銅 | `` |  |  |
| `C01-0862` | `CONVERSATIONAL_PHRASES_PRIMARY` | p.120 (p. 119 r4) | 掘窟 | `` |  |  |
| `C01-0935` | `CONVERSATIONAL_PHRASES_PRIMARY` | p.134 (p. 133 r1) | 辣 | `` |  |  |
| `C01-0939` | `CONVERSATIONAL_PHRASES_PRIMARY` | p.134 (p. 133 r5) | 渇 | `` |  |  |
| `C01-0979` | `ZAZI_LEXICON_PRIMARY` | p.143 (p. 142 r6) | 車 | `` |  |  |
| `C01-0980` | `ZAZI_LEXICON_PRIMARY` | p.143 (p. 142 r7) | 耳 | `` |  |  |
| `C01-0981` | `ZAZI_LEXICON_PRIMARY` | p.143 (p. 142 r8) | 頭 | `` |  |  |
| `C01-0982` | `ZAZI_LEXICON_PRIMARY` | p.143 (p. 142 r9) | 玉 | `` |  |  |
| `C01-0983` | `ZAZI_LEXICON_PRIMARY` | p.143 (p. 142 r10) | 陳 | `` |  |  |
| `C01-0984` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r1) | 目 | `` |  |  |
| `C01-0985` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r2) | 見 | `` |  |  |
| `C01-0986` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r3) | 戈 | `` |  |  |
| `C01-0987` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r4) | 酒 | `` |  |  |
| `C01-0988` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r5) | 馬 | `` |  |  |
| `C01-0989` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r6) | 禾 | `` |  |  |
| `C01-0990` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r7) | 刀 | `` |  |  |
| `C01-0991` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r8) | 米 | `` |  |  |
| `C01-0992` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r9) | 食 | `` |  |  |
| `C01-0993` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r10) | 女 | `` |  |  |
| `C01-0994` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r11) | 尾 | `` |  |  |
| `C01-0995` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r12) | 四 | `` |  |  |
| `C01-0996` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r13) | 石 | `` |  |  |
| `C01-0997` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r14) | 革 | `` |  |  |
| `C01-0998` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r15) | 竹 | `` |  |  |
| `C01-0999` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r16) | 鳥 | `` |  |  |
| `C01-1000` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r17) | 山 | `` |  |  |
| `C01-1001` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r18) | 宮 | `` |  |  |
| `C01-1002` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r19) | 門 | `` |  |  |
| `C01-1003` | `ZAZI_LEXICON_PRIMARY` | p.145 (p. 144 r20) | 草 | `` |  |  |
| `C01-1004` | `ZAZI_LEXICON_PRIMARY` | p.147 (p. 146 r1) | 足 | `` |  |  |
| `C01-1007` | `ZAZI_LEXICON_PRIMARY` | p.147 (p. 146 r4) | 虫 | `` |  |  |
| `C01-1011` | `ZAZI_LEXICON_PRIMARY` | p.147 (p. 146 r8) | 走 | `` |  |  |
| `C01-1016` | `ZAZI_LEXICON_PRIMARY` | p.147 (p. 146 r12) | 月 | `` |  |  |
| `C01-1017` | `ZAZI_LEXICON_PRIMARY` | p.147 (p. 146 r13) | 手 | `` |  |  |
| `C01-1018` | `ZAZI_LEXICON_PRIMARY` | p.147 (p. 146 r14) | 衣 | `` |  |  |
| `C01-1019` | `ZAZI_LEXICON_PRIMARY` | p.147 (p. 146 r15) | 絲 | `` |  |  |
| `C01-1020` | `ZAZI_LEXICON_PRIMARY` | p.147 (p. 146 r16) | 金 | `` |  |  |
| `C01-1024` | `ZAZI_LEXICON_PRIMARY` | p.147 (p. 146 r20) | 土 | `` |  |  |
| `C01-1036` | `CONVERSATIONAL_PHRASES_PRIMARY` | p.150 (p. 149 r5) | 絞 | `ca` | tormᵗᵒ | W8-006 |
| `C01-1073` | `CONVERSATIONAL_PHRASES_PRIMARY` | p.162 (p. 161 r5) | 去看乙了亦未 | `qhu qhoa líao a bue` |  |  |

### 5.2 Paris `19_BnF_Chinois9276` Unique Entries (3)

| ID | Section | Page / Folio / Row | Romanization | Spanish Gloss | W8 |
| --- | --- | --- | --- | --- | --- |
| `C01-0858` | `ZAZI_LEXICON_PRIMARY` | p.124 (p. 57 r5) | `Chue*` | Buscar. |  |
| `C01-1015` | `ZAZI_LEXICON_PRIMARY` | p.158 (p. 74 r5) | `` | boca. |  |
| `C01-1080` | `CONVERSATIONAL_PHRASES_PRIMARY` | p.176 (p. 83 r7) | `Diao ya bue.` |  |  |

## 6. Complete Parallel Collation (1080 Aligned Rows)

| ID | Sec | Rome Ref | Hanzi Anchor | Rome Rom | Paris Rom | Rome Gloss | Paris Gloss | BnF Ref | Status | W8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `C01-0001` | ZAZI | p.3 r1 | 金 | `Quim.` | `Quím.` | Oro. | Oro | p.10 r1 | `HIGH_AGREEMENT` |  |
| `C01-0002` | ZAZI | p.3 r2 | 銀 | `gín` | `gin.` | Plata | Plata | p.10 r2 | `HIGH_AGREEMENT` |  |
| `C01-0003` | ZAZI | p.3 r3 | 銭 | `Çhi.` | `Chi.` | Toston. Dinero. | Toston / Dinero | p.10 r3 | `HIGH_AGREEMENT` |  |
| `C01-0004` | ZAZI | p.3 r4 | 銅 | `Tang` | `Tang.` | Cobre. | Cobre. | p.10 r4 | `HIGH_AGREEMENT` |  |
| `C01-0005` | ZAZI | p.3 r5 | 錫 | `Sià` | `Sià.` | Estaño | Estaño | p.10 r5 | `HIGH_AGREEMENT` |  |
| `C01-0006` | ZAZI | p.3 r6 | 鉛 | `Ièn.` | `Ièn.` | Plomo. | Plomo | p.10 r6 | `HIGH_AGREEMENT` |  |
| `C01-0007` | ZAZI | p.3 r7 | 鉄 | `Thí` | `T.hi` | Hierro | Hierro | p.10 r7 | `HIGH_AGREEMENT` |  |
| `C01-0008` | ZAZI | p.3 r8 | 鉎 | `Sĕa` | `Sĕe` | Azero | Azero. | p.10 r8 | `ROM_DIVERGENCE` |  |
| `C01-0009` | ZAZI | p.3 r9 | 鑿 | `Chac.` | `Chac.` | Escoplo | Escoplo. | p.10 r9 | `HIGH_AGREEMENT` |  |
| `C01-0010` | ZAZI | p.3 r10 | 鑽 | `Chŭi` | `Chŭi` | Barrena / Punçon / Alesna / Taladro | Barrena / Punçon / Alesna / Taladro | p.10 r10 | `HIGH_AGREEMENT` |  |
| `C01-0011` | ZAZI | p.3 r11 | 鎖 | `So.` | `So.` | Canado. | Canado | p.10 r11 | `HIGH_AGREEMENT` |  |
| `C01-0012` | ZAZI | p.3 r12 | 鍼 | `Chiam` | `Chìam` | Aguja | Aguya | p.10 r12 | `HIGH_AGREEMENT` |  |
| `C01-0013` | ZAZI | p.3 r13 | 釘 | `Teng` | `Teng` | Clavo. | Clavo. | p.10 r13 | `HIGH_AGREEMENT` |  |
| `C01-0014` | ZAZI | p.3 r14 | 剱 | `Quiam.` | `Quiam.` | Espada | Espada | p.10 r14 | `HIGH_AGREEMENT` |  |
| `C01-0015` | ZAZI | p.3 r15 | 釜 | `Tía` | `Tĩa` | Carahai grande. | Carahai grande. | p.10 r15 | `HIGH_AGREEMENT` |  |
| `C01-0016` | ZAZI | p.3 r16 | 銚 | `Tíao.` | `Tíao.` | Carahai | Carahai | p.10 r16 | `HIGH_AGREEMENT` |  |
| `C01-0017` | ZAZI | p.3 r17 | 鑷 | `Qhi. / Ní` | `Qhi. / Ñi` | Tenazas. | Tenazas | p.10 r17 | `HIGH_AGREEMENT` |  |
| `C01-0018` | ZAZI | p.3 r18 | 鉆 | `Tiam.` | `Tiam.` | Yunque. Tajador | yungue. / Tajador. | p.10 r18 | `HIGH_AGREEMENT` |  |
| `C01-0019` | ZAZI | p.3 r19 | 錐 | `Çhui` | `Chui` | Cuento. | Cuento | p.10 r19 | `HIGH_AGREEMENT` |  |
| `C01-0020` | ZAZI | p.3 r20 | 槍 | `Chiò` | `Chîo` | Lança | Lança | p.10 r20 | `HIGH_AGREEMENT` |  |
| `C01-0021` | ZAZI | p.5 r1 | 木 | `Çhariao` | `Chariao` | Madera. | Madera. | p.12 r1 | `HIGH_AGREEMENT` |  |
| `C01-0022` | ZAZI | p.5 r2 | 樑 | `Nîo.` | `Nîo.` | Tirante. Llave. | Tirante / Llave. | p.12 r2 | `HIGH_AGREEMENT` |  |
| `C01-0023` | ZAZI | p.5 r3 | 柱 | `Thiao.` | `Thiao` | Arigue Postel | Arigue / Postel | p.12 r3 | `HIGH_AGREEMENT` |  |
| `C01-0024` | ZAZI | p.5 r4 | 桷 | `Cac` | `Cac` | Quilo. | Quílo | p.12 r4 | `HIGH_AGREEMENT` |  |
| `C01-0025` | ZAZI | p.5 r5 | 樹 | `Chiu` | `Chiu` | Arbol | Arbol | p.12 r5 | `HIGH_AGREEMENT` |  |
| `C01-0026` | ZAZI | p.5 r6 | 桅 | `Çhio.` | `Chío` | Mastel. | Mastel | p.12 r6 | `HIGH_AGREEMENT` |  |
| `C01-0027` | ZAZI | p.5 r7 | 櫓 | `Lou` | `Lou` | Remo en popa Timon | Remo en / popa / Timon. | p.12 r7 | `HIGH_AGREEMENT` |  |
| `C01-0028` | ZAZI | p.5 r8 | 撑 | `Chio.` | `Chio` | Remo. | Remo. | p.12 r8 | `HIGH_AGREEMENT` |  |
| `C01-0029` | ZAZI | p.5 r9 | 枋 | `Pang.` | `Pang` | Tabla | Tabla | p.12 r9 | `HIGH_AGREEMENT` |  |
| `C01-0030` | ZAZI | p.5 r10 | 柑 | `Cam.` | `Cam.` | Naranja. | Naranja. | p.12 r10 | `HIGH_AGREEMENT` |  |
| `C01-0031` | ZAZI | p.5 r11 | 柚 | `Iu.` | `Iu.` | Naranjo gr.e | Naranjo gr.ᵒ | p.12 r11 | `HIGH_AGREEMENT` |  |
| `C01-0032` | ZAZI | p.5 r12 | 桃 | `Tho.` | `Tho` | Cierta fruta. | Cierta fruta | p.12 r12 | `HIGH_AGREEMENT` |  |
| `C01-0033` | ZAZI | p.5 r13 | 梨 | `Lai.` | `Lai.` | Pera. | Pera. | p.12 r13 | `HIGH_AGREEMENT` |  |
| `C01-0034` | ZAZI | p.5 r14 | 李 | `Lai.` | `Laí.` | Otra fruta. | Otra fruta. | p.12 r14 | `HIGH_AGREEMENT` |  |
| `C01-0035` | ZAZI | p.5 r15 | 樜 | `Chià` | `Chià` | Caña duce. | Caña duce. | p.12 r15 | `HIGH_AGREEMENT` |  |
| `C01-0036` | ZAZI | p.5 r16 | 柴 | `Çha` | `Cha` | Leña | Lena. | p.12 r16 | `HIGH_AGREEMENT` |  |
| `C01-0037` | ZAZI | p.5 r17 | 柿 | `Qhi.` | `Qhí` | Higo. | Higo. | p.12 r17 | `HIGH_AGREEMENT` |  |
| `C01-0038` | ZAZI | p.5 r18 | 椗 | `Tiã` | `Tiã` | Ancla. | Ancla. | p.12 r18 | `HIGH_AGREEMENT` |  |
| `C01-0039` | ZAZI | p.5 r19 | 架 | `Queè` | `Queè` | Cierta mesa. | Cierta mesa. | p.12 r19 | `HIGH_AGREEMENT` |  |
| `C01-0040` | ZAZI | p.5 r20 | 橋 | `Quió` | `Quió` | Puente. | Puente. | p.12 r20 | `HIGH_AGREEMENT` |  |
| `C01-0041` | ZAZI | p.7 r1 | 水 | `Chuí` | `Chuí` | Agua. | Agua. | p.14 r1 | `HIGH_AGREEMENT` |  |
| `C01-0042` | ZAZI | p.7 r2 | 海 | `Hai.` | `Hai` | Mar. | Mar. | p.14 r2 | `HIGH_AGREEMENT` |  |
| `C01-0043` | ZAZI | p.7 r3 | 河 | `Ho.` | `Ho` | Estanque | Estanque | p.14 r3 | `HIGH_AGREEMENT` |  |
| `C01-0044` | ZAZI | p.7 r4 | 港 | `Cang.` | `Cang.` | Rio | Río | p.14 r4 | `HIGH_AGREEMENT` |  |
| `C01-0045` | ZAZI | p.7 r5 | 沙 | `Suá` | `Sua` | Arena. | Arena. | p.14 r5 | `HIGH_AGREEMENT` |  |
| `C01-0046` | ZAZI | p.7 r6 | 湯 | `T.hŭ` | `T.hũ` | Caldo. | Caldo. | p.14 r6 | `HIGH_AGREEMENT` |  |
| `C01-0047` | ZAZI | p.7 r7 | 澗 | `Can.` | `Can.` | Casas sobre agua. Parian. | Casas sobre / agua. / Parian. | p.14 r7 | `HIGH_AGREEMENT` |  |
| `C01-0048` | ZAZI | p.7 r8 | 浪 | `Long. / Eng.` | `Long. / Eng.` | Tormenta | Tormenta | p.14 r8 | `HIGH_AGREEMENT` |  |
| `C01-0049` | ZAZI | p.7 r9 | 淘 | `Toá` | `Toá` | Lavar oro & | Lauar oro & | p.14 r9 | `HIGH_AGREEMENT` |  |
| `C01-0050` | ZAZI | p.7 r10 | 流 | `Lao.` | `Lao.` | Correr | Correr. | p.14 r10 | `HIGH_AGREEMENT` |  |
| `C01-0051` | ZAZI | p.7 r11 | 浮 | `P.hu.` | `P.hu.` | Sobreaguado | Sobre aguado | p.14 r11 | `HIGH_AGREEMENT` |  |
| `C01-0052` | ZAZI | p.7 r12 | 沉 | `Tíam.` | `Tíam.` | Hundido. | Hundido | p.14 r12 | `HIGH_AGREEMENT` |  |
| `C01-0053` | ZAZI | p.7 r13 | 深 | `Chim.` | `Chim` | Fondo. | Fondo. | p.14 r13 | `HIGH_AGREEMENT` |  |
| `C01-0054` | ZAZI | p.7 r14 | 浅 | `Qhin` | `Qhin` | Baxos | Baxos | p.14 r14 | `HIGH_AGREEMENT` |  |
| `C01-0055` | ZAZI | p.7 r15 | 漏 | `Lau.` | `Lau.` | Trasvinar gotera Salirse | Trasvinar / gotera / Salirse | p.14 r15 | `HIGH_AGREEMENT` |  |
| `C01-0056` | ZAZI | p.7 r16 | 濕 | `Síp.` | `Sip.` | Mojado. | Mojado. | p.14 r16 | `HIGH_AGREEMENT` |  |
| `C01-0057` | ZAZI | p.7 r17 | 注 | `Chu.` | `Chu.` | Colar. | Colar. | p.14 r17 | `HIGH_AGREEMENT` |  |
| `C01-0058` | ZAZI | p.7 r18 | 潜 | `Tiam.` | `Tiam.` | Hundido | Hundido | p.14 r18 | `HIGH_AGREEMENT` |  |
| `C01-0059` | ZAZI | p.7 r19 | 涙 | `Dui.` | `Dui.` | Chorro | Chorro | p.14 r19 | `HIGH_AGREEMENT` |  |
| `C01-0060` | ZAZI | p.7 r20 | 滴 | `Tí` | `Ti` | Gota. | Gota. | p.14 r20 | `HIGH_AGREEMENT` |  |
| `C01-0061` | ZAZI | p.9 r1 | 火 | `Hue` | `Hue` | Fuego. | Fuego. | p.16 r1 | `HIGH_AGREEMENT` |  |
| `C01-0062` | ZAZI | p.9 r2 | 煙 | `Ien.` | `Ien` | Hollin. | Hollin. | p.16 r2 | `HIGH_AGREEMENT` |  |
| `C01-0063` | ZAZI | p.9 r3 | 燃 | `To.` | `To` | Encender. | Encender. | p.16 r3 | `HIGH_AGREEMENT` |  |
| `C01-0064` | ZAZI | p.9 r4 | 熄 | `Sit` | `Sit` | Apagar. | Apagar. | p.16 r4 | `HIGH_AGREEMENT` |  |
| `C01-0065` | ZAZI | p.9 r5 | 炊 | `Pun.` | `Pun.` | Soplar. | Soplar. | p.16 r5 | `HIGH_AGREEMENT` |  |
| `C01-0066` | ZAZI | p.9 r6 | 煮 | `Chu.` | `Chu.` | Cozer | Cozer | p.16 r6 | `HIGH_AGREEMENT` |  |
| `C01-0067` | ZAZI | p.9 r7 | 焼 | `Sio.` | `Sio.` | Quemar. | Quemar. | p.16 r7 | `HIGH_AGREEMENT` |  |
| `C01-0068` | ZAZI | p.9 r8 | 煎 | `Chian.` | `Chian.` | Freir. | Freir. | p.16 r8 | `HIGH_AGREEMENT` |  |
| `C01-0069` | ZAZI | p.9 r9 | 炭 | `Thŏa.` | `Thŏa.` | Carbon. | Carbon. | p.16 r9 | `HIGH_AGREEMENT` |  |
| `C01-0070` | ZAZI | p.9 r10 | 灰 | `Hue` | `Hue` | Cal. | Cal. | p.16 r10 | `HIGH_AGREEMENT` |  |
| `C01-0071` | ZAZI | p.9 r11 | 炉 | `Lou.` | `Lou.` | Horno. | Horno. | p.16 r11 | `HIGH_AGREEMENT` |  |
| `C01-0072` | ZAZI | p.9 r12 | 灯 | `Teng` | `Teng` | Lampara. | Lampara. | p.16 r12 | `HIGH_AGREEMENT` |  |
| `C01-0073` | ZAZI | p.9 r13 | 燭 | `Cheg` | `Cheg` | Vela. | Vela | p.16 r13 | `HIGH_AGREEMENT` |  |
| `C01-0074` | ZAZI | p.9 r14 | 炮 | `Pu.` | `Pu.` | Assar. | Assar. | p.16 r14 | `HIGH_AGREEMENT` |  |
| `C01-0075` | ZAZI | p.9 r15 | 熱 | `Tziet.` | `Tziet` | Calor. | Calor. | p.16 r15 | `HIGH_AGREEMENT` |  |
| `C01-0076` | ZAZI | p.9 r16 | 災 | `Çhai` | `Chai` | Rayo | Rayo | p.16 r16 | `HIGH_AGREEMENT` |  |
| `C01-0077` | ZAZI | p.9 r17 | 燥 | `So.` | `So.` | Seco | Seco | p.16 r17 | `HIGH_AGREEMENT` |  |
| `C01-0078` | ZAZI | p.9 r18 | 焔 | `yam.` | `yam` | Lo q̃ da llamaradas apagandose. | lo q̃ da lla / maradas a- / pagandose. | p.16 r18 | `HIGH_AGREEMENT` |  |
| `C01-0079` | ZAZI | p.9 r19 | 焚 | `Hun.` | `Hun.` | Humo. | Humo. | p.16 r19 | `HIGH_AGREEMENT` |  |
| `C01-0080` | ZAZI | p.9 r20 | 煖 | `Siò` | `Siò` | Caliente | Caliente | p.16 r20 | `HIGH_AGREEMENT` |  |
| `C01-0081` | ZAZI | p.11 r1 | 土 | `Thou.` | `Thou.` | Lodo. | Lodo. | p.18 r1 | `HIGH_AGREEMENT` |  |
| `C01-0082` | ZAZI | p.11 r2 | 地 | `Teí.` | `Teí.` | Tierra. | Tierra. | p.18 r2 | `HIGH_AGREEMENT` |  |
| `C01-0083` | ZAZI | p.11 r3 | 坤 | `Qhun. / Teí.` | `Qhun / Teí` | Tierra | Tierra. | p.18 r3 | `HIGH_AGREEMENT` |  |
| `C01-0084` | ZAZI | p.11 r4 | 社 | `Síá` | `Síá` | Pueblo. | Pueblo. | p.18 r4 | `HIGH_AGREEMENT` |  |
| `C01-0085` | ZAZI | p.11 r5 | 塗 | `Lou.` | `Lou.` | Camino. | Camino. | p.18 r5 | `HIGH_AGREEMENT` |  |
| `C01-0086` | ZAZI | p.11 r6 | 墙 | `Chío.` | `Chío.` | Pared. | Pared. | p.18 r6 | `HIGH_AGREEMENT` |  |
| `C01-0087` | ZAZI | p.11 r7 | 場 | `Tíò.` | `Tĩò.` | Circo. Palizada | Circo / Palizada | p.18 r7 | `HIGH_AGREEMENT` |  |
| `C01-0088` | ZAZI | p.11 r8 | 壁 | `Pía` | `Pía` | Mamposteria | Mampos / teria | p.18 r8 | `HIGH_AGREEMENT` |  |
| `C01-0089` | ZAZI | p.11 r9 | 城 | `Sìà.` | `Sià.` | Fuerte. | Fuerte. | p.18 r9 | `HIGH_AGREEMENT` |  |
| `C01-0090` | ZAZI | p.11 r10 | 填 | `Tíên.` | `Tiẽn.` |  |  | p.18 r10 | `HIGH_AGREEMENT` |  |
| `C01-0091` | ZAZI | p.11 r11 | 堆 | `Tui.` | `Tuí` | Monton. | Monton. | p.18 r11 | `HIGH_AGREEMENT` |  |
| `C01-0092` | ZAZI | p.11 r12 | 塞 | `That.` | `That.` | Estancar | Estancar | p.18 r12 | `HIGH_AGREEMENT` |  |
| `C01-0093` | ZAZI | p.11 r13 | 堵 | `Tou.` | `Tou` | Pared. | Pared. | p.18 r13 | `HIGH_AGREEMENT` |  |
| `C01-0094` | ZAZI | p.11 r14 | 塵 | `Tin` | `Tin` | Telaraña | Tela / raña | p.18 r14 | `HIGH_AGREEMENT` |  |
| `C01-0095` | ZAZI | p.11 r15 | 埃 | `ai.` | `ai.` |  |  | p.18 r15 | `HIGH_AGREEMENT` |  |
| `C01-0096` | ZAZI | p.11 r16 | 壞 | `Hoâi` | `Hoâi.` | Caer. | Caer. | p.18 r16 | `HIGH_AGREEMENT` |  |
| `C01-0097` | ZAZI | p.11 r17 | 坑 | `Qhee.` | `Qhee.` | Salto de agua. | Salto de / agua | p.18 r17 | `HIGH_AGREEMENT` |  |
| `C01-0098` | ZAZI | p.11 r18 | 墩 | `Tun.` | `Tun.` | Monton. | Monton. | p.18 r18 | `HIGH_AGREEMENT` |  |
| `C01-0099` | ZAZI | p.11 r19 | 埋 | `Tai.` | `Tai.` | Enterrar. | Enterrar. | p.18 r19 | `HIGH_AGREEMENT` |  |
| `C01-0100` | ZAZI | p.11 r20 | 壓 | `Tee.` | `Tee` | Cogido de baxo. | Cogido de / baxo. | p.18 r20 | `HIGH_AGREEMENT` |  |
| `C01-0101` | ZAZI | p.12 r1 | 鼠 | `Níauchu.` | `Ñiauchu.` | Raton. | Raton. | p.20 r1 | `HIGH_AGREEMENT` |  |
| `C01-0102` | ZAZI | p.12 r2 | 牛 | `Gu.` | `Gu.` | Vaca. Carabao. | Vaca. / Carabao. | p.20 r2 | `HIGH_AGREEMENT` |  |
| `C01-0103` | ZAZI | p.12 r3 | 虎 | `Hou.` | `Hou.` | Tigre. | Tigre. | p.20 r3 | `HIGH_AGREEMENT` |  |
| `C01-0104` | ZAZI | p.12 r4 | 兔 | `Thou.` | `Thou.` | Conejo. | Conejo. | p.20 r4 | `HIGH_AGREEMENT` |  |
| `C01-0105` | ZAZI | p.12 r5 | 龍 | `Diong` | `Diong.` | Sierpe | Sierpe. | p.20 r5 | `HIGH_AGREEMENT` |  |
| `C01-0106` | ZAZI | p.12 r6 | 蛇 | `Çhoá` | `Çhoá.` | Culebra. | Culebra. | p.20 r6 | `HIGH_AGREEMENT` |  |
| `C01-0107` | ZAZI | p.12 r7 | 馬 | `Bee.` | `Bee.` | Cavallo. | Cavallo. | p.20 r7 | `HIGH_AGREEMENT` |  |
| `C01-0108` | ZAZI | p.12 r8 | 羊 | `Iô.` | `Iô.` | Cabra. | Cabra. | p.20 r8 | `HIGH_AGREEMENT` |  |
| `C01-0109` | ZAZI | p.12 r9 | 侯 | `Cau.` | `Cau.` | Mico. | Mico. | p.20 r9 | `HIGH_AGREEMENT` |  |
| `C01-0110` | ZAZI | p.12 r10 | 鷄 | `Quei` | `Quei` | Gallina. | Gallina. | p.20 r10 | `HIGH_AGREEMENT` |  |
| `C01-0111` | ZAZI | p.12 r11 | 狗 | `Cau` | `Cau.` | Perro. | Perro. | p.20 r11 | `HIGH_AGREEMENT` |  |
| `C01-0112` | ZAZI | p.12 r12 | 猪 | `Tu` | `Tu.` | Puerco. | Puerco. | p.20 r12 | `HIGH_AGREEMENT` |  |
| `C01-0113` | ZAZI | p.12 r13 | 獅 | `Sai.` | `Sai.` | Leon. | Leon. | p.20 r13 | `HIGH_AGREEMENT` |  |
| `C01-0114` | ZAZI | p.12 r14 | 象 | `Chíô.` | `Chĩò.` | Elefante. | Elefante. | p.20 r14 | `HIGH_AGREEMENT` |  |
| `C01-0115` | ZAZI | p.12 r15 | 鴨 | `A.` | `A.` | Pato. | Pato. | p.20 r15 | `HIGH_AGREEMENT` |  |
| `C01-0116` | ZAZI | p.12 r16 | 鴿 | `Cap.` | `Cap.` | Paloma | Paloma. | p.20 r16 | `HIGH_AGREEMENT` |  |
| `C01-0117` | ZAZI | p.12 r17 | 鵞 | `Go.` | `Go.` | Ganso. | Ganso. | p.20 r17 | `HIGH_AGREEMENT` |  |
| `C01-0118` | ZAZI | p.12 r18 | 鶯哥 | `Eng co.` | `Eng co.` | Papagayo. | Papagayo. | p.20 r18 | `HIGH_AGREEMENT` |  |
| `C01-0119` | ZAZI | p.12 r19 | 鸚鵡 | `Eng bu.` | `Eng bu.` | Papagayo blanco. | Papagayo blanco. | p.20 r19 | `HIGH_AGREEMENT` |  |
| `C01-0120` | ZAZI | p.14 r1 | 卵 | `Nuí.` | `Nuí.` | Guevo. | Guevo. | p.22 r1 | `HIGH_AGREEMENT` |  |
| `C01-0121` | ZAZI | p.14 r2 | 孔雀 | `Cong chíò.` | `Cong chío` | Pavon. | Pabon. | p.22 r2 | `HIGH_AGREEMENT` |  |
| `C01-0122` | ZAZI | p.14 r3 | 黄牛 | `uî gu` | `uí gu` | Vaca | Vaca. | p.22 r3 | `HIGH_AGREEMENT` |  |
| `C01-0123` | ZAZI | p.14 r4 | 水牛 | `Suí gu.` | `Suí gu.` | Carabao. | Carabao. | p.22 r4 | `HIGH_AGREEMENT` |  |
| `C01-0124` | ZAZI | p.14 r5 | 鹿 | `Loc` | `Loc` | Venado. | Venado. | p.22 r5 | `HIGH_AGREEMENT` |  |
| `C01-0125` | ZAZI | p.14 r6 | 麒麟 | `Qui rín.` | `Quí rîn.` | Unicornio. | Vnicornio. | p.22 r6 | `HIGH_AGREEMENT` |  |
| `C01-0126` | ZAZI | p.14 r7 | 鳥 | `Chiao.` | `Chiao` | Paxaro. | Paxaro. | p.22 r7 | `HIGH_AGREEMENT` |  |
| `C01-0127` | ZAZI | p.14 r8 | 禽 | `Quim.` | `Quim.` | Ave | Ave. | p.22 r8 | `HIGH_AGREEMENT` |  |
| `C01-0128` | ZAZI | p.14 r9 | 獸 | `Síu` | `Siu.` | Aĩal. | Aĩal. | p.22 r9 | `HIGH_AGREEMENT` |  |
| `C01-0129` | ZAZI | p.14 r10 | 馿 | `Du` | `Du.` | Asno. | Asno. | p.22 r10 | `HIGH_AGREEMENT` |  |
| `C01-0130` | ZAZI | p.14 r11 | 騾 | `Lo.` | `Lo.` | Mula Mulo. | Mula. / Mulo. | p.22 r11 | `HIGH_AGREEMENT` |  |
| `C01-0131` | ZAZI | p.14 r12 | 鷄公 | `Queí cac` | `Quei cac` | Gallo. | Gallo. | p.22 r12 | `HIGH_AGREEMENT` |  |
| `C01-0132` | ZAZI | p.14 r13 | 鷄母 | `Queí bo` | `Quei bo` | Gallina. | Gallina. | p.22 r13 | `HIGH_AGREEMENT` |  |
| `C01-0133` | ZAZI | p.14 r14 | 膳鷄 | `yam queí` | `yam quei` | Capon. | Capon. | p.22 r14 | `HIGH_AGREEMENT` |  |
| `C01-0134` | ZAZI | p.14 r15 | 猫 | `Ba` | `Ba` | Gato de algalia | Gato de algalia. | p.22 r15 | `HIGH_AGREEMENT` |  |
| `C01-0135` | ZAZI | p.14 r16 | 猿 | `Oan.` | `Oan.` | Un aĩal. | Vn aĩal. | p.22 r16 | `HIGH_AGREEMENT` |  |
| `C01-0136` | ZAZI | p.14 r17 | 羊牯 | `Iô cou` | `Iŏ cou.` | Cabron. | Cabron. | p.22 r17 | `HIGH_AGREEMENT` |  |
| `C01-0137` | ZAZI | p.14 r18 | 猪牯 | `Tu co` | `Tu co` | Verraco. | Verraco. | p.22 r18 | `HIGH_AGREEMENT` |  |
| `C01-0138` | ZAZI | p.16 r1 | 魚 | `Hu.` | `Hu.` | Pescado. | Pescado. | p.24 r1 | `HIGH_AGREEMENT` |  |
| `C01-0139` | ZAZI | p.16 r2 | 蝦 | `He.` | `He.` | Camaron. | Camaron. | p.24 r2 | `HIGH_AGREEMENT` |  |
| `C01-0140` | ZAZI | p.16 r3 | 蟳 | `Chim.` | `Chim.` | Cangrejo negro | Cangrejo negro. | p.24 r3 | `HIGH_AGREEMENT` |  |
| `C01-0141` | ZAZI | p.16 r4 | 蠘 | `Chi.` | `Chi.` | Cangrejo blanco. | Cangrejo blanco. | p.24 r4 | `HIGH_AGREEMENT` |  |
| `C01-0142` | ZAZI | p.16 r5 | 蟶 | `Than.` | `Than.` | Cierto marisco. | Cierto marisco. | p.24 r5 | `HIGH_AGREEMENT` |  |
| `C01-0143` | ZAZI | p.16 r6 | 蠔 | `O.` | `O.` | Ostion. | Ostion. | p.24 r6 | `HIGH_AGREEMENT` |  |
| `C01-0144` | ZAZI | p.16 r7 | 蚶 | `Ham.` | `Ham.` | Almeja. | Almeja. | p.24 r7 | `HIGH_AGREEMENT` |  |
| `C01-0145` | ZAZI | p.16 r8 | 江蟯 | `Ca chio.` | `Ca chio.` | Cierto marisco. | Cierto marisco. | p.24 r8 | `HIGH_AGREEMENT` |  |
| `C01-0146` | ZAZI | p.16 r9 | 蛤 | `Cap.` | `Cap` | Almeja | Almeja. | p.24 r9 | `HIGH_AGREEMENT` |  |
| `C01-0147` | ZAZI | p.16 r10 | 螺 | `De` | `De` | Caracol. | Caracol. | p.24 r10 | `HIGH_AGREEMENT` |  |
| `C01-0148` | ZAZI | p.16 r11 | [左貝右巴] | `Pa.` | `Pa.` | Caracol. | Caracol. | p.24 r11 | `HIGH_AGREEMENT` |  |
| `C01-0149` | ZAZI | p.16 r12 | 蠅 | `Hou sin.` | `Housin.` | Moxca | Moxca. | p.24 r12 | `HIGH_AGREEMENT` |  |
| `C01-0150` | ZAZI | p.16 r13 | 蚊 | `Bang.` | `Bang` | Mosquito. | Mosquito. | p.24 r13 | `HIGH_AGREEMENT` |  |
| `C01-0151` | ZAZI | p.16 r14 | 虱 | `Sat bo.` | `Satbo` | Piojo. | Piojo. | p.24 r14 | `HIGH_AGREEMENT` |  |
| `C01-0152` | ZAZI | p.16 r15 | 虫 | `Tang` | `Tang.` | Gusano. | Gusano. | p.24 r15 | `HIGH_AGREEMENT` |  |
| `C01-0153` | ZAZI | p.16 r16 | 螢 | `Hue quim chee` | `Hue quim chee` | Luciernega. | Luciernega. | p.24 r16 | `HIGH_AGREEMENT` |  |
| `C01-0154` | ZAZI | p.16 r17 | 蝉 | `yampou çhee.` | `yampou çhee` | Cigarra | Cigarra. | p.24 r17 | `HIGH_AGREEMENT` |  |
| `C01-0155` | ZAZI | p.16 r18 | 蜂 | `P.hang.` | `P.hang.` | Abeja. | Abeja. | p.24 r18 | `HIGH_AGREEMENT` |  |
| `C01-0156` | ZAZI | p.16 r19 | 鰛魚 | `Un hu` | `un hu` | Sardina. | Sardina. | p.24 r19 | `HIGH_AGREEMENT` |  |
| `C01-0157` | ZAZI | p.16 r20 | 魦魚 | `Sua hu.` | `Sua hu.` | Tollo. | Tollo. | p.24 r20 | `HIGH_AGREEMENT` |  |
| `C01-0158` | ZAZI | p.18 r1 | 魴魚 | `Hang hu.` | `Hang hu.` | Raya | Raya. | p.26 r1 | `HIGH_AGREEMENT` |  |
| `C01-0159` | ZAZI | p.18 r2 | 鱉 | `Pí.` | `Pi.` | Galapago. | Galapago. | p.26 r2 | `HIGH_AGREEMENT` |  |
| `C01-0160` | ZAZI | p.18 r3 | 亀 | `Cu.` | `Cu.` | Tortuga. | Tortuga. | p.26 r3 | `HIGH_AGREEMENT` |  |
| `C01-0161` | ZAZI | p.18 r4 | 鱷魚 | `Gog hu.` | `Gog hu.` | Caiman, | Caiman. | p.26 r4 | `HIGH_AGREEMENT` |  |
| `C01-0162` | ZAZI | p.18 r5 | 鮭魚 | `Queí hu.` | `Queí hu.` | Pescado salado. | Pescado salado. | p.26 r5 | `HIGH_AGREEMENT` |  |
| `C01-0163` | ZAZI | p.18 r6 | 鰻 | `Moá.` | `Moá` | Anguilla. | Anguilla. | p.26 r6 | `HIGH_AGREEMENT` |  |
| `C01-0164` | ZAZI | p.18 r7 | 犀牛 | `Saígu.` | `Saí gu.` | Bada | Bada. | p.26 r7 | `HIGH_AGREEMENT` |  |
| `C01-0165` | ZAZI | p.18 r8 | 牙 | `Gee.` | `Gee.` | Marfil. | Marfil. | p.26 r8 | `HIGH_AGREEMENT` |  |
| `C01-0166` | ZAZI | p.18 r9 | 角 | `Cac.` | `Cac.` | Cuerno. | Cuerno. | p.26 r9 | `HIGH_AGREEMENT` |  |
| `C01-0167` | ZAZI | p.18 r10 | 蚕 | `Cheng.` | `Cheng.` | Gusano de seda. | Gusano de seda. | p.26 r10 | `HIGH_AGREEMENT` |  |
| `C01-0168` | ZAZI | p.18 r11 | 蜘蛛 | `Tí tu.` | `Ti tu.` | Carcoma. | Carcoma. | p.26 r11 | `HIGH_AGREEMENT` |  |
| `C01-0169` | ZAZI | p.18 r12 | 蜈蚣 | `Gíàcang.` | `Già cang` | Ciento pies. | Ciento pies. | p.26 r12 | `HIGH_AGREEMENT` |  |
| `C01-0170` | ZAZI | p.18 r13 | 蟻 | `Hia` | `Hía.` | Hormiga. | Hormiga. | p.26 r13 | `HIGH_AGREEMENT` |  |
| `C01-0171` | ZAZI | p.18 r14 | 蝙蝠 | `Bit po.` | `Bit po.` | Murcielago. | Murcielago. | p.26 r14 | `HIGH_AGREEMENT` |  |
| `C01-0172` | ZAZI | p.18 r15 | 蛙 | `Cabia.` | `Cabia.` | Rana. | Rana. | p.26 r15 | `HIGH_AGREEMENT` |  |
| `C01-0173` | ZAZI | p.18 r16 | 蠅[左虫右同] | `Sintang.` | `Sintang` | Lagartija. | Lagartija. | p.26 r16 | `HIGH_AGREEMENT` |  |
| `C01-0174` | ZAZI | p.18 r17 | 犬 | `Cau.` | `Cau.` | Perro. | Perro. | p.26 r17 | `HIGH_AGREEMENT` |  |
| `C01-0175` | ZAZI | p.18 r18 | [左虫右秋] | `Chiu.` | `Chiu.` | Broma | Broma. | p.26 r18 | `HIGH_AGREEMENT` |  |
| `C01-0176` | ZAZI | p.20 r1 | 天 | `Thĩ.` | `Thĩ.` | Cielo. | Cielo. | p.28 r1 | `HIGH_AGREEMENT` |  |
| `C01-0177` | ZAZI | p.20 r2 | 日 | `Tzit.` | `Tzít` | Sol / Dia | Sol. / Dia. | p.28 r2 | `HIGH_AGREEMENT` |  |
| `C01-0178` | ZAZI | p.20 r3 | 月 | `Goe.` | `Goe.` | Luna | Luna. | p.28 r3 | `HIGH_AGREEMENT` |  |
| `C01-0179` | ZAZI | p.20 r4 | 星 | `Chee.` | `Chĕe.` | Estrella | Estrella. | p.28 r4 | `HIGH_AGREEMENT` |  |
| `C01-0180` | ZAZI | p.20 r5 | 雲 | `Hun.` | `Hun.` | Nube. | Nube. | p.28 r5 | `HIGH_AGREEMENT` |  |
| `C01-0181` | ZAZI | p.20 r6 | 雨 | `Hou.` | `Hou.` | Llover. | Llover. | p.28 r6 | `HIGH_AGREEMENT` |  |
| `C01-0182` | ZAZI | p.20 r7 | 霜 | `Sňg.` | `Sňg.` | yelo. nieue | nieue. | p.28 r7 | `HIGH_AGREEMENT` |  |
| `C01-0183` | ZAZI | p.20 r8 | 雪 | `Se.` | `Se.` | Piedra | Piedra. | p.28 r8 | `HIGH_AGREEMENT` |  |
| `C01-0184` | ZAZI | p.20 r9 | 露 | `Lou.` | `Lou.` | Rocio. | Rocio. | p.28 r9 | `HIGH_AGREEMENT` |  |
| `C01-0185` | ZAZI | p.20 r10 | 霧 | `Bu.` | `Bu.` | Niebla | Niebla. | p.28 r10 | `HIGH_AGREEMENT` |  |
| `C01-0186` | ZAZI | p.20 r11 | 電 | `Síná.` | `Siná` | Relampago. | Relampago. | p.28 r11 | `HIGH_AGREEMENT` |  |
| `C01-0187` | ZAZI | p.20 r12 | 雷 | `Luí.` | `Lui.` | Trueno. | Trueno. | p.28 r12 | `HIGH_AGREEMENT` |  |
| `C01-0188` | ZAZI | p.20 r13 | 霓 | `Geí.` | `Geí.` | Granizo. | Granizo. | p.28 r13 | `HIGH_AGREEMENT` |  |
| `C01-0189` | ZAZI | p.20 r14 | 風 | `Hong.` | `Hong.` | Viento. | Viento. | p.28 r14 | `HIGH_AGREEMENT` |  |
| `C01-0190` | ZAZI | p.20 r15 | 地 | `Teí.` | `Teí.` | Tierra. | Tierra. | p.28 r15 | `HIGH_AGREEMENT` |  |
| `C01-0191` | ZAZI | p.20 r16 | 山 | `Suã.` | `Suă.` | Monte. | Monte | p.28 r16 | `HIGH_AGREEMENT` |  |
| `C01-0192` | ZAZI | p.20 r17 | 海 | `Haí.` | `Haí.` | Mar. | Mar. | p.28 r17 | `HIGH_AGREEMENT` |  |
| `C01-0193` | ZAZI | p.20 r18 | 嶼 | `Su.` | `Su.` | Isla | Isla. | p.28 r18 | `HIGH_AGREEMENT` |  |
| `C01-0194` | ZAZI | p.20 r19 | 石 | `Chío` | `Chio.` | Piedra Peña. | Piedra / Peña | p.28 r19 | `HIGH_AGREEMENT` |  |
| `C01-0195` | ZAZI | p.20 r20 | 泥 | `Tou.` | `Tou.` | Tierra | Tierra. | p.28 r20 | `HIGH_AGREEMENT` |  |
| `C01-0196` | ZAZI | p.22 r1 | 嶺 | `Níã.` | `Niã` | Sierra. Montaña. | Sierra. / Montaña. | p.32 r1 | `HIGH_AGREEMENT` |  |
| `C01-0197` | ZAZI | p.22 r2 | 路 | `Lou.` | `Lou.` | Camino. | Camino. | p.32 r2 | `HIGH_AGREEMENT` |  |
| `C01-0198` | ZAZI | p.22 r3 | 厝 | `Chu.` | `Chu.` | Casa | Casa. | p.32 r3 | `HIGH_AGREEMENT` |  |
| `C01-0199` | ZAZI | p.22 r4 | 园 | `Huí` | `Hŭi` | Guerta. | Guerta. | p.32 r4 | `HIGH_AGREEMENT` |  |
| `C01-0200` | ZAZI | p.22 r5 | 田 | `Chan.` | `Chan.` | Sementera. | Sementera. | p.32 r5 | `HIGH_AGREEMENT` |  |
| `C01-0201` | ZAZI | p.22 r6 | 窓 | `Thang.` | `Thang.` | Ventana | Ventana. | p.32 r6 | `HIGH_AGREEMENT` |  |
| `C01-0202` | ZAZI | p.22 r7 | 門 | `Mŭí.` | `Mŭi.` | Puerta. | Puerta. | p.32 r7 | `HIGH_AGREEMENT` |  |
| `C01-0203` | ZAZI | p.22 r8 | 院 | `Ií.` | `Ií.` | Monesterio. | Monesterio. | p.32 r8 | `HIGH_AGREEMENT` |  |
| `C01-0204` | ZAZI | p.22 r9 | 間 | `Tham.` | `Tham.` | Estanque | Estanque. | p.32 r9 | `HIGH_AGREEMENT` |  |
| `C01-0205` | ZAZI | p.22 r10 | 房 | `Pang.` | `Pang.` | Aposento. | Aposento. | p.32 r10 | `HIGH_AGREEMENT` |  |
| `C01-0206` | ZAZI | p.22 r11 | 梯 | `Thuí.` | `Thuí.` | Escalera | Escalera. | p.32 r11 | `HIGH_AGREEMENT` |  |
| `C01-0207` | ZAZI | p.22 r12 | 櫃 | `Cuí.` | `Cuí.` | Arcaz | Arcaz | p.32 r12 | `HIGH_AGREEMENT` |  |
| `C01-0208` | ZAZI | p.22 r13 | 箱 | `Sìò.` | `Sìò.` | Arca | Arca. | p.32 r13 | `HIGH_AGREEMENT` |  |
| `C01-0209` | ZAZI | p.22 r14 | 籠 | `Lang` | `Lăng.` | Petaca. | Petaca. | p.32 r14 | `HIGH_AGREEMENT` |  |
| `C01-0210` | ZAZI | p.22 r15 | 椅 | `i.` | `i.` | Vanco. | Vanco. | p.32 r15 | `HIGH_AGREEMENT` |  |
| `C01-0211` | ZAZI | p.22 r16 | 棹 | `To.` | `To.` | Mesa | Mesa. | p.32 r16 | `HIGH_AGREEMENT` |  |
| `C01-0212` | ZAZI | p.22 r17 | 床 | `Chũ.` | `Chŭ.` | Cama. | Cama. | p.32 r17 | `HIGH_AGREEMENT` |  |
| `C01-0213` | ZAZI | p.22 r18 | 席 | `Chio.` | `Chio.` | Estera. | Estera. | p.32 r18 | `HIGH_AGREEMENT` |  |
| `C01-0214` | ZAZI | p.22 r19 | 枕頭 | `Chim thau` | `Chim thau.` | Almohada. | Almohada. | p.32 r19 | `HIGH_AGREEMENT` |  |
| `C01-0215` | ZAZI | p.22 r20 | 校椅 | `Cau i.` | `Cau i.` | Silla | Silla. | p.32 r20 | `HIGH_AGREEMENT` |  |
| `C01-0216` | ZAZI | p.24 r1 | 紙 | `Chua.` | `Chua.` | Papel | Papel. | p.34 r1 | `HIGH_AGREEMENT` |  |
| `C01-0217` | ZAZI | p.24 r2 | 筆 | `Pít.` | `Pit.` | Pluma Pinzel. | Pluma. / Pinzel. | p.34 r2 | `HIGH_AGREEMENT` |  |
| `C01-0218` | ZAZI | p.24 r3 | 墨 | `Vac.` | `Vac.` | Tinta | Tinta. | p.34 r3 | `HIGH_AGREEMENT` |  |
| `C01-0219` | ZAZI | p.24 r4 | 硯 | `Hí.` | `Hí` | Tintero. | Tintero. | p.34 r4 | `HIGH_AGREEMENT` |  |
| `C01-0220` | ZAZI | p.24 r5 | 扇 | `Si.` | `Sí.` | Avanillo. | Avanillo. | p.34 r5 | `HIGH_AGREEMENT` |  |
| `C01-0221` | ZAZI | p.24 r6 | 傘 | `Sua` | `Sua.` | Payo | Payo | p.34 r6 | `HIGH_AGREEMENT` |  |
| `C01-0222` | ZAZI | p.24 r7 | 笠 | `De.` | `De` | como sombrero de nipa | Como sombrero de nipa | p.34 r7 | `HIGH_AGREEMENT` |  |
| `C01-0223` | ZAZI | p.24 r8 | 秤 | `Chin.` | `Chin.` | Un peso. chinanta | Vn peso. / Chinanta. | p.34 r8 | `HIGH_AGREEMENT` |  |
| `C01-0224` | ZAZI | p.24 r9 | 斗 | `Tao.` | `Tao.` | Hanega | Hanega. | p.34 r9 | `HIGH_AGREEMENT` |  |
| `C01-0225` | ZAZI | p.24 r10 | 升 | `Chin.` | `Chin.` | Ganta. | Ganta. | p.34 r10 | `HIGH_AGREEMENT` |  |
| `C01-0226` | ZAZI | p.24 r11 | 琴 | `Qhim.` | `Qhim.` | Viguela. | Viguela. | p.34 r11 | `HIGH_AGREEMENT` |  |
| `C01-0227` | ZAZI | p.24 r12 | 簫 | `Síao.` | `Siao.` | Flauta | Flauta. | p.34 r12 | `HIGH_AGREEMENT` |  |
| `C01-0228` | ZAZI | p.24 r13 | 鐘 | `Cheng.` | `Cheng.` | Campana | Campana. | p.34 r13 | `HIGH_AGREEMENT` |  |
| `C01-0229` | ZAZI | p.24 r14 | 鼓 | `Cou.` | `Cou` | Atabal. | Atabal. | p.34 r14 | `HIGH_AGREEMENT` |  |
| `C01-0230` | ZAZI | p.24 r15 | 棋 | `Qui.` | `Qui.` | Juego de tablas. | juego de tablas. | p.34 r15 | `HIGH_AGREEMENT` |  |
| `C01-0231` | ZAZI | p.24 r16 | 旗 | `Quí.` | `Quí.` | Vandera | Vandera. | p.34 r16 | `HIGH_AGREEMENT` |  |
| `C01-0232` | ZAZI | p.24 r17 | 船 | `Chun.` | `Chun.` | Navio. | Navio. | p.34 r17 | `HIGH_AGREEMENT` |  |
| `C01-0233` | ZAZI | p.24 r18 | 舵 | `Toa.` | `Toa.` | Timon. | Timon. | p.34 r18 | `HIGH_AGREEMENT` |  |
| `C01-0234` | ZAZI | p.24 r19 | 帆 | `Pháng.` | `Pháng.` | Vela | vela. | p.34 r19 | `HIGH_AGREEMENT` |  |
| `C01-0235` | ZAZI | p.24 r20 | 索 | `So.` | `So.` | Cuerda cable soga | Cuerda. / Cable. / Soga. | p.34 r20 | `HIGH_AGREEMENT` |  |
| `C01-0236` | ZAZI | p.26 r1 | 稿 | `TegCo.` | `TegCo.` | El tiquin | Eltiquin. | p.36 r1 | `HIGH_AGREEMENT` |  |
| `C01-0237` | ZAZI | p.26 r2 | 欄竿 | `Lan can` | `Lan can.` | Barandilla. | Bᵃrandilla. | p.36 r2 | `HIGH_AGREEMENT` |  |
| `C01-0238` | ZAZI | p.26 r3 | 磚 | `Chŭí` | `Chŭi.` | Ladrillo. | Ladrillo. | p.36 r3 | `HIGH_AGREEMENT` |  |
| `C01-0239` | ZAZI | p.26 r4 | 瓦 | `Hía.` | `Hia.` | Teja. | Teja. | p.36 r4 | `HIGH_AGREEMENT` |  |
| `C01-0240` | ZAZI | p.26 r5 | 碗 | `Uă.` | `Uă.` | Escudilla. | Escudilla. | p.36 r5 | `HIGH_AGREEMENT` |  |
| `C01-0241` | ZAZI | p.26 r6 | 甕 | `Ang` | `Ang.` | Tinaja. | Tinaja. | p.36 r6 | `HIGH_AGREEMENT` |  |
| `C01-0242` | ZAZI | p.26 r7 | 盤 | `Pua.` | `Pŭa.` | Plato. | Plato. | p.36 r7 | `HIGH_AGREEMENT` |  |
| `C01-0243` | ZAZI | p.26 r8 | 硐 | `Tangñía` | `Tangñia.` | Tibor. | Tibor. | p.36 r8 | `HIGH_AGREEMENT` |  |
| `C01-0244` | ZAZI | p.26 r9 | 硿 | `Qha.` | `Qha.` | Lebrillo | Lebrillo. | p.36 r9 | `HIGH_AGREEMENT` |  |
| `C01-0245` | ZAZI | p.26 r10 | 茶匙 | `Te sí` | `Te sí.` | Cuchara. | Cuchara. | p.36 r10 | `HIGH_AGREEMENT` |  |
| `C01-0246` | ZAZI | p.26 r11 | 燭臺 | `Cheg taí.` | `Cheg tai.` | Candelero. | Candelero. | p.36 r11 | `HIGH_AGREEMENT` |  |
| `C01-0247` | ZAZI | p.26 r12 | 燭剪 | `Cheg Chian` | `Cheg Chian.` | Tiseras de despavilar. | Tiseras de despavilar. | p.36 r12 | `HIGH_AGREEMENT` |  |
| `C01-0248` | ZAZI | p.26 r13 | 銅盆 | `Tang pun.` | `Tang pun.` | Bacia | Bacia. | p.36 r13 | `HIGH_AGREEMENT` |  |
| `C01-0249` | ZAZI | p.26 r14 | 銅線 | `Tang sŭa` | `Tang sŭa` | hilo de alambre. | Hilo de alambre. | p.36 r14 | `HIGH_AGREEMENT` |  |
| `C01-0250` | ZAZI | p.26 r15 | 銃 | `Cheng.` | `Cheng.` | Arcabuz | Arcabuz. | p.36 r15 | `HIGH_AGREEMENT` |  |
| `C01-0251` | ZAZI | p.26 r16 | 銃藥 | `Cheng ío` | `Cheng io` | Polvora. | Polvora. | p.36 r16 | `HIGH_AGREEMENT` |  |
| `C01-0252` | ZAZI | p.29 r1 | 花 | `Hue.` | `Hue.` | Rosa / Flor. | Rosa / Flor. | p.38 r1 | `HIGH_AGREEMENT` |  |
| `C01-0253` | ZAZI | p.29 r2 | 樹 | `Chíu.` | `Chiu.` | Arbol. | Arbol. | p.38 r2 | `HIGH_AGREEMENT` |  |
| `C01-0254` | ZAZI | p.29 r3 | 竹 | `Tet.` | `Tet.` | Caña | Caña. | p.38 r3 | `HIGH_AGREEMENT` |  |
| `C01-0255` | ZAZI | p.29 r4 | 草 | `Chau` | `Chau.` | Yerva | Yerva. | p.38 r4 | `HIGH_AGREEMENT` |  |
| `C01-0256` | ZAZI | p.29 r5 | 梨 | `Laí.` | `Lai.` | Pera. | Pera. | p.38 r5 | `HIGH_AGREEMENT` |  |
| `C01-0257` | ZAZI | p.29 r6 | 柿 | `Quí.` | `Quí.` | Higo | Higo. | p.38 r6 | `HIGH_AGREEMENT` |  |
| `C01-0258` | ZAZI | p.29 r7 | 柑 | `Cam.` | `Cam.` | Naranja. | Naranja. | p.38 r7 | `HIGH_AGREEMENT` |  |
| `C01-0259` | ZAZI | p.29 r8 | 李 | `Laí. / Vichîen.` | `Laí. / Vichiên.` | Conserva | Conserva. | p.38 r8 | `HIGH_AGREEMENT` |  |
| `C01-0260` | ZAZI | p.29 r9 | 棗 | `Cho.` | `Cho.` | Mançana. | Mançana. | p.38 r9 | `HIGH_AGREEMENT` |  |
| `C01-0261` | ZAZI | p.29 r10 | 桃 | `Tho.` | `Tho.` | Durazno. | Durazno. | p.38 r10 | `HIGH_AGREEMENT` |  |
| `C01-0262` | ZAZI | p.29 r11 | 瓜 | `Sícue.` | `SíCue.` | Sandia. | Sandia. | p.38 r11 | `HIGH_AGREEMENT` |  |
| `C01-0263` | ZAZI | p.29 r12 | 菜 | `Chaí.` | `Chaí:` | Quilites. Ortaliza | Quilites. / Ortaliza. | p.38 r12 | `HIGH_AGREEMENT` |  |
| `C01-0264` | ZAZI | p.30 r1 | 薑 | `Quĩo.` | `Quĭo.` | Ajenjibre | Ajensibre. | p.40 r1 | `HIGH_AGREEMENT` |  |
| `C01-0265` | ZAZI | p.30 r2 | 葱 | `Çhang.` | `Çhang.` | Cebolla | Cebolla. | p.40 r2 | `HIGH_AGREEMENT` |  |
| `C01-0266` | ZAZI | p.30 r3 | 韮 | `Cuchaí.` | `Cuchaí.` | Ajo chico. | Ajo chico. | p.40 r3 | `HIGH_AGREEMENT` |  |
| `C01-0267` | ZAZI | p.30 r4 | 芋 | `Ou.` | `Ou.` | Camote. uvi. | Camote / uvi. | p.40 r4 | `HIGH_AGREEMENT` |  |
| `C01-0268` | ZAZI | p.30 r5 | 蒜 | `Suàn` | `Suàn.` | Ajo. | Ajo. | p.40 r5 | `HIGH_AGREEMENT` |  |
| `C01-0269` | ZAZI | p.30 r6 | 匏 | `Pu.` | `Pu.` | Calabaça blanca | Calabaça blanca. | p.40 r6 | `HIGH_AGREEMENT` |  |
| `C01-0270` | ZAZI | p.30 r7 | 薯 | `Çhu` | `Çhu` | Camote. | Camote. | p.40 r7 | `HIGH_AGREEMENT` |  |
| `C01-0271` | ZAZI | p.30 r8 | 椰 | `Ià.` | `Ià.` | Coco. | Coco. | p.40 r8 | `HIGH_AGREEMENT` |  |
| `C01-0272` | ZAZI | p.30 r9 | 槟榔 | `Pin Lng.` | `Pin L.ňg` | Bonga. | Bonga. | p.40 r9 | `HIGH_AGREEMENT` |  |
| `C01-0273` | ZAZI | p.30 r10 | 荖葉 | `Lau hío.` | `Lau hio.` | Buyo. | Buyo. | p.40 r10 | `HIGH_AGREEMENT` |  |
| `C01-0274` | ZAZI | p.30 r11 | 吉具 | `Quít cu.` | `Quít cu.` | Mabolo. | Mabola. | p.40 r11 | `HIGH_AGREEMENT` |  |
| `C01-0275` | ZAZI | p.30 r12 | 芥菜 | `Coa chaí.` | `Coa chaí.` | Mostaza. | Mostaza. | p.40 r12 | `HIGH_AGREEMENT` |  |
| `C01-0276` | ZAZI | p.30 r13 | 甕菜 | `Eng chaí.` | `Eng chaí.` |  |  | p.40 r13 | `HIGH_AGREEMENT` |  |
| `C01-0277` | ZAZI | p.30 r14 | 金瓜 | `Quim cue` | `Quim cuè` | Calabaça redonda, | Calabaça redonda. | p.40 r14 | `HIGH_AGREEMENT` |  |
| `C01-0278` | ZAZI | p.30 r15 | 根 | `Quin.` | `Quin.` | Raiz. | Raiz. | p.40 r15 | `HIGH_AGREEMENT` |  |
| `C01-0279` | ZAZI | p.30 r16 | 芽 | `Gee.` | `Gee.` | yema de arbol | yema de arbol. | p.40 r16 | `HIGH_AGREEMENT` |  |
| `C01-0280` | ZAZI | p.33 r1 | 殻 | `Qhac.` | `Qhac.` | Cascara dura | Cascara dura. | p.42 r1 | `HIGH_AGREEMENT` |  |
| `C01-0281` | ZAZI | p.33 r2 | 仁 | `tzin.` | `tzin.` | yema de guevo / Pepita de cuesco. | yema de Guevo / Pepita de de cuesco. | p.42 r2 | `HIGH_AGREEMENT` |  |
| `C01-0282` | ZAZI | p.33 r3 | 粒 | `Díab.` | `Diab.` | Grano.. | Grano. | p.42 r3 | `HIGH_AGREEMENT` |  |
| `C01-0283` | ZAZI | p.33 r4 | 葉 | `Hío.` | `Hio.` | Hoja. | Hoja. | p.42 r4 | `HIGH_AGREEMENT` |  |
| `C01-0284` | ZAZI | p.33 r5 | 芭蕉 | `Gee chío.` | `Gee chio.` | Platano. | Platano. | p.42 r5 | `HIGH_AGREEMENT` |  |
| `C01-0285` | ZAZI | p.33 r6 | 胡椒 | `Hou chío.` | `Hou chio.` | Pimienta. | Pimienta. | p.42 r6 | `HIGH_AGREEMENT` |  |
| `C01-0286` | ZAZI | p.33 r7 | 莿 | `Chí.` | `Chí.` | Espina | Espina. | p.42 r7 | `HIGH_AGREEMENT` |  |
| `C01-0287` | ZAZI | p.33 r8 | 藤 | `Tin.` | `Tin.` | Bexuco / Balaguen. | Bexuco / Balaguen. | p.42 r8 | `HIGH_AGREEMENT` |  |
| `C01-0288` | ZAZI | p.33 r9 | 榴 | `Síavíu.` | `Siariu.` | Granada | Granada. | p.42 r9 | `HIGH_AGREEMENT` |  |
| `C01-0289` | ZAZI | p.33 r10 | 豆 | `Tau.` | `Tau.` | Frisoles. | Frisoles. | p.42 r10 | `HIGH_AGREEMENT` |  |
| `C01-0290` | ZAZI | p.33 r11 | 谷 | `Cheg` | `Cheg.` | Arroz en paja | Arroz en paja. | p.42 r11 | `HIGH_AGREEMENT` |  |
| `C01-0291` | ZAZI | p.33 r12 | 米 | `Bí.` | `Bi.` | Bigas. | Bigas. | p.42 r12 | `HIGH_AGREEMENT` |  |
| `C01-0292` | ZAZI | p.33 r13 | 麻 | `Muà.` | `Muà.` | Ajonjolí. | Ajonjolí. | p.42 r13 | `HIGH_AGREEMENT` |  |
| `C01-0293` | ZAZI | p.33 r14 | 桑 | `Sŏng.` | `Sŏňg.` | Moral. | Moral. | p.42 r14 | `HIGH_AGREEMENT` |  |
| `C01-0294` | ZAZI | p.33 r15 | 茄 | `Quío.` | `Quio.` | Verenjena. | Verenjena. | p.42 r15 | `HIGH_AGREEMENT` |  |
| `C01-0295` | ZAZI | p.33 r16 | 稷 | `Segía` | `Segia.` | Borona | Borona. | p.42 r16 | `HIGH_AGREEMENT` |  |
| `C01-0296` | ZAZI | p.34 r1 | 穗 | `Suí.` | `Sui.` | Espiga | Espiga. | p.44 r1 | `HIGH_AGREEMENT` |  |
| `C01-0297` | ZAZI | p.34 r2 | 枝 | `Quí.` | `Quí.` | Rama. | Rama. | p.44 r2 | `HIGH_AGREEMENT` |  |
| `C01-0298` | ZAZI | p.34 r3 | 棗羔 | `Cho co.` | `Cho co.` | Conserva de mançana | Conserva de mançoma. | p.44 r3 | `HIGH_AGREEMENT` |  |
| `C01-0299` | ZAZI | p.34 r4 | 梨羔 | `Laí co.` | `Lai co.` | Conserva de Pera. | Conserva de Pera. | p.44 r4 | `HIGH_AGREEMENT` |  |
| `C01-0300` | ZAZI | p.34 r5 | 柿餅 | `Qhí cue.` | `Qhí cue.` | Chícueí. | Chícueí. | p.44 r5 | `HIGH_AGREEMENT` |  |
| `C01-0301` | ZAZI | p.34 r6 | 核桃 | `Hut tho.` | `Hut tho.` | Nuez. | Nuez. | p.44 r6 | `HIGH_AGREEMENT` |  |
| `C01-0302` | ZAZI | p.34 r7 | 栗子 | `Lat chí.` | `Lat chi.` | Castaña. | Castaña. | p.44 r7 | `HIGH_AGREEMENT` |  |
| `C01-0303` | ZAZI | p.34 r8 | 西瓜 | `Sí cûe.` | `Sí cûe.` | Sandia. | Sandia. | p.44 r8 | `HIGH_AGREEMENT` |  |
| `C01-0304` | ZAZI | p.34 r9 | 麵 | `Mí.` | `Mí.` | Harina | Harina. | p.44 r9 | `HIGH_AGREEMENT` |  |
| `C01-0305` | ZAZI | p.34 r10 | 白糖 | `Pee th.nğ` | `Pee th.ňg.` | Açucar blanco. | Açucar blanco. | p.44 r10 | `HIGH_AGREEMENT` |  |
| `C01-0306` | ZAZI | p.34 r11 | 烏糖 | `Ou t.nğ.` | `Ou t.ňg.` | Açucar negro. | Açucar negro. | p.44 r11 | `HIGH_AGREEMENT` |  |
| `C01-0307` | ZAZI | p.34 r12 | 糖霜 | `T.nğ. S.nğ.` | `T.ňg. S.ňg.` | Açucar. piedra. | Açucar. piedra. | p.44 r12 | `HIGH_AGREEMENT` |  |
| `C01-0308` | ZAZI | p.34 r13 | 蜜 | `Bit.` | `Bit.` | Miel. | Miel. | p.44 r13 | `HIGH_AGREEMENT` |  |
| `C01-0309` | ZAZI | p.34 r14 | 鷹瓜花 | `Eng tziao hue.` | `Eng tziao hue.` | Aranguilan. | Aranguilan. | p.44 r14 | `HIGH_AGREEMENT` |  |
| `C01-0310` | ZAZI | p.34 r15 | 茉莉 | `Bac ní hue.` | `Bac ni hue.` | Jazmin. | Jazmin. | p.44 r15 | `HIGH_AGREEMENT` |  |
| `C01-0311` | ZAZI | p.37 r1 | 頭 | `Thau` | `Thau.` | Cabeça | Cabeça. | p.46 r1 | `HIGH_AGREEMENT` |  |
| `C01-0312` | ZAZI | p.37 r2 | 面 | `Bín` | `Bin.` | Cara | Cara. | p.46 r2 | `HIGH_AGREEMENT` |  |
| `C01-0313` | ZAZI | p.37 r3 | 額 | `Híá` | `Hiá` | Frente. | Frente. | p.46 r3 | `HIGH_AGREEMENT` |  |
| `C01-0314` | ZAZI | p.37 r4 | 眉 | `Baí.` | `Baí.` | Ceja | Ceja. | p.46 r4 | `HIGH_AGREEMENT` |  |
| `C01-0315` | ZAZI | p.37 r5 | 目 | `Vac` | `Vac.` | Ojo | Ojo. | p.46 r5 | `HIGH_AGREEMENT` |  |
| `C01-0316` | ZAZI | p.37 r6 | 鼻 | `P.hí.` | `P.hí.` | Nariz. | Nariz. | p.46 r6 | `HIGH_AGREEMENT` |  |
| `C01-0317` | ZAZI | p.37 r7 | 耳 | `Hí.` | `Hí.` | Oreja | Oreja. | p.46 r7 | `HIGH_AGREEMENT` |  |
| `C01-0318` | ZAZI | p.37 r8 | 口 | `Chuí.` | `Chuí.` | Boca | Boca. | p.46 r8 | `HIGH_AGREEMENT` |  |
| `C01-0319` | ZAZI | p.37 r9 | 舌 | `Çhí.` | `Çhí.` | Lengua | Lengua. | p.46 r9 | `HIGH_AGREEMENT` |  |
| `C01-0320` | ZAZI | p.37 r10 | 毛 | `Mo` | `Mo.` | Pelo / Pluma | Pelo. / Pluma. | p.46 r10 | `HIGH_AGREEMENT` |  |
| `C01-0321` | ZAZI | p.37 r11 | 鬚 | `Chuíchíu` | `Chuíchiu` | Barba | Barba. | p.46 r11 | `HIGH_AGREEMENT` |  |
| `C01-0322` | ZAZI | p.37 r12 | 項 | `Ăm.` | `Am.` | Cuello | Cuello. | p.46 r12 | `HIGH_AGREEMENT` |  |
| `C01-0323` | ZAZI | p.37 r13 | 唇 | `Tun` | `Tun.` | Labio | Labio. | p.46 r13 | `HIGH_AGREEMENT` |  |
| `C01-0324` | ZAZI | p.37 r14 | 喉 | `Au` | `Au.` | Garganta | Garganta. | p.46 r14 | `HIGH_AGREEMENT` |  |
| `C01-0325` | ZAZI | p.37 r15 | 齒 | `Qhí.` | `Qhí.` | Diente | Diente. | p.46 r15 | `HIGH_AGREEMENT` |  |
| `C01-0326` | ZAZI | p.37 r16 | 声 | `Síá.` | `Síá.` | Boz | Boz. | p.46 r16 | `HIGH_AGREEMENT` |  |
| `C01-0327` | ZAZI | p.38 r1 | 腰 | `Ió` | `Io.` | Cintura | Cintura. | p.48 r1 | `HIGH_AGREEMENT` |  |
| `C01-0328` | ZAZI | p.38 r2 | 身 | `Sin` | `Sin.` | Cuerpo | Cuerpo. | p.48 r2 | `HIGH_AGREEMENT` |  |
| `C01-0329` | ZAZI | p.38 r3 | 肚 | `Tou` | `Tou` | Barriga | Barriga. | p.48 r3 | `HIGH_AGREEMENT` |  |
| `C01-0330` | ZAZI | p.38 r4 | 手 | `Chiu.` | `Chiu.` | Braço | Braço. | p.48 r4 | `HIGH_AGREEMENT` |  |
| `C01-0331` | ZAZI | p.38 r5 | 屎 | `Tzió.` | `tzió.` | Urina | Vrina. | p.48 r5 | `HIGH_AGREEMENT` |  |
| `C01-0332` | ZAZI | p.38 r6 | 肩 | `Cachía.` | `Cachía.` | Espalda | Espalda. | p.48 r6 | `HIGH_AGREEMENT` |  |
| `C01-0333` | ZAZI | p.38 r7 | 背 | `Quingthau` | `Quingthau.` | Ombro. | Ombro. | p.48 r7 | `HIGH_AGREEMENT` |  |
| `C01-0334` | ZAZI | p.38 r8 | 胸 | `Híeng` | `Hieng.` | Pecho. | Pecho. | p.48 r8 | `HIGH_AGREEMENT` |  |
| `C01-0335` | ZAZI | p.38 r9 | 指 | `Chengthau.` | `Chengthau.` | Dedo. | Dedo. | p.48 r9 | `HIGH_AGREEMENT` |  |
| `C01-0336` | ZAZI | p.38 r10 | 尿 | `Sai.` | `Sai.` | fimus | Fimus. | p.48 r10 | `HIGH_AGREEMENT` |  |
| `C01-0337` | ZAZI | p.38 r11 | 掌 | `Chiuchío.` | `Chiu chio.` | Palma de mano. | Palma de mano. | p.48 r11 | `HIGH_AGREEMENT` |  |
| `C01-0338` | ZAZI | p.38 r12 | 股 | `Tou` | `Tou.` | Pantorrilla | Pantorilla. | p.48 r12 | `HIGH_AGREEMENT` |  |
| `C01-0339` | ZAZI | p.38 r13 | 脚 | `Qha.` | `Qha.` | Píe | Pie. | p.48 r13 | `HIGH_AGREEMENT` |  |
| `C01-0340` | ZAZI | p.38 r14 | 心 | `Cim.` | `Cim.` | Coraçõ. | Coraçon. | p.48 r14 | `HIGH_AGREEMENT` |  |
| `C01-0341` | ZAZI | p.38 r15 | 大便 | `Taí píen.` | `Taí pien.` | Proveer. | Proveer. | p.48 r15 | `HIGH_AGREEMENT` |  |
| `C01-0342` | ZAZI | p.38 r16 | 肝 | `Cŏá` | `Cŏá.` | Higado. | Higado. | p.48 r16 | `HIGH_AGREEMENT` |  |
| `C01-0343` | ZAZI | p.38 r17 | 肺 | `Hi` | `Hí.` | Bofes | Bofes. | p.48 r17 | `HIGH_AGREEMENT` |  |
| `C01-0344` | ZAZI | p.38 r18 | 腸 | `T.nğ` | `T.nğ` | Tripa | Tripa. | p.48 r18 | `HIGH_AGREEMENT` |  |
| `C01-0345` | ZAZI | p.38 r19 | 胎 | `The.` | `The.` | Lo concebido / Bata sa tian. | Lo concebido / bata sa tian. | p.48 r19 | `HIGH_AGREEMENT` |  |
| `C01-0346` | ZAZI | p.38 r20 | 小便 | `Siau píen` | `Siau pien` | Orinar. | Orinar. | p.48 r20 | `HIGH_AGREEMENT` |  |
| `C01-0347` | ZAZI | p.41 r1 | 筋 | `Quin` | `Quín.` | Nervio. / Vena. / Raiz. | Nervio. / Vena. / Raiz. | p.50 r1 | `HIGH_AGREEMENT` |  |
| `C01-0348` | ZAZI | p.41 r2 | 骨 | `Cut.` | `Cut.` | Guesso. | Guesso. | p.50 r2 | `HIGH_AGREEMENT` |  |
| `C01-0349` | ZAZI | p.41 r3 | 肉 | `Ba.` | `Ba.` | Carne | Carne. | p.50 r3 | `HIGH_AGREEMENT` |  |
| `C01-0350` | ZAZI | p.41 r4 | 皮 | `P.hue` | `P.hue.` | Piel | Piel. | p.50 r4 | `HIGH_AGREEMENT` |  |
| `C01-0351` | ZAZI | p.41 r5 | 鳥之 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0352` | ZAZI | p.41 r6 | 指甲 | `Ching ca` | `Chíng ca.` | Uña | uña. | p.50 r5 | `HIGH_AGREEMENT` |  |
| `C01-0353` | ZAZI | p.41 r7 | 看 | `Cŏá` | `Cŏá.` | Mirar. | Mirar. | p.50 r6 | `HIGH_AGREEMENT` |  |
| `C01-0354` | ZAZI | p.41 r8 | 眩 | `Hín.` | `Hín` | Vaguido. | Vaguido. | p.50 r7 | `HIGH_AGREEMENT` |  |
| `C01-0355` | ZAZI | p.41 r9 | 盲 | `Mo.` | `Mo.` | Desmayo. | Desmayo. | p.50 r8 | `HIGH_AGREEMENT` |  |
| `C01-0356` | ZAZI | p.41 r10 | 下陰 | `E im` | `E im` | Pudenda | Pudenda. | p.50 r9 | `HIGH_AGREEMENT` |  |
| `C01-0357` | ZAZI | p.41 r11 | 食 | `Chíá` | `Chíá.` | Comer / Bever. | Comer. / Bever. | p.50 r10 | `HIGH_AGREEMENT` |  |
| `C01-0358` | ZAZI | p.41 r12 | 飼 | `Chí.` | `Chí.` | Criar. | Criar. | p.50 r11 | `HIGH_AGREEMENT` |  |
| `C01-0359` | ZAZI | p.41 r13 | 饑 | `Iau.` | `Iau` | Hambre | Hambre. | p.50 r12 | `HIGH_AGREEMENT` |  |
| `C01-0360` | ZAZI | p.41 r14 | 飽 | `Pa.` | `Pa.` | Harto. | Harto. | p.50 r13 | `HIGH_AGREEMENT` |  |
| `C01-0361` | ZAZI | p.41 r15 | 肚臍 | `Tou chaí` | `Tou chaí.` | Ombligo. | Ombligo. | p.50 r14 | `HIGH_AGREEMENT` |  |
| `C01-0362` | ZAZI | p.41 r16 | 餓 | `Go` | `Go.` | Hambre | Hambre. | p.50 r15 | `HIGH_AGREEMENT` |  |
| `C01-0363` | ZAZI | p.41 r17 | 醉 | `Chuí.` | `Chuí.` | Borracho. | Borracho. | p.50 r16 | `HIGH_AGREEMENT` |  |
| `C01-0364` | ZAZI | p.41 r18 | 王 | `Ong` | `ong.` | Gov.or | Gov.ᵒʳ | p.50 r17 | `HIGH_AGREEMENT` |  |
| `C01-0365` | ZAZI | p.41 r19 | 人 | `Lang.` | `Lang.` | Ombre | Ombre. | p.50 r18 | `HIGH_AGREEMENT` |  |
| `C01-0366` | ZAZI | p.41 r20 | 糞門 | `Pun muí` | `Pun muí` | Siesso | siesso. | p.50 r19 | `HIGH_AGREEMENT` |  |
| `C01-0367` | ZAZI | p.42 r1 | 男 | `Tapau lang.` | `Tapau lang.` | Varon | Varon. | p.52 r1 | `HIGH_AGREEMENT` |  |
| `C01-0368` | ZAZI | p.42 r2 | 女 | `Chunio lang / Chabao lang` | `Chunio lang. / Chabao lang.` | Muger | Muger. | p.52 r2 | `HIGH_AGREEMENT` |  |
| `C01-0369` | ZAZI | p.42 r3 | 客 | `Qhìe Lang.` | `Qhiè lang.` | Estrangero. | Estrangero. | p.52 r3 | `HIGH_AGREEMENT` |  |
| `C01-0370` | ZAZI | p.42 r4 | 父 | `Pœ` | `Pœ.` | Padre. | Padre. | p.52 r4 | `HIGH_AGREEMENT` | W8-007 |
| `C01-0371` | ZAZI | p.42 r5 | 表兄 | `Píau hĩa` | `Piau hía` | los mismos por linea femenina | los mismos por linea femenina. | p.52 r5 | `HIGH_AGREEMENT` |  |
| `C01-0372` | ZAZI | p.42 r6 | 母 | `Bo` | `Bo.` | Madre | Madre. | p.52 r6 | `HIGH_AGREEMENT` |  |
| `C01-0373` | ZAZI | p.42 r7 | 兄 | `Hĩá` | `Hĩá.` | Ermano mayor. / Caca | Ermano mayor. / Caca. | p.52 r7 | `HIGH_AGREEMENT` |  |
| `C01-0374` | ZAZI | p.42 r8 | 弟 | `Síotí` | `Sĭotí.` | Menor. / Bonso | Menor. / Bonso | p.52 r8 | `HIGH_AGREEMENT` |  |
| `C01-0375` | ZAZI | p.42 r9 | 伯 | `Pee` | `Pee.` | fr major pris. | fr. mayor prĩs. | p.52 r9 | `HIGH_AGREEMENT` |  |
| `C01-0376` | ZAZI | p.42 r10 | 表弟 | `Piau teí` | `Píau tei` | los mismos por linea femenina | los mismos por linea femenina. | p.52 r10 | `HIGH_AGREEMENT` |  |
| `C01-0377` | ZAZI | p.42 r11 | 叔 | `Cheg` | `Cheg.` | fr minor pris. | fr minor prĩs. | p.52 r11 | `HIGH_AGREEMENT` |  |
| `C01-0378` | ZAZI | p.42 r12 | 子 | `Quia.` | `Quia.` | Hijo | Hijo. | p.52 r12 | `HIGH_AGREEMENT` |  |
| `C01-0379` | ZAZI | p.42 r13 | 孫 | `Sun` | `Sun.` | Nieto / Sobrino. | Nieto / Sobrino. | p.52 r13 | `HIGH_AGREEMENT` |  |
| `C01-0380` | ZAZI | p.42 r14 | 姑 | `Cou.` | `Cou.` | Soror pris. | Soror prĩs. | p.52 r14 | `HIGH_AGREEMENT` |  |
| `C01-0381` | ZAZI | p.42 r15 | 堂兄 | `Tong hía` | `Tong hĩa` | Primos Varones / De mayor a menor | Primos Varones / De mayor a menor. | p.52 r15 | `HIGH_AGREEMENT` |  |
| `C01-0382` | ZAZI | p.42 r16 | 姨 | `i` | `i` | Soror uxoris | Soror uxoris. | p.52 r16 | `HIGH_AGREEMENT` |  |
| `C01-0383` | ZAZI | p.42 r17 | 旧 | `Cu` | `Cu` | fr. uxoris | fr. uxoris. | p.52 r17 | `HIGH_AGREEMENT` |  |
| `C01-0384` | ZAZI | p.42 r18 | 妗 | `Quim.` | `Quím` | Uxor fris. | Uxor fris. | p.52 r18 | `HIGH_AGREEMENT` |  |
| `C01-0385` | ZAZI | p.42 r19 | 姆 | `Bou` | `Bou` | Uxor | Uxor. | p.52 r19 | `HIGH_AGREEMENT` |  |
| `C01-0386` | ZAZI | p.42 r20 | 堂弟 | `Tong teí` | `Tong teí.` | Primos Varones / De menor a mayor / Hijos de dos er.os varones. | Primos Varones. / De menor a mayor / Hijos de dos er.ᵒˢ Varones | p.52 r20 | `HIGH_AGREEMENT` |  |
| `C01-0387` | ZAZI | p.45 r1 | 嬸 | `Chim.` | `Chim.` | Uxor del Bonso de mi padre | Uxor del Bonso de mi padre | p.54 r1 | `HIGH_AGREEMENT` |  |
| `C01-0388` | ZAZI | p.45 r2 | 姐 | `Çhé.` | `Çhé.` | Er.a mayor | Er.na mayor. | p.54 r2 | `HIGH_AGREEMENT` |  |
| `C01-0389` | ZAZI | p.45 r3 | 妹 | `Moe` | `Moe.` | Er.a menor | Er.na menor. | p.54 r3 | `HIGH_AGREEMENT` |  |
| `C01-0390` | ZAZI | p.45 r4 | 嫂 | `So.` | `So.` | Uxor de mi Caca | Uxor de mi Caca. | p.54 r4 | `HIGH_AGREEMENT` |  |
| `C01-0391` | ZAZI | p.45 r5 | 丈人 | `Tío lang` | `Tío lang` | Suegro. | Suegro. | p.54 r5 | `HIGH_AGREEMENT` |  |
| `C01-0392` | ZAZI | p.45 r6 | 壻 | `Quia çaí.` | `Quia çaí.` | Yerno. | yerno. | p.54 r6 | `HIGH_AGREEMENT` |  |
| `C01-0393` | ZAZI | p.45 r7 | 妻 | `Simpu.` | `Simpu.` | Uxor. | Uxor. | p.54 r7 | `HIGH_AGREEMENT` |  |
| `C01-0394` | ZAZI | p.45 r8 | 妾 | `Chiap.` | `Chiap` | Segunda muger biva la .1.ª | Segunda muger biva la .1.ᵃ | p.54 r8 | `HIGH_AGREEMENT` |  |
| `C01-0395` | ZAZI | p.45 r9 | 婢 | `Nou pí.` | `Noupí.` | Esclava | Esclava. | p.54 r9 | `HIGH_AGREEMENT` |  |
| `C01-0396` | ZAZI | p.45 r10 | 丈姆 | `Tío m̃` | `Tío m̃` | Suegra | Suegra. | p.54 r10 | `HIGH_AGREEMENT` |  |
| `C01-0397` | ZAZI | p.45 r11 | 僕 | `Chap Poc. / Louchaí.` | `Chau Poc. / Couchaí.` | Esclavo. | Esclavo | p.54 r11 | `HIGH_AGREEMENT` |  |
| `C01-0398` | ZAZI | p.45 r12 | 娼 | `Chíong.` | `Chiang.` | Scortum. | Scortum. | p.54 r12 | `HIGH_AGREEMENT` |  |
| `C01-0399` | ZAZI | p.45 r13 | 士 | `Tac che` | `Tac che.` | Passante / Pho. dicipulo. | Passante / Phõ, Dicipulo. | p.54 r13 | `HIGH_AGREEMENT` |  |
| `C01-0400` | ZAZI | p.45 r14 | 農 | `Cho chan.` | `Chochan.` | Labrador. | Labrador. | p.54 r14 | `HIGH_AGREEMENT` |  |
| `C01-0401` | ZAZI | p.45 r15 | 工 | `Cang hu` | `Canghu.` | Obra. / Travajar. | Obra. / Travajar. | p.54 r15 | `HIGH_AGREEMENT` |  |
| `C01-0402` | ZAZI | p.45 r16 | 賈 | `Siang.` | `Siang.` | Mercader. | Mercader. / Apenta. | p.54 r16 | `HIGH_AGREEMENT` |  |
| `C01-0403` | ZAZI | p.45 r17 | 兵 | `Peng` | `Peng.` | Soldado | Soldado. | p.54 r17 | `HIGH_AGREEMENT` |  |
| `C01-0404` | ZAZI | p.45 r18 | 我 | `Gôa` | `Gôa.` | Yo | yo. | p.54 r18 | `HIGH_AGREEMENT` |  |
| `C01-0405` | ZAZI | p.46 r1 | 爾 | `Ni. Lu.` | `Ní. Lu.` | V. m. / Tu. | V. m. / Tu. | p.56 r1 | `HIGH_AGREEMENT` |  |
| `C01-0406` | ZAZI | p.46 r2 | 伊 | `i.` | `i.` | Aquel | Aquel. | p.56 r2 | `HIGH_AGREEMENT` |  |
| `C01-0407` | ZAZI | p.46 r3 | 誰 | `Chuí.` | `Chuí.` | Quíen | Quien. | p.56 r3 | `HIGH_AGREEMENT` |  |
| `C01-0408` | ZAZI | p.46 r4 | 烏 | `Ou.` | `Ou.` | Negro. | Negro. | p.56 r4 | `HIGH_AGREEMENT` |  |
| `C01-0409` | ZAZI | p.46 r5 | 紅 | `Ang.` | `Ang.` | Colorado. | Colorado. | p.56 r5 | `HIGH_AGREEMENT` |  |
| `C01-0410` | ZAZI | p.46 r6 | 赤 | `Chía` | `Chía.` | Rubio. | Rubio. | p.56 r6 | `HIGH_AGREEMENT` |  |
| `C01-0411` | ZAZI | p.46 r7 | 白 | `Pe.` | `Pe.` | Blanco. | Blanco. | p.56 r7 | `HIGH_AGREEMENT` |  |
| `C01-0412` | ZAZI | p.46 r8 | 綠 | `Dec` | `Dec` | Verde escuro. | Verde escuro. | p.56 r8 | `HIGH_AGREEMENT` |  |
| `C01-0413` | ZAZI | p.46 r9 | 青 | `Chẽe.` | `Chĕe.` | Verde claro. | Verde claro. | p.56 r9 | `HIGH_AGREEMENT` |  |
| `C01-0414` | ZAZI | p.46 r10 | 黄 | `Uĩ.` | `uí.` | Amarillo. | Amarillo. | p.56 r10 | `HIGH_AGREEMENT` |  |
| `C01-0415` | ZAZI | p.46 r11 | 藍 | `Lam.` | `Lam.` | Azul | Azul. | p.56 r11 | `HIGH_AGREEMENT` |  |
| `C01-0416` | ZAZI | p.46 r12 | 紫 | `Chu.` | `Chu.` |  |  | p.56 r12 | `HIGH_AGREEMENT` |  |
| `C01-0417` | ZAZI | p.46 r13 | 光素 | `Cong Sou` | `Cong sou` | Raso. | Raso. | p.56 r13 | `HIGH_AGREEMENT` |  |
| `C01-0418` | ZAZI | p.46 r14 | 龔家 | `Quing que.` | `Quing que.` | Gorgaran. | Gorgaren. | p.56 r14 | `HIGH_AGREEMENT` |  |
| `C01-0419` | ZAZI | p.46 r15 | 帽料 | `Bo Liao.` | `Bo Liao.` | Raso Morado. | Raso Morado. | p.56 r15 | `HIGH_AGREEMENT` |  |
| `C01-0420` | ZAZI | p.49 r1 | 綢 | `Tiu.` | `Tiu.` | Tafetan | Tafetan. | p.58 r1 | `HIGH_AGREEMENT` |  |
| `C01-0421` | ZAZI | p.49 r2 | 緞 | `Tôan.` | `Tõan.` | Píeça | Pieça. | p.58 r2 | `HIGH_AGREEMENT` |  |
| `C01-0422` | ZAZI | p.49 r3 | 綾 | `Dín.` | `Dín.` | Raso blanco. | Raso blanco. | p.58 r3 | `HIGH_AGREEMENT` |  |
| `C01-0423` | ZAZI | p.49 r4 | 布 | `Pou.` | `Pou.` | Manta | Manta. | p.58 r4 | `HIGH_AGREEMENT` |  |
| `C01-0424` | ZAZI | p.49 r5 | 紗 | `Sè.` | `Sè.` | Toca | Toca. | p.58 r5 | `HIGH_AGREEMENT` |  |
| `C01-0425` | ZAZI | p.49 r6 | 線 | `Sua.` | `Sŭa.` | Hilo | Hilo. | p.58 r6 | `HIGH_AGREEMENT` |  |
| `C01-0426` | ZAZI | p.49 r7 | 系 | `Si.` | `Si.` | Seda cruda | Seda cruda. | p.58 r7 | `HIGH_AGREEMENT` |  |
| `C01-0427` | ZAZI | p.49 r8 | 絨 | `Tziong.` | `Tziong.` | Seda floxa | Seda floxa. | p.58 r8 | `HIGH_AGREEMENT` |  |
| `C01-0428` | ZAZI | p.49 r9 | 褲 | `Qhou.` | `Qhou.` | Calçones. | Calçones. | p.58 r9 | `HIGH_AGREEMENT` |  |
| `C01-0429` | ZAZI | p.49 r10 | 帽 | `Bo.` | `Bo.` | Sombrero. | Sombrero. | p.58 r10 | `HIGH_AGREEMENT` |  |
| `C01-0430` | ZAZI | p.49 r11 | 鞋 | `Eí.` | `Eí.` | Çapato. | Çapato. | p.58 r11 | `HIGH_AGREEMENT` |  |
| `C01-0431` | ZAZI | p.49 r12 | 襪 | `Bue` | `Bue.` | Medias. | Medias. | p.58 r12 | `HIGH_AGREEMENT` |  |
| `C01-0432` | ZAZI | p.49 r13 | 衫 | `Ça.` | `Ça.` | Vestido. | Vestido. | p.58 r13 | `HIGH_AGREEMENT` |  |
| `C01-0433` | ZAZI | p.49 r14 | 六花 | `Lac huè` | `Lac huè` | Damasco. | Damasco. | p.58 r14 | `HIGH_AGREEMENT` |  |
| `C01-0434` | ZAZI | p.49 r15 | 三花 | `Ça hue` | `Ça hue` | Damasco de tres flores | Damasco de tres flores. | p.58 r15 | `HIGH_AGREEMENT` |  |
| `C01-0435` | ZAZI | p.49 r16 | 潮綢 | `Tío tíu.` | `Tio ziu.` | Spẽ de Tafetan. | spé de Tafetan. | p.58 r16 | `HIGH_AGREEMENT` |  |
| `C01-0436` | ZAZI | p.50 r1 | 吊膠 | `Tiau ca.` | `Tiau ca.` | S[墨迹不明] sin. | s / Sin. | p.60 r1 | `HIGH_AGREEMENT` |  |
| `C01-0437` | ZAZI | p.50 r2 | 竹布 | `Tec pou` | `Tec pou` | Medríñaque | Medríñaque | p.60 r2 | `HIGH_AGREEMENT` |  |
| `C01-0438` | ZAZI | p.50 r3 | 斜文 | `Sí bun` | `Sía bun` | Manta de Cordoncillo | Manta de cordoncillo. | p.60 r3 | `HIGH_AGREEMENT` |  |
| `C01-0439` | ZAZI | p.50 r4 | 毛乳 | `Mo tzu` | `Mo tzu.` | Manta de Cama | Mante de Cana. | p.60 r4 | `HIGH_AGREEMENT` |  |
| `C01-0440` | ZAZI | p.50 r5 | 靴 | `Híá.` | `Hiá.` | Botas. | Botas. | p.60 r5 | `HIGH_AGREEMENT` |  |
| `C01-0441` | ZAZI | p.50 r6 | 剪絨單 | `Chian tziong toa` | `Chien tziong tŏa` | Alfombra | Altombra. | p.60 r6 | `HIGH_AGREEMENT` |  |
| `C01-0442` | ZAZI | p.50 r7 | 珠 | `Chu` | `Chu` | Aljofar | Aljofar | p.60 r7 | `HIGH_AGREEMENT` |  |
| `C01-0443` | ZAZI | p.50 r8 | 帽圍 | `Bo qhou.` | `bo qhou.` | Sombrero / corona | Sombrero / corona. | p.60 r8 | `HIGH_AGREEMENT` |  |
| `C01-0444` | ZAZI | p.50 r9 | 網巾 | `Bang quin.` | `Bang quin.` | Capillo. | Capillo. | p.60 r9 | `HIGH_AGREEMENT` |  |
| `C01-0445` | ZAZI | p.50 r10 | 樣 | `Iŏ.` | `Ió.` | Muestra forma. | Muestra. / forma. | p.60 r10 | `HIGH_AGREEMENT` |  |
| `C01-0446` | ZAZI | p.50 r11 | 袈紗 | `Ca se` | `Ca se.` | Casulla | Casulla. | p.60 r11 | `HIGH_AGREEMENT` |  |
| `C01-0447` | ZAZI | p.50 r12 | 棹圍 | `To ui.` | `To ui.` | Frontal. | Frontal. | p.60 r12 | `HIGH_AGREEMENT` |  |
| `C01-0448` | ZAZI | p.50 r13 | 手巾 | `Chiu quin` | `Chiu quín` | Paño de lienço | Páno de lienço. | p.60 r13 | `HIGH_AGREEMENT` |  |
| `C01-0449` | ZAZI | p.50 r14 | 縟 | `Tzioc` | `Tzíoc.` | Colchon. | Colchon. | p.60 r14 | `HIGH_AGREEMENT` |  |
| `C01-0450` | ZAZI | p.50 r15 | 被 | `Phuè.` | `Phuè.` | Sobre cama. | Sobre cama. | p.60 r15 | `HIGH_AGREEMENT` |  |
| `C01-0451` | ZAZI | p.50 r16 | 裙 | `Cun.` | `Cun.` | Saya | Saya. | p.60 r16 | `HIGH_AGREEMENT` |  |
| `C01-0452` | ZAZI | p.50 r17 | 線邊 | `Sua pi.` | `Sŭa pi.` | Passamano | Passamano. | p.60 r17 | `HIGH_AGREEMENT` |  |
| `C01-0453` | ZAZI | p.50 r18 | 風櫃 | `Hong cuí` | `Hong cuí` |  |  | p.60 r18 | `HIGH_AGREEMENT` |  |
| `C01-0454` | ZAZI | p.52 r1 | 一 | `Chít / cheg.` | `Chít / cheg.` | 1. | 1. | p.62 r1 | `HIGH_AGREEMENT` |  |
| `C01-0455` | ZAZI | p.52 r2 | 二 | `No.` | `No.` | 2 | 2. | p.62 r2 | `HIGH_AGREEMENT` |  |
| `C01-0456` | ZAZI | p.52 r3 | 三 | `Ça` | `Ça` | 3 | 3. | p.62 r3 | `HIGH_AGREEMENT` |  |
| `C01-0457` | ZAZI | p.52 r4 | 四 | `Cíí.` | `Cii.` | 4 | 4. | p.62 r4 | `HIGH_AGREEMENT` |  |
| `C01-0458` | ZAZI | p.52 r5 | 五 | `Gou.` | `Gou.` | 5 | 5. | p.62 r5 | `HIGH_AGREEMENT` |  |
| `C01-0459` | ZAZI | p.52 r6 | 六 | `Lac.` | `Lac.` | 6 | 6. | p.62 r6 | `HIGH_AGREEMENT` |  |
| `C01-0460` | ZAZI | p.52 r7 | 七 | `Chit.` | `Chít.` | 7 | 7. | p.62 r7 | `HIGH_AGREEMENT` |  |
| `C01-0461` | ZAZI | p.52 r8 | 八 | `Pee.` | `Pee.` | 8 | 8. | p.62 r8 | `HIGH_AGREEMENT` |  |
| `C01-0462` | ZAZI | p.52 r9 | 九 | `Cau.` | `Cau.` | 9 | 9. | p.62 r9 | `HIGH_AGREEMENT` |  |
| `C01-0463` | ZAZI | p.52 r10 | 十 | `Chap.` | `Chap.` | 10. | 10. | p.62 r10 | `HIGH_AGREEMENT` |  |
| `C01-0464` | ZAZI | p.52 r11 | 二十 | `tzichap.` | `tzi chap.` | 20. | 20. | p.62 r11 | `HIGH_AGREEMENT` |  |
| `C01-0465` | ZAZI | p.52 r12 | 三十 | `Çachap.` | `Ça chap.` | 30. | 30. | p.62 r12 | `HIGH_AGREEMENT` |  |
| `C01-0466` | ZAZI | p.52 r13 | 四十 | `Cííchap.` | `Cii chap.` | 40 | 40. | p.62 r13 | `HIGH_AGREEMENT` |  |
| `C01-0467` | ZAZI | p.52 r14 | 五十 | `Gouchap.` | `Gou chap.` | 50. | 50. | p.62 r14 | `HIGH_AGREEMENT` |  |
| `C01-0468` | ZAZI | p.52 r15 | 六十 | `Lac chap.` | `Lac chap.` | 60. | 60. | p.62 r15 | `HIGH_AGREEMENT` |  |
| `C01-0469` | ZAZI | p.52 r16 | 七十 | `Chit chap.` | `Chit chap.` | 70. | 70. | p.62 r16 | `HIGH_AGREEMENT` |  |
| `C01-0470` | ZAZI | p.52 r17 | 八十 | `Pe chap.` | `Pe chap.` | 80. | 80. | p.62 r17 | `HIGH_AGREEMENT` |  |
| `C01-0471` | ZAZI | p.52 r18 | 九十 | `Cau chap.` | `Cau chap.` | 90 | 90. | p.62 r18 | `HIGH_AGREEMENT` |  |
| `C01-0472` | ZAZI | p.52 r19 | 一百 | `Cheg pee` | `Cheg pee.` | 100. | 100. | p.62 r19 | `HIGH_AGREEMENT` |  |
| `C01-0473` | ZAZI | p.54 r1 | 一千 | `Cheg cheng` | `Cheg cheng` | 1000 | 1000. | p.64 r1 | `HIGH_AGREEMENT` |  |
| `C01-0474` | ZAZI | p.54 r2 | 一萬 | `Cheg ban` | `Cheg ban.` | 10000. | 10000. | p.64 r2 | `HIGH_AGREEMENT` |  |
| `C01-0475` | ZAZI | p.54 r3 | 億 | `Ec.` | `Ec.` | 100000 / 100 Veses 100[墨迹不明] | 100000. | p.64 r3 | `GLOSS_DIVERGENCE` |  |
| `C01-0476` | ZAZI | p.54 r4 | 兆 | `Tiao.` | `Tiao` | 1000000. / Mil veses Mil. | 1000000. / Mil vezes Mil. | p.64 r4 | `HIGH_AGREEMENT` |  |
| `C01-0477` | ZAZI | p.54 r5 | 斤 | `Quin.` | `Quin.` | Cate. | Cate. | p.64 r5 | `HIGH_AGREEMENT` |  |
| `C01-0478` | ZAZI | p.54 r6 | 毫 | `Ho.` | `Ho.` |  |  | p.64 r6 | `HIGH_AGREEMENT` |  |
| `C01-0479` | ZAZI | p.54 r7 | 厘 | `Di.` | `Dí.` |  |  | p.64 r7 | `HIGH_AGREEMENT` |  |
| `C01-0480` | ZAZI | p.54 r8 | 分 | `Hun.` | `Hun.` |  |  | p.64 r8 | `HIGH_AGREEMENT` |  |
| `C01-0481` | ZAZI | p.54 r9 | 銭 | `Chi.` | `Chi.` |  |  | p.64 r9 | `HIGH_AGREEMENT` |  |
| `C01-0482` | ZAZI | p.54 r10 | 兩 | `Nío.` | `Nío.` | Tae | Tae. | p.64 r10 | `HIGH_AGREEMENT` |  |
| `C01-0483` | ZAZI | p.54 r11 | 一塊 | `Cheg te` | `Cheg te` | Un pedaço | un pedaço. | p.64 r11 | `HIGH_AGREEMENT` |  |
| `C01-0484` | ZAZI | p.54 r12 | 一件 | `Cheg iŏ.` | `Cheg iŏ.` |  |  | p.64 r12 | `HIGH_AGREEMENT` |  |
| `C01-0485` | ZAZI | p.54 r13 | 一担 | `Cheg ta` | `Cheg ta` | Un pico. | Un pico. | p.64 r13 | `HIGH_AGREEMENT` |  |
| `C01-0486` | ZAZI | p.54 r14 | 一頭 | `Cheg thau` | `Cheg thau.` | Medio Pico. | Medio Pico. | p.64 r14 | `HIGH_AGREEMENT` |  |
| `C01-0487` | ZAZI | p.54 r15 | 寸 | `Chun.` | `Chun.` | Punto. | Punto. | p.64 r15 | `HIGH_AGREEMENT` |  |
| `C01-0488` | ZAZI | p.54 r16 | 尺 | `Chío.` | `Chío.` |  |  | p.64 r16 | `HIGH_AGREEMENT` |  |
| `C01-0489` | ZAZI | p.54 r17 | 丈 | `Tíang / T.nğ.` | `Tiang / Tňg.` |  |  | p.64 r17 | `HIGH_AGREEMENT` |  |
| `C01-0490` | ZAZI | p.54 r18 | 疋 | `P.hít.` | `P.hít.` |  |  | p.64 r18 | `HIGH_AGREEMENT` |  |
| `C01-0491` | ZAZI | p.54 r19 | 一撏 | `Cheg ciam` | `Cheg ciam` | Una braça | Vna braça. | p.64 r19 | `HIGH_AGREEMENT` |  |
| `C01-0492` | ZAZI | p.54 r20 | 一扐 | `Cheg Tia.` | `cheg Dia` | Un palmo | Vn palmo. | p.64 r20 | `HIGH_AGREEMENT` |  |
| `C01-0493` | ZAZI | p.56 r1 | 紐 | `Díu.` | `Díu.` |  |  | p.66 r1 | `HIGH_AGREEMENT` |  |
| `C01-0494` | ZAZI | p.56 r2 | 包 | `Pau.` | `Pau.` |  |  | p.66 r2 | `HIGH_AGREEMENT` |  |
| `C01-0495` | ZAZI | p.56 r3 | 條 | `Tiao.` | `Tiao.` | Hebra | Hebra. | p.66 r3 | `HIGH_AGREEMENT` |  |
| `C01-0496` | ZAZI | p.56 r4 | 腥 | `Chee.` | `Chee:` | Crudo. | Crudo. | p.66 r4 | `HIGH_AGREEMENT` |  |
| `C01-0497` | ZAZI | p.56 r5 | 熟 | `Sec.` | `See` | Cozido. | Cozido. | p.66 r5 | `ROM_DIVERGENCE` |  |
| `C01-0498` | ZAZI | p.56 r6 | 真珠 | `Chín chu.` | `Chín chu.` | Aljofar. | Alsotar. | p.66 r6 | `HIGH_AGREEMENT` |  |
| `C01-0499` | ZAZI | p.56 r7 | 鏡 | `Quíă.` | `Quíă.` | Espejo. | Espejo. | p.66 r7 | `HIGH_AGREEMENT` |  |
| `C01-0500` | ZAZI | p.56 r8 | 目鏡 | `Vac quia` | `Vac quia.` | Antojos. | Antojos. | p.66 r8 | `HIGH_AGREEMENT` |  |
| `C01-0501` | ZAZI | p.56 r9 | 木屐 | `Vac quia` | `Vac quia.` | Çuecos. | Çuecos. | p.66 r9 | `HIGH_AGREEMENT` |  |
| `C01-0502` | ZAZI | p.56 r10 | 硫磺 | `Díu hŭí.` | `Díu hŭí.` | Piedra çufre. | Piedra çufre. | p.66 r10 | `HIGH_AGREEMENT` |  |
| `C01-0503` | ZAZI | p.56 r11 | 硝 | `Síao.` | `Siao` | Salitre. | Salitre. | p.66 r11 | `HIGH_AGREEMENT` |  |
| `C01-0504` | ZAZI | p.56 r12 | 礬 | `Huan.` | `Huan.` | Alumbre. | Alumbre. | p.66 r12 | `HIGH_AGREEMENT` |  |
| `C01-0505` | ZAZI | p.56 r13 | 信石 | `P.hí sňg / Sin chio.` | `P.hĩ sňg / Sin chío` | Rejalgar. | Rejalgar. | p.66 r13 | `HIGH_AGREEMENT` |  |
| `C01-0506` | ZAZI | p.56 r14 | 玳瑁 | `Taí pué` | `Taí pué` | Tortuga. | Tortuga. | p.66 r14 | `HIGH_AGREEMENT` |  |
| `C01-0507` | ZAZI | p.56 r15 | 寶 | `Po.` | `Po.` |  |  | p.66 r15 | `HIGH_AGREEMENT` |  |
| `C01-0508` | ZAZI | p.56 r16 | 銅鼓 | `Tan cou.` | `Tan cou.` | Agun. | Agun. | p.66 r16 | `HIGH_AGREEMENT` |  |
| `C01-0509` | ZAZI | p.56 r17 | 絲機 | `Sí cuí.` | `Sí cuí.` | Telar. | Telar. | p.66 r17 | `HIGH_AGREEMENT` |  |
| `C01-0510` | ZAZI | p.58 r1 | 師父 | `Saí hu` | `Saí hu.` | Oficial. | Oficial. | p.68 r1 | `HIGH_AGREEMENT` |  |
| `C01-0511` | ZAZI | p.58 r2 | 裁縫 | `Chaí hong` | `Chaí hong` | Sastre. | Sastre. | p.68 r2 | `HIGH_AGREEMENT` |  |
| `C01-0512` | ZAZI | p.58 r3 | 鞋匠 | `Cho eí.` | `Cho eí.` | Çapatero. | Çapatero. | p.68 r3 | `HIGH_AGREEMENT` |  |
| `C01-0513` | ZAZI | p.58 r4 | 皮匠 | `Se p.hue` | `Se p.hue.` | Curtador | Curtador. | p.68 r4 | `HIGH_AGREEMENT` |  |
| `C01-0514` | ZAZI | p.58 r5 | 綉匠 | `Sap siu Sai hu.` | `Sap siu sai hu.` | Bordador | Bordador. | p.68 r5 | `HIGH_AGREEMENT` |  |
| `C01-0515` | ZAZI | p.58 r6 | 剱匠 | `Cho quiam Sai hu.` | `Cho quiam sai hu.` | Espadero. | Espadero. | p.68 r6 | `HIGH_AGREEMENT` |  |
| `C01-0516` | ZAZI | p.58 r7 | 鉄匠 | `Pha tí.` | `Pha tí.` | Herrero. | Herrero. | p.68 r7 | `HIGH_AGREEMENT` |  |
| `C01-0517` | ZAZI | p.58 r8 | 銅匠 | `Pha tang.` | `Pha tang.` | Labra cobre. | Labra cobre. | p.68 r8 | `HIGH_AGREEMENT` |  |
| `C01-0518` | ZAZI | p.58 r9 | 金匠 | `Pha quim Sai hu.` | `Pha quim sai hu.` | Platero. | Platero. | p.68 r9 | `HIGH_AGREEMENT` |  |
| `C01-0519` | ZAZI | p.58 r10 | 畫匠 | `Ue sai hu` | `Ue sa hu.` | Píntor | Pintor. | p.68 r10 | `HIGH_AGREEMENT` |  |
| `C01-0520` | ZAZI | p.58 r11 | 墨匠 | `Vac chio. sai hu` | `Vac chio Saihu.` | Haze tinta | Haze tinta. | p.68 r11 | `HIGH_AGREEMENT` |  |
| `C01-0521` | ZAZI | p.58 r12 | 梁匠 | `Cho cha` | `Cho cha.` | Carpintero. | Carpintero. | p.68 r12 | `HIGH_AGREEMENT` |  |
| `C01-0522` | ZAZI | p.58 r13 | 織匠 | `Chít chío.` | `Chít chío.` | Texedor. | Texedor. | p.68 r13 | `HIGH_AGREEMENT` |  |
| `C01-0523` | ZAZI | p.58 r14 | 瓦匠 | `Cho hía Sai hu.` | `Cho hía sai hu.` | Tejero. | Tejero. | p.68 r14 | `HIGH_AGREEMENT` |  |
| `C01-0524` | ZAZI | p.58 r15 | 船匠 | `Cho chun Sai hu.` | `Cochun saí hu.` | Calafate. | Cafate. | p.68 r15 | `HIGH_AGREEMENT` |  |
| `C01-0525` | ZAZI | p.58 r16 | 漆匠 | `Cho ní` | `Cho ni` | Tintorero. | Tintorero. | p.68 r16 | `HIGH_AGREEMENT` |  |
| `C01-0526` | ZAZI | p.60 r1 | 帽匠 | `Cho bo Sai hu` | `Cho bo sai hu.` | Sombrero. | Sonbrerero. | p.70 r1 | `HIGH_AGREEMENT` |  |
| `C01-0527` | ZAZI | p.60 r2 | 饅頭匠 | `Cho bin thau lang.` | `Cho bin thau lang.` | Panadero. | Panadero. | p.70 r2 | `HIGH_AGREEMENT` |  |
| `C01-0528` | ZAZI | p.60 r3 | 漁翁 | `Tío hu lang.` | `Tío hu lang.` | Pescador | Pescador. | p.70 r3 | `HIGH_AGREEMENT` |  |
| `C01-0529` | ZAZI | p.60 r4 | 牙匠 | `Cuí ge Sai hu.` | `Cuí ge saíhu.` | Labra de marfil. | Labra de marfil. | p.70 r4 | `HIGH_AGREEMENT` |  |
| `C01-0530` | ZAZI | p.60 r5 | 醫師 | `Uí sin se` | `Uí sin se.` | Medico. | Medico. | p.70 r5 | `HIGH_AGREEMENT` |  |
| `C01-0531` | ZAZI | p.60 r6 | 鋸匠 | `Cu Sai hu` | `Cu sai hu.` | Aserrador. | Asserrador. | p.70 r6 | `HIGH_AGREEMENT` |  |
| `C01-0532` | ZAZI | p.60 r7 | 冊匠 | `Cho chee Sai hu` | `Cho chee sai hu.` | Librero. | librero. | p.70 r7 | `HIGH_AGREEMENT` |  |
| `C01-0533` | ZAZI | p.62 r1 | 大 | `Toa` | `Toa.` | Grande | Grande. | p.72 r1 | `HIGH_AGREEMENT` |  |
| `C01-0534` | ZAZI | p.62 r2 | 小 | `Sei.` | `Seí.` | Chico | Chico. | p.72 r2 | `HIGH_AGREEMENT` |  |
| `C01-0535` | ZAZI | p.62 r3 | 細 | `Sei.` | `Sei.` | Chico | Chico. | p.72 r3 | `HIGH_AGREEMENT` |  |
| `C01-0536` | ZAZI | p.62 r4 | 多 | `Chei.` | `Chei.` | Mucho. | Mucho. | p.72 r4 | `HIGH_AGREEMENT` |  |
| `C01-0537` | ZAZI | p.62 r5 | 少 | `Chió.` | `Chío` | Poco. | Poco. | p.72 r5 | `HIGH_AGREEMENT` |  |
| `C01-0538` | ZAZI | p.62 r6 | 薄 | `Po.` | `Po.` | Delgado. | Delgado. | p.72 r6 | `HIGH_AGREEMENT` |  |
| `C01-0539` | ZAZI | p.62 r7 | 厚 | `Cau.` | `Cau.` | Gruesso. | Gruesso. | p.72 r7 | `HIGH_AGREEMENT` |  |
| `C01-0540` | ZAZI | p.62 r8 | 長 | `Tñg.` | `Tñg.` | Largo. | Largo. | p.72 r8 | `HIGH_AGREEMENT` |  |
| `C01-0541` | ZAZI | p.62 r9 | 短 | `Te.` | `Te` | Corto. | Corto. | p.72 r9 | `HIGH_AGREEMENT` |  |
| `C01-0542` | ZAZI | p.62 r10 | 闊 | `Qhoa.` | `Qhva.` | Ancho. | Ancho. | p.72 r10 | `HIGH_AGREEMENT` |  |
| `C01-0543` | ZAZI | p.62 r11 | 狹 | `Eé.` | `Eé` | Angosto. | Angosto. | p.72 r11 | `HIGH_AGREEMENT` |  |
| `C01-0544` | ZAZI | p.62 r12 | 高 | `Coan.` | `Coan.` | Alto. | Alto. | p.72 r12 | `HIGH_AGREEMENT` |  |
| `C01-0545` | ZAZI | p.62 r13 | 卑 | `Pí.` | `Pŭi.` | Canto i delantera. | Canto i delantera. | p.72 r13 | `HIGH_AGREEMENT` |  |
| `C01-0546` | ZAZI | p.62 r14 | 上 | `Chió.` | `Chío.` | Sobre Haz | Sobre / Haz | p.72 r14 | `HIGH_AGREEMENT` |  |
| `C01-0547` | ZAZI | p.62 r15 | 下 | `Eê.` | `Eê.` | Debaxo. | Debaxo. | p.72 r15 | `HIGH_AGREEMENT` |  |
| `C01-0548` | ZAZI | p.62 r16 | 外 | `Goa` | `Goa.` | Fuera | Fuera. | p.72 r16 | `HIGH_AGREEMENT` |  |
| `C01-0549` | ZAZI | p.64 r1 | 内 | `Lai.` | `Laí.` | Dentro | Dentro. | p.74 r1 | `HIGH_AGREEMENT` |  |
| `C01-0550` | ZAZI | p.64 r2 | 新 | `Sin.` | `Sin.` | Nuevo. | Nuevo. | p.74 r2 | `HIGH_AGREEMENT` |  |
| `C01-0551` | ZAZI | p.64 r3 | 舊 | `Cu.` | `Cu.` | Viejo. | Viejo. | p.74 r3 | `HIGH_AGREEMENT` |  |
| `C01-0552` | ZAZI | p.64 r4 | 剩 | `U sin.` | `usin.` | Sobras. | Sobras. | p.74 r4 | `HIGH_AGREEMENT` |  |
| `C01-0553` | ZAZI | p.64 r5 | 欠 | `Qhiam.` | `Qhiam.` | Falta | Falta. | p.74 r5 | `HIGH_AGREEMENT` |  |
| `C01-0554` | ZAZI | p.64 r6 | 添 | `Thĩ.` | `Thĩ.` | Mas | Mas. | p.74 r6 | `HIGH_AGREEMENT` |  |
| `C01-0555` | ZAZI | p.64 r7 | 換 | `Oã.` | `Oă.` | Trocar. | Trocar. | p.74 r7 | `HIGH_AGREEMENT` |  |
| `C01-0556` | ZAZI | p.64 r8 | 改 | `Quei.` | `Queí.` | Desatar. | Desatar. | p.74 r8 | `HIGH_AGREEMENT` |  |
| `C01-0557` | ZAZI | p.64 r9 | 粗 | `Çhpu. / Sue.` | `Çhpu. / Sne.` | Alquilar. | Alquilar. | p.74 r9 | `HIGH_AGREEMENT` |  |
| `C01-0558` | ZAZI | p.64 r10 | 幼 | `Iu.` | `Iu.` | Pequeño. Menudo. | Pequeno. / Menudo. | p.74 r10 | `HIGH_AGREEMENT` |  |
| `C01-0559` | ZAZI | p.64 r11 | 做 | `Cho.` | `Çho.` | Hazer. | Hazer. | p.74 r11 | `HIGH_AGREEMENT` |  |
| `C01-0560` | ZAZI | p.64 r12 | 剪 | `Chiem` | `Chien.` | Tiseras. | Tiseras. | p.74 r12 | `HIGH_AGREEMENT` |  |
| `C01-0561` | ZAZI | p.64 r13 | 硬 | `Teng` | `Teng.` | Duro. | Duro. | p.74 r13 | `HIGH_AGREEMENT` |  |
| `C01-0562` | ZAZI | p.64 r14 | 軟 | `Nui.` | `Nuí.` | Blando. | Blando. | p.74 r14 | `HIGH_AGREEMENT` |  |
| `C01-0563` | ZAZI | p.64 r15 | 直 | `Tít.` | `Tit.` | Derecho. | Derecho. | p.74 r15 | `HIGH_AGREEMENT` |  |
| `C01-0564` | ZAZI | p.64 r16 | 橫 | `Hue` | `Hue.` | Atravessar. | Atravessar. | p.74 r16 | `HIGH_AGREEMENT` |  |
| `C01-0565` | ZAZI | p.66 r1 | 正 | `Chiã.` | `Chía` | Derecho. | Derecho. | p.76 r1 | `HIGH_AGREEMENT` |  |
| `C01-0566` | ZAZI | p.66 r2 | 欹 | `Qhi.` | `Qhí.` | Al sesgo. | Al sesgo. | p.76 r2 | `HIGH_AGREEMENT` |  |
| `C01-0567` | ZAZI | p.66 r3 | 斜 | `Siat.` | `Síá.` | Al sesgo. | Al sesgo. | p.76 r3 | `HIGH_AGREEMENT` |  |
| `C01-0568` | ZAZI | p.66 r4 | 員 | `i.` | `i.` | Redondo. | Redondo. | p.76 r4 | `HIGH_AGREEMENT` |  |
| `C01-0569` | ZAZI | p.66 r5 | 方 | `Hong` | `Hong` | Cuadrado. | Cuadrado. | p.76 r5 | `HIGH_AGREEMENT` |  |
| `C01-0570` | ZAZI | p.66 r6 | 平 | `Pe.` | `Pe.` | Igual | Igual. | p.76 r6 | `HIGH_AGREEMENT` |  |
| `C01-0571` | ZAZI | p.66 r7 | 接 | `Chiap.` | `Chiap.` | Pegar. | Pegar. | p.76 r7 | `HIGH_AGREEMENT` |  |
| `C01-0572` | ZAZI | p.66 r8 | 補 | `Pou.` | `Pou.` | Remendar. | Remendar. | p.76 r8 | `HIGH_AGREEMENT` |  |
| `C01-0573` | ZAZI | p.66 r9 | 礪 | `Dei.` | `Deí.` | Limar. | Limar. | p.76 r9 | `HIGH_AGREEMENT` |  |
| `C01-0574` | ZAZI | p.66 r10 | 磨 | `Boa.` | `Boa.` | Amolar. | Amolar. | p.76 r10 | `HIGH_AGREEMENT` |  |
| `C01-0575` | ZAZI | p.66 r11 | 買 | `Bei.` | `Bei.` | Comprar. | Comprar. | p.76 r11 | `HIGH_AGREEMENT` |  |
| `C01-0576` | ZAZI | p.66 r12 | 賣 | `Bei.` | `Bei.` | Vender. | Vender. | p.76 r12 | `HIGH_AGREEMENT` |  |
| `C01-0577` | ZAZI | p.66 r13 | 有 | `U.` | `u.` | Tener. | Tener. | p.76 r13 | `HIGH_AGREEMENT` |  |
| `C01-0578` | ZAZI | p.66 r14 | 無 | `Bo.` | `Bo.` | No tener. | No tener. | p.76 r14 | `HIGH_AGREEMENT` |  |
| `C01-0579` | ZAZI | p.66 r15 | 不 | `M̃.` | `m̃.` | No | No. | p.76 r15 | `HIGH_AGREEMENT` |  |
| `C01-0580` | ZAZI | p.66 r16 | 愛 | `Ai.` | `Aí.` | Querer. | Querer. | p.76 r16 | `HIGH_AGREEMENT` |  |
| `C01-0581` | ZAZI | p.68 r1 | 不愛 | `m̃ ai.` | `m̃ aí.` | No quiero. | No quiero. | p.78 r1 | `HIGH_AGREEMENT` |  |
| `C01-0582` | ZAZI | p.68 r2 | 遠 | `Huí.` | `Hŭí.` | Lexos. | Lexos. | p.78 r2 | `HIGH_AGREEMENT` |  |
| `C01-0583` | ZAZI | p.68 r3 | 近 | `Quin.` | `Quin.` | Cerca. | Çerca. | p.78 r3 | `HIGH_AGREEMENT` |  |
| `C01-0584` | ZAZI | p.68 r4 | 深 | `Chim.` | `Chim.` | Hondo. | Hondo. | p.78 r4 | `HIGH_AGREEMENT` |  |
| `C01-0585` | ZAZI | p.68 r5 | 浅 | `Chin` | `Qhin.` | Baxio. | Baxio. | p.78 r5 | `HIGH_AGREEMENT` |  |
| `C01-0586` | ZAZI | p.68 r6 | 入 | `Tźip.` | `Tzíp.` | Entrar. | Entrar. | p.78 r6 | `HIGH_AGREEMENT` |  |
| `C01-0587` | ZAZI | p.68 r7 | 坐 | `Che.` | `Che.` | Lentar. | Lentar. | p.78 r7 | `HIGH_AGREEMENT` |  |
| `C01-0588` | ZAZI | p.68 r8 | 去 | `Qhu.` | `Qhu.` | Ir. | Ir. | p.78 r8 | `HIGH_AGREEMENT` |  |
| `C01-0589` | ZAZI | p.68 r9 | 来 | `Laí.` | `Laí.` | Venir. | Venir. | p.78 r9 | `HIGH_AGREEMENT` |  |
| `C01-0590` | ZAZI | p.68 r10 | 行 | `Qũa.` | `Qŭia.` | Passar. Ir. | Passar. / Ir. | p.78 r10 | `HIGH_AGREEMENT` |  |
| `C01-0591` | ZAZI | p.68 r11 | 乞 | `Qhit.` | `Qhít.` | Pedir. | Pedir. | p.78 r11 | `HIGH_AGREEMENT` |  |
| `C01-0592` | ZAZI | p.68 r12 | 借 | `Chio.` | `Chío.` | Prestar. | Prestar. | p.78 r12 | `HIGH_AGREEMENT` |  |
| `C01-0593` | ZAZI | p.68 r13 | 當 | `Tñg.` | `Tñg` | Prenda | Prenda. | p.78 r13 | `HIGH_AGREEMENT` |  |
| `C01-0594` | ZAZI | p.68 r14 | 討 | `Tho.` | `Tho.` | Pedir. | Pedir. | p.78 r14 | `HIGH_AGREEMENT` |  |
| `C01-0595` | ZAZI | p.68 r15 | 还 | `Hoan.` | `Hoan.` | Pagar. | Pagar. | p.78 r15 | `HIGH_AGREEMENT` |  |
| `C01-0596` | ZAZI | p.68 r16 | 寄 | `Quiá.` | `Quiá.` | Embiar. | Embiar. | p.78 r16 | `HIGH_AGREEMENT` |  |
| `C01-0597` | ZAZI | p.70 r1 | 送 | `Song.` | `Sang` | Presentar | Presentar. | p.80 r1 | `HIGH_AGREEMENT` |  |
| `C01-0598` | ZAZI | p.70 r2 | 請 | `Chĩa.` | `Chĩa.` | Combidar | Combidar. | p.80 r2 | `HIGH_AGREEMENT` |  |
| `C01-0599` | ZAZI | p.70 r3 | 尋 | `Chue` | `Chue.` | Buscar. | Buscar. | p.80 r3 | `HIGH_AGREEMENT` |  |
| `C01-0600` | ZAZI | p.70 r4 | 見 | `Qui.` | `Quí.` | Parecer. | Parecer. | p.80 r4 | `HIGH_AGREEMENT` |  |
| `C01-0601` | ZAZI | p.70 r5 | 聴 | `Thía.` | `Thía.` | Oir. | Oir. | p.80 r5 | `HIGH_AGREEMENT` |  |
| `C01-0602` | ZAZI | p.70 r6 | 識 | `Bat.` | `Bat.` | Saber. | Saber. | p.80 r6 | `HIGH_AGREEMENT` |  |
| `C01-0603` | ZAZI | p.70 r7 | 知 | `Chai.` | `Chaí.` | Saber | Saber. | p.80 r7 | `HIGH_AGREEMENT` |  |
| `C01-0604` | ZAZI | p.70 r8 | 恨 | `Hun.` | `Hun.` | Aborrecer. | Aborrecer. | p.80 r8 | `HIGH_AGREEMENT` |  |
| `C01-0605` | ZAZI | p.70 r9 | 切 | `Chee.` | `Chee.` |  |  | p.80 r9 | `HIGH_AGREEMENT` |  |
| `C01-0606` | ZAZI | p.70 r10 | 曉 | `Hiao.` | `Hiao.` | Percebir. | Percebir. | p.80 r10 | `HIGH_AGREEMENT` |  |
| `C01-0607` | ZAZI | p.70 r11 | 願 | `Goan.` | `Goan.` | Querer. | Querer. | p.80 r11 | `HIGH_AGREEMENT` |  |
| `C01-0608` | ZAZI | p.70 r12 | 搶 | `Chió.` | `Chío.` | Arrebatar. | Arrebatar. | p.80 r12 | `HIGH_AGREEMENT` |  |
| `C01-0609` | ZAZI | p.70 r13 | 騙 | `Phien.` | `P.hien.` | Engañar. | Engañar. | p.80 r13 | `HIGH_AGREEMENT` |  |
| `C01-0610` | ZAZI | p.70 r14 | 偷 | `Thau.` | `Thau.` | Hurtar. | Hurtar. | p.80 r14 | `HIGH_AGREEMENT` |  |
| `C01-0611` | ZAZI | p.70 r15 | 試 | `Chi.` | `Chi.` | Provar. | Provar. | p.80 r15 | `HIGH_AGREEMENT` |  |
| `C01-0612` | ZAZI | p.70 r16 | 呌 | `Quio.` | `Quío.` | Llamar | Llamar. | p.80 r16 | `HIGH_AGREEMENT` |  |
| `C01-0613` | ZAZI | p.72 r1 | 應 | `In.` | `In.` | Responder. | Responder. | p.82 r1 | `HIGH_AGREEMENT` |  |
| `C01-0614` | ZAZI | p.72 r2 | 傑 | `Quiee.` | `Quiee.` | Atravessar enel gallillo | Atravessar en el gallillo. | p.82 r2 | `HIGH_AGREEMENT` |  |
| `C01-0615` | ZAZI | p.72 r3 | 啼 | `Thí.` | `Thí.` | Llorar. | Llorar. | p.82 r3 | `HIGH_AGREEMENT` |  |
| `C01-0616` | ZAZI | p.72 r4 | 笑 | `Chió.` | `Chío.` | Reir. | Reir. | p.82 r4 | `HIGH_AGREEMENT` |  |
| `C01-0617` | ZAZI | p.72 r5 | 肥 | `Pui.` | `Puí.` | Gordo. | Gordo. | p.82 r5 | `HIGH_AGREEMENT` |  |
| `C01-0618` | ZAZI | p.72 r6 | 瘦 | `San.` | `San.` | Flaco. | Flaco. | p.82 r6 | `HIGH_AGREEMENT` |  |
| `C01-0619` | ZAZI | p.72 r7 | 病 | `Pee.` | `Pee.` | Enfermo. | Enfermo. | p.82 r7 | `HIGH_AGREEMENT` |  |
| `C01-0620` | ZAZI | p.72 r8 | 痛 | `Thiá.` | `Thiá.` | Doler. | Doler. | p.82 r8 | `HIGH_AGREEMENT` |  |
| `C01-0621` | ZAZI | p.72 r9 | 拆 | `Thia.` | `Thía.` | Romper. | Romper. | p.82 r9 | `HIGH_AGREEMENT` |  |
| `C01-0622` | ZAZI | p.72 r10 | 死 | `Si.` | `Sí.` | Morir. | Morir. | p.82 r10 | `HIGH_AGREEMENT` |  |
| `C01-0623` | ZAZI | p.72 r11 | 生 | `Se.` | `Se.` | Parir. | Parir. | p.82 r11 | `HIGH_AGREEMENT` |  |
| `C01-0624` | ZAZI | p.72 r12 | 葬 | `Chong` | `Chong.` | Enterrar. | Enterrar. | p.82 r12 | `HIGH_AGREEMENT` |  |
| `C01-0625` | ZAZI | p.72 r13 | 假 | `Quee.` | `Quee.` | Falso. | Falso. | p.82 r13 | `HIGH_AGREEMENT` |  |
| `C01-0626` | ZAZI | p.72 r14 | 真 | `Chin.` | `Chin.` | Verdad. | verdad. | p.82 r14 | `HIGH_AGREEMENT` |  |
| `C01-0627` | ZAZI | p.72 r15 | 丟 | `Tiu.` | `Tiu.` | Arrojar. | Arrojar. | p.82 r15 | `HIGH_AGREEMENT` |  |
| `C01-0628` | ZAZI | p.72 r16 | 擲 | `Cac.` | `Cac.` | Tirar | Tirar. | p.82 r16 | `HIGH_AGREEMENT` |  |
| `C01-0629` | ZAZI | p.74 r1 | 打 | `P.ha.` | `P.ha.` | Açotar. | Acotar. | p.84 r1 | `HIGH_AGREEMENT` |  |
| `C01-0630` | ZAZI | p.74 r2 | 教 | `Ca.` | `Ca.` | Enseñar | Enseñar. | p.84 r2 | `HIGH_AGREEMENT` |  |
| `C01-0631` | ZAZI | p.74 r3 | 學 | `O` | `O.` | Aprender. | Aprender. | p.84 r3 | `HIGH_AGREEMENT` |  |
| `C01-0632` | ZAZI | p.74 r4 | 讀 | `Tac.` | `Tac.` | Leer. | Leer. | p.84 r4 | `HIGH_AGREEMENT` |  |
| `C01-0633` | ZAZI | p.74 r5 | 冩 | `Sià.` | `Sià.` | Escrevir. | Escrevir. | p.84 r5 | `HIGH_AGREEMENT` |  |
| `C01-0634` | ZAZI | p.74 r6 | 記 | `Qui.` | `Quí.` | Acordarse | Acordarse. | p.84 r6 | `HIGH_AGREEMENT` |  |
| `C01-0635` | ZAZI | p.74 r7 | 認 | `Tzin.` | `Tzin.` | Conocer. Confessar. | Conocer. / Confessar. | p.84 r7 | `HIGH_AGREEMENT` |  |
| `C01-0636` | ZAZI | p.74 r8 | 拿 | `Diá.` | `Diá.` | Prender. | Prender. | p.84 r8 | `HIGH_AGREEMENT` |  |
| `C01-0637` | ZAZI | p.74 r9 | 拘 | `Qhu.` | `Qhu.` | Cepo. | Cepo. | p.84 r9 | `HIGH_AGREEMENT` |  |
| `C01-0638` | ZAZI | p.74 r10 | 走 | `Chau.` | `Chau.` | Huir. | Huir. | p.84 r10 | `HIGH_AGREEMENT` |  |
| `C01-0639` | ZAZI | p.74 r11 | 賒 | `Sia.` | `Sia.` | Fiar. | Fiar. | p.84 r11 | `HIGH_AGREEMENT` |  |
| `C01-0640` | ZAZI | p.74 r12 | 是 | `Si.` | `Sí.` | Si. | Sí. | p.84 r12 | `HIGH_AGREEMENT` |  |
| `C01-0641` | ZAZI | p.74 r13 | 非 | `m̃ si.` | `m̃, Si.` | No es. | No es. | p.84 r13 | `HIGH_AGREEMENT` |  |
| `C01-0642` | ZAZI | p.74 r14 | 可 | `Thang` | `Thang.` | Convenir. | Convenir. | p.84 r14 | `HIGH_AGREEMENT` |  |
| `C01-0643` | ZAZI | p.74 r15 | 不可 | `m̃ tang` | `m̃ tang.` | No es licito. | No es licito. | p.84 r15 | `HIGH_AGREEMENT` |  |
| `C01-0644` | ZAZI | p.74 r16 | 盡 | `Chin.` | `Chin.` | Acabar. | Acabar. | p.84 r16 | `HIGH_AGREEMENT` |  |
| `C01-0645` | ZAZI | p.76 r1 | 提來 | `The Lai.` | `The Lai.` | Traer. | Traer. | p.86 r1 | `HIGH_AGREEMENT` |  |
| `C01-0646` | ZAZI | p.76 r2 | 提去 | `The ghu` | `The ghu.` | llevar | llevar. | p.86 r2 | `HIGH_AGREEMENT` |  |
| `C01-0647` | ZAZI | p.76 r3 | 完了 | `Oan liao` | `Oan liao.` | Acabado ya | Acabado ya. | p.86 r3 | `HIGH_AGREEMENT` |  |
| `C01-0648` | ZAZI | p.76 r4 | 未完 | `Bue oan` | `Bue oan.` | No acabado. | No acabado. | p.86 r4 | `HIGH_AGREEMENT` |  |
| `C01-0649` | ZAZI | p.76 r5 | 正面 | `Chiã bin` | `Chí bin.` | haz | haz | p.86 r5 | `HIGH_AGREEMENT` |  |
| `C01-0650` | ZAZI | p.76 r6 | 到面 | `To bin` | `To bin.` | enues. | enues. | p.86 r6 | `HIGH_AGREEMENT` |  |
| `C01-0651` | ZAZI | p.76 r7 | 別面 | `Pat bin` | `Pat bin.` | Otra cara. | Otra cara. | p.86 r7 | `HIGH_AGREEMENT` |  |
| `C01-0652` | ZAZI | p.76 r8 | 只處 | `Chi te` | `Chí to.` | Aqui | Aquí. | p.86 r8 | `HIGH_AGREEMENT` |  |
| `C01-0653` | ZAZI | p.76 r9 | 許處 | `Hu te.` | `Hu te.` | Alla. | Alla. | p.86 r9 | `HIGH_AGREEMENT` |  |
| `C01-0654` | ZAZI | p.76 r10 | 値處 | `Tí te.` | `Tí te` | Do esta. | Do esta. | p.86 r10 | `HIGH_AGREEMENT` |  |
| `C01-0655` | ZAZI | p.76 r11 | 一樣 | `Cheg iõ.` | `Cheg iŏ` | Un modo. | Un modo. | p.86 r11 | `HIGH_AGREEMENT` |  |
| `C01-0656` | ZAZI | p.76 r12 | 別樣 | `Pat iõ` | `Pat iŏ.` | Otra manera | Otra manera. | p.86 r12 | `HIGH_AGREEMENT` |  |
| `C01-0657` | ZAZI | p.76 r13 | 平長 | `Pe tñg.` | `Pe tñg.` | Parejo. largo | Parejo. largo. | p.86 r13 | `HIGH_AGREEMENT` |  |
| `C01-0658` | ZAZI | p.76 r14 | 平短 | `Pe te.` | `Pe. te.` | igual. corto. | igual. corto. | p.86 r14 | `HIGH_AGREEMENT` |  |
| `C01-0659` | ZAZI | p.76 r15 | 平齊 | `Pee chei` | `Pee cheí` | Iguales. | Iguales. | p.86 r15 | `HIGH_AGREEMENT` |  |
| `C01-0660` | ZAZI | p.76 r16 | 平重 | `Pe. tang.` | `Pe tang.` | Igual peso | Igual peso. | p.86 r16 | `HIGH_AGREEMENT` |  |
| `C01-0661` | ZAZI | p.78 r1 | 平輕 | `Pee ghin.` | `Pee. ghin.` | Igual liviano | Igual. liviano. | p.88 r1 | `HIGH_AGREEMENT` |  |
| `C01-0662` | ZAZI | p.78 r2 | 平好 | `Pe ho` | `Pe ho.` | Tan bueno | Tan bueno. | p.88 r2 | `HIGH_AGREEMENT` |  |
| `C01-0663` | ZAZI | p.78 r3 | 平恠 | `Pe. ghiap.` | `Pe ghiap.` | Tan malo | Tan malo. | p.88 r3 | `HIGH_AGREEMENT` |  |
| `C01-0664` | ZAZI | p.78 r4 | 清氣 | `Cheng ghí` | `Cheng ghí.` | Limpio. | Limpio. | p.88 r4 | `HIGH_AGREEMENT` |  |
| `C01-0665` | ZAZI | p.78 r5 | 污濊 | `O ue` | `O ue.` | Suzio. | Suzio. | p.88 r5 | `HIGH_AGREEMENT` |  |
| `C01-0666` | ZAZI | p.78 r6 | 無用 | `Bo iong.` | `Bo iong.` | No es menester. | No es menester. | p.88 r6 | `HIGH_AGREEMENT` |  |
| `C01-0667` | ZAZI | p.78 r7 | 失錯 | `Sít cho.` | `Sít cho.` | Acaso | Acaso. | p.88 r7 | `HIGH_AGREEMENT` |  |
| `C01-0668` | ZAZI | p.78 r8 | 着吉 | `Tío quít` | `Tío quít.` | Enojarse | Enojarse. | p.88 r8 | `HIGH_AGREEMENT` |  |
| `C01-0669` | ZAZI | p.78 r9 | 莫吉 | `Bo [墨迹不明]` | `Bo quig.` | No es menester. | No es menester. | p.88 r9 | `ROM_DIVERGENCE` | W8-008 |
| `C01-0670` | ZAZI | p.78 r10 | 莫言 | `Bo ta` | `Bo ta.` | No hables | No hables. | p.88 r10 | `HIGH_AGREEMENT` |  |
| `C01-0671` | ZAZI | p.78 r11 | 多言 | `Chei oe` | `Cheí oe.` | Muchas palabras. | Muchas palabras. | p.88 r11 | `HIGH_AGREEMENT` |  |
| `C01-0672` | ZAZI | p.78 r12 | 白賊 | `Pee chat` | `Pee chat.` | Mentir. | Mentir, | p.88 r12 | `HIGH_AGREEMENT` |  |
| `C01-0673` | ZAZI | p.78 r13 | 正意 | `Chiã i.` | `Chía i.` | Verdad | Verdad. | p.88 r13 | `HIGH_AGREEMENT` |  |
| `C01-0674` | ZAZI | p.80 r1 | 騙尔 | `Phién lu.` | `P.hien lu.` | Engañô te | Engañó te | p.90 r1 | `HIGH_AGREEMENT` |  |
| `C01-0675` | ZAZI | p.80 r2 | 度尔 | `Thou lu.` | `Thou lu.` | Darte. | Dar te. | p.90 r2 | `HIGH_AGREEMENT` |  |
| `C01-0676` | ZAZI | p.80 r3 | 乞尔 | `Qhú lu.` | `Qhít lu.` | Para tí. | Para ti. | p.90 r3 | `HIGH_AGREEMENT` |  |
| `C01-0677` | ZAZI | p.80 r4 | 虧我 | `Qhú goa.` | `Qhuí goa.` | Sin culpa. | Sin culpa. | p.90 r4 | `HIGH_AGREEMENT` |  |
| `C01-0678` | ZAZI | p.80 r5 | 做惡 | `Cho oc.` | `Cho oc.` | Hazer mal. | Hazer mal. | p.90 r5 | `HIGH_AGREEMENT` |  |
| `C01-0679` | ZAZI | p.80 r6 | 敢 | `Ca.` | `Ca.` | Atreber se | Atrever se. | p.90 r6 | `HIGH_AGREEMENT` |  |
| `C01-0680` | ZAZI | p.80 r7 | 不敢 | `m̃ ca` | `m̃ ca` | No atreverse. | No a tre ver se. | p.90 r7 | `HIGH_AGREEMENT` |  |
| `C01-0681` | ZAZI | p.80 r8 | 定 | `Tia` | `Tía` | Seguro. | Seguro. | p.90 r8 | `HIGH_AGREEMENT` |  |
| `C01-0682` | ZAZI | p.80 r9 | 不定 | `m̃ tiá` | `m̃ tíá.` | No. Seguro. | No Seguro. | p.90 r9 | `HIGH_AGREEMENT` |  |
| `C01-0683` | ZAZI | p.80 r10 | 欺負 | `Qhí hu` | `Qhí hu.` | Agravio. | Agravio. | p.90 r10 | `HIGH_AGREEMENT` |  |
| `C01-0684` | ZAZI | p.80 r11 | 作主 | `Cho chu` | `Cho chu.` | Agente / Hazedor | Agente. Hazedor. | p.90 r11 | `HIGH_AGREEMENT` |  |
| `C01-0685` | ZAZI | p.80 r12 | 只個 | `Chí gue` | `Chí gue.` | Aqui. | Aquí. | p.90 r12 | `HIGH_AGREEMENT` |  |
| `C01-0686` | ZAZI | p.82 r1 | 許個 | `Hu gue.` | `Hu que.` | Aquel / Alli. | Aquel. Allí. | p.92 r1 | `HIGH_AGREEMENT` |  |
| `C01-0687` | ZAZI | p.82 r2 | 久長 | `Cu tũg.` | `Cu tng̃` | Dilacion de mucho tpo. | Dilacion de mucho tpó. | p.92 r2 | `HIGH_AGREEMENT` |  |
| `C01-0688` | ZAZI | p.82 r3 | 倏久 | `Siap cu.` | `Sias cu.` | Luego | Luego. | p.92 r3 | `HIGH_AGREEMENT` |  |
| `C01-0689` | ZAZI | p.82 r4 | 誰有 | `Chui. u.` | `Chui. u.` | Quien tiene? | Quien tiéne?* | p.92 r4 | `HIGH_AGREEMENT` |  |
| `C01-0690` | ZAZI | p.82 r5 | 伊有 | `í u.` | `I u.` | Aquel tiene. | Aquel tiene. | p.92 r5 | `HIGH_AGREEMENT` |  |
| `C01-0691` | ZAZI | p.82 r6 | 値人 | `Tí lang` | `Tí lang.` | Cual hᵉ.? | Cual* he? | p.92 r6 | `HIGH_AGREEMENT` |  |
| `C01-0692` | ZAZI | p.82 r7 | 問伊 | `Muí í.` | `Muí í.` | Preguntale. | Pregunto te. | p.92 r7 | `HIGH_AGREEMENT` |  |
| `C01-0693` | ZAZI | p.82 r8 | 快記 | `Beí quítit.` | `Beí quitír.` | Olvido. | Olvido. | p.92 r8 | `HIGH_AGREEMENT` |  |
| `C01-0694` | ZAZI | p.82 r9 | 會記 | `Eí quítí` | `Eí quitír.` | Acordarse | Acordar se. | p.92 r9 | `HIGH_AGREEMENT` |  |
| `C01-0695` | ZAZI | p.82 r10 | 行開 | `Quia Quí.` | `Quià cuí.` | Quitar | Quítar. | p.92 r10 | `HIGH_AGREEMENT` |  |
| `C01-0696` | ZAZI | p.82 r11 | 遮暗 | `Cha am.` | `Cha am.` | Lo q̃ quita la luz | Lo q̃ quíta la luz. | p.92 r11 | `HIGH_AGREEMENT` |  |
| `C01-0697` | ZAZI | p.82 r12 | 親浅 | `Chín che` | `Chín che.` | Hermoso. | Hermoso. | p.92 r12 | `HIGH_AGREEMENT` |  |
| `C01-0698` | ZAZI | p.84 r1 | 說話 | `Sue ue` | `Sue ne.` | Hablar. | Hablar. | p.94 r1 | `HIGH_AGREEMENT` |  |
| `C01-0699` | ZAZI | p.84 r2 | 唱曲 | `Chío quíeg` | `Chío quieg.` | Cantar. | Cantar. | p.94 r2 | `HIGH_AGREEMENT` |  |
| `C01-0700` | ZAZI | p.84 r3 | 讀書 | `Tac che` | `Tac che*` | Leer libro. | Leer libro. | p.94 r3 | `HIGH_AGREEMENT` |  |
| `C01-0701` | ZAZI | p.84 r4 | 寫字 | `Sa tzí.` | `+Sa tzí.` | Escrevir. | Escrevir. | p.94 r4 | `HIGH_AGREEMENT` |  |
| `C01-0702` | ZAZI | p.84 r5 | 議事 | `Gui su` | `Gui su.` | Concertar. | Concertar. | p.94 r5 | `HIGH_AGREEMENT` |  |
| `C01-0703` | ZAZI | p.84 r6 | 作數 | `Cho sáo.` | `Cho síao.` | Hazer escritura. | Hazer escritura. | p.94 r6 | `HIGH_AGREEMENT` |  |
| `C01-0704` | ZAZI | p.84 r7 | 有事 | `u su` | `u su.` | Aí negº. que hazer. | Ai neg.o que hazer. | p.94 r7 | `HIGH_AGREEMENT` |  |
| `C01-0705` | ZAZI | p.84 r8 | 無事 | `Bo su` | `Bo su.` | No aí que hazer. | No ai que hazer. | p.94 r8 | `HIGH_AGREEMENT` |  |
| `C01-0706` | ZAZI | p.84 r9 | 有理 | `u to dí` | `u to dí.` | Tener razon. | Tener razon. | p.94 r9 | `HIGH_AGREEMENT` |  |
| `C01-0707` | ZAZI | p.84 r10 | 無理 | `Bo to dí.` | `Bo to dí.` | No te. razon. | No t.e* razon. | p.94 r10 | `HIGH_AGREEMENT` |  |
| `C01-0708` | ZAZI | p.84 r11 | 有貨 | `u hue` | `u hue.` | Tener ropa | Tener ropa. | p.94 r11 | `HIGH_AGREEMENT` |  |
| `C01-0709` | ZAZI | p.84 r12 | 無貨 | `Bo hue` | `Bo hue.` | No haver ropa | No tener ropa. | p.94 r12 | `HIGH_AGREEMENT` |  |
| `C01-0710` | ZAZI | p.86 r1 | 放緊 | `Pan quín.` | `Pan quín.` | Apriessa | A priesa. | p.96 r1 | `HIGH_AGREEMENT` |  |
| `C01-0711` | ZAZI | p.86 r2 | 乜事 | `Mí su` | `Mí Su.` | Que cosa? / Porq̃? | Que cosa? Porq̃? | p.96 r2 | `HIGH_AGREEMENT` |  |
| `C01-0712` | ZAZI | p.86 r3 | 着驚 | `Tío guiá` | `Tío quía.` | Espantarse | Espantar se. | p.96 r3 | `HIGH_AGREEMENT` |  |
| `C01-0713` | ZAZI | p.86 r4 | 莫驚 | `Bo guiá` | `Bo quía.*` | No ayas miedo. | No ayas miedo. | p.96 r4 | `HIGH_AGREEMENT` |  |
| `C01-0714` | ZAZI | p.86 r5 | 今 | `Ta.` | `Ta.` | Agora. | Agora. | p.96 r5 | `HIGH_AGREEMENT` |  |
| `C01-0715` | ZAZI | p.86 r6 | 昨暮日 | `Cha Gou tzít.` | `Cha bou tzít.` | Ayer dias. | A yer dias. | p.96 r6 | `HIGH_AGREEMENT` |  |
| `C01-0716` | ZAZI | p.86 r7 | 明日 | `Bin toa tzít` | `Bín toa. tzít.` | Mañana. dias. | Mañana. Días. | p.96 r7 | `HIGH_AGREEMENT` |  |
| `C01-0717` | ZAZI | p.86 r8 | 明早 | `Bin toa cha` | `Bín toa cha.` | Por la mañana. | Por la mañana. | p.96 r8 | `HIGH_AGREEMENT` |  |
| `C01-0718` | ZAZI | p.86 r9 | 後日 | `Au tzít.` | `Au tzít.` | Pasado mañana. | Passado mañana. | p.96 r9 | `HIGH_AGREEMENT` |  |
| `C01-0719` | ZAZI | p.86 r10 | 今年 | `Quím ni.` | `Quín ní.` | Este año. / Ogaño. | Este año. Ogaño. | p.96 r10 | `HIGH_AGREEMENT` |  |
| `C01-0720` | ZAZI | p.86 r11 | 明年 | `Mee ní.` | `Mee ní.` | El año que viene. | El año que viene. | p.96 r11 | `HIGH_AGREEMENT` |  |
| `C01-0721` | ZAZI | p.86 r12 | 舊年 | `Cu ní.` | `Cu ní.` | Antaño. | Antaño. | p.96 r12 | `HIGH_AGREEMENT` |  |
| `C01-0722` | ZAZI | p.88 r1 | 値時来 | `Tí cí Laí` | `Tí cí lou.` | Cuando viene? | Quando viene? | p.98 r1 | `HIGH_AGREEMENT` |  |
| `C01-0723` | ZAZI | p.88 r2 | 値時去 | `Tí cí qhu` | `Ti cí qhu.` | Cuando va. | Cuando va. | p.98 r2 | `HIGH_AGREEMENT` |  |
| `C01-0724` | ZAZI | p.88 r3 | 値時到 | `Tí cí cau` | `Ti cí cau.` | Cuando llego. | *Cuando llego. | p.98 r3 | `HIGH_AGREEMENT` |  |
| `C01-0725` | ZAZI | p.88 r4 | 値處有 | `Tí te u.` | `Tí te u.` | Donde ai? / tiene? / sta? | Dónde ai? tiene? esta? | p.98 r4 | `HIGH_AGREEMENT` |  |
| `C01-0726` | ZAZI | p.88 r5 | 値處討 | `Tí te to` | `Tí te to.` | Donde pide? | Donde pide? | p.98 r5 | `HIGH_AGREEMENT` |  |
| `C01-0727` | ZAZI | p.88 r6 | 幾多錢 | `Zoa cheí chí.` | `Zoa cheí chi.` | Cuantos tostones? | *Cuantos tostones? | p.98 r6 | `HIGH_AGREEMENT` |  |
| `C01-0728` | ZAZI | p.88 r7 | 莫疑我 | `Bo gií goa` | `Bo gií goa.` | No sospeche en mi. | No sospeche en mí. | p.98 r7 | `HIGH_AGREEMENT` |  |
| `C01-0729` | ZAZI | p.88 r8 | 共我無干 | `Cang goa Bo can.` | `Cang goa Bo can.` | A mí no se me da. / Que se me da a mi? | A mí no se me da. Que se me da a mí? | p.98 r8 | `HIGH_AGREEMENT` |  |
| `C01-0730` | ZAZI | p.88 r9 | 共你無干 | `Cang lu Bo can.` | `Çang lu bo can.` | Que se te da a ti? | Que se te da a tí? | p.98 r9 | `HIGH_AGREEMENT` |  |
| `C01-0731` | ZAZI | p.88 r10 | 不在厝 | `m̃ ti chu.` | `M̃ tu chu.` | No sta en casa. | No esta en casa. | p.98 r10 | `HIGH_AGREEMENT` |  |
| `C01-0732` | ZAZI | p.88 r11 | 値人有 | `Tí lang u.` | `Tí lang u.` | Cual hᵉ tiene? | *Cual he tiene? | p.98 r11 | `HIGH_AGREEMENT` |  |
| `C01-0733` | ZAZI | p.88 r12 | 久長我袂記得 | `Cu tũg. goa beí quí tit.` | `Cu tng̃. goa beí quítir.` | Mucho a yo ya no me acuerdo. | Mucho a yo. ya no me acuerdo. | p.98 r12 | `HIGH_AGREEMENT` |  |
| `C01-0734` | CONV | p.90 r1 | 照只樣做 | `Chiao chí iõ cho` | `Chiao chí. iõ cho.` | Semejante a este modo forma traça hazer. | Semejante a este modo forma traça haras. | p.100 r1 | `HIGH_AGREEMENT` |  |
| `C01-0735` | CONV | p.90 r2 | 無主意 | `Bo Chu í` | `Bo chu Í.` | No tiene Gana | No tiene Gana. | p.100 r2 | `HIGH_AGREEMENT` |  |
| `C01-0736` | CONV | p.90 r3 | 起動你共我說 | `Qhí tang lu cang goa sue` | `Qhí tang lu cang goa sue.` | Suplico te a mí hables. | Suplíco te a mí me hables. | p.100 r3 | `HIGH_AGREEMENT` |  |
| `C01-0737` | CONV | p.90 r4 | 阮處有只例 | `Goan the u ché dí` | `Goan the u che dí.` | Nro pueblo tiene sta Costumbre, | Nro pueblo tiene* esta costumbre. | p.100 r4 | `HIGH_AGREEMENT` |  |
| `C01-0738` | CONV | p.90 r5 | 久長不見 | `Cu tũg m̃ quí.` | `Cu tng̃ m̃ quí.` | Mucho a tpo a no parece | Mucho a. Dias a. No parece. | p.100 r5 | `HIGH_AGREEMENT` |  |
| `C01-0739` | CONV | p.90 r6 | 尔要幾日用 | `Lu aí cuí tzít íong.` | `Lu aí cuí tzít íong.` | Tu qeres qtº días menester / Que dias lo abra menester? | Tu qeres qtos días menester. Que dias lo abra menester? | p.100 r6 | `HIGH_AGREEMENT` |  |
| `C01-0740` | CONV | p.92 r1 | 我爲尔 | `Goa uí lu.` | `Goa uí lu.` | Yo ayudare a tí. | yo ayudare atí. | p.102 r1 | `HIGH_AGREEMENT` |  |
| `C01-0741` | CONV | p.92 r2 | 是實 | `Sí sít` | `Sí sít` |  |  | p.102 r2 | `HIGH_AGREEMENT` |  |
| `C01-0742` | CONV | p.92 r3 | 我作成尔 | `Goa chog síng lu` | `Goa chog síng lu` | Yo faborecer. | yo faborecer. | p.102 r3 | `HIGH_AGREEMENT` |  |
| `C01-0743` | CONV | p.92 r4 | 尔作成我 | `Lu çhog seng goa` | `Lu çhog seng goa` | faborecer. | faborecer. | p.102 r4 | `HIGH_AGREEMENT` |  |
| `C01-0744` | CONV | p.92 r5 | 只個呌是乜名 | `Chí gue quío cí mí mía?` | `Chí gue guío u mí mía?` |  |  | p.102 r5 | `HIGH_AGREEMENT` |  |
| `C01-0745` | CONV | p.92 r6 | 尔要若干工錢 | `Lu aí zoa cheí cang chí` | `Lu aí Zoa cheí cang chí` | Soldada / Salario. | Soldada salario. | p.102 r6 | `HIGH_AGREEMENT` |  |
| `C01-0746` | CONV | p.92 r7 | 尔爱亦不 | `Lu aí a m̃` | `Lu aí a m̃` |  |  | p.102 r7 | `HIGH_AGREEMENT` |  |
| `C01-0747` | CONV | p.94 r1 | 我無閒 | `Goa bo íng.` | `Goa bo íng.` | Ocupado. / No Ocíoso. | Ocupado. No ócioso. | p.104 r1 | `HIGH_AGREEMENT` |  |
| `C01-0748` | CONV | p.94 r2 | 你做不好 | `Lu cho m̃ ho` | `Lu cho m̃ ho` |  |  | p.104 r2 | `HIGH_AGREEMENT` |  |
| `C01-0749` | CONV | p.94 r3 | 我不要 | `Goa m̃ aí.` | `Goa m̃ aí.` |  |  | p.104 r3 | `HIGH_AGREEMENT` |  |
| `C01-0750` | CONV | p.94 r4 | 是誰爱 | `Sí chúi aí.` | `Sí chú aí.` |  |  | p.104 r4 | `HIGH_AGREEMENT` |  |
| `C01-0751` | CONV | p.94 r5 | 値人个 | `Tí lang gue` | `Tí lang gue` | Cuyo | Cuyo | p.104 r5 | `HIGH_AGREEMENT` |  |
| `C01-0752` | CONV | p.94 r6 | 我共你思量 | `Goa cang lu su nió` | `Goa cang lu su nío` | Concertar | Concertar. | p.104 r6 | `HIGH_AGREEMENT` |  |
| `C01-0753` | CONV | p.94 r7 | 你做那不好着賠我 | `Lu cho na m̃ ho. tío phue goa` | `Lu cho na m̃ ho. lú phue goa` | Pagar. | Pagar. | p.104 r7 | `HIGH_AGREEMENT` |  |
| `C01-0754` | CONV | p.94 r8 | 我共尔買 | `Goa cang lu beí.` | `Goa cang lu beí.` | Comprar. | Comprar. | p.104 r8 | `HIGH_AGREEMENT` |  |
| `C01-0755` | CONV | p.96 r1 | 你有亦無 | `Lu u a bo` | `Lu u a bo` |  |  | p.106 r1 | `HIGH_AGREEMENT` |  |
| `C01-0756` | CONV | p.96 r2 | 那無你爲我尋 | `Na bo lu uí goa chue` | `Na bo lu uí goa. chue` | si no tienes tu Ayudame Buscalo. | Si no tienes tu Ayudame. Buscalo. | p.106 r2 | `HIGH_AGREEMENT` |  |
| `C01-0757` | CONV | p.96 r3 | 只個不好 | `Chí gue m̃ ho` | `Chí gue m̃ ho` |  |  | p.106 r3 | `HIGH_AGREEMENT` |  |
| `C01-0758` | CONV | p.96 r4 | 你提去还伊 | `Lu the qhu huan í` | `Lu the qhu huan í` | Lleva / bolver. | Lleva bolver. | p.106 r4 | `HIGH_AGREEMENT` |  |
| `C01-0759` | CONV | p.96 r5 | 你爱便爲伊不爱就罷 | `Lu aí pí uí í m̃ aí chíu sua` | `Lu aí pí uí í m̃ aí chíu sua` | faborecer aquel si no quieres dexalo. | faborecer aquel si no quieres dexa lo. | p.106 r5 | `HIGH_AGREEMENT` |  |
| `C01-0760` | CONV | p.98 r1 | 你呾話無道理我不爱聽尔 | `Lu ta ue bo to dí goa m̃ aí tía lu` | `Lu ta ue bo to dí goa m̃ aí ha lu.` |  |  | p.108 r1 | `HIGH_AGREEMENT` |  |
| `C01-0761` | CONV | p.98 r2 | 限幾日 | `An cuí tzít.` | `An cuí tzít.` | Por | Por | p.108 r2 | `HIGH_AGREEMENT` |  |
| `C01-0762` | CONV | p.98 r3 | 你来只處有若干久 | `Lu laí chí te u Zoa cu.` | `Lu laí chí te u Zoa cu?` | Cuanto a? | Cuanto a? | p.108 r3 | `HIGH_AGREEMENT` |  |
| `C01-0763` | CONV | p.98 r4 | 尔要値時去 | `Lu aí tí cí qhu` | `Lu aí tí cí qhu` |  |  | p.108 r4 | `HIGH_AGREEMENT` |  |
| `C01-0764` | CONV | p.98 r5 | 人着怕法度不可做惡 | `lang tió pha huat thou m̃ tang cho qhíap` | `Lang tío pha huar thou m̃ tang cho qhíap` | Temer Castigo. | Temer Castígo. | p.108 r5 | `HIGH_AGREEMENT` |  |
| `C01-0765` | CONV | p.100 r1 | 你即久安落不 | `lu chía cu uã lo m̃.` | `Lu chía cu uă lo m̃.` | Aora como sta? | Aora como esta? | p.110 r1 | `HIGH_AGREEMENT` |  |
| `C01-0766` | CONV | p.100 r2 | 我呾是實 | `Goa ta sí sít` | `Goa ta sí sít` |  |  | p.110 r2 | `HIGH_AGREEMENT` |  |
| `C01-0767` | CONV | p.100 r3 | 我不騙尔 | `Goa m̃ phien lu.` | `Goa m̃ phien lu.` | engaño. | engaño | p.110 r3 | `HIGH_AGREEMENT` |  |
| `C01-0768` | CONV | p.100 r4 | 去亦未 | `Chu a bue` | `Qhu a bue` |  |  | p.110 r4 | `HIGH_AGREEMENT` |  |
| `C01-0769` | CONV | p.100 r5 | 来亦未 | `Laí a bue` | `Laí a bue` |  |  | p.110 r5 | `HIGH_AGREEMENT` |  |
| `C01-0770` | CONV | p.100 r6 | 好亦未 | `Ho a bue` | `Ho a bue` |  |  | p.110 r6 | `HIGH_AGREEMENT` |  |
| `C01-0771` | CONV | p.100 r7 | 能可好亦袂 | `Eí qha ho a beí` | `Eí qha ho a beí` |  |  | p.110 r7 | `HIGH_AGREEMENT` |  |
| `C01-0772` | CONV | p.102 r1 | 思量價 | `Su nío quíe` | `Su nío quíe` | Concertar precío. | Concertar precio. | p.112 r1 | `HIGH_AGREEMENT` |  |
| `C01-0773` | CONV | p.102 r2 | 不値 | `M̃ tat.` | `M̃ tar.` | No Vale | No vale. | p.112 r2 | `HIGH_AGREEMENT` |  |
| `C01-0774` | CONV | p.102 r3 | 到重 | `Cau tang.` | `Cau tang.` | Llega al peso. | llega al peso. | p.112 r3 | `HIGH_AGREEMENT` |  |
| `C01-0775` | CONV | p.102 r4 | 不到重 | `m̃ cau tang` | `m̃ cau tang.` | No llega alpeso. | No llega al peso. | p.112 r4 | `HIGH_AGREEMENT` |  |
| `C01-0776` | CONV | p.102 r5 | 報餉 | `Po hiang.` | `Po hiang.` | Pagar registro. / pagar registro. | Pagar registro. Pagar registro. | p.112 r5 | `HIGH_AGREEMENT` |  |
| `C01-0777` | CONV | p.102 r6 | 漏餉 | `Lau hiang` | `Lau hiang.` | Defrauda al regístro. | Depanda (fr) al registro. | p.112 r6 | `HIGH_AGREEMENT` |  |
| `C01-0778` | CONV | p.102 r7 | 抽分 | `Tiu hun.` | `Tiu hun.` | Alcavala | Al ca va la. | p.112 r7 | `HIGH_AGREEMENT` |  |
| `C01-0779` | CONV | p.102 r8 | 尔共伊呾 | `lu cang í ta` | `Lu cang í ta.` |  |  | p.112 r8 | `HIGH_AGREEMENT` |  |
| `C01-0780` | CONV | p.102 r9 | 足實呾 | `Chíog sít. ta.` | `Chíog sít ta.` | Verdad. | Verdad. | p.112 r9 | `HIGH_AGREEMENT` |  |
| `C01-0781` | CONV | p.104 r1 | 人共我說我不知 | `Lang cang goa sue goa m̃ chaí` | `Lang cang goa sue goa m̃ chaí` | hombre con mí habra mí no sabío | hombre con mí* habra y mí no sabio | p.114 r1 | `HIGH_AGREEMENT` |  |
| `C01-0782` | CONV | p.104 r2 | 尔莫諍 | `lu bo chee` | `Lu bo chee.` | tu no Negar. | tu no Negar. | p.114 r2 | `HIGH_AGREEMENT` |  |
| `C01-0783` | CONV | p.104 r3 | 尔那諍人要絞尔 | `lu na che lang bue cá lu.` | `Lu na che lang bue ca lu.` | Tu si niegas y ombre no dar tormᵗᵒ. | tu si niegas y ombre no dartormto. | p.114 r3 | `HIGH_AGREEMENT` |  |
| `C01-0784` | CONV | p.104 r4 | 尔着認 | `lu tió tzín.` | `Lu hó tzín.` |  |  | p.114 r4 | `HIGH_AGREEMENT` |  |
| `C01-0785` | CONV | p.104 r5 | 打皮鞭迎街 | `Pha phue pí gía queí.` | `Pha phue pí gua queí.` | Açotar por las calles | Açotar por las calles. | p.114 r5 | `HIGH_AGREEMENT` |  |
| `C01-0786` | CONV | p.104 r6 | 嘱付尔 | `Chíog hu lu.` | `Chíog hu lu.` | Testamento. | Testamento. | p.114 r6 | `HIGH_AGREEMENT` |  |
| `C01-0787` | CONV | p.106 r1 | 我親過尔手尔夭諍 | `Goa chín cue lu chíu lu yao ché` | `Goa chín cue lu *chín lu yao che` | yo te lo entregue y tu lo niegas. | yo te lo entregue y tu lo nigas. | p.116 r1 | `HIGH_AGREEMENT` |  |
| `C01-0788` | CONV | p.106 r2 | 是我親目看見 | `Sí goa chín vac cõa qhí.` | `Sí goa chín vac cŏa qhí.` | yo lo vi por mis ojos. | yo lo vi por mis ojos. | p.116 r2 | `HIGH_AGREEMENT` |  |
| `C01-0789` | CONV | p.106 r3 | 尔夭不認 | `lu yao m̃ tzín.` | `Lu yao m̃ tzín.` | Quíeres. | Quieres. | p.116 r3 | `HIGH_AGREEMENT` |  |
| `C01-0790` | CONV | p.106 r4 | 尔看是乜 | `lu qhõa. sí mi.` | `Lu qhŏ sí mi.` | tu vi q̃ cosa. | tu vi q̃ cosa. | p.116 r4 | `HIGH_AGREEMENT` |  |
| `C01-0791` | CONV | p.106 r5 | 来我共你說 | `Laí goa cang lu sue` | `Laí goa cang lu sue.` | uenga yo con tu habra. | venga yo con tu habra. | p.116 r5 | `HIGH_AGREEMENT` |  |
| `C01-0792` | CONV | p.108 r1 | 憶着 | `It tió.` | `It ho.` | Acordarse | Acordar se. | p.118 r1 | `HIGH_AGREEMENT` |  |
| `C01-0793` | CONV | p.108 r2 | 今即 | `Tã chia.` | `Tă chia.` | Aora | A o ra. | p.118 r2 | `HIGH_AGREEMENT` |  |
| `C01-0794` | CONV | p.108 r3 | 早間 | `Çha cam.` | `Çha can.` | Esta mañana | Esta mañana. | p.118 r3 | `HIGH_AGREEMENT` |  |
| `C01-0795` | CONV | p.108 r4 | 昨晚 | `Cha huí` | `Cha hŭí` | Ayer tarde. | Ayer tarde. | p.118 r4 | `HIGH_AGREEMENT` |  |
| `C01-0796` | CONV | p.108 r5 | 黄昏 | `Me hũí` | `Me hŭí.` | Esta noche. | Esta noche. | p.118 r5 | `HIGH_AGREEMENT` |  |
| `C01-0797` | CONV | p.108 r6 | 昨日黄昏 | `Chabou tzít me hũí.` | `Chabou tzít me hŭí.*` | Anoche. | A noche. | p.118 r6 | `HIGH_AGREEMENT` |  |
| `C01-0798` | CONV | p.108 r7 | 明日 | `Bintoa tzít.` | `Bíntoa tzít.` | Mañana | Mañana. | p.118 r7 | `HIGH_AGREEMENT` |  |
| `C01-0799` | CONV | p.108 r8 | 翌午 | `Binhua tzit tau.` | `Bínhua tzít tau.` | mañana a medío dia. | Mañana a medío dia. | p.118 r8 | `HIGH_AGREEMENT` |  |
| `C01-0800` | CONV | p.108 r9 | 翌晚 | `Binhua me hũí` | `Bïnhua me hŭí` | mañana en la noche. | Mañana en la noche. | p.118 r9 | `HIGH_AGREEMENT` |  |
| `C01-0801` | CONV | p.110 r1 | 昨日 | `Chabou tzít.` | `Chabou tzit.` | Ayer. días. | Ayer dias. | p.120 r1 | `HIGH_AGREEMENT` |  |
| `C01-0802` | CONV | p.110 r2 | 光 | `Cuí.` | `Cuí.` | Claro. | Claro. | p.120 r2 | `HIGH_AGREEMENT` |  |
| `C01-0803` | CONV | p.110 r3 | 暗 | `Am` | `Am.` | escuro. | escuro. | p.120 r3 | `HIGH_AGREEMENT` |  |
| `C01-0804` | CONV | p.110 r4 | 展火 | `Tíam hue` | `Tiam hue.` | Encender | Encender | p.120 r4 | `HIGH_AGREEMENT` |  |
| `C01-0805` | CONV | p.110 r5 | 光棍 | `Cong cun.` | `Lang cun.` | Vellaco. | vellaco. | p.120 r5 | `HIGH_AGREEMENT` |  |
| `C01-0806` | CONV | p.110 r6 | 冒認 | `Mo tzín.` | `Mo tzín.` | Desagrade | Desagrade. | p.120 r6 | `HIGH_AGREEMENT` |  |
| `C01-0807` | CONV | p.110 r7 | 攪擾 | `Cuíau Tíau` | `Quian Zíau.` | estoruar. | ostornar. | p.120 r7 | `ROM_DIVERGENCE` |  |
| `C01-0808` | CONV | p.110 r8 | 的實 | `Tec sít` | `Tec sít` | Verdad. | Verdad. | p.120 r8 | `HIGH_AGREEMENT` |  |
| `C01-0809` | CONV | p.110 r9 | 方便 | `Hong. piên.` | `Hong. píen.` | Liberal. | liberal. | p.120 r9 | `HIGH_AGREEMENT` |  |
| `C01-0810` | CONV | p.110 r10 | 哮 | `He.` | `He` | Asma. | Asma. | p.120 r10 | `HIGH_AGREEMENT` | W8-009 |
| `C01-0811` | CONV | p.110 r11 | 喝 | `Coa.` | `Coa.` | Sed. | Sed. | p.120 r11 | `HIGH_AGREEMENT` |  |
| `C01-0812` | CONV | p.112 r1 | 咳嗽 | `Pom` | `Pom` | Mascar. | Mascar. | p.122 r1 | `HIGH_AGREEMENT` | W8-003 |
| `C01-0813` | CONV | p.112 r2 | 喘 | `Chuan.` | `Chúan.*` | Açezar. | Açetar. | p.122 r2 | `HIGH_AGREEMENT` |  |
| `C01-0814` | CONV | p.112 r3 | 吐 | `Thou.` | `Thou.` | Bomítar. | Bomítar. | p.122 r3 | `HIGH_AGREEMENT` |  |
| `C01-0815` | CONV | p.112 r4 | 吞 | `Thum` | `Thun.` | Tragar. | Tragar. | p.122 r4 | `HIGH_AGREEMENT` |  |
| `C01-0816` | CONV | p.112 r5 | 食 | `Chia.` | `Chía.` | Comer | Comer. | p.122 r5 | `HIGH_AGREEMENT` |  |
| `C01-0817` | CONV | p.112 r6 | 嘔 | `Au` | `Au.` | Bomítar. | Bomítar. | p.122 r6 | `HIGH_AGREEMENT` |  |
| `C01-0818` | CONV | p.112 r7 | 有攢錢 | `U than chi.` | `u than chi.` | Ganar. | Ganar. | p.122 r7 | `HIGH_AGREEMENT` |  |
| `C01-0819` | CONV | p.112 r8 | 無攢錢 | `Bo than chí.` | `Bo than chí.` | Ganar | Ganar. | p.122 r8 | `HIGH_AGREEMENT` |  |
| `C01-0820` | CONV | p.112 r9 | 餂本 | `Sí pun.` | `Sí pun.` | Perdido mercader. | Perdído mercader. | p.122 r9 | `HIGH_AGREEMENT` |  |
| `C01-0821` | CONV | p.112 r10 | 凸凹 | `Thap lap.` | `Thap lap.` |  |  | p.122 r10 | `HIGH_AGREEMENT` |  |
| `C01-0822` | CONV | p.112 r11 | 洗面 | `Seí bín` | `Seí bín` | Labar cara | lavar cara. | p.122 r11 | `HIGH_AGREEMENT` |  |
| `C01-0823` | CONV | p.112 r12 | 沐浴 | `Seí ec` | `Seí ec` | Bañar. | Bañar. | p.122 r12 | `HIGH_AGREEMENT` |  |
| `C01-0824` | CONV | p.114 r1 | 勤心 | `Chin sim` | `Qhín sim` | Acude al coraçon. | Acude al coraçon. | p.124 r1 | `HIGH_AGREEMENT` |  |
| `C01-0825` | CONV | p.114 r2 | 專心 | `Chuan cim.` | `Chúan+ cím.` | Adorar. Corçon. | Adorar. Corçon. | p.124 r2 | `HIGH_AGREEMENT` |  |
| `C01-0826` | CONV | p.114 r3 | 懶惰 | `Lan to` | `Can to.` |  |  | p.124 r3 | `HIGH_AGREEMENT` |  |
| `C01-0827` | CONV | p.114 r4 | 放肆 | `Hong su` | `Hong su` | Vellaco. | Vellaco. | p.124 r4 | `HIGH_AGREEMENT` |  |
| `C01-0828` | CONV | p.114 r5 | 尋来我看 | `Chue laí goa qhoa` | `Laí goa qhoa.` | Buscar. uenga yo uer | venga yo uer | p.124 r6 | `HIGH_AGREEMENT` |  |
| `C01-0829` | CONV | p.114 r6 | 不可瞞我 | `m̃ than moa goa` | `M̃ than moa goa` | no puede. Engañar. mí. | no duede.* Engañar. mí. | p.124 r7 | `HIGH_AGREEMENT` |  |
| `C01-0830` | CONV | p.114 r7 | 逃避 | `To cíam.` | `To phía` | Esconderse | Esconder. se | p.124 r8 | `ROM_DIVERGENCE` |  |
| `C01-0831` | CONV | p.114 r8 | 窩藏 | `O chong` | `On chong` | Guardar. | Guardar. | p.124 r9 | `HIGH_AGREEMENT` |  |
| `C01-0832` | CONV | p.114 r9 | 誣賴 | `Bo nai.` | `Bo naí.` | Hazer. | Hazer. | p.124 r10 | `HIGH_AGREEMENT` |  |
| `C01-0833` | CONV | p.116 r1 | 糴 | `Tía bi.` | `Tia bí.` | Comprar arroz. | Comprar arroz | p.126 r1 | `HIGH_AGREEMENT` |  |
| `C01-0834` | CONV | p.116 r2 | 糶 | `Thío. bi.` | `Thío. bí.` | Vender arroz | Vender arroz | p.126 r2 | `HIGH_AGREEMENT` |  |
| `C01-0835` | CONV | p.116 r3 | 僱 | `Cou.` | `Cou.` | Salariar. | Salariar. | p.126 r3 | `HIGH_AGREEMENT` |  |
| `C01-0836` | CONV | p.116 r4 | 倩 | `Çhaía.` | `Çaía.` | Tocar. / palpar. | Tocar. palpar. | p.126 r4 | `HIGH_AGREEMENT` |  |
| `C01-0837` | CONV | p.116 r5 | 搶 | `Chio.` | `Chio.` | Tomar violenter. | Tomar violenter. | p.126 r5 | `HIGH_AGREEMENT` |  |
| `C01-0838` | CONV | p.116 r6 | 奪 | `Te.` | `Te.` | Arrebatar. | Arrebatar. | p.126 r6 | `HIGH_AGREEMENT` |  |
| `C01-0839` | CONV | p.116 r7 | 証見 | `Chín qui.` | `Chín quí.` | Testigo. | Testigo. | p.126 r7 | `HIGH_AGREEMENT` |  |
| `C01-0840` | CONV | p.116 r8 | 織布 | `Chít pou.` | `Chít pou.` | Texer manta. | Texer manta. | p.126 r8 | `HIGH_AGREEMENT` |  |
| `C01-0841` | CONV | p.116 r9 | 咀呪 | `Chíu choa.` | `Chíu choa.` | Jurar. | Jurar. | p.126 r9 | `HIGH_AGREEMENT` |  |
| `C01-0842` | CONV | p.116 r10 | 輸 | `Su` | `Su` | Porfar. | Porfíar. | p.126 r10 | `HIGH_AGREEMENT` |  |
| `C01-0843` | CONV | p.116 r11 | 贏 | `Iã.` | `Iă.` | Ganar. | Ganar. | p.126 r11 | `HIGH_AGREEMENT` |  |
| `C01-0844` | CONV | p.116 r12 | 狡詐 | `Cau che` | `Cau che` | Mezquino. | Mezquíno. | p.126 r12 | `HIGH_AGREEMENT` |  |
| `C01-0845` | CONV | p.116 r13 | 朴實 | `Po sit.` | `Po sit.` | Credito. | Que* dito. | p.126 r13 | `HIGH_AGREEMENT` |  |
| `C01-0846` | CONV | p.118 r1 | 跪 | `Cuí.` | `Cuí.` | De rudillas. | De rudíllas. | p.128 r1 | `HIGH_AGREEMENT` |  |
| `C01-0847` | CONV | p.118 r2 | 立 | `Qhia.` | `Qhía` | Levantar. / Enhestar. | Leuantar. Enhiestar. | p.128 r2 | `HIGH_AGREEMENT` |  |
| `C01-0848` | CONV | p.118 r3 | 梳粧 | `Sei chũng.` | `Seí chng̃` | Vestirse. | Vestírse. | p.128 r3 | `HIGH_AGREEMENT` |  |
| `C01-0849` | CONV | p.118 r4 | 描畫 | `Bau oe` | `Bau oe` | Pintar. | Pintar. | p.128 r4 | `HIGH_AGREEMENT` |  |
| `C01-0850` | CONV | p.118 r5 | 賞 | `Sío.` | `Sió.` | Dar Barato en juego. | Par Barato enprego. | p.128 r5 | `HIGH_AGREEMENT` |  |
| `C01-0851` | CONV | p.118 r6 | 罰 | `Huar.` | `Huar.` | Pena. | Pena. | p.128 r6 | `HIGH_AGREEMENT` |  |
| `C01-0852` | CONV | p.118 r7 | 盤纏 | `Poa tĩ.` | `Pŏa tĭ.` | Matalotaje. / viatico. / Bastimento. | Matalotaje. Víatico. Bastímento. | p.128 r7 | `HIGH_AGREEMENT` |  |
| `C01-0853` | CONV | p.118 r8 | 染烏 | `Ní ou` | `Ní ou` | Teñir negro. | Teñír* negro. | p.128 r8 | `HIGH_AGREEMENT` |  |
| `C01-0854` | CONV | p.118 r9 | 漂白 | `Phío pe` | `Phío pe` | Blanq̃ar manta. | Blanq̃ar manta. | p.128 r9 | `HIGH_AGREEMENT` |  |
| `C01-0855` | CONV | p.118 r10 | 看耳 | `Choa hi.` | `Qhoa hí.` |  |  | p.128 r10 | `HIGH_AGREEMENT` |  |
| `C01-0856` | CONV | p.118 r11 | 剃頭 | `Phai thau` | `Phaí thau` | Peinar. | Peinar. | p.128 r11 | `HIGH_AGREEMENT` |  |
| `C01-0857` | CONV | p.118 r12 | 鑄銅 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0858` | ZAZI | — |  | — | `Chue*` | — | Buscar. | p.124 r5 | `BNF_ONLY` |  |
| `C01-0859` | CONV | p.120 r1 | 打鉄 | `Pha thí` | `Pha thí` | Herrero. | Herrero. | p.130 r1 | `HIGH_AGREEMENT` |  |
| `C01-0860` | CONV | p.120 r2 | 打鼓 | `Pha cou` | `Pha cou` | Tocar atabal | Tocar atabal. | p.130 r2 | `HIGH_AGREEMENT` |  |
| `C01-0861` | CONV | p.120 r3 | 打鍾 | `Pha cheng` | `Pha cheng.` | Tañer campana. | Toñer campana. | p.130 r3 | `HIGH_AGREEMENT` |  |
| `C01-0862` | CONV | p.120 r4 | 掘窟 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0863` | CONV | p.120 r5 | 平埔 | `Pee pou` | `Pee pou` | Campo. | Campo. | p.130 r4 | `HIGH_AGREEMENT` |  |
| `C01-0864` | CONV | p.120 r6 | 崎嶺 | `Soan nia.` | `Goan nía.` | Montaña. | Montaña. | p.130 r5 | `HIGH_AGREEMENT` |  |
| `C01-0865` | CONV | p.120 r7 | 教我呾唐人話 | `Ca goa ta tung lang oe` | `Ca goa ta hng lang oe` | enseña a mi hablar en Sino o chino palabra | enseña ami hablar enchino de hõbre palabras | p.130 r6 | `HIGH_AGREEMENT` |  |
| `C01-0866` | CONV | p.120 r8 | 風吹 | `Hong chue` | `Hong chue` | Viento sopla | Viento sopla. | p.130 r7 | `HIGH_AGREEMENT` |  |
| `C01-0867` | CONV | p.122 r1 | 月照 | `Goe chio.` | `Goe chío.` | Luna sombra | Luna Sombra. | p.132 r1 | `HIGH_AGREEMENT` |  |
| `C01-0868` | CONV | p.122 r2 | 公道 | `Cong to.` | `Cong to.` | Conciencia. | Conciencía. | p.132 r2 | `HIGH_AGREEMENT` |  |
| `C01-0869` | CONV | p.122 r3 | 断定 | `Toan tía.` | `Toan tía.` | Prometer. / Obligar. | Prometer. Obligar. | p.132 r3 | `HIGH_AGREEMENT` |  |
| `C01-0870` | CONV | p.122 r4 | 反悔 | `Huan hue` | `Huan hue` |  |  | p.132 r4 | `HIGH_AGREEMENT` |  |
| `C01-0871` | CONV | p.122 r5 | 幾過 | `Cuí cue` | `Cuí ene.` | Cuantas vezes. | Cuantas vezes. | p.132 r5 | `ROM_DIVERGENCE` |  |
| `C01-0872` | CONV | p.122 r6 | 拿去拘 | `Dia qhu qhu.` | `Día qhu qhu.` | Prender / echar en el cepo. | Prender echar en el cepo. | p.132 r6 | `HIGH_AGREEMENT` |  |
| `C01-0873` | CONV | p.122 r7 | 幾分分 | `Cuí hun pun.` | `Cuí hun pun.` | Cuantas partes. | Cuan*tas partes. | p.132 r7 | `HIGH_AGREEMENT` |  |
| `C01-0874` | CONV | p.122 r8 | 假如 | `Cue tzu.` | `Que tzu.` | Empero. | Empero. | p.132 r8 | `HIGH_AGREEMENT` |  |
| `C01-0875` | CONV | p.122 r9 | 縱使 | `Chõg su` | `Chong su*` | Cuando. | Cuando. | p.132 r9 | `HIGH_AGREEMENT` |  |
| `C01-0876` | CONV | p.124 r1 | 譬論 | `Pí run.` | `Pí run.` | Assí como. | Assí como. | p.134 r1 | `HIGH_AGREEMENT` |  |
| `C01-0877` | CONV | p.124 r2 | 強話 | `Ta oe.` | `Ta ue.` | Habla palaba | Habla palabra. | p.134 r2 | `HIGH_AGREEMENT` |  |
| `C01-0878` | CONV | p.124 r3 | 議論 | `Guí dun.` | `Guí* dun.` | Concertar. | Concertar. | p.134 r3 | `HIGH_AGREEMENT` |  |
| `C01-0879` | CONV | p.124 r4 | 被做 | `Pí cho.` | `Pí cho.` | Aunq̃. | Aun q̃. | p.134 r4 | `HIGH_AGREEMENT` |  |
| `C01-0880` | CONV | p.124 r5 | 險險 | `Hiam hiam` | `Hiam hiam` | Casí casí. | Casí casí. | p.134 r5 | `HIGH_AGREEMENT` |  |
| `C01-0881` | CONV | p.124 r6 | 不打緊 | `Bo ta quin.` | `Bo ta quín.` | No importa. | No ímporta. | p.134 r6 | `HIGH_AGREEMENT` |  |
| `C01-0882` | CONV | p.124 r7 | 受禍 | `Siu ho.` | `Siu ho.` | Recebir pena. | Recebir pena. | p.134 r7 | `HIGH_AGREEMENT` |  |
| `C01-0883` | CONV | p.124 r8 | 受福 | `Siu hoc.` | `Siu hoc.` | Recebir premio. | Recebír premío. | p.134 r8 | `HIGH_AGREEMENT` |  |
| `C01-0884` | CONV | p.124 r9 | 尔那还我我还伊 | `Lu na huan goa, goa huan, í.` | `Lu na huan goa, goa huan í.` | Pagar. | Pagar. | p.134 r9 | `HIGH_AGREEMENT` |  |
| `C01-0885` | CONV | p.126 r1 | 影 | `Hia.` | `Hía.` | Sombra. | Sombra. | p.136 r1 | `HIGH_AGREEMENT` |  |
| `C01-0886` | CONV | p.126 r2 | 偷蛮 | `Thau pboan` | `Thau phan.` | Secreto. | Secreto. | p.136 r2 | `HIGH_AGREEMENT` |  |
| `C01-0887` | CONV | p.126 r3 | 暗静 | `Am che.` | `Am che.` | Secreto. | Secreto. | p.136 r3 | `HIGH_AGREEMENT` |  |
| `C01-0888` | CONV | p.126 r4 | 相通 | `Xío tong.` | `xío tong.` | Denunciar. | Denuncíar. | p.136 r4 | `HIGH_AGREEMENT` |  |
| `C01-0889` | CONV | p.126 r5 | 相諍 | `Xío chíe.` | `xío chie` | Porfiar. | Porfíar. | p.136 r5 | `HIGH_AGREEMENT` |  |
| `C01-0890` | CONV | p.126 r6 | 相輸 | `Xío thau` | `xío thau` | juntos hurtan. | juntos hurtan. | p.136 r6 | `HIGH_AGREEMENT` |  |
| `C01-0891` | CONV | p.126 r7 | 相殺 | `Sío tai.` | `Sío taí.` | Pelear. | Pelear. | p.136 r7 | `HIGH_AGREEMENT` |  |
| `C01-0892` | CONV | p.126 r8 | 相打 | `Sío pha` | `Sío pha.` | Apuñearse. | Azunear se. | p.136 r8 | `HIGH_AGREEMENT` |  |
| `C01-0893` | CONV | p.126 r9 | 相罵 | `Xío me.` | `xío me.` |  |  | p.136 r9 | `HIGH_AGREEMENT` |  |
| `C01-0894` | CONV | p.126 r10 | 相遇 | `Xío gu.` | `xío gu.` | Encontrar. | Encontrar. | p.136 r10 | `HIGH_AGREEMENT` |  |
| `C01-0895` | CONV | p.126 r11 | 留宿 | `Lau hia` | `Lau sua` | Ospedar. | ospedar. | p.136 r11 | `ROM_DIVERGENCE` |  |
| `C01-0896` | CONV | p.126 r12 | 相探 | `Sío tam.` | `Sío* tam.` | Visitar. | visítar. | p.136 r12 | `HIGH_AGREEMENT` |  |
| `C01-0897` | CONV | p.128 r1 | 相請 | `Sío chia.` | `Sío chía.` | Conbidarse alterutrum. | Combidarse alterutrum. | p.138 r1 | `HIGH_AGREEMENT` |  |
| `C01-0898` | CONV | p.128 r2 | 相送 | `Sío sang.` | `Sío sang.` | Dar en retorno. | Dar en retorno. | p.138 r2 | `HIGH_AGREEMENT` |  |
| `C01-0899` | CONV | p.128 r3 | 相攬 | `Xío lam.` | `xío lam.` | Abraçar. | Abraçar. | p.138 r3 | `HIGH_AGREEMENT` |  |
| `C01-0900` | CONV | p.128 r4 | 相伴 | `Xío phua` | `xío phŭa` | Acompañar. | Acompañar. | p.138 r4 | `HIGH_AGREEMENT` |  |
| `C01-0901` | CONV | p.128 r5 | 得桃 | `Thít tho.` | `Thít tho.` | Holgarse. | Holgar se. | p.138 r5 | `HIGH_AGREEMENT` |  |
| `C01-0902` | CONV | p.128 r6 | 作戲 | `Cho hi.` | `Cho hí.` | Representar comedia. | Representar comedía. | p.138 r6 | `HIGH_AGREEMENT` |  |
| `C01-0903` | CONV | p.128 r7 | 吹簫 | `Chue síao.` | `Chue síao.` | Tocar flauta. | Tocar flauta. | p.138 r7 | `HIGH_AGREEMENT` |  |
| `C01-0904` | CONV | p.128 r8 | 弹琴 | `Toa quím.` | `Toa quim.` | Tocar viguela. | Tocar víguela. | p.138 r8 | `HIGH_AGREEMENT` |  |
| `C01-0905` | CONV | p.128 r9 | 相告 | `Xío co.` | `xío co.` | Pleitear. | Pletear. | p.138 r9 | `HIGH_AGREEMENT` |  |
| `C01-0906` | CONV | p.128 r10 | 唸經 | `Liom quen` | `Liam quen.` |  |  | p.138 r10 | `HIGH_AGREEMENT` |  |
| `C01-0907` | CONV | p.128 r11 | 改罪 | `Queí chue` | `Queí chue.` |  |  | p.138 r11 | `HIGH_AGREEMENT` |  |
| `C01-0908` | ZAZI | p.130 r1 | 春 | `Chun.` | `Chun.` | Verano. | Verano. | p.140 r1 | `HIGH_AGREEMENT` |  |
| `C01-0909` | ZAZI | p.130 r2 | 夏 | `He.` | `He.` | Estío. | Estío. | p.140 r2 | `HIGH_AGREEMENT` |  |
| `C01-0910` | ZAZI | p.130 r3 | 秋 | `Chiu.` | `Chiu.*` | Otoño. | Otoño. | p.140 r3 | `HIGH_AGREEMENT` |  |
| `C01-0911` | ZAZI | p.130 r4 | 冬 | `Tãng.` | `Tang` | Ivíerno. | Ivíerno. | p.140 r4 | `HIGH_AGREEMENT` |  |
| `C01-0912` | ZAZI | p.130 r5 | 東 | `Tong` | `Tang` | Oríente. | Oríente. | p.140 r5 | `HIGH_AGREEMENT` |  |
| `C01-0913` | ZAZI | p.130 r6 | 西 | `Sai.` | `Saí.` | Poníente. | Poníente. | p.140 r6 | `HIGH_AGREEMENT` |  |
| `C01-0914` | ZAZI | p.130 r7 | 南 | `Lam.` | `Lam.` | Sur. | Sur. | p.140 r7 | `HIGH_AGREEMENT` |  |
| `C01-0915` | ZAZI | p.130 r8 | 北 | `Pac.` | `Pac.` | Norte. | Norte. | p.140 r8 | `HIGH_AGREEMENT` |  |
| `C01-0916` | ZAZI | p.130 r9 | 中央 | `Tío ng.` | `Tío ng̃` | En medio. | En medío. | p.140 r9 | `HIGH_AGREEMENT` |  |
| `C01-0917` | ZAZI | p.130 r10 | 頭 | `Thau.` | `Thau.` |  |  | p.140 r10 | `HIGH_AGREEMENT` |  |
| `C01-0918` | ZAZI | p.130 r11 | 尾 | `Bue.` | `Bue.` | Cola | Cola. | p.140 r11 | `HIGH_AGREEMENT` |  |
| `C01-0919` | ZAZI | p.130 r12 | 邊 | `Pí.` | `Pí.` | Orilla. | Orilla. | p.140 r12 | `HIGH_AGREEMENT` |  |
| `C01-0920` | ZAZI | p.132 r1 | 角 | `Cag` | `Cag` | Cuerno. | Cuerno. | p.142 r1 | `HIGH_AGREEMENT` |  |
| `C01-0921` | ZAZI | p.132 r2 | 弯 | `Oan.` | `Oan.` | Tuerto / Combado. | Tuerto. Combado. | p.142 r2 | `HIGH_AGREEMENT` |  |
| `C01-0922` | ZAZI | p.132 r3 | 直 | `Tir.` | `Tir.` | Derecho. | Derecho. | p.142 r3 | `HIGH_AGREEMENT` |  |
| `C01-0923` | ZAZI | p.132 r4 | 弓 | `Quong.` | `Quung.` | Arco. | Arco. | p.142 r4 | `HIGH_AGREEMENT` |  |
| `C01-0924` | ZAZI | p.132 r5 | 箭 | `Chí.` | `Chí.` | Flecha. | Flecha. | p.142 r5 | `HIGH_AGREEMENT` |  |
| `C01-0925` | ZAZI | p.132 r6 | 巧 | `Qha.` | `Qha.` | Maravilla | Maravilla. | p.142 r6 | `HIGH_AGREEMENT` |  |
| `C01-0926` | ZAZI | p.132 r7 | 賢 | `Gau.` | `gau` | Sabio. | Sabío. | p.142 r7 | `HIGH_AGREEMENT` |  |
| `C01-0927` | ZAZI | p.132 r8 | 愚 | `Gai.` | `Gai.` | Necio. | Necío. | p.142 r8 | `HIGH_AGREEMENT` |  |
| `C01-0928` | ZAZI | p.132 r9 | 香 | `Pang` | `Pang.` | Oler. | Oler. | p.142 r9 | `HIGH_AGREEMENT` |  |
| `C01-0929` | ZAZI | p.132 r10 | 臭 | `Chau.` | `Chau.` | Heder. | Heder. | p.142 r10 | `HIGH_AGREEMENT` |  |
| `C01-0930` | ZAZI | p.132 r11 | 鹹 | `Quiam.` | `Quiam.` | Salado. | Salado. | p.142 r11 | `HIGH_AGREEMENT` |  |
| `C01-0931` | ZAZI | p.132 r12 | 酸 | `Sui.` | `Sui.` | Amargo. | Amargo. | p.142 r12 | `HIGH_AGREEMENT` |  |
| `C01-0932` | ZAZI | p.132 r13 | 苦 | `Qhou.` | `Qhou.` | Amargor. | Amargar. | p.142 r13 | `HIGH_AGREEMENT` |  |
| `C01-0933` | ZAZI | p.132 r14 | 淡 | `Chĩa.` | `Chîa` | Desabrído. | Dessabrído. | p.142 r14 | `HIGH_AGREEMENT` |  |
| `C01-0934` | ZAZI | p.132 r15 | 甜 | `Tĩ.` | `Tí.` | Dulce | Dulce. | p.142 r15 | `HIGH_AGREEMENT` |  |
| `C01-0935` | CONV | p.134 r1 | 辣 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0936` | CONV | p.134 r2 | 澁 | `Qhi.` | `Qhí.` | Dientes. | Díentes. | p.144 r1 | `HIGH_AGREEMENT` |  |
| `C01-0937` | CONV | p.134 r3 | 潤 | `Dun.` | `Dun.` | Bisiésto / Mes intercalar. | Bíssíesto Mes íntercalar. | p.144 r2 | `HIGH_AGREEMENT` |  |
| `C01-0938` | CONV | p.134 r4 | 欣喜 | `Hoa hi.` | `Hoa hi.` | contento. | Contento. | p.144 r3 | `HIGH_AGREEMENT` |  |
| `C01-0939` | CONV | p.134 r5 | 渇 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0940` | CONV | p.134 r6 | 相和 | `Sío ho.` | `Sio ho.` | Hazer amigos. | Hazer amígos. | p.144 r4 | `HIGH_AGREEMENT` |  |
| `C01-0941` | CONV | p.134 r7 | 相教 | `Sío ca` | `Sío ca.` | Enseñarse alterutrum. | Enseñarse alterutrum. | p.144 r5 | `HIGH_AGREEMENT` |  |
| `C01-0942` | CONV | p.134 r8 | 収 | `Siu.` | `Siu.` |  |  | p.144 r6 | `HIGH_AGREEMENT` |  |
| `C01-0943` | CONV | p.134 r9 | 相辭 | `Sío sí.` | `Sío sí.` | Agradecer. | Agradecer. | p.144 r7 | `HIGH_AGREEMENT` |  |
| `C01-0944` | CONV | p.134 r10 | 是乜人 | `Ci mí lang` | `Cí sí mi lang` | Sí |  | p.144 r8 | `GLOSS_DIVERGENCE` |  |
| `C01-0945` | CONV | p.134 r11 | 可少 | `Ca chío.` | `Ca chío.` | Menos | Menos. | p.144 r9 | `HIGH_AGREEMENT` |  |
| `C01-0946` | CONV | p.134 r12 | 可多 | `Ca cheí` | `Ca cheí` | Mas. | Mas. | p.144 r10 | `HIGH_AGREEMENT` |  |
| `C01-0947` | CONV | p.136 r1 | 你那愛是乜物共我說 | `lu na aí sí mí mí cong goa sue` | `Lu na aí sí mí mí cang goa sue` |  |  | p.146 r1 | `HIGH_AGREEMENT` |  |
| `C01-0948` | CONV | p.136 r2 | 我那有我度你 | `Goa na u goa thou lu` | `Goa na u goa thou lu` |  |  | p.146 r2 | `HIGH_AGREEMENT` |  |
| `C01-0949` | CONV | p.136 r3 | 你前日有欠我个今乞你抵去 | `lu cheng tzít. u qhiam. goa gue ta qhít lu tu qhu` | `Lu cheng tzít u qhiam goa gue ta qhít lu tu qhu.` | día passado / deve / Aora | día passado deve Aora | p.146 r3 | `HIGH_AGREEMENT` |  |
| `C01-0950` | CONV | p.138 r1 | 抽鬮 | `Chío cau.` | `Qhío cau.` | Echar suertes. | Echar suertes. | p.148 r1 | `HIGH_AGREEMENT` |  |
| `C01-0951` | CONV | p.138 r2 | 平乙 | `Pe pee` | `Pe pee.` | Igual | Igual. | p.148 r2 | `HIGH_AGREEMENT` |  |
| `C01-0952` | CONV | p.138 r3 | 許時節 | `Hu sí che` | `Hu sí che.` | Entonces. | Entonces. | p.148 r3 | `HIGH_AGREEMENT` |  |
| `C01-0953` | CONV | p.138 r4 | 都一般 | `Tou cheg poa.` | `Tou cheg pŏa.` | Todo una haca manera. | Todo una traca manera. | p.148 r4 | `HIGH_AGREEMENT` |  |
| `C01-0954` | CONV | p.138 r5 | 丢去 | `Cué cap.` | `Quíe cap.` | Echar por ai. | Echar pas aí. | p.148 r5 | `HIGH_AGREEMENT` |  |
| `C01-0955` | CONV | p.138 r6 | 莫動 | `Bo tang.` | `Bo tang.` | No toques. | No toques. | p.148 r6 | `HIGH_AGREEMENT` |  |
| `C01-0956` | CONV | p.138 r7 | 不甘心 | `M̃ cam cim.` | `M̃ cam cím.` | Invidiar. | Invídiar. | p.148 r7 | `HIGH_AGREEMENT` |  |
| `C01-0957` | CONV | p.138 r8 | 驕傲 | `Quiau goo.` | `Quiau goo.` | Sobervia | Sobervía. | p.148 r8 | `HIGH_AGREEMENT` |  |
| `C01-0958` | CONV | p.138 r9 | 乱 | `loam` | `lvan` | En vano. | En vano. | p.148 r9 | `ROM_DIVERGENCE` | W8-001 |
| `C01-0959` | CONV | p.140 r1 | 做種 | `Cho cheng.` | `Cho cheng` | Hazer engendrar. | Hazer engendrar. | p.150 r1 | `HIGH_AGREEMENT` |  |
| `C01-0960` | CONV | p.140 r2 | 傳種 | `Tuín cheng.` | `Tuín cheng.` | Engendrar. | Engendrar. | p.150 r2 | `HIGH_AGREEMENT` |  |
| `C01-0961` | CONV | p.140 r3 | 夭有無 | `Yau u bo.` | `yau u bo.` | Aí mas. | Aí mas. | p.150 r3 | `HIGH_AGREEMENT` |  |
| `C01-0962` | CONV | p.140 r4 | 夭年 | `Yao ní.` | `yao ní.*` | Que mas? | Que mas? | p.150 r4 | `HIGH_AGREEMENT` |  |
| `C01-0963` | CONV | p.140 r5 | 書文 | `Su bun.` | `Su bun.` | Cortesano. | Cortesano. | p.150 r5 | `HIGH_AGREEMENT` |  |
| `C01-0964` | CONV | p.140 r6 | 有禮 | `U leí.` | `U Lei.` | Tener onra. | Tener Onra. | p.150 r6 | `HIGH_AGREEMENT` |  |
| `C01-0965` | CONV | p.140 r7 | 無人情 | `Bo tzín cheng.` | `Bo tzín cheng` | Desagradecido. | Desgradecido. | p.150 r7 | `HIGH_AGREEMENT` |  |
| `C01-0966` | CONV | p.140 r8 | 趁價 | `Than quíe.` | `Than quíe.` | Comparacíon. | Comparacíon. | p.150 r8 | `HIGH_AGREEMENT` |  |
| `C01-0967` | CONV | p.140 r9 | 投 | `Thau.` | `Thau.` | Acusar. | Acusar. | p.150 r9 | `HIGH_AGREEMENT` |  |
| `C01-0968` | CONV | p.142 r1 | 你限要若干久还我 | `Lu an bue Zoa cu huan goa` | `Lu an bue Zoa cu huan goa` | Obligar. / Pagar. | Obligar Pagar. | p.152 r1 | `HIGH_AGREEMENT` |  |
| `C01-0969` | CONV | p.142 r2 | 一箇月 | `Cheg goe` | `Cheg goe` |  |  | p.152 r2 | `HIGH_AGREEMENT` |  |
| `C01-0970` | CONV | p.142 r3 | 是誰可賢做 | `Sí chúi ca gau cho` | `Sí chíu ca gau cho` | Mas / Sabio. | Mas sabío. | p.152 r3 | `HIGH_AGREEMENT` |  |
| `C01-0971` | CONV | p.142 r4 | 尔来教我 | `Lu lai ca goa` | `Lu Laí ca goa` |  |  | p.152 r4 | `HIGH_AGREEMENT` |  |
| `C01-0972` | CONV | p.142 r5 | 尔莫大声 | `Lu bo toa sía.` | `Lu bo toa sía.` | Grítar. | Grítar. | p.152 r5 | `HIGH_AGREEMENT` |  |
| `C01-0973` | CONV | p.142 r6 | 尔着盡心教我 | `Lu tío chin cim ca goa` | `Lu tío* chin cim ca goa.` | Cuídar. | Cuídar. | p.152 r6 | `HIGH_AGREEMENT` |  |
| `C01-0974` | ZAZI | p.143 r1 | 田 | `Chan` | `Chan` | Sementera de regadio. | Sementera de regordío. | p.154 r1 | `HIGH_AGREEMENT` |  |
| `C01-0975` | ZAZI | p.143 r2 | 孫 | `Heí.` | `Heí.` |  |  | p.154 r2 | `HIGH_AGREEMENT` |  |
| `C01-0976` | ZAZI | p.143 r3 | 音 | `Im` | `Im` | Boç, o sonido de instrº musico, o campana. | Boz o Sonido de instrõ musico, ó campana. | p.154 r3 | `HIGH_AGREEMENT` |  |
| `C01-0977` | ZAZI | p.143 r4 | 鬼 | `Cuí` | `Cuí` | Demonio | Demonío. | p.154 r4 | `HIGH_AGREEMENT` |  |
| `C01-0978` | ZAZI | p.143 r5 | 具 | `Cu` | `Cu` | Dadiba q̃ da el mismo dueño de su mano. | Dadíva q̃da el mismo dueño de Su mano. | p.154 r5 | `HIGH_AGREEMENT` |  |
| `C01-0979` | ZAZI | p.143 r6 | 車 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0980` | ZAZI | p.143 r7 | 耳 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0981` | ZAZI | p.143 r8 | 頭 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0982` | ZAZI | p.143 r9 | 玉 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0983` | ZAZI | p.143 r10 | 陳 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0984` | ZAZI | p.145 r1 | 目 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0985` | ZAZI | p.145 r2 | 見 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0986` | ZAZI | p.145 r3 | 戈 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0987` | ZAZI | p.145 r4 | 酒 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0988` | ZAZI | p.145 r5 | 馬 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0989` | ZAZI | p.145 r6 | 禾 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0990` | ZAZI | p.145 r7 | 刀 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0991` | ZAZI | p.145 r8 | 米 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0992` | ZAZI | p.145 r9 | 食 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0993` | ZAZI | p.145 r10 | 女 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0994` | ZAZI | p.145 r11 | 尾 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0995` | ZAZI | p.145 r12 | 四 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0996` | ZAZI | p.145 r13 | 石 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0997` | ZAZI | p.145 r14 | 革 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0998` | ZAZI | p.145 r15 | 竹 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-0999` | ZAZI | p.145 r16 | 鳥 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1000` | ZAZI | p.145 r17 | 山 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1001` | ZAZI | p.145 r18 | 宮 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1002` | ZAZI | p.145 r19 | 門 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1003` | ZAZI | p.145 r20 | 草 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1004` | ZAZI | p.147 r1 | 足 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1005` | ZAZI | p.147 r2 | 病 | `sin cov.` | `` | mano | mano. | p.158 r1 | `ROM_DIVERGENCE` |  |
| `C01-1006` | ZAZI | p.147 r3 | 魚 | `xu` | `xu` | pescado | pescado. | p.158 r2 | `HIGH_AGREEMENT` | W8-010 |
| `C01-1007` | ZAZI | p.147 r4 | 虫 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1008` | ZAZI | p.147 r5 | 大 | `tua` | `tua.` | glande | glande. | p.158 r3 | `HIGH_AGREEMENT` |  |
| `C01-1009` | ZAZI | p.147 r6 | 言 | `yan` | `Uosoí / yan` | prabra | prabra | p.158 r4 | `ROM_DIVERGENCE` |  |
| `C01-1010` | ZAZI | p.147 r7 | 口 | `chuy` | `huy.` | boca | boca. | p.158 r6 | `HIGH_AGREEMENT` | W8-002 |
| `C01-1011` | ZAZI | p.147 r8 | 走 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1012` | ZAZI | p.147 r9 | 心 | `sim` | `sĭm.` | coraçon | corason. | p.158 r7 | `HIGH_AGREEMENT` |  |
| `C01-1013` | ZAZI | p.147 r10 | 人 | `lang` | `lang.` | ombre | ombre. | p.158 r8 | `HIGH_AGREEMENT` |  |
| `C01-1014` | ZAZI | p.147 r11 | 雨 | `hoo,` | `koco` | llovẽ |  | p.158 r9 | `BOTH_DIVERGENCE` |  |
| `C01-1015` | ZAZI | — |  | — | `` | — | boca. | p.158 r5 | `BNF_ONLY` |  |
| `C01-1016` | ZAZI | p.147 r12 | 月 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1017` | ZAZI | p.147 r13 | 手 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1018` | ZAZI | p.147 r14 | 衣 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1019` | ZAZI | p.147 r15 | 絲 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1020` | ZAZI | p.147 r16 | 金 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1021` | ZAZI | p.147 r17 | 木 | `choô` | `choã` | madera | madera. | p.158 r10 | `HIGH_AGREEMENT` |  |
| `C01-1022` | ZAZI | p.147 r18 | 水 | `chuy` | `chuy` | agua | agua. | p.158 r11 | `HIGH_AGREEMENT` |  |
| `C01-1023` | ZAZI | p.147 r19 | 火 | `hue` | `xue/` |  |  | p.158 r12 | `ROM_DIVERGENCE` |  |
| `C01-1024` | ZAZI | p.147 r20 | 土 | `` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1025` | CONV | p.148 r1 | 聼風泳 | `tamo bong eng` | `tano hong eng` |  |  | p.160 r1 | `HIGH_AGREEMENT` | W8-004 |
| `C01-1026` | CONV | p.148 r2 | 假公行私 | `quie cong eng su` | `quie eng su` |  |  | p.160 r2 | `HIGH_AGREEMENT` |  |
| `C01-1027` | CONV | p.148 r3 | 口說無憑 | `çhui sue bo pin` | `çhuí sue bo pin` | verdad | verdad. | p.160 r3 | `HIGH_AGREEMENT` |  |
| `C01-1028` | CONV | p.148 r4 | 抄案底 | `çau an the` | `çau an the` |  |  | p.160 r4 | `HIGH_AGREEMENT` |  |
| `C01-1029` | CONV | p.148 r5 | 寫干証 | `sia can çhin` | `sia can chin` |  |  | p.160 r5 | `HIGH_AGREEMENT` |  |
| `C01-1030` | CONV | p.148 r6 | 做案 | `çho an` | `çho an` | [墨迹不明] | pueglo. | p.160 r6 | `GLOSS_DIVERGENCE` |  |
| `C01-1031` | CONV | p.148 r7 | 供口詞 | `quiong cau su` | `quieng cau su` |  |  | p.160 r7 | `HIGH_AGREEMENT` |  |
| `C01-1032` | CONV | p.150 r1 | 作狀 | `çho çhunc` | `çho çhunc` | petᵒⁿ | ono pet. | p.162 r1 | `GLOSS_DIVERGENCE` |  |
| `C01-1033` | CONV | p.150 r2 | 告狀 | `co çhun` | `co çhun` | presento peticion / pido pleito | presente* prono pudo pluto | p.162 r2 | `GLOSS_DIVERGENCE` |  |
| `C01-1034` | CONV | p.150 r3 | 訴狀 | `sou çhun` | `Son çhun` | apello | appello | p.162 r3 | `HIGH_AGREEMENT` |  |
| `C01-1035` | CONV | p.150 r4 | 判過明白 | `poa qhue beng pec` | `pŭa* qhue beng pee` |  |  | p.162 r4 | `HIGH_AGREEMENT` |  |
| `C01-1036` | CONV | p.150 r5 | 絞 | `ca` | — | tormᵗᵒ | — | — | `ANGELICA_ONLY` | W8-006 |
| `C01-1037` | CONV | p.150 r6 | 吊 | `tiao` | `Ca tiao` |  |  | p.162 r5 | `HIGH_AGREEMENT` |  |
| `C01-1038` | CONV | p.150 r7 | 鉄脚拘 | `thi qha qhu` | `tdi qha qhu` |  |  | p.162 r6 | `HIGH_AGREEMENT` |  |
| `C01-1039` | CONV | p.150 r8 | 柴脚拘 | `çha qha cu` | `çha qha cu` |  | torm.to | p.162 r7 | `GLOSS_DIVERGENCE` |  |
| `C01-1040` | CONV | p.150 r9 | 拘項 | `cu am` | `Cu thau am` |  |  | p.162 r8 | `ROM_DIVERGENCE` | W8-005 |
| `C01-1041` | CONV | p.152 r1 | 拘双脚 | `cu siang ca` | `Cu siang ca` | a la carcel / cepo ambos pies | a la carcel cepo ambos pies | p.164 r1 | `HIGH_AGREEMENT` |  |
| `C01-1042` | CONV | p.152 r2 | 放出来亦未 | `pang çhut lai ya lai` | `pang çhut lai ya lai` |  |  | p.164 r2 | `HIGH_AGREEMENT` |  |
| `C01-1043` | CONV | p.152 r3 | 我去為伊 | `goa qu huy ui i` | `goa qu qui i` |  |  | p.164 r3 | `HIGH_AGREEMENT` |  |
| `C01-1044` | CONV | p.152 r4 | 莫挨延 | `bo ei ien` | `bo ci ien` | no gastes tp̃õ | no gasto 1 ps. | p.164 r4 | `GLOSS_DIVERGENCE` | W8-092 |
| `C01-1045` | CONV | p.152 r5 | 尔乜事不共我說 | `lu mi su m̃ cang goa sue` | `Lu mi su sín cang goa sue` |  |  | p.164 r5 | `HIGH_AGREEMENT` |  |
| `C01-1046` | CONV | p.152 r6 | 尔要値處去 | `lu ai ti te cu` | `Lu ai ti te cu` |  |  | p.164 r6 | `HIGH_AGREEMENT` |  |
| `C01-1047` | CONV | p.154 r1 | 大小心不公平 | `thoa sei cim m̃ cong pe` | `thoa sei um ní cong pe` |  |  | p.166 r1 | `HIGH_AGREEMENT` |  |
| `C01-1048` | CONV | p.154 r2 | 随尔意 | `sui lu i` | `sui lu i` |  |  | p.166 r2 | `HIGH_AGREEMENT` |  |
| `C01-1049` | CONV | p.154 r3 | 尔要如何我都順尔 | `lu ai su ho goa tou sun lu` | `Lu ai su ho goa tou sun lu` |  |  | p.166 r3 | `HIGH_AGREEMENT` |  |
| `C01-1050` | CONV | p.154 r4 | 尔莫乱呾 | `lu bo luano ta` | `Lu bo Luang ta` |  |  | p.166 r4 | `HIGH_AGREEMENT` |  |
| `C01-1051` | CONV | p.154 r5 | 不是我个是他人个 | `m̃ si goa gue si pat lang gue` | `ni si goa gue si pat Lang gue` |  |  | p.166 r5 | `HIGH_AGREEMENT` |  |
| `C01-1052` | CONV | p.154 r6 | 待伊来 | `tai i lai` | `tai` | espera | upera | p.166 r6 | `ROM_DIVERGENCE` |  |
| `C01-1053` | CONV | p.156 r1 | 前日都断定了今乜事又反悔 | `cheng tzit thou toan tia liao ta mi su iu huan hue` | `cheng tzit thou toan tia liao ta mi su lu huan gue` | emonos ya concertado para que te buelues a tras. / para que [墨迹不明] buel[墨迹不明] atra[墨迹不明] o m[墨迹不明] arrepientes | emonos ya concertado para que te buelues a tras. | p.168 r1 | `HIGH_AGREEMENT` |  |
| `C01-1054` | CONV | p.156 r2 | 做年尔欲無还人 | `çho ni lu ai bo huan lang` | `cho ni lu ai bo huan Lang` |  |  | p.168 r2 | `HIGH_AGREEMENT` |  |
| `C01-1055` | CONV | p.156 r3 | 人不可做恠 | `lang m̃ tang cho qhaip` | `Lang m̃ tang cho qhiap` |  |  | p.168 r3 | `HIGH_AGREEMENT` |  |
| `C01-1056` | CONV | p.156 r4 | 只个値幾多錢 | `chigue tat zoa chei chi` | `chigue tat Zoa chei chi` |  |  | p.168 r4 | `HIGH_AGREEMENT` |  |
| `C01-1057` | CONV | p.156 r5 | 尔要幾多钱 | `lu ai zoa chei chi` | `Lu ai Zoa chei chi` |  |  | p.168 r5 | `HIGH_AGREEMENT` |  |
| `C01-1058` | CONV | p.158 r1 | 算数 | `suí síao` | `suí síao` | Hazer qᵗᵃ. | Hazer q.tas | p.170 r1 | `HIGH_AGREEMENT` |  |
| `C01-1059` | CONV | p.158 r2 | 我算不着度我再算 | `Goa suí m̃ tío Thou goa coe sui` | `Goa suí m̃ ho thou goa con sen` | mi qᵗᵃ no buena delo yo otra vez contare | mi q.ta no buena delo yo otra bez contare | p.170 r2 | `HIGH_AGREEMENT` |  |
| `C01-1060` | CONV | p.158 r3 | 伊說叫無錢可乞人罰要去賣衣裳 | `í sue quío bo chí thang qhít lang huar bue qhu beí uí chíu` | `í sue quío bo chí tang qhít lang huar bue qhu bei í chío` | Dize no aí dinº pª pagar la pena ir vender vestido | Dize no aí dín.o p.a pagar la pena ir vender *vsti do | p.170 r3 | `HIGH_AGREEMENT` | W8-093 |
| `C01-1061` | CONV | p.158 r4 | 来乞人罰 | `lai qhít lang huar` | `Laí qhít lang huar` | Castigar. | Castigar. | p.170 r4 | `HIGH_AGREEMENT` |  |
| `C01-1062` | CONV | p.158 r5 | 帯着伊貧今讓伊罷 | `Toa tío í quíong ta nío í pa.. sua` | `Toa ho í quíong* ta nío í pa. sua` | Por amor del pobre aora p̃dona le basta. | Por amor del pobre aora pdona le basta. | p.170 r5 | `HIGH_AGREEMENT` |  |
| `C01-1063` | CONV | p.160 r1 | 偶然 | `mo tzíam` | `mo tzían` | A caso. | A caso. | p.172 r1 | `HIGH_AGREEMENT` |  |
| `C01-1064` | CONV | p.160 r2 | 尔着共我做對頭 | `lu tío cang goa cho tuí thau` | `Lu ho cang goa cho hú thau` | Procurador. | Procurador | p.172 r2 | `HIGH_AGREEMENT` |  |
| `C01-1065` | CONV | p.160 r3 | 尔着盡心為我 | `lu tío chín cim uí goa` | `lu ho chín cim uí goa` | Ayudarme de veras con aficion. | Ayudarme de Veras con aficíon. | p.172 r3 | `HIGH_AGREEMENT` |  |
| `C01-1066` | CONV | p.160 r4 | 用幾多 | `íong quí to` | `íong quí to` | Cᵗᵒ es menester. | Q.to es menester. | p.172 r4 | `HIGH_AGREEMENT` |  |
| `C01-1067` | CONV | p.160 r5 | 使費 | `sou huí` | `Sou huí` | Costa / Gasto. | Costa Gasto. | p.172 r5 | `HIGH_AGREEMENT` |  |
| `C01-1068` | CONV | p.160 r6 | 伊討是乜物打尔 | `í tho sí mí mí pha lu` | `í tho sí mí mí pha lu` | Con q̃ te dio. | Conqte dio. | p.172 r6 | `HIGH_AGREEMENT` |  |
| `C01-1069` | CONV | p.162 r1 | 伊做年呾 | `í cho ní ta` | `í cho uí ta` |  |  | p.174 r1 | `HIGH_AGREEMENT` |  |
| `C01-1070` | CONV | p.162 r2 | 做狀去告伊 | `Cho chun qhu co í` | `cho chim qhu co í` | Hizo Peticíon fue Pedir le | Hizo Petícion pres Pedir le. | p.174 r2 | `HIGH_AGREEMENT` |  |
| `C01-1071` | CONV | p.162 r3 | 伊前日共我有冤家今欲来報仇 | `í Seng tzít cang goa u uan que ta bue laí po síu` | `í seng tzít cang goa u nan quíe ta bue laí po sío` | De atras / Vengarse | De atras Vengarse | p.174 r3 | `HIGH_AGREEMENT` |  |
| `C01-1072` | CONV | p.162 r4 | 尔今去倏久就来 | `lu ta qhu sáp cu chío laí` | `Lu ta qhu síap cu chío laí` | Agora / Despues Presto. | Agora Despues Presto. | p.174 r4 | `HIGH_AGREEMENT` |  |
| `C01-1073` | CONV | p.162 r5 | 去看乙了亦未 | `qhu qhoa líao a bue` | — |  | — | — | `ANGELICA_ONLY` |  |
| `C01-1074` | CONV | p.164 r1 | 尔要共我呾是麼話 | `lu ay cong gua ta sy mi ve` | `Lu ay cang gua ta sy mi Ve` |  |  | p.176 r1 | `HIGH_AGREEMENT` |  |
| `C01-1075` | CONV | p.164 r2 | 貪心 | `tam szim` | `tam szim` | Cudicioso. | Cudicioso. | p.176 r2 | `HIGH_AGREEMENT` |  |
| `C01-1076` | CONV | p.164 r3 | 僥倖 | `hiao hen` | `hiao hen` | Tramposo / reboltoso / engañador | Tramposo rebolsoso engañador. | p.176 r3 | `HIGH_AGREEMENT` |  |
| `C01-1077` | CONV | p.164 r4 | 恠心性 | `kiap szim see` | `kiap szim see` | Mal acondicionado | Mal acondicionado. | p.176 r4 | `HIGH_AGREEMENT` |  |
| `C01-1078` | CONV | p.164 r5 | 可悪 | `co ou` | `co ou` | Mal negocio / mala cosa | Mal negocio. mala cosa. | p.176 r5 | `HIGH_AGREEMENT` |  |
| `C01-1079` | CONV | p.164 r6 | 尔問伊看要若錢了亦未 | `lu muy y cua ay zoa. chiy. diao ya bue.` | `Lu muy y cua ay xoa chïy` |  |  | p.176 r6 | `HIGH_AGREEMENT` |  |
| `C01-1080` | CONV | — |  | — | `Diao ya bue.` | — |  | p.176 r7 | `BNF_ONLY` |  |
