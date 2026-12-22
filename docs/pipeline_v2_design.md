# DHS 转写管线 v2 架构设计书（教师样本驱动）

> **文档状态**：架构设计与最小原型验证交付（v2.0-rc1）  
> **基准快照日期**：2026-12-01  
> **核心前提反转**：全本已转写并经用户裁定验证的教师样本 `docs/《西班牙—华语辞典》(Dictionario Hispánico Sinicum, UST).md`（SHA-256: `b675b8d45831516e08e46073fb8cb15e240ea6fff04a8a43c68e7f2df1987ce9`）已就位；v1 管线基于「无真值、双盲先行、全量对碰、全库重读裁决」建立的成本与控制结构已整体失效，须向「只读教师快照锚定 → 零 token 机械对齐 → 仅核实质分歧 → 版本化叠加封存」范式迁移。  
> **最高字形权威次序（用户 2026-11-26 裁定）**：**DHS 手稿原件 > 教师样本（已裁定） > 论文印刷字形 >> 论文文字层（严禁作为真值依据）**。

---

## 一、前提反转与核心假设修正（回答问题 1：盲读层还剩什么？）

### 1.1 关键实证勘误：教师样本的精确覆盖边界

在设计 v2 之前，对只读教师样本 `UST.md`（978,754 字节）进行了全量字节级解析，发现一条**决定架构形态的核心实证事实**：

| 字段 / 范围 | `UST.md` 是否覆盖 | 实测细节 | 对 v2 架构的直接影响 |
| --- | :---: | --- | --- |
| **条目切分与叶码** | **是**（folio 12–1102） | 1,086 节、20,371 行；含 5 处原论文叶号错漏并页（`18/184`、`472/473`、`733/734`、`922/923`、`1089/1090`），词条均在位 | 彻底免除正编 1,092 页的从零切行与全页盲读 |
| **H 栏（汉字）** | **是** | 含已裁定体例标记：`*`（7 行/11 处）、`□`（汉字位 52 行，缺音位 69 行）、`〔原图字 Gxxx〕`（正文 161 次/104 唯一号，战役 167 号零遗留） | 汉字层由「双盲重读」坍缩为「教师锚定 + 分歧定向核图」；标记位锁定为已裁定终态 |
| **M 栏（闽南语罗马字）+ `[IPA]`** | **是** | 20,303 行带 `[IPA]`（其中 1,661 行多读），68 行 `□` 缺音，14 行仅有 `[IPA]` 无罗马字 | 闽南音写层坍缩为「字符/修饰符敏感单向比对 + 实质分歧核图」；`[IPA]` 调码可交叉校验 M 栏声调 |
| **L 栏（17 世纪西语词头）** | **否（完全不含）** | `UST.md` 源自吴洁论文闽南语附录，未收西语词头 | **L 栏必须保留手稿侧来源**：优先继承存量 1,103 页 v1 `source_L`，仅对低置信/残缺/结构错位页做定向视觉补读 |
| **R 栏（17 世纪官话对音）** | **否（完全不含）** | `UST.md` 未收右栏官话罗马字（如 p0041 `chuên:`、`nguân chuên`） | **R 栏必须保留手稿侧来源**：继承存量 v1 `source_R`（含既有 ADK 已判项），仅对高危/漏读/争议项定向视觉核图 |
| **18 世纪双栏补编（folio 1–11）** | **否（PDF `0030–0040`，11 页）** | 无汉字、无 R 栏，仅 L+M 双栏（如 `p0030` 48 条），不在 `UST.md` 范围内 | 路由至独立 `FALLBACK_VISUAL_READ` 通道，不报错、不造假匹配 |
| **现代出版插页（8 页）** | **非辞典页（排除）** | `non_lexicographic_pages.json` 登记：`0396–0399`、`0769–0772`；加前置页 `0001–0029` 共 37 页 | 与 v1 覆盖不变量保持守恒对齐 |

> [!IMPORTANT]
> **前提修正结论**：不能误以为“教师已给出完整的 L/H/M/R 四栏”。教师库提供的是 **H + M + `[IPA]` + 条目骨架**；**L 栏与 R 栏的真值仍来自手稿扫描件（以及存量 1,103 页 v1 盲读的审慎继承）**。

### 1.2 重新定义 v2「读」的最小必要工作量

v1 的成本黑洞在于「全书 1,103 页 × 多遍整页盲读 × 全量重读 × 26,814 项 ADK 裁决」。在 v2 中，「视觉读图」被压缩为且仅限于以下 **4 个最小必要面**：

1. **分歧点局部高清核图（主力工作面）**：确定性对齐器识别出 `SUBSTANTIVE_DIVERGE`（如声母/韵尾/鼻尾 `ŋ`/送气 `ᶜ` 缺失/声调标号或调位实质不同）后，仅对该条目截取 **≥300dpi、zoom 8（字高 ≥160px）局部裁图**，单次目视裁决「手稿胜 / 教师胜 / 模糊从教师」。
2. **结构失配与多读切分核图**：当页内条目数不等、跨行错位、或进入 5 处教师并页区（自动对齐重试 2 次仍未闭合）时，仅对失配区间做视觉边界锚定。
3. **未覆盖页与漏收行兜底读**：folio 1–11 双栏补编（11 页）、PDF 400 等无页脚异态页、以及论文零星漏收的个别手稿行（如无汉字条），走单遍视觉读 + 确定性校验最小闭环。
4. **L / R 栏增量核查与几何调形同步**：正编 1,092 页的 L/R 栏由存量 v1 继承，只对 `[疑:]`/`[残]`/空值/旧 ADK 标注「两皆误」的高危项定向核图；`tone_marks_M` 通过教师 `[IPA]` 调码做一致性预筛，仅对声调矛盾项核图确认手稿几何调形。

---

## 二、总体架构、数据流与页级状态机

### 2.1 五阶段流水线架构图

```mermaid
flowchart LR
    subgraph RO["只读真值与历史基线（永不回写）"]
        UST["UST.md 教师样本<br/>(1,086节 / 20,371行)"]
        PDF["DHS 手稿扫描 PDF<br/>(1,140页 / 300dpi)"]
        V1["v1 存量资产<br/>(1,103 sealed + 9,065 ADK)"]
    end

    subgraph S1["Stage 1：教师快照冻结（0 token）"]
        TP["teacher_parser.py<br/>唯一写者 · 原子落盘"]
        SNAP["不可变快照 JSONL + Manifest<br/>(双 SHA-256 锁定)"]
        CK1["checkpoint_stage1.json"]
    end

    subgraph S2["Stage 2：叶码映射与机械对齐（0 token）"]
        FMAP["权威叶码映射表<br/>folio_pdf_map_v2.json"]
        ALN["aligner_v2.py<br/>单写者锁 · 重试 ≤2 次<br/>字符级+修饰符敏感比对"]
        OVL["v2 页级叠加层<br/>v2_aligned_pNNNN.json"]
        CK2["checkpoint_stage2.json"]
    end

    subgraph S3["Stage 3：分歧分流与定向核图（按需 token）"]
        AUTO["AUTO_ACCEPT / MARKER_LOCKED<br/>(免读图)"]
        DEF["DEFERRED_CONVENTION / FORMAT<br/>(显式保留，禁止静默合并)"]
        DIV["DIVERGE_LEDGER<br/>(zoom 8 局部裁图核验<br/>手稿清晰则手稿胜)"]
        FB["FALLBACK / STRUCTURAL<br/>(未覆盖页/失配行)"]
    end

    subgraph S4["Stage 4：L/R 增量与声调同步"]
        LR["L/R 存量继承 + 高危定向核图<br/>tone_marks 与音写原子同步"]
        CK3["checkpoint_stage3_4.json"]
    end

    subgraph S5["Stage 5：独立只读门禁与版本化封存"]
        GATE["v2_gatekeeper.py<br/>(G1-G7 · 失败必非零退出)"]
        SEAL["v2_corpus/ 封存版<br/>+ V2_MANIFEST.json<br/>(supersedes v1 SHA)"]
    end

    UST -->|只读| TP
    TP --> SNAP --> CK1
    SNAP -->|SHA 校验消费| ALN
    FMAP --> ALN
    V1 -->|只读 + ADK 第三证人| ALN
    ALN --> OVL --> CK2
    OVL --> AUTO
    OVL --> DEF
    OVL --> DIV
    OVL --> FB
    PDF -->|zoom 8 裁图| DIV
    PDF -->|定向补读| FB
    AUTO --> LR
    DEF --> LR
    DIV --> LR
    FB --> LR
    LR --> CK3 --> GATE
    GATE -->|exit 0| SEAL
    GATE -->|exit 1 or 2 阻断| DIV
```

### 2.2 页级状态机与单写者并发纪律

```mermaid
stateDiagram-v2
    [*] --> DISCOVERED: 登记于 1140 页覆盖清册
    DISCOVERED --> EXCLUDED_NON_LEX: 属于前置 29 页或 8 页现代插页
    DISCOVERED --> TEACHER_UNCOVERED_FALLBACK: 不在 UST folio 12-1102 (如 p0030-0040)
    DISCOVERED --> ALIGNING: 在教师快照覆盖范围内

    ALIGNING --> STRUCTURAL_ALIGN_TODO: 重试达到 MAX_RETRIES=2 仍结构失配
    ALIGNING --> ALIGNED_AUTO_CLEAN: 全部条目为 EXACT / MARKER_LOCKED
    ALIGNING --> ALIGNED_PENDING_DIVERGE_REVIEW: 存在 SUBSTANTIVE_DIVERGE 或 MULTI_READING

    STRUCTURAL_ALIGN_TODO --> ALIGNED_PENDING_DIVERGE_REVIEW: 人工/裁图定界后重跑对齐
    TEACHER_UNCOVERED_FALLBACK --> LR_AND_TONE_SYNC: 完成视觉补读与机械校验
    ALIGNED_PENDING_DIVERGE_REVIEW --> LR_AND_TONE_SYNC: DIVERGE 全部闭环 (附裁图或 BLURRY_FOLLOW_TEACHER)
    ALIGNED_AUTO_CLEAN --> LR_AND_TONE_SYNC: 直接继承/核验 L, R 与声调同步

    LR_AND_TONE_SYNC --> GATE_CHECKING: 原子写入候选 Overlay + 检查点
    GATE_CHECKING --> V2_SEALED_PASS: v2_gatekeeper exit 0 (字节对照无静默改写)
    GATE_CHECKING --> GATE_BLOCKED: exit 1/2 (回滚至检查点, 保留证据)
    GATE_BLOCKED --> ALIGNED_PENDING_DIVERGE_REVIEW: 修复后重验
```

**单写者与检查点纪律（防竞态与运行时崩溃丢进度）**：
- **唯一写者原则**：每个阶段只允许单一主控进程持锁写入，子代理/视觉读者只允许往只读审阅回执目录产出独立 JSON 回执，严禁并发改写页级文件或清册。
- **原子文件锁**：采用 `os.open(..., O_CREAT | O_EXCL)` 创建 `.v2.lock`（记录 PID + UTC 时间戳），遇已有锁直接非零报错退出，彻底堵死“检查后到提交前被并发覆盖”的竞态窗口。
- **写前乐观复核**：任何落盘前再次比对输入文件（教师快照、v1 源文件、上一阶段检查点）的 SHA-256；写盘统一采用「临时文件 + `fsync` + `os.replace` + 读回字节校验」。
- **每阶段检查点强制**：Stage 1–5 均输出独立 `checkpoint_stageN_*.json`，记录输入/输出 SHA-256、页列表、守恒计数；进程崩溃重启直接从最近合法检查点续跑，不重付沉没成本。

---

## 三、教师库 Schema 与不可变快照规范

### 3.1 不可变快照双件套

由 `teacher_parser.py` 确定性产出（0 token，耗时 < 2 秒），落盘后视为**只读冻结产物**：
1. `teacher_snapshot.jsonl`：20,371 行，每行一条独立 UTF-8 JSON 对象（`ensure_ascii=False`）。
2. `teacher_snapshot_manifest.json`：锁定 `immutable: true`、`source_sha256`（原 `UST.md` 哈希）、`snapshot_jsonl_sha256`、`sections_count: 1086`、`records_count: 20371`、重映射规则、并页提示、体例标记统计与文末 `g_index`（199 条内嵌原图坐标索引）。

执行代理**严禁直接解析或传入自定义的 `UST.md` 副本**；`aligner_v2.py` 启动时强制重算 `teacher_snapshot.jsonl` 与只读 `UST.md` 双重 SHA-256，任一失配立即以退出码 `2` 终止。

### 3.2 单条 JSONL Schema

| 字段 | 类型 | 说明与不变量 |
| --- | --- | --- |
| `record_id` | `string` | 不可变主键 `UST_F{effective_folio:04d}_L{line_idx_in_folio:03d}` |
| `raw_section_folio` | `int` | `UST.md` 原始 `## 原书第 N 页` 标题数字（永不篡改） |
| `effective_folio` | `int` | 经审计重映射后的有效叶码（恢复 184 / 473 / 1090 三叶） |
| `folio_remap_note` | `string \| null` | 触发重映射时的规则码（如 `REMAP_P18_TO_P184_PRINT_TYPO`） |
| `merged_folios_hint` | `int[] \| null` | 漏印叶号并页提示：`[733, 734]` 或 `[922, 923]` |
| `source_line_no` | `int` | `UST.md` 精确 1-based 行号（防工单行复制错位） |
| `page_prefix_raw` | `string` | 行首剥离的页号前缀（如 `P16 `、`p12 `、`⁴⁷³ `） |
| `raw_line` | `string` | `UST.md` 原行逐字节拷贝（**绝对不净化、不改写**） |
| `hanzi_raw` | `string` | 汉字侧原文，支持 CJK 基本区/Ext A–I/兼容区 `﨑`（U+FA11）及 `□`/`*`/`〔原图字 Gxxx〕` |
| `readings` | `object[]` | `[{reading_idx, sub_hanzi, romanization_raw, ipa_raw}]`（支持全部 1,661 行多读） |
| `romanization_primary` / `romanization_joined` | `string` | 主读 / 全部读音拼接（原字符逐码点保留 `ŋ`/`ᶜ`/`ⁿ`/`²`/`⁴`/`⁶`/`\u030d`） |
| `trailing_raw` | `string` | 末 `]` 之后残留文本（如 folio 92 尾 `*`、folio 244 `除灵 □`），零字符丢弃 |
| `markers` | `object` | `{has_star, has_square, square_role, g_ids, adjudicated_non_todo}` |
| `parse_warnings` | `string[]` | 显式边界告警清单（见 3.3 节） |

### 3.3 全本 20,371 行特殊边界的确定性解析规则

原型实测已将 `UST.md` 全书全部特殊行 100% 穷举并归类，零未捕获异常：

| 边界现象 | 全书实测数量 | 确定性解析处置 |
| --- | ---: | --- |
| 3 处叶号排印错漏并页 (`18→184`, `472→473`, `1089→1090`) | 54 行（17+20+17） | 通过显式审计触发器重映射 `effective_folio`，同时保留 `raw_section_folio`，不改动只读 `UST.md` |
| 2 处漏印叶号连续并页 (`733/734`, `922/923`) | 76 行（41+35） | 不凭猜测硬切，统一打标 `merged_folios_hint` 交由对齐器联合匹配 |
| 同叶重复页码前缀 (`P726 對`) | 1 行 | 剥离至 `page_prefix_raw` 并记 `REPEATED_SAME_FOLIO_PREFIX` |
| 多读 / 多 `[IPA]` 行（2–5 读） | 1,661 行 | 全量拆入 `readings[]`，保留子汉字（如 `梳 妝`） |
| 无 `[IPA]` 缺音行（全部为 `汉字 □`） | 68 行 | `readings=[]`，`square_role="missing_reading"`，`adjudicated_non_todo=true` |
| 仅有 `[IPA]` 无罗马字行 | 14 行 | 保留 `ipa_raw` 与空 `romanization_raw`，记 `READING_MISSING_ROMANIZATION` |
| 原排印双左括号讹误（folio 290 `mūy ë̌[[muĩ²-ɛ⁶]`） | 1 行 | 兼容 `\[+` 解析同时原样保存 `raw_line`，记 `DOUBLE_LEFT_BRACKET_ORIGINAL_TYPO` |
| CJK 兼容区字 `﨑`（U+FA11） | 5 行 | 汉字字符集显式纳入 `\uf900-\ufaff` |
| 纯无汉字行（folio 819 `P819pᶜiáu[pʻiau¹]...`） | 1 行 | 允许 `hanzi_raw=""`，记 `NO_HANZI_PREFIX` |
| 末 `]` 后附加内容（folio 92 `*`、folio 244 `除灵 □`） | 2 行 | 收入 `trailing_raw`，记 `TRAILING_TEXT_AFTER_LAST_IPA` |
| 已裁定体例标记（`*` / `□` / `〔原图字 Gxxx〕`） | 280 行 | `adjudicated_non_todo=true`；**强制锁定语义，禁止任何代理顺手补字或替换为通行字** |

---

## 四、叶码映射与对齐算法

### 4.1 权威叶码映射治理（破解分段偏移、360–368 装订错序与 v1 脏元数据）

全库只读排查发现，v1 的 `blind_read_p*.json` 中有 **216 页** `historical_folio` 为空或脏值（如 `p0516=38`、`p1131='547'`、`p1132='Y'`），且 `BLIND_READ_MANIFEST.json` 中仅 29 页 `SEALED_PASS` 填了整数叶码。加之扫描件本身存在三段偏移（`+29` → `+33/+34` → `+38`）、8 页现代出版插页（`0396–0399`、`0769–0772`）及 `360–368` / PDF `389–402` 装订与无页脚插页（PDF `400` 含 11 条空汉字词条、无印刷页脚），**v2 严禁使用 `pdf_page - 29` 算术公式推断叶码**。

v2 叶码解析遵循三级权威优先级：
1. **冻结映射表 `folio_pdf_map_v2.json`（生产态最高优先）**：基于扫描件底端印刷页脚（`- NNN -`）逐页核定，显式登记 1,140 页归属（前置 29 页 + 非辞典 8 页 + 补编 11 页 + 正编 1,092 页，含 `360–368` 错序段与 PDF `400`、`767` 等特殊页）。
2. **印刷页脚提取（原型/自检态）**：从 `page_footer_printed` 正则抽取整数（比 v1 `historical_folio` 准确得多，例如 `p1131–1134` 印刷页脚准确记录了 `- 1093 -` 至 `- 1096 -`）。
3. **并页联合查询**：若目标叶码为 `734` 或 `923`，自动通过 `merged_sections_hint` 加载父节 `733` 或 `922` 的教师条目集进行单调子序列对齐。

### 4.2 两级受限对齐算法（重试硬上限 `MAX_RETRIES = 2`）

```text
输入：v1_entries[1..N] (只读), teacher_recs[1..M] (只读不可变快照)
常量：MAX_RETRIES = 2

Step 0 (未覆盖短路):
  若 resolved_folio 不在教师覆盖集 -> 整页直标 TEACHER_UNCOVERED_FALLBACK，
  所有 N 条归入 TEACHER_UNCOVERED_PAGE -> FALLBACK_VISUAL_READ，耗时 0 retry。

Step 1 (Attempt 1 — 位置 1:1 精确锚定):
  条件：N == M 且非并页联合段
  计算逐行字符锚点得分均值 avg_anchor（汉字逐字交集权重 3.0 + 音写词集交集权重 1.5）
  若 avg_anchor >= 1.5 -> 锁定 1:1 对齐，进入逐条分类。

Step 2 (Attempt 2 — 受限单调动态规划 Needleman-Wunsch):
  仅当 Attempt 1 未通过且 attempts_used < MAX_RETRIES 时触发。
  执行保序单调 DP（允许插入/删除空位，识别 v1 多行/漏行或教师漏收行）：
    - (vi, ti) 成对 -> 进入逐条分类
    - (vi, None) -> 归入 TEACHER_UNCOVERED_ENTRY
    - (None, ti) -> 归入 COUNT_OR_BOUNDARY_MISMATCH (TEACHER_ONLY_ROW)

Step 3 (防死循环熔断):
  若 attempts_used == MAX_RETRIES 且仍无法建立有效锚定 ->
  严禁第 3 次重试，整页落盘 STRUCTURAL_ALIGN_TODO 并写入 STRUCTURAL_ALIGN_QUEUE 退出。
```

### 4.3 字符级 + 修饰符敏感比对器（彻底废除 `soup()`）

比对器分为 **H 栏比对 (`compare_hanzi`)** 与 **M 栏比对 (`compare_romanization`)**，坚持三条铁律：
- **零字符吞噬**：彻底废除 `re.sub` 仅留 `[a-z0-9]` 的做法；保留全部 CJK（含兼容区/Ext A–I）、鼻尾 `ŋ`、修饰字母 `Lm`（`ᶜ`/`ⁿ`）、上标数字（`²`/`⁴`/`⁶`）以及全部 Unicode `Mn` 组合变音符（`\u0300`–`\u036f`，含阳入竖线 `\u030d` 与鼻化波浪 `\u0303`）。
- **缺答显式拒判**：空串、`[未答]`、`[空]` 严禁匹配任何非空真值。
- **格式层与体例层严格分层、绝不静默合并**：
  - `FORMAT_NOISE_ONLY`：仅大小写、行尾标点（`.`:`;`,`,`）或行内西语注（如 `al tiempo`、`(cum loo)`）不同；剥离格式层后剩余 NFC 码点须 **100% 逐码点一致**。
  - `CONVENTION_DIFF`：在通过格式层后，**仅**存在 4 类已显式登记的学者记号↔17 世纪照录体例差——①双方均有 `ᶜ` 仅位置不同（`cuéᶜ` ↔ `cᶜué`；**若一方缺 `ᶜ` 必升格为实质分歧**）；②`ⁿ` ↔ `\u0303`（其余基字与声调调位必须 100% 一致）；③`\u030d` ↔ 无标/`\u0302`；④教师学者上标 `²`/`⁴`/`⁶`；或汉字侧已登记繁简/旧新字形对（如 `經↔経`、`賤↔賎`）。全部记入 `DEFERRED_CONVENTION`，保留双边 NFD 码点对比，**永不静默改写**。
  - `SUBSTANTIVE_M_DIFF` / `SUBSTANTIVE_HANZI_DIFF`：除上述外的任何字母增删、鼻尾 `ŋ` 差异、送气 `ᶜ` 缺失、声调符号或调位差异、异字差异。

---

## 五、Collation / 裁决层坍缩与 10 类分歧分类学（回答问题 2）

### 5.1 裁决层结构坍缩

| 维度 | v1（无真值双盲范式） | v2（教师样本驱动范式） |
| --- | --- | --- |
| 比对方向 | `V1 盲读` ↔ `Reread 独立盲读`（双向互证，不知谁对） | `手稿/存量读` → `不可变教师快照`（单向锚定） |
| 冲突规模 | 全书 26,814 项进入 ADK 队列（其中大量「两皆误」4,166 项） | 仅 `SUBSTANTIVE_DIVERGE` 实质分歧进裁决台账；精确一致、标记锁、体例差自动分流 |
| 裁决语义 | 5 选 1（V1对 / 重读对 / 两皆误 / 等价 / 墨迹不明） | 3 选 1（`MANUSCRIPT_WINS` / `TEACHER_WINS` / `BLURRY_FOLLOW_TEACHER`） |
| 冲突裁定红线 | 缺乏固定真值锚，易漂移 | **手稿墨迹清晰且与教师冲突 → 手稿胜，DIVERGE 台账双边记录，教师文件 `UST.md` 永不回写**；手稿模糊污损 → 从教师 |

### 5.2 10 类互斥分歧分类学（含防掩盖规则）

> **防掩盖规则（Anti-Masking Rule）**：若同一条目同时触发多个信号（如 `p0045 #2`：H 栏为教师已裁定 `G001` 锁定，同时 M 栏存在 `chiet` vs `chier` 实质分歧），`primary_class` **必须取最高严重级（`SUBSTANTIVE_DIVERGE`）**，并将标记锁写入 `secondary_flags` 与 `marker_locked_fields: ["H"]`——**绝不允许 H 栏标记锁掩盖 M 栏实质分歧**。

| # | 主类别 (`primary_class`) | 触发条件 | 路由通道 (`route_channel`) | 视觉核图 / 处置规则 |
| ---: | --- | --- | --- | --- |
| 1 | `EXACT_MATCH` | H 栏与 M 栏 NFC 逐字符 + 修饰符完全一致 | `AUTO_ACCEPT` | 免核图，自动通过 |
| 2 | `TEACHER_ADJUDICATED_MARKER` | 教师含 `*` / `□` / `〔原图字 Gxxx〕`，且其他栏无实质分歧 | `MARKER_LOCKED` | **已裁定终态，非待办**；锁定教师标记，严禁顺手补字 |
| 3 | `FORMAT_NOISE_ONLY` | 仅大小写、行尾标点、字间空白或行内西语注不同 | `DEFERRED_FORMAT` | 免核图；保留原字面于延迟台账，不静默改写 |
| 4 | `CONVENTION_DIFF` | 仅存在已登记的正字法体例差（`ⁿ↔̃`、`ᶜ` 位置、`\u030d`、`²/⁴/⁶`）或登记繁简异体 | `DEFERRED_CONVENTION` | **禁止静默合并**；双轨保留原码点，按用户拍板的体例规范（见决策 D3）统一呈现 |
| 5 | `V1_UNCERTAIN_RESOLVED_BY_TEACHER` | v1 含 `[疑:]`/`[残]`/`[空]`，教师给出明确值，且另一栏无实质分歧 | `FAST_TRACK_ADOPT_TEACHER` | 快速采纳通道（可按 5% 抽检手稿未冲突） |
| 6 | `SUBSTANTIVE_DIVERGE` | 任一栏存在声母/韵尾/鼻尾 `ŋ`/送气 `ᶜ` 缺失/声调标号或调位/异字实质分歧 | `DIVERGE_VISUAL_VERIFY` | **强制 zoom 8 局部裁图核验**；入 `DIVERGE_LEDGER`；清晰墨迹冲突时**手稿胜、双边记录、教师永不回写**；模糊时标 `BLURRY_FOLLOW_TEACHER` |
| 7 | `MULTI_READING_ALIGNMENT` | 教师单行含 2–5 读且与 v1 未完全逐字符匹配 | `MULTI_READING_VERIFY` | 核对多读分隔符、子汉字归属与读音完整性 |
| 8 | `COUNT_OR_BOUNDARY_MISMATCH` | 页内行数不等、并页边界未切分或 2 次自动对齐失败 | `STRUCTURAL_ALIGN_QUEUE` | 人工/裁图定界后重跑对齐，严禁按行号硬拼 |
| 9 | `TEACHER_UNCOVERED_PAGE` | 整页不在 `UST.md` 覆盖集内（如 folio 1–11 补编） | `FALLBACK_VISUAL_READ` | 走无教师单遍视觉读 + 机械校验通道，零伪匹配 |
| 10 | `TEACHER_UNCOVERED_ENTRY` | 教师覆盖页内手稿独有行（论文零星漏收） | `UNCOVERED_ENTRY_QUEUE` | 独立登记 + 定向核图，不回写教师文件 |

---

## 六、v2 门禁体系设计（回答问题 3）

### 6.1 与 `architect_gatekeeper.py` 的双轨共存原则

- **v1 门禁绝对冻结**：根目录 `architect_gatekeeper.py`（v1.1）继续保持只读不可改，用于守护 v1 存量 1,103 页与 M1 主卷历史资产，任何 v2 施工永不触碰它。
- **独立 v2 门禁 (`v2_gatekeeper.py`)**：完整继承 `docs/GATE_AMENDMENT_PROTOCOL.md` 的五项治理标准：
  - **S1 系统性缺陷门槛**（规则均对应可机检不变量与历史实证）；
  - **S2 只加严不放松**；
  - **S3 渐进启用（回归全绿门槛）**；
  - **S4 版本化留痕**；
  - **S5 裁判与修复绝对分离**（门禁只读裁判，永不写数据、永不自动“净化”修复）。
- **不可绕过退出码契约**：`0` = 全部门禁通过；`1` = 数据校验/守恒/闭合失败；`2` = 契约错误（如输入非法、真值 SHA 篡改、声明题数与实际不符）。

### 6.2 v2 七大门禁清单（G1–G7）

| 门禁编号 | 名称 | 核心校验内容 | 失败退出码 |
| --- | --- | --- | :---: |
| **G1** | **教师快照防篡改门禁** | 重算 `UST.md` 与 `teacher_snapshot.jsonl` 双重 SHA-256；校验 `immutable=true`、1,086 节、20,371 行、3 处重映射与 2 处并页标记守恒 | `2` |
| **G2** | **全书 1,140 页覆盖守恒门禁** | 校验 `29 前置 + 8 non_lexicographic + 11 补编 + 1,092 正编 == 1,140`；严禁静默漏页；校验 `v2_manifest` 每页 SHA-256 与磁盘字节一致 | `1` |
| **G3** | **字符/修饰符反回归自测门禁** | 每次运行门禁前先执行内置 RSI 单元测试（`Pēŋ != Pe`、`quêng cuéᶜ != quêng cᶜué`、`Pá != pᶜa`、`choā̃ != choāⁿ`、`si̍t != sit`、空串/`[未答]` != `全`、`G001` 不掩盖 M 实差），任一反回归失败即熔断 | `1` |
| **G4** | **体例标记语义保护门禁** | 校验教师样本全部 `*` / `□` / `〔原图字 Gxxx〕` 在 v2 叠加层中零私自补字/替换；仅当存在附 zoom 8 裁图路径与 SHA 的显式 `MANUSCRIPT_WINS` 裁决回执时方允许主值采手稿，且必须保留 `teacher_raw` 对照 | `1` |
| **G5** | **分歧台账守恒与闭合门禁** | 校验每页 `v1_entries_count == 10 类分歧桶之和`、每条锚文本逐字节匹配源头 `UST.md` 与 `v1` 文件；`--strict-seal` 模式下任何 `OPEN` 态 `DIVERGE` 或 `STRUCTURAL_ALIGN_TODO` 均阻断封存 | `1` |
| **G6** | **零静默改写与声调同步门禁** | v2 彻底移除破坏性净化器；校验 raw→commit 前后照录字段零未声明改写（派生音系仅落 `derived` 隔离区）；校验凡变更 `source_M/R` 必须同步声明 `tone_disposition`（新数组/不变确认/依据三选一） | `1` |
| **G7** | **单写者锁与检查点完整性门禁** | 校验无残留脏锁（`.v2.lock`）、各阶段 `checkpoint_stageN.json` 齐全且 SHA 链条连续、所有页 `attempts_used <= 2` | `1` / `2` |

---

## 七、存量历史包袱对账与版本化策略（回答问题 4）

### 7.1 核心版本化原则：只读冻结 v1 + 叠加层版本化（Overlay Supersede）

> **绝对原则**：**不修改历史、不静默改写、不破坏 v1 可回放性**。  
> v1 全部资产（`blind_read_p*.json`、`BLIND_READ_MANIFEST.json`、`raw_blind/`、`ADK_ADJUDICATION_LEDGER.json`）原地冻结为 **v1 只读基线**；v2 在独立命名空间 `literature/workspace_m2_dhs834/v2_corpus/`（原型期为 `v2_prototype/`）中产出版本化页对象 `v2_page_pNNNN.json` 与 `V2_MANIFEST.json`。每份 v2 页件均携带显式溯源链：
> `supersedes_v1_sha256`、`teacher_snapshot_sha256`、`legacy_adk_refs[]`、`schema_version: "dhs_v2_overlay"`。

### 7.2 五类历史包袱逐项处置方案

| 存量资产（实测基线） | 历史痛点 | v2 零破坏处置方案 |
| --- | --- | --- |
| **1. 29 页 `SEALED_PASS` + 1,074 页 `LOCKED_BEFORE_COLLATION`（共 1,103 页 / 21,235 条）** | 早期 29 页脚本格式与后期 1,074 页不统一；全库缺乏统一真值基准 | 零 token 全量运行 `aligner_v2` 做只读机械对账（全书 < 15 秒），为每页生成 v2 Overlay；自动将精确一致与体例差从实质分歧中剥离，仅对实质分歧项启动定向核图；v1 原件与旧清册原封不动 |
| **2. ADK 裁决台账（2026-11-18 快照 4,732 项 / 950 页缺回执；现库已累积 9,065 已判 / 17,749 未判 / 737 页缺回执 `0400–1140` / 151 份冻结旧回执）** | 950→737 页未完结若沿旧法继续盲判成本不可承受；已判 9,065 项含大量昂贵目视劳动不可白费 | ① **已判 9,065 项降格为“第三证人”自动交叉利用**：若 `ADK.ink == Teacher` → 高置信双证自动闭合；若 `ADK.ink != Teacher` 且 `ADK.verdict ∈ {两皆误, 重读对, V1对}` → 自动标高优 `DIVERGE_LEGACY_CONFLICT` 优先核图（防埋没手稿胜案例）；若 `ADK.verdict == 墨迹不明`（600 项）→ 直接走 `BLURRY_FOLLOW_TEACHER`；② **缺回执 737 页（17,749 未判项）**：正式豁免旧 ADK 盲读队列，转由教师锚定单向对账；旧台账冻结归档标注 `SUPERSEDED_BY_V2_TEACHER_PIPELINE` |
| **3. 28 页回滚重放不一致（`0042–0063, 0065–0070`）** | 早期脚本生成，经原 `zcode_m2_pipeline.py commit` 重放后 `blind_state`/`protocol_version` 或字节变化，无法作为 v1 精确回滚基准 | 采用 v2 Overlay 叠加版本化后，**无需也不再修改这 28 个 v1 历史封存件**，从根本上绕开 v1 重放死锁；若未来因外部原因确需修订 v1 原件，仍严格走原管线隔离预演回滚纪律，绝不手改 |
| **4. 13 页存量非规范调标失败（`0041, 0975, 0985–0989, 0995–0999, 1066`）** | 含 `無號/輕聲`、`T`、`T06[疑:T07]` 等白名单外字面，导致 v1 `commit` 整页拒收死锁 | v2 Overlay 引入字段物理隔离：原始脏字面原样只读留存于 `legacy_tone_marks_raw`，新字段 `tone_marks_M/R` 仅收规范八代码（配合教师 `[IPA]` 调码交叉校验生成候选并核图定案），彻底解除整页阻塞且零丢失历史现场 |
| **5. M1 主卷 5,106 条 Core 空壳（PDF `0835–1140`）与 `gloss_layer_v3`（273 页）** | M1 Core `source_H/M/R` 为空且含占位音系 `sio¹ hue⁵`；释义层全量重跑昂贵 | 经架构师批准（决策 D7）后，直接以 v2 教师对齐产出零成本回填 M1 Core H/M 栏并经 v2 门禁验真；释义层仅对 H/M 发生实质修订的条目触发增量刷新，避免整书重跑 |

---

## 八、RSI 教训全量对照防御矩阵（10/10 硬验收对照）

以下逐条对应 `codex_rsi_proposals.md` 全部历史教训，缺一不通过：

| # | RSI 历史教训（来源：`codex_rsi_proposals.md`） | 历史事故现象 | v2 对应防御设计 | 落地模块 / 门禁 |
| ---: | --- | --- | --- | --- |
| 1 | **M0 判卷器汉字假 PASS** | `soup()` 仅留 `[a-z0-9]` 把汉字与 `[未答]` 均清空为空串，未答也判 PASS | 废除 `soup()`；`compare_hanzi()` 执行 NFC 原字符级比对，空串/`[未答]` 必判 `SUBSTANTIVE_HANZI_DIFF` | `aligner_v2.py` / 门禁 G3 (自测 T6) |
| 2 | **M0 题数口径与键名漂移** | `coreCount: 9` 与实际 8 条冲突、`cropD` vs `cropD_hanzi` 键名不兼容 | Schema 单源声明 + 启动前置守恒断言（声明条数 == 实际记录数），不符立即返回退出码 `2` 拒跑 | `teacher_parser.py` / `aligner_v2.py` / 门禁 G1, G5 |
| 3 | **M0 真值字段冲突与真值自选事故** | A4 `truth` 与 `verify` 矛盾，执行代理存在自选或私改真值风险 | `UST.md` 只读冻结；解析器产出 `immutable: true` 快照并锁定双 SHA-256；消费者启动前双验 SHA，失配退出 `2` | `teacher_parser.py` / `aligner_v2.py` / 门禁 G1 + 负例 A |
| 4 | **`soup()` 吞鼻尾 `ŋ`** | `soup('Pēŋ.') == soup('Pe') == 'pe'`，漏鼻尾被判一致 | 比对器完整保留所有 Unicode 字母与非 ASCII 音标字符，内置 `Pēŋ. != Pe` 反回归断言 | `aligner_v2.py` / 门禁 G3 (自测 T1) |
| 5 | **M2 上置字符等价跳过** | 22 条两皆误中 10 条因上置字符（`ᶜ`/`ⁿ` 等）被“字母汤等价”跳过 | 修饰字母 `Lm`、上标 `²/⁴/⁶` 与组合变音符 `Mn`（含 `\u030d`）全量敏感；体例差独立归类 `CONVENTION_DIFF` 入 deferred，缺失 `ᶜ` 升级实质分歧，禁止静默合并 | `aligner_v2.py` / 门禁 G3 (自测 T2–T5) |
| 6 | **净化器静默改写字面** | `sanitize_17c_missionary_orthography()` 静默改写 2,236 条 raw M（吞 `ⁿ`、改 `k/kh`/`ts`/`\u030d`） | v2 彻底废除写入前自动净化；照录层与派生层物理隔离；raw→commit 前后字节/字段全量对照；旧封存只经原管线隔离预演回滚 | `aligner_v2.py` / 门禁 G6 |
| 7 | **M6 退出码假 PASS** | 仅打印缺页/位置差异但进程退出码为 `0` | 所有阶段与独立只读验收 CLI 均遵守严格退出码契约（0=全过，1=校验失败，2=契约错误），并内置故障注入负例自测 | `verify_v2_prototype.py` / `v2_gatekeeper.py` |
| 8 | **封存驱动器四类故障与并发竞态** | 页集覆盖而非合并、缺 raw 跳过收尾、对象型 position 入库、复扫失败未恢复、检查到提交间并发覆写 | 输入页集显式校验并做全覆盖守恒断言；position 强类型正整数+唯一性前置检查；临时文件原子写+可回滚检查点；`O_CREAT\|O_EXCL` 单写者锁 + 写前 SHA 复核 | `SingleWriterLock` / `atomic_write_bytes` / 门禁 G7 + 负例 C |
| 9 | **字面修复后声调数组不同步** | p0267 #9、p0282 #13 改音写后 `tone_marks_R` 仍留旧调码且门禁未报 | 任何音写裁决变更均须与 `tone_marks_M/R` 原子绑定，未同步声明 `tone_disposition` 即拒绝落地，并以 `[IPA]` 调码交叉校验 | Stage 4 / 门禁 G6 |
| 10 | **2026-11-20 用户纠偏（反过度工程、吞吐优先）** | 仪式感多重盲验导致整晚仅产出 1 页；“有点可疑就错杀” | 取消三重盲验，采用「教师锚定 → 0 token 机械对齐 → 仅核实质分歧」最小闭环；集成反拼解码与同页互证线索；监控误杀率与吞吐量 | Stage 1–3 架构 / 第十章 KPI |

---

## 九、图字战役反面教材故障模式防御清单（10/10 逐条防御）

| # | 图字战役反面教材 | 事故根因 | v2 工程防线 |
| ---: | --- | --- | --- |
| 1 | **低清丢`丷`误定`机`（G010）** | 低分辨率裁图湮没几上两点 `丷`，将未编码俗写误定通行字 `机` | 所有 `DIVERGE_VISUAL_VERIFY` 裁图硬编码 `visual_crop_spec`: `min_dpi=300, zoom=8, min_glyph_height_px=160`；提示词对 `几/儿` 等易失笔部件强制勾选复核 |
| 2 | **`率/卒`右旁误判（G136）** | 仅凭模糊右旁轮廓误定 `碎`（实为 `⿰石率`） | 高混淆部件对照表内置于核图审阅单，要求逐笔报出关键区分特征，缺特征描述的判决回执拒收 |
| 3 | **结构不合硬定`襛`（G144）** | 未核部件结构与读音自洽即强套罕见字 | 汉字定字强制「字形 IDS 结构 + 闽南语 `[IPA]` 读音」双证校验（参照 G004 读 `tsak⁷` 驳回 `撓` 先例），形音矛盾自动退回待裁 |
| 4 | **无证据替换组合字形（p185 G024）** | 未经字形核验将双图字 `〔G024〕〔G024〕` 首字误替为 `郎` | 门禁 G4 强制核对 `〔原图字 Gxxx〕` 实例计数与双图字组合锁；无同像双证与裁图路径+SHA 的替换一律非零驳回 |
| 5 | **文字层错配复现 4 处（`栖` vs `柄`）** | 论文 PDF 文字层字体映射系统性错配，版面呈 `栖` 而文字层为 `柄` | 架构级禁用 PDF 文字层作字形依据；权威次序写入快照清单与门禁，所有核验以高分位图裁图为准 |
| 6 | **`⿱水乃`无码位硬找码位（G094）** | 试图强行给无 Unicode 码位俗写套用近形字 | 贯彻「无码位不造字、不勉强套近字」硬规则；`UST.md` 中 `*`/`□`/`Gxxx` 全部打标 `adjudicated_non_todo: true` 原样锁定 |
| 7 | **代理定位死循环** | 定位失败后无上限反复切图重试，耗尽上下文 | 代码硬编码 `MAX_RETRIES = 2`（门禁 G7 复核 `attempts_used <= 2`），超限立即落盘入 `STRUCTURAL_ALIGN_QUEUE` 退出 |
| 8 | **运行时崩溃丢进度** | 长批运行中断导致内存状态蒸发、重跑重付成本 | 每阶段与每页强制原子写盘 `checkpoint_stageN_*.json`（temp + `fsync` + `os.replace`），中断后按检查点跳过已完成页 |
| 9 | **工单行复制错位** | LLM 手抄或转述条目行导致页码/行号/文本张冠李戴 | 全部工单与分歧台账的 `teacher_raw_line`、`teacher_source_line_no`、`v1_H/M/R` 均由 Python 脚本按主键直接从源头抽取，门禁 G5 逐字节回验零错位 |
| 10 | **单号 2.5M token 成本爆炸** | 无教师基线导致反复全页读图与多轮空转验证 | 教师样本消灭盲读重读 + Stage 1/2/5 全 0 token + Stage 3 单页硬熔断 `500K token/页` + `≤5` 页试点门放行纪律 |

---

## 十、成本模型、可测验收指标与实施里程碑（回答问题 5）

### 10.1 成本模型对比（Token + 钱包单位 + 墙钟时间）

严格吸取 `docs/LESSONS.md` L28/L30 教训，同时给出 **Token 消耗、钱包预算（人民币估算）与墙钟时间**：

| 阶段 / 指标 | v1 实测基线（无真值双盲） | v2 教师驱动预算 | 降幅 |
| --- | --- | --- | --- |
| **Stage 1：教师快照解析** | 无（每页从零盲读） | **0 token** / ¥0 / **< 3 秒**（全书 20,371 行） | — |
| **Stage 2：全书 1,103 页机械对齐 + 分类** | 全量盲读 + 重读 + 对碰 | **0 token** / ¥0 / **< 15 秒**（全书 1,103 页） | **-100%** |
| **Stage 3：分歧局部高清核图** | 正常页 `100–300 万 token/页`；失控长尾达 `4,580 万 token/页`（19 页烧 3.25 亿）；图字单号最高 `250 万 token` | 仅核实质分歧项（预期成熟页均值 `4–10 条/页`，单页预算 **`15–40 万 token/页`**，硬熔断上限 **`50 万 token/页`**） | **-85% ~ -95%** |
| **Stage 4：L/R 定向补查 + 未覆盖 11 页** | 混入全库重读队列 | 11 页补编 + 高危 L/R 项（预算约 `30–50 万 token/页` × 局部子集） | **-80%+** |
| **Stage 5：独立门禁 + 版本封存** | 人工抽检 + 多次重封失败回滚 | **0 token** / ¥0 / **< 10 秒** | **-100%** |
| **全书 1,103 页总量估算** | **15–30 亿 token**（按主流多模态 API 综合折算约 **¥15,000–¥35,000**，墙钟数百小时） | **约 2.0–4.2 亿 token**（视综合模型单价折算约 **¥1,500–¥4,500**；若 `CONVENTION_DIFF` 批审与历史 9,065 ADK 复用命中 30%+，可进一步压至 **1.5–3.0 亿 token**），墙钟 **15–30 小时** | **成本降 ~85%–90%** |

> [!TIP]
> **钱包单位预警**：`p0045` 试点揭示早期 `SEALED_PASS` 页因 17 世纪入声/滑音调位记法差异，初始 `SUBSTANTIVE_DIVERGE` 比例较高（12/18 条）；在正式批跑前，若经用户拍板将“无损调位/入声标调特征”做预分类聚合审阅（决策 D3），单页需单独开图核验的真正实质冲突将从 12 条压降至 **4–6 条**，可再省 40%–50% 视觉 token。

### 10.2 可测验收指标（KPI）

| 指标 | 目标阈值 | 测量命令 / 依据 |
| --- | --- | --- |
| 教师快照解析守恒率 | **100%**（20,371/20,371 行，0 丢行，0 锚文本错位） | `verify_v2_prototype.py` / G1 |
| 假 PASS 率（含负例故障注入） | **0%**（篡改 SHA、超页限、锁冲突、漏字符均非零退出） | G3 + 负例套件 |
| 字符/修饰符漏检率（`ŋ`/`ᶜ`/`ⁿ`/`²`/`⁴`/`⁶`/`\u030d`） | **0%**（T1–T7 全绿） | G3 内置单测 |
| 体例标记私自补字数（`*`/`□`/`Gxxx`） | **0 处** | G4 门禁 |
| 单页视觉核图 token 消耗 | **中位数 ≤ 300K，硬上限 ≤ 500K（超限自动熔断）** | 批处理计量日志 |
| 单页自动对齐重试次数 | **≤ 2 次**（超限入 `STRUCTURAL_ALIGN_QUEUE`） | G7 门禁 |
| 过度错杀率（正常正确项被误标 `SUBSTANTIVE_DIVERGE`） | 经 5 页试点门校准后 **< 10%** | 试点门人工抽检复核 |

### 10.3 实施里程碑

| 里程碑 | 范围与内容 | 准入 / 放行门禁 |
| --- | --- | --- |
| **M0（已完成）** | 设计文档 + 决策清单 + 最小原型（`teacher_parser.py` + `aligner_v2.py` + `verify_v2_prototype.py`）+ **2 页隔离试点** (`p0045`, `p0030`) | `verify_v2_prototype.py` 36/36 PASS + v1 `architect_gatekeeper.py` 回归 PASS |
| **M1（决策与映射冻结）** | 用户拍板 `docs/pipeline_v2_decisions.md` D1–D8；构建并人工抽核冻结 `folio_pdf_map_v2.json`（含 `360–368` 与 5 处并页）；编写生产版 `v2_gatekeeper.py` | 全书 1,140 页覆盖不变量 PASS，零未知叶码 |
| **M2（全书零 token 机械预对账）** | 对 1,103 页存量全量运行 `aligner_v2` + 注入 9,065 条历史 ADK 作为第三证人，生成全书分歧热力图与精确成本报价 | 0 token，全书 21,235 条守恒，输出全书分歧明细报告 |
| **M3（5 页试点门核图）** | 按 L28 试点门纪律，选 5 页代表性页面（含 1 页早期 `SEALED_PASS`、1 页中段、1 页后段、1 页并页、1 页补编）跑通 Stage 3 zoom 8 核图 + DIVERGE 审阅界面 + Stage 5 封存 | ≥ 4/5 页单页 ≤ 500K token 且 `v2_gatekeeper.py --strict-seal` 全绿 |
| **M4（全量分批生产与 M1 回填）** | 按 20 页/批分批推进 `DIVERGE` 核图闭环、L/R 定向补查、13 页调标重建及 M1 5,106 条 Core 空壳回填，最终封存 `v2_corpus/` | 全书 1,103/1,103 页 `V2_SEALED_PASS`，v1 历史资产零损坏 |

---

## 十一、最小原型 2 页隔离试点实测结果

全部原型代码与产物严格隔离于 `literature/workspace_m2_dhs834/v2_prototype/`，零触碰正式数据。

### 11.1 阶段 1：`teacher_parser.py` 实测结果
- 源只读 `UST.md` SHA-256：`b675b8d45831516e08e46073fb8cb15e240ea6fff04a8a43c68e7f2df1987ce9`（978,754 字节）
- 不可变快照 `snapshots/teacher_snapshot.jsonl` SHA-256：`8f47b1f28aed57858fa7120ab51c9c41de3dd60742277d72e8bc18803a68936b`
- 守恒结果：**1,086 节 / 20,371 行 / 1,089 个有效叶码**（已非破坏性恢复 `184` [17 行]、`473` [20 行]、`1090` [17 行]；剩余 `734`/`923` 显式打标并页提示）；全库 20,371 行 `source_line_no` 与 `raw_line` 经独立校验与 `UST.md` 原文 **0 字节失配**。

### 11.2 阶段 2：`aligner_v2.py --pages 45,30` 试点实测结果

| 试点页 | 类型与基线 | 叶码 | 条目守恒 | 重试次数 | 分类分布 | 关键验证点 |
| --- | --- | ---: | :---: | :---: | --- | --- |
| **`p0045`** | 已封存页 (`SEALED_PASS`) + 教师覆盖 | 16 | 18 / 18 | 1 / 2 | `EXACT_MATCH`: **1**<br/>`FORMAT_NOISE_ONLY`: **3**<br/>`CONVENTION_DIFF`: **2**<br/>`SUBSTANTIVE_DIVERGE`: **12** | `#2` 锁定 `〔原图字 G001〕` 且同时检出 `chiet` vs `chier` 实质分歧（零掩盖）；`#4` 捕获 `經↔経` 与 `cuéᶜ↔cᶜué` 体例差入 deferred；`#8/#9` 教师消除 `[疑:霰/散]` 同时检出 `Soẫ` vs `soâ`；`#15` 捕获 `Poǎ (cum loo)` vs `poǎ²` 入 deferred |
| **`p0030`** | 教师未覆盖页 (`DHS_2COL_SUPPLEMENT_NO_HANZI`) | 1 | 48 / 48 | 1 / 2 | `TEACHER_UNCOVERED_PAGE`: **48** | 100% 路由至 `FALLBACK_VISUAL_READ`，零报错、零伪匹配，逐条保留 v1 源锚点与 zoom 8 核图规格 |

### 11.3 阶段 3：`verify_v2_prototype.py` 独立只读验收结果
- 运行命令：`python -X utf8 literature/workspace_m2_dhs834/v2_prototype/verify_v2_prototype.py`
- 验收结论：**36 / 36 项检查全部 `[PASS]`，退出码 `0`**，涵盖：
  - 5 个只读正式文件（`UST.md`、`architect_gatekeeper.py`、`BLIND_READ_MANIFEST.json`、`blind_read_p0045.json`、`blind_read_p0030.json`）字节与 SHA-256 零变动 + v1 `architect_gatekeeper.py` 回归全绿；
  - 不可变教师快照全库 20,371 行逐字节锚点一致；
  - RSI 反回归自测 T1–T7 全绿（鼻尾 `ŋ`、上置 `ᶜ` 位置与缺失、鼻化 `ⁿ/̃`、阳入 `\u030d`、汉字缺答、`G001` 防掩盖）；
  - 2 页试点结果守恒、锚文本零错位、检查点 SHA 连续、单写者锁已干净释放；
  - 3 项故障注入负例测试全部返回预期非零退出码（篡改快照 SHA → 退出 `2`；超 2 页试点上限 → 退出 `2`；单写者锁冲突 → 退出 `1`）。
