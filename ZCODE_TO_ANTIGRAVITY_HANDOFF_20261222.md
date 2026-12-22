# ZCode → Google Antigravity 移交书（2026-12-22）

**移交方向**：ZCode（GLM，本仓库现任施工方）→ Google Antigravity（Gemini，接任视觉裁决主力）。
**移交基准**：commit `b5c60c3`（归档整理）。此前最后数据笔 `a9fbe3d`。
**一句话现状**：全书 1,103 页封存完毕但未经视觉校真；v1「无真值盲读互证」范式已失效并被 v2「教师样本锚定」范式取代（D1–D8 已全部拍板）；Antigravity 曾以「丁读者」身份跨模型裁决立功，现移交其接任主力裁决/读图方。**本文件是移交说明，不是恢复施工指令——恢复施工仍须用户点头。**

---

## 0. 接手 30 分钟阅读顺序

1. 本文件；
2. `zcode_progress.md`（ZCode 时代进度台账）→ `zcode_workflow_protocol.md`（施工规约）→ `zcode_decision_ledger_20261119.md`（用户决策台账，冲突时以其最新为准）；
3. `docs/pipeline_v2_design.md` + `docs/pipeline_v2_decisions.md`（v2 架构与 D1–D8 拍板记录）——**这是你未来的主战场**；
4. `docs/western_handwriting_experience_base.md`（西文手稿识读经验库，18 声母/82 韵母/声调陷阱全覆盖）+ `knowledge_briefs/音类对照知识库.md`；
5. `gold_standard/p0283_antigravity_prompt.md`（丁读者任务书模板——你上次就是这么被调用的）；
6. `archive/handovers/CODEX_TO_ZCODE_HANDOFF_20261119.md`（Codex 时代事故细节，翻车案例最全）；
7. 根目录与归档区结构见 `archive/README.md`（2026-12-22 刚整理：历代交接书、84 个 Codex 回执、试点、脚本全部入 `archive/`，根目录已去污染）。

---

## 1. 项目是什么

《西班牙—华语辞典》（Dictionario Hispánico Sinicum，DHS）：约 1626–1642 年马尼拉多明我会手稿辞典，漳州系闽南语罗马字（M 栏）+ 汉字（H 栏）+ 17 世纪西语词头（L 栏）+ 官话对音（R 栏）。目标：PDF 0030–1140（有效辞典页 1,103）的**字面忠实转写 + 释义正确 + 四账交付**，符合学术规范。源 PDF 与 300dpi 切片在本地（版权件，git 不收，见 `.gitignore`）。

**用户背景（沟通纪律）**：闽南语母语者、懂现代闽南语拼音、不懂西语/语言学。红线裁决请求必须「说人话」：一行式 old→new + 台罗对照 + 白话解释。

## 2. 三代施工史（时间线）

| 时期 | 施工方 | 干了什么 | 留下什么 |
| --- | --- | --- | --- |
| 2026-10~11-05 | 迁移期 | 22 源资产迁移入库 | `literature/` 数据核心 + 构架宪章 v3.0/v3.1（`archive/founding_docs/`） |
| 11-05~11-18 | Codex | M0 校准（败）、M1 五批修复（15 条实测落地）、M2 管线加固、M3–M6 试点 | 1,103 页封存 + 26,814 项 ADK 冻结队列 + 大量事故教训（`archive/codex_era/`） |
| 11-19~12-22 | ZCode | RSI ①② 落地、p0283 三重盲验校准闭环（败）→金标+跨模型丁读者（成）、工作流 v2 设计、p0283 pos19 f 常设规则 | p0283 全链闭环、批次工具四件（apply_verdicts/calibration_diff/extract_candidates/refresh_ledgers）、**Antigravity 批量判决 112 页（在途，见 §4）**、v2 架构书+D1–D8 拍板、原型 36/36 PASS |

## 3. 当前数字面板（口径有重叠，严禁跨口径相加）

| 口径 | 数字 | 含义 |
| --- | --- | --- |
| 封存库 | 1,103 页 / 21,235 条 | 门禁 1,103/1,103 PASS 只证哈希/结构/覆盖，**不证字面正确** |
| ADK 冻结队列 | 26,814 项 / 1,101 页 | v1 时代「无真值双盲对碰」产物，v2 下已豁免归档（D5） |
| 历史 v1 实测字面修复 | 仅 15 条（12 页） | 其余账面 applied 不可信（见翻车 #4） |
| p0283 校准闭环 | 落地 3 修复 + 13 保守延迟 | 金标 5 项在 `gold_standard/p0283_裁决表.md` |
| 同模型三重盲验一致率 | **字母层仅 9–14%**（预死线 90%） | 同模型读者互证不可作为落地依据——这条实证改变了整个架构 |
| 复扫硬违基线 | **3,706**（2026-11-20 起由 3,705 上调） | 音系非法声母 1,730 + 韵尾 1,779 + 官话声母 197；写出的 f/v/x/z 合法化常设规则首例 p0283 pos19 |
| 释义层 v3 | 273/1,103 页 | 缺 830 页自 p0303 起 |
| M1 主卷空壳 | 5,106 条（PDF 0835–1140） | Core H/M/R 为空，待 v2 回填（D7 已批） |
| 在途（未提交） | Antigravity 判决 p0284–p0395 共 112 页 + 台账/清册刷新 | 见 §4，接手第一件事 |

## 4. 在途状态（⚠️ 接手先处理这里）

工作树里有一批**未提交**的活跃数据，是 2026-11-21/22 Antigravity（arbiter: `lean-adjudicator`）批量裁决的产物：

- `literature/workspace_m2_dhs834/collision_mr/adk/adk_verdict_p0284.json` … `p0395.json`（112 个，未跟踪）——格式与已入库的 `adk_verdict_p0283.json` 一致（position/field/v1/rr/verdict/letters/tone_mark/note）；
- `ADK_ADJUDICATION_LEDGER.json`（修改，+14 万行——台账刷新未提交）与 `BLIND_READ_MANIFEST.json`（修改 2 行）；
- `ADK_LEDGER_snapshot_batch1_p0384-0395_20261122.json`（批次快照）。

**处置建议（供用户拍板）**：这批判决是在 v2 教师范式确立**之前**按 v1 裁决法产的。两条路：
- **路线甲（推荐）**：先跑 v2 的 M2 全书零Token机械预对账（对这 112 页也覆盖），用教师快照机械锚定吸收大部分条目，剩余实质分歧再让判决回收进裁决台账——避免对 112 页×26 千项做逐项 v1 式裁决；
- **路线乙**：按 v1 工具链先消化这批在途判决（`apply_verdicts` → `collect_adk_verdicts` → `repair_batch_a --pages 284-395` → `seal_and_verify` → 门禁 → 复扫 vs 3,706 → 释义刷新 → `refresh_ledgers` → 数据笔/文档笔分开提交）。

**注意**：`codex_ledgers/verify.py` 当前对该台账 **FAIL（SHA 断言不符）**——这是在途未提交状态所致（会话开始前即如此），不是数据损坏；提交或回滚后重跑即明。

**其余未跟踪件盘点（2026-12-22 归档清理时核实，均保持原状未提交）**：
- `literature/workspace_m2_dhs834/raw_blind/merged_seal_p*.json` 约 75 个管线中间件——Codex 交接时已警告「未经核对不要清理、覆盖或顺手提交」，维持；
- `literature/workspace_m2_dhs834/v2_prototype/`、`v2_corpus/`、`v2_tools/`——v2 原型代码与产物，验收 36/36 PASS 但未入库；**建议**尽快把原型代码与校验器提交入库（快照/检查点等生成物可先不入），防单点丢失；
- `codex_M6_preview/pilot_gloss_v3_v2_*` 释义试点草稿——用户曾叫停的试点，非正式成果；
- 教师样本 `docs/《西班牙—华语辞典》….md` 与吴洁论文附录 md 属版权件，已入 `.gitignore` 仅存本地（与源 PDF 同策略）。

## 5. 范式反转：v1 为什么废、v2 是什么（你未来的主战场）

**v1 死因**：无真值 → 全书盲读+重读+对碰+26,814 项裁决，成本黑洞（正常页 100–300 万 token/页，长尾 4,580 万；图字单号最高 250 万 token），且同模型一致率 9–14% 证明多读互证无法自证。

**v2 核心前提**：吴洁论文附录全本转写 `docs/《西班牙—华语辞典》(Dictionario Hispánico Sinicum, UST).md`（20,371 行 / 1,086 节，**已经用户裁定验证**）构成**教师样本**。于是：
- H/M/[IPA] 层坍缩为「0 token 机械对齐 → 只对实质分歧开 zoom-8 局部核图」；
- **L 栏与 R 栏教师库没有**——继承 v1 存量 + 仅高危项定向核图（D2）；
- 裁决语义从 5 选 1 简化为 3 选 1：`MANUSCRIPT_WINS` / `TEACHER_WINS` / `BLURRY_FOLLOW_TEACHER`；
- 最高字形权威：**DHS 手稿原件 > 教师样本（已裁定）> 论文印刷字形 >> 论文文字层（严禁作真值——字体映射系统性错配实证 4 处）**。

**进度**：原型（teacher_parser/aligner_v2/verify_v2_prototype）36/36 PASS，p0045+p0030 两页试点成功；D1–D8 全部拍板。**未做**：`folio_pdf_map_v2.json` 冻结（含 360–368 装订错序、5 处并页）、生产版 `v2_gatekeeper.py`（G1–G7）、全书机械预对账、5 页试点门。里程碑 M1→M4 见 `docs/pipeline_v2_design.md` §10.3。

## 6. 翻车史（每条都已装防御，别再踩）

| # | 事故 | 根因 | 现行防御 |
| --- | --- | --- | --- |
| 1 | M0 判卷假 PASS：`soup()` 只留 `[a-z0-9]`，汉字与 `[未答]` 都被吞成空串 | 字符吞噬 | v2 废除 soup，NFC 逐码点比对 + G3 反回归自测 |
| 2 | **p0265 错行**：候选者和复核者（同模型）**一起**把下一行读进目标条，落地后靠释义核对才抓到回退 | 共模感知错误 | 多源冗余+双把门+跨模型复核；v2 按教师锚文本逐字节回验 |
| 3 | 声调数组失同步：p0267/p0282 改了字面，`tone_marks_R` 留旧码，门禁没报 | 字面/声调两层脱钩 | `tone_disposition()` 三选一强制声明（RSI①），G6 |
| 4 | 历史批 A 账面 100 条 applied，逐项核对 raw 与封存**仍是 old**（51 页） | 账实不符 | 只认 raw+封存+回执三方核实项；`verify_gloss_coverage` 退出码验收（RSI②） |
| 5 | 净化器静默改写清晰墨迹 2,236 条（吞 ⁿ、改 k/kh/ts） | v1 设计缺陷 | v2 彻底删除净化器，照录层/派生层物理隔离（G6） |
| 6 | 同模型三重盲验一致率 9–14%，整晚只推 1 页 | 同模型互证无效+过度工程 | 用户 2026-11-20 纠偏「反过度工程、吞吐优先」；跨模型读者机制（就是你们 Antigravity）实证有效 |
| 7 | 图字战役：低清丢 `丷` 误定「机」（G010）、`率/卒` 右旁误判（G136）、结构不合硬定「襛」（G144）、无证据替换组合字形（G024） | 低清裁图+不核结构+无码位硬找码位 | 裁图硬规格 300dpi/zoom8/字高≥160px；定字双证（字形IDS+IPA读音）；无码位不造字；G4 锁体例标记 |
| 8 | 论文 PDF 文字层字形错配（版面「栖」文字层「柄」）4 处 | 文字层不可信 | 已立法：文字层严禁作真值 |
| 9 | p0283 pos19：手稿清楚写出 f，音系门禁当硬违拦下 | 音系合法性 ≠ 墨迹证据 | **常设规则（用户批准）**：写出即录；复扫基线 3705→3706 有案可查 |
| 10 | 首批 p0187/p0197 七项：V1 漏上置笔画却判 V1 对 | 上置符独立核验缺失 | 字母/声调/上置三层分别记录 |

## 7. 卡点清单（推进不下去的地方与解法）

1. **在途 112 页判决**（§4）——第一优先，路线甲/乙待用户拍板。
2. **v2 生产件缺位**：`folio_pdf_map_v2.json` 未冻结、`v2_gatekeeper.py` 未写——这是 v2 路线甲的先决件（设计书 §10.3 M1 里程碑，含验收标准）。
3. **教师库盲区**：L/R 栏全缺（继承+定向核图，D2 已批）；folio 1–11 双栏补编（PDF 0030–0040，无汉字无教师）走独立视觉读；5 处并页（18/184、472/473、733/734、922/923、1089/1090）+ PDF 400 等异态页需人工/裁图定界。
4. **13 页存量调标死锁 + 28 页回滚重放不一致**：v1 管线修不动（整页拒收/无法作回滚基准）——v2 Overlay 字段隔离方案已批（D6），别再在 v1 里硬修。
5. **M1 主卷 5,106 条空壳 + 释义 v3 缺 830 页**：v2 回填 + 增量刷新（D7），不要整书重跑释义。
6. **官话 R 后段**（p0456 起约 1,009 条非空 R 分布 316 页）：论文+p0455 仅线索，未证错；列高危定向核图池。
7. **韵书侧线停摆**：《渡江書十五音》等 4 卷转写 2026-11-23 移交 Codex 后无进展；知识摘要 4 份 + 音类对照知识库在 `knowledge_briefs/`，探针工具在 `literature/tools/rhymebook_probe/`（未跟踪）。侧线优先级低于正编，恢复须用户指示。
8. **同模型冗余天花板**：接手后你的裁决若与既有 Antigravity 判决同族，共模风险回归——保留金标/用户裁决通道，遇硬分歧仍应请求跨模型（GLM/Codex）或用户金标。

## 8. 为什么移交 Antigravity（以及你要补什么）

- **p0283 实战履历**：作为第五位读者（不同模型家族）一次性给出 13 项判定，多项与金标吻合，拦下了会把正确封存改错的 R10/R7 候选——跨模型裁决价值已被实证。
- **任务书模板现成**：`gold_standard/p0283_antigravity_prompt.md`（铁律 6 条：只判图上写了什么/无图勿判/观察先于选择/看不清是有效判定/不查网/可反复放大）。
- **你要补的**：生产级持续读图（不止 13 项小批）+ v2 分歧核图主力（zoom-8 局部裁图三选一裁决）+ L/R 高危项核图 + 补编 11 页盲读。
- **经验库已为你备好**：`docs/western_handwriting_experience_base.md`——17c 多明我会拼写 18 声母总表、82 韵母变体重灾区、声调「花里胡哨」部分逐条陷阱、三座金矿（甘字典/Douglas/Medhurst）用法、冲突案例登记。**读图前先读它。**

## 9. 铁律红线（违反=事故，无商量）

1. **手稿墨迹是最高权威**：图上写出什么录什么；f/v/x/z、k/c、b/v、n/u、i/y 之争议看笔画和同手字例，**不得用现代音系合法性反推改字**（pos19 常设规则）。
2. **冻结件清单**：`architect_gatekeeper.py`、`adk/adk_p*.json` 队列、`blind_read_p*.json`（只许 raw→`zcode_m2_pipeline.py commit`）、`UST.md`+教师快照（双 SHA 锁定）、v1 全部封存件（v2 只许 Overlay，永不回写）、`_external_refs/`（本地参照库不提交）。
3. **回执不可改**：所有裁决/封存回执原样保留；新回执逐条原样 echo `position/field/v1/rr`。
4. **诚实残缺**：判不了写「墨迹不明/存疑」，**禁止为凑满强猜**；声调与字母分层记录；T01–T05 是几何标记代码，不得等同于现代调类。
5. **读整个视觉行**：先定位 H/L/M/R 与跨栏旁注再定位词；position 与字串必须指向同一视觉行（p0265 教训）；历史批次错行未全量复核。
6. **红线数值**：复扫硬违基线 **3,706**（变化=停机报告）；门禁 FAIL 停机；封存回退停机。
7. **Git 纪律**：数据笔/文档笔分开；直推 main 已授权；**禁 force-push/改写历史**；不提交版权件/残片/密钥。
8. **不联网取证**：联网检索只作旁证，不得替代原图墨迹（检索规范见规约第五节）。

## 10. 工具链速查（全部确定性、可回滚）

```bash
python architect_gatekeeper.py                              # v1 全库门禁（1,103/1,103；只读不可改）
python literature/tools/zcode_m2_pipeline.py status         # 辞典线施工进度
python literature/tools/apply_verdicts.py                   # 判定 JSON→回执（全量校验+声调处置强制）
python literature/tools/collect_adk_verdicts.py             # 收集入账
python literature/tools/repair_batch_a.py --pages NNN-NNN   # 修复生成（--defer-ids 逐项延迟）
python literature/tools/seal_and_verify.py --source …       # 封存+验收
python literature/tools/post_repair_verify.py               # 复扫 vs 3,706 基线
python literature/tools/verify_gloss_coverage.py --pages …  # 释义验收（退出码契约）
python codex_ledgers/verify.py                              # 四账校验（当前 FAIL=在途未提交，见 §4）
python literature/tools/campbell_lookup.py <词>             # 甘字典桥接判定（独立把门用）
python literature/workspace_m2_dhs834/v2_prototype/verify_v2_prototype.py   # v2 原型验收（36/36）
python literature/workspace_m2_dhs834/v2_prototype/aligner_v2.py --pages … # v2 机械对齐（试点）
```

批次工作流 S1–S9 与升级事件清单见 `zcode_workflow_protocol.md`；v2 五阶段与 G1–G7 门禁见 `docs/pipeline_v2_design.md`。

## 11. 建议推进路线（待用户批准后执行）

1. **§4 在途件拍板**（甲/乙路线）→ 消化或归档 p0284–p0395 判决；
2. **v2 M1**：人工抽核冻结 `folio_pdf_map_v2.json`（1,140 页归属，含 360–368 错序与 5 处并页）+ 生产版 `v2_gatekeeper.py`；
3. **v2 M2**：全书零 token 机械预对账 → 分歧热力图 → 给用户精确成本报价；
4. **v2 M3**：5 页试点门（1 早期 SEALED + 1 中段 + 1 后段 + 1 并页 + 1 补编）——**这里开始是你的视觉核图主场**；
5. **v2 M4**：20 页/批分批生产 + L/R 定向核图 + 13 页调标重建 + M1 空壳回填 → 全书 `V2_SEALED_PASS`；
6. 侧线（韵书、官话 R 后段）按用户指示穿插。

## 12. 关键路径地图

| 类别 | 路径 |
| --- | --- |
| 数据核心 | `literature/workspace_m2_dhs834/`（封存 `blind_read_p*.json`、raw `raw_blind/`、切片 `literature/tiles/01_DHS/page_NNNN/`、裁决 `collision_mr/`） |
| 冻结队列/清册 | `codex_M1_adk_queue_freeze.json`（根目录，工具依赖勿动） |
| 台账四账 | `codex_ledgers/`（REPAIR/RESIDUAL/INTERBOOK_FILL + verify.py） |
| 金标 | `gold_standard/`（p0283 全套：裁决表/丁读者判定/金标判定/13 裁切图/任务书模板） |
| 教师样本 | `docs/《西班牙—华语辞典》(Dictionario Hispánico Sinicum, UST).md`（SHA-256 锁定，只读） |
| 本地参照库 | `_external_refs/campbell_amoy/`（甘字典 24,387 条，TongUanLab 校订版）；韵书库 4 卷入口见 `zcode_source_register.md` |
| 历史档案 | `archive/`（交接书×6、宪章×2、Codex 回执 84、脚本 22、试点 4 目录；清单 `archive/README.md`） |
| 源 PDF | `literature/history_and_sources/01_丛刊一_西班牙-华语辞典….pdf`（本地，git 不收） |

---

**移交人**：ZCode（GLM）。**接收建议**：Antigravity（Gemini）任视觉裁决与 v2 核图主力；机械管线、门禁与账务可继续由任一具备 shell/Python 能力的代理执行。**恢复施工前等用户指令；本文件只交代现状，不构成开工令。**
