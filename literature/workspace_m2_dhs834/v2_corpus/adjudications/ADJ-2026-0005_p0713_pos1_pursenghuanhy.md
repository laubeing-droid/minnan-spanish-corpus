# 裁决证据卡 ADJ-2026-0005（教师侧截断漏录候选：`p0713 L01` 不勝 `pûr séng huáⁿ hỳ` vs `pur séng`）
> **条目**：PDF p0713 / folio 679 / v1 position 1 —— 西语 `no ygualar ~ mucho. exíito. [疑:exceso]`
> **教师记录**：`UST_F0679_L001`（UST.md 第 15228 行）`P679 不勝 pur séng [put⁷-siŋ¹]`
> **v1 现值**：H `不勝`，M `pú̃ sēng huà hī̃`，R `mucho mal gozo`（v2 标为 `R_RELABELED_OVERFLOW_CANDIDATE`）
> **争议点**：手稿 M 栏完整写有四音节 **`pûr séng huáⁿ hỳ`**（后接行内西语例释 `mucho mealegro`），教师文本（UST）截断为前两音节 **`pur séng`**，漏录后两音节 `huáⁿ hỳ`（欢喜）
> **状态**：`OPEN — 待用户终裁`

## 左 · 手稿证据（zoom 7 墨迹条带）
- 条带路径：`literature/workspace_m2_dhs834/v2_corpus/ink_qa/strips/p0713_s1.png`
- SHA-256：`3c43547d45f9758dd9e31ff4ed4d21b2303f50cce042faf3cb0f548d46e547fa`
- 盲读转写（`reads/read_p0713.jsonl` L01）：`pur seng huaⁿ hy`（注：`pur上∧；seng上／；hua上／及ⁿ；hy上＼；后接西语释义 mucho mealegro`）
- 复核直视墨迹判读：栏顶 `ante. O.` 下方首行墨迹极清晰，从左至右一气呵成写作 **`pûr séng huáⁿ hỳ mucho mealegro`**——
  - `pûr`（顶部尖顶帽 `∧`）+ `séng`（长 s `ſ` + `eng` + 升斜 `／`）+ `huáⁿ`（升斜 `／` + 上标鼻化 `ⁿ`）+ `hỳ`（降斜 `＼`）；
  - 紧随其后为同墨迹西语例句释义 `mucho mealegro`（西班牙语 *mucho me alegro*，“我非常高兴”），语义精准对应汉语成语 **“不勝歡喜”**！

## 中 · 教师原文
- 答案键（`keys/teacher_key_p0713.json` L01，`UST_F0679_L001`）：
  - `hanzi`：`不勝`
  - `romanization`：`pur séng`
  - `readings_all`：`pur séng`
  - `ipa`：`put⁷-siŋ¹`
- 说明：汉字栏仅录词头 `不勝` 二字，疑因此教师侧转写仅照汉字字数截取前两音节 `pur séng`，将手稿同行例语 `huáⁿ hỳ`（歡喜）一并省去。

## 右 · v1 与第三方（甘字典旁证）
- v1 盲读：M 栏同样独立读出全部四音节 **`pú̃ sēng huà hī̃`**（并将行末西语 `mucho mealegro` 误拆入 R 栏作 `mucho mal gozo`），证实四音节 `pur seng huaⁿ hy` 确系原稿 M 栏正文；
- 甘字典（`campbell_lookup.py` 只读旁证）：
  - `勝`：台罗 `sing1` / 白话字 `seng`（p. 604，注：`擔當, 會當得, 夠極`）；
  - `歡`：台罗 `huann1` / 白话字 `hoaⁿ`（p. 201，注：**`歡喜, 就是 不止 得意 ê 意思`**）；
  - `喜`：台罗 `hi2` / 白话字 `hí`（p. 178，注：`khoàiⁿ活, 快樂, 歡喜`）。
  - 四字合成 `put-sing-huann-hi`（不勝歡喜），与西语 *mucho me alegro* 严丝合缝。

## 通俗说明与初判建议
1. **通俗解释**：原手稿这一行先写了“不勝”的读音 `pûr séng`，接着顺手举了一个完整例语“不勝歡喜”（`huáⁿ hỳ`），并用西班牙语注明意思 *mucho me alegro*（“非常高兴”）。教师底本可能因为左栏汉字只写了“不勝”二字，就把后面的 `huáⁿ hỳ` 截断省掉了，只留下 `pur séng`。
2. **初判建议**：倾向 **`MANUSCRIPT_WINS`（或双轨补全）**——保留 `pur séng` 为主词头读音、同时在 v2 外交/手稿层完整记录全行 `pûr séng huáⁿ hỳ`（并附注行内西语例释 `mucho mealegro`），避免原稿例语“不勝歡喜”在语料库中无声丢失。
3. **红线不变**：教师原件 `UST.md` **永不回写**。

## 用户终裁
- `[ ]` MANUSCRIPT_WINS（手稿胜：v2 完整收录手稿四音节 `pûr séng huáⁿ hỳ`，登记教师侧截断勘误 1 条，不改 `UST.md`）
- `[ ]` DUAL_TRACK（双轨折中：词头保留 `pur séng`，例语字段另存 `pûr séng huáⁿ hỳ` + `mucho mealegro`）
- `[ ]` TEACHER_WINS（教师胜：仅维持 `pur séng`）
- 签名/日期：________________
