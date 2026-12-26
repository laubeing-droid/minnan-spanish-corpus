# Wave 7 Loop 1: Parallel Copies Cross-Audit Report

Zero-visual-token programmatic alignment and divergence audit of the two parallel manuscript pairs.

## Pair 1A: Rome `20_Angelica_Ms60` vs Paris `19_BnF_Chinois9276`

### Source Locations & Inventory
- **Angelica Ms. 60** (`literature/workspace_p2_angelica60/diplomatic_p0001_0060.jsonl`, `p0061_0115.jsonl`, `p0116_0169.jsonl`): **169 pages**, **1077 entries**
- **BnF Chinois 9276** (`literature/workspace_p2_bnf9276/diplomatic_p0001_0089.jsonl`, `p0090_0178.jsonl`): **178 pages**, **1039 entries**

### Alignment Summary
| Metric | Count |
|---|---:|
| `matched_entries_total` | 1037 |
| `matched_in_sequence` | 1035 |
| `matched_reordered` | 2 |
| `matched_high_agreement_rom_and_gloss` | 957 |
| `romanization_divergences_lt_0_72` | 20 |
| `gloss_divergences_lt_0_65` | 5 |
| `angelica_only_unmatched` | 40 |
| `bnf_only_unmatched` | 2 |

- Angelica-only unmatched by section: `{'ZAZI_LEXICON_PRIMARY': 33, 'CONVERSATIONAL_PHRASES_PRIMARY': 7}`
- BnF-only unmatched by section: `{'ZAZI_LEXICON_PRIMARY': 1, 'CONVERSATIONAL_PHRASES_PRIMARY': 1}`

### Top 15 Pair 1A Wave 8 Crop Verification Candidates
| # | Category | Angelica (Page / Folio / Row) | BnF (Page / Folio / Row) | Angelica Entry | BnF Entry |
|---:|---|---|---|---|---|
| 1 | `ROMANIZATION_DIVERGENCE_SAME_GLOSS` | p.138 (p. 137 r9) | p.148 (p. 69 r9) | 乱 / `loam` / En vano. | `Svan` / En vano. |
| 2 | `GLOSS_DIVERGENCE_SAME_ROM` | p.147 (p. 146 r7) | p.158 (p. 74 r6) | 口 / `chuy` / boca | `huy.` / sĭncor. |
| 3 | `ROMANIZATION_DIVERGENCE_SAME_GLOSS` | p.112 (p. 111 r1) | p.122 (p. 56 r1) | 咳嗽 / `Sou` / Mascar. | `Pom` / Mascar. |
| 4 | `ROMANIZATION_DIVERGENCE_SAME_GLOSS` | p.148 (p. 147 r1) | p.160 (p. 75 r2) | 聼風泳 / `tamo bong eng` /  | `quie eng su` /  |
| 5 | `ROMANIZATION_DIVERGENCE_SAME_GLOSS` | p.150 (p. 149 r9) | p.144 (p. 67 r8) | 拘項 / `cu am` /  | `Cí sí mi lang` /  |
| 6 | `ROMANIZATION_DIVERGENCE_SAME_GLOSS` | p.150 (p. 149 r5) | p.162 (p. 76 r7) | 絞 / `ca` / tormᵗᵒ | `çha qha cu` / torm.to |
| 7 | `ROMANIZATION_DIVERGENCE_SAME_GLOSS` | p.42 (p. 41 r4) | p.52 (p. 21 r4) | 父 / `Pee` / Padre. | `Pœ.` / Padre. |
| 8 | `ROMANIZATION_DIVERGENCE_SAME_GLOSS` | p.78 (p. 77 r9) | p.88 (p. 39 r9) | 莫吉 / `Bo [墨迹不明]` / No es menester. | `Bo quig.` / No es menester. |
| 9 | `ROMANIZATION_DIVERGENCE_SAME_GLOSS` | p.110 (p. 109 r10) | p.120 (p. 55 r10) | 哮 / `Ha.` / Asma. | `He` / Asma. |
| 10 | `ROMANIZATION_DIVERGENCE_SAME_GLOSS` | p.147 (p. 146 r3) | p.158 (p. 74 r2) | 魚 / `hu` / pescado | `xu` / pescado. |
| 11 | `ROMANIZATION_DIVERGENCE_SAME_GLOSS` | p.147 (p. 146 r6) | p.158 (p. 74 r4) | 言 / `yan` / prabra | `Uosoí / yan` / prabra |
| 12 | `ROMANIZATION_DIVERGENCE_SAME_GLOSS` | p.148 (p. 147 r6) | p.162 (p. 76 r8) | 做案 / `çho an` / [墨迹不明] | `Cu thau am` /  |
| 13 | `GLOSS_DIVERGENCE_SAME_ROM` | p.54 (p. 53 r3) | p.64 (p. 27 r3) | 億 / `Ec.` / 100000 / 100 Veses 100[墨迹不明] | `Ec.` / 100000. |
| 14 | `GLOSS_DIVERGENCE_SAME_ROM` | p.150 (p. 149 r1) | p.162 (p. 76 r1) | 作狀 / `çho çhunc` / petᵒⁿ | `çho çhunc` / ono pet. |
| 15 | `ROMANIZATION_DIVERGENCE_SAME_GLOSS` | p.162 (p. 161 r5) | p.176 (p. 83 r7) | 去看乙了亦未 / `qhu qhoa líao a bue` /  | `Diao ya bue.` /  |

---

## Pair 1B: `B09` Díaz 1643 Leiden (`251p`) vs Berlin SBB (`612p`)

### Source Locations & Inventory
- **Leiden** (`literature/workspace_ext_b09_diaz_leiden/diplomatic_B09_Diaz_1643_Leiden_251p.jsonl`): **251 pages**, **7941 body entries** (+ 6638 radical index entries), **6561 unique single Hanzi** (40 placeholder/missing Hanzi)
- **Berlin SBB** (`literature/workspace_ext_b09_diaz_sbb/diplomatic_B09_Diaz_1643_SBB_612p.jsonl`): **612 pages**, **7179 body entries**, **6152 unique single Hanzi** (49 placeholder/missing Hanzi)

### Alignment Summary
| Metric | Count |
|---|---:|
| `shared_unique_hanzi` | 5721 |
| `leiden_only_unique_hanzi` | 840 |
| `sbb_only_unique_hanzi` | 431 |
| `paired_entry_instances` | 6505 |
| `paired_high_agreement` | 2692 |
| `romanization_divergences_lt_0_55` | 590 |
| `gloss_divergences_lt_0_25_same_rom` | 228 |
| `hanzi_slip_candidates_same_rom_high_gloss` | 47 |

### Romanization Initial Letter Distribution (Leiden vs SBB)
| Initial | Leiden Body | SBB Body |
|---|---:|---:|
| `c` | 1610 | 1458 |
| `f` | 153 | 235 |
| `g` | 202 | 201 |
| `h` | 722 | 636 |
| `i` | 884 | 804 |
| `k` | 914 | 1061 |
| `l` | 450 | 460 |
| `m` | 312 | 296 |
| `n` | 196 | 170 |
| `o` | 14 | 9 |
| `p` | 578 | 492 |
| `s` | 469 | 390 |
| `t` | 502 | 513 |
| `u` | 179 | 155 |
| `x` | 328 | 288 |

### Top 15 Pair 1B Wave 8 Crop Verification Candidates
| # | Category | Leiden (Page / Folio / Pos) | SBB (Page / Folio / Pos) | Leiden Entry | SBB Entry |
|---:|---|---|---|---|---|
| 1 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.77 (f.74v-75r L1) | p.230 (226 1_r4) | 窔 / `yào` / Lugar obscuro de la Casa. retrete. | 宎 / `Yaò` / Lugar obscuro de la cassa, retrete. |
| 2 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.25 (f.22v-23r R2) | p.79 (75 3_r1) | 懾 / `chě` / gran miedo. pauor. | 慴 / `Chě` / Gran miedo, pavor. |
| 3 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.80 (f.77v-78r R1) | p.241 (237 3_r2) | 灩 / `yén` / Resplandores viuos del agua. | 灧 / `Yén` / Resplandores, o, visos del agua. |
| 4 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.122 (insert tussen 118-119 (side B) + 119r R2) | p.363 (359 c1r4) | 褌 / `Kuēn` / faldas de los vestidos de las mugeres. | 裩 / `Kuēn` / Falsas de los vestidos de muge=res. |
| 5 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.130 (f. 126v-127r L2) | p.384 (380 3_r2) | 盠 / `Lý` / Discordes el int.or y el Ext.or | 盭 / `Lí` / Discordes el interior y el exterior. |
| 6 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.159 (155v-156r L2) | p.462 (458 c2r4) | 鞸 / `pý` / Kān ~ El coxinete o simile q. ponen sobre la silla del caballo. | 鞁 / `Pí` / El coxin o simile que ponen sobre la silla del cavallo . Kān . ^  |
| 7 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.33 (f. 30v-31r R2) | p.104 (100 2_r4) | 譖 / `Chín` / Levantar falso = deshazer algo acabarlo | 讚 / `Chín` / Levantar falso, deshacer alg.º acabarse assi. |
| 8 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.96 (f.93v-94r L1) | p.289 (285 2_r2) | 橰 / `Kāo` / Tequin de caña p.a botar la Embarcacion. | 搞 / `Kāo` / Tequin, caña para botar enbarcacion |
| 9 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.106 (103v-104r R1) | p.320 (316 3_r2) | 譣 / `Kièn` / afligir angustia. Angustiar. [margin: 蹇] | 謇 / `Kièn` / Afligere, angustia, angustiar. |
| 10 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.120 (117v-118r R1) | p.359 (355 c3r3) | 䯻 / `Kuéy` / vn adereço de Cabellos o tocado de mugeres. | 鬠 / `Kuéi` / Un aderezo de cavellera o tocado de las mugeres. |
| 11 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.93 (f.90v-91r L1) | p.281 (277 1_r2) | 銳 / `Júy` / Puntiagudo. afilado. agudo. El corte de Espada. | 鋭 / `Juí` / Punti agudo. Affilado, agudo. El corte de la espada por ser agudo |
| 12 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.76 (f.73v-74r R1) | p.228 (224 1_r2) | 么 / `yāo` / Dado de vna pinta. diablillo. El maldicion Suya. | 幺 / `Yaō` / Dado de una pinta, diablillo, es maldiçion. / cubus; unius macula |
| 13 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.140 (f. 136v-137r L1) | p.413 (409 c2r2) | 默 / `Mě` / Callar. pensar. ~ Kàn inspiracion ~ xý reuelacion. ~ Siàng medita | 黙 / `Mĕ` / Callar, pensar = ^. Càn. Inspiracion = ^. Xí. Revelacion ^. Siàm. |
| 14 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.191 (187v-188r R1) | p.549 (543 2_r2) | 巓 / `Tiēn` / xān ^ la Cumbre del monte. | 巔 / `Tiēn` / Principio = Xān . ʌ . La cumbre de el monte. |
| 15 | `HANZI_SLIP_SAME_ROM_AND_GLOSS` | p.84 (f.81v-82r R1) | p.255 (251 c1r4) | 棫 / `yŏ` / vna yerba particular. | 稢 / `Yŏ` / Un çacate o yerba particular. |
