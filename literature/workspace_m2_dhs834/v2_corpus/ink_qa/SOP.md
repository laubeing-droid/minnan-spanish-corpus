# 全量墨迹对账生产线 SOP（作业规程 v1.0）
> **目标**：全书 1,092 页正编闽南语 M 栏墨迹逐行盲读，与教师样本（金标准）全量比对，产出逐批准确率看板 + 误读分族 + 新案队列；同时以全量练习固化"墨迹→字母/符形"识读准确率。
> **依据**：用户 2026-12-03 指令（从头对、全量墨迹、以教师样本对答案提升准确性）。
> **权威次序不变**：手稿原件 > 教师样本 > 论文印刷字形 >> 论文文字层。

---

## 生产线总览

```
备料器 ink_qa_prep.py        盲读（人/视觉读者）            判卷引擎 ink_qa_diff.py            沉淀
─────────────────────       ──────────────────────       ──────────────────────────       ─────────────
PDF 页区间 →                  每条带先盲读主笔转写，          read_pNNNN.jsonl × key →          dashboard.jsonl（批/页指标）
strips/pNNNN_sN.png          再对教师键，逐行记              N1–N6 归一 → MATCH/               new_cases_queue.jsonl（新案）
keys/teacher_key_pNNNN.json  MATCH / VARIANT / NEW /        VARIANT_KNOWN /                   经验库新符形/新陷阱条目
（教师键=判卷答案）           UNCLEAR 写入 reads/            MISMATCH_NEW / UNCLEAR_INK        新案→zoom 复核→ADJ 卡→终裁
```

- **备料**：`python ink_qa_prep.py --from 41 --to 44`（每条带 165pt 高、zoom 7；自动跳页首题字区）
- **判卷**：`python ink_qa_diff.py --batch-manifest manifest_batch_0041_0044.json`
- **批次节拍**：4 页/批（≈20 条带，适配单会话上下文）；全书 1,092 页 ≈ 270 批；跨会话滚动推进，顺序从 PDF 41 起严格递增。

## 盲读转写协议（reads/read_pNNNN.jsonl，逐行一条 JSON）

```json
{"type": "coverage", "pdf_page": 41, "strips": ["p0041_s1.png", "..."]}
{"pdf_page": 41, "line": 1, "ink": "choan", "verdict": "ok"}
{"pdf_page": 41, "line": 12, "ink": "queng", "verdict": "ok", "note": "ᶜ后置、调号∧族"}
{"pdf_page": 41, "line": 5, "ink": "oan seng; oan chin", "verdict": "ok", "note": "两读以.分隔"}
```

- **ink 字段**：只转写**字母主笔 + ᶜ/ⁿ 两个语义位**，调号符形写入 note（X=交叉状入声、―=平横、／=升斜、＼=降斜、∨=凹角、∧=尖顶、~=鼻化波、4=送气标）；判卷引擎剥音符，只对字母与 ᶜ/ⁿ 位。
- **盲读纪律**：先转写再对键；不得因键里有 i/û 就回填——u–a 之间短笔/悬点一律不写 i（经验库 §3.7）；音节尾 r 照实写（判卷引擎按 N3 归一为 t）。
- **verdict 取值**：`ok` / `variant`（对键不一致但落在已知变体族）/ `new`（不落任何已知族）/ `unclear`（墨损/污渍/透背，判为 T99）。
- **分隔符**：手稿 `.` `:` `;` `l.` 均照实记入 ink（引擎 N4 无视），但**分隔符数量与两读结构**要保真——多读行漏读一个读音算 NEW。

## 升级路径（判出 NEW / UNCLEAR 之后）

1. NEW：对该行 zoom 12 紧裁复核 → 落已知族则改判 VARIANT 并把"触发样例"补进经验库该条目（计次+1）；仍不落族则留队，攒满同族 ≥3 例 → 抽象新规则 → 用户过目入库。
2. UNCLEAR：zoom 复核仍不辨 → 记 T99，不猜。
3. **教师侧疑误**（ink 清晰且与教师冲突，如 ADJ-2026-0002 捀行）：出 ADJ 证据卡 → 用户终裁 → 判教师误则在教师勘误登记簿记账（**永不改教师文件**），判 ink 误则该行降 VARIANT。
4. 判卷引擎 N1–N6 归一规则修订 = 数据标准变更，须用户批准后改代码（版本号+1）。

## 指标与看板

- `dashboard.jsonl` 每批一行：rows / MATCH / VARIANT_KNOWN / NEW / UNCLEAR / PENDING。
- **质量红线**：任一批 MATCH+VARIANT < 90%（UNCLEAR 除外）→ 暂停推进，复盘是"我读错"还是"教师疑误"，复盘报告先出再续批。
- 累计口径（全书完成时）：行覆盖率 100%、NEW 归族率、教师疑误数、新符形发现数。

## 与既有资产的关系

- 教师样本 = 判卷答案，**永不回写**；本线不产出任何对 v1/教师/UST.md 的写操作。
- 经验库（`docs/western_handwriting_experience_base.md`）= 本线的知识沉淀层；生产线每批产出的新符形/新陷阱当场入库。
- L/R 高危核图、结构恢复、补编整读等原 M4 队列不受影响；本线为其中"墨迹准确性"专项，产出的判读规则反哺全部队列。
