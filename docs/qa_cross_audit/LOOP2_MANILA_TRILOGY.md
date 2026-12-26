# Wave 7 Loop 2: Manila Pedro de Vera Trilogy Cross-Audit Report

Zero-visual-token phonetic transliteration cluster and hapax/1-off variant audit across the three Manila woodblock imprints:
- **1593 Shilu** (`18_BNE_R33396`): 164 pages, 24,699 CJK chars
- **1606 Bianlan** (`21_ONB_Sin282A_131DA152`): 559 pages, 67,086 CJK chars
- **1607 Gewu** (`B02_ONB_101F7281`): 677 pages, 118,462 CJK chars
- **Global CJK inventory**: 3,368 unique chars, 672 hapax legomena (4 in CJK Ext-A/B+)

## Cross-Work Phonetic Transliteration Cluster Matrix
| Cluster | Etymon | Category | Total | 1593 Shilu | 1606 Bianlan | 1607 Gewu | Top Forms |
|---|---|---|---:|---:|---:|---:|---|
| `DIOS` | Dios | religious | 1662 | 1 | 901 | 760 | 僚氏(1661), 礼音氏(1) |
| `JESU` | Jesús / Jesú | religious | 668 | 3 | 302 | 363 | 西士(486), 西士氏(182) |
| `SANTO_SANTA` | Santo / Santa | religious | 341 | 0 | 229 | 112 | 山礁(181), 山厨(137), 山道(23) |
| `SANTA_MARIA` | Santa María / María | religious | 214 | 0 | 169 | 45 | 山礁媽厘啞(37), 媽厘唖(37), 山礁媽尼啞(33), 媽厘啞(32) |
| `PERSONA` | Persona | religious | 144 | 0 | 1 | 143 | 别孫(100), 別孫(43), 別孫那(1) |
| `GRACIA` | Gracia | religious | 107 | 0 | 97 | 10 | 呀膀舍(92), 呀勝舍(9), 牙膀舍(5), 牙勝舍(1) |
| `PADRE` | Padre | religious | 103 | 0 | 85 | 18 | 巴礼(103) |
| `CRISTO` | Cristo | religious | 43 | 0 | 24 | 19 | 奇厘实道(24), 奇尼实道(19) |
| `IGLESIA` | Iglesia | religious | 38 | 0 | 8 | 30 | 益礼社(38) |
| `SACRAMENTO` | Sacramento | religious | 34 | 0 | 23 | 11 | 沙交覧民厨(17), 沙膠覽民厨(6), 沙膠覧民厨(4), 沙交覧民(3) |
| `ROMA` | Roma | geographic | 31 | 0 | 2 | 29 | 罗瑪(14), 羅瑪(14), 罗馬(3) |
| `AMEN` | Amén | religious | 22 | 0 | 21 | 1 | 啞民(17), 唖民(5) |
| `ESPIRITU_SANTO` | Espíritu Santo | religious | 20 | 0 | 2 | 18 | 挨氏卑兀厨山道(10), 挨氏卑元厨(3), 挨氏卑兀除山道(2), 挨氏卑兀厨(2) |
| `EUROPA_ESPANA` | Europa / España / Judea | geographic | 10 | 1 | 4 | 5 | 如大(6), 如太(3), 猶太(1) |
| `CASTILLA_FRANKS` | Castilla / Francos (Spaniards) | geographic | 9 | 6 | 0 | 3 | 佛郎機(6), 佛郎国(2), 佛郎人(1) |
| `SAN_GABRIEL` | San Gabriel | religious | 3 | 0 | 3 | 0 | 山呀膀𤼭降(1), 山呀膀滅降(1), 山呀膀滅奉(1) |
| `ANGEL` | Ángel | religious | 3 | 0 | 1 | 2 | 安歇(3) |
| `MANILA_LUZON` | Manila / Luzón | geographic | 3 | 1 | 0 | 2 | 呂宋(2), 吕宋(1) |

## Top 25 Suspicious 1-Off Phonetic Variants (Wave 8 Crop Verification Queue)
Variants differing by exactly 1 character from a high-frequency (≥5×) multi-character loanword anchor across the trilogy:
| # | Score | Cluster | Anchor → Variant | Count | Diff | Work / Page / Folio | Context Snippet |
|---:|---:|---|---|---:|---|---|---|
| 1 | 3.25 | `SACRAMENTO` | `沙膠覽民厨` → **`沙膠覓民厨`** | 1 | pos 2: '覽' -> '覓' (global_freq=1) | 1607_Gewu p.631 (301b (309')) | `果受浄水微妙沙膠覓民厨及見山敝罗并` |
| 2 | 2.95 | `SANTA_MARIA` | `山礁媽厘啞` → **`山碓媽厘啞`** | 1 | pos 1: '礁' -> '碓' (global_freq=11) | 1606_Bianlan p.21 (下一百三十（右下铅笔6）) | `登天堂受福啞山碓媽厘啞汝乃亦寺恩人` |
| 3 | 2.85 | `SANTA_MARIA` | `山礁媽厘唖` → **`山碓媽厘唖`** | 2 | pos 1: '礁' -> '碓' (global_freq=11) | 1606_Bianlan p.134 (下七十四（左下铅笔62)）) | `僚氏相合又託山碓媽厘唖及众山厨氏與` |
| 4 | 2.75 | `GRACIA` | `呀膀舍` → **`呀膀𤼭`** | 1 | pos 2: '舍' -> '𤼭' (global_freq=1) | 1606_Bianlan p.36 (下一百廿三a (pencil 13v)) | `最謹細天人山呀膀𤼭降下典汝报喜` |
| 5 | 2.75 | `MANILA_LUZON` | `民希蠟` → **`民希版`** | 1 | pos 2: '蠟' -> '版' (global_freq=4) | 1593_Shilu p.16 (卷首頁／章之一葉一正面（一a）) | `尚王國王始就民希版框左外牌記行` |
| 6 | 2.55 | `SANTA_MARIA` | `山礁媽尼啞` → **`仙礁媽尼啞`** | 2 | pos 0: '山' -> '仙' (global_freq=3) | 1607_Gewu p.422 (205r (乙百九十七)) | `真人之本性乃仙礁媽尼啞微里矧生之有` |
| 7 | 2.45 | `ESPIRITU_SANTO` | `挨氏卑兀厨山道` → **`挨氏卑兀厨山厨`** | 1 | pos 6: '道' -> '厨' (global_freq=288) | 1607_Gewu p.510 (249r (woodblock 二百四十一)) | `又此本頭僚氏挨氏卑兀厨山厨亦賜彼众唖褒` |
| 8 | 2.45 | `SANTA_MARIA` | `山礁媽厘啞` → **`山礁媽厘即`** | 1 | pos 4: '啞' -> '即' (global_freq=82) | 1606_Bianlan p.477 (上卅一 (234r)) | `無物可加帶念山礁媽厘即美理矧貞潔照` |
| 9 | 2.45 | `SANTA_MARIA` | `山礁媽厘啞` → **`山礁媽兀啞`** | 1 | pos 3: '厘' -> '兀' (global_freq=320) | 1606_Bianlan p.540 (目錄 (265))) | `又教人尊敬山礁媽兀啞道理又教人黄` |
| 10 | 2.45 | `SANTA_MARIA` | `山礁媽尼唖` → **`山礁媽里唖`** | 1 | pos 3: '尼' -> '里' (global_freq=97) | 1606_Bianlan p.126 (下七十八（左下铅笔58)）) | `汝所求之言唖山礁媽里唖僚氏聖母汝極` |
| 11 | 2.45 | `SANTA_MARIA` | `山礁媽尼唖` → **`山礁媽石唖`** | 1 | pos 3: '尼' -> '石' (global_freq=91) | 1607_Gewu p.16 (序2a (二 / 2)) | `我伏郎人称曰山礁媽石唖甚尊敬他汝等` |
| 12 | 2.45 | `SACRAMENTO` | `沙膠覧民厨` → **`沙膠覧民除`** | 1 | pos 4: '厨' -> '除' (global_freq=38) | 1606_Bianlan p.505 (上十七（右下铅笔248）) | `守此事知是冒沙膠覧民除之呀膀舍藏於` |
| 13 | 2.45 | `JESU` | `西士氏` → **`西士迆`** | 1 | pos 2: '氏' -> '迆' (global_freq=1) | 1607_Gewu p.471 (f.221v (pencil 229v)) | `咱本頭西士將西士迆往於西呂沙陵` |
| 14 | 2.45 | `JESU` | `西士氏` → **`西士唾`** | 1 | pos 2: '氏' -> '唾' (global_freq=6) | 1607_Gewu p.472 (f.222r (二百二十二 / pencil 230r)) | `殺彼時兵人將西士唾面打嘴凌辱及` |
| 15 | 2.45 | `GRACIA` | `呀膀舍` → **`呀澇舍`** | 1 | pos 1: '膀' -> '澇' (global_freq=1) | 1606_Bianlan p.20 (下一百卅一（左下铅笔5)）) | `求人情賜我有呀澇舍能為好事死后` |
| 16 | 2.45 | `CASTILLA_FRANKS` | `干絲蠟` → **`干系蠟`** | 1 | pos 1: '絲' -> '系' (global_freq=6) | 1607_Gewu p.417 (202v) | `有受玷男人我干系蠟人名之曰微里` |
| 17 | 2.35 | `SANTA_MARIA` | `山礁媽厘啞` → **`山礁麻厘啞`** | 2 | pos 2: '媽' -> '麻' (global_freq=24) | 1606_Bianlan p.185 (下四十八 (88r)) | `山礁麻厘啞我感謝汝與山` |
| 18 | 2.25 | `JESU` | `西士氏` → **`西士聖`** | 1 | pos 2: '氏' -> '聖' (global_freq=99) | 1593_Shilu p.21 (章之一・第三葉背面（鉛筆68）) | `教而私譏議於西士聖道夫` |
| 19 | 2.25 | `JESU` | `西士氏` → **`西啞氏`** | 1 | pos 1: '士' -> '啞' (global_freq=353) | 1606_Bianlan p.401 (上六十九b) | `知道者名曰阿西啞氏嘗言人若忍心` |
| 20 | 2.25 | `CASTILLA_FRANKS` | `干絲蠟` → **`干施蠟`** | 1 | pos 1: '絲' -> '施' (global_freq=91) | 1607_Gewu p.122 (f.47r (四十七 / pencil 55r)) | `可得而稱惟貢干施蠟稱之僚氏以是` |
| 21 | 2.2 | `CRISTO` | `奇厘实道` → **`奇厘实典`** | 1 | pos 3: '道' -> '典' (global_freq=195) | 1606_Bianlan p.173 (下五十四（右下铅笔82）) | `力看顧天下众奇厘实典儒汝名為最好` |
| 22 | 2.05 | `ESPIRITU_SANTO` | `挨氏卑兀厨山道` → **`挨氏卑兀除山道`** | 2 | pos 4: '厨' -> '除' (global_freq=38) | 1606_Bianlan p.21 (下一百三十（右下铅笔6）) | `父僚氏子僚氏挨氏卑兀除山道封汝為太后賜` |
| 23 | 2.05 | `ESPIRITU_SANTO` | `挨氏卑尼厨` → **`一氏卑尼厨`** | 2 | pos 0: '挨' -> '一' (global_freq=1965) | 1607_Gewu p.615 (二百九十三v (pencil 301')) | `孫仔名父子并一氏卑尼厨山道雖三別孫` |
| 24 | 2.05 | `JESU` | `西士氏` → **`西士部`** | 2 | pos 2: '氏' -> '部' (global_freq=5) | 1607_Gewu p.524 (256r (woodblock 二百四十八)) | `西士部兀实道曰我等` |
| 25 | 1.95 | `JESU` | `西士氏` → **`西二氏`** | 1 | pos 1: '士' -> '二' (global_freq=597) | 1606_Bianlan p.20 (下一百卅一（左下铅笔5)）) | `敖罗里呀啞民西二氏` |

## Sample Hapax Rare Extension Glyphs (CJK Ext-A / Ext-B+)
| Char | Codepoint | Block | Work | Page | Folio |
|---|---|---|---|---:|---|
| 𠵸 | `U+20D78` | CJK_Ext_B_plus | 1593_Shilu | p.16 | 卷首頁／章之一葉一正面（一a） |
| 𤼭 | `U+24F2D` | CJK_Ext_B_plus | 1606_Bianlan | p.36 | 下一百廿三a (pencil 13v) |
| 𠽋 | `U+20F4B` | CJK_Ext_B_plus | 1606_Bianlan | p.129 | 下七十六（右下铅笔60） |
| 𥆁 | `U+25181` | CJK_Ext_B_plus | 1606_Bianlan | p.360 | 上九十a (pencil 175v) |
