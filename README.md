# minnan-spanish-corpus · 早期闽南—西班牙历史文献整理工作库（1592–1838）

[简体中文](README.md) | [English](README.en.md) | [Español](README.es.md)

本仓库整理 1592–1838 年间与早期闽南语及明清官话相关的 19 部历史文献（辞书、语法、教理刻本、汉西对译与马尼拉华人手稿），目前累计转写 **5,753 页 / 107,308 条记录**。

**使用前请先知悉边界**：
- 本库正文为 **AI 视觉辅助照录 + 抽样人工/盲审复核 + 局部高清覆核补丁（339 条）** 的研究工作底本，**不能替代馆藏原件与传统纸本精校版**；遇关键考证请务必回核原图（详见 [范围与局限声明](docs/SCOPE_AND_LIMITS.md)）。
- 16–19 世纪古籍本体属公有领域，但现代影印本与馆藏扫描图受版权约束，**原始 PDF 与页面扫描图不入本仓库**，仅本地保存。
- `docs/papers/`、`docs/empirical_audits/`、`docs/thematic_databases/` 内的文稿与数据均为**阶段性工作稿与辅助数据集**，尚未在期刊正式发表。

---

## 1. 仓库结构

想直接通读全文请进 **`reading_editions/`**；写脚本或做批量检索请读 **`literature/workspace_*/`** 或调用 **`literature/tools/corpus_search.py`**。

```text
minnan-spanish-corpus/
├── reading_editions/            # 【人类直接阅读版】19 部典籍按年代命名的 Markdown 全文（点开即读）
├── literature/
│   ├── workspace_m1_dhs306/     # DHS 辞典 835–1140 页封存底本
│   ├── workspace_m2_dhs834/     # DHS 辞典 0030–0834 页盲读封存底本与补充校订层
│   ├── workspace_p2_*/          # 核心 8 书（明心宝鉴、实录、便览、罗马/巴黎辞典、UB 语法、HAB 14 册、Tomo 211）机读 JSONL
│   ├── workspace_ext_*/         # 扩展 10 书（B03 教义、B02 格物、B05–B12）机读 JSONL
│   └── tools/                   # 检索脚本（corpus_search.py）、本地离线浏览服务、导出与生成脚本
├── derived_layers/              # 物理隔离派生层：17 世纪西/拉丁文→现代白话参考释义（不改动原墨）
├── docs/
│   ├── qa_cross_audit/          # 跨书互校疑点清单、339 条局部高清覆核补丁、栏目分类映射
│   ├── comparative_editions/    # 三组平行本对勘工作表（罗马×巴黎、Díaz 双抄本、马尼拉刻本音译）
│   ├── empirical_audits/        # 四份专题统计核查工作稿（AUDIT_01–04）
│   ├── thematic_databases/      # 四份专题派生数据集（历时词表、音译表、官闽对照、海商民俗选编）
│   ├── papers/                  # 五篇论文工作稿、模拟审稿记录及 Word/XeLaTeX 排版稿（submission_packages/）
│   └── bibliography_indices/    # 参考书目索引、缺书排查与馆藏外联记录
├── exports/                     # CLDF 1.2 与 TEI P5 XML 格式导出（供外部语言学工具读取）
├── corpus_index/                # 全库索引清单（corpus_manifest.json）
├── tests/                       # 自动化回归测试
├── archive/                     # 历史交接文档、早期试点与过程档案（含 archive/handoffs_202612/）
└── architect_gatekeeper.py      # DHS 封存数据完整性验收脚本（只读不改）
```

---

## 2. 19 部典籍直达表（阅读版 `.md` × 机读底本 `.jsonl`）

| # | 年代 | 典籍名称 | 馆藏索书号 | 页数 | 人类直接阅读版（Markdown） | 机读封存底本（JSONL / JSON） |
| :---: | :---: | --- | --- | ---: | --- | --- |
| 01 | c. 1592 | 《明心宝鉴》汉西对译 | BNE MSS/6040 | 315 | [01_明心宝鉴.md](reading_editions/01_1592_明心宝鉴_Mingxin_Baojian.md) | [diplomatic_17_BNE_MSS6040.jsonl](literature/workspace_p2_cobo_mingxin/diplomatic_17_BNE_MSS6040.jsonl) |
| 02 | 1593 | 《基督教教义》（`B03`） | BAV Riserva V.73 | 62 | [02_B03_基督教教义.md](reading_editions/02_1593_B03_基督教教义_Doctrina_Christiana.md) | [B03_Doctrina_1593_full.jsonl](literature/workspace_ext_b03_doctrina1593/B03_Doctrina_1593_full.jsonl) |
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

> 完整目录与重算说明见 [`reading_editions/README.md`](reading_editions/README.md)；尚未获取全本的缺书排查进度（含 B13 国内影印本线索）见 [`docs/bibliography_indices/MISSING_BOOKS_ACQUISITION_LOG_20261223.md`](docs/bibliography_indices/MISSING_BOOKS_ACQUISITION_LOG_20261223.md)。

---

## 3. 常用命令

```bash
# 1. 命令行三向检索（支持繁简异体模糊、现代台罗反查、挂载白话释义）
python literature/tools/corpus_search.py --hanzi 妈祖 --hanzi-fuzzy
python literature/tools/corpus_search.py --tailo khit --year-range 1592-1650
python literature/tools/corpus_search.py --gloss Dios --source 17_BNE_MSS6040 --with-gloss

# 2. 启动本地离线网页检索与看图工具（仅监听 127.0.0.1:8765，无外链）
python literature/tools/corpus_workbench_server.py

# 3. 从封存底本重新生成 19 份阅读版 Markdown / 索引 / CLDF+TEI 导出
python literature/tools/build_reading_editions.py
python literature/tools/corpus_search.py --build
python literature/tools/export_cldf_tei.py

# 4. 运行完整性门禁与单元测试
python architect_gatekeeper.py
python -X utf8 -m unittest discover -s tests
```

更多字段定义、校对原则与文档导航见：[使用方法](docs/USAGE.md) · [数据字典](docs/DATA_SCHEMA.md) · [方法论](docs/METHODOLOGY.md) · [声调图鉴](docs/TONE_MARKS.md) · [更新日志](CHANGELOG.md) · [历史档案](archive/README.md)。

---

## 4. 整理原则简述

1. **原貌与校订分离**：各书原始照录底本封存后不直接改写；后续局部复核纠错记录在独立补丁文件 [`docs/qa_cross_audit/wave8_overlay_patches.jsonl`](docs/qa_cross_audit/wave8_overlay_patches.jsonl)（339 条），白话参考释义与声调解码均置于独立派生层。
2. **存疑留空**：墨迹漫漶或残损处记作 `□`，不靠现代音韵强猜补字（例如 B03 1593《基督教教义》全本 62 叶中仅 2 叶存 7 处原版墨蚀，已单列 [`B03_VATICAN_SPOT_CHECK_LIST.md`](literature/workspace_ext_b03_doctrina1593/B03_VATICAN_SPOT_CHECK_LIST.md) 备查）。
3. **版本与数据可追溯**：各阶段交付件哈希清单见 [`docs/DELIVERABLES_MASTER_CATALOG_20261226.md`](docs/DELIVERABLES_MASTER_CATALOG_20261226.md) 与 [`docs/DELIVERABLES_MASTER_CATALOG_20261227.md`](docs/DELIVERABLES_MASTER_CATALOG_20261227.md)。

---

## 5. 版权与引用

- 本仓库的转写文本、代码与说明文档采用 **[CC BY-NC-SA 4.0](LICENSE)** 许可（署名、非商业使用、相同方式共享）。
- 现代影印版与馆藏数字化影像版权归属各自机构与出版社，不随本仓库分发。
- 机器可读引用文件见 [`CITATION.cff`](CITATION.cff) 与 [`.zenodo.json`](.zenodo.json)；19 部原始典籍的 BibTeX 著录见 [`exports/cldf/sources.bib`](exports/cldf/sources.bib)。
