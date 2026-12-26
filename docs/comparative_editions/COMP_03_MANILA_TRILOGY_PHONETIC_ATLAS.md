# COMP_03: Manila Pedro de Vera Trilogy (1593–1607) Phonetic Transliteration & Terminology Atlas

**Edition Architecture:** Non-destructive diplomatic base + Wave 8 high-resolution visual overlay (`docs/qa_cross_audit/wave8_overlay_patches.jsonl`, all 55 trilogy patches integrated, including 3 restored rightmost gutter columns in 1606 *Bianlan* and 13 phonetic/unclear recoveries). Complete per-occurrence folio citations are stored in `COMP_03_MANILA_TRILOGY_PHONETIC_ATLAS.json`.

## 1. Trilogy Corpus & Wave 8 Overlay Summary

| Work | `source_id` | Pages | Curated CJK Chars | W8 Patches | `CORRECTED` | `VERIFIED_VARIANT` | `VERIFIED_ILLEGIBLE` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **1593_Shilu** (《無極天主正教真傳實錄》 (Juan Cobo, Manila 1593)) | `18_BNE_R33396` | 164 | 24,308 | 12 | 3 | 5 | 4 |
| **1606_Bianlan** (《新刊僚氏正教便覽》 (Domingo de Nieva, Manila 1606)) | `21_ONB_Sin282A_131DA152` | 559 | 67,089 | 24 | 9 | 10 | 5 |
| **1607_Gewu** (《新刊格物窮理便覽》 (Tomás Mayor / Nieva, Manila 1607)) | `B02_ONB_101F7281` | 677 | 118,439 | 19 | 4 | 12 | 3 |
| **Total** | **3 Manila Woodblocks** | **1,400** | **209,836** | **55** | **16** | **27** | **12** |

- **Total Atlas Clusters:** 32 (22 religious, 6 geographic/ethnonymic, 4 scientific/cosmological)
- **Total Distinct Orthographic Forms Attested:** 105
- **Total Attested Occurrences (Post-Overlay):** 4,077 (Religious: 3,897; Geographic: 81; Scientific/Cosmological: 99)

## 2. Master Cross-Book Frequency Matrix (All 32 Clusters)

| # | Cluster | Spanish/Latin Etymon | Category | Hokkien Value | Total | 1593 Shilu | 1606 Bianlan | 1607 Gewu | Top Attested Forms |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| 1 | `DIOS` | Dios | `religious` | Liau-sī / Lé-im-sī | **1,757** | 3 | 963 | 791 | 僚氏(1754), 寮氏(2), 礼音氏(1) |
| 2 | `JESUS` | Jesús / Jesú | `religious` | Se-sū / Se-sū-sī | **717** | 3 | 330 | 384 | 西士(508), 西士氏(209) |
| 3 | `CRISTO` | Cristo | `religious` | Kî-lî-sít-tō / Kî-nî-sít-tō / Kî-gút-sít-tō | **262** | 0 | 104 | 158 | 奇兀实道(215), 奇厘实道(26), 奇尼实道(21) |
| 4 | `CRISTIANO` | Cristiano | `religious` | Kî-gút-sít-tián-jû / Kî-lî-sít-tián-jû | **12** | 0 | 11 | 1 | 奇兀实典儒(9), 奇尼实典儒(2), 奇厘实典儒(1) |
| 5 | `ESPIRITU_SANTO` | Espíritu Santo | `religious` | Ai-sī-pi-gút-tô San-tō / It-sī-pi-nî-tô | **22** | 0 | 1 | 21 | 挨氏卑兀厨山道(14), 挨氏卑元厨(3), 挨氏卑兀除山道(2), 一氏卑尼厨山道(2) |
| 6 | `AVE_MARIA` | Ave María | `religious` | A-bî Má-lî-a / A-bî Má-nî-a | **46** | 0 | 45 | 1 | 啞迷媽尼啞(18), 啞迷媽厘啞(16), 唖迷媽厘唖(7), 啞迷媽兀啞(5) |
| 7 | `SANTA_MARIA` | Santa María / María | `religious` | San-ta Má-lî-a / Má-nî-a | **179** | 0 | 131 | 48 | 山礁媽尼啞(42), 山礁媽厘啞(40), 媽厘唖(31), 山礁媽尼唖(28) |
| 8 | `VIRGEN` | Virgen | `religious` | Bî-lí-sín / Bí-lí-sín | **39** | 0 | 24 | 15 | 微里矧(31), 美里矧(7), 美理矧(1) |
| 9 | `SANTO_SANTA` | Santo / Santa | `religious` | San-ta / San-tô / San-tō | **218** | 0 | 143 | 75 | 山厨(140), 山礁(51), 山道(27) |
| 10 | `PERSONA` | Persona (Trinity) | `religious` | Piát-sun / Piát-sun-ná | **155** | 0 | 1 | 154 | 别孫(107), 別孫(47), 別孫那(1) |
| 11 | `GRACIA` | Gracia | `religious` | Gâ-póng-sià / Gâ-sìng-sià | **127** | 0 | 116 | 11 | 呀膀舍(109), 呀勝舍(11), 牙膀舍(6), 牙勝舍(1) |
| 12 | `PADRE` | Padre (Priest/Friar) | `religious` | Pa-lé | **114** | 0 | 94 | 20 | 巴礼(114) |
| 13 | `IGLESIA` | Iglesia | `religious` | Ik-lé-siā | **45** | 0 | 12 | 33 | 益礼社(45) |
| 14 | `SACRAMENTO` | Sacramento | `religious` | Sa-kau-lám-bîn-tô / Sa-ka-lám-bîn-tô | **41** | 0 | 28 | 13 | 沙交覧民厨(23), 沙膠覧民厨(9), 沙膠覽民厨(8), 沙膠覧民除(1) |
| 15 | `COMULGAR` | Comulgar / Comunión | `religious` | Ko-mō-gâ | **80** | 0 | 80 | 0 | 高冒呀(74), 高冒牙(6) |
| 16 | `AMEN` | Amén | `religious` | A-bîn | **23** | 0 | 22 | 1 | 啞民(17), 唖民(6) |
| 17 | `GLORIA` | Gloria | `religious` | Go-lô-lí-a / Go-lô-lí-iâ | **4** | 0 | 4 | 0 | 敖罗里耶(3), 敖罗里呀(1) |
| 18 | `APOSTOL` | Apóstoles | `religious` | A-po-sū-to-lê-sī | **19** | 0 | 13 | 6 | 啞褒士多黎氏(10), 唖褒士多黎氏(7), 啞褒士多(1), 唖褒多黎氏(1) |
| 19 | `ANGEL` | Ángel | `religious` | An-hiat (phonetic) / Thian-sîn (calque) | **12** | 2 | 1 | 9 | 天神(9), 安歇(3) |
| 20 | `MISA` | Misa | `religious` | Bî-sat | **1** | 0 | 1 | 0 | 弥撒(1) |
| 21 | `SAN_PEDRO` | San Pedro | `religious` | San Pè-lô | **20** | 0 | 4 | 16 | 山敝罗(19), 山敝啰(1) |
| 22 | `SAN_GABRIEL_PROPHETS` | San Gabriel / Oseas | `religious` | San Gâ-póng-biát / O-se-a-sī | **4** | 0 | 4 | 0 | 山呀膀滅(2), 山呀膀𤼭(1), 阿西啞氏(1) |
| 23 | `ROMA` | Roma | `geographic` | Lô-má | **30** | 0 | 2 | 28 | 罗瑪(15), 羅瑪(15) |
| 24 | `JERUSALEN` | Jerusalén | `geographic` | Se-lū-sa-lîng | **21** | 0 | 3 | 18 | 西呂沙陵(12), 西吕沙陵(7), 西呂沙凌(1), 西吕沙凌(1) |
| 25 | `NAZARET` | Nazaret | `geographic` | Ná-sa-lîng | **2** | 0 | 0 | 2 | 那沙陵(2) |
| 26 | `JUDEA` | Judea | `geographic` | Jû-tāi / Jû-thài | **10** | 1 | 4 | 5 | 如大(6), 如太(3), 猶太(1) |
| 27 | `CASTILLA_FRANCOS` | Castilla / Francos (Spaniards) | `geographic` | Kan-si-làh / Hút-lông-ki | **13** | 7 | 0 | 6 | 佛郎機(7), 佛郎国(2), 伏郎人(1), 佛郎人(1) |
| 28 | `MANILA_LUZON_COBO` | Manila / Luzón / Cobo | `geographic` | Bîn-hi-làh / Lū-sòng / Kho-m̄-bo | **5** | 3 | 0 | 2 | 呂宋(2), 嗃呣𠵸(1), 民希蠟(1), 吕宋(1) |
| 29 | `ARISTOTELES` | Aristóteles (Western Natural Philosophy) | `scientific` | A-nî-sít-tō | **6** | 0 | 0 | 6 | 啞尼实道(6) |
| 30 | `PTOLEMAIC_COSMOLOGY` | Ptolemaic Heavenly Spheres & Four Elements | `scientific` | calque (10/11-sphere cosmology, 4 elements) | **45** | 0 | 3 | 42 | 十重天(28), 九重天(10), 四大(4), 十一重天(3) |
| 31 | `ASTRONOMY_GEOGRAPHY` | Astronomy, Eclipses, Tides & Geography | `scientific` | calque (Western astronomical-geographical terms) | **37** | 20 | 1 | 16 | 地理(13), 日蝕(8), 月蝕(5), 潮汐(4) |
| 32 | `SCHOLASTIC_PSYCHOLOGY` | Scholastic Soul & Anatomy | `scientific` | calque (anima vegetativa/sensitiva/rationalis) | **11** | 1 | 0 | 10 | 腦(10), 脈絡(1) |

## 3. Religious, Liturgical & Theological Transliterations

| Cluster | Etymon | Orthographic Form | Total | Shilu | Bianlan | Gewu | First Attested Folio Citation & Context |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| `DIOS` | Dios | **僚氏** | 1754 | 0 | 963 | 791 | 1606_Bianlan p.1 (上廿四（校准尺拍摄页，左下铅笔241）): `于今及人众多相習為惡僚氏作水災溺死天下殆尽特` |
| `DIOS` | Dios | **寮氏** | 2 | 2 | 0 | 0 | 1593_Shilu p.58 (章之二・廿二a): `機者聞聲稱之。此則由寮氏音則與礼音氏。其則因` |
| `DIOS` | Dios | **礼音氏** | 1 | 1 | 0 | 0 | 1593_Shilu p.58 (章之二・廿二a): `之。此則由寮氏音則與礼音氏。其則因遙而稱揚。隨` |
| `JESUS` | Jesús / Jesú | **西士** | 508 | 3 | 169 | 336 | 1593_Shilu p.21 (章之一・第三葉背面（鉛筆68）): `幸勿外斯教而私譏議於西士聖道夫` |
| `JESUS` | Jesús / Jesú | **西士氏** | 209 | 0 | 161 | 48 | 1606_Bianlan p.20 (下一百卅一（左下铅笔5)）): `淂升天受敖罗里呀啞民西士氏、` |
| `CRISTO` | Cristo | **奇兀实道** | 215 | 0 | 78 | 137 | 1606_Bianlan p.1 (上廿四（校准尺拍摄页，左下铅笔241）): `城亦須記僚氏之子西士奇兀实道受多艰苦孰語之尽是岂` |
| `CRISTO` | Cristo | **奇厘实道** | 26 | 0 | 25 | 1 | 1606_Bianlan p.55 (下一百十三b (p.23)): `〇第二件是俺本頭西士奇厘实道復生至四十日要升天时` |
| `CRISTO` | Cristo | **奇尼实道** | 21 | 0 | 1 | 20 | 1606_Bianlan p.276 (下三a (133))): `西氏寫的呀膀舍乃西士奇尼实道降世教人正道以與人此` |
| `CRISTIANO` | Cristiano | **奇兀实典儒** | 9 | 0 | 8 | 1 | 1606_Bianlan p.115 (下八十三b): `夜时習常玩熟記、方知奇兀实典儒之善倍也、○、人於黄` |
| `CRISTIANO` | Cristiano | **奇尼实典儒** | 2 | 0 | 2 | 0 | 1606_Bianlan p.280 (下一a (135))): `啞愚实珎之言包涵甚廣奇尼实典儒之妙道悉` |
| `CRISTIANO` | Cristiano | **奇厘实典儒** | 1 | 0 | 1 | 0 | 1606_Bianlan p.173 (下五十四（右下铅笔82）): `汝慈悲眼力看顧天下众奇厘实典儒汝名為最好動人欢喜汝` |
| `ESPIRITU_SANTO` | Espíritu Santo | **挨氏卑兀厨山道** | 14 | 0 | 0 | 14 | 1607_Gewu p.176 (82r (woodblock 七十四)): `氏子。第三名曰。僚氏挨氏卑兀厨山道。彼第一别孫耶。名曰` |
| `ESPIRITU_SANTO` | Espíritu Santo | **挨氏卑元厨** | 3 | 0 | 0 | 3 | 1607_Gewu p.142 (57r / 五十七 (p.65)): `我欲與汝等解此本頭乃挨氏卑元厨。釋義為最清潔。無形` |
| `ESPIRITU_SANTO` | Espíritu Santo | **挨氏卑兀除山道** | 2 | 0 | 1 | 1 | 1606_Bianlan p.21 (下一百三十（右下铅笔6）): `上僚氏父僚氏子、僚氏挨氏卑兀除山道封汝為太后賜女大福、` |
| `ESPIRITU_SANTO` | Espíritu Santo | **一氏卑尼厨山道** | 2 | 0 | 0 | 2 | 1607_Gewu p.615 (二百九十三v (pencil 301')): `氏有三別孫仔名父子并一氏卑尼厨山道雖三別孫仔合只一位僚` |
| `ESPIRITU_SANTO` | Espíritu Santo | **挨氏卑兀厨山厨** | 1 | 0 | 0 | 1 | 1607_Gewu p.510 (249r (woodblock 二百四十一)): `畏惧也。又此本頭僚氏挨氏卑兀厨山厨。亦賜彼众唖褒士多黎` |
| `AVE_MARIA` | Ave María | **啞迷媽尼啞** | 18 | 0 | 17 | 1 | 1606_Bianlan p.26 (下一百廿八a (pencil 8v)): `礁媽尼啞、我念此十粒啞迷媽尼啞一粒天上俺爹我送典汝` |
| `AVE_MARIA` | Ave María | **啞迷媽厘啞** | 16 | 0 | 16 | 0 | 1606_Bianlan p.40 (下一百廿一a (pencil 15v)): `山礁媽尼啞案前念五十啞迷媽厘啞五粒天上俺爹得饒众罪` |
| `AVE_MARIA` | Ave María | **唖迷媽厘唖** | 7 | 0 | 7 | 0 | 1606_Bianlan p.66 (下一百〇八a (p.28')): `磋媽厘唖报喜乃称之曰唖迷媽厘唖汝有呀膀舍充滿本頭僚` |
| `AVE_MARIA` | Ave María | **啞迷媽兀啞** | 5 | 0 | 5 | 0 | 1606_Bianlan p.21 (下一百三十（右下铅笔6）): `山碓媽兀啞我念此十粒啞迷媽兀啞一粒天上俺爹我送與汝` |
| `SANTA_MARIA` | Santa María / María | **山礁媽尼啞** | 42 | 0 | 35 | 7 | 1606_Bianlan p.26 (下一百廿八a (pencil 8v)): `、○送尾五件作樂事実山礁媽尼啞、我念此十粒啞迷媽尼` |
| `SANTA_MARIA` | Santa María / María | **山礁媽厘啞** | 40 | 0 | 39 | 1 | 1606_Bianlan p.35 (下一百廿三b (pencil 13)): `汝子之福啞民西士氏、山礁媽厘啞我念此十粒啞迷媽尼啞` |
| `SANTA_MARIA` | Santa María / María | **媽厘唖** | 31 | 0 | 31 | 0 | 1606_Bianlan p.51 (下一百十五b (p.21)): `惰不日匕常念因為山磋媽厘唖他乃僚氏聖母是亦我等` |
| `SANTA_MARIA` | Santa María / María | **山礁媽尼唖** | 28 | 0 | 0 | 28 | 1607_Gewu p.16 (序2a (二 / 2)): `其子此乃我伏郎人称曰山礁媽尼唖甚尊敬他汝等若讀此一` |
| `SANTA_MARIA` | Santa María / María | **媽厘啞** | 14 | 0 | 14 | 0 | 1606_Bianlan p.162 (下六十（左下铅笔76'）): `福蔭我赦我罪悪啞山硂媽厘啞微里矧汝是善心人宝鏡` |
| `SANTA_MARIA` | Santa María / María | **媽尼啞** | 8 | 0 | 1 | 7 | 1606_Bianlan p.47 (下一百十七b (pencil 19)): `全数珠一百五十粒啞还媽尼啞十五粒天上俺爹能得天` |
| `SANTA_MARIA` | Santa María / María | **山礁媽厘唖** | 6 | 0 | 5 | 1 | 1606_Bianlan p.89 (下九十六b (40)): `时乃僚氏子降下投胎在山礁媽厘唖貞潔腹内當感謝僚氏恩` |
| `SANTA_MARIA` | Santa María / María | **山碓媽厘唖** | 2 | 0 | 2 | 0 | 1606_Bianlan p.134 (下七十四（左下铅笔62)）): `道處能與僚氏相合又託山碓媽厘唖及众山厨氏與僚氏求人` |
| `SANTA_MARIA` | Santa María / María | **仙礁媽尼啞** | 2 | 0 | 0 | 2 | 1607_Gewu p.422 (205r (乙百九十七)): `第二為真人之本性。乃仙礁媽尼啞微里矧生之。有真正形` |
| `SANTA_MARIA` | Santa María / María | **媽尼唖** | 2 | 0 | 0 | 2 | 1607_Gewu p.432 (210r (woodblock 二百零二)): `礁媽尼唖雖生子。仍前全體無以` |
| `SANTA_MARIA` | Santa María / María | **山碓媽厘啞** | 1 | 0 | 1 | 0 | 1606_Bianlan p.21 (下一百三十（右下铅笔6）): `與神魂同登天堂受福啞山碓媽厘啞汝乃亦寺恩人、我今求` |
| `SANTA_MARIA` | Santa María / María | **山礁麻兀啞** | 1 | 0 | 1 | 0 | 1606_Bianlan p.185 (下四十八 (88r)): `山礁麻兀啞、我感謝汝々與山湏暗` |
| `SANTA_MARIA` | Santa María / María | **山礁媽厘耶** | 1 | 0 | 1 | 0 | 1606_Bianlan p.477 (上卅一 (234r)): `今愛汝無物可加、帶念山礁媽厘耶美理矧貞潔、照我神魂` |
| `SANTA_MARIA` | Santa María / María | **山礁媽兀啞** | 1 | 0 | 1 | 0 | 1606_Bianlan p.540 (目錄 (265))): `〇又教人尊敬山礁媽兀啞道理〇又教人黄昏打啞` |
| `VIRGEN` | Virgen | **微里矧** | 31 | 0 | 18 | 13 | 1606_Bianlan p.25 (下一百廿八（右下铅笔8）): `欢喜、啞、山碓媽兀啞微里矧清潔我今求汝匕賜我神` |
| `VIRGEN` | Virgen | **美里矧** | 7 | 0 | 5 | 2 | 1606_Bianlan p.30 (下一百廿六a (pencil 10v)): `人綁縛拖推山礁媽尼啞美里矧汝慈心至極我今求汝乞` |
| `VIRGEN` | Virgen | **美理矧** | 1 | 0 | 1 | 0 | 1606_Bianlan p.477 (上卅一 (234r)): `可加、帶念山礁媽厘耶美理矧貞潔、照我神魂光彩、` |
| `SANTO_SANTA` | Santo / Santa | **山厨** | 140 | 0 | 114 | 26 | 1606_Bianlan p.20 (下一百卅一（左下铅笔5)）): `山厨氏啞山碓媽兀啞汝乃僚` |
| `SANTO_SANTA` | Santo / Santa | **山礁** | 51 | 0 | 23 | 28 | 1606_Bianlan p.35 (下一百廿三b (pencil 13)): `典汝因為汝往探汝表娣山礁依沙迷他乃年老亦受孕` |
| `SANTO_SANTA` | Santo / Santa | **山道** | 27 | 0 | 6 | 21 | 1606_Bianlan p.21 (下一百三十（右下铅笔6）): `氏子、僚氏挨氏卑兀除山道封汝為太后賜女大福、` |
| `PERSONA` | Persona (Trinity) | **别孫** | 107 | 0 | 1 | 106 | 1606_Bianlan p.123 (下七十九b): `父子、卑兀厨山道三箇别孫耶、止是一位僚氏、汝` |
| `PERSONA` | Persona (Trinity) | **別孫** | 47 | 0 | 0 | 47 | 1607_Gewu p.173 (f.72v (pencil 80')): `○五節釋僚氏有三別孫仔○予今要書俺本頭僚` |
| `PERSONA` | Persona (Trinity) | **別孫那** | 1 | 0 | 0 | 1 | 1607_Gewu p.618 (二百九十五r (pencil 303)): `一氏卑尼厨山道雖此三別孫那合止一位僚氏又曰彼第` |
| `GRACIA` | Gracia | **呀膀舍** | 109 | 0 | 99 | 10 | 1606_Bianlan p.20 (下一百卅一（左下铅笔5)）): `匕與僚氏求人情賜我有呀膀舍能為好事死后淂升天受` |
| `GRACIA` | Gracia | **呀勝舍** | 11 | 0 | 11 | 0 | 1606_Bianlan p.227 (下廿七a (pencil 109)): `釋乃汝自去赦人罪賜人呀勝舍援人上天亦又求汝々賜` |
| `GRACIA` | Gracia | **牙膀舍** | 6 | 0 | 6 | 0 | 1606_Bianlan p.108 (下八十七a): `憶汝、匕亦滿賜我牙膀舍、俾汝要住我心中、汝` |
| `GRACIA` | Gracia | **牙勝舍** | 1 | 0 | 0 | 1 | 1607_Gewu p.418 (203r (乙百九十五)): `啞迷媽尼啞。汝有大福牙勝舍盈滿。僚氏在汝心中。` |
| `PADRE` | Padre (Priest/Friar) | **巴礼** | 114 | 0 | 94 | 20 | 1606_Bianlan p.42 (下一百二十a (pencil 16v)): `匏呂交刀寮人魂捨施典巴礼做綿世或念一串全数珠` |
| `IGLESIA` | Iglesia | **益礼社** | 45 | 0 | 12 | 33 | 1606_Bianlan p.43 (下一百十九b (pencil 17)): `上俺爹求僚氏帯着山礁益礼社众人得十年又四百日抵` |
| `SACRAMENTO` | Sacramento | **沙交覧民厨** | 23 | 0 | 23 | 0 | 1606_Bianlan p.217 (下卅二b (104)): `謝汝匕尽情要惜我作有沙交覧民厨是汝在彼阿实爹中要與` |
| `SACRAMENTO` | Sacramento | **沙膠覧民厨** | 9 | 0 | 4 | 5 | 1606_Bianlan p.113 (下八十四b): `、可得与巴礼解罪、受沙膠覧民厨、莫使我神魂能穢汚念` |
| `SACRAMENTO` | Sacramento | **沙膠覽民厨** | 8 | 0 | 0 | 8 | 1607_Gewu p.499 (二百三十五 (243v)): `矣此浄水之事我名之曰沙膠覽民厨此乃微妙之事有微妙之` |
| `SACRAMENTO` | Sacramento | **沙膠覧民除** | 1 | 0 | 1 | 0 | 1606_Bianlan p.505 (上十七（右下铅笔248）): `及能立志守此事知是冒沙膠覧民除之呀膀舍藏於心中至死` |
| `COMULGAR` | Comulgar / Comunión | **高冒呀** | 74 | 0 | 74 | 0 | 1606_Bianlan p.347 (上九十六): `節序曰人既悔过解罪而高冒呀神魂清潔矣亦当时々勉` |
| `COMULGAR` | Comulgar / Comunión | **高冒牙** | 6 | 0 | 6 | 0 | 1606_Bianlan p.102 (下九十a): `完美不致失滅、巴礼將高冒牙时、當專心思憶西士奇` |
| `AMEN` | Amén | **啞民** | 17 | 0 | 17 | 0 | 1606_Bianlan p.20 (下一百卅一（左下铅笔5)）): `死后淂升天受敖罗里呀啞民西士氏、` |
| `AMEN` | Amén | **唖民** | 6 | 0 | 5 | 1 | 1606_Bianlan p.100 (下九十一a (45))): `汝福使我永遠無穷、■唖民西士氏、食飯时當心思` |
| `GLORIA` | Gloria | **敖罗里耶** | 3 | 0 | 3 | 0 | 1606_Bianlan p.53 (下一百十四b (p.22)): `唖在天上賜之大福受大敖罗里耶勝过众天众山厨` |
| `GLORIA` | Gloria | **敖罗里呀** | 1 | 0 | 1 | 0 | 1606_Bianlan p.20 (下一百卅一（左下铅笔5)）): `能為好事死后淂升天受敖罗里呀啞民西士氏、` |
| `APOSTOL` | Apóstoles | **啞褒士多黎氏** | 10 | 0 | 9 | 1 | 1606_Bianlan p.22 (下一百三十（左下铅笔6)）): `是思憶僚氏气絶身死众啞褒士多黎氏恭敬埋汝后至第三日、` |
| `APOSTOL` | Apóstoles | **唖褒士多黎氏** | 7 | 0 | 2 | 5 | 1606_Bianlan p.53 (下一百十四b (p.22)): `思憶僚氏乃気絶身死众唖褒士多黎氏恭敬埋之後至三日有一` |
| `APOSTOL` | Apóstoles | **啞褒士多** | 1 | 0 | 1 | 0 | 1606_Bianlan p.24 (下一百廿九（左下铅笔7)）): `去、後第十日、汝與众啞褒士多` |
| `APOSTOL` | Apóstoles | **唖褒多黎氏** | 1 | 0 | 1 | 0 | 1606_Bianlan p.53 (下一百十四b (p.22)): `於将死时僚氏变化使众唖褒多黎氏斉回来見山磋媽厘唖典` |
| `ANGEL` | Ángel | **天神** | 9 | 2 | 0 | 7 | 1593_Shilu p.63 (廿四背面（鉛筆頁碼47）): `須臾不見賢士驚悟知其天神也然則天主無盡之至理` |
| `ANGEL` | Ángel | **安歇** | 3 | 0 | 1 | 2 | 1606_Bianlan p.63 (下一百〇九b (p.27)): `他遇見一馬房就在其中安歇至半夜时孕子西士氏出` |
| `MISA` | Misa | **弥撒** | 1 | 0 | 1 | 0 | 1606_Bianlan p.439 (上五十): `不敢作好事、念经、看弥撒、觧眾□□□□□善心` |
| `SAN_PEDRO` | San Pedro | **山敝罗** | 19 | 0 | 3 | 16 | 1606_Bianlan p.247 (下十七a (pencil 119)): `念経清潔和順莫結冤仇山敝罗曰人要念経作好事夫夫` |
| `SAN_PEDRO` | San Pedro | **山敝啰** | 1 | 0 | 1 | 0 | 1606_Bianlan p.478 (上卅一 (234v)): `汝赦他罪、為知呼汝、山敝啰得罪汝、后知哀告汝、` |
| `SAN_GABRIEL_PROPHETS` | San Gabriel / Oseas | **山呀膀滅** | 2 | 0 | 2 | 0 | 1606_Bianlan p.54 (下一百十四a (p.22')): `时西士氏差一天人名曰山呀膀滅降报典山磋媽厘唖曰僚` |
| `SAN_GABRIEL_PROPHETS` | San Gabriel / Oseas | **山呀膀𤼭** | 1 | 0 | 1 | 0 | 1606_Bianlan p.36 (下一百廿三a (pencil 13v)): `汝因為汝惟最謹細天人山呀膀𤼭降下典汝报喜說僚氏要` |
| `SAN_GABRIEL_PROPHETS` | San Gabriel / Oseas | **阿西啞氏** | 1 | 0 | 1 | 0 | 1606_Bianlan p.401 (上六十九b): `罪昔有一先知道者名曰阿西啞氏嘗言人若忍心举首呼告` |

## 4. Geographic, Ethnonymic & Personal-Name Transliterations

| Cluster | Etymon | Orthographic Form | Total | Shilu | Bianlan | Gewu | First Attested Folio Citation & Context |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| `ROMA` | Roma | **罗瑪** | 15 | 0 | 2 | 13 | 1606_Bianlan p.41 (下一百二十b (pencil 16)): `啞能多得因間生舍如探罗瑪大礼拜一般多所得、綿` |
| `ROMA` | Roma | **羅瑪** | 15 | 0 | 0 | 15 | 1607_Gewu p.413 (200v): `。二子爭位。各欲私往羅瑪大国求託英雄助戰。貪` |
| `JERUSALEN` | Jerusalén | **西呂沙陵** | 12 | 0 | 1 | 11 | 1606_Bianlan p.32 (下一百廿五a (pencil 11v)): `氏於十二歲时典汝同往西呂沙陵礼拜中汝回家尋他不見` |
| `JERUSALEN` | Jerusalén | **西吕沙陵** | 7 | 0 | 0 | 7 | 1607_Gewu p.428 (208r (woodblock 二百)): `至默嶺。此默嶺離京都西吕沙陵有二舖路。时山礁媽尼` |
| `JERUSALEN` | Jerusalén | **西呂沙凌** | 1 | 0 | 1 | 0 | 1606_Bianlan p.61 (下一百一十b (p.26)): `山磋媽厘唖山須習同往西呂沙凌礼拜内後山磋媽厘唖回` |
| `JERUSALEN` | Jerusalén | **西吕沙凌** | 1 | 0 | 1 | 0 | 1606_Bianlan p.219 (下卅一b (105)): `罪西士氏我感謝汝匕入西吕沙凌城内騎隻驢母众人欢喜` |
| `NAZARET` | Nazaret | **那沙陵** | 2 | 0 | 0 | 2 | 1607_Gewu p.416 (202r (乙百九十四)): `下迷番屬国。有一地名那沙陵。伊父名曰華錦。母名` |
| `JUDEA` | Judea | **如大** | 6 | 0 | 4 | 2 | 1606_Bianlan p.238 (下廿二前b (pencil 114v)): `故当心静念経思憶僚氏如大厦之将顛必須用物抵防` |
| `JUDEA` | Judea | **如太** | 3 | 0 | 0 | 3 | 1607_Gewu p.186 (87r (woodblock 七十九)): `。則斉有此三别孫耶。如太阳之有。則便有光熱二` |
| `JUDEA` | Judea | **猶太** | 1 | 1 | 0 | 0 | 1593_Shilu p.96 (叶三十五a（版心章之五／三十五）): `○昭々於斯世斯民○亦猶太陽之光照臨天下○炳々` |
| `CASTILLA_FRANCOS` | Castilla / Francos (Spaniards) | **佛郎機** | 7 | 7 | 0 | 0 | 1593_Shilu p.23 (章之一・第四葉背面（鉛筆67）): `字之表。雖未敢比方我佛郎機之僧眾。謂不得前喻我` |
| `CASTILLA_FRANCOS` | Castilla / Francos (Spaniards) | **佛郎国** | 2 | 0 | 0 | 2 | 1607_Gewu p.15 (序1b (1')): `焉予於去歳始到此土與佛郎国遺界甚遠眼見諸众類人` |
| `CASTILLA_FRANCOS` | Castilla / Francos (Spaniards) | **伏郎人** | 1 | 0 | 0 | 1 | 1607_Gewu p.16 (序2a (二 / 2)): `之形像手抱其子此乃我伏郎人称曰山礁媽尼唖甚尊敬` |
| `CASTILLA_FRANCOS` | Castilla / Francos (Spaniards) | **佛郎人** | 1 | 0 | 0 | 1 | 1607_Gewu p.16 (序2a (二 / 2)): `中華于昔者亦有撥遺此佛郎人之主宰極` |
| `CASTILLA_FRANCOS` | Castilla / Francos (Spaniards) | **干施蠟** | 1 | 0 | 0 | 1 | 1607_Gewu p.122 (f.47r (四十七 / pencil 55r)): `非言語可得而稱。惟貢干施蠟稱之僚氏以是也。僧今` |
| `CASTILLA_FRANCOS` | Castilla / Francos (Spaniards) | **干系蠟** | 1 | 0 | 0 | 1 | 1607_Gewu p.417 (202v): `至死不有受玷男人。我干系蠟人名之曰微里矧。其唆` |
| `MANILA_LUZON_COBO` | Manila / Luzón / Cobo | **呂宋** | 2 | 1 | 0 | 1 | 1593_Shilu p.83 (折頁二正面（展開全幅，背面鉛筆38透背）): `萬邦集焉大明国東洋 呂宋日本国西洋 蔴力甲微` |
| `MANILA_LUZON_COBO` | Manila / Luzón / Cobo | **嗃呣𠵸** | 1 | 1 | 0 | 0 | 1593_Shilu p.16 (卷首頁／章之一葉一正面（一a）): `libro.新刻僧師嗃呣𠵸撰無極天主正教真傳實` |
| `MANILA_LUZON_COBO` | Manila / Luzón / Cobo | **民希蠟** | 1 | 1 | 0 | 0 | 1593_Shilu p.16 (卷首頁／章之一葉一正面（一a）): `頒下　和尚王國王始就民希蠟召良工刊著此版係　西` |
| `MANILA_LUZON_COBO` | Manila / Luzón / Cobo | **吕宋** | 1 | 0 | 0 | 1 | 1607_Gewu p.14 (序1a (乙 / 1)): `受風波瀝涉三載始到此吕宋東夷目撃諸類人品各循` |

## 5. Scientific, Cosmological & Philosophical Transliterations and Calques

| Cluster | Etymon | Orthographic Form | Total | Shilu | Bianlan | Gewu | First Attested Folio Citation & Context |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| `ARISTOTELES` | Aristóteles (Western Natural Philosophy) | **啞尼实道** | 6 | 0 | 0 | 6 | 1607_Gewu p.412 (200r (乙百九十二)): `六年。又記筭○子名曰啞尼实道無呂。繼父位。復稱皇` |
| `PTOLEMAIC_COSMOLOGY` | Ptolemaic Heavenly Spheres & Four Elements | **十重天** | 28 | 0 | 0 | 28 | 1607_Gewu p.33 (10v): `。其所能旋轉者。乃第十重天之功力。此第十重天若` |
| `PTOLEMAIC_COSMOLOGY` | Ptolemaic Heavenly Spheres & Four Elements | **九重天** | 10 | 0 | 0 | 10 | 1607_Gewu p.33 (10v): `助之。乃能旋動。其余九重天。今且謾說。只辯彼第` |
| `PTOLEMAIC_COSMOLOGY` | Ptolemaic Heavenly Spheres & Four Elements | **四大** | 4 | 0 | 3 | 1 | 1606_Bianlan p.40 (下一百廿一a (pencil 15v)): `罪之罰罪、山礁媽尼啞四大好日人高胃呀在山礁媽` |
| `PTOLEMAIC_COSMOLOGY` | Ptolemaic Heavenly Spheres & Four Elements | **十一重天** | 3 | 0 | 0 | 3 | 1607_Gewu p.248 (110a (十〇百乙 / pencil 118)): `十重天包第九重天外貼十一重天此第十重天甚大甚高甚` |
| `ASTRONOMY_GEOGRAPHY` | Astronomy, Eclipses, Tides & Geography | **地理** | 13 | 12 | 1 | 0 | 1593_Shilu p.36 (章之一・第十一葉正面): `。雨風露雷之屬。下則地理山陵` |
| `ASTRONOMY_GEOGRAPHY` | Astronomy, Eclipses, Tides & Geography | **日蝕** | 8 | 0 | 0 | 8 | 1607_Gewu p.242 (107a (七〇百乙 / pencil 115)): `曰日蝕及少頃間日行过月其光` |
| `ASTRONOMY_GEOGRAPHY` | Astronomy, Eclipses, Tides & Geography | **月蝕** | 5 | 2 | 0 | 3 | 1593_Shilu p.77 (卅一背面（鉛筆頁碼40）): `下弦中弦而上弦也即如月蝕之变人皆見之及其更也` |
| `ASTRONOMY_GEOGRAPHY` | Astronomy, Eclipses, Tides & Geography | **潮汐** | 4 | 2 | 0 | 2 | 1593_Shilu p.47 (章之二・十六b（鉛筆55）): `月之升降。則隨乎水之潮汐矣。日之升降。則隨四` |
| `ASTRONOMY_GEOGRAPHY` | Astronomy, Eclipses, Tides & Geography | **天文** | 3 | 1 | 0 | 2 | 1593_Shilu p.36 (章之一・第十一葉正面): `所著述於經典者。上則天文日月星辰。雨風露雷之` |
| `ASTRONOMY_GEOGRAPHY` | Astronomy, Eclipses, Tides & Geography | **北極** | 3 | 2 | 0 | 1 | 1593_Shilu p.89 (折頁四正面（展開全幅，背面鉛筆36）): `形類之加一繩於地中察北極於天上地以一百七十五` |
| `ASTRONOMY_GEOGRAPHY` | Astronomy, Eclipses, Tides & Geography | **南極** | 1 | 1 | 0 | 0 | 1593_Shilu p.92 (叶三十三a（版心誤刻章之五／三十三）): `分○對北極者三分○對南極者亦三分也○然近南北` |
| `SCHOLASTIC_PSYCHOLOGY` | Scholastic Soul & Anatomy | **腦** | 10 | 0 | 0 | 10 | 1607_Gewu p.55 (21v): `補心。盇精者。分補頭腦。此血筋在心中引血去` |
| `SCHOLASTIC_PSYCHOLOGY` | Scholastic Soul & Anatomy | **脈絡** | 1 | 1 | 0 | 0 | 1593_Shilu p.74 (三十正面（章之四）): `有邦分離拆之殊途實則脈絡融通之真機乃員也而非` |

## 6. Wave 8 Visual Overlay Ledger for Manila Trilogy (55 Patches)

| Patch ID | Work | Page / Folio | Loop | Status | Raw Diplomatic | Curated Overlay | Paleographic Basis |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `W8-026` | `1607_Gewu` | p.631 (301b (309')) | `LOOP2_MANILA_TRILOGY` | `CORRECTED` | `沙膠覓民厨` | `沙膠覧民厨` | High-res crop of 1607_Gewu p.631 C1 clearly shows 覧 (臣+𠂉+見), not 覓 (爫+見). |
| `W8-027` | `1606_Bianlan` | p.21 (下一百三十（右下铅笔6）) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `山碓媽厘啞` | `山碓媽厘啞` | High-res crop of 1606_Bianlan p.21 C2 confirms woodblock carves 碓 (石+隹 without 灬) verbatim. |
| `W8-028` | `1606_Bianlan` | p.134 (下七十四（左下铅笔62)）) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `山碓媽厘唖` | `山碓媽厘唖` | High-res crop of 1606_Bianlan p.134 C8 confirms woodblock carves 碓 (石+隹 without 灬) verbatim. |
| `W8-029` | `1606_Bianlan` | p.36 (下一百廿三a (pencil 13v)) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `呀膀𤼭` | `呀膀𤼭` | High-res crop of 1606_Bianlan p.36 C7 confirms 山呀膀𤼭 (Archangel San Gabriel, not Gracia); woodblock clearly carves 𤼭 (疒-radical graph). |
| `W8-030` | `1593_Shilu` | p.16 (卷首頁／章之一葉一正面（一a）) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `民希版` | `民希蠟` | Scanner artifact in 1593_Shilu p.16: JSONL already reads 〔版框左外牌記・行一〕…民希 / 〔版框左外牌記・行二〕蠟; scanner concatenated 民希 + 版 from editorial bracket tag. |
| `W8-031` | `1607_Gewu` | p.422 (205r (乙百九十七)) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `仙礁媽尼啞` | `仙礁媽尼啞` | High-res crop of 1607_Gewu p.422 C7 confirms woodblock clearly carves 仙 (亻+山) verbatim. |
| `W8-032` | `1607_Gewu` | p.510 (249r (woodblock 二百四十一)) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `挨氏卑兀厨山厨` | `挨氏卑兀厨山厨` | High-res crop of 1607_Gewu p.510 C4 confirms woodblock carves 山厨 verbatim (carver dittography of 厨). |
| `W8-033` | `1606_Bianlan` | p.477 (上卅一 (234r)) | `LOOP2_MANILA_TRILOGY` | `CORRECTED` | `山礁媽厘即` | `山礁媽厘耶` | High-res crop of 1606_Bianlan p.477 C3 clearly shows 耶 (耳+阝) in 山礁媽厘耶美理矧, not 即. |
| `W8-034` | `1606_Bianlan` | p.540 (目錄 (265))) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `山礁媽兀啞` | `山礁媽兀啞` | High-res crop of 1606_Bianlan p.540 C1 confirms woodblock carves 3-stroke 兀 verbatim (also in adjacent C2 啞迷媽兀啞). |
| `W8-035` | `1606_Bianlan` | p.126 (下七十八（左下铅笔58)）) | `LOOP2_MANILA_TRILOGY` | `CORRECTED` | `山礁媽里唖` | `山礁媽厘唖` | High-res crop of 1606_Bianlan p.126 C9 clearly shows outer 厂 cliff stroke framing 里 = 厘 (matching Bianlan 厘), not bare 里. |
| `W8-036` | `1607_Gewu` | p.16 (序2a (二 / 2)) | `LOOP2_MANILA_TRILOGY` | `CORRECTED` | `山礁媽石唖` | `山礁媽尼唖` | High-res crop of 1607_Gewu p.16 C6 clearly shows Gewu standard open-hook 尼 (matching p.422 仙礁媽尼啞), not closed-mouth 石. |
| `W8-037` | `1606_Bianlan` | p.505 (上十七（右下铅笔248）) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `沙膠覧民除` | `沙膠覧民除` | High-res crop of 1606_Bianlan p.505 C4 confirms woodblock clearly carves 除 (阝+余) verbatim, contrasting with 厨 in C6. |
| `W8-038` | `1607_Gewu` | p.471 (f.221v (pencil 229v)) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `西士迆` | `西士迆` | High-res crop of 1607_Gewu p.471 C3 confirms proper-noun sideline ends after 西士, followed by separate verb 迆往 (escort/lead to Jerusalem). |
| `W8-039` | `1607_Gewu` | p.472 (f.222r (二百二十二 / pencil 230r)) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `西士唾` | `西士唾` | High-res crop of 1607_Gewu p.472 C7 confirms proper-noun sideline ends after 西士, followed by separate verb 唾面 (spat in his face). |
| `W8-040` | `1606_Bianlan` | p.20 (下一百卅一（左下铅笔5)）) | `LOOP2_MANILA_TRILOGY` | `CORRECTED` | `澇舍` | `膀舍` | High-res crop of 1606_Bianlan p.20 C3 top clearly shows 膀舍 (月+旁 with slight ink gap on 月) following C2 bottom 呀 (呀膀舍 = Gracia), not 澇舍. |
| `W8-041` | `1607_Gewu` | p.417 (202v) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `干系蠟` | `干系蠟` | High-res crop of 1607_Gewu p.417 C6 confirms woodblock clearly carves 系 (single-silk phonetic variant of 干絲蠟) verbatim. |
| `W8-042` | `1606_Bianlan` | p.185 (下四十八 (88r)) | `LOOP2_MANILA_TRILOGY` | `CORRECTED` | `山礁麻厘啞` | `山礁麻兀啞` | High-res crop of 1606_Bianlan p.185 C1 confirms 麻 is genuinely carved, but 4th char is 3-stroke 兀 (not 厘): 山礁麻兀啞. |
| `W8-043` | `1593_Shilu` | p.21 (章之一・第三葉背面（鉛筆68）) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `西士聖` | `西士聖` | High-res crop of 1593_Shilu p.21 C8 confirms 西士 (Western friar/scholar) + 聖道夫 (holy Way), not 西士氏. |
| `W8-044` | `1606_Bianlan` | p.401 (上六十九b) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `西啞氏` | `西啞氏` | High-res crop of 1606_Bianlan p.401 C1-C2 confirms biblical prophet 阿西啞氏 (Oseas/Hosea), not 西士氏. |
| `W8-045` | `1607_Gewu` | p.122 (f.47r (四十七 / pencil 55r)) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `干施蠟` | `干施蠟` | High-res crop of 1607_Gewu p.122 C3 confirms woodblock clearly carves 施 (方+𠂉+也) verbatim for Castilla. |
| `W8-046` | `1606_Bianlan` | p.173 (下五十四（右下铅笔82）) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `奇厘实典` | `奇厘实典` | High-res crop of 1606_Bianlan p.173 C5 confirms woodblock carves 奇厘实典儒 (cristiano), not 奇厘实道 (Cristo). |
| `W8-047` | `1606_Bianlan` | p.21 (下一百三十（右下铅笔6）) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `挨氏卑兀除山道` | `挨氏卑兀除山道` | High-res crop of 1606_Bianlan p.21 C8 confirms woodblock clearly carves 除 (阝+余) verbatim. |
| `W8-048` | `1607_Gewu` | p.615 (二百九十三v (pencil 301')) | `LOOP2_MANILA_TRILOGY` | `VERIFIED_VARIANT` | `一氏卑尼厨` | `一氏卑尼厨` | High-res crop of 1607_Gewu p.615 C2 confirms woodblock clearly carves single horizontal stroke 一 verbatim (Hokkien it- for Es-). |
| `W8-049` | `1607_Gewu` | p.524 (256r (woodblock 二百四十八)) | `LOOP2_MANILA_TRILOGY` | `CORRECTED` | `西士部兀实道曰。我等何嘗見飢寒渴者。咱本頭西士 / 部兀实道答曰。` | `西士奇兀实道曰。我等何嘗見飢寒渴者。咱本頭西士 / 奇兀实道答曰。` | High-res crop of 1607_Gewu p.524 C1-C2 clearly shows 奇 (大+可) in both C1 西士奇兀实道曰 and C2 奇兀(实道)答曰 (Cristo), not 部. |
| `W8-050` | `1606_Bianlan` | p.20 (下一百卅一（左下铅笔5)）) | `LOOP2_MANILA_TRILOGY` | `CORRECTED` | `西二氏` | `西士氏` | High-res crop of 1606_Bianlan p.20 C4 shows 士 (top horizontal bar longer than bottom bar, with top vertical stub intact and worn middle stem), not 二: 呀啞民西士氏、. |
| `W8-051` | `1593_Shilu` | p.21 (章之一・第三葉背面（鉛筆68）) | `LOOP5_COLUMN_ANOMALIES` | `VERIFIED_VARIANT` | `8 cols (expected 10)` | `8 cols (genuine: cols 9-10 blank)` | Full-page high-res inspection of 18_BNE_R33396 p.21 (章之一・三b) confirms 10 ruled columns with cols 1-8 inscribed and cols 9-10 genuinely blank (reverse show-through only). |
| `W8-052` | `1593_Shilu` | p.64 (廿五正面（章之三）) | `LOOP5_COLUMN_ANOMALIES` | `VERIFIED_VARIANT` | `9 cols (expected 10)` | `9 cols (genuine: col 2 blank separator)` | Full-page high-res inspection of 18_BNE_R33396 p.64 (廿五a 章之三) confirms 10 ruled columns: col 1 ends previous section (足哉), col 2 is genuinely blank, cols 3-10 carry text. |
| `W8-053` | `1593_Shilu` | p.141 (叶五十七b（鉛筆頁碼10）) | `LOOP5_COLUMN_ANOMALIES` | `VERIFIED_VARIANT` | `9 cols (expected 10)` | `9 cols (genuine: col 4 blank separator)` | Full-page high-res inspection of 18_BNE_R33396 p.141 (五十七b 章之八) confirms 10 ruled columns: cols 1-3 end section, col 4 is genuinely blank, cols 5-10 start 或疑問曰. |
| `W8-054` | `1606_Bianlan` | p.102 (下九十a) | `LOOP5_COLUMN_ANOMALIES` | `CORRECTED` | `[MISSING C1 before 巴礼將高冒牙时、當專心思憶西士奇]` | `能完美不致失滅、` | High-res gutter crop of 21_ONB_Sin282A p.102 (下九十a) reveals missed rightmost Col 1 tucked in gutter: 能完美不致失滅、 (continuing p.103 C9 又万), restoring modal 9 columns. |
| `W8-055` | `1606_Bianlan` | p.145 (下六十八（右下铅笔68）) | `LOOP5_COLUMN_ANOMALIES` | `VERIFIED_VARIANT` | `8 cols (expected 9)` | `8 cols (genuine: col 1 blank)` | Full-page high-res inspection of 21_ONB_Sin282A p.145 (下六十八) confirms 9 ruled columns with rightmost col 1 genuinely blank (faint show-through only) and cols 2-9 inscribed. |
| `W8-056` | `1606_Bianlan` | p.204 (下卅九a (97))) | `LOOP5_COLUMN_ANOMALIES` | `CORRECTED` | `[MISSING C1 before 與汝同欢于天上。西士氏我感謝汝、]` | `念汝一毫世物我亦不要惟要見汝面、` | High-res gutter crop of 21_ONB_Sin282A p.204 (下卅九a) reveals missed rightmost Col 1 inside right border: 念汝一毫世物我亦不要惟要見汝面、 (continuing p.205 C9 只要記 into C2 與汝同欢于天上、), restoring modal 9 columns. |
| `W8-057` | `1606_Bianlan` | p.478 (上卅一 (234v)) | `LOOP5_COLUMN_ANOMALIES` | `CORRECTED` | `[MISSING C1 before 经曰、啞本頭西士奇兀实道、汝最慈悲、]` | `文、` | High-res gutter crop of 21_ONB_Sin282A p.478 (上卅一 234v) reveals missed rightmost Col 1 at top right: 文、 (continuing p.479 C9 專心念此经 -> 文、), restoring modal 9 columns. |
| `W8-058` | `1607_Gewu` | p.632 (302a (三百〇二 / 310)) | `LOOP5_COLUMN_ANOMALIES` | `VERIFIED_VARIANT` | `8 cols (expected 9)` | `8 cols (genuine: col 9 blank)` | Full-page high-res inspection of B02_ONB_101F7281 p.632 (三百〇二a) confirms 9 ruled columns with cols 1-8 inscribed and leftmost col 9 genuinely blank. |
| `W8-059` | `1607_Gewu` | p.658 (三百二十五r (pencil 323)) | `LOOP5_COLUMN_ANOMALIES` | `VERIFIED_VARIANT` | `8 cols (expected 9)` | `8 cols (genuine: col 9 blank)` | Full-page high-res inspection of B02_ONB_101F7281 p.658 (三百二十五r) confirms 9 ruled columns with cols 1-8 inscribed and leftmost col 9 genuinely blank. |
| `W8-060` | `1607_Gewu` | p.661 (三百二十六v (pencil 324')) | `LOOP5_COLUMN_ANOMALIES` | `VERIFIED_VARIANT` | `10 cols (expected 9)` | `10 cols (genuine final page)` | Full-page high-res inspection of B02_ONB_101F7281 p.661 (三百二十六v) confirms 10 genuinely carved columns squeezing final text of book onto folio. |
| `W8-111` | `1593_Shilu` | p.17 (章之一葉一背面（一b，右上鉛筆頁碼70）) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_ILLEGIBLE` | `日晦不明於上致蔽錮日深不行於下耳其於□位` | `日晦不明於上致蔽錮日深不行於下耳其於□位` | 500 DPI tight crop of col 3 bottom confirms the character between 於 and 位 has severely worn/faint recto ink heavily overlapped by reversed verso bleed-through of 俗; cannot be safely identified from ink. |
| `W8-112` | `1593_Shilu` | p.19 (章之一葉二背面（二b，右上鉛筆頁碼69）) | `LOOP5_UNCLEAR_TIER1` | `CORRECTED` | `吝以啓廸我乎僧師即喜□厲告曰僧感世人賢愚` | `吝以啓廸我乎僧師即喜而厲告曰僧感世人賢愚` | 500 DPI tight crop of col 8 clearly reveals crisp dark recto woodblock character 而 (top horizontal, short丿, outer 冂, two inner verticals) between 喜 and 厲/囑; the faint grey ghost to its left is reversed verso show-through of 漸. |
| `W8-113` | `1593_Shilu` | p.22 (章之一・第四葉正面) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_ILLEGIBLE` | `真金然。置之爐中。百鍊不□。如真珠然。照之眼光。精` | `真金然。置之爐中。百鍊不□。如真珠然。照之眼光。精` | 500 DPI tight crop of col 4 shows a clearly inked but corrupt/obscure woodblock glyph resembling 皿/帀 (flat top bar with rectangular box and two inner verticals) after 百鍊不; not a standard recognizable Hanzi. |
| `W8-114` | `1593_Shilu` | p.28 (章之一・第七葉正面) | `LOOP5_UNCLEAR_TIER1` | `CORRECTED` | `益昏矣。又有蝙蝠□游。於幽暗之處。明見幽暗之物。` | `益昏矣。又有蝙蝠蜉蝣。於幽暗之處。明見幽暗之物。` | 500 DPI tight crop of col 8 clearly reveals 蜉 (left radical 虫 + right phonetic 孚) followed by 蝣 (left radical 虫 + right 斿), reading 又有蝙蝠蜉蝣。 |
| `W8-115` | `1593_Shilu` | p.31 (章之一・第八葉背面（鉛筆63）) | `LOOP5_UNCLEAR_TIER1` | `CORRECTED` | `良能也。知覺運動。□用常行之間。愛親敬長之理。` | `良能也。知覺運動。舉日用常行之間。愛親敬長之理。` | 500 DPI tight crop of col 3 reveals two distinct, non-overlapping crisp woodblock characters 舉 (Ming variant) and 日 aligned 1-to-1 with 生。 and 即 in col 2, reading 知覺運動。舉日用常行之間。 |
| `W8-116` | `1593_Shilu` | p.41 (章之二・第十三葉背面（鉛筆58）) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_ILLEGIBLE` | `□□。無善心為主。則惡念從此起。況久無此念。安望` | `□□。無善心為主。則惡念從此起。況久無此念。安望` | 500 DPI tight crop of col 10 top-left confirms severe under-inking/abrasion of the first two characters before 。無善心為主, overlapped by reversed verso show-through; genuinely illegible. |
| `W8-117` | `1593_Shilu` | p.52 (章之二・十九a) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_ILLEGIBLE` | `地。化生萬物。皆本於大體。掌握之權。實夫天□君。非` | `地。化生萬物。皆本於大體。掌握之權。實夫天□君。非` | 500 DPI tight crop of col 2 bottom confirms the character between 天 and 君 has faint/broken recto ink heavily obscured by dark reversed verso bleed-through of 第 from p.53 col 9. |
| `W8-118` | `1606_Bianlan` | p.51 (下一百十五b (p.21)) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_ILLEGIBLE` | `心至誠謾匕念尋詳彼一件事実思□` | `心至誠謾匕念尋詳彼一件事実思□` | 450 DPI tight crop of col 1 bottom confirms severe ink abrasion below 思; only faint scattered dots (resembling bottom 心) survive, insufficient for certain identification. |
| `W8-119` | `1606_Bianlan` | p.54 (下一百十四a (p.22')) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_ILLEGIBLE` | `風震雷有火舌遍宿众学生□上賜之` | `風震雷有火舌遍宿众学生□上賜之` | 450 DPI tight crop of col 3 confirms heavy ink abrasion/loss between 生 and 上 (only faint right-edge corner traces remain); genuinely illegible without conjectural restoration. |
| `W8-120` | `1606_Bianlan` | p.70 (下一百〇六a (p.30')) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_ILLEGIBLE` | `爪捧打拖挨臭水苦穢□凍飢餓鋸鑿` | `爪捧打拖挨臭水苦穢□凍飢餓鋸鑿` | 450 DPI tight crop of col 5 confirms the character between 穢 and 凍 is almost completely rubbed away on the paper surface. |
| `W8-121` | `1606_Bianlan` | p.143 (下六十九（右下铅笔67）) | `LOOP5_UNCLEAR_TIER1` | `CORRECTED` | `順僚氏主意□本頭僚氏世物尚迫人看怙` | `順僚氏主意〇本頭僚氏世物尚迫人看怙` | 450 DPI tight crop of col 3 reveals a crisp, fully inked woodblock hollow-circle section marker 〇 (slightly D-shaped) introducing 〇本頭僚氏, previously misread as unclear glyph □. |
| `W8-122` | `1606_Bianlan` | p.244 (下十九b (pencil 117v)) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_ILLEGIBLE` | `性待之将有时與倍云々人唯受多□` | `性待之将有时與倍云々人唯受多□` | 450 DPI tight crop of col 7 bottom shows visible right component 寸 and bottom-left 口, but the upper-left strokes are broken and faded, preventing certain identification. |
| `W8-123` | `1606_Bianlan` | p.434 (上五十三) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_VARIANT` | `人於安閑自在时、好消耍示□而不思` | `人於安閑自在时、好消耍示□而不思` | 450 DPI tight crop of col 1 confirms the character between 示 and 而 is sharply inked (not smudged), carved as an unidentified non-standard woodblock glyph structured ⿱木四灬 / ⿱木皿灬. |
| `W8-124` | `1606_Bianlan` | p.517 (上十一（右下铅笔254）) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_ILLEGIBLE` | `劳甘苦、被人問罪□刑、亦喜` | `劳甘苦、被人問罪□刑、亦喜` | 450 DPI tight crop of col 1 confirms severe ink abrasion along the right page edge; between 罪 and 刑 only faint scattered ink flecks remain. |
| `W8-125` | `1607_Gewu` | p.18 (序3a (三 / 3)) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_VARIANT` | `之正理正路能引人升天之為好□者但世人` | `之正理正路能引人升天之為好□者但世人` | High-res tight crop of cols 7 and 9 confirms a sharply carved recurring Ming woodblock glyph structured ⿱人一内 (also in col 9 痴顛□薄 and pp. 19-25, semantically corresponding to Hokkien 命 in 好命/命薄); clearly inked non-standard/unencoded glyph. |
| `W8-126` | `1607_Gewu` | p.256 (乙百〇十四 / 122r) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_ILLEGIBLE` | `第十重之天乃主宰於天此重能動諸八重之天諸□` | `第十重之天乃主宰於天此重能動諸八重之天諸□` | High-res inspection of the cosmological diagram confirms the end of ring 10 at bottom-right is physically tucked/occluded inside the tight inner binding fold. |
| `W8-127` | `1607_Gewu` | p.631 (301b (309')) | `LOOP5_UNCLEAR_TIER1` | `CORRECTED` | `并别山道啞□士多黎氏作大变化發見之事。便欲蹈其` | `并别山道啞褒士多黎氏作大变化發見之事。便欲蹈其` | High-res tight crop of col 2 clearly reveals crisp woodblock character 褒 (亠 + 保 + 𧘇) between 啞 and 多 (with interlinear 士 to the right), representing Hokkien 'po' in Apóstoles (啞褒士多黎氏). |
| `W8-128` | `1607_Gewu` | p.661 (三百二十六v (pencil 324')) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_VARIANT` | `他乃天地万物之主有無穷之□力至公罰悪人入地獄报善人受报為真正本丘合一无二者也` | `他乃天地万物之主有無穷之□力至公罰悪人入地獄报善人受报為真正本丘合一无二者也` | High-res tight crop of col 10 confirms a sharply inked non-standard woodblock glyph (structured like ⿱十口 with a central vertical stroke through the box) between 之 and 力; clearly carved but not a standard Unicode character. |
| `W8-129` | `1607_Gewu` | p.665 (326v) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_ILLEGIBLE` | `q̃ lo que parescia ya imposible, o, alomenos ` | `q̃ lo que parescia ya imposible, o, alomenos ` | High-res tight crop of line 24 confirms two completely uninked blank letterpress gaps in 'dif icu[ ]toſiſ[ ]mo,' (where 'l' and 'i' failed to ink in the 1607 Manila print). |
| `W8-130` | `1607_Gewu` | p.666 (327r) | `LOOP5_UNCLEAR_TIER1` | `VERIFIED_ILLEGIBLE` | `res dela Real audiẽcia ychãcilleria dest□sysl` | `res dela Real audiẽcia ychãcilleria dest□sysl` | High-res tight crop of lines 1-2 confirms completely uninked letterpress blanks in 'deſt[ ]syslas phil[ ]pi[  ]s' (zero ink on paper for 'a', 'i', 'na'). |
