# AUST Folletos Tomo 211（10 页公开残页）结构总览、核心闽南语术语表与古文字比较

> **产出定位**：Phase 2 逐页视觉外交转写（Diplomatic Transcription）配套总览与词汇表  
> **源件**：`literature/original_sources/07_漳州话天主教教理问答_Catecismo_cristiano_en_lengua_chinchea_生理人语法_Arte_Sangley_AUST_Folletos_Tomo211_官网公开残页.pdf`（10 物理页，AUST Manila `Sección de Folletos, Roll 113, Tomo 211`）  
> **逐页转写数据**：[diplomatic_p0001_0010.jsonl](file:///d:/Codex/2.闽南文史工作区/闽南文献迁移/literature/workspace_p2_aust211/diplomatic_p0001_0010.jsonl)（10/10 完整解析，LF-only UTF-8，零 ASCII 反斜杠）  
> **P-04 红线遵守声明**：全 10 页实测**零汉字栏、零官话栏**；外交转写层严格忠实原件墨迹拼写与附标，不以现代台罗/POJ 改写原稿，不套用 DHS `T00–T99` 调码，不因熟知天主教祷文而补写低清模糊字（一律标 `[墨迹不明]`）。现代台罗（Tâi-lô）与汉字对应仅置于本报告派生对照层供研究检索。

---

## 一、全 10 幅残页结构图谱与四项关键视觉纠偏

通过 PyMuPDF 查验源 PDF 嵌入图像原生像素并逐叶裁切放大核读，彻底厘清了这 10 幅公开残页的物理分辨率分布、文本分部与叶码序列：

| PDF 页 | 原生像素（嵌入式） | 实见叶码 / 标记 | 所属文献与体裁（`section_type`） | 核心内容提要 | 可读度评估 |
| :---: | :---: | --- | --- | --- | --- |
| **001** | `1020 × 723` | `ROLL 113 TOMO 211` | `ARCHIVAL_COVER_AND_TITLE_LABEL` | AUST 现代微缩档案封签：`SECCION DE FOLLETOS / ROLL 113 TOMO 211`、`CATECISMO CRISTIANO EN LENGUA CHINCHEA` | 清晰（仅档案元信息，无手稿正文） |
| **002** | `1020 × 725` | 无叶码 | `CATECHISM_PRAYERS_REZO_VAGO` | 拉丁标题 + 文言化闽南语祷文：`Simbolum`（信经）、`Quatuordecim Articuli Fidei`（圣信道理十四端：天主性七端 + 人性七端）、`Generalis Confes:`（悔罪经，末唤 `pêng S. Ignacio`） | **低清**（正文小字密集，多处墨污与对角折裂，不可辨处标 `[墨迹不明]`） |
| **003** | `1018 × 723` | 右缘 `14`（十四哀矜） | `CATECHISM_DOCTRINAL_LISTS` | 西语标题 + 漳州白话教理条目：十诫尾句、`Los Mandamientos dela Yglesia`（圣教五规）、`Los Sacramentos`（七圣事）、`Obras misericord:`（神形十四哀矜） | **低清**（结构与关键词清晰，末段与左缘破损处含模糊段） |
| **004** | `1020 × 723` | 右缘 **`21`** | `CONFESIONARIO_INTERROGATION_V1` | **告解盘问手册（简本 V1）**：`Primero Mandamiento`（#1–9，含菲律宾借词 `Anitu`）、`Segundo`（#1–7，含 `Justitia`）、`Tercero`（#1–2，用 `Lèy pǎy xît`）、`Quarto`（#1–5） | **低清**（`Lù ǔ ... á bǒ?` 句架清晰，部分中段实词模糊） |
| **005** | `1018 × 723` | 右缘 **`38`（或 `28`）** | `CONFESIONARIO_INTERROGATION_V2` | **告解盘问手册（详本 V2）**：双语标题 `Tercero Mandamiento. Sām câi.`（#1–4，用 `Chú xît`）、`Quarto Mandamiento. Sǐ câi.`（#1–17）、`Quinto Mandamiento. Gǒu câi.`（#1–5，含 10 行长篇劝诫） | **低清**（小字密集，`Quinto #5` 等多行粘连模糊） |
| **006** | `1018 × 723` | 右上 **`35`** | `CATECHISM_QA_DIALOGUE` | **【纠偏！属《教理问答》而非《语法》】** 领洗与基督论问答（左缘 `Pregunta:`，行内 `Tu:` 对答）：论圣洗（`Bautismo` / `liām chùi`）、古圣所（`Limbo`）、断绝罪过，以及耶稣「亦是 `Dios`、亦是人」；右叶 `R04` 有一道粗黑涂抹条 | **低清**（主题词与对答清晰，多处小字模糊 + `R04` 粗黑遮挡） |
| **007** | **`3392 × 2416`** | 右上 **`208`** | `ARTE_SANGLEY_GRAMMAR` | **《生理人语法》高清页**：左叶论感叹词（*heu mihi*, *heu heu*, *Proh dolor*, *Valgame Dios*, `Hăi Tiénᶜ chù tǒa`）并起 **`Cap: 9. Dela conjunciones`**；右叶详列 5 个联合连词（`Pēng, iă, tāng, cǎb, quîp`）与析取连词（`á`, `hěg`） | **极清晰（高清原扫）**，全部调号与 `ᶜ`/`ⁿ` 清晰可定 |
| **008** | `1018 × 723` | 右上 **`[2]13`** | `ARTE_SANGLEY_GRAMMAR` | **《生理人语法》大字页**：左叶系统例解虚词 **`gě`（个/ê）** 的 11 种拉丁语法功能（属格、分词、频发体、被动、关系代词、形容词、指示词、指小词、重叠加倍表复数 `gě gě`）；右叶辨析 **`Tâng quê`**（同齐，社会/同伴义，举 `têng sǒaⁿ` 唐山同船例）与 **`chè gù`**（齐聚，物理相邻义）及辞别语 | **高可读**（虽为 1018px，但字大笔粗，绝大多数词句可直读） |
| **009** | **`3392 × 2408`** | 右上 **`218`** | `ARTE_SANGLEY_GRAMMAR` | **《生理人语法》高清页**：左叶论条件/限定短语（*A Condicional*, *en quanto*, `lùn` 论、*en causal*、对比句，底缘接字 `Es bien`）；右叶分节论 **`Estando`**（含 `Tǔ chǔᶜ lǐ gm̌ bǎt lāng`）、**`Estando para`**（`ây`/`buê`/`tiǒ`）与 **`Forte`**（*Acaso*：`hěc`, `Tiàmᶜ chàyᶜ`, `càⁿ`） | **极清晰（高清原扫）**，全部调号与 `ᶜ`/`ⁿ` 清晰可定 |
| **010** | `1018 × 723` | 右上 **`223`** | `ARTE_SANGLEY_GRAMMAR_CONCLUSION` | **《生理人语法》终卷页**：左叶 **`Totus tota totum`**（全称表达表，含传教士文化注解：华人以 `gǒu těg` 五德、`Gǒu cǒg` 五谷言「一切德/一切种」）；右叶 **`Vide or`**（`guà siǒⁿ` / `chiǎu guà siǒⁿ`）及全书拉丁结语 **`Conclusio Operis Ex. S.ⁿ Augustino De Verbis Domini in Mathę. Serm.ᵒ 11.ᵒ`** | **高可读**（字大清晰，仅 `L20` 一处圆墨污遮字） |

### 本轮核图确立的四项关键新发现与基线纠偏

1. **纠偏旧基线对 PDF 006（叶 `35`）的误归**：此前 v3 基线将 PDF 006 归入《生理人语法》，但逐行转写证实叶 `35` 纯属**教理领洗问答（*Catecismo*）**，讨论 `Bautismo`（淋水）、`Limbo` 与 `S.P.J. Jesu Christo` 神人二性，左缘标 `Pregunta:`、行内用 `Tu:`（对/答）推进对话。
2. **发现合订卷内并存两套告解手册（PDF 004 vs PDF 005）**：PDF 004（叶 `21`）与 PDF 005（叶 `38/28`）均包含第三、四诫盘问，但体例与用词迥异（如星期日作 `Lèy pǎy xît` vs `Chú xît`，第四诫 5 条 vs 17 条，无双语诫题 vs 标 `Sām câi / Sǐ câi / Gǒu câi`），证明 Tomo 211 与大英图书馆 Add. MS 25,317 一样合收了两套告解问答。
3. **揭示《生理人语法》四幅公开残页的等距抽样规律**：四页页码依次为 **`208`（PDF 007）→ `[2]13`（PDF 008）→ `218`（PDF 009）→ `223`（PDF 010，全书结语）**，恰好每隔 **5 叶**抽取一幅双叶样张，其中叶 `208` 与叶 `218` 保留了 `3392 × 2416` 原生高清图。
4. **廓清 `Dios` 与 `Tiēn chù` 在本卷的层叠共存**：PDF 002–005 与 PDF 007–010 在闽南语中一贯使用 **`Tiēn chù` / `Tiénᶜ chù`**（天主），完全不见 1606 年《新刊僚氏正教便览》的音译「僚氏」；但 PDF 006（叶 `35`）在闽南语领洗问答中竟将 **`Tiēn chù`** 与未音译的西班牙词 **`Dios`** 自由交替使用（如 `sîn Dios tǒ lý`、`ý sī chín chǐaⁿ Dios, gǎ sī chín chǐaⁿ lāng`、`Dios quě`），呈现出马尼拉传教文本从借词 `Dios` 向汉译 `Tiēn chù` 过渡的历史层积。

---

## 二、核心闽南语教理与语法术语表（附现代台罗 Tâi-lô 对照）

> 说明：第一列严格保留手稿原拼与附标；「拟对汉字」与「现代台罗（Tâi-lô）」系现代语言学参考（兼顾漳州音系与通行台罗），绝不反写进外交转写 JSONL。

### 2.1 天主教教理、圣事与教会称谓

| 原件墨迹拼写 | 出现页码 | 拟对汉字 / 释义 | 现代台罗参考（Tâi-lô） | 语境与备注 |
| --- | :---: | --- | --- | --- |
| `Tiēn chù` / `Tiénᶜ chù` | p02–07, p08 | 天主（上帝） | Thian-tsú | 全卷主用神名；p07 语法高清页显式标送气 `Tiénᶜ` |
| `Tiēn chù Hǔ` / `Tiēn chù Chù` | p02 | 天主父 / 天主子 | Thian-tsú Hū / Thian-tsú Tsú | 文言化《信经》《十四端》用语 |
| `Dios` / `Dios quě` | p06 | 天主 / 天主之子（西语借词） | Dios / Dios kiánn (or kè) | 仅 p06 叶 `35` 直接嵌于闽南语句法中与 `Tiēn chù` 混用 |
| `chín chǐaⁿ Dios, gǎ sī chín chǐaⁿ lāng` | p06 | 真正 Dios，亦是真正人 | tsin-tsiànn Dios, ia̍h sī tsin-tsiànn lâng | 基督论神人二性套语 |
| `sêng bò Maria` / `shéng bò` | p02, p07 | 圣母玛利亚 | sìng-bó Maria | p07 R05 作 `shéng bò`，R07 同页又作 `sēng bò` |
| `tōng chēng` | p02 | 童贞 | tông-tsing | `tōng chēng sêng bò Maria`（童贞圣母玛利亚） |
| `Pā lǐ` / `Pali` | p02, p03, p04, p06 | 巴礼（神父，源西语 *Padre*） | Pa-lé | 马尼拉华社对天主教神父的专称 |
| `Pali Ong` | p03 | 巴礼王（主教） | Pa-lé-ông | `Confirmacion` 与 `Orden Sacerdotal` 主礼者 |
| `S.p.t. Jesu Christo` / `S.P.J. Jesu Christo` | p03, p06 | 耶稣基督尊号缩略 | — | p06 另见全拼 `Sān Pǎo tǎu Jesu Christo` |
| `sîp zī quě` | p02 | 十字架 | si̍p-jī-kè | `y tēng sîp zī quě`（钉十字架） |
| `hǒc huât` | p02 | 复活 | ho̍k-hua̍t | `tēy sā xît ... hǒc huât`（第三日复活） |
| `liām chùi` / `liām chǔa chùi` | p03, p06 | 淋水（领洗/圣洗圣事） | lâm-tsuí | `Bautismo, sī Pali cāng lāng, liām chǔa chùi` |
| `bǒa santo yū` | p03 | 抹圣油（坚振/终傅） | buah santo iû | `Extremavncion ... cāng ý bǒa santo yū` |
| `chò missa` / `tǐa tǒc missa` | p03, p05 | 做弥撒 / 听读弥撒 | tsò missa / thiann-tho̍k missa | 亦见 `cùa missa`（看弥撒，p05） |
| `Ocalistia` | p03 | 圣体圣事（*Eucaristía* 音变拼写） | — | 西语词源的马尼拉本地拼法 |
| `quǐa chěy` / `quěy chǔe` | p03, p05, p09 | 告罪 / 解罪（办告解） | kái-tsuē | p09 高清页作 `quěy chǔe tiǒ`（解罪著） |
| `chěy cuǎ` / `tǔa chěy` | p03, p05, p06 | 罪过 / 大罪 | tsuē-kuà / tuā-tsuē | `siǎ lāng chěy cuǎ`（赦人罪过） |
| `sīn hūn` | p03, p06 | 神魂（灵魂） | sîn-hûn | `sīn hūn lǒ cǔ Limbo`（神魂落去古圣所） |
| `Tiénᶜ chù tōng` | p07 | 天主堂（教堂） | Thian-tsú-tn̂g | `tǔ Tiénᶜ chù tōng lǎi`（在天主堂内） |
| `liǎm quêng` / `liām quêng` | p03, p06, p09 | 念经（祈祷） | liām-king | p09：`tē liǎm quêng`（在念经） |
| `Lèy pǎy xît` vs `Chú xît` | p04 vs p05 | 礼拜日 vs 主日（星期日） | lé-pài-ji̍t / tsú-ji̍t | 两版告解手册的标志性用词分歧 |
| `Anitu` | p04 | 偶像/异教神灵（他加禄语借词 *anito*） | — | `Lù guǎ cǒ Anitu lǎo chiōng, pǎy cǔng á bǒ?` |
| `chǐu chǔa` | p04, p05, p06 | 咒誓（发誓） | tsiù-tsuā | 第二诫高频词：`luǎn chǐu chǔa`（乱咒誓） |
| `cǒ liēn` | p03, p08 | 可怜（哀矜/怜悯） | khó-liân | `Obras misericord:` 十四哀矜核心动词 |

### 2.2 语法虚词与日常高频词（《生理人语法》叶 `208`–`223`）

| 原件墨迹拼写 | 出现页码 | 拟对汉字 / 语法功能 | 现代台罗参考（Tâi-lô） | 语法例句摘录 |
| --- | :---: | --- | --- | --- |
| `Pēng` / `iă` / `tāng` / `cǎb` / `quîp` | p07 | 並、亦、同、共（及）、及（五联合连词） | pīng / ia̍h / tâng / kap / ki̍p | 作者特注 `quîp` 属文言（*mas para letra que para hablar*） |
| `á` / `hěg` | p07, p09 | 抑（或）、或（析取连词 *aut, ve, vel*） | ah / hi̍k | `tǔ Tiénᶜ chù tōng lǎi á tǔ. hù zòaⁿ têng.` |
| `gě` / `gě gě` | p07, p08, p10 | 个（领属/关系/定语/名词化）；个个（复数全称） | ê (漳 kè/ê) / kè-kè | `Jesus sī tiēn chù gě quiàⁿ`; `gě gě tiǒ lâi cǔn` |
| `Tâng quê` vs `chè gù` | p08 | 同齐（同伴/社会共行）vs 齐聚（物理相聚） | tâng-tsê / tsê-tsū | `hù nǒ lāng tāng quê cǔ têng sǒaⁿ`（同去唐山）vs `chè gù cǔn`（同眠） |
| `têng sǒaⁿ` | p08 | 唐山（中国大陆/闽南原乡） | Tn̂g-suann | 马尼拉华人航海返乡历史实证（*en el mismo nauio*） |
| `zòaⁿ` / `hù zòaⁿ têng` | p07 | 山 / 彼山顶 | suann / hit suann-tíng | 18 世纪用 `z-` 拼写闽南语清擦音 `s-` 之珍贵例证 |
| `gm̌` / `m̌` | p03, p04, p06, p09 | 毋（否定副词） | m̄ | p09 高清页显式保留 DHS 同源拼法 `Tǔ chǔᶜ lǐ gm̌ bǎt lāng.` |
| `chǔᶜ` | p09 | 厝（房屋/家） | tshù | `Tǔ chǔᶜ lǐ`（在厝里 = *estando en casa*） |
| `cûᶜ` / `cūᶜ` | p07, p09 | 去 | khù | `Gùa ě cûᶜ`（我会去）；`shióⁿ zòaⁿ cūᶜ`（上山去） |
| `ây` / `buê` / `tiǒ` | p09 | 爱、欲、著（将来/意愿/义务助动词） | ài / bueh (beh) / tio̍h | `Gùa bǔe chiǒⁿ têng cûᶜ lù lǒ lây`（我欲上顶去汝落来） |
| `chǔn sī` / `tāⁿ sī` | p09 | 存时 / 当时（*Estando* 时间从句标记） | tsûn-sî / tang-sî | `Gùa măy pěⁿ lāng tāⁿ sī gùa tóng sǐa tē liǎm quêng.` |
| `hěc` / `Tiàmᶜ chàyᶜ` / `càⁿ` | p09 | 或 / 岂采（疑抄手 `K→T` 笔误）/ 敢（*Forte / Acaso*） | hi̍k / kiám-tshái / kánn | `Hěc lāng mǔy.`（或人问） |
| `chîn` / `tāu` / `mòaⁿ` / `Pǐn` / `tǎg` | p10 | 尽、透、满、遍、逐（*Totus tota totum* 全称系列） | tsīn / thàu / muá / piàn / ta̍k | `tāu Xît`（透日）、`mòaⁿ těy`（满地）、`Pǐn sīn`（遍身）、`tǎg quě`（逐家） |
| `gǒu těg` / `Gǒu cǒg` | p10 | 五德 / 五谷 | ngóo-tik / ngóo-kok | 传教士文化注记：以「五德」「五谷」表「一切德行」「一切谷种」 |
| `chiǎu guà siǒⁿ` | p10 | 照我想（*Videor*，依我看） | tsiàu guá siūnn | `chiǎu guà siǒⁿ chì chěg gě lāng hò`（照我想这一个人好） |
| `Lù ǔ ... á bǒ?` | p04, p05, p06 | 汝有……有无？（告解核心是非问句） | Lú ū ... á bô? | 贯穿全两版告解手册的标准盘问句架 |

---

## 三、古文字与正字法比较：AUST Tomo 211（约 1716）vs DHS（1620s）

结合 `docs/western_handwriting_experience_base.md`（v0.4）所沉淀的 17 世纪早期 DHS（`01_DHS`）实证规律，与本卷 18 世纪初（约 1716）AUST Tomo 211 逐页核图结果系统对勘如下：

| 比较维度 | 17 世纪早期 DHS（`01_DHS`，约 1620s） | 18 世纪初 AUST Tomo 211（约 1716） | 演化意义与施工警示 |
| --- | --- | --- | --- |
| **版面与语料层** | 四栏词典（西语 L + 汉字 H + 闽南语 M + 官话 R 至第 421 叶），手绘红栏线 | **纯西/拉丁文 + 闽南语罗马字**混合双叶散文手稿，**零汉字栏、零官话栏**（p09 L03 `en el Man darin` 指「官吏」，非官话语料） | 严格遵循 P-04：绝不激活汉字层与官话层 |
| **声母拼写传承** | 18 声母体系：`c/qu`=[k]、`ch`=[ts]、`x`=[dz]、`b/g` 与 `m/ng` 按非鼻化/鼻化互补、声化否定作 `gm̌` | **高度继承核心骨架**：保留 `qu`（`quǐu`, `quěy`, `quêng`）、`ch`（`chù`, `chěy`, `chò`）、`x` 记日母（`xît` 日、`xīn` 人、`xī` 二）、`g-`/`b-`（`gùa` 我、`bò` 母、`bǎt` 捌）以及 DHS 标志性 **`gm̌`**（p09 R06 `gm̌ bǎt lāng`） | 证明 Tomo 211 与 17 世纪多明我会《漳州话语法》/DHS 一脉相承 |
| **18 世纪声母拼写新变** | 极少用 `sh-`，未以 `z-` 拼清擦音 `s-` | 高清页 p07/p09 出现 **`sh-`**（`shéng bò` 圣母，与同页 `sēng bò` 交替；`shióⁿ` 上；`shěy`/`shǐa`）与 **`z-`**（`zòaⁿ` 山、`sîp zī quě` 十字架） | 反映 18 世纪马尼拉西语 *seseo* 音变后抄手用 `z` 拼 `[s]`，以及官话/腭化拼写渗透；**严禁按 DHS 规范化器强改** |
| **上标符号与「`ˡᶜ` 幻影」证伪** | 独立上标：`ᶜ`（送气）、`ⁿ`（鼻化）、`²`（送气+鼻化）、`⁴`/`⁶`（声化韵送气）；调号单独置音节上方 | **3392px 高清像素彻底推翻旧 v3 基线所谓「复合上标 `ˡᶜ`」之说！** 实为标准声调符（降斜 `＼`、升斜 `／`、尖顶 `∧`、凹角 `∨`、平横 `―`）紧邻标准送气上标 **`ᶜ`**（如 `càᶜ`, `còᶜ`, `tiénᶜ`, `chǔᶜ`, `cûᶜ`, `Tiàmᶜ chàyᶜ`）；鼻化亦仍作标准 **`ⁿ`**（`quiàⁿ`, `sáⁿ`, `zòaⁿ`, `pěⁿ`, `chiǒⁿ`, `càⁿ`）；未见 DHS 的 `²`/`⁴`/`⁶` 复合数字标 | 破除旧基线视觉误判：Tomo 211 的送气与鼻化标记仍属正统多明我会 `ᶜ`/`ⁿ` 体系，只是将调号与 `ᶜ` 紧凑并书 |
| **声调符形体系** | 7 调分明：平横 `―`=阳平²、交叉状 `x/≠`=阴入⁷、分叉斜线=阳入⁸、凹角 `∨`=阳去⁶等 | 明显呈现**向五调体系收束与行间简化**的趋势：广泛使用 `´`（升斜）、`` ` ``（降斜）、`^`（尖顶）、`ˇ`（凹角）、`¯`（平横）；入声字多以塞尾 `-t/-c/-g/-p/-b` 配合 `^`/`ˇ`/`´` 表达（如 `hǒc huât`, `bǎt`, `cǎb`, `quîp`, `hěg`, `hěc`, `têt`, `piêt`），**不见 DHS 的交叉状阴入 T06 符形** | **严禁直接套用 DHS `T00–T99` 调码**，须在未来取得全卷高清本后单独建立 Tomo 211 声调符形映射表 |
| **入声塞尾变体** | `-p/-b`、`-t/-r`、`-k/-g/-c` 自由交替（experience base §3.2） | 完全延续同源自由变体：如 p07 R23 `hěg` vs p09 R18 `hěc`（同一词「或」跨页交替 `-g`/`-c`）、`cǎb`（共/及，`-b`）、`quîp`（及，`-p`）、`hǒc`/`tǒc`/`bǎt`/`piêt` | 跨百年仍稳定保持早期多明我会入声塞尾拼写传统 |
| **西语草书与学术缩略语** | 17 世纪草书，高频用 `q̃`/`qᵉ`、`pª`、`mᵗᵉ`、`&ª`、`ut`/`id.`/`L`/`l.`、`V.m.ᵈ`、长 `ſ`、`ç`、`v` 代 `u` | 18 世纪初清晰圆润草书，直接复用全套西拉丁缩略语：`Ver. gra.`/`Ver. gr.`/`V. gr.`、`Vt`、`Vel`（代替 DHS 常见 `l.`）、`&ª`、`Juntamᵗᵉ`、`Verifiqᵉ`、`q̃`、`Vmd.`、`S.ⁿ`、`Serm.ᵒ`、`Mathę.`、`Quęstionem`；仍保留 `hazen`/`diziendo`/`Yglecia`/`Vnas`/`Vnitivas`/`Abiendo` 等黄金世纪末拼写 | 可直接迁移 experience base v0.4 阶段二缩略语与古西语规则 |
| **字形笔误与底本传承痕迹** | 偶见抄写串行或省笔 | p09 发现两处珍贵抄写底本线索：① L18 西语误抄作 `Reliquias` 而对应闽南语为 `chăi pò`（财宝，原底本应为 *Riquezas*）；② R20 误将 `Kiàmᶜ chàyᶜ`（岂采 *kiám-tshái*）首字母 `K` 抄成同页大写 `T` 形 `Tiàmᶜ chàyᶜ` | 印证 Tomo 211（约 1716 Astudillo 抄本）确系转抄自更早的多明我会语法底本 |

---

## 四、数据质量与诚实边界声明

1. **像素硬天花板**：PDF 007（叶 `208`）与 PDF 009（叶 `218`）为 `3392 × 2416` / `3392 × 2408` 原生高清图，逐字与附标转写可靠性极高；PDF 008（叶 `[2]13`）与 PDF 010（叶 `223`）虽为 `1018 × 723` 预览图，但字形阔大清晰，主体可读度在 90% 以上；而 PDF 002–006（教理问答与两版告解手册）在 `1020 × 723` 双叶图中正文仅占中心约 40% 面积且字迹细密，局部墨污/涂抹（如 p02 `R01–R02`、p06 `R04` 粗黑遮挡）与像素粘连处均已如实标注 `[墨迹不明]` 并登记于每页 `unclear_spans`，绝无依据熟知经文倒推补字。
2. **全卷补源建议**：本批 10 页仅属 AUST 官网公开抽样残页（《生理人语法》甚至仅露末段 `208`/`[2]13`/`218`/`223` 四处双叶），未来须向 AUST 申请 `Folletos Tomo 211` 全卷高清数字化文件，并与清大《丛刊七：生理人语法》（西班牙瓦雅德利 APAF 底本）及 Daniele Quaggiotto (2025) 专论系统对勘，方可完成全本定校与 18 世纪闽南语音系重建。
