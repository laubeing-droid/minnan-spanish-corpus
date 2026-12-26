# minnan-spanish-corpus · 早期闽南—西班牙双语历史文献语料库

[简体中文](README.md) | [English](README.en.md) | [Español](README.es.md)

本库整理 **1592–1838 年**早期闽南语与西班牙语、拉丁语、明清官话及早期英语接触历史文献，现已完成 **18 部典籍封存（5,691 物理页、106,756 条可检索记录、411,525 汉字字符）**，覆盖原有 **22 份核心来源 PDF（3,139 页位）** 与 **Wave 5/6 扩展典籍（10 部、2,610 页）**。全库实行外交原稿封存与非破坏性 **Wave 8 Overlay 精修层（130 条高清复核补丁）** 分离架构，并提供只读三路检索引擎与三部跨版本学术对勘版，供研究者检索、比较与持续校勘。

**文档导航**：[总交付清单（18书 SHA-256）](docs/DELIVERABLES_MASTER_CATALOG_20261226.md) · [全库索引](corpus_index/CORPUS_INDEX_README.md) · [六环交叉审计与 Wave 8 精修](docs/qa_cross_audit/WAVE8_REFINEMENT_REPORT.md) · [学术对勘版目录](docs/comparative_editions/) · [方法论](docs/METHODOLOGY.md) · [数据字典](docs/DATA_SCHEMA.md) · [22源总目](docs/SOURCES.md) · [校对手册](docs/COLLATION_GUIDE.md) · [实际意义](docs/SIGNIFICANCE.md) · [历史背景](docs/HISTORICAL_BACKGROUND.md) · [项目历史](docs/PROJECT_HISTORY.md) · [使用方法](docs/USAGE.md) · [更新日志](CHANGELOG.md)
**参考**：[范围与局限声明](docs/SCOPE_AND_LIMITS.md) · [四账制度](docs/LEDGERS.md) · [声调几何图鉴](docs/TONE_MARKS.md) · [工程经验教训](docs/LESSONS.md) · [RSI 工程记录（2026-12-26）](docs/rsi_records/RSI-20261226-01_MEGA_SWARM_AND_CROSS_AUDIT.md) · [门禁修订协议](docs/GATE_AMENDMENT_PROTOCOL.md) · [入门书目](docs/BIBLIOGRAPHY.md) · [术语表](docs/GLOSSARY.md) · [贡献指南](CONTRIBUTING.md)
**Agent 检索与引用**：[使用入口 / Agent guide](docs/AGENT_GUIDE.md) · [方法论姊妹库：《一种闽南文史的未来》](https://github.com/laubeing-droid/minnan-historiography-book)
**接手史档**：完整移交边界与历史导出说明见 [`literature/00–04_*.md`](literature/00_从这里开始.md)（迁移原始件，未改写）

---

## 1. 研究什么

明末至清中叶（1592–1838 年），马尼拉多明我会传教士及后续欧洲汉学家在与闽南语华人（Sangleys）及明清官话社群的接触中，留下了辞书、语法、教理问答、汉西译著、拉丁汉学专著与民间契约书信。这批材料是重建早期漳州系闽南语、明清官话语音与中西文化交流史的一手证据。

本库包含 **Phase 1–2 核心 22 份来源 PDF（9 条书组线，8 部主典籍）** 与 **Wave 5/6 扩展典籍（10 部，1607–1838）**，共计 **18 部封存典籍、5,691 物理页**（完整 SHA-256、字符数与 QA 差异率总账见 [总交付清单](docs/DELIVERABLES_MASTER_CATALOG_20261226.md)）：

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

### 1.2 Wave 5/6 扩展典籍（10 部，1607–1838，合计 2,610 页）

| 书目编号 | 文献 | 年代 | 语种范围 | 封存页数 |
| --- | --- | ---: | --- | ---: |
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

每页盲读记录用 SHA-256 登记封存，`architect_gatekeeper.py` 检查其所覆盖的正字法、声调代码与完整性条件。该文件按项目规定不可修改。Phase 2 与 Wave 5/6 扩展典籍采用**零视觉预筛 + 短命分片（≤25p）+ 独立视觉盲抽 QA + 六环零视觉内部交叉审计 + 非破坏性 Wave 8 Overlay 精修层**（详见 [RSI-20261226-01](docs/rsi_records/RSI-20261226-01_MEGA_SWARM_AND_CROSS_AUDIT.md)）：原始外交 JSONL 与冻结 DHS 文件保持零改动，所有高清复核修订均通过只读补丁文件 `docs/qa_cross_audit/wave8_overlay_patches.jsonl` 挂载。具体流程见[方法论](docs/METHODOLOGY.md)，字段含义见[数据字典](docs/DATA_SCHEMA.md)。

## 3. 为什么整理这些文献

这批材料能帮助研究者对勘早期漳州系闽南语的字形与记音，也能用于研究马尼拉华人社会、中西翻译和天主教汉文献的印刷传播。例如，《明心宝鉴》汉西对译是已知最早的汉籍西译，辞书和民间文书则提供了不同场景中的语言记录。具体结论需要结合各书的编纂背景和版本来判断。

本项目还希望借这些材料探索怎样开展“闽南计算生成式文史”研究：先确定来源和研究范围，再提出问题，识别值得解释的历史现象，通过比较检验解释，最后由研究者作出判断。校字和语料整理是其中的重要基础，却不能代替整个研究过程。目前已有的文献整理成果与仍待验证的方法目标，分别说明在[研究意义](docs/SIGNIFICANCE.md)中。

## 4. 仓库导览

| 路径 | 内容 |
| --- | --- |
| `corpus_index/` | 全库只读索引清单 `corpus_manifest.json`（18 书 / 5,691 页 / 106,756 条）与 `CORPUS_INDEX_README.md` |
| `docs/DELIVERABLES_MASTER_CATALOG_20261226.md` | 18 部封存典籍、Wave 7/8/9 交付物的完整 SHA-256、字符数与 QA 差异率总目录 |
| `docs/qa_cross_audit/` | Wave 7 六环零视觉交叉审计雷达（`LOOP1`–`LOOP6`）、ÖNB 21 页对齐定位器、Wave 8 非破坏性精修补丁 `wave8_overlay_patches.jsonl`（130 条）及报告 |
| `docs/comparative_editions/` | Wave 9 三部学术对勘版（Angelica × BnF、Díaz 1643 莱顿 × 柏林、马尼拉三部曲音译图谱，各含 `.md` + `.json`） |
| `literature/workspace_m1_dhs306/` | Line 1 辞典 835–1140 段封盘语料（5,762 条主卷 + 14 批次包 + 台账） |
| `literature/workspace_m2_dhs834/` | 辞典 0030–0834 段盲读封存件、SHA-256 清单、非辞典页登记、人工校对队列 |
| `literature/workspace_p2_*` · `literature/workspace_ext_*` | Phase 2 核心 7 书与 Wave 5/6 扩展 10 书的封存外交 JSONL、分片件与交付摘要 |
| `literature/baseline_all22_extracted/` | 22 源全基线初稿（732 份 md 工作稿） |
| `literature/historical_dhs/` · `literature/ledgers/` | 辞典全书初稿正文、未决字形台账 |
| `literature/tools/` | 确定性引擎：全库三路检索引擎 `corpus_search.py`、预筛分片器 `p2_page_prescreen.py`、切片、17c 净化与封存管线 |
| `architect_gatekeeper.py` | 首席架构师不可改验收门禁 |
| `.zcode/workflow-drafts/` | 盲读施工协议实录（工作流脚本） |
| `archive/` | 历史档案：历代交接书、构架宪章、Codex/ZCode 时代回执与审计、试点产物、构建脚本（清单见 [archive/README.md](archive/README.md)） |
| `literature/source22_actual_mapping.json` 等 | 源清单、完整性校验、移交与技能索引等元数据 |

> 注：源 PDF 与页面扫描切图**不在库中**（版权），本地另行保管；语料坐标以 PDF 页号为准。

## 5. 从哪里开始使用

如果只想阅读、检索或引用材料，可以先看[总交付清单](docs/DELIVERABLES_MASTER_CATALOG_20261226.md)、[使用方法](docs/USAGE.md)和[Agent 检索与引用指南](docs/AGENT_GUIDE.md)。

### 5.1 全库三路检索与 Wave 8 Overlay 挂载（`corpus_search.py`）

`literature/tools/corpus_search.py` 为零膨胀、L12 合规的只读检索引擎，支持汉字（`--hanzi`）、罗马字（`--rom`，自动折叠变音符）与西/拉/英释义（`--gloss`）三路检索，并在查询时自动挂载 `docs/qa_cross_audit/wave8_overlay_patches.jsonl`（同时保留原稿 `diplomatic_line` 与精修 `overlay_text` / `overlay_status` / `overlay_patch_id`）：

```bash
# 重建全库只读索引清单（18 部书 / 5,691 页 / 106,756 条 / 130 条 Wave 8 Overlay）
python literature/tools/corpus_search.py --build

# 可选：构建本地 SQLite FTS5 加速缓存（位于 corpus_index/.cache/，不入库）
python literature/tools/corpus_search.py --build --build-cache

# 三路检索示例（汉字 / 罗马字 / 西语-拉丁-英语释义，支持按书源与年代筛选及 JSON 输出）
python literature/tools/corpus_search.py --hanzi 僚氏
python literature/tools/corpus_search.py --rom lang --year-range 1592-1650
python literature/tools/corpus_search.py --gloss Dios --source DHS --json

# 命中 Wave 8 Overlay 精修词条（同时回显原始 diplomatic_line 保持文献溯源）
python literature/tools/corpus_search.py --hanzi 蝙蝠蜉蝣 --json
```

### 5.2 维护方门禁与切片命令

下面保留维护方使用的检查与切片命令；切片会生成本地文件，须持有原始 PDF，并在获准的施工范围内执行。

```bash
python architect_gatekeeper.py                              # 校验全部 DHS 封存数据完整性
python -m unittest -v tests/test_corpus_search.py           # 校验全库索引与 Wave 8 Overlay 单测
python literature/tools/zcode_m2_pipeline.py status         # 查看辞典线施工进度
python literature/tools/zcode_m2_pipeline.py slice --start 845 --end 849   # 从原始 PDF 重建页面切片
```

字段结构、施工三步法、校对队列用法等见 **[docs/USAGE.md](docs/USAGE.md)**（[英](docs/USAGE.en.md) / [西](docs/USAGE.es.md)）。

## 6. 状态

> **最新里程碑（2026-12-26 · 18 书全量封存 + 六环审计 + Wave 8/9 交付）**：
> - **全库封存**：18 部历史文献（1592–1838）全部封存验绿，共计 **5,691 物理页 / 106,756 条可检索记录**（全部独立盲抽 QA `QA_PASS`，主流字符差异率 `0–2%`）。详见 [总交付清单](docs/DELIVERABLES_MASTER_CATALOG_20261226.md)。
> - **六环零视觉交叉审计 & Wave 8 非破坏性精修**：完成 6 环跨书互证雷达与 ÖNB 21 页 SIFT+DP 定位（确认 `131DA152` 零正文遗漏）；封存 130 条高清复核补丁 [`wave8_overlay_patches.jsonl`](docs/qa_cross_audit/wave8_overlay_patches.jsonl)（`62 CORRECTED` / `44 VERIFIED_VARIANT` / `24 VERIFIED_ILLEGIBLE`，12/12 独立盲复核 PASS，原始外交文件与冻结 DHS 零改动）。
> - **学术对勘版与方法论沉淀**：产出三部学术对勘版（[`docs/comparative_editions/`](docs/comparative_editions/)）与 RSI 工程记录 [`RSI-20261226-01`](docs/rsi_records/RSI-20261226-01_MEGA_SWARM_AND_CROSS_AUDIT.md)。

> **历史节点（2026-12-22）**：施工移交 Google Antigravity（Gemini）接任视觉裁决主力；交接背景见 [ZCODE_TO_ANTIGRAVITY_HANDOFF_20261222.md](ZCODE_TO_ANTIGRAVITY_HANDOFF_20261222.md)。下文为 2026-11-15 DHS 收官时点状态。

回填收官（2026-11-15）：M2 盲读封存覆盖辞典全书可校页——**1,103 封存页 / 21,235 条**（含 166 页回填段），收官门禁 PASS（`[PASS] M2 Gate: 1103`，覆盖不变量 1,103/1,103）；8 页现代出版页登记排除。释义层（AI 提案）全册 1,103 页逐页与封存件对齐。
进度细账与事故记录见 **[docs/PROJECT_HISTORY.md](docs/PROJECT_HISTORY.md)**；版本沿革见 **[CHANGELOG.md](CHANGELOG.md)**。

## 7. 版权与许可

* 语料、代码、文档：**[CC BY-NC-SA 4.0](LICENSE)** —— 署名、**禁止商用**、相同方式共享。
* 22 份文献及扩展典籍的现代影印/摄影版本版权归属各馆藏机构与出版社（如辞典影印版 © 国立清华大学出版社），
  相应扫描件不随本仓库发布；16–19 世纪古籍本体为公有领域。

## 8. 引用

```bibtex
@misc{minnan_spanish_corpus_2026,
  title  = {minnan-spanish-corpus: 1592--1838 早期闽南—西班牙双语历史文献语料库与工具链（18 部封存典籍）},
  author = {闽南文史工作区},
  year   = {2026},
  url    = {https://github.com/laubeing-droid/minnan-spanish-corpus},
  note   = {CC BY-NC-SA 4.0；源扫描件因版权未随库发布}
}
```
