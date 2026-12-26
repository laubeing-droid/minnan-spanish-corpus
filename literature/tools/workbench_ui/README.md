# 闽南历史文献全库本地离线研究工作台 (`workbench_ui/`)

100% 离线、零外部 CDN 依赖、纯 Python 标准库驱动的全库检索、高精校覆层审计、200 年历史音韵与句法可视化及本地高清原图浏览工作台（1592–1838）。

## 一键启动

在仓库根目录执行：

```bash
python literature/tools/corpus_workbench_server.py
```

启动后默认绑定到 `http://127.0.0.1:8765/` 并自动打开浏览器。

### 常用命令行参数

```bash
# 指定端口且不自动弹出浏览器
python literature/tools/corpus_workbench_server.py --port 8765 --no-browser

# 纯内存索引模式（不在系统临时目录落盘）
python literature/tools/corpus_workbench_server.py --in-memory --no-browser

# 开启逐请求日志
python literature/tools/corpus_workbench_server.py --verbose
```

## 核心功能模块

1. **三向检索工作台 (3-Way Search)**：支持汉字（内置繁简与古异体通检）、早期闽南语/官话罗马字（自动折叠变音符号与大小写）、西/拉/英原文及白话中文派生译注检索；并排展示**原始封存墨迹 (Raw Ink)**、**Wave 8 视觉精校覆层 (Overlay)** 与**白话派生译注**，支持 DHS 声调标号徽章、一键复制 Chicago / BibTeX 引文，以及点击弹出**可缩放拖拽的本地高清原图查看器**。
2. **339 项高精校覆层审计 (Overlay Explorer)**：按裁定类型（`CORRECTED` / `VERIFIED_VARIANT` / `VERIFIED_ILLEGIBLE`）、审计回路（`LOOP1`–`LOOP6`）与来源典籍筛选浏览全部 339 项 Wave 8A+8B 高清目验裁定。
3. **200 年音韵与句法可视化看板 (Cross-Book Phonology & Diachronic Charts)**：纯内联 SVG 交互式图表，直接读取 `AUDIT_03` 与 `AUDIT_04` 实证数据展示 1604–1838 浊塞音/鼻音声母比例、`-p/-t/-k/-h` 与 `-m/-n/-ng` 韵尾分布、`乞/共/阮/恁/伊` 句法频次及 18 书与 8 大规范栏目构成。
4. **全库 18 书与专题宝库导航 (18-Book & Thematic Hub)**：浏览全部 18 部封存典籍年代线、4 大实证研究审计（`AUDIT_01`–`04`）与 4 大专题数据库（`DB_01`–`04`）。

## REST API 路由

- `GET /` — 单页离线研究工作台 (`index.html`)
- `GET /api/overview` — 全库概览统计（18 书、5,691 页、106,756 记录、339 覆层、8 规范栏目、4 审计、4 专题库）
- `GET /api/books` — 18 部典籍完整目录与年代时间线
- `GET /api/search?q=...&mode=all|hanzi|rom|western&source=...&section=...&overlay_only=0|1&limit=50&offset=0` — 三向检索接口
- `GET /api/overlays?verdict=...&loop=...&source=...&q=...` — 339 项 Wave 8 覆层裁定浏览接口
- `GET /api/analytics` — 跨书音韵、句法、语料构成与专题库汇总数据
- `GET /api/tile?source=<source_id>&page=<int>` — 严格路径白名单校验的本地高清 PNG 切片流式接口（若本地无原图包则干净返回 404 JSON；任何路径穿越尝试均返回 400 JSON）

## 安全与 L12 合规声明

- **仅绑定本地回环地址**（`127.0.0.1` / `localhost` / `::1`），不对外暴露网络端口。
- **只读不改原件**：不修改任何封存 JSON/JSONL 原件；运行时 SQLite 索引缓存仅存放于系统临时目录 (`tempfile.gettempdir()`)，绝不在 Git 仓库内写入 `.db` / `.sqlite3` 文件。
- **零外部 CDN**：前端 HTML/CSS/SVG/JS 100% 自包含，断网环境下完整运行。
