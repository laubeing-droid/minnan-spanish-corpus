# Phase 2 Diplomatic Transcription Summary: HAB Priority Batch A (Vol 12, Vol 01, Vol 04)

- **Source Group**: Book 3 / Group 2 — Herzog August Bibliothek (HAB Wolfenbüttel) `Cod. Guelf. 91.2 Extrav.` (《奧古斯特公爵圖書館菲律賓唐人手稿》, early 17th-century Manila/Moluccas Minnan Chinese manuscripts, upgraded to lossless HAB `max/` 300 dpi scans on 2026-12-23)
- **Batch Scope**: **3 volumes / 62 physical PDF pages** (6 HAB German license pages + 56 manuscript & binding plates)
- **P-04 Boundary Compliance**: Strict 100% adherence. All three volumes are Chinese-script Manila/Moluccas Hokkien manuscripts (plus Vol 01 `f.3r` European Latin/Dutch archival note). Zero DHS `source_M`, `source_R`, `T00–T99` tone codes, or synthetic Hokkien Romanization/Tâi-lô/IPA layers were generated. In Vol 12 《佛郎机化人話簿》 and Vol 01 loose glossary leaves, Chinese-character phonetic glosses (`phonetic_hanzi`) are transcribed diplomatically in Layer 1, with Spanish/Japanese cognate hints strictly isolated in `external_gloss_note`.

---

## 1. Deliverable Inventory & Quantitative Rollup

| Deliverable | Scope | Lines / Pages | Hanzi Lines | Glossary / Dialogue Entries | Unclear Spans | Encoding / Hygiene |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `literature/workspace_p2_hab/diplomatic_vol12_huabu.jsonl` | `14_HAB_91.2_Extrav_12` (Vol 12) | 28 lines (`p01–p28`) | 227 | 790 | 17 | UTF-8, LF-only (`cr=0`), 0 backslashes, P-04 clean |
| `literature/workspace_p2_hab/diplomatic_vol01_vol04.jsonl` | `03_HAB_91.2_Extrav_01` (23p) + `06_HAB_91.2_Extrav_04` (11p) | 34 lines (`23 + 11`) | 233 | 72 | 145 | UTF-8, LF-only (`cr=0`), 0 backslashes, P-04 clean |
| `literature/workspace_p2_hab/HAB_VOL12_01_04_SUMMARY.md` | Batch A catalog & phonetic highlights | — | — | — | — | UTF-8, LF-only (`cr=0`), 0 backslashes |
| **Rendered Tiles (gitignored)** | `literature/tiles/03_HAB_Extrav/{vol12,vol01,vol04}/` | 56 full + L/R halves + upright rotations | — | — | — | Crisp 1800–2200 px PNGs |

---

## 2. Volume-by-Volume Structural Catalog

### 2.1 Vol 12 (`14_HAB_91.2_Extrav_12`, 28 pages) — 《佛郎机化人話簿》

Because HAB catalogers bound and foliated this Chinese thread-bound booklet in European left-to-right order (`f.174r–194v`), the **Chinese logical reading order runs backwards** from `p24` (`194v`, original front cover) down to `p14` (`184v`, final written leaf), followed by blank leaves (`p13–p05`) and an attached Chinese envelope slip at the European front (`p03–p04`).

| PDF Pages | HAB Foliation | `section_type` | Contents & Entry Counts |
| --- | --- | --- | --- |
| `p01–p02` | `HAB_LICENSE_1–2` | `HAB_LICENSE` | HAB German online terms of use (CC BY-SA 3.0 DE) |
| `p03–p04` | `174r`, `174v / 175r` | `LETTER_ENVELOPE` | Attached envelope slip addressed to Manila Capitán Yangshi: `此函煩送去民希蠟奉 / 甲必單仰石收拆 / 左山寺叩首拜`, with sealing inscription `伍月初二日封` straddling the folded flap seam across `174r` and `174v`. At 300 dpi, the 3rd signature character clearly reads `寺` (resolving low-res `□` in earlier literature). |
| `p05–p13` | `175v / 176r` .. `183v / 184r` | `BLANK` | 9 blank double-page spreads. High-res inspection proves `p13` (`184r`) has **zero recto writing** — all visible dark ink is 100% mirror bleed-through soaked from `184v` (`p14` Left). |
| `p14` | `184v / 185r` | `GLOSSARY_AND_DIALOGUES` | Final dialogue sentence (`185r c01`: `纔自收了銀又提还不乜事`) + **74 supplementary unclassified lexical entries** (expressions, colors, garments, headgear, footwear, curtains/textiles). |
| `p15–p16` | `185v / 186r`, `186v / 187r` | `DIALOGUES` | **48 commercial/everyday Hokkien–Spanish dialogue sentences** (24 per spread; combined with `p14` `185r c01` = **49 full dialogues**, plus 4 sentence-length phrases at the tail of `人事門` on `p18` `189r` = 53 total conversational sentences, matching `HAB-01`). |
| `p17` | `187v / 188r` | `GLOSSARY_THEMATIC` | `鳥獸門` (20 entries), `采色門` (12 entries), `數目門` (50 entries: numerals 1–10,000 + Chinese/colonial weights & measures). |
| `p18` | `188v / 189r` | `GLOSSARY_THEMATIC` | End of `人事門` (12 entries), `身體門` (16 entries), `花木門` (26 entries), `器用門` (42 entries). |
| `p19–p21` | `189v / 190r` .. `191v / 192r` | `GLOSSARY_THEMATIC` | `人牧门` tail (10 entries on `p21`) + core `人事门` (329 entries across 3 full spreads: trade, litigation, daily verbs, social interactions). |
| `p22` | `192v / 193r` | `GLOSSARY_THEMATIC` | `時令门` cont. (33 entries: dates, months, times) + `人牧门` (62 entries: officials, clergy, kin, trades, `唐人〔支那〕`, `佛郎机`, `光棍`, `白賊`). |
| `p23` | `193v / 194r` | `GLOSSARY_THEMATIC` | `194r` blank inside cover; `193v` opens the glossary: untitled Astronomy section `天文門（原缺題）` (10 entries: `天`–`霧`), `地理門` (27 entries, incl. Manila Parián anchors `澗頭〔干示朥〕` & `澗尾〔力罗分陳〕`), `時令门` opening (18 entries). |
| `p24` | `194v` | `COVER_TITLE` | Original Chinese front cover: `佛郎机 / 化人話簿`. |
| `p25–p28` | `VD / VS / HS / HD` | `HAB_BINDING_COVER` | HAB vellum covers & pastedowns (`Extravag. 91.2`, inverted `91.2. Ms. Ext.` on `VS`). |

**Vol 12 Thematic Distribution (`790` total extracted pairs)**:
- `天文門（原缺題）`: 10 | `地理門`: 27 | `時令门`: 51 | `人牧门` (scribe form for `人物門`): 72 | `人事门`/`人事門`: 341 | `身體門`: 16 | `花木門`: 26 | `器用門`: 42 | `鳥獸門`: 20 | `采色門`: 12 | `數目門`: 50 | `會話`: 49 | `雜類補錄`: 74.

---

### 2.2 Vol 01 (`03_HAB_91.2_Extrav_01`, 23 pages) — 《利數簿》 + Loose Glossaries + European Note

| PDF Pages | HAB Foliation | `section_type` | Orientation & Key Contents |
| --- | --- | --- | --- |
| `p01–p02` | `HAB_LICENSE_1–2` | `HAB_LICENSE` | HAB German online terms of use |
| `p03` | `Ir` | `BLANK` | Blank front flyleaf (`I`) |
| `p04` | `Iv / 1r` | `GLOSSARY_THEMATIC` | `Iv` blank; `1r` **180° inverted** loose glossary leaf (49 legal/everyday Hokkien–Spanish pairs, e.g. `做賢人〔公台除〕`, `告示〔歐除〕`, `水退〔明无池〕`, `不在厝`). |
| `p05` | `1v / 2r` | `ACCOUNT_LEDGER` | Rotated **90° CCW** (verified upright at 90° CW): merchant cloth & credit ledger (`白布`, `連青`, `花被仔`, `竹布`, `標布`, `乂` = 錢). |
| `p06` | `2v / 3r` | `MIXED_GLOSSARY_AND_NOTE` | `2v` carries red HAB prancing-horse stamp + 4 **180° inverted** glossary pairs along outer left edge (`呾探`, `委負我`, `[墨迹不明]亏我`, `对頭`). `3r` carries pasted European Latin archival slip (resolved cleanly at 300 dpi: **`Fasciculus Codicum aliquot Sinensium / manu exaratorum, quibus prima / quoque sunt scripturae exercitia.`** — definitively resolving earlier low-res `[corcitia?]`) plus 17th-century Dutch/European cursive underneath (`pampieren vj ...`). |
| `p07–p11` | `3v / 4r` .. `7v / 8r` | `BLANK` | **High-res correction vs secondary literature**: `f.4r/4v` (`p07–p08`) are completely **BLANK** (along with `f.5–8r`), NOT a glossary leaf! |
| `p12` | `8v / 9r` | `MIXED_ACCOUNT_AND_GLOSSARY` | Rotated **90° CW** (verified upright at 90° CCW). `9r`: dated account ledger; **`8v` (`p12_L`)**: major discovery — a **17th-century Minnan–Japanese contact vocabulary leaf** (19 pairs, see §3.3 below)! |
| `p13–p18` | `9v / 10r` .. `14v / 15r` | `ACCOUNT_LEDGER` | Dated commercial ledgers (`p13–p17` rotated 90° CW; `p18_L` `14v` 0° upright; `15r` blank). Records dates (`五月十一日` through `十二月初二日`), trade goods (`白布`, `連青`, `蠟`, `銅古`, `銚仔`, `安息`, `烏珠仔`, `猪仔`, `金氏`), `乂` (錢) shorthand, `文/分/兩/斤/疋/升/埕`, and vertical `[勾銷]` cancellation strokes. |
| `p19` | `15v` | `BLANK` | Blank rear verso |
| `p20–p23` | `VD / VS / HS / HD` | `HAB_BINDING_COVER` | HAB vellum covers & pastedowns |

---

### 2.3 Vol 04 (`06_HAB_91.2_Extrav_04`, 11 pages) — Two Early-17th-Century Overseas Hokkien Letters

| PDF Pages | HAB Foliation | `section_type` | Orientation & Key Contents |
| --- | --- | --- | --- |
| `p01–p02` | `HAB_LICENSE_1–2` | `HAB_LICENSE` | HAB German online terms of use |
| `p03` | `54r` | `BLANK` | Blank guard leaf (`54`) |
| `p04` | `54v / 55r` | `LETTER` | `54v` blank; `55r` attached small envelope slip rotated **90° CCW** (verified upright at 90° CW): `四月廿一日封... / 此函煩送去惡党省台兄收拆 / 在米鹿国陳奇生寄` (Moluccas `米鹿国` to Oton `惡党`). |
| `p05` | `55v / 56r` | `LETTER` | `55v` blank; `56r` (0° upright) **Letter 1 — Chen Qisheng from the Moluccas (`米鹿国`) to Chen Laoxiansheng in Oton (`大都望省台陳老先生老大人 執事`)**: contains the core chronological anchor of the entire HAB collection (**`其米鹿国土番未降者多今又報紅毛赤鬚番欲來此征戰`** — Dutch VOC campaigns in the Moluccas, c. 1605–1610+), clove tax (`其丁香三分有其一抽佐`), and ship-pass fine (`立渠來此因無牌首帶來馬色耳袍欲罰三千文`). |
| `p06` | `56v / 57r` | `LETTER` | `56v` blank; `57r` (0° upright) **Letter 2 — Hu Xuan from Cebu (`霧` / `草艚來霧`) to Jiang Laodaren (`舊知右庽顧江老大人 臺下 / 末交胡軒頓首拜`)**: classical literary allusions (`綢繆`, `山人証`, `虎兕出押`, `賜決裁`) plus vernacular postscript (`汝契父臘承頂不理...`). |
| `p07` | `57v` | `BLANK` | Blank verso |
| `p08–p11` | `VD / VS / HS / HD` | `HAB_BINDING_COVER` | HAB vellum covers & pastedowns |

---

## 3. Vol 12 《佛郎机化人話簿》 Spanish-to-Hokkien Phonetic Transcription Highlights & Paleographic Findings

### 3.1 Systematic Hokkien-to-Spanish Phonetic Mapping Character Inventory (Observed in Vol 12)
Unlike DHS (which spells Hokkien using Spanish orthography), Vol 12 uses **early-17th-century Zhangzhou/Quanzhou Hokkien pronunciations of Chinese characters** to transcribe early modern Spanish (plus local colonial contact vocabulary):

| Function / Spanish Syllable Target | Recurring Phonetic Hanzi in Vol 12 | Verbatim Manuscript Examples (`headword_zh〔phonetic_hanzi〕`) |
| --- | --- | --- |
| Liquids & alveolar flaps (`-la/-lo/-ra/-ro/-da/-do`) | **`朥`**, `罗`, `劳`, `里`, `犁` | `天〔西朥〕` (*Cielo*), `星〔夕低朥〕` (*Estrella*), `澗頭〔干示朥〕` (*Castilla*), `石〔別朥〕` (*Piedra*), `硯〔珍堤朥〕` (*Tintero*), `帆〔迷朥〕` (*Vela*), `鋤頭〔亜沙朥〕` (*Azada*), `枕頭〔毛亜朥〕` (*Almohada*), `大銃〔知朥〕` (*Tiro*), `莫白賊〔勿不民知朥〕` (*Mentira*), `賖〔非亜朥〕` (*Fiado*) |
| Alveolar nasal/stop & palatal endings (`-na/-ne/-ta/-te/-to/-do`) | `仔`, `奴`, `踏`, `陳`, `條`, `堤` | `月〔輪仔〕` (*Luna*), `鼻〔勞里仔〕` (*Nariz*), `魚〔米食加奴〕` (*Pescado*), `城〔高踏〕` (*Cota*), `風〔綿陳〕` (*Viento*), `橋〔奔陳〕` (*Puente*), `澗尾〔力罗分陳〕` (*Rio Puente*), `鴨〔八條〕` (*Pato*), `鞋〔士巴條〕` (*Zapato*), `帶孝〔驢條〕` (*Luto*), `桌〔微廿〕` (*Mesa*), `床〔甘馬〕` (*Cama*) |
| Early modern Spanish sibilants (`s / ç / z / j / ch`) | `氏`, `示`, `士`, `西`, `须`, `如`, `廿`, `就` | `祖〔寮氏〕` (*Dios*), `青〔亜如〕` (*Azul*), `藍〔亜須如〕` (*Açul*), `白糖〔亜須加〕` (*Azúcar*), `頭〔甲微廿〕` (*Cabeza*), `目〔窩士〕` (*Ojos*), `手〔茅朥士〕` (*Manos*), `捌〔倭就〕` (*Ocho*), `天平〔弊士〕` (*Peso*), `鳥銃〔甲先士〕` (*Arcabuz*) |
| High-frequency conversational & commercial frames | `无心氏`, `要`, `印`, `巴六圭`, `公婆来`, `人雅罗`, `罗罢`, `工弥愚` | `无心氏` (*Vuestra Merced / Usted*), `要` (*yo*), `印` (*no*), `巴六圭` (*para que*), `公婆来` (*comprar*), `人雅罗` (*dinero*), `罗罢` (*ropa*), `工弥愚` (*conmigo*), `君申斜` (*conciencia*), `拔申斜` (*paciencia*), `甲必單` (*Capitán*), `公班年仔` (*compañía*), `麻那條` (*barato*), `妹膠罗` (*muy caro*) |
| Colonial & Southeast Asian / Iberian trade terms | Mixed Hokkien–Spanish–Malay/colonial lexemes | `一斤〔王加置〕` (*un cate*), `一两〔王代寅〕` (*un tael*), `一分〔王馬氏〕` (*un mas*), `一担〔黃丕具〕` (*un pico*), `一疋〔王因堤勞〕` (*un entero*), `一丈〔王勿劳氏〕` (*una braza*), `化人秤〔罗綿〕` (*romana*), `棹圍〔佛倫但〕` (*frontal*), `袈裟〔葛錕仔〕` (*casulla*), `和尚慢〔思單仔〕` (*sotana*), `女人慢〔万知仔〕` (*mantilla*) |

### 3.2 Paleographic Hallmarks & Copyist Anomalies Preserved Verbatim in Layer 1
1. **Cross-part glyph harmonization (`朥` vs `勝`)**: Ultra-high-res inspection confirmed that the extremely frequent phonetic character written `月` + cursive `勞` across `p14–p23` is consistently **`朥`** (Hokkien *lâ/lô*, representing Spanish `-la/-lo/-ra/-ro/-da/-do`), never `勝`.
2. **Scribe inversions & slips preserved verbatim (Trap 6)**:
   - `p23` (`193v`): `雨〔柔迷〕` (*nube* = cloud) and `雲〔驴微示〕` (*lluvia* = rain) are transposed in the original ink.
   - `p17` (`188r`): `壹〔黃氏〕` (*once* = 11) and `十一〔溫而〕` (*uno* = 1) are transposed in the original ink; `馬〔緬甲〕` (*vaca*?) and `牛〔鴿馬〕` (*caballo*?) likewise appear swapped.
   - `p22` (`193r`): category heading literally written `人牧门` (for `人物門`); `p23` (`193v`) `今郎` (for `今即`).
   - `p16` (`187r c05`): `毋年々強買貨` (copyist slip for `毋通強買貨`); `p18` (`189r c12` & `188v c03`): `菜子〔勿失熊廿〕` duplicated across facing leaves.
3. **17th-century Minnan vernacular calligraphy (Trap 5)**:
   - `犭` radical written like `ㄔ` in `猪`, `猪母`, `猫`, `独`.
   - Ming commercial cursive shorthand for **`銀`** (shaped like `尔/分`) occurs 6 times in Vol 12 dialogues (`p14` `185r c01`, `p15` `186r c08`, `p15` `185v c02`, `p16` `187r c09`, `p16` `187r c11`, `p16` `186v c12`), confirmed 100% by the corresponding Spanish phonetic gloss `人雅罗` (*dinero*); distinct from `尔罷` (`p15` `185v c01`, `p16` `186v c08`).
   - Consistent Ming cursive shorthand for **`頭`** across `指頭`, `拳頭`, `饅頭乾`, `斧頭`, `鋤頭`, `枕頭`, `叩頭`, `澗頭`, and `我` in cursive `'永'`-like form.

### 3.3 Bonus Discovery in Vol 01 (`f.8v`, `p12_L`): 17th-Century Minnan–Japanese Contact Vocabulary
High-resolution upright rotation (`vol01/p12_L_rot90ccw.png`) revealed that `f.8v` of Vol 01 — previously overshadowed by low-res blur and misattribution to `f.4` — is a **19-entry Minnan–Japanese vocabulary list** reflecting Manila's trilingual Sino–Spanish–Japanese commercial milieu (cf. the Japanese trading phrase on Vol 13 `f.249`):
- `水〔民之〕` (*mizu*), `酒〔沙校〕` (*sake*), `糖〔沙倒〕` (*satō*), `碗〔礁碗〕` (*chawan*), `扇〔王箕宜〕` (*ōgi*), `火〔希〕` (*hi*), `風〔枷布〕` (*kaze*), `星〔灰氏〕` (*hoshi*), `月〔之其〕` (*tsuki*), `柿〔膠其〕` (*kaki*), `柑〔眠干〕` (*mikan*), `飯〔民氏安娘〕`, `魚〔由殺〕`, `鹽〔奴鳥〕`, `飢〔分礁里〕`, `大日頭〔啞之甲〕`.
