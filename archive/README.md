# archive/ — 历史档案区

**整理日期：2026-12-22（ZCode→Antigravity 交接前清理，用户指示「该整理的整理、该归档的归档」）。**

原则：**只移动、不删除、不改写内容**。所有归档文件按原字节保留；文中互引路径保持历史原貌，按下表映射解析。回执/审计 JSON 属冻结证据记录，**严禁编辑内容**。

## 目录结构与来源

| 目录 | 内容 | 来源 |
| --- | --- | --- |
| `handovers/` | 历代交接书与执行指令：`CODEX_BRIEF.md`、`CODEX_TO_ZCODE_HANDOFF_20261119.md`、`ZCODE_PREP_REPORT_20261119.md`、`ZCODE_GLM_全自动执行指令.md`、`20261123_ZCODE_TO_CODEX_韵书转写技术方案.md`（+PDF SHA-256 清单） | 原仓库根目录 |
| `founding_docs/` | 构架宪章：`早期闽南_西班牙双语历史文献工程化整理与校订总体方案_v3.0.md`、`首席架构师审定意见与最终定案指令_v3.1_FINAL.md` | 原仓库根目录 |
| `codex_era/` | Codex 施工时代（2026-11-05 ~ 11-18）全部回执、审计、进度与教训文件 84 个：`codex_progress_M0–M6.md`、`codex_lessons_draft.md`、`codex_rsi_proposals.md`、`codex_M0_*`、`codex_M1_batch*/audit*`（含 p0265 回退、声调对齐等事故记录）、`codex_M2_modifier_audit.md`、`codex_M4_*`、`codex_M5_*`、`codex_M6_*`、`codex_R_*`、`codex_pipeline_*`、`codex_local_htr_*`、`codex_rollback_replay_audit.md`、`codex_seal_fault_injection.json` | 原仓库根目录 |
| `codex_era_scripts/` | Codex 时代一次性构建/切片/校验脚本 22 个（`build_certified_batch_*.py`、`build_blind_reading_*.py`、`slice_pages_0061_0070.py`、`verify_all_step0_and_step1.py` 等） | 原仓库根目录 |
| `codex_pilots/` | 试点/恢复候选目录：`codex_M0_recovery_candidate/`、`codex_M1_pilot/`、`codex_M3_pilot/`、`codex_M5_preview/` | 原仓库根目录 |
| `zcode_era/` | ZCode 时代已闭合的过程件：`zcode_workflow_design_20261119.md`（v1 工作流设计稿，已被 `docs/pipeline_v2_design.md` v2 设计取代）、`zcode_baseline_update_20261120.json`、`zcode_raw_alignment_p0283.json` | 原仓库根目录 |
| `reader_residue/` | 读者核图残片约 330 项（根目录 `_tmp_*.png` 约 200 张 + `_tmp_*` 复核目录约 90 个 + workspace 裁片）。会话级证据裁片，正式金标裁图在 `gold_standard/` | 原仓库根目录（未跟踪件，不入库） |
| `asset_zips_20261029/` | 初始迁移资产包 51 个 zip（2026-10-29 全量备份，内容已解包入库） | 原仓库根目录（未跟踪件） |
| `scratch_snapshots_20261222/` | 会话 scratch 快照 7 个目录（`_scratch_zcode_strips/`、`_scratch_zcode_rhymebooks_20261123/`、`_scratch_proof_wujie/`、`_scratch_zcode_workflow/` 等） | 原仓库根目录（未跟踪件） |

## 未移动、留在根目录的原因

| 项 | 原因 |
| --- | --- |
| `codex_M1_adk_queue_freeze.json` | `literature/tools/repair_batch_a.py` 以根目录相对路径读取（工具依赖，移动即断） |
| `codex_M6_preview/` | 混合目录：内含活跃释义刷新回执（`batch*gloss_refresh_receipt.json`、`wf_gloss_receipt_p0283.json`）与 v1/v2 释义试点草稿；被活跃进度文档按路径引用，整体保留 |
| `codex_ledgers/` | 现行修复/残余/互证台账 + `verify.py`，活跃 |
| `_external_refs/` | 甘为霖《厦门音新字典》本地库，`literature/tools/campbell_lookup.py` 根目录相对路径依赖；红线「不提交仓库」 |
| `architect_gatekeeper.py` | 首席架构师不可改验收门禁，路径被全库引用 |
| `zcode_progress.md`、`zcode_workflow_protocol.md`、`zcode_source_register.md`、`zcode_decision_ledger_20261119.md` | ZCode 时代现行进度台账 / 施工规约 / 信息源登记册 / 决策台账，活跃 |
| `docs/`、`gold_standard/`、`knowledge_briefs/`、`evidence_ledger/`、`tests/`、`literature/` | 现行文档、金标、知识库、台账、测试与数据核心 |

## 路径映射速查（活跃文档中已更新引用；历史文档内旧路径按下表解析）

| 旧路径（历史文档中的写法） | 现路径 |
| --- | --- |
| `codex_progress_M0–M6.md` | `archive/codex_era/codex_progress_M0–M6.md` |
| `codex_rsi_proposals.md` / `codex_lessons_draft.md` | `archive/codex_era/` |
| `codex_M1_batch*_seal_receipt.json` 等全部 `codex_M*/R*` 文件 | `archive/codex_era/`（`codex_M1_adk_queue_freeze.json` 除外，留根目录） |
| `CODEX_TO_ZCODE_HANDOFF_20261119.md` / `CODEX_BRIEF.md` / `ZCODE_PREP_REPORT_20261119.md` / `ZCODE_GLM_全自动执行指令.md` | `archive/handovers/` |
| `20261123_ZCODE_TO_CODEX_韵书转写技术方案.md` | `archive/handovers/` |
| `首席架构师审定意见与最终定案指令_v3.1_FINAL.md` / `总体方案_v3.0.md` | `archive/founding_docs/` |
| `zcode_workflow_design_20261119.md` / `zcode_raw_alignment_p0283.json` / `zcode_baseline_update_20261120.json` | `archive/zcode_era/` |
| 根目录 `_tmp_*.png`、`_tmp_*` 目录 | `archive/reader_residue/` |

## 附带清理

- 删除根目录空文件 `1`（0 字节，无引用）。
- `.gitignore` 新增：`_tmp_*.png`、`_tmp_*/`、`_external_refs/`——读者残片与本地参照库不再出现在 `git status`。
