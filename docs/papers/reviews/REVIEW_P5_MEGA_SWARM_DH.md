# Paper 5 Full-Mode Multi-Perspective Peer Review & Editorial Decision Report

## 审稿元信息（Review Metadata）

- **被审稿件**：`docs/papers/PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md`
- **中文标题**：短命多轨大蜂群、六环交叉审计与非破坏性覆层：16–19 世纪多语种历史文献的计算史学工程方法论
- **英文标题**：Short-Lived Multi-Track Mega-Swarm, Six-Loop Cross-Audit, and Non-Destructive Overlay: A Computational Historiography Engineering Methodology for 16th–19th-Century Multilingual Archival Corpora
- **稿件指纹（SHA-256，只读核验）**：`48fb3e5c82086aa6f17c8368c90eedce3a0e3bab76ab960e2b830fbf304cc5c8`（`343` 行 / `62,123` 字节，审稿全程只读，零修改）
- **拟投目标期刊标准**：*Digital Scholarship in the Humanities (DSH)* / *Journal of Data Mining and Digital Humanities (JDMDH)* / 《数字人文》
- **审稿模式**：`academic-paper-reviewer` Full-Mode（Phase 0 领域配置 + Phase 1 五位独立非重叠审稿人［EIC + R1 + R2 + R3 + 无分值 Devil's Advocate］+ Phase 2 编辑综合裁决与修订路线图）
- **审稿日期**：2026-12-27（Round 1）
- **最终编辑裁决**：**Major Revision（大修后重审）**

---

## Phase 0：领域分析与五人审稿专家配置卡（Field Analyst Configuration Card）

### 稿件画像诊断

| 维度 | 诊断结论 |
| --- | --- |
| **主学科 / 次学科** | 数字人文与计算史学（Digital Humanities / Computational Historiography） / 历史文献手写识别与多模态代理工程（Historical HTR / MLLM Orchestration）、文献校勘学与数字学术出版（Textual Scholarship & Digital Scholarly Editing） |
| **研究范式** | 设计科学研究（Design Science Research）+ 单语料库全周期工程实证案例报告（Single-Corpus Engineering Case Study） |
| **方法类型** | 确定性图像处理（预筛、SIFT+RANSAC+DP）+ 商业多模态大模型多代理转写与抽检 + 规则驱动派生层与标准数据导出（CLDF 1.2 / TEI P5 / CFF / Zenodo） |
| **目标期刊层级** | 国际顶尖/核心数字人文与语言资源方法论期刊（*DSH*［Oxford UP］、*JDMDH*［Episciences］、中文《数字人文》［清华大学出版社/中华书局］） |
| **当前成熟度** | 工程实现与内部账目高度详实，但学术体裁严重滞留于“内部项目复盘/技术日志”阶段；缺少外部对照基线、独立人类古文字学金标准验证、TEI/CLDF 国际学术规范对齐与双盲匿名化改造，**尚未达到 *DSH* / *JDMDH* 一轮外审即录用或仅小修的门槛** |

### 动态配置的五位非重叠审稿人画像

| 编号 | 审稿角色 | 专家身份设定 | 独立审稿焦点（严禁跨界重复） |
| --- | --- | --- | --- |
| **EIC** | 主编（Editor-in-Chief） | 曾任 *DSH* 副主编与《数字人文》编委的数字人文方法论资深学者，长期把关跨学科计算史学与语料基础设施稿件 | 期刊定位契合度、双盲审稿匿名化缺口、内部工程黑话向数字人文学理术语的转译、体裁规范、学术文风与 AI 写作痕迹 |
| **R1** | 方法论审稿人（Methodology & HTR/AI Evaluation） | 欧洲数字人文与文档分析实验室负责人，专攻历史文献 HTR（Transkribus / PyLaia / Kraken / eScriptorium）评测、统计抽样与大模型可复现性 | 缺失的 HTR/OCR 量化对照基线、盲抽 QA 样本量与置信区间、错误率指标（CER/WER/行级差异）界定、商业大模型版本漂移与成本可复现性 |
| **R2** | 领域审稿人（Textual Scholarship, TEI/CLDF & Digital Editions） | 数字学术出版与历史语言学数据标准专家，TEI Consortium 技术工作组成员、CLDF/FAIR 语料库审稿人 | TEI P5 校勘装置（`<app><lem><rdg>` vs `<choice>`）与 Schema 校验合规性、CLDF 1.2 FAIR 互操作性、“外交底本+非破坏性覆层”与传统系谱校勘的认识论张力、L12 版权隔离与可核验性悖论 |
| **R3** | 跨学科视角审稿人（Computational Historiography & Generalizability） | 比较全球史与批判性数字人文教授，研究跨帝国非拉丁/多语档案计算化与知识生产伦理 | 超越 16–19 世纪闽南/西语语料的跨档案可迁移性（奥斯曼、爪夷文、满汉老档、中美洲殖民文献）、AI 辅助档案整理的学术劳动/生态成本/殖民认识论伦理、国际计算史学理论对话 |
| **DA** | 魔鬼代言人（Devil's Advocate，**不打分**） | 专门针对核心论证脆弱点与逻辑断裂执行压力测试的对抗式审稿专家 | 最强反驳论证（“AI 批改 AI 作业”的循环验证、闭源商业 VLM 对学术可复现性的瓦解、工程复盘体裁冒充同行评审方法论论文）、分等级缺陷清单（含 Field-Norm Gating）、被忽视替代路径与框架锁定前提 |

---

## Phase 1：五位独立审稿人完整审稿报告

---

### 审稿报告 1：主编（Editor-in-Chief, EIC）

#### Manuscript Information
- **Title**: 短命多轨大蜂群、六环交叉审计与非破坏性覆层：16–19 世纪多语种历史文献的计算史学工程方法论
- **Review Date**: 2026-12-27
- **Review Round**: Round 1

#### Reviewer Information
- **Reviewer Role**: EIC（期刊主编）
- **Reviewer Identity**: 国际数字人文期刊（*DSH* / *JDMDH* / 《数字人文》）资深主编，专长计算史学方法论与大型历史语料库基础设施评审。
- **Review Focus**: 评估稿件与目标期刊定位的契合度、体裁成熟度、双盲审稿合规性、工程日志术语向学术话语体系的转译质量，以及整体学术叙事与行文规范。

#### Overall Assessment
- **Recommendation**: **Major Revision**
- **Confidence Score**: 5 / 5
- **Summary Assessment**: 本稿基于 1592–1838 年 18 部闽南—西班牙语、官话与新拉丁语历史文献（5,691 物理页、106,756 条记录），提出了一套融合文献学原则代码化、零视觉预筛与短命多代理协同、内部交叉审计及非破坏性覆层的历史语料工程方法论。就核心问题意识与工程坦诚度而言，本文直面多模态大模型处理古籍时的上下文膨胀、时代穿越与下游“叙事数字漂移”等真问题，具有切合 *DSH* / *JDMDH* / 《数字人文》读者的潜在价值。然而，从主编 desk-review 与同行评审体裁标准审视，本文目前存在严重硬伤：第一，全文充斥未经抽象转译的内部项目代码、冲刺波次编号与运维黑话（`Wave` 出现 59 次、`RSI-*` 8 次、`Mega-Swarm/大蜂群` 13 次、`L9–L35` 教训代码、`合龙`/`验绿`/`硬刹车`/`烧穿` 等），第 6.3 节更直接嵌入跨仓库内部同步元数据块，导致全文读起来像一份“内部研发复盘报告”而非面向国际学界的独立方法论论文；第二，稿件存在明显的双盲审稿匿名化缺口（参考文献第三部分 L340–341 直接暴露作者全名与 GitHub 个人账号）；第三，文献综述几乎完全缺席数字人文、HTR 与数字学术出版领域的国际主流对话。综合考量，本稿具备改造潜力，但必须进行结构性重写，故建议 **Major Revision**。

#### Strengths
- **S1：直面大模型史料工程的真实失败取证（§1.1, 表 1, §4.3）**。与大量只报喜不报忧的“AI+古籍”展示稿不同，本文详细披露了前期上下文滚雪球（`15,397` 轮、`15,109` 图引用）、时代穿越倒灌（`56` 处现代拼写）、模板化造假（`356` 条 `"tsu-tsu"`）以及发布前捕获 `51` 处“叙事数字漂移”（表 5）的实证记录，具有罕见的反思诚意。
- **S2：具有传播力的核心工程抽象（§2.1–2.2, §4.3）**。将 `VERIFIED_VARIANT` 与 `VERIFIED_ILLEGIBLE` 确立为一等学术裁定、将原始底本与只读覆层物理隔离、以及提出“叙事数字漂移（Narrative Numeric Drift）”概念，均精准击中数字人文学者的核心焦虑。
- **S3：全链路数据资产内部账目自洽（表 3, 表 4, 表 6）**。全库 18 部文献页数、记录数、字符数与交付清单元数据衔接严密，展现出高度纪律化的研究数据管理意识。

#### Weaknesses
- **W1：工程复盘体裁与内部黑话严重侵蚀学术可读性**
  - **Problem**：全文高频出现仅在本项目团队内部有指涉意义的代号与软件运维俗语，包括 `Wave 1–13` / `Wave 8A/8B`（共 `59` 次）、`RSI-20261224-01` / `RSI-20261226-01`（`8` 次）、`Mega-Swarm` / `大蜂群`（`13` 次）、`L3/L9/L11/L12/L14/L15/L16/L17/L18/L20/L21/L22/L26/L28/L29/L30/L35` 等 17 个未完整展开的内部事故编号、`补丁 P-04`（L67）、`ledger_4`/`TAG-5`（L67）、`qa-w8`/`qa-w10`/`qa-w11`/`qa-w12`/`w11-fixer`/`w13-web-workbench`（L204, L225, L230–233）、`swarm kill`（L116, L143），以及大量互联网工程口语（`合龙` 10 次、`护栏` 7 次、`验绿` 6 次、`硬刹车` 4 次、`第一性原理` 3 次、`烧穿` 2 次、`铁律` 2 次）。更突出的是，第 6.3 节（L296–302）以引用块形式直接放置“面向 `minnan-historiography-paradigm` 的 RSI 范式同步摘要块”，且 L5 标题元信息即声明“按递归自我改进［RSI］结构直接对接理论方法论体系”。
  - **Why it matters**：*DSH*、*JDMDH* 与《数字人文》的读者群体涵盖历史学家、古文字学家、文献学家与计算语言学家；他们既无义务背诵作者仓库中的 35 条内部教训编号，也不接受将内部跨仓同步备忘录作为期刊论文终节。这类表述会立即触发主编 desk-reject，被判定为“项目技术总结未完成学术论文转化”。
  - **Suggestion**：建立统一的“数字人文概念映射表”，将 `Wave 1–13` 改写为逻辑阶段（如“阶段 I：初阶转写；阶段 II：交叉审计与精修；阶段 III：派生与发布校验”）；将 `Mega-Swarm` 译作“短命多轨并行代理架构（ephemeral multi-track parallel agent architecture）”；删除所有内部工号（`qa-w11`、`w11-fixer`）与编号黑话（`L15`、`补丁 P-04`），改用学术概念指称（如“历史正字法污染事件”“规则级发布核验门禁”）；将第 6.3 节彻底移出正文，改置为线上开源仓库的 `SYNC_NOTES.md`，并补写标准学术结论节（Conclusion）。
  - **Severity**: **Critical**

- **W2：双盲评审匿名化彻底失效与对未公开姊妹仓的循环依赖**
  - **Problem**：参考文献第三部分第 1–2 条（L340–341）直接署明作者姓名 `Liu, Weibin` 及完整个人 GitHub 地址（`https://github.com/laubeing-droid/minnan-spanish-corpus` 与 `https://github.com/laubeing-droid/minnan-historiography-book`）；全文多处（L5, L6, L15, L45, L261, L278, L280, L296）高频直呼内部仓库名与姊妹理论书稿名《一种闽南文史的未来》（`minnan-historiography-paradigm`），而该书稿在参考文献中无正式出版信息、DOI 或审稿人可独立核验的公开页码。
  - **Why it matters**：*DSH* 与《数字人文》均实行严格双盲评审（double-blind peer review），暴露作者身份与个人仓库账号会导致稿件在初审阶段直接退修；此外，将第 6.1 节的核心理论框架（“五环范式”）锚定于作者自身尚未正式出版的内部书稿，使论证缺乏自足性。
  - **Suggestion**：投稿盲审版须全面匿名化所有作者姓名、GitHub 账号与仓库命名，改以匿名 OSF / Zenodo 匿名审稿包链接替代；将第 6.1 节改写为可独立阅读的理论讨论，不依赖未出版内部仓即可成立。
  - **Severity**: **Critical**

- **W3：严重缺席数字人文与计算文献学国际学术对话**
  - **Problem**：参考文献第一部分（L308–320）仅收录 11 篇二级研究文献，且 **100% 属于闽南语历史语言学与中西交流史**（van der Loon, Klöter, 周振鹤, 李毓中, 連金發, 高田時雄, 劉莉美, José, 吴洁）。全文竟无一篇关于历史手写识别（HTR）、多模态大模型古籍整理、数字学术出版（Digital Scholarly Editing）、TEI/CLDF 设计理论、FAIR 原则或大模型幻觉审计的同行评审方法论文献！
  - **Why it matters**：一篇定位为 *DSH* / *JDMDH* 方法论论文的稿件，如果不对标国际数字人文既有文献谱系，审稿人无法判断哪些机制属于真正的方法论创新，哪些只是对现有工程实践（如微批处理、双盲校对、单向数据管线）的重新命名。
  - **Suggestion**：新增独立“第 2 节：相关研究（Related Work）”或重构引言，系统评述并引用至少 15–20 篇国际 DH/HTR/DSE 核心文献（覆盖 Transkribus/Kraken 历史 HTR、LLM/VLM 历史文献转写评测、TEI/CLDF 数据建模、FAIR 与数字校勘学理论）。
  - **Severity**: **Major**

- **W4：行文残留 AI 写作高频标点、宣传性修辞及跨论文口径微瑕**
  - **Problem**：全文作者叙述中高频使用中文双破折号 `——`（正文 `12` 处，尤其 L292 单段连用 `4` 次 `——` 构成排比公理体）及英文摘要中成对长破折号（L23）；夹杂“一举完成”（L157）、“严丝合缝”（L200）、“双赢”（L66）、“从根源斩断”（L65）、“铁律”（L157, L236）等非克制的工程宣传或 AI 典型修辞；此外，L193 提及 Díaz 1643 共享汉字“初筛 `5,721` 共享汉字，Wave 8 治愈升至 `5,733`”，与姊妹论文 `PAPER_02` 及 `COMP_02` 采用的严格单字基线 `5,719 → 5,733 (+14)` 存在未加说明的 2 字口径差异（即 N4 协调项）。
  - **Why it matters**：高频破折号与夸张形容词会显著削弱国际人文期刊所要求的冷静、克制、精准的学理语域；未说明的统计口径差异则与本文 §4.3 高调倡议的“零漂移”形象相抵牾。
  - **Suggestion**：系统清理中文破折号与宣传性修饰词，改以标准学术句式表达；在 L193 明确注明 `5,721`（初筛未过滤口径）与 `5,719`（`COMP_02` 严格单字头口径）的统计边界差异。
  - **Severity**: **Minor**

#### Detailed Comments
- **Title & Abstract**：中英文标题过长且堆砌自造工程词（“短命多轨大蜂群”“Short-Lived Multi-Track Mega-Swarm”），建议精简并学术化（例如改为“Ephemeral Multi-Agent Orchestration, Cross-Witness Auditing, and Non-Destructive Overlays for 16th–19th-Century Multilingual Archival Corpora”）。摘要（L13–15）过载堆砌 20 余个微观数字与内部代号（`p0283`、`Wave 8A+8B`、`QA_W11`、`QA_W12`、`L12`），宜大幅压缩细节，突出“研究问题—核心架构—可复现评测结论—方法论贡献”。
- **Introduction (§1)**：§1.1 对多语种古籍物理与语言形态的刻画颇具现场感，但 §1.1 第 3 点过早陷入 `4,580 万 Token`、`200 元预算` 等细碎运维账目，冲淡了引言应有的学术问题建构。
- **Conclusion (§6.3)**：目前缺乏独立规范的“结论与未来研究（Conclusion & Future Work）”，§6.3 属于内部仓库交接文档，不可留在期刊正文中。
- **References**：格式混杂（第一部分混合中西文著录体例，吴洁 2021 缺授予院校；第三部分直接列出 15 个本地 Markdown/JSON 文件路径作为参考文献，不符合任何国际期刊参考文献体例，应改为“Data and Code Availability”声明与带版本哈希的公开归档索引）。

#### Questions for Authors
1. 本文拟投 *DSH* / *JDMDH* / 《数字人文》时，作者是否愿意将全篇基于“仓库迭代时间线（Wave 1–13）”的叙事重构为面向通用读者的“问题—方法—评测—讨论”标准方法论结构，并剥离 §6.3 内部同步块？
2. 参考文献中 `minnan-historiography-book` 与吴洁（2021）博士论文的正式出版/馆藏出处为何？在双盲审稿阶段，作者计划如何以匿名可核验方式提供代码与非受限纯文本语料包？

#### Minor Issues
- **Language / Grammar**：L60 出现“暴跌 `64.8%`”、L41 出现“烧穿 `200` 元预算”“磨 `4,580 万` Token”、L157 出现“一举完成”、L200 出现“严丝合缝”，均属口语或新闻化表达，须替换为标准学术用语。
- **Citation Format**：L319 `吴洁. 2021.` 缺少学位授予机构与地点；L342 将 15 个内部仓库文件路径打包为一条参考文献，须移入独立“数据与代码可用性声明”。
- **Layout**：L110–137 的 ASCII 流程图虽清晰，但投稿期刊时需转为高分辨率矢量图（SVG/PDF）并附规范图题（Figure 1）。

#### Dimension Scores (EIC)

| Dimension | Score (0-100) | Descriptor | Notes |
| --- | ---: | --- | --- |
| Originality (20%) | 74 | Adequate | 核心工程问题真实，但未通过国际 DH 文献综述确立增量边界 |
| Methodological Rigor (25%) | 52 | Weak | 缺少独立基线与外部评测设计（详由 R1 审查），工程案例化偏重 |
| Evidence Sufficiency (25%) | 60 | Adequate | 内部工程账目翔实，但外部验证与学术文献支撑严重不足 |
| Argument Coherence (15%) | 62 | Adequate | 逻辑主线可见，但受仓库时间线与内部同步块割裂 |
| Writing Quality (15%) | 50 | Weak | 内部黑话高频泛滥、双盲匿名失效、AI 破折号与宣传语域明显 |
| **Weighted Average** | **59.60** | **Major Revision** | `74×0.20 + 52×0.25 + 60×0.25 + 62×0.15 + 50×0.15 = 59.60` |

---

### 审稿报告 2：同行评审人 1（Methodology & HTR/AI Evaluation Rigor）

#### Manuscript Information
- **Title**: 短命多轨大蜂群、六环交叉审计与非破坏性覆层：16–19 世纪多语种历史文献的计算史学工程方法论
- **Review Date**: 2026-12-27
- **Review Round**: Round 1

#### Reviewer Information
- **Reviewer Role**: Peer Reviewer 1（方法论与 HTR/AI 评测严谨性专家）
- **Reviewer Identity**: 历史文档分析（Document Analysis & Historical HTR）与多模态 AI 评测实验室首席研究员，长期担任 *JDMDH*、*IJDAR* 与 *ICDAR* 审稿人，专精 Transkribus、Kraken/eScriptorium 基准评测与抽样统计推断。
- **Review Focus**: 审查本文的实验设计严谨性、外部 HTR/OCR 对照基线缺失、抽样 QA 统计效力与置信区间、错误率指标操作化定义，以及基于闭源商业大模型之算力与结果可复现性。

#### Overall Assessment
- **Recommendation**: **Major Revision**
- **Confidence Score**: 5 / 5
- **Summary Assessment**: 本稿呈现了一套规模可观的多语种古籍多模态转写与审计管线（18 部文献、5,691 页），其中零视觉预筛分片（`p2_page_prescreen.py`）、本地 SIFT+RANSAC+DP 跨扫描本页面对齐（§4.1）以及发布前 JSON↔Markdown 自动化防漂移断言（§4.3）是扎实、可复现的确定性软件工程组件。然而，从计算方法论与 HTR 评测科学的标准衡量，本文的核心实证声称存在四项严重的方法论缺陷：（1）全文断言传统 OCR 失效、多轨大蜂群有效，却未在任何分层抽样页面上给出与成熟历史 HTR 引擎（Transkribus PyLaia/TrOCR、Kraken/eScriptorium、微调 PaddleOCR）或单代理 MLLM 消融基线的量化对比；（2）全库核心准确度宣称（`0–2%` 主流差异率与两轮 `12/12` 盲审一致）既未定义底层指标（CER、WER 还是行级差异），也未报告每书抽样量 $n$、抽样框、统计置信区间及评估者间信度（$\kappa$/$\alpha$），且两轮 `24/339` 的盲抽样本量统计效力不足；（3）作为关键亮点的 `~60%` 视觉节省（表 2）系作者自设权重公式的启发式推算，而非真实 API 计费 Token 实测；（4）隐匿了底层商业 VLM 的具体模型型号、版本快照与提示词，使整个视觉生产层在模型迭代后不可复现。上述问题均直接动摇本文作为方法论论文的科学根基，必须 **Major Revision**。

#### Strengths
- **S1：确定性几何对勘方法清晰可复现（§4.1）**。针对 ÖNB 两版扫描本 `21` 页差额，采用纯本地 `PyMuPDF + CLAHE + OpenCV SIFT (nfeatures=350) + RANSAC + Needleman-Wunsch DP` 实现零视觉 Token 全本对齐，并报告了真匹配中位 `162` 内点 vs 非匹配 `≤8` 内点（`>20×` 信噪比）及严密整数核销方程，具备标准计算方法论的清晰度。
- **S2：精准定义并实证“叙事数字漂移”自动化拦截（§4.3, 表 5）**。将下游定量分析中的机读 JSON 与叙述文本脱节操作化为可执行交叉断言，实测拦截并清零 `51` 处人工肉眼极难发现的表格/正文回填漂移，具备极强的跨学科工具价值。
- **S3：显式区分错误、异体与不可辨三态指标（§2.1, 表 4）**。将校勘结果解耦为 `CORRECTED`、`VERIFIED_VARIANT`、`VERIFIED_ILLEGIBLE`，避免了常规 OCR 评测把合法历史异体误计为识别错误的评估偏差。

#### Weaknesses
- **W1：完全缺失与主流历史 HTR/OCR 及单代理消融实验的量化对比基线**
  - **Problem**：引言 §1.1（L41）与摘要（L13）直接断言“传统 OCR 因版式异构、草书连笔与纸背透墨而失效”，并宣称短命多轨大蜂群突破了多语种古文字学瓶颈。但通篇未提供任何对照组实验：既无商业/开源标准 OCR（如 PaddleOCR、Tesseract）或现代历史手写识别平台（如 **Transkribus**［PyLaia / The Text Titan］、**Kraken / eScriptorium**、开源微调 VLM 如 Qwen2.5-VL）在相同测试集上的 CER/WER 对比，也无**消融实验（Ablation Study）**来剥离“零视觉预筛”“`≤25` 页短命分片”“多轨并行”三项组件各自的边际贡献。
  - **Why it matters**：在 *JDMDH* 与 *DSH* 审稿中，脱离主流 HTR 基线谈“传统 OCR 失效”属于以十年前的稻草人替代当代前沿（Transkribus 与 Kraken 在 16–17 世纪西语草书与木刻版面切分上已有大量成熟公开模型，CER 常可低于 3–6%）。没有消融实验，读者无法判断性能究竟来自底层商业 VLM 自身能力，还是来自本文提出的“短命多轨蜂群”编排机制。
  - **Suggestion**：构建一个跨体裁分层公开评测集（例如从 18 书中分层随机抽取 `30–50` 页，覆盖木刻汉字、17 世纪西语草书、声调罗马字、双语对译与严重透墨页），由独立人类古文字学专家建立逐字金标准（Gold Standard Ground Truth），并同台评测：（a）Transkribus / Kraken（或 eScriptorium）历史 HTR 基线；（b）常规 OCR（PaddleOCR）；（c）单会话无预筛 MLLM；（d）本文预筛+短命分片管线，统一汇报 CER、WER、变音符精确率、耗时与实测成本。
  - **Severity**: **Critical**

- **W2：盲抽 QA 抽样设计、错误率定义与统计不确定性全面缺失**
  - **Problem**：表 3（L161–180）在“独立盲抽 QA 实测差异率”一栏仅给出模糊区间（`0–2%`、`0–5%`、`<1%`、`0–1.7%`、`0–0.1%`），既**未说明抽样方法**（整群抽样、简单随机抽样还是人工挑页？）、**未公布各书及全库的实际盲抽页数 $n$ 与总字符数 $N$**，也**未给出错误率的数学定义**：所谓 `0–2%` 究竟是字符错误率（CER，Levenshtein 编辑距离除以参考字符数）、词错误率（WER）、去声调符 CER，还是“行级差异比例”？此外，§4.2（L204）夸耀 Wave 8A+8B 两轮盲审达成 `12/12 + 12/12 = 100.0%` 一致，但在 `339` 项补丁中仅抽检 `24` 项（`7.1%`），每位专家仅抽 `3` 项；按二项分布精确 95% Wilson 置信区间计算，`24/24` 的单侧/双侧 95% 下界仅为 **`86.2%`**，单专家 `3/3` 的 95% 下界更低至 **`43.9%`**！且全篇未报告任何 Cohen's $\kappa$ 或 Krippendorff's $\alpha$ 评估者间一致性系数。
  - **Why it matters**：未定义公式的错误率不可跨研究比较；极小样本量下的“100% 一致”极具统计误导性，根本不足以排除高达 10–14% 的潜在裁定偏差；尤为致命的是，若“盲抽审计员”与“转写工人”出自同一商用 VLM 族系（§6.2 L294 隐晦承认“同族多代理……仍具共性盲区”），则 `0–2%` 测量的只是**同源模型一致性（intra-model agreement）**而非真实古文字学准确率。
  - **Suggestion**：（1）在方法节给出 CER、去标点/去变音符 CER、声调符 F1 与行级召回率的精确数学公式；（2）在表 3 中增补每书抽样页数 $n$、抽样字符数、点估计与 95% 置信区间（bootstrap 或 cluster-robust CI，考虑同页字符相关性）；（3）对 Wave 8 覆层至少扩充人类专家独立盲抽样本（如分层抽取 $n \ge 60$ 项），报告三态分类混淆矩阵与 Krippendorff's $\alpha$。
  - **Severity**: **Critical**

- **W3：商业 VLM 黑箱不可复现与 `~60%` 成本节省的启发式循环论证**
  - **Problem**：全文自称提供“可复现的计算史学工程方法论”，却在全篇隐藏了决定视觉转写质量的最关键变量：究竟使用了哪家厂商的哪几个多模态大模型、精确的版本时间戳（model snapshot ID）、推理温度（temperature）、系统提示词模板与并发限流配置？§3.3（L143）仅以极其含糊的“轻量高效档”“高推理档”一笔带过。同时，摘要（L15）与表 2（L151）主打的“省约 `60%` 视觉开销（`60.29%` / `59.76%`）”并非真实计费 Token 实测结果，而是表 2 附注坦承的**作者自设启发式权重公式**（`high=1.0, medium=0.4, low=0.2, skip=0.0`）——因为 `medium` 占比 `99.5%`（`205/206` 与 `162/163`），只要作者把 `medium` 权重设为 `0.4`，算出来的“节省率”必然在 `~60%` 附近！这在方法论上属于同义反复（tautology）。同样，`~3.5 小时` 吞吐量（§3.4 L157）高度依赖当时未披露的商业 API 并发配额与速率上限，脱离真实总输入/输出 Token 数、单页美元成本与硬件/配额规格后完全无法复现。
  - **Why it matters**：商业闭源前沿 VLM 每数月即发生静默权重更新或接口下线。若论文既不公开确切模型版本、提示词与真实计费 Token/美元审计账单，也不检验开源本地可冻结权重 VLM（如 Qwen2.5-VL / InternVL）上的表现，则两年后没有任何外部实验室能够复现本文的准确度、耗时或成本宣称。
  - **Suggestion**：（1）完整披露各阶段所用模型精确名称、版本快照日期、分辨率参数（像素尺寸/图像块 token 计费规则）、解码参数与完整提示词附录；（2）用真实 API 计费日志中的 `prompt_tokens`（区分图像输入 Token 与文本上下文 Token）、`completion_tokens` 与实际美元支出替换表 2 中的启发式 `0.4` 权重；若早期实盘日志缺失，须在 50 页对照样本上实测并报告精确计费对比；（3）补充至少一个开源可冻结权重 VLM 的对照评测，并明确讨论商业 API 版本漂移对长期学术可复现性的结构性威胁。
  - **Severity**: **Critical**

- **W4：`p0283` 校准惨败（`9.1%–13.6%`）与全库宣称（`0–2%`）之间缺乏因果归因桥梁**
  - **Problem**：§2.1（L55）报告 DHS `p0283` 四方无锚盲验的机械一致率仅为 `0/22 (0.0%)`，收窄至字母层亦仅 `2/22 (9.1%)` 至 `3/22 (13.6%)`。但到了 §3.4 表 3，全库 18 部文献的盲抽差异率却骤降至 `0–2%`。全文没有呈现任何中间校准实验来证明：是什么具体技术改动把 `86.4%–90.9%` 的分歧率压缩了超过 40 倍？抑或 `p0283` 测的是极其严苛的 17 世纪草书逐词四方全字段交集，而表 3 测的是不同体裁（如清晰木刻汉字或铅印拉丁文）下的两方宽松字符编辑距离？
  - **Why it matters**：若前后两个数字采用的是完全不可比的样本难度与度量口径，却并置呈现为“引入护栏前后”的改进叙事，极易造成夸大方法论净效应的归因错觉。
  - **Suggestion**：在同一 `p0283`（及 5–10 页同等难度的 17 世纪草书页）上，用完全一致的度量口径分别报告“无护栏基线”与“护栏+短命分片+精修后”的 CER、变音符准确率和人类金标准一致率，补全因果链条。
  - **Severity**: **Major**

#### Detailed Comments
- **§3.3 预筛器阈值（L141）**：`p2_page_prescreen.py` 依赖 `p90`、`p95 - p05`、`dark_ink_ratio`、`faint_ink_ratio` 四个特征分为 6 类，但全文既未公布四套档位（`generic`/`hab`/`woodblock`/`bilingual_ms`）的具体数值阈值，也未报告分类混淆矩阵（尤其是**假阴性率 False Negative Rate**——即真实含淡墨/小字的正文页被误判为 `BLANK_CANDIDATE` 或 `SHOWTHROUGH` 而被漏读的风险！）。仅靠 `test_p2_prescreen.py` `3/3` 单元测试远不足以验证图像分类器的召回安全性。
- **§4.1 六环雷达召回率（L191–198）**：表 4 仅能评估六环雷达的**精确率（Precision）**（339 个报警中 `46.6%` 为真错、`37.2%` 为异体、`16.2%` 为不可辨），却完全无法估计**召回率（Recall）**——即六环雷达漏掉了多少真实错误？在缺少随机全量抽检或人工注错基准（error-injection benchmark）前，称其精准锁定“最高价值疑点”缺乏统计支撑。
- **§2.3 反模板 Counter Gate（L76）**：批内评注重复 `>5` 次或拼写重复 `>6` 次即熔断的设计虽有创意，但在辞书与教理文献中，高频固定套语（如 `Idem`、`天主`、重复词头或套话释义）完全可能合法重复超过 6 次。建议说明如何避免误伤合法高频词条（False Positive Rate）。

#### Questions for Authors
1. 请明确给出表 3 中“独立盲抽 QA 实测差异率（`0–2%`）”的数学公式、每部文献的实际盲抽页数 $n$、抽样策略（随机还是定向），以及执行盲抽 QA 的审计员是人类古文字学家还是同系列 VLM 代理？
2. 表 2 的 `60.29%` 与 `59.76%` 视觉开销节省完全由作者设定的 `medium=0.4` 权重导出。请说明在所用商业 VLM 的真实计费机制下，`MediaResolution="medium"` 与 `"high"` 的实际图像 Token 比率是否确实为 `0.4 : 1.0`？若非如此，实测总计费 Token 节省率是多少？
3. 在 `p2_page_prescreen.py` 对全库 `~4,047` 页的实际运行中，被归类为 `BLANK` 或 `SHOWTHROUGH` 而跳过/降级的页面共计多少页？是否经人工全检确认零正文漏页（`FN = 0`）？

#### Minor Issues
- **Figures and Tables**：表 3 中 `01_DHS_Hispanico_Sinicum` 一行“独立盲抽 QA 实测差异率”列写为 `M2 门禁 1,103/1,103；Ink QA v1.2–1.3`，未给任何可比错误率数值，与其余 17 行的量纲不一致。
- **Statistical Reporting**：L60（$\chi^2=76.83$、$\chi^2=787.37$）与 L286（$\chi^2=39.90, p=2.68\times10^{-10}$）未标注自由度（$df$）、样本量 $n$ 及效应量（Cramér's $V$ / $\phi$），不符合量化语言学报告规范。

#### Dimension Scores (Reviewer 1)

| Dimension | Score (0-100) | Descriptor | Notes |
| --- | ---: | --- | --- |
| Originality (20%) | 70 | Adequate | 预筛分片、SIFT+DP 与防漂移终闸具工程巧思，但核心多代理转写缺基线对比 |
| Methodological Rigor (25%) | 46 | Weak | 缺 HTR 基线、缺错误率公式与置信区间、缺模型版本披露、启发式节省循环论证 |
| Evidence Sufficiency (25%) | 50 | Weak | 24/339 盲抽统计效力低，缺少独立人类金标准验证与召回率估算 |
| Argument Coherence (15%) | 58 | Weak | `p0283` 极低一致率与表 3 低差异率间存在未解释的归因断层 |
| Writing Quality (15%) | 56 | Weak | 关键技术参数表述模糊（“轻量高效档”“主流 0–2%”），缺操作化定义 |
| **Weighted Average** | **55.10** | **Major Revision** | `70×0.20 + 46×0.25 + 50×0.25 + 58×0.15 + 56×0.15 = 55.10` |

---

### 审稿报告 3：同行评审人 2（Domain Expert — Textual Scholarship, TEI/CLDF & Digital Editions）

#### Manuscript Information
- **Title**: 短命多轨大蜂群、六环交叉审计与非破坏性覆层：16–19 世纪多语种历史文献的计算史学工程方法论
- **Review Date**: 2026-12-27
- **Review Round**: Round 1

#### Reviewer Information
- **Reviewer Role**: Peer Reviewer 2（文献校勘学、TEI/CLDF 标准与数字学术出版领域专家）
- **Reviewer Identity**: 欧洲数字文献学与历史语言数据标准学者，TEI P5 指南（Critical Apparatus / Primary Sources 模块）长期贡献者，*Journal of the Text Encoding Initiative (JTEI)* 与 *Language Resources and Evaluation* 审稿人。
- **Review Focus**: 审查本文的 TEI P5 校勘装置编码规范性、CLDF 1.2 与 FAIR 互操作合规度、“不可变外交底本 + 非破坏性覆层”相对于传统文献学/系谱校勘学（stemmatology / digital scholarly editing）的认识论地位，以及 L12 版权隔离机制下的学术可核验性。

#### Overall Assessment
- **Recommendation**: **Major Revision**
- **Confidence Score**: 5 / 5
- **Summary Assessment**: 作者展现了对 16–19 世纪多语种历史文献物质形态与文献学底线的真诚尊重——特别是确立“墨迹唯一权威原则”、拒绝以现代音系或跨本证据强改清晰原墨、赋予 `VERIFIED_VARIANT` 与 `VERIFIED_ILLEGIBLE` 一等地位，以及坚持原始转写层与精修覆层物理分离。然而，从数字学术出版（Digital Scholarly Editing）、TEI P5 规范与 CLDF 1.2 FAIR 原则的专业标准审视，本稿在数据标准实操与文献学认识论上存在四项重要缺陷：（1）TEI P5 导出将单见证 OCR/转写纠错、异体确认与物理损毁混同编码于多见证校勘装置 `<app><lem><rdg>` 之中，既违背 TEI P5 第 11–12 章语义分工，亦未声明 ODD/Relax NG 模式校验，更**遗漏披露了仓库中旗舰文献 `01_DHS_Hispanico_Sinicum.xml` 因 `≤15 MB` 预算被截断为 `folio-indexed-representative` 抽样模式的重大事实**；（2）将仅经首次 VLM 识读（仍含 `0–2%` 至 `5%` 残差）的机器底稿冠以“不可变外交封存底本”之名，混淆了计算机的“字节冻结”与文献学的“外交校勘本（diplomatic edition）”；（3）CLDF 1.2 导出缺少 Concepticon 概念锚定、将三个历时/地域变体折叠为同一 Glottocode，且未说明 `339` 项覆层中仅 `162` 项进入 `forms.csv` 的映射衰减；（4）L12 版权隔离未结合国际馆藏 IIIF 持久图像 URI，造成外人无法核验原墨的验证悖论。建议 **Major Revision**。

#### Strengths
- **S1：准确把握历史音韵与古文字照录的认识论边界（§2.1）**。作者指出“以音系合法性反噬上游外交照录”将导致循环论证，并用 DHS `f/v/x/z` 原墨保留换取后续官话/闽南语定量分层的案例（L60），做出了极具说服力的文献学辩护；在 DHS 声调编码中坚持纯几何图形分类（`T00–T07`）而禁止依据入声韵尾反推（L65），是高度专业的古文字学编码直觉。
- **S2：将 `VERIFIED_VARIANT`（`37.2%`）与 `VERIFIED_ILLEGIBLE`（`16.2%`）确立为正式数据状态（§2.1, 表 4）**。在当前大量 AI 古籍工程追求“视觉顺眼、强行补全”的风气下，把物理涂黑（如《明心宝鉴》黑条删节）与刻版异体（如《便览》`沙膠覧民除`）锁死为显式学术状态，高度契合当代批判性文献学精神。
- **S3：清晰设计四账物理分离与版权三层切割（§2.2–2.3）**。区分“工程未完成待办账”与“古籍本体存疑”（L67），并区分公有领域古籍文本与现代图书馆数字化复制件的权利归属（L73），为东亚古籍开源项目提供了务实的合规参照。

#### Weaknesses
- **W1：TEI P5 校勘装置语义错用、缺少 ODD/RNG 校验，且遗漏披露旗舰辞书 `01_DHS` 被截断导出**
  - **Problem**：§5.4（L260）与表 6（L270）宣称交付“`19` 份标准 XML……以标准校勘装置 `<app type="wave8-overlay"><lem resp="#wave8-qa">...</lem><rdg type="diplomatic">...</rdg></app>` 永久并置底本与精修覆层”。这里存在三层专业硬伤：其一，按照 **TEI P5 Guidelines**（Chapter 11 *Representation of Primary Sources* 与 Chapter 12 *Critical Apparatus*），`<app><lem><rdg>` 专用于**多见证文本校勘（multi-witness textual collation）**，要求 `<rdg>` 以 `@wit` 指向 `<listWit>` 中定义的物理见证（如 Leiden 本 vs SBB 本、Angelica 本 vs BnF 本）；而本文 Wave 8 覆层修正的是**同一物理见证的机器初读误识**！在 TEI P5 最佳实践中，单一见证的抄写/转写错误更正应使用 `<choice><sic>...</sic><corr resp="#wave8-qa">...</corr></choice>`，保留历史原墨与规范化异体对照应使用 `<choice><orig>...</orig><reg>...</reg></choice>`，而 `VERIFIED_ILLEGIBLE` 物理污损/涂黑必须使用 `<damage>`、`<del rend="redacted">`、`<gap reason="illegible"/>` 或 `<unclear>`！将三类截然不同的文本现象硬塞入 `<app><lem><rdg>`，既违反 TEI 语义标准，也会导致下游校勘软件把机器 OCR 错字误读为历史异文见证。其二，全文仅提及“有效 XML”，完全未说明是否通过官方 **TEI P5 Relax NG Schema（`tei_all.rng`）** 或自定义 **ODD** 校验（仅通过 Python XML 解析器只能证 well-formed，不能证 TEI-valid！）。其三，经核查本仓库 `exports/tei/README.md`，为了迁就 `≤15 MB` 仓库体积预算，全库最大核心典籍 **`01_DHS_Hispanico_Sinicum.xml`（`1,103` 页、`21,235` 条记录）并未全量导出，而是被降级为 `folio-indexed-representative` 抽样模式（仅 `839 KB`，反而不及 `251` 页 Díaz 莱顿本 `2.86 MB` 的三分之一）**！论文 §5.4 对此关键截断只字未提，构成严重的覆盖度表述失真。
  - **Why it matters**：对于 *DSH* 和 TEI 社区审稿人，错误使用 `<app>` 与隐匿旗舰文献的抽样截断是直接决定拒稿或大修的硬伤；它破坏了“无损对接国际标准”的核心宣称。
  - **Suggestion**：（1）重构 TEI 编码或明确说明语义边界：单见证纠错改用 `<choice><sic><corr>`，异体确认用 `<orig>`/`<choice><orig><reg>`，不可辨用 `<gap reason="illegible">` / `<unclear>`，保留 `<app><lem><rdg wit="#leiden #sbb">` 给真正的跨本对勘（`COMP_01`/`COMP_02`）；（2）用 `jing` 或 `lxml.etree.RelaxNG` 对全部 19 份 XML 执行真实 `tei_all.rng` / 自定义 ODD 校验并在文中报告校验日志；（3）在 §5.4 与表 6 显式披露 `01_DHS_Hispanico_Sinicum.xml` 为 `folio-indexed-representative` 模式（或将完整版拆包托管至 Zenodo 以解除 15 MB 限制）。
  - **Severity**: **Critical**

- **W2：“不可变外交底本 + 非破坏性覆层”混淆了计算版本冻结与文献学外交校勘本的认识论地位**
  - **Problem**：§2.2（L65）将未经全量人工通校、仍残留 `0–2%`（HAB 高达 `0–5%`）机器初读错误的原始 JSONL 命名为“不可变外交封存底本（Immutable Diplomatic Raw Layer）”，并主张 Wave 8 仅通过外挂 `339` 条覆层即可实现“底本封存可溯源”与“研究文本可持续校勘”的双赢（L66）。
  - **Why it matters**：在数字学术出版与传统文献学理论（Sahle 2013；Pierazzo 2015；Driscoll 2010；Gabler 2010）中，“外交本（diplomatic edition / transcription）”指经人类校勘者逐字核对原件墨迹后的高可信文献再现，而“系谱校勘本（stemmatic/critical edition）”则是在清晰界定见证传承关系后建构的批判文本。本文实际上冻结的是**原始机器初识层（Raw Machine-Transcription Snapshot）**；当覆层仅覆盖全库 `106,756` 条记录中的 `342` 条（`0.32%`）时，若在 CLDF `Form` 字段和 TEI `<rdg type="diplomatic">` 中不加区分地将其标记为 `diplomatic`，极易诱使不熟悉内部工程史的历史语言学家把残余 VLM 误识当作 17 世纪真实原墨引用！
  - **Suggestion**：在认识论框架（§2.2 与 §6.1）中严格区分三层概念：（a）*Frozen Machine-Assisted Initial Transcription*（计算可溯源快照）；（b）*Ink-Audited Diplomatic Overlay*（经高清目验的外交精修层，仅这 `339` 条及人类终校段落享有真正外交级权威）；（c）*Comparative / Stemmatic Apparatus*（跨本对勘层）。在 TEI `<revisionDesc>` / `@cert` 与 CLDF 元数据中为未复核记录显式标注 `cert="machine-spotchecked"`，杜绝将机器快照升格为传统外交本。
  - **Severity**: **Major**

- **W3：CLDF 1.2 的 FAIR 互操作性（Interoperability）缺口与覆层映射衰减未说明**
  - **Problem**：§5.4（L259）宣称 CLDF 1.2 包“无损对接国际开放科学标准”，但存在三项具体缺口：（1）`parameters.csv` 收录 `33,378` 个概念，全部为本地归一化汉字/释义字符串，**未映射至 CLDF 生态的核心跨语言概念库 Concepticon**（List et al., 2016/2023），且未说明是否通过官方 `pycldf validate` 工具验证；（2）`languages.csv` 将时间跨度长达 246 年、横跨马尼拉/漳州/马六甲的三个闽南语变体（`nan-x-zhangzhou-17c`、`nan-x-manila-16c`、`nan-x-zhangzhou-1838`）全部挂接至同一个粗粒度 Glottocode `minn1241`，未利用 CLDF 标准历时/方言扩展字段区分文献学语种（doculects）；（3）核查 `exports/cldf/README.md` 可见，`forms.csv` 仅纳入了 `121 CORRECTED + 38 VERIFIED_VARIANT + 3 VERIFIED_ILLEGIBLE = 162` 条覆层裁定（占 `339` 项覆层的 `47.8%`），论文未交代其余 `177` 项覆层为何未能进入 CLDF（推测因非词表体裁或跨行文本未被词表抽取器纳入）。
  - **Why it matters**：FAIR 原则（Wilkinson et al., 2016）的“I（可互操作）”不仅要求文件符合 CSVW 语法，更要求概念与语种标识符能接入跨库语言学知识图谱（如 Lexibank / Concepticon / Glottolog）。隐去 `177` 项覆层的脱落与 `pycldf` 验证状态会削弱 CLDF 导出的学术可信度。
  - **Suggestion**：运行官方 `pycldf validate` 并在文中报告结果；至少为高频核心词（如 Swadesh 200 / Concepticon 常用概念子集）提供 Concepticon ID 映射；在 §5.4 明确说明 `162/339` 覆层进入 CLDF 词表的体裁过滤规则，并区分 `doculect` 与 Glottocode 的层级关系。
  - **Severity**: **Major**

- **W4：L12 版权防火墙与古文字学可核验性之间的“无图悖论”（缺失 IIIF 持久锚点）**
  - **Problem**：§2.3（L71–75）与 §5.3（L254）出于 L12 版权合规禁止分发原书扫描图，但在 TEI XML（L260 `<pb ed="pdf" facs="pXXXX"/>`）和离线工作台（`/api/tile`）中，页码锚点仅绑定于作者本地私有切分的 PDF 逻辑页码 `pXXXX`，而**未绑定到各藏书机构已公开发布的 IIIF Manifest / Image API 持久 URI**（事实上，本文所涉 BNE *Biblioteca Digital Hispánica*、ÖNB *Digital*、BnF *Gallica*、HAB *Wolfenbütteler Digitale Bibliothek*、Leiden *Digital Collections* 与 SBB *Digitalisierte Sammlungen* 绝大多数均已提供公开持久的 IIIF / PURL 图像链接！）。
  - **Why it matters**：本文最核心的认识论口号是“墨迹唯一权威”，并要求重大史学定论回归高清原图终裁（§6.2 L294）。如果外部审稿人或读者手中没有与作者完全一致的本地 PDF 拼页版本，仅凭 `<pb ed="pdf" facs="p0283"/>` 根本无法直达原始馆藏书影去复核 `VERIFIED_VARIANT` 或 `VERIFIED_ILLEGIBLE` 裁定！这就使 L12 防火墙在客观上制造了“无图可验”的闭环困境。
  - **Suggestion**：在不分发任何版权像素文件的前提下，于 TEI `<facsimile>` / `<pb @facs>` 及 `corpus_manifest.json` 中引入**官方馆藏 IIIF Image URI / PURL 页级映射表**（对于尚未开放 IIIF 的马尼拉 AUST 文献，标注精确卷叶号 `folio` 与馆藏索书号），从而合法合规地打通“纯文本开源仓库 ↔ 馆藏原墨图像”的学术核验闭环。
  - **Severity**: **Major**

#### Detailed Comments
- **Literature Review / Theoretical Positioning**：本文完全未引用数字学术出版与文献校勘学奠基文献，包括 Patrick Sahle (*Digitale Editionsformen*, 2013)、Elena Pierazzo (*Digital Scholarly Editing*, 2015)、Hans Walter Gabler (2010)、Lou Burnard / TEI Consortium (TEI P5 Guidelines)、Robert Forkel et al. (*CLDF*, *Scientific Data* 2018) 及 Mark Wilkinson et al. (*FAIR Guiding Principles*, *Scientific Data* 2016)。在 *DSH* 投稿前必须补全此理论谱系。
- **§2.2 六层单向隔离模型（L65）**：将 DHS 的 Layer 0–5 推广为全库三层隔离架构非常有启发，但建议画一张标准数据模型图（UML / ER Schema），明示 JSONL 记录主键、Overlay 补丁外键（`source_id + pdf_page + record_id`）及字段级冲突消解优先级，以解释为何 `339` 条补丁对应 `342` 条索引记录（表 3 附注未解释多对一/一对多原因）。
- **§5.1 派生译注层置信标尺（L246）**：`hanzi_anchored`（`16,919`）与 `token_gloss`（`21,515`）的透明分级值得肯定，但应从词典学角度交代：17 世纪多明我会西语词义（如宗教术语、马尼拉殖民行政词）经确定性单字词典逐词拼接（`token_gloss`）时，是否会因忽略短语语义组合性与历史词义演变而产生系统性误读？

#### Questions for Authors
1. `exports/tei/README.md` 显示旗舰辞书 `01_DHS_Hispanico_Sinicum.xml` 仅以 `folio-indexed-representative` 模式导出，为何正文 §5.4 与表 6 将 19 份 XML 一概呈现为完整分书文档？作者是否计划在 Zenodo 归档包中提供无截断的全量 `01_DHS` TEI P5 文件，并通过官方 `tei_all.rng` 校验？
2. 针对单见证机器转写纠错（`CORRECTED`）、刻版异体确认（`VERIFIED_VARIANT`）与物理损毁（`VERIFIED_ILLEGIBLE`），作者能否从 TEI P5 规范视角辩护为何选用多见证校勘元素 `<app><lem><rdg>` 而非 `<choice><sic><corr>`、`<choice><orig><reg>` 与 `<gap>`/`<unclear>`？
3. 在不违背 L12 版权防火墙的前提下，作者能否为已具备开放数字馆藏的 BNE、ÖNB、BnF、HAB、Leiden 与 SBB 典籍补充页级 IIIF URI / PURL 映射，使外部学者无需持有本地 PDF 即可核验原墨？

#### Minor Issues
- **Terminology**：表 3 附注（L182）提到“全库 `339` 补丁对应 `342` 条索引记录”，建议用一句注释说明 3 条多挂载记录的具体原因（例如一页多栏/复合词条共享同一页级补丁）。
- **References**：L343 将 CLDF 1.2、TEI P5 与 CFF 1.2.0 合并为一条无作者、无年份、无标准 URL/DOI 的泛指条文，应拆分为规范的学术/标准引用条目（Forkel et al. 2018；TEI Consortium 2024；Druskat et al. 2021）。

#### Dimension Scores (Reviewer 2)

| Dimension | Score (0-100) | Descriptor | Notes |
| --- | ---: | --- | --- |
| Originality (20%) | 72 | Adequate | 文献学原则代码化与三态裁定有特色，但覆层/多层标注在数字校勘学已有先例 |
| Methodological Rigor (25%) | 54 | Weak | TEI `<app>` 语义错用、无 RNG/pycldf 校验、未说明 `01_DHS` 截断与 CLDF 衰减 |
| Evidence Sufficiency (25%) | 56 | Weak | 缺失 IIIF 外部可核验锚点，“外交底本”定性与实际未校残差存在张力 |
| Argument Coherence (15%) | 60 | Adequate | 三层隔离叙事清晰，但外交本 vs 机器快照的认识论边界模糊 |
| Writing Quality (15%) | 54 | Weak | 标准导出章节偏工程清单化，缺乏文献学理论术语精准度 |
| *Literature Integration (R2 Focus)* | *42* | *Insufficient* | *零引用数字学术出版、TEI 理论、CLDF 与 FAIR 核心文献* |
| **Weighted Average** | **59.00** | **Major Revision** | `72×0.20 + 54×0.25 + 56×0.25 + 60×0.15 + 54×0.15 = 59.00` |

---

### 审稿报告 4：同行评审人 3（Cross-Disciplinary — Computational Historiography & Generalizability）

#### Manuscript Information
- **Title**: 短命多轨大蜂群、六环交叉审计与非破坏性覆层：16–19 世纪多语种历史文献的计算史学工程方法论
- **Review Date**: 2026-12-27
- **Review Round**: Round 1

#### Reviewer Information
- **Reviewer Role**: Peer Reviewer 3（跨学科视角：计算史学、比较档案学与方法论可迁移性专家）
- **Reviewer Identity**: 比较帝国史与批判性数字人文（Critical Digital Humanities）教授，研究跨欧亚及殖民时期多语种历史档案的计算化处理、知识基础设施政治与长时段史学方法论。
- **Review Focus**: 评估本文提出的工程方法论与四条公理在超越 16–19 世纪闽南/西语语料之外的跨档案可迁移性（阿拉伯—马来爪夷文、奥斯曼文书、满汉档案、中美洲殖民文献），审视 AI 辅助档案整理背后的劳动伦理、算力生态与殖民档案认识论，并检验其与国际计算史学理论的对话深度。

#### Overall Assessment
- **Recommendation**: **Major Revision**
- **Confidence Score**: 4 / 5
- **Summary Assessment**: 本文从 16–19 世纪马尼拉、闽南与欧洲跨文化接触档案出发，试图将一套高度定制的多代理语料工程管线升华为具有跨学科普适意义的“计算史学工程方法论”，并在 §6.2 提炼出四条可迁移公理。这种“从具体史料实践反哺一般方法论”的学术雄心非常值得鼓励，尤其在中文与亚洲数字人文界具有示范潜质。但从比较历史档案学与批判性数字人文的跨学科视角审视，本文仍存在三项关键盲区：（1）对“六环交叉审计”与“四条公理”的普适性估计过高，未充分剖析其成功高度依赖于本语料库特有的结构红利（双语辞书高冗余、平行抄本成对出现、明清刻本规律版心），因此未厘清迁移至单本连续叙事手稿（如奥斯曼 *siyakat* 税册、未标元音的爪夷文王室编年史、竖排连笔满汉《满文老档》或中美洲纳瓦特尔语/米斯特克语混合图画文书）时的失效边界；（2）完全回避了 AI 辅助档案整理中的伦理与劳动政治——既未致敬与反思支撑“3.5 小时冲刺”的数十年图书馆员与前辈学者隐形劳动，也未反思古文字学人才培养去技能化（deskilling）、前期逾 10 亿 Token 试错能耗的生态与财政不平等，以及在传教士殖民档案上叠加现代普通话确定性白话译注可能带来的殖民视域平滑化问题；（3）理论对话局限于作者自身的姊妹书稿，错失了与国际计算史学主流争鸣的契机。建议 **Major Revision**。

#### Strengths
- **S1：清晰捍卫“工程验收不等于史学裁决”的人文主权边界（§3.1, §6.1–6.2）**。在三层分权治理中，作者将清晰墨迹冲突终裁、版本替换、开卷知识过目与门禁修订四类权力锁定于人类研究者手中，明确反对将“AI 转写+校对”等同于历史研究本身，体现了成熟的历史学方法论自觉。
- **S2：兼顾专业学界与母语公众的离线可读性愿景（§5.1, §5.3）**。设计零外部 CDN 本地离线工作台与 52,304 条白话导读层，试图打破拉丁语/古西语文献仅限少数欧美汉学家垄断的阅读壁垒，使闽南母语社群得以重新触达自身 400 年前的语言遗产，具有鲜明的公共史学价值。
- **S3：提出具跨学科外溢潜力的“防叙事数字漂移”工作流（§4.3）**。该机制不限于古籍整理，对所有采用大模型辅助撰写的计量史学、社会经济史与数字档案研究都具有直接可移植性。

#### Weaknesses
- **W1：过度高估跨档案可迁移性，未剖析“语料互证质量放大律”在低冗余非平行档案中的失效边界**
  - **Problem**：§6.2（L292）将本文经验抽象为四条面向“更广泛的多语种古籍、方志与近代档案工程”的普适“公理”，仅在 L294 轻描淡写提及迁往新语料前需跑 `≤5` 单元试点门重校阈值。然而，本文核心亮点——Wave 7 六环零视觉交叉审计雷达（§4.1）——的惊人效能建立在本语料库罕见的**三重结构红利**之上：（a）存在双本平行抄本（Angelica×BnF、Leiden×SBB）支撑 Loop 1；（b）存在同源三部曲与多部跨时代闽南语词典支撑 Loop 2–3 的词汇/音译聚类互证；（c）明清木刻雕版具有高度稳定的众数列数（如半叶 9 列）支撑 Loop 5 漏列检测。试问：当方法迁移至其他经典低资源历史档案时，这一架构将遭遇何种结构性失效？
    - **阿拉伯—马来爪夷文（Jawi）手稿**：连写体高度上下文敏感、元音与辅音点（*i'jam*）频繁省略且缺乏大规模双语平行抄本，Loop 1/3/5 将大面积失效；
    - **奥斯曼帝国 *siyakat* / *rika* 财政与契约档案**：专用于加密速记的缩略连笔体、无规则栏位且每份文档多为孤本单件，无法依赖跨本互证；
    - **清代满汉合璧档案（如《满文老档》或军机处满文录副奏折）**：满文竖排草书首中尾形变剧烈且常与汉文呈意译而非逐词对译关系，Loop 4 逐行锚定失效；
    - **中美洲殖民时期多语文献（如纳瓦特尔语/米斯特克语 *títulos primordiales* 与图画—字母混合抄本）**：图文混排、非标准化拼音与口头传统变体使“正字法合法性雷达（Loop 6）”极易把真实本土方言误报为错误。
  - **Why it matters**：将高度依赖特定档案拓扑（高冗余双语辞书/平行教理书）的策略直接命名为“公理”，会误导跨学科读者对方法适用面的预期；真正的计算史学方法论论文应当给出清晰的**可迁移性矩阵（Transferability Matrix）**，标明哪些模块领域无关（如短命微批、覆层分离、防漂移断言），哪些模块强依赖档案结构前提（如六环互证雷达）。
  - **Suggestion**：在 §6.2 增加“跨档案可迁移性边界分析”专节与对比矩阵，明确按档案拓扑类型（平行多本辞书 vs 孤本连续叙事手稿 vs 非线性版面/图文档案），具体推演在 Jawi、奥斯曼、满汉与中美洲殖民文献中哪些环路可直接复用、哪些必须重构或退回人类专家密集介入。
  - **Severity**: **Major**

- **W2：缺失对 AI 辅助档案整理的学术劳动、去技能化、生态成本与殖民档案伦理的批判反思**
  - **Problem**：全文从头至尾采用纯技术效率叙事（“3.5 小时完成 4,047 页”“0 视觉 Token 扩展”），完全忽略了数字人文极其关注的四重伦理与政治维度：（1）**隐形学术劳动的遮蔽**：所谓“3.5 小时冲刺”之所以可能，是因为马尼拉、马德里、维也纳、巴黎、沃尔芬比特尔、莱顿与柏林的图书馆员、修复师与摄影师耗费数十年完成了物理保护、高清拍摄与编目，以及龙彼得、韩可龙、李毓中团队耗费数十年完成了文献考证与目录建构；正文对这类基础性人类劳动在工作流中的位置缺乏制度性致敬与成本核算；（2）**古文字学去技能化（Deskilling）风险**：如果新一代青年学者习惯通过确定性白话译注层（`52,304` 条）与 AI 筛出的 `0.32%` 裁图来读古籍，而非通读整卷手稿，长远看将如何影响高阶古文字学鉴辨能力的代际传承？（3）**算力能耗与全球南方档案的准入不平等**：§1.1 披露早期试错单次缓存失效即耗毁 `7.7 亿` Token、19 页烧 `3.25 亿` Token（合计超 `10 亿` Token），但全文只把这看作“省钱包预算”问题，未评估多代理试错的碳足迹，也未反思依赖昂贵商业前沿闭源 API 对东南亚、拉美等经费拮据的地方档案馆造成的数字鸿沟；（4）**殖民档案的认识论暴力**：18 部文献主体出自西班牙多明我会传教士与欧洲汉学家之手，其对闽南“生理人（Sangleys）”的分类与释义本身嵌有殖民与传教权力视角；将 17 世纪西语宗教/殖民语汇经确定性词典直接平译为现代普通话白话导读（§5.1），若不配设批判性语境提示，可能在不经意间掩盖历史权力不对称。
  - **Why it matters**：*DSH* 与 *JDMDH* 近年高度重视批判性数字人文（Critical DH）与负责任 AI（Responsible AI in Cultural Heritage）议题；一篇只讲吞吐速度与字节守恒、回避劳动伦理与档案政治的计算史学论文，会显得技术主义气息过重、人文纵深不足。
  - **Suggestion**：新增“§6.3（或独立 §6.3 伦理与社会影响）AI 辅助历史档案整理的劳动、生态与认识论伦理”，诚实纳入前期馆藏数字化与前辈整理之隐形劳动成本、讨论青年学者古文字学训练的防去技能化机制（如将覆层仲裁嵌入研究生研讨课）、量化并反思大模型碳排与开源小模型平权路径，并在白话导读层界面增加殖民史料语境说明。
  - **Severity**: **Major**

- **W3：计算史学理论对话过于内向化，未对接国际主流方法论争鸣**
  - **Problem**：第 6.1 节的理论升华几乎完全围绕作者团队自己的《一种闽南文史的未来》（`minnan-historiography-paradigm`）展开，未与国际计算史学及数字人文核心理论文献建立对话，例如 Jo Guldi & David Armitage (*The History Manifesto*, 2014) 关于长时段量化史学的争论、Lara Putnam (2016) 关于数字化检索制造“跨国盲区与去语境化”的经典警示、Katherine Bode (2018) 关于“作为批判性校勘本的数字语料库（Scholarly Edition as Data）”的论断、Ted Underwood (2019) 关于远读与可证伪建模的讨论，以及 Johanna Drucker (2020) 关于 *capta*（被建构的数据）而非 *data*（给定数据）的认识论批判。
  - **Why it matters**：事实上，本文的“非破坏性覆层”与 Bode 的“批判性语料库”高度呼应，本文对“原墨 vs 派生译注”的隔离正是对 Drucker *capta* 理论的工程落地，而本文 §4.3 捕获的“叙事数字漂移”恰好为 Putnam 警示的数字史学失真提供了 AI 时代的新变种！不接入这些既有国际理论坐标，文章的学术格局会被不必要地窄化为单一区域的“闽南项目总结”。
  - **Suggestion**：在 §6.1 精简对未出版内部书稿的专属性绑定，将本文四项工程机制显式锚定至 Bode (2018)、Drucker (2020)、Putnam (2016) 与 Cordell (2017/2020) 的国际计算史学理论辩论中。
  - **Severity**: **Major**

- **W4：“大众可读性”与离线工作台宣称缺乏目标用户实证检验**
  - **Problem**：第 5 节标题及 §5.1、§5.3 宣称白话中文派生译注层与零 CDN 离线工作台解决了“把不谙编程或不识 17 世纪西语/拉丁语的闽南母语读者与传统文史学者拒之门外”的难题（L242）。但全文仅以自动化 HTTP 单元测试（`10/10 PASS`）和覆盖率（`78.72%`）作为证据，**没有任何面向目标用户（传统文史学者或闽南语母语读者）的可用性测试、阅读理解评测或定性访谈**。
  - **Why it matters**：技术上的“可运行（`10/10 PASS`）”与人文意义上的“大众可读、学者好用”之间隔着巨大鸿沟；特别是仅依赖逐词拼接的 `token_gloss`（`21,515` 条，占译注层 `41.1%`），对不懂西语词法的普通读者而言往往呈现生硬词串，未必真正实现流畅导读。
  - **Suggestion**：将宣称从“已实现大众可读”适度降调为“面向大众可读性的技术原型”，或在修订期邀请 5–8 名目标用户（含历史学者与闽南语读者）开展小规模定性可用性/释义可懂度抽评并报告真实痛点。
  - **Severity**: **Minor**

#### Detailed Comments
- **§5.2 八大规范结构栏目（L250）**：将 268 个异构版面标签归并为 8 大规范栏目，是跨体裁计算史学中极具操作价值的“体裁防火墙”设计，特别有利于防止封面、目录、广告页污染词汇频率计量，建议在可迁移性讨论中将其单列为跨档案通用最佳实践。
- **§6.2 公理命名（L292）**：在人文与社会科学中，“公理（Axiom）”通常指不可证伪或先验成立的形式前提；本文四条实证归纳出来的工程设计原则更宜称为“设计原则（Design Principles）”或“方法论准则（Methodological Heuristics）”，避免给人以过度数学化修辞之感。

#### Questions for Authors
1. 若将本文流水线迁移至缺乏平行抄本、无规律木刻栏格且书写高度连笔的单本历史档案（如奥斯曼 *siyakat* 税册或马来爪夷文手稿），作者认为六环交叉审计雷达中哪些环节会彻底失效，工作流应如何退化或重组？
2. 面向东南亚、台湾及全球南方资源有限的档案研究机构，依赖闭源商业前沿 VLM 的“多轨大蜂群”是否具有现实可负担性？作者如何评估该框架在开源小模型或低算力环境下的公平准入前景？
3. 在面向闽南母语公众的离线工作台中，作者计划如何呈现 16–17 世纪传教士文本中的殖民/宗教叙事偏见，以避免现代白话译注在客观上抹平历史权力语境？

#### Minor Issues
- **Terminology**：L292 建议将“四条公理”改称“四项核心设计原则（Four Core Design Principles）”。
- **Scope Clarity**：§5.1（L246）应给出 2–3 条真实的 `token_gloss` 与 `hanzi_anchored` 样例对比（含 1 条失败或生硬案例），让跨学科读者直观感知派生译注的实际可读性上限。

#### Dimension Scores (Reviewer 3)

| Dimension | Score (0-100) | Descriptor | Notes |
| --- | ---: | --- | --- |
| Originality (20%) | 75 | Strong | 将文献学约束、防漂移终闸与公共离线工作台整合为端到端管线颇具启发 |
| Methodological Rigor (25%) | 56 | Weak | 跨档案可迁移性论证缺少反例推演，大众可读性缺用户评测 |
| Evidence Sufficiency (25%) | 60 | Adequate | 本语料库内部例证丰富，但缺乏跨语系/跨体裁外推证据 |
| Argument Coherence (15%) | 62 | Adequate | 从工程到史学主权的收束有力，但理论框架过度内嵌于作者内部书稿 |
| Writing Quality (15%) | 56 | Weak | 存在“公理”“一举”等过度修辞与工程报告惯性 |
| *Significance & Impact (R3 Focus)* | *68* | *Adequate* | *若补足跨档案边界与伦理反思，有望成为多语种 DH 方法论重要参照* |
| **Weighted Average** | **61.70** | **Major Revision** | `75×0.20 + 56×0.25 + 60×0.25 + 62×0.15 + 56×0.15 = 61.70` |

---

### 审稿报告 5：魔鬼代言人（Devil's Advocate Stress-Test Report — **无分值**）

> **角色说明**：魔鬼代言人不打分、不重复其他审稿人的常规清单，仅针对本文最核心的论证根基、逻辑链条与隐藏前提实施极限压力测试。所有 CRITICAL/MAJOR 定级均经 Field-Norm Severity Calibration（#215）与 Surface-Form Parity Self-Check（#216）核验。

#### 公平性前提确认
本文在多模态大模型史料工程的失败取证（`RSI-20261224-01`、`p0283` 校准）、确定性工具链（SIFT+RANSAC+DP 跨本对齐、发布前 JSON↔MD 防漂移终闸）与三态校勘理念（保护异体与物理不可辨）上展现了远超一般概念炒作稿件的工程诚实度与实盘执行力。正因如此，对其最脆弱的认识论与方法论支柱进行无情压力测试才具有实质学术意义。

#### Strongest Counter-Argument（最强反驳论证）

如果把本文置于 *Digital Scholarship in the Humanities* 或 *JDMDH* 最严苛的同行评审席前，它面临三重足以瓦解核心立论的致命质疑。**第一，“AI 批改 AI 作业”的循环验证悖论**。本文高调宣称全库 18 部文献盲抽差异率稳定在 `0–2%`，Wave 8A+8B 两轮盲审更录得 `12/12 + 12/12 = 100%` 零推翻；然而全文没有建立任何独立人类古文字学家标定的金标准测试集，也没有与 Transkribus/PyLaia 或 Kraken/eScriptorium 等成熟历史 HTR 引擎开展同台对照。作者在 §6.2 末尾不经意间吐露了真相——执行转写与“独立盲抽”的正是“同族多代理”。当同一闭源视觉大模型家族既当考生又当阅卷人时，低差异率衡量的究竟是真实的历史墨迹准确度，还是共享先验、共享视觉盲区与共享幻觉下的高度自洽？作者自己在 `p0283` 实测出 `9.1%–13.6%` 的字母一致率，却在没有任何外部基准桥接的情况下宣告全库进入 `0–2%` 区间，这一核心推断链条在逻辑上是断裂的。**第二，闭源商业前沿 VLM 瓦解了长期学术可复现性**。本文自命为“开放科学可复现方法论”，但决定全库 99.68% 文本底盘的视觉识读层却完全寄生于未披露版本号、不可冻结权重、随时静默迭代或涨价下线的闭源商业 API，连主打的“节省 60% 视觉开销”都是由自设 `0.4` 权重推导出的数学同义反复而非真实计费账单。一旦底层商业模型停服，整套“3.5 小时、0–2% 差异”的工程奇迹便沦为不可复验的一次性黑箱神话。**第三，体裁错位下的“工程复盘冒充方法论论文”**。从 59 处 `Wave` 编号、内部工号、未匿名个人 GitHub 链接，到把未全量导出的 `01_DHS` TEI 文件包装为“19 份标准 XML”，再到直接把跨仓同步块当作终节，全文读来更像一份内部软件冲刺复盘与资产交付清单，而非经过抽象化、基线化与理论化的同行评审数字人文方法论论文。

*(长度核验：正文约 560 汉字 / 折合约 310 词，精准落于 250–350 words 对抗强度区间。)*

#### Issue List（按严峻度分级，附 Field-Norm Gating 核验）

##### CRITICAL

| # | Dimension | Issue Description | Location | Field-Norm Boundary | Evidence-Crossing Rationale |
| --- | --- | --- | --- | --- | --- |
| **DA-C1** | Logic Chain Validation / Confirmation Bias | **循环验证（“AI 批改 AI 作业”）与人类金标准缺失**：全库 `0–2%` 盲抽差异率（表 3）与 Wave 8A+8B `24/24`（`100%`）盲审一致（§4.2）均由同族 VLM 代理交叉执行（§6.2 L294 承认为“同族多代理”），缺失独立人类古文字学家金标准与跨架构检验。同一模型族系的盲抽只能测出“内部一致性”，无法区分真实准确度与系统性共性误读；且与 §2.1 `p0283` 仅 `9.1%–13.6%` 一致率之间存在无法弥合的逻辑断层。 | Abstract (L15), §2.1 (L55), §3.4 (L159, Table 3), §4.2 (L204, Table 4), §6.2 (L294) | *ICDAR* / *JDMDH* / *DSH* 历史文档 HTR 评测通行规范（如 Muehlberger et al. 2019 *J. Doc.*；Kiessling 2019 Kraken；Neudecker et al. 2021 *OCR-D*）要求任何自动化识别准确度宣称必须建立在独立人类标定 Ground Truth 之上，禁止仅以同源模型自检替代真实 CER/WER 评测。 | 本文以“多语种古文字学瓶颈已被突破”为核心结论，却将同族模型抽检一致率直接表述为质量实绩，核心论证根基（Foundation Collapse / Logic Chain Break）直接跨越该领域底线。 |
| **DA-C2** | Foundation Collapse / Reproducibility | **闭源商业 VLM 不可复现性与 `~60%` 启发式成本同义反复**：核心转写与精修环节完全未披露底层商业 VLM 的模型标识、快照版本、温度与提示词（仅称“轻量高效档”“高推理档”），使方法论在商业模型更新或退役后无法复现；更严重的是，摘要与表 2 反复宣称的 `~60%` 视觉开销节省（`60.29%` / `59.76%`）并非真实计费 Token 测量，而是作者自设 `medium=0.4` 权重作用于 `99.5%` medium 页面得出的必然算术 tautology。 | Abstract (L15, L25), §3.3 (L143, Table 2 L151–153), §3.4 (L157), §6.3 (L300) | ACM Artifact Review / *JDMDH* / *DSH* 可复现性规范及 Wilkinson et al. (2016) FAIR 原则要求：计算方法论论文须公开决定输出的核心模型版本与参数，且效率/成本宣称须基于可观测实测指标（billed tokens/cost/runtime under specified hardware），不得以未验证的合成权重冒充实证节省。 | 本文将其核心贡献定义为“可复现的计算史学工程方法论”，但最耗算力与决定准确度的视觉层既黑箱不可复现，其旗舰省成本指标又属于未校准的人造公式，直接构成方法论根基崩塌。 |
| **DA-C3** | Alternative Paths / Logic Chain Break | **零外部 HTR/OCR 对照基线与零组件消融实验**：全文开篇即宣判“传统 OCR 失效”（L13, L41），继而把全库成果归功于“短命多轨大蜂群”，却未在任何样本上与当代历史 HTR 主流方案（Transkribus PyLaia/TrOCR、Kraken/eScriptorium、微调 PaddleOCR）或“单代理+同预筛”基线进行受控对照，无法排除“成果主要源于商业 VLM 基座升级或简单预筛，而非大蜂群编排”的更简约竞争解释。 | Abstract (L13), §1.1 (L41), §3.3–3.4 (L139–182) | 计算语言学与数字人文实证方法论底线（*DSH* / *JDMDH* / ACL-ARR Evaluation Guidelines）：凡主张新流水线优于既有范式（"breaks the bottleneck where X fails"）的方法论论文，必须提供至少一个强现行基线对照与核心组件消融检验。 | 本文核心命题（§1.2 L45）明确宣称“瓶颈在于缺乏本系统架构”，但在无任何强基线（Transkribus/Kraken）与单代理消融数据的前提下，该因果宣称缺乏实证区分度（Stronger Counter-Narrative / Logic Chain Break）。 |

##### MAJOR

| # | Dimension | Issue Description | Location | Field-Norm Boundary | Evidence-Crossing Rationale |
| --- | --- | --- | --- | --- | --- |
| **DA-M1** | "So What?" / Genre Integrity | **工程复盘报告冒充同行评审方法论论文与双盲破防**：全文充斥 59 处 `Wave`、8 处 `RSI-*`、17 种内部 `L` 编号、内部代理工号（`qa-w11`/`w11-fixer`）及 §6.3 跨仓同步块，并在 L340–341 暴露作者全名与 GitHub 账号，未完成从“项目内部日志”到“普适学术方法论”的抽象提炼。 | Title, Abstract, §1–§6, §6.3 (L296–302), Ref III (L340–341) | *DSH* / 《数字人文》投稿指南明确要求双盲匿名且稿件须自足面向跨学科读者，不得依赖未公开内部项目管理术语或私有工作流编号。 | 并非表面措辞瑕疵，而是直接影响方法论抽象边界的可辨识性与期刊准入资格。 |
| **DA-M2** | Cherry-Picking / Selective Disclosure | **选择性省略关键数据降级事实（`01_DHS` TEI 截断与 CLDF 仅纳 `162/339` 覆层）**：正文将 TEI P5（`19` 文件、`11.89 MB`）与 CLDF 1.2（`90,408` 词形）呈现为全库无损标准交付，却未披露仓库中最大典籍 `01_DHS_Hispanico_Sinicum.xml` 仅以 `folio-indexed-representative` 抽样模式导出，亦未说明 CLDF `forms.csv` 仅保留 `162/339` 项覆层。 | §5.4 (L258–261), Table 6 (L269–270) | *Scientific Data* / *JOHD* / *DSH* 数据描述完整性准则要求对任何数据子集化、截断或过滤损失执行显式报告，禁止将抽样文件与全量文件无区分并列计数。 | 正文把 1 份抽样代表文档与 17 份全量文档统称为“18 份分书标准 XML”，构成事实层面的选择性呈现。 |
| **DA-M3** | Overgeneralization / Evidence Gap | **稀疏覆层悖论（`0.32%` 覆盖率）与未估量的残余错误海洋**：Wave 8A+8B 仅高清复核了 `339` 项（挂载至 `342 / 106,756 = 0.32%` 记录），其余 `99.68%` 记录仍停留在含 `0–2%`（HAB 高达 `5%`）抽样残差的首次机器读本。按 `4,299,914` 外交字符的 `1–2%` 粗估，全库仍可能潜伏 `4.3 万–8.6 万` 个未检出字符错误，且六环雷达缺失**召回率（Recall）**评测，不足以支撑“已精准锁定最高价值疑点”的强结论。 | §3.4 (Table 3), §4.1–4.2 (L191, L206, Table 4), §6.2 (L292) | 语料库质量工程通用统计原则（如随机抽样缺陷密度估计与召回率置信界）：局部定向精修不能替代对未精修主体（99.68%）残余误差分布的定量边界估计。 | 正文将 339 项局部精修的高命中率与全库质量跃升混谈，对未审计主体的残差总量轻描淡写。 |

##### MINOR

| # | Dimension | Issue Description | Location | Field-Norm Boundary | Evidence-Crossing Rationale |
| --- | --- | --- | --- | --- | --- |
| **DA-m1** | Logical Consistency | **跨论文与内部口径漂移（N4：`5,721` vs `5,719`）**：L193 写 Díaz 1643 “初筛 `5,721` 共享汉字，Wave 8 治愈升至 `5,733`”，但 `COMP_02` 与姊妹论文 `PAPER_02` 报告的覆层前严格单字头口径为 `5,719 → 5,733 (+14)`。论文 §4.3 刚高调宣称建立“零叙事漂移铁律”，自己却未交代 `5,721` 与 `5,719` 的口径差。 | §4.1 (L193) vs §4.3 (L225–236) | 不涉及额外领域规范，属文本内部及姊妹成果间的口径自洽性问题。 | 微小但高度刺眼，易被审稿人借题质疑作者自身的防漂移纪律。 |
| **DA-m2** | Evidence Precision | **无上下文移植下游统计检验值**：L60（$\chi^2=76.83$、$\chi^2=787.37$）与 L286（$\chi^2=39.90, p=2.68\times10^{-10}$）直接引用下游语言学论文的卡方统计量作为本工程方法回报，却未交代自由度、样本聚类结构（同一汉字重复出现违背独立性假设）与效应量。 | §2.1 (L60), §6.1 (L286) | APA / 量化语言学基本统计报告规范。 | 属于次要借证瑕疵，不颠覆主体，但需补充完整统计参数或改为简明定性转述并规范引注。 |

#### Ignored Alternative Explanations / Paths（被忽视的替代路径）
1. **成熟开源历史 HTR + 主动学习人机协同路径（Kraken/eScriptorium 或 Transkribus PyLaia Fine-Tuning）**：针对 18 部字形风格高度集中的明清木刻与 17 世纪多明我会手稿，仅需人类古文字学家精细标定每类体裁 `20–40` 页训练数据，即可微调出**完全开源、权重永久冻结、零 API 边际成本、本地离线可复现**的专用 HTR 模型，并输出字级置信度热力图直接驱动人类精准校对。本文从未论证为何放弃这一数字人文界最成熟、最可复现的经典路径，而选择昂贵且易漂移的闭源多模态大模型蜂群。
2. **确定性单进程异步批处理管线替代“多代理蜂群（Mega-Swarm）”**：本文实际解决上下文滚雪球的核心机制是“静态无状态切片（每请求 1 页或 ≤25 页）+ 外部脚本驱动”。在软件工程上，一个 80 行的确定性 Python 异步批处理队列（`asyncio` + 无状态 API 调用 + 磁盘检查点）就能以**零对话轮次膨胀、零角色扮演开销、零提示词漂移与 100% 确定性重试**实现同等甚至更高吞吐量——完全无需拉起 8–12 个具备工具调用能力的交互式“大蜂群代理”再去发明 `swarm kill` 与“禁二次裂变”来收拾代理自身的失控！作者极可能用复杂的多代理治理机制，去修补了原本因为过度使用交互式代理才引入的问题。
3. **基于 IIIF 的社群协作式开源校勘平台（如 FromThePage / Recogito / eScriptorium 协同校对）**：在 L12 版权合规约束下，直接基于馆藏公开 IIIF Manifest 挂载在线校勘层，既能让全球汉学家与闽南语母语者直接在原墨图像旁共同修订覆层，又能彻底化解本文“无图可验”的结构性困境。

#### Missing Stakeholder Perspectives（被忽视的利益相关方，点到为止不越界 R3）
- **馆藏图书馆数字化团队与档案管理员**（提供底层高清影印件、编目元数据与 IIIF 服务的机构主体）；
- **非中文背景的欧洲早期现代史/传教士语言学专家**（依赖规范 TEI/IIIF 与西语/拉丁语学术元数据的核心读者群）；
- **下游量化历史语言学二次使用者**（直接消费 `forms.csv` / `corpus_manifest.json` 中未复核 `99.68%` 机器快照却可能误判其为人工终校外交本的潜在受损者）；
- **开源历史 HTR 社区维护者**（被本文引言一笔勾销为“失效的传统 OCR”的既有工具生态）。

#### Unexamined Premise（框架锁定检测 / Frame-Lock Detection）
全文暗含一条从未被审视的底层前提（Frame-Lock）：**作者默认“以最低时间成本快速实现海量史料的全量粗粒机器提取 + 对 0.32% 极值异常做局部覆层修补”在认识论上优于“较慢但权重冻结、误差分布透明、由人类古文字学家校准的开源 HTR 迭代生产”**。一旦在严肃史学研究中，学者宁要 500 页误差可严格定界且逐页链接 IIIF 原图的高可信开源数据，也不要 5,691 页由不可复现闭源商业模型产出的黑箱快照，本文所追逐的“3.5 小时冲刺”范式本身就需要重新辩护其学术优先级。

#### Observations (Non-Defects)
- §4.3 提出的“计算—撰写—核验三权分立”以拦截大模型写作中的“叙事数字漂移（Narrative Numeric Drift）”非常敏锐，这一发现本身甚至具备独立扩展为一篇面向 *JDMDH* 或 *Nature/Science* 方法短评的潜质。
- §4.1 针对 ÖNB `21` 页差额的 SIFT+RANSAC+DP 仿射匹配与整数核销方程是全篇最无懈可击、最接近顶刊标准的实证段落，建议在大幅修改时保留并强化其示范地位。

---

## Phase 2：编辑综合裁决与修订路线图（Editorial Decision Package）

### Manuscript Information
- **Title**: 短命多轨大蜂群、六环交叉审计与非破坏性覆层：16–19 世纪多语种历史文献的计算史学工程方法论
- **Manuscript File**: `docs/papers/PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md`
- **Decision Date**: 2026-12-27
- **Review Round**: Round 1

---

### Decision

### **Major Revision（大修后重审）**

> **强制规则核验（Checkpoint Rule #4）**：Devil's Advocate 检出 **3 项 CRITICAL 缺陷**（`DA-C1` 循环验证、`DA-C2` 商业 VLM 不可复现与启发式成本同义反复、`DA-C3` 缺失外部 HTR/单代理基线），且全部 4 位评分审稿人（EIC、R1、R2、R3）一致建议 **Major Revision**（四位加权均分 **`58.85 / 100`**，处于 `50–64` Major Revision 区间）。依据编辑裁决铁律，本稿**绝不可 Accept 或 Minor Revision**，必须经实质性大修（含新增人类金标准对照实验、模型与成本透明化、TEI/CLDF 规范修复、全面去黑话与双盲重构）后送交第二轮外审复核。

---

### Step 1a：审稿人总览矩阵（Reviewer Summary）

| Reviewer | Role | Recommendation | Confidence | Weighted Score (0-100) | 核心立场摘要 |
| --- | --- | --- | :---: | :---: | --- |
| **EIC** | *DSH* / 《数字人文》主编 | **Major Revision** | 5 / 5 | **59.60** | 真问题+工程诚实，但严重工程日志化、双盲破防、缺 DH 文献对话 |
| **Reviewer 1** | HTR 与 AI 评测方法论专家 | **Major Revision** | 5 / 5 | **55.10** | 缺 HTR/单代理基线、缺误差公式与 CI、商业 VLM 黑箱、60% 启发式自循环 |
| **Reviewer 2** | 文献校勘与 TEI/CLDF 专家 | **Major Revision** | 5 / 5 | **59.00** | TEI `<app>` 错用、遗漏 `01_DHS` 截断、外交本概念混淆、缺 IIIF/Concepticon |
| **Reviewer 3** | 比较计算史学与伦理专家 | **Major Revision** | 4 / 5 | **61.70** | 过度泛化至非平行档案、缺劳动/生态/殖民伦理反思、缺国际计算史学理论对话 |
| **Devil's Advocate** | 对抗式压力测试专家 | **3 CRITICAL / 3 MAJOR / 2 MINOR** | — | **NO SCORE** | 精准击中“AI 批改 AI 作业”、闭源 VLM 不可复现、无强基线与工程复盘体裁错位 |

---

### Step 1b：原子级缺陷子论点清单（Weakness Sub-Claim Inventory）

> 遵循 `editorial_synthesizer_agent.md` Step 1b 分解规范，先将各审稿人的复合缺陷拆解为原子子论点 `SC-1`..`SC-14`，再严格基于 4 位非 DA 审稿人（EIC、R1、R2、R3）的 `{raised, corroborated, not-mentioned, disputed}` 立场执行无偏聚合（`not-mentioned` 绝不计入同意；`DA` 独立单列追踪）。

| `sub_claim_id` | 原子子论点描述 | EIC (C=5) | R1 (C=5) | R2 (C=5) | R3 (C=4) | DA 独立印证 | 聚合定性 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **SC-1** | 缺失当代历史 HTR/OCR（Transkribus/Kraken/PaddleOCR）及单代理消融基线对照 | `not-mentioned` | `raised` (R1-W1) | `not-mentioned` | `disputed`* (见分歧 1 范围裁决) | `DA-C3` | **[SPLIT]**（程度/范围分歧） |
| **SC-2** | 盲抽 QA 缺乏误差数学定义、抽样量/置信区间及独立人类古文字学金标准（存在同族自检风险） | `not-mentioned` | `raised` (R1-W2) | `corroborated` (R2-W2) | `not-mentioned` | `DA-C1` | **Corroborated (2/4) + DA-CRITICAL** |
| **SC-3** | 闭源商业 VLM 版本/提示词不透明，且 `~60%` 成本节省系未验证启发式公式，损害可复现性 | `not-mentioned` | `raised` (R1-W3) | `not-mentioned` | `corroborated` (R3-W2) | `DA-C2` | **Corroborated (2/4) + DA-CRITICAL** |
| **SC-4** | `p0283` 低一致率（9.1%–13.6%）与全库 `0–2%` 宣称之间缺乏同口径因果归因桥接 | `not-mentioned` | `raised` (R1-W4) | `not-mentioned` | `not-mentioned` | `DA-C1` | **Single-Reviewer (1/4, C=5)** |
| **SC-5** | 内部工程黑话（`Wave`×59、`RSI-*`×8、`L` 编号、工号）与 §6.3 同步块导致工程复盘体裁错位 | `raised` (EIC-W1) | `corroborated` (R1 Writing) | `corroborated` (R2 Writing) | `corroborated` (R3 Writing) | `DA-M1` | **[CONSENSUS-4]** |
| **SC-6** | 双盲审稿匿名化缺口（暴露 `Liu, Weibin`、个人 GitHub URL 与内部仓名） | `raised` (EIC-W2) | `not-mentioned` | `not-mentioned` | `not-mentioned` | `DA-M1` | **Single-Reviewer (1/4, C=5; 期刊硬门槛)** |
| **SC-7** | 国际数字人文/HTR/数字校勘/计算史学核心学术文献严重缺席（仅 11 篇传统汉学/方言学二手文献） | `raised` (EIC-W3) | `corroborated` (R1-W1) | `corroborated` (R2 Detailed) | `corroborated` (R3-W3) | `DA-C3` | **[CONSENSUS-4]** |
| **SC-8** | TEI P5 `<app>` 语义错用、无 ODD/RNG 校验，且遗漏披露 `01_DHS` XML 被截断为抽样模式 | `not-mentioned` | `not-mentioned` | `raised` (R2-W1) | `not-mentioned` | `DA-M2` | **Single-Reviewer (1/4, C=5) + DA-MAJOR** |
| **SC-9** | 混淆“机器初识快照”与文献学“外交底本”，且 0.32% 稀疏覆层未标明残余机器误差边界 | `not-mentioned` | `corroborated` (R1 Detailed) | `raised` (R2-W2) | `not-mentioned` | `DA-M3` | **Corroborated (2/4) + DA-MAJOR** |
| **SC-10** | CLDF 1.2 缺失 Concepticon 映射、未报 `pycldf` 校验、且未说明仅 `162/339` 覆层进入 `forms.csv` | `not-mentioned` | `not-mentioned` | `raised` (R2-W3) | `not-mentioned` | `DA-M2` | **Single-Reviewer (1/4, C=5) + DA-MAJOR** |
| **SC-11** | L12 版权防火墙缺乏官方馆藏 IIIF / PURL 图像映射，造成外人无法核验原墨的“无图悖论” | `disputed`* (见分歧 2 兼容考量) | `not-mentioned` | `raised` (R2-W4) | `not-mentioned` | `DA Alt-3` | **[SPLIT]**（方向/兼容性分歧） |
| **SC-12** | 四条“公理”过度泛化，缺乏向非平行/孤本/非木刻低资源档案（Jawi/奥斯曼/满汉/中美洲）的失效边界分析 | `not-mentioned` | `not-mentioned` | `not-mentioned` | `raised` (R3-W1) | `DA Frame-Lock` | **Single-Reviewer (1/4, C=4)** |
| **SC-13** | 缺失 AI 辅助档案整理的隐形劳动、去技能化、高能耗碳排与殖民档案认识论批判反思 | `not-mentioned` | `not-mentioned` | `not-mentioned` | `raised` (R3-W2) | `DA Stakeholders` | **Single-Reviewer (1/4, C=4)** |
| **SC-14** | AI 写作标点/宣传套话（`——`×12、`一举`/`双赢`/`严丝合缝`）、N4 `5,721` vs `5,719` 漂移与未注自由度统计引用 | `raised` (EIC-W4) | `corroborated` (R1 Minor) | `not-mentioned` | `corroborated` (R3 Minor) | `DA-m1, DA-m2` | **[CONSENSUS-3]**（R2 未提及） |

---

### Consensus Analysis（共识与分歧仲裁）

#### Points of Agreement（共识清单）

- **`[CONSENSUS-4]`（全部 4 位非 DA 审稿人一致认定，作者必须全面修正）**：
  1. **体裁与术语重构（`SC-5`）**：EIC（`EIC-W1`）、R1（Writing）、R2（Writing）与 R3（Writing）均指出当前文本停留在内部软件冲刺复盘风格（`Wave`×59、`RSI-*`×8、内部工号与 §6.3 同步块），必须重构为普适、抽象、克制的国际数字人文方法论论文。
  2. **国际 DH / HTR / DSE 学术文献综述严重缺失（`SC-7`）**：四位审稿人一致指出参考文献仅停留在 11 篇闽南汉学文献，完全缺失 Transkribus/Kraken、TEI/CLDF、FAIR、数字校勘学与国际计算史学对话，必须补建独立 Related Work 节。
- **`[CONSENSUS-3]`（3/4 审稿人一致，R2 保持沉默）**：
  1. **文风打磨、统计报告规范与 N4 口径统一（`SC-14`）**：EIC（`EIC-W4`）、R1（Minor）与 R3（Minor）一致要求清理中文破折号与宣传性修辞、补齐所引 $\chi^2$ 检验自由度/效应量，并解决 L193 `5,721` vs `5,719` 口径未对齐问题（R2 未单独置评）。
- **双人印证与单人高置信度核心发现（`C=5`，结合 DA 重大告警升级为必修）**：
  - `SC-2`（R1+R2+`DA-C1`）：独立人类金标准测试、CER/WER 公式定义与统计置信区间；
  - `SC-3`（R1+R3+`DA-C2`）：商业 VLM 版本/提示词完整披露、真实计费 Token 实测替代 `0.4` 启发式公式；
  - `SC-6`（EIC `C=5` + `DA-M1`）：双盲匿名化改造（期刊初审刚性门槛）；
  - `SC-8`、`SC-9`、`SC-10`（R2 `C=5` + `DA-M2/M3`）：TEI P5 `<choice>`/`<app>` 语义修正、RNG 校验、披露 `01_DHS` 截断、区分“机器快照”与“外交底本”、CLDF 校验与覆层衰减透明披露；
  - `SC-12`、`SC-13`（R3 `C=4`）：跨档案可迁移性边界矩阵与伦理/劳动/殖民档案反思。

#### Points of Disagreement（分歧与编辑仲裁）

- **Disagreement 1（`SC-1`）：对照基线与实验补充的体量与范围边界**
  - **R1 & DA 立场**：要求在跨体裁分层金标准集上同时评测 Transkribus/Kraken、PaddleOCR、单代理无预筛 MLLM、确定性异步单进程批处理与开源冻结权重 VLM（R1-W1/W3, DA-C3）。
  - **EIC & R3 隐含考量**：本稿核心受众为 *DSH* / 《数字人文》而非纯计算机顶会 CVPR/ICDAR，若要求对全库 18 部文献重跑多套 HTR 训练，将在工程量上不切实际。
  - **Disagreement Type**：Severity / Scope disagreement（评测深度与可行性平衡）。
  - **Editor's Resolution（仲裁裁定）**：**折中采纳高严谨度分层评测方案**。不要求全库重跑，但**强制要求**在从 18 书中分层随机抽取的 **`30–50` 页**代表性公开测试集（覆盖木刻汉字、17 世纪西语草书、声调罗马字、双语对译与严重透墨页）上，由独立人类专家建立逐字金标准，同台评测至少 **3 组对照**：（1）一个成熟开源历史 HTR/OCR 基线（如 Kraken/PyLaia 预训练/微调模型或 PaddleOCR）；（2）单会话/无预筛 MLLM 或无状态异步单进程批处理对照；（3）本文完整预筛+短命管线（并至少在子集上附带真实 API 计费 Token 与一个开源冻结权重 VLM 参照）。
  - **Resolution Rationale**：遵循“证据优先 + 领域专家优先（R1 方法论置信度 5）”原则；30–50 页分层金标准既在 6–8 周大修周期内完全可执行，又足以正面拆解 `DA-C1` 与 `DA-C3` 的致命质疑。

- **Disagreement 2（`SC-8` & `SC-11`）：TEI `<app>` 结构改造与 IIIF 锚点是否须立刻重写既有 Zenodo 归档包**
  - **R2 立场**：要求立刻将单见证纠错由 `<app><lem><rdg>` 改为 `<choice><sic><corr>`，并全面补齐各馆藏 IIIF URI（R2-W1, R2-W4）。
  - **EIC 考量**：若项目已面向姊妹论文发布 v1.0.0 归档包，强行破坏既有导出模式可能引发跨论文脚本兼容性震荡。
  - **Disagreement Type**：Direction / Backward-compatibility disagreement。
  - **Editor's Resolution（仲裁裁定）**：**采纳 R2 专业规范，以语义版本号 v1.1.0 升级解决兼容性**。第一，**必须**在论文与 v1.1.0 导出脚本中把单见证纠错/异体/损毁按 TEI P5 规范迁移至 `<choice><sic><corr>`、`<choice><orig><reg>` 与 `<gap reason="illegible">`/`<unclear>`，并通过 `tei_all.rng` 验证，同时完整披露（或于 Zenodo 提供全量版）`01_DHS` TEI 文件；第二，针对 IIIF URI，**强制要求**先为已开放公开 IIIF 的主要欧洲馆藏（至少覆盖 BNE、ÖNB、BnF、HAB、Leiden、SBB 中可机读映射的典籍）建立页级 IIIF/PURL 映射并在文中说明范式，对未开放 IIIF 的马尼拉 AUST 档案说明馆藏索书号替代策略。
  - **Resolution Rationale**：在 *DSH* 审稿中，TEI 合规性属于领域硬标准（R2 置信度 5），通过 `v1.1.0` 发布即可兼顾标准严谨与历史版本可追溯。

---

### DA-CRITICAL 专项处置表（Mandatory DA-CRITICAL Disposition）

| DA 编号 | DA 核心指控 | 其他审稿人印证 | 主编有效性评估 | 强制修订要求 |
| --- | --- | --- | --- | --- |
| **DA-C1** | “AI 批改 AI 作业”循环验证（无独立人类金标准；`24/339` 盲审置信下界仅 `86.2%`；`p0283` 与全库 `0–2%` 逻辑断裂） | R1-W2（强印证）、R2-W2（部分印证） | **完全成立（Valid & Fatal）**。若不补做独立人类金标准评测并明确区分同源抽检与真实准确率，本文无法通过外审。 | 纳入必修项 **`R1`** 与 **`R2`**，作者必须补做独立人类金标准评测与统计置信区间，严禁再把同族 VLM 一致率直接等同于绝对准确率。 |
| **DA-C2** | 闭源商业 VLM 版本/提示词不透明瓦解可复现性；`~60%` 省开销系自设 `0.4` 权重的同义反复 | R1-W3（强印证）、R3-W2（算力公平性侧面印证） | **完全成立（Valid & Fatal）**。用未验证人造权重推导 `60.29%` 并在摘要中主打，属于严重的方法论过度宣称。 | 纳入必修项 **`R3`**，强制公开确切模型版本、提示词、解码参数，以真实 API 计费 Token/成本测量替代启发式公式，并讨论闭源模型漂移局限。 |
| **DA-C3** | 缺失当代 HTR/OCR（Transkribus/Kraken）及单代理/无状态异步批处理对照基线，无法归因“大蜂群”净贡献 | R1-W1（强印证）、EIC-W3（文献定位印证） | **核心成立（Valid）**。按编辑仲裁，无需全库重跑，但必须在 30–50 页分层金标准集上完成受控对照与组件消融。 | 纳入必修项 **`R1`**，并要求在方法论讨论中正面回应“为何选择多代理蜂群而非确定性无状态异步批处理队列”。 |

---

### Decision Rationale（编辑裁决理由）

综合五位审稿人（含无分值 Devil's Advocate）的独立意见，本刊决定给予稿件 **Major Revision（大修后重审）**。需要首先肯定，该稿件立足于一项体量罕见、文献学意识清晰且工程记录坦诚的 16–19 世纪多语种历史文献语料工程：其对失败案例的直率披露、对异体与物理不可辨的一等学术界定、纯本地 SIFT+RANSAC+DP 跨扫描本对齐方程，以及发布前清零 51 处“叙事数字漂移”的自动化终闸，均具有成为 *DSH* / *JDMDH* / 《数字人文》高质量方法论论文的坚实潜质。

然而，本稿当前版本与国际同行评审期刊的录用标准尚存不可逾越的结构性差距。四位评分审稿人给出高度一致的 **Major Revision** 建议（加权均分 `58.85 / 100`），且 Devil's Advocate 指出的三项 **CRITICAL** 缺陷均获方法论或领域审稿人交叉印证：其一，核心准确度宣称缺少独立人类古文字学金标准、数学公式定义与统计置信区间，存在“同族 AI 自检”的循环验证风险；其二，闭源商业 VLM 版本与真实计费日志缺位，主打的 `~60%` 视觉节省实为未校准启发式推算，且缺失 Transkribus/Kraken 及单代理异步批处理的受控基线；其三，TEI P5 存在 `<app>` 语义错用、无 RNG 校验及隐匿旗舰辞书 `01_DHS` 抽样截断等硬伤；其四，全文停留在内部冲刺日志体裁，双盲匿名失效，且完全缺席国际数字人文方法论文献对话。鉴于上述问题虽严峻但均可通过有针对性的补充评测、标准修复与结构重写加以实质性补救，本刊不作直接拒稿，而是给予 **Major Revision**，期待作者在 6–8 周内提交彻底重构的修订稿并接受第二轮复审。

---

### 综合问题严峻度统计（去重汇总 vs DA 单列）

- **编辑部综合去重缺陷计数**：**6 CRITICAL / 6 MAJOR / 4 MINOR**（全部一一映射至下方 `R1–R9` 与 `S1–S5`）
- **Devil's Advocate 独立压力测试计数**：**3 CRITICAL / 3 MAJOR / 2 MINOR**（无分值）

---

### Required Revisions（必修项 — Must Fix）

| # | Revision Item | Sub-Claim(s) | Source Reviewer | Severity | Section | Estimated Effort |
| --- | --- | --- | --- | --- | --- | --- |
| **R1** | 补建 30–50 页跨体裁分层人类古文字学金标准测试集，开展 HTR/OCR（Transkribus/Kraken/PaddleOCR）与单代理/异步批处理消融对照 | `SC-1`, `SC-2` | R1, DA (`DA-C1`, `DA-C3`) | **Critical** | 新增 §4 / §3.4 | 12–15 天 |
| **R2** | 明确定义错误率公式（CER/WER/变音符 F1），补报各书抽样量 $n$、95% 置信区间、Krippendorff's $\alpha$，并解释 `p0283` 到全库一致率的因果跃迁 | `SC-2`, `SC-4` | R1, R2, DA (`DA-C1`) | **Critical** | §2.1, §3.4, §4.2, 表 3–4 | 5–7 天 |
| **R3** | 完整披露商用 VLM 精确型号、版本快照、解码参数与提示词；以真实 API 计费 Token/美元实测替换表 2 的 `0.4` 启发式公式，并补充开源冻结权重 VLM 参照 | `SC-3` | R1, R3, DA (`DA-C2`) | **Critical** | Abstract, §3.3, 表 2, §6.2 | 5–7 天 |
| **R4** | 修复 TEI P5 语义（单见证纠错改 `<choice><sic><corr>`、异体 `<orig><reg>`、损毁 `<gap>`/`<unclear>`），运行 `tei_all.rng`/ODD 校验并显式披露（或全量导出）`01_DHS` TEI 文件 | `SC-8` | R2, DA (`DA-M2`) | **Critical** | §5.4, 表 6, 导出脚本 | 5–6 天 |
| **R5** | 彻底去除工程复盘体裁与内部黑话（转译 `Wave`×59、`RSI-*`×8、`L` 编号、工号与运维俗语），删除 §6.3 跨仓同步块并改写为规范结论节 | `SC-5` | EIC, R1, R2, R3, DA (`DA-M1`) | **Critical** | 全文、标题、§6.3 | 4–5 天 |
| **R6** | 完成双盲评审彻底匿名化（隐去 `Liu, Weibin`、个人 GitHub 链接与内部仓名），改以匿名归档包提供可核验数据/代码 | `SC-6` | EIC, DA (`DA-M1`) | **Critical** | Front Matter, §5.4, §6, Ref III | 1–2 天 |
| **R7** | 补建独立“相关研究（Related Work）”节，系统引入 15–20 篇国际 DH / HTR / TEI / CLDF / FAIR / 计算史学核心同行评审文献，并将 §6.1 接入国际理论对话 | `SC-7` | EIC, R1, R2, R3 | **Major** | 新增 §2, §6.1, Ref I | 4–5 天 |
| **R8** | 厘清“冻结机器初识快照”与文献学“外交底本”的认识论边界，估算未审计 `99.68%` 主体残差与雷达召回率；补做 `pycldf validate`、说明 CLDF `162/339` 覆层衰减并接入 Concepticon 子集与馆藏 IIIF/PURL 映射 | `SC-9`, `SC-10`, `SC-11` | R2, R1, DA (`DA-M2`, `DA-M3`) | **Major** | §2.2–2.3, §4.1–4.2, §5.4 | 5–6 天 |
| **R9** | 增补“跨档案可迁移性边界矩阵”（推演 Jawi、奥斯曼、满汉与中美洲殖民文献的适用与失效边界）以及“AI 档案整理的劳动、去技能化、生态成本与殖民档案伦理”专节 | `SC-12`, `SC-13` | R3, DA | **Major** | §6.2, 新增 §6.3 | 4–5 天 |

#### Required Item Details（关键必修项验收标准）

- **R1（独立人类金标准 + HTR/单代理对照实验）**
  - **Problem**：缺少独立人类古文字学金标准及与 Transkribus/Kraken/PaddleOCR、单代理异步批处理的受控对照。
  - **Source**：R1-W1, R1-W2, DA-C1, DA-C3。
  - **Requirement**：构建 30–50 页分层公开测试集（附独立人工逐字转写金标准），同台汇报各基线与本文管线的 CER、去变音符 CER、声调符 F1、耗时与成本，并说明为何采用交互式多代理蜂群而非确定性无状态异步批处理。
  - **Acceptance Criteria**：新增完整评测表与误差剖析，证明本文管线在人类金标准上相对强 HTR 基线或单代理基线具有可统计检验的优势（或诚实界定各自胜出区间）。
- **R2（误差指标操作化与统计不确定性补全）**
  - **Problem**：表 3 差异率无公式、无抽样量 $n$、无 95% CI；Wave 8 仅抽检 24/339 且出自同族模型；`p0283` 与全库表现存在因果断层。
  - **Source**：R1-W2, R1-W4, R2-W2, DA-C1。
  - **Requirement**：给出 CER/WER 公式；在表 3 补齐各书抽样量、抽样法与 95% CI；对 Wave 8 覆层增补人类独立盲审（建议 $n \ge 60$）并报告三态混淆矩阵与 Krippendorff's $\alpha$；在同一 `p0283` 等难度页上用统一指标复现护栏前后对比。
  - **Acceptance Criteria**：所有质量主张均附可复查样本量、公式与不确定性区间，彻底消除“AI 自批自改”漏洞。
- **R3（商业 VLM 透明化与实测计费替换启发式公式）**
  - **Problem**：模型版本/提示词黑箱；`60.29%`/`59.76%` 系 `medium=0.4` 自设权重循环推算。
  - **Source**：R1-W3, R3-W2, DA-C2。
  - **Requirement**：在方法节与附录完整公开模型精确名称、版本时间戳、温度、提示词与图像分辨率规则；用真实 API 计费日志的图像输入 Token、文本上下文 Token 与美元单价替换表 2 的启发式权重；在测试集上附至少一个开源可冻结权重 VLM 参照。
  - **Acceptance Criteria**：外部团队可依据公开参数重跑对照实验，所有成本/节省百分比均有真实计费日志支撑。
- **R4（TEI P5 规范整改与 `01_DHS` 截断透明化）**
  - **Problem**：`<app><lem><rdg>` 误用于单见证 OCR 纠错；无 RNG/ODD 校验；遗漏披露 `01_DHS_Hispanico_Sinicum.xml` 为抽样模式。
  - **Source**：R2-W1, DA-M2。
  - **Requirement**：升级导出器（v1.1.0），按 TEI P5 Ch. 11–12 区分 `<choice><sic><corr>`、`<choice><orig><reg>`、`<gap>`/`<unclear>` 与真正多见证 `<app>`；运行 `tei_all.rng` 校验并公开日志；在文中显式披露 `01_DHS` 截断原因或在 Zenodo 提供无截断全量 TEI。
  - **Acceptance Criteria**：19 份 XML 100% 通过 `tei_all.rng` 校验，正文与仓库 README 对每书完整度表述零偏差。
- **R5 & R6（去工程黑话重构 + 双盲彻底匿名）**
  - **Problem**：工程复盘体裁、59 处 `Wave`、§6.3 内部同步块及 L340–341 暴露作者全名与 GitHub 账号。
  - **Source**：EIC-W1, EIC-W2, R1/R2/R3 Writing, DA-M1。
  - **Requirement**：全文转译内部编号为通用 DH 术语；删除 §6.3 并写规范 Conclusion 节；盲审版彻底匿名作者与仓库链接，参考文献 III 转为规范的“Data and Code Availability”声明。
  - **Acceptance Criteria**：盲审稿件中 `Wave`/`RSI-*`/`qa-w*`/`L\d+` 内部代码、`Liu, Weibin` 与 `laubeing-droid` 归零，不依赖任何未公开仓库即可独立读通。
- **R7（国际 DH/HTR/计算史学文献与理论补强）**
  - **Problem**：二级文献仅 11 篇传统汉学/闽南语研究，零 DH/HTR/TEI/CLDF/计算史学方法论文献。
  - **Source**：EIC-W3, R1-W1, R2 Detailed, R3-W3。
  - **Requirement**：新增 Related Work 节并补引至少 15–20 篇国际核心同行评审文献（覆盖 Transkribus/Kraken、TEI/CLDF/FAIR、Sahle/Pierazzo 数字校勘学、Bode/Drucker/Putnam/Underwood 计算史学）。
  - **Acceptance Criteria**：清晰定位本文相对于既有 DH/HTR/DSE 文献的精确增量贡献。
- **R8（外交本认识论界定 + CLDF/IIIF 互操作补全）**
  - **Problem**：混淆机器初识快照与外交校勘本；未估残差与雷达召回率；CLDF 缺 `pycldf` 校验、缺 Concepticon、未解释 `162/339` 衰减；缺 IIIF 图像锚点。
  - **Source**：R2-W2, R2-W3, R2-W4, R1 Detailed, DA-M2, DA-M3。
  - **Requirement**：严格区分“冻结机器初识快照”与“高清目验外交覆层”；补充雷达召回率估计与未审计主体残差边界；通过 `pycldf validate`、补充高频词 Concepticon 映射与 `162/339` 过滤说明；为开放馆藏补充页级 IIIF/PURL 映射表。
  - **Acceptance Criteria**：数据模型认识论边界无歧义，外部学者可通过 IIIF/PURL 合法核验原墨。
- **R9（跨档案可迁移性边界与 AI 档案伦理）**
  - **Problem**：四条“公理”过度泛化至非平行档案；缺乏隐形劳动、去技能化、算力碳排与殖民档案伦理反思。
  - **Source**：R3-W1, R3-W2。
  - **Requirement**：将“四条公理”改名为“四项设计原则”，附跨档案可迁移性对比矩阵（Jawi/奥斯曼/满汉/中美洲）；新增伦理与局限讨论，覆盖馆藏与前辈学者劳动、青年学者古文字学训练、能耗与全球南方平权及传教士殖民语境标注。
  - **Acceptance Criteria**：清晰划定方法论适用边界，体现成熟的人文批判意识。

---

### Suggested Revisions（建议项 — Should Fix）

| # | Revision Item | Sub-Claim(s) | Source Reviewer | Priority | Section | Expected Improvement |
| --- | --- | --- | --- | :---: | --- | --- |
| **S1** | 全面清理 AI 写作高频破折号（`——`×12）、宣传性套话（`一举`/`双赢`/`严丝合缝`/`烧穿`）并重构英文摘要精简度 | `SC-14` | EIC-W4, R3 | **P2** | 全文、摘要 | 显著提升 *DSH* / 《数字人文》学术文风质感 |
| **S2** | 统一 N4 跨论文口径（L193 明确注明 Díaz 共享汉字初筛 `5,721` vs `COMP_02` 严格单字头 `5,719 → 5,733 [+14]`），并说明表 3 `339` 补丁对应 `342` 记录的映射关系 | `SC-14` | EIC-W4, R2 Minor, DA-m1 | **P2** | §4.1 (L193), 表 3 附注 | 消除姊妹论文间口径摩擦，巩固“零漂移”信誉 |
| **S3** | 公布 `p2_page_prescreen.py` 四套档位精确阈值、假阴性（漏正文页）全检结果及 Counter Gate 对合法高频词条的防误伤分析 | `SC-1`, `SC-2` | R1 Detailed | **P2** | §2.3, §3.3 | 增强确定性工程组件的透明性与可复现性 |
| **S4** | 为 L60、L286 转引的下游 $\chi^2$ 统计量补齐 $df$、$n$ 与效应量（或改为规范引注定性转述）；在 §5.1 增补 2–3 条白话译注实盘样例（含生硬案例） | `SC-14` | R1 Minor, R3 Minor, DA-m2 | **P3** | §2.1, §5.1, §6.1 | 符合量化语言学报告标准，提高派生层可感性 |
| **S5** | 将 §3.2 ASCII 流程图转为矢量图 Figure 1，新增数据模型架构图 Figure 2；邀请 5–8 名目标用户对离线工作台与白话译注做轻量可用性抽评（或适度收敛“大众可读”宣称） | `SC-5`, `SC-14` | EIC Minor, R2 Detailed, R3-W4 | **P3** | §2.2, §3.2, §5.3 | 提升图表出版级品质与用户端论证稳健度 |

---

### Revision Roadmap（可执行修订路线图）

#### Priority 1 — 核心实证、标准修复与结构大修（预计 4–5 周）
- [ ] **R1**：构建 30–50 页跨体裁分层人类古文字学金标准集，完成 Transkribus/Kraken/PaddleOCR 与单代理/无状态异步批处理对照实验。
- [ ] **R2**：补全 CER/WER/声调 F1 公式、表 3 各书抽样量与 95% CI、扩充人类对 Wave 8 覆层的盲审（$n \ge 60$ + Krippendorff's $\alpha$），补齐 `p0283` 同口径因果归因。
- [ ] **R3**：公开商业 VLM 精确型号、版本快照、提示词与参数；以真实 API 计费日志替换表 2 启发式 `0.4` 权重，并加测开源可冻结权重 VLM 参照。
- [ ] **R4**：按 TEI P5 规范修复单见证纠错/异体/损毁标签，完成 `tei_all.rng` 校验并披露或全量提供 `01_DHS` TEI 文件。
- [ ] **R5 & R6**：全面去工程黑话重构全文（清除 59 处 `Wave`、8 处 `RSI-*`、内部工号与 §6.3 同步块），完成双盲匿名化并重写规范 Conclusion 节。

#### Priority 2 — 文献对话、标准互操作与理论边界补强（预计 1.5–2 周）
- [ ] **R7**：新增 Related Work 节，补引 15–20 篇国际 DH / HTR / TEI / CLDF / FAIR / 计算史学文献，对接 Bode、Drucker、Putnam 等理论脉络。
- [ ] **R8**：厘清“机器快照”与“外交底本”边界、估算未审计主体残差与雷达召回率；跑通 `pycldf validate`、补 Concepticon 子集、说明 `162/339` 覆层衰减并接入馆藏 IIIF/PURL 映射。
- [ ] **R9**：新增跨档案可迁移性对比矩阵（Jawi/奥斯曼/满汉/中美洲）与 AI 档案整理伦理专节（劳动、去技能化、能耗与殖民语境）。
- [ ] **S3**：公布预筛器四档数值阈值、空白/透背跳过页零漏检核验及 Counter Gate 误伤评估。

#### Priority 3 — 文风精修、AI 痕迹清理与排版规范（预计 0.5–1 周）
- [ ] **S1**：按文末《AI 写作痕迹与标点审计表》清零冗余 `——` 破折号与工程/宣传套话。
- [ ] **S2**：落地 N4 `5,721` vs `5,719` 注释与 `339 → 342` 映射说明。
- [ ] **S4 & S5**：补齐引用统计量参数、增补白话译注正反样例、转换矢量流程图、规范参考文献（补全吴洁 2021 院校，拆分 CLDF/TEI/CFF 标准条目，将本地文件清单移入 Data & Code Availability）。

#### Total Estimated Effort & Revision Deadline
- **预计总修订周期**：**6–8 周**（Major Revision 标准周期；如确需延期请提前 1 周致函编辑部说明）。
- **逐条回复要求**：请按 `templates/revision_response_template.md` 规范提交《审稿意见逐条回复信（Response to Reviewers）》，逐项回应 `R1–R9`、`S1–S5` 与全部 DA-CRITICAL 指控，在修订稿中以修订模式（Track Changes）标红改动，并附新旧章节/行号对照表。修订稿将发回原审稿人执行第二轮复审（Re-review）。

---

## 专项附录：AI 写作痕迹、标点修辞、术语转译与 N4 口径审计清单

本附录直接面向修订阶段 Priority 3 与 R5/S1/S2 的逐行落地，所有计数与行号均核验自原稿只读快照（`SHA-256: 48fb3e5c...`）。

### 1. 中文双破折号（`——`）超标审计（全文共 `13` 处：作者正文 `12` 处 + 参考文献原篇名 `1` 处）

| 精确行号 | 次数 | 原文片段 | 问题诊断与学术改写建议 |
| --- | :---: | --- | --- |
| **L13** | 2 | `历史文献——混排明清木刻汉字……官话对音——长期构成` | 摘要首句夹注过长；改为括注或拆为两句短句，提升摘要信息密度 |
| **L41** | 1 | `暴露出更严重的工程失控——未受约束的蜂群` | 改用冒号或句号断开，避免单句超 180 字的信息过载 |
| **L60** | 1 | `得以定量结案——5 部独立闽南文献 f=0` | 改为冒号，并替换“定量结案”为“量化检验表明” |
| **L61** | 1 | `强制采用三态受控词表——CORRECTED……` | 改用冒号引导受控词表定义 |
| **L76** | 1 | `硬上限（Counter Gate）——一旦同一句` | 改为句号另起“具体而言，当同一评注……” |
| **L225** | 1 | `系统风险——**叙事数字漂移**` | 改为“即‘叙事数字漂移（Narrative Numeric Drift）’” |
| **L285** | 1 | `三类口径——门禁 PASS 只证` | 改为句号或分号说明边界 |
| **L292** | **4** | `（1）**短命无状态化公理**——以……；（2）**语料互证质量放大公理**——以……；（3）……——在……；（4）……——分权` | **典型 AI 四连排比破折号句式**！建议改为标准编号小段或“（1）**原则名**：具体表述。”格式 |
| *L317* | *1* | *劉莉美 2005 原篇名〈當西方遇見東方——從《明心寶鑑》……〉* | *文献原题，保留不动* |

*(另注：英文摘要 L23 亦存在一对长破折号 `encounters—specifically... annotations—pose`，建议在英文润色时改为更紧凑的定语从句或括注。)*

### 2. 内部工程黑话与 AI 宣传套话逐项转译表

| 类别 | 原稿高频词（实测频次 / 典型行号） | 存在问题 | 推荐的数字人文标准学术译法 |
| --- | --- | --- | --- |
| **内部波次与记录号** | `Wave 1–13` / `Wave 8A/8B`（**59 次**）、`RSI-20261224-01`/`20261226-01`（**8 次**） | 仅在项目内有意义，割裂方法论抽象层次 | 阶段 I（初阶转写）、阶段 II（交叉审计与局部覆层精修）、阶段 III（派生与发布校验）；“前期故障取证审计（2026a/b）” |
| **工程流行词与隐喻** | `Mega-Swarm`/`大蜂群`（**13 次**）、`合龙`（**10 次**）、`护栏`（**7 次**）、`验绿`（**6 次**）、`硬刹车`（**4 次**）、`第一性原理`（**3 次**）、`烧穿`（**2 次**）、`铁律`（**2 次**）、`滚雪球`（L13, L41, L84） | 软件运维/科技媒体口语化色彩过重，不符合 *DSH* / 《数字人文》学理语域 | “短命多轨并行代理架构”“全库归档整合”“可执行规范约束（executable constraints）”“自动化门禁通过”“强制停机阈值”“文献学基本公设”“超出预算上限”“强制规范”“上下文线性累积开销” |
| **内部代理工号与编号** | `qa-w8`/`qa-w10`/`qa-w11`/`qa-w12`/`w11-fixer`/`w13-web-workbench`、`L3/L9/L11–L35`、`补丁 P-04`、`ledger_4`/`TAG-5`、`swarm kill` | 内部脚本/会话日志直接贴入论文正文 | “独立盲视审计模块”“发布前自动一致性核验器”“按文献体裁动态激活标注层”“独立工程待办清单”“强制会话终止与状态回收” |
| **AI 典型宣传/夸张修辞** | `一举完成`（L157）、`严丝合缝`（L200）、`双赢`（L66）、`暴跌 64.8%`（L60）、`从根源斩断`（L65）、`四条公理`（L292） | 语气失之克制，削弱同行评审信任度 | “完成”“严格闭合的恒等核销”“兼顾底本可溯源与校勘可扩展”“下降 64.8%”“结构性阻断”“四项核心设计原则” |

### 3. N4 跨论文与仓库事实口径核验备忘（必须同步修正）

1. **N4（Díaz 1643 共享汉字 `5,721` vs `5,719`）**：原稿 §4.1（L193）记作“初筛 `5,721` 共享汉字，Wave 8 治愈升至 `5,733`”，核查仓库实盘文件证实：`docs/qa_cross_audit/LOOP1_PARALLEL_COPIES.md`（L60）初筛原始计数确为 `5,721`（含未剔除占位符/多字异态前的粗计），而 `docs/comparative_editions/COMP_02_DIAZ_1643_LEIDEN_VS_SBB.md`（L13）与姊妹论文 `PAPER_02` 采用的严格唯一单字头基线为 **`5,719` → 覆层后 `5,733`（净治愈 `+14` 对）**。修订稿 L193 须显式注明：`初筛 5,721（COMP_02 严格单字头口径为 5,719），经高清覆层精修后净增 14 对升至 5,733`，避免审稿人误判为内部数字漂移。
2. **TEI 导出截断口径核验（`01_DHS`）**：核查 `exports/tei/README.md` 证实，18 份分书 TEI 中有 17 份为 `full` 模式，唯独全库最大典籍 `01_DHS_Hispanico_Sinicum.xml`（`1,103` 页）为 `folio-indexed-representative` 模式（`839,336` B）。原稿 §5.4（L260）与表 6（L270）未作区分，须在 R4 中彻底透明化或提供无截断全量包。
3. **CLDF 覆层映射口径核验（`162/339`）**：核查 `exports/cldf/README.md` 证实，`forms.csv`（`90,408` 行）中挂载的覆层状态分布为 `CORRECTED: 121`、`VERIFIED_VARIANT: 38`、`VERIFIED_ILLEGIBLE: 3`（合计 `162` 项），其余 `177` 项非词表/木刻正文类覆层未进入 CLDF 词表。原稿 §5.4（L259）须明示此体裁过滤边界。

---

## Closing

We encourage the author(s) to carefully consider the five independent review reports and the Devil's Advocate stress-test findings above, and to submit a substantially revised, anonymized, and benchmark-grounded manuscript. Please note that the revised manuscript will undergo a full second round of peer review (re-review) with explicit traceability against `R1`–`R9` and `DA-C1`–`DA-C3`.
