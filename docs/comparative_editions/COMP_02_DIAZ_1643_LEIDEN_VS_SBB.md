# COMP_02: Dual-Manuscript Comparative Edition — Francisco Díaz (1643) Leiden `Acad. 229` × Berlin SBB `PPN3358707539`

**Edition Architecture:** Non-destructive diplomatic base + Wave 8 verified visual overlay (`docs/qa_cross_audit/wave8_overlay_patches.jsonl`). Full 6,500+ paired-instance table and complete unique-Hanzi inventories are published in `COMP_02_DIAZ_1643_LEIDEN_VS_SBB.json`; this Markdown edition presents the complete analytical apparatus, Wave 8 audit ledger, systematic orthographic/tone-mark comparison, and top divergence tables.

## 1. Corpus & Collation Summary

| Metric | Pre-Overlay | Post-Overlay | Notes |
| --- | ---: | ---: | --- |
| Leiden `Acad. 229` body entries | 7,939 | 7,939 | 251 pages (+ 6,635 radical index entries) |
| Berlin SBB `PPN3358707539` body entries | 7,171 | 7,171 | 612 pages (includes interlinear Latin glosses) |
| Leiden unique single Hanzi | 6,579 | 6,582 | Excludes 12 placeholder/multi-char entries |
| Berlin SBB unique single Hanzi | 6,175 | 6,175 | Excludes 8 placeholder/multi-char entries |
| **Shared unique Hanzi** | **5,719** | **5,733** | **+14 pairs healed by Wave 8 Hanzi overlays** |
| Leiden-only unique Hanzi | 860 | 849 | Full table in JSON `leiden_only_hanzi` |
| Berlin SBB-only unique Hanzi | 456 | 442 | Full table in JSON `sbb_only_hanzi` |
| **Paired entry instances (post-overlay)** | — | **6,513** | 2,246 high-agreement (`rom≥0.75 & gloss≥0.50`) |
| Romanization divergences (`rom<0.55`, shared gloss) | — | 871 | Top 50 tabulated in Section 4 |
| Gloss divergences (`rom≥0.80`, `gloss<0.25`) | — | 375 | Top 50 tabulated in Section 5 |
| Remaining Hanzi-slip candidates (post-overlay) | — | 26 | Same norm-rom + `gloss≥0.72` across unique sets |
| Wave 8 overlay patches integrated | — | 24 | 17 Leiden (`CORRECTED`), 7 SBB (6 `CORRECTED`, 1 `VERIFIED_VARIANT`) |

## 2. Wave 8 Visual Overlay Layer (24 Patches)

| Patch ID | Witness | Page / Folio / Pos | Field | Status | Raw Diplomatic | Curated Overlay | Paleographic Basis |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `W8-011` | `B09_Diaz_1643_Leiden` | p.77 (f.74v-75r L1) | `hanzi` | `CORRECTED` | `窔` | `宎` | High-res crop of Leiden p.77 L1 ('Lugar obscuro de...') clearly writes '宎' (宀+夭, without 八), identical to SBB p.230 1_r4 '宎'. |
| `W8-012` | `B09_Diaz_1643_Leiden` | p.25 (f.22v-23r R2) | `hanzi` | `CORRECTED` | `懾` | `慴` | High-res crop of Leiden p.25 R2 ('gran miedo. pauor.') clearly writes '慴' (忄+習), identical to SBB p.79 3_r1 '慴'. |
| `W8-013` | `B09_Diaz_1643_Leiden` | p.80 (f.77v-78r R1) | `hanzi` | `CORRECTED` | `灩` | `灧` | High-res crop of Leiden p.80 R1 ('Resplandores vivos del agua.') clearly writes '灧' (氵+豐+色), identical to SBB p.241 3_r2 '灧'. |
| `W8-014` | `B09_Diaz_1643_Leiden` | p.122 (insert tussen 118-119 (side B) + 119r R2) | `hanzi` | `CORRECTED` | `褌` | `裩` | High-res crop of Leiden p.122 R2 ('faldas de los vestidos de las mugeres.') clearly writes '裩' (衤+昆), identical to SBB p.363 c1r4 '裩'. |
| `W8-015` | `B09_Diaz_1643_Leiden` | p.130 (f. 126v-127r L2) | `hanzi` | `CORRECTED` | `盠` | `盭` | High-res crop of Leiden p.130 L2 ('Discordes el int.or y el Ext.or') clearly writes '盭' (U+76ED), identical to SBB p.384 3_r2 '盭'. |
| `W8-016` | `B09_Diaz_1643_Leiden` | p.159 (155v-156r L2) | `hanzi` | `CORRECTED` | `鞸` | `鞁` | High-res crop of Leiden p.159 L2 ('El coxinete o simile q. ponen sobre la silla del caballo.') clearly writes '鞁' (革+皮), identical to SBB p.462 c2r4 '鞁'. |
| `W8-017` | `B09_Diaz_1643_Leiden` | p.33 (f. 30v-31r R2) | `hanzi` | `CORRECTED` | `譖` | `讚` | High-res crop of Leiden p.33 R2 ('Levantar falso = deshazer algo acabarassi') literally writes '讚' (言+贊 with 貝, plus marginal note 'v.e çan et çen'), identical to SBB p.104 2_r4 '讚'; Leiden OCR over-normalized to '譖' against manuscript ink. |
| `W8-018` | `B09_Diaz_1643_Leiden` | p.96 (f.93v-94r L1) | `hanzi` | `CORRECTED` | `橰` | `槁` | High-res crop of Leiden p.96 L1 ('Tequin de caña p.a botar la Embarcacion.') clearly writes '槁' (木+高), not '橰' (entry below); SBB p.289 2_r2 also writes '槁' (木+高, mis-OCR'd in SBB as '搞'). |
| `W8-019` | `B09_Diaz_1643_Leiden` | p.106 (103v-104r R1) | `hanzi` | `CORRECTED` | `譣` | `謇` | High-res crop of Leiden p.106 R1 ('afligir angustia. Angustiar.') clearly writes left-right variant ⿰言蹇 (= '謇', with margin '蹇'), identical to SBB p.320 3_r2, not '譣' (言+僉). |
| `W8-020` | `B09_Diaz_1643_Leiden` | p.120 (117v-118r R1) | `hanzi` | `CORRECTED` | `䯻` | `鬠` | High-res crop of Leiden p.120 R1 ('vn adereço de Cabellos o tocado de mugeres.') clearly writes standard '鬠' (U+9B20, 髟+會), identical to SBB p.359 c3r3 '鬠', rather than CJK Ext-A '䯻' (U+4BFB). |
| `W8-021` | `B09_Diaz_1643_SBB` | p.281 (277 c1r2) | `hanzi` | `CORRECTED` | `鋭` | `銳` | High-res crop of SBB p.281 1_r2 ('Punti agudo.') clearly writes traditional '銳' (U+92B3, 金+兌), identical to Leiden p.93 L1 '銳', rather than Japanese shinjitai '鋭' (U+92ED). |
| `W8-022` | `B09_Diaz_1643_SBB` | p.228 (224 c1r2) | `hanzi` | `CORRECTED` | `幺` | `么` | High-res crop of SBB p.228 1_r2 ('Dado de una pinta, diablillo') clearly writes 3-stroke '么' (U+4E48, 丿+厶), identical to Leiden p.76 R1 '么', not 2-coil '幺' (U+5E7A). |
| `W8-023` | `B09_Diaz_1643_SBB` | p.413 (409 c2r2) | `hanzi` | `CORRECTED` | `黙` | `默` | High-res crop of SBB p.413 c2r2 ('Callar, pensar') clearly writes traditional '默' (U+9ED8, 黑 on left + 犬 on right), identical to Leiden p.140 L1 '默', not Japanese shinjitai '黙' (U+9ED9). |
| `W8-024` | `B09_Diaz_1643_Leiden` | p.191 (187v-188r R1) | `hanzi` | `CORRECTED` | `巓` | `巔` | High-res crop of Leiden p.191 R1 ('Principio. xān ^ la Cumbre del monte.') clearly writes '巔' (U+5DD4, 山 on top), identical to SBB p.549 2_r2 '巔', not '巓' (山 on left). |
| `W8-025` | `B09_Diaz_1643_Leiden` | p.84 (f.81v-82r R1) | `hanzi` | `CORRECTED` | `棫` | `稢` | High-res crop of Leiden p.84 R1 ('vna yerba particular.') clearly writes '稢' (禾+或, distinct top slant on 禾), identical to SBB p.255 c1r4 '稢', not '棫' (木+或). |
| `W8-081` | `B09_Diaz_1643_Leiden` | p.27 (f. 24v-25r R1) | `entries[19].gloss` | `CORRECTED` | `maf` | `mas` | High-res crop of 旃 ('hasta tuerta de Bandera. 之 yè p 3 p 21') confirms final glyph is a long-s 'ſ' ('maſ' = Spanish 'mas'), not 'f'; OCR confused final long-s with 'f'. |
| `W8-082` | `B09_Diaz_1643_Leiden` | p.90 (f.87v-88r R1) | `entries[17].gloss` | `CORRECTED` | `def Ciencia.` | `de Sciencia.` | High-res crop of 若 ('de Sabiduria. de ſCiencia.') shows uncrossed long-s 'ſ' belonging to 'ſCiencia' (17c 'Sciencia'); OCR fused 'de' + long-s 'ſ' into 'def'. |
| `W8-083` | `B09_Diaz_1643_Leiden` | p.176 (172v-173r R2) | `entries[32].gloss` | `CORRECTED` | `fiēn` | `siēn` | High-res crop of 緒 (lines 3-4: 'meterlo ordenado. ſiēn ^ ... con concierto. ſiēn ^ cabo dela madeja') confirms uncrossed initial long-s 'ſ' ('siēn'), not 'f'. |
| `W8-084` | `B09_Diaz_1643_Leiden` | p.97 (f.94v-95r L2) | `entries[11].gloss` | `CORRECTED` | `enclluase` | `exellente` | High-res crop of 羹 ('Caldo generice. ^ tāy id. o exellente viño.') clearly reads Spanish 'exellente' ('excellent wine'); OCR misread 'exellente' as 'enclluase'. |
| `W8-085` | `B09_Diaz_1643_Leiden` | p.155 (151v-152r R2) | `entries[25].gloss` | `CORRECTED` | `poúen` | `pouán` | High-res crop of 頒 bottom line ('^ ŷn 斑 hûng lào jîn tǒu pouán pē hē K4 yè 4 f 5 l 2.') clearly reads Mandarin romanization 'pouán' (半, 'half white and black'), not 'poúen' or Spanish 'ponen'. |
| `W8-086` | `B09_Diaz_1643_SBB` | p.176 (172 c1r3) | `entries[2].gloss` | `CORRECTED` | `ingnre.` | `in gñre.` | High-res crop of Hiài 蟹 ('1. Çù. Cangrejo marisco in gñre.') shows a clear abbreviation tilde/macron over 'n' for Latin 'in genere'; OCR omitted the tilde and space. |
| `W8-087` | `B09_Diaz_1643_SBB` | p.51 (47 c2r1) | `entries[4].gloss` | `VERIFIED_VARIANT` | `instrmento` | `instrmento` | High-res crop of Çù 齟 ('Un instrmento con que ha=cen señal...') confirms the 17c scribe literally omitted 'u' and wrote 'instrmento' in crisp calligraphic ink. |
| `W8-088` | `B09_Diaz_1643_SBB` | p.454 (450 c1r2) | `entries[1].gloss_text` | `CORRECTED` | `satisffho` | `satisfho` | High-res crop of Pào 飽 ('Estar harto, suficiente, satisfho,') shows a single 'f' in the contraction 'satisfho' (for 'satisfecho'), not double 'ff' ('satisffho'). |
| `W8-089` | `B09_Diaz_1643_SBB` | p.104 (100 c3r2) | `entries[9].gloss` | `CORRECTED` | `afir,marlo` | `afir=marlo` | High-res crop of Chín 鎮 ('Afirmar lo, asentar algo afir= / marlo front.ʳᵃ ençerra.') shows a double-stroke line-break hyphen '=' at end of line 1 ('afir=marlo'), not a comma or 'asir'. |

## 3. Systematic Orthographic, Tone-Mark & Gloss Comparison

### 3.1 Paired Orthographic & Codicological Patterns

| Feature | Count | Share of Paired Instances |
| --- | ---: | ---: |
| Identical base syllable (after stripping tone marks & case) | 3,390 | 52.0% |
| Exact character-for-character identical romanization | 776 | 11.9% |
| Leiden lowercase initial vs Berlin SBB Title-case initial | 3,692 | 56.7% |
| Both manuscripts Title-case initial | 2,125 | 32.6% |
| Both manuscripts lowercase initial | 58 | 0.9% |
| Final `-y` in Leiden vs `-i` in Berlin SBB (e.g. `Kuéy` vs `Kuéi`, `Lý` vs `Lí`) | 798 | 12.3% |
| Final `-i` in Leiden vs `-y` in Berlin SBB | 0 | 0.0% |
| Berlin SBB carries an interlinear/later Latin gloss layer | 2,551 | 39.2% |

### 3.2 Tone-Mark & Aspiration Diacritic Inventory

| Diacritic / Mark | Leiden Count | SBB Count | Ratio (SBB / Leiden) |
| --- | ---: | ---: | ---: |
| acute (shangsheng / rising) | 1,873 | 1,857 | 0.99x |
| aspiration_marker (ᶜ/ʽ/') | 220 | 1,220 | 5.55x |
| breve (rusheng / entering) | 406 | 1,029 | 2.53x |
| caron (rusheng / entering alt) | 933 | 253 | 0.27x |
| circumflex (yangping / circumflex) | 1,539 | 1,552 | 1.01x |
| grave (qusheng / falling) | 1,342 | 1,313 | 0.98x |
| macron (yinping / level) | 1,513 | 1,484 | 0.98x |
| tilde (nasal / abbrev) | 0 | 7 | — |

### 3.3 Romanization Initial-Letter Distribution (All Body Entries)

| Initial | Leiden Body | SBB Body | Delta (SBB − Leiden) |
| --- | ---: | ---: | ---: |
| `c` | 1,610 | 1,458 | -152 |
| `f` | 153 | 235 | +82 |
| `g` | 202 | 201 | -1 |
| `h` | 722 | 636 | -86 |
| `i` | 0 | 228 | +228 |
| `j` | 115 | 106 | -9 |
| `k` | 914 | 1,061 | +147 |
| `l` | 450 | 460 | +10 |
| `m` | 312 | 296 | -16 |
| `n` | 196 | 170 | -26 |
| `o` | 13 | 9 | -4 |
| `p` | 578 | 492 | -86 |
| `s` | 468 | 390 | -78 |
| `t` | 502 | 513 | +11 |
| `u` | 22 | 14 | -8 |
| `v` | 157 | 141 | -16 |
| `x` | 328 | 288 | -40 |
| `y` | 769 | 470 | -299 |

## 4. Top 50 Romanization Divergences (Shared Hanzi, Shared Gloss, `rom_sim < 0.55`)

| # | Hanzi | Leiden Ref | Leiden Rom | SBB Rom | SBB Ref | Sim (R/G) | Leiden Gloss (snippet) | SBB Gloss (snippet) |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 仆 | p.44 R2 | `` | `Fó` | p.134 c2r4 | 0.00/1.00 | Caer. dar caydas. | Caer, dar caydas. |
| 2 | 刺 | p.35 R1 | `` | `Chŏ̇ᶜ` | p.109 c3r1 | 0.00/1.00 | Punçar picar. | Punçar, picar. |
| 3 | 單 | p.28 L1 | `` | `Chênᶜ` | p.86 c2r4 | 0.00/1.00 | Assi llaman los tartaros al Reyno de china | Assi llaman los Tartaros al Reyno de China. |
| 4 | 帋 | p.29 R2 | `` | `Chì` | p.92 c1r4 | 0.00/1.00 | papel. | Papel. |
| 5 | 彘 | p.30 R1 | `` | `Chí` | p.94 c2r4 | 0.00/1.00 | Puerco | Puerco. |
| 6 | 桴 | p.45 R2 | `` | `Fū` | p.138 c2r1 | 0.00/1.00 | Balsa 屋棟 | Balsa. |
| 7 | 棼 | p.47 L1 | `` | `Fuēn` | p.142 c2r2 | 0.00/1.00 | Tropel de gente | Tropel de gente. |
| 8 | 羜 | p.37 L1 | `` | `Chǜ` | p.113 c3r2 | 0.00/1.00 | Corderillo antes de nacer. [right note: 未成羊 p 2 f 14] | Corderillo antes de nacer. |
| 9 | 芾 | p.45 R1 | `` | `Foĕ` | p.137 c2r4 | 0.00/1.00 | Liston. | Liston. |
| 10 | 螯 | p.49 R2 | `` | `Gaô` | p.150 c1r3 | 0.00/1.00 | Tenacas como de Cangrejo | Tenaças ; como de cangrejo. |
| 11 | 蟬 | p.28 L1 | `` | `Chênᶜ` | p.86 c1r2 | 0.00/1.00 | Cigarra. | Çigarra. |
| 12 | 裎 | p.32 R2 | `` | `Chîmᶜ` | p.101 c3r3 | 0.00/1.00 | Desnudarse en cueros. | Desnudarse en cueros. |
| 13 | 裯 | p.29 L1 | `` | `Chêuᶜ` | p.89 c2r1 | 0.00/1.00 | Manta de la Cama. [right note: 禪被也 f 1 l 1] | Manta de la cama. |
| 14 | 覘 | p.33 L2 | `` | `Chīn` | p.103 c1r2 | 0.00/1.00 | Acechar. mirar acechando. | Acechar mirar acechando. |
| 15 | 趺 | p.45 R2 | `` | `Fū` | p.137 c3r4 | 0.00/1.00 | Sentarse como muger | Sentarse como muger. |
| 16 | 鎚 | p.40 L2 | `` | `Chuîᶜ` | p.122 c1r4 | 0.00/1.00 | martillo | Martillo. |
| 17 | 陲 | p.40 L2 | `` | `Chuîᶜ` | p.122 c2r1 | 0.00/1.00 | los limites del Reyno o tierra [right margin: 遠邊也 K 24  | Los limites del Reyno, o tierra. |
| 18 | 黻 | p.45 L1 | `` | `Fŏ` | p.136 c1r1 | 0.00/1.00 | Vestido grave. | Vestido grave. |
| 19 | 鼇 | p.49 R2 | `` | `Gaô` | p.150 c1r2 | 0.00/1.00 | Como Tortuga. | Como tortuga. |
| 20 | 父 | p.46 L2 | `` | `Fù` | p.140 c1r4 | 0.00/0.98 | que letra tienes de nombre. | Que letras tienes de nombre. |
| 21 | 躑 | p.26 R2 | `` | `Chě̇` | p.82 c1r1 | 0.00/0.98 | saltar brincar patear de Alegria o de rabia ~ vna yerba | Saltar, brincar, patear de alegria, o de rabia. una yer |
| 22 | 瀨 | p.126 L1 | `` | `Laí` | p.371 c2r2 | 0.00/0.97 | Corrientes de aguas. | Corrientes de agua. |
| 23 | 嬋 | p.28 L1 | `` | `Chênᶜ` | p.86 c2r1 | 0.00/0.97 | Muger muy hermosa. | Muger muy hermosas. |
| 24 | 蚨 | p.46 L1 | `` | `Fû` | p.139 c1r2 | 0.00/0.97 | vnas chapas verdes supersticiosas. | Unas chapas verdes supersticiosas. |
| 25 | 籟 | p.126 L1 | `` | `Laí` | p.371 c3r3 | 0.00/0.97 | Todo genero de sonido, voz, ruido &c. | Todo genero de sonido, voz, ruido, &ᵃ. |
| 26 | 沚 | p.29 R2 | `` | `Chì` | p.91 c3r4 | 0.00/0.97 | Rebalso de agua. Agua rebalsada [right margin: 渚 T 3 p  | Rebalsa de agua, agua rebalsada. |
| 27 | 鑕 | p.26 R2 | `` | `Chě̇` | p.82 c2r1 | 0.00/0.97 | genero de armas. | Genero de arma. |
| 28 | 橇 | p.40 R1 | `` | `Chuíᶜ` | p.122 c3r2 | 0.00/0.96 | vna tabla en q ponen la rodilla pª andar sobre el cieno | Una tabla en que ponen la rodilla para andar sobre el ç |
| 29 | 馥 | p.45 L1 | `` | `Fŏ` | p.135 c3r1 | 0.00/0.96 | Cosa olorosa. | Cossa olorosa. |
| 30 | 扅 | p.73 verso_col2 | `ŷ` | `Î` | p.218 c1r1 | 0.00/0.96 | El madero do Entra la Tarauilla de la puerta | El madero a do entra la tarabilla de la puerta. |
| 31 | 偵 | p.32 L1 | `` | `Chīm` | p.99 c1r3 | 0.00/0.96 | Esperar aguardar el criado su amo | Esperar aguardar e criado a su amo. |
| 32 | 瀍 | p.28 L1 | `` | `Chênᶜ` | p.86 c3r1 | 0.00/0.95 | Orilla cerca del Agua. | Orilla, çerca de el agua. |
| 33 | 紑 | p.43 R2 | `` | `Feû` | p.131 c3r2 | 0.00/0.95 | Seda Curada muy blanca. [right margin: 潔兒 K 28 p 25] | Seda curada muy blanda. |
| 34 | 輻 | p.45 L1 | `` | `Fŏ` | p.135 c2r3 | 0.00/0.95 | Los rayos de la rueda. | Los rayos de las ruedas. |
| 35 | 鶯 | p.82 L1 | `ȳng` | `Im̄` | p.246 c3r1 | 0.00/0.95 | vn paxaro muy amarillo | Un paxaro muy amarillo. |
| 36 | 蟠 | p.43 L2 | `` | `Fân` | p.130 c1r4 | 0.00/0.95 | Cosa Enroscada. vt quando la culebra duerme. | Cossa enrroscada ut quando la culebra duerme. |
| 37 | 懥 | p.30 L2 | `` | `Chí` | p.94 c2r2 | 0.00/0.95 | Enfado. enojo. la inquietud q queda despues del Enojo.  | Enfado, enojo, inquietud, que queda despues del enojo. |
| 38 | 麩 | p.46 L1 | `` | `Fû` | p.139 c1r3 | 0.00/0.95 | ollejos de Trigo o Cevada. Los salvados | Ollejos de trigo, o cebada, los salbados. |
| 39 | 栴 | p.27 R1 | `` | `Chēn` | p.84 c3r2 | 0.00/0.94 | vna Madera olorosa | Una madera olorosa. |
| 40 | 紵 | p.37 L1 | `` | `Chǜ` | p.113 c2r1 | 0.00/0.94 | vna seda muy buena | Una seda muy buena. |
| 41 | 砆 | p.46 L1 | `` | `Fû` | p.139 c2r1 | 0.00/0.94 | vna piedra q se parece al diamante. | Una piedra que se parece al diamante. |
| 42 | 丞 | p.32 R2 | `` | `Chîmᶜ` | p.101 c1r3 | 0.00/0.94 | El privado. El tiniente. assi le llaman los Mandes | El privado, el tiniente, assi le llaman a los mandarine |
| 43 | 轤 | p.136 L1 | `` | `Lû` | p.402 c1r4 | 0.00/0.94 | Cabestrante. polea. | ! Cabrestante, polea. |
| 44 | 馡 | p.44 L2 | `` | `Fī` | p.133 c1r4 | 0.00/0.94 | vn genero de olor. | Un genero de olor. |
| 45 | 倕 | p.40 L2 | `` | `Chuîᶜ` | p.122 c1r2 | 0.00/0.93 | Apellido de vno. | Apellido de uno. |
| 46 | 囂 | p.49 R2 | `` | `Gaô` | p.149 c3r2 | 0.00/0.93 | Tumulto. Voceria. Confusion de vozes. | Tumulto, vozeria, confussion de voçes. |
| 47 | 埕 | p.32 R2 | `` | `Chîmᶜ` | p.101 c2r4 | 0.00/0.93 | Patio. Sementerio. = marta vana. | Patio, cementerio martava=na. |
| 48 | 藾 | p.126 L1 | `` | `Laí` | p.371 c3r4 | 0.00/0.93 | vna yerba olorosa y picante. | Una yerva olorosa y picante. |
| 49 | 躔 | p.28 L1 | `` | `Chênᶜ` | p.86 c2r3 | 0.00/0.93 | ~ tù lineas q anda el sol Los astros ~ Los signos por d | 1. tú. Lineas que anda el sol, y astros los signos, por |
| 50 | 珵 | p.32 R2 | `` | `Chîmᶜ` | p.101 c3r2 | 0.00/0.92 | Vna piedra preciosa. | Una piedra preciossa. |

## 5. Top 50 Spanish Gloss Divergences (Shared Hanzi, Same/Close Rom `≥0.80`, `gloss_sim < 0.25`)

| # | Hanzi | Leiden Rom | SBB Rom | Leiden Ref | Leiden Gloss (snippet) | SBB Ref | SBB Gloss (snippet) | Sim (R/G) |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 欿 | `K‘àn` | `Kànᶜ` | p.95 R1 | gueco. vazia hoyo. vt s.a Tristeza = no bastar. 不足 mào  | p.288 c1r1 | 0 | 1.00/0.00 |
| 2 | 猝 | `çǒ` | `Çŏᶜ` | p.15 R1 | 遽也 p. 犬暴逐人也 倉 | p.50 c3r1 | Idem. | 1.00/0.00 |
| 3 | 菻 | `Mâ` | `Mâ` | p.138 L2 | ajonjoli ut S.a | p.409 c1r1 | Ydem. | 1.00/0.00 |
| 4 | 螫 | `[xě]` | `Xĕ` | p.207 L1 | 虫行毒也 | p.587 c3r2 | Picar, hincar el aguijon, enconar la ponçoña, esconders | 1.00/0.00 |
| 5 | 賾 | `çĕ` | `Çě` | p.4 R1 | 深也 隱也 雜 yè | p.16 c3r1 | Todo. | 1.00/0.00 |
| 6 | 醁 | `Lǒ` | `Lŏ` | p.135 R2 | Lîng ~ vino famoso. | p.401 c2r1 | 0. | 1.00/0.00 |
| 7 | 騾 | `Lô` | `Lô` | p.134 R2 | Id. | p.398 c2r4 | Mula, o mulo. | 1.00/0.00 |
| 8 | 僑 | `c^ Kiao` | `Kiâoᶜ` | p.104 R1 | [margin: 旅寓而居 yè c 15 f 11 p 3] | p.314 c1r4 | 1. Çâi. Presumpsion. | 0.89/0.00 |
| 9 | 恌 | `[c/ Tiāo]` | `Tiāo‘` | p.190 L1 | [above: tiao] 偷薄也 19 f 2 | p.544 c2r2 | Hurtar. | 0.89/0.00 |
| 10 | 佛 | `pǐ` | `Piě` | p.161 R1 | ~ iě traza de he. robusto. ~ mǎo 輔 弼 K. 25 f. 19 | p.470 c3r4 | ^ . | 0.80/0.00 |
| 11 | 牽 | `c/ Kiēn` | `Kiēnᶜ` | p.107 L1 | Llevar de la mano. asir assi. ^ in inducir. 連 yè c 83 f | p.322 c2r1 | 1. In. Induzir al caqueteando, llevar, tomar de la mano | 0.89/0.01 |
| 12 | 牙 | `yâ` | `Yâ` | p.74 recto_col2 | Muelas. Cormillos ^ chỳ dientes y muelas ^ chāng palill | p.223 c1r2 | Las muelas, o colmillos. 1. chám. palillos = 1. kiā, l, | 1.00/0.02 |
| 13 | 大 | `Tá` | `Tá` | p.182 L2 | grande. abultado grueso. ^ fū gran Mand.n lo chú arique | p.524 c1r3 | Maior, magnus. a. um. segun di=ze quantidad, moles ite, | 1.00/0.02 |
| 14 | 砍 | `K‘àn` | `Kànᶜ` | p.95 R2 | Id. | p.288 c1r4 | Cortar como leña, la cabeza &ᵃ. — 1. Teûᶜ. Degollar, co | 1.00/0.02 |
| 15 | 羅 | `Lô` | `Lô` | p.134 R2 | Saya Cedaço. ~ vàng red. Laço p.a coger aues. ~ Kīng ag | p.397 c3r3 | Saī. 1. Cedaço = laço = 1. Vàm. Red para animales. 1. K | 1.00/0.02 |
| 16 | 虛 | `hiū` | `Hiū` | p.63 verso_col1 | vacio. vano. valdio. queto. frustra ^ vû nada ^ Kià fal | p.188 c3r3 | Vanus, a, m, fofo devilitado. jò. careçer = hiū siám. f | 1.00/0.03 |
| 17 | 保 | `pào` | `Pào` | p.156 L2 | guardar ut Dios. ~ iêu id. ~ hú cuidar ut del enfermo o | p.454 c1r4 | Conservar, sustentar, cuidar, mirar para alguno . V.g.  | 1.00/0.03 |
| 18 | 料 | `Leáo` | `Leáo` | p.128 L2 | provider 612p13 etiam falsò 613f3. çây ~ los materiales | p.378 c1r4 | Los materiales, o erramientas gene=rice. Chĕ. 1. Materi | 1.00/0.03 |
| 19 | 所 | `[Sò]` | `Sò` | p.178 L2 | relativo ut ^ ǒ iúng lo q̃ se vsa o lo q̃ sirve ^ ỳ por | p.512 c3r3 | Lugar. Λ. Çáy = Λ. Yúm. Lo ne=cessario, lo qual = Λ. Ỳ. | 1.00/0.03 |
| 20 | 魚 | `yû` | `Yû` | p.85 L1 | Pexe. pescado. h.e Sin letras. h.e vulgar. ^ mung ignor | p.256 c2r3 | Peçe, pescado, generiçe . 1 . cù . guevas de pescado .  | 1.00/0.03 |
| 21 | 監 | `Kiēn` | `Kién` | p.106 L1 | Regnum aula et populus qui in aulam admittebatur. 啓 ^ I | p.321 c3r4 | 1. Sīn. Mirar lo de dentro, penetrar lo v.g. Dios, letr | 1.00/0.03 |
| 22 | 拾 | `[xě]` | `Xĕ` | p.206 R2 | num.o de diez. 10. xēu ^ recojer la c.a poner la a reca | p.586 c2r3 | Ydem. | 1.00/0.04 |
| 23 | 隔 | `Kě` | `Kĕ` | p.96 R2 | diuidir. apartar. Diuision. apartam.to inter. Atrauesar | p.291 c1r3 | Dividir, apartar, divicion, apartamiento distar, atrave | 1.00/0.04 |
| 24 | 厝 | `çú` | `Çú‘` | p.16 R1 | [margin:] 置也 p 22; Colocar quietud. sociego casa ^ lŷ d | p.53 c1r2 | Cassa. | 1.00/0.04 |
| 25 | 泫 | `hiuèn` | `Hiuèn` | p.64 verso_col2 | Ablar con lacrymas. palabras assi. vt rocio o agua. | p.191 c2r4 | O! | 1.00/0.04 |
| 26 | 甡 | `[Sīn]` | `Sīn` | p.176 L1 | Andar muchos juntos o estar assi ut Soldados andar en b | p.507 c3r3 | Cafila. | 1.00/0.04 |
| 27 | 親 | `çīn` | `Çīnᶜ` | p.12 L2 | Kŷ ^ mù fù mù. mi Pe y Me legitimos. çù hijo legitimo ^ | p.41 c2r1 | túi. 1. l, çhó. 1. desponçalias. Pᵒ. ymᶜ. el en persona | 1.00/0.04 |
| 28 | 千 | `çīen` | `Çiēnᶜ` | p.10 L1 | mill. vvān mil vezes de mil. xēmen todo caso. por ningu | p.35 c2r3 | Mil. | 1.00/0.04 |
| 29 | 結 | `Kiě` | `Kiě` | p.104 R2 | Anudar. ocupar. dar fin. chūng rematar ^ chīng constar  | p.314 c3r2 | Atar (su contrario desatar). Kiāy. Laçada, añudar, traç | 1.00/0.05 |
| 30 | 干 | `Kān` | `Kān` | p.94 R2 | Pertenecer. tocarle. yù go mô ^ q. mo me toca a mi. ^ l | p.285 c3r3 | 1. Cím. Cosa limpia. 1. Pertenecer, tocarle, quebrantar | 1.00/0.05 |
| 31 | 看 | `K‘án` | `Kánᶜ` | p.95 R2 | mirar sin percebir lo q. es. ^ Kiēn ver y p.cebirlo. ^  | p.288 c2r1 | Mirar, veer, pensar, piensalo, pareçer a la vista, adve | 1.00/0.05 |
| 32 | 翿 | `[Táo]` | `Táo` | p.186 L2 | vnos como plumages de los dançantes ^ tão vnas garçotas | p.534 c1r2 | Bailar. | 1.00/0.06 |
| 33 | 溥 | `p'ù` | `Pùᶜ` | p.168 L1 | grande. amplio En toda parte o lugar. 大 K. 29 p. 9 廣 yè | p.488 c1r2 | Ydem, ut supra. | 1.00/0.06 |
| 34 | 簀 | `çĕ` | `Çě` | p.4 R1 | 簟也 c1 f 19 mōg v. i. b.; Petate hecho de ojas de cañas  | p.16 c3r2 | Petate. | 1.00/0.06 |
| 35 | 賊 | `çĕ` | `Çě` | p.4 R1 | 劫殺人曰^ c1 f 59 l 5 劫也 盜也 k1 f 26 l 7; ladron táo ^ idem. | p.16 c2r4 | Ladron. | 1.00/0.06 |
| 36 | 秋 | `çīeu` | `Çiēuᶜ` | p.10 R2 | Otoño ^ tīen tiempo de otoño ^ fūng viento de otoño ^ l | p.37 c2r2 | Otoño. | 1.00/0.06 |
| 37 | 寢 | `çìn` | `Çìnᶜ` | p.12 R2 | Dormir ^ mŷ dormir a sueño suelto. pǒ gān sīĕ durmiendo | p.42 c1r4 | Dormir. | 1.00/0.06 |
| 38 | 諼 | `hiuēn` | `Hiuēn` | p.63 recto_col2 | vna yerba vt supra. [right:] 忘也 p2 p34 詐也 | p.190 c3r2 | Olvido. | 1.00/0.06 |
| 39 | 產 | `chàn` | `Chân‘` | p.24 L2 | 生 yè + 18 f 22 p 6. Parir. brotar, o producir la tierra | p.74 c3r2 | Vide, çhàn‘. | 1.00/0.07 |
| 40 | 冒 | `maó` | `Maó` | p.139 R2 | Traspasado del norte, o agua, o pasar el viento norte o | p.412 c3r2 | 1. Yù lâŷ. A un que lleva venir, o ir a alguna parte ne | 1.00/0.07 |
| 41 | 翿 | `[Táo]` | `Táo` | p.186 L2 | ỳ tão garçotas en las hastas de las banderas q̃ son de  | p.534 c2r1 | Bailar. | 1.00/0.07 |
| 42 | 補 | `pù` | `Pù` | p.167 R1 | rehazer. recuperar. adereçar. remendar. remediar. ~ çú  | p.486 c3r1 | 1. Ceú. l. Tiēnᶜ. 1. Augmentar, añadir a lo ya hecho =  | 1.00/0.07 |
| 43 | 緊 | `Kìn` | `Kìn` | p.109 R2 | apretado apretar. presto. priessa. colerico. hào ^ c.a  | p.330 c2r2 | 1. Xīn. Camissa o bestidos jun=to a las carnes, apretad | 1.00/0.07 |
| 44 | 就 | `çíeu` | `Çiéu` | p.10 R2 | luego. pues. ^ lây, luego vendra ^ xí assi es. esso es  | p.37 c1r3 | Partᵃ. y de illacion de ayuda sus romanzes Vᵉ. el arte, | 1.00/0.07 |
| 45 | 絕 | `çĭuĕ` | `Çiuĕ` | p.13 R2 | Cortar. interrompir. excluir. extinguir totalmte ^ hào  | p.45 c1r3 | Estremadamente, muy, 1. totalmente. 1. hàò, estremado,  | 1.00/0.07 |
| 46 | 洩 | `siě` | `Siĕ` | p.173 R2 | ~ léu tresminarse ut agua por rendijas etiam moraliter  | p.501 c3r2 | Λ. Yŏ. Medecina purgatoria, purgar, descubrir la o secr | 1.00/0.07 |
| 47 | 洒 | `xà` | `Xà` | p.204 L2 | Id. [right: 高 峻 貌 f 11] | p.580 c1r4 | Regar, roçiar, esparçir. ʌ. Xùi. Mear: hablando castame | 1.00/0.08 |
| 48 | 綯 | `[Tâo]` | `Tâo‘` | p.186 R2 | dar garrote apretar con cordeles. 絞 yè t 15 f 17 p 9. a | p.535 c3r1 | Texer. | 1.00/0.08 |
| 49 | 頑 | `vôn` | `Vôn` | p.203 R1 | iû ^ duro. Terco. insensato. inutil. ^ xòa Entretenerse | p.578 c2r2 | Duro, insensible, hombre insensato rudo sin provecho, n | 1.00/0.08 |
| 50 | 三 | `sān` | `Sān` | p.170 L1 | numo. de 3. çāy ~ omnino ut qdo. se excusan en cortesia | p.492 c2r3 | 3. Numero. | 1.00/0.08 |

## 6. Remaining Hanzi-Slip Candidates Post-Overlay (26 Pairs)

Pairs from the Leiden-only and SBB-only sets sharing identical base romanization and high Spanish gloss similarity (`≥0.72`), representing graphic variants or residual OCR slips for future visual verification:

| # | Norm Rom | Leiden Hanzi | SBB Hanzi | Gloss Sim | Leiden Ref | SBB Ref | Leiden Gloss (snippet) | SBB Gloss (snippet) |
| ---: | --- | --- | --- | ---: | --- | --- | --- | --- |
| 1 | `kiao` | 暾 (`Kiào`) | 曒 (`Kiào`) | 1.00 | p.104 (101v-102r L1) | p.312 (308 c2r2) | Dia claro. | Dia claro. |
| 2 | `yen` | 盐 (`yên`) | 塩 (`Yên`) | 1.00 | p.79 (f.76v-77r R1) | p.238 (234 c2r4) | Sal | Sal. |
| 3 | `nie` | 陧 (`Niě`) | 隉 (`Niĕᶜ`) | 1.00 | p.150 (f. 146v-147r L2) | p.440 (436 c3r4) | peligro. | Peligro. |
| 4 | `hiuen` | 蜎 (`hiuèn`) | 𧕬 (`Hiuèn`) | 0.95 | p.64 (f.61v-62r verso_col2) | p.191 (187 c3r1) | El modo de andar de los gusanos. | Modo de andar de los gusanos. |
| 5 | `hiao` | 獶 (`hiāo`) | 𤠔 (`Hiāo`) | 0.93 | p.59 (f.56v-57r recto_col2) | p.179 (175 c1r2) | Temeridad presuncion. | Temeridad presumpçion. |
| 6 | `leu` | 𧱟 (`Lêu`) | 𧱈 (`Leû`) | 0.92 | p.128 (f. 124v-125r R2) | p.379 (375 c1r3) | Berraco viejo. | Verraco, viejo. |
| 7 | `cheu` | 魗 (`Chêu`) | 謉 (`Chêuᶜ`) | 0.92 | p.28 (f. 25v-26r R2) | p.89 (85 c1r1) | Aborrecerlo hecharlo de si. | Aborrecer, hechar de si, |
| 8 | `pao` | 𠰹 (`p'âo`) | 炰 (`Pâoᶜ`) | 0.89 | p.157 (153v-154r L1) | p.455 (451 c3r4) | ahullar bramar. ~ hêu ahullido del tigre. | Aullar, bramar = ^ . Heū . = Aullar el tigre  |
| 9 | `kiuen` | 羂 (`Kiuén`) | 罥 (`Kiuén`) | 0.89 | p.113 (110v-111r R2) | p.342 (338 c3r4) | Laço o Laçada coger con laço. | Laço, o laçada, coger assi con lazo. |
| 10 | `lieu` | 桺 (`Lièu`) | 栁 (`Lieù`) | 0.80 | p.132 (f. 128v-129r L2) | p.390 (386 c2r4) | ~ xú el arbol Sauce ~ tiâo las ramos o mimbre | Sauze, arbol. 1. Tiâo. Las ra=mas o mimbras s |
| 11 | `tao` | 鞀 (`Tâo`) | 鼗 (`Tâo‘`) | 0.79 | p.186 (182v-183r R1) | p.535 (529 c2r2) | [variants: 鼗 鞉] ^ kù vn modo de panderillos q | ʌ . Kù . Un modo de pandero o sonajas que toc |
| 12 | `kao` | 槀 (`Kaò`) | 稾 (`Kào`) | 0.79 | p.96 (f.93v-94r L2) | p.289 (285 c3r4) | Minuta. Borrador en q. se Escriue o p.a Escri | Minuta, borrador, en que se escrive. Chàoᶜ. 1 |
| 13 | `lien` | 蘝 (`Lièn`) | 蘞 (`Lièn`) | 0.78 | p.131 (f. 127v-128r R1) | p.388 (384 c2r3) | vna yerba. | Una yerva. |
| 14 | `ko` | 鞈 (`Kŏ`) | 韐 (`Kŏ`) | 0.77 | p.116 (113v-114r L1) | p.348 (344 c1r1) | vn vestido militar. Cuero o Coleto. | Un vestido de soldados cuero o coleto |
| 15 | `no` | 衂 (`nǒ`) | 衄 (`Nŏᶜ`) | 0.77 | p.152 (148v-149r R1) | p.446 (442 c1r1) | ~ hiǔe sangre de las narizes. | Sangre de las nariçes. ʌ. Niuĕᶜ. |
| 16 | `ma` | 痲 (`Mâ`) | 痳 (`Mâ`) | 0.77 | p.138 (f. 134v-135r L2) | p.409 (405 c1r4) | Sarampion. ~ tièn pecas pecoso ~ chū salir le | Sarampion, pecas = ^. Liên. Pecoso, pecas. Ch |
| 17 | `nie` | 齧 (`Niě`) | 囓 (`Niĕᶜ`) | 0.77 | p.150 (f. 146v-147r L1) | p.439 (435 c3r2) | ~ chỳ rechinar o roer con los dientes q. se o | Rechinar, roer con los dientes que se oyga. ʌ |
| 18 | `keu` | 耇 (`Keù`) | 耉 (`Keù`) | 0.76 | p.98 (f.95v-96r L2) | p.295 (291. c1r2) | De mucha Edad. de Edad decrepita vt de 80 año | De mucha edad, de decrepita. Ut de 80. 100. a |
| 19 | `mo` | 麼 (`Mô`) | 麽 (`Mô`) | 0.76 | p.143 (f. 139v-140r R2) | p.424 (420 c2r4) | xîn ~ que c.a? que ay? que quieres como. iāo  | Como? Xín mò. Que cossa? que ay? que quieres? |
| 20 | `keu` | 褠 (`Keū`) | 鞲 (`Keū`) | 0.75 | p.98 (f.95v-96r L1) | p.294 (290 c2r3) | Linterna de bexuco. Entoldar por el frio la C | Entoldar por el frio, la casa. |
| 21 | `cu` | 眥 / 睚 (`çú`) | 眦 (`Çú˙.`) | 0.75 | p.17 (f.14v-15r R1) | p.56 (52. c1r4) | Parpago de los ojos. las pestañas; no los pel | Parparo de los ojos las pesta=ñas o pestañas  |
| 22 | `mu` | 氀 (`Mû`) | 氁 (`Mû`) | 0.74 | p.145 (f. 141v-142r R1) | p.429 (425 c3r1) | xergamas baxa q. la otra lana. o pelo aspero  | Jerga. o. a un mas basta &ᵃ. que la tiña, lan |
| 23 | `kio` | 鞫 (`Kiŏ`) | 諊 (`Kiŏ`) | 0.74 | p.111 (108v-109r L2) | p.335 (331 c1r1) | andar averiguando ut el juez 鞠 id. [margin: 推 | Andar a veriguando, ut el juez ahondando en l |
| 24 | `kio` | 髺 (`Kiŏ`) | 𩭼 (`Kiŏ`) | 0.73 | p.111 (108v-109r L2) | p.335 (331 c1r2) | Cabello hermoso. vistoso. | Cabello hermoso, bistoso, ut de Absalom. |
| 25 | `luon` | 圞 (`Luôn`) | 圝 (`Luôn`) | 0.73 | p.138 (f. 134v-135r L1) | p.408 (404 c2r4) | Tuôn ~ C.a redonda circular ut la luna llena. | Cossa redonda, circular: como la luna. Tuôn.  |
| 26 | `lien` | 蘝 (`Liên`) | 蘞 (`Liên`) | 0.72 | p.131 (f. 127v-128r L2) | p.387 (383 c3r3) | piě ~ vna yerba medicinal. | Una yerva medicinal. Pĕ. 1. |

## 7. Unique Hanzi Samples (Leiden-Only: 849 | SBB-Only: 442)

### 7.1 Sample Leiden-Only Hanzi (First 50 of 849; complete list in JSON)

| Hanzi | Count | Page / Pos | Romanization | Spanish Gloss (snippet) |
| --- | ---: | --- | --- | --- |
| 㝱 | 1 | p.146 R2 | `Múng` | idem ut Supra. Sueño &c |
| 䁑 | 1 | p.70 verso_col1 | `hū` | 張目 |
| 䛂 | 1 | p.71 verso_col2 | `hûng` | Tumulto de vozes. |
| 䛭 | 1 | p.56 verso_col2 | `héng` | Encenderse la cosa. Enonarse en ira. Encenderse en ira la casa. |
| 䰞 | 1 | p.12 R1 | `çîn` | tacho o, carahay con pies |
| 丟 | 1 | p.192 R1 | `Tiēu` | ^ tiáo Echar arrojar algo por ay. ^ tỳ id. ^ Kỳ id. |
| 並 | 1 | p.163 R1 | `píng` | Simul. juntamte. &c ut sa. |
| 亙 | 1 | p.97 R2 | `K‘èng` | 亘 |
| 亞 | 1 | p.74 recto_col2 | `yá` | El q. Tiene lo 2.do lugar en algo = Auentajar a alguno: mà lŷ ^ El n.e |
| 什 | 1 | p.206 R2 | `[xě]` | ^ ssú c.a ^ vuě kien c.a negocio. |
| 仉 | 1 | p.22 R1 | `chàng` | matris meng tsi nomen. |
| 仕 | 1 | p.180 L2 | `[Ssú]` | gobernar. tener a su Cargo. |
| 仡 | 1 | p.106 L1 | `c/ Kĭ` | 勇也 堅壯也 t 19 f 44 |
| 伻 | 1 | p.157 R1 | `pēng` | 使 yè 急 yè p. |
| 似 | 1 | p.180 L1 | `Ssú` | parecerse asemejarse. Siáng ^ id. Kièn ^ parecerse. ^ xỳ parece de ver |
| 伾 | 1 | p.159 R1 | `p'ȳ` | 有力也 K. 29 p. 4 |
| 佔 | 1 | p.27 R1_bottom | `` | 視 ~ 畢 vel ~ 偪 piě leviter et strictim alicujus libri sensum attingere  |
| 佻 | 1 | p.190 L1 | `[c/ Tiāo]` | 輕 ^ levis et delicatus voluptatib.s immers. 矢 1. f 28 |
| 佽 | 1 | p.18 L1 | `çú` | 助 yè p 3 p 28 |
| 侄 | 2 | p.26 R1 | `` | çù descendiente ~ nân sobrino |
| 侉 | 1 | p.118 R1 | `c/ Kuá` | ^ 毗 corpus debile. 夸 心 貌 presumptio superbia v. etiam Kōu |
| 侫 | 1 | p.151 R1 | `níng` | 口才也 J. 19 p. 29 |
| 俐 | 1 | p.130 L2 | `Lý` | Lîng ~ Ladino: agudo: Experto perspicas. |
| 俴 | 1 | p.9 R2 | `çíen` | 淺 yè p 3 f 34 |
| 倐 | 1 | p.63 recto_col1 | `hiǔ` | repentinam.te impruiso sin pensar. in ictu oculi. |
| 倘 | 2 | p.23 L2 | `châng` |  |
| 倞 | 1 | p.127 R2 | `Leáng` | 遠也 索也 ... longè remotus. m.3.f72 |
| 倥 | 1 | p.124 L1 | `c\ Kùng` | ^ 偬 pressé de faire quelque chose c 12 p 8 事多 yè c 28 p 4. |
| 值 | 2 | p.26 R2 | `` | valor de la cosa. recompense C 5 p 9. aequum, seu justum C 3 p 1. ven  |
| 偄 | 2 | p.92 L2 | `Jû` | Letrados. |
| 偌 | 1 | p.90 R1 | `Jè` | Tanto pet. Jè tá tam grandis B. |
| 偟 | 1 | p.67 verso_col2 | `hoâng` | 徬 J8 p36 ... |
| 偯 | 1 | p.73 verso_col2 | `ỳ` | planctum cessare. plangendi finem facere L. 1. f21 |
| 傒 | 1 | p.57 recto_col2 | `hỳ` | 待 yě s2 f37 1.5 |
| 傴 | 2 | p.86 L1 | `yù` | Modo de andar torcido el cuerpo. |
| 僩 | 1 | p.61 recto_col2 | `hién` | 威嚴兒 p2 p30 |
| 僾 | 2 | p.48 R1 | `` | voz de admiracion vt ay. |
| 儇 | 1 | p.114 L1 | `Kiuén` | 慧 yè 利 yè 疾 yè p. |
| 儵 | 1 | p.190 L1 | `Tiâo` |  |
| 児 | 1 | p.202 R1 | `ûl` | idem ut S.a |
| 党 | 1 | p.184 L1 | `Tàng` | vn nomb.e fam.a |
| 兩 | 1 | p.127 R2 | `Leáng` | particula numeralis carruum quid in vno curru duae sunt rotae Kū Sān p |
| 内 | 1 | p.152 R2 | `núy` | Dentro en lo into. etiam moraliter ~ váy dentro y fuera |
| 冞 | 1 | p.170 L2 | `sān` | 冒 yè K. 30 f. 29 |
| 冩 | 1 | p.173 R1 | `siè` | Escrivir &c ut sa. |
| 冫 | 1 | p.163 L2 | `pīng` | yelo. Carambano. ~ pién alcanfor oloroso &c. ut sa. |
| 冰 | 1 | p.163 L2 | `pīng` | hiélo. Carambanos. ~ pién alcanfor oloroso. fǎ ~ distribuir el Rey los |
| 冱 | 1 | p.71 verso_col1 | `hú` | v. hǒ id. sigf.on [left margin:] 沍寒 閉塞也 p2 f29 p2 |
| 划 | 1 | p.66 recto_col1 | `hoâ` | idem cum 找 v. tcheou tsào |
| 刵 | 1 | p.202 R2 | `úl` | 截耳 t 4 f 45 |

### 7.2 Sample Berlin SBB-Only Hanzi (First 50 of 442; complete list in JSON)

| Hanzi | Count | Page / Pos | Romanization | Spanish Gloss (snippet) | Latin Interlinear |
| --- | ---: | --- | --- | --- | --- |
| 与 | 1 | p.260 c3r4 | `Iù` | Do . das. |  |
| 业 | 1 | p.232 c2r2 | `Yĕ` | Hacienda, officio, ocupaçion exerçicios, acrecentamiento, o  |  |
| 丢 | 1 | p.552 c1r2 | `Tiēu` | Echar, arrojar algo. ^. Leào. l. ^. Tiào. l. ^. Kýᶜ. | ejicere |
| 乩 | 1 | p.297 c3r4 | `Kī` | Los instrumentos con que hazen juegos de manos, embustes tod |  |
| 亜 | 1 | p.223 c3r1 | `Yá` | El que tiene el 2.° lugar en algo aventaxar a alguno. | sup[er]o |
| 仂 | 1 | p.375 c2r3 | `Lě` | (De tres partes) la una parte. |  |
| 仌 | 1 | p.475 c2r4 | `Pīm` | Yelo . | v. hião; glacies |
| 佺 | 1 | p.45 c3r3 | `Çiuēnᶜ` | Hombres que no mueren. |  |
| 侊 | 1 | p.201 c2r4 | `Hoàm` | Atolondrado sin entendimiento. |  |
| 俏 | 1 | p.29 c1r2 | `Çiáoᶜ` | Hacendoso, agil, presto, agraçiado, y fanfarron. | gratiosus; [remissions matrimonii ?] |
| 倉 | 1 | p.8 c3r2 | `Çāmᶜ` | 1 Panera granero tambobo troje. 1. çhǒ, de improviso de repe | horrea |
| 借 | 1 | p.29 c2r3 | `Çié` | Prestar, o emprestar, o tomar prestado = aprovecharse de alg | commodare; utilē capere |
| 値 | 1 | p.92 c2r4 | `Chí` | Valer, valor, suceder, pertenecer, tocar, encontrar a caso,  | ptinet |
| 偊 | 1 | p.260 c3r1 | `Iù` | Mientras mas. | interim magis |
| 僛 | 1 | p.301 c1r2 | `Kīᶜ` | Meneos del borracho. [later hand: salt: ebrij] |  |
| 僴 | 1 | p.164 c3r4 | `Hàn` | Fuerte, magnanimo. |  |
| 僺 | 1 | p.27 c3r4 | `Çiào` | Aplicar lo que no es suyo usurpar adornarse o vestirse. | sumere; accomodare |
| 儌 | 1 | p.312 c1r4 | `Kiāo` | Falso, refalsado. |  |
| 儳 | 1 | p.12 c1r4 | `Çânᶜ` | Pala de hierro; gusanos malos de la seda. | pala ferrea; instrumentum schauffel; s.  |
| 再 | 1 | p.6 c2r2 | `Çái` | Otravez tornar en ninguna iterum repetirlo, volverlo etᵃ mas | V. in add.; iterum |
| 冦 | 1 | p.296 c2r2 | `Keúᶜ` | Ladron, pirata, salteador. |  |
| 决 | 1 | p.340 c2r3 | `Kiuĕ` | Sumirse el agua en la tierra de golpe = es çierto, forçoso,  | subito [?] |
| 凓 | 1 | p.387 c1r2 | `Liĕ` | Temblar (de frio. Hân) Liĕ |  |
| 刱 | 2 | p.111 c1r4 | `Choámᶜ` | Comenzar, heridas. ut supra. |  |
| 剥 | 1 | p.480 c1r3 | `Pŏ` | 1. Lŏ. Desollar = Descortezar. 1. Kŷᶜ = Caer, levantar : com | attritus, diminutus, augmentatus; 1. Kŷ. |
| 劗 | 1 | p.12 c2r1 | `Çânᶜ` | Adelgazar, con cuchillo componer. | subtiliare; cum cultello |
| 勲 | 1 | p.193 c2r4 | `Hiūn` | Mereçemientos, 1. chiĕ, l, 1. lâo. idem. |  |
| 匀 | 1 | p.271 c2r3 | `Iûn` | Kiūn . 1 . Ygualar tanto de uno como de otro . 1 . encorpora |  |
| 匵 | 1 | p.558 c1r1 | `Tŏ` | Xîm. ^. Relicario, custodia, agnus. | reliquarium |
| 却 | 2 | p.333 c3r1 | `Kiŏᶜ` | Esta esmodillo de la lengua, y co=locate antes de dezir la r | vere; aprehendo [?]; absolute certe [?] |
| 厓 | 1 | p.224 c3r1 | `Yaî` | Valladar, lindera alta. |  |
| 叅 | 1 | p.11 c1r2 | `Çānᶜ` | Mesclar etᵃ maeso de Campo. 1. chiáng. Capitan de Soldados d |  |
| 吪 | 1 | p.153 c3r3 | `Gô` | Rebolcarse, menearse los animales. |  |
| 咒 | 1 | p.87 c3r4 | `Chéu` | Idem. |  |
| 哉 | 1 | p.5 c3r4 | `Çāi` | Señal de admiracion. o exclamacion. o ut. o pia. o clemens.  | signum |
| 喨 | 1 | p.376 c3r2 | `Leám` | Amanecer, claridad, ut supra. |  |
| 嗟 | 2 | p.5 c1r1 | `Çā` | 1 tán interjecion suspirar. 1. hiù quexido, voz de apesarado | querela, vox afflicti |
| 噍 | 1 | p.27 c2r2 | `Çiāo` | Aflicion congoja de coraçon por algo. sīñ 1. | angustia; ex corde |
| 噯 | 1 | p.146 c3r1 | `Gài` | Voz de admiraçion, ay! |  |
| 嚵 | 1 | p.11 c3r4 | `Çânᶜ` | Saliba espumaxajo espuma. 1. tù, escupir. | saliva; spuma; [below]: — 讒 detrctator |
| 囓 | 1 | p.439 c3r2 | `Niĕᶜ` | Rechinar, roer con los dientes que se oyga. ʌ. Chìᶜ. | strido; imbuere [?] |
| 圝 | 1 | p.408 c2r4 | `Luôn` | Cossa redonda, circular: como la luna. Tuôn. ^. | [pencil above]: 38 |
| 圢 | 1 | p.553 c3r1 | `Tīᶜm` | ^. Tĕ pîm. Igualar las partes, mediarlas = Siām. 1. Tasar lo | taxo |
| 在 | 1 | p.6 c2r1 | `Çái` | Estar en lugar, en vivir, ser, segun que dize existᵗ o estar | V. in Add.; esse |
| 垾 | 1 | p.166 c1r2 | `Hán` | Las linderas que hazen a las tierras que juntan con rios. &ª |  |
| 堔 | 1 | p.556 c2r4 | `Tŏᶜ` | Sala, sepultura. |  |
| 堘 | 1 | p.595 c1r2 | `Xîm` | Vide chîngᶜ. |  |
| 堶 | 1 | p.555 c1r2 | `Tò` | Tierra dura, estar pendiente. | suspensus |
| 塩 | 1 | p.238 c2r4 | `Yên` | Sal. |  |
| 奕 | 1 | p.235 c2r4 | `Yĕ̇` | Sacar agua, ut de tinaja. tà xùi. | vas; haurire aqua~ |
