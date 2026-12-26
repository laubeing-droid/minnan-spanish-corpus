# DB_03：1593–1730 传教士官话 × 闽南语双轨平行对比专题数据库（附 1838 历时对照）

> **专题编号**：`DB_03_MANDARIN_VS_HOKKIEN_1593_1730`  
> **数据架构**：全量只读封存转写底座 + `R_COLUMN_CUTOFF_EVIDENCE.json` 官话栏断层界定 + Wave 8 视觉覆写层（`docs/qa_cross_audit/wave8_overlay_patches.jsonl`）；严格遵守 L12 版权防火墙（**零引用 `UST.md`**，全量基于已封存原始文献转写实测）。  
> **编码规范**：UTF-8（无 BOM），严格 LF 换行（`cr=0`），所有计数与引文 100% 源自磁盘实测。

---

## 一、双轨平行语料库总览与来源口径

16 世纪末至 18 世纪初，西班牙道明会（O.P.）在马尼拉帕里安（Parián）与福建（福州、福安、漳州）形成了世界罕见的**官话（南京/江淮官话，兼及福建腔官话）与闽南语（17 世纪早期漳州话）双轨并行传教语言学传统**，并经 1730 年巴耶尔（T. S. Bayer）《中华博物志》（*Museum Sinicum*）传入欧洲汉学界，复可与 1838 年戴尔（Samuel Dyer）马六甲《福建漳州方言词汇与声调论》形成跨两百年的历时纵深对照。

### 1.1 数据库核心规模（磁盘实测）

| 统计维度 | 精确数量 | 口径与说明 |
| --- | ---: | --- |
| **JSONL 总记录数** | **3,465** | 汉字双轨平行记录 `3,436` + Díaz 内嵌闽南/福建/马尼拉注记 `13` + Varo×UB 语法对比 `16` |
| **汉字双轨平行总字目** | **3,436** | 官话轨单字头 ∩ 闽南语轨（含单字头直配与 1:1 复词拆配） |
| 其中：**纯单字头双轨直配（`single_hanzi`）** | **2,872** | 官话轨与闽南语轨**皆为独立单字词条**，用于下节全部定量音系对比，零拆词噪声 |
| 其中：**复词 1:1 音节对齐扩展（`compound_aligned`）** | **564** | 官话单字头 ∩ 闽南语 2–4 字复词严格等长音节对齐字 |
| **Díaz × DHS M 栏纯单字黄金对账集** | **2,598** | Díaz（莱顿或柏林）∩ DHS 闽南语 M 栏纯单字词条 |
| **三轨共现核心集（Díaz ∩ DHS R ∩ DHS M）** | **1,405** | 同步呈现标准南京官话（Díaz）、马尼拉抄手官话（DHS R）与漳州闽南语（DHS M） |
| **Wave 8 视觉覆写补丁实时集成** | **43** | 莱顿 `18` + 柏林 `6` + DHS `14` + 罗马安杰利卡 `5`（内存非破坏覆写） |

### 1.2 双轨文献覆盖明细

| 轨道 | 文献编号与书名 | 年代 | 语种 / 方言层 | 本库命中共享汉字数 | 特殊口径说明 |
| --- | --- | --- | --- | ---: | --- |
| **官话轨** | `B09_Diaz_1643_Leiden` 迪亚斯《汉西辞典》莱顿本 (`Acad. 229`) | 1643 | 南京官话—西/拉/法 | 3,258 | 全书 251 页；采用西式 `-ng` 拼法，无 `-m` 尾 |
| **官话轨** | `B09_Diaz_1643_SBB` 迪亚斯《汉西辞典》柏林本 (`Ms. sin. 13`) | 1643 | 南京官话—西/拉 | 3,234 | 全书 612 页；采用葡式 `-m` 代 `-ng`（据 Varo f.7 折算） |
| **官话轨** | `01_DHS` 第 421 叶前 R 栏（+4 页零星后 421 官话） | c. 1626–1642 | 福建腔/江淮官话 | 2,467 | 严格按 `R_COLUMN_CUTOFF_EVIDENCE.json` 截断于 p0455 pos 11，计入 p0459/0572/0591/0621 共 `13` 条零星官话；全书扫描 `1102` 页（排除 p1140 高棉语附录） |
| **官话轨** | `B08_Bayer_1730_v2` 巴耶尔《中华博物志》卷二 *Lexicon Sinicum* | 1730 | 官话—拉丁 | 1,006 | 将铜版汉字图版（p.5–92）与拉丁释义（p.93–215）按部首序与编号 `(Class, Num)` 精准关联 `1,989` 条（`1,333` 唯一汉字） |
| **官话轨** | `B10_Varo_1703` 万济国《官话语法》(*Arte de la lengua Mandarina*) | 1682/1703 | 南京官话—西 | 59 | 原刻仅 31 行汉字，本库经「规范音节+声调+西语释义」双重锚定并入核心例字，并全卷用于第四节双语法对比 |
| **闽南语轨** | `01_DHS` M 栏（《西班牙—华语辞典》闽南语正栏） | c. 1626–1642 | 17 世纪漳州话 | 3,380 | 全书 `1,102` 有效辞典页（`21,189` 条），纯单字 `2,892` 字 + 1:1 复词拆配 |
| **闽南语轨** | `20_Angelica_Ms60` 罗马本《华语—西班牙语辞典》 | 1604 | 17 世纪早期漳州话 | 817 | 全书 169 页 `1,077` 词条，纯单字 `571` 字 |
| **闽南语轨** | `02_UB_Ms1027` 巴塞罗那本《漳州话语法》(*Arte de la Lengua Chio Chiu*) | c. 1620 | 17 世纪漳州话 | 391 | 全书 122 页 `1,284` 闽南语例证（`1,196` 条带汉字） |
| **闽南语轨** | `B08_Bayer_1730_v1` 卷一 *Grammatica Chin Cheu*（p.341–373） | 1730 | 漳州话（拉丁转述） | 32 | 原书全删汉字，按其所承 UB Ms. 1027/Hunter 175 谱系逐条锚定 `32` 个核心例字（含 5 调最小对立组与数词、代词） |
| **历时对照** | `B12_Dyer_1838` 戴尔《福建方言词汇与声调论》 | 1838 | 19 世纪漳州话—英 | 16 | 全书 81 页无汉字，含 `539` 唯一音节头、`2,420` 词条及完整七声调专论；本库同步提供双语精准锚定词及全音节历时音系基线 |

---

## 二、迪亚斯（Díaz 1643）双本内嵌闽南/福建/生理人/马尼拉注记全量清单

迪亚斯（Francisco Díaz, O.P.）生前长期辗转马尼拉与福建福安、福州一带，虽编纂以明末南京官话为主体的《汉西辞典》，但全书在**地名注释、地域词义标示、马尼拉生理人（Sangleyos）社会贸易语境及京宁语音差异**四方面留下了极为珍贵的一手内嵌注记。下表为对莱顿本（251 页）与柏林本（612 页）全量检索后的**13 组核心原话对照总表**：

| 编号 | 类别 | 汉字 | 莱顿本 (`Acad. 229`) 页位、拼音与原话 | 柏林本 (`SBB Ms. sin. 13`) 页位、拼音与原话 | 文献与语言学要点 |
| --- | --- | :---: | --- | --- | --- |
| `DN-01` | `explicit_sangley_hokkien` | **漳** | p.22 (f.19v-20r L2) `chāng`: "^ chēu vna ciudad en la proua de fǒ Kīen" | p.68 (64. 3) `Chām`: "Una çiudad que se llama Cham cheū, de donde son los Sangleyos de Manila." | 柏林本明言「Cham cheū（漳州）即马尼拉生理人（Sangleyos）祖籍之城」；莱顿本作「福建省一城」，为全书最直接的漳州—马尼拉生理人双证。 |
| `DN-02` | `fujian_lexical_usage` | **爲** | p.52 (f.49v-50r recto_col2) `goéy`: "Por amor ^ xîn mò por q. razon o Causa." | p.158 (154 3) `Goéi`: "Por amor, quare. preguntando. 1. xín mò = ayudar. para esta ultima signºn usan de el en la prou.ª de fŏ kiēn īn. 1. por causa respondiendo." | 柏林本特注「『帮助』一义在福建省（la prou.ª de fŏ kiēn）使用此字」，记录明末福建地域官话/闽语语义叠合；莱顿本仅于平声 goêy 旁注「助也」。 |
| `DN-03` | `fujian_toponym` | **閩** | p.143 (f. 139v-140r R1) `Mîn`: "Kiu ~ prou.a de fǒ Kién" | p.423 (419 c1r4) `Mîn`: "La Provinçia de Fŏ kién." | 莱顿本录「Kiu ~（九閩）prou.a de fǒ Kién」，柏林本作「La Provinçia de Fŏ kién」，直证福建省古称与 17 世纪西人拼写。 |
| `DN-04` | `fujian_toponym` | **州** | p.28 (f. 25v-26r L2) `Cheū`: "nombre de las ciudades de 2º grado vt fūcheū. Kān cheū xào cheū &c = nre de la metropoli de fō Kien fū ~ ul pièn où pē Kùo goūe +11 f 9 p 2. [note: d'une ville qui n'a q 200 demps]" | p.87 (83 1) `Chēu`: "Metropoli de fǒ kién fǒ cheu." | 双本均举福建省城「福州」（莱顿 `fūcheū` / `metropoli de fō Kien fū ~`；柏林 `Metropoli de fǒ kién fǒ cheu`）为州府首例。 |
| `DN-05` | `fujian_toponym` | **汀** | p.193 (189v-190r L1) `c/ Tīng`: "Lugar arenoso Cerca del agua. ^ chēu vna Ciudad de fǒ Kién." | p.553 (547 2) `Tīᶜm`: "Lugar arenoso, sercado de agua isleta, y una çiudad de Fŏ kien." | 双本均特标「汀州」为福建一城（莱顿 `^ chēu vna Ciudad de fǒ Kién`；柏林 `una çiudad de Fŏ kien`），同时展示 Leiden `-ng` vs SBB 葡式 `-m`（`Tīng` vs `Tīᶜm`）对应。 |
| `DN-06` | `fujian_toponym` | **澳** | p.50 (f. 47v-48r L1) `gáo`: "Tierra cuya tres partes cerca el Agua vt a Macào. ~ muên El puerto de macao. nân ~ pueblo en el partido de xēa nîng" | p.150 (146 3) `Gaó`: "Tierra cuyas tres partes çerca el agua ut amaçao. nân. 1. puebº. en el partido de xèu nîng." | 双本除记澳门（Macào）外，皆录闽东—福宁/寿宁县属「南澳」（`nân ~ pueblo en el partido de xēa nîng / xèu nîng`），映照迪亚斯在闽东福安—寿宁教区的实地行迹。 |
| `DN-07` | `manila_sangley_trade` | **橘** | p.105 (102v-103r R2) `Kĭ`: "naranjillas redondas de corteça delgada de las q̃ traen a Manilha. ^ çù id." | p.318 (314 1) `Kiĕ̇ [later hand: kiŭ]`: "Naranjillas redondetas de corteça, o cascara del gada, que llevan a manila muchas. [later hand: cortex, manile]" | 第一重词条（入声 Kĭ / Kiĕ̇）：双本皆详记「销往马尼拉的薄皮圆小柑橘」（`naranjillas redondas de corteça delgada de las q̃ traen a Manilha` / `que llevan a manila muchas`），直证漳泉—马尼拉生果贸易。 |
| `DN-08` | `manila_sangley_trade` | **橘** | p.112 (109v-110r L2) `Kiŭ`: "^ çù naranjillas pequeñas q̃ llevan a manilla" | p.337 (333 3) `Kiŭ̇`: "Naranjillas pequeñas que traen a manila." | 第二重词条（入声 Kiŭ / Kiŭ̇）：双本复记「运往马尼拉的小柑橘」（`naranjillas pequeñas q̃ llevan a manilla` / `que traen a manila`），印证该词条底稿与马尼拉华商网络高度绑定。 |
| `DN-09` | `manila_sangley_admin` | **票** | p.161 (157v-158r L1) `p'iáo`: "pây ~ mandamto. o despacho de Mandn. ut licencia pa. algo. chū ~ sacar las tales licencias. chỳ ~ Cedulas" | p.469 (463 c1r4) `Piáoᶜ`: "Mandamiento, çedula del Juez : ut lizenzia a quien manila . Kāŷᶜ . ^ . Mandamientos de los Juezes . Chǐ . ^ . Çedulas = Chūᶜ . ^ . Sacar las como las licençias en Manila ." | 柏林本明写「如同马尼拉本地之官府执照（`ut lizenzia a quien manila` / `Sacar las como las licençias en Manila`）」，反映马尼拉西班牙殖民当局向生理人核发居留票（licencias）的制度实景；莱顿本略去马尼拉地名。 |
| `DN-10` | `metalinguistic_dialect_note` | **土** | p.195 (191v-192r R2) `c/ Tù`: "Tierra. nŷ ^ barro. ^ īn tonillo de la T.a ^ fǒ costumbre de la T.a ^ tý xīn El Epu de la T.a y el idolo de ella. ^ mǔ calidades de la T.a ^ çìu Territorio de Señorio ut condado." | p.560 (554 3) `Tùᶜ`: "Tierra. Nî. ^. = Chàn. Lo que brota = ^. Ŷn. Habla o lengua de la tierra. ^. Jîn. Los naturales de ella. = ^. Tỳ xîn. Espiritu por ellos fingen para cada uno, y cada lugar. ^. Xîn. El patron de aquella çiudad o villa &ª" | 双本皆专收「土音」（`^ īn` / `^. Ŷn`）：莱顿本释「地方土腔/调子（`tonillo de la T.a`）」，柏林本释「地方方言/土语（`Habla o lengua de la tierra`）」，为官话辞典中的地域方言元语言证词。 |
| `DN-11` | `beijing_vs_nanjing_phonology` | **北** | p.166 (162v-163r R2) `poéy`: "diferenciarse ser diversos." | p.484 (478 3) `Poéi`: "1. Kīm. Assi se llama los de la corte assi mesmos; ya la mesmos, ya la mesma corte la llaman algunos ansi, lo ordinario es Pĕ kīm." | 柏林本在去声 `Poéi` 下特注：「京师人自称 `Poéi kīm`（北京），然常音读作入声 `Pĕ kīm`」——极罕见的 1643 年京音入声派入舒声（*-k 失落为复元音 `ei`）vs 南京官话标准入声 `Pĕ` 对比实录。 |
| `DN-12` | `fujian_toponym_context` | **泉** | p.14 (f.11v-12r L1) `çīuên`: "yuên origen. principio. tēu id. ^ xùy agua de fuente manancial. yuên ^ aguas claras fuentes, rios y lagos" | p.46 (42 1) `Çiuênᶜ`: "Y uên. 1. Origen principio = fuente manantial de agua 1. xùi." | 「泉」字在双本均仅释本义「源泉、泉水」而未单注「泉州」，与「漳州/福州/汀州」均明注福建城市形成鲜明对照，反映道明会马尼拉—福安两翼视角（马尼拉生理人多称漳州人，而福建主教区驻福州/福安）。 |
| `DN-13` | `manila_maritime_vocab` | **艦** | p.61 (f.58v-59r verso_col2) `hièn`: "^ chuên Champanes al modo de arca de noe Cubiertas con tablaçon donde de ord.io se viue." | p.183 (179 3) `Hién`: "1. Chuên. Champanes a modo de el arca donde viven como en casa." | 双本释「艦船」均借用闽南语—马尼拉西语借词 `Champanes`（舢板/三板，指带木板舱室可常住之大船），代表迪亚斯辞典中数十处马尼拉西—闽贸易借词层（如 `champán`, `tequín` 竹篙, `tael` 两, `condorín` 分, `ganta`, `buyo`, `bonga`）。 |

### 2.1 迪亚斯辞典西语释义中的马尼拉—闽南贸易借词层（实测频次）

除显性地理与方言注记外，迪亚斯双本西语释文还高频嵌入 17 世纪马尼拉西班牙语与闽南/东南亚贸易接触借词，直观证明其编纂与传抄深受马尼拉—漳泉跨海网络浸润：

| 马尼拉/闽南贸易借词 | 莱顿本出现次数 | 柏林本出现次数 | 语义与接触背景 |
| --- | ---: | ---: | --- |
| `champán (舢板/船)` | 7 | 11 | 源自闽南语「三板」，马尼拉对华船通用西语借词 |
| `petate (草席)` | 7 | 3 | 纳瓦特尔语经墨西哥大帆船传入马尼拉西语 |
| `buyo (槟榔叶/荖叶)` | 5 | 3 | 菲律宾他加禄语借词，马尼拉日常嚼食习俗 |
| `tequín (竹篙)` | 3 | 4 | 源自闽南语「竹篙/撑船篙」（见 撐、槁 词条） |
| `bonga (槟榔果)` | 2 | 2 | 菲律宾他加禄语借词（bunga），常与 buyo 并举 |
| `ganta (干答/斗量)` | 2 | 2 | 菲律宾殖民地标准谷物容量单位（Varo f.17 亦以 `tèu` 斗释 `ganta`） |
| `tael (银两)` | 4 | 0 | 经马来语/葡西语流通之中国银两计量单位 |
| `camote (番薯)` | 1 | 1 | 纳瓦特尔语经大帆船传入菲律宾与闽南 |
| `condorín (银分)` | 1 | 0 | 经马来语流通之中国衡制「分」单位 |
| `martavana (马打万大瓮)` | 0 | 1 | 南洋航路常见大型中国陶瓮（埕词条释 `martavana`） |

---

## 三、汉字锚定双轨定量音系对比（1593–1730 官话 vs 闽南语）

以下全部定量统计均严格基于 **`single_hanzi` 纯单字头黄金对账集**（Díaz 1643 ∩ DHS 闽南语 M 栏，**N = 2,598** 唯一汉字；其中双本兼全者 **N = 2,387**，三轨兼含 DHS 421 叶前官话 R 栏者 **N = 1,405**），杜绝复词拆配误差。

### 3.1 声母系统核心对应：南京官话 vs 17 世纪漳州话

| 官话声母类别（Díaz 1643） | 黄金样本数 | 17 世纪漳州话（DHS M 栏）主要对应分布 | 历史音韵学释义与磁盘实测例字 |
| --- | ---: | --- | --- |
| **官话 f-（非敷奉）** | 83 | `h-` 56 (67.5%), `p-` 19 (22.9%), `b-` 3 (3.6%), `f-` 2 (2.4%), `ch-` 1 (1.2%) | 完整展现闽南语**文白两层**：白读保留上古/中古「古无轻唇音」双唇塞音 `p-`；文读则因闽南语无唇齿音 `/f/` 而规则读作喉擦音 `h-`。 例：乏（官 `fǎ` / 闽 `hŭat`）、付（官 `Fú` / 闽 `hū`）、伏（官 `fó` / 闽 `hōg`）、吠（官 `fý` / 闽 `pùi`）、坂（官 `fàn` / 闽 `pan.`）、坊（官 `fāng` / 闽 `pang`） |
| **官话 v-（微母/合口零声母）** | 49 | `b-` 25 (51.0%), `Ø-` 9 (18.4%), `v-` 4 (8.2%), `h-` 2 (4.1%), `g-` 2 (4.1%) | 南京官话 `v-`（微母 + 合口零声母）在漳州话中过半对应**浊双唇塞音 `b-`**（直接承袭中古微母 `*mj-` 塞化层），疑母合口则留舌根浊塞 `g-`（如 `外 Guă`）。 例：亡（官 `Vuâng` / 闽 `bōng`）、務（官 `Vú` / 闽 `bú .`）、勿（官 `Vuě` / 闽 `Bien:`）、剜（官 `vōn` / 闽 `uán`）、婉（官 `vòn` / 闽 `uān.`）、歪（官 `vāy` / 闽 `uǎy`） |
| **官话 ch-（知徹澄/照穿床）** | 259 | `ch-` 136 (52.5%), `t-` 62 (23.9%), `f-` 14 (5.4%), `s-` 12 (4.6%), `h-` 7 (2.7%) | 官话翘舌塞擦音 `ch-`（知徹澄与照穿床合流）在漳州话中近四分之一保留**「古无舌上音」舌尖塞音 `t-`**（知组），其余对应平舌塞擦 `ch-`（无卷舌）。 例：串（官 `Chuén` / 闽 `chūy.`）、主（官 `Chù` / 闽 `chiuchiauy`）、之（官 `Chī` / 闽 `chý`）、丈（官 `cháng` / 闽 `Tiang`）、丑（官 `chèu` / 闽 `Tiu`）、中（官 `Chūng` / 闽 `Tiǒng.`） |
| **官话 x-（审禅书船 sh-）** | 120 | `s-` 73 (60.8%), `ch-` 24 (20.0%), `f-` 4 (3.3%), `c-` 3 (2.5%), `g-` 3 (2.5%) | 官话翘舌擦音 `x-`（`sh-`）在漳州话中逾半转为**平舌擦音 `s-`**（另约四分之一对应 `ch-` 如 `十 chap`、`上 chio`），印证闽南语无翘舌音列。 例：世（官 `xý` / 闽 `sey`）、丞（官 `xîng` / 闽 `sīn`）、乘（官 `xíng` / 闽 `Seng .be`）、上（官 `xáng` / 闽 `chió`）、刷（官 `xuě` / 闽 `chěng.`）、十（官 `xě` / 闽 `chap: ᴉ. sīp`） |
| **官话 j-（日母 r-）** | 35 | `x-` 26 (74.3%), `l-` 4 (11.4%), `ch-` 1 (2.9%), `n-` 1 (2.9%), `b-` 1 (2.9%) | 官话日母 `j-`（`r-`）在 DHS 闽南语栏中逾七成记作 **`x-`**（注意：17 世纪马尼拉西语用 `x` 记漳州浊腭/龈腭擦塞音 `[ʑ/dz/j]`，即现代台罗 `j-`，与官话 `x-=[ʂ]` 异值！），白读层对应边音 **`l-`**（`人 lang`、`乳 leng`）。 例：仁（官 `Jîn` / 闽 `xin chu.`）、任（官 `Jín` / 闽 `xĭm.`）、儒（官 `Jû` / 闽 `xū`）、乳（官 `Jù` / 闽 `leng : nń : xú gemoiy.`）、人（官 `Jîn` / 闽 `lang: xin moony [疑:moony/muny].`）、汝（官 `Jù` / 闽 `Lù`） |

### 3.2 实证发现：DHS 421 叶前官话 R 栏的「福建腔官话」特征（定量验证 Varo 1703 f.8）

万济国（Varo 1703, Cap. I Adv. 5, p.40 f.8）曾亲笔批评福建人的官话发音：

> *"porqᵉ ay algunas [provincias], como la de Fǒ kién, qᵉ pronunçian y hablan con muchas imperfecciones **la h. con la f. la confunden**"*（有些省份如福建，说官话极不纯正，将 `h` 与 `f` 相混。）

本库在 **三轨共现核心集（N = 1,405）** 中将 Díaz 1643 标准南京官话与早其约十余年的 DHS 第 421 叶前官话 R 栏直接对账，首次定量捕获这一「福建腔官话」底层特征：

1. **单向 `f- → h-` 混并实测**：在 Díaz 官话读 `f-` 且 DHS R 栏有单字读音的 **39** 字中，DHS R 栏保留 `f-` 者 16 字，**直接改写为福建腔 `h-` 者达 14 字（占比 35.9%）**；反观 Díaz 读 `h-` 的 109 字，DHS R 栏误读为 `f-` 者仅 **0** 字（0.0%），呈典型「闽南母语缺 `/f/` 音位引发的单向 `f → h` 替代」模式：
   - **付**：Díaz 南京官话 `Fú` → DHS R 栏（p.441 f.407 pos.4）**`hū`**（对照同页 DHS 闽南语 M 栏 `hū`）
   - **伐**：Díaz 南京官话 `fǎ` → DHS R 栏（p.293 f.264 pos.18）**`hua`**（对照同页 DHS 闽南语 M 栏 `huay`）
   - **俯**：Díaz 南京官话 `Fù` → DHS R 栏（p.161 f. pos.3）**`hû`**（对照同页 DHS 闽南语 M 栏 `hû`）
   - **奮**：Díaz 南京官话 `Fuén` → DHS R 栏（p.90 f.61 pos.11）**`hūn`**（对照同页 DHS 闽南语 M 栏 `hûn`）
   - **妃**：Díaz 南京官话 `fȳ` → DHS R 栏（p.286 f.257 pos.8）**`hùi`**（对照同页 DHS 闽南语 M 栏 `pîn húi.`）
   - **孚**：Díaz 南京官话 `Fū` → DHS R 栏（p.316 f.287 pos.17）**`hù`**（对照同页 DHS 闽南语 M 栏 `hú`）
   - **符**：Díaz 南京官话 `fû` → DHS R 栏（p.181 f.152 pos.14）**`hû`**（对照同页 DHS 闽南语 M 栏 `hū.`）
   - **腹**：Díaz 南京官话 `fǒ` → DHS R 栏（p.169 f.140 pos.7）**`hō`**（对照同页 DHS 闽南语 M 栏 `Pǎg.`）
   - **負**：Díaz 南京官话 `fú` → DHS R 栏（p.61 f.32 pos.19）**`hū`**（对照同页 DHS 闽南语 M 栏 `hũ`）
   - **赴**：Díaz 南京官话 `fú` → DHS R 栏（p.143 f.114 pos.19）**`hun.`**（对照同页 DHS 闽南语 M 栏 `hù.`）
   - **輔**：Díaz 南京官话 `Fù` → DHS R 栏（p.45 f.16 pos.16）**`hū`**（对照同页 DHS 闽南语 M 栏 `huǔ.`）
   - **附**：Díaz 南京官话 `fú` → DHS R 栏（p.122 f. pos.16）**`hū.`**（对照同页 DHS 闽南语 M 栏 `hū.`）
   - **風**：Díaz 南京官话 `fūng` → DHS R 栏（p.153 f.124 pos.18）**`Hòng`**（对照同页 DHS 闽南语 M 栏 `Hoyg`）
   - **鳳**：Díaz 南京官话 `fúng` → DHS R 栏（p.147 f. pos.5）**`hōng`**（对照同页 DHS 闽南语 M 栏 `hŏng`）
2. **DHS R 栏的闽南语韵尾渗漏**：在 1,405 个三轨共现单字中，DHS 官话 R 栏尚残存 `-m`（24）、`-k/-c/-g`（19）、`-t/-r`（16）、`-p/-b`（4）与鼻化元音 `-Vⁿ`（37），如：一（Díaz `yě` / DHS-R `it` / DHS-M `it.`）、乞（Díaz `c/ Kĭ` / DHS-R `guīsⁿ` / DHS-M `quît`）、亦（Díaz `yě` / DHS-R `xīg` / DHS-M `iǎ`）、佳（Díaz `Kīa` / DHS-R `guiâⁿ` / DHS-M `quie`）、侮（Díaz `Vù` / DHS-R `bùñ` / DHS-M `+ huāñ [残] gỹ: quẽñ:`）、催（Díaz `çūy` / DHS-R `cūñ` / DHS-M `coî`）、入（Díaz `Jě` / DHS-R `xīp` / DHS-M `xip, xip laj bahal.`）、削（Díaz `Siǒ` / DHS-R `siōg` / DHS-M `siág`）。这定量证明马尼拉 DHS 抄手的官话（R 栏）明显带有浓厚的福建/漳州底层口音，而晚其稍许的 Díaz (1643) 与 Varo (1703) 则系统完成了向纯正南京官话的规范化。

### 3.3 韵尾系统对照：先破「葡式 `-m` 陷阱」，再看 `-m/-p/-t/-k` 存废大格局

#### （一）正字法辨伪：Díaz 柏林本 `-m` ≠ 闭口韵 `-m`（Varo f.7 铁证）

在同时具备莱顿本、柏林本与 DHS M 栏拼音的 **2,387** 个纯单字中，三书字面韵尾分布呈惊人反差：

| 文献见证 | 字面 `-V`（开/喉塞） | 字面 `-n` | 字面 `-ng` | 字面 `-m` | 字面 `-p/-t/-k` 塞尾 | 音系真相说明 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| **Díaz 1643 莱顿本** | 1,414 | 531 | **432** | **0** | 6 | 西班牙式正字法：官话仅有 `-n / -ng`，**零闭口 `-m`** |
| **Díaz 1643 柏林本** | 1,419 | 521 | **1** | **439** | 0 | 沿用耶稣会葡式记法，全数以 `-m` 写官话 `-ng`（零 `-ng`） |
| **DHS M 栏（漳州话）** | 1,309 | 357 | **298** | **115** | **247** | **真正三分鼻尾 `-m / -n / -ng` + 完整三分塞尾 `-p / -t / -k`** |

万济国（Varo 1703, p.39 f.7）一语道破天机：*"En los vocabularios de los Padres de la Compª. se hallaran muchos vocablos qᵉ acaban en m; mas nosotros devemos escrivirlos, y hablarlos, como si acabasen en ng y la razon es, porqᵉ los PP.ˢ Portugueses pronunçian la m final abiertos los labios como ng"*。因此，本库在清洗官话韵尾时对柏林本与巴耶尔卷二一律按 Varo 规则将葡式 `-m` 折合为 `-ng`，从而确保跨语种定量比较绝对纯净。

#### （二）中古 `-m` 与入声 `-p/-t/-k` 塞尾：漳州话完整保留 vs 明末官话合并失落

| 17 世纪漳州话韵尾（DHS M 栏） | 黄金样本数 | 对应 1643 南京官话（Díaz）韵尾与调类分布 | 磁盘实测代表例字 |
| --- | ---: | --- | --- |
| **闽南语 -m（中古闭口韵）** | 130 | `-n` 110 (84.6%), `-V` 15 (11.5%), `-ng` 5 (3.8%) | 三（闽 `sám` / 官 `sán`）、任（闽 `xĭm.` / 官 `Jín`）、侵（闽 `chim.` / 官 `çīn`）、儉（闽 `quiăm.` / 官 `Kièn`）、兼（闽 `quiám` / 官 `Kiēn`）、刃（闽 `xǐm` / 官 `Jín`） |
| **闽南语 -p/-b（中古合口/闭口入声）** | 48 | `-V` 44 (91.7%), `-n` 2 (4.2%), `-ng` 2 (4.2%)；其中 Díaz 标第 5 调入声 `∪/˘` 者 **43/48 (89.6%)** | 俠（闽 `hiap.` / 官 `hiě`）、凹（闽 `lap` / 官 `vá`）、劫（闽 `guiap.` / 官 `Kiě`）、及（闽 `qŭip.` / 官 `Kĭ`）、合（闽 `hâp` / 官 `hǒ`）、吸（闽 `quip` / 官 `hǐ`） |
| **闽南语 -t/-r（中古舌尖入声）** | 82 | `-V` 81 (98.8%), `-ng` 1 (1.2%)；其中 Díaz 标第 5 调入声 `∪/˘` 者 **74/82 (90.2%)** | 一（闽 `it.` / 官 `yě`）、七（闽 `chit` / 官 `çĭĕ`）、乏（闽 `hŭat` / 官 `fǎ`）、乞（闽 `quît` / 官 `c/ Kĭ`）、傑（闽 `quiet [圈注]` / 官 `Kiě`）、冒（闽 `har :.` / 官 `maó`） |
| **闽南语 -k/-c/-g（中古舌根入声）** | 140 | `-V` 119 (85.0%), `-ng` 14 (10.0%), `-n` 6 (4.3%)；其中 Díaz 标第 5 调入声 `∪/˘` 者 **107/140 (76.4%)** | 伏（闽 `hōg` / 官 `fó`）、伯（闽 `peg.` / 官 `pě`）、促（闽 `chioc:` / 官 `çǒ`）、克（闽 `queg.` / 官 `K‘ě`）、刻（闽 `guêg.` / 官 `K‘ě`）、削（闽 `siág` / 官 `Siǒ`） |
| **闽南语 -n（中古舌尖鼻韵）** | 376 | `-n` 305 (81.1%), `-V` 42 (11.2%), `-ng` 28 (7.4%) | 丞（闽 `sīn` / 官 `xîng`）、丸（闽 `van.` / 官 `vôn`）、乾（闽 `quien` / 官 `c^ Kiên`）、互（闽 `hǔn..` / 官 `hú`）、仁（闽 `xin chu.` / 官 `Jîn`）、仙（闽 `sién` / 官 `siēn`） |
| **闽南语 -ng（中古舌根鼻韵）** | 327 | `-ng` 301 (92.0%), `-n` 13 (4.0%), `-V` 10 (3.1%) | 丈（闽 `Tiang` / 官 `cháng`）、中（闽 `Tiǒng.` / 官 `Chūng`）、乘（闽 `Seng .be` / 官 `xíng`）、井（闽 `chèng.` / 官 `çìng`）、亡（闽 `bōng` / 官 `Vuâng`）、亨（闽 `heng` / 官 `hēng`） |
| **闽南语 -Vⁿ（鼻化元音韵）** | 9 | `-n` 5 (55.6%), `-V` 4 (44.4%) | 到（闽 `cañ` / 官 `Táo`）、愿（闽 `guañ.` / 官 `yuén`）、晚（闽 `buāñ,` / 官 `Vuàn`）、犯（闽 `huāñ.` / 官 `Fán`）、膽（闽 `tāñ.` / 官 `Tàn`）、袴（闽 `coñ.` / 官 `c/ Kú`） |

**1838 年戴尔（Dyer）漳州话历时对照基线**：在 Dyer (1838) 全书 **539** 个唯一音节头（2,420 条词汇）中，音节韵尾依然完整维持 `-V`（205）、`-ng`（97）、`-n`（57）、`-m`（29）、`-k`（30）、`-t`（34）、`-p`（12）与喉塞 `-h`（60），证明从 1604（Angelica）→ 1620s（UB/DHS）→ 1838（Dyer）逾两百年间，漳州闽南语 `-m/-n/-ng` 与 `-p/-t/-k/-h` 韵尾格局保持了惊人的结构稳定性；而在同一时期，南京官话（Díaz 1643 / Varo 1703）虽早已完成 `-m → -n` 合并并失落 `-p/-t/-k` 口腔塞尾，却仍保留了**独立喉塞入声第 5 调（`jě xīng`）**（仅在柏林本 `北 Poéi kīm vs Pĕ kīm` 注记中显露北京官话入派舒声的新变）。

### 3.4 声调系统全景对照：南京官话五声 vs 闽南语七声（同形异调反转矩阵）

道明会在官话与闽南语两套文献中均采用源自西班牙拉丁符号的五枚基础调符，但**同形异调（完全反转）**，若混读将导致系统性错判：

| 符号形态 | Díaz 1643 / Varo 1703 官话调类（五声） | UB Ms. 1027 / DHS M 栏闽南语调类（七声） | DHS 421 叶前官话 R 栏实测（四符） | Dyer 1838 漳州七声编号与说明 |
| :---: | --- | --- | --- | --- |
| `¯`（平横 `T05`） | **第 1 调 阴平**（`xáng pīng / pîng çhūng`） | **第 5 调 阳平**（如 `人 lâng`、`船 chūn`） | 去声/入声（核图占 42.8%） | Tone 7 (`ā`) 阳去 / Tone 5 (`â`) 阳平 |
| `^`（尖顶 `T03`） | **第 2 调 阳平**（`hiá pîng / chǒ pîng`） | **第 3 调 阴去**（如 `意 ì`、`架 kê̈`；原稿阴入亦偶作分叉顶） | 阳平（核图占 18.5%） | Tone 5 (`â`) 阳平 |
| `\`（降斜 `T02`） | **第 3 调 上声**（`xáng xīng`） | **第 2 调 上声**（如 `主 tsú`、`准 chùn`） | 上声（核图占 18.2%） | Tone 3 (`à`) 阴去（Dyer 以 `á` 标上声 Tone 2） |
| `/`（升斜 `T01`） | **第 4 调 去声**（`kiú xīng`） | **第 1 调 阴平**（如 `天 thīⁿ`、`尊 chún`） | **DHS R 栏完全不用 `T01`（0%）** | Tone 2 (`á`) 上声（Dyer 阴平 Tone 1 无符） |
| `∪ / ∨`（凹角 `T04`） | **第 5 调 入声**（`jě xīng`，短促收声） | **第 7 调 阳去**（如 `定 tīng`、`俊 chǔn`） | 阴平（核图占 19.7%） | Tone 4 (`ăh`) 阴入（Dyer 称 Tone 1 之促化体） |
| `│ / ×`（竖/交叉 `T06/T07`） | 官话不分阴阳入（均归 `∪`） | **阴入（第 4 调，无标或分叉顶+塞尾）vs 阳入（第 8 调，UB 竖线 `│` / DHS 交叉 `×`）** | **DHS R 栏完全不用 `T06/T07`（0%）** | Tone 4（阴入，无标/breve）vs Tone 8（阳入，`a̍h` 或 `àt`，Dyer 称 Tone 5 之促化体；全书调频：`T1=469, T2=410, T3=344, T4=217, T5=408, T7=382, T8=176`，无 T6 因全浊上归阳去） |

#### 黄金对账集（N = 2,598）官话五声 × 闽南语七声实测交叉矩阵

| Díaz 官话调类 \ DHS 闽南语调类 | 阴平(1) | 阳平(5) | 上声(2) | 阴去(3) | 阳去(7) | 阴入(4) | 阳入(8) | 入声(合) | 无标 | 合计 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `1_yinping` | 197 | 118 | 17 | 68 | 35 | 5 | 1 | 0 | 86 | **527** |
| `2_yangping` | 18 | 349 | 10 | 57 | 19 | 1 | 1 | 1 | 35 | **491** |
| `3_shangsheng` | 42 | 59 | 126 | 70 | 47 | 8 | 0 | 2 | 55 | **409** |
| `4_qusheng` | 27 | 163 | 56 | 215 | 152 | 9 | 5 | 8 | 90 | **725** |
| `5_rusheng` | 42 | 51 | 25 | 46 | 29 | 83 | 98 | 20 | 39 | **433** |
| `unmarked` | 1 | 4 | 2 | 1 | 3 | 1 | 1 | 0 | 0 | **13** |

上表定量印证了汉语方言声调演变的四大规律：① 官话**阴平↔闽南阴平**、**阳平↔闽南阳平**高度对位；② 官话**去声**在闽南语中精准裂分为**阴去（3）**与**阳去（7）**两类；③ 官话**第 5 调入声（`5_rusheng`）**在闽南语中集中对应**阴入（4）与阳入（8）**塞尾字，完整复现中古入声舒促分流；④ 官话**上声**中部分古全浊上声字在闽南语中归入**阳去（7）**（与清上归 2 调形成分化）。

---

## 四、道明会双《语法》全景比较：万济国《官话语法》（Varo 1703）×《漳州话语法》（UB Ms. 1027, c. 1620）

两部同属西班牙道明会的汉语语法书虽相隔六十载、分治漳州方言与南京官话，却共享同一套 Nebrija 拉丁语法元语言、五符标调传统与送气上标 `ᶜ`，又因目标语结构与社会场域（马尼拉商社 vs 中国士绅官场）不同而分化出迥异的章节架构：

| 编号 | 比较维度 | `02_UB_Ms1027`《漳州话语法》(c. 1620) | `B10_Varo_1703`《官话语法》(1682/1703) | 传教语言学与汉语音法综合评析 |
| --- | --- | --- | --- | --- |
| `VU-01` | **成书时空与道明会谱系** | c. 1620–1621 马尼拉写本（末叶署名 fr. Melchior de Mançano，卷首 18 世纪题记 fr. Raymundo Feyjoó O.P.）；正文 9 章 + 4 大实用附表（p.25–89，计 65 页有效正文，1,284 条闽南语例证含 1,196 条汉字）。 | 1682 年 2 月 13 日完稿于福州（`Metropoli de fŏ kién`，p.133 f.99），1703 年广州木刻刊印（Pedro de la Piñuela O.F.M. 增补）；正文 16 章（p.33–133，印刷叶 1–99，2,400 条官话罗马字例证，正文仅 31 行零星汉字）。 | 两者同属西班牙道明会（O.P.）东亚传教语言学传统，相隔约 60 年：UB 本服务马尼拉帕里安（Parián）漳州生理人社群，保留大量汉字与手写实用表；Varo 本面向中国内地全境宣教，定型为欧洲首部铅/木刻官话体系语法。 |
| `VU-02` | **社会语言学定位：官话 vs 方言（鄉談）** | 序言（p.25）：明言「`La lengua comun del Reino de china es la lengua mandarina`（中国通语为官话）」，但「`en la prouincia de chio chiu ay particular lengua`（漳州府自有本语）」，且省内五语分立如西葡诸语，主张专学纯正漳州话而不作杂烩（`chan purro`）。 | Cap. I Adv. 5（p.40 f.8）：界定标准官话以南京（`Nân kīng`）为主，直批福建人说官话「`la h. con la f. la confunden`（f/h 不分）」，并指出各地市镇别有土语「`hiāng tāng`（鄉談）」，传教士须先通官话再习乡谈以牧养妇孺乡民。 | 两部序论构成 17 世纪汉外双言制（diglossia）的完美镜像：马尼拉道明会士在海外先从漳州方言切入，入华后（Varo）则确立「先官话、后乡谈」的传教策略，并首次从语音学精准记录闽人官话的 `f/h` 混读。 |
| `VU-03` | **声调体系与五枚调符（virulas / virgulillas）** | Cap. I（p.25–28）：借五枚调符（`1. ／ 2. ─ 3. ＼ 4. ∨ 5. ∧`）记 5 舒声（阴平／、阳平─、上声＼、阳去∨、阴去∧），另以竖线 `│` 标入声（第 4 差异，仅见第 3、第 5 两调位，构成 7 声调格局）。 | Cap. II §1（p.41–44 f.9–12）：记南京官话五声（`ù īn` 五音），用同一套五符但**顺序与音值重组**：`1. ¯` 上平/清平（`xáng pīng / pîng çhūng`）、`2. ^` 下平/浊平（`hiá pîng / chǒ pîng`）、`3. \` 上声（`xáng xīng`）、`4. /` 去声（`kiú xīng`）、`5. ∪` 入声（`jě xīng`）；更首次系统描写连读变调（两个上声连读如 `mài pìng` 首字近阴平，两去声亦然）。 | 两书共用 5 枚西班牙拉丁调符，但 **UB/DHS 闽南语与 Varo/Díaz 官话存在「同形异调」系统反转**：如 `／` 在闽南语为阴平、在官话为去声；`¯` 在闽南语为阳平、在官话为阴平；`^` 在闽南语为阴去、在官话为阳平；`∪/∨` 在闽南语为阳去、在官话为入声。 |
| `VU-04` | **送气、鼻化与圆唇附加符号（差异矩阵）** | Cap. I（p.26–28）列「八种差异（`ocho diferencias`）」：1.单纯、2.腭化开口两点（`¨`，如 `ké̈ 家`）、3.送气上标 `ᶜ`（`chúnᶜ 春`）、4.入声竖线 `│`（`cù│r 滑`）、5.鼻化 `ⁿ`（`kiáⁿ 驚`）、6.送气+鼻化 `ᶜⁿ`（`chíᶜⁿ 鮮`）、7.重鼻喉音 `ⁿⁿ`（`kéngⁿⁿ 扛`）、8.重鼻+送气 `ᶜⁿⁿ`（`kéngᶜⁿⁿ 糠`）。 | Cap. II §2–4（p.45–49 f.13–17）精简为「四类（`quatro generos`）」：1.单纯（`simples`）、2.喉送气 `ᶜ`（`guturales / aspiradas`，仅配 `p, t, c, k, çh`，并指出阳平必送气规律）、3.加点 `˙`（`con puntillo`，圆唇 `[y]` 与舌尖元音 `[ɿ/ʅ]`，如 `chū̇`、`niù̇`、`çū̇`）、4.送气加点 `˙ᶜ`（`chú̇ᶜ`、`kiú̇ᶜ`）。因官话无鼻化元音，全无 `ⁿ/ⁿⁿ` 系列。 | 两书同用道明会标志性上标 `ᶜ` 表送气，但其余附加符完全受目标语言音系驱动：漳州话专设 `ⁿ/ⁿⁿ` 标记元音鼻化与 `│` 标记促入声；南京官话则专设 `˙`（puntillo）标记撮口呼 `[y]` 与舌尖元音。 |
| `VU-05` | **正字法原则（k/c/q、-m/-ng 与西/葡分流）** | 遵循早期卡斯蒂利亚—马尼拉拼法：用 `c/qu` 拼 `[k]`（`càu, qui`），`g` 拼 `[g]`，`ch` 拼 `[ts]`，`x` 拼 `[ʑ/dz]`；韵尾严格区分 `-m`、`-n`、`-ng` 与入声 `-p/-b`、`-t/-r`、`-k/-c/-g`。 | Cap. I Adv. 5（p.39 f.7）：显式规定全书去 `B, D, R`，统一用 `k` 代 `c/q`，以 `çh` 标清齿音；并点破耶稣会葡式辞典 `-m` 实为官话 `-ng`（`los PP.ˢ Portugueses pronunçian la m final abiertos los labios como ng`），严禁西语读者读作闭口 `-m`。 | Varo f.7 的元语言说明为我们定量清洗 Díaz 1643 柏林本（葡式 `-m`）与莱顿本（西式 `-ng`）提供了 17 世纪当事人的直接铁证。 |
| `VU-06` | **名词变格与格助词（Nebrija 拉丁格框架）** | Cap. II（p.28）：先言汉语名词无词尾屈折，继以虚词套用拉丁六格——属格后置 `gùe`（`人個`）、与格前置 `kitᶜ`（`乞人`）、夺格前置 `câb / câng / tāng`（`甲/共/同人`），主/宾/呼格凭语序与施受判别。 | Cap. III（p.51–58 f.19–26）：同样声明「`todos los nombres en sus casos son indeclinables`」并指出汉语词类兼类特性；六格用属格 `tiĕ`（的）/ `chī`（之）、与格 `yù / gôei / kiě`（與/爲/給）、宾格 `pà / çiāng`（把/將）、夺格 `çûng / tûng / yù`（從/同/與），并单设 §3 论复数（`mên 們`、`tèng 等`）。 | 两书均继承西班牙 Nebrija 拉丁语法六格模板来「模拟」孤立语汉语，但均敏锐指出汉语实无词尾变化、格位由虚词与语序承担；属格 `個 (gùe)` vs `的 (tiĕ)`、与格 `乞 (kitᶜ)` vs `與/給` 成为闽/官核心语法分水岭。 |
| `VU-07` | **人称代词与复数机制** | Cap. II（p.29–30）：精辟指出汉语仅三个人称代词有独立复数屈折形：`gùa 我 → guàn 阮`、`lù 汝 → lǔn 恁`、`ŷ 伊 → ýn 因`（对应 17 世纪闽南语 `-n` 复数鼻尾）。 | Cap. III & Cap. VI（p.52, 70–73 f.20, 38–41）：单数 `ngò 我 / nì 你 / tāᶜ 他`，复数一律后加分析性词尾 `mên`（們：`ngò mên / nì mên / tāᶜ mên`）；另细析指示代词（`ché 這 / ná 那`）、关系代词（`sò 所`）与反身代词（`çhú kì 自己`）。 | 精准对照了闽南语代词融合式鼻尾复数（`gùa/guàn, lù/lǔn, y/yn`）与官话黏着式词缀复数（`我/我們, 你/你們, 他/他們`）的类型学差异。 |
| `VU-08` | **形容词、比较级、最高级与构词法** | Cap. II 末段（p.33–34）：简述比较级用 `cǎᶜ`（可：`cǎᶜ hò 可好`、`cǎᶜ gāu 可賢`）与差比语序，附职业名词（`gùe lāng`、`sāy hū 師傅`）及指小词。 | 分立 Cap. IV（p.59–65：名词、形容词、比较级 `pì 比 / kéng 更 / yú 愈`、最高级 `çhúi 最 / kiě 極 / tái 太 / tĕ kìn 得很`）与 Cap. V（p.66–69：动名词/抽象名词、指小词 `çhù̇ 子 / úl 兒 / siào 小`、反复体、职业名词、性别词 `nân/niù̇, kūng/mù`）。 | Varo 将 UB 本归并于 Cap. II 末尾的派生构词与级差系统扩充为独立两章（Cap. IV–V），术语更趋细密，清晰呈现闽语比较标记 `可 (khah)` vs 官话 `比/更/最`。 |
| `VU-09` | **系动词（sum, es, fui）与动词时体系统** | Cap. III（p.34–39）：以 `sȳ 是` 对应拉丁系词 `ser`（兼论替代词 `chò 做`、`pě`），并以 `lāy 來` 为例展示时态助词：完成体 `liàu 了`、过去时间词、将来时标记，及命令式禁止词（`nô / bô`）。 | Cap. VIII（p.81–86 f.49–54）：§1 专论系词 `xí 是`、`çhái 在`、`ièu 有`；§2–4 完整排演直陈、过去完成（`leào 了`、`kuó 過`）、将来（`çiāng 將`、`iáo 要`）、命令（`pǒ iáo 不要`）、祈愿/虚拟（`pā pǒ tĕ 巴不得`）与不定式。 | 两书共享「时间副词 + 体貌助词 `了`（`liàu / leào`）映射拉丁时态」的道明会教学法，Varo 进一步补入 `過 (kuó)` 经历体与祈愿/虚拟式系统。 |
| `VU-10` | **被动句式（Verbo passivo）** | Cap. III 末（p.39–40）：详辨漳州话双被动标记 `kitᶜ 乞`（与施事连用）与 `gùe 個`（`受事 + 是 + 施事 + 动词 + 個`）的分工规则。 | 单立 Cap. IX（p.87–89 f.55–57）：系统描写官话四大被动结构——§1 `xí 是 … sò 所`、§2 `goêy 爲 … sò 所` 与 `pí 被`（`pí jîn tà 被人打`）、§3 完整被动变位表。 | 直观呈现 17 世纪闽南语典型施事被动标记 `乞 (khit)` 与清初官话 `被 (pí)` / 文白兼融 `爲…所` 的结构对立。 |
| `VU-11` | **否定词体系（Negaciones）** | 单立 Cap. VII（p.48–49）：精准概括漳州话六大否定词：`m̄ tāng 不可/毋通`、`bô 無`、`bô…nô`、`bûe 未`、`bëi 袂（不能）`、`m̄ 毋（不/不肯）`，体现闽南语高度分化的情态/存在/未然否定系统。 | Cap. VII §2（p.75–77 f.43–45）：归纳官话否定词 `pǒ 不`、`mǒ ièu 沒有`（并注北方省常单用 `mǒ` 省 `ièu`，p.76 f.44！）、`vêi 未`、`mǒ 莫`、`fŷ 非`、`vû 無`、`pǒ iáo 不要`。 | 闽南语 `bô / bûe / bëi / m̄`（双唇浊塞/鼻音否定词簇）与官话 `pǒ / mǒ ièu / vêi` 构成东亚汉语音系—语法共变的经典对照。 |
| `VU-12` | **疑问、应答与特殊虚词（Particulas）** | 分立 Cap. V（其他虚词：`sā/sio 相`、`tōu 都`、`pè 比`、`nā 若`、`câng 共`、`chìo 借`、`tîo 着`、`kì`）、Cap. VI（连词 `yā 也`、`pèng 併`）、Cap. VIII（问答法：`ā bûe 亜未`、`lìau là 了啦`、`sǐ chûi 是誰`、`sǐ mì 是乜`）。 | 分立 Cap. VII（叹词、连词、否定、疑问 `mò 麼 / mǒ yèu 沒有 / xûi 誰 / xín mò 甚麼`、条件 `jǒ 若`）、Cap. X（介词与按 A–V 字母序排列的副词词表，p.90–100）、Cap. XIII（高频多功能虚词专章：`Táng 當`、`iĕ 也`、`Tà 打`、`Tĕ 得`、`Chŏ 着`、`Tý 地/的`、`jên 然`、`kīn 緊`、`pién 便`、`pĕ 把`、`kò 可`）。 | 两书均突破拉丁八大词类束缚，为汉语核心多功能虚词特设专章（UB Cap. V；Varo Cap. XIII），其中 `着 (tîo / chŏ)` 成为跨闽官共有的体貌/结果焦点虚词。 |
| `VU-13` | **句法语序与造句法（Modo de componer / formar oraciones）** | Cap. IX（p.51–53）：聚焦双宾语、处置/携带动词（`tèᶜ 提`、`pō 抱`）及工具状语前置（回答「用何笔书写」等实用句式），篇幅精炼实用。 | Cap. XI（p.100–102 f.68–70）：按拉丁句法教学传统分为「主动第一/二句式（`oraçiones primera y segunda de Activa`）」、「被动第一/二句式」及一般造句语序规则。 | UB 本偏重口语交际与动词配价实操，Varo 本则将汉语语序全面纳入西班牙拉丁学校 `oraciones de activa/pasiva` 句法教学体系。 |
| `VU-14` | **数词、量词（Numerales）与历法度量衡** | 后半卷独立四大实用专表（p.56–89，占全书正文逾半！）：① 数词表 1–1,000,000（含漳州文白双读 `chît/ît, nò/xī` 及 `单 toaⁿ / 零 lan`）；② **79 个分类量词全表**（`#1 尾 bue` 至 `#79 斗`，配汉字例短语）；③ 历法星期、农历月日（含「萬曆四十八年」1620 纪年）、十二地支时辰与五更表；④ 货币衡制与度量衡进位表。 | 统一收束于 Cap. XII（p.103–113 f.71–81）：§1 数词（`iě..ván`）；§2 分类量词（`Numerales`，列 `kó 個, chī 隻/枝, pèn 本, mōei 枚` 等数十常用量词）；§3 序数词；§4 时辰/日/周/月；§5 干支纪年法（后附 1804–1863 甲子抄补表）。 | 「数词 + 分类量词 + 历法纪时」是马尼拉—内地道明会语法一脉相承的标志性板块；UB 本 79 量词表（配完整汉字与西译）堪称 17 世纪汉语量词史的里程碑，Varo 则将其精炼融入第十二章正编。 |
| `VU-15` | **敬语、谦称与社交礼仪语用学** | 无独立礼仪/敬语专章（马尼拉华商社会以平民/工匠/商贾为主，实用重点在市井交易、度量衡与宗教问答，仅于示例偶见 `Pálè 巴礼`、`Dīo sy 僚氏`、`Sāy hū 師傅`）。 | 重磅特设最后三章（Cap. XIV–XVI，p.118–133 f.84–99）：Cap. XIV 敬谦词头（`Líng 令, kuéi 貴, çhūn 尊, kāo 高, góei 薇/微, kiā 家, siĕ 舍, siēn 先, siào 小, pí 敝, çhién 賤, hân 寒`）；Cap. XV 官僚及亲属称谓与自称（口头/书面）；Cap. XVI 拜访揖让礼仪（南北左右尊卑之别：`El lado derecho es el mas onrrado en las provincias del Sur... En las provincias del norte...`，p.128）与宴饮酬酢。 | 这是两书结构差异最深刻之处：UB 本面向海外马尼拉商民社群，故重**度量衡与日常量词**；Varo 本面向中国士大夫与官府场域，故以三整章篇幅建构**儒家官场敬谦语用学**。 |
| `VU-16` | **语言习得教学法与欧洲传抄后世影响** | Cap. I 末（p.28）：强调入门即须苦练声调，由神父授理、配「一名生理人（`vn sanglei`）随身陪练」；该本（经格拉斯哥 Hunter 175 拉丁译本）直接衍生 **Bayer 1730 *Museum Sinicum* 卷一 *Grammatica Chin Cheu*（p.341–373）**，成为欧洲最早铅印出版的闽南语语法。 | Cap. I Adv. 1–4（p.33–38 f.1–6）：提出五条宣教语言学原则（重听说、勤与华人交流勿闭门独处、学记字头与口语分层）；1703 年刊本为 18–19 世纪欧洲汉学界奉为圭臬（本 BSB 藏本卷首即装订 1847 年 K. F. Neumann 详评），直接奠基近代西方汉语语法学。 | 两部道明会《语法》一南（漳州）一官（南京），分别通过 Bayer (1730) 与广州刻本 (1703) 塑造了欧洲启蒙时代对「中国方言」与「中国官话」的双重认知。 |

---

## 五、多见证核心汉字双轨平行样本精选表

下表从 `DB_03_MANDARIN_VS_HOKKIEN_1593_1730.jsonl` 中抽取高频且跨越最多文献见证（含 Bayer 卷一 *Grammatica Chin Cheu* 与卷二 *Lexicon Sinicum*、Varo 1703、Dyer 1838）的代表字，直观展示 1593–1838 双轨平行矩阵形态：

| 汉字 | Díaz 莱顿 (1643) | Díaz 柏林 (1643) | DHS 官话 R 栏 | Bayer 卷二 (1730) | Varo (1703) | DHS 闽南 M 栏 | Angelica (1604) | UB Ms.1027 (1620) | Bayer 漳州 / Dyer 1838 | 核心音系对照标签 |
| :---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **一** | `yě` | `Yĕ̇` | `it` | `ye` | `iě` | `it.` | `Chít / cheg.` | `chît` | B:`chit` | hokkien_t_checked_vs_mandarin_open_ru |
| **三** | `sán` | `Sán` | `sǎn` | `san` | `sān` | `sám` | `Ça` | `sáⁿ` | B:`sa` | hokkien_m_vs_mandarin_n_merger |
| **六** | `Lǒ` | `Lö̆` | `loc` | `lo` | `lǒ` | `lăc : liŏc` | `Lac.` | `lâc` | — | hokkien_k_checked_vs_mandarin_open_ru |
| **七** | `çĭĕ` | `Çiĕᶜ` | `chǐt` | — | `çhiě̇ᶜ` | `chit` | `Chit.` | `chîtᶜ` | B:`chit` | c_to_ch, hokkien_t_checked_vs_mandarin_open_ru |
| **八** | `pǎ` | `Pă` | — | `pu` | `pǎ` | `pe` | `Pee.` | `pê` | B:`pe` | 同位对应 |
| **十** | `xě` | `Xĕ` | `sīi` | `xe` | `xě` | `chap: ᴉ. sīp` | `Chap.` | `châp` | B:`chap` | x_sh_to_ch_affricate, hokkien_p_checked_vs_mandarin_open_ru |
| **百** | `pě` | `Pǎoᶜ / Pě` | `morog. pē` | `chi` | `pě` | `Pē` | `pee` | `pë̂` | B:`pe` | 同位对应 |
| **千** | `çīen` | `Çiēnᶜ` | — | `çien` | `çhiēn` | `chéng: chán.` | `cheng` | `chánᶜ` | — | c_to_ch, mand_-n_vs_hokk_-ng |
| **萬** | `Vuán` | `Ván` | `bān` | `van` | `ván` | `Bân.` | `ban` | `bǎn` | — | v_to_b_wei_initial_retention |
| **人** | `Jîn` | `Jîn` | `zīn` | `gin` | `jîn` | `lang: xin moony [疑:moony/…` | `Lang.` | `lang` | — | j_r_to_l_colloquial_lateral, mand_-n_vs_hokk_-ng |
| **天** | `c/ Tiēn` | `Tiēn‘ / Tiēn‘` | `tiên` | `tien` | `tiēnᶜ` | `Ty: Tiēn.` | `Thĩ.` | `ty` | — | mand_-n_vs_hokk_-V |
| **地** | `Tý` | `Tí` | `tī` | `ty` | `tý` | `tey` | `Teí.` | `tei` | — | 同位对应 |
| **父** | `fú` | `Fú` | `chumpac)` | `vam` | — | `quian` | `Pœ` | `pě` | — | f_to_qu, mand_-V_vs_hokk_-n |
| **母** | `Mù` | `Mù` | `mù` | — | — | `bò` | `Bo` | — | D:`bó`(T2) | m_to_b |
| **日** | `Jě` | `Jě` | `xīt` | `yve` | — | `xit` | `Tzit.` | `xit` | — | j_r_to_x_voiced_palatal, hokkien_t_checked_vs_mandarin_open_ru |
| **月** | `yuě` | `Iuě` | `iuè` | `ge` | — | `gue juǎn` | `Goe.` | `gue` | — | Ø_to_g |
| **水** | `xuỳ` | `Xùi` | `zuì` | `xui` | — | `Bĭ chuý.` | `Chuí` | `chui` | — | x_to_b |
| **火** | `hò` | `Hò ſ Huò` | `hǒ` | `ho` | — | `Hue` | `Hue` | `hùe` | — | 同位对应 |
| **風** | `fūng` | `Fūm` | `Hòng` | `fum` | — | `Hoyg` | `Hong.` | — | — | f_to_h_labiodental_shift, mand_-ng_vs_hokk_-k, f→h_DHS_R |
| **白** | `pě` | `Pǎoᶜ / pě` | `pe` | `pe` | `pě` | `pe: peg.` | `Pe.` | `pë̀` | — | 同位对应 |
| **中** | `Chūng` | `Chúm` | `chǒng` | `chum` | — | `Tiǒng.` | `Tío` | `tiong` | — | ch_to_t_zhi_retroflex_stop_retention |
| **上** | `xáng` | `°Xám` | `siāng` | `xam` | — | `chió` | `Chió.` | — | — | x_sh_to_ch_affricate, mand_-ng_vs_hokk_-V |
| **下** | `hiá` | `Hiá` | `hiā` | `hia` | — | `hě.` | `Eê.` | `ë̌` | D:`hēy·`(T7) | 同位对应 |
| **入** | `Jě` | `Jě` | `xīp` | `ge` | — | `xip, xip laj bahal.` | `Tźip.` | — | — | j_r_to_x_voiced_palatal, hokkien_p_checked_vs_mandarin_open_ru |
| **合** | `hǒ` | `Hŏ ſ Huŏ` | `hō` | `han` | — | `hâp` | — | — | — | hokkien_p_checked_vs_mandarin_open_ru |
| **寫** | `siè` | `Siè` | `ſiè` | — | — | `ſià` | `Sa` | `sia` | — | 同位对应 |
| **買** | `mày` | `Maì` | `mày` | `mai` | `mài` | `Béy` | `Bei.` | `bèi` | — | m_to_b |
| **賣** | `máy` | `Maí` | `mâng` | — | `mái` | `bey` | `Bei.` | `bei` | — | m_to_b |
| **來** | `Lây` | `Laí` | `laŷ` | — | `lây` | `laŷ` | `Lai` | `lay` | — | 同位对应 |
| **去** | `c/ Kiú` | `Kiú̇ᶜ` | `güi` | — | `kiú̇ᶜ` | `Cǔ` | `Qhu.` | `cu` | — | k_to_c |
| **食** | `xě` | `Xĕ` | `sit` | `xe` | — | `chià` | `Chíá` | `chia` | — | x_sh_to_ch_affricate |
| **知** | `chȳ` | `Chī` | `chī` | `chi` | — | `cháy` | `Chai.` | — | — | ch_to_ch_affricate |
| **官** | `Kuōn` | `Kuōn` | `cuǎn` | `quon` | — | `cua` | — | `cúaⁿ` | — | k_to_c, mand_-n_vs_hokk_-V |
| **話** | `hoá` | `Hoá` | `hōā` | `hoa` | — | `oa` | `ue` | `oa` | — | h_to_Ø |
| **漳** | `chāng` | `Chām` | `chiàng` | — | — | `chiang` | — | — | — | ch_to_ch_affricate |
| **福** | `fǒ` | `Fŏ` | `fo` | `fo` | — | `hog` | `hoc` | — | — | f_to_h_labiodental_shift, hokkien_k_checked_vs_mandarin_open_ru |
| **北** | `pě` | `Poéi` | `py` | `pi` | — | `pâg` | `Pac.` | — | — | hokkien_k_checked_vs_mandarin_open_ru |
| **南** | `nân` | `Nân` | `nân` | `çum` | — | `lam.` | `Lam.` | — | — | n_to_l, hokkien_m_vs_mandarin_n_merger |
| **心** | `sīn` | `Sīn` | `sǐm` | `sin` | — | `sîm` | `Cim.` | `sim` | — | hokkien_m_vs_mandarin_n_merger |
| **金** | `Kīn` | `Kīn` | `quiǔm` | `kin` | — | `guīm. [残]` | `Quim.` | `kím` | — | k_to_g, hokkien_m_vs_mandarin_n_merger |

---

## 六、交付文件清单、数据边界与复核说明

1. **全量结构化数据库**：`docs/thematic_databases/DB_03_MANDARIN_VS_HOKKIEN_1593_1730.jsonl`（包含全部 `3,436` 条汉字双轨平行记录、`13` 条 Díaz 1643 内嵌注记记录与 `16` 条 Varo × UB 语法比较记录）。
2. **平面平行对照表**：`docs/thematic_databases/DB_03_MANDARIN_VS_HOKKIEN_1593_1730.csv`（`3,436` 行 × 42 字段，可直接导入 Python/R/Excel/SQLite 进行量化音韵分析）。
3. **专题研究综述**：`docs/thematic_databases/DB_03_MANDARIN_VS_HOKKIEN_1593_1730.md`（本文档）。
4. **严格边界声明**：
   - 所有 `01_DHS` 数据均直接读取仓库已封存之 `blind_read_p*.json`（+ Wave 8 覆写补丁），遵循 `R_COLUMN_CUTOFF_EVIDENCE.json` 截断规则，**严格执行 L12 净空（零引用 `UST.md` 及任何外部版权释读层）**。
   - `B10_Varo_1703`、`B08_Bayer_1730` 卷一 *Grammatica Chin Cheu* 与 `B12_Dyer_1838` 原书均无完整汉字列，本库仅纳入经「音节+释义/谱系」双重验证的高置信锚定条目并显式标注 `link_method`，绝不凭空臆配汉字。
   - 本库属只读派生专题库，未修改任何封存原始 JSONL、门禁脚本、`_external_refs/` 或清代韵书。
