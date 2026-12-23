# 丛刊二《菲律宾唐人手稿》14 册 HAB `max/` 高清无损升级回执（2026-12-23）

- **升级日期**：`2026-12-23`
- **对应源组**：`03–16_HAB_91.2_Extrav_01–14`（德国沃尔芬比特尔奥古斯特公爵图书馆 **HAB Cod. Guelf. 91.2 Extrav. (1)–(14)**）
- **权威来源**：HAB Wolfenbüttel Digitale Bibliothek（WDB）官方开放 TEI 影像索引 `https://diglib.hab.de/mss/91-2-extrav-{1..14}s/facsimile.xml` 及其对应的 `max/` 300 dpi 原图（完整涵盖正文叶与封面/封底 `eb01`–`eb04.jpg`，零页码猜测）。
- **组装规范**：每册保留原 HAB PDF 首 2 页德文官方使用条款与引用说明（`Nutzungsbedingungen`，保持原总页数 1:1 兼容），第 3 页起按 `facsimile.xml` 精确顺序通过 PyMuPDF（`fitz`）**无损嵌入原始 `max/` JPEG 码流**（按 300 dpi 物理尺寸定版，并写入 `facsimile.xml` 原叶码 PDF 书签 TOC）。
- **原始低清备份目录（14/14 完好保留，SHA-256 逐册验回）**：`literature/original_sources/_backup_lowres_20261223/`（本地 gitignored，未删改任何原件）。
- **临时 JPEG 清理**：全 14 册验回替换后已彻底清除暂存目录，磁盘零残留。
- **总览统计**：**14/14 册全部通过验收**；原件手稿图 **433 页** + HAB 版权声明页 **28 页** = **461 页**（与旧版总页数 100% 一致）；总文件体积由 **`37.00 MB`** 提升至 **`1575.35 MB`**（**`42.6×`**），各册有效像素面积提升 **`6.56×`–`57.70×`**（其中第 12 册《佛郎机化人话簿》由 `1024×613` 跃升至 `7464×4219`，像素提升 `43.72×`）。
- **映射表说明**：经只读检查 `literature/source22_actual_mapping.json`（本次未改动）：包含 HAB 文件名=`True`，包含旧 SHA-256=`True`。因 14 册升级后文件名与总页数（461 页）保持 100% 一致，现有路径与页码映射完全兼容；若后续需在总映射表或外部清单登记新版 SHA-256 与文件体积，直接引用下表 `new_sha256` 即可。

---

## 一、14 册升级前后逐册对照表

| 册 | 文件名 | 页数（手稿+条款） | 旧大小 (MB) | 新大小 (MB) | 旧典型像素 (px) | 新典型像素 (px) | 新像素范围 (W×H) | 像素增益 | 旧 SHA-256（前 16 位） | 新 SHA-256（前 16 位） |
| :---: | --- | :---: | ---: | ---: | :---: | :---: | :---: | ---: | :---: | :---: |
| 01 | `02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_01.pdf` | 23 (21+2) | 1.66 | 116.90 | `1024×824` | `6397×4935` | `5095-6397 x 4935-5338` | **34.21×** | `c81ac8022d8f79bb` | `6d8f37553445fc2e` |
| 02 | `02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_02.pdf` | 34 (32+2) | 2.06 | 195.21 | `1024×645` | `7542×4496` | `5095-7542 x 4496-5338` | **45.97×** | `218fa51e5067c6a1` | `7da5dc8f79ef7720` |
| 03 | `02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_03.pdf` | 20 (18+2) | 1.34 | 106.77 | `1024×640` | `7501×4432` | `5095-7501 x 4432-5338` | **41.91×** | `650b02b2c0c88f33` | `acfb1baebabaf4e5` |
| 04 | `02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_04.pdf` | 11 (9+2) | 0.90 | 44.60 | `1024×840` | `6185×4873` | `5095-6185 x 4873-5338` | **29.40×** | `6e90bb872363f5cc` | `45cf4a3718d749af` |
| 05 | `02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_05.pdf` | 43 (41+2) | 2.77 | 145.97 | `1024×955` | `4742×4277` | `4742-5095 x 4277-5338` | **21.11×** | `420aacaeeb59a65a` | `6dbe1b4209fa8328` |
| 06 | `02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_06.pdf` | 45 (43+2) | 2.66 | 234.18 | `1024×498` | `8614×3896` | `5095-8643 x 3881-5338` | **57.70×** | `eba482ff2e4078b9` | `8cd0ea205db35d0e` |
| 07 | `02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_07.pdf` | 24 (22+2) | 1.26 | 72.70 | `1024×772` | `5462×3947` | `5095-5462 x 3947-5338` | **26.49×** | `e21b78a7dfa2b629` | `47918f939bc4f1e5` |
| 08 | `02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_08.pdf` | 17 (15+2) | 1.09 | 52.11 | `1024×809` | `5327×4038` | `5095-5327 x 4038-5338` | **25.33×** | `58877641bd29f655` | `7685dc2023956d92` |
| 09 | `02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_09.pdf` | 12 (10+2) | 0.98 | 43.13 | `1024×812` | `5695×4336` | `5095-5695 x 4336-5338` | **27.00×** | `2fa0699619ac7be0` | `49fd590420e308aa` |
| 10 | `02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_10.pdf` | 14 (12+2) | 1.10 | 49.33 | `1024×675` | `5831×3655` | `5095-5831 x 3655-5338` | **27.77×** | `4e373a962a3bd202` | `ca2ca5cf2ab596d9` |
| 11 | `02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_11.pdf` | 12 (10+2) | 0.88 | 46.92 | `1024×633` | `6978×4083` | `5095-6978 x 4083-5338` | **33.24×** | `6f4d41dff3a30dfa` | `d0db246afd15a112` |
| 12 | `02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_12.pdf` | 28 (26+2) | 1.78 | 143.73 | `1024×613` | `7464×4219` | `5095-7464 x 4219-5338` | **43.72×** | `eb400b127bc4c341` | `79c7c654bb127426` |
| 13 | `02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_13.pdf` | 168 (166+2) | 17.58 | 285.87 | `1024×1219` | `2608×3042` | `2608-2651 x 3042-3042` | **6.56×** | `083384f948b0c34a` | `35a84704590cddd5` |
| 14 | `02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_14.pdf` | 10 (8+2) | 0.93 | 37.91 | `1024×806` | `5927×4471` | `5095-5927 x 4471-5338` | **27.44×** | `77d32b1da0c19b0f` | `297e91c2c6d33dd1` |
| **合计** | **14 册全集** | **461 (433+28)** | **37.00** | **1575.35** | `1024×…` | `2608–8614×…` | — | **42.6× 体积** | — | — |

---

## 二、完整 64 位 SHA-256、备份路径与官方 `facsimile.xml` 溯源清单

| 册 | 原始低清备份路径（本地） | 旧完整 SHA-256 | 新完整 SHA-256 | HAB 官方 XML 索引 |
| :---: | --- | --- | --- | --- |
| 01 | `literature/original_sources/_backup_lowres_20261223/02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_01.pdf` | `c81ac8022d8f79bb5e16c7c8751288384304fc7e242e7b79a4524c819eb95576` | `6d8f37553445fc2e7e4c24600bde34693bbeccbf996730cb2297944c6f14e09a` | `https://diglib.hab.de/mss/91-2-extrav-1s/facsimile.xml` |
| 02 | `literature/original_sources/_backup_lowres_20261223/02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_02.pdf` | `218fa51e5067c6a1b1f789748bffda4b4733d5cbcb775a54e3b7f20263c89372` | `7da5dc8f79ef77201ee9a353f4a57bcf5072e11f2c974753750a76670eb359db` | `https://diglib.hab.de/mss/91-2-extrav-2s/facsimile.xml` |
| 03 | `literature/original_sources/_backup_lowres_20261223/02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_03.pdf` | `650b02b2c0c88f33f1d336c59f76c53886ea926854e9cffb69cf9017c9538586` | `acfb1baebabaf4e51dde0923eccb5ccd98b54a86ab015b4a536cabb9ceb066e4` | `https://diglib.hab.de/mss/91-2-extrav-3s/facsimile.xml` |
| 04 | `literature/original_sources/_backup_lowres_20261223/02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_04.pdf` | `6e90bb872363f5cc9c211429a0971cc570f59748fe0b1ea1966d1b8163a2c03d` | `45cf4a3718d749af6469086cc8a3f2f2be3fb86a5bb36d03d39803f98fc7e836` | `https://diglib.hab.de/mss/91-2-extrav-4s/facsimile.xml` |
| 05 | `literature/original_sources/_backup_lowres_20261223/02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_05.pdf` | `420aacaeeb59a65a5f612aafacc2a97518951b0ad09928ba24cb0c058df62000` | `6dbe1b4209fa832876690d6fecf373daac6d2f970704eb0df9604ac83ce92862` | `https://diglib.hab.de/mss/91-2-extrav-5s/facsimile.xml` |
| 06 | `literature/original_sources/_backup_lowres_20261223/02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_06.pdf` | `eba482ff2e4078b92276523198494d04f35242ca167126be5f5ea70155a3df1b` | `8cd0ea205db35d0e38e1123e20b70683b456c9f4c77a70f6d8d6ecfd037445de` | `https://diglib.hab.de/mss/91-2-extrav-6s/facsimile.xml` |
| 07 | `literature/original_sources/_backup_lowres_20261223/02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_07.pdf` | `e21b78a7dfa2b6290662ca217f07afe53937bf44fb24b1d238ee8d6b3ddfb05b` | `47918f939bc4f1e5d1237b8a7d674f6e420cce30aa324e052d852e59b0e8292f` | `https://diglib.hab.de/mss/91-2-extrav-7s/facsimile.xml` |
| 08 | `literature/original_sources/_backup_lowres_20261223/02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_08.pdf` | `58877641bd29f655684fea16a6b03e26e0d4a201d1bbc19812477a2898663430` | `7685dc2023956d924b0247d85a2ce80d09d96870dd44c8efaa06268609a614f2` | `https://diglib.hab.de/mss/91-2-extrav-8s/facsimile.xml` |
| 09 | `literature/original_sources/_backup_lowres_20261223/02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_09.pdf` | `2fa0699619ac7be05f958639b612aed72f8efc41b53929ebbd683806f4d29800` | `49fd590420e308aa10c694de2a7d642704ff626c6e1b0b277787cfd4e36d26fc` | `https://diglib.hab.de/mss/91-2-extrav-9s/facsimile.xml` |
| 10 | `literature/original_sources/_backup_lowres_20261223/02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_10.pdf` | `4e373a962a3bd20257c758cd5c3d4f02a29a8b1ffa27e9e94e0f2cab51cd006d` | `ca2ca5cf2ab596d96c7b55f9ddd9f279ac3addbc8fdb73e77d348b4de2740af0` | `https://diglib.hab.de/mss/91-2-extrav-10s/facsimile.xml` |
| 11 | `literature/original_sources/_backup_lowres_20261223/02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_11.pdf` | `6f4d41dff3a30dfa4d69258f9c7bf09d9b3c499d13653c5bae0a0a5802a8a0c8` | `d0db246afd15a1122c51f40fa96a031b488f62536fc03243ea1e8aa416687c59` | `https://diglib.hab.de/mss/91-2-extrav-11s/facsimile.xml` |
| 12 | `literature/original_sources/_backup_lowres_20261223/02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_12.pdf` | `eb400b127bc4c341f413e1239f5312ca2248b0159e0464e927836f8911b7b824` | `79c7c654bb127426ed8fcc9e41214df7b3a5bf7ed9647281997591acfebce6e7` | `https://diglib.hab.de/mss/91-2-extrav-12s/facsimile.xml` |
| 13 | `literature/original_sources/_backup_lowres_20261223/02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_13.pdf` | `083384f948b0c34a5fa4f3ae165d29248fe409c70077ccddd0a38e7c6f431761` | `35a84704590cddd51a9b051ee07b936134b27edd847cd0626f55317e40febc24` | `https://diglib.hab.de/mss/91-2-extrav-13s/facsimile.xml` |
| 14 | `literature/original_sources/_backup_lowres_20261223/02_丛刊二_菲律宾唐人手稿_HAB_91.2_Extrav_14.pdf` | `77d32b1da0c19b0fea00497d3d9095bd1cca01d33efee95b418b0f5ec37d8ac3` | `297e91c2c6d33dd1d30feb72bc51e03554e30fe5da19f4f16471f07410fd3de5` | `https://diglib.hab.de/mss/91-2-extrav-14s/facsimile.xml` |

---

## 三、验收检查清单

1. **备份完整性**：`literature/original_sources/_backup_lowres_20261223/` 内 14 份低清原件全部存在，且逐字节 SHA-256 与升级前记录完全一致。
2. **PDF 结构与页面完整性**：14 份新版 PDF 均具备合法 `%PDF-` / `%%EOF` 标记，`fitz.open()` 可正常打开，总页数均严格等于旧版（`461/461`），每册手稿页数严格等于官方 `facsimile.xml` 条目数（`433/433`）。
3. **分辨率严格单调提升**：全 433 页手稿内嵌图像经逐页校验，像素尺寸与下载原始 `max/` JPEG 100% 吻合（无二次重压缩损耗），且每一页像素面积均严格大于对应低清备份页。
4. **版权与仓库安全**：全部高分辨率 PDF 与低清备份均位于 `.gitignore` 覆盖之 `literature/original_sources/` 本地目录，不进入 git 追踪；未触碰任何清代/民初闽方言韵书与冻结底表。
