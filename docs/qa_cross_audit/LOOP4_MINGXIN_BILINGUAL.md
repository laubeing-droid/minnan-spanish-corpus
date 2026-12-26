# Wave 7 Loop 4: Mingxin Baojian (`17_BNE_MSS6040`) Bilingual Alignment Audit

Zero-visual-token folio, chapter, proper-noun, and length-ratio alignment audit of Juan Cobo's bilingual *Beng Sim Po Cam* / *Espejo rico del claro corazón* (315 pages).

## Executive Summary
| Metric | Value |
|---|---:|
| `total_pages` | 315 |
| `bilingual_folio_pairs` | 150 |
| `missing_folio_numbers` | 0 |
| `unpaired_folio_numbers` | 0 |
| `duplicate_folio_sides` | 0 |
| `chapters_detected_of_20` | 20 |
| `spanish_capitulo_headers_found` | 10 |
| `length_or_structure_anomalies` | 9 |
| `proper_noun_multi_sage_mismatches` | 10 |
| `pages_with_unclear_spans` | 11 |
| `total_unclear_spans` | 22 |

### Pairing Phase Verification (`Nr` Spanish Recto vs `Nv` Hanzi Verso)
- **Same-folio (`Nr` ↔ `Nv`)**: 115 sage co-occurrences (`hz_only=106`, `sp_only=22`)
- **Previous-verso (`Nr` ↔ `(N-1)v`)**: 43 sage co-occurrences
- **Next-verso (`Nr` ↔ `(N+1)v`)**: 48 sage co-occurrences
- **Verdict**: `SAME_FOLIO_Nr_Nv`
- **Length ratio (`sp_words / hz_chars`)**: mean = `1.647`, median = `1.647`, stdev = `0.245`
- **Folio range**: `fol. 1`–`fol. 153` | missing=[] | unpaired=[] | duplicates=[]

## 20-Chapter Alignment Map
| Ch | Canonical Title | Found | Folio | v (Hanzi) | r (Spanish) | Hanzi Heading Snippet | Spanish Recto Snippet |
|---:|---|---|---:|---:|---:|---|---|
| 1 | 繼善篇第一 | YES | fol. 7 | p.18 | p.17 | 自然言行相顧貫串無疑所為焉從差誤 / 矣 / 新刋圖相校訛音釋明心寶鑑上卷 / 武林 | En este libro van como encadenadas o ensartadas todas l |
| 2 | 天理篇第二 | YES | fol. 20 | p.44 | p.43 | 爲凶人乎 楚書曰楚国無以爲寶惟善以爲 / 寶 子曰見善如不及見不善如探湯 見 / 賢 | Chousu DiZe en vn Reyno llamado choucoc no hauia cosa / |
| 3 | 順命篇第三 | YES | fol. 24 | p.52 | p.51 | 罪於天無所禱也 / 順命篇第三凡十五條 / 子夏曰死生有命富貴在天 孟子曰行或死之止 | al cielo no tiene que andar pidiendo mercedes. / Cap. 3 |
| 4 | 孝行篇第四 | YES | fol. 26 | p.56 | p.55 | 聰明却受貧年月日時該載定算來由命不由人 / 孝行篇第四凡十九條 / 詩曰父兮生我母兮 | y de agudos Yngenios estan pobres el año y el mes el di |
| 5 | 正己篇第五 | YES | fol. 30 | p.64 | p.63 | 百行之先莫過於孝孝至於天則風雨順時孝至於 / 地則萬物化盛孝至於人則衆福來臻 / 正 | es entre cien bienes el primero no ay cosa mejor que la |
| 6 | 安分篇第六 | YES | fol. 42 | p.88 | p.87 | 以地祇明有正法相継暗有鬼神相隨惟正可守心不可欺 / 戒之戒之 孟子曰世俗所謂不孝者五 | No seas amigo del hombre que no fuere bueno no recibas  |
| 7 | 存心篇第七 | YES | fol. 51 | p.106 | p.105 | 其所出 子曰君子固窮小人窮思濫矣 省喫省用 / 省求人 汪信民常言人常咬得菜根則百事 | y lo que es menester gastar. / Conchu DiZe el hombre vi |
| 8 | 戒性篇第八 | YES | fol. 65 | p.134 | p.133 | 戒性篇第八凡十三條 / 景行録云人性如水水一傾則不可復性一縱則不可反 / 制水者必以 | Cap. 8. De como deuen los hombres refre / nar sus condi |
| 9 | 勤學篇第九 | YES | fol. 69 | p.142 | p.141 | 分說譬如火燒空不救自然滅嗔火亦如是有物遭他 / 藝我心等虛空聽你翻启舌 老子曰上事無 | le respondiere sera como el fuego que arde en vacio que |
| 10 | 訓子篇第十 | YES | fol. 75 | p.154 | p.153 | 訓子篇第十凡十七條 / 司馬溫公曰養子不教父之過訓道〔寸〕不嚴師之惰父教師 / 嚴兩 | Cap. 10. De la doctrina que se deue dar / ala familia.  |
| 11 | 省心篇第十一 | YES | fol. 81 | p.166 | p.165 | 龍王常在世得時休笑失時人大家忍耐和同過知他 / 誰是百年人 瘦地開花〔滿〕晚貧窮發福 | el gouernador delas mangas de agua delamar siempre esta |
| 12 | 立教篇第十二 | YES | fol. 122 | p.248 | p.247 | 立教篇第十二 / 子曰立身有義而孝為本喪其有礼而哀為本戰陣有烈而 / 勇為本治政有理 | Cap. 12. Dela doctrina que se deue / de enseñar. / Conc |
| 13 | 治政篇第十三 | YES | fol. 130 | p.264 | p.263 | 治政篇第十三 / 明道先生曰一命之士苟存心於愛物於人必有所濟 唐太宗 / 御製衣上有 | Cap. 13. Dela rectitud que se a de / tener en el gouier |
| 14 | 治家篇第十四 | YES | fol. 134 | p.272 | p.271 | 足以使人 子曰君子惠而不費勞而不怨慾而不貪泰而 / 不驕威而不猛 孟子曰責難於君謂之 | mandar aotros. / Conchu DiZe el hombre perfecto haciend |
| 15 | 安義篇第十五 | YES | fol. 138 | p.280 | p.279 | 食及吉凶之費皆有品節而莫不均一裁省冗費禁止奢華 / 常須稍存贏餘以備不虞 / 安義篇 | y comida y lo bien y mal gastado en lo qual todo ade au |
| 16 | 遵禮篇第十六 | YES | fol. 139 | p.282 | p.281 | 為親以恩為合欲行楚撻義欲何義濁罵叱喧恩欲何恩 / 恩義既絕鮮不離矣 莊子云兄弟為手足 | los haZe parientes y el bien que se haZe vno aotro los  |
| 17 | 存信篇第十七 | YES | fol. 143 | p.290 | p.289 | 存心篇第十七 / 子曰人而無信不知其可也大車無輗小車無軏其何以行之 / 哉 老子曰人 | Cap. 17. / Conchu DiZe el hombre que no trata verdad no |
| 18 | 言語篇第十八 | YES | fol. 144 | p.292 | p.291 | 言語篇第十八 / 子曰中人以上可以語上也中人以下不可以語上也 可與言 / 而不與之言 | Cap. 18. Delas palabras. / Conchu DiZe elque fuere mas  |
| 19 | 交友篇第十九 | YES | fol. 147 | p.298 | p.297 | 而途說德之棄也 / 交友篇第十九 / 子曰與善人居如入芝蘭之室久而不聞其香則與之化矣 | destruir la virtud. / Cap. 19. Delos amigos que sean de |
| 20 | 婦行篇第二十 | YES | fol. 151 | p.306 | p.305 | 婦行篇第二十 子曰婦人伏於人也是故無專制之義有三從之道在家從父適 / 人從夫夫死從子 | Cap. 20. De las cosas que requiere / tener vna muoer /  |

## Sage & Classical Authority Proper-Noun Co-Occurrence (`Nr` ↔ `Nv`)
| Authority | Both Aligned | Hanzi Only | Spanish Only |
|---|---:|---:|---:|
| `Confucius` | 56 | 21 | 4 |
| `Mencius` | 15 | 3 | 2 |
| `Laozi` | 9 | 6 | 4 |
| `Zhuangzi` | 2 | 4 | 4 |
| `Zisi` | 0 | 0 | 1 |
| `Zengzi` | 2 | 0 | 0 |
| `Yanzi` | 3 | 0 | 0 |
| `Taigong` | 22 | 3 | 3 |
| `Sima_Guang` | 0 | 5 | 1 |
| `Shao_Kangjie` | 1 | 5 | 0 |
| `Zhu_Xi` | 0 | 2 | 0 |
| `Yijing` | 0 | 4 | 0 |
| `Shujing` | 3 | 22 | 2 |
| `Liji` | 1 | 5 | 1 |
| `Xiaojing` | 0 | 0 | 0 |
| `Jingxinglu` | 0 | 23 | 0 |
| `Yishishu` | 1 | 3 | 0 |

## Top 20 Wave 8 Crop Verification Candidates
| # | Score | Category | Folio / Pages | Reason |
|---:|---:|---|---|---|
| 1 | 2.0 | `LENGTH_OR_STRUCTURE_ANOMALY` | fol. 96 (r=p.195, v=p.196) | EMPTY_SIDE (hz=0, sp=0) |
| 2 | 1.9 | `LENGTH_OR_STRUCTURE_ANOMALY` | fol. 4 (r=p.11, v=p.12) | EXTREME_RATIO (ratio=2.311, z=+2.71, hz=103, sp=238) |
| 3 | 1.6 | `LENGTH_OR_STRUCTURE_ANOMALY` | fol. 5 (r=p.13, v=p.14) | EXTREME_RATIO (ratio=2.644, z=+4.07, hz=101, sp=267) |
| 4 | 1.6 | `LENGTH_OR_STRUCTURE_ANOMALY` | fol. 6 (r=p.15, v=p.16) | EXTREME_RATIO (ratio=0.627, z=-4.16, hz=102, sp=64) |
| 5 | 1.6 | `LENGTH_OR_STRUCTURE_ANOMALY` | fol. 28 (r=p.59, v=p.60) | EXTREME_RATIO (ratio=2.149, z=+2.05, hz=114, sp=245) |
| 6 | 1.6 | `LENGTH_OR_STRUCTURE_ANOMALY` | fol. 56 (r=p.115, v=p.116) | EXTREME_RATIO (ratio=2.144, z=+2.03, hz=118, sp=253) |
| 7 | 1.6 | `LENGTH_OR_STRUCTURE_ANOMALY` | fol. 81 (r=p.165, v=p.166) | EXTREME_RATIO (ratio=2.27, z=+2.54, hz=111, sp=252) |
| 8 | 1.6 | `LENGTH_OR_STRUCTURE_ANOMALY` | fol. 127 (r=p.257, v=p.258) | EXTREME_RATIO (ratio=1.118, z=-2.16, hz=136, sp=152) |
| 9 | 1.6 | `LENGTH_OR_STRUCTURE_ANOMALY` | fol. 136 (r=p.275, v=p.276) | EXTREME_RATIO (ratio=1.133, z=-2.10, hz=135, sp=153) |
| 10 | 1.5 | `HIGH_UNCLEAR_SPANS_DENSITY` | p.17 (fol. 7r) | 9 unclear_spans on fol. 7r (chapter_1_spanish): ['[margen] line 1: Conch□ (cropped at right edge)', '[margen] line 2: gran □ (cropped at right edge)'] |
| 11 | 1.25 | `PROPER_NOUN_ALIGNMENT_GAP` | fol. 14 (r=p.31, v=p.32) | Hanzi cites ['Confucius', 'Laozi', 'Jingxinglu'] but Spanish recto cites ['Sima_Guang'] (check for folio shift or paraphrase) |
| 12 | 1.25 | `PROPER_NOUN_ALIGNMENT_GAP` | fol. 35 (r=p.73, v=p.74) | Hanzi cites ['Liji', 'Jingxinglu'] but Spanish recto cites ['Zhuangzi', 'Taigong'] (check for folio shift or paraphrase) |
| 13 | 1.25 | `PROPER_NOUN_ALIGNMENT_GAP` | fol. 42 (r=p.87, v=p.88) | Hanzi cites ['Confucius', 'Mencius'] but Spanish recto cites [] (check for folio shift or paraphrase) |
| 14 | 1.25 | `PROPER_NOUN_ALIGNMENT_GAP` | fol. 47 (r=p.97, v=p.98) | Hanzi cites ['Confucius', 'Laozi', 'Taigong'] but Spanish recto cites [] (check for folio shift or paraphrase) |
| 15 | 1.25 | `PROPER_NOUN_ALIGNMENT_GAP` | fol. 52 (r=p.107, v=p.108) | Hanzi cites ['Confucius', 'Shujing'] but Spanish recto cites [] (check for folio shift or paraphrase) |
| 16 | 1.25 | `PROPER_NOUN_ALIGNMENT_GAP` | fol. 53 (r=p.109, v=p.110) | Hanzi cites ['Shao_Kangjie', 'Shujing'] but Spanish recto cites ['Confucius'] (check for folio shift or paraphrase) |
| 17 | 1.25 | `PROPER_NOUN_ALIGNMENT_GAP` | fol. 56 (r=p.115, v=p.116) | Hanzi cites ['Confucius', 'Zhu_Xi', 'Jingxinglu'] but Spanish recto cites [] (check for folio shift or paraphrase) |
| 18 | 1.25 | `PROPER_NOUN_ALIGNMENT_GAP` | fol. 59 (r=p.121, v=p.122) | Hanzi cites ['Shujing', 'Yishishu'] but Spanish recto cites [] (check for folio shift or paraphrase) |
| 19 | 1.25 | `PROPER_NOUN_ALIGNMENT_GAP` | fol. 135 (r=p.273, v=p.274) | Hanzi cites ['Taigong', 'Sima_Guang'] but Spanish recto cites [] (check for folio shift or paraphrase) |
| 20 | 1.25 | `PROPER_NOUN_ALIGNMENT_GAP` | fol. 137 (r=p.277, v=p.278) | Hanzi cites ['Confucius', 'Sima_Guang'] but Spanish recto cites [] (check for folio shift or paraphrase) |
