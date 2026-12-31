# Full-Corpus Read-Only Index (`corpus_index/`)

Zero-bloat, L12-compliant read-only index over all sealed diplomatic
corpus files committed in this repository (1592–1838).

## Summary

- **Schema version**: `2.0.0`
- **Books indexed**: `19`
- **Year span**: `1592-1838`
- **Source files**: `1130`
- **Total pages indexed**: `5753`
- **Total searchable records**: `107308`
- **Wave 8 overlay patches active**: `339` (`314` overlaid records)
- **Canonical section taxonomy**: `docs/qa_cross_audit/section_type_taxonomy.json` (8 canonical categories)
- **DHS v2 M4 & Tone-Lock**: `3957` matched DHS records, `44` specialist-adjudicated records, `20373` tone-decoded DHS records (`APPROVED_LOCKED_20261223`)
- **Search Engine v2**: `910` Hanzi Trad/Simp/Historical variant groups (`1943` characters), fuzzy `--tailo` Hokkien query expansion, lazy `--with-gloss` join (`12` books / `52304` plain-Chinese gloss records), and XLSX/BibTeX/Chicago publication exports
- **L12 Compliance**: Reads ONLY git-committed diplomatic files and L12-pure M4 manuscript-ink resolutions; NEVER reads `UST.md`, `m4_assembled/`, `_external_refs/`, or page images.

## Indexed Books

| Book ID | Year | Language Scope | Files | Pages | Records | Title |
| --- | ---: | --- | ---: | ---: | ---: | --- |
| `01_DHS_Hispanico_Sinicum` | c. 1626-1642 | Spanish-Hokkien-Mandarin | 1103 | 1103 | 21235 | 《西班牙—华语辞典》 Dictionario Hispánico Sinicum (UST Manila) |
| `02_UB_Ms1027` | c. 1620 | Spanish-Hokkien | 3 | 122 | 1370 | 《漳州话语法》 Arte de la Lengua Chio Chiu (UB Ms. 1027) |
| `22_AUST_Tomo211` | c. 1716-1720 | Spanish-Hokkien | 1 | 10 | 555 | 《漳州话天主教教理问答 / 生理人语法》残页 (AUST Folletos Tomo 211) |
| `20_Angelica_Ms60` | 1604 | Hokkien-Spanish | 3 | 169 | 1077 | 《华语—西班牙语辞典》罗马本 Dictionarium Sino-Hispanicum (Angelica Ms. 60) |
| `19_BnF_Chinois9276` | 1604 | Hokkien-Spanish | 2 | 178 | 1039 | 《华语—西班牙语辞典》巴黎平行本 Dictionarium Sino-Hispanicum (BnF Chinois 9276) |
| `HAB_14vols` | c. 1600-1620s | Hokkien-Chinese-Spanish | 5 | 461 | 4885 | 《奥古斯特公爵图书馆菲律宾唐人手稿》14册 (HAB Cod. Guelf. 91.2 Extrav. 01-14) |
| `18_BNE_R33396` | 1593 | Chinese-Hokkien | 1 | 164 | 1748 | 《无极天主正教真传实录》 Bian zhengjiao zhenchuan shilu (Juan Cobo, BNE R/33396) |
| `17_BNE_MSS6040` | c. 1592 | Chinese-Spanish | 1 | 315 | 4122 | 《明心宝鉴》汉西对译 Beng Sim Po Cam (Juan Cobo, BNE MSS/6040) |
| `21_ONB_Sin282A_131DA152` | 1606 | Chinese-Hokkien-Spanish | 1 | 559 | 5201 | 《新刊僚氏正教便览》 Memorial de la vida christiana en lengua china (Domingo de Nieva, ONB Sin 282-A) |
| `B02_ONB_101F7281` | 1607 | Chinese-Hokkien-Spanish | 1 | 677 | 6273 | 《新刊格物穷理便览》 Símbolo de la fe en lengua y letra china (Tomás Mayor, ONB 101.F.7281) |
| `B03_BAV_RiservaV73_1593` | 1593 | Chinese-Hokkien-Spanish | 1 | 62 | 552 | 1593 汉文《基督教教義》(Doctrina Christiana en letra y lengua China, BAV Riserva.V.73) |
| `B05_AUST_Tomo214Bis` | 17th-19th c. | Spanish-Hokkien | 1 | 10 | 476 | Vocabulario Español-Chino del dialecto de Emuy con letras romanas (AUST Tomo 214 Bis) |
| `B06_AUST_Tomo216` | 17th-19th c. | Spanish-Hokkien | 1 | 20 | 2006 | Vocabulario de la Lengua Española y China (AUST Libros Tomo 216, 20p sample; cf. Döhla 2025 VLEC Libros 216 [214 bis]) |
| `B08_Bayer_1730_v1` | 1730 | Latin-Chinese-Hokkien | 1 | 402 | 11729 | Museum Sinicum, Vol. 1 (T. S. Bayer, St. Petersburg) |
| `B08_Bayer_1730_v2` | 1730 | Latin-Chinese-Hokkien | 1 | 410 | 11602 | Museum Sinicum, Vol. 2 (T. S. Bayer, St. Petersburg) |
| `B09_Diaz_1643_Leiden` | 1643 | Mandarin-Spanish | 1 | 251 | 14582 | Vocabulario de letra China con la explicacion Castellana (Francisco Díaz, Leiden Ms.) |
| `B09_Diaz_1643_SBB` | 1643 | Mandarin-Spanish-Latin | 1 | 612 | 7179 | Vocabulario de letra China con la explicacion Castellana (Francisco Díaz, SBB Berlin Ms.) |
| `B10_Varo_1703` | 1703 | Spanish-Mandarin | 1 | 147 | 7110 | Arte de la lengua Mandarina (Francisco Varo, Canton) |
| `B12_Dyer_1838` | 1838 | English-Hokkien | 1 | 81 | 4567 | A Vocabulary of the Hok-këèn Dialect & Treatise on the Hok-këèn Tones (Samuel Dyer, Malacca) |

## CLI Usage

```bash
# Rebuild corpus_manifest.json (v2.0.0) + CORPUS_INDEX_README.md (read-only over sealed files)
python literature/tools/corpus_search.py --build

# Optional: build local SQLite FTS5 cache (kept untracked in corpus_index/.cache/)
python literature/tools/corpus_search.py --build --build-cache

# Trad/Simp/Historical Hanzi variant search (default ON; use --exact for strict ink-only)
python literature/tools/corpus_search.py --hanzi 妈祖
python literature/tools/corpus_search.py --hanzi 明心宝鉴 --limit 10
python literature/tools/corpus_search.py --hanzi 僚氏 --exact

# Fuzzy modern Tâi-lô / POJ -> 17th-c. Spanish-Hokkien & Dyer query
python literature/tools/corpus_search.py --tailo tsúi --limit 15
python literature/tools/corpus_search.py --tailo khit --source DHS

# Lazy Plain-Chinese derived gloss join + publication exports (XLSX / BibTeX / Chicago)
python literature/tools/corpus_search.py --hanzi 船 --source UB_Ms1027 --with-gloss
python literature/tools/corpus_search.py --gloss Dios --with-gloss --limit 25 \
  --export-xlsx out.xlsx --export-bibtex out.bib --export-chicago out_chicago.txt
```

## Wave 8 Overlay Traceability

If `docs/qa_cross_audit/wave8_overlay_patches.jsonl` is present, `corpus_search.py`
joins correction patches read-only at query/build time while preserving the original
`diplomatic_line` untouched alongside `overlay_text` and `overlay_status`.
