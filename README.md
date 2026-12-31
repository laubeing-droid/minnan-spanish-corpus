# minnan-spanish-corpus · 早期闽南—西班牙双语历史文献语料库

[简体中文](README.md) | [English](README.en.md) | [Español](README.es.md)

本库整理 **1592–1838 年**早期闽南语与西班牙语、拉丁语、明清官话及早期英语接触历史文献，现已完成 **19 部典籍全量封存（5,753 物理页、107,308 条可检索记录，含 1593 年梵蒂冈孤本 `B03`《基督教教义》）** 与 **Items 1–16 宏大发布（Grand Release）**。全库坚持外交原稿零改动封存与非破坏性 **Wave 8A+8B Overlay 精修层（339 条高清视觉复核补丁）** 分离架构，提供开箱即读的 **[19 部人类直接阅读版 Markdown（`reading_editions/`）](reading_editions/README.md)**，并建成八大规范结构栏目分类法、物理隔离的 **17 世纪西/拉→现代白话中文派生译注层（52,304 条）**、**4 项计量语言学实证审计**、**4 大专题历史数据库**、**全库检索引擎 v2**、**零外部 CDN 本地离线研究工作台**、**CLDF 1.2 + TEI P5 XML 国际开放科学数据包**与 **5 篇可投稿学术论文**。

**一键直达**：**[19 部人类直接阅读版 `.md`（`reading_editions/`）](reading_editions/README.md)** · [总交付清单 2026-12-27（Items 1–16 SHA-256）](docs/DELIVERABLES_MASTER_CATALOG_20261227.md) · [底本总清单 2026-12-26（SHA-256）](docs/DELIVERABLES_MASTER_CATALOG_20261226.md) · [全库索引](corpus_index/CORPUS_INDEX_README.md) · [Wave 8A+8B 精修报告（339 补丁）](docs/qa_cross_audit/WAVE8_REFINEMENT_REPORT.md) · [八大规范栏目分类法](docs/qa_cross_audit/SECTION_TYPE_TAXONOMY.md) · [白话派生译注层](derived_layers/spanish_latin_zh_glosses/README.md) · [学术对勘版](docs/comparative_editions/) · [实证审计（AUDIT_01–04）](docs/empirical_audits/) · [专题数据库（DB_01–04）](docs/thematic_databases/) · [学术论文（PAPER_01–05）](docs/papers/) · [投稿包（DOCX/LaTeX）](docs/papers/submission_packages/) · [CLDF 1.2](exports/cldf/README.md) · [TEI P5 XML](exports/tei/README.md)
**核心参考**：[方法论](docs/METHODOLOGY.md) · [数据字典](docs/DATA_SCHEMA.md) · [22源总目](docs/SOURCES.md) · [校对手册](docs/COLLATION_GUIDE.md) · [扩展书目 REF-INDEX_08](docs/bibliography_indices/REF-INDEX_08_EXT_B02_B08_B09_B10_B12.md) · [实际意义](docs/SIGNIFICANCE.md) · [历史背景](docs/HISTORICAL_BACKGROUND.md) · [项目历史](docs/PROJECT_HISTORY.md) · [使用方法](docs/USAGE.md) · [更新日志](CHANGELOG.md)
**治理与方法**：[范围与局限声明](docs/SCOPE_AND_LIMITS.md) · [四账制度](docs/LEDGERS.md) · [声调几何图鉴](docs/TONE_MARKS.md) · [工程经验教训](docs/LESSONS.md) · [RSI 记录（2026-12-27 · Items 1–16 闭环）](docs/rsi_records/RSI-20261227-01_ITEMS1_16_MEGA_ZERG_CLOSURE.md) · [RSI 记录（2026-12-26）](docs/rsi_records/RSI-20261226-01_MEGA_SWARM_AND_CROSS_AUDIT.md) · [门禁修订协议](docs/GATE_AMENDMENT_PROTOCOL.md) · [入门书目](docs/BIBLIOGRAPHY.md) · [术语表](docs/GLOSSARY.md) · [贡献指南](CONTRIBUTING.md)
**Agent 检索与引用**：[使用入口 / Agent guide](docs/AGENT_GUIDE.md) · [方法论姊妹库：《一种闽南文史的未来》](https://github.com/laubeing-droid/minnan-historiography-book)
**接手史档**：完整移交边界与历史导出说明见 [`literature/00–04_*.md`](literature/00_从这里开始.md)（迁移原始件，未改写）

---

## 0. 快速导航：仓库全景文件树 & 19 部典籍一键直达

> **想直接用肉眼通读每一部古籍转写？** 请直接打开顶层目录 **[`reading_editions/`](reading_editions/README.md)**（19 部按年代排序的 Markdown 阅读版，共 `9.70 MB`，GitHub / VS Code / Obsidian 点开即读）。
> **想跑脚本、做批量检索或校验哈希？** 原始封存机读底本（`.jsonl` / `.json`）位于 `literature/workspace_*/`。

### 0.1 仓库全景文件树（Visual Repository File Tree）

```text
minnan-spanish-corpus/
├── reading_editions/                     # 【人类直接阅读版】19 部古籍按年代排列的 Markdown（点开即读！）
│   ├── README.md                         #   19 书阅读版总目（年代、馆藏、页数、记录数、底本对照）
│   ├── 01_1592_明心宝鉴_Mingxin_Baojian.md
│   ├── 02_1593_B03_基督教教义_Doctrina_Christiana.md   # ★ 第 19 部：1593 梵蒂冈孤本 BAV Riserva V.73
│   ├── ...                               #   （03–18 按年代顺排）
│   └── 19_1838_B12_戴尔漳州话词汇_Dyer_1838.md
│
├── literature/
│   ├── workspace_m2_dhs834/              # 【机器封存底本】DHS 西班牙—华语辞典（1,103 页 blind_read_p*.json + v2 M4）
│   ├── workspace_p2_*/                   # 【机器封存底本】Phase 2 核心 8 书（明心宝鉴/实录/便览/罗马本/巴黎本/UB/HAB/Tomo211）
│   ├── workspace_ext_*/                  # 【机器封存底本】扩展 10 书（含 B03 基督教教义 / B02 格物 / B05-B12）
│   └── tools/                            # 【确定性工具链】build_reading_editions.py / corpus_search.py / 离线工作台 / 导出器
│
├── docs/
│   ├── papers/                           # 【5 篇可投稿学术论文】PAPER_01–05.md + 审稿审计（reviews/）
│   │   └── submission_packages/          # 【出版级投稿包】三线表 Word (.docx) + XeLaTeX (.tex/.bib)
│   ├── empirical_audits/                 # 【4 项计量语言学实证审计】AUDIT_01–04（.md + .json）
│   ├── thematic_databases/               # 【4 大专题历史数据库】DB_01–04（含 17,896 词头多表 .xlsx 辞典）
│   ├── comparative_editions/             # 【3 部学术对勘版】Angelica×BnF / Díaz 双抄本 / 马尼拉三部曲
│   ├── qa_cross_audit/                   # 【Wave 8A+8B 精校层】wave8_overlay_patches.jsonl（339 补丁）+ 八大栏目分类法
│   └── bibliography_indices/             # 【学术书目索引】REF-INDEX_01–08
│
├── derived_layers/
│   └── spanish_latin_zh_glosses/         # 【物理隔离白话译注层】12 册西/拉文献 52,304 条现代白话中文导读
│
├── exports/
│   ├── cldf/                             # 【国际开放科学 CLDF 1.2】90,408 词形 / 6 语种 / sources.bib
│   └── tei/                              # 【国际开放科学 TEI P5 XML】19 份标准 XML（内嵌 Wave 8 校勘装置）
│
├── corpus_index/                         # 全库只读索引清单（corpus_manifest.json）
└── tests/                                # 全套自动化单测（含 test_reading_editions.py）
```

### 0.2 19 部典籍一键直达表（人类阅读版 `.md` × 机器封存底本 `.jsonl`）

| # | 年代 | 典籍名称 | 馆藏索书号 | 页数 | 【人类直接阅读版 `.md`】 | 【机器封存底本 `.jsonl` / `.json`】 |
| :---: | :---: | --- | --- | ---: | --- | --- |
| 01 | c. 1592 | 《明心宝鉴》汉西对译 | BNE MSS/6040 | 315 | [01_明心宝鉴.md](reading_editions/01_1592_明心宝鉴_Mingxin_Baojian.md) | [diplomatic_17_BNE_MSS6040.jsonl](literature/workspace_p2_cobo_mingxin/diplomatic_17_BNE_MSS6040.jsonl) |
| 02 | **1593** | **《基督教教义》（`B03` 新入库）** | **BAV Riserva V.73** | **62** | **[02_B03_基督教教义.md](reading_editions/02_1593_B03_基督教教义_Doctrina_Christiana.md)** | **[B03_Doctrina_1593_full.jsonl](literature/workspace_ext_b03_doctrina1593/B03_Doctrina_1593_full.jsonl)** |
| 03 | 1593 | 《无极天主正教真传实录》 | BNE R/33396 | 164 | [03_真传实录.md](reading_editions/03_1593_无极天主正教真传实录_Shilu.md) | [diplomatic_18_BNE_R33396.jsonl](literature/workspace_p2_cobo_shilu/diplomatic_18_BNE_R33396.jsonl) |
| 04 | 1604 | 《华语—西班牙语辞典》（罗马本） | Angelica Ms. 60 | 169 | [04_罗马安杰利卡辞典.md](reading_editions/04_1604_罗马安杰利卡辞典_Angelica_Ms60.md) | [workspace_p2_angelica60/](literature/workspace_p2_angelica60/) |
| 05 | 1604 | 《华语—西班牙语辞典》（巴黎本） | BnF Chinois 9276 | 178 | [05_巴黎国家图书馆辞典.md](reading_editions/05_1604_巴黎国家图书馆辞典_BnF_Chinois9276.md) | [workspace_p2_bnf9276/](literature/workspace_p2_bnf9276/) |
| 06 | 1606 | 《新刊僚氏正教便览》 | ÖNB Sin 282-A | 559 | [06_正教便览.md](reading_editions/06_1606_新刊僚氏正教便览_Bianlan.md) | [diplomatic_21_ONB_Sin282A_131DA152.jsonl](literature/workspace_p2_onb_bianlan/diplomatic_21_ONB_Sin282A_131DA152.jsonl) |
| 07 | 1607 | 《新刊格物穷理便览》（`B02`） | ÖNB 101.F.7281 | 677 | [07_B02_格物穷理便览.md](reading_editions/07_1607_B02_新刊格物穷理便览_Gewu.md) | [diplomatic_B02_ONB_101F7281_677p.jsonl](literature/workspace_ext_b02_gewu/diplomatic_B02_ONB_101F7281_677p.jsonl) |
| 08 | c. 1620 | 《漳州话语法》（巴塞罗那本） | UB Ms. 1027 | 122 | [08_巴塞罗那闽南语语法.md](reading_editions/08_1620_巴塞罗那闽南语语法_UB_Ms1027.md) | [workspace_p2_ub1027/](literature/workspace_p2_ub1027/) |
| 09 | c. 1626 | 《西班牙—华语辞典》（DHS） | AUST Tomo 215 | 1,103 | [09_西班牙华语辞典_DHS.md](reading_editions/09_1626_西班牙华语辞典_DHS.md) | [workspace_m2_dhs834/](literature/workspace_m2_dhs834/) |
| 10 | c. 1600s | 《沃尔芬比特尔唐人手稿》14 册 | HAB 91.2 Extrav 01–14 | 461 | [10_HAB唐人手稿14册.md](reading_editions/10_1600s_沃尔芬比特尔唐人手稿14册_HAB_14vols.md) | [workspace_p2_hab/](literature/workspace_p2_hab/) |
| 11 | 1643 | 《迪亚斯官话辞典》（莱顿本 `B09`） | Leiden Acad. 229 | 251 | [11_B09_迪亚斯莱顿本.md](reading_editions/11_1643_B09_迪亚斯官话辞典_莱顿本_Diaz_Leiden.md) | [diplomatic_B09_Diaz_1643_Leiden_251p.jsonl](literature/workspace_ext_b09_diaz_leiden/diplomatic_B09_Diaz_1643_Leiden_251p.jsonl) |
| 12 | 1643 | 《迪亚斯官话辞典》（柏林本 `B09`） | SBB Ms. Sin. 13 | 612 | [12_B09_迪亚斯柏林本.md](reading_editions/12_1643_B09_迪亚斯官话辞典_柏林本_Diaz_SBB.md) | [diplomatic_B09_Diaz_1643_SBB_612p.jsonl](literature/workspace_ext_b09_diaz_sbb/diplomatic_B09_Diaz_1643_SBB_612p.jsonl) |
| 13 | 1703 | 《华语官话语法》（万济国 `B10`） | Canton 1703 Print | 147 | [13_B10_万济国官话语法.md](reading_editions/13_1703_B10_万济国官话语法_Varo_1703.md) | [diplomatic_B10_Varo_1703_147p.jsonl](literature/workspace_ext_b10_varo1703/diplomatic_B10_Varo_1703_147p.jsonl) |
| 14 | c. 1716 | 《马尼拉闽南语语法与教理残本》 | AUST Tomo 211 | 10 | [14_马尼拉闽南语语法残本.md](reading_editions/14_1716_马尼拉闽南语语法残本_AUST_Tomo211.md) | [workspace_p2_aust211/](literature/workspace_p2_aust211/) |
| 15 | 17–19c | 《厦门话西汉辞典样页》（`B05`） | AUST Tomo 214 Bis | 10 | [15_B05_厦门话西汉辞典样页.md](reading_editions/15_1700s_B05_厦门话西汉辞典样页_AUST_Tomo214Bis.md) | [diplomatic_B05_AUST_Tomo214Bis_10p.jsonl](literature/workspace_ext_b05_aust214bis/diplomatic_B05_AUST_Tomo214Bis_10p.jsonl) |
| 16 | 17–19c | 《闽粤汉西辞典样页》（`B06`） | AUST Tomo 216 | 20 | [16_B06_闽粤汉西辞典样页.md](reading_editions/16_1700s_B06_闽粤汉西辞典样页_AUST_Tomo216.md) | [diplomatic_B06_AUST_Tomo216_20p.jsonl](literature/workspace_ext_b06_aust216/diplomatic_B06_AUST_Tomo216_20p.jsonl) |
| 17 | 1730 | 《中国博物志》卷一（拜尔 `B08`） | St. Petersburg 1730 v1 | 402 | [17_B08_拜尔博物志卷一.md](reading_editions/17_1730_B08_拜尔中国博物志_卷一_Bayer_v1.md) | [diplomatic_B08_Bayer_1730_v1_402p.jsonl](literature/workspace_ext_b08_bayer1730/diplomatic_B08_Bayer_1730_v1_402p.jsonl) |
| 18 | 1730 | 《中国博物志》卷二（拜尔 `B08`） | St. Petersburg 1730 v2 | 410 | [18_B08_拜尔博物志卷二.md](reading_editions/18_1730_B08_拜尔中国博物志_卷二_Bayer_v2.md) | [diplomatic_B08_Bayer_1730_v2_410p.jsonl](literature/workspace_ext_b08_bayer1730/diplomatic_B08_Bayer_1730_v2_410p.jsonl) |
| 19 | 1838 | 《漳州话词汇与声调论》（戴尔 `B12`） | Malacca 1838 Print | 81 | [19_B12_戴尔漳州话词汇.md](reading_editions/19_1838_B12_戴尔漳州话词汇_Dyer_1838.md) | [diplomatic_B12_Dyer_1838_81p.jsonl](literature/workspace_ext_b12_dyer1838/diplomatic_B12_Dyer_1838_81p.jsonl) |

> **合计**：**19 部封存典籍** · **5,753 物理页** · **107,308 条记录**（可运行 `python -X utf8 literature/tools/build_reading_editions.py` 随时从封存底本确定性重算全部 19 份 `.md` 阅读版）。

---

## 1. 研究什么

明末至清中叶（1592–1838 年），马尼拉多明我会传教士及后续欧洲汉学家在与闽南语华人（Sangleys）及明清官话社群的接触中，留下了辞书、语法、教理问答、汉西译著、拉丁汉学专著与民间契约书信。这批材料是重建早期漳州系闽南语、明清官话语音与中西文化交流史的一手证据。

本库包含 **Phase 1–2 核心 22 份来源 PDF（9 条书组线，9 部主典籍）** 与 **Wave 5/6 + B03 扩展典籍（10 部，1593–1838）**，共计 **19 部封存典籍、5,753 物理页**（完整 SHA-256、字符数与 QA 差异率总账见 [总交付清单](docs/DELIVERABLES_MASTER_CATALOG_20261226.md) 与 [`B03_SEAL_RECEIPT.md`](literature/workspace_ext_b03_doctrina1593/B03_SEAL_RECEIPT.md)）：

### 1.1 核心 22 源书组线（Phase 1–2，1592–c.1720）

| 书组线 | 文献 | 馆藏号 | 封存页数 / 原PDF页位 |
| --- | --- | --- | ---: |
| 1 | 《西班牙—华语辞典》*Dictionario Hispánico Sinicum* | UST（马尼拉圣托马斯大学档案馆） | 1,103 / 1,140 |
| 2 | 《漳州话语法》*Arte de la Lengua Chio Chiu* | UB Ms. 1027 | 122 / 122 |
| 3 | 《菲律宾唐人手稿》第 1–14 册 | HAB 91.2 Extrav 01–14 | 461 / 461 |
| 4 | 《明心宝鉴》汉西对译（高母羡 Juan Cobo） | BNE MSS/6040 | 315 / 315 |
| 5 | 《无极天主正教真传实录》 | BNE R/33396 | 164 / 164 |
| 6 | 《华语西班牙语辞典》巴黎平行本 | BnF Chinois 9276 | 178 / 178 |
| 7 | 《华语西班牙语辞典》罗马本 | Biblioteca Angelica Ms. 60 | 169 / 169 |
| 8 | 《新刊僚氏正教便览》 | ÖNB Sin 282-A (`131DA152`) | 559 / 580 |
| 9 | 《漳州话天主教教理问答 / 生理人语法》残页 | AUST Tomo 211 | 10 / 10 |

### 1.2 扩展典籍（10 部，1593–1838，合计 2,672 页）

| 书目编号 | 文献 | 年代 | 语种范围 | 封存页数 |
| --- | --- | ---: | --- | ---: |
| `B03_BAV_RiservaV73_1593` | 《基督教教义》*Doctrina Christiana en letra y lengua China* (Manila: Keng Yong, BAV Riserva V.73) | 1593 | 闽—汉—西 | 62 |
| `B02_ONB_101F7281` | 《新刊格物穷理便览》*Símbolo de la fe* (Tomás Mayor, ÖNB) | 1607 | 汉—闽—西 | 677 |
| `B05_AUST_Tomo214Bis` | *Vocabulario Español-Chino del dialecto de Emuy* (AUST Tomo 214 Bis) | 17–19c | 西—闽 | 10 |
| `B06_AUST_Tomo216` | *Vocabulario Chino-Español del dialecto de Emuy* (AUST Tomo 216) | 17–19c | 闽—西 | 20 |
| `B08_Bayer_1730_v1` | *Museum Sinicum*, Vol. 1 (T. S. Bayer, St. Petersburg) | 1730 | 拉丁—汉—闽 | 402 |
| `B08_Bayer_1730_v2` | *Museum Sinicum*, Vol. 2 (T. S. Bayer, St. Petersburg) | 1730 | 拉丁—汉—闽 | 410 |
| `B09_Diaz_1643_Leiden` | *Vocabulario de letra China* (Francisco Díaz, Leiden Acad. 229) | 1643 | 官话—西 | 251 |
| `B09_Diaz_1643_SBB` | *Vocabulario de letra China* (Francisco Díaz, Berlin SBB) | 1643 | 官话—西—拉丁 | 612 |
| `B10_Varo_1703` | *Arte de la lengua Mandarina* (Francisco Varo, Canton) | 1703 | 西—官话 | 147 |
| `B12_Dyer_1838` | *Vocabulary of the Hok-këèn Dialect & Treatise on Tones* (S. Dyer) | 1838 | 英—闽 | 81 |

## 2. 研究方法与工程方法（摘要）

整理首先要区分页面上实际写了什么，以及后来怎样解释它。M2 的纯视觉盲读协议（v3.1）要求转写者依据页面图像记录字面，不用现代音韵知识改写原稿。历史初稿和参考辅助阅读稿也保留在库中，但不能追认为独立盲读成果。

DHS 四栏分别记录西班牙语词头（L）、汉字（H）、闽南语原稿音写（M）和官话对音（R）。原稿栏与历史拟音、现代教育部台罗等派生内容分层保存。确定性引擎使转换过程可以重复检查，却不能单独证明读法或历史音值正确；这些判断仍需原图和文献依据。DHS 的栏式也不能直接套用于其他体裁。

每页盲读记录用 SHA-256 登记封存，`architect_gatekeeper.py` 检查其所覆盖的正字法、声调代码与完整性条件。该文件按项目规定不可修改。Phase 2、Wave 5/6 扩展典籍与 Wave 10–14 学术工程采用**零视觉预筛 + 短命分片（≤25p）+ 独立视觉盲抽 QA + 六环零视觉内部交叉审计 + 非破坏性 Wave 8A+8B Overlay 精修层（339 条）+ 独立发布前防漂移 QA**（详见 [RSI-20261226-01](docs/rsi_records/RSI-20261226-01_MEGA_SWARM_AND_CROSS_AUDIT.md) 与 [RSI-20261227-01](docs/rsi_records/RSI-20261227-01_ITEMS1_16_MEGA_ZERG_CLOSURE.md)）：原始外交 JSONL 与冻结 DHS 文件保持零改动，所有高清复核修订、栏目归一、白话派生译注与 DHS v2 M4 / `APPROVED_LOCKED` 声调解码均以独立只读派生层挂载。具体流程见[方法论](docs/METHODOLOGY.md)，字段含义见[数据字典](docs/DATA_SCHEMA.md)。

## 2.5 Items 1–16 宏大发布（Grand Release）核心成果总览

在 18 部封存典籍（`5,691` 物理页、`106,756` 条记录）底座之上，Waves 10–14 完成了涵盖高质量校勘、可读性译注、计量实证、专题数据库、研究软件、开放科学导出与学术论著的 **Items 1–16 全量交付**（完整文件字节数与 SHA-256 见 [总交付清单 2026-12-27](docs/DELIVERABLES_MASTER_CATALOG_20261227.md)）：

- **Wave 8A+8B 高清视觉精修覆层（339 补丁）**：[`docs/qa_cross_audit/wave8_overlay_patches.jsonl`](docs/qa_cross_audit/wave8_overlay_patches.jsonl) 封存 **`339`** 条高清复核补丁（`158 CORRECTED` / `126 VERIFIED_VARIANT` / `55 VERIFIED_ILLEGIBLE`，覆盖 `18` 源、`342` 条挂载记录），两轮独立盲视觉 QA 均达 `12/12`（`100%`）一致，原稿与冻结 DHS 改动 `0` 字节。
- **八大规范 `section_type` 分类法与 DHS v2 M4 / 声调解码挂载**：[`docs/qa_cross_audit/SECTION_TYPE_TAXONOMY.md`](docs/qa_cross_audit/SECTION_TYPE_TAXONOMY.md) 将全库 **`268`** 个原始栏目标签零遗漏归一为 **8 大规范栏目**；`corpus_search.py` 同步只读挂载 DHS v2 M4（**`3,957`** 条匹配、`44` 条人工裁定）与 `APPROVED_LOCKED` 七声声调解码（**`20,373`** 条记录、`7,854` 条官话 R 栏解码，零 `UST.md` 泄露）。
- **物理隔离的 17 世纪西/拉→现代白话中文派生译注层**：[`derived_layers/spanish_latin_zh_glosses/`](derived_layers/spanish_latin_zh_glosses/README.md) 覆盖 12 册西/拉文献 **`52,304`** 条记录（`3,334` 个策展词根 + `150` 条领域短语，四级置信标尺，`78.72%` 语义/汉字锚定覆盖，`100%` 白话导读，`raw_western` 原墨逐字不动）。
- **扩展典籍学术书目总索引 `REF-INDEX_08`**：[`docs/bibliography_indices/REF-INDEX_08_EXT_B02_B08_B09_B10_B12.md`](docs/bibliography_indices/REF-INDEX_08_EXT_B02_B08_B09_B10_B12.md) 收录针对 `B02`/`B08`/`B09`/`B10`/`B12` 的 **`29`** 份本地已验真 OA PDF（本地 gitignored 保管）与 **`30`** 条结构化书目著录。
- **4 项计量语言学实证审计（`docs/empirical_audits/AUDIT_01..04`）**：[`AUDIT_01`](docs/empirical_audits/AUDIT_01_VAN_DER_LOON_MANILA_TRILOGY.md)（龙彼得马尼拉三部曲实证）、[`AUDIT_02`](docs/empirical_audits/AUDIT_02_GRAMMARS_LINEAGE_AND_KLOTER.md)（语法系谱与韩可龙假说）、[`AUDIT_03`](docs/empirical_audits/AUDIT_03_HISTORICAL_PHONOLOGY_QUANTITATIVE.md)（1604–1838 音韵与 1620 活连读变调计量实证）与 [`AUDIT_04`](docs/empirical_audits/AUDIT_04_EARLY_HOKKIEN_SYNTAX_FUNCTION_WORDS.md)（早期闽南语虚词与句法演变），经 `QA_W11` 独立 5 门禁直验 `923/923` 条磁盘原典引文（`50→0` 漂移清零）。
- **4 大专题历史数据库（`docs/thematic_databases/DB_01..04`）**：[`DB_01`](docs/thematic_databases/DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.md)（跨 8 书 **`17,896`** 词头历时闽南语大辞典，含多表 `.xlsx`/`.csv`/`.jsonl`）、[`DB_02`](docs/thematic_databases/DB_02_MANILA_TRILOGY_SOUND_MATRIX.md)（马尼拉三部曲 `290` 簇/`6,009` 见西闽对音矩阵）、[`DB_03`](docs/thematic_databases/DB_03_MANDARIN_VS_HOKKIEN_1593_1730.md)（`3,436` 字官话×闽南语平行库）与 [`DB_04`](docs/thematic_databases/DB_04_MANILA_CHINESE_MARITIME_FOLKLIFE_MEDICINE.md)（`2,051` 条明末马尼拉海商物价、妈祖巫俗、多族群社会与《经验方》史料选集），经 `QA_W12` 直验 `62/62` 引文（`1→0` 清零）。
- **全库检索引擎 v2**：`literature/tools/corpus_search.py` 升级支持 `--hanzi-fuzzy`（`hanzi_variants.py` **`910`** 组/`1,943` 字繁简异体折叠）、`--tailo`（现代台罗/POJ 模糊检索 17 世纪西式拼写）、`--with-gloss`（挂载白话派生译注）、`--section`（8 规范栏目筛选）及 `--export-xlsx` / `--export-bibtex` / `--export-chicago` 出版级导出（`24/24` 单测全绿）。
- **零外部 CDN 本地离线研究工作台**：`python literature/tools/corpus_workbench_server.py` 一键启动纯 Python 标准库回环 Web 应用（`127.0.0.1`、0 外链 CDN、0 仓内 `.db`），集成三向检索、339 覆层浏览器、纯内联 SVG 200 年音韵/句法看板与本地高清原图查看器（`10/10` HTTP 单测全绿）。
- **国际开放科学标准数据包**：确定性导出器 `literature/tools/export_cldf_tei.py` 自动同步全部 `339` 条覆层，产出 **CLDF 1.2**（[`exports/cldf/`](exports/cldf/README.md)，**`90,408`** 词形、`33,378` 概念、`6` 历史语种）、**TEI P5 XML**（[`exports/tei/`](exports/tei/README.md)，**`19`** 份有效 XML、`11,893,635` 字节，内嵌 `<app type="wave8-overlay">` 校勘装置）及 [`CITATION.cff`](CITATION.cff) / [`.zenodo.json`](.zenodo.json)（`7/7` 单测全绿）。
- **5 篇可投稿学术论文与独立审稿审计**：[`docs/papers/`](docs/papers/) 收录 `PAPER_01`（马尼拉三部曲音译与对音）、`PAPER_02`（Díaz 1643 双抄本 5,733 字系谱）、`PAPER_03`（罗马本×巴黎本平行锚定）、`PAPER_04`（1604–1838 声调、正字法与句法演变）与 `PAPER_05`（大规模历史文献蜂群工程方法论与 RSI 同步），附独立多视角同行评审与数值核验报告 [`PEER_REVIEW_AUDIT_20261227.md`](docs/papers/PEER_REVIEW_AUDIT_20261227.md)。

## 3. 为什么整理这些文献

这批材料能帮助研究者对勘早期漳州系闽南语的字形与记音，也能用于研究马尼拉华人社会、中西翻译和天主教汉文献的印刷传播。例如，《明心宝鉴》汉西对译是已知最早的汉籍西译，辞书和民间文书则提供了不同场景中的语言记录。具体结论需要结合各书的编纂背景和版本来判断。

本项目还希望借这些材料探索怎样开展“闽南计算生成式文史”研究：先确定来源和研究范围，再提出问题，识别值得解释的历史现象，通过比较检验解释，最后由研究者作出判断。校字和语料整理是其中的重要基础，却不能代替整个研究过程。目前已有的文献整理成果与仍待验证的方法目标，分别说明在[研究意义](docs/SIGNIFICANCE.md)中。

## 4. 仓库导览

| 路径 | 内容 |
| --- | --- |
| `reading_editions/` | **19 部历史典籍人类直接阅读版 Markdown（`.md`）**与按年代总目 [`reading_editions/README.md`](reading_editions/README.md)（共 5,753 页、107,308 条、9.70 MB，非破坏性标注 Wave 8 精校与白话导读） |
| `corpus_index/` | 全库只读索引清单 `corpus_manifest.json`（`schema_version 2.0.0`，18 书 / 5,691 页 / 106,756 条 / 339 覆层 / DHS M4 & 声调解码）与 `CORPUS_INDEX_README.md` |
| `docs/DELIVERABLES_MASTER_CATALOG_20261227.md` | Wave 10–14 Items 1–16 全部交付物实测字节数与 SHA-256 总账（衔接 [`2026-12-26`](docs/DELIVERABLES_MASTER_CATALOG_20261226.md) 18 书底本总账） |
| `docs/qa_cross_audit/` | Wave 7 六环雷达（`LOOP1`–`LOOP6`）、ÖNB 21 页定位器、Wave 8A+8B 精修补丁 `wave8_overlay_patches.jsonl`（339 条）、精修报告及八大规范栏目分类法 `section_type_taxonomy.json`（268 标签） |
| `derived_layers/spanish_latin_zh_glosses/` | 物理隔离的 17–18 世纪西/拉→现代白话中文派生译注层（12 册、52,304 条、3,334 词根、零原稿污染） |
| `docs/bibliography_indices/` | 全库核心及扩展典籍学术书目总索引（含 `REF-INDEX_08` 覆盖 B02/B08/B09/B10/B12：`29` 本地 OA PDF + `30` 书目著录） |
| `docs/comparative_editions/` | Wave 9 三部学术对勘版（Angelica × BnF、Díaz 1643 莱顿 × 柏林、马尼拉三部曲音译图谱，各含 `.md` + `.json`） |
| `docs/empirical_audits/` | Wave 11 四项计量语言学实证审计（`AUDIT_01`–`AUDIT_04`，各含 `.json` + `.md`，`923/923` 原典引文核验） |
| `docs/thematic_databases/` | Wave 12 四大专题历史数据库（`DB_01` 17,896 词头跨 8 书 `.xlsx` 辞典、`DB_02` 290 簇对音矩阵、`DB_03` 3,436 字官闽平行库、`DB_04` 2,051 条明末社会史选集） |
| `docs/papers/` | Wave 14 五篇可投稿学术论文（`PAPER_01`–`PAPER_05.md`）与多视角同行评审及数值核验报告 `PEER_REVIEW_AUDIT_20261227.md` |
| `exports/cldf/` · `exports/tei/` | 国际开放科学标准导出包：CLDF 1.2 Wordlist（90,408 词形 / 6 语种）与 TEI P5 XML（19 份标准 XML，含 Wave 8 校勘装置），配套根目录 `CITATION.cff` 与 `.zenodo.json` |
| `literature/workspace_m1_dhs306/` | Line 1 辞典 835–1140 段封盘语料（5,762 条主卷 + 14 批次包 + 台账） |
| `literature/workspace_m2_dhs834/` | 辞典 0030–0834 段盲读封存件、SHA-256 清单、非辞典页登记、人工校对队列与 v2 M4 派生层 |
| `literature/workspace_p2_*` · `literature/workspace_ext_*` | Phase 2 核心 7 书与 Wave 5/6 扩展 10 书的封存外交 JSONL、分片件与交付摘要 |
| `literature/baseline_all22_extracted/` | 22 源全基线初稿（732 份 md 工作稿） |
| `literature/historical_dhs/` · `literature/ledgers/` | 辞典全书初稿正文、未决字形台账 |
| `literature/tools/` | 确定性工具链：检索引擎 v2 `corpus_search.py` + `hanzi_variants.py`、零 CDN 离线工作台 `corpus_workbench_server.py` + `workbench_ui/`、白话译注构建器 `build_derived_glosses.py` + `western_zh_lexicon.py`、CLDF/TEI 导出器 `export_cldf_tei.py`、预筛分片器 `p2_page_prescreen.py` 等 |
| `architect_gatekeeper.py` | 首席架构师不可改验收门禁 |
| `.zcode/workflow-drafts/` | 盲读施工协议实录（工作流脚本） |
| `archive/` | 历史档案：历代交接书、构架宪章、Codex/ZCode 时代回执与审计、试点产物、构建脚本（清单见 [archive/README.md](archive/README.md)） |
| `literature/source22_actual_mapping.json` 等 | 源清单、完整性校验、移交与技能索引等元数据 |

> 注：源 PDF 与页面扫描切图**不在库中**（版权），本地另行保管；语料坐标以 PDF 页号为准。

## 5. 从哪里开始使用

如果只想阅读、检索或引用材料，可以先看[总交付清单 2026-12-27](docs/DELIVERABLES_MASTER_CATALOG_20261227.md)、[使用方法](docs/USAGE.md)和[Agent 检索与引用指南](docs/AGENT_GUIDE.md)。

### 5.1 全库检索引擎 v2、白话译注与出版级导出（`corpus_search.py`）

`literature/tools/corpus_search.py`（v2）为零膨胀、L12 合规的只读检索引擎，默认开启繁简异体字折叠（`--hanzi-fuzzy`，`910` 组 / `1,943` 字，可用 `--exact` 关闭），支持现代台罗/POJ 模糊查古拼（`--tailo`）、规范栏目筛选（`--section`）、白话派生译注按需挂载（`--with-gloss`）、自动挂载全部 `339` 条 Wave 8A+8B 覆层与 DHS M4 / 声调解码，并支持直接导出 `.xlsx`、BibTeX 与 Chicago 脚注：

```bash
# 重建全库只读索引清单（18 部书 / 5,691 页 / 106,756 条 / 339 条 Overlay / DHS M4 & 声调解码）
python literature/tools/corpus_search.py --build

# 可选：构建本地 SQLite FTS5 加速缓存（位于 corpus_index/.cache/，不入库）
python literature/tools/corpus_search.py --build --build-cache

# 繁简异体模糊检索 / 现代台罗查古拼 / 挂载现代白话译注 / 规范栏目筛选
python literature/tools/corpus_search.py --hanzi 妈祖 --hanzi-fuzzy
python literature/tools/corpus_search.py --tailo khit --year-range 1592-1650
python literature/tools/corpus_search.py --gloss Dios --source 17_BNE_MSS6040 --with-gloss
python literature/tools/corpus_search.py --hanzi 蝙蝠蜉蝣 --section BODY_DOCTRINE_PROSE --json

# 出版级结果导出（Excel / BibTeX / Chicago 学术脚注）
python literature/tools/corpus_search.py --hanzi 媽祖 --export-xlsx results.xlsx --export-bibtex refs.bib --export-chicago notes.txt
```

### 5.2 零外部 CDN 本地离线研究工作台与开放科学标准导出

```bash
# 一键启动零外链离线 Web 研究工作台（仅绑回环 127.0.0.1:8765，支持本地高清原图查看与内联 SVG 音韵看板）
python literature/tools/corpus_workbench_server.py

# 一键重算 17c 西/拉→现代白话派生译注层（52,304 条）与 CLDF 1.2 + TEI P5 XML 国际数据包
python literature/tools/build_derived_glosses.py
python literature/tools/export_cldf_tei.py
python literature/tools/export_papers_submission.py          # 一键导出 5 篇论文三线表 .docx + XeLaTeX (.tex/.bib) 投稿包
```

### 5.3 维护方门禁、单元测试与切片命令

下面保留维护方使用的检查、全套单测与切片命令；切片会生成本地文件，须持有原始 PDF，并在获准的施工范围内执行。

```bash
python architect_gatekeeper.py                              # 校验全部 DHS 封存数据完整性
python -m unittest -v tests/test_corpus_search.py           # 检索引擎 v2 + 339 Overlay + DHS M4 单测（24/24）
python -m unittest -v tests/test_corpus_workbench.py        # 零 CDN 离线 Web 工作台 HTTP 路由单测（10/10）
python -m unittest -v tests/test_derived_glosses.py         # 白话派生译注层单测（13/13）
python -m unittest -v tests/test_cldf_tei_export.py         # CLDF 1.2 + TEI P5 + CFF/Zenodo 单测（7/7）
python -m unittest -v tests/test_paper_exports.py           # 5 篇论文 .docx/.tex/.bib 投稿包单测（8/8）
python literature/tools/zcode_m2_pipeline.py status         # 查看辞典线施工进度
python literature/tools/zcode_m2_pipeline.py slice --start 845 --end 849   # 从原始 PDF 重建页面切片
```

字段结构、施工三步法、校对队列用法等见 **[docs/USAGE.md](docs/USAGE.md)**（[英](docs/USAGE.en.md) / [西](docs/USAGE.es.md)）。

## 6. 状态

> **最新里程碑（2026-12-27 · Items 1–16 Grand Release 全量封存）**：
> - **Wave 8A+8B 覆层扩展与架构归一**：高清视觉覆层扩至 **`339` 条**（`158 CORRECTED` / `126 VERIFIED_VARIANT` / `55 VERIFIED_ILLEGIBLE`，`QA_W10` 独立盲视 `12/12` PASS）；完成 **`268`→`8`** 规范栏目分类法、DHS v2 M4（`3,957` 匹配）与 `APPROVED_LOCKED` 声调解码（`20,373` 条）、**`52,304` 条**物理隔离白话中文派生译注层，以及扩展书目索引 **`REF-INDEX_08`**（`29` 本地 OA PDF + `30` 书目著录）。
> - **实证审计与专题数据库闭环**：交付 **4 项计量语言学实证审计**（`AUDIT_01`–`04`，`QA_W11` `923/923` 原典引文核验、`50→0` 漂移清零）与 **4 大专题历史数据库**（`DB_01`–`04`，含 `17,896` 词头跨 8 书 `.xlsx` 辞典，`QA_W12` `62/62` 引文核验、`1→0` 漂移清零）。
> - **研究软件、开放科学打包与学术论文**：交付 **检索引擎 v2**（`24/24` PASS）、**零 CDN 离线工作台**（`10/10` PASS）、自动同步全部 `339` 覆层的 **CLDF 1.2**（`90,408` 词形）+ **TEI P5 XML**（`19` 文件）+ `CITATION.cff` / `.zenodo.json`（`7/7` PASS），以及 **5 篇完成五审稿人+魔鬼代言人深度评审、去 AI 化精修与复审验收的可投稿论文**（[`docs/papers/PAPER_01..05.md`](docs/papers/)、[`docs/papers/reviews/`](docs/papers/reviews/)、[`REREVIEW_VERIFICATION_20261227.md`](docs/papers/reviews/REREVIEW_VERIFICATION_20261227.md) 及三线表 Word `.docx` + XeLaTeX `.tex`/`.bib` 投稿包 [`docs/papers/submission_packages/`](docs/papers/submission_packages/)，`8/8` 单测 PASS）。全套哈希见 [总交付清单 2026-12-27](docs/DELIVERABLES_MASTER_CATALOG_20261227.md)，工程闭环见 [RSI-20261227-01](docs/rsi_records/RSI-20261227-01_ITEMS1_16_MEGA_ZERG_CLOSURE.md)。

> **阶段里程碑（2026-12-26 · 18 书全量封存 + 六环审计 + Wave 8A/9 交付）**：
> - **全库封存**：18 部历史文献（1592–1838）全部封存验绿，共计 **5,691 物理页 / 106,756 条可检索记录**（全部独立盲抽 QA `QA_PASS`，主流字符差异率 `0–2%`）。详见 [底本总交付清单 2026-12-26](docs/DELIVERABLES_MASTER_CATALOG_20261226.md)。
> - **六环零视觉交叉审计 & Wave 8A 精修**：完成 6 环跨书互证雷达与 ÖNB 21 页 SIFT+DP 定位（确认 `131DA152` 零正文遗漏）；首批封存 130 条高清复核补丁（`62 CORRECTED` / `44 VERIFIED_VARIANT` / `24 VERIFIED_ILLEGIBLE`，12/12 独立盲复核 PASS）。
> - **学术对勘版与方法论沉淀**：产出三部学术对勘版（[`docs/comparative_editions/`](docs/comparative_editions/)）与 RSI 工程记录 [`RSI-20261226-01`](docs/rsi_records/RSI-20261226-01_MEGA_SWARM_AND_CROSS_AUDIT.md)。

> **历史节点（2026-12-22）**：施工移交 Google Antigravity（Gemini）接任视觉裁决主力；交接背景见 [ZCODE_TO_ANTIGRAVITY_HANDOFF_20261222.md](ZCODE_TO_ANTIGRAVITY_HANDOFF_20261222.md)。下文为 2026-11-15 DHS 收官时点状态。

回填收官（2026-11-15）：M2 盲读封存覆盖辞典全书可校页——**1,103 封存页 / 21,235 条**（含 166 页回填段），收官门禁 PASS（`[PASS] M2 Gate: 1103`，覆盖不变量 1,103/1,103）；8 页现代出版页登记排除。释义层（AI 提案）全册 1,103 页逐页与封存件对齐。
进度细账与事故记录见 **[docs/PROJECT_HISTORY.md](docs/PROJECT_HISTORY.md)**；版本沿革见 **[CHANGELOG.md](CHANGELOG.md)**。

## 7. 版权与许可

* 语料、代码、文档：**[CC BY-NC-SA 4.0](LICENSE)** —— 署名、**禁止商用**、相同方式共享。
* 22 份文献及扩展典籍的现代影印/摄影版本版权归属各馆藏机构与出版社（如辞典影印版 © 国立清华大学出版社），
  相应扫描件不随本仓库发布；16–19 世纪古籍本体为公有领域。

## 8. 引用

仓库根目录已提供机器可读的开放科学引用与归档元数据：[`CITATION.cff`](CITATION.cff)（CFF 1.2.0）与 [`.zenodo.json`](.zenodo.json)；完整 18 部原始典籍 BibTeX 著录见 [`exports/cldf/sources.bib`](exports/cldf/sources.bib)。

```bibtex
@misc{minnan_spanish_corpus_2026,
  title  = {minnan-spanish-corpus: 1592--1838 早期闽南—西班牙双语历史文献语料库与工具链（18 部封存典籍 · Items 1--16 Grand Release）},
  author = {Liu, Weibin},
  year   = {2026},
  url    = {https://github.com/laubeing-droid/minnan-spanish-corpus},
  note   = {CLDF 1.2 / TEI P5 XML / 339 Wave 8A+8B Overlays；源扫描件因版权未随库发布}
}
```
