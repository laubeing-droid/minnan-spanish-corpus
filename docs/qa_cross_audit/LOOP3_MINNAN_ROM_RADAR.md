# Loop 3: Full-Corpus Hokkien Romanization Syllable-Frequency Anomaly Radar

> **Policy**: `_external_refs/campbell_amoy/main.csv` is used strictly as a **read-only phonetic reference** (never used to overwrite or normalize diplomatic ink). Zero visual tokens spent.

## 1. Corpus Overview & Campbell Reference Coverage

- **Total romanized Hokkien syllable tokens analyzed**: 60,148
- **Unique normalized base syllables**: 4,223 (unique surface forms: 11,485)
- **Campbell Amoy reference (`main.csv`, 24,385 rows, 1,524 unique base syllables)**:
  - Token-level reference attestation (allowing 17th-c. Spanish-Hokkien & Dyer 1838 orthographic equivalences): **51,797 / 60,148 (86.12%)**
  - Type-level reference attestation: **1,183 / 4,223 (28.01%)**
- **Total flagged rare/illegal-looking anomaly types**: **2,160** (High priority `score >= 90`: **927**; Medium priority `60–89`: **1176**)

## 2. Per-Source Romanization Profile

| Source | Pages | Entries | Syllable Tokens | Unique Base Syllables | Singletons | Campbell Ref Token % | Flagged Anomaly Types |
|---|---:|---:|---:|---:|---:|---:|---:|
| `DHS` | 1103 | 21,211 | 45,426 | 3,684 | 2,340 | 85.65% | 2036 |
| `02_UB_Ms1027` | 122 | 1,284 | 3,197 | 279 | 83 | 96.37% | 15 |
| `HAB_14vols` | 461 | 0 | 0 | 0 | 0 | 0.0% | 0 |
| `22_AUST_Tomo211` | 10 | 336 | 3,550 | 374 | 103 | 84.85% | 73 |
| `B05_AUST_Tomo214Bis` | 10 | 230 | 433 | 193 | 98 | 89.84% | 10 |
| `B06_AUST_Tomo216` | 20 | 988 | 1,895 | 446 | 166 | 87.28% | 28 |
| `B12_Dyer_1838` | 81 | 2,748 | 5,647 | 549 | 60 | 84.19% | 19 |

*Note on `HAB_14vols`*: All 14 volumes (461 pages) use **phonetic Hanzi** (`904` glossary entries) rather than Latin-script Hokkien romanization; confirmed 0 Latin Hokkien tokens.

## 3. Anomaly Breakdown by Category

| Anomaly Reason | Flagged Types |
|---|---:|
| `FAILS_HOKKIEN_PHONOTACTICS` | 2090 |
| `OVERLONG_TOKEN_LEN` | 381 |
| `ILLEGAL_HOKKIEN_CODA` | 364 |
| `ILLEGAL_HOKKIEN_INITIAL` | 286 |
| `IMPOSSIBLE_CONSONANT_CLUSTER` | 143 |
| `NO_VOWEL_NON_NASAL` | 42 |
| `MIXED_CJK_LATIN_TOKEN` | 11 |
| `SPANISH_LATIN_DOCTRINAL_LOANWORD` | 9 |
| `EXPLICIT_UNCLEAR_GLYPH` | 7 |
| `STRAY_DIGIT_IN_SYLLABLE` | 2 |

## 4. Top 50 Wave 8 Crop Verification Candidates

| Rank | Score | Base | Raw Sample | Freq | Source(s) | Page / Folio | Reasons | Context |
|---:|---:|---|---|---:|---|---|---|---|
| 1 | 195 | `gzg` | `gzg84` | 1 | `DHS` | p.927 (889) | `STRAY_DIGIT_IN_SYLLABLE, NO_VOWEL_NON_NASAL, IMPOSSIBLE_CONSONANT_CLUSTER:gzg` | tañg chim gzg84. [残] |
| 2 | 185 | `vmd` | `Vmd` | 1 | `DHS` | p.867 (829) | `NO_VOWEL_NON_NASAL, IMPOSSIBLE_CONSONANT_CLUSTER:vmd, ILLEGAL_HOKKIEN_CODA:-d` | cuy cho :como sta Vmd. |
| 3 | 175 | `fng` | `fng` | 2 | `DHS` | p.408 (374) | `NO_VOWEL_NON_NASAL, IMPOSSIBLE_CONSONANT_CLUSTER:fng, ILLEGAL_HOKKIEN_INITIAL:f` | fng hōng seguro |
| 4 | 165 | `d` | `d` | 2 | `DHS` | p.497 (463) | `NO_VOWEL_NON_NASAL, ILLEGAL_HOKKIEN_INITIAL:d, ILLEGAL_HOKKIEN_CODA:-d` | hōe lōu, tyĕ lōu de quiam; con vella d l fuero. |
| 5 | 165 | `spj` | `S.P.J` | 3 | `22_AUST_Tomo211` | p.6 (Folio_35_Catecismo_Baptism_Limbo_Incarnation) | `NO_VOWEL_NON_NASAL, IMPOSSIBLE_CONSONANT_CLUSTER:spj, ILLEGAL_HOKKIEN_CODA:-j` | [L03] cǐ siǎ lāng chěy cuǎ; S.P.J. Jesu Christo chò lāng chǔ |
| 6 | 160 | `albricias` | `albricias` | 1 | `B06_AUST_Tomo216` | p.6 (Fol. 10v-11r) | `IMPOSSIBLE_CONSONANT_CLUSTER:lbr, ILLEGAL_HOKKIEN_CODA:-s, OVERLONG_TOKEN_LEN:9` | Vý sù + albricias |
| 7 | 160 | `cauchavchav` | `cauchaṽchaṽ` | 1 | `DHS` | p.629 (595) | `IMPOSSIBLE_CONSONANT_CLUSTER:vch, ILLEGAL_HOKKIEN_CODA:-v, OVERLONG_TOKEN_LEN:11` | cauchaṽchaṽ |
| 8 | 160 | `distribuihe` | `distribuihe` | 1 | `DHS` | p.1036 (998) | `IMPOSSIBLE_CONSONANT_CLUSTER:str, ILLEGAL_HOKKIEN_INITIAL:d, OVERLONG_TOKEN_LEN:11` | chu distribuihe |
| 9 | 160 | `schjuras` | `schjūras` | 1 | `DHS` | p.698 (664) | `IMPOSSIBLE_CONSONANT_CLUSTER:schj, ILLEGAL_HOKKIEN_CODA:-s, OVERLONG_TOKEN_LEN:8` | ûa pāy schjūras |
| 10 | 155 | `bch` | `Bch` | 1 | `DHS` | p.131 (102) | `NO_VOWEL_NON_NASAL, IMPOSSIBLE_CONSONANT_CLUSTER:bch, FAILS_HOKKIEN_PHONOTACTICS` | cag (Bch) |
| 11 | 155 | `ngn` | `ngn` | 1 | `DHS` | p.588 (554) | `NO_VOWEL_NON_NASAL, IMPOSSIBLE_CONSONANT_CLUSTER:ngn, FAILS_HOKKIEN_PHONOTACTICS` | Pōu poun ngn extrait de la le |
| 12 | 155 | `th` | `7th` | 1 | `22_AUST_Tomo211` | p.3 (Unnumbered_spread_Mandamientos_Sacramentos_ObrasMisericordia_14) | `STRAY_DIGIT_IN_SYLLABLE, NO_VOWEL_NON_NASAL, FAILS_HOKKIEN_PHONOTACTICS` | [R01, 7th Sacrament] Těy chǐt quiǎn Matrimonio, sī Pali cāng |
| 13 | 150 | `distapos` | `distapos` | 1 | `DHS` | p.391 (362) | `ILLEGAL_HOKKIEN_INITIAL:d, ILLEGAL_HOKKIEN_CODA:-s, OVERLONG_TOKEN_LEN:8` | li guyax torse. Li huy. di tan se; Li vi xoa huy. distapos |
| 14 | 150 | `formidad` | `formīdad` | 1 | `DHS` | p.712 (678) | `ILLEGAL_HOKKIEN_INITIAL:f, ILLEGAL_HOKKIEN_CODA:-d, OVERLONG_TOKEN_LEN:8` | pū̃ hap, ni cam formīdad. |
| 15 | 145 | `gz` | `gz` | 1 | `DHS` | p.638 (604) | `NO_VOWEL_NON_NASAL, ILLEGAL_HOKKIEN_CODA:-z, FAILS_HOKKIEN_PHONOTACTICS` | Gīm gīm gīm . gz margha . |
| 16 | 145 | `rodillas` | `rodillas` | 1 | `DHS` | p.564 (530) | `ILLEGAL_HOKKIEN_INITIAL:r, ILLEGAL_HOKKIEN_CODA:-s, OVERLONG_TOKEN_LEN:8` | cūi siāng cã ambas rodillas |
| 17 | 145 | `vf` | `v.f` | 1 | `DHS` | p.1040 (1002) | `NO_VOWEL_NON_NASAL, ILLEGAL_HOKKIEN_CODA:-f, FAILS_HOKKIEN_PHONOTACTICS` | quim v.f. chip |
| 18 | 145 | `vz` | `v:z` | 1 | `DHS` | p.379 (350) | `NO_VOWEL_NON_NASAL, ILLEGAL_HOKKIEN_CODA:-z, FAILS_HOKKIEN_PHONOTACTICS` | cǒẏ v:z. cǒh ūn. |
| 19 | 145 | `spt` | `S.p.t` | 2 | `22_AUST_Tomo211` | p.3 (Unnumbered_spread_Mandamientos_Sacramentos_ObrasMisericordia_14) | `NO_VOWEL_NON_NASAL, IMPOSSIBLE_CONSONANT_CLUSTER:spt, FAILS_HOKKIEN_PHONOTACTICS` | [L07] Těy sā quiǎn, S.p.t. Jesu Xpo, chǒt tǒ quǐ lâi, chěy q |
| 20 | 140 | `chuychau` | `chǔy.?.chàu` | 1 | `DHS` | p.316 (287) | `EXPLICIT_UNCLEAR_GLYPH, OVERLONG_TOKEN_LEN:8, FAILS_HOKKIEN_PHONOTACTICS` | chàu chǔy.?.chàu-caù |
| 21 | 140 | `fenfsu` | `feñfsû̃` | 1 | `DHS` | p.499 (465) | `IMPOSSIBLE_CONSONANT_CLUSTER:nfs, ILLEGAL_HOKKIEN_INITIAL:f, FAILS_HOKKIEN_PHONOTACTICS` | feñfsû̃. |
| 22 | 140 | `fengsit` | `fēng:sīt` | 1 | `DHS` | p.316 (287) | `IMPOSSIBLE_CONSONANT_CLUSTER:ngs, ILLEGAL_HOKKIEN_INITIAL:f, FAILS_HOKKIEN_PHONOTACTICS` | fēng:sīt. [疑:feng/seng] |
| 23 | 140 | `fengsu` | `feñgsû̃` | 1 | `DHS` | p.499 (465) | `IMPOSSIBLE_CONSONANT_CLUSTER:ngs, ILLEGAL_HOKKIEN_INITIAL:f, FAILS_HOKKIEN_PHONOTACTICS` | cán im feñgsû̃ |
| 24 | 140 | `fongcai` | `fongcai` | 1 | `DHS` | p.945 (907) | `IMPOSSIBLE_CONSONANT_CLUSTER:ngc, ILLEGAL_HOKKIEN_INITIAL:f, FAILS_HOKKIEN_PHONOTACTICS` | fongcai perra |
| 25 | 140 | `fonggu` | `fonggu` | 1 | `DHS` | p.945 (907) | `IMPOSSIBLE_CONSONANT_CLUSTER:ngg, ILLEGAL_HOKKIEN_INITIAL:f, FAILS_HOKKIEN_PHONOTACTICS` | fonggu buca |
| 26 | 140 | `gnros` | `gnros` | 1 | `DHS` | p.390 (361) | `IMPOSSIBLE_CONSONANT_CLUSTER:gnr, ILLEGAL_HOKKIEN_CODA:-s, FAILS_HOKKIEN_PHONOTACTICS` | Biū gnros. |
| 27 | 140 | `oaths` | `oaths` | 1 | `22_AUST_Tomo211` | p.4 (Marginal_folio_21_Confesionario_Version1_Mandamientos_1_to_4) | `IMPOSSIBLE_CONSONANT_CLUSTER:ths, ILLEGAL_HOKKIEN_CODA:-s, FAILS_HOKKIEN_PHONOTACTICS` | Questions 1-7 on swearing oaths ('chǐu chǔa' 咒誓) and testimo |
| 28 | 140 | `pangs` | `pangs` | 1 | `DHS` | p.873 (835) | `IMPOSSIBLE_CONSONANT_CLUSTER:ngs, ILLEGAL_HOKKIEN_CODA:-s, FAILS_HOKKIEN_PHONOTACTICS` | tai pangs. sau su. |
| 29 | 140 | `parents` | `parents` | 1 | `22_AUST_Tomo211` | p.4 (Marginal_folio_21_Confesionario_Version1_Mandamientos_1_to_4) | `IMPOSSIBLE_CONSONANT_CLUSTER:nts, ILLEGAL_HOKKIEN_CODA:-s, FAILS_HOKKIEN_PHONOTACTICS` | Questions 1-5 on honoring parents ('pě bù' 父母) and elders (' |
| 30 | 140 | `encircled` | `encircled` | 3 | `DHS` | p.349 (320) | `IMPOSSIBLE_CONSONANT_CLUSTER:rcl, ILLEGAL_HOKKIEN_CODA:-d, OVERLONG_TOKEN_LEN:9` | lày bīn (encircled) |
| 31 | 135 | `taparis` | `tapar.is（尾字母帶刪劃）` | 1 | `DHS` | p.900 (862) | `MIXED_CJK_LATIN_TOKEN, ILLEGAL_HOKKIEN_CODA:-s, FAILS_HOKKIEN_PHONOTACTICS` | pou tâ, tapar.is（尾字母帶刪劃） |
| 32 | 130 | `acncuntar` | `acncuntar` | 1 | `DHS` | p.746 (712) | `IMPOSSIBLE_CONSONANT_CLUSTER:cnc, OVERLONG_TOKEN_LEN:9, FAILS_HOKKIEN_PHONOTACTICS` | hīn acncuntar. |
| 33 | 130 | `aiabentro` | `aiabentro` | 1 | `DHS` | p.394 (365) | `IMPOSSIBLE_CONSONANT_CLUSTER:ntr, OVERLONG_TOKEN_LEN:9, FAILS_HOKKIEN_PHONOTACTICS` | baù aiabentro, baù xip cuì. |
| 34 | 130 | `alamcangpio` | `alamcangpio` | 1 | `DHS` | p.561 (527) | `IMPOSSIBLE_CONSONANT_CLUSTER:ngp, OVERLONG_TOKEN_LEN:11, FAILS_HOKKIEN_PHONOTACTICS` | pió cho alamcangpio. [残] |
| 35 | 130 | `alumbrar` | `alumbrar` | 1 | `DHS` | p.671 (637) | `IMPOSSIBLE_CONSONANT_CLUSTER:mbr, OVERLONG_TOKEN_LEN:8, FAILS_HOKKIEN_PHONOTACTICS` | chiô: ta luz alumbrar mirar de reflejo chiôgia. |
| 36 | 130 | `anchiosa` | `anchiosa` | 1 | `DHS` | p.1000 (962) | `IMPOSSIBLE_CONSONANT_CLUSTER:nch, OVERLONG_TOKEN_LEN:8, FAILS_HOKKIEN_PHONOTACTICS` | gui xien: guien anchiosa (第二詞有刪劃) |
| 37 | 130 | `banglang` | `bânglâng` | 1 | `DHS` | p.798 (760) | `IMPOSSIBLE_CONSONANT_CLUSTER:ngl, OVERLONG_TOKEN_LEN:8, FAILS_HOKKIEN_PHONOTACTICS` | pôa bânglâng |
| 38 | 130 | `bongliang` | `bôngliâng` | 1 | `DHS` | p.553 (519) | `IMPOSSIBLE_CONSONANT_CLUSTER:ngl, OVERLONG_TOKEN_LEN:9, FAILS_HOKKIEN_PHONOTACTICS` | bôngliâng. |
| 39 | 130 | `briempha` | `briempha` | 1 | `DHS` | p.491 (457) | `IMPOSSIBLE_CONSONANT_CLUSTER:mph, OVERLONG_TOKEN_LEN:8, FAILS_HOKKIEN_PHONOTACTICS` | hú chēng hú būn fanfarron pretention gufatar briempha |
| 40 | 130 | `bueypinche` | `bueypinche` | 1 | `DHS` | p.143 (114) | `IMPOSSIBLE_CONSONANT_CLUSTER:nch, OVERLONG_TOKEN_LEN:10, FAILS_HOKKIEN_PHONOTACTICS` | chēng sīn. bueypinche. |
| 41 | 130 | `campleng` | `campleng` | 1 | `DHS` | p.125 (96) | `IMPOSSIBLE_CONSONANT_CLUSTER:mpl, OVERLONG_TOKEN_LEN:8, FAILS_HOKKIEN_PHONOTACTICS` | cheng. [圈:campleng.] |
| 42 | 130 | `changlang` | `chânglâng` | 1 | `DHS` | p.798 (760) | `IMPOSSIBLE_CONSONANT_CLUSTER:ngl, OVERLONG_TOKEN_LEN:9, FAILS_HOKKIEN_PHONOTACTICS` | dî chânglâng |
| 43 | 130 | `chiangchiu` | `chiangchiù` | 1 | `DHS` | p.1096 (1058) | `IMPOSSIBLE_CONSONANT_CLUSTER:ngch, OVERLONG_TOKEN_LEN:10, FAILS_HOKKIEN_PHONOTACTICS` | ca chiangchiù. yā chiù de coro. |
| 44 | 130 | `chincheo` | `chincheo` | 1 | `02_UB_Ms1027` | p.25 (fol. 1r (unnumbered)) | `IMPOSSIBLE_CONSONANT_CLUSTER:nch, OVERLONG_TOKEN_LEN:8, FAILS_HOKKIEN_PHONOTACTICS` | chincheo |
| 45 | 130 | `chiunchu` | `chiunchu` | 1 | `DHS` | p.224 (195) | `IMPOSSIBLE_CONSONANT_CLUSTER:nch, OVERLONG_TOKEN_LEN:8, FAILS_HOKKIEN_PHONOTACTICS` | chiunchu. |
| 46 | 130 | `comprelteca` | `comprelteca` | 1 | `DHS` | p.438 (404) | `IMPOSSIBLE_CONSONANT_CLUSTER:mpr, OVERLONG_TOKEN_LEN:11, FAILS_HOKKIEN_PHONOTACTICS` | gou comprelteca |
| 47 | 130 | `congbong` | `cóng·bōng` | 1 | `DHS` | p.259 (230) | `IMPOSSIBLE_CONSONANT_CLUSTER:ngb, OVERLONG_TOKEN_LEN:8, FAILS_HOKKIEN_PHONOTACTICS` | hō cóng·bōng būy |
| 48 | 130 | `congcoui` | `congcoui` | 1 | `DHS` | p.834 (796) | `IMPOSSIBLE_CONSONANT_CLUSTER:ngc, OVERLONG_TOKEN_LEN:8, FAILS_HOKKIEN_PHONOTACTICS` | cang congcoui : canggou |
| 49 | 130 | `conplang` | `conplang` | 1 | `DHS` | p.491 (457) | `IMPOSSIBLE_CONSONANT_CLUSTER:npl, OVERLONG_TOKEN_LEN:8, FAILS_HOKKIEN_PHONOTACTICS` | chê conplang ony |
| 50 | 130 | `contrahaza` | `contrahaza` | 1 | `DHS` | p.606 (572) | `IMPOSSIBLE_CONSONANT_CLUSTER:ntr, OVERLONG_TOKEN_LEN:10, FAILS_HOKKIEN_PHONOTACTICS` | chòng quèng contrahaza bu lasiſſ. |

