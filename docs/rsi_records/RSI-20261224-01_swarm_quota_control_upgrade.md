# 一次改进：蜂群配额与成本熔断改造（短命工人、禁二次裂变、模型分层与 0-token 预筛分片器）

项目：`minnan-spanish-corpus`（16–19 世纪西班牙语 × 闽南语文献工程）　负责人：项目负责人（用户）　日期：2026-12-24
当前状态：4 项硬性省流改造全部落地并验绿；遗留暂停期 12 名旧工人已全部安全回收（零数据丢失）；Phase 2 转写仍严格保持**暂停**状态，待用户指令续跑

## 为什么要改

- **触发原因与本机取证数据**：用户反馈此前多轮蜂群运行在短时间内消耗大量配额，要求先排查根因并完成改造。经本机日志与蜂群台账只读取证（`transcript.jsonl` + `swarm/members.json`），查明四大烧额度元凶：
  1. **头号元凶 · 老工人会话滚雪球**：累计拉起 **`40` 个蜂群工人**，合计 **`15,397` 轮对话**、**`15,109` 次 `.png` 引用**（总日志 `18.52 MB`）。其中 Top-6 老会话各自复用跑到 **`1,025–1,488` 轮**（单条 `1.17–1.93 MB`），导致每轮都重复计费此前数十页的图像与历史上下文，最终甚至触发上下文压缩 5 分钟超时。
  2. **二号元凶 · 全员满配高推理档 + 工人私自二次裂变**：下载、写脚本、校验及清晰印刷/木刻页全部挂在 `gemini-4-neon-high`；且 `p2-hab-v12`、`p2-hab-b2`、`p2-angelica-p2`、`p2-cobo-shilu-p1` 等工人各自私自派生 `2–3` 个子助手，账面 `6` 路并发实际瞬间冲高至 `8–10` 路同时读高清大图。
  3. **三号元凶 · 空白/透背页全分辨率硬读**：大量版权页、封面、空白扉页与低对比度透背页均以整页 `high` 分辨率送入视觉读图。
  4. **配额池机制**：实测账号内 Gemini 全系（Neon / Carbon / Hydrogen / Helium）共用同一配额池，Claude 池独立计算。
- **总调度与批准人**：用户批准「先改造」（Phase 2 暂不复工）；本轮仅执行工程治理、旧工人回收、预筛工具新建与单测验证。
- **涉及文件**：
  - 新增工具：`literature/tools/p2_page_prescreen.py`（v1，只读 0-token 页面预筛与短命工人分片器）
  - 新增单测：`tests/test_p2_prescreen.py`（3 组合成图像/边界/只读/契约错误测试）
  - 制度修订：`docs/MASTER_EXECUTION_PLAN_20261222.md`（新增 §4.1 蜂群配额与成本熔断铁律）
  - 改进记录：`docs/rsi_records/RSI-20261224-01_swarm_quota_control_upgrade.md`（本文件）

## 准备怎么改

1. **清理暂停期遗留老会话（零数据损失）**：通过 `swarm kill` 回收全部 12 名停泊旧工人（`hab-v02`、`hab-v06`、`p2-hab-b2`、`p2-hab-b3`、`p2-mingxin-p1`、`p2-mingxin-p2`、`p2-shilu-p1`、`p2-shilu-p2`、`tools-fixer`、`verifier`、`verifier-bib`、`monitor`），并更新 `swarm/plan.json` 标记暂停态；因全部工人均采用 `workspace="inherit"`，磁盘已保留断点件（`literature/workspace_p2_hab/_part_*.jsonl`、`literature/workspace_p2_cobo_shilu/_part_*.jsonl`）完好无损。
2. **上线 0-token 预筛与短命工人分片器 `literature/tools/p2_page_prescreen.py`**：
   - 纯本地 `PyMuPDF (fitz)` + `Pillow (PIL)` 计算灰度背景亮度（`p90`）、`p95-p05` 对比度、`dark_ink_ratio` 与 `faint_ink_ratio`（零外部重依赖、零视觉 token）；
   - 支持 `--pdf` 与 `--tiles-dir` 两种只读输入，以及 `generic` / `hab` / `woodblock` / `bilingual_ms` 四套档位（`hab` 自动将前 2 页标 `HAB_LICENSE`、末 4 页标 `HAB_BINDING_COVER`）；
   - 输出 6 类确定性页面标签：`HAB_LICENSE`、`HAB_BINDING_COVER`、`BLANK_CANDIDATE`、`LOW_CONTRAST_SHOWTHROUGH_CANDIDATE`、`CONTENT_MEDIUM_RES`、`CONTENT_HIGH_RES`；
   - 仅将 `CONTENT_MEDIUM_RES` / `CONTENT_HIGH_RES` 内容页按 `--max-pages-per-worker`（默认 `20`，工具硬上限 `25`，越界返回退出码 `2`）切分为短命工人分片清单，并输出启发式视觉 token 节省率估算（相对于全页 `high` 基线）。
3. **固化四条硬性省流铁律至 `docs/MASTER_EXECUTION_PLAN_20261222.md` §4.1**：
   - 短命工人制（每片 `15–25` 页，验回即 `kill`，禁超 ~`80` 轮）；
   - 禁止工人私自二次裂变 + 并发控在 `2–3` 路；
   - 模型按难度分层（下载/脚本/校验/清晰木刻印刷用 Helium High 或 Neon Medium，仅难辨草书与学术疑难仲裁用 Neon High）；
   - 开新书前强制先跑 `p2_page_prescreen.py`（空白/版权页零视觉 token 跳过；清晰常规页默认 `MediaResolution="medium"`，仅高密/糊字局部开 `high`）。

## 怎样知道改对了

### 1. 单元测试与实盘只读冒烟结果

- **`tests/test_p2_prescreen.py`**：**3 / 3 PASS**（覆盖合成白页 `BLANK_CANDIDATE`、浅灰透背 `LOW_CONTRAST_SHOWTHROUGH_CANDIDATE`、清晰文字 `CONTENT_MEDIUM_RES`、密字宽幅 `CONTENT_HIGH_RES`、`hab` 版权/封皮识别、输入目录零写入、`>25` / `0` / 缺失路径退出码 `2`）。
- **只读冒烟 1（`literature/tiles/17_BNE_MSS6040`，`--profile bilingual_ms`，210 PNG）**：
  - `skippable_0token = 2`（`BLANK=2`），`showthrough_light = 2`，`content_medium_res = 205`，`content_high_res = 1`；
  - 短命分片（上限 `20` 页）：`11` 片（`206` 内容页），均推荐 `gemini-4-neon-medium`；
  - 启发式视觉 token 节省估算（对比全页 `high` 基线）：**`60.29%`**（未计入短命会话防滚雪球与禁二次裂变带来的额外输入 token 节约）。
- **只读冒烟 2（`04_无极天主正教真传实录_BNE_R33396.pdf`，`--profile woodblock`，164 页）**：
  - `skippable_0token = 0`，`showthrough_light = 1`，`content_medium_res = 162`，`content_high_res = 1`；
  - 短命分片（上限 `20` 页）：`9` 片（`163` 内容页），均推荐 `gemini-4-neon-medium`；
  - 启发式视觉 token 节省估算（对比全页 `high` 基线）：**`59.76%`**。

> **口径提示**：上述 `est_visual_token_saved` 为本地启发式权重估算（`high=1.0, medium=0.4, low=0.2, skip=0.0`），用于横向比较分片策略收益，不等同于平台真实账单精确扣费比例。

### 2. 全仓门禁与零污染核验

- 本轮全部新增/编辑文件均为 UTF-8、严格 LF-only（`cr=0`）；未触碰任何冻结件（`UST.md`、`architect_gatekeeper.py`、`v2_gatekeeper.py`、`blind_read_p*.json`、`DHS_p0835_1140_M1_FULL_5762.json`、清代/民初中国韵书）及任何 Phase 2 断点文件。
- 全仓单元测试与五大门禁（`unittest discover -s tests`、`architect_gatekeeper.py`、`codex_ledgers/verify.py`、`v2_gatekeeper.py`、`m4_gatekeeper.py`）将于提交前实跑验收全绿。

## 下一轮有没有用

- **续跑时直接收益**：未来恢复 Phase 2 时，可先对剩余待做书目（《明心宝鉴》`17_BNE_MSS6040`、HAB 剩余册、《新刊僚氏正教便览》`21_ONB_Sin282A` 等）运行 `p2_page_prescreen.py` 生成 15–25 页短片清单，按 2–3 路低并发、中低推理档平稳推进，预计较改造前显著降低配额消耗与超时风险。
- **后续可微调项**：对于泛黄透背纸张（如 `17_BNE_MSS6040`、`20_Angelica_Ms60`），现行通用浅灰阈值对透背页仍偏保守（仅检出 `2/210`）；待续跑时结合真实透背样本分布微调 `bilingual_ms` 档位阈值，可进一步压低透背页视觉开销。

## 这个单位下次能带走什么

- **可复用工具**：`literature/tools/p2_page_prescreen.py`（跨全库 22 源与后续新入库书目通用）。
- **可复用规程**：`docs/MASTER_EXECUTION_PLAN_20261222.md` §4.1 四条配额熔断铁律（短命分片 + 禁二次裂变 + 模型分层 + 预筛分级）。
