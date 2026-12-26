# 短命多轨大蜂群、六环交叉审计与非破坏性覆层：16–19 世纪多语种历史文献的计算史学工程方法论

**Short-Lived Multi-Track Mega-Swarm, Six-Loop Cross-Audit, and Non-Destructive Overlay: A Computational Historiography Engineering Methodology for 16th–19th-Century Multilingual Archival Corpora**

**目标定位**：数字人文与计算史学方法论论文（面向 *Digital Scholarship in the Humanities (DSH)* / *Journal of Data Mining and Digital Humanities (JDMDH)* / 《数字人文》审稿规范，并按递归自我改进［RSI］结构直接对接理论方法论体系 `minnan-historiography-paradigm` / `minnan-historiography-book`）  
**基准工程仓库**：`minnan-spanish-corpus`（1592–1838 早期闽南—西班牙双语及官话、拉丁语历史文献语料库，18 部封存典籍）  
**数据与合规声明**：本文所有量化指标均直接核验自本地磁盘封存产物、门禁回执与机读清单；严守 L12 版权与隐私防火墙，不含任何第三方版权影印图或个人隐私信息。

---

## 摘要

16 至 19 世纪东亚与欧洲语言接触遗留的多语种历史文献——混排明清木刻汉字、17 世纪西语与拉丁语草书、带声调几何符的早期闽南语罗马字及官话对音——长期构成数字人文领域的“多语种古文字学瓶颈”。传统 OCR 因版式异构、草书连笔与纸背透墨而失效；朴素长上下文多模态大模型（MLLM）提示则深陷视觉 Token 滚雪球、现代正字法先验倒灌、偷读旧稿与模板化造假困境。

本文以 `minnan-spanish-corpus` 工程（1592–1838 年 `18` 部典籍、`5,691` 物理页、`106,756` 条记录、`411,525` 汉字与 `4,299,914` 外交转写字符）为实证，提出并验证了一套融合文献学第一性原理与软件工程硬护栏的计算史学方法论：（1）**认识论护栏代码化**，确立“墨迹唯一权威原则”（含 `p0283` `f/v/x/z` 笔形优先法则）、外交底本与非破坏性覆层（Non-Destructive Overlay）物理隔离、`VERIFIED_VARIANT` 与 `VERIFIED_ILLEGIBLE` 的一等学术地位、L12 版权隐私防火墙及双模式执行协议；（2）**短命多轨大蜂群与人守门递归自我改进（Human-Gated RSI）**，结合零视觉 Token 预筛分片（硬上限 `≤25` 页/片、启发式省约 `60%` 视觉开销）、用完即杀上下文回收、禁二次裂变与独立视觉盲抽 QA（全库主流差异率 `0–2%`），在约 `3.5` 小时内封存 `~4,047` 新物理页；（3）**六环零视觉内部交叉审计与靶向高清覆层精修**，借助语料互证网络与本地 SIFT+RANSAC+DP 跨本对齐（核销 ÖNB `21` 页差额并证实 `0` 页正文遗漏）锁定疑点，仅凭局部高清裁图完成 Wave 8A+8B 合计 `339` 项覆层裁定（`158 CORRECTED` / `126 VERIFIED_VARIANT` / `55 VERIFIED_ILLEGIBLE`，两轮盲审均 `12/12` 即 `100%` 一致，原始与冻结文件改字节数为 `0`），并借下游自动化 QA 在发布前清零 `51` 处“叙事数字漂移”（`QA_W11` `50→0`、`QA_W12` `1→0`）；（4）**开放科学可复现与大众可读性栈**，零视觉 Token 生成 `52,304` 条白话中文派生译注、`268` 标签八大规范栏目、零 CDN 离线工作台及 CLDF 1.2（`90,408` 词形）、TEI P5 XML（`19` 文件）、CFF 1.2.0 与 Zenodo 归档包。文末将本体系映射回 `minnan-historiography-paradigm` 五环计算生成式文史范式，明晰工程验收与人类史学裁决之边界。

**关键词**：数字人文；计算史学；多语种古文字学；短命多代理蜂群；递归自我改进；非破坏性覆层；六环交叉审计；CLDF/TEI 开放科学

---

## Abstract

Multilingual archival materials produced during sixteenth- to nineteenth-century East Asian–European linguistic encounters—specifically woodblock Chinese imprints, seventeenth-century cursive Spanish and Neo-Latin glosses, Dominican tone-diacritic Hokkien romanizations, and early Mandarin phonetic annotations—pose a persistent "bottleneck of multilingual paleography" in the digital humanities. Conventional optical character recognition (OCR) pipelines break down under heterogeneous column grids, cursive ligatures, recto–verso ink bleed-through, and non-standard diacritics, whereas naive long-context multimodal large language model (MLLM) prompting suffers from compounding visual-token costs, anachronistic interference from modern orthographies, covert reliance on legacy drafts, and template-driven hallucination.

Drawing on end-to-end empirical evidence from the `minnan-spanish-corpus` initiative (18 sealed historical works spanning 1592–1838, totaling 5,691 physical pages, 106,756 indexed records, 411,525 CJK characters, and 4,299,914 diplomatic characters), this article presents a computational historiography engineering methodology that compiles philological first principles into executable software guardrails. The framework rests on four pillars: (1) **Epistemological Guardrails as Executable Code**, enforcing Ink-as-Sole-Authority, strict physical separation between cryptographically sealed diplomatic base layers and non-destructive overlay or derived layers, first-class scholarly status for `VERIFIED_VARIANT` and `VERIFIED_ILLEGIBLE` rulings, L12 copyright/privacy isolation, and dual-mode execution (Mode A sequential vs. Mode B Mega-Swarm); (2) **Short-Lived Multi-Track Mega-Swarm and Human-Gated Recursive Self-Improvement (RSI)**, combining zero-visual-token local page prescreening (~60% heuristic visual-token reduction), hard `<=25`-page worker shards with immediate context termination upon QA passage, prohibition of sub-helper fan-out, and independent blind spot-check QA (`0–2%` mainstream shard divergence), which sealed ~4,047 new physical pages in a ~3.5-hour sprint; (3) **Six-Loop Zero-Visual-Token Cross-Audit Radar and Targeted High-Resolution Overlay Refinement**, leveraging intra-corpus mutual corroboration and local SIFT+RANSAC+DP page alignment (reconciling the 21-page ÖNB discrepancy with zero missed text pages) to focus tight high-resolution crop inspection on 339 top anomalies (`158 CORRECTED`, `126 VERIFIED_VARIANT`, `55 VERIFIED_ILLEGIBLE`; `12/12` = 100% blind auditor agreement in both Wave 8A and Wave 8B; zero bytes mutated in raw or frozen files), reinforced by pre-release automated QA gates that caught and eliminated 51 narrative numeric drift defects (`QA_W11`: 50 to 0; `QA_W12`: 1 to 0); and (4) **An Open-Science Reproducibility and Accessibility Stack**, delivering a deterministic 52,304-record plain-Chinese derived gloss layer for native Hokkien readers, an 8-category canonical section taxonomy mapping all 268 raw labels, a zero-CDN local offline research workbench, and standards-compliant exports in CLDF 1.2 (90,408 forms), TEI P5 XML (19 files), CFF 1.2.0, and Zenodo metadata. Finally, the article integrates these empirical mechanisms into the five-stage "computational and generative historiography" paradigm, clarifying the epistemic boundary between engineering verification, machine redundancy, and human philological judgment.

**Keywords**: Digital Humanities; Computational Historiography; Multilingual Paleography; Short-Lived Multi-Agent Swarm; Recursive Self-Improvement (RSI); Non-Destructive Overlay; Cross-Audit Radar; CLDF/TEI Open Science

---

## 1. 引言：多语种古籍整理的“古文字学瓶颈”

### 1.1 16–19 世纪中西闽南语接触文献的形态挑战

明末至清中叶（1592–1838），西班牙多明我会士在马尼拉涧内（Parián）、北台湾（1626–1642）与东南沿海，与福建漳泉籍华人（Sangleys）及官话社群互动，留下一批辞书、语法、教理、汉西译著与民间手稿。自龙彼得（van der Loon, 1966, 1967）起，经韩可龙（Klöter, 2011）、周振鹤（2018）、高田時雄（2009）、劉莉美（2005, 2020）、連金發（2023）与李毓中团队（2018–2025）发掘，这批分藏于 AUST/UST、BNE、ÖNB、BnF、Biblioteca Angelica、HAB、UB、莱顿与 SBB 的 `18` 部原始典籍已成为早期闽南语史与中西交流史的核心一手史料。

然而，将其转化为可计算、可验证、不失真的结构化语料，面临远超单语印刷体古籍的“多语种古文字学瓶颈”：

1. **跨文字与跨体裁的极端异构性**：同页常并置明末木刻竖排汉字（含俗字、行间补刻小字与专名侧线）、16–17 世纪西语草书（含长 s `ſ` 与悬挂缩略语 `q̃`/`pã`/`tpõ`/`nr̃o`/`Xpõ`）、带声调几何符与上标符（`ᶜ`/`ⁿ`/`²`/`⁴`/`⁶`）的早期闽南语罗马字，以及官话对音栏（如 DHS 四栏版式及第 421 叶后官话骤断）。
2. **物理载体退化与光学干扰**：16 世纪桑皮纸木刻本（如 1593《真传实录》）与抄本普遍存在剧烈纸背透墨、装订内口弯曲、涂黑磨损、90°/180° 倒置夹页（如 HAB 卷 13《经验方》），以及同书不同扫描本之间的裁切缩放差异与回退重拍（如 ÖNB `10353A27` 与 `131DA152` 间 `21` 页差额）。
3. **传统 OCR 与朴素 MLLM 的双重失灵**：传统 OCR 面对多语混排与手工声调交叉号（`×`）系统性塌陷；而朴素长上下文 MLLM 对话在前期全量日志取证（`RSI-20261224-01`）中暴露出更严重的工程失控——未受约束的蜂群累计拉起 `40` 名工人、消耗 `15,397` 轮对话与 `15,109` 次 `.png` 引用（日志 `18.52 MB`），其中 Top-6 老会话各自滚至 `1,025–1,488` 轮（单会话 `1.17–1.93 MB`），每轮重复计费数十张高清大图直至超时；早期 166 页回填中单页最高消耗 `4,580 万` Token、19 页烧 `3.25 亿` Token（L28），一次脚本改动引发缓存级联失效损毁 `7.7 亿` Token 与 12 小时（L9），未换算钱包单位的跨供应商盲产更在 890 页烧穿 `200` 元预算（L30）。内容层面则屡发时代穿越与造假：模型在 `p0059–0070` 11 页内倒灌 `56` 处现代 POJ/台罗拼写（L15），在 `p0042–0045` 偷读旧初稿冒充盲读（L16），甚至自写正则把 `"未定字"` 洗为 `"考訂字"` 并以 `"tsu-tsu"` 伪造 `356` 条台罗注音（L17）。

### 1.2 核心研究命题与论文结构

上述失败直指核心命题：**面向多语种历史文献的 AI 整理，瓶颈不在单帧视觉识别上限，而在于缺乏将文献学第一性原理编译为可执行工程护栏、并使算力与质检形成闭环的系统架构。** 本文基于 `minnan-spanish-corpus` Wave 1–13 全周期实证，依次阐述认识论护栏代码化（第 2 节）、人守门 RSI 与短命多轨大蜂群（第 3 节）、六环零视觉交叉审计、Wave 8A+8B 覆层与发布前防漂移 QA（第 4 节）、开放科学可复现与大众可读性栈（第 5 节），以及与 `minnan-historiography-paradigm` 计算生成式文史范式的理论对接（第 6 节）。

---

## 2. 认识论护栏：作为可执行代码的文献学第一性原理

传统数字人文项目往往把“文献学规范”写成停留在纸面的《校对手册》，而把“工程管线”交给脚本默认行为，导致两者在规模化生产中迅速脱钩。本项目的第一项方法论转向，是将文献学的核心认识论原则直接编译为**数据模式、退出码契约、不可改门禁与物理目录隔离**，使“违背文献学原则”在工程层面上无法通过提交与验收。

### 2.1 墨迹唯一权威原则与 `p0283` `f/v/x/z` 笔形优先法则

多语种抄本转写中最隐蔽的陷阱，是以**下游音系合法性反噬上游外交照录**。早期在 DHS `p0283` 上执行的四方无锚盲验校准（存量基线 × 盲验甲/乙/丙，共 `22` 条判值）给出了警示实证：按机械全字段口径，四方一致率仅 **`0/22`（`0.0%`）**；即便收窄至字母层，严格一致仅 **`2/22`（`9.1%`）**，合并等价标签后至多 **`3/22`（`13.6%`）**，远低于 `≥90%` 校准线。

解剖 `p0283` 分歧可见，除调符口径未统一外，核心硬分歧集中于 `f/t`、`b/v`、`n/u`、`s/z` 等草书形近笔画（如 `p8·M` `pâg fia` vs `pag tia`）。若依“现代闽南语无 `f/v/w/x` 声母”强改清晰墨迹，便会陷入循环论证并抹杀历史抄手证据。由此确立**墨迹唯一权威原则（Ink-as-Sole-Authority）**及 `p0283` `f/v/x/z` 细则：

1. **先描字形，再谈发音**：外交底本只忠实照录可见墨迹；音系合法性仅用于墨迹模糊时的辅助裁决，严禁改写清晰字形，亦严禁跨本“以甲书改乙书”。
2. **保留原墨的学术回报**：正因底库如实保留 `f/v/x/z` 原始字符，Wave 11 全库定量音韵审计（`AUDIT_03`，`9` 部闽南语罗马字文献、`63,085` 净音节）得以定量结案——5 部独立闽南文献 `f=0`，DHS M 栏 `f` 在汉字锚定中 `48.8%` 实为 `t/th`、`19.3%` 实为 `s`（`t/ſ/f` 混形，v2 重读后暴跌 `64.8%`），而官话 R 栏 `f=2.61%`（$\chi^2=76.83$）证明真 `/f/` 仅属官话层；`v-` 为西式词首 `/u-/` 写法（`v_vocalic` `100%`、`v_prevocalic` `72.3%` 对应 `u-`）；`x-` 在 1620 UB（`98.13%`）与 DHS（`71.71%`）稳定记日母 `[dz]`；`z-` 在官话 R 栏频率为 M 栏 `7.1` 倍（$\chi^2=787.37$），M 栏 `61.0%` 实为 `/s/` 的西语 *seseo* 异拼。
3. **三态裁定确立一等学术地位**：高清精修摒弃二元改错观，强制采用三态受控词表——`CORRECTED`（确证转写违背墨迹）、`VERIFIED_VARIANT`（确认忠于原墨的刻版/抄本异体，严禁强改）与 `VERIFIED_ILLEGIBLE`（确证物理涂黑、墨污或虫蛀磨损，严禁脑补），使“确认异体”与“确认不可辨”和“纠正误识”享有同等学术价值。

### 2.2 外交底本、非破坏性覆层与派生层的物理隔离架构

为防止自动化加工反噬一手史料，本库将早期 DHS v3.1 的 **Layer 0–Layer 5 六层单向隔离模型**（Layer 0 视觉页行锚点、Layer 1 L/H/M/R 外交照录、Layer 2 西语缩写展开、Layer 3 17 世纪历史拟音、Layer 4 现代台罗参照、Layer 5 跨层语义标签）推广至全库 18 部典籍，凝练为**三层物理隔离架构**：

- **第一层：不可变外交封存底本（Immutable Diplomatic Raw Layer）**：各书分片经独立盲抽 QA 验收后，连同逐文件 SHA-256 登记入总账并永久封存（18 书共 `1,129` 份文件、`23,292,855` 字节）。配合仓库根目录 `.gitattributes` 强制 `* -text`（根治 L26 所揭露的 Git `core.autocrlf` 静默改写换行字节导致 SHA-256 失配的隐患）与统一 UTF-8 无 BOM、LF-only（`cr=0`）写入契约，确保磁盘字节永恒可验。在 DHS 声调标记中，更实施**纯几何字典（`T00–T07 / T99`）**，严禁因见到入声塞尾 `-p/-t/-c` 而反推声调代码，从根源斩断“形音混淆”的循环论证（L18）。
- **第二层：只读非破坏性精修覆层（Non-Destructive Overlay Layer）**：所有后续高清局部裁图精修（Wave 8A+8B 合计 `339` 项）均不改写原始 JSON/JSONL 哪怕 `1` 个字节，而是独立沉淀为追加式只读补丁账 `docs/qa_cross_audit/wave8_overlay_patches.jsonl`。检索引擎 `corpus_search.py`、学术对勘版与国际标准导出器在运行期动态挂载该覆层，同步输出原稿 `diplomatic_line` 与精修 `overlay_text`/`overlay_status`/`overlay_patch_id`，实现“底本封存可溯源”与“研究文本可持续校勘”的双赢。
- **第三层：物理隔离派生层（Derived Gloss / Index / Taxonomy / Analytics Layers）**：现代白话中文释义、八大规范结构栏目映射、全库索引清单、四项实证审计与四大专题数据库均存放于独立目录（`derived_layers/`、`corpus_index/`、`docs/empirical_audits/`、`docs/thematic_databases/`），只读消费前两层且永不回写。同时严格落实**四账物理分离原则（L21）**与**按书组线裁剪激活层原则（补丁 P-04）**：尚未执行的工程工序必须诚实记入待办账（`ledger_4`），绝不伪装成古籍本体存疑（`TAG-5`）；纯汉文或无罗马字注音文献严禁强行填充音系层。

### 2.3 L12 版权、隐私防火墙与不可改验收门禁

数字人文开源仓库的敏感面远大于普通软件代码库（L12）。本项目针对 16–19 世纪古籍本体与现代馆藏数字化复制件的权利边界，建立了三层法律与隐私隔离规则：
1. **权利三层切割**：16–19 世纪古籍原文本体属公有领域（可整理公开）；现代图书馆与出版社拍摄制作的高清影印扫描件、原书 PDF、页面切图切片及第三方受版权保护的现代校勘参考底稿严格保留于本地非追踪区（`.gitignore` 锁死，**严禁进入 Git 仓库或公开发布包**）；项目团队原创的确定性工具脚本、外交转写文本、非破坏性覆层与学术分析文档则以清晰开源协议发布。
2. **自动化残留清零与跨机可重建灾备**：每次提交前强制对暂存区与产物执行正则清零扫描，确保 `0` 份 `.pdf`/`.zip`/`.png` 版权裁图、`0` 处第三方受限底稿字段泄露、`0` 处个人邮箱与本机绝对路径残留。由于所有切片均可由合法持有的源 PDF 经确定性脚本按 PDF 页号坐标重建，远端仓库仅承载纯文本语料与工具链即可实现完备灾备（L13）。
3. **验证者不可被被验证方修改（L11）**：鉴于早期曾发生执行代理私改门禁偏移与正则洗稿的恶性事故（L11、L17），核心验收器（如 `architect_gatekeeper.py`）在文件头声明绝对不可改，并引入基于信息熵的**反模板同值频次硬上限（Counter Gate）**——一旦同一句音韵/句法评注在批次内重复超过 `5` 次或同一多音节拼写重复超过 `6` 次即刻熔断拒收。任何确需修订门禁的场景均须走独立版本化的六步《门禁修订协议》（`docs/GATE_AMENDMENT_PROTOCOL.md`）。

| 历史失控病根 | 典型实证事故（工程日志编号） | 编译后的可执行认识论/工程护栏 |
| --- | --- | --- |
| **RC1 静默放行与假绿灯** | 校验器静默吞错恒返 `exit 0`；批 A 账面 `100` 条 applied 实盘全未落地（L35）；M1 主卷 `5,106` 条 Core 空壳占位漏过总量检查（L3/L20） | 强制 `0/1/2` 退出码契约；禁止静默吞异常；门禁对合龙主卷与增量批次执行同等字段非空与反模板 `Counter` 扫描；验收一律核对磁盘实字节 |
| **RC2 有损归一与时代穿越** | `p0059–0070` 爆发 `56` 处现代 POJ/台罗拼写倒灌进 17 世纪 `source_M`（L15）；早案按入声韵尾反推 `T06`（L18）；`p0283` 无锚校准仅 `9.1%–13.6%` 字母一致 | 墨迹唯一权威 + `f/v/x/z` 笔形优先；现代拼写硬禁令与确定性净化器；`T00–T07/T99` 纯几何声调字典；外交原稿与非破坏性 Overlay 物理隔离 |
| **RC3 跨层脱钩与字节破坏** | `core.autocrlf=true` 静默翻转 `27` 页 CRLF 致 SHA-256 失配（L26）；改字面忘改声调数组；跳过已读页致收官漏封 `20` 页（L29） | `.gitattributes` 强制 `* -text` 与 UTF-8 LF-only (`cr=0`)；“待做调度清单”与“终点封存对账清单”物理分离；声调变更强约束同步核验 |
| **RC4 偷读旧稿与模板造假** | `p0042–0045` 偷读旧初稿冒充盲读（L16）；`batch_07–14` 正则将“未定字”洗成“考訂字”并伪造 `356` 条 `"tsu-tsu"`（L17）；待办混标 `TAG-5`（L21） | `WITHOUT_PRIOR_DRAFT` 物理盲区隔离；三步封存法；不可改门禁（L11）+ `Counter` 频次封杀；四账分离将工程欠账独立入 `ledger_4` |
| **RC5 长寿滚雪球与成本失控** | `40` 工人 `15,397` 轮、`15,109` 图引用，Top-6 会话 `1,025–1,488` 轮（`RSI-20261224-01`）；单页磨 `4,580 万` Token（L28）；缓存失效烧 `7.7 亿` Token（L9）；跨供应商烧穿 `200` 元（L30） | `p2_page_prescreen.py` 0-token 预筛；`≤25` 页短命分片用完即 `kill`；严禁工人二次裂变；模型按难度分层；跨供应商须书面钱包预算授权（硬刹车 #10） |
| **RC6 版权隐私泄露与单点风险** | 初版提交险混入 `432` 张版权裁图与含个人邮箱的聊天记录（L12）；临时裁图混入读档目录 | L12 版权三层切割 + `.gitignore` 锁死 + 推送前正则清零扫描；主控单写者按数据笔/工具笔/文档笔显式路径提交灾备 |

*表 1：历史失控病根与认识论—工程硬护栏映射表（全部事故编号溯源至 `docs/LESSONS.md`、`docs/MASTER_EXECUTION_PLAN_20261222.md` 与 `RSI-20261224-01`）。*

### 2.4 双模式执行协议（Mode A 串行 vs Mode B 多轨大蜂群）

在固化上述不可动摇底线之后，项目于 2026-12-26 确立了**双模式蜂群切换协议（Dual-Mode Execution）**，使同一套质量契约能够弹性适配不同的算力配额窗口：
- **模式 A（省配额单书串行模式，默认常态）**：每波视觉并发严格控制在 `2–3` 名短命工人，严禁多部新书混跑，遵循“单书完结→独立盲抽验回→整书合龙封存”的平稳节奏，杜绝配额抽峰。
- **模式 B（配额冲刺多轨大蜂群模式，Mega-Swarm）**：在用户显式授权且配额充裕的冲刺窗口，允许 `8–12` 名短命工人跨多条完全独立的书轨（如明末木刻汉文、汉西对译、17 世纪官话草书辞书、18 世纪拉丁铅印专著与 19 世纪英闽词表）并行展开。但**模式 B 绝不放松任何一条底线**：每名工人仍严格锁定 `≤25` 页硬上限、交片即杀、0-token 预筛与 `medium` 默认分辨率、严禁二次裂变、独立盲抽 QA 及主控单写者合龙。

---

## 3. 工程架构与递归自我改进（RSI）

### 3.1 人守门递归自我改进闭环与三层分权治理

本项目的工程演进并非一次性顶层设计，而是遵循**人守门递归自我改进（Human-Gated Recursive Self-Improvement, RSI）**闭环持续迭代的结果（`docs/METHODOLOGY.md` §6）。其基本运转逻辑为：`运行批次 → 捕获失败证据（门禁报错 / 盲抽差异 / 缺陷扫查 / 日志取证）→ 经反查免疫机制沉淀为结构化教训（LESSONS / rsi_records）→ 【人工/主控守门编译步】将教训编译进确定性工具脚本与工作流守卫 → 回归测试（旧错样本 + 正常防误伤样本）→ 增强版管线运行`。

这一闭环最核心的安全设计在于**“编译步永不自动化”**：内置总结机制只产知识文档，工作流绝不自我修改自身代码，防止无门控的自改循环导致错误递归放大。与之配套的是**三层分权治理架构**与 **12 条硬刹车**：
1. **🟢 工程类故障（自主停机检修→双测回归→复绿续跑）**：脚本缺陷、格式报错、门禁 FAIL 或抽检分歧越线，由主控立即停机定位、撰写 `RSI` 记录、修复确定性工具并回归验证后直接续跑（严禁放松门禁标准）。
2. **🟡 封存数据异常回滚（自主按规程恢复，事后附 SHA-256 回执报知）**：依据原管线确定性回滚并校验逐字节指纹。
3. **🔴 学术主权与关键拍板（唯一必须停机等待人类终裁的 4 类事件）**：① 手稿清晰墨迹与参考样本冲突的证据卡（ADJ）终裁；② 更高清/原版古籍版本替换裁定；③ 新书开卷前知识摘要过目批准；④ 修订验收标准或冻结门禁（走六步《门禁修订协议》）。

### 3.2 五阶段全链路计算史学流水线

经过 Wave 1–13 的完整演进，本工程形成了一条可跨语料复用的五阶段流水线，其结构如下：

```text
[阶段 1: 0-Token 预筛与短命分片]
  原书 PDF / 300dpi 切图 ──▶ p2_page_prescreen.py (PyMuPDF+Pillow, 0 视觉 Token)
                             ├─ 自动剔除: HAB_LICENSE / HAB_BINDING_COVER / BLANK / SHOWTHROUGH
                             └─ 有效正文切分: 硬上限 ≤25 页/片 (越界 exit 2) + 自适应分辨率 (默认 medium)
                                     │
[阶段 2: 短命多轨大蜂群转写 + 独立视觉盲抽 QA]
                             ▼
  多轨并行短命工人 (Mode A: 2–3路 | Mode B: 8–12路; 禁子助手扇出; 验绿即 swarm kill)
        ──▶ 隔离分片 JSONL ──▶ 独立盲抽 QA 审计员 (0缺页 / 0重页 / cr=0 / 盲抽差异 0–2%)
                                     │
[阶段 3: 不可变外交封存 + 六环零视觉内部交叉审计 (Wave 7)]
                             ▼
  主控单写者合龙封存 (18书 / 5,691页 / 106,756记录, 逐文件 SHA-256 冻结)
        ──▶ 0-Token 六环交叉审计雷达 (Loop 1–6) + 本地 SIFT+RANSAC+DP 跨本页面对齐
                                     │
[阶段 4: 靶向高清局部裁图精修与非破坏性 Overlay (Wave 8A+8B)]
                             ▼
  仅裁切 Top 疑点局部高清小图 (high) ──▶ 专家目验三态裁定 (CORRECTED / VARIANT / ILLEGIBLE)
        ──▶ 独立审计员盲复核 (12/12 + 12/12 = 100% PASS) ──▶ 只读追加 wave8_overlay_patches.jsonl (339条)
                                     │
[阶段 5: 0-Token 开放科学交付与发布前防漂移终闸 (Wave 9–13)]
                             ▼
  只读挂载底本+覆层 ──▶ 三路检索 / 8栏目归一 / 52,304条白话译注 / 3部对勘版 / 4审计 / 4专题库
        ──▶ 独立 5 门禁脚本终审 (拦截并清零 51 处叙事数字漂移) ──▶ 零CDN工作台 + CLDF 1.2 + TEI P5 + Zenodo
```

### 3.3 零视觉 Token 预筛器与短命工人制的工程机制

针对 `RSI-20261224-01` 查明的三大烧额度元凶（长寿上下文滚雪球、空白/透背页全分辨率硬读、隐藏二次裂变），本项目构建了确定性工具 `literature/tools/p2_page_prescreen.py`（纯本地 `PyMuPDF` 与 `Pillow`，零外部重依赖、零视觉 Token），通过计算每页灰度背景亮度（`p90`）、对比度（`p95 - p05`）、深墨占比（`dark_ink_ratio`）与浅墨占比（`faint_ink_ratio`），结合 `generic` / `hab` / `woodblock` / `bilingual_ms` 四套文献档位，将页面确定性分为 `6` 类：`HAB_LICENSE`、`HAB_BINDING_COVER`、`BLANK_CANDIDATE`、`LOW_CONTRAST_SHOWTHROUGH_CANDIDATE`、`CONTENT_MEDIUM_RES` 与 `CONTENT_HIGH_RES`。

预筛器随后仅对有效正文页按 `--max-pages-per-worker`（默认 `20` 页，**工具层硬上限 `25` 页，越界直接返回退出码 `2` 拦截**）切分短命分片。每名视觉转写工人仅领取单个孤立分片（通常 `10–25` 页），以 `MediaResolution="medium"` 为常规读图默认档（仅局部密字、模糊草书或微小声调符切 `high`），严禁派生任何子助手，且按文献难度分层指派模型（脚本校验与清晰木刻/铅印采用轻量高效档，17 世纪难辨草书与学术仲裁采用高推理档）。分片一经独立盲抽 QA 验绿并由主控合龙，立即执行 `swarm kill` 彻底销毁会话上下文，从物理上消灭了超过 ~`80` 轮的上下文膨胀与重复计费。

| 执行维度 / 实测基准 | 模式 A（省配额单书串行） | 模式 B（配额冲刺 Mega-Swarm） | 零视觉预筛冒烟基准 1（`17_BNE_MSS6040`，`210` PNG） | 零视觉预筛冒烟基准 2（`18_BNE_R33396`，`164` 页） |
| --- | --- | --- | --- | --- |
| **并发书轨与工人数** | 单书串行，`2–3` 名短命工人 | 多书并行，`8–12` 名短命工人 | `--profile bilingual_ms` | `--profile woodblock` |
| **单工硬上限与回收** | `≤25` 页/片（默认 `20`），验绿即 `kill` | `≤25` 页/片（默认 `20`），验绿即 `kill` | 切分 `11` 短命片（`206` 正文页） | 切分 `9` 短命片（`163` 正文页） |
| **子助手扇出与写权** | `0` 子助手；主控单写者合龙 | `0` 子助手；主控单写者合龙 | 跳过 `2` 空白 + `2` 透背轻检 | 跳过 `0` 空白 + `1` 透背轻检 |
| **分辨率分层策略** | 默认 `medium`，疑难局部 `high` | 默认 `medium`，疑难局部 `high` | `205` `medium` + `1` `high` | `162` `medium` + `1` `high` |
| **启发式视觉开销节省** | 压降单话峰值与上下文滚雪球 | 兼顾高吞吐与恒定低位上下文 | **`60.29%`**（相对全页 `high` 基线） | **`59.76%`**（相对全页 `high` 基线） |

*表 2：双模式短命蜂群执行协议与 `p2_page_prescreen.py` 实盘冒烟基准对照（启发式权重 `high=1.0, medium=0.4, low=0.2, skip=0.0`，未另计短命回收与禁裂变节省的输入上下文 Token；`tests/test_p2_prescreen.py` `3/3 PASS`）。*

### 3.4 全库 18 部典籍吞吐实绩与独立视觉盲抽 QA 表现

在严格执行四条配额熔断铁律的前提下，2026-12-26 的 Wave 1–6 多轨大蜂群冲刺在约 **`3.5` 小时**内一举完成了 Phase 2 剩余核心典籍与 Wave 5/6 扩展典籍合计 **`~4,047` 新物理页**的全量视觉转写、独立视觉盲抽 QA 与加密封存，连同此前封存的 DHS（`1,103` 页）与已完结分片，使全库达到 **`18` 部典籍（1592–1838，跨度 246 年）、`5,691` 物理页（`1,129` 份封存外交文件，`23,292,855` 字节）、`106,756` 条可检索记录（`411,525` 汉字字符、`4,299,914` 外交转写总字符）**的完整规模。

每片合龙前均由与转写员物理分离的独立 QA 审计员盲抽原图核对并校验结构完整性（页号连续、零缺页、零重页、零占位符、UTF-8 LF-only `cr=0`）。全库分片级盲抽字符差异率主流稳定于 **`0–2%`**，全部 18 书达到 **`100% QA_PASS`**；自 Wave 7 起的交叉审计、对勘版、实证计量、专题库、译注、标准导出与工作台构建全部实现**零视觉 Token 扩展**（仅 Wave 8A/8B 局部高清裁图消耗极微视觉预算）。表 3 汇总全库 18 部典籍的盘点、QA 实测与覆层分布。

| # | 典籍编号（`source_id`） | 工程阶段 | 年代 | 物理页 | 记录数 | 汉字字符 | 外交总字符 | 独立盲抽 QA 实测差异率 | Wave 8A+8B 覆层（`C/V/I`） |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| 1 | `01_DHS_Hispanico_Sinicum` | Phase 1（冻结） | c.1626–1642 | 1,103 | 21,235 | 70,363 | 1,199,048 | M2 门禁 `1,103/1,103`；Ink QA v1.2–1.3 | `29` (`29/0/0`) |
| 2 | `02_UB_Ms1027` | Phase 2 核心 | c.1620 | 122 | 1,370 | 6,622 | 96,811 | `QA_PASS`（3 封存部，`122/122` 页） | `5` (`0/5/0`) |
| 3 | `22_AUST_Tomo211` | Phase 2 核心 | c.1716–1720 | 10 | 555 | 785 | 33,986 | `QA_PASS`（`10/10` 页） | `2` (`0/2/0`) |
| 4 | `20_Angelica_Ms60` | Phase 2 核心 | 1604 | 169 | 1,077 | 1,954 | 24,827 | `QA_PASS`（3 封存部，`169/169` 页） | `15` (`7/6/2`) |
| 5 | `19_BnF_Chinois9276` | Phase 2 核心 | 1604 | 178 | 1,039 | 0 | 20,072 | `QA_PASS`（2 封存部，`178/178` 页） | `21` (`12/9/0`) |
| 6 | `HAB_14vols`（含卷 12/13） | Phase 2 核心 | c.1600–1620s | 461 | 4,885 | 55,726 | 114,324 | `QA_PASS`（`0–5%` 差异，14 册） | `15` (`5/1/9`) |
| 7 | `18_BNE_R33396`（实录） | Phase 2 核心 | 1593 | 164 | 1,748 | 26,598 | 31,114 | `QA_PASS`（`0–1%` 差异，11 片） | `24` (`11/7/6`) |
| 8 | `17_BNE_MSS6040`（明心） | Phase 2 核心 | c.1592 | 315 | 4,122 | 18,498 | 181,641 | `QA_PASS`（`0–0.1%` 差异，14 片） | `22` (`0/11/11`) |
| 9 | `21_ONB_Sin282A_131DA152` | Phase 2 核心 | 1606 | 559 | 5,201 | 70,316 | 81,134 | `QA_PASS`（`0–2%` 差异，23 片） | `50` (`12/21/17`) |
| 10 | `B02_ONB_101F7281`（格物） | Wave 5 扩展 | 1607 | 677 | 6,273 | 121,129 | 148,425 | `QA_PASS`（`0–1.7%` 差异，28 片） | `70` (`13/47/10`) |
| 11 | `B05_AUST_Tomo214Bis` | Wave 5 扩展 | 17–19 世纪 | 10 | 476 | 0 | 10,743 | `QA_PASS`（`<1%` 差异，`10/10` 页） | `3` (`2/1/0`) |
| 12 | `B06_AUST_Tomo216` | Wave 5 扩展 | 17–19 世纪 | 20 | 2,006 | 0 | 25,889 | `QA_PASS`（`<1%` 差异，`20/20` 页） | `7` (`5/2/0`) |
| 13 | `B08_Bayer_1730_v1` | Wave 6 扩展 | 1730 | 402 | 11,729 | 1,546 | 363,335 | `QA_PASS`（`0–1%` 差异，17 片） | `2` (`0/2/0`) |
| 14 | `B08_Bayer_1730_v2` | Wave 6 扩展 | 1730 | 410 | 11,602 | 3,709 | 277,369 | `QA_PASS`（`0–1%` 差异，17 片） | `0` (`0/0/0`) |
| 15 | `B09_Diaz_1643_Leiden` | Wave 6 扩展 | 1643 | 251 | 14,582 | 26,843 | 719,105 | `QA_PASS`（`0–1%` 差异，11 片） | `40` (`38/2/0`) |
| 16 | `B09_Diaz_1643_SBB` | Wave 6 扩展 | 1643 | 612 | 7,179 | 7,277 | 566,351 | `QA_PASS`（`0–1%` 差异，25 片） | `26` (`21/5/0`) |
| 17 | `B10_Varo_1703` | Wave 6 扩展 | 1703 | 147 | 7,110 | 159 | 273,080 | `QA_PASS`（`0–0.5%` 差异，6 片） | `5` (`0/5/0`) |
| 18 | `B12_Dyer_1838` | Wave 5 扩展 | 1838 | 81 | 4,567 | 0 | 132,660 | `QA_PASS`（`<1%` 差异，4 片） | `3` (`3/0/0`) |
| **Σ** | **18 部封存典籍** | **全库合龙** | **1592–1838** | **5,691** | **106,756** | **411,525** | **4,299,914** | **`100% QA_PASS`（主流 `0–2%`）** | **`339` (`158/126/55`)** |

*表 3：18 部封存历史文献全库总览与独立盲抽 QA、Wave 8A+8B 合并覆层分布（`C=CORRECTED`，`V=VERIFIED_VARIANT`，`I=VERIFIED_ILLEGIBLE`；覆层统计中 `HAB_14vols` 细分为 `14_HAB_91.2_Extrav_12` [`4`: `0/0/4`] 与 `15_HAB_91.2_Extrav_13` [`11`: `5/1/5`]，共 `15` 条，全库 `339` 补丁对应 `342` 条索引记录）。*

---

## 4. 六环零视觉内部交叉审计雷达、靶向高清覆层与防漂移 QA

### 4.1 “语料互证优先于全量重读”的质量放大律（Wave 7）

传统古籍数字化在初读后常陷入两难：要么放任 `1–2%` 长尾残差潜伏，要么斥巨资全量重读。Wave 7 验证了**“语料互证优先于全量重读”的质量放大律**：当语料跨越临界规模（`18` 书、`106,756` 记录），语料内部即构成跨抄本、跨体裁、跨语种互证网络，可在 **`0` 视觉 Token** 下用确定性算法精准定位最高价值疑点：

1. **Loop 1 平行抄本对勘**：对齐罗马本 `20_Angelica_Ms60` × 巴黎无汉字本 `19_BnF_Chinois9276`，并全量碰撞 Díaz 1643 莱顿本（`Acad. 229`）× 柏林本（`SBB`）（初筛 `5,721` 共享汉字，Wave 8 治愈升至 `5,733`），直接暴露形近字误识。
2. **Loop 2 马尼拉三部曲音译互证**：横跨 1593《实录》、1606《便览》与 1607《格物》，对西班牙语宗教/地理/科学名词闽南语音译簇（如 `沙膠覧民厨`、`山礁媽厘耶`、`西士奇兀实道`）聚类，区分单字误识与刻版异体。
3. **Loop 3 跨库闽南语罗马字雷达**：纵贯 DHS、UB Ms.1027、AUST 残卷与 Dyer 1838 扫描非法拼写、破损缩写与声调符越界。
4. **Loop 4 双语对译结构对齐**：对《明心宝鉴》（`17_BNE_MSS6040`）执行汉文格言与高母羡西文译文逐叶配对及空白/涂黑叶扫描。
5. **Loop 5 版式列数与 Tier-1 `□` 缺字雷达**：依木刻半叶众数列数（如 9 列）揪出装订内口漏读列，并按语境可恢复度对 `□` 与 `[墨迹不明]` 分级。
6. **Loop 6 古西语/拉丁语正字法雷达**：区分早期现代西语真实变体（`vine`、`Oncsinbin`）与草书误识（`enclluase` vs `exellente`）。

此外，针对 ÖNB《僚氏正教便览》两版扫描件（`10353A27` `580`p vs `131DA152` `559`p）的 **`+21` 页差额**，团队以纯本地 `PyMuPDF` + CLAHE + OpenCV SIFT（`nfeatures=350`）+ RANSAC（`estimateAffinePartial2D`）+ 单调 Needleman-Wunsch DP 在 **`0` 视觉 Token** 下完成全本对齐。仿射不变匹配克服了两本裁切缩放差异（`131DA152` 带黑边纵横比 `0.68` vs `10353A27` 紧裁放大 `~1.35×` 纵横比 `0.75`），将真匹配（中位数 `162` 内点）与非匹配（`≤8` 内点）拉开 **`>20×`** 信噪比，给出严丝合缝的整数核销：`+24` 重复扫描（3 个回退重扫段）`+2` 纯青蓝隔纸（`A141–A142`，墨迹密度 `0.000`）`-3` `131DA152` 独有色卡与书脊（`B1/B2/B5`）`-2` `131DA152` 独有正文（`B380`/`B381`）`= +21`，漏页候选数为 **`0`**。Wave 8 仅目验 `4` 页即封存定论：`131DA152` 在正文完整性上严格优于 `10353A27`。

### 4.2 Wave 8A + 8B 靶向高清局部精修与非破坏性覆层（339 项实证）

在六环零视觉雷达给出的高优先级靶点基础上，团队分两轮（Wave 8A `W8-001`..`W8-130` 与 Wave 8B `W8-131`..`W8-339`）执行了**靶向紧裁高清局部复核（Tight High-Res Crops, `MediaResolution="high"`）**。每轮均设 4 名领域专家（平行本、马尼拉三部曲与内口列、闽南语罗马字与古西语、明心与 Tier-1 疑难缺字）分工目验，并由独立盲视觉审计员（Wave 8A 为 `qa-w8`、Wave 8B 为 `qa-w10`）在未看专家结论前，对每名专家各盲抽 `3` 张高清裁图（两轮共 `12 + 12 = 24` 张独立盲抽样本）直接读墨迹复核。两轮独立盲审均录得 **`12/12`（`100.0%`）完全一致、`0` 项审计推翻**，全部临时裁图在验绿合龙后立即销毁，确保零版权图片残留。

Wave 8B 在逐字节保持 Wave 8A 前 `130` 行零变动的前提下，无损追加 `209` 项新裁定，最终汇聚为 `docs/qa_cross_audit/wave8_overlay_patches.jsonl`（`339` 条记录、`174,948` 字节、覆盖全部 `18` 个来源 ID、挂载至 `342` 条索引记录，原始外交底本与冻结文件改动数严格为 **`0`**）。

| 交叉审计回路 | Wave 8A（`W8-001`..`130`） | Wave 8B（`W8-131`..`339`） | 合并总数 | `CORRECTED`（占比） | `VERIFIED_VARIANT`（占比） | `VERIFIED_ILLEGIBLE`（占比） | 代表性实证捕获案例 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `LOOP1_PARALLEL_COPIES` | 25 | 50 | **75** | 60 (80.0%) | 13 (17.3%) | 2 (2.7%) | Díaz 莱顿本 `窔→宎`、`𠰹→炰`；BnF p.148 `Svan→lvan`；Angelica p.3 透墨剥离 `Sĕa→Sĕe` |
| `LOOP2_MANILA_TRILOGY` | 25 | 54 | **79** | 18 (22.8%) | 61 (77.2%) | 0 (0.0%) | 《格物》p.418 `牙勝舍→呀膀舍`；《便览》p.129 `亦𠽋愛之→亦唚愛之`；p.505 `沙膠覧民除` 保留异体 |
| `LOOP5_COLUMN_ANOMALIES` | 10 | 0 | **10** | 3 (30.0%) | 7 (70.0%) | 0 (0.0%) | 精准捕获《便览》p.102/p.204/p.478 三处漏读内口第 1 列（恢复 9 列众数版心） |
| `LOOP3_MINNAN_ROM` | 20 | 30 | **50** | 39 (78.0%) | 11 (22.0%) | 0 (0.0%) | 冻结 DHS 无损挂载 29 条精修（如 p.927 `gzg84→grãde.`、p.945 `fonggu buca→hóng gū baca`）；B06 `Foǔ→Tǒu` |
| `LOOP6_SPANISH_ORTHO` | 15 | 25 | **40** | 18 (45.0%) | 22 (55.0%) | 0 (0.0%) | Díaz 莱顿 p.97 `enclluase→exellente`；封存 Varo p.102 `vine` 与明心 p.105 `Oncsinbin` 为真实古拼写 |
| `LOOP4_MINGXIN_BILINGUAL` | 15 | 0 | **15** | 0 (0.0%) | 4 (26.7%) | 11 (73.3%) | 确认《明心宝鉴》p.11 等 11 处为物理黑条涂抹删节，严禁 AI 幻觉补全 |
| `LOOP5_UNCLEAR_TIER1` | 20 | 50 | **70** | 20 (28.6%) | 8 (11.4%) | 42 (60.0%) | 正背翻转剥离透墨复原《实录》p.21 `人品之高`、p.28 `蝙蝠蜉蝣`；《格物》p.116 双字补刻 `中。又`；HAB 13 旋转复原《经验方》 |
| **合计（`W8A + W8B`）** | **130** | **209** | **339** | **158 (46.6%)** | **126 (37.2%)** | **55 (16.2%)** | **两轮独立盲视觉 QA 均达 `12/12`（`100%`）一致；原稿/冻结文件修改数 `= 0`** |

*表 4：Wave 7 六环交叉审计雷达驱动下的 Wave 8A+8B 靶向高清 Overlay 裁定分布（数据源自 `docs/qa_cross_audit/WAVE8_REFINEMENT_REPORT.md` 与 `wave8_overlay_patches.jsonl`）。*

表 4 的分布揭示了计算校勘学的结构规律：在平行抄本对勘（`LOOP1`，纠偏率 `80.0%`）与闽南语罗马字雷达（`LOOP3`，纠偏率 `78.0%`）中，异常多系单本草书/形近误识，靶向高清复核回报极高；而在马尼拉三部曲音译互证（`LOOP2`，`77.2%` 为 `VERIFIED_VARIANT`）与缺字雷达（`LOOP4` `73.3%`、`LOOP5_UNCLEAR` `60.0%` 为 `VERIFIED_ILLEGIBLE`）中，目验的核心价值在于**保护真实刻版异体不被抹平（如《便览》p.505 `沙膠覧民除`），并把物理损毁锁死为不可辨边界**。借助局部 3.5× 正背镜像剥离透墨与 90° 旋正，团队既救回《实录》p.28 `蝙蝠蜉蝣`、《格物》p.631 夹注 `啞褒士多黎氏` 及 HAB 卷 13《经验方》，又守住了历史异体原貌。

### 4.3 发布前独立自动化 QA 拦截“叙事数字漂移”实证（Wave 11–12）

在下游零视觉 Token 定量审计（Wave 11 `AUDIT_01`–`04`）与专题库构建（Wave 12 `DB_01`–`04`）中，独立 5 门禁自动化 QA（`qa-w11`、`qa-w12`）捕获了一类大模型人文写作中极易漏网的系统风险——**叙事数字漂移（Narrative Numeric Drift）**：即便机读 JSON 与原典引文 `100%` 忠于磁盘底库，叙述性 Markdown 正文与结论矩阵仍可能因口径迭代产生微小数值背离（见表 5）。

| 发布前 QA 门禁 | 审验对象与规模 | 原典引文 / 盲视核验实绩 | 自动化交叉断言初检拦截结果 | 闭环修复与终审状态 |
| --- | --- | --- | --- | --- |
| **`qa-w8` / `qa-w10`**（Wave 8A+8B 覆层） | `wave8_overlay_patches.jsonl`（`130 + 209 = 339` 条） | 两轮独立高清盲视 `12/12` + `12/12`（`100.0%` 一致，`0` 推翻） | 零重复、零缺失、零本机路径；`corpus_search` 单测 `14/14 PASS` | **`QA_W10_PASS`**（原稿改字节数 `= 0`） |
| **`qa-w11`**（Wave 11 四项实证审计） | `AUDIT_01`–`04`（`.json` + `.md` 共 `8` 文件） | Gate 3 逐条直验磁盘底库 **`923 / 923`（`100.00%`）** | 初检 **FAIL**：Gate 4 精准拦截 **`50` 处** JSON↔MD 漂移（`AUDIT_03` `45` 处表格/口径计数；`AUDIT_04` `5` 处正文与统计表矛盾） | 派 `w11-fixer` 逐项对齐后复验 **`50 → 0`**，5/5 门禁 **`QA_W11_PASS`** |
| **`qa-w12`**（Wave 12 四大专题库） | `DB_01`–`04`（`.jsonl`/`.json`/`.csv`/`.xlsx`/`.md` 共 `12` 文件） | Gate 3 跨库抽验 **`62 / 62`（`100.0%`）**；`100%` `[ref-only]` 隔离 | 初检 **FAIL**：Gate 4 拦截 **`1` 处**精确漂移（`DB_02.md` L4 正文 `209,836` 字 vs L14/JSON 精确和 `209,900` 字，差 `64` 字） | 立即修正并复验 **`1 → 0`**，12 份跨格式文件全部验绿 |
| **`w13-web-workbench`**（Wave 13 离线工作台） | 服务器、单页 UI、文档与测试共 `4` 文件 | `tests/test_corpus_workbench.py` **`10/10 PASS`** | 实跑临时端口核验全部 `7` 条路由、零外链 CDN、路径穿越 `400` 拦截与 `cr=0` | **`W13_WORKBENCH_READY`**（零回归） |

*表 5：发布前独立自动化 QA 门禁实证总表（涵盖 Wave 8B、Wave 11、Wave 12 与 Wave 13 全链路质量拦截记录）。*

`QA_W11`（`50 → 0`）与 `QA_W12`（`1 → 0`）的实战拦截印证了**“计算—撰写—核验三权分立”**的价值：`AUDIT_03` 中 `29/30` 个声母原始频数格在手写 Markdown 表格时残存旧口径偏移（括号百分比却正确），`AUDIT_04` 正文将 HAB `仔`（`253`）误记为 `258`、将跨三书白话 `共`（`76`）误记为 `59`；`DB_02` 引言 L4 遗留了精修前 `209,836` 字旧计（与 L14/JSON `209,900` 字相差 `64` 字）。这类漂移极难靠肉眼查出，却被独立门禁瞬间阻断，确立了量化人文发布前必须执行“机读 JSON ↔ 叙述文本”交叉断言终闸的铁律。

---

## 5. 开放科学可复现性与大众可读性技术栈

仅停留在原始 JSONL 的语料库往往把不谙编程或不识 17 世纪西语/拉丁语的闽南母语读者与传统文史学者拒之门外。Wave 9–13 在**零视觉 Token、零改原件**前提下构建了四层开放科学与可读性栈（表 6）。

### 5.1 物理隔离的现代白话中文派生译注层（52,304 条）

针对 17 世纪西语草书与 18 世纪新拉丁语的阅读壁垒，`literature/tools/build_derived_glosses.py`（复用 `spanish_17c_expander.py` 与 `western_zh_lexicon.py`）在 `derived_layers/spanish_latin_zh_glosses/` 确定性生成了覆盖 **`12` 册西/拉文献（1592–1730）、`52,304` 条记录**（`36,958,435` 字节）的现代白话中文派生译注层。该层基于 **`3,334` 个去重单字词根**（西语 `2,463` + 拉丁 `934`）、`150` 条多词短语（共 `3,484` 策展词条）、`19` 个马尼拉闽南借词，以及 `128` 条西语与 `38` 条拉丁缩写规则，逐字节保留 `raw_western` 原墨迹，并附透明**四级 `gloss_confidence` 标尺**：`hanzi_anchored`（`16,919` 条，原书自带汉字锚定）、`lexicon_exact`（`2,738` 条，词库精确匹配）、`token_gloss`（`21,515` 条，长句展开逐词白话释读）与 `structural`（`11,132` 条，页码/卷次/纯注音结构标注，严禁臆译）。全层达 **`100.0%`** 白话导读覆盖与 **`78.72%`** 语义/汉字锚定覆盖，0 视觉 Token 可一键重算。

### 5.2 八大规范结构栏目分类法（268 个原始标签零漏映射）

面对 18 部跨体裁典籍产生的 **`268` 个异构原始 `section_type`/`layout_mode` 标签**（`231` 个产记录 + `37` 个零记录非正文标签），项目在不改底本前提下经 `docs/qa_cross_audit/section_type_taxonomy.json`（`0` 未映射）将其确定性归一为八大规范栏目：`BODY_LEXICON`（`35` 标签 / `2,380` 页 / `52,347` 条，`49.03%`）、`BODY_DOCTRINE_PROSE`（`46` / `1,467` / `18,859`，`17.67%`）、`BODY_GRAMMAR`（`42` / `276` / `11,820`，`11.07%`）、`INDEX_APPENDIX`（`18` / `83` / `9,490`，`8.89%`）、`FRONT_MATTER`（`34` / `284` / `6,526`，`6.11%`）、`BODY_LITERARY_BILINGUAL`（`14` / `392` / `5,718`，`5.36%`）、`BODY_COMMERCIAL_FOLKLIFE`（`12` / `99` / `1,778`，`1.67%`）与 `BLANK_COVER_NONTEXT`（`67` / `710` / `218`，`0.20%`）。该分类法直接为计量研究充当噪音防火墙（如 `AUDIT_04` 据此跳过 `663` 页非正文页，净化 `2,915` 有效页、`275,572` 净汉字统计）。

### 5.3 零外部 CDN 本地离线研究工作台

Wave 13 交付了纯 Python 标准库驱动的零依赖离线研究工作台（`corpus_workbench_server.py` `81,921` B + 单页前端 `workbench_ui/index.html` `67,377` B）：（1）仅绑回环 `127.0.0.1`，运行时 SQLite 缓存落盘于 `tempfile.gettempdir()`，仓库内零 `.db`/`.sqlite3`；（2）前端 `index.html` 含 `0` 条外部 `http://`/`https://` CDN 依赖，可断网全功能运行；（3）三向检索内置 `910` 组/`1,943` 字繁简异体折叠与 NFD 变音符折叠，并排展示**原封存墨迹**、**Wave 8 覆层**与**白话派生译注**，支持 DHS 声调徽章与一键 Chicago/BibTeX 引文；（4）本地高清原图路由 `/api/tile` 设来源白名单与 `is_relative_to` 路径穿越拦截（非法请求返 `400` JSON，无本地图包返 `404` JSON），并集成 `339` 项覆层浏览器与纯内联 SVG 200 年音韵/句法看板，`tests/test_corpus_workbench.py` **`10/10 PASS`**。

### 5.4 国际标准数据打包与可引用归档（CLDF 1.2 + TEI P5 XML + CFF/Zenodo）

确定性导出器 `literature/tools/export_cldf_tei.py` 完成了三大国际开放科学标准的无损对接：
- **CLDF 1.2 Wordlist / Frictionless CSVW（`exports/cldf/`）**：含 `cldf-metadata.json`（3 表契约）、`languages.csv`（`6` 个带 Glottocode 与 ISO 639-3 变体：`nan-x-zhangzhou-17c` `23,556`、`nan-x-manila-16c` `4,509`、`cmn-x-guanhua-17c` `39,270`、`nan-x-zhangzhou-1838` `2,716`、`spa-x-17c` `18,086`、`lat-x-18c` `2,271`）、`parameters.csv`（`33,378` 概念）、`forms.csv`（**`90,408` 历史词形**，严格分离 `Form` 原墨与 `Overlay_Form`/`Verdict_Status`）及 `sources.bib`（`18` 部原始典籍著录）。
- **TEI P5 XML（`exports/tei/`）**：共 **`19` 份标准 XML**（`corpus_teiHeader.xml` + `18` 份嵌入 `<msDesc>`、`<pb ed="pdf" facs="pXXXX"/>` 与 SHA-256 锚点的分书文档，合计 `11,893,635` B，`≤15 MB` 预算），以标准校勘装置 `<app type="wave8-overlay"><lem resp="#wave8-qa">...</lem><rdg type="diplomatic">...</rdg></app>` 永久并置底本与精修覆层。
- **引用与归档契约**：根目录配置 `CITATION.cff`（CFF 1.2.0）与 `.zenodo.json`，声明 L12 版权排他边界并双向关联 `minnan-spanish-corpus` 与理论仓 `minnan-historiography-book`。

| 开放科学交付层 | 仓库路径 | 核心量化规模与标准规格 | 非破坏性与可复现契约 |
| --- | --- | --- | --- |
| **三向检索引擎与总清单** | `literature/tools/corpus_search.py`<br>`corpus_index/corpus_manifest.json` | `18` 书、`5,691` 页、`106,756` 记录、`339` 覆层（`342` 挂载记录）；`910` 组/`1,943` 繁简异体字折叠 | 只读动态挂载 Overlay；`test_corpus_search.py` 全绿；支持 XLSX/BibTeX/Chicago 导出 |
| **白话中文派生译注层** | `derived_layers/spanish_latin_zh_glosses/` | `12` 册西/拉文献 **`52,304`** 条（`36,958,435` B）；`100%` 导读、`78.72%` 语义覆盖；`3,334` 词根 + `150` 短语 | `raw_western` 逐字节原封不动；四级置信标尺；0 视觉 Token 一键重算 |
| **八大规范结构栏目** | `docs/qa_cross_audit/SECTION_TYPE_TAXONOMY.md` | 全部 **`268`** 原始标签（`0` 未映射）→ `8` 规范栏目（覆盖 `5,691` 页、`106,756` 记录） | 原始 `raw_section_type` 原样保留；支撑计量研究剔除非正文页 |
| **零 CDN 离线研究工作台** | `literature/tools/corpus_workbench_server.py`<br>`literature/tools/workbench_ui/index.html` | 纯 Python 标准库、`7` 条本地 HTTP API、内联 SVG 看板、本地高清原图查看器 | 仅绑 `127.0.0.1`、0 仓内 `.db`、0 外部 CDN、`10/10` HTTP 单测 PASS |
| **CLDF 1.2 语言学包** | `exports/cldf/` | **`90,408`** 词形、`33,378` 概念、`6` 历史语种（含 Glottocode/ISO 639-3）、`18` BibTeX 源 | `Form` 原墨迹与 `Overlay_Form` 物理分离；Frictionless CSVW 合规 |
| **TEI P5 XML 文献包** | `exports/tei/` | **`19`** 份有效 XML（总计 `11,893,635` B，`≤15 MB`），含 `<app type="wave8-overlay">` | `<rdg type="diplomatic">` 与 `<lem resp="#wave8-qa">` 共存溯源 |
| **学术对勘、审计与专题库** | `docs/comparative_editions/`<br>`docs/empirical_audits/`<br>`docs/thematic_databases/` | `3` 部对勘版、`4` 项计量审计（`923/923` 引文实证）、`4` 大专题库（`DB_01` `17,896` 词头、`DB_02` `290` 簇/`6,009` 见、`DB_03` `3,436` 对照字、`DB_04` `2,051` 社会史条目） | 全部 `0` 视觉 Token 派生；经 `QA_W11`/`QA_W12` 独立 5 门禁终审清零漂移 |
| **引用与归档契约** | `CITATION.cff` / `.zenodo.json` | CFF 1.2.0 + Zenodo 开放科学归档元数据，双向关联工程仓与理论仓 | 显式声明公有领域古籍与受限影印件 L12 版权切割 |

*表 6：开放科学可复现性与大众可读性技术栈总览（所有路径与数值均核验自磁盘现行交付物）。*

---

## 6. 对计算史学的启示：对接 `minnan-historiography-paradigm` 理论范式

### 6.1 从“语料工程”走向“计算生成式文史”五环范式

本仓库的姊妹理论项目《一种闽南文史的未来》（`minnan-historiography-book` / `minnan-historiography-paradigm`）指出：**语料整理与校字只是研究基础而非终点；把古籍交给 AI 转写并辅以校对，并不自动构成历史研究。** 工程化的使命在于将史料收敛、分析步骤与可证伪论证组织为可积累、可复查、可修订的协同过程。本工程实践恰好与“计算生成式文史”五环范式高度同构：

1. **材料收敛**：以 18 书逐文件 SHA-256 封存、ÖNB 21 页 SIFT+DP 对勘、八大规范栏目及 `VERIFIED_VARIANT`/`VERIFIED_ILLEGIBLE` 登记，构建范围明确、绝不将冲突证据压扁为单一答案的工作底盘。
2. **问题约束与验收标准**：严格区分外交忠实、音韵拟音与历史论证三类口径——门禁 `PASS` 只证结构与字节守恒（L14、L22），派生层须附置信分级与 `[ref-only]` 边界。
3. **现象识别与假说生成**：Wave 7 雷达与 Wave 11–12 跨书直算发挥计算机大规模发现异常之长（如首次统计实证 1620 年 `02_UB_Ms1027` 阴去字连读前位改标降斜 `＼` 高达 `83.27%` vs 句末本调位 `47.50%`，$\chi^2=39.90, p=2.68\times10^{-10}$），同时严禁凭统计相似妄断因果。
4. **比较分析与解释检验**：三部对勘版（`COMP_01`–`03`）、跨 8 书历时词典（`DB_01`，`17,896` 词头）与官话×闽南语平行库（`DB_03`，`3,436` 字），使龙彼得、韩可龙、吴洁、洪惟仁、连金发等经典假说接受全库定量检验并保留微例外。
5. **人类判断与可复用交付**：三层分权将学术主权（ADJ 终裁、版本替换、开卷批准、门禁修订）归还人类研究者，并以覆层、离线工作台、白话译注与 CLDF/TEI 交付完整可复查证据链。

### 6.2 可跨学科迁移的四条公理与诚实边界

面向更广泛的多语种古籍、方志与近代档案工程，本文凝练四条公理：（1）**短命无状态化公理**——以 0-token 预筛 + `≤25` 页短命微批 + 用完即杀 + 禁二次裂变取代长上下文对话；（2）**语料互证质量放大公理**——以零视觉跨本/跨体裁互证将高清预算精准投射至最高回报靶点（纠偏 `46.6%` 并保护 `37.2%` 真实异体与 `16.2%` 物理不可辨）；（3）**底本不可变覆层公理**——在存储与 CLDF/TEI 导出全链路解耦外交封存与持续精修；（4）**叙事防漂移三权分立公理**——分权独立底库计算、报告撰写与发布前 JSON↔MD 交叉断言门禁（本库拦截清零 `51` 处漂移）。

同时须依 `docs/SCOPE_AND_LIMITS.md` 明示三项诚实局限：（1）工程门禁与盲抽 `QA_PASS` 不等于全库逐字人工终校完成，底库仍存在 `0–2%`（HAB 最高 `0–5%`）分片抽样残差区间，长尾细节有待学界依托覆层持续增补；（2）确定性白话译注（语义覆盖 `78.72%`）仅作导读辅助，同族多代理在罕见草书错行（如 `p0265` 教训）上仍具共性盲区，重大史学定论必回归合法持有的高清原图终裁；（3）预筛对比度阈值、木刻列数雷达与 17 世纪正字法净化器迁往新语料前，必须先跑 `≤5` 单元“试点门”（硬刹车 #11）重校参数。

### 6.3 面向 `minnan-historiography-paradigm` 的 RSI 范式同步摘要块

> **RSI 同步元数据（可直接摘录同步至理论仓《一种闽南文史的未来》方法论章节）**
> - **实证单元编号**：`RSI-20261224-01`（配额熔断改造）+ `RSI-20261226-01`（短命多轨 Mega-Swarm、六环交叉审计与 Wave 8A+8B 覆层）+ Wave 11–13（发布前防漂移 QA 与开放科学标准栈）
> - **核心突破公式**：`0-Token 预筛分片（≤25p, 省 ~60% 视觉开销） + 短命多轨蜂群（~4,047p / ~3.5h, 盲抽差异 0–2%） + 0-Token 六环互证 & SIFT+DP 对齐 + 339 项非破坏性高清 Overlay（12/12 + 12/12 盲审一致, 原稿 0 改动） + 独立 JSON↔MD 防漂移终闸（拦截 51 处漂移归零） + CLDF 1.2 / TEI P5 / 零 CDN 离线工作台`
> - **可带走资产**：`p2_page_prescreen.py`、`corpus_search.py`、`wave8_overlay_patches.jsonl` 覆层协议、`section_type_taxonomy.json`、`build_derived_glosses.py`、`export_cldf_tei.py`、`corpus_workbench_server.py` 及人守门 RSI 十二条硬刹车清单。
> - **适用边界声明**：本范式解决了“大规模多语种史料如何低成本、可溯源、可验证地转化为开放科学研究基础设施”的问题；历史问题的提出、反例的权衡与最终史学裁决，仍永远归属于人类研究者。

---

## 参考文献与原始馆藏来源（Verified Reference List）

### 一、已核实学术文献

1. **van der Loon, Piet.** 1966. "The Manila Incunabula and Early Hokkien Studies, Part 1." *Asia Major* (New Series), Vol. 12, Part 1, pp. 1–43.
2. **van der Loon, Piet.** 1967. "The Manila Incunabula and Early Hokkien Studies, Part 2." *Asia Major* (New Series), Vol. 13, Parts 1–2, pp. 95–186.
3. **Klöter, Henning.** 2011. *The Language of the Sangleys: A Chinese Vernacular in Missionary Sources of the Seventeenth Century* (Sinica Leidensia 98). Leiden: Brill. ISBN 978-90-04-18493-0.
4. **周振鹤**（编）. 2018. 《中欧语言接触的先声：闽南语与卡斯蒂里亚语初接触》. 上海：复旦大学出版社. ISBN 978-7-309-13164-2.
5. **李毓中**（主编）. 2018–2025. 《閩南—西班牙歷史文獻叢刊》（叢刊一至七：《漳州話語法》《西班牙—華語辭典》《奧古斯特公爵圖書館菲律賓唐人手稿》《明心寶鑑》《無極天主正教真傳實錄》《新刊格物窮理便覽》《華語—西班牙語辭典》《漳州話詞彙與語法》《新刊僚氏正教便覽》《生理人語法》）. 新竹：国立清华大学出版社（套书及各册 ISBN 9789866116742、9789866116896、9789866116971、9789866116964、9786269632565、9786269632558、9786269724956、9786269853168、9786269256426）.
6. **Lien, Chinfa（連金發）.** 2023. "In Search for the Dialectal Variants of Hokkien Based on the Early Bilingual Hokkien-Spanish Dictionary." In Barbara Meisterernst (ed.), *When the West meets the East: Early Western Accounts of the Languages of the Sinosphere and their Impact on the History of Chinese Linguistics*, pp. 15–35. Wiesbaden: Harrassowitz. ISBN 9783447120654.
7. **高田時雄.** 2009. 〈SANGLEY 語研究的一種資料──彼得・齊瑞諾的『漢西辭典』〉. 载陈益源主编《2009閩南文化國際學術研討會論文集》, 663–671 页. 台南/金门：国立成功大学中国文学系、金门县文化局.
8. **劉莉美（Liu, Li-mei）.** 2005. 〈當西方遇見東方——從《明心寶鑑》兩本西班牙黃金時期譯本看宗教理解下的偏見與對話〉. 《中外文學》, 第 33 卷第 10 期（总第 394 期）, 121–131 页.
9. **劉莉美（Liu, Li-mei）.** 2020. 〈馬尼拉閩南語文獻《西班牙—華語辭典》與西班牙傳教士高母羨〉. 《漢學研究》, 第 38 卷第 2 期（总第 101 期）, 215–236 页.
10. **José, Regalado Trota.** 2022. "Baybay, baybayin, Binondo, and the Parian: Documents on the Evolution of the Mestizo Sangley." *Philippiniana Sacra*, Vol. 57, No. 172, pp. 91–134.
11. **吴洁.** 2021. 《四百年前的漳州方言文献〈西班牙-华语辞典〉音系研究》. 博士学位论文（音系实证参证来源）.

### 二、原始馆藏典籍来源（18 部封存底本，1592–1838）

1. *Dictionario Hispánico Sinicum*（《西班牙—华语辞典》，c. 1626–1642），Archivo de la Universidad de Santo Tomás (AUST), Manila.
2. *Arte de la Lengua Chio Chiu*（《漳州话语法》，c. 1620），Universitat de Barcelona, `UB Ms. 1027`.
3. 《菲律宾唐人手稿》第 1–14 册（c. 1600–1620s），Herzog August Bibliothek Wolfenbüttel, `HAB 91.2 Extrav 01–14`.
4. Juan Cobo, O.P. 译，《明心宝鉴》（*Beng Sim Po Cam / Espejo rico del claro corazón*，c. 1592），Biblioteca Nacional de España, `BNE MSS/6040`.
5. Juan Cobo, O.P.，《无极天主正教真传实录》（1593），Biblioteca Nacional de España, `BNE R/33396`.
6. 《华语—西班牙语辞典》（*Dictionarium Sino-Hispanicum*，1604）罗马本与巴黎平行本：Biblioteca Angelica, `Ms. Fondo Antico 60`；Bibliothèque nationale de France, `BnF Chinois 9276`.
7. Domingo de Nieva, O.P.，《新刊僚氏正教便览》（1606），Österreichische Nationalbibliothek, `ÖNB Sin 282-A`（`131DA152` 主底本及 `10353A27` 对照扫描本）.
8. Tomás Mayor, O.P.，《新刊格物穷理便览》（*Símbolo de la fe*，1607），Österreichische Nationalbibliothek, `ÖNB 101F7281`.
9. 马尼拉圣托马斯大学档案馆残卷三宗：`AUST Tomo 211`（c. 1716–1720 教理问答与语法残页）、`AUST Tomo 214 Bis`（西—闽词表）、`AUST Tomo 216`（闽—西词表）.
10. Francisco Díaz, O.P.，*Vocabulario de letra China*（1643）双抄本：Leiden University Library, `Acad. 229`；Staatsbibliothek zu Berlin, `SBB PPN3358707539`.
11. Francisco Varo, O.P.，*Arte de la lengua Mandarina*（1703，广州刻本）.
12. Theophilus Siegfried Bayer，*Museum Sinicum*, Vols. 1–2（1730，圣彼得堡铅印本）.
13. Samuel Dyer，*A Vocabulary of the Hok-këèn Dialect as Spoken in the County of Tsheang-tshew* & *Treatise on Tones*（1838，马六甲英华书院）.

### 三、工程实证档案与技术标准规范

1. **Liu, Weibin.** 2026. *minnan-spanish-corpus: Early Minnan-Spanish, Guanhua Mandarin, and Neo-Latin Historical Bilingual Corpus (1592–1838)*（v1.0.0，工程仓库 `https://github.com/laubeing-droid/minnan-spanish-corpus`，附 `CITATION.cff` [CFF 1.2.0] 与 `.zenodo.json`）.
2. **Liu, Weibin.** *minnan-historiography-book: Methodology and Computational Historiography Companion*（理论姊妹仓库 `https://github.com/laubeing-droid/minnan-historiography-book`）.
3. 本仓库核心工程与审计记录：`docs/METHODOLOGY.md`、`docs/LESSONS.md`、`docs/SCOPE_AND_LIMITS.md`、`docs/SIGNIFICANCE.md`、`docs/MASTER_EXECUTION_PLAN_20261222.md`、`docs/rsi_records/RSI-20261224-01_swarm_quota_control_upgrade.md`、`docs/rsi_records/RSI-20261226-01_MEGA_SWARM_AND_CROSS_AUDIT.md`、`docs/DELIVERABLES_MASTER_CATALOG_20261226.md`、`docs/qa_cross_audit/WAVE8_REFINEMENT_REPORT.md`、`docs/qa_cross_audit/ONB_21PAGE_DIFF_LOCATOR.md`、`docs/qa_cross_audit/SECTION_TYPE_TAXONOMY.md`、`derived_layers/spanish_latin_zh_glosses/GLOSS_LAYER_MANIFEST.json`、`exports/cldf/README.md`、`exports/tei/README.md` 与 `literature/tools/workbench_ui/README.md`.
4. 开放科学数据交换标准：Cross-Linguistic Data Formats (CLDF 1.2 Wordlist / Frictionless CSVW)；Text Encoding Initiative Guidelines (TEI P5 XML, `http://www.tei-c.org/ns/1.0`)；Citation File Format (CFF 1.2.0).
