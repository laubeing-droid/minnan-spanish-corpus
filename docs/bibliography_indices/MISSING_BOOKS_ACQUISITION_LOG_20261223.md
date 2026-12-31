# 同期遗漏典籍（Track B: B01–B13）合法开放获取与全量校验台账（2026-12-23）

- **执行日期**：`2026-12-23`
- **本地归档根路径**：`literature/original_sources/ext_missing_books/`（已由 `.gitignore:6` 严格屏蔽，绝不上远端）
- **上游依据**：`docs/bibliography_indices/PHASE0_VERSION_AND_MISSING_BOOKS_REPORT.md`（Track B）与 `docs/bibliography_indices/ARCHIVAL_OUTREACH_LOG_20261223.md`（6 封海外馆藏申请邮件）
- **红线与合规核验（全部 PASS）**：
  - **清代/民初闽方言韵书零触碰**：`清代民初閩方言韻書整理及研究叢書/` 未下载、未修改任何文件。
  - **现有核心资产零触碰**：现有 22 源原件 PDF、DHS 语料、`UST.md` 与 git 历史均未改动；未执行 `git commit` / `git push`。
  - **零反爬/零付费绕过**：全部采集仅通过公开文档化 IIIF API、METS/DMS 端点、Zenodo Open API、GAMS 公开页与 Archive.org 开放元数据完成；遇到人机验证或登录付费墙（如 `www.digitale-sammlungen.de` Anubis 网页、Gallica Cloudflare 网页、HathiTrust 403、Scribd）一律遵守红线立即跳过。
  - **临时原图清理**：所有 IIIF/DMS 临时散页 JPEG 在无损 PDF 装配并通过 `%PDF-` / `%%EOF` / PyMuPDF 页数与像素核验后已全部清除。

**总计入库并验讫**：**40 个本地文件**（含 **16 份完整校验 PDF**，共计 **2,154 页**；另含 **24 份数字版元数据/IIIF/METS/源码附件**），总占用 **1,489,376,646 字节（1420.38 MiB）**。

---

## 一、Track B 全量 13 项（B01–B13）获取状态总览

| 编号 | 级别 | 文献题名与年代 | 本轮获取状态 | 本地交付物 / 馆藏外联衔接 |
| :---: | :---: | --- | --- | --- |
| **B01** | P0 | BL `Add. MS 25317`（c.1617 *Bocabulario de la lengua sangleya* + 罗马字教理 + BL 本 *Arte*） | **已获取 EMHo 全部开放资产；全卷原稿待 BL 回执** | `B01_EMHo_BL_Add25317/`（GAMS `context:emho` HTML/RDF/TEI_SOURCE + fol.28r 样图 + 全部 7 份 Zenodo 开放研究 PDF + 8 份 Zenodo 元数据 JSON）；大英图书馆原卷已发外联邮件（Gmail ID `1a2a0e79eeb8296e`）。注：GAMS EMHo 辞典 TEI 全文属 2024–2027 在建项目，目前官网仅公开主页/介绍/出版物目录与 fol.28r 样图。 |
| **B02** | P0 | 1607 Tomás Mayor《新刊格物窮理便覽》（ÖNB `Alt Mag, B940762`） | **待 ÖNB 外联回执** | 暂无公开直链；已随源 21 `Sin. 282-A` 并案致函奥地利国图（Gmail ID `1a2a0ecaa7b969d4`）。 |
| **B03** | P0 | c.1593 汉文《基督教教義》（梵蒂冈孤本 `BAV Riserva.V.73`） | **待 BAV 外联回执** | DigiVatLib 实测未上线；已致函梵蒂冈宗座图书馆（Gmail ID `1a2a0ec640eb2c55`）。严禁与 B11 塔加洛语本混淆。 |
| **B04** | P0 | 18c 丛刊七完整本《生理人語法》（西班牙瓦雅德利 APAF 档案馆） | **待 APAF 外联回执** | 无公开电子版（2025-12 清大实体出版）；已致函瓦雅德利奥古斯丁学院档案馆（Gmail ID `1a2a0ec71cc0395f`）。 |
| **B05** | P1 | AUST `Libros Tomo 214 Bis`（厦门方言罗马字西汉辞典） | **已获取官方公开 10 样页；全本待 AUST 回执** | `B05_AUST_Tomo214Bis_open10p.pdf`（10p，全清 IIIF 无损合卷，2.14 MiB）；全本已致函马尼拉 AUST（Gmail ID `1a2a0ec7c67f1fe2`）。 |
| **B06** | P1 | AUST `Libros Tomo 216`（厦门/福州/文言汉西辞典） | **已获取官方公开 20 超高清样页；全本待 AUST 回执** | `B06_AUST_Tomo216_open20p.pdf`（20p，最高 `6144×4380` px 超高清 IIIF 无损合卷，32.66 MiB）；全本已致函马尼拉 AUST（Gmail ID `1a2a0ec7c67f1fe2`）。 |
| **B07** | P1 | 1719 Bayer 抄本（格拉斯哥大学 `MS Hunter 175 (T.8.7)`） | **待 Glasgow 外联回执** | 无公开扫描；已致函格拉斯哥大学特藏部（Gmail ID `1a2a0ec8bce4bbd5`）。 |
| **B08** | P1 | **Bayer 1730 *Museum Sinicum*（全 2 卷，卷一含漳州话语法）** | **已获取全 2 卷完整公版全文（100% 闭环）** | 经 BSB MDZ IIIF 获取全本：`B08_Bayer_1730_Museum_Sinicum_vol1.pdf`（`bsb10572599`, 402p, 149.17 MiB）+ `B08_Bayer_1730_Museum_Sinicum_vol2.pdf`（`bsb10572600`, 410p, 138.14 MiB）。 |
| **B09** | P2 | **Díaz c.1643 *Vocabulario de letra China*（官话/闽语接触参照）** | **已获取双馆完整手稿全本（100% 闭环）** | 同步取得两大存世善本全本：① 莱顿大学 `Acad. 229`（`B09_Diaz_1643_Vocabulario_Letra_China_Leiden_Acad229_251p.pdf`, 251p, `4599×3215` px, 411.03 MiB, `PDM 1.0`）；② 柏林国图 `Ms. sin. 13` / `PPN3358707539`（`B09_Diaz_1643_Vocabulario_Letra_China_SBB_PPN3358707539_612p.pdf`, 612p, `1200×1953` px, 111.38 MiB）。 |
| **B10** | P2 | **Varo 1703 *Arte de la lengua Mandarina*（广州刊官话语法参照）** | **已获取完整公版全文（100% 闭环）** | `B10_Varo_1703_Arte_de_la_lengua_Mandarina_BSB_bsb00074389_147p.pdf`（BSB MDZ `bsb00074389`, 147p, `3392×3866` px, 197.66 MiB）。 |
| **B11** | P2 | **1593 西—塔加洛语 *Doctrina Christiana*（非闽南语印刷史参照）** | **已获取完整公版扫描（明确标注非闽南语）** | `B11_NON_HOKKIEN_PRINTING_REF_1593_Doctrina_Tagala.pdf`（78p, 4.13 MiB）+ 原始 Archive.org `16119-h.zip`（2.78 MiB）。**严禁混入闽南语语料层**。 |
| **B12** | P2 | **Samuel Dyer 1838 *A Vocabulary of the Hok-këen Dialect (Tshëang-tshew)*** | **已获取完整公版超高清全本（重大新发现！）** | `B12_Dyer_1838_Vocabulary_Hok_keen_ToyoBunko_P_III_a_1263_81p.pdf`（日本东洋文庫 Morrison 藏书 `P-III-a-1263` IIIF v3 全彩 81 对开页，`6616×4680` px, 348.76 MiB）。 |
| **B13** | P2 | Elihu Doty 1853 *Anglo-Chinese Manual with Romanized Colloquial in the Amoy Dialect*（《翻譯英華廈腔語彙》） | **暂未找到合法开放全文扫描件** | 已实查 Archive.org、HathiTrust（403）、BSB MDZ、SBB、Gallica、东洋文庫 Morrison、日本国会图书馆 NDL OpenSearch（仅检得 CiNii/NDL 题录 `R100000136-I1971149384820362027`，无公开影像）、Wikimedia Commons（仅存扉页 `File:Doty frontispiece.png`）。Scribd 传阅件受登录/付费墙限制，依红线未碰触。注：开源词典站「韻彙 Unlui」（`unlui.enatsu.top`）以 `CC BY-NC-SA 4.0` 提供其电子化词条检索（非原书扫描影像）。 |

---

## 二、已验证 PDF 全量清单（16 / 16 全部 PASS，共 2,154 页）

全部 16 份 PDF 均经 Python `fitz`（PyMuPDF `1.27.2.3`）独立核验：`%PDF-` 文件头 = `True`、`%%EOF` 文件尾 = `True`、页数与来源清单 1:1 守恒、内嵌图像像素抽检无损坏、全量计算 64 位 SHA-256。

| 编号 | 本地相对路径 | 来源与授权 | 字节数 | 页数 | 抽样像素尺寸 (`fitz`) | 64 位 SHA-256 |
| :---: | --- | --- | ---: | ---: | --- | --- |
| `B05` | `literature/original_sources/ext_missing_books/B05_AUST_Tomo214Bis_open10p.pdf` | UST Digital Library IIIF (`arclibros/1117/manifest.json`), 开放样页（全本待外联） | `2,244,475` | `10` | `p1:1019x1454, p6:976x1393, p10:980x1451` | `845da5240e74944dfb15c438e94779fe3d8e4b90f2d19d2a64b45de4599876de` |
| `B06` | `literature/original_sources/ext_missing_books/B06_AUST_Tomo216_open20p.pdf` | UST Digital Library IIIF (`arclibros/2633/manifest.json`), 开放样页（全本待外联） | `34,246,660` | `20` | `p1:1017x720, p6:6144x4351, p11:6144x4351, p20:6144x4351` | `1a324fdf107913cbc25b99f3efb9ff0168b687702e705d1bd8ee621d6c84399d` |
| `B08-v1` | `literature/original_sources/ext_missing_books/B08_Bayer_1730_Museum_Sinicum_vol1.pdf` | BSB MDZ IIIF `bsb10572599`（Signatur `L.as. 406-1`, `NoC-NC 1.0`） | `156,421,195` | `402` | `p1:1375x2358, p6:1358x2334, p202:1302x2338, p402:1295x2331` | `9f72dc56a2f0b86ccff06d39eb7f3a1395cbe36b5cef2ebd8d14dd13850cb848` |
| `B08-v2` | `literature/original_sources/ext_missing_books/B08_Bayer_1730_Museum_Sinicum_vol2.pdf` | BSB MDZ IIIF `bsb10572600`（Signatur `L.as. 406-2`, `NoC-NC 1.0`） | `144,849,286` | `410` | `p1:1319x2336, p6:1305x2334, p206:1315x2330, p410:1227x2340` | `26be8f62d847542a78aabf3b59d41cd3b393019b02785cd20a370c2097b84df4` |
| `B09-Leiden` | `literature/original_sources/ext_missing_books/B09_Diaz_1643_Vocabulario_Letra_China_Leiden_Acad229_251p.pdf` | Leiden University Libraries IIIF v3 (`item:2552011` / `12506299940002711`, `PDM 1.0`) | `430,996,166` | `251` | `p1:2333x3183, p6:4515x3215, p126:4599x3214, p251:4593x3215` | `31cb675b24b1f47c4760b54b3def7c989c1f46816c4de798675e9eece014ea86` |
| `B09-SBB` | `literature/original_sources/ext_missing_books/B09_Diaz_1643_Vocabulario_Letra_China_SBB_PPN3358707539_612p.pdf` | SBB Digitalisierte Sammlungen `PPN3358707539`（官方 DMS 1200px 公开影像，公有领域） | `116,790,972` | `612` | `p1:1200x1953, p6:1200x1952, p307:1200x1952, p612:1200x1953` | `1b94ec011315c5b7ed1d5d22a88ec05690cea1a3008f3b7bbf3de504eadad5c5` |
| `B10` | `literature/original_sources/ext_missing_books/B10_Varo_1703_Arte_de_la_lengua_Mandarina_BSB_bsb00074389_147p.pdf` | BSB MDZ IIIF `bsb00074389`（公有领域高清扫描） | `207,266,271` | `147` | `p1:2836x4024, p6:2424x3848, p74:2412x3896, p147:2440x3868` | `299aa47699cc9cd73c97d83e43cd777c0942fc06e138b8c94f1e8f4c0922b6db` |
| `B11` | `literature/original_sources/ext_missing_books/B11_NON_HOKKIEN_PRINTING_REF_1593_Doctrina_Tagala.pdf` | Archive.org `doctrinachristia16119gut`（US LoC 公有领域木刻版，由 `16119-h.zip` 无损合卷） | `4,335,384` | `78` | `p1:453x401, p6:640x889, p40:640x889, p78:640x889` | `c46ab322fc9ecdff03663152e4301c5b5facd5ed919c8067f80a48e586985f33` |
| `B12` | `literature/original_sources/ext_missing_books/B12_Dyer_1838_Vocabulary_Hok_keen_ToyoBunko_P_III_a_1263_81p.pdf` | Toyo Bunko Morrison Collection IIIF v3 `P-III-a-1263`（东洋文庫公开全彩对开超高清扫描） | `365,696,350` | `81` | `p1:6616x4680, p6:6616x4680, p41:6616x4680, p81:6616x4680` | `f54e9a9067f00cd6f06271f0b9bef026cc2d430761591626688b55fd96cf496d` |
| `B01-Z2` | `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/B01_EMHo_Zenodo16023787_Presentation_DH2025_Scholger_et_al.pdf` | Zenodo `16023787`（CC BY 4.0） | `1,932,779` | `17` | `p1:1081x925, p6:2048x1861, p9:1081x925, p17:vec(720x405)` | `d6f1c199277b4e30fafc566311a3f0d0e066ba7db02f90621399eb1105ca969f` |
| `B01-Z3` | `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/B01_EMHo_Zenodo16023994_HTR_PosterDH2025.pdf` | Zenodo `16023994`（CC BY 4.0） | `3,871,484` | `1` | `p1:1536x623` | `4ff71aff8decf720d9864e9afa2eeaec3ed5f32bd4541ff55ea5909d81fe3495` |
| `B01-Z4` | `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/B01_EMHo_Zenodo17152918_TEI2025_Krakau.pdf` | Zenodo `17152918`（CC BY 4.0） | `2,787,414` | `25` | `p1:1081x925, p6:2048x1861, p13:1081x925, p25:1081x925` | `89d08dd1eef35769fee7717c0640fd29930af1742c8e2a3b01655552edc7aec0` |
| `B01-Z5` | `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/B01_EMHo_Zenodo21929936_Encoding_Tone_TEI2026.pdf` | Zenodo `21929936`（CC BY 4.0） | `3,889,532` | `34` | `p1:1081x925, p6:1081x925, p18:1081x925, p34:1081x925` | `28558e01adea24654c71fbd249b85d809dc200a88e38aaada847ca7506ec5dae` |
| `B01-Z6` | `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/B01_EMHo_Zenodo21930485_EACS2026_Digital_Edition.pdf` | Zenodo `21930485`（CC BY 4.0） | `2,659,959` | `22` | `p1:1081x925, p6:1081x925, p12:1081x925, p22:1081x925` | `828bea8c0b0a4fd7d235d21512aee22a84ff339cf30605919f36b0bc5af95b9f` |
| `B01-Z7` | `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/B01_EMHo_Zenodo22812027_DH2026_Daejeon.pdf` | Zenodo `22812027`（CC BY 4.0） | `3,481,293` | `29` | `p1:1081x925, p6:1081x925, p15:1081x925, p29:1081x925` | `585b462d376915869e0808039f7298884ef531769ef4a8cdb2ece64f2aee17c1` |
| `B01-Z1` | `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/B01_EMHo_Zenodo7096503_Bocabulario_TEI2022.pdf` | Zenodo `7096503`（CC BY 4.0） | `485,717` | `15` | `p1:1081x925, p6:1081x925, p8:1081x925, p15:1081x925` | `0f2978766f7559c1527e366be239a5b1f878cdfc94b75c9ed90b750a11aff33b` |

### 特殊页位与技术核查说明
- **B08 Bayer 1730 (`bsb10572599` / `bsb10572600`)**：上游 BSB MDZ IIIF 清单中，卷一 `canvas 397` 与卷二 `canvas 409` 为馆方原生 `1×1` px 占位 JPEG（各 `267 B`，合法 JPEG 魔数 `FF D8`）；本无损合卷脚本予以原样保留，确保与 BSB 清单 `402/402` 与 `410/410` 页码严格一一对应，其余全部 810 页均为 `~1300×2340` px 完整清晰扫描。
- **B09 Díaz 1643 双见证策略**：莱顿 `Acad. 229`（251 对开页，单页 `4599×3215` px，Public Domain Mark 1.0）为主高解析见证本；柏林国图 `Ms. sin. 13` / `PPN3358707539`（612 单页）采用 SBB 官方预缓存 DMS 1200px 端点（`1200×1953` px）无损装配（SBB 动态缩放端点对非预设宽度返回 `429`，故改用官方预设 `1200/0` 端点），实现双抄本完整互校。
- **B01 EMHo Zenodo `19494802` 排除说明**：经 Zenodo REST API 实查，GAMS `o:emho.publications` 中引用的 `10.5281/zenodo.19494802` 对应整本 DH2025 大会论文摘要汇编 `BoA_DH2025.pdf`（`507,385,572 B`），并非 EMHo 单独文件（EMHo 在 DH2025 的两项独立成果 `16023787` 与 `16023994` 已完整下载）；故仅保存 `zenodo_19494802_metadata.json` 留证，未冗余下载 507 MB 大会汇编。
- **B11 非闽南语隔离红线**：`B11_NON_HOKKIEN_PRINTING_REF_1593_Doctrina_Tagala.pdf` 系 1593 年马尼拉西语—塔加洛语木刻本（非 BAV `Riserva.V.73` 汉文闽南语本），文件名已强制冠以 `NON_HOKKIEN_PRINTING_REF`，仅允许用于 1593 年马尼拉印刷装帧史比对。

---

## 三、配套数字版资产、IIIF/METS 清单与元数据附件（24 项）

| 本地相对路径 | 字节数 | 64 位 SHA-256 |
| --- | ---: | --- |
| `literature/original_sources/ext_missing_books/_manifests/B05_AUST_Tomo214Bis_iiif_manifest.json` | `11,527` | `19e2fc4bf7c098e8ef4dad38571e07c4792a186c3f9dc7f0a833948026ca6473` |
| `literature/original_sources/ext_missing_books/_manifests/B06_AUST_Tomo216_iiif_manifest.json` | `21,037` | `2f29653849d1b234cd358878e13fc47a5f52da159ff22dd7b09c02bece594667` |
| `literature/original_sources/ext_missing_books/_manifests/B08_Bayer_1730_vol1_bsb10572599_manifest.json` | `593,744` | `e57aac846c2d0382544a94fdc218a97ab20c8564856248b399d36b8d2c865716` |
| `literature/original_sources/ext_missing_books/_manifests/B08_Bayer_1730_vol2_bsb10572600_manifest.json` | `605,170` | `65208cf587542d867a82b6033c32abcb0d6629bed96d2c5bdb72c2780cc5144e` |
| `literature/original_sources/ext_missing_books/_manifests/B09_Diaz_1643_Leiden_Acad229_manifest.json` | `678,008` | `acba83a9fa468a5dfd790be58509115fa2f1dc37f8a95056e3efce69550cf91a` |
| `literature/original_sources/ext_missing_books/_manifests/B09_Diaz_1643_SBB_PPN3358707539.mets.xml` | `778,656` | `bc5b824e869d5fa00829bd0e8f18911db3eb36d809b14044c8266f6234958269` |
| `literature/original_sources/ext_missing_books/_manifests/B09_Diaz_1643_SBB_PPN3358707539_manifest.json` | `770,882` | `dd7c680f46103b67db2e3c4fb398851f1166e252493a95a4ec3f764541d1d78c` |
| `literature/original_sources/ext_missing_books/_manifests/B10_Varo_1703_bsb00074389_manifest.json` | `147,284` | `e3fcca4d8b2f0a80a6661fdc5c7f6147e3a03b0a88d86446443c5466bc444d85` |
| `literature/original_sources/ext_missing_books/_manifests/B12_Dyer_1838_ToyoBunko_P_III_a_1263_manifest.json` | `146,471` | `7adbf9c6eb6329b1c0e645a3bacb5069882583dace16e093eb0df5a70ebf478f` |
| `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/gams_context_emho_about.html` | `11,140` | `dd66b1e87e7cfaffcf33f72f7bfbd58e8f72f46f217f057cec4f0688ce7ac155` |
| `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/gams_context_emho_home.html` | `8,648` | `8b8db08affc50e05393959759c43c4ebb249cfa8e59aa109b496e19ce235a9de` |
| `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/gams_context_emho_publications.html` | `22,286` | `624e89699e3fc4283a238bcd85424eb93b10e767405584ded3d9c552ab122fda` |
| `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/gams_context_emho_RELS_EXT.rdf` | `519` | `1d96ffe7a6f4332380bf234018a4da1000e596872450c159e1de1fad8029c2fa` |
| `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/gams_emho_sample_entry_fol28r.jpg` | `623,832` | `a4b11a56250e773713bbecd8165a613e1708f95cabb6386f9183fc929f341d55` |
| `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/gams_o_emho_publications_TEI_SOURCE.xml` | `37,027` | `a4b12ce6e83f2b6bc8df844910d1a7d08a872c26f62acd246d55ec6e6863248c` |
| `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/zenodo_16023787_metadata.json` | `5,340` | `40e9163e38c3c7ec5f1b0eb052f5eb7b2bea18faf454ce2036c884f7483598d9` |
| `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/zenodo_16023994_metadata.json` | `5,994` | `1acb2593ede77e0dea8d5907edd6a1379f16aa46178113a241ed88efa38203d8` |
| `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/zenodo_17152918_metadata.json` | `6,575` | `518a5cdb457c1a345cb03232a076c8882ff0e7bc553e9b1f0afdb21a08bfa2bc` |
| `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/zenodo_19494802_metadata.json` | `5,423` | `5382cbe8a675314dc32a007b9517b771a3e430f141ad61fab4a2f8d28f54df53` |
| `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/zenodo_21929936_metadata.json` | `6,657` | `0988539d5be8738b85675ff1a0c88f777dd97b260a6aef2e3fb00d340f2d11f9` |
| `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/zenodo_21930485_metadata.json` | `6,162` | `c845340635847dd9e1ce449c9cc99f0170e9065359258e754b40bbfe6ad94fae` |
| `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/zenodo_22812027_metadata.json` | `8,106` | `2c79d899a87bbf7b1cc1f5fcc8bc41c7828db0f74d66d4e1e01a3399444b0710` |
| `literature/original_sources/ext_missing_books/B01_EMHo_BL_Add25317/zenodo_7096503_metadata.json` | `10,384` | `e4ecc2ae03a4bc7c9e2f834588faed51197b252700b3ffb31f5b9aeec993e5d2` |
| `literature/original_sources/ext_missing_books/B11_NON_HOKKIEN_PRINTING_REF_1593_Doctrina_Tagala_16119-h.zip` | `2,910,837` | `84c48d39f4519602e42c65bd5c9e465b7068fb1ca5f03bddc2c89f3e6cc9a735` |

---

## 四、尚待海外馆藏机构回复的 6 项已发外联申请（衔接 `ARCHIVAL_OUTREACH_LOG_20261223.md`）

以下封闭馆藏件无法通过公开 API 获取，已于 `2026-12-23` 全数发出非商业学术传阅/高清数字化申请邮件，本台账与外联回执严格一一对应：

| 外联序号 | 目标文献编号 | 馆藏机构与索书号 | Gmail 回执 ID | 当前衔接状态 |
| :---: | :---: | --- | --- | --- |
| 1 | **B01（全卷原稿）** | British Library `Add. MS 25317` | `1a2a0e79eeb8296e` | 已先归档 EMHo 全部开放文献与样图，待 BL 回复原卷影像 |
| 2 | **B03** | Biblioteca Apostolica Vaticana `Riserva.V.73`（1593 汉文《基督教教義》） | `1a2a0ec640eb2c55` | 待 BAV 回复数字化/传阅方案 |
| 3 | **B04** | APAF Valladolid 18c 完整本《生理人語法》（丛刊七原件） | `1a2a0ec71cc0395f` | 待 APAF 回复影像/传阅方案 |
| 4 | **B05 / B06 / 源 22（全本）** | AUST Manila `Folletos Tomo 211` + `Libros Tomo 214 Bis` + `Libros Tomo 216` | `1a2a0ec7c67f1fe2` | 已先归档 B05 公开 10 页与 B06 公开 20 超高清页，待 AUST 回复完整本 |
| 5 | **B07** | University of Glasgow `MS Hunter 175 (T.8.7)`（1719 Bayer 抄本） | `1a2a0ec8bce4bbd5` | 待 Glasgow 特藏部回复影像报价/许可 |
| 6 | **B02 / 源 21（高清）** | ÖNB Vienna `Alt Mag, B940762`（1607《新刊格物窮理便覽》）+ `Sin. 282-A` | `1a2a0ecaa7b969d4` | 待 ÖNB 回复高清影像链接 |

---

## 五、2026-12-31 增补核验记录（B03 全本入库闭环与余项最新核查）

- **增补日期**：`2026-12-31`
- **全库升级**：`B03_BAV_RiservaV73_1593`（1593 汉文《基督教教義》*Doctrina Christiana en letra y lengua China*）作为**第 19 部典籍**正式入库并贯通全文检索、本地研究工作台与 CLDF/TEI 导出管线（全库由 18 书 / 5,691 页跃升至 **19 书 / 5,753 页**）。

### 5.1 B03（1593 汉文《基督教教義》）完整获取与盲读封箱摘要
- **合法来源**：经马尼拉圣托马斯大学数字图书馆官方 OCLC CONTENTdm IIIF 开放接口（`section7:39880`）完整取得 1951 年 UST Press 影印版（含梵蒂冈宗座图书馆孤本 `BAV Riserva.V.73` 全 62 面木刻原版影像）。
- **本地核验资产**：
  - 完整 266 页 PDF：`38,071,673` 字节，SHA-256 `55fd6f4365aceac47fe12b463ced3fdfebf1f7610d6e39dcfdf683c577d0e921`
  - 官方 IIIF Manifest：`244,309` 字节，SHA-256 `8339dbddaf8b7158d84b17824ad54a8f8a8c9f2993889248e328867f7c779666`
  - 封箱盲读语料：`literature/workspace_ext_b03_doctrina1593/B03_Doctrina_1593_full.jsonl`（全 62 面 1593 木刻原版、546 竖行 `hanzi_cols`、7,439 汉字，SHA-256 `da285caf3a601ad7048fd5c413c1c2a30aa9ff04c8f0afc178728dee2dc99649`；盲读复核差异率仅 **`0.58%`**）。
- **梵蒂冈付费复拍策略调整**：全 62 面影印件中**零水印遮挡（`0` 处）**，仅 `f.11v` / `f.30v` 两叶共 7 处原版漫漶残字已登记于 `B03_VATICAN_SPOT_CHECK_LIST.md`；**全卷梵蒂冈高额复拍费正式暂缓**。

### 5.2 2026-12-31 余项典籍（B01 / B04 / B05 / B06 / B07 / B13）实测复核与优先级更新

| 编号 | 2026-12-31 复核状态 | 权威核验依据与后续策略 |
| :---: | --- | --- |
| **B01** | BL `Add. MS 25317` 仍未数字化 | EMHo 数字化项目执行周期持续至 **2027 年 6 月**（`https://gams.uni-graz.at/emho`），继续跟进官方开放节点。 |
| **B04** | 无公开电子版 | 台湾清华大学出版社 2025 年纸本精校版（340 页，无电子版，`https://thup.site.nthu.edu.tw/p/406-1210-301960,r764.php?Lang=zh-tw`）；待 APAF 回复或按需购阅纸本。 |
| **B05 / B06** | 复核仍仅开放 10p / 20p 样页 | 与 2026-12-23 实测一致，继续等待 AUST 假期后人工回复。 |
| **B07** | 无公开扫描影像 | 已确认格拉斯哥大学特藏编目文献（`https://eprints.gla.ac.uk/163266/2/163266.pdf#page=31`），无公开影像，继续等待馆方回复。 |
| **B13** | **调整为 #1 下一顺位优先目标（经国内合法影印丛书渠道）** | Elihu Doty 1853《翻譯英華廈腔語彙》已锁定三部权威国内影印再版渠道：① 福建人民出版社 2020 第 13 册（`https://ci.nii.ac.jp/ncid/BC08903420`）；② 商务印书馆 2024 第 77 卷（`https://ci.nii.ac.jp/ncid/BD14245770`）；③ 商务印书馆 2022 第二辑（`https://www.cp.com.cn/book/5bdd3743-7.html`）。 |
