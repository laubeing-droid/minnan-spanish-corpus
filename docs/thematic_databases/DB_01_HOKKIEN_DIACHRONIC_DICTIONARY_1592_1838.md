# 1592–1838 早期閩南語跨八書歷時總辭典使用指南與演變精選

**文檔編號**：`DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838`  
**語料範圍**：1592–1838 全庫中之 **8 大早期閩南語羅馬字／番音字文獻**（實證時間跨度 `c. 1600–1838`，凡 238 年）  
**底本原則**：100% 唯讀檢索已封存非版權底本（不含 `UST.md` 等凍結檔）；無損套用 `docs/qa_cross_audit/wave8_overlay_patches.jsonl` 並保留原稿照錄讀法；現代參照 `Campbell Amoy` 僅供對照，絕不覆蓋歷史原墨。

---

## 一、四種交付格式與檢索方式

| 檔案名稱 | 格式 | 用途說明 |
| --- | --- | --- |
| `DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.jsonl` | UTF-8 LF JSONL | 完整結構化主庫（含每書逐條 `witnesses`、原始異體漢字、錨定方式 `anchor_method`、Wave 8 補丁溯源 `raw_before_overlay`） |
| `DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.csv` | UTF-8 LF CSV | 平面化總表（共 17,896 條，16 欄），可直接匯入 R / Python / SQLite / 試算表 |
| `DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.xlsx` | OpenPyXL 多工作表 | 含 `Overview`（動態公式統計）、`Core_MultiBook_Lexicon`（跨 ≥2 書核心詞 2,098 條）、`Full_Diachronic_Index`（全庫 17,896 條） |
| `DB_01_HOKKIEN_DIACHRONIC_DICTIONARY_1592_1838.md` | UTF-8 LF Markdown | 本說明指南、全庫覆蓋統計表與「跨世紀演變 Top 100 精選對照表」 |

## 二、八大歷史文獻底本與漢字歸併原則

### 2.1 八大底本覆蓋統計

| 欄位代號 | 歷史文獻 | 年代 | 漢字定位與對齊機制 | 全庫詞條數 | 跨書重疊詞條數 (≥2書) |
| --- | --- | --- | --- | ---: | ---: |
| `hab_17c` | 沃爾芬比特爾圖書館《菲律賓唐人手稿》第 12–13 冊 (`HAB 91.2 Extrav.`) | c. 1600–1620s | 原稿漢字詞頭直錄，標注 `[番音: ...]` 保留閩南語漢字譯西語原貌 | 1,247 | 574 |
| `angelica_17c` | 羅馬安傑利卡圖書館《華語—西班牙語辭典》(`20_Angelica_Ms60`) | 1604 | 原稿漢字直錄（經 `COMP_01` 載入並套用 Wave 8 補丁） | 1,000 | 999 |
| `bnf_17c` | 巴黎法國國家圖書館平行本《華語—西班牙語辭典》(`19_BnF_Chinois9276`) | 1604 | 原稿無漢字；透過 `COMP_01` 以羅馬本平行條目精準錨定漢字 + Wave 8 補丁 | 998 | 998 |
| `ub_ms1027_1620s` | 巴塞隆納大學《漳州話語法》(`02_UB_Ms1027`, *Arte de la Lengua Chio Chiu*) | c. 1620 | 原稿漢字例詞與聲調符號（`／─＼∨∧`）直錄 | 1,019 | 258 |
| `dhs_1620s` | 馬尼拉《西班牙—華語辭典》(`01_DHS` 非 UST 封存逐頁底本 1,103 頁) | c. 1626–1642 | 原稿 H 欄漢字 + M 欄閩南語直錄（不混入 R 欄官話）+ Wave 8 14 條補丁 | 15,798 | 1,659 |
| `aust_18c` | 聖多瑪斯大學檔案館 `22_AUST_Tomo211` + `B05 (214Bis)` + `B06 (216)` | 1679–1720 | `T211` 雙語語法/教理注釋直採；無漢字本 `B05`/`B06` 經西語詞頭+閩南音理雙門檻對齊 DHS + Wave 8 | 637 | 608 |
| `bayer_1730` | 拜耳《中國博物館》卷一《漳泉話語法》(`B08_Bayer1730` Chincheo 專章) | 1730 | 僅採卷一 pp.341–373（及前言 p.89）純漳泉閩南語例詞，不混入卷二官話詞典，逐頁原文核驗 | 141 | 119 |
| `dyer_1838` | 臺約爾《漳州話詞彙》(`B12_Dyer1838`, 麻六甲印本) | 1838 | 原印本無漢字；以漳州音系聲調（含 `-h` 短音符入聲規則）與鼻化精準對齊 + 單字詞逐條核驗 + Wave 8 | 385 | 212 |

### 2.2 核心統計摘要

- **唯一規範漢字詞頭總數**：`17,896` 條（其中包含原稿異體／簡俗字歸併詞頭 `1,688` 條，原始寫法均完整保留於 `attested_hanzi_variants` 與 JSONL `witnesses[].raw_hanzi`）
- **跨書多見核心詞條（`book_count >= 2`）**：`2,098` 條（佔全庫 `11.72%`）
- **跨書重疊分佈**：
  - 見於 **7 書**：`2` 條（`0.01%`）
  - 見於 **6 書**：`22` 條（`0.12%`）
  - 見於 **5 書**：`65` 條（`0.36%`）
  - 見於 **4 書**：`261` 條（`1.46%`）
  - 見於 **3 書**：`416` 條（`2.32%`）
  - 見於 **2 書**：`1,332` 條（`7.44%`）
  - 見於 **1 書**：`15,798` 條（`88.28%`）
- **詞長結構分佈**：單字詞頭 `3,027` 條｜2 字複詞 `9,818` 條｜3 字詞 `3,453` 條｜4 字詞 `1,194` 條｜5–10 字短語 `404` 條
- **現代廈門音參照覆蓋 (`campbell_amoy_ref`)**：`17,388` 條（`97.16%`，一律冠以 `[ref-only]` 標籤，絕不回寫覆蓋任何歷史音寫）
- **Wave 8 視覺複核補丁套用記錄**：本辭典實時無損載入 `23` 處 `CORRECTED` 補丁（涵蓋 DHS、Angelica、BnF、B05、Dyer），原稿誤識字串均保留於 JSONL `raw_before_overlay` 字段。

### 2.3 繁簡異體與嚴格文獻紀律說明

1. **保守繁體歸併（不誤傷古典同形字）**：將明清手稿中常見簡俗與異體寫法（如 `聼`→`聽`、`爲`→`為`、`眞`→`真`、`衆`→`眾`、`説`→`說`、`个`→`個`、`来`→`來`、`过`→`過`、`无`→`無`、`着`→`著`、`叠`→`疊`、`状`→`狀`）統一歸入規範繁體詞頭，但嚴格保護 `云/后/干/里/余/斗/谷/系/面/台/才/只` 等古典原字（如 `諺云` 絕不誤改為 `諺雲`）。
2. **重文與校勘符號處理**：自動展開明清重文號 `〻`/`々`（如 `草直々長々个`→`草直直長長個`）；剝離 `[空]`/`[残]`/`[墨迹不明]` 及 `[左X右Y]` 構字說明，避免將校勘標記誤入詞頭；`[疑:A/B]` 以主讀 `A` 歸併，原標記於 JSONL 完整留痕。
3. **無漢字本透明溯源**：`bnf_17c`（巴黎本）、`B05`/`B06`、`bayer_1730`、`dyer_1838` 原稿／原印本本身不附漢字，所有跨書歸併均在 JSONL 中以 `anchor_method` 明確標記（如 `comp01_rome_anchor`、`dhs_spanish_rom_align`、`bayer_chincheo_verified_align`、`dyer_campbell_tone_exact_align`），便於學者按需區分「原稿直見漢字」與「跨書音義錨定」。

---

## 三、跨世紀演變 Top 100 精選對照表（1600–1838）

下表精選跨書見證最豐富、時間跨度最長的前 100 條早期閩南語詞彙，完整呈現從 1600/1604 年馬尼拉—羅馬—巴黎早期記音、1620/1626 年漳州話語法與辭典、1679–1720 年 AUST 傳世抄本、1730 年聖彼得堡拜耳漳泉語法，直至 1838 年麻六甲臺約爾漳州話詞彙的二百三十餘年音系與拼寫演變軌跡（末欄 `Campbell Amoy [ref-only]` 僅為現代白話字參照）：

| # | 詞頭 | 書數 | 跨度 | `hab_17c` (c.1600) | `angelica_17c` (1604) | `bnf_17c` (1604) | `ub_ms1027` (c.1620) | `dhs_1620s` (c.1626) | `aust_18c` (1679–1720) | `bayer_1730` (1730) | `dyer_1838` (1838) | 釋義摘要 | Campbell Amoy (參照) |
| ---: | --- | ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **三** | 7 | 1600–1838 | [番音: 媽立士] (v13 p106) | Ça (p52) | Ça (p62) | sáⁿ [sa: ／+ⁿ] (p56) | sám (p80/f.51) | — | sa (v1 p366) | sⁿa (p55) | algunas Veces \| Disparatar. disp… | saⁿ (sann1) / Sam (Sam1) … |
| 2 | **六** | 7 | 1600–1838 | [番音: 公流] (v13 p106) | Lac. (p52) | Lac. (p62) | lâc [lac: ＼+│] (p56) | lăc : liŏc (p960/f.960 (手寫)) | — | lag (v1 p366) | làk (p43) | S eis ~ \| 6 \| 6. | la̍k (lak8) / Lio̍k (Liok… |
| 3 | **下** | 6 | 1600–1838 | [番音: 猫序] (v12 p21) | Eê. (p62) | Eê. (p72) | ë̌ [e: ∨+¨] (p72) | hě. (p48/f.19) | — | — | hēy· (p33) | açotes, numeral d[e] açotes — \| … | ē (e7) / Hà (Ha3) / Hā (H… |
| 4 | **八** | 6 | 1600–1838 | [番音: 亞教家厨] (v13 p106) | Pee. (p52) | Pee. (p62) | pê [pe: ∧+│] (p56) | — | — | pe (v1 p366) | pĕy·h (p49) | 8 \| 8. \| octo | Pat (Pat4) / poeh (pueh4) |
| 5 | **母** | 6 | 1600–1838 | [番音: 士媽礼] (v12 p22) | Bo (p42) | Bo. (p52) | — | gū bǒ: (p103) | bo bou (B06 p16) | — | bó (p26) | animal hembra \| hembra de qualqu… | Bó͘ (Boo2) / bú (bu2) / ḿ… |
| 6 | **綠** | 6 | 1600–1838 | [番音: 迷冗] (v12 p14) | Dec (p46) | Dec (p56) | — | liog [残] (p268/f.239) | liǒg (B06 p11) | — | lèk (p44) | color de verguença \| Verde ~ obs… | le̍k (lik8) / Lio̍k (Liok… |
| 7 | **蛇** | 6 | 1600–1838 | [番音: 音句兀] (v13 p94) | Çhoá (p12) | Çhoá. (p20) | — | chōā (p329/f.300) | — | chua (v1 p366) | tshwâ (p68) | Culebra. \| culebrar la culebra. … | Î (I5) / Siâ (Sia5) / Tô … |
| 8 | **討** | 6 | 1600–1838 | [番音: 甲尼各朥] (v12 p20) | Tho. (p68) | Tho. (p78) | — | tò (p196/f.167) | tò^c (B06 p15) | — | t’hó (p61) | Buscar algo pedillo. \| cobrar. \|… | Thó (Tho2) |
| 9 | **七** | 6 | 1600–1730 | [番音: 夫流] (v13 p106) | Chit. (p52) | Chít. (p62) | chîtᶜ [chit: ∧+│+ᶜ] (p56) | chit (p975/f.937) | — | chit (v1 p366) | — | Siete~ \| 7 \| 7. | Chhit (Tshit4) |
| 10 | **九** | 6 | 1600–1730 | [番音: 西朕勿[墨迹不明]] (v13 p106) | Cau. (p52) | Cau. (p62) | càu [cau: ＼] (p56) | càu (p718/f.684) | — | cau (v1 p366) | — | Nueue \| 9 \| 9. | káu (kau2) / Kiú (Kiu2) /… |
| 11 | **二** | 6 | 1600–1730 | [番音: 養勿蹄咬] (v13 p106) | No. (p52) | No. (p62) | nò [no: ＼] (p56) | no (p404/f.370) | — | xi (v1 p366) | — | Dos. \| dos para contar por orden… | Jī (Ji7) / Siōng (Siong7) |
| 12 | **伊** | 6 | 1600–1730 | [番音: 斯也] (v12 p22) | i. (p46) | i. (p56) | y [／] (p29) | I. ij (p120/f.91) | — | y (v1 p351) | — | Aquel. \| el. \| aquel | I (I1) / in (in1) |
| 13 | **來 (来)** | 6 | 1600–1730 | [番音: 呵乜咬] (v12 p21) | Laí. (p68) | Laí. (p78) | lay [─] (p39) | lay (p1077/f.1039) | — | lay (v1 p355) | — | Venir~ \| bengo \| beniste | Lâi (Lai5) / Lāi (Lai7) |
| 14 | **假** | 6 | 1600–1730 | [番音: 近勝言雄] (v13 p102) | Quee. (p72) | Quee. (p82) | ke [＼ + ¨] (p26) | gue. (p484/f.450) | — | que (v1 p345) | — | Falsa cosa, fingida \| fingir. \| … | Hâ (Ha5) / Ká (Ka2) / Kà … |
| 15 | **做** | 6 | 1600–1730 | [番音: 法西] (v12 p21) | Cho. (p64) | Çho. (p74) | — | chô (p274/f.245) | chô (B06 p13) | cho (v1 p354) | — | como? \| Hacer~ ; 旁注小字: chô. Lchô… | Tsò (Tso3) / Tsō (Tso7) /… |
| 16 | **十** | 6 | 1600–1730 | [番音: 變猪勿兀] (v13 p106) | Chap. (p52) | Chap. (p62) | châp [chap: ＼+│] (p56) | chap: ᴉ. sīp (p382/f.353) | — | sipn (v1 p89) | — | Diez. \| 10 \| 10. | Si̍p (Sip8) / tsa̍p (tsap… |
| 17 | **去** | 6 | 1600–1730 | [番音: 安臺] (v12 p21) | Qhu. (p68) | Qhu. (p78) | — | Cǔ (p97/f.68) | cûᶜ (T211 p9) | cu (v1 p357) | — | Andar. &. ir.Caminar. \| +(arroja… | khì (khi3) / Khu (Khu1) /… |
| 18 | **四** | 6 | 1600–1730 | [番音: 亞勿兀] (v13 p106) | Cíí. (p52) | Cii. (p62) | sì [si: ＼] (p56) | sî. sû. (p868/f.830) | — | si (v1 p366) | — | Quatro- (大字标题) \| 4 \| 4. | sì (si3) / Sù (Su3) |
| 19 | **尾** | 6 | 1600–1730 | [番音: 亞雄巴交蓋] (v13 p95) | Bue. (p130) | Bue. (p140) | bùe [bue: ＼] (p69) | buè: bỳ (p201/f.172) | — | bue (v1 p366) | — | Cabo cola .. \| Cola fin. \| Cumbr… | bé (be2) / Bí (Bi2) / mī … |
| 20 | **我** | 6 | 1600–1730 | [番音: 遥綿也] (v12 p22) | Gôa (p45) | Gôa. (p54) | gua [＼] (p29) | Gua : ngou (p1135/f.1097) | — | gua (v1 p351) | — | Yo : \| n. yo \| de mi | góa (gua2) / goán (guan2)… |
| 21 | **行** | 6 | 1600–1730 | [番音: 拔斜] (v12 p21) | Qũa. (p68) | Qŭia. (p78) | kia [─ + ⁿ] (p27) | guiẫ, (p97/f.68) | — | quia (v1 p347) | — | andar, caminar a pie. \| Columbez… | Hâng (Hang5) / Hêng (Hing… |
| 22 | **鏡** | 6 | 1600–1730 | [番音: 提[墨迹不明]墜世] (v13 p109) | Quíă. (p56) | Quíă. (p66) | kia [∧ + ⁿ] (p27) | cuang [疑:cuan] (p77/f.48) | — | quia (v1 p347) | — | Albaua. [疑:Albava] \| Espejo. \| s… | Kèng (King3) / kiàⁿ (kian… |
| 23 | **人** | 6 | 1604–1730 | — | Lang. (p41) | Lang. (p50) | lang [─] (p28) | lang: xin moony [疑:moony/muny]. (p56… | lāng (T211 p8) | Lang (v1 p350) | — | Hombre. m. \| ruïn hombre, baxo-（… | chhin (tshin1) / Jîn (Jin… |
| 24 | **子** | 6 | 1600–1700 | [番音: 希士] (v12 p22) | Quia. (p42) | Quia. (p52) | kia [∨ + ⁿ] (p27) | chŷ̃ (p178/f.149) | già^n : chù (B06 p17) | — | — | Bola. \| Fruta. \| grano de qualqu… | á (a2) / chí (tsi2) / jí … |
| 25 | **今** | 5 | 1600–1838 | [番音: 倭而] (v12 p23) | Ta. (p86) | Ta. (p96) | — | Tǎ (p58/f.29) | — | — | tⁿa (p62) | Agora - \| agora \| Agora. | Kim (Kim1) / kin (kin1) |
| 26 | **南** | 5 | 1600–1838 | [番音: 述] (v12 p23) | Lam. (p130) | Lam. (p140) | — | lam. (p1000/f.481) | — | — | lâm (p43) | m. S wr. estrella. (行首有塗劃) \| Vie… | Lâm (Lam5) / lân (lan5) |
| 27 | **好** | 5 | 1600–1838 | [番音: 梅落] (v12 p21) | — | — | ho [＼] (p30) | hỗ. (p87) | — | ho (v1 p350) | hó (p33) | (Amar.) \| Bueno universalmente \|… | hàuⁿ (haunn3) / hó (ho2) … |
| 28 | **有** | 5 | 1600–1838 | [番音: 陳里] (v12 p21) | U. (p66) | u. (p76) | — | Têng (p408/f.374) | — | — | wōo (p70) | Duro, debido, macizo \| fofa coss… | Iú (Iu2) / Iū (Iu7) / ū (… |
| 29 | **橋** | 5 | 1600–1838 | [番音: 奔陳] (v12 p23) | Quió (p5) | Quió (p12) | — | quio. (p858/f.820) | — | — | këô (p37) | Puente \| Puente. \| cf. Sp. puent… | Kiâu (Kiau5) / kiô (kio5) |
| 30 | **白** | 5 | 1600–1838 | [番音: 麻地高] (v12 p14) | Pe. (p46) | Pe. (p56) | — | pe: peg. (p175/f.146) | — | — | pèy·h (p49) | Blanco. \| Quicio~ \| cf. Sp. blan… | bat (bat4) / pe̍h (peh8) … |
| 31 | **皮** | 5 | 1600–1838 | [番音: 葵罗] (v13 p42) | P.hue (p41) | P.hue. (p50) | — | pūē. (p238/f.209) | — | — | p’höêy (p50) | (cascara) [疑:cascara/caxcara] \| … | pî (pi5) / phê (phe5) / P… |
| 32 | **補 (补)** | 5 | 1600–1838 | [番音: 苍巴] (v12 p14) | Pou. (p66) | Pou. (p76) | — | pou. (p719/f.685) | — | — | pó· (p51) | Nutrimento \| Remendar ~ \| Remend… | Pó͘ (Poo2) |
| 33 | **賒** | 5 | 1600–1838 | [番音: 非鴉] (v12 p21) | Sia. (p74) | Sia. (p84) | — | siâ (p486/f.452) | — | — | sëa (p53) | Fiar, para el fiado. \| Fiar. \| c… | — |
| 34 | **送** | 5 | 1600–1838 | [番音: 界尼就誰里] (v12 p21) | Song. (p70) | Sang (p80) | — | sâng. (p46/f.17) | — | — | sàng (p52) | acompañar — \| enviar, ofreciendo… | sàng (sang3) / Sòng (Song… |
| 35 | **霜** | 5 | 1600–1838 | [番音: 年挨礼] (v13 p23) | Sňg. (p20) | Sňg. (p28) | — | chng [疑:chng/chng] (p410/f.376) | — | — | suⁿᵍ (p56) | * Elada costa. \| manchar~ \| yelo… | sng (sng1) / Song (Song1) |
| 36 | **馬** | 5 | 1600–1838 | [番音: 緬甲] (v12 p17) | Bee. (p12) | Bee. (p20) | — | be. se. (p197/f.168) | — | — | béy· (p26) | Caballo. \| Cavallo. \| cf. Sp. va… | bé (be2) / Má (Ma2) |
| 37 | **後日** | 5 | 1600–1838 | [番音: 拔斜扁仔朥] (v12 p22) | Au tzít. (p86) | Au tzít. (p96) | — | aû xī. (p372/f.343) | — | — | āou-jít (p24) | Despues de mañana. \| Pasado maña… | āu-ji̍t |
| 38 | **清氣** | 5 | 1600–1838 | [番音: 落龍醫齒足 具朝] (v13 p131) | Cheng ghí (p78) | Cheng ghí. (p88) | — | chēng quŷ (p613/f.579) | — | — | c'heng-k'hè (p39) | limpio, cosa limpia ~ \| Limpio. … | chheng-khì |
| 39 | **白賊** | 5 | 1600–1838 | [番音: 民知踏] (v12 p22) | Pee chat (p78) | Pee chat. (p88) | — | pě chǎr. (p661/f.627) | — | — | pĕy·h-c'hàt (p28) | mentir~ \| Mentir. \| Mentir, | pe̍h-chha̍t |
| 40 | **皇帝** | 5 | 1600–1838 | [番音: 勞] (v13 p95) | — | — | hong tei [─ ; ∨] (p35) | hong rey. (p917/f.879) | — | hong tey (v1 p354) | hông-tày (p34) | rey. \| Rey \| rex | Hông-tè |
| 41 | **目鏡** | 5 | 1600–1838 | [番音: 安多士] (v12 p14) | Vac quia (p56) | Vac quia. (p66) | — | Bag gūià, (p108/f.79) | — | — | bàk-këⁿà (p37) | A X ojos - \| Antojos. \| cf. Sp. … | ba̍k-kiàⁿ |
| 42 | **道理** | 5 | 1600–1838 | [番音: 朥笋] (v12 p20) | — | — | tò lỳ [to: ＼; ly: ＼] (p81) | to lí (p97/f.68) | tǒ lý (T211 p6) | — | tō-lé (p44) | de la racon - \| Doctrina, razong… | tō-lí |
| 43 | **粒** | 5 | 1604–1838 | — | Díab. (p33) | Diab. (p42) | lîag [liag: ＼+│] (p73) | liap (p524/f.490) | — | — | lëùp (p45) | Grano, grano de Albellos. \| pepi… | lia̍p (liap8) / Li̍p (Lip… |
| 44 | **蛤** | 5 | 1604–1838 | — | Cap. (p16) | Cap (p24) | — | càp (p740/f.706) | — | cab (v1 p350) | kap (p36) | ostion. \| Almeja \| Almeja. | Kap (Kap4) |
| 45 | **寫字** | 5 | 1604–1838 | — | Sa tzí. (p84) | +Sa tzí. (p94) | sia xi [＼ ; ─] (p38) | — | — | siayi (v1 p358) | sëá-jē (p35) | el escriuir \| escreuir \| escreui | siá-jī |
| 46 | **銅線** | 5 | 1604–1838 | — | Tang sŭa (p26) | Tang sŭa (p36) | — | tâng goā̃ (p564/f.530) | tāng sòa^n (B06 p18) | — | tâng-söⁿà (p56) | hilo de cobre delgado. \| hilo de… | tâng-sòaⁿ / tâng-sòa |
| 47 | **個 (个)** | 5 | 1620–1838 | — | — | — | gue [＼] (p39) | Gē (p340/f.311) | gě (T211 p8) | gue / ge (v1 p349) | ây (p24) | De: Genitivo de posesion \| rebol… | Kò (Ko3) |
| 48 | **天** | 5 | 1600–1730 | [番音: 西朥] (v12 p23) | Thĩ. (p20) | Thĩ. (p28) | — | Ty: Tiēn. (p253/f.224) | — | ti (v1 p368) | — | Cielo \| Cielo. \| rostro alegre-[… | phian (phian1) / phin (ph… |
| 49 | **牀 (床)** | 5 | 1600–1730 | [番音: 甘馬] (v12 p18) | Chũ. (p22) | Chŭ. (p32) | — | chū̃ng (p212/f.183) | — | chung (v1 p348) | — | Cama : oz amigo \| Farima. \| Cama… | chhn̂g (tshng5) / Chhông … |
| 50 | **當** | 5 | 1600–1730 | [番音: 孟連踏] (v12 p21) | Tñg. (p68) | Tñg (p78) | — | Tong. (p58/f.29) | — | tung (v1 p348) | — | agora - \| apretar con maci. [疑:m… | tàng (tang3) / tǹg (tng3)… |
| 51 | **青** | 5 | 1600–1730 | [番音: 亜如] (v12 p17) | Chẽe. (p46) | Chĕe. (p56) | — | che. (p157/f.128) | — | chi (v1 p348) | — | (azul) \| Verde claro. \| cf. Sp. … | Chheng (Tshing1) / chhiⁿ … |
| 52 | **今年** | 5 | 1600–1730 | [番音: 亜其安牛] (v12 p22) | Quím ni. (p86) | Quín ní. (p96) | — | quín nỹ (p470/f.436) | — | ki ni (v1 p355) | — | este año. \| Este año. / Ogaño. \|… | kin-nî |
| 53 | **一** | 5 | 1604–1730 | — | Chít / cheg. (p52) | Chít / cheg. (p62) | chît [chit: ＼+│] (p56) | it. (p359/f.330) | — | It (v1 p366) | — | Primero, el primero - \| tan, tan… | chi̍t (tsit8) / It (It4) |
| 54 | **乞** | 5 | 1604–1730 | — | Qhit. (p68) | Qhít. (p78) | kit [∧ + │ + ᶜ] (p39) | quis [残] (p335/f.306) | — | kit (v1 p350) | — | Dar. [残] \| Para, Iatiuo. \| pedir | At (At4) / Khit (Khit4) |
| 55 | **五** | 5 | 1604–1730 | — | Gou. (p52) | Gou. (p62) | gòu [gou: ＼] (p56) | gǒu: ngǒu: pram. (p256/f.227) | — | gou (v1 p366) | — | Cinco. \| 5 \| 5. | gō͘ (goo7) / Ngó͘ (Ngoo2) |
| 56 | **客** | 5 | 1604–1730 | — | Qhìe Lang. (p42) | Qhiè lang. (p52) | ke [∧ + │ + ¨ + ᶜ] (p27) | que (p270/f.241) | — | te (v1 p347) | — | Conbidado. \| Guesped - \| mercade… | kheh (kheh4) / Khek (Khik… |
| 57 | **是** | 5 | 1604–1730 | — | Si. (p74) | Sí. (p84) | sy [∨] (p34) | sī sy. (p139) | — | si (v1 p354) | — | asi es ciertamtṽ. \| Est: suge fu… | chī (tsi7) / Sī (Si7) / t… |
| 58 | **盡 (尽)** | 5 | 1604–1730 | — | Chin. (p74) | Chin. (p84) | — | chin Lat (p281/f.252) | chîn (T211 p10) | chin (v1 p353) | — | Con todos juntos y fuercas. [疑:j… | [chīn\|Chīn] ([tsin7\|Tsin7… |
| 59 | **船** | 5 | 1604–1730 | — | Chun. (p24) | Chun. (p34) | chun [─] (p26) | chūn. (p696/f.662) | — | chun (v1 p344) | — | nauio \| Navio. \| nauigium (2nd t… | Soân (Suan5) / sūn (sun7)… |
| 60 | **間** | 5 | 1604–1730 | — | Tham. (p22) | Tham. (p32) | kéng [keng: ／] (p80) | cûm. (p115) | — | cam (v1 p366) | — | Aposentada los mugeres. q. han r… | êng (ing5) / Hân (Han5) /… |
| 61 | **山** | 5 | 1600–1716 | [番音: 文池] (v12 p23) | Suã. (p20) | Suă. (p28) | — | soâ: sán. (p679/f.645) | zòaⁿ (T211 p7) | — | — | Monte. \| Monte \| cf. Sp. monte | sam (sam1) / San (San1) /… |
| 62 | **食** | 5 | 1600–1716 | [番音: 居綿] (v12 p21) | Chíá (p41) | Chíá. (p50) | — | chià (p171/f.142) | chiǎ (T211 p9) | — | — | beber. \| Comer. \| Eclipse. | chia̍h (tsiah8) / Si̍t (S… |
| 63 | **痛** | 5 | 1600–1700 | [番音: 嗎罗] (v12 p21) | Thiá. (p72) | Thiá. (p82) | — | tia (p275/f.246) | tià^2 (B06 p14) | — | — | compadecerse, dolerse [疑:dolerse… | thàng (thang3) / thiàⁿ (t… |
| 64 | **紅** | 5 | 1600–1700 | [番音: 高罗朥四] (v12 p14) | Ang. (p46) | Ang. (p56) | — | āng : hōng (p269/f.240) | ăng hōng (B06 p11) | — | — | Color colorado, del rostro bueno… | âng (ang5) / Hông (Hong5) |
| 65 | **肝** | 5 | 1600–1700 | [番音: 非廣] (v13 p99) | Cŏá (p38) | Cŏá. (p48) | — | cuà (p561/f.527) | cùa (B06 p17) | — | — | Higado. \| Higado | Kan (Kan1) / koaⁿ (kuann1) |
| 66 | **臭** | 5 | 1600–1700 | [番音: 靴正音醯里] (v12 p21) | Chau. (p132) | Chau. (p142) | — | châu (p553/f.519) | chau (B06 p16) | — | — | Hedor, heder~ \| (sordo) (圈选) \| H… | àu (au3) / chhàu (tshau3)… |
| 67 | **近** | 5 | 1600–1700 | [番音: 西螺咬] (v12 p21) | Quin. (p68) | Quin. (p78) | — | līm quīn. (p246/f.217) | gìn (B06 p15) | — | — | cerca \| concluir algo. \| Cerca. | Kīn (Kin7) / Kūn (Kun7) |
| 68 | **飽** | 5 | 1600–1700 | [番音: 哮落] (v13 p39) | Pa. (p41) | Pa. (p50) | — | pá (p67/f.38) | Pà + (B05 p6) | — | — | Ahitarse \| Harto, hartarse. \| Re… | pá (pa2) / Páu (Pau2) |
| 69 | **黃 (黄)** | 5 | 1600–1700 | [番音: 麼離仔] (v12 p14) | Uĩ. (p46) | uí. (p56) | — | ǔy (p89) | hōng (B06 p11) | — | — | amarillo [残] obscuro - / Amarill… | hn̂g (hng5) / Hông (Hong5… |
| 70 | **留宿** | 5 | 1600–1700 | [番音: 夫乙替亚] (v13 p133) | Lau hia (p126) | Lau sua (p136) | — | laū Żòa. (p573/f.539) | lāu soà (B06 p20) | — | — | hospedarⁿ \| Ospedar. \| ospedar. | *(逐字)* lâu-siok |
| 71 | **剪** | 5 | 1600–1679 | [番音: 居驴踏] (v12 p21) | Chiem (p64) | Chien. (p74) | — | chièn. (p56/f.27) | Chièn + (B05 p4) | — | — | afeitar con tixeras \| Cortar con… | Chián (Tsian2) / tsoán (t… |
| 72 | **吞** | 5 | 1600–1679 | [番音: 美意[墨迹不明]] (v13 p103) | Thum (p112) | Thun. (p122) | — | 縕 (p931) | túnᶜ lān (B05 p10) | — | — | ruid, bestia, nosabe nada. \| suf… | Thian (Thian1) / Thun (Th… |
| 73 | **湯** | 5 | 1600–1679 | [番音: □□] (v13 p90) | T.hŭ (p7) | T.hũ (p14) | — | thn̄g (p64) | Tǔngᶜ (B05 p5) | — | — | agua caliente para pelar \| caldo… | Siong (Siong1) / Tōng (To… |
| 74 | **肉** | 5 | 1600–1679 | [番音: 加尼] (v12 p17) | Ba. (p41) | Ba. (p50) | — | Bá. lach. (p229/f.200) | bā (B05 p8) | — | — | Carne. \| Substancia grssa: via: … | bah (bah4) / he̍k (hik8) … |
| 75 | **分** | 5 | 1600–1626 | [番音: 巴朥知八知] (v12 p21) | Hun. (p54) | Hun. (p64) | hún [hun: ／] (p82) | Bun. (p112) | — | — | — | apartar, partir \| com bidar repa… | būn (bun7) / hn̄g (hng7) … |
| 76 | **口** | 5 | 1600–1626 | [番音: 廿九咬] (v12 p18) | Chuí. (p37) | Chuí. (p46) | chǔiᶜ [chui: ∨+ᶜ] (p71) | chūy: cōú: cāú. mat. (p176/f.147) | — | — | — | Boca. \| Boca qualquiera \| resoll… | chháu (tshau2) / chhùi (t… |
| 77 | **多** | 5 | 1600–1626 | [番音: 單陳毛就] (v12 p21) | Chei. (p62) | Chei. (p72) | chei [∧] (p33) | bǒ cheỹ. (p684/f.650) | — | — | — | Mucho, mucha cosa -x. \| muchos \|… | To (To1) / tsōe (tsue7) |
| 78 | **扇** | 5 | 1600–1626 | [番音: 亜班罗] (v12 p18) | Si. (p24) | Sí. (p34) | sỳⁿ [sy: ＼+ⁿ] (p76) | sỹ. (p858/f.820) | — | — | — | Puerta, numeral ~ \| Ventana, num… | sìⁿ (sinn3) / Siàn (Sian3) |
| 79 | **春** | 5 | 1600–1626 | [番音: 迷唯朥] (v12 p23) | Chun. (p130) | Chun. (p140) | chun [／ + ᶜ] (p26) | chǔn (p370/f.341) | — | — | — | Desperecarse \| estender. com alc… | Chhun (Tshun1) / Chhún (T… |
| 80 | **無** | 5 | 1600–1626 | [番音: 郎陳里] (v12 p21) | Bo. (p66) | Bo. (p76) | bō [bo: ─] (p50) | bō (p705/f.671) | — | — | — | no auer ~ \| no temer \| no import… | bô (bo5) / Bû (Bu5) / Kì … |
| 81 | **石** | 5 | 1600–1626 | [番音: 別朥] (v12 p23) | Chío (p20) | Chio. (p28) | chio [chio:│＼] (p89) | chioô (p805/f.767) | — | — | — | Piedra \| es diez tau \| Piedra Pe… | chio̍h (tsioh8) / Se̍k (S… |
| 82 | **身** | 5 | 1600–1626 | [番音: 賭罗誅] (v12 p18) | Sin (p38) | Sin. (p48) | sýn [syn: ／] (p78) | Sín (chiān.) (p325/f.296) | — | — | — | Cuerpo. \| cuerpo \| Cuerpo | seng (sing1) / sian (sian… |
| 83 | **鎖** | 5 | 1600–1626 | [番音: 之勝] (v13 p94) | So. (p3) | So. (p10) | keng [∨ + nn] (p27) | sò. (p203/f.174) | — | — | — | cadena qualquiera \| Candado. \| L… | Só (So2) |
| 84 | **頭 (头)** | 5 | 1600–1626 | [番音: 甲微廿] (v12 p18) | Thau (p37) | Thau. (p46) | tāuᶜ [tau: ─+ᶜ] (p78) | taū: dy (p198/f.169) | — | — | — | Cabeca. \| cumbre, alto, a cabeça… | chháu (tshau2) / thâu (th… |
| 85 | **骨** | 5 | 1600–1626 | [番音: 干頁了] (v13 p99) | Cut. (p41) | Cut. (p50) | cur [∧ + │] (p27) | cûr. (p530/f.496) | — | — | — | Guesso. \| Simiente del hombre- \|… | Kut (Kut4) |
| 86 | **三十** | 5 | 1600–1626 | [番音: 直連踏] (v12 p17) | Çachap. (p52) | Ça chap. (p62) | sáⁿ châp [sa: ／+ⁿ; chap: ＼+│] (p57) | sã chap (p1060/f.1022) | — | — | — | treinta~ \| 30 \| 30. fin de la lu… | *(逐字)* saⁿ-si̍p |
| 87 | **八十** | 5 | 1600–1626 | [番音: 倭真踏] (v12 p17) | Pe chap. (p52) | Pe chap. (p62) | pê châp [pe: ∧+│; chap: ＼+│] (p60) | pe chāp. (p728/f.694) | — | — | — | ochenta ~ \| 80 \| 80. | *(逐字)* pat-si̍p |
| 88 | **六十** | 5 | 1600–1626 | [番音: 安仙踏] (v12 p17) | Lac chap. (p52) | Lac chap. (p62) | lâc châp [lac: ＼+│; chap: ＼+│] (p59) | lag chap (p971) | — | — | — | Serenta. \| 60 \| 60. | *(逐字)* la̍k-si̍p |
| 89 | **相打** | 5 | 1600–1626 | [番音: 早尼惹] (v12 p19) | Sío pha (p126) | Sío pha. (p136) | sío pàᶜ [sio: ／; pa: ＼+ᶜ] (p43) | sió pa (p340/f.311) | — | — | — | Dar se, pegarse. \| pelear, darse… | *(逐字)* saⁿ-phah |
| 90 | **老人** | 4 | 1600–1838 | [番音: 亢而律] (v13 p95) | — | — | — | lo xin: lau lang: (p896/f.858) | lǎu lāng (T211 p4) | — | lāou-lâng (p43) | Regidores- \| Viejo - \| elders | lāu-lâng |
| 91 | **剩** | 4 | 1604–1838 | — | U sin. (p64) | usin. (p74) | — | sīn [疑:尾鼻化小钩/装饰笔] (p979/f.941) | — | — | c'hun (p30) | Sobrar - \| tener vientre~ \| Sobr… | Sēng (Sing7) / sīn (sin7) |
| 92 | **坑** | 4 | 1604–1838 | — | Qhee. (p11) | Qhee. (p18) | — | que (p1070/f.576 [疑:516]) | — | — | k'hey·ⁿᵍ (p39) | Valle ~ \| Salto de agua. \| Salto… | Kheng (Khing1) / khiⁿ (kh… |
| 93 | **堆** | 4 | 1604–1838 | — | Tui. (p11) | Tuí (p18) | — | tuy, (p95/f.66) | — | — | tuy (p69) | Amontonar. q. juntar. \| Monta~ t… | Tôe (Tue5) / tu (tu1) / T… |
| 94 | **學** | 4 | 1604–1838 | — | O (p74) | O. (p84) | — | hǎg o [疑:小o/墨点] (p117) | — | — | òh (p47) | Aprender. g. ymitar. \| aprender,… | Ha̍k (Hak8) / o̍h (oh8) |
| 95 | **熱 (热)** | 4 | 1604–1838 | — | Tziet. (p9) | Tziet (p16) | — | xiēr. (p209/f.180) | — | — | jwăh (p35) | calentarse, o cosa caliente como… | Jia̍t (Jiat8) |
| 96 | **瓜** | 4 | 1604–1838 | — | Sícue. (p29) | SíCue. (p38) | — | cuá ppou. (p207/f.178) | — | — | kwa (p42) | Calabaça \| Melon \| San dǎ | Koa (Kua1) / koe (kue1) |
| 97 | **秤** | 4 | 1604–1838 | — | Chin. (p24) | Chin. (p34) | — | chin (p797/f.759) | — | — | c'hìn (p29) | Pesar con romana \| Romana- \| Un … | Chhèng (Tshing3) / chhìn … |
| 98 | **箱** | 4 | 1604–1838 | — | Sìò. (p22) | Sìò. (p32) | — | siõ. (p206/f.177) | — | — | sëo·ⁿᵍ (p54) | Caja. \| Manojo de cualquiera cos… | Siong (Siong1) / siuⁿ (si… |
| 99 | **米** | 4 | 1604–1838 | — | Bí. (p33) | Bi. (p42) | — | bì. (p133/f.104) | — | — | bé (p26) | Arróz limpio \| Bigas. \| rice. | Bí (Bi2) / jī (ji7) |
| 100 | **草** | 4 | 1604–1838 | — | Chau (p29) | Chau. (p38) | — | châū (p240/f.211) | — | — | c'háou (p27) | Ca cate. \| Yerva \| Yerva. | chháu (tshau2) / Chhó (Ts… |

