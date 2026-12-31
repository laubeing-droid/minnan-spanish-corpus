# 17–18 世纪西班牙语 / 拉丁语 → 现代白话中文派生辅助释读层（Schema v2.0.0）

> **诚实声明（Verification & Coverage Disclaimer）**：本目录全部记录均为**确定性规则生成的未审辅助提示（`verification_status: "machine_unverified"`）**，`human_verified_translation` 字段全部为 `null`。表中“提示覆盖率（`hint_coverage_pct_not_accuracy`）”仅统计词库词级提示、候选短语规则或原书汉字对照的**命中覆盖率**，**绝不等于**完整句法翻译率或专家核定准确率。

## 一、严格隔离与唯一主键保障（A01 + A03 修复）

- **零篡改原稿**：本层仅位于 `derived_layers/spanish_latin_zh_glosses/`，构建过程对 `literature/workspace_*` 下所有封存外交体 JSONL 保持**严格只读**。
- **全局唯一 `record_id`（0 重复）**：直接复用 `corpus_search.extract_page_records()` 生成的新一代全局唯一主键（如 `B09_Diaz_1643_SBB:p0026:c1:r1:e1` 区分同页不同栏/行条目），构建时强制执行 `0 duplicate_record_ids` 校验。
- **逐字保留原墨**：每条派生记录的 `raw_western` 字段与原书外交体记录逐字节一致；缩写展开、词级提示、候选短语译文与待人工审定槽位严格分层隔离。
- **完全可复现、零视觉 Token**：由 `literature/tools/build_derived_glosses.py` 基于确定性规则一键重算生成。

## 二、分层诚实模式（Schema v2.0.0 字段说明）

| 字段名 | 说明 |
| --- | --- |
| `record_id` | 与 `corpus_search.py` 全库检索索引 1:1 对应的全局唯一主键（0 碰撞） |
| `raw_western` | 原书外交体西文/拉丁文原文（原封不动） |
| `expanded_western` | 展开 17 世纪西文缩写与 17–18 世纪拉丁学术缩写后的规范可读文本 |
| `lexical_hints_unreviewed` | 未审词典级关键词提示（word-level aid，非整句译文；无命中或版式项为 `null`） |
| `candidate_translation` | **仅当**命中明确短语/否定/介词与格规则时填写的未审候选译文，其余一律为 `null`（绝不把 `"No quiero."` 等否定句简译为裸“不、没有”） |
| `human_verified_translation` | 专家人工核定译文槽位（目前全库诚实置为 `null`，待专业历史西语/闽南语学者逐项审定） |
| `translation_tier` | 六级透明分类（见下表） |
| `verification_status` | 固定为 `"machine_unverified"` |
| `zh_gloss_plain` | 向后兼容的诚实白话展示串，强制携带分层前缀（如 `[候选译文·未审]`、`[词级提示·未审]`、`[汉西义项不合·待专业核定]`、`[未知/待专业核定]`） |
| `gloss_confidence` | 与 `translation_tier` 同值（已废弃误导性的 `lexicon_exact` / `hanzi_anchored` 标签） |
| `gloss_provenance` | 确定性规则与词库词根溯源 |

### 六级 `translation_tier` 分类说明

1. **`candidate_phrase_unverified`**：无汉字对照、但命中明确短语/否定句/与格介词规则（如 `Para ti.` → 给你／对你，`No quiero.` → 我不要／不愿意，`No es licito.` → 不合法／不被允许，`No le creere.` → 我不相信他）；仍属未审机器候选。
2. **`lexical_hint_only`**：无汉字对照且无整句规则，仅提供词典词级关键词提示（如长句仅列实词提示，绝不冒充完整句法译文）。
3. **`hanzi_parallel_unverified`**：原书本条自带对应汉字，列出原书汉字与西文词级提示/候选短语，但未经专家逐条校核汉西义项是否完全一致。
4. **`hanzi_spanish_mismatch_flagged`**：已检出原书汉字与西文义项明显不合的条目（如 `20_Angelica_Ms60` p.60 `Sombrero.` = 帽子 vs 原书汉字「帽匠」），显式标红待专业核定。
5. **`structural_only`**：页码、卷次、馆藏印章、纯罗马字注音例等非译文版式/书目行。
6. **`unknown`**：未命中词库或含未入库谓词的否定短句，诚实标注 `[未知/待专业核定]` 而不妄译。

## 三、全库 12 册统计（提示覆盖率 ≠ 翻译准确率）

- **总记录数**：**52,304** 条（唯一 `record_id`：**52,304**，重复：**0**）
- **人工核定数（`human_verified_count`）**：**0**（全部为 `machine_unverified`）
- **提示/对照覆盖率（`hint_coverage_pct_not_accuracy`）**：**77.32%**（仅表词级提示/候选短语/汉字对照覆盖比例，**非翻译准确率**）

| Book ID | 语种 | 记录数 | 唯一ID数 | `candidate_phrase_unverified` | `lexical_hint_only` | `hanzi_parallel_unverified` | `hanzi_spanish_mismatch_flagged` | `structural_only` | `unknown` | 提示覆盖率(非准确率) |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `17_BNE_MSS6040` | es | 3,226 | 3,226 | 3 | 3,121 | 0 | 0 | 10 | 92 | 96.84% |
| `20_Angelica_Ms60` | es | 940 | 940 | 0 | 0 | 939 | 1 | 0 | 0 | 100.00% |
| `19_BnF_Chinois9276` | es | 940 | 940 | 16 | 837 | 0 | 0 | 1 | 86 | 90.74% |
| `02_UB_Ms1027` | es | 907 | 907 | 0 | 20 | 884 | 0 | 1 | 2 | 99.67% |
| `22_AUST_Tomo211` | es_la | 294 | 294 | 2 | 192 | 67 | 0 | 16 | 17 | 88.78% |
| `B05_AUST_Tomo214Bis` | es | 474 | 474 | 74 | 393 | 0 | 0 | 4 | 3 | 98.52% |
| `B06_AUST_Tomo216` | es | 1,018 | 1,018 | 29 | 950 | 0 | 0 | 12 | 27 | 96.17% |
| `B10_Varo_1703` | es | 7,019 | 7,019 | 2 | 4,051 | 9 | 0 | 2,207 | 750 | 57.87% |
| `B09_Diaz_1643_Leiden` | es_la | 7,891 | 7,891 | 0 | 2 | 7,886 | 0 | 0 | 3 | 99.96% |
| `B09_Diaz_1643_SBB` | es_la | 7,092 | 7,092 | 0 | 4 | 7,086 | 0 | 0 | 2 | 99.97% |
| `B08_Bayer_1730_v1` | la | 11,343 | 11,343 | 1 | 8,060 | 40 | 0 | 2,141 | 1,101 | 71.42% |
| `B08_Bayer_1730_v2` | la | 11,160 | 11,160 | 0 | 5,764 | 7 | 0 | 3,821 | 1,568 | 51.71% |

## 四、一键复现与验收命令

```bash
python -X utf8 literature/tools/build_derived_glosses.py
python -X utf8 -m unittest -v tests/test_derived_glosses.py
```
