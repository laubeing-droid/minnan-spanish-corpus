# 一次改进：全历史施工审计、路线甲三门禁合龙与 ink_qa 判卷引擎 v1.2 修复

项目：`minnan-spanish-corpus`（16–19 世纪西班牙语 × 闽南语文献工程）　负责人：项目负责人（用户）　日期：2026-12-22
当前状态：局部测试通过（8/8 隔离回归 PASS + 三门禁全绿），后续真实批次待验证

## 为什么要改

- **本轮研究问题与任务范围**：接任全项目施工方后，按用户指示通读全历史施工记录（`PROJECT_HISTORY.md`、`LESSONS.md` L1–L30、`codex_lessons_draft.md` L31–L70、`codex_rsi_proposals.md`、历代交接书与 `v2_corpus/` 实盘产物），排查“工程组织老翻车、推进受阻”的根因，并完成路线甲在途件封存与 `ink_qa` 墨迹对账生产线收尾前检修。
- **明确交付与完成条件**：
  1. 三道只读门禁（`architect_gatekeeper.py`、`v2_gatekeeper.py`、`codex_ledgers/verify.py`）在干净工作树与远端同步状态下全部 `PASS`；
  2. `ink_qa` 既有 661 页读档零解析错，判卷/质检工具修复 8 项实测缺陷并通过 8 项隔离回归（含旧错样本与防误伤样本）；
  3. 版权衍生件（`strips/`、`crops/`、`snapshots/`、`keys/`）写入 `.gitignore`，推送前敏感残留清零。
- **总调度、执行者、独立复核者及最终批准人**：
  - 最终批准人：项目负责人（用户，2026-12-22 明确授权工程类故障按本仓 RSI 规程自主停机检修、测试通过后恢复推进，并每批审完直推 `origin/main`）；
  - 总调度与单写者：Antigravity（Gemini，主控会话）；
  - 独立复核边界声明：本轮代码与只读审计由主控与独立只读 `research` 子代理分工完成，但同属同一模型族——工程机械正确性由确定性脚本、门禁与单元测试背书，**不冒充跨模型或人工学术验收**；学术硬分歧仍保留 ADJ 证据卡交用户终裁。
- **预算与停止条件**：纯本地脚本/测试（0 视觉 token）；门禁或测试任一失败即停机检修；遇四类学术/版本/开卷/改标准决策必须停机报批。
- **材料及程序版本**：仓库 `HEAD = 3439db9`；`codex_ledgers/verify.py`、`literature/tools/refresh_ledgers.py`、`v2_tools/ink_qa_{prep,diff,pagecheck}.py`、`v2_corpus/ink_qa/reads/`（661 文件）。
- **原来期望**：
  1. `codex_ledgers/verify.py` 仅因在途台账未提交而失败；
  2. `ink_qa_diff.py` 与 `ink_qa_pagecheck.py` 同口径判卷、不吞错、按红线返回非零退出码。
- **实际发生（实测观察，与推测分离）**：
  1. **归档路径断链（126 处）**：2026-12-22 归档提交（`b5c60c3`/`cb0c483`）把根目录历史文件移入 `archive/codex_era/` 与 `archive/codex_pilots/`，未同步更新 `codex_ledgers/{REPAIR,INTERBOOK_FILL,RESIDUAL}_LEDGER.json`（125 处）与 `codex_ledgers/verify.py:41`（1 处）；且 `a9fbe3d` 漏提交 `BLIND_READ_MANIFEST.json`，若按普通思路回滚该文件会直接炸毁 `architect_gatekeeper.py`；
  2. **在途台账与 v2 实盘强绑定**：磁盘未提交 `ADK_ADJUDICATION_LEDGER.json`（SHA `be4e897d…`，含 112 页 Antigravity 判决，累计 9,065 已判）已被 `v2_corpus/checkpoint_stage2.json` 与 `V2_MIGRATION_RECEIPT.json` 逐字节锁定为第三证人——按路线甲冻结入库可保 100% 劳动成果与三门禁同时绿灯；
  3. **`ink_qa_diff.py` v1.1 与 `ink_qa_pagecheck.py` v1.1 存在 7 项实测缺陷**：
     - `ink_qa_diff.py:72-76` 把 `ᶜ`（送气）与 `ⁿ`（鼻化）混进同一个扁平 `sorted(marks)` 列表，直接把 `pᶜa` 与 `paⁿ` 判成一致（复发 RC2 缺陷）；
     - 两个脚本均 `except Exception: continue` 静默吞掉 `JSONDecodeError`，导致 5 条真实读档行（`read_p0374.jsonl:2,21`、`read_p0413.jsonl:15,17`、`read_p0630.jsonl:13`，因 `"note"` 含未转义 `\`）被静默丢弃（复发 L5/RC1）；
     - `ink_qa_diff.py` 的 `VARIANT_KNOWN` 计数为死代码（恒为 0）；`ink_qa_pagecheck.py` 的 `--ignore-gqu` 仍把 `gqu` 计入坏行分母扣分，且 `g2qu("gueng")` 算出 `"quueng"` 漏判 `gueng↔queng`；100% `unclear` 页（`judged==0`）被判 `bad=False`；两脚本退出码恒为 `0`；
     - `tok.endswith("r")` 在剥 `ᶜ/ⁿ` 之前运行（`chierᶜ` 未归一）；未忽略独立拉丁词 `l.`；纯上标归属与文档相反；
     - `ink_qa/reads/` 混入 2 个临时裁图目录（`_tmp_crops_p0173`、`_zoom_p0231`）；`.gitignore` 未覆盖 `v2_corpus/ink_qa/{strips,keys}/`、`pilot_m3/crops/` 与 `snapshots/`（存在 L12 版权泄露隐患）。
- **影响**：已生成的 661 页 `ink_qa` 既有看板存在 7 行以上口径偏差与 5 行静默丢失；历史 `codex_ledgers/verify.py` 无法作为有效验收闸；若直接推送 `v2_corpus/` 会把版权扫描图和教师文本推送至公开仓库。

## 准备怎么改

- **根因（已核实）**：
  1. 历史六大组织性根因（RC1 静默放行无退出码、RC2 有损归一混淆语义字符、RC3 跨文件/跨层联动失步、RC4 无锚盲读过度仪式、RC5 调度清单与交付对账混用、RC6 移动文件未查 JSON 台账引用）；
  2. `ink_qa` 判卷与质检工具各写了一套重复的 `norm_row/split_syl` 逻辑且缺乏单元测试。
- **改动（材料 / 流程 / 验收标准严格分开）**：
  - **数据与台账（路线甲冻结）**：保留未改动的 1,103 份 v1 `blind_read_p*.json`；提交磁盘有效 `BLIND_READ_MANIFEST.json`、112 份 `adk_verdict_p0284..p0395.json`、`ADK_ADJUDICATION_LEDGER.json` 及快照；修复 `codex_ledgers/` 125 处归档路径（100% SHA-256 不变）并运行 `refresh_ledgers.py`；修复 `ink_qa/reads/` 5 行 JSON 反斜杠转义（仅改 `"note"` 里的 `\`→`＼`，`ink` 零变动），移走 2 个临时目录至 `archive/reader_residue/`。
  - **流程与工具（RSI 编译）**：升级 `ink_qa_diff.py` 与 `ink_qa_pagecheck.py` 至 v1.2（共享单一 `split_syl/norm_row/gqu_equiv` 源码、`(total_c, total_n)` 行级双计数、修复 `gu↔qu`/`r→t`/`l.`、启用 `VARIANT_KNOWN`、修复 `--ignore-gqu` 与全 `unclear` 判定、严格退出码 `0/1/2` 绝不静默吞错）；补齐 `.gitignore` 防版权件泄露；新增 `tests/test_ink_qa_tools.py`（8 项回归测试）。
  - **验收标准**：**零改动**（`architect_gatekeeper.py` 与 `v2_gatekeeper.py` 均未触碰；红线阈值 90% 维持不变）。
- **不允许动的材料与文件**：`architect_gatekeeper.py`、全部 1,103 份 `blind_read_p*.json`、`UST.md`、`adk/adk_p*.json` 冻结队列、`_external_refs/`、源 PDF、`raw_blind/merged_seal_p*.json`。
- **授权与决定**：用户 2026-12-22 明确拍板路线甲 + 授权按本仓 RSI 规程自主检修工程缺陷 + 审完直推 `origin/main`。

## 怎样知道改对了

- **旧错误样本（8 项均在 `tests/test_ink_qa_tools.py` 实测）**：
  - `pᶜa` vs `paⁿ` → 必判 `MISMATCH_NEW` / `marks`（不再混淆）；
  - `chierᶜ` vs `chᶜiet` → `MATCH`；
  - `pōng siú : l. gūan siū` vs `pōng siú; gūan siū` → `MATCH`；
  - `guêng⁴` vs `quéng⁴` → `VARIANT_KNOWN` / `gqu`，且 `ink_qa_pagecheck --ignore-gqu` 计 `rate=100.0%`、退出 `0`；
  - 未转义 `\` 导致 `JSONDecodeError` → 显式打印 `PARSE_ERROR` 并退出 `2`；
  - 100% `unclear` 页 → `bad=True`、退出 `1`。
- **正常样本（防误伤）**：
  - `cuéᶜ` vs `cᶜué`、`pᶜa cᶜa` vs `pᶜacᶜa`、`táⁿ` vs `ta ⁿ` → `MATCH`；
  - `lâng lí` vs `âng í` → `MISMATCH_NEW`（`l.` 剥离不误伤正常 `l-` 声母词）；
  - `guêngᶜ` vs `quéng` → `MISMATCH_NEW`（`gqu` 不掩盖上标差异）。
- **实际执行与结果**：
  - `python -X utf8 -m unittest tests/test_ink_qa_tools.py -v` → **8/8 OK**；
  - `python -X utf8 codex_ledgers/verify.py` → **PASS**；
  - `python -X utf8 architect_gatekeeper.py` → **1,103/1,103 PASS**；
  - `python -X utf8 literature/workspace_m2_dhs834/v2_tools/v2_gatekeeper.py` → **G1–G7 exit 0 PASS**；
  - `python -X utf8 literature/workspace_m2_dhs834/v2_prototype/verify_v2_prototype.py` → **36/36 PASS**；
  - `reads/` 全量 661 份 JSONL 校验 → **0 解析错**。

## 下一轮有没有用

- **实际检查范围**：待下一批 `ink_qa` 真实新增页（`p0703`、`p0706–p0707`、`p0710+`）运行 v1.2 判卷与质检后补录。
- **当前结论**：**修改已完成，局部测试与全库三门禁通过，新批次实跑效果待验证**。

## 这个单位下次能带走什么

- **承担工作组**：程序组 + 总调度。
- **可复用做法**：
  1. 凡移动仓库文件，**必须同时 `git grep` 源码（`.py`）与台账（`.json`）里的路径引用**，且移动后跑全量门禁再提交；
  2. 判卷器与质检器必须共享同一归一函数，严禁复制粘贴两份实现；任何 `JSONDecodeError` 严禁 `except: continue` 静默吞行，必须显式记账并返回退出码 `2`；
  3. 公开仓库提交任何新子目录前，先查是否含衍生扫描图（PNG）或版权转写派生快照，先锁 `.gitignore` 再 `git add`。
- **适用条件与反例**：适用于全部 22 源与韵书侧线的确定性验证脚本；本改进只保工程判卷可靠，**绝不替代视觉核图或学术终裁**。
