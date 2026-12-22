# 一次改进：DHS v2 M4 全 10 轨道 4,744 / 4,744（100.0%）合龙、D7 M1 空壳回填、确定性装配与全仓六门禁闭环

项目：`minnan-spanish-corpus`（16–19 世纪西班牙语 × 闽南语文献工程）　负责人：项目负责人（用户）　日期：2026-12-22
当前状态：Phase 1 DHS v2 M4 全 10 轨道 **4,744 / 4,744（100.0%）** 闭环验收 PASS；确定性合龙装配 `1,103` 页 / `21,356` 条目（`0` unmatched、`0` 调码违规、`0` L12 泄露）；D7 M1 空壳回填 `4,821 / 5,108` 完成且封存原件零触碰；全仓六门禁 + 54/54 单元测试全绿；余下 4 项人工决策待用户终裁

## 为什么要改

- **本轮研究问题与任务范围**：继 `RSI-20261222-03` 完成全书 `1,091 / 1,091`（100.0%）墨迹盲读合龙后，Phase 1 进入 DHS v2 M4 覆盖层生产与发布装配，需在不触碰任何封存件（`v1 blind_read_p*.json`、`UST.md`、M1 封存主卷 `DHS_p0835_1140_M1_FULL_5762.json`、M2 `v2_corpus/pages/`、`V2_MANIFEST.json` 及既有门禁脚本）的前提下，完成五大工程闭环：
  1. 以纯视觉核图（优先消费既有 300dpi `literature/tiles/01_DHS/page_NNNN/`）逐条清账 M4 全部 10 条覆盖层轨道（共 `4,744` 条队列行），消除西语 L 栏高风险缺失、第 421 叶前后官话 R 栏断层与溢栏、14 页历史脏声调、8 页结构错位、11 页开篇补编、103 条教师独有行及 599 条未覆盖条目；
  2. 建立独立只读 M4 门禁（`m4_gatekeeper.py` v1.0，遵守 `docs/GATE_AMENDMENT_PROTOCOL.md` S1–S5），在生产期实时拦截 CRLF、L12 版权越界、非规范调码与队列漏/重行；
  3. 执行 D7 架构裁定批准的 M1 空壳 Core 0-token 确定性回填（`m4_m1_backfill.py`），生成本地私有（L12 已 gitignore）新卷 `DHS_p0835_1140_M1_V2_BACKFILLED.json` 与纯 ASCII 净空凭据 `M1_V2_BACKFILL_RECEIPT.json`；
  4. 构建确定性幂等合龙装配器（`m4_assemble_release.py` v1.0），将全部 10 轨道 M4 覆盖层与 `1,091` 页 `ink_qa` 盲读证言无损合龙为本地私有 `v2_corpus/m4_assembled/`（`1,103` 页）与可入仓零 UST 原文凭据 `v2_corpus/reports/M4_RELEASE_SUMMARY.json`；
  5. 将 M4 阶段沉淀的 17 世纪西语草书缩略语、马尼拉殖民词汇与官话 R 栏断层规律系统写入 `docs/western_handwriting_experience_base.md` v0.4。
- **总调度、执行者、独立复核者及最终批准人**：
  - 最终批准人：项目负责人（用户；全部学术硬分歧与阶段放行保持人工终裁）；
  - 总调度：`coordinator`；
  - 视觉生产与经验合成：`inkqa-714`、`inkqa-722`、`inkqa-730`、`inkqa-738`、`bib-hab`（含 `m4_r_overflow_audit.py` 与经验库 v0.4）、`bib-onb-aust`；
  - 门禁、回填、装配与回归测试：`tools-fixer`；
  - 独立复核与全仓六门禁终审：`verifier`（逐批跑 `m4_gatekeeper.py`、逐片抽检 300dpi 原图切片、逐字节校验 SHA-256 与 L12 防火墙；AI 复核仅背书确定性工程正确性，不替代用户人工学术终裁）。
- **材料及程序版本**：
  - `literature/workspace_m2_dhs834/v2_tools/m4_gatekeeper.py`（v1.0，800 行，只读 M4-G1..G4）
  - `literature/workspace_m2_dhs834/v2_tools/m4_m1_backfill.py`（v1.0，D7 M1 空壳回填）
  - `literature/workspace_m2_dhs834/v2_tools/m4_assemble_release.py`（v1.0，709 行，10 轨道确定性幂等合龙）
  - `literature/workspace_m2_dhs834/v2_tools/m4_r_overflow_audit.py`（1,263 行后 421 叶 R 栏溢栏分类器）
  - `tests/test_m4_tools.py`、`tests/test_m1_backfill.py`、`tests/test_m4_assembler.py`（叠加既有 `tests/` 共 54 项单测）
  - `literature/workspace_m2_dhs834/v2_corpus/m4_resolutions/m4_*.jsonl`（22 份覆盖层文件）
  - `literature/workspace_m2_dhs834/v2_corpus/reports/M1_V2_BACKFILL_RECEIPT.json` 与 `M4_RELEASE_SUMMARY.json`
  - `docs/western_handwriting_experience_base.md`（v0.3 → v0.4，307 行，42,543 B）
- **实际发生（关键古文献与手稿实证发现）**：
  1. **第 421 叶官话 R 栏断层精修与 4 页零星后 421 官话实证**：`p0455`（Folio 421）确认官话栏准确止于 `pos 11`（`典省寫`），其余 7 条排队行全为 `CUTOFF_BLANK`；对后 421 叶 `1,263` 条非空 R 栏全量审计并视觉抽检后，确认绝大多数为闽南语又读溢栏（`621`）、西语注溢栏（`295`）、残损/空标记（`284`）与汉字/标点噪声（`36`），同时实证检出 **4 页零星后 421 叶官话**（`p0459` F425、`p0572` F538、`p0591` F557、`p0621` F587，共 6 条 `CONFIRMED_SPORADIC_POST421_MANDARIN`）。
  2. **Folio 451（`p0485`）页缘复用 `F-` 小词表**：经原图复核为补录西语 `F-` 词条的复用页边小词表，不含官话 R 栏。
  3. **Folio 1102（`p1140`）末叶双栏 17 世纪高棉语（柬埔寨语）计数附录 `Contar`**：完整还原从 `1. Muey.` 至 `10000. Mo mun.` 的双栏数词对照表（含左栏底部潮损 4 处老实标 `UNCLEAR`，零猜字）。
  4. **10 处手稿物理叶码分界偏移**：经 `m4_lr3_teacher_only.jsonl`（103/103）与 `uncovered_entries`（599/599）全书互证，完整锁定 `F128/129` 至 `F1053/1054` 共 10 处教师叶码与物理页界偏移，不触碰 `UST.md`。
  5. **教师幽灵行与珍贵历史词条实证**：确认 `p0757` 对应教师记录 `UST_F0723_L006` 在原稿条带中不存在；`p1029 pos 16`（`雞籠淡水`）经 300dpi 原图复原西语释义 `tierra de isla hermosa a do estan los españoles -`（17 世纪西班牙人在北台湾鸡笼、淡水驻扎的直接语料证物）。

## 准备怎么改

- **覆盖层隔离与 L12 版权防火墙设计（严格分层）**：
  - **严格只读封存层**：v1 `blind_read_p*.json`（1,103 份）、`UST.md`、M1 封存主卷 `DHS_p0835_1140_M1_FULL_5762.json`、M2 `v2_corpus/pages/`（1,103 份）与 `V2_MANIFEST.json`、`architect_gatekeeper.py`、`v2_gatekeeper.py` 全程零改写。
  - **可入仓 L12 净空层**：22 份 `m4_resolutions/m4_*.jsonl`（严禁出现 `teacher_H`/`teacher_M`/`teacher_raw_line`/`teacher_text`/`ipa_raw`，仅允许 `teacher_record_id` 指针与独立手稿墨迹转写）、`M1_V2_BACKFILL_RECEIPT.json`（纯 ASCII）、`M4_RELEASE_SUMMARY.json`（仅 ASCII + 8 规范调码标签）、经验库 v0.4 及工具/测试脚本。
  - **本地私有衍生层（`.gitignore` 强隔离）**：`v2_corpus/m4_assembled/`（`.gitignore:40`，1,103 份 `v2_m4_pNNNN.json` + `M4_ASSEMBLED_MANIFEST.json`）与 `DHS_p0835_1140_M1_V2_BACKFILLED.json`（`.gitignore:44`）。
- **多轨道冲突消解与幂等装配机制（`m4_assemble_release.py` v1.0）**：
  - 每条跨轨重合记录（全书共 `505+` 处多轨交集）在 `entry["m4_overlay_resolutions"][track]` 下各自独立保留完整源文件名、行号、SHA-256 与原记录，绝不互相覆盖；
  - `active_m4_fields` 按确定性字段优先级合并（`structural_todo_8p → supplement → uncovered_entries → lr3_teacher_only → lr1_l_high_risk → lr1_r_pre421 → r_boundary_p0455 → r_overflow_audit_1263 → dirty_tone_14p`），其中 `r_overflow_audit_1263` 仅保留 `CONFIRMED_SPORADIC_POST421_MANDARIN` 行的有效 R 栏，`dirty_tone_14p` 最终锁定规范 8 调码；
  - `structural_todo_8p` 拆分产生的 18 条 `ROW_SPLIT` 以 `m4_row_origin = "M4_STRUCTURAL_SPLIT"` 显式附加并保留 `source_v1_position`，确保原 M2 `21,338` 条目守恒且 `4,762` 条覆盖层记录 100% 挂载（`0` unmatched）；
  - 装配产物不嵌入系统墙钟时间戳，重复运行逐字节幂等。
- **D7 M1 空壳回填机制（`m4_m1_backfill.py` v1.0）**：
  - 严格复用 `m1_hollow_audit.py` 空壳谓词识别全部 `5,108` 条空壳行，原样深拷贝 `654` 条非空壳已消歧条目；
  - 通过唯一 `(page_pdf, position_in_page)` 精确映射至 `v2_corpus/pages/v2_page_pNNNN.json`（主动拦截 `D01/D03/D04/D05` 在 `(1139, 1)` 上的 4 处锚点碰撞免于误覆），对 `4,821` 条已对齐教师行完成 H/M/IPA 回填与占位清零，同时完整留存 `legacy_m1_placeholder_raw` 与 `backfill_provenance`（含 `v2_page_sha256`、`teacher_record_id` 与 `ink_witness`）；其余 `287` 条无法对齐行保留为 `UNRESOLVED_UNALIGNED` 不强造。

## 怎样知道改对了

### 1. M4 全 10 轨道队列守恒与合龙总账（来源：`M4_RELEASE_SUMMARY.json` + `m4_gatekeeper.py`）

| 轨道名 | 文件数 | 队列目标 / 已解 | 拆分新增 | 实际挂载 | 未匹配 | 状态 |
|---|---:|---:|---:|---:|---:|---|
| `supplement_p0030_0035` | 1 | `159 / 159` | 0 | 159 | 0 | PASS (`INK_CORRECTED=152, UNCLEAR=6, V1_CONFIRMED=1`) |
| `supplement_p0036_0040` | 1 | `214 / 214` | 0 | 214 | 0 | PASS (`INK_CORRECTED=199, UNCLEAR=10, V1_CONFIRMED=5`) |
| `r_boundary_p0455` | 1 | `7 / 7` | 0 | 7 | 0 | PASS (`CUTOFF_BLANK=7`) |
| `dirty_tone_14p` | 1 | `221 / 221` | 0 | 221 | 0 | PASS (`tile_300dpi+ink_qa=213, tile_300dpi=8`) |
| `r_overflow_audit_1263` | 1 | `1,263 / 1,263` | 0 | 1,263 | 0 | PASS (`HOKKIEN=621, SPANISH=295, DAMAGE=284, HANZI=36, SPOTCHECK=27`; 6 条零星官话) |
| `structural_todo_8p` | 1 | `139 / 139` | 18 | 157 | 0 | PASS (`COLUMN_SHIFT_RESTORED=94, ALIGNED=34, ROW_SPLIT=27, V1_ONLY=2`) |
| `lr1_r_pre421` | 4 | `480 / 480` | 0 | 480 | 0 | PASS (`INK_CORRECTED=322, BLANK_CONFIRMED=153, UNCLEAR=5`) |
| `lr3_teacher_only` | 1 | `103 / 103` | 0 | 103 | 0 | PASS (`TEACHER_ONLY_MAPPED=102, BLANK_CONFIRMED=1`) |
| `uncovered_entries` | 4 | `599 / 599` | 0 | 599 | 0 | PASS (`V1_ONLY=444, BLANK=102, ROW_MERGED=37, INK_CORRECTED=11, UNCLEAR=5`) |
| `lr1_l_high_risk` | 7 | `1,559 / 1,559` | 0 | 1,559 | 0 | PASS (`INK_CORRECTED=1411, BLANK=124, UNCLEAR=10, ROW_MERGED=9, V1_CONFIRMED=5`) |
| **合计（10 / 10 轨道）** | **22** | **`4,744 / 4,744 (100.0%)`** | **18** | **4,762** | **0** | **ALL 10 TRACKS PASS** |

- **合龙语料总账（`v2_corpus/m4_assembled/`，`M4_ASSEMBLED_MANIFEST.json` SHA `5aae59d3...`）**：
  - `assembled_pages = 1,103`（其中 `841` 页命中 M4 覆盖层）；
  - `v1_entries_total = 21,235` + `teacher_only_entries_total = 103` = `original_v2_entries_total = 21,338`；
  - `m4_added_or_split_entries = 18` → **`assembled_entries_total = 21,356`**；
  - **`entries_touched_by_m4 = 4,048`**（唯一条目去重口径），`m4_records_applied = 4,762`，**`m4_records_unmatched = 0`**；
  - `ink_qa_read_pages_attached = 1,091`，`ink_qa_entries_with_witness = 20,312`；
  - 规范 8 调码全量统计：`2,218` 枚（`T00=233, T01=304, T02=351, T03=352, T04=369, T05=475, T06/T07=121, T99=13`），**`non_canonical_tone_violations = 0`**。

### 2. D7 M1 空壳回填验收总账（来源：`M1_V2_BACKFILL_RECEIPT.json`）

- 封存源件 `DHS_p0835_1140_M1_FULL_5762.json` SHA-256 `e79fdfd7...` 全程未变（`m1_master_sha256_unchanged = true`）；
- `total = 5,762` = `untouched_disambiguated (654)` + `backfilled_from_teacher (4,821)` + `unresolved_unaligned (287)`；
- `hollow_detected = 5,108 == queue_total_entries (5,108)`，`backfilled_with_ink_witness = 4,776`，**`remaining_placeholder_on_backfilled = 0`**；
- 未对齐 287 条明细：`TEACHER_UNCOVERED_ENTRY_PENDING_VISUAL = 130`、`STRUCTURAL_ALIGN_PENDING = 103`、`NO_V2_POSITION_MATCH = 50`、`DUPLICATE_M1_ANCHOR_COLLISION = 4`；
- 凭据文件纯 ASCII（`isascii=True`、`crlf=0`），零 UST 原文泄露。

### 3. 全仓六门禁 + 单元测试实跑结果

1. **`architect_gatekeeper.py`**：**PASS (exit 0)** — `656` disambiguated + `5,762` M1 master + `1,103 / 1,103` M2 覆盖不变量 v1.1 全绿；
2. **`codex_ledgers/verify.py`**：**PASS (exit 0)** — 台账来源、历史现值、互证候选引用、裁决数量及缺页清单全绿；
3. **`v2_gatekeeper.py`**：**PASS (exit 0)** — `G1–G7` 全绿（`20,371` 教师行守恒、`1,103` v1 原件与 `1,103` v2 页件 SHA 零漂移、`21,235` 条目守恒、RSI T1–T7 全绿）；
4. **`ink_qa_status.py`**：**PASS (exit 0)** — `1,091 / 1,091 (100.0%)`、`unread = 0`、`parse_err = 0`；
5. **`m4_gatekeeper.py --require-track <全 10 轨道>`**：**PASS (exit 0)** — `22` 份 JSONL、`M4-G1..G4` 零违规、`4,744 / 4,744 (100.0%)`；
6. **`python -X utf8 -m unittest discover -s tests`**：**54 / 54 PASS**（含 `test_ink_qa_tools` 19 + `test_m4_tools` 7 + `test_m1_backfill` 2 + `test_m4_assembler` 2 + 既有回归 24）。

### 4. 口径边界声明（口径重叠不可相加）

- **严禁跨口径相加**：
  1. `4,744` 条 M4 队列任务（`4,762` 条覆盖层记录）因多轨交集（例如同一条目同时涉及 L 栏、R 栏与脏声调）仅对应 **`4,048` 条唯一合龙条目**，且全部包含在 `21,356` 条 M4 合龙条目之内，不可把 `4,744` 或 `4,762` 加到 `21,338` 上；
  2. D7 回填的 `4,821` 条属于 M1 历史主卷（`PDF 0835–1140`，`5,762` 条）的本地衍生覆盖，与 v2 M2/M4 `21,356` 条及 `ink_qa` `1,091` 页高度重叠，绝不可相加；
  3. 本轮全部门禁通过仅证明工程守恒、L12 净空与盲读一致性，不替代人工学术终裁。

## 下一轮有没有用

- **实际检查范围**：Phase 1 DHS v2 M4 已在全书 `1,103` 页（`PDF 0030–1140`）、`10/10` 覆盖层轨道（`4,744 / 4,744`）、`1,091` 页墨迹盲读及 D7 M1 空壳回填上达成 100% 闭环并完成确定性本地合龙，可直接服务后续词典检索、音系建模与多源互证。
- **余下 4 项须由项目负责人（用户）终裁的挂账决策**：
  1. **Phase 0 版本猎手（version-hunter）下载放行**：外部馆藏目标书源的合规核验与实采授权；
  2. **Phase 2 B4 知识简报（7 组书系）人工签批**：审定 7 组后续古籍语料的入库优先级与体例约束；
  3. **`ADJ-2026-0001..0005` 暨 38 处高置信度教师样本（UST）疑误候选队列终裁**：全部维持 `OPEN — 待用户终裁`（`docs/rsi_records/DHS_INKQA_CANDIDATE_ADJ_QUEUE_20261222.md`），经用户拍板后方可在 v2/v3 裁决层定案；
  4. **M3 调标代码（`T00–T07`）↔ UST 声调映射表学术定案**：待用户终审映射规则后锁版进入音系重建层。

## 这个单位下次能带走什么

- **承担工作组**：程序组 + 核验组 + 视觉盲读生产组 + 文献编研组 + 总调度。
- **可复用做法**：
  1. **Overlay-Only + 独立只读门禁先行**：在大规模多代理并行生产前先上线 `m4_gatekeeper.py`（L12 递归防火墙 + 调码白名单 + 队列守恒），让每个分片交稿即过机审，实现 22 份文件、4,744 行零返工一次过关；
  2. **“本地私有合龙 + 纯净空汇总凭据”双轨产物模式**：受版权约束的完整合龙页件（`m4_assembled/`、`DHS_p0835_1140_M1_V2_BACKFILLED.json`）强制 `.gitignore` 本地隔离，同时输出零原文泄露的纯统计/SHA 凭据（`M4_RELEASE_SUMMARY.json`、`M1_V2_BACKFILL_RECEIPT.json`）入仓审计；
  3. **多轨隔离挂载 + 幂等确定性装配**：不写入墙钟时间、按轨道隔离存原始覆盖记录并附文件 SHA-256，既保证多轨重叠不丢证据，又保证任意时刻可逐字节复现；
  4. **单页经验即时反哺经验库**：将 17 世纪西语草书缩略语、马尼拉殖民词汇与官话 R 栏断层实证沉淀至 `western_handwriting_experience_base.md` v0.4，可供 Phase 2 其余 22 源古籍直接复用。
- **适用条件与反例**：Overlay-Only 架构、L12 递归防火墙与幂等装配模板适用于本仓全部古籍数字化管线；8 调码白名单与第 421 叶断层规则仅针对 DHS 本书，跨书迁移时须按具体文献体例重建规则；本记录绝不替代用户对 4 项挂账决策的最终裁定。
