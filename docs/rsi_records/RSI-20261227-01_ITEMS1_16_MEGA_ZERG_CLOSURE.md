# Items 1–16 宏大闭环：Waves 10–14 十六工人零冲突 DAG、发布前防漂移 QA 与开放科学交付实录

项目：`minnan-spanish-corpus`（1592–1838 早期闽南语与明清中西双语文献语料库）　负责人：项目负责人（用户）　日期：2026-12-27
当前状态：**Items 1–16 Grand Release 全量封存验绿**；在 18 部封存典籍（`5,691` 页、`106,756` 记录）底座上，经 **Waves 10–14 零重叠有向无环图（DAG）** 与多道独立发布前 QA 门禁，完成 `339` 条 Wave 8A+8B 覆层、八大规范栏目分类法、`52,304` 条白话派生译注层、`REF-INDEX_08`、4 项计量实证审计、4 大专题历史数据库、检索引擎 v2、零 CDN 本地离线工作台、CLDF 1.2 + TEI P5 XML 国际数据包及 5 篇可投稿学术论文；全过程对所有原始外交 JSONL 与冻结文件改动字节数严格为 **`0`**。

> **史学理论仓库同步指引**：本文档严格遵循 RSI（Recursive Self-Improvement）方法论规范，去除了本机绝对路径与个人隐私信息。完整方法论论证与可跨学科复用公理已系统沉淀于 **[`docs/papers/PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md`](../papers/PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md)**（特别是 §6.1–§6.3 RSI 范式同步块），建议与 [`RSI-20261224-01`](RSI-20261224-01_swarm_quota_control_upgrade.md)、[`RSI-20261226-01`](RSI-20261226-01_MEGA_SWARM_AND_CROSS_AUDIT.md) 及本文一并同步至姊妹史学理论仓库《一种闽南文史的未来》（`minnan-historiography-book` / `minnan-historiography-paradigm`）。

---

## 1. 背景与工程命题

2026-12-26（见 [`RSI-20261226-01`](RSI-20261226-01_MEGA_SWARM_AND_CROSS_AUDIT.md)）通过短命多轨 Mega-Swarm 与六环零视觉交叉审计完成了 18 部典籍封存与首批 130 条 Wave 8A 高清覆层。但要把一个“封存语料库”跃升为**面向国际语言学界、历史学界与闽南母语大众的开放科学研究基础设施**，仍须破解三项高难度工程命题：

1. **大规模并发协同零冲突**：如何在 **Items 1–16** 跨越视觉复核、派生译注、计量实证、数据库构建、全栈软件工程、标准导出与 5 篇长篇学术写作的异构任务中，实现多工人高度并行而**零文件覆写冲突、零原稿污染、零二次裂变**？
2. **大模型人文产出的“叙事数字漂移”防控**：当底层统计由确定性脚本算自磁盘底库、正文由分析工人撰述时，如何建立独立于作者之外的发布前自动化门禁，在交付前截杀“JSON 正确但 Markdown 正文/表格残留旧数”的隐蔽漂移？
3. **跨层变更的确定性自动同步**：当 Wave 8B 将高清覆层从 `130` 条扩增至 `339` 条时，下游索引、离线工作台与 CLDF 1.2 / TEI P5 XML 国际数据包能否不靠手工修补、通过一键确定性重算自动完成全链路同步？

---

## 2. Waves 10–14 十六工人零重叠 DAG 执行架构

Waves 10–14 将全部 16 项交付拆解为五个依赖清晰、文件所有权严格互斥（Zero-Overlap File Ownership）的并发波次；所有核心生产工人均严守**禁读非授权原图、禁派生子助手、禁改封存底本/冻结件、输出强制 UTF-8 无 BOM + LF-only（`cr=0`）**铁律。

| 波次 | 角色分工（核心生产 + 独立 QA） | 互斥文件所有权边界 | 关键量化产出与验收状态 |
| --- | --- | --- | --- |
| **Wave 10**（底座扩增与可读性层） | 4 名视觉专家（`w10-crop-parallel` / `trilogy` / `rom` / `unclear`）+ `w10-norm-dhs` + `w10-gloss-layer` + `w10-bib-hunter` → 独立审计 `qa-w10` | 临时裁图隔离于 `scratch/`；仓内互斥写入 `wave8_overlay_patches.jsonl`、`section_type_taxonomy.*`、`derived_layers/spanish_latin_zh_glosses/`、`REF-INDEX_08*` | Wave 8A+8B 覆层 **`339`** 条（`158C/126V/55I`）；`268→8` 栏目；DHS M4 `3,957` + 声调解码 `20,373`；白话派生层 **`52,304`** 条（`3,334` 词根）；`REF-INDEX_08`（`29` 本地 OA PDF + `30` 书目）；`QA_W10_PASS` |
| **Wave 11**（四项计量实证审计） | 4 名专题审计员（`w11-audit-vanderloon` / `grammars` / `phonology` / `syntax`）→ 独立审计 `qa-w11` → 专项修复 `w11-fixer` → `qa-w11` 复验 | 各自独占 `docs/empirical_audits/AUDIT_01..04.{json,md}` | 4 项实证审计（`8` 文件），磁盘原典引文 **`923/923`（100%）**；拦截修复 `50→0` 漂移后 **`QA_W11_PASS`** |
| **Wave 12**（四大专题历史数据库） | 4 名建库专家（`w12-db-diachronic-dict` / `phonetic-matrix` / `mandarin-hokkien` / `maritime-folklife`）→ 独立审计 `qa-w12` | 各自独占 `docs/thematic_databases/DB_01..04.{jsonl,json,csv,xlsx,md}` | 12 份跨格式数据库（`DB_01` `17,896` 词头 `.xlsx`、`DB_02` `290` 簇/`6,009` 见、`DB_03` `3,436` 字、`DB_04` `2,051` 条）；引文 **`62/62`（100%）**；拦截修复 `1→0` 漂移后验绿 |
| **Wave 13**（软件工具与开放科学标准） | 3 名工程师（`w13-cldf-tei` + `w13-search-v2` + `w13-web-workbench`） | 互斥负责 `export_cldf_tei.py` + `exports/{cldf,tei}/` + `CITATION.cff`/`.zenodo.json`、`corpus_search.py` + `hanzi_variants.py`、`corpus_workbench_server.py` + `workbench_ui/` | 检索引擎 v2（`910` 组繁简异体、`--tailo`、`--with-gloss`、3 格式导出，`24/24` PASS）；零 CDN 工作台（`10/10` PASS）；CLDF `90,408` 词形 + TEI `19` XML（`7/7` PASS） |
| **Wave 14**（五篇学术论文与终审封存） | 5 名论文作者（`w14-paper-1..5`）+ 独立同行评审 `qa-w14-review` + 终封工人 `w14-final-seal` | 各自独占 `docs/papers/PAPER_01..05.md`、`PEER_REVIEW_AUDIT_20261227.md`、根 `README.md`、`DELIVERABLES_MASTER_CATALOG_20261227.md`、`RSI-20261227-01` | 5 篇中文长篇论文（附中英双语摘要与全核实参考文献，零虚构引用）+ 4 门禁多视角评审 + 全量 SHA-256 终封 |

> **核心架构经验**：将 16 个核心业务工人（Wave 10 四名视觉分片专家与三名底座工程师、Wave 11 四名审计员、Wave 12 四名建库专家、Wave 13 三名工程与标准工程师、Wave 14 五名论文作者按波次编排，配合每波次独立 `qa-w10` / `qa-w11` / `qa-w12` / `qa-w14-review` 只读审计员）组织为**“生产—独立只读审验—定向修复—复验”**微闭环，彻底避免了多人同改一文件的竞争条件，并把所有临时裁图与校验脚本锁在仓库外 `scratch/`，确保 Git 工作树零脏产物。

---

## 3. 独立 QA 缺陷拦截实录（三大质量闸门）

Waves 10–14 最具可迁移价值的工程收获，是**“计算—撰写—独立只读核验”三权分立**在发布前连续截获并清零真实缺陷：

### 3.1 `QA_W10`：Wave 8B 独立高清盲视 QA（`12/12` PASS，100.0% 一致）
- 针对 Wave 10B 四路视觉专家新审的 **`209`** 条高优先疑点（`W8-131`..`W8-339`），独立审计员 `qa-w10` 按每分片 3 图共盲抽 **`12`** 张高清局部裁切，先独立读墨迹、再比对专家裁定，达成 **`12/12`（100.0%）完全一致、0 例推翻**。
- 严格执行非破坏追加：原有 `W8-001`..`W8-130` 在 `docs/qa_cross_audit/wave8_overlay_patches.jsonl` 第 1–130 行保持逐字节未动，第 131–339 行追加 `wave="W8B"` 且剥离全部本机 `crop_path` 绝对路径，合并为 **`339`** 条补丁（`158 CORRECTED` / `126 VERIFIED_VARIANT` / `55 VERIFIED_ILLEGIBLE`），覆盖 `18` 个 `source_id`、`342` 条挂载记录，并在验绿后彻底清除 `scratch/w10_crops/`。

### 3.2 `QA_W11`：拦截并清零 `50` 处“叙事数字漂移”（`50 → 0`）
- 独立只读审计员 `qa-w11` 运行 5 门禁自动化脚本核验 `docs/empirical_audits/AUDIT_01..04.{json,md}`（8 文件）：
  - **Gate 1（卫生）/ Gate 2（L12 零泄露）/ Gate 3（原典引文直验）** 全部初检即过，其中 Gate 3 对照磁盘封存 JSONL 逐条核验 **`923 / 923`（100.00%）** 引文零差错。
  - **Gate 4（JSON ↔ MD 数值交叉断言）初检触发 `QA_W11_FAIL`**，精准拦截 **`50` 处**肉眼极难发现的叙事漂移：
    1. **`AUDIT_03`（`45` 处）**：§3.2 表格 `b:m`、`l:n`、`g:ng` 有 `29/30` 个原始频数格在手写 Markdown 时残留旧口径（尽管括号内百分比与 JSON 一致）；§1 清单表 `20_Angelica` 覆层数（`8` vs `4`）、`UB_Ms1027` 与 `DHS_v1` 汉字锚定数及合计行偏离；DHS R 栏官话词例数（`14,915` vs `14,918`）；§4.1 韵尾表 `open_pct` 未将成音节鼻音单列。
    2. **`AUDIT_04`（`5` 处）**：正文与结论矩阵将 HAB 词尾 `仔`（`253`）误记为 `258`、将 1607《格物》`仔`（`32` 音译 + `2` 跨行拆词）笼统表述为全音译、将 HAB 布匹量词 `疋`（`395`）误记为 `394`、将 Angelica 第三人称 `伊`（`17`）误记为 `16`、将跨三书白话 `共` 总和（`76`，含《便览》`80`）误记为 `59`。
- 随后派专职修复工人 `w11-fixer` 逐项按磁盘 JSON 真值修订并同步协调 `02_UB_Ms1027` 量词实数（`80` 条、编号 `1–79` 含重号 `#73`），经 `qa-w11` 重跑全套门禁确认 **`50 → 0`**、5/5 门禁 **`QA_W11_PASS`**。

### 3.3 `QA_W12`：拦截并清零跨格式微漂移（`1 → 0`）
- 独立只读审计员 `qa-w12` 对 4 大专题数据库全部 `12` 份文件（`.jsonl`/`.json`/`.csv`/`.xlsx`/`.md`）运行 5 门禁脚本：
  - Gate 1–3 全部通过（含 `openpyxl` 重开 `.xlsx` 3 工作表公式完好、`17,388` 条 `campbell_amoy_ref` `100%` 带 `[ref-only` 隔离标记、`DB_04` 醒目标注历史文献非医疗建议、磁盘原典抽验 **`62 / 62` = 100.0%**）。
  - **Gate 4 精准拦截 `1` 处 `64` 字微漂移**：`DB_02_MANILA_TRILOGY_SOUND_MATRIX.md` 第 4 行引言记作 `209,836 漢字`，与同文件第 14 行及 `.json` 三书精确和（`24,328 + 67,109 + 118,463 = 209,900`）相差 `64` 字。修正后复验 **`1 → 0`**，12 份文件跨格式 100% 一致。

---

## 4. 确定性导出器自动同步实证（`export_cldf_tei.py` 同步 339 覆层）

Wave 13 导出器 `literature/tools/export_cldf_tei.py` 证明了**“单一真值源 + 确定性重算”**架构的抗漂移优势：

- **初版导出（对接 Wave 8A `130` 覆层）**：`exports/cldf/forms.csv` 挂载 `64` 条覆层裁定（`51 CORRECTED / 11 VERIFIED_VARIANT / 2 VERIFIED_ILLEGIBLE / 90,344 raw`），`exports/tei/` 19 份 XML 合计 `11,852,273` 字节。
- **Wave 8B 合入后一键刷新（自动同步全部 `339` 覆层）**：待 `qa-w10` 封存 `339` 条 `wave8_overlay_patches.jsonl` 后，仅重跑 `python literature/tools/export_cldf_tei.py`，无需修改任何导出代码或手工编辑 XML/CSV：
  - `exports/cldf/forms.csv`（`90,408` 词形）自动同步更新为 **`121 CORRECTED / 38 VERIFIED_VARIANT / 3 VERIFIED_ILLEGIBLE / 90,246 raw`**（`13,277,865` 字节），原墨迹 `Form` 列保持 100% 不动。
  - `exports/tei/` 全部 `19` 份 TEI P5 XML 自动刷新 `<app type="wave8-overlay"><lem resp="#wave8-qa">...</lem><rdg type="diplomatic">...</rdg></app>` 校勘装置，总 XML 体积 **`11,893,635` 字节**（严格 `<= 15 MB` 预算），`tests/test_cldf_tei_export.py` **`7/7 PASS`**。
- 同理，`corpus_search.py --build` 重建 `corpus_index/corpus_manifest.json`（`schema_version 2.0.0`），全链路单测 `test_corpus_search.py`（`24/24`）、`test_corpus_workbench.py`（`10/10`）、`test_derived_glosses.py`（`13/13`）与 `test_cldf_tei_export.py`（`7/7`）共计 **`54/54` 全绿通过**。

---

## 5. Items 1–16 闭环核心指标总账

| 维度 | 量化成果 | 实证与验收依据 |
| --- | --- | --- |
| **封存底本与非破坏覆层** | `18` 书 / `5,691` 页 / `106,756` 记录 / **`339`** 覆层（`158C/126V/55I`） | `DELIVERABLES_MASTER_CATALOG_20261226.md` + `QA_W10` `12/12` 盲视 PASS；原稿改字节 `= 0` |
| **结构归一、DHS 深化与白话译注** | `268→8` 栏目；DHS M4 `3,957` + 声调 `20,373`；白话译注 **`52,304`** 条（`3,334` 词根） | `SECTION_TYPE_TAXONOMY.md`、`GLOSS_LAYER_MANIFEST.json`、`test_derived_glosses.py` `13/13` |
| **扩展书目与实证审计** | `REF-INDEX_08`（`29` 本地 OA PDF + `30` 书目）；`AUDIT_01`–`04`（`8` 文件） | `QA_W11` `923/923` 原典引文核验、`50→0` 漂移清零 PASS |
| **专题历史数据库** | `DB_01`（`17,896` 词头 `.xlsx`）、`DB_02`（`290` 簇/`6,009` 见）、`DB_03`（`3,436` 字）、`DB_04`（`2,051` 条） | `QA_W12` `62/62` 原典引文核验、`1→0` 漂移清零 PASS |
| **软件工具与开放科学打包** | 检索 v2（`910` 繁简组、`--tailo`、`--with-gloss`）、零 CDN 工作台、CLDF `90,408` 词形、TEI `19` XML、`CITATION.cff`/`.zenodo.json` | `test_corpus_search.py` `24/24`、`test_corpus_workbench.py` `10/10`、`test_cldf_tei_export.py` `7/7` |
| **学术论著与独立评审** | `PAPER_01`–`PAPER_05.md`（5 篇可投稿论文）+ `PEER_REVIEW_AUDIT_20261227.md` | 全库实测统计直连底库，零虚构参考文献，全套 SHA-256 载入 [`DELIVERABLES_MASTER_CATALOG_20261227.md`](../DELIVERABLES_MASTER_CATALOG_20261227.md) |

---

## 6. 同步至史学理论仓库（`minnan-historiography-book`）的明确落点

为便于本阶段工程突破直接沉淀为“计算生成式文史”理论范式的最新实证章，同步时请以以下三份文件为锚点：

1. **核心方法论全文**：[`docs/papers/PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md`](../papers/PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md)（完整提炼四条可迁移公理、十二条硬刹车清单与 §6.3 RSI 范式同步摘要块，可直接对接 `minnan-historiography-book` / `minnan-historiography-paradigm`）。
2. **完整工程演进链**：`RSI-20261224-01`（配额熔断根因与治理）→ `RSI-20261226-01`（短命多轨 Mega-Swarm 与六环互证）→ **`RSI-20261227-01`（本文：16 工人零冲突 DAG、防漂移 QA 三道闸门与确定性开放科学交付）**。
3. **全量可复核哈希底账**：[`docs/DELIVERABLES_MASTER_CATALOG_20261226.md`](../DELIVERABLES_MASTER_CATALOG_20261226.md)（Waves 1–9）+ [`docs/DELIVERABLES_MASTER_CATALOG_20261227.md`](../DELIVERABLES_MASTER_CATALOG_20261227.md)（Waves 10–14 完整补编）。
