# 奥地利国家图书馆（ÖNB）官方高清数位本获取与核验收据（2026-12-25）

- **馆方回复依据**：Österreichische Nationalbibliothek（奥地利国家图书馆）馆员 Mag. Ulrike Polnitzky，回复日期 `2026-12-23`，业务文号 **`LZ 2067/2026`**（关联外联回执 `1a2a0ecaa7b969d4`，见 [ARCHIVAL_OUTREACH_LOG_20261223.md](ARCHIVAL_OUTREACH_LOG_20261223.md)）。
- **下载与校验日期**：`2026-12-25` 启动，`2026-12-26T01:23:54+08:00` 全部落盘核验完成（**0 缺页、0 失败**，临时切片目录 `_onb_staging/` 已在双本核验通过后清除）。
- **策略**：**不覆盖**仓库原有 `literature/original_sources/06_新刊僚氏正教便览_ONB_Sin282-A.pdf`；两部馆方提供的高清官方扫本均以并列方式落盘 gitignore 保护目录 `literature/original_sources/ext_missing_books/`，无损封装为 PDF（原始 JPEG 直嵌 + IIIF v3 画布标签书签），绝不入 git。

## 一、馆方两版同号扫本取证对比（`Sin 282-A`）

经比对三份官方 IIIF v3 manifest，`10353A27`（本地原件）与 `131DA152`（馆方新给链接）**指向同一馆藏目录记录 `AC07987397`**（索书号 `Sin 282-A ALT SIN`，Barcode `+Z11790150X`，缩微胶卷 `MF 5942`）：

| 维度 | 本地原有 `06_新刊僚氏正教便览_ONB_Sin282-A.pdf` | 本次新获 `ONB_131DA152_..._highres_559p.pdf` |
| --- | --- | --- |
| ÖNB 对象号 | `10353A27` | `131DA152` |
| 数字化来源 | Google 合作扫本（`2014-01-07`，`NoC-NC/1.0`，商用限制至 `2029-03-07`） | ÖNB 馆方直达高清本（权利声明见 `digital@onb.ac.at`） |
| 书目记录 | `https://data.onb.ac.at/rec/AC07987397` | `https://data.onb.ac.at/rec/AC07987397` |
| 总页数 / 画布数 | `580` 页 | `559` 页（较 Google 本少 `21` 页） |
| 典型像素尺寸 | `851×1327`–`861×1119` px（manifest 标称 `1008×1333`） | `p1`: `1424×3452`，`p11`: `1336×1972`，`p280`: `1416×2016`，`p559`: `1508×2132` px（全册宽 `716–1572`、高 `1864–3452` px） |
| 文件体积 | `195,562,371` bytes（`186.50` MiB） | `377,554,323` bytes（`360.06` MiB） |
| SHA-256 | `998298b0c9ce137f95e943737d4e5167bce5af8683b493a363dbec33b1532ff9` | `9e1252d65f78a28dd5badb51b491c9bfdf0c860dc255107a9adcbc04a68c098b` |
| 处理结论 | **原封不动**（下载前后 SHA-256 严格一致） | **并列保存**，供后续高清校勘互证 |

## 二、本次落盘文件与 SHA-256 核验清单

### 1. 源 21 高清并列本：《新刊僚氏正教便覽》（1606，Binondoc / Manila，Pedro de Vera 印）
- **题名 / 著译者**：*Xinkan liaoshi zhengjiao bianlan = Memorial De La Vida Christiana En Lengva China*（Luis de Granada 原著，Domingo de Nieva 译；2 卷，`121, 131, [4]` 叶）
- **馆藏号 / 对象号**：`AC07987397` / `Sin 282-A ALT SIN` / `+Z11790150X` / `MF 5942` / **`131DA152`**
- **官方浏览入口**：`https://viewer.onb.ac.at/131DA152`
- **IIIF v3 Manifest**：`https://api.onb.ac.at/iiif/presentation/v3/manifest/131DA152`
  - 本地归档：`literature/original_sources/ext_missing_books/onb_manifests/131DA152_manifest.json`（`643,740` bytes，SHA-256 `77745a9b0f66d76eb126228880d19282075ce3477cd4b8351bc629edeb0d697c`）
- **本地 PDF**：`literature/original_sources/ext_missing_books/ONB_131DA152_Xinkan_Liaoshi_Zhengjiao_Bianlan_highres_559p.pdf`
- **体量与校验**：`559` 页 / `559` 条书签 / `377,554,323` bytes（`360.06` MiB）/ 原始 JPEG 合计 `377,249,006` bytes / `DCTDecode` 直嵌 / `%PDF-` 与 `%%EOF` 完整 / 失败 `0` 页 / 耗时 `3,950.76s`
- **SHA-256**：`9e1252d65f78a28dd5badb51b491c9bfdf0c860dc255107a9adcbc04a68c098b`

### 2. 遗漏书 **B02** 超高清本：《新刊格物窮理便覽》（1607，Binondoc，Pedro de Vera 印）
- **题名 / 著译者**：*Símbolo de la fe, en lengua y letra China (Hsin k'an ke wu ch'iung li pien lan)*（Luis de Granada 原著，Tomás Mayor 译；序言汉西双语，`9, 316, 8` 页）
- **馆藏号 / 对象号**：`AC09640290` / `Sin 267-A ALT SIN` / `+Z173272100` / `MF 6591` / **`101F7281`**（另参见馆外著录号 `Alt Mag, B940762`）
- **官方浏览入口**：`https://viewer.onb.ac.at/101F7281`
- **IIIF v3 Manifest**：`https://api.onb.ac.at/iiif/presentation/v3/manifest/101F7281`
  - 本地归档：`literature/original_sources/ext_missing_books/onb_manifests/101F7281_manifest.json`（`1,006,215` bytes，SHA-256 `22453bd8de8a1de5f3cdce495f62691e278bd638e71e98a08c6a0d5bff6cb3d8`）
- **本地 PDF**：`literature/original_sources/ext_missing_books/B02_ONB_B940762_101F7281_Gewu_Qiongli_Bianlan_1607_677p.pdf`
- **像素抽样**：`p1`: `3408×4581`，`p11`: `2946×4163`，`p339`: `2775×4176`，`p677`: `2961×5040` px（全册宽 `1010–3408`、高 `3154–5040` px）
- **体量与校验**：`677` 页 / `677` 条书签 / `1,103,103,551` bytes（`1,052.00` MiB）/ 原始 JPEG 合计 `1,102,721,861` bytes / `DCTDecode` 直嵌 / `%PDF-` 与 `%%EOF` 完整 / 失败 `0` 页 / 耗时 `8,901.19s`
- **SHA-256**：`d0ade91bd8e55abff76c9261f05bbf29a62e36348c6abda3f03643b15e68f16e`

### 3. 本地原件参照 manifest 归档（不覆盖 PDF）
- **IIIF v3 Manifest**：`https://api.onb.ac.at/iiif/presentation/v3/manifest/10353A27`
  - 本地归档：`literature/original_sources/ext_missing_books/onb_manifests/10353A27_manifest.json`（`1,066,100` bytes，SHA-256 `6fb57c2dca4fd7ad2000d1c7501f8ec24bcd2d6aa6fa63fde66862ca5b08d1ed`）

## 三、L12 版权与隐私合规声明
- 上述 PDF 与 IIIF manifest 均存放于 `.gitignore` 保护路径 `literature/original_sources/ext_missing_books/`，**严禁提交或推送至公开仓库**。
- 本收据不记录申请人个人邮箱地址；引用与二次使用须遵守奥地利国家图书馆（ÖNB）对应数字对象权利条款（`NoC-NC/1.0` 及 `digital@onb.ac.at` 馆方声明）。
- 阶段二视觉转写仍处于**暂停状态**，本批次仅完成资料入库与登记。
