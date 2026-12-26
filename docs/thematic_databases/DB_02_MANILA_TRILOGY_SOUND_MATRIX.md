# DB_02：馬尼拉三部曲（1593–1607）西班牙語／拉丁語↔1600年閩南語漢字音譯聲韻對音矩陣資料庫

> **資料庫定位**：本庫將 `COMP_03` 的 32 個核心詞群全面擴展、逐條覆核並糾誤為 **290 個完全落盤核實的西／拉→1600年漳州／馬尼拉閩南語純音譯詞群**（涵蓋 **553 種正字／異體寫法**、**6,009 條全本實證例次**、**1076 組音節級對音條目**），並以 1600 年早期近代西班牙語音系作為外部音值標尺，定量構擬 400 年前馬尼拉閩南語的聲母、韻母、入聲韻尾與白讀音值。
> **資料底本與非破壞性校訂層**：嚴格基於三部已封版原貌轉寫 JSONL（合計 `1,400` 頁、`209,900` 漢字）並於記憶體中非破壞性疊加 Wave 8 全部 55 條三部曲視覺覆核補丁（含 16 條 `CORRECTED`），旁參只讀 `_external_refs/campbell_amoy/main.csv`（1913 甘為霖《廈門音新字典》臺羅參考）。
> **配套檔案**：結構化全量 JSON [`DB_02_MANILA_TRILOGY_SOUND_MATRIX.json`](DB_02_MANILA_TRILOGY_SOUND_MATRIX.json) ｜ 音節對音平表 CSV [`DB_02_MANILA_TRILOGY_SOUND_MATRIX.csv`](DB_02_MANILA_TRILOGY_SOUND_MATRIX.csv)

## 一、三部曲語料總覽與 Wave 8 疊加層統計

| 典籍 | `source_id` | 頁數 | 漢字總數 | Wave 8 `CORRECTED` | 實證音譯詞群數 | 實證總例次 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| **1593_Shilu** 《無極天主正教真傳實錄》 (Juan Cobo, Manila 1593) | `18_BNE_R33396` | 164 | 24,328 | 3 | 10 | 20 |
| **1606_Bianlan** 《新刊僚氏正教便覽》 (Domingo de Nieva, Manila 1606) | `21_ONB_Sin282A_131DA152` | 559 | 67,109 | 9 | 114 | 2,868 |
| **1607_Gewu** 《新刊格物窮理便覽》 (Tomás Mayor / Luis de Granada, Manila 1607) | `B02_ONB_101F7281` | 677 | 118,463 | 4 | 227 | 3,121 |
| **合計（馬尼拉三部曲）** | **3 部木刻善本** | **1,400** | **209,900** | **16** | **290** | **6,009** |

## 二、相較 `COMP_03` 的五項關鍵學術糾誤與破譯

1. **ANGEL (`安歇`)**：Removed `安歇` (3 hits: 1606 Bianlan p.63 `遇見一馬房就在其中安歇` etc., ordinary Chinese 'to rest/lodge', NOT Spanish Ángel). Replaced with authentic phonetic transliterations `延奚黎氏 / 厎奚黎氏` (*Ángeles*) + full Nine Choirs of Angels from 1607 Gewu p.265.
2. **JUDEA (`如大 / 如太 / 猶太`)**：Removed all 3 false positives (`如大厦之将顛`, `如太阳之有`, `亦猶太陽之光` = ordinary Classical Chinese similes). Replaced with authentic phonetic ethnonyms `孚留氏 / 孚番氏 / 乎番氏` (*Judíos*) and `下迷番` (*Hebreos*).
3. **ARISTOTELES (`啞尼实道`)**：Re-identified all 6 occurrences of `啞尼实道無呂` (1607 Gewu p.412–414) as Hasmonean King **Aristóbulo** (Aristobulus I & II, defeated by Pompey `旁蔽`), NOT Aristotle.
4. **JESUS (`西士` in 1593 Shilu)**：Excluded 1593 Shilu `西士` (3 hits = 'Western friar/scholar', cf. Wave 8 W8-043) and 1607 Gewu p.12 `西士一千` (woodblock slip for `西土一千`) from the `JESUS` phonetic tally.
5. **GRACIA / CRISTO / MARIA / ESPIRITU (`膀/勝` & `兀` sound values)**：Resolved two systemic Ming-Manila woodblock paleographic graphic-loan laws: (1) `膀/勝/𦛨` across 20+ loanwords (`Gracia`, `Milagro`, `Pilato`, `David`, `Judas`, `Abraham`, `Barrabás`, `Malacca`, `Úrsula`, `Arabia`, `Ararat`, `Mérida`, `Serafín`, `Tola`, `Adah`, `Zillah`, `Débora`, `Datán`, `Emperador`, `Martina`, `Cofradía`, `Buenaventura`) is the Ming vulgar woodblock glyph for **`臘/臈` (`la̍h`)**, NOT `póng/sìng` (proved directly by `微臈` *Virago*, `沙臘` *Sara*, `花腊王` *Faraón*, `須腊` *Judá*, `馬勝甲` vs `蔴力甲` *Malacca*); (2) 3-stroke `兀` (and `元/乞/乙/无/厄`) in `奇兀实道` (*Cristo*), `媽兀啞` (*María*), `卑兀厨` (*Espíritu*), `交兀力` (*Caridad*) is the Ming vulgar woodblock shorthand for **`兒` (`jî/lî`)**, alternating freely with `厘` (`lî`) and `尼` (`nî`) for Spanish `/ɾi/`.

## 三、由 1600 年西班牙語音系反推 1600 年馬尼拉閩南語音值的十大發現

- **一、西語 d / l / ɾ / r 四音合流於 1600 閩南語 l-（兼及 n-/j- 交替）**：Early Modern Spanish /d/, /l/, tapped /ɾ/, and trilled /r/ systematically map to ~1600 Manila Hokkien l- (僚/寮/羅/黎/厘/里/礼/蘭/陵/呂/律/臘/勝/膀), with intervocalic /ɾi/ alternating freely among 厘 lî, 尼 nî, and vulgar 兒 (兀/元/乞/乙) jî/lî. Proves 1600 Zhangzhou Hokkien lacked a phonemic /d/ vs /l/ vs /r/ contrast.
- **二、明母白讀去鼻化（*m- > b-）精準對應西語濁雙唇音 b / v (/b~β/)**：Spanish b/v (/b~β/) is systematically rendered by Hokkien voiced oral bilabial b- Hanzi derived from Middle Chinese *m- (微 bî, 美 bí, 迷 bê, 默 bi̍k, 明 bîng, 民 bîn, 蜜 bi̍t, 無/巫 bû, 貓/猫 bâ, 梅 buê, 文 bûn, 万 bān), alongside bilabial p- (巴/卑/別/保). Proves 1600 Zhangzhou Hokkien already completed *m- > b- before oral rimes while retaining m- (媽/瑪/馬/麻/綿) for Spanish /m/.
- **三、疑母去鼻化（*ŋ- > g-）精準對應西語濁軟顎音 g / gu (/ɡ/)**：Spanish /ɡ/ maps cleanly to Hokkien voiced velar g- Hanzi (呀/牙 gâ in Gracia/Gabriel/Galilea/Comulgar, 敖 gô in Domingo/Gloria/Gregorio/Milagro/Mago/Antígono/Griegos, 倪 gê in Gregorio, 愚/遇 gû in Agustín/Augusto, 義 gī in Griegos), contrasting sharply with voiceless k- (奇/高/交/膠/干/果/咬) for Spanish /k/.
- **四、閩南語無唇齒擦音 /f/，系統以喉擦音 h-（間及重唇 p-/ph-）代譯**：Spanish /f/ overwhelmingly maps to Hokkien h- (灰 hue in Fe/Fénix, 花/華/伐 hua/hua̍t in Faraón/Fariseo/Faleg/Caifás/Josafat, 弗/佛/伏 hut/ho̍k in Francisco/Cofradía/Francos/Efraín, 輝/非 hui in África/Fiahirot, 盻 hē in Jafet), with minor bilabial p-/ph- (丕 phi in Confirmación/Emperador, 品 phín in Serafín, 卑 pi in Felipe).
- **五、活化石級音變證據：1593–1607 西語顎擦音 /ʃ~ʒ/ → 軟顎擦音 /x/（j, g(e,i), x）在同書雙軌並見**：Because 1593–1607 falls right in the middle of the Early Modern Spanish Great Sibilant Shift (/ʃ~ʒ/ → /x/), the Manila Trilogy preserves BOTH stages side by side in the same printing house: conservative palatal /ʃ~ʒ/ → Hokkien s- (西士 Jesús, 西呂沙陵 Jerusalén, 須習/唆習 José, 山羨 Juan, 沙果 Jacob, 术蘭 Jordán, 衰微 Jueves, 山西論里胃 Jerónimo, 微里矧 Virgen, 因間生舍 Indulgencia, 挨習道 Egipto, 微色果 México, 啞伐薩 Arfaxad, 啞黎山羅 Alejandro) vs innovative velar /x/ → Hokkien h- (山奚倫里冒 Jerónimo, 夏各 Jacob, 華錦 Joaquín, 和稅 Josué, 扶膀氏 Judas, 孚留氏 Judíos, 延奚黎氏 Ángeles, 微希里啞 Vigilia, 矣黎綿耶氏 Jeremías, 奚黎王 Gedeón, 奚省 Gosén, 奚西媽哖 Getsemaní).
- **六、閩南語入聲塞尾（-p/-t/-k/-h）與 sC 音節「實/述」對音律**：Spanish syllable-final stops/liquids are systematically captured by Hokkien checked codas -p/-t/-k: -b/-p → -p (習 si̍p in Egipto, 押 ap in Abdón/Absalón, 習 si̍p for 17c Josef); -d/-t/-l/-r → -t/-k (蜜 bi̍t in David, 力 li̍k/la̍t in Caridad/Humildad/Castidad/Trinidad/Ararat, 鬱 ut in Saúl/Aod, 乙 it in Otoniel/Malaleel, 伐 hua̍t in Josafat, 律 lu̍t in Emperador/Fiahirót, 滅 bia̍t in Gabriel, 骨 kut in Nacor); -c/-g → -k (益 ik in Iglesia/Lamec, 駱 lo̍k in Enoc/Sarug, 各 kok in Jacob, 歷 li̍k in Abimelec, 慄 li̍k in Faleg). Pre-consonantal -s- in s+stop clusters (Cristo, Agustín, Esteban, Bautista, Eucaristía, Hostia, España, Augusto) systematically maps to checked -t syllable 实/実 si̍t (or 述 su̍t), while word-final -s/-z maps to open epenthetic 氏 sī / 士 sū.
- **七、三套鼻音韻尾（-m/-n/-ng）完整存古**：1600 Manila Hokkien preserves final -m distinct from -n and -ng, faithfully capturing Latin/Biblical final -m (甚 sīm Sem, 甘 kam Cam, 錦 kím in Siquem/Joaquín, 談 tâm in Joatán, 南 lâm in Joram/Lamec, 臨 lîm in Limbo, 陰 im in Infierno, 心 sim in Simón, 蔭 ìm in Efraín, 三 sam in Sansón), while Spanish -n maps to -n (山/民/蘭/安/因/連/倫/順/万/罕) and -ng (陵/定/訟/松/王/朗/江/生/冥/明).
- **八、明末馬尼拉雕版兩大俗字假借音律（破譯「膀/勝/𦛨＝臘 la̍h」與「兀/元/乞/乙＝兒 jî/lî」）**：Cross-corpus syllable alignment resolves two long-standing philological puzzles in Pedro de Vera's woodblocks: (a) 膀/勝/𦛨 across 22+ distinct loanwords represents Ming woodblock vulgar 臘/臈 (Hokkien la̍h) for Spanish /la, ɾa, da/; (b) 3-stroke 兀 (plus 元/乞/乙/无/厄) across Cristo, Cristiano, María, Espíritu, Caridad, Eucaristía, Clímaco, Clemente, Griegos represents Ming woodblock cursive 兒 (Hokkien jî/lî) for Spanish /ɾi, li/.
- **九、活口白話層直接鎖定 1600 漳州閩南語音值**：Numerous transliterations rely strictly on colloquial Hokkien peh-ōe readings impossible in Mandarin or literary Chinese: 礁 ta (Santa/Atalía/Catalina/Dotán), 交/膠/咬 ka (Sacramento/Calvario/Caridad/África/Joacaz), 貓/猫 bâ (Barrabás/Babilonia/Bretaña/Valeriano/Barac/Abraham), 峇 bā (San Pablo), 茶 tê (Potestades), 識 bat (Barrabás/Tubalcaín), 嶺 niá (Armenia), 力 la̍t (Ararat/Malacca), 綿 mî (Misa/Milagro/Miércoles/Mithridates), 梅 buê (Buenaventura), 螺 lê (Caldea), 燋 ta (Taré), 仔 á (Celidonia/Persona), 双 sang (Alejandro).
- **十、1607 年馬尼拉西班牙語早見 yeísmo（/ʎ/ > /j/）萌芽**：Castilla is rendered both conservatively with lateral 蠟 la̍h (`干施蠟 / 干系蠟`, reflecting Castilian /ʎ/) and innovatively with palatal glide 耶 iâ (`干施耶` in 1607 Gewu p.454), capturing Andalusian/colonial yeísmo in Manila at 1607.

## 四、定量聲韻對音矩陣（聲母・韻腹・複輔音與韻尾）

### 4.1 聲母對應矩陣（Spanish/Latin Onset → ~1600 Hokkien Onset）

| 西／拉聲母 (IPA) | 音節類型總數 | 語料總例次 | 對應 1600 閩南語聲母（類型數／佔比／例次） | 代表譯字 | 例詞 |
| --- | ---: | ---: | --- | --- | --- |
| `Ø` | 160 | 754 | **`Ø`** (149, 93.1%, n=635); **`h`** (8, 5.0%, n=116); **`ts`** (1, 0.6%, n=1); **`l`** (1, 0.6%, n=1) | 啞、挨、耶、阿、安、唖 | Dios (礼音氏:音)；Anticristo (安治奇兀实道:安)；Espíritu Santo / Espíritu (挨氏卑兀厨山道:挨) |
| `s` | 106 | 1,490 | **`s`** (105, 99.1%, n=1470); **`k`** (1, 0.9%, n=20) | 山、沙、西、施、士、时 | Jesús / Jesú (西士氏:士)；Jesús / Jesú (西士:士)；Espíritu Santo / Espíritu (挨氏卑兀厨山道:山) |
| `ɾ` | 83 | 723 | **`l`** (76, 91.6%, n=666); **`n`** (6, 7.2%, n=52); **`b`** (1, 1.2%, n=5) | 黎、兀、膀、里、勝、罗 | Cristo (奇兀实道:兀)；Cristo (奇厘实道:厘)；Cristiano (奇兀实典儒:兀) |
| `t` | 82 | 823 | **`t`** (79, 96.3%, n=820); **`l`** (1, 1.2%, n=1); **`g`** (1, 1.2%, n=1); **`th`** (1, 1.2%, n=1) | 知、礁、道、厨、誅、多 | Cristo (奇兀实道:道)；Cristo (奇厘实道:道)；Cristo (奇尼实道:道) |
| `m` | 65 | 330 | **`m`** (41, 63.1%, n=255); **`b`** (22, 33.8%, n=70); **`l`** (2, 3.1%, n=5) | 媽、馬、麻、綿、冒、瑪 | Santísima Trinidad (山知氏瑪低黎力:瑪)；Ave María (啞迷媽尼啞:媽)；Santa María / María (山礁媽厘啞:媽) |
| `l` | 65 | 238 | **`l`** (64, 98.5%, n=235); **`Ø`** (1, 1.5%, n=3) | 黎、里、罗、勝、膀、陵 | Gloria (敖罗里耶:罗)；Ángeles (延奚黎氏:黎)；Arcángeles (亞奚江奚黎氏:黎) |
| `n` | 64 | 264 | **`n`** (30, 46.9%, n=59); **`l`** (13, 20.3%, n=20); **`Ø`** (10, 15.6%, n=122); **`j`** (7, 10.9%, n=59) | 那、懦、娘、拿、石、尼 | Persona (別孫那:那)；Demonio / Diablo (黎冽娘:娘)；Infierno (陰別懦:懦) |
| `b~β` | 57 | 194 | **`b`** (49, 86.0%, n=171); **`m`** (5, 8.8%, n=18); **`p`** (1, 1.8%, n=2); **`l`** (1, 1.8%, n=2) | 微、迷、默、猫、貓、民 | Ave María (啞迷媽尼啞:迷)；Virgen (微里矧:微)；Virtudes (微尔誅奚黎氏:微) |
| `ʃ~ʒ→x` | 53 | 917 | **`s`** (27, 50.9%, n=875); **`h`** (17, 32.1%, n=29); **`Ø`** (7, 13.2%, n=10); **`ph`** (1, 1.9%, n=2) | 西、羨、唆、沙、須、矧 | Jesús / Jesú (西士氏:西)；Jesús / Jesú (西士:西)；Virgen (微里矧:矧) |
| `d` | 50 | 1,924 | **`l`** (44, 88.0%, n=1910); **`n`** (2, 4.0%, n=2); **`k`** (1, 2.0%, n=5); **`p`** (1, 2.0%, n=5) | 黎、罗、力、勝、膀、蘭 | Dios (僚氏:僚)；Dios (寮氏:寮)；Dios (礼音氏:礼) |
| `k` | 48 | 229 | **`k`** (47, 97.9%, n=227); **`kh`** (1, 2.1%, n=2) | 高、交、干、果、偕、已 | Arcángeles (亞奚江奚黎氏:江)；Querubines / Querubín (佳庐民挨氏:佳)；Confirmación (光丕馬松:光) |
| `ts~s̪` | 37 | 181 | **`s`** (34, 91.9%, n=177); **`k`** (1, 2.7%, n=2); **`h`** (1, 2.7%, n=1); **`g`** (1, 2.7%, n=1) | 舍、鞘、施、沙、西、訟 | Gracia (呀膀舍:舍)；Gracia (呀勝舍:舍)；Principados (賓氏巴勝氏:氏) |
| `p` | 32 | 332 | **`p`** (30, 93.8%, n=323); **`b`** (1, 3.1%, n=8); **`ph`** (1, 3.1%, n=1) | 巴、卑、別、保、匏、褒 | Espíritu Santo / Espíritu (挨氏卑兀厨山道:卑)；Espíritu Santo / Espíritu (一氏卑尼厨山道:卑)；Persona (別孫那:別) |
| `f` | 16 | 48 | **`h`** (12, 75.0%, n=40); **`p`** (2, 12.5%, n=5); **`ph`** (2, 12.5%, n=3) | 花、灰、華、伐、盻、法 | Fe (灰:灰)；Fariseo (華黎西由:華)；Jafet (耶盻:盻) |
| `ɡ` | 16 | 125 | **`g`** (12, 75.0%, n=102); **`k`** (3, 18.8%, n=22); **`h`** (1, 6.2%, n=1) | 敖、呀、愚、遇、牙 | Comulgar (高冒呀:呀)；Domingo de Nieva (罗明敖黎石媽:敖)；Santo Domingo (山厨罗明敖:敖) |
| `kɾ` | 7 | 326 | **`k`** (7, 100.0%, n=326) | 奇、膠、居 | Cristo (奇兀实道:奇)；Cristo (奇厘实道:奇)；Cristo (奇尼实道:奇) |
| `ɡɾ` | 6 | 124 | **`g`** (5, 83.3%, n=123); **`k`** (1, 16.7%, n=1) | 呀、敖、倪、義 | Gracia (呀膀舍:呀)；Gracia (呀勝舍:呀)；Milagro (綿膀敖羅:敖) |
| `r` | 6 | 25 | **`l`** (5, 83.3%, n=23); **`h`** (1, 16.7%, n=2) | 羅、罗、膀、黎 | Román / Romanus (罗老蛮:罗)；Roboam (羅磨胃:羅)；Barrabás (猫膀識氏:膀) |
| `fɾ` | 5 | 31 | **`h`** (5, 100.0%, n=31) | 弗、伏、佛、輝 | Cofradía (高弗膀黎:弗)；San Francisco (山弗难系釋果:弗)；Efraín (挨伏來蔭:伏) |
| `dɾ` | 5 | 138 | **`l`** (4, 80.0%, n=137); **`t`** (1, 20.0%, n=1) | 礼、罗、羅、勝 | Padre (巴礼:礼)；San Pedro / Pedro (山敝罗:罗)；Alejandro (啞黎山羅:羅) |
| `bɾ` | 5 | 109 | **`b`** (3, 60.0%, n=99); **`l`** (2, 40.0%, n=10) | 猫、迷 | Abraham (啞猫膀漢:猫)；Bretaña / Britania (猫黎丹耶:猫)；Hebreo / Heber-番 (下迷番:迷) |
| `tɾ` | 4 | 6 | **`t`** (4, 100.0%, n=6) | 低、陀、厨、知 | Santísima Trinidad (山知氏瑪低黎力:低)；Tronos (陀罗儒士:陀)；Antípatro (安知巴厨呂:厨) |
| `kl` | 2 | 4 | **`k`** (2, 100.0%, n=4) | 哥、奇 | San Juan Clímaco (山羨哥兀媽高:哥)；Clemente (奇兀民治:奇) |
| `ɲ` | 2 | 2 | **`Ø`** (2, 100.0%, n=2) | 啞、耶 | España (預実班啞:啞)；Bretaña / Britania (猫黎丹耶:耶) |
| `ʎ` | 2 | 3 | **`Ø`** (1, 50.0%, n=2); **`l`** (1, 50.0%, n=1) | 耶 | Castilla (干施耶:耶) |
| `ɡl` | 1 | 3 | **`g`** (1, 100.0%, n=3) | 敖 | Gloria (敖罗里耶:敖) |
| `pɾ` | 1 | 1 | **`p`** (1, 100.0%, n=1) | 賓 | Principados (賓氏巴勝氏:賓) |
| `pl` | 1 | 1 | **`p`** (1, 100.0%, n=1) | 弼 | Plenaria (弼陵那里:弼) |

### 4.2 元音／韻腹對應矩陣（Spanish/Latin Nucleus → ~1600 Hokkien Nucleus）

| 西／拉元音／雙元音 | 音節類型總數 | 語料總例次 | 對應 1600 閩南語韻腹（類型數／佔比） | 代表譯字 | 例詞 |
| --- | ---: | ---: | --- | --- | --- |
| `a` | 347 | 2,015 | **`a`** (292, 84.1%); **`ia`** (23, 6.6%); **`ua`** (10, 2.9%); **`i`** (7, 2.0%) | 啞、山、沙、那、膀、勝 | Anticristo (安治奇兀实道:安)；Espíritu Santo / Espíritu (挨氏卑兀厨山道:山)；Espíritu Santo / Espíritu (一氏卑尼厨山道:山) |
| `o` | 172 | 1,177 | **`o`** (111, 64.5%); **`u`** (43, 25.0%); **`ɔ`** (10, 5.8%); **`a`** (3, 1.7%) | 罗、阿、道、高、羅、敖 | Cristo (奇兀实道:道)；Cristo (奇厘实道:道)；Cristo (奇尼实道:道) |
| `e` | 166 | 1,741 | **`e`** (68, 41.0%); **`i`** (59, 35.5%); **`ai`** (19, 11.4%); **`ia`** (8, 4.8%) | 黎、西、奚、迷、礼、低 | Dios (礼音氏:礼)；Jesús / Jesú (西士氏:西)；Jesús / Jesú (西士:西) |
| `i` | 150 | 849 | **`i`** (138, 92.0%); **`e`** (7, 4.7%); **`a`** (1, 0.7%); **`iau`** (1, 0.7%) | 里、知、施、微、兀、厘 | Cristo (奇兀实道:兀)；Cristo (奇厘实道:厘)；Cristo (奇尼实道:尼) |
| `u` | 39 | 936 | **`u`** (31, 79.5%); **`o`** (3, 7.7%); **`au`** (2, 5.1%); **`ɔ`** (1, 2.6%) | 誅、士、厨、愚、孚、須 | Jesús / Jesú (西士氏:士)；Jesús / Jesú (西士:士)；Espíritu Santo / Espíritu (挨氏卑兀厨山道:厨) |
| `io` | 24 | 1,813 | **`iau`** (9, 37.5%); **`io`** (9, 37.5%); **`iu`** (4, 16.7%); **`u`** (2, 8.3%) | 寮、僚、鞘 | Dios (僚氏:僚)；Dios (寮氏:寮)；Purgatorio (匏呂交刀寮:寮) |
| `ia` | 24 | 248 | **`ia`** (19, 79.2%); **`i`** (3, 12.5%); **`e`** (1, 4.2%); **`a`** (1, 4.2%) | 舍、爹、耶、典、社、嗹 | Cristiano (奇兀实典儒:典)；Gracia (呀膀舍:舍)；Gracia (呀勝舍:舍) |
| `ua` | 9 | 25 | **`ia`** (5, 55.6%); **`ua`** (3, 33.3%); **`o`** (1, 11.1%) | 羨、𠵸 | Cobo Juan (嗃呣𠵸:𠵸)；San Juan (山羨:羨)；San Juan Bautista (山羨茅知实踏:羨) |
| `ie` | 8 | 17 | **`i`** (5, 62.5%); **`ia`** (3, 37.5%) | 能、辛、綿、石、申 | Obediencia (阿微能舍:能)；Paciencia (拔辛舍:辛)；Miércoles (綿高黎氏:綿) |
| `au` | 4 | 7 | **`au`** (3, 75.0%); **`u`** (1, 25.0%) | 茅、歐 | Bautismo (茅知氏冒:茅)；San Juan Bautista (山羨茅知实踏:茅)；Augusto César (歐愚述道西沙:歐) |
| `ue` | 4 | 8 | **`ue`** (4, 100.0%) | 衰、梅、稅 | Jueves (衰微日:衰)；San Buenaventura (山梅膀文株膀:梅)；Josué (和稅:稅) |
| `eu` | 3 | 6 | **`o`** (1, 33.3%); **`iau`** (1, 33.3%); **`ɔ`** (1, 33.3%) | 阿 | Eulalia (阿来耶:阿) |
| `ui` | 1 | 1 | **`ui`** (1, 100.0%) | 雷 | San Luis (山雷氏:雷) |
| `ai` | 1 | 1 | **`ai`** (1, 100.0%) | 該 | Caifás (該華氏:該) |
| `eo` | 1 | 1 | **`iu`** (1, 100.0%) | 娘 | Simón Cirineo / Simón (心文时黎娘:娘) |

### 4.3 複輔音拆解與韻尾適配矩陣（Onset Clusters & Codas → Hokkien Adaptation）

| 類型 | 西／拉特徵 | 閩南語適配策略 | 1600 閩南語對應音值／韻尾 | 類型數 | 例次 | 代表譯字 | 例詞 |
| --- | --- | --- | --- | ---: | ---: | --- | --- |
| `coda` | `b` | `syllable_coda_mapping` | **`-k`** | 2 | 2 | 卜、各 | Publicano (卜厘交懦:卜)；Jacob (夏各:各) |
| `coda` | `b` | `syllable_coda_mapping` | **`-p`** | 2 | 4 | 押 | Abdón (押朗:押)；Absalón (押沙郎:押) |
| `coda` | `b` | `syllable_coda_mapping` | **`Ø`** | 1 | 21 | 果 | Jacob (沙果:果) |
| `coda` | `b` | `epenthetic_syllable` | **`ho̍k`** | 1 | 1 | 伏 | Job (山阿伏:伏) |
| `coda` | `d` | `syllable_coda_mapping` | **`-k`** | 5 | 23 | 力 | Santísima Trinidad (山知氏瑪低黎力:力)；Caridad (交兀力:力)；Humildad (于民力:力) |
| `coda` | `d` | `syllable_coda_mapping` | **`-t`** | 3 | 20 | 薩、鬱、蜜 | Arfaxad (啞伐薩:薩)；Aod (哀鬱:鬱)；David (勝蜜:蜜) |
| `coda` | `d` | `syllable_coda_mapping` | **`Ø`** | 1 | 3 | 尼 | Jared (耶尼:尼) |
| `coda` | `f` | `syllable_coda_mapping` | **`-ng`** | 1 | 2 | 翁 | Jefté (翁短:翁) |
| `coda` | `k` | `syllable_coda_mapping` | **`-k`** | 4 | 9 | 駱、益、歷、目 | Enoc (挨駱:駱)；Lamec (南益:益)；Abimelec (啞微冥歷:歷) |
| `coda` | `k` | `syllable_coda_mapping` | **`-n`** | 1 | 20 | 揀 | Isaac (依揀:揀) |
| `coda` | `k` | `epenthetic_syllable` | **`ka`** | 1 | 1 | 交 | Barac (貓六交:交) |
| `coda` | `ks` | `epenthetic_syllable` | **`sī`** | 1 | 1 | 氏 | Fénix (灰啤氏:氏) |
| `coda` | `l` | `syllable_coda_mapping` | **`-t`** | 5 | 11 | 乙、滅、鬱、蜜 | San Gabriel (山呀膀滅:滅)；Malaleel (瑪勝黎乙:乙)；Otoniel (阿多尼乙:乙) |
| `coda` | `l` | `syllable_coda_mapping` | **`Ø`** | 4 | 84 | 迷、冒、交 | Comulgar (高冒呀:冒)；Santa Isabel (山礁依沙迷:迷)；Abel (唖迷:迷) |
| `coda` | `l` | `syllable_coda_mapping` | **`-k`** | 4 | 5 | 翼、默、識 | Maviael (麻微唖翼:翼)；Matusael (麻誅沙翼:翼)；Jabel (沙默:默) |
| `coda` | `l` | `syllable_coda_mapping` | **`-n`** | 2 | 7 | 間、民 | Indulgencia (因間生舍:間)；Humildad (于民力:民) |
| `coda` | `l` | `epenthetic_syllable` | **`la̍h`** | 1 | 1 | 𦛨 | Calvario (交𦛨猫寮:𦛨) |
| `coda` | `l` | `epenthetic_syllable` | **`ló͘`** | 1 | 1 | 鲁 | Joel (阿厌鲁:鲁) |
| `coda` | `m` | `syllable_coda_mapping` | **`-m`** | 11 | 44 | 南、心、臨、陁、林 | Limbo (臨暮:臨)；Emperador (陁丕勝律:陁)；Lamec (南益:南) |
| `coda` | `m` | `syllable_coda_mapping` | **`-ng`** | 2 | 3 | 丁、旁 | Temperancia (丁巴闌舍:丁)；Pompeyo (旁蔽:旁) |
| `coda` | `m` | `syllable_coda_mapping` | **`-n`** | 1 | 4 | 漢 | Abraham (啞猫膀漢:漢) |
| `coda` | `m` | `syllable_coda_mapping` | **`Ø`** | 1 | 1 | 胃 | Roboam (羅磨胃:胃) |
| `coda` | `n` | `syllable_coda_mapping` | **`-n`** | 101 | 751 | 山、安、民、因、羨 | Cristiano (奇兀实典儒:典)；Anticristo (安治奇兀实道:安)；Espíritu Santo / Espíritu (挨氏卑兀厨山道:山) |
| `coda` | `n` | `syllable_coda_mapping` | **`-ng`** | 32 | 97 | 陵、明、王、朗、訟 | Arcángeles (亞奚江奚黎氏:江)；Dominaciones (罗民勝訟挨氏:訟)；Confirmación (光丕馬松:光) |
| `coda` | `n` | `syllable_coda_mapping` | **`-m`** | 7 | 13 | 南、陰、暗、蔭、三 | Infierno (陰別懦:陰)；San Juan (山湏暗:暗)；Cainán (偕因南:南) |
| `coda` | `p` | `syllable_coda_mapping` | **`-p`** | 2 | 44 | 習 | San José / José (山唆習:習)；Egipto (挨習道:習) |
| `coda` | `s` | `epenthetic_syllable` | **`sī`** | 53 | 2,168 | 氏、是 | Dios (僚氏:氏)；Dios (寮氏:氏)；Dios (礼音氏:氏) |
| `coda` | `s` | `epenthetic_syllable` | **`si̍t`** | 12 | 313 | 实、実 | Cristo (奇兀实道:实)；Cristo (奇厘实道:实)；Cristo (奇尼实道:实) |
| `coda` | `s` | `epenthetic_syllable` | **`sū`** | 5 | 18 | 士 | Tronos (陀罗儒士:士)；Apóstoles (啞褒士多黎氏:士)；Enós (挨懦士:士) |
| `coda` | `s` | `syllable_coda_mapping` | **`Ø`** | 2 | 2 | 茶、微 | Potestades (保茶礁低氏:茶)；Jueves (衰微日:微) |
| `coda` | `s` | `epenthetic_syllable` | **`sik`** | 2 | 2 | 釋 | Obispo (阿微釋彞:釋)；San Francisco (山弗难系釋果:釋) |
| `coda` | `s` | `epenthetic_syllable` | **`si`** | 1 | 4 | 施 | Castidad (葛施知力:施) |
| `coda` | `s` | `epenthetic_syllable` | **`su̍t`** | 1 | 1 | 述 | Augusto César (歐愚述道西沙:述) |
| `coda` | `s̪~z` | `epenthetic_syllable` | **`sī`** | 3 | 45 | 氏 | Cruz (居律氏:氏)；Acaz (啞膠氏:氏)；Joacaz (唆啞咬氏:氏) |
| `coda` | `t` | `syllable_coda_mapping` | **`-t`** | 3 | 3 | 伐、力、律 | Josafat (吕沙花伐:伐)；Ararat (唖膀力:力)；Phihahiroth / Fiahirot (非亜希律:律) |
| `coda` | `t` | `syllable_coda_mapping` | **`Ø`** | 2 | 3 | 盻、奚 | Jafet (耶盻:盻)；Getsemaní (奚西媽哖:奚) |
| `coda` | `t` | `epenthetic_syllable` | **`tû`** | 1 | 19 | 厨 | Lot (罗厨:厨) |
| `coda` | `ɡ` | `syllable_coda_mapping` | **`-k`** | 3 | 55 | 益、慄、駱 | Iglesia (益礼社:益)；Faleg (花慄:慄)；Sarug (沙駱:駱) |
| `coda` | `ɡ` | `syllable_coda_mapping` | **`Ø`** | 1 | 1 | 噍 | San Ignacio (山噍啞宜膀:噍) |
| `coda` | `ɾ` | `syllable_coda_mapping` | **`Ø`** | 12 | 94 | 丕、阿、呀、馬、綿 | Confirmación (光丕馬松:丕)；Orden (阿陵:阿)；Comulgar (高冒呀:呀) |
| `coda` | `ɾ` | `syllable_coda_mapping` | **`-t`** | 10 | 120 | 別、别、律、掲、骨 | Persona (別孫那:別)；Persona (别孫耶:别)；Infierno (陰別懦:別) |
| `coda` | `ɾ` | `epenthetic_syllable` | **`la̍h`** | 3 | 4 | 勝、膀、臘 | San Martín (山麻勝定:勝)；Martina (馬膀珍耶:膀)；Segor (西紇臘:臘) |
| `coda` | `ɾ` | `epenthetic_syllable` | **`lū`** | 2 | 15 | 呂 | Purgatorio (匏呂交刀寮:呂)；Turcos (除呂渠氏:呂) |
| `coda` | `ɾ` | `epenthetic_syllable` | **`lê`** | 2 | 2 | 黎 | San Bernardo (山默黎那落:黎)；Armenia (啞黎冥嶺:黎) |
| `coda` | `ɾ` | `epenthetic_syllable` | **`lí`** | 1 | 31 | 里 | Virgen (微里矧:里) |
| `coda` | `ɾ` | `epenthetic_syllable` | **`he`** | 1 | 1 | 奚 | Arcángeles (亞奚江奚黎氏:奚) |
| `coda` | `ɾ` | `epenthetic_syllable` | **`jí/lí`** | 1 | 1 | 尔 | Virtudes (微尔誅奚黎氏:尔) |
| `coda` | `ɾ` | `syllable_coda_mapping` | **`-n`** | 1 | 7 | 綿 | Viernes (綿挨氏:綿) |
| `coda` | `ɾ` | `syllable_coda_mapping` | **`-k`** | 1 | 5 | 默 | Heber (挨默:默) |
| `coda` | `ɾ` | `epenthetic_syllable` | **`nî`** | 1 | 6 | 尼 | Hircano (奚尼干懦:尼) |
| `coda` | `ɾ` | `epenthetic_syllable` | **`lô`** | 1 | 1 | 羅 | Marco Antonio (媽羅関敖由:羅) |
| `onset_cluster` | `bɾ` | `bilabial_voiced_b` | **`bâ`** | 2 | 5 | 猫 | Abraham (啞猫膀漢:猫)；Bretaña / Britania (猫黎丹耶:猫) |
| `onset_cluster` | `bɾ` | `direct_match` | **`lô`** | 1 | 8 | 罗 | San Pablo (山峇罗:罗) |
| `onset_cluster` | `bɾ` | `graphic_shorthand_lah_for_la_ra_da` | **`la̍h`** | 1 | 2 | 膀 | San Gabriel (山呀膀滅:膀) |
| `onset_cluster` | `bɾ` | `bilabial_voiced_b` | **`bê`** | 1 | 94 | 迷 | Hebreo / Heber-番 (下迷番:迷) |
| `onset_cluster` | `dɾ` | `liquid_merger_d_l_r` | **`lô`** | 2 | 21 | 罗、羅 | San Pedro / Pedro (山敝罗:罗)；Alejandro (啞黎山羅:羅) |
| `onset_cluster` | `dɾ` | `liquid_merger_d_l_r` | **`lé`** | 1 | 114 | 礼 | Padre (巴礼:礼) |
| `onset_cluster` | `dɾ` | `cluster_epenthesis` | **`ti̍t`** | 1 | 1 | 直 | Andrés (安直黎氏:直) |
| `onset_cluster` | `dɾ` | `graphic_shorthand_lah_for_la_ra_da` | **`la̍h`** | 1 | 2 | 勝 | Alejandro (啞黎双勝:勝) |
| `onset_cluster` | `fɾ` | `f_to_h_substitution` | **`hut`** | 3 | 29 | 弗、佛 | Cofradía (高弗膀黎:弗)；San Francisco (山弗难系釋果:弗)；Francos / Feringgi (佛郎機:佛) |
| `onset_cluster` | `fɾ` | `f_to_h_substitution` | **`ho̍k`** | 1 | 1 | 伏 | Efraín (挨伏來蔭:伏) |
| `onset_cluster` | `fɾ` | `f_to_h_substitution` | **`hui`** | 1 | 1 | 輝 | África (啞輝尼咬:輝) |
| `onset_cluster` | `kl` | `cluster_epenthesis` | **`ko`** | 1 | 2 | 哥 | San Juan Clímaco (山羨哥兀媽高:哥) |
| `onset_cluster` | `kl` | `cluster_epenthesis` | **`kî`** | 1 | 2 | 奇 | Clemente (奇兀民治:奇) |
| `onset_cluster` | `kɾ` | `cluster_epenthesis` | **`kî`** | 5 | 275 | 奇 | Cristo (奇兀实道:奇)；Cristo (奇厘实道:奇)；Cristo (奇尼实道:奇) |
| `onset_cluster` | `kɾ` | `cluster_epenthesis` | **`ka`** | 1 | 8 | 膠 | Sacramento (沙膠覽民厨:膠) |
| `onset_cluster` | `kɾ` | `cluster_epenthesis` | **`ku/ki`** | 1 | 43 | 居 | Cruz (居律氏:居) |
| `onset_cluster` | `pl` | `cluster_epenthesis` | **`pi̍t`** | 1 | 1 | 弼 | Plenaria (弼陵那里:弼) |
| `onset_cluster` | `pɾ` | `cluster_epenthesis` | **`pin`** | 1 | 1 | 賓 | Principados (賓氏巴勝氏:賓) |
| `onset_cluster` | `tɾ` | `cluster_epenthesis` | **`te`** | 1 | 2 | 低 | Santísima Trinidad (山知氏瑪低黎力:低) |
| `onset_cluster` | `tɾ` | `cluster_epenthesis` | **`tô`** | 1 | 1 | 陀 | Tronos (陀罗儒士:陀) |
| `onset_cluster` | `tɾ` | `cluster_epenthesis` | **`tû`** | 1 | 2 | 厨 | Antípatro (安知巴厨呂:厨) |
| `onset_cluster` | `tɾ` | `cluster_epenthesis` | **`ti`** | 1 | 1 | 知 | Mitrídates (綿知勝提氏:知) |
| `onset_cluster` | `ɡl` | `velar_voiced_g` | **`gô`** | 1 | 3 | 敖 | Gloria (敖罗里耶:敖) |
| `onset_cluster` | `ɡɾ` | `velar_voiced_g` | **`gâ`** | 2 | 120 | 呀 | Gracia (呀膀舍:呀)；Gracia (呀勝舍:呀) |
| `onset_cluster` | `ɡɾ` | `velar_voiced_g` | **`gô`** | 1 | 1 | 敖 | Milagro (綿膀敖羅:敖) |
| `onset_cluster` | `ɡɾ` | `velar_voiced_g` | **`gê`** | 1 | 1 | 倪 | San Gregorio / Gregorio XIII (山倪黎敖僚:倪) |
| `onset_cluster` | `ɡɾ` | `cluster_epenthesis` | **`ku`** | 1 | 1 | 俱 | Grecia / Griegos (俱黎舍:俱) |
| `onset_cluster` | `ɡɾ` | `velar_voiced_g` | **`gī`** | 1 | 1 | 義 | Grecia / Griegos (義乙挨敖:義) |

## 五、全量音譯詞群總表（共 290 詞群・553 種寫法・6,009 例次）

### 一、神學、三位一體、基督論、九品天使與來世（28 詞群・4,129 例次）

| # | 詞群 ID | 西／拉原詞 | 釋義 | 1600 閩南語擬音 | 總次 | 1593實錄 | 1606便覽 | 1607格物 | 實證寫法（頻次） | 首見頁次 |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | `DIOS` | **Dios** | 天主、上帝 | `liâu-sī / lé-im-sī` | **1759** | 3 | 963 | 793 | 僚氏(1756)、寮氏(2)、礼音氏(1) | 1593_Shilu p.58 |
| 2 | `JESUS` | **Jesús / Jesú** | 耶穌（排除1593《實錄》「西士」=西洋教士及1607《格物》p.12「西士一千」刻誤） | `se-sū-sī / se-sū` | **714** | 0 | 330 | 384 | 西士(504)、西士氏(210) | 1606_Bianlan p.1 |
| 3 | `CRISTO` | **Cristo** | 基督 | `kî-lî-si̍t-tō / kî-nî-si̍t-tō / kî-jî-si̍t-tō` | **448** | 0 | 153 | 295 | 奇兀实道(217)、奇乞实道(81)、奇尼実道(32)、奇厘实道(26)、奇尼实道(22) 等11式 | 1606_Bianlan p.1 |
| 4 | `CRISTIANO` | **Cristiano** | 基督徒 | `kî-lî-si̍t-tián-jû / kî-nî-si̍t-tián-nō` | **24** | 0 | 20 | 4 | 奇兀实典儒(9)、奇厄实典儒(4)、奇尼实典儒(2)、奇乞实典儒(2)、奇兀实與儒(1) 等11式 | 1606_Bianlan p.89 |
| 5 | `ANTICRISTO` | **Anticristo** | 敵基督 | `an-tī-kî-lî-si̍t-tō` | **1** | 0 | 0 | 1 | 安治奇兀实道(1) | 1607_Gewu p.519 |
| 6 | `ESPIRITU_SANTO` | **Espíritu Santo / Espíritu** | 聖神／精神（無形之神） | `ai-sī-pi-lî-tû san-tō / it-sī-pi-nî-tû san-tō` | **57** | 0 | 27 | 30 | 卑兀厨山厨(19)、挨氏卑兀厨山道(15)、卑厘厨山厨(4)、卑乞厨山厨(4)、卑兀厨山道(3) 等13式 | 1606_Bianlan p.21 |
| 7 | `SANTISIMA_TRINIDAD` | **Santísima Trinidad** | 至聖三位一體 | `san-ti-sī-má te-lê-li̍k` | **3** | 0 | 3 | 0 | 山知氏瑪低黎力(2)、山知氏瑪知黎万(1) | 1606_Bianlan p.123 |
| 8 | `PERSONA` | **Persona** | 位格（三位一體之位格） | `pia̍t-sun-ná / pia̍t-sun-iâ` | **156** | 0 | 1 | 155 | 别孫耶(105)、別孫仔(31)、別孫耶(16)、别孫仔(3)、別孫那(1) | 1606_Bianlan p.123 |
| 9 | `AVE_MARIA` | **Ave María** | 聖母經（萬福瑪利亞） | `a-bî má-lî-a / a-bî má-nî-a` | **54** | 0 | 53 | 1 | 啞迷媽尼啞(18)、啞迷媽厘啞(16)、唖迷媽厘唖(7)、啞迷媽兀啞(5)、啞迷麻厘啞(4) 等9式 | 1606_Bianlan p.21 |
| 10 | `SANTA_MARIA` | **Santa María / María** | 聖母瑪利亞 | `san-ta má-lî-a / san-ta má-nî-a` | **241** | 0 | 186 | 55 | 山礁媽尼啞(42)、山礁媽厘啞(40)、山礁媽尼唖(29)、媽尼啞(26)、山磋媽厘唖(26) 等21式 | 1606_Bianlan p.20 |
| 11 | `VIRGEN` | **Virgen** | 童貞女 | `bî-lí-sín / bí-lí-sín` | **41** | 0 | 26 | 15 | 微里矧(31)、美里矧(7)、微里別(2)、美理矧(1) | 1606_Bianlan p.25 |
| 12 | `SANTO_SANTA` | **Santo / Santos / Santa** | 聖、聖人（諸聖） | `san-tû / san-tû-sī / san-ta / san-tō` | **418** | 0 | 287 | 131 | 山礁(187)、山厨(71)、山厨氏(69)、山道(27)、山磋(27) 等9式 | 1606_Bianlan p.20 |
| 13 | `GRACIA` | **Gracia** | 聖寵、恩寵 | `gâ-la̍h-sià (woodblock 膀/勝 = vulgar 臘/臈 la̍h)` | **127** | 0 | 116 | 11 | 呀膀舍(109)、呀勝舍(11)、牙膀舍(6)、牙勝舍(1) | 1606_Bianlan p.20 |
| 14 | `GLORIA` | **Gloria** | 榮福、光榮（天堂之福） | `gô-lô-lí-iâ / gô-lô-lí-a` | **5** | 0 | 5 | 0 | 敖罗里耶(3)、敖罗里呀(1)、吸囉哩哪(1) | 1606_Bianlan p.20 |
| 15 | `AMEN` | **Amén** | 亞孟（誠心所願） | `a-bîn` | **23** | 0 | 22 | 1 | 啞民(17)、唖民(6) | 1606_Bianlan p.20 |
| 16 | `ANGELES` | **Ángeles** | 天使（第一品天人；排除COMP_03誤收之「安歇」） | `ian-he-lê-sī` | **2** | 0 | 1 | 1 | 厎奚黎氏(1)、延奚黎氏(1) | 1606_Bianlan p.69 |
| 17 | `ARCANGELES` | **Arcángeles** | 總領天使（第二品天人） | `a-he-kang-he-lê-sī` | **1** | 0 | 0 | 1 | 亞奚江奚黎氏(1) | 1607_Gewu p.265 |
| 18 | `VIRTUDES` | **Virtudes** | 異能天使（第三品天人） | `bî-jí-tu-he-lê-sī` | **1** | 0 | 0 | 1 | 微尔誅奚黎氏(1) | 1607_Gewu p.265 |
| 19 | `POTESTADES` | **Potestades** | 能天使（第四品天人） | `pó-tê-ta-te-sī` | **1** | 0 | 0 | 1 | 保茶礁低氏(1) | 1607_Gewu p.265 |
| 20 | `PRINCIPADOS` | **Principados** | 權天使（第五品天人） | `pin-sī-pa-la̍h-sī` | **1** | 0 | 0 | 1 | 賓氏巴勝氏(1) | 1607_Gewu p.265 |
| 21 | `DOMINACIONES` | **Dominaciones** | 主天使（第六品天人） | `lô-bîn-la̍h-siōng-ai-sī` | **1** | 0 | 0 | 1 | 罗民勝訟挨氏(1) | 1607_Gewu p.265 |
| 22 | `TRONOS` | **Tronos** | 座天使（第七品天人） | `tô-lô-jû-sū` | **1** | 0 | 0 | 1 | 陀罗儒士(1) | 1607_Gewu p.265 |
| 23 | `QUERUBINES` | **Querubines / Querubín** | 智天使（第八品天人） | `ka-lô-bîn-ai-sī / ka-hú-bîn` | **2** | 0 | 0 | 2 | 佳庐民挨氏(1)、佳府民(1) | 1607_Gewu p.265 |
| 24 | `SERAFINES` | **Serafines / Serafín** | 熾天使（第九品天人） | `se-la̍h-phín-ai-sī` | **1** | 0 | 0 | 1 | 西勝品挨氏(1) | 1607_Gewu p.265-266 |
| 25 | `DEMONIO_DIABLO` | **Demonio / Diablo** | 魔鬼 | `lê-lia̍t-niû` | **1** | 0 | 0 | 1 | 黎冽娘(1) | 1607_Gewu p.268 |
| 26 | `INFIERNO` | **Infierno** | 地獄（永罰之獄） | `im-pia̍t-nō / im-pia̍t-jû` | **5** | 0 | 2 | 3 | 陰別懦(3)、陰别儒(2) | 1606_Bianlan p.431 |
| 27 | `PURGATORIO` | **Purgatorio** | 煉獄 | `pâu-lū-ka-to-liâu` | **19** | 0 | 17 | 2 | 匏呂交刀寮(14)、鉋呂交刀寮(2)、鮑呂交刀寮(2)、匏交刀寮(1) | 1606_Bianlan p.39 |
| 28 | `LIMBO` | **Limbo** | 林勃（古聖及未領洗嬰孩所居幽暗處） | `lîm-bō͘` | **22** | 0 | 0 | 22 | 臨暮(21)、餡墓(1) | 1607_Gewu p.216 |

### 二、七件聖事、彌撒禮儀、祈禱與神學諸德（30 詞群・434 例次）

| # | 詞群 ID | 西／拉原詞 | 釋義 | 1600 閩南語擬音 | 總次 | 1593實錄 | 1606便覽 | 1607格物 | 實證寫法（頻次） | 首見頁次 |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | `SACRAMENTO` | **Sacramento** | 聖事（七件聖事） | `sa-ka-lám-bîn-tû` | **43** | 0 | 28 | 15 | 沙交覧民厨(23)、沙膠覧民厨(9)、沙膠覽民厨(8)、沙交覽民尉(2)、沙膠覧民除(1) | 1606_Bianlan p.113 |
| 2 | `BAUTISMO` | **Bautismo** | 聖洗聖事（淨水） | `bâu-ti-sī-bō / po̍t-ti-sī-bō` | **6** | 0 | 4 | 2 | 茅知氏冒(2)、孛知氏冒(2)、弟知氏冒(1)、茅知是冒(1) | 1606_Bianlan p.340 |
| 3 | `CONFIRMACION` | **Confirmación** | 堅振聖事 | `kong-phi-má-siông` | **2** | 0 | 0 | 2 | 光丕馬松(2) | 1607_Gewu p.549 |
| 4 | `EUCARISTIA` | **Eucaristía** | 聖體聖事 | `iau-kháu-lî-si̍t-tia` | **3** | 0 | 1 | 2 | 腰巧乞实爹(2)、邀巧石实爹(1) | 1606_Bianlan p.444 |
| 5 | `PENITENCIA` | **Penitencia** | 補贖、苦行 | `pîng-lî-tīng-sià` | **1** | 0 | 1 | 0 | 平厄定舍(1) | 1606_Bianlan p.324 |
| 6 | `EXTREMAUNCION` | **Extremaunción** | 終傅聖事 | `ai-sī-má-un-siông` | **1** | 0 | 0 | 1 | 挨氏馬温松(1) | 1607_Gewu p.552 |
| 7 | `ORDEN` | **Orden** | 神品聖事（授鐸品） | `o-lîng` | **1** | 0 | 0 | 1 | 阿陵(1) | 1607_Gewu p.553 |
| 8 | `IGLESIA` | **Iglesia** | 聖教會 | `ik-lé-siā` | **46** | 0 | 12 | 34 | 益礼社(46) | 1606_Bianlan p.43 |
| 9 | `COMULGAR` | **Comulgar** | 領聖體 | `ko-mō͘-gâ` | **86** | 0 | 86 | 0 | 高冒呀(74)、高冒牙(6)、高胃呀(5)、高唱呀(1) | 1606_Bianlan p.40 |
| 10 | `MISA` | **Misa** | 彌撒聖祭 | `mî-sè / bî-sat` | **39** | 0 | 33 | 6 | 綿世(15)、綿卅(9)、綿丗(9)、綿卋(4)、沙迷(1) 等6式 | 1606_Bianlan p.40 |
| 11 | `HOSTIA` | **Hostia** | 聖體麵餅 | `o-si̍t-tia` | **25** | 0 | 10 | 15 | 阿实爹(25) | 1606_Bianlan p.101 |
| 12 | `CRUZ` | **Cruz** | 十字架 | `ku-lu̍t-sī / ku-lu̍t` | **98** | 0 | 54 | 44 | 居律(50)、居律氏(43)、居律士(5) | 1606_Bianlan p.26 |
| 13 | `ROSARIO` | **Rosario** | 玫瑰經（數珠經） | `lo-sa-liâu` | **2** | 0 | 2 | 0 | 閤沙寮(2) | 1606_Bianlan p.45 |
| 14 | `INDULGENCIA` | **Indulgencia** | 大赦（抵還罰罪） | `in-kan-sing-sià / in-lū-sing-sià` | **6** | 0 | 6 | 0 | 因間生舍(5)、因呂生舍(1) | 1606_Bianlan p.38 |
| 15 | `PLENARIA` | **Plenaria** | 全大赦（與「因呂生舍」連用） | `pi̍t-lîng-ná-lí` | **1** | 0 | 1 | 0 | 弼陵那里(1) | 1606_Bianlan p.44 |
| 16 | `COFRADIA` | **Cofradía** | 善會（玫瑰經善會） | `ko-hut-la̍h-lê` | **23** | 0 | 23 | 0 | 高弗膀黎(21)、高弗勝黎(2) | 1606_Bianlan p.40 |
| 17 | `BENDITO` | **Bendito** | 祝聖的（聖燭） | `bîn-lî-lō͘` | **1** | 0 | 1 | 0 | 民石路(1) | 1606_Bianlan p.446 |
| 18 | `MILAGRO` | **Milagro** | 神蹟、奇蹟 | `mî-la̍h-gô-lô` | **1** | 0 | 0 | 1 | 綿膀敖羅(1) | 1607_Gewu p.601 |
| 19 | `FE` | **Fe** | 信德 | `hoe` | **3** | 0 | 3 | 0 | 灰(3) | 1606_Bianlan p.251 |
| 20 | `ESPERANZA` | **Esperanza** | 望德 | `ai-sī-pi-lân-sià` | **1** | 0 | 1 | 0 | 挨氏卑闌舍(1) | 1606_Bianlan p.290 |
| 21 | `CARIDAD` | **Caridad** | 愛德 | `ka-lî-li̍k` | **21** | 0 | 21 | 0 | 交兀力(14)、交乙力(5)、交无力(2) | 1606_Bianlan p.226 |
| 22 | `HUMILDAD` | **Humildad** | 謙德（謹細） | `û-bîn-li̍k / hun-bîn-li̍k` | **3** | 0 | 3 | 0 | 于民力(2)、分民力(1) | 1606_Bianlan p.245 |
| 23 | `CASTIDAD` | **Castidad** | 貞潔德 | `kat-si-ti-li̍k` | **4** | 0 | 4 | 0 | 葛施知力(4) | 1606_Bianlan p.245 |
| 24 | `TEMPERANCIA` | **Temperancia** | 節制德（飲食得中） | `ting-pa-lân-sià` | **2** | 0 | 2 | 0 | 丁巴闌舍(2) | 1606_Bianlan p.285 |
| 25 | `OBEDIENCIA` | **Obediencia** | 聽命德（順命） | `o-bî-lîng-sià` | **1** | 0 | 1 | 0 | 阿微能舍(1) | 1606_Bianlan p.245 |
| 26 | `PACIENCIA` | **Paciencia** | 忍耐德 | `pua̍t-sin-sià` | **1** | 0 | 1 | 0 | 拔辛舍(1) | 1606_Bianlan p.245 |
| 27 | `DEVOCION` | **Devoción** | 熱心、虔誠 | `lê-bô-siōng` | **7** | 0 | 7 | 0 | 黎摩誦(7) | 1606_Bianlan p.264 |
| 28 | `ATENCION` | **Atención** | 專心（心到入神） | `a-ting-siōng` | **1** | 0 | 1 | 0 | 啞丁訟(1) | 1606_Bianlan p.256 |
| 29 | `SILENCIO` | **Silencio** | 緘默（勿妄言） | `si-lîng-siàu` | **2** | 0 | 2 | 0 | 施能鞘(2) | 1606_Bianlan p.284 |
| 30 | `SANTO_OLEO` | **Santo óleo (半音半意混合詞)** | 聖油（堅振／終傅／神品抹聖油） | `san-tû iû` | **3** | 0 | 0 | 3 | 山厨油(3) | 1607_Gewu p.549 |

### 三、教會神職、爵位稱謂與宗教群體（8 詞群・190 例次）

| # | 詞群 ID | 西／拉原詞 | 釋義 | 1600 閩南語擬音 | 總次 | 1593實錄 | 1606便覽 | 1607格物 | 實證寫法（頻次） | 首見頁次 |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | `PADRE` | **Padre** | 神父（巴禮） | `pa-lé` | **114** | 0 | 94 | 20 | 巴礼(114) | 1606_Bianlan p.42 |
| 2 | `PAPA` | **Papa / Santo Papa** | 教宗 | `san-tû pa-pā / pa-pā` | **26** | 0 | 11 | 15 | 山厨巴罷(20)、巴罷(6) | 1606_Bianlan p.38 |
| 3 | `OBISPO` | **Obispo** | 主教（和尚首者） | `o-bî-sik-po` | **1** | 0 | 0 | 1 | 阿微釋彞(1) | 1607_Gewu p.456 |
| 4 | `APOSTOLES` | **Apóstoles** | 宗徒、使徒 | `a-po-sū-to-lê-sī` | **25** | 0 | 15 | 10 | 啞褒士多黎氏(10)、唖褒士多黎氏(7)、唖彞士多黎氏(4)、啞褒士多(1)、唖褒多黎氏(1) 等7式 | 1606_Bianlan p.22 |
| 5 | `MARTIRES` | **Mártires** | 殉道者（見證人） | `má-te-sī` | **2** | 0 | 0 | 2 | 馬低氏(2) | 1607_Gewu p.556 |
| 6 | `EMPERADOR` | **Emperador** | 皇帝（羅馬皇帝） | `in-phi-la̍h-lu̍t` | **1** | 0 | 0 | 1 | 陁丕勝律(1) | 1607_Gewu p.563 |
| 7 | `FARISEO` | **Fariseo** | 法利賽人 | `hua-lê-se-iû / hû-lê-se-iû` | **19** | 0 | 0 | 19 | 華黎西由(11)、孚黎西由(7)、奚黎西由(1) | 1607_Gewu p.446 |
| 8 | `PUBLICANO` | **Publicano** | 稅吏 | `pok-lî-ka-nō` | **2** | 0 | 2 | 0 | 卜尼膠儒(1)、卜厘交懦(1) | 1606_Bianlan p.159 |

### 四、星期曆法與齋期瞻禮時令（6 詞群・14 例次）

| # | 詞群 ID | 西／拉原詞 | 釋義 | 1600 閩南語擬音 | 總次 | 1593實錄 | 1606便覽 | 1607格物 | 實證寫法（頻次） | 首見頁次 |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | `MIERCOLES` | **Miércoles** | 星期三 | `mî-ko-lê-sī` | **1** | 0 | 1 | 0 | 綿高黎氏(1) | 1606_Bianlan p.41 |
| 2 | `JUEVES` | **Jueves** | 星期四（聖週四） | `sue-bî` | **1** | 0 | 1 | 0 | 衰微日(1) | 1606_Bianlan p.218 |
| 3 | `VIERNES` | **Viernes** | 星期五（守齋日） | `biân-ai-sī` | **7** | 0 | 7 | 0 | 綿挨氏(7) | 1606_Bianlan p.27 |
| 4 | `SABADO` | **Sábado** | 星期六（安息日） | `sa-bô-lū` | **2** | 0 | 2 | 0 | 沙無呂(2) | 1606_Bianlan p.40 |
| 5 | `CUARESMA` | **Cuaresma** | 四旬期（大齋期） | `ko-lê-sī-má` | **1** | 0 | 1 | 0 | 高黎氏馬(1) | 1606_Bianlan p.443 |
| 6 | `VIGILIA` | **Vigilia** | 瞻禮前夕（守大齋日） | `bî-hi-lí-a` | **2** | 0 | 2 | 0 | 微希里啞(2) | 1606_Bianlan p.443 |

### 五、在菲譯著者、聖人、教父與殉道聖女（41 詞群・243 例次）

| # | 詞群 ID | 西／拉原詞 | 釋義 | 1600 閩南語擬音 | 總次 | 1593實錄 | 1606便覽 | 1607格物 | 實證寫法（頻次） | 首見頁次 |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | `JUAN_COBO` | **Cobo Juan (高母羨)** | 高母羨（1593《實錄》作者 Juan Cobo） | `ko-bó-siān (口旁音譯「高母羨」)` | **1** | 1 | 0 | 0 | 嗃呣𠵸(1) | 1593_Shilu p.16 |
| 2 | `DOMINGO_DE_NIEVA` | **Domingo de Nieva** | 羅明敖·黎石媽（1606《便覽》作者） | `lô-bîng-gô lê nî-má` | **1** | 0 | 1 | 0 | 罗明敖黎石媽(1) | 1606_Bianlan p.554 |
| 3 | `TOMAS` | **Tomás (Mayor / Apóstol)** | 多瑪斯（1607《格物》譯者 Tomás Mayor 及聖多瑪宗徒） | `to-má-sī` | **6** | 0 | 0 | 6 | 多媽氏(4)、多麻氏(1)、哆媽氏(1) | 1607_Gewu p.12 |
| 4 | `SANTO_DOMINGO` | **Santo Domingo** | 聖多明我（道明會會祖） | `san-tû lô-bîng-gô` | **9** | 0 | 7 | 2 | 山厨罗明敖(7)、山厨罗明教(1)、山哆罗明敖(1) | 1606_Bianlan p.40 |
| 5 | `SAN_PEDRO` | **San Pedro / Pedro** | 聖伯多祿（彼得） | `san pè-lô` | **30** | 0 | 5 | 25 | 山敝罗(20)、山散罗(7)、山散啰(1)、山敝啰(1)、敝罗(1) | 1606_Bianlan p.247 |
| 6 | `SAN_PABLO` | **San Pablo** | 聖保祿（保羅） | `san pa-lô / san bā-lô` | **15** | 0 | 11 | 4 | 山峇罗(8)、山巴罗(2)、山苔罗(1)、山荅罗(1)、山荅羅(1) 等7式 | 1606_Bianlan p.154 |
| 7 | `SAN_JUAN` | **San Juan** | 聖若望（約翰） | `san siān / san su-àm` | **16** | 0 | 15 | 1 | 山羨(15)、山湏暗(1) | 1606_Bianlan p.35 |
| 8 | `SAN_JUAN_BAUTISTA` | **San Juan Bautista** | 聖若翰洗者（施洗約翰） | `san siān bâu-ti-si̍t-ta̍h` | **7** | 0 | 7 | 0 | 山羨茅知实踏(2)、山羨芽知实踏(1)、山美弟知实跳(1)、山羨茅知实(1)、山羨哥知实踏(1) 等6式 | 1606_Bianlan p.35 |
| 9 | `SAN_JUAN_CLIMACO` | **San Juan Clímaco** | 聖若望·克利馬科 | `san siān ko-lî-má-ko` | **4** | 0 | 4 | 0 | 山羨哥兀媽高(2)、山美奇无馬高(1)、山美奇兀瑪高(1) | 1606_Bianlan p.239 |
| 10 | `SAN_ANDRES` | **Andrés** | 聖安德肋（宗徒） | `an-ti̍t-lê-sī` | **1** | 0 | 0 | 1 | 安直黎氏(1) | 1607_Gewu p.444 |
| 11 | `FELIPE` | **Felipe** | 斐理伯（宗徒腓力） | `pi-lí-pè` | **2** | 0 | 0 | 2 | 卑里敝(2) | 1607_Gewu p.444 |
| 12 | `SAN_JOSE` | **San José / José** | 聖若瑟（約瑟） | `san su-si̍p / san so-si̍p` | **73** | 0 | 5 | 68 | 唆習(61)、山須習(5)、山唆習(5)、須習(2) | 1606_Bianlan p.32 |
| 13 | `SAN_GABRIEL` | **San Gabriel** | 聖加俾額爾總領天使 | `san gâ-la̍h-bia̍t` | **5** | 0 | 4 | 1 | 山呀膀滅(2)、山呀膀戒(1)、山呀膀𤼭(1)、山牙勝滅(1) | 1606_Bianlan p.22 |
| 14 | `SAN_AGUSTIN` | **San Agustín** | 聖奧斯定（全三書貫穿之教父！） | `a-gū-sī-tîn / san a-gû-si̍t-tin` | **12** | 1 | 5 | 6 | 山唖余实珎(4)、亞遇是塵(1)、山啞愚实弥(1)、山啞愚实珎(1)、山唖愚实珍(1) 等9式 | 1593_Shilu p.62 |
| 15 | `SAN_JERONIMO` | **San Jerónimo** | 聖熱羅尼莫（同詞並見「西」se /「奚」he 雙軌見證西語擦音演變！） | `san he-lûn-lí-bō / san se-lûn-lí-bī` | **3** | 0 | 2 | 1 | 山西罗倫僚(1)、山西論里胃(1)、山奚倫里冒(1) | 1606_Bianlan p.239 |
| 16 | `SAN_GREGORIO` | **San Gregorio / Gregorio XIII** | 聖額我略（教宗） | `san gê-lê-gō-liâu` | **3** | 0 | 3 | 0 | 倪黎敖寮(1)、山倪黎敖僚(1)、山倪黎傲僚(1) | 1606_Bianlan p.45 |
| 17 | `CLEMENTE` | **Clemente (Papa Clemente VIII)** | 教宗克勉八世（1607年時任教宗） | `kî-lî-bîn-tī` | **2** | 0 | 0 | 2 | 奇兀民治(2) | 1607_Gewu p.512 |
| 18 | `SAN_BASILIO` | **San Basilio** | 聖巴西略 | `san bā-si-liâu` | **2** | 0 | 2 | 0 | 山猶施僚(2) | 1606_Bianlan p.240 |
| 19 | `SAN_BERNARDO` | **San Bernardo** | 聖伯爾納鐸 | `san bi̍k-lê-ná-lo̍k` | **1** | 0 | 1 | 0 | 山默黎那落(1) | 1606_Bianlan p.378 |
| 20 | `SAN_BUENAVENTURA` | **San Buenaventura** | 聖文都拉（波拿文圖拉） | `san buê-la̍h-bûn-tu-la̍h` | **1** | 0 | 1 | 0 | 山梅膀文株膀(1) | 1606_Bianlan p.373 |
| 21 | `SAN_FRANCISCO` | **San Francisco** | 聖方濟各 | `san hut-lân-si-sik-kó` | **1** | 0 | 1 | 0 | 山弗难系釋果(1) | 1606_Bianlan p.324 |
| 22 | `SAN_ANTONIO` | **San Antonio** | 聖安多尼 | `san an-tun-gû / san an-tun-u` | **2** | 0 | 2 | 0 | 山安敦吁(1)、山安敦牛(1) | 1606_Bianlan p.242 |
| 23 | `SAN_ESTEBAN` | **San Esteban** | 聖斯德望（首位殉道者） | `san ai-si̍t-te-bān` | **1** | 0 | 1 | 0 | 山挨实低万(1) | 1606_Bianlan p.263 |
| 24 | `SAN_LORENZO` | **San Lorenzo / Lorenzo** | 聖老楞佐（殉道聖人） | `san lô-liân-sò / lô-liân-siàu` | **5** | 0 | 1 | 4 | 罗嗹鞘(4)、山罗連掃(1) | 1606_Bianlan p.263 |
| 25 | `SAN_IGNACIO` | **San Ignacio** | 聖依納爵（安提阿殉道主教） | `san tsiàu-a-gî-la̍h` | **1** | 0 | 1 | 0 | 山噍啞宜膀(1) | 1606_Bianlan p.263 |
| 26 | `SAN_MARTIN` | **San Martín** | 聖瑪爾定 | `san mâ-la̍h-tīng` | **1** | 0 | 1 | 0 | 山麻勝定(1) | 1606_Bianlan p.96 |
| 27 | `SAN_LUIS` | **San Luis** | 聖路易國王（法王路易九世） | `san luî-sī` | **1** | 0 | 1 | 0 | 山雷氏(1) | 1606_Bianlan p.96 |
| 28 | `SAN_ARSENIO` | **Arsenio** | 聖阿爾塞尼奧（沙漠教父） | `kiat-se-niû` | **1** | 0 | 1 | 0 | 掲西娘(1) | 1606_Bianlan p.308 |
| 29 | `SANTA_ISABEL` | **Santa Isabel** | 聖依撒伯爾（以利沙伯） | `san-ta i-sa-bî` | **5** | 0 | 5 | 0 | 山礁依沙迷(2)、山磋依沙迷(1)、山礁依沙民(1)、山礁依抇迷(1) | 1606_Bianlan p.35 |
| 30 | `MARIA_MAGDALENA` | **Magdalena** | 瑪利亞·瑪達肋納（抹大拉的馬利亞） | `mâ-ka-liân-ná / mâ-ka-nî-ná` | **2** | 0 | 2 | 0 | 麻膠尼那(1)、麻交漣那(1) | 1606_Bianlan p.159 |
| 31 | `SANTA_CATALINA_DE_SIENA` | **Santa Catalina de Siena** | 聖加大利納·錫耶納 | `san-ta ka-ta-liân-ná nî sin-ná` | **1** | 0 | 1 | 0 | 山礁交礁連那尼申那(1) | 1606_Bianlan p.406 |
| 32 | `SANTA_SUSANA` | **Santa Susana** | 聖蘇撒納 | `san-ta sū-san-iâ` | **1** | 0 | 1 | 0 | 山礁士山耶(1) | 1606_Bianlan p.243 |
| 33 | `EULALIA` | **Eulalia (Santa Eulalia de Mérida)** | 聖歐拉利亞（梅里達殉道聖女） | `o-lâi-iâ` | **4** | 0 | 0 | 4 | 阿来耶(3)、阿未耶(1) | 1607_Gewu p.567 |
| 34 | `JULIA` | **Julia** | 聖尤利亞（梅里達殉道聖女） | `hû-lí-iâ` | **1** | 0 | 0 | 1 | 孚里耶(1) | 1607_Gewu p.568 |
| 35 | `MARTINA` | **Martina** | 聖瑪爾蒂納（羅馬殉道聖女） | `má-la̍h-tin-iâ` | **2** | 0 | 0 | 2 | 馬膀珍耶(2) | 1607_Gewu p.579 |
| 36 | `URSULA` | **Úrsula** | 聖烏蘇拉（率一萬一千童貞殉道） | `ū-su-la̍h` | **5** | 0 | 0 | 5 | 預須膀(5) | 1607_Gewu p.597 |
| 37 | `ROMAN` | **Román / Romanus** | 聖羅曼（羅馬兵士殉道者） | `lô-ló-bân` | **4** | 0 | 0 | 4 | 罗老蛮(4) | 1607_Gewu p.592 |
| 38 | `HIPOLITO` | **Hipólito** | 聖希波呂托（殉道者） | `i-po-lí-tû` | **1** | 0 | 0 | 1 | 依褒里除(1) | 1607_Gewu p.593 |
| 39 | `DIONISIO` | **Dionisio (Areopagita)** | 狄奧尼修斯（雅典亞略巴古賢士） | `liông-jí-si-o / tsìn-uí-siàu` | **2** | 0 | 0 | 2 | 晋唯鞘(1)、隆迩施阿(1) | 1607_Gewu p.483 |
| 40 | `EUGENIO` | **Eugenio (Obispo de Cartago)** | 聖歐根尼奧（迦太基主教） | `o͘-iâm-jí-o` | **1** | 0 | 0 | 1 | 烏鹽迩阿(1) | 1607_Gewu p.615 |
| 41 | `CIROLA` | **Cirola / Cyrola** | 西羅拉（亞略派異端主教） | `si-lô-la̍h` | **7** | 0 | 0 | 7 | 施劳膀(7) | 1607_Gewu p.612 |

### 六、聖經舊約／新約人物與羅馬／猶大史王（127 詞群・642 例次）

| # | 詞群 ID | 西／拉原詞 | 釋義 | 1600 閩南語擬音 | 總次 | 1593實錄 | 1606便覽 | 1607格物 | 實證寫法（頻次） | 首見頁次 |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | `ADAN` | **Adán** | 亞當（始祖；貫穿三書！） | `a-lân` | **51** | 1 | 7 | 43 | 唖蘭(26)、啞蘭(20)、亞蘭(3)、啞難(1)、唖闌(1) | 1593_Shilu p.117 |
| 2 | `EVA` | **Eva** | 夏娃（始祖母） | `î-má / gô-má` | **16** | 0 | 5 | 11 | 娥媽(10)、姨媽(6) | 1606_Bianlan p.1 |
| 3 | `VIRAGO` | **Virago (Vulgate Gen 2:23)** | 微臈（拉丁聖經創2:23「男人骨肉所成之女」） | `bî-la̍h (direct proof of 臈/臘!)` | **1** | 0 | 0 | 1 | 微臈(1) | 1607_Gewu p.277 |
| 4 | `CAIN` | **Caín** | 該隱 | `kai-in` | **21** | 0 | 0 | 21 | 偕因(21) | 1607_Gewu p.281 |
| 5 | `ABEL` | **Abel** | 亞伯爾（亞伯） | `a-bê` | **7** | 0 | 0 | 7 | 唖迷(7) | 1607_Gewu p.281 |
| 6 | `ENOC` | **Enoc** | 以諾 | `ai-lo̍k / iâ-lo̍k` | **5** | 0 | 0 | 5 | 爺駱(3)、挨駱(2) | 1607_Gewu p.284 |
| 7 | `IRAD` | **Irad** | 以拿 | `î-li̍k` | **1** | 0 | 0 | 1 | 夷力(1) | 1607_Gewu p.284 |
| 8 | `MAVIAEL` | **Maviael (Mehujael)** | 米戶雅利 | `mâ-bî-a-i̍k` | **1** | 0 | 0 | 1 | 麻微唖翼(1) | 1607_Gewu p.284 |
| 9 | `MATUSAEL` | **Matusael** | 瑪土撒利 | `mâ-tu-sa-i̍k` | **1** | 0 | 0 | 1 | 麻誅沙翼(1) | 1607_Gewu p.284 |
| 10 | `LAMEC` | **Lamec** | 拉麥 | `lâm-ik` | **5** | 0 | 0 | 5 | 南益(5) | 1607_Gewu p.284 |
| 11 | `ADA` | **Ada** | 亞大（拉麥之妻） | `a-la̍h` | **2** | 0 | 0 | 2 | 唖勝(2) | 1607_Gewu p.284 |
| 12 | `SELA` | **Sela (Zillah)** | 洗拉（拉麥次妻） | `sa-la̍h` | **1** | 0 | 0 | 1 | 紗勝(1) | 1607_Gewu p.284 |
| 13 | `JABEL` | **Jabel** | 雅八（牧者之祖） | `sa-bi̍k` | **2** | 0 | 0 | 2 | 沙默(2) | 1607_Gewu p.284 |
| 14 | `TUBALCAIN` | **Tubalcaín / Jubal** | 土八該隱／猶八 | `tu-sik-kai-in` | **3** | 0 | 0 | 3 | 誅識(2)、誅識偕因(1) | 1607_Gewu p.284 |
| 15 | `ENOS` | **Enós** | 以挪士 | `ai-nō-sū` | **4** | 0 | 0 | 4 | 挨懦士(4) | 1607_Gewu p.285 |
| 16 | `CAINAN` | **Cainán** | 該南 | `kai-in-lâm` | **3** | 0 | 0 | 3 | 偕因南(3) | 1607_Gewu p.293 |
| 17 | `MALALEEL` | **Malaleel** | 瑪勒列 | `má-la̍h-lê-it` | **3** | 0 | 0 | 3 | 瑪勝黎乙(3) | 1607_Gewu p.293 |
| 18 | `JARED` | **Jared** | 雅列 | `iâ-nî` | **3** | 0 | 0 | 3 | 耶尼(3) | 1607_Gewu p.293 |
| 19 | `MATUSALEN` | **Matusalén** | 瑪土撒拉 | `mâ-tu-sa-lâm` | **3** | 0 | 0 | 3 | 麻誅沙南(3) | 1607_Gewu p.294 |
| 20 | `ELIAS` | **Elías** | 以利亞（先知） | `ai-lí-a-sī` | **1** | 0 | 0 | 1 | 挨里唖氏(1) | 1607_Gewu p.294 |
| 21 | `NOE` | **Noé** | 諾厄（挪亞） | `jû-ai / nō-ai` | **49** | 0 | 0 | 49 | 儒挨(45)、懦挨(4) | 1607_Gewu p.295 |
| 22 | `TITEA` | **Titea** | 提忒亞（挪亞之妻，見文藝復興史籍） | `ti-te-a` | **3** | 0 | 0 | 3 | 知低啞(3) | 1607_Gewu p.650 |
| 23 | `JAFET` | **Jafet (挪亞三子)** | 雅弗（挪亞三子） | `iâ-hē / iâ-phè` | **3** | 0 | 0 | 3 | 耶胖(2)、耶盻(1) | 1607_Gewu p.295 |
| 24 | `ARFAXAD` | **Arfaxad** | 亞法撒 | `a-hua̍t-sat` | **3** | 0 | 0 | 3 | 啞伐薩(3) | 1607_Gewu p.319 |
| 25 | `SALE` | **Sale** | 沙拉（亞法撒之子） | `sa-li̍k` | **3** | 0 | 0 | 3 | 沙歷(3) | 1607_Gewu p.319 |
| 26 | `HEBER` | **Heber** | 希伯（希伯來之祖） | `ai-bi̍k` | **5** | 0 | 0 | 5 | 挨默(5) | 1607_Gewu p.319 |
| 27 | `FALEG` | **Faleg (Peleg)** | 法勒 | `hua-li̍k` | **6** | 0 | 0 | 6 | 花慄(6) | 1607_Gewu p.319 |
| 28 | `NEMROD` | **Nemrod** | 寧錄（建巴別塔者） | `lîm-bû-pa` | **5** | 0 | 0 | 5 | 林巫巴(5) | 1607_Gewu p.320 |
| 29 | `SARUG` | **Sarug** | 西鹿 | `sa-lo̍k` | **3** | 0 | 0 | 3 | 沙駱(3) | 1607_Gewu p.324 |
| 30 | `NACOR` | **Nacor** | 拿鶴 | `ná-kut` | **3** | 0 | 0 | 3 | 那骨(3) | 1607_Gewu p.324 |
| 31 | `TARE` | **Taré** | 他拉（亞伯拉罕之父） | `ta-lé` | **3** | 0 | 0 | 3 | 燋礼(3) | 1607_Gewu p.324 |
| 32 | `ABRAHAM` | **Abraham** | 亞伯拉罕 | `a-bâ-la̍h-hàn` | **11** | 0 | 6 | 5 | 啞猫膀漢(4)、啞猶勝漢(2)、唖猫勝漢(2)、啞猶膀漢(1)、唖勃膀漢(1) 等6式 | 1606_Bianlan p.159 |
| 33 | `SARA` | **Sara** | 撒拉（亞伯拉罕之妻） | `sa-la̍h` | **2** | 0 | 0 | 2 | 沙臘(2) | 1607_Gewu p.326 |
| 34 | `ISAAC` | **Isaac** | 以撒 | `i-sák (woodblock 依揀 / 一棟)` | **22** | 0 | 2 | 20 | 依揀(20)、一棟(2) | 1606_Bianlan p.261 |
| 35 | `LOT` | **Lot** | 羅得 | `lô-tû` | **19** | 0 | 0 | 19 | 罗厨(19) | 1607_Gewu p.326 |
| 36 | `ESAU` | **Esaú** | 以掃 | `i-sa-ú` | **4** | 0 | 2 | 2 | 依汝宇(2)、沙宇(2) | 1606_Bianlan p.154 |
| 37 | `JACOB` | **Jacob** | 雅各伯（雅各；並見「沙」sa /「夏」hā 雙軌見證西語擦音演變！） | `sa-kó / hā-kok` | **22** | 0 | 2 | 20 | 沙果(21)、夏各(1) | 1606_Bianlan p.166 |
| 38 | `BENJAMIN` | **Benjamín** | 便雅憫（雅各幼子） | `bîng-sa-bîn` | **2** | 0 | 0 | 2 | 明沙民(2) | 1607_Gewu p.357 |
| 39 | `JUDA_PATRIARCH` | **Judá** | 猶大（雅各之子） | `su-la̍h` | **5** | 0 | 0 | 5 | 須腊(5) | 1607_Gewu p.360 |
| 40 | `PUTIFAR` | **Putifar** | 波提乏 | `pâu-ti-huat` | **2** | 0 | 0 | 2 | 匏知法(2) | 1607_Gewu p.347 |
| 41 | `FARAON` | **Faraón** | 法老王 | `hua-la̍h-ông` | **29** | 0 | 0 | 29 | 花膀王(15)、花腊王(9)、花朥王(4)、花膜王(1) | 1607_Gewu p.351 |
| 42 | `MANASES` | **Manasés** | 瑪拿西 | `má-ná-se-sī` | **2** | 0 | 0 | 2 | 馬拿西氏(1)、馬那西氏(1) | 1607_Gewu p.356 |
| 43 | `EFRAIN` | **Efraín** | 以法蓮 | `ai-ho̍k-lâi-ìm` | **1** | 0 | 0 | 1 | 挨伏來蔭(1) | 1607_Gewu p.356 |
| 44 | `MOISES` | **Moisés** | 梅瑟（摩西） | `mô͘-í-se-sī` | **32** | 0 | 4 | 28 | 毛以西氏(32) | 1606_Bianlan p.276 |
| 45 | `AARON` | **Aarón** | 亞倫 | `a-lûn` | **4** | 0 | 0 | 4 | 亜倫(4) | 1607_Gewu p.381 |
| 46 | `CORE_DATAN_ABIRON` | **Coré / Datán / Abirón** | 可拉、大坍、亞比蘭（民數記十六章叛逆三人） | `ko-lê / la̍h-tan / a-bî-lóng` | **3** | 0 | 0 | 3 | 高梨(1)、膀冊(1)、亜微朗(1) | 1607_Gewu p.399 |
| 47 | `JOSUE` | **Josué** | 若蘇厄（約書亞） | `hô-suè` | **5** | 0 | 0 | 5 | 和稅(5) | 1607_Gewu p.401 |
| 48 | `OTONIEL` | **Otoniel** | 俄陀聶（士師） | `o-to-nî-it` | **2** | 0 | 0 | 2 | 阿多尼乙(2) | 1607_Gewu p.401-402 |
| 49 | `AOD` | **Aod (Ehud)** | 以笏（士師） | `ai-ut` | **2** | 0 | 0 | 2 | 哀鬱(2) | 1607_Gewu p.402 |
| 50 | `BARAC` | **Barac** | 巴拉（士師） | `bâ-lio̍k-ka` | **1** | 0 | 0 | 1 | 貓六交(1) | 1607_Gewu p.402 |
| 51 | `DEBORA` | **Débora** | 底波拉（女士師） | `lê-bû-la̍h` | **1** | 0 | 0 | 1 | 黎巫勝(1) | 1607_Gewu p.402 |
| 52 | `GEDEON` | **Gedeón** | 基甸（士師） | `he-lê-ông` | **1** | 0 | 0 | 1 | 奚黎王(1) | 1607_Gewu p.402 |
| 53 | `ABIMELEC` | **Abimelec** | 亞比米勒 | `a-bî-bîng-li̍k` | **1** | 0 | 0 | 1 | 啞微冥歷(1) | 1607_Gewu p.402 |
| 54 | `TOLA` | **Tola** | 陀拉（士師） | `tó-la̍h` | **2** | 0 | 0 | 2 | 倒勝(2) | 1607_Gewu p.402 |
| 55 | `ABESAN` | **Abesán (Ibzán)** | 以比讚（士師） | `a-bê-sán` | **1** | 0 | 0 | 1 | 啞迷產(1) | 1607_Gewu p.403 |
| 56 | `AHIALON` | **Ahialón (Elón)** | 以倫（士師） | `a-hi-lóng` | **1** | 0 | 0 | 1 | 啞希朗(1) | 1607_Gewu p.403 |
| 57 | `ABDON` | **Abdón** | 押頓（士師） | `ap-lóng` | **2** | 0 | 0 | 2 | 押朗(2) | 1607_Gewu p.403 |
| 58 | `SANSON` | **Sansón** | 參孫（大力士士師） | `sam-sūn` | **1** | 0 | 0 | 1 | 三順(1) | 1607_Gewu p.403 |
| 59 | `HELI` | **Helí** | 以利（祭司） | `he-lí` | **1** | 0 | 0 | 1 | 奚里(1) | 1607_Gewu p.403 |
| 60 | `SAUL` | **Saúl** | 掃羅王 | `sa-ut` | **3** | 0 | 0 | 3 | 沙鬱(3) | 1607_Gewu p.403 |
| 61 | `DAVID` | **David** | 達味王（大衛王） | `la̍h-bi̍t` | **27** | 0 | 18 | 9 | 勝蜜(15)、膀蜜(10)、膀密(2) | 1606_Bianlan p.117 |
| 62 | `ABSALON` | **Absalón** | 押沙龍 | `ap-sa-lông` | **2** | 0 | 2 | 0 | 押沙郎(2) | 1606_Bianlan p.428 |
| 63 | `SALOMON` | **Salomón** | 撒羅滿（所羅門王） | `sa-lô-bûn` | **13** | 0 | 8 | 5 | 沙罗汶(7)、沙羅汶(5)、沙買汶(1) | 1606_Bianlan p.172 |
| 64 | `ROBOAM` | **Roboam** | 羅波安（猶大王） | `lô-bō-uī` | **1** | 0 | 0 | 1 | 羅磨胃(1) | 1607_Gewu p.405 |
| 65 | `ABIAS` | **Abías** | 亞比雅（猶大王） | `a-bí-iâ-sī` | **2** | 0 | 0 | 2 | 啞美耶氏(2) | 1607_Gewu p.405 |
| 66 | `ASA` | **Asá** | 亞撒（猶大王） | `a-sa` | **2** | 0 | 0 | 2 | 啞沙(2) | 1607_Gewu p.405 |
| 67 | `JOSAFAT` | **Josafat (Rey / Valle de Josafat)** | 約沙法（猶大王／末日審判谷） | `lū-sa-hua-hua̍t / lū-sa-hua̍t` | **2** | 0 | 0 | 2 | 呂沙伐(1)、吕沙花伐(1) | 1607_Gewu p.405 |
| 68 | `JORAM` | **Joram** | 約蘭（猶大王） | `iau-lâm` | **1** | 0 | 0 | 1 | 邀南(1) | 1607_Gewu p.405 |
| 69 | `ATALIA` | **Atalía** | 亞他利雅（猶大王后） | `a-ta-lí-iâ` | **1** | 0 | 0 | 1 | 啞礁里耶(1) | 1607_Gewu p.405 |
| 70 | `JOAS` | **Joás** | 約阿施（猶大王） | `hua-sī` | **1** | 0 | 0 | 1 | 華氏(1) | 1607_Gewu p.406 |
| 71 | `AMASIAS` | **Amasías** | 亞瑪謝（猶大王） | `a-mâ-si-iâ-sī` | **1** | 0 | 0 | 1 | 啞麻施耶氏(1) | 1607_Gewu p.406 |
| 72 | `AZARIAS` | **Azarías** | 亞撒利雅（烏西雅王） | `a-sa-lí-a-sī` | **1** | 0 | 0 | 1 | 啞沙里啞氏(1) | 1607_Gewu p.406 |
| 73 | `JOATAN` | **Joatán (Jotam)** | 約坦（猶大王） | `hû-hua-tâm` | **1** | 0 | 0 | 1 | 扶華談(1) | 1607_Gewu p.406 |
| 74 | `ACAZ` | **Acaz** | 亞哈斯（猶大王） | `a-ka-sī` | **1** | 0 | 0 | 1 | 啞膠氏(1) | 1607_Gewu p.406 |
| 75 | `EZEQUIAS` | **Ezequías** | 希西家王 | `ai-se-kí-iâ-sī / a-se-kí-iâ-sī` | **2** | 0 | 0 | 2 | 挨西已耶氏(1)、啞西已耶氏(1) | 1607_Gewu p.400 |
| 76 | `AMON` | **Amón** | 亞們（猶大王） | `a-bûn` | **1** | 0 | 0 | 1 | 啞汶(1) | 1607_Gewu p.406 |
| 77 | `JOSIAS` | **Josías** | 約西亞（猶大王） | `so-sí-iâ-sī` | **1** | 0 | 0 | 1 | 唆始耶氏(1) | 1607_Gewu p.406 |
| 78 | `JOACAZ` | **Joacaz** | 約哈斯（猶大王） | `so-a-ka-sī` | **1** | 0 | 0 | 1 | 唆啞咬氏(1) | 1607_Gewu p.407 |
| 79 | `JOAQUIN` | **Joaquín (Rey / Padre de María)** | 若亞敬（聖母之父／猶大王約雅敬） | `hua-kím / hua-kín` | **4** | 0 | 0 | 4 | 華謹(3)、華錦(1) | 1607_Gewu p.407 |
| 80 | `SEDECIAS` | **Sedecías** | 西底家（猶大末代王） | `se-lê-kí-a-sī` | **2** | 0 | 0 | 2 | 西黎已啞氏(2) | 1607_Gewu p.407 |
| 81 | `NABUCODONOSOR` | **Nabucodonosor** | 尼布甲尼撒（巴比倫王） | `ná-bû-ko-jû-lô-so` | **1** | 0 | 0 | 1 | 那巫高儒羅梭(1) | 1607_Gewu p.407 |
| 82 | `CIRO` | **Ciro** | 居魯士大帝（波斯王） | `si-lô` | **1** | 0 | 0 | 1 | 施羅(1) | 1607_Gewu p.408 |
| 83 | `ZOROBABEL` | **Zorobabel** | 所羅巴伯 | `so-lô-bâ-bi̍t` | **1** | 0 | 0 | 1 | 唆羅貓蜜(1) | 1607_Gewu p.408 |
| 84 | `ASUERO` | **Asuero** | 亞哈隨魯王（波斯王） | `a-sue-lo̍k` | **1** | 0 | 1 | 0 | 啞衰洛(1) | 1606_Bianlan p.376 |
| 85 | `ALEJANDRO` | **Alejandro (Magno / Janneo) & Alejandra** | 亞歷山大大帝／亞歷山大／亞歷山德拉 | `a-lê-san-lô / a-lê-sang-lô / a-lê-sang-la̍h` | **5** | 0 | 0 | 5 | 啞黎双勝(2)、啞黎山羅(1)、啞黎双螺(1)、啞黎双黎(1) | 1607_Gewu p.408 |
| 86 | `ANTIOCO` | **Antíoco (IV Epífanes)** | 安條克四世（敘利亞王） | `an-tiō-ko` | **10** | 0 | 0 | 10 | 安趙高(10) | 1607_Gewu p.410 |
| 87 | `MATATIAS` | **Matatías** | 瑪塔提亞（馬加比起義領袖） | `mâ-ta-ti-a-sī` | **4** | 0 | 0 | 4 | 麻礁知哩氏(1)、麻礁知啞氏(1)、媽礁知啞氏(1)、媽礁知哩氏(1) | 1607_Gewu p.410 |
| 88 | `JONATAS` | **Jonatás** | 約拿單（馬加比） | `hun-ná-ta̍t-sī` | **1** | 0 | 0 | 1 | 分那達氏(1) | 1607_Gewu p.412 |
| 89 | `HIRCANO` | **Hircano** | 希爾卡努斯（哈斯蒙王朝） | `he-nî-kan-nō` | **7** | 0 | 0 | 7 | 奚尼干懦(6)、戔尼干懦(1) | 1607_Gewu p.410 |
| 90 | `ARISTOBULO` | **Aristóbulo (纠正COMP_03误认亚里士多德)** | 亞里斯多布盧（哈斯蒙猶大王；糾正COMP_03誤作亞里士多德） | `a-nî-si̍t-tō-bû-lū` | **6** | 0 | 0 | 6 | 啞尼实道無呂(6) | 1607_Gewu p.412 |
| 91 | `POMPEYO` | **Pompeyo** | 龐培（羅馬統帥） | `pông-pè` | **1** | 0 | 0 | 1 | 旁蔽(1) | 1607_Gewu p.413 |
| 92 | `ANTIPATRO` | **Antípatro** | 安提帕特（希律之父） | `an-ti-pa-tû-lū` | **2** | 0 | 0 | 2 | 安知巴厨呂(2) | 1607_Gewu p.414 |
| 93 | `ANTIGONO` | **Antígono** | 安提柯（哈斯蒙王） | `an-ti-gô-nō` | **4** | 0 | 0 | 4 | 安知敖懦(4) | 1607_Gewu p.414 |
| 94 | `MARCO_ANTONIO` | **Marco Antonio** | 馬克·安東尼（羅馬統帥） | `má-lô-kuan-gô-iû` | **1** | 0 | 0 | 1 | 媽羅関敖由(1) | 1607_Gewu p.415 |
| 95 | `AUGUSTO_CESAR` | **Augusto César** | 奧古斯都·凱撒（羅馬皇帝） | `au-gû-su̍t-tō se-sa` | **2** | 0 | 0 | 2 | 歐愚述道西沙(1)、唖愚述道西沙(1) | 1607_Gewu p.416 |
| 96 | `HERODES` | **Herodes** | 黑落德王（希律王） | `ai-lô-lê-sī / he-lô-sī` | **23** | 0 | 4 | 19 | 挨罗黎氏(11)、挨羅氏(7)、奚罗氏(3)、矣罗黎士(1)、挨罗氏(1) | 1606_Bianlan p.182 |
| 97 | `ISAIAS` | **Isaías** | 依撒意亞（以賽亞先知） | `ai-sa-i-a-sī` | **1** | 0 | 1 | 0 | 挨沙依啞氏(1) | 1606_Bianlan p.269 |
| 98 | `JEREMIAS` | **Jeremías** | 耶肋米亞（耶利米先知） | `hî-lê-biân-iâ-sī / san jia̍t-biân-iâ-sī` | **3** | 0 | 3 | 0 | 矣黎綿耶氏(2)、山热綿耶氏(1) | 1606_Bianlan p.153 |
| 99 | `OSEAS` | **Oseas** | 歐瑟亞（何西阿先知） | `o-se-a-sī` | **1** | 0 | 1 | 0 | 阿西啞氏(1) | 1606_Bianlan p.401 |
| 100 | `JOB` | **Job** | 約伯（聖約伯） | `san o-ho̍k` | **2** | 0 | 2 | 0 | 山阿伏(1)、山厨吠(1) | 1606_Bianlan p.153 |
| 101 | `TOBIAS` | **Tobías** | 多俾亞 | `tô-bí-a-sī / tô-bí-iâ-sī` | **2** | 0 | 2 | 0 | 陀美耶氏(1)、陀美唖氏(1) | 1606_Bianlan p.81 |
| 102 | `ANA` | **Ana (Madre de María / Profetisa)** | 聖亞納（聖母之母／聖殿女先知） | `an-ná` | **4** | 0 | 3 | 1 | 安那(4) | 1606_Bianlan p.33 |
| 103 | `SIMEON` | **Simeón** | 西默盎（聖殿老先知） | `sî-bîng-ông / sî-bîng-iông` | **8** | 0 | 4 | 4 | 时冥容(6)、时冥王(2) | 1606_Bianlan p.33 |
| 104 | `LAZARO` | **Lázaro** | 拉匝祿（乞丐拉撒路） | `la̍h-sa-lô` | **1** | 0 | 1 | 0 | 蠟沙罗(1) | 1606_Bianlan p.97 |
| 105 | `CANANEA` | **Cananea** | 客納罕婦人（迦南婦人） | `ka-lân-lí-iâ` | **1** | 0 | 1 | 0 | 交难里耶(1) | 1606_Bianlan p.242 |
| 106 | `JUDAS` | **Judas (Iscariote / Macabeo)** | 猶達斯（賣主猶大／馬加比） | `hû-la̍h-sī` | **13** | 0 | 3 | 10 | 扶勝氏(5)、孚膀氏(4)、孚勝氏(2)、子膀氏(1)、扶膀氏(1) | 1606_Bianlan p.60 |
| 107 | `ANAS` | **Anás** | 亞納斯（大司祭） | `an-ná-sī` | **2** | 0 | 2 | 0 | 安那氏(2) | 1606_Bianlan p.214 |
| 108 | `CAIFAS` | **Caifás** | 蓋法（大司祭） | `kai-hua-sī` | **1** | 0 | 0 | 1 | 該華氏(1) | 1607_Gewu p.471 |
| 109 | `PONCIO_PILATO` | **Poncio Pilato / Pilato** | 般雀·比拉多（羅馬總督） | `pún-sū pi-la̍h-tû` | **26** | 0 | 8 | 18 | 卑膀厨(12)、卑𦛨厨(6)、卑勝厨(3)、本事卑膀厨(2)、本事卑勝厨(1) 等7式 | 1606_Bianlan p.30 |
| 110 | `BARRABAS` | **Barrabás** | 巴拉巴（盜賊） | `bâ-la̍h-bat-sī` | **5** | 0 | 3 | 2 | 猶流猶氏(3)、猫膀識氏(2) | 1606_Bianlan p.210 |
| 111 | `SIMON_CIRINEO` | **Simón Cirineo / Simón** | 西滿·基勒乃人（助背十字架者）／西門 | `sim-bûn sî-lê-niû` | **3** | 0 | 1 | 2 | 心文(2)、心文时黎娘(1) | 1606_Bianlan p.58 |
| 112 | `SIMON_MAGO` | **Simón Mago** | 行邪術的西門（與聖伯多祿鬥法） | `sî-bûn má-gô` | **8** | 0 | 0 | 8 | 时文媽敖(8) | 1607_Gewu p.630 |
| 113 | `VALERIANO` | **Valeriano** | 瓦勒良（羅馬皇帝） | `bâ-lê-liân-jû` | **1** | 0 | 0 | 1 | 猫黎嗹儒(1) | 1607_Gewu p.592 |
| 114 | `DECIO` | **Decio** | 德西烏斯（羅馬皇帝） | `lê-siàu` | **1** | 0 | 0 | 1 | 黎鞘(1) | 1607_Gewu p.592 |
| 115 | `MAXIMIANO` | **Maximiano** | 馬克西米安（羅馬皇帝） | `bo̍k-sim-biân-lô` | **1** | 0 | 0 | 1 | 目心綿罗(1) | 1607_Gewu p.565 |
| 116 | `DIOCLECIANO` | **Diocleciano / Maximiano** | 戴克里先（迫害一萬一千童貞女之羅馬皇帝） | `bâ-lîng-ti-lî-a-jû` | **1** | 0 | 0 | 1 | 猫陵知乞唖儒(1) | 1607_Gewu p.596 |
| 117 | `KUBLAI_TARTAR_EMPEROR` | **Cubilai / Coblaso (韃國皇帝，1607《格物》序)** | 高微勝束（《格物》序所記信奉天主教之蒙古/韃靼皇帝，疑為忽必烈/合贊） | `ko-bî-la̍h-sok` | **1** | 0 | 0 | 1 | 高微勝束(1) | 1607_Gewu p.17 |
| 118 | `JOEL` | **Joel (先知，1606《便覽》p.401)** | 岳厄爾（約珥先知） | `o-iàm-lô͘` | **1** | 0 | 1 | 0 | 阿厌鲁(1) | 1606_Bianlan p.401 |
| 119 | `NOEMA` | **Noema (創4:22織紝之祖)** | 拿瑪（拉麥之女，始教織紝） | `tsik-ai-má` | **1** | 0 | 0 | 1 | 即挨媽(1) | 1607_Gewu p.284 |
| 120 | `SEM` | **Sem (挪亞長子)** | 閃（挪亞長子） | `sīm` | **4** | 0 | 0 | 4 | 甚(4) | 1607_Gewu p.295 |
| 121 | `CAM` | **Cam (挪亞次子)** | 含（挪亞次子） | `kam` | **1** | 0 | 0 | 1 | 甘(1) | 1607_Gewu p.295 |
| 122 | `JAIR` | **Jaír (士師)** | 睚珥（士師） | `phue-it` | **2** | 0 | 0 | 2 | 坯乙(2) | 1607_Gewu p.403 |
| 123 | `JEFTE` | **Jefté (士師)** | 耶弗他（士師） | `ong-tuán` | **2** | 0 | 0 | 2 | 翁短(2) | 1607_Gewu p.403 |
| 124 | `OCOZIAS` | **Ocozías (猶大王)** | 亞哈謝（猶大王） | `o-si-a-sī` | **1** | 0 | 0 | 1 | 阿施啞氏(1) | 1607_Gewu p.405 |
| 125 | `RESA` | **Resa (路加福音家譜)** | 利撒（耶穌家譜先祖，路3:27） | `lê-lô-sa` | **1** | 0 | 0 | 1 | 黎螺沙(1) | 1607_Gewu p.408 |
| 126 | `JOANA` | **Joana (路加福音家譜)** | 約亞拿（耶穌家譜先祖，路3:27） | `siān-ná` | **1** | 0 | 0 | 1 | 羨那(1) | 1607_Gewu p.408 |
| 127 | `AMOS_GENEALOGY` | **Amós (路加福音家譜)** | 亞摩斯（耶穌家譜先祖，路3:25） | `a-mô͘-sū` | **1** | 0 | 0 | 1 | 啞毛士(1) | 1607_Gewu p.409 |

### 七、伊比利亞、歐亞菲美與聖經地理族名（45 詞群・349 例次）

| # | 詞群 ID | 西／拉原詞 | 釋義 | 1600 閩南語擬音 | 總次 | 1593實錄 | 1606便覽 | 1607格物 | 實證寫法（頻次） | 首見頁次 |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | `ESPANA` | **España** | 西班牙（預實班啞） | `ū-si̍t-pan-a` | **1** | 0 | 0 | 1 | 預実班啞(1) | 1607_Gewu p.593 |
| 2 | `CASTILLA` | **Castilla** | 卡斯蒂利亞（西班牙／干絲蠟） | `kan-si-la̍h / kan-si-iâ` | **4** | 0 | 0 | 4 | 干施耶(2)、干施蠟(1)、干系蠟(1) | 1607_Gewu p.122 |
| 3 | `FRANCOS` | **Francos / Feringgi (佛郎機)** | 佛郎機／伏郎人（歐洲人、西班牙人） | `hut-lông-ki / ho̍k-lông` | **17** | 7 | 0 | 10 | 佛郎機(7)、佛郎(3)、佛郎国(2)、伏郎人(1)、佛郎人(1) 等8式 | 1593_Shilu p.23 |
| 4 | `MANILA` | **Manila** | 馬尼拉（民希蠟，1593《實錄》牌記） | `bîn-hi-la̍h` | **1** | 1 | 0 | 0 | 民希蠟(1) | 1593_Shilu p.16 |
| 5 | `LUZON` | **Luzón** | 呂宋（菲律賓） | `lū-sòng` | **3** | 1 | 0 | 2 | 呂宋(2)、吕宋(1) | 1593_Shilu p.83 |
| 6 | `MALACA` | **Malaca** | 馬六甲（1593《實錄》並見「蔴力甲」與「馬勝甲」！） | `mâ-la̍t-kah / má-la̍h-kah` | **3** | 3 | 0 | 0 | 馬勝甲(2)、蔴力甲(1) | 1593_Shilu p.83 |
| 7 | `MEXICO` | **México** | 墨西哥（1593《實錄》世界地圖「微色果」，中文首見墨西哥音譯！） | `bî-sik-kó` | **1** | 1 | 0 | 0 | 微色果(1) | 1593_Shilu p.83 |
| 8 | `ROMA` | **Roma** | 羅馬 | `lô-má` | **33** | 0 | 2 | 31 | 罗瑪(15)、羅瑪(15)、罗馬(3) | 1606_Bianlan p.41 |
| 9 | `BRETANA` | **Bretaña / Britania** | 不列顛（布列塔尼） | `bâ-lê-tan-iâ` | **1** | 0 | 0 | 1 | 猫黎丹耶(1) | 1607_Gewu p.597 |
| 10 | `COLONIA` | **Colonia** | 科隆（德國萊茵河名城） | `ko-lûn-lí-iâ` | **1** | 0 | 0 | 1 | 高崙里耶(1) | 1607_Gewu p.597 |
| 11 | `LYON` | **León / Lyon** | 里昂（法國殉道名城） | `liông` | **1** | 0 | 0 | 1 | 隆(1) | 1607_Gewu p.599 |
| 12 | `MERIDA` | **Mérida** | 梅里達（西班牙古城，聖歐拉利亞殉道處） | `bîng-lí-la̍h` | **2** | 0 | 0 | 2 | 冥里膀(2) | 1607_Gewu p.567 |
| 13 | `GRECIA` | **Grecia / Griegos** | 希臘（俱黎舍／義乙挨敖） | `ku-lê-sià / gī-it-ai-gô` | **2** | 0 | 0 | 2 | 俱黎舍(1)、義乙挨敖(1) | 1607_Gewu p.88-89 |
| 14 | `TURCOS` | **Turcos** | 土耳其人（勒班陀海戰奧斯曼帝國） | `tû-lū-kû-sī` | **1** | 0 | 1 | 0 | 除呂渠氏(1) | 1606_Bianlan p.44 |
| 15 | `AFRICA` | **África** | 非洲（北非迦太基） | `a-hui-nî-ka` | **1** | 0 | 0 | 1 | 啞輝尼咬(1) | 1607_Gewu p.612 |
| 16 | `EGIPTO` | **Egipto** | 埃及 | `ai-si̍p-tō` | **39** | 0 | 3 | 36 | 挨習道(39) | 1606_Bianlan p.149 |
| 17 | `ARABIA` | **Arabia** | 阿拉伯（鳳凰所居之國） | `a-la̍h-bî` | **1** | 0 | 0 | 1 | 啞膀微(1) | 1607_Gewu p.209 |
| 18 | `ARARAT` | **Ararat** | 亞拉臘山（一萬殉道者釘死之山） | `a-la̍h-la̍t` | **1** | 0 | 0 | 1 | 唖膀力(1) | 1607_Gewu p.596 |
| 19 | `ARMENIA` | **Armenia** | 亞美尼亞 | `a-lê-bîng-niá` | **1** | 0 | 0 | 1 | 啞黎冥嶺(1) | 1607_Gewu p.413 |
| 20 | `PERSIA` | **Persia** | 波斯 | `pia̍t-sià` | **2** | 0 | 0 | 2 | 別舍(1)、白舍(1) | 1607_Gewu p.408 |
| 21 | `PARTOS` | **Partos** | 帕提亞（安息帝國） | `pa-tu̍t-sū` | **2** | 0 | 0 | 2 | 巴突士(2) | 1607_Gewu p.414 |
| 22 | `BABILONIA` | **Babilonia** | 巴比倫 | `bâ-lí-lûn-iâ` | **3** | 0 | 0 | 3 | 貓里倫耶(2)、貓尼倫耶(1) | 1607_Gewu p.407 |
| 23 | `CALDEA` | **Caldea / Caldeos** | 迦勒底（巴比倫古國） | `ka-lô-o` | **1** | 0 | 0 | 1 | 交螺阿(1) | 1607_Gewu p.650 |
| 24 | `SENAAR` | **Senaar** | 示拿地（巴別塔所在地） | `sim-ná` | **1** | 0 | 0 | 1 | 心拿(1) | 1607_Gewu p.320 |
| 25 | `SIRIA` | **Siria / Celesiria** | 敘利亞／柯里敘利亞 | `se-nî-si-lí-iâ / si-lí-iâ` | **2** | 0 | 0 | 2 | 施里耶(1)、西尼施里耶(1) | 1607_Gewu p.410 |
| 26 | `ANTIOQUIA` | **Antioquía** | 安提阿（安提約基雅） | `an-tiō-kí-iâ` | **1** | 0 | 0 | 1 | 安趙已耶(1) | 1607_Gewu p.415 |
| 27 | `JERUSALEN` | **Jerusalén** | 耶路撒冷 | `se-lū-sa-lîng / jî-lū-sa-lîng` | **23** | 0 | 3 | 20 | 西呂沙陵(12)、西吕沙陵(7)、西呂沙凌(1)、西吕沙凌(1)、西呂以陵(1) 等6式 | 1606_Bianlan p.32 |
| 28 | `BELEN` | **Belén** | 白冷（伯利恆） | `bi̍k-lîng` | **17** | 0 | 7 | 10 | 默嶺(10)、默領(6)、黙嶺(1) | 1606_Bianlan p.34 |
| 29 | `NAZARET` | **Nazaret / Nazareno** | 納匝肋（拿撒勒） | `ná-sa-lîng` | **3** | 0 | 0 | 3 | 那沙陵(2)、那以陵(1) | 1607_Gewu p.416 |
| 30 | `GALILEA` | **Galilea** | 加利肋亞（加利利） | `gâ-lí-lê-iâ / gâ-lê-lí-iâ` | **4** | 0 | 0 | 4 | 呀里螺耶(3)、牙黎里耶(1) | 1607_Gewu p.416 |
| 31 | `JORDAN` | **Jordán** | 約旦河 | `su̍t-lân` | **1** | 0 | 1 | 0 | 术蘭(1) | 1606_Bianlan p.223 |
| 32 | `GETSEMANI` | **Getsemaní** | 革責瑪尼莊園（客西馬尼園） | `he-se-má-nî` | **2** | 0 | 0 | 2 | 奚西媽哖(2) | 1607_Gewu p.468 |
| 33 | `CALVARIO` | **Calvario** | 加爾瓦略山（各各他） | `ka-la̍h-bâ-liâu` | **3** | 0 | 2 | 1 | 膠膀猶番(1)、交膀猶番(1)、交𦛨猫寮(1) | 1606_Bianlan p.58 |
| 34 | `OLIVETE` | **Olivete** | 橄欖山（耶穌升天處） | `o-lî-bê-tû` | **1** | 0 | 0 | 1 | 阿厘迷除(1) | 1607_Gewu p.501 |
| 35 | `CANAAN` | **Canaán** | 客納罕（迦南地） | `kan-ná-hán` | **8** | 0 | 0 | 8 | 干那罕(8) | 1607_Gewu p.356 |
| 36 | `GOSEN` | **Gosén (Gessén)** | 哥珊地（歌珊，埃及牧地） | `he-síng` | **6** | 0 | 0 | 6 | 奚省(6) | 1607_Gewu p.371 |
| 37 | `SINAI` | **Sinaí** | 西乃山（頒布十誡處） | `sin-ná-i` | **1** | 0 | 0 | 1 | 申那依(1) | 1607_Gewu p.397 |
| 38 | `SODOMA` | **Sodoma** | 索多瑪（所多瑪） | `so-lô-má` | **3** | 0 | 0 | 3 | 唆罗馬(3) | 1607_Gewu p.326 |
| 39 | `SEGOR` | **Segor (Zoar)** | 瑣珥（羅得避難小城） | `se-hu̍t-la̍h` | **1** | 0 | 0 | 1 | 西紇臘(1) | 1607_Gewu p.329 |
| 40 | `SIQUEM` | **Siquem** | 舍根（示劍） | `sî-kím / sè-kun` | **4** | 0 | 0 | 4 | 时錦(3)、世軍(1) | 1607_Gewu p.344 |
| 41 | `DOTAN` | **Dotán (Dothain)** | 多坍（約瑟被賣處） | `lô-ta-in` | **1** | 0 | 0 | 1 | 罗礁因(1) | 1607_Gewu p.345 |
| 42 | `FIAHIROT` | **Phihahiroth / Fiahirot** | 比哈希錄（紅海畔營地，出14:2） | `hui-a-hi-lu̍t` | **1** | 0 | 0 | 1 | 非亜希律(1) | 1607_Gewu p.394 |
| 43 | `JUDIOS` | **Judíos (纠正COMP_03误收如大/如太/猶太)** | 猶太人（孚留氏／孚番氏；糾正COMP_03誤收之「如大／如太／猶太」） | `hû-liû-sī` | **49** | 0 | 5 | 44 | 孚番氏(46)、乎留氏(1)、乎番氏(1)、孚留氏(1) | 1606_Bianlan p.58 |
| 44 | `HEBREO` | **Hebreo / Heber-番** | 希伯來人／希伯來語（下迷番） | `hē-bê-hoan` | **94** | 0 | 0 | 94 | 下迷番(94) | 1607_Gewu p.301 |
| 45 | `CUNCIANO` | **Cunciano / Pinos (梅里達鄉野，1607《格物》p.568)** | 君斜懦（梅里達郊外地名，聖歐拉利亞隱居處） | `kun-siâ-nō` | **1** | 0 | 0 | 1 | 君斜懦(1) | 1607_Gewu p.568 |

### 八、西洋博物、醫藥本草與古典哲學人物（5 詞群・8 例次）

| # | 詞群 ID | 西／拉原詞 | 釋義 | 1600 閩南語擬音 | 總次 | 1593實錄 | 1606便覽 | 1607格物 | 實證寫法（頻次） | 首見頁次 |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | `CELIDONIA` | **Celidonia (1593《實錄》佛郎機醫藥草)** | 白屈菜（西洋治眼藥草，1593《實錄》九章） | `se-lí-lô-á` | **1** | 1 | 0 | 0 | 西理羅仔(1) | 1593_Shilu p.145 |
| 2 | `FENIX` | **Fénix (1607《格物》阿拉伯神鳥)** | 菲尼克斯（不死鳥／西方鳳凰，五百年重生） | `hue-pi-sī` | **1** | 0 | 0 | 1 | 灰啤氏(1) | 1607_Gewu p.209 |
| 3 | `MITRIDATES` | **Mitrídates (1607《格物》記性章)** | 米特里達梯六世（通二十二國語言之本都王） | `mî-ti-la̍h-thê-sī` | **1** | 0 | 0 | 1 | 綿知勝提氏(1) | 1607_Gewu p.65 |
| 4 | `DIDIMO` | **Dídimo (1607《格物》耳司聽章)** | 盲人狄迪莫（亞歷山大城雙盲大賢） | `lî-lî-bō` | **1** | 0 | 0 | 1 | 厘々胃(1) | 1607_Gewu p.71 |
| 5 | `APOLO` | **Apolo** | 阿波羅（羅馬太陽神像） | `a-pó-lô` | **4** | 0 | 0 | 4 | 唖保罗(4) | 1607_Gewu p.580 |

## 六、重點詞群逐音節對音與甘為霖臺羅對照示例（全量見 CSV/JSON）

| 詞群 | 原詞 | 實證譯詞 | 音節 | 原音節 | 實刻字 | 底層正字 | 1600 閩南語擬音 | 適配機制 | 甘為霖廈門音臺羅參考 |
| --- | --- | --- | ---: | --- | :---: | :---: | --- | --- | --- |
| `DIOS` | Dios | **僚氏** | 1 | `Dio-` | 僚 | 僚 | `liâu` | `liquid_merger_d_l_r` | `Liau5` |
| `DIOS` | Dios | **僚氏** | 2 | `-s` | 氏 | 氏 | `sī` | `coda_s_to_si_epenthesis` | `Si7` |
| `DIOS` | Dios | **寮氏** | 1 | `Dio-` | 寮 | 寮 | `liâu` | `liquid_merger_d_l_r` | `Liau5/tiau5` |
| `DIOS` | Dios | **寮氏** | 2 | `-s` | 氏 | 氏 | `sī` | `coda_s_to_si_epenthesis` | `Si7` |
| `DIOS` | Dios | **礼音氏** | 1 | `De-` | 礼 | 礼 | `lé` | `liquid_merger_d_l_r` | `Le2/lue2` |
| `DIOS` | Dios | **礼音氏** | 2 | `-u-` | 音 | 音 | `im` | `vowel_glide_adaptation` | `Im1` |
| `DIOS` | Dios | **礼音氏** | 3 | `-s` | 氏 | 氏 | `sī` | `coda_s_to_si_epenthesis` | `Si7` |
| `JESUS` | Jesús / Jesú | **西士氏** | 1 | `Je-` | 西 | 西 | `se` | `sibilant_shift_palatal_s` | `sai1/Se1/si1` |
| `JESUS` | Jesús / Jesú | **西士氏** | 2 | `-sú-` | 士 | 士 | `sū` | `direct_match` | `Su7` |
| `JESUS` | Jesús / Jesú | **西士氏** | 3 | `-s` | 氏 | 氏 | `sī` | `coda_s_to_si_epenthesis` | `Si7` |
| `JESUS` | Jesús / Jesú | **西士** | 1 | `Je-` | 西 | 西 | `se` | `sibilant_shift_palatal_s` | `sai1/Se1/si1` |
| `JESUS` | Jesús / Jesú | **西士** | 2 | `-sú` | 士 | 士 | `sū` | `direct_match` | `Su7` |
| `CRISTO` | Cristo | **奇兀实道** | 1 | `C(ri)-` | 奇 | 奇 | `kî` | `cluster_epenthesis` | `Ki1/Ki5/khia1` |
| `CRISTO` | Cristo | **奇兀实道** | 2 | `-(C)ri-` | 兀 | 兒 | `lî/jî` | `graphic_shorthand_er_for_ri` | `glyph 兀: Gut4/Gut8 || underlying 兒: Ji5` |
| `CRISTO` | Cristo | **奇兀实道** | 3 | `-s-` | 实 | 實 | `si̍t` | `coda_sC_to_checked_t` | `glyph 实: Sit8/tsat8 [var. of 實] || underlying 實: Sit8/tsat8` |
| `CRISTO` | Cristo | **奇兀实道** | 4 | `-to` | 道 | 道 | `tō` | `direct_match` | `To7/thau5/tso7` |
| `CRISTO` | Cristo | **奇厘实道** | 1 | `C(ri)-` | 奇 | 奇 | `kî` | `cluster_epenthesis` | `Ki1/Ki5/khia1` |
| `CRISTO` | Cristo | **奇厘实道** | 2 | `-(C)ri-` | 厘 | 厘 | `lî` | `liquid_merger_d_l_r` | `Li5/Tian5` |
| `CRISTO` | Cristo | **奇厘实道** | 3 | `-s-` | 实 | 實 | `si̍t` | `coda_sC_to_checked_t` | `glyph 实: Sit8/tsat8 [var. of 實] || underlying 實: Sit8/tsat8` |
| `CRISTO` | Cristo | **奇厘实道** | 4 | `-to` | 道 | 道 | `tō` | `direct_match` | `To7/thau5/tso7` |
| `CRISTO` | Cristo | **奇尼实道** | 1 | `C(ri)-` | 奇 | 奇 | `kî` | `cluster_epenthesis` | `Ki1/Ki5/khia1` |
| `CRISTO` | Cristo | **奇尼实道** | 2 | `-(C)ri-` | 尼 | 尼 | `nî` | `liquid_merger_d_l_r` | `Le7/Lik4/li5/Ni5` |
| `CRISTO` | Cristo | **奇尼实道** | 3 | `-s-` | 实 | 實 | `si̍t` | `coda_sC_to_checked_t` | `glyph 实: Sit8/tsat8 [var. of 實] || underlying 實: Sit8/tsat8` |
| `CRISTO` | Cristo | **奇尼实道** | 4 | `-to` | 道 | 道 | `tō` | `direct_match` | `To7/thau5/tso7` |
| `ESPIRITU_SANTO` | Espíritu Santo / Espíritu | **挨氏卑兀厨山道** | 1 | `E-` | 挨 | 挨 | `ai/e` | `vowel_glide_adaptation` | `Ai1/uainn1/ue1` |
| `ESPIRITU_SANTO` | Espíritu Santo / Espíritu | **挨氏卑兀厨山道** | 2 | `-s-` | 氏 | 氏 | `sī` | `coda_s_to_si_epenthesis` | `Si7` |
| `ESPIRITU_SANTO` | Espíritu Santo / Espíritu | **挨氏卑兀厨山道** | 3 | `-pí-` | 卑 | 卑 | `pi` | `direct_match` | `Pi1/Pi7` |
| `ESPIRITU_SANTO` | Espíritu Santo / Espíritu | **挨氏卑兀厨山道** | 4 | `-ri-` | 兀 | 兒 | `lî/jî` | `graphic_shorthand_er_for_ri` | `glyph 兀: Gut4/Gut8 || underlying 兒: Ji5` |
| `ESPIRITU_SANTO` | Espíritu Santo / Espíritu | **挨氏卑兀厨山道** | 5 | `-tu` | 厨 | 廚 | `tû` | `direct_match` | `glyph 厨: Tu5 || underlying 廚: too5/Tu5` |
| `ESPIRITU_SANTO` | Espíritu Santo / Espíritu | **挨氏卑兀厨山道** | 6 | `San-` | 山 | 山 | `san` | `coda_nasal_retention` | `sam1/San1/sian1/suann1` |
| `ESPIRITU_SANTO` | Espíritu Santo / Espíritu | **挨氏卑兀厨山道** | 7 | `-to` | 道 | 道 | `tō` | `direct_match` | `To7/thau5/tso7` |
| `ESPIRITU_SANTO` | Espíritu Santo / Espíritu | **一氏卑尼厨山道** | 1 | `E-` | 一 | 一 | `it` | `vowel_glide_adaptation` | `tsit8/It4` |
| `ESPIRITU_SANTO` | Espíritu Santo / Espíritu | **一氏卑尼厨山道** | 2 | `-s-` | 氏 | 氏 | `sī` | `coda_s_to_si_epenthesis` | `Si7` |
| `ESPIRITU_SANTO` | Espíritu Santo / Espíritu | **一氏卑尼厨山道** | 3 | `-pí-` | 卑 | 卑 | `pi` | `direct_match` | `Pi1/Pi7` |
| `ESPIRITU_SANTO` | Espíritu Santo / Espíritu | **一氏卑尼厨山道** | 4 | `-ri-` | 尼 | 尼 | `nî` | `liquid_merger_d_l_r` | `Le7/Lik4/li5/Ni5` |
| `ESPIRITU_SANTO` | Espíritu Santo / Espíritu | **一氏卑尼厨山道** | 5 | `-tu` | 厨 | 廚 | `tû` | `direct_match` | `glyph 厨: Tu5 || underlying 廚: too5/Tu5` |
| `ESPIRITU_SANTO` | Espíritu Santo / Espíritu | **一氏卑尼厨山道** | 6 | `San-` | 山 | 山 | `san` | `coda_nasal_retention` | `sam1/San1/sian1/suann1` |
| `ESPIRITU_SANTO` | Espíritu Santo / Espíritu | **一氏卑尼厨山道** | 7 | `-to` | 道 | 道 | `tō` | `direct_match` | `To7/thau5/tso7` |
| `SANTA_MARIA` | Santa María / María | **山礁媽厘啞** | 1 | `San-` | 山 | 山 | `san` | `coda_nasal_retention` | `sam1/San1/sian1/suann1` |
| `SANTA_MARIA` | Santa María / María | **山礁媽厘啞** | 2 | `-ta` | 礁 | 礁 | `ta` | `direct_match` | `Tsiau1/Tsiau5/Ta1` |
| `SANTA_MARIA` | Santa María / María | **山礁媽厘啞** | 3 | `Ma-` | 媽 | 媽 | `má` | `direct_match` | `Ma2` |
| `SANTA_MARIA` | Santa María / María | **山礁媽厘啞** | 4 | `-rí-` | 厘 | 厘 | `lî` | `liquid_merger_d_l_r` | `Li5/Tian5` |
| `SANTA_MARIA` | Santa María / María | **山礁媽厘啞** | 5 | `-a` | 啞 | 啞 | `a` | `direct_match` | `A1/A3/Ik4/Ok4` |
| `SANTA_MARIA` | Santa María / María | **山礁媽兀啞** | 1 | `San-` | 山 | 山 | `san` | `coda_nasal_retention` | `sam1/San1/sian1/suann1` |
| `SANTA_MARIA` | Santa María / María | **山礁媽兀啞** | 2 | `-ta` | 礁 | 礁 | `ta` | `direct_match` | `Tsiau1/Tsiau5/Ta1` |
| `SANTA_MARIA` | Santa María / María | **山礁媽兀啞** | 3 | `Ma-` | 媽 | 媽 | `má` | `direct_match` | `Ma2` |
| `SANTA_MARIA` | Santa María / María | **山礁媽兀啞** | 4 | `-rí-` | 兀 | 兒 | `lî/jî` | `graphic_shorthand_er_for_ri` | `glyph 兀: Gut4/Gut8 || underlying 兒: Ji5` |
| `SANTA_MARIA` | Santa María / María | **山礁媽兀啞** | 5 | `-a` | 啞 | 啞 | `a` | `direct_match` | `A1/A3/Ik4/Ok4` |
| `GRACIA` | Gracia | **呀膀舍** | 1 | `G(ra)-` | 呀 | 呀 | `gâ` | `velar_voiced_g` | `Ga5/gia5` |
| `GRACIA` | Gracia | **呀膀舍** | 2 | `-(G)ra-` | 膀 | 臘 | `la̍h` | `graphic_shorthand_lah_for_la_ra_da` | `glyph 膀: Pong5 || underlying 臘: lah8/Lap8/Liap8` |
| `GRACIA` | Gracia | **呀膀舍** | 3 | `-cia` | 舍 | 舍 | `sià` | `direct_match` | `Sia2/Sia3` |
| `GRACIA` | Gracia | **呀勝舍** | 1 | `G(ra)-` | 呀 | 呀 | `gâ` | `velar_voiced_g` | `Ga5/gia5` |
| `GRACIA` | Gracia | **呀勝舍** | 2 | `-(G)ra-` | 勝 | 臘 | `la̍h` | `graphic_shorthand_lah_for_la_ra_da` | `glyph 勝: Sing1/Sing3 || underlying 臘: lah8/Lap8/Liap8` |
| `GRACIA` | Gracia | **呀勝舍** | 3 | `-cia` | 舍 | 舍 | `sià` | `direct_match` | `Sia2/Sia3` |
| `POTESTADES` | Potestades | **保茶礁低氏** | 1 | `Po-` | 保 | 保 | `pó` | `direct_match` | `Po2` |
| `POTESTADES` | Potestades | **保茶礁低氏** | 2 | `-tes-` | 茶 | 茶 | `tê` | `direct_match` | `Tsha5/Too5` |
| `POTESTADES` | Potestades | **保茶礁低氏** | 3 | `-ta-` | 礁 | 礁 | `ta` | `direct_match` | `Tsiau1/Tsiau5/Ta1` |
| `POTESTADES` | Potestades | **保茶礁低氏** | 4 | `-de-` | 低 | 低 | `te` | `direct_match` | `ke7/Te1` |
| `POTESTADES` | Potestades | **保茶礁低氏** | 5 | `-s` | 氏 | 氏 | `sī` | `coda_s_to_si_epenthesis` | `Si7` |
| `SACRAMENTO` | Sacramento | **沙膠覽民厨** | 1 | `Sa-` | 沙 | 沙 | `sa` | `direct_match` | `Sa1/sua1` |
| `SACRAMENTO` | Sacramento | **沙膠覽民厨** | 2 | `-c(ra)-` | 膠 | 膠 | `ka` | `cluster_epenthesis` | `ka1/Kau1` |
| `SACRAMENTO` | Sacramento | **沙膠覽民厨** | 3 | `-(c)ra-` | 覽 | 覽 | `lám` | `liquid_merger_d_l_r` | `Lam2` |
| `SACRAMENTO` | Sacramento | **沙膠覽民厨** | 4 | `-men-` | 民 | 民 | `bîn` | `denasalization_m_to_b` | `Bin5` |
| `SACRAMENTO` | Sacramento | **沙膠覽民厨** | 5 | `-to` | 厨 | 廚 | `tû` | `direct_match` | `glyph 厨: Tu5 || underlying 廚: too5/Tu5` |
| `BAUTISMO` | Bautismo | **茅知氏冒** | 1 | `Bau-` | 茅 | 茅 | `mâu/bâu` | `bilabial_voiced_b` | `hm5/Mau5` |
| `BAUTISMO` | Bautismo | **茅知氏冒** | 2 | `-ti-` | 知 | 知 | `ti` | `direct_match` | `Ti1/Ti3/tsai1` |
| `BAUTISMO` | Bautismo | **茅知氏冒** | 3 | `-s-` | 氏 | 氏 | `sī` | `coda_s_to_si_epenthesis` | `Si7` |
| `BAUTISMO` | Bautismo | **茅知氏冒** | 4 | `-mo` | 冒 | 冒 | `mō͘/bō` | `direct_match` | `mau7/Moo7` |
| `BAUTISMO` | Bautismo | **孛知氏冒** | 1 | `Bau-` | 孛 | 孛 | `po̍t/puē` | `direct_match` | `Pue7/Put8` |
| `BAUTISMO` | Bautismo | **孛知氏冒** | 2 | `-ti-` | 知 | 知 | `ti` | `direct_match` | `Ti1/Ti3/tsai1` |
| `BAUTISMO` | Bautismo | **孛知氏冒** | 3 | `-s-` | 氏 | 氏 | `sī` | `coda_s_to_si_epenthesis` | `Si7` |
| `BAUTISMO` | Bautismo | **孛知氏冒** | 4 | `-mo` | 冒 | 冒 | `mō͘/bō` | `direct_match` | `mau7/Moo7` |
| `CONFIRMACION` | Confirmación | **光丕馬松** | 1 | `Con-` | 光 | 光 | `kong` | `coda_nasal_retention` | `kng1/Kong1` |
| `CONFIRMACION` | Confirmación | **光丕馬松** | 2 | `-fir-` | 丕 | 丕 | `phi` | `f_to_h_substitution` | `Phi1` |
| `CONFIRMACION` | Confirmación | **光丕馬松** | 3 | `-ma-` | 馬 | 馬 | `má` | `direct_match` | `be2/Ma2` |
| `CONFIRMACION` | Confirmación | **光丕馬松** | 4 | `-ción` | 松 | 松 | `siông` | `coda_nasal_retention` | `tshing5/Siong5/song5` |
| `EUCARISTIA` | Eucaristía | **腰巧乞实爹** | 1 | `Eu-` | 腰 | 腰 | `iau` | `vowel_glide_adaptation` | `Iau1/io1` |
| `EUCARISTIA` | Eucaristía | **腰巧乞实爹** | 2 | `-ca-` | 巧 | 巧 | `kháu` | `direct_match` | `kha2/kham2/Khau2/khiau2` |
| `EUCARISTIA` | Eucaristía | **腰巧乞实爹** | 3 | `-ri-` | 乞 | 兒 | `lî/jî` | `graphic_shorthand_er_for_ri` | `glyph 乞: At4/Khit4 || underlying 兒: Ji5` |
| `EUCARISTIA` | Eucaristía | **腰巧乞实爹** | 4 | `-s-` | 实 | 實 | `si̍t` | `coda_sC_to_checked_t` | `glyph 实: Sit8/tsat8 [var. of 實] || underlying 實: Sit8/tsat8` |
| `EUCARISTIA` | Eucaristía | **腰巧乞实爹** | 5 | `-tía` | 爹 | 爹 | `tia` | `direct_match` | `Tia1` |
| `EXTREMAUNCION` | Extremaunción | **挨氏馬温松** | 1 | `E-` | 挨 | 挨 | `ai/e` | `vowel_glide_adaptation` | `Ai1/uainn1/ue1` |
| `EXTREMAUNCION` | Extremaunción | **挨氏馬温松** | 2 | `-x(tre)-` | 氏 | 氏 | `sī` | `coda_s_to_si_epenthesis` | `Si7` |
| `EXTREMAUNCION` | Extremaunción | **挨氏馬温松** | 3 | `-ma-` | 馬 | 馬 | `má` | `direct_match` | `be2/Ma2` |
| `EXTREMAUNCION` | Extremaunción | **挨氏馬温松** | 4 | `-un-` | 温 | 溫 | `un` | `coda_nasal_retention` | `glyph 温: Un1/Un3 || underlying 溫: Un1/Un3` |
| `EXTREMAUNCION` | Extremaunción | **挨氏馬温松** | 5 | `-ción` | 松 | 松 | `siông` | `coda_nasal_retention` | `tshing5/Siong5/song5` |
| `MILAGRO` | Milagro | **綿膀敖羅** | 1 | `Mi-` | 綿 | 綿 | `mî` | `direct_match` | `Bian5/mi5` |
| `MILAGRO` | Milagro | **綿膀敖羅** | 2 | `-la-` | 膀 | 臘 | `la̍h` | `graphic_shorthand_lah_for_la_ra_da` | `glyph 膀: Pong5 || underlying 臘: lah8/Lap8/Liap8` |
| `MILAGRO` | Milagro | **綿膀敖羅** | 3 | `-g(ro)` | 敖 | 敖 | `gô` | `velar_voiced_g` | `Go5/Go7/Ngoo5/Ngoo7` |
| `MILAGRO` | Milagro | **綿膀敖羅** | 4 | `-(g)ro` | 羅 | 羅 | `lô` | `liquid_merger_d_l_r` | `Lo5` |
| `SAN_JERONIMO` | San Jerónimo | **山奚倫里冒** | 1 | `San` | 山 | 山 | `san` | `coda_nasal_retention` | `sam1/San1/sian1/suann1` |
| `SAN_JERONIMO` | San Jerónimo | **山奚倫里冒** | 2 | `Je-` | 奚 | 奚 | `he` | `sibilant_shift_velar_h` | `He5` |
| `SAN_JERONIMO` | San Jerónimo | **山奚倫里冒** | 3 | `-ró-` | 倫 | 倫 | `lûn` | `liquid_merger_d_l_r` | `Lun5` |
| `SAN_JERONIMO` | San Jerónimo | **山奚倫里冒** | 4 | `-ni-` | 里 | 里 | `lí` | `liquid_merger_d_l_r` | `Li2` |
| `SAN_JERONIMO` | San Jerónimo | **山奚倫里冒** | 5 | `-mo` | 冒 | 冒 | `mō͘/bō` | `direct_match` | `mau7/Moo7` |
| `SAN_JERONIMO` | San Jerónimo | **山西論里胃** | 1 | `San` | 山 | 山 | `san` | `coda_nasal_retention` | `sam1/San1/sian1/suann1` |
| `SAN_JERONIMO` | San Jerónimo | **山西論里胃** | 2 | `Je-` | 西 | 西 | `se` | `sibilant_shift_palatal_s` | `sai1/Se1/si1` |
| `SAN_JERONIMO` | San Jerónimo | **山西論里胃** | 3 | `-ró-` | 論 | 論 | `lūn` | `liquid_merger_d_l_r` | `Lun5/Lun7` |
| `SAN_JERONIMO` | San Jerónimo | **山西論里胃** | 4 | `-ni-` | 里 | 里 | `lí` | `liquid_merger_d_l_r` | `Li2` |
| `SAN_JERONIMO` | San Jerónimo | **山西論里胃** | 5 | `-mo` | 胃 | 冒 | `mō͘` | `direct_match` | `glyph 胃: Ui7 || underlying 冒: mau7/Moo7` |
| `JACOB` | Jacob | **沙果** | 1 | `Ja-` | 沙 | 沙 | `sa` | `sibilant_shift_palatal_s` | `Sa1/sua1` |
| `JACOB` | Jacob | **沙果** | 2 | `-cob` | 果 | 果 | `kó` | `direct_match` | `Ko2/khoo2/Lo7/O2` |
| `JACOB` | Jacob | **夏各** | 1 | `Ja-` | 夏 | 夏 | `hā` | `sibilant_shift_velar_h` | `Ha7/he5/he7` |
| `JACOB` | Jacob | **夏各** | 2 | `-cob` | 各 | 各 | `kok` | `coda_liquid_stop_to_checked_ptk` | `Kok4` |
| `DAVID` | David | **勝蜜** | 1 | `Da-` | 勝 | 臘 | `la̍h` | `graphic_shorthand_lah_for_la_ra_da` | `glyph 勝: Sing1/Sing3 || underlying 臘: lah8/Lap8/Liap8` |
| `DAVID` | David | **勝蜜** | 2 | `-vid` | 蜜 | 蜜 | `bi̍t` | `coda_liquid_stop_to_checked_ptk` | `Bit8` |
| `PONCIO_PILATO` | Poncio Pilato / Pilato | **本事卑膀厨** | 1 | `Pon-` | 本 | 本 | `pún` | `coda_nasal_retention` | `Pun2` |
| `PONCIO_PILATO` | Poncio Pilato / Pilato | **本事卑膀厨** | 2 | `-cio` | 事 | 事 | `sū` | `direct_match` | `lai7/sai7/Su7/tai7` |
| `PONCIO_PILATO` | Poncio Pilato / Pilato | **本事卑膀厨** | 3 | `Pi-` | 卑 | 卑 | `pi` | `direct_match` | `Pi1/Pi7` |
| `PONCIO_PILATO` | Poncio Pilato / Pilato | **本事卑膀厨** | 4 | `-la-` | 膀 | 臘 | `la̍h` | `graphic_shorthand_lah_for_la_ra_da` | `glyph 膀: Pong5 || underlying 臘: lah8/Lap8/Liap8` |
| `PONCIO_PILATO` | Poncio Pilato / Pilato | **本事卑膀厨** | 5 | `-to` | 厨 | 廚 | `tû` | `direct_match` | `glyph 厨: Tu5 || underlying 廚: too5/Tu5` |
| `BARRABAS` | Barrabás | **猫膀識氏** | 1 | `Ba-` | 猫 | 貓 | `bâ` | `bilabial_voiced_b` | `glyph 猫: ba5/Biau5/niau1 || underlying 貓: ba5/Biau5/niau1` |
| `BARRABAS` | Barrabás | **猫膀識氏** | 2 | `-rra-` | 膀 | 臘 | `la̍h` | `graphic_shorthand_lah_for_la_ra_da` | `glyph 膀: Pong5 || underlying 臘: lah8/Lap8/Liap8` |
| `BARRABAS` | Barrabás | **猫膀識氏** | 3 | `-bá-` | 識 | 識 | `bat` | `bilabial_voiced_b` | `bat4/Tsi3/Sik4` |
| `BARRABAS` | Barrabás | **猫膀識氏** | 4 | `-s` | 氏 | 氏 | `sī` | `coda_s_to_si_epenthesis` | `Si7` |
| `ESPANA` | España | **預実班啞** | 1 | `E-` | 預 | 預 | `ū` | `vowel_glide_adaptation` | `U7` |
| `ESPANA` | España | **預実班啞** | 2 | `-s-` | 実 | 實 | `si̍t` | `coda_sC_to_checked_t` | `glyph 実: Sit8/tsat8 [var. of 實] || underlying 實: Sit8/tsat8` |
| `ESPANA` | España | **預実班啞** | 3 | `-pa-` | 班 | 班 | `pan` | `coda_nasal_retention` | `pai1/Pan1` |
| `ESPANA` | España | **預実班啞** | 4 | `-ña` | 啞 | 啞 | `a` | `vowel_glide_adaptation` | `A1/A3/Ik4/Ok4` |
| `CASTILLA` | Castilla | **干施蠟** | 1 | `Ca(s)-` | 干 | 干 | `kan` | `direct_match` | `Kan1/kan3` |
| `CASTILLA` | Castilla | **干施蠟** | 2 | `-s(ti)-` | 施 | 施 | `si` | `direct_match` | `I5/Inn7/Si1/Si3` |
| `CASTILLA` | Castilla | **干施蠟** | 3 | `-lla` | 蠟 | 蠟 | `la̍h` | `liquid_merger_d_l_r` | `lah8/Liap8` |
| `CASTILLA` | Castilla | **干施耶** | 1 | `Ca(s)-` | 干 | 干 | `kan` | `direct_match` | `Kan1/kan3` |
| `CASTILLA` | Castilla | **干施耶** | 2 | `-s(ti)-` | 施 | 施 | `si` | `direct_match` | `I5/Inn7/Si1/Si3` |
| `CASTILLA` | Castilla | **干施耶** | 3 | `-lla` | 耶 | 耶 | `iâ` | `vowel_glide_adaptation` | `Ia5` |
| `MANILA` | Manila | **民希蠟** | 1 | `Ma-` | 民 | 民 | `bîn` | `denasalization_m_to_b` | `Bin5` |
| `MANILA` | Manila | **民希蠟** | 2 | `-ni-` | 希 | 希 | `hi` | `vowel_glide_adaptation` | `Hi1` |
| `MANILA` | Manila | **民希蠟** | 3 | `-la` | 蠟 | 蠟 | `la̍h` | `direct_match` | `lah8/Liap8` |
| `MALACA` | Malaca | **蔴力甲** | 1 | `Ma-` | 蔴 | 蔴 | `mâ` | `direct_match` | `Ba5/Ma5/Moo5` |
| `MALACA` | Malaca | **蔴力甲** | 2 | `-la-` | 力 | 力 | `la̍t/li̍k` | `direct_match` | `lat8/Lik8` |
| `MALACA` | Malaca | **蔴力甲** | 3 | `-ca` | 甲 | 甲 | `kah/kap` | `direct_match` | `kah4/Kap4` |
| `MALACA` | Malaca | **馬勝甲** | 1 | `Ma-` | 馬 | 馬 | `má` | `direct_match` | `be2/Ma2` |
| `MALACA` | Malaca | **馬勝甲** | 2 | `-la-` | 勝 | 臘 | `la̍h` | `graphic_shorthand_lah_for_la_ra_da` | `glyph 勝: Sing1/Sing3 || underlying 臘: lah8/Lap8/Liap8` |
| `MALACA` | Malaca | **馬勝甲** | 3 | `-ca` | 甲 | 甲 | `kah/kap` | `direct_match` | `kah4/Kap4` |
| `MEXICO` | México | **微色果** | 1 | `Mé-` | 微 | 微 | `bî` | `denasalization_m_to_b` | `bi1/Bi5/bui1` |
| `MEXICO` | México | **微色果** | 2 | `-xi-` | 色 | 色 | `sik` | `sibilant_shift_palatal_s` | `Sik4` |
| `MEXICO` | México | **微色果** | 3 | `-co` | 果 | 果 | `kó` | `direct_match` | `Ko2/khoo2/Lo7/O2` |
| `ARARAT` | Ararat | **唖膀力** | 1 | `A-` | 唖 | 啞 | `a` | `direct_match` | `glyph 唖: A1/A3/Ik4/Ok4 [var. of 啞] || underlying 啞: A1/A3/Ik4/Ok4` |
| `ARARAT` | Ararat | **唖膀力** | 2 | `-ra-` | 膀 | 臘 | `la̍h` | `graphic_shorthand_lah_for_la_ra_da` | `glyph 膀: Pong5 || underlying 臘: lah8/Lap8/Liap8` |
| `ARARAT` | Ararat | **唖膀力** | 3 | `-rat` | 力 | 力 | `la̍t/li̍k` | `coda_liquid_stop_to_checked_ptk` | `lat8/Lik8` |
| `CELIDONIA` | Celidonia | **西理羅仔** | 1 | `Ce-` | 西 | 西 | `se` | `direct_match` | `sai1/Se1/si1` |
| `CELIDONIA` | Celidonia | **西理羅仔** | 2 | `-li-` | 理 | 理 | `lí` | `direct_match` | `Li2` |
| `CELIDONIA` | Celidonia | **西理羅仔** | 3 | `-do-` | 羅 | 羅 | `lô` | `liquid_merger_d_l_r` | `Lo5` |
| `CELIDONIA` | Celidonia | **西理羅仔** | 4 | `-nia` | 仔 | 仔 | `á` | `vowel_glide_adaptation` | `a2/ann2/la2/Tsu2` |
| `FENIX` | Fénix | **灰啤氏** | 1 | `Fé-` | 灰 | 灰 | `hue/he` | `f_to_h_substitution` | `he1/hua1/Hue1/hu1` |
| `FENIX` | Fénix | **灰啤氏** | 2 | `-ni-` | 啤 | 卑 | `pi/nî` | `direct_match` | `glyph 啤: Pi1/Pi7 [var. of 卑] || underlying 卑: Pi1/Pi7` |
| `FENIX` | Fénix | **灰啤氏** | 3 | `-x` | 氏 | 氏 | `sī` | `coda_s_to_si_epenthesis` | `Si7` |

## 七、附錄：1593《實錄》與 1607《格物》西洋自然哲學／天文／度量衡意譯對照表（與純音譯矩陣嚴格隔離）

| 編號 | 西／拉科學與曆法概念 | 中文意譯與說明 | 總次 | 1593實錄 | 1606便覽 | 1607格物 | 首見頁次 |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| `PTOLEMAIC_11_SPHERES` | Once cielos / Diez cielos / Nueve cielos | 十一重天／十重天／九重天（托勒密天球體系） | **44** | 2 | 0 | 42 | 1593_Shilu p.58 |
| `FOUR_ELEMENTS` | Cuatro elementos (fuego, aire, agua, tierra) | 四大（火、氣、水、地，亞里士多德四元素） | **4** | 0 | 3 | 1 | 1606_Bianlan p.40 |
| `ECLIPSES` | Eclipse de sol / Eclipse de luna | 日蝕／月蝕 | **13** | 2 | 0 | 11 | 1593_Shilu p.77 |
| `TIDES` | Flujo y reflujo del mar | 潮汐 | **4** | 2 | 0 | 2 | 1593_Shilu p.47 |
| `POLES_DEGREES` | Polo Norte / Polo Sur / 360 grados | 北極／南極／三百六十度數 | **22** | 15 | 1 | 6 | 1593_Shilu p.76 |
| `LEGUA_PU` | Legua (Spanish league = 10-li 舖) | 舖（西班牙里格計程單位，1593《實錄》與1607《格物》通用） | **7** | 3 | 0 | 4 | 1593_Shilu p.89 |
| `HORA_DIANZHONG` | Hora (clock hour) | 點鐘（西洋鐘點計時） | **8** | 0 | 5 | 3 | 1606_Bianlan p.27 |
| `DOMINGO_LIBAI` | Domingo / Día de fiesta | 禮拜日／好日（主日與瞻禮日） | **7** | 0 | 4 | 3 | 1606_Bianlan p.40 |
| `ANATOMY_BRAIN_EAR` | Cerebro / Tímpano / Venas y nervios | 頭髓／腦／耳鼓／血筋／脈絡（1607《格物》五官解剖學） | **39** | 1 | 0 | 38 | 1593_Shilu p.74 |
| `SCHOLASTIC_SOUL` | Ánima / Memoria / Entendimiento | 神魂／記性（亞里士多德—阿奎那靈魂論與記憶機能） | **421** | 3 | 225 | 193 | 1593_Shilu p.121 |
