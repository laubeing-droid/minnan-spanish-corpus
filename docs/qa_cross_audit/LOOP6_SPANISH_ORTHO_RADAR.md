# Loop 6: 16th–17th-Century Spanish Orthography & Abbreviation Anomaly Radar

## 1. Corpus Totals

- **Books scanned**: 8 (1,702 pages; 1,121 pages with Spanish text)
- **Total Spanish tokens analyzed**: 197,651 (24,794 unique normalized forms)
- **Diplomatic `ſ` (long-s) tokens preserved**: 0
- **Paleographic tilde/macron abbreviation tokens**: 8,058
- **Total flagged suspicious tokens**: **523** (High priority `score >= 90`: **27**)

## 2. Per-Book Spanish Orthography Profile

| Book | Pages | Spanish Pages | Total Tokens | `ſ` Tokens | Tilde/Macron Tokens | Flagged Anomalies |
|---|---:|---:|---:|---:|---:|---:|
| `17_BNE_MSS6040` | 315 | 154 | 29,084 | 0 | 367 | 85 |
| `20_Angelica_Ms60` | 169 | 82 | 1,498 | 0 | 54 | 5 |
| `19_BnF_Chinois9276` | 178 | 82 | 1,514 | 0 | 50 | 12 |
| `B05_AUST_Tomo214Bis` | 10 | 9 | 1,310 | 0 | 5 | 0 |
| `B06_AUST_Tomo216` | 20 | 19 | 2,819 | 0 | 47 | 0 |
| `B10_Varo_1703` | 147 | 107 | 33,484 | 0 | 1,401 | 153 |
| `B09_Diaz_1643_Leiden` | 251 | 220 | 81,456 | 0 | 4,471 | 188 |
| `B09_Diaz_1643_SBB` | 612 | 448 | 46,486 | 0 | 1,663 | 80 |

## 3. Anomaly Breakdown by Category

| Category | Count |
|---|---:|
| `IMPOSSIBLE_CONSONANT_CLUSTER` | 258 |
| `RARE_OR_MALFORMED_ABBREV` | 245 |
| `LONG_S_F_CONFUSION` | 18 |
| `U_N_MINIM_CONFUSION` | 5 |

## 4. Top 20 Paleographic Abbreviations Observed

| Token | Count | Sample Book / Page | Context |
|---|---:|---|---|
| `q̃` | 415 | `17_BNE_MSS6040` p.5 | intitulado Beng Sim Po Cam. q̃ |
| `años` | 130 | `17_BNE_MSS6040` p.17 | [margen] años antes □ |
| `sīn` | 119 | `B10_Varo_1703` p.91 | tūng kién leào iĕ sīn sīng. |
| `kūng` | 111 | `B10_Varo_1703` p.31 | viento. kūng, kons, justo. mūng, mons, agradecer. nûng, nôns |
| `tā` | 107 | `B10_Varo_1703` p.52 | tā, aquel. Gen. tā tiĕ, de aquel; &c. Plur. Nominat. |
| `año` | 95 | `17_BNE_MSS6040` p.55 | y de agudos Yngenios estan pobres el año y el mes el dia |
| `kīn` | 91 | `B10_Varo_1703` p.55 | vg, de madera, mŏ tiĕ; de oro, kīn tiĕ: estas son re- |
| `tiēn` | 76 | `B10_Varo_1703` p.34 | 2.º modo; iǒ xīng tiēn chè, kǒ hîng chīn xén lú, jǒ pǒ jên |
| `sēng` | 74 | `B10_Varo_1703` p.52 | Singular. Nom. sīen sēng: el maestro, Gen. sīen sēng |
| `xīn` | 74 | `B10_Varo_1703` p.66 | pĕ tiĕ. profundissimo, xīn xīn tiĕ. En algunas partes |
| `kiā` | 72 | `B10_Varo_1703` p.54 | particula tiĕ, vg. señor de casa, kiā chù; mandarin |
| `kīng` | 71 | `B10_Varo_1703` p.40 | de la Provª. de Nân kīng; y los de otras, donde se ha- |
| `chū` | 69 | `B10_Varo_1703` p.70 | chū kù; puerca, chū mù &c. |
| `tō` | 65 | `B10_Varo_1703` p.59 | tō, muchos. chúng, l chù, todos. iĕ lúi, los de una espe |
| `mañana` | 64 | `17_BNE_MSS6040` p.13 | co o necesitado por lo qual de la mañana a la noche |
| `fūng` | 64 | `B10_Varo_1703` p.31 | çsūng, tsons principal, chūng, tchons. medio. fūng, fons, |
| `kān` | 59 | `B10_Varo_1703` p.56 | ché iĕ kién çú iù gò vû kān. dizeselo à el, iù tā xŭe. |
| `chūng` | 56 | `B10_Varo_1703` p.31 | çsūng, tsons principal, chūng, tchons. medio. fūng, fons, |
| `xān` | 53 | `B10_Varo_1703` p.31 | pàn, pane, tabla. pînᶜ, pineᶜ pobre. xān chane, monte. xén. |
| `sū` | 51 | `B09_Diaz_1643_Leiden` p.3 | Andar sin tiento. apresuradamente. xīn sū. kiē. xèi^ ut yēn  |

## 5. Top 50 Suspicious Spanish Tokens for Wave 8 Crop Verification

| Rank | Score | Book | Page / Folio | Raw Token | Freq | Suggested Check | Reasons | Context |
|---:|---:|---|---|---|---:|---|---|---|
| 1 | 130 | `B09_Diaz_1643_Leiden` | p.82 (f.79v-80r) | `postquã` | 1 | `` | `RARE_TILDE_ABBREV:postquã, IMPOSSIBLE_ES_BIGRAM:tq` | nomen Regnatis fam.ae chāng quoè postquã Imp.or huŷn fa |
| 2 | 115 | `17_BNE_MSS6040` | p.9 (fol. 3r) | `xp̃na` | 1 | `` | `RARE_TILDE_ABBREV:xp̃na, ILLEGAL_3_CONSONANTS:xpn` | y tambien la traduccion primera de la doctrina xp̃na |
| 3 | 115 | `B09_Diaz_1643_Leiden` | p.27 (f. 24v-25r) | `maf` | 1 | `mas` | `F_FOR_LONG_S:maf->mas(ref_freq=525)` | hasta tuerta de Bandera. 之 yè p 3 p 21 maf [left margin |
| 4 | 115 | `B09_Diaz_1643_Leiden` | p.210 (206v-207r) | `p̃gtando` | 1 | `` | `RARE_TILDE_ABBREV:p̃gtando, ILLEGAL_3_CONSONANTS:pgt` | Averiguar. examinar. Inquerir por menudo ut el pleito ^ |
| 5 | 100 | `B09_Diaz_1643_Leiden` | p.15 (f.12v-13r) | `fer` | 2 | `ser` | `F_FOR_LONG_S:fer->ser(ref_freq=353)` | Regaton de la saeta ^ çīen ^ id. le fer qui est au bout |
| 6 | 97 | `17_BNE_MSS6040` | p.255 (126r) | `fie` | 1 | `sie` | `F_FOR_LONG_S:fie->sie(ref_freq=122)` | coßa que se fie deti por ningun caso la abras ni rompas |
| 7 | 96 | `B09_Diaz_1643_SBB` | p.273 (269) | `fol` | 1 | `sol` | `F_FOR_LONG_S:fol->sol(ref_freq=117)` | Vino famoso, acabado . iún jang . haçer vino vide . xín |
| 8 | 93 | `B09_Diaz_1643_Leiden` | p.90 (f.87v-88r) | `def` | 1 | `des` | `F_FOR_LONG_S:def->des(ref_freq=84)` | de Sabiduria. def Ciencia. ^ ^ Estar pendiente = lugar  |
| 9 | 92 | `B09_Diaz_1643_Leiden` | p.176 (172v-173r) | `fiēn` | 1 | `sien` | `F_FOR_LONG_S:fiēn->sien(ref_freq=77)` | çú ^ por orden. tíao ^ ordenar assi. udoc ^ orden de su |
| 10 | 92 | `B09_Diaz_1643_Leiden` | p.192 (188v-189r) | `fíng` | 1 | `sing` | `F_FOR_LONG_S:fíng->sing(ref_freq=70)` | fixar determinar Estatuir &c. iě ^ fixam.te pǐ ^ finalm |
| 11 | 90 | `B09_Diaz_1643_Leiden` | p.160 (156v-157r) | `Empldr` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:mpldr` | (left margin: 外也 C. 1 f. 2 p. 11) afuera. ~ hièn manife |
| 12 | 90 | `B09_Diaz_1643_Leiden` | p.47 (f. 44v-45r) | `Sepulchra` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:lchr` | ~ mù Sepulchro. çāng ~ Sepulchra. coram cita sepulchrū. |
| 13 | 90 | `B09_Diaz_1643_Leiden` | p.250 (245v-246r) | `camphre` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:mphr` | 飛 pour les oiseaux / 曰 on dit / 雌 le masle [unclear] /  |
| 14 | 90 | `B09_Diaz_1643_Leiden` | p.97 (f.94v-95r) | `enclluase` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:ncll` | Caldo generice. ^ tāy id. o enclluase viño. ^ tiâo cuch |
| 15 | 90 | `B09_Diaz_1643_Leiden` | p.211 (207v-208r) | `escnt` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:scnt` | muchos. todos. Generac. escnt.to ^ jîn ^ mîn la plebe.  |
| 16 | 90 | `B09_Diaz_1643_Leiden` | p.40 (f. 37v-38r) | `instrs` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:nstrs` | Soplar. ~ miě ~ xě apagar soplando ~ tūen ~ tífano. ~ l |
| 17 | 90 | `B09_Diaz_1643_Leiden` | p.125 (121v-122r) | `pulchrum` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:lchr` | ver. mirar &c. condes. oculis. mào ^ pulchrum visu. her |
| 18 | 90 | `B09_Diaz_1643_Leiden` | p.4 (f.1v-2r) | `sepulchrum` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:lchr` | Abitacion. 居也 habitar C1 f 6 p 6 室 yè. 10 p 90 墓 yè sep |
| 19 | 90 | `B09_Diaz_1643_Leiden` | p.79 (f.76v-77r) | `vrbs` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:vrbs` | nombre de vna Tierra. ^ Kcheōu fòu vrbs prov.ae chān tō |
| 20 | 90 | `B09_Diaz_1643_SBB` | p.470 (464) | `dr̃cho` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:drch` | Fù . ^ . Los grandes de los lados del Rey . Piě . El de |
| 21 | 90 | `B09_Diaz_1643_SBB` | p.176 (172) | `ingnre` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:ngnr` | 1. Çù. Cangrejo marisco ingnre. |
| 22 | 90 | `B09_Diaz_1643_SBB` | p.51 (47) | `instrmento` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:nstrm` | Un instrmento con que ha=cen señal en los templos para  |
| 23 | 90 | `B09_Diaz_1643_SBB` | p.454 (450) | `satisffho` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:sffh` | Estar harto, suficiente, satisffho, el vientre, o la ba |
| 24 | 90 | `B09_Diaz_1643_SBB` | p.119 (115) | `supulchros` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:lchr` | Ojo de aguja rotura, o avertura, en ebrar, vestirse, ca |
| 25 | 90 | `B10_Varo_1703` | p.23 (ms_provenance_VII_r) | `Marktflecken` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:rktfl` | Tojal, einem Marktflecken der portugiesischen |
| 26 | 90 | `B10_Varo_1703` | p.23 (ms_provenance_VII_r) | `Wunsch` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:nsch` | sie zu Kanton, auf den ausdrücklichen Wunsch des |
| 27 | 90 | `B10_Varo_1703` | p.23 (ms_provenance_VII_r) | `verschiedenen` | 1 | `` | `IMPOSSIBLE_4_CONSONANTS:rsch` | verschiedenen, theils in lateinischer theils in portu= |
| 28 | 89 | `B09_Diaz_1643_SBB` | p.104 (100) | `afir` | 1 | `asir` | `F_FOR_LONG_S:afir->asir(ref_freq=40)` | Afirmar lo, asentar algo afir,marlo front.ʳᵃ ençerra. |
| 29 | 87 | `B09_Diaz_1643_Leiden` | p.172 (168v-169r) | `fiú` | 1 | `siu` | `F_FOR_LONG_S:fiú->siu(ref_freq=22)` | ~ mào aparencia fisonomia. Kán ~ mirar la ventura por l |
| 30 | 87 | `B09_Diaz_1643_Leiden` | p.21 (f.18v-19r) | `fur` | 1 | `sur` | `F_FOR_LONG_S:fur->sur(ref_freq=23)` | [margin:] 莊敬也 c 2 f 26 l 9; Aiuno. Abstinencia de carne |
| 31 | 86 | `B09_Diaz_1643_Leiden` | p.150 (f. 146v-147r) | `TAf` | 1 | `tas` | `F_FOR_LONG_S:taf->tas(ref_freq=17)` | 法 yè TAf46 事 ~ 事 yè J10p36 |
| 32 | 85 | `17_BNE_MSS6040` | p.233 (115r) | `Szúnchu` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:sz` | Szúnchu Dize los que gouiernan an de velar sobre |
| 33 | 85 | `17_BNE_MSS6040` | p.119 (58r) | `adquirirlo` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:dq` | los por bueyes que no an de sauerlo adquirirlo en todo  |
| 34 | 85 | `19_BnF_Chinois9276` | p.172 (p. 81) | `Conqte` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:qt` | Conqte dio. |
| 35 | 85 | `19_BnF_Chinois9276` | p.100 (p. 45) | `qtos` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:qt` | Tu qeres qtos días menester. Que dias lo abra menester? |
| 36 | 85 | `B09_Diaz_1643_Leiden` | p.183 (179v-180r) | `Obviar` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:bv` | Convenir. ^ Jên cosa deuida. Oportet. hallar. topar suc |
| 37 | 85 | `B09_Diaz_1643_Leiden` | p.94 (f.91v-92r) | `advers` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:dv` | Desobedecer. contrauenir. rebeldia. gáo ^ Altiuez Sober |
| 38 | 85 | `B09_Diaz_1643_Leiden` | p.109 (106v-107r) | `advertirse` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:dv` | diligencia. tiento. cuidado ^ sīn atencion menuda. adve |
| 39 | 85 | `B09_Diaz_1643_Leiden` | p.23 (f.20v-21r) | `aliqd` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:qd` | Dexar burlado. Engañar assi vsar de trampas, dando mal  |
| 40 | 85 | `B09_Diaz_1643_Leiden` | p.40 (f. 37v-38r) | `aqlla` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:ql` | Genero. seminario ~ çù semilla gūnci = Sembrar. çāy ~ t |
| 41 | 85 | `B09_Diaz_1643_Leiden` | p.21 (f.18v-19r) | `mtpu` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:tp` | Puncon de la Cabeça v. mtpu rutrue quo tellus clauditur |
| 42 | 85 | `B09_Diaz_1643_Leiden` | p.47 (f. 44v-45r) | `porqria` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:qr` | ~ cāy Estiercol vasura Suciedad. ~ tù porqria propqria  |
| 43 | 85 | `B09_Diaz_1643_Leiden` | p.47 (f. 44v-45r) | `propqria` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:pq` | ~ cāy Estiercol vasura Suciedad. ~ tù porqria propqria  |
| 44 | 85 | `B09_Diaz_1643_Leiden` | p.168 (164v-165r) | `qtas` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:qt` | ~ çù t. ~ têu t. ~ hâng tienda botica in gne. Kāy ~ tĕ  |
| 45 | 85 | `B09_Diaz_1643_Leiden` | p.42 (f. 39v-40r) | `qtiebra` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:qt` | Regla y arte. y al punto. Esquina quadrada 桴 ~ qtiebra. |
| 46 | 85 | `B09_Diaz_1643_Leiden` | p.121 (118v + insert tussen 118-119 (side A)) | `quodvis` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:dv` | presentar algo de comidas ut S.a presente de Comida p.a |
| 47 | 85 | `B09_Diaz_1643_Leiden` | p.188 (184v-185r) | `remetponas` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:tp` | arrojar. Tirar. Echar ut en el rio o agua = parar el pe |
| 48 | 85 | `B09_Diaz_1643_Leiden` | p.40 (f. 37v-38r) | `riqza` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:qz` | Cª pesada. cûy ~ muy pesado o grave. ~ mîng de gde fama |
| 49 | 85 | `B09_Diaz_1643_Leiden` | p.154 (150v-151r) | `tplos` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:tp` | voz de los q. idolatran en los tplos |
| 50 | 85 | `B09_Diaz_1643_Leiden` | p.91 (f.88v-89r) | `vxor` | 1 | `` | `IMPOSSIBLE_ES_BIGRAM:vx` | hombre. nân ^ varon. niù ^ muger. fú ^ vxor casada. ^ p |

