# Phase 2 Diplomatic Transcription Summary: `18_BNE_R33396` 《無極天主正教真傳實錄》 (164/164 Pages)

- **Source Record**: Biblioteca Nacional de España (BNE) `R/33396` — *Apología de la Verdadera Religión / Beng Sim Po Cam* companion woodblock print: **《新刻僧師嗃呣𠵸撰無極天主正教真傳實錄》** (Fr. Juan Cobo, O.P., 高母羨 / 嗃呣𠵸, Manila Parián, 1593; earliest surviving Chinese-script Catholic treatise printed in the Philippines)
- **Delivery Scope**: **164 / 164 physical PDF pages** (`p001–p164`, 0 gaps, 0 duplicates), merged from 11 QA-verified shards (`_part_0001_0020` through `_part_0140_0164`)
- **P-04 Boundary Compliance**: Strict 100% adherence. Diplomatic Layer 1 transcription preserves original woodblock orthography, marginalia, foldout cosmological diagrams, and Spanish paratext without injecting DHS `source_M`/`source_R`, `T00–T99` tone codes, or synthetic Hokkien Romanization/Tâi-lô/IPA layers.

---

## 1. Deliverable Inventory & Quantitative Rollup

| Deliverable | Scope | Lines / Pages | Diplomatic Lines (`diplomatic_hanzi_lines`) | Chars | Unclear Spans | Illustrations / Diagrams | Encoding / Hygiene |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| `literature/workspace_p2_cobo_shilu/diplomatic_18_BNE_R33396.jsonl` | `18_BNE_R33396` (`p001–p164`) | 164 lines (136 text-bearing pages) | 1,364 | 29,055 | 39 (across 29 pages) | 28 | UTF-8, LF-only (`cr=0`), 0 backslashes, 0 placeholders, P-04 clean |
| `literature/workspace_p2_cobo_shilu/SHILU_164P_SUMMARY.md` | Delivery catalog, lexical highlights & QA receipts | — | — | — | — | — | UTF-8, LF-only (`cr=0`) |

- **Merged JSONL Size**: `188,479` bytes (`LF=164`, `CR=0`)
- **Merged JSONL SHA-256**: `66905d35b111de106ad8e3b592087b9222ac602770c4c1312b564f8689e693bb`
- **Schema Integrity**: All 164 JSONL records share identical 10-key schema (`source_id`, `pdf_page`, `folio_label`, `section_type`, `chapter_heading`, `diplomatic_hanzi_lines`, `illustrations_or_diagrams`, `minnan_or_loanword_terms`, `unclear_spans`, `notes`).
- **Shard Retention Note**: The 11 source shards (`_part_*.jsonl`) remain untouched in `literature/workspace_p2_cobo_shilu/` for local traceability and may safely be omitted from git commits in favor of `diplomatic_18_BNE_R33396.jsonl` + `SHILU_164P_SUMMARY.md`.

---

## 2. Structural & `section_type` Breakdown (164 Pages)

### 2.1 Logical Book Progression

| PDF Pages | Structural Unit | Notes |
| --- | --- | --- |
| `p001–p015` | Binding, Cover, Modern Flyleaves & 1789 Provenance | BNE leather binding (`R 33396`), pink title slip (`天主教真傳實錄 / 新刻僧師` + Spanish gloss *Rectificacion y mejora de principios naturales*), Fr. Pedro Infante Amaya 1789 Dominican provenance note (`p009–p010`) with blue BNE stamp. |
| `p016–p037` | **章之一**（辯正教真傳章之首） | Opening woodblock illustration (`p016`: Ming literatus and Dominican friar conversing between Chinese pavilion and European church); author byline `新刻僧師嗃呣𠵸撰無極天主正教真傳實錄章之一`. |
| `p038–p059` | **章之二**（論真有一位無極為萬物之始也） | Natural theology, critiques of Neo-Confucian `太極`/`太虛`, references to `明心宝鑑` (`p057`), `真治媽祖` (`p051`), `寮氏` (*Dios*, `p058–p059`), and `礼音氏` (`p058`). |
| `p060–p071` | **章之三**（謂無極之事情） | Divine attributes; cites `亞遇是塵` (St. Augustine, `p062`). `p071` transitions into Chapter 4. |
| `p071–p095` | **章之四**（論地理之事情） + **4 Foldout Cosmological Diagrams** | Text (`p071–p077`, `p090–p095`; note woodblock center-margin misprint `章之五` on `p092–p095` while text still belongs to Ch. 4) bracketing 4 full-spread woodblock foldouts (`p080`, `p083`, `p086`, `p089`) and their 8 showthrough versos (`p078–p079`, `p081–p082`, `p084–p085`, `p087–p088`): (1) `p080` Ten-Sphere Ptolemaic Cosmos (`第一重月輪之天`..`第十重`); (2) `p083` Flat-Earth refutation & 360° Pacific World Map (`大明国`, `東洋呂宋`, `日本国`, `西洋蔴力甲`, `微色果` [México]); (3) `p086` Horizon geometry, candle-shadow proofs & lunar eclipse diagram; (4) `p089` 90° Quadrant (`舖` distance reckoning: `六千三百舖`) & global mountain/water hydrology. |
| `p096–p107` | **章之五**（論世界萬物之事實） | Cosmology & natural philosophy (`p098–p101` carry woodblock center-margin misprint `章之四` while text belongs to Ch. 5). |
| `p107–p114` | **章之六**（論下地草木等之物類） | Botany and plant teleology. |
| `p114–p122` | **章之七**（論下地禽獸之事情） | Zoology and animal faculties (`啞難` [Adam], `p117`; `神魂`, `p121`). |
| `p122–p144` | **章之八**（論世間禽獸之知所飲食） | Animal diet and marine/terrestrial fauna (`蟳`, `蚶`, `虼蚤`, `鱷魚`, `貉`). |
| `p144–p150` | **章之九**（論世間禽獸之知所用藥） + **卷末高母羨自跋** | Medicinal instincts of animals (`西理羅仔`, `烏尾鸛`, `佛郎機國`); closes on `p150` (`叶六十二a`) with Juan Cobo's signed colophon (`本廟僧羨遵述古典辨析唐字校正数章梓以廣傳焉...適奉委國度之役候来年再加詳盡`, referencing his 1592/1593 diplomatic mission to Japan). |
| `p151–p164` | **卷尾西文副文本層與館藏護葉** | Blank verso (`p151–p152`), Spanish *Soneto* (`p153`), colonial Spanish marginalia, provenance & ownership notes (`p154–p159`, incl. Eugenio Miranda `p156` and *Libro Para pocos y para todos* `p157`), rear endpapers and BNE shelfmark labels (`p160–p164`). |

### 2.2 `section_type` Frequency Rollup

| `section_type` | Pages | Page Ranges |
| --- | ---: | --- |
| `WOODBLOCK_TEXT_PRIMARY` | 60 | `90–149` |
| `MAIN_TEXT` | 20 | `17–20, 62–77` |
| `BODY_TEXT` | 20 | `21–37, 39–41` |
| `MAIN_TEXT_HANZI` | 20 | `42–61` |
| `BLANK_FLYLEAF` | 8 | `4–7, 12–15` |
| `FOLDOUT_VERSO_SHOWTHROUGH` | 8 | `78–79, 81–82, 84–85, 87–88` |
| `PARATEXT_NOTE_SPANISH` | 6 | `154–159` |
| `FOLDOUT_DIAGRAM_PRIMARY` | 4 | `80, 83, 86, 89` |
| `VERSO_SHOWTHROUGH` | 2 | `8, 11` |
| `PROVENANCE_NOTE` | 2 | `9–10` |
| `PARATEXT_VERSO_SHOWTHROUGH` | 2 | `152, 160` |
| `PARATEXT_SHELFMARK_ENDPAPER` | 2 | `161, 164` |
| `MODERN_FLYLEAF_BLANK` | 2 | `162–163` |
| `BINDING_COVER` | 1 | `1` |
| `TITLE_COVER` | 1 | `2` |
| `MODERN_FLYLEAF` | 1 | `3` |
| `TITLE_AND_MAIN_TEXT` | 1 | `16` |
| `CHAPTER_START` | 1 | `38` |
| `WOODBLOCK_COLOPHON_PRIMARY` | 1 | `150` |
| `WOODBLOCK_VERSO_BLANK_SHOWTHROUGH` | 1 | `151` |
| `PARATEXT_SONNET_SPANISH` | 1 | `153` |
| **Total** | **164** | **`1–164`** |

---

## 3. Notable Hokkien / Manila Lexical & Phonetic Highlights

Across the 164 pages, `235` tagged occurrences (`66` unique entries in `minnan_or_loanword_terms`) document late-16th-century Manila Hokkien–Spanish contact terminology and regional maritime lexicon:

- **Hokkien Phonetic Transcriptions of Spanish / Proper Names**:
  - `嗃呣𠵸` (`p16`): Hokkien phonetic rendering of *Cobo* (Fr. Juan Cobo, O.P.; signed `本廟僧羨` on `p150`)
  - `民希蠟` (`p16`): *Manila* (matching early Manila Hokkien usage in HAB Vol 12)
  - `佛郎機` (`p23, 25, 39, 50, 58`) / `佛郎機國` (`p146`): Spaniards / *Franks*
  - `寮氏` (`p58–p59`): *Dios* (God)
  - `亞遇是塵` (`p62`): *Agustín* (St. Augustine)
  - `啞難` (`p117`): *Adán* (Adam)
  - `蔴力甲` (`p83`, Pacific world map): *Malacca* (Melaka); `微色果` (`p83`): *México*; `馬勝甲` (`p93`)
  - `礼音氏` (`p58`), `西理羅仔` (`p145`)
- **Manila Chinese Community, Religious & Maritime Hokkien Lexicon**:
  - Ecclesiastical & doctrinal terms: `天主` (×63), `僧` (×31), `無極` (×29), `太極` (×13), `尊僧` (×7), `僧師` (×6), `無極天主` (×3), `和尚王` (`p16`), `僧廟` (`p19`), `大僧` (`p46, 53`), `真治媽祖` (`p51`)
  - Maritime, ethnographic & dialectal vocabulary: `唐人` (`p40, 73`), `唐民` (`p19`), `唐字` (`p37, 150`), `唐文` (`p37`), `土番` (`p40`), `行舡` & `把梢` (`p48`), `舖` (10-li stage unit, `p89`), `蟳` (×3, `p132–134`), `蚶` (×3, `p132–133, 139`), `虼蚤` (`p133–134`), `鱷魚` (`p136–138`), `烏尾鸛` (`p146`).

---

## 4. QA Audit Receipts

- **Audit Coverage**: `qa-wave1` independent blind spot-check **PASS** across **all 11 shards** (`p001–p020`, `p021–p041`, `p042–p061`, `p062–p082`, `p083–p086`, `p087–p103`, `p104–p111`, `p112–p119`, `p120–p129`, `p130–p139`, `p140–p164`).
- **Divergence Rate**: `0–1%` character-level divergence against high-resolution plates; woodblock center-margin misprints (`p092–p095` carved `章之五`, `p098–p101` carved `章之四`) explicitly preserved and annotated.
- **Post-Merge Verification (`merge-shilu`)**:
  - Exact line count: `164` lines, strictly ordered `pdf_page` `1..164` (`0` gaps, `0` duplicates).
  - JSON validity: `164/164` lines parsed cleanly; `0` placeholders (`todo` hits on `p157` verified as Spanish *todo/todos* in *Libro Para pocos y para todos*).
  - Encoding hygiene: UTF-8, LF-only (`CR=0`), `0` raw backslashes, `0` P-04 boundary violations.
  - SHA-256 (`diplomatic_18_BNE_R33396.jsonl`): `66905d35b111de106ad8e3b592087b9222ac602770c4c1312b564f8689e693bb`.
