# 阶段〇（Track A 版本猎手 §16 & Track B 同期遗漏书侦察）调研报告

- **调研日期 / 访问日期**：`2026-12-22`
- **适用工程**：`minnan-spanish-corpus`（本地基准仓：`d:\Codex\2.闽南文史工作区\闽南文献迁移`）
- **作业红线**：**只登记、不替换、不动本地原件 PDF、不触碰 git**；仅检索公开图书馆、机构典藏、开放数据库与公共 API，严禁付费绕过或反爬突破；严格区分「`可开放下载高清` / `在线高清浏览` / `仅题录` / `暂未找到`」，绝不将目录题录冒充已核验下载件。
- **状态口径说明**：
  - `可开放下载高清`：已实测 HTTP 200 并核实开放 PDF/JP2/高分辨率原图直链；
  - `在线高清浏览`：已实测公开浏览页或 IIIF 端点可访问，但仅限在线浏览、局部样页或需浏览器人工访问；
  - `仅题录`：仅查实图书馆馆藏号、学术数据库目录或实体影印出版信息，未取得公开全文影像；
  - `暂未找到`：经多库实查（Internet Archive、Wikimedia Commons、ctext.org、RELiCTA、高校与国家图书馆检索）未发现开放扫描件，或属文献史著录佚失本。

---

## 〇、执行摘要与高优先级可拍板行动清单

本轮对 **Track A（闽方言韵书高清/原刊替代 + 22 源欧洲/马尼拉馆藏官网高清核查）** 与 **Track B（16–19 世纪西班牙语×闽南语同期遗漏典籍全量普查）** 进行了逐源实盘比对与在线 API 核验，形成以下 **6 项最优先可拍板发现**：

| 优先级 | 类别 | 核心发现 | 建议用户拍板动作 |
| :---: | --- | --- | --- |
| **1** | Track A（韵书原刊） | **《續修四庫全書》第0260冊**（Wikimedia Commons 开放下载，4670×6533 px，613 页）**一册同收**清嘉庆二十三年（1818）文林堂朱墨套印本**《彙集雅俗通十五音》**（北大藏本）与清光绪三十一年（1905）石印本**《新鐫彙音妙悟全集》**；另获中国国家图书馆原件**《新鐫彙音妙悟全集》**（1905 黄纸石印本，69 页，含 PDF 与 JP2）及**《建州八音字義便覽》**全 2 册（146 页，国图原刊）开放直链。 | 批准将上述 3 组公开原刊 PDF 纳入本地 `03_考订参考文献/` 作原刊字形核校底本（不覆盖现有 2022 整理本）。 |
| **2** | Track A（本地基线勘误） | 实盘盘点发现 `清代民初閩方言韻書整理及研究叢書/01_韵书/12_《增補彙音妙悟》《拍掌知音》/` 已有《增补汇音妙悟》《拍掌知音》整理及研究 PDF（504 页，62 MB），修正了 `zcode_source_register.md`（2026-11-19 旧档）“《汇音妙悟》暂未在本地库”的过时记录；但本地仍缺清代原刊影印，恰好可由第 1 项国图 1905 原件补齐。 | 确认更新 `zcode_source_register.md` 登记状态。 |
| **3** | Track A（《加訂美全八音》） | 本地《加訂美全八音》整理本实测 533 页仅 `697×1002` px（JPEG2000，标称 150 dpi，小注发糊）。经全网公开库核查，清光绪丙午（1906）福灵堂原刊极罕见，**开放原刊高清扫描`暂未找到`**（仅牛津 van der Loon 遗藏、UC Berkeley、Yale 实体藏本）；但核实到开源电子平话字项目 `only3km/ciklinbekin` 收录《加訂美全八音》对照数据。 | 暂维持本地 PDF 为唯一图像底本，糊损小注保留留疑标记；可批准引入 `ciklinbekin` 仅作读音旁证（绝不以文本反改图像墨迹）。 |
| **4** | Track A（22 源官网高清） | **HAB 沃尔芬比特尔 14 件唐人手稿**（`03–16_HAB_91.2_Extrav_01–14`）官网 `diglib.hab.de/mss/91-2-extrav-{1..14}s/start.htm` **全 14 册 HTTP 200 开放**，且 `max/` 原图（约 285 KB/页）显著高于本地 `1024×824` px（册 01 仅 1.6 MB）；**UB Ms.1027** 官网 BiPaDi 分辨率（`893×1195`）与本地（`873×1189`）基本持平，**无需替换**；**BnF Chinois 9276**（`2605×3705`）与 **Angelica Ms.60**（`1814×2702`）本地已是高清；**AUST Tomo 211** 经 UST IIIF 实测官网确仅公开 **10 页**（与本地完全一致）；**ONB Sin 282-A** 本地仅 `853×1295` px，偏低，待浏览器人工查核 ÖNB Digital 是否有更高清原图。 | 优先批准将 HAB `max/` 列入 Line 3 施工时的糊页定向复核/升级候选；确认 `01_DHS`、`02_UB`、`19_BnF`、`20_Angelica`、`22_AUST` 无需替换。 |
| **5** | Track B（丛刊主线四大遗漏） | 对比《閩南—西班牙歷史文獻叢刊》一至七，本库 22 源**直接缺失 4 部核心同期文献**：① **丛刊五**大英图书馆 `Add. MS 25317`（含约 1617 年 *Bocabulario de la lengua sangleya* + 罗马字 *Doctrina Christiana* + BL 本 *Arte de la lengua Chio Chiu*，其中辞典已有奥地利格拉茨大学 **EMHo 开放数字学术版** `https://gams.uni-graz.at/context:emho`）；② **丛刊四姊妹册**《新刊格物窮理便覽》（1607 Tomás Mayor，奥地利国图 `ONB Alt Mag, B940762`）；③ **1593 汉文《基督教教義》**（*Doctrina Christiana en letra y lengua china*，梵蒂冈图书馆孤本，**准确馆藏号为 `BAV Riserva.V.73`**，非 `Borg. cin. 502`）；④ **丛刊七完整本**《生理人語法》（原件藏西班牙瓦雅德利 **APAF 档案馆**，与本库 22 号源 AUST Tomo 211 10 页残页并非同一原件）。 | 拍板是否将 EMHo 开放数字版纳入同期参照层，并将上述 4 部列入阶段〇/二书目补全与实体/馆藏获取清单。 |
| **6** | Track B（UST 官网新发现） | 通过 UST 数字图书馆 CONTENTdm API 实测，发现马尼拉圣托马斯大学档案馆在 **Tomo 215（DHS 本体）** 之外，还公开了另外两部**本库未收的西班牙—厦门/漳州闽南语手稿辞典**样页与 IIIF 清单：**AUST Libros Tomo 214 Bis**（西汉厦门话罗马字辞典，公开 10 样页）及 **AUST Libros Tomo 216**（汉西厦门话兼收福州话与文言辞典，公开 **20 页 `5898×4178` px 超高清样页**）；另经 RELiCTA 普查确认格拉斯哥大学 **MS Hunter 175 (T.8.7)** 为 1719 年 Bayer 抄录之《漳州话语法》+《生理人词汇》第三见证本。 | 拍板是否登记 AUST Tomo 214 Bis / 216 公开样页与 MS Hunter 175 为延伸比对语料。 |

---

## 一、Track A — 版本猎手（§16）全量侦察

### 1.1 本地既有基线实盘复核（只读实测）

参照 `archive/handovers/20261123_ZCODE_TO_CODEX_韵书转写技术方案.md` 与 `zcode_source_register.md`，本轮对本地磁盘相关 PDF 进行只读页数与内嵌图像像素抽样实测（以正编韵表典型页 `p61` 为准）：

| 类别 | 本地文件 | 页数 | 大小 | 实测内嵌图尺寸 / 标称清晰度 | 基线问题诊断 |
| --- | --- | ---: | ---: | --- | --- |
| 闽东（剥离） | `《加訂美全八音》整理及研究.pdf` | 533 | 127 MB | `697×1002` px（JPEG2000，标称 150 dpi） | **最严重瓶颈**：大字尚可，双行小注发糊，部分字形无法确认 |
| 闽南主组 | `《彙集雅俗通十五音》整理及研究.pdf` | 355 | — | 400 dpi（297 页）/ 300 dpi（12 页） | 系 2022 现代重排“新编本”，**无清代原刻影印页** |
| 闽南参考（已有） | `03_考订参考文献/彙集雅俗通十五音_北京大学图书馆藏本_八册影像合集.pdf` | 748 | 12 MB | `1900×3000` px（~300 dpi） | 已存北大藏本 8 册合集，但原书部分墨迹漫漶、间有残页，宜配清嘉庆朱墨套印高解析见证互校 |
| 闽南主组（已有） | `12_《增補彙音妙悟》《拍掌知音》/《增补汇音妙悟》《拍掌知音》整理及研究.pdf` | 504 | 62 MB | `1656×2664` px（页面大尺寸，~72 pt/in） | **基线更新**：此前 `zcode_source_register.md` 记“本地缺卷”，现整理本已入库，但仍**缺清代原刊/石印影印本** |
| 潮州（剥离） | `《潮聲十七音》整理及研究.pdf` | 319 | 123 MB | `1299×2010` px（标称 300 dpi 为主） | 小注笔画偏紧，多数可读、个别需放大 |
| 潮州（剥离） | `《潮聲十五音》整理及研究.pdf` | 314 | 128 MB | `1732×2684` px（300/400 dpi 混合） | 可读性良好，缺民国初年原石印本 |
| 闽北（剥离） | `《建州八音字義便覽》整理及研究.pdf` | 310 | 73 MB | `1315×2098` px（标称 300 dpi） | 2022 现代重排本，缺清代原刊影印 |

---

### 1.2 六部重点闽方言韵书外部高清晰度 / 原刊本猎寻登记表

| 目标书目 | 检得来源文献名 | 版本 / 馆藏号 | 准确网址（URL） | 访问日期 | 核实状态 | 评估与使用建议 |
| --- | --- | --- | --- | --- | --- | --- |
| **a. 《加訂美全八音》**（1906 福州 鍾德明，闽东语） | 《加訂美全八音》四卷（福灵堂原刊本） | 清光绪丙午（1906）福灵堂藏板线装本；实体藏于牛津大学（Piet van der Loon 遗藏，题“Rarissimus! 1906”）、UC Berkeley C.V. Starr East Asian Library、Yale University Library | 公开检索线索（Serica 书志记录，非下载页）：`https://serica.blog/`（经 WorldCat/馆藏目录复核） | 2026-12-22 | **暂未找到**（开放扫描） / **仅题录**（海外实体藏本） | Internet Archive、Wikimedia Commons、ctext.org 均实测 0 命中。此书原刊存世极稀。 |
| **a. 《加訂美全八音》** | 《明清以來方言文獻集成》第五辑 / 《〈加訂美全八音〉整理及研究》（李春晓编著，马重奇主编） | 中国社会科学出版社 2023 年版（丛书本）；实体商业出版，无开放全文 | 社科文库题录：`https://www.sklib.cn/`（受版权保护） | 2026-12-22 | **仅题录** | 本地已有 2023 整理本 150 dpi PDF，未见高于 150 dpi 之合法开放电子版。 |
| **a. 《加訂美全八音》**（辅助电子对照） | `only3km/ciklinbekin`（平话字电子化音表项目） | 开源 GitHub 仓库（含《戚林八音校注》及《加訂美全八音》1906 音系对照数据） | `https://github.com/only3km/ciklinbekin` | 2026-12-22 | **在线高清浏览**（纯文本开源对照，非原书影像） | **不可替代图像底本**，但可用于核验 150 dpi 糊损小注中的平话字罗马音与同音字候选项。 |
| **b. 《彙集雅俗通十五音》**（1818 漳州 謝秀嵐；⚠️ 严禁混入 1916 潮州同名《擊木知音》） | **《續修四庫全書》第0260冊**（内收《彙集雅俗通十五音》八卷） | 影印北京大学图书馆藏**清嘉庆二十三年（1818）文林堂刻朱墨套印本**（同册并收《新鐫彙音妙悟全集》）；613 页，4670×6533 px，42.2 MB | `https://commons.wikimedia.org/wiki/File:%E7%BA%8C%E4%BF%AE%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E7%AC%AC0260%E5%86%8A.pdf` | 2026-12-22 | **可开放下载高清** | **首推增补**！单页像素高达 `4670×6533`，为权威古籍影印汇编，可与本地北大 8 册合集互勘。 |
| **b. 《彙集雅俗通十五音》** | 《彙集雅俗通十五音》（一）至（八） | （清）谢秀岚撰；北京大学图书馆藏本（CADAL 扫描），Internet Archive `02077330.cn`–`02077337.cn` 共 8 册 | 册一：`https://archive.org/details/02077330.cn`（至册八：`https://archive.org/details/02077337.cn`） | 2026-12-22 | **可开放下载高清** | 与本地 `03_考订参考文献/` 北大 8 册影像合集同源；可用于核验本地合集有无漏页或压缩折损。 |
| **b. 《彙集雅俗通十五音》** | 《彙集雅俗通十五音》（ctext 古籍影像版） | 同上（北京大学图书馆藏本，CADAL 扫描，`res=1566`，附图文检索与维基文本） | `https://ctext.org/library.pl?if=gb&res=1566` | 2026-12-22 | **在线高清浏览** | 实测 HTTP 200；适合快速按字检索原书页位。 |
| **b. 《彙集雅俗通十五音》**（备用数位库） | `thothit/ngeesiokthong`（漳州版十五音数位库） | TongUanLab 同源维护（整理方注明现仅出文读音、系多源参校） | `https://github.com/thothit/ngeesiokthong` | 2026-12-22 | **在线高清浏览**（结构化数据，备用） | 已登记于 `zcode_source_register.md`，仅作辅助检索，不代替原书。 |
| **c. 《彙音妙悟》**（1800 泉州南安 黃謙） | **《新鐫彙音妙悟全集》**（中国国家图书馆“中华古籍资源库”原件） | （清）黄谦辑，**清光绪三十一年（1905）石印本**，黄纸本，书签题《增補彙音妙悟》；国图编号 `NLC892-312002085627-327837`；全 69 页，1047×1335 px，31.4 MB | Wikimedia Commons：`https://commons.wikimedia.org/wiki/File:NLC892-312002085627-327837_%E6%96%B0%E9%90%AB%E5%BD%99%E9%9F%B3%E5%A6%99%E6%82%9F%E5%85%A8%E9%9B%86.pdf`<br>Internet Archive 镜像（含 PDF + JP2）：`https://archive.org/details/nlc-892-312002085627-327837` | 2026-12-22 | **可开放下载高清** | **首推下载补齐**！双镜像实测 HTTP 200，原色黄纸石印本，彻底解决本地仅有整理本而无清代原件的缺口。 |
| **c. 《彙音妙悟》** | **《續修四庫全書》第0260冊**（内收《新鐫彙音妙悟全集》） | 影印国家图书馆分馆藏**清光绪三十一年（1905）萃英大一统书局石印本**；4670×6533 px | `https://commons.wikimedia.org/wiki/File:%E7%BA%8C%E4%BF%AE%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E7%AC%AC0260%E5%86%8A.pdf` | 2026-12-22 | **可开放下载高清** | 与上条 NLC 原件互为高解析对照本。 |
| **c. 《彙音妙悟》** | 《詳註彙音妙悟》（1903 福州集新堂刊本）/ 洪惟仁编《泉州方言韻書三種》（武陵版） | 中研院史语所善本特藏 / 台湾地区图书馆实体馆藏 | 仅学术目录与论文引用（如樋口靖・村上之伸 2003，本地 `03_考订参考文献/` 已存） | 2026-12-22 | **仅题录** | 供后续版本源流考订（嘉庆五年原刻→道光/光绪薰园本→石印本）对照。 |
| **d1. 《建州八音字義便覽》**（1795 林端材，闽北建瓯话） | **《建州八音字義便覽》第1冊、第2冊**（中国国家图书馆“中华古籍资源库”原件） | （清）林端材撰；国图编号 `NLC892-312002105020-312647`（第 1 册，79 页，941×1379 px，62.3 MB）及 `NLC892-312002105020-312648`（第 2 册，67 页，827×1379 px，52.7 MB） | 第 1 册：`https://commons.wikimedia.org/wiki/File:NLC892-312002105020-312647_%E5%BB%BA%E5%B7%9E%E5%85%AB%E9%9F%B3%E5%AD%97%E7%BE%A9%E4%BE%BF%E8%A6%BD_%E7%AC%AC1%E5%86%8A.pdf`<br>第 2 册：`https://commons.wikimedia.org/wiki/File:NLC892-312002105020-312648_%E5%BB%BA%E5%B7%9E%E5%85%AB%E9%9F%B3%E5%AD%97%E7%BE%A9%E4%BE%BF%E8%A6%BD_%E7%AC%AC2%E5%86%8A.pdf` | 2026-12-22 | **可开放下载高清** | **重要收获**！清代原刊完整 2 册全影印，可用于复核本地 2022 整理本（300 dpi）中被径改字形与 `⊙`/`○` 符号。 |
| **d2. 《潮聲十五音》**（1913 张世珍，潮州话） | 《潮聲十五音》四卷（民国二年汕头图书报石印社 / 上海印刷局石印本） | 收入国家图书馆出版社实体影印丛书；北大、国图等实体馆藏 | Archive.org / Wikimedia Commons / ctext 实测均 0 命中 | 2026-12-22 | **暂未找到**（开放扫描） / **仅题录**（实体影印） | 本地 2022 整理本正文约 300–400 dpi（实测 `1732×2684` px），尚无更清晰开放原刊替代。 |
| **d3. 《潮聲十七音》**（姚弗如，民国潮州话） | 《潮聲十七音》（民国原刊 / 2022 整理本） | 民国澄海/潮汕原刊本；2022 社科版整理本（Google Books 仅片段） | Archive.org / Wikimedia Commons / ctext 实测均 0 命中 | 2026-12-22 | **暂未找到**（开放扫描） / **仅题录** | 本地 2022 整理本以 300 dpi 为主（实测 `1299×2010` px），暂未发现高于 300 dpi 之公开原刊扫描。 |

> **防混警语（再次强调）**：《彙集雅俗通十五音》在清代—民初存在两个音系完全不同的同名书：① **清嘉庆二十三年（1818）漳州谢秀岚撰**（漳浦/漳州音系，属本库闽南主组）；② **民国五年（1916）潮州江夏懋亭氏撰《彙集雅俗通十五音全本》**（即《擊木知音》，潮汕音系，已物理剥离至非闽南子目录）。上表 b 项登记的《续修四库全书》第 0260 册、Archive.org `02077330.cn`–`02077337.cn`、ctext `res=1566` 均已核实责任者为**（清）谢秀岚**，确属漳州本。

---

### 1.3 项目 22 源馆藏官网高清与 IIIF 可用性核查表

本表将项目 22 份本地 PDF（只读实测典型页 `p11` 像素）与各原件收藏机构官方数字化平台进行逐一比对：

| 源 ID（本地） | 文献与准确馆藏号 | 本地规格（实测） | 官方公开数字化 URL / IIIF 端点 | 访问日期 | 官方状态与分辨率实测 | 版本替换评估 |
| --- | --- | --- | --- | --- | --- | --- |
| `01_DHS_Hispanico_Sinicum` | 《西班牙—华语辞典》*Dictionario Hispánico Sinicum*；马尼拉圣托马斯大学档案馆 **AUST Libros Tomo 215**（目录题 *Vocabulario Español-Chino con caracteres chinos*） | 1,140 页，427.7 MB，`2413×3462` px | 浏览页：`https://digilib.ust.edu.ph/digital/collection/arclibros/id/672`<br>IIIF：`https://digilib.ust.edu.ph/iiif/info/arclibros/672/manifest.json` | 2026-12-22 | **在线高清浏览**（仅 10 页样页，`870×1284` px；官网明注 *still incomplete*） | **绝不替换**：本地 1,140 页全本像素约为官网样页的 3 倍且完整。 |
| `02_UB_Ms1027` | 《漳州话语法》*Arte de la lengua chio chiu*（c. 1620–1621）；巴塞罗那大学图书馆 **UB CRAI Fons Antic Ms. 1027** | 122 页，89.8 MB，`873×1189` px | 浏览页：`https://bipadi.ub.edu/digital/collection/manuscrits/id/29744`<br>IIIF：`https://bipadi.ub.edu/iiif/info/manuscrits/29744/manifest.json`<br>书目：`https://cercabib.ub.edu/discovery/search?query=lds10,contains,b2135810*&vid=34CSUC_UB:VU1` | 2026-12-22 | **可开放下载高清**（公有领域，HTTP 200，全 **122 canvases**，样页 `893×1195`–`927×1209` px） | **无需整本替换**：官网与本地同源且分辨率基本一致；留作官方权威永久链接与局部复核入口。 |
| `03`–`16_HAB_91.2_Extrav_01`–`14` | 《菲律宾唐人手稿》14 件；德国沃尔芬比特尔奥古斯特公爵图书馆 **HAB Cod. Guelf. 91.2 Extrav. (1)–(14)**（含第 12 件《佛郎机化人话簿》等） | 14 册共 461 页；实测册 01 仅 1.6 MB（`1024×824` px），册 13 仅 16.8 MB（`1024×1200` px） | 全部 14 册直链（实测均 HTTP 200）：`https://diglib.hab.de/mss/91-2-extrav-1s/start.htm` 至 `https://diglib.hab.de/mss/91-2-extrav-14s/start.htm`<br>手稿编目库：`https://diglib.hab.de/?db=mss&list=ms&id=91-2-extrav-1`<br>全清原图示例：`https://diglib.hab.de/mss/91-2-extrav-1s/max/00001.jpg`（实测 285 KB/页） | 2026-12-22 | **可开放下载高清**（全 14 册均有 `max/` 高清原图及整册下载功能；旧式 WDB 框架，未公开 IIIF manifest） | **高度建议复核/备选升级**：本地 14 册普遍被压缩至约 `1024` 像素宽，文件极小；进入 Line 3 施工前建议向用户申请按需核对或补采 HAB `max/` 原图。 |
| `17_BNE_MSS6040_Mingxin` | 《明心宝鉴》*Beng Sim Po Cam*（高母羡 Juan Cobo 译，c. 1590–1592）；西班牙国家图书馆 **BNE MSS/6040** | 315 页，207.9 MB，`1418×1909` px | BDH 浏览页：`https://bdh-rd.bne.es/viewer.vm?id=0000058860`<br>BDH 著录页：`https://bdh.bne.es/bnesearch/detalle/bdh0000058860` | 2026-12-22 | **在线高清浏览**（公有领域，官网支持浏览器直接下载整本 PDF；自动化脚本访问返回 HTTP 403，未做绕过） | **暂无需替换**：本地 207.9 MB 清晰度优良；如遇极细草书难页，可由人工通过浏览器对照 BDH 原图。 |
| `18_BNE_R33396_Shilu` | 《无极天主正教真传实录》*Bian zhengjiao zhenchuan shilu*（高母羡 1593 马尼拉木刻孤本）；西班牙国家图书馆 **BNE R/33396** | 164 页，40.2 MB，`1517×2094` px | BDH 浏览页：`https://bdh-rd.bne.es/viewer.vm?id=0000165702`<br>BDH 著录页：`https://bdh.bne.es/bnesearch/detalle/2532052` | 2026-12-22 | **在线高清浏览**（公有领域，官网支持浏览器直接下载 PDF；自动化脚本 HTTP 403） | **暂无需替换**：本地 `1517×2094` px 对木刻大字已清晰；留作官网核验入口。 |
| `19_BnF_Chinois9276_Paris` | 《华语—西班牙语辞典》巴黎平行本 *Dictionarium Sino-Hispanicum*（Pedro Chirino, 1604）；法国国家图书馆 **BnF Département des Manuscrits, Chinois 9276** | 178 页，83.5 MB，**`2605×3705` px** | RELiCTA 权威著录：`https://www.relicta.org/detail.php?idrelicta=19952`<br>BnF 检索入口：`https://gallica.bnf.fr/`（本轮 SRU API 返回 HTTP 403 限流，未核到直连 `ark:/12148/`） | 2026-12-22 | **仅题录**（就公开直链而言；待浏览器人工查核 Gallica ARK） | **无需替换**：本地已是 `2605×3705` 超高清原色扫描。 |
| `20_Angelica_Ms60_DSH` | 《华语—西班牙语辞典》罗马本 *Dictionarium Sino-Hispanicum*（Pedro Chirino, 1604）；罗马安吉利卡图书馆 **Biblioteca Angelica, Ms. Ital.-lat. N. 60**（83 ff.） | 169 页，110.0 MB，**`1814×2702` px** | RELiCTA 著录：`https://www.relicta.org/detail.php?idrelicta=12422`<br>意大利全国手稿目录入口：Manus Online (`https://manus.iccu.sbn.it/`) / Internet Culturale (`https://www.internetculturale.it/`) | 2026-12-22 | **仅题录**（未发现公开开放直链 IIIF/PDF 下载） | **无需替换**：本地已是 `1814×2702` 高清扫描。 |
| `21_ONB_Sin282A` | 《新刊僚氏正教便览》*Memorial de la vida christiana en lengua china*（Domingo de Nieva, 1606 马尼拉宾那度 Pedro de Vera 刊）；奥地利国家图书馆 **ÖNB Sin. 282 / Sin 282-A** | 580 页，186.5 MB，**`853×1295` px** | ÖNB 数字门户入口：`https://digital.onb.ac.at/` 及 `https://search.onb.ac.at/`（本轮查询触及人机校验“Making sure you're not a bot”，依红线立即停止，未绕过） | 2026-12-22 | **在线高清浏览**（据学术文献确认 ÖNB 已数字化；具体高分辨率直链待用户在可见浏览器中自行复核） | **建议优先人工查核**：本地 `853×1295` 像素偏窄，若 ÖNB Digital 提供 >2000 px 原图或 IIIF，进入 Line 8 施工前值得考虑替换或定向复核。 |
| `22_AUST_Tomo211_fragments` | 《漳州话天主教教理问答 / 生理人语法序注》残页（*Cathecismo christiano sinico en lengua chinchea*, c. 1716–1720）；马尼拉圣托马斯大学档案馆 **AUST Folletos Tomo 211** | 10 页，1.0 MB，`1018×723` px | 浏览页：`https://digilib.ust.edu.ph/digital/collection/arcfolletos/id/2564`<br>IIIF：`https://digilib.ust.edu.ph/iiif/info/arcfolletos/2564/manifest.json` | 2026-12-22 | **在线高清浏览**（实测 IIIF 确仅 **10 canvases**，`1020×723` px；官网明注 *still incomplete*） | **证实无公开全本**：本地 10 页已涵盖 UST 官网全部公开页位；完整本须另行联系 AUST 或参照出版物（并与 APAF 丛刊七严格区分）。 |

---

## 二、Track B — 同期遗漏书侦察（16–19 世纪西班牙语 × 闽南语 / 马尼拉道明会 / 生理人语料）

对比本库现有 22 源（`literature/source22_actual_mapping.json`）与 `docs/BIBLIOGRAPHY.md`，结合台湾清华大学出版社《閩南—西班牙歷史文獻叢刊》一至七、Piet van der Loon（1966/67）《马尼拉摇篮本》、Henning Klöter（2011）、奥地利格拉茨大学 EMHo 项目、马尼拉 UST 数字档案 API 与鲁汶大学 **RELiCTA**（1500–1800 传教士语言学文献全库，实测闽南语类共 16 条独立著录）的交叉普查，现将**本库尚未收入**的同期文献按优先级分为四档登记：

### 2.1 P0 级：丛刊主线直接缺件与最核心同期马尼拉闽南语典籍（4 部）

| # | 文献名（中/西） | 年代与作者 | 馆藏机构与准确馆藏号 | 数字化 / 出版 URL | 访问日期 | 获取状态 | 与本库语料之核心关联 |
| :---: | --- | --- | --- | --- | --- | --- | --- |
| **B01** | **《漳州話詞彙與語法》**（*Vocabulary & Grammar Chin-Cheu*）合卷，内含三件核心文献：<br>① ***Bocabulario de la lengua sangleya por las letraz de el A.B.C.***（222 叶）<br>② 罗马字闽南语 ***Doctrina Christiana***<br>③ ***Arte de la Lengua Chio Chiu***（BL 本，23 叶） | 约 1617–1620s；匿名马尼拉道明会士（旧题常涉 Domingo de Nieva / Melchor Manzano，学界现多认集体编纂） | 英国**大英图书馆（British Library）**，**`Add. MS 25317`** | ① **格拉茨大学 EMHo 开放数字学术版**：`https://gams.uni-graz.at/context:emho`<br>② Zenodo 语料介绍：`https://zenodo.org/records/16023787`<br>③ **丛刊五**（清大出版社 2023-12，ISBN 978-626-97249-5-6）：`https://thup.site.nthu.edu.tw/p/406-1210-261618,r10563.php?Lang=zh-tw`<br>④ RELiCTA 著录：`https://www.relicta.org/detail.php?idrelicta=12566`（词汇）、`12464`（语法）、`17589`（Klaproth 关联） | 2026-12-22 | **在线高清浏览**（EMHo 数字学术版 HTTP 200 开放取用）；大英图书馆原卷影印及丛刊五为 **仅题录** | **头号遗漏**！① *Bocabulario* 与本库 Line 1（DHS）同为 17 世纪初马尼拉西—闽双语辞典双璧，可做直接同期音系/词汇互证；② BL 本 *Arte* 是本库 Line 2（`02_UB_Ms1027`）的现存唯一 17 世纪平行写本，可用于校勘语法条文异文。 |
| **B02** | **《新刊格物窮理便覽》**（又作《新刊格物窮理錄》，*Símbolo de la fe, en lengua y letra China*） | **1607 年**，马尼拉宾那度（Binondo）华裔教徒 Pedro de Vera 刊印；西班牙道明会士 **Tomás Mayor**（高梅奥/托马斯·迈尔）改编自 Luis de Granada《信仰宝鉴》 | 奥地利国家图书馆（ÖNB），**`ONB B ZALT, Alt Mag, B940762`** | ① **丛刊四姊妹册**（清大出版社 2022-12，ISBN 978-626-96325-6-5）：`https://thup.site.nthu.edu.tw/p/406-1210-243477,r10563.php?Lang=zh-tw`<br>② ÖNB 门户：`https://digital.onb.ac.at/`（待浏览器人工查核 `B940762` 开放状态） | 2026-12-22 | **仅题录**（丛刊四已影印出版，开放全本扫描待核） | **丛刊四直接缺件**！与本库 `21_ONB_Sin282A`（1606 Nieva《新刊僚氏正教便览》，同藏 ÖNB、同为 Pedro de Vera 刊印、同源 Luis de Granada）及 `18_BNE_R33396`（1593 Cobo《真传实录》）构成马尼拉早期汉文/闽南语摇篮本铁三角。 |
| **B03** | **《基督教教義》**（*Doctrina Christiana en letra y lengua china*） | **约 1593 年**（van der Loon 考订现存印本约刊于 1605 年，源出 1593 稿）；马尼拉涧内（Parián）华人刻工 **Keng Yong（耿永）** 木刻；道明会士 **Juan Cobo（高母羡）** 与 **Miguel de Benavides（本纳维德斯）** 编 | 梵蒂冈宗座图书馆（Biblioteca Apostolica Vaticana），孤本馆藏号 **`BAV Riserva.V.73`**（⚠️ **勘误**：并非 `Borg. cin. 502`！） | ① DigiVatLib 主站：`https://digi.vatlib.it/`（实测 `Stamp.Riserva.V.73` 与 `MSS_Borg.cin.502` 均 HTTP 404，尚未见开放浏览）<br>② 学术考订：van der Loon (1966/67) *Asia Major* 12–13；Jesús Gayo Aragón (1951) UST 影印研究本 | 2026-12-22 | **仅题录**（无公开高清扫描；⚠️ Archive.org 上的 1593 *Doctrina Christiana* 为**西—塔加洛语本**，非汉文闽南语本，严禁混同） | 已知**最早马尼拉闽南语/汉文木刻教理摇篮本**，保存大量 16 世纪末闽南白话宗教用语与译音汉字，是研究 Line 4/5/8 早期闽南基督教词汇演变的起点。 |
| **B04** | **《生理人語法》**（*Arte Sangley* / *Arte de lengua China*）完整本 | 18 世纪（现存 18 世纪最完整、篇幅最长的西班牙语闽南语语法手稿；RELiCTA 12583 另著录同馆 1620 年本，需比对是否为同卷或同系） | 西班牙瓦雅德利（Valladolid）**菲律宾奥古斯丁教区档案馆（APAF**, *Archivo de la Provincia Agustiniana de Filipinas*） | ① **丛刊七**（清大出版社 2025-12，ISBN 978-626-92564-2-6）：`https://thup.site.nthu.edu.tw/p/406-1210-301960,r10563.php?Lang=zh-tw`<br>② RELiCTA 著录参考：`https://www.relicta.org/detail.php?idrelicta=12583` | 2026-12-22 | **仅题录**（2025-12 刚由清大出版社出版，无公开电子扫描） | **关键馆藏辨析**：本库 22 号源仅是马尼拉 `AUST Folletos Tomo 211` 的 10 页公开残页（1716–1720 教理问答 + 语法序注），而丛刊七《生理人語法》完整本系西班牙 APAF 藏卷（含声调发音、词性语法、短句对译及末页漳州话拼音《信经》），对跨世纪追踪 17→18 世纪漳州音演变极关键。 |

---

### 2.2 P1 级：已定位存世之欧美/马尼拉档案手稿与早期印本（4 部）

| # | 文献名 | 年代与作者 | 馆藏机构与馆藏号 | 数字化 / 出版 URL | 访问日期 | 获取状态 | 学术关联与价值 |
| :---: | --- | --- | --- | --- | --- | --- | --- |
| **B05** | ***Vocabulario Español-Chino del dialecto de Emuy con letras romanas***（厦门方言罗马字西汉辞典） | 17 世纪或 19 世纪（目录注 *17th or 19th cent.*）；匿名道明会士 | 马尼拉圣托马斯大学档案馆 **AUST Libros Tomo 214 Bis**（RELiCTA 记 `Ms. t.214`） | 浏览页：`https://digilib.ust.edu.ph/digital/collection/arclibros/id/1117`<br>IIIF：`https://digilib.ust.edu.ph/iiif/info/arclibros/1117/manifest.json`<br>RELiCTA：`https://www.relicta.org/detail.php?idrelicta=12399`、`12818` | 2026-12-22 | **在线高清浏览**（实测官网公开 **10 页样页**，`938×1338` px；全本 **仅题录**） | 与本库 Line 1（DHS, Tomo 215）紧邻典藏于 AUST 同柜，反映早期西—闽辞典由漳州腔向厦门（Emuy）腔过渡或平行编纂的传统。 |
| **B06** | ***Vocabulario Chino-Español del dialecto de Emuy con algunas palabras del de Focheu, y de la lengua llamada literaria***（厦门话为主、兼收福州话与文言之汉西辞典） | 17–19 世纪；匿名传教士 | 马尼拉圣托马斯大学档案馆 **AUST Libros Tomo 216** | 浏览页：`https://digilib.ust.edu.ph/digital/collection/arclibros/id/2633`<br>IIIF：`https://digilib.ust.edu.ph/iiif/info/arclibros/2633/manifest.json` | 2026-12-22 | **在线高清浏览**（实测官网公开 **20 页超高清样页**，达 **`5898×4178` px**；全本 **仅题录**） | **本轮实测新发现**！与 Line 6/7（巴黎/罗马汉西辞典）同为“汉→西”检索方向且带汉字，并跨方言标注厦门、福州与文言读法，样页清晰度极高。 |
| **B07** | ***Conlectio Liturgiae aliorumque sacrorum opusculorum lingua Chin cheo seu una cum Grammatica & Lexico eius linguae*** | **1719 年**抄本；德国汉学先驱 **T. S. Bayer（巴耶尔）** 据马尼拉传教士原稿抄录 | 英国苏格兰格拉斯哥大学亨特图书馆 **University of Glasgow, Special Collections, `MS Hunter 175 (T.8.7)`** | 格拉斯哥大学特藏检索入口：`https://www.gla.ac.uk/myglasgow/archivespecialcollections/` | 2026-12-22 | **仅题录** | 收录生理人祷文、*Arte de la lengua Chio Chiu* 及未竟本 *Bocabulario de lengua sangleya*，构成巴塞罗那（UB Ms.1027）与伦敦（BL Add.25317）之外的**第三欧洲抄本见证**。 |
| **B08** | ***Museum Sinicum in quo sinicae linguae et litteraturae ratio explicatur***（2 卷） | **1730 年**圣彼得堡印行；**Theophilus Siegfried Bayer** | 欧洲多馆藏初版（圣彼得堡、格拉斯哥亨特藏书等）；卷一含 *Grammatica linguae Chincheo* | 参见周振鹤编《中欧语言接触的先声》（2018）石崎博志专文；Google Books / 欧洲公版库有扫描（本轮 GB API 限流 429，未直连核实单页直链） | 2026-12-22 | **仅题录**（公版古籍，后续可补核直接 PDF 链） | 欧洲最早公开铅印出版的**漳州话（Chincheo）拉丁语语法**，直接承接 17 世纪马尼拉西班牙道明会《漳州话语法》传统。 |

---

### 2.3 P2 级：同期跨语种/跨时期重要参照典籍（严守语种与时代边界）

以下文献虽非 17 世纪纯闽南语—西班牙语核心正本，但属同一传教士谱系或重要旁证参照（**严禁混入 17 世纪闽南语底层字面校改**）：

| # | 文献名 | 年代与作者 | 馆藏 / 来源 | URL | 访问日期 | 状态 | 边界说明 |
| :---: | --- | --- | --- | --- | --- | --- | --- |
| **B09** | ***Vocabulario de letra China con la explicacion Castellana*** | 约 **1643 年**；道明会士 **Francisco Díaz（迪亚斯）**，活动于马尼拉及福建福安、漳州月港 | 柏林国立图书馆（SBB）、克拉科夫雅盖隆图书馆、牛津博德利、莱顿大学等多抄本 | 柏林国立图书馆与 RELiCTA 相关记录（`https://www.relicta.org/`） | 2026-12-22 | **仅题录** | 主体为明末官话（兼带福建/闽语接触痕迹），为西班牙道明会同一词典传统的官话姊妹巨著，适于对比声调记法与释义体例。 |
| **B10** | ***Arte de la lengua Mandarina*** | 1682 完稿，**1703 年**广州刊；道明会士 **Francisco Varo（万济国）** | 欧洲各大善本馆（BnF、BNE 等） | 国际汉学通行出版物与影印研究本（Coblin & Levi 2000） | 2026-12-22 | **仅题录** | 现存最早印行官话语法，承袭马尼拉—福建道明会传教语言学框架，适于对照 Line 2 语法术语与五声标调法。 |
| **B11** | ***Doctrina Christiana, en lengua española y tagala*** | **1593 年**马尼拉圣加百列教堂刊；Juan de Plasencia | 美国国会图书馆（Library of Congress） | `https://archive.org/details/doctrinachristia16119gut` | 2026-12-22 | **可开放下载高清** | **非闽南语**（系西语—塔加洛语本），仅作 1593 年马尼拉摇篮本印刷史参照，**严禁与 BAV `Riserva.V.73` 汉文闽南语本混淆**。 |
| **B12** | **Samuel Dyer, *A Vocabulary of the Hok-këen Dialect as Spoken in the County of Tshëang-tshew*** | **1838 年**（马六甲印行）；戴德生岳父、伦敦会传教士 **Samuel Dyer（台约尔）** | 日本 CiNii 著录 `BD19320465` 等 | `https://ci.nii.ac.jp/ncid/BD19320465` | 2026-12-22 | **仅题录** | 19 世纪早期**漳州话**英汉词汇（早于厦门腔 Douglas 1873），紧接 Medhurst 1832（本地已存），对漳州音系历时演变具高旁证价值。 |
| **B13** | **Elihu Doty, *Anglo-Chinese Manual with Romanized Colloquial in the Amoy Dialect*** | **1853 年**（广州印行）；美国归正会传教士 **Elihu Doty（罗啻）** | 欧美高校特藏 | Archive.org 本轮实测未检得直接全本 | 2026-12-22 | **暂未找到**（开放扫描） / **仅题录** | 最早成体系的厦门话白话字（POJ）手册之一，与本库已登记之 Medhurst 1832 / Douglas 1873 / Macgowan 1883 / Campbell 1913 衔接。 |

---

### 2.4 P3 级：文献史著录但现存未定位 / 佚失手稿（备忘防空跑）

经 RELiCTA 数据库实测（`https://www.relicta.org/results.php?language[]=Min%20Nan%20Chinese`）核出以下 6 部见载于早期修会书目（如 Streit *Bibliotheca Missionum* 等）但目前**未定位原件（Unlocalized document）**之西班牙语—闽南语手稿，列此备忘以避免后续重复徒劳检索开放扫描件：

| RELiCTA ID | 文献题名 | 著录作者与时代 | RELiCTA 链接 | 访问日期 | 状态 |
| :---: | --- | --- | --- | --- | --- |
| `15644` | *Arte y vocabulario de la lengua china* | Martín de Rada, O.S.A.（1550s，奥古斯丁会） | `https://www.relicta.org/detail.php?idrelicta=15644` | 2026-12-22 | **暂未找到**（佚失/未定位） |
| `14877` | *Gramática chinchea* | Victorio Riccio, O.P.（17 世纪，曾活跃于厦门/马尼拉与郑成功交涉） | `https://www.relicta.org/detail.php?idrelicta=14877` | 2026-12-22 | **暂未找到**（佚失/未定位） |
| `14878` | *Cabecillas, o léxico del dialecto de Emuy, o del mandarin* | Magino Ventallol, O.P.（17 世纪，道明会） | `https://www.relicta.org/detail.php?idrelicta=14878` | 2026-12-22 | **暂未找到**（佚失/未定位） |
| `18917` | *Dictionario de la lengua Chincheo que contiene los vocablos tambien simples que comuestos, con los caracteres y peculiares a questo dialecto, segun lorden del alfabeto espanol y las cinco tonadas chineses* | 匿名（详标漳泉方言汉字与“中国五声”） | `https://www.relicta.org/detail.php?idrelicta=18917` | 2026-12-22 | **暂未找到**（未定位） |
| `17886` | *Grámatica española-china del dialecto de Amoy* | Francisco Márquez, O.P.（年代未详，道明会） | `https://www.relicta.org/detail.php?idrelicta=17886` | 2026-12-22 | **暂未找到**（未定位） |
| `19088` | *Diccionario español-chino del dialecto de Emuy* | Francisco Giner Giner（年代未详） | `https://www.relicta.org/detail.php?idrelicta=19088` | 2026-12-22 | **暂未找到**（未定位） |

> 另注：1630 年代西班牙北台湾（鸡笼/淡水）道明会士 **Jacinto Esquivel**、**Angelo Cocchi**、**Bartolomé Martínez** 及福建教区 **Juan Bautista Morales** 等人虽留有重要史料、书信与原住民语/官话文献，但目前尚无明确存世的独立闽南语语法或双语辞书手稿可替代上述核心列表。

---

## 三、待用户拍板事项汇总（不擅自替换或下载）

依《全项目总施工方案》（`docs/MASTER_EXECUTION_PLAN_20261222.md`）红灯权责，以下四项需请用户裁示后再执行任何下载或入库动作：

1. **韵书原刊增补（建议批准，全部合法公开下载）**：是否允许下载并归档至本地 `清代民初閩方言韻書整理及研究叢書/03_考订参考文献/`（不覆盖任何现有整理本）：
   - 《續修四庫全書》第 0260 冊（同含 1818 朱墨套印《彙集雅俗通十五音》+ 1905 石印《新鐫彙音妙悟全集》，4670×6533 px）；
   - 国图原件《新鐫彙音妙悟全集》（1905 黄纸石印本，69 页，31.4 MB）；
   - 国图原件《建州八音字義便覽》全 2 册（146 页，115 MB）。
2. **22 源高清复核策略（建议批准）**：
   - 对 **HAB 沃尔芬比特尔 14 件唐人手稿**（本地仅 ~1024 px 宽），批准在启动 Line 3 前按需下载 `diglib.hab.de/mss/91-2-extrav-{1..14}s/max/` 原图作比对或版本替换评审；
   - 请用户在可见浏览器中抽检 **ÖNB `Sin 282-A`**（本地仅 `853×1295` px）及 **`B940762`**（《新刊格物窮理便覽》），确认奥地利国家图书馆当前是否提供更高清公开图像。
3. **同期遗漏书纳入范围（请裁定优先级）**：
   - 是否将格拉茨大学 **EMHo 数字学术版**（BL `Add. MS 25317` *Bocabulario de la lengua sangleya*）登记为阶段一/二正式同期参照入口；
   - 是否将 **丛刊四《新刊格物窮理便覽》**、**丛刊五《漳州話詞彙與語法》**、**丛刊七《生理人語法》**、**BAV `Riserva.V.73` 1593 汉文《基督教教義》** 及 **AUST Tomo 214 Bis / 216** 正式列入后续扩展采购/馆际调阅规划。
4. **基线文档刷新**：批准同步修正 `zcode_source_register.md` 中“《汇音妙悟》暂未在本地库”的旧记述，并补充 `only3km/ciklinbekin` 为《加訂美全八音》纯文本辅助参照入口。
