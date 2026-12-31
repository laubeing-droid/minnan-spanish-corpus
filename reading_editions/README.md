# 19 部历史文献 · 人类直接阅读版总目（1592–1838）

本目录存放全库 **19 部封存历史典籍** 的**人类直接阅读版 Markdown（`.md`）**，按文献年代升序编号（`01`–`19`），可在 GitHub、VS Code 或 Obsidian 中直接点击通读。

- **典籍总数**：**19 部**（1592–1838 年，含 18 部核心/扩展全量书 + 第 19 部 1593 年 `B03`《基督教教义》）
- **物理页数**：**5,753 页** · **记录数**：**107,308 条** · **汉字字符**：**381,993 字**
- **精校与译注**：非破坏性内嵌 **Wave 8A+8B 精确记录绑定精校补丁标注**（314 处挂载，仅采纳 `EXACT_UNIQUE_BOUND`、拒绝 `AMBIGUOUS_UNBOUND`，完整保留原稿外交原墨；属 AI 视觉裁切复核、未经人类专家终审）及物理隔离机辅派生 `[词级提示·未审]` / `[候选译文·未审]`（零人工终审）；DHS 严格遵循 L12 版权合规（零 `UST.md` 泄露）
- **总文件体积**：**9.60 MB**（全部 UTF-8 无 BOM、LF-only）
- **一键重算**：`python -X utf8 literature/tools/build_reading_editions.py`
- **返回首页**：[`../README.md`](../README.md)

## 19 部典籍按年代一览表

| 序号 | 年代 | 人类直接阅读版（`.md`） | 原馆藏索书号 | 页数 | 记录数 | 汉字数 | 体积 | 原始封存 JSONL / JSON 底本 |
| :---: | :---: | --- | --- | ---: | ---: | ---: | ---: | --- |
| 01 | c. 1592 | [《明心宝鉴》汉西对译](01_1592_明心宝鉴_Mingxin_Baojian.md) | BNE Madrid MSS/6040 | 315 | 4,122 | 18,498 | 448 KB | `literature/workspace_p2_cobo_mingxin/diplomatic_17_BNE_MSS6040.jsonl` |
| 02 | 1593 | [《基督教教义》](02_1593_B03_基督教教义_Doctrina_Christiana.md) | BAV Riserva V.73 | 62 | 552 | 7,427 | 32 KB | `literature/workspace_ext_b03_doctrina1593/B03_Doctrina_1593_full.jsonl` |
| 03 | 1593 | [《无极天主正教真传实录》](03_1593_无极天主正教真传实录_Shilu.md) | BNE Madrid R/33396 | 164 | 1,748 | 26,598 | 110 KB | `literature/workspace_p2_cobo_shilu/diplomatic_18_BNE_R33396.jsonl` |
| 04 | 1604 | [《华语—西班牙语辞典》罗马本](04_1604_罗马安杰利卡辞典_Angelica_Ms60.md) | Biblioteca Angelica Ms. 60 | 169 | 1,077 | 1,922 | 106 KB | `literature/workspace_p2_angelica60/diplomatic_*.jsonl` |
| 05 | 1604 | [《华语—西班牙语辞典》巴黎平行本](05_1604_巴黎国家图书馆辞典_BnF_Chinois9276.md) | BnF Chinois 9276 | 178 | 1,039 | 0 | 91 KB | `literature/workspace_p2_bnf9276/diplomatic_*.jsonl` |
| 06 | 1606 | [《新刊僚氏正教便览》](06_1606_新刊僚氏正教便览_Bianlan.md) | ÖNB Sin 282-A (131DA152) | 559 | 5,201 | 70,316 | 278 KB | `literature/workspace_p2_onb_bianlan/diplomatic_21_ONB_Sin282A_131DA152.jsonl` |
| 07 | 1607 | [《新刊格物穷理便览》](07_1607_B02_新刊格物穷理便览_Gewu.md) | ÖNB 101.F.7281 | 677 | 6,273 | 121,129 | 471 KB | `literature/workspace_ext_b02_gewu/diplomatic_B02_ONB_101F7281_677p.jsonl` |
| 08 | c. 1620 | [《漳州话语法》（巴塞罗那本）](08_1620_巴塞罗那闽南语语法_UB_Ms1027.md) | UB CRAI Ms. 1027 | 122 | 1,370 | 6,550 | 185 KB | `literature/workspace_p2_ub1027/diplomatic_*.jsonl` |
| 09 | c. 1626–1642 | [《西班牙—华语辞典》](09_1626_西班牙华语辞典_DHS.md) | AUST Manila Libros Tomo 215 | 1,103 | 21,235 | 47,695 | 2.37 MB | `literature/workspace_m2_dhs834/blind_read_p*.json` |
| 10 | c. 1600–1620s | [《沃尔芬比特尔菲律宾唐人手稿》14 册](10_1600s_沃尔芬比特尔唐人手稿14册_HAB_14vols.md) | HAB Cod. Guelf. 91.2 Extrav. 01–14 | 461 | 4,885 | 54,270 | 283 KB | `literature/workspace_p2_hab/diplomatic_*.jsonl` |
| 11 | 1643 | [《迪亚斯官话辞典》（莱顿本）](11_1643_B09_迪亚斯官话辞典_莱顿本_Diaz_Leiden.md) | Leiden Univ. Acad. 229 | 251 | 14,582 | 14,620 | 1.54 MB | `literature/workspace_ext_b09_diaz_leiden/diplomatic_B09_Diaz_1643_Leiden_251p.jsonl` |
| 12 | 1643 | [《迪亚斯官话辞典》（柏林本）](12_1643_B09_迪亚斯官话辞典_柏林本_Diaz_SBB.md) | SBB Berlin Ms. Sin. 13 | 612 | 7,179 | 7,190 | 1.21 MB | `literature/workspace_ext_b09_diaz_sbb/diplomatic_B09_Diaz_1643_SBB_612p.jsonl` |
| 13 | 1703 | [《华语官话语法》（万济国）](13_1703_B10_万济国官话语法_Varo_1703.md) | Canton 1703 Woodblock Print | 147 | 7,110 | 159 | 550 KB | `literature/workspace_ext_b10_varo1703/diplomatic_B10_Varo_1703_147p.jsonl` |
| 14 | c. 1716–1720 | [《马尼拉闽南语语法与教理残本》](14_1716_马尼拉闽南语语法残本_AUST_Tomo211.md) | AUST Manila Folletos Tomo 211 | 10 | 555 | 364 | 58 KB | `literature/workspace_p2_aust211/diplomatic_*.jsonl` |
| 15 | 17–19c | [《厦门话西汉辞典样页》](15_1700s_B05_厦门话西汉辞典样页_AUST_Tomo214Bis.md) | AUST Manila Tomo 214 Bis | 10 | 476 | 0 | 44 KB | `literature/workspace_ext_b05_aust214bis/diplomatic_B05_AUST_Tomo214Bis_10p.jsonl` |
| 16 | 17–19c | [《西班牙—华语辞典样页》（AUST Libros Tomo 216，20页）](16_1700s_B06_闽粤汉西辞典样页_AUST_Tomo216.md) | AUST Manila Libros Tomo 216 | 20 | 2,006 | 0 | 114 KB | `literature/workspace_ext_b06_aust216/diplomatic_B06_AUST_Tomo216_20p.jsonl` |
| 17 | 1730 | [《中国博物志》卷一（拜尔）](17_1730_B08_拜尔中国博物志_卷一_Bayer_v1.md) | St. Petersburg 1730 Print, Vol. 1 | 402 | 11,729 | 1,546 | 929 KB | `literature/workspace_ext_b08_bayer1730/diplomatic_B08_Bayer_1730_v1_402p.jsonl` |
| 18 | 1730 | [《中国博物志》卷二（拜尔）](18_1730_B08_拜尔中国博物志_卷二_Bayer_v2.md) | St. Petersburg 1730 Print, Vol. 2 | 410 | 11,602 | 3,709 | 671 KB | `literature/workspace_ext_b08_bayer1730/diplomatic_B08_Bayer_1730_v2_410p.jsonl` |
| 19 | 1838 | [《漳州话词汇与声调论》（戴尔）](19_1838_B12_戴尔漳州话词汇_Dyer_1838.md) | Malacca 1838 Print | 81 | 4,567 | 0 | 218 KB | `literature/workspace_ext_b12_dyer1838/diplomatic_B12_Dyer_1838_81p.jsonl` |

## 阅读说明

1. **外交原墨零篡改**：所有正文、汉字、17 世纪西/拉/英罗马字音写均逐字提取自封存底本；任何高清视觉复核修正均以 `[精校补丁 W8-NNN: 新读法]` 附注于原墨之后。
2. **辞书表格化排版**：DHS（`09`）、罗马本/巴黎本（`04`/`05`）、迪亚斯官话辞典双本（`11`/`12`）、厦门话/AUST 216 西汉辞典样页（`15`/`16`）与戴尔漳州话词汇（`19`）均按页整理为 Markdown 表格，便于横向对照。
3. **木刻与语法书逐页顺读**：《明心宝鉴》（`01`）、1593《基督教教义》（`02`）、《无极天主正教真传实录》（`03`）、《正教便览》（`06`）、《格物穷理便览》（`07`）、巴塞罗那语法（`08`）、沃尔芬比特尔 14 册（`10`）、万济国官话语法（`13`）、马尼拉语法残本（`14`）与拜尔《中国博物志》两卷（`17`/`18`）按页/按卷逐行排布。
4. **机器检索与学术引用**：如需跨书模糊检索（繁简异体/台罗查古拼）或导出 Excel/BibTeX/Chicago 脚注，请使用 `literature/tools/corpus_search.py` 或本地离线工作台 `literature/tools/corpus_workbench_server.py`。
