# minnan-spanish-corpus · Corpus histórico bilingüe minnan–español (1592–1838)

> El texto chino ([README.md](README.md)) es la versión canónica.

[简体中文](README.md) | [English](README.en.md) | [Español](README.es.md)

Este repositorio organiza **19 unidades archivísticas y de corpus** (1592–1838) relacionadas con el hokkien temprano (minnan) y el mandarín de finales de los Ming y principios de los Qing —diccionarios, gramáticas, catecismos, traducciones chino–españolas y manuscritos sangleyes de Manila—, con **5.753 posiciones de página digital / 107.308 registros con ID único** (`0` colisiones).

> **Nota sobre el recuento de unidades (A21)**: Las **19 unidades** **no** equivalen a 19 libros completos independientes. Incluyen 3 muestras públicas parciales (`B05` 10 págs., `B06` 20 págs., `AUST Tomo 211` 10 págs.), los 2 volúmenes de Bayer (`v1`/`v2`) por separado, 2 copias manuscritas de Francisco Díaz (Leiden `Acad. 229` y Cracovia/antiguo Berlín `Berol. Ms. sin. 13`, `SBB PPN3358707539`), los 14 volúmenes de HAB Wolfenbüttel agrupados en 1 unidad y `B03` (*Doctrina Christiana* de 1593, transcrita a partir del facsímil fotográfico de UST de 1951; autoría debatida).

**Límites importantes antes de usar el corpus**:
- Las transcripciones diplomáticas son **textos de trabajo asistidos por visión de IA**, complementados por **339 parches de revisión local** (`315` vinculados de forma exacta y única a `314` registros; `24` ambiguos rechazados automáticamente; todos etiquetados `ai_visual_crop_unverified_by_human_expert`). **No sustituyen los originales de archivo ni las ediciones críticas humanas** (véase [Alcance y límites](docs/SCOPE_AND_LIMITS.md)).
- La capa derivada de glosas (`derived_layers/spanish_latin_zh_glosses/`, `52.304` registros únicos) ofrece únicamente **pistas léxicas automáticas no verificadas** (`human_verified_count=0`), NO traducciones humanas revisadas.
- Límites de exportación abierta (A19): **CLDF 1.2** (`exports/cldf/`, `90.408` formas) solo ha superado pruebas internas en Python y **aún no se ha ejecutado `pycldf validate`**; **TEI P5 XML** (`exports/tei/`, 20 archivos) está bien formado en XML pero **no validado contra Relax NG `tei_all.rng`**, `01_DHS` solo incluye folios representativos y las versiones de imagen de archivo no están fijadas permanentemente.
- Los textos originales de los siglos XVI–XIX pertenecen al dominio público, pero los facsímiles modernos y digitalizaciones tienen derechos de autor y **no se distribuyen en este repositorio**.
- Los manuscritos en `docs/papers/` y las bases temáticas son **borradores de trabajo** sin revisión por pares externa ni publicación en revistas.

**Registros de auditoría independiente y rectificación (2026-12-31)**:
- [Auditoría independiente de evidencia (A01–A21, original sellado)](docs/papers/AUDIT_20261231_INDEPENDENT_EVIDENCE_REVIEW.md)
- [Matriz de rectificación A01–A21](docs/papers/REMEDIATION_MATRIX_A01_A21_20261231.md)
- [Cola prioritaria de verificación por expertos humanos](docs/papers/EXPERT_VERIFICATION_QUEUE_20261231.md)
- [Registro de verificación bibliográfica y de signaturas (158 entradas)](docs/papers/REFERENCE_VERIFICATION_LEDGER_20261231.md)

---

## 1. Estructura del repositorio

Para lectura directa consulte **`reading_editions/`**; para consultas programáticas utilice **`literature/workspace_*/`** o **`literature/tools/corpus_search.py`**.

```text
minnan-spanish-corpus/
├── reading_editions/            # Ediciones legibles en Markdown para las 19 unidades del corpus
├── literature/
│   ├── workspace_m1_dhs306/     # Base sellada DHS págs. 835–1140
│   ├── workspace_m2_dhs834/     # Base sellada de lectura ciega DHS págs. 0030–0834 y capa suplementaria
│   ├── workspace_p2_*/          # 8 unidades troncales (Mingxin, Shilu, Bianlan, Angelica/BnF, UB 1027, HAB 14 vols, Tomo 211)
│   ├── workspace_ext_*/         # 10 unidades ampliadas (B03 Doctrina, B02 Gewu, B05–B12) en JSONL diplomático
│   └── tools/                   # Búsqueda CLI, visor local sin conexión, exportadores CLDF/TEI y paquetes de artículos
├── derived_layers/              # Capa aislada: 52.304 pistas léxicas automáticas no verificadas (sin tocar tinta original)
├── docs/
│   ├── qa_cross_audit/          # Parches Wave 8 (315 exactos / 24 rechazados) y auditoría de vinculación
│   ├── comparative_editions/    # Cotejos paralelos (COMP_01 Angelica×BnF, COMP_02 Díaz, COMP_03 Trilogía de Manila)
│   ├── empirical_audits/        # Borradores de auditoría cuantitativa (AUDIT_01–04)
│   ├── thematic_databases/      # Bases de datos temáticas derivadas (DB_01–04)
│   ├── papers/                  # Cinco artículos de trabajo, registros de auditoría, claim_audits/, submission_packages/
│   └── bibliography_indices/    # Índices bibliográficos y seguimiento de fuentes faltantes
├── exports/                     # CLDF 1.2 (sin pycldf validate) y TEI P5 XML (sin tei_all.rng)
├── corpus_index/                # Índice maestro (corpus_manifest.json) y mapa de migración de record_id
├── tests/                       # Pruebas automáticas de regresión (incluidas verificaciones A01–A21)
├── archive/                     # Documentos históricos de traspaso y archivos de proceso
└── architect_gatekeeper.py      # Verificador inmutable de integridad estructural de DHS
```

---

## 2. Las 19 unidades archivísticas y de corpus (`reading_editions/` × JSONL sellado)

| # | Fecha | Unidad de corpus | Signatura y nota de alcance | Págs. | Edición de lectura | Base diplomática sellada |
| :---: | :---: | --- | --- | ---: | --- | --- |
| 01 | c. 1592 | *Beng Sim Po Cam* (*Mingxin Baojian*) | BNE MSS/6040 | 315 | [01_明心宝鉴.md](reading_editions/01_1592_明心宝鉴_Mingxin_Baojian.md) | [diplomatic_17_BNE_MSS6040.jsonl](literature/workspace_p2_cobo_mingxin/diplomatic_17_BNE_MSS6040.jsonl) |
| 02 | 1593 | *Doctrina Christiana* (`B03`, facsímil UST 1951) | BAV Riserva V.73 (autoría debatida) | 62 | [02_B03_基督教教义.md](reading_editions/02_1593_B03_基督教教义_Doctrina_Christiana.md) | [B03_Doctrina_1593_full.jsonl](literature/workspace_ext_b03_doctrina1593/B03_Doctrina_1593_full.jsonl) |
| 03 | 1593 | *Shilu* (*Apología de la verdadera religión*) | BNE R/33396 | 164 | [03_真传实录.md](reading_editions/03_1593_无极天主正教真传实录_Shilu.md) | [diplomatic_18_BNE_R33396.jsonl](literature/workspace_p2_cobo_shilu/diplomatic_18_BNE_R33396.jsonl) |
| 04 | 1604 | *Dictionarium Sino-Hispanicum* (copia de Roma) | Biblioteca Angelica, Ang. lat. 60 | 169 | [04_罗马安杰利卡辞典.md](reading_editions/04_1604_罗马安杰利卡辞典_Angelica_Ms60.md) | [workspace_p2_angelica60/](literature/workspace_p2_angelica60/) |
| 05 | 1604 | *Dictionarium Sino-Hispanicum* (copia de París) | BnF Chinois 9276 | 178 | [05_巴黎国家图书馆辞典.md](reading_editions/05_1604_巴黎国家图书馆辞典_BnF_Chinois9276.md) | [workspace_p2_bnf9276/](literature/workspace_p2_bnf9276/) |
| 06 | 1606 | *Memorial de la vida christiana* (*Bianlan*) | ÖNB Sin 282-A (incl. 2 págs. de calibración) | 559 | [06_正教便览.md](reading_editions/06_1606_新刊僚氏正教便览_Bianlan.md) | [diplomatic_21_ONB_Sin282A_131DA152.jsonl](literature/workspace_p2_onb_bianlan/diplomatic_21_ONB_Sin282A_131DA152.jsonl) |
| 07 | 1607 | *Símbolo de la fe* (*Gewu Qiongli Bianlan*, `B02`) | ÖNB Sin 267-A (`101F7281`) | 677 | [07_B02_格物穷理便览.md](reading_editions/07_1607_B02_新刊格物穷理便览_Gewu.md) | [diplomatic_B02_ONB_101F7281_677p.jsonl](literature/workspace_ext_b02_gewu/diplomatic_B02_ONB_101F7281_677p.jsonl) |
| 08 | c. 1620 | *Arte de la lengua chio chiu* (MS de Barcelona) | UB CRAI Ms. 1027 | 122 | [08_巴塞罗那闽南语语法.md](reading_editions/08_1620_巴塞罗那闽南语语法_UB_Ms1027.md) | [workspace_p2_ub1027/](literature/workspace_p2_ub1027/) |
| 09 | c. 1626–1646 | *Dictionario Hispánico Sinicum* (DHS) | AUST Libros Tomo 215 (datación previa: 1626–1642) | 1.103 | [09_西班牙华语辞典_DHS.md](reading_editions/09_1626_西班牙华语辞典_DHS.md) | [workspace_m2_dhs834/](literature/workspace_m2_dhs834/) |
| 10 | c. 1600s | *Manuscritos chinos de Filipinas*, vols. 1–14 | HAB 91.2 Extrav 01–14 (14 vols. = 1 unidad) | 461 | [10_HAB唐人手稿14册.md](reading_editions/10_1600s_沃尔芬比特尔唐人手稿14册_HAB_14vols.md) | [workspace_p2_hab/](literature/workspace_p2_hab/) |
| 11 | comp. 1643 | *Vocabulario de letra china* (Díaz, Leiden `B09`) | Leiden Acad. 229 (1 de 2 copias) | 251 | [11_B09_迪亚斯莱顿本.md](reading_editions/11_1643_B09_迪亚斯官话辞典_莱顿本_Diaz_Leiden.md) | [diplomatic_B09_Diaz_1643_Leiden_251p.jsonl](literature/workspace_ext_b09_diaz_leiden/diplomatic_B09_Diaz_1643_Leiden_251p.jsonl) |
| 12 | copia s. XVII | *Vocabulario de letra china* (Díaz, Cracovia/Berlín `B09`) | Berol. Ms. sin. 13 (`SBB PPN3358707539`) | 612 | [12_B09_迪亚斯柏林本.md](reading_editions/12_1643_B09_迪亚斯官话辞典_柏林本_Diaz_SBB.md) | [diplomatic_B09_Diaz_1643_SBB_612p.jsonl](literature/workspace_ext_b09_diaz_sbb/diplomatic_B09_Diaz_1643_SBB_612p.jsonl) |
| 13 | 1703 | *Arte de la lengua Mandarina* (Varo `B10`) | BSB `bsb00074389` (Cantón 1703) | 147 | [13_B10_万济国官话语法.md](reading_editions/13_1703_B10_万济国官话语法_Varo_1703.md) | [diplomatic_B10_Varo_1703_147p.jsonl](literature/workspace_ext_b10_varo1703/diplomatic_B10_Varo_1703_147p.jsonl) |
| 14 | c. 1716 | Fragmentos de *Cathecismo / Arte Sangley* | AUST Tomo 211 (muestra pública de 10 págs.) | 10 | [14_马尼拉闽南语语法残本.md](reading_editions/14_1716_马尼拉闽南语语法残本_AUST_Tomo211.md) | [workspace_p2_aust211/](literature/workspace_p2_aust211/) |
| 15 | ss. XVII–XIX | *Vocabulario Español–Chino* (`B05`, ES→NAN) | AUST Tomo 214 Bis (muestra de 10 págs.; véase A21) | 10 | [15_B05_厦门话西汉辞典样页.md](reading_editions/15_1700s_B05_厦门话西汉辞典样页_AUST_Tomo214Bis.md) | [diplomatic_B05_AUST_Tomo214Bis_10p.jsonl](literature/workspace_ext_b05_aust214bis/diplomatic_B05_AUST_Tomo214Bis_10p.jsonl) |
| 16 | ss. XVII–XIX | *Vocabulario Español–Chino N.º 1.º* (`B06`, ES→NAN) | AUST Tomo 216 (muestra de 20 págs.; `Libros 216 [214 bis]` por confirmar) | 20 | [16_B06_闽粤汉西辞典样页.md](reading_editions/16_1700s_B06_闽粤汉西辞典样页_AUST_Tomo216.md) | [diplomatic_B06_AUST_Tomo216_20p.jsonl](literature/workspace_ext_b06_aust216/diplomatic_B06_AUST_Tomo216_20p.jsonl) |
| 17 | 1730 | *Museum Sinicum*, vol. 1 (Bayer `B08`) | San Petersburgo 1730 v1 (1 de 2 vols.) | 402 | [17_B08_拜尔博物志卷一.md](reading_editions/17_1730_B08_拜尔中国博物志_卷一_Bayer_v1.md) | [diplomatic_B08_Bayer_1730_v1_402p.jsonl](literature/workspace_ext_b08_bayer1730/diplomatic_B08_Bayer_1730_v1_402p.jsonl) |
| 18 | 1730 | *Museum Sinicum*, vol. 2 (Bayer `B08`) | San Petersburgo 1730 v2 (2 de 2 vols.) | 410 | [18_B08_拜尔博物志卷二.md](reading_editions/18_1730_B08_拜尔中国博物志_卷二_Bayer_v2.md) | [diplomatic_B08_Bayer_1730_v2_410p.jsonl](literature/workspace_ext_b08_bayer1730/diplomatic_B08_Bayer_1730_v2_410p.jsonl) |
| 19 | 1838 | *Vocabulary of the Hok-këen Dialect* (Dyer `B12`) | Malaca 1838 | 81 | [19_B12_戴尔漳州话词汇.md](reading_editions/19_1838_B12_戴尔漳州话词汇_Dyer_1838.md) | [diplomatic_B12_Dyer_1838_81p.jsonl](literature/workspace_ext_b12_dyer1838/diplomatic_B12_Dyer_1838_81p.jsonl) |

---

## 3. Comandos frecuentes

```bash
# 1. Búsqueda por CLI (variantes hanzi, Tâi-lô y pistas léxicas no verificadas)
python literature/tools/corpus_search.py --hanzi 妈祖 --hanzi-fuzzy
python literature/tools/corpus_search.py --tailo khit --year-range 1592-1650
python literature/tools/corpus_search.py --gloss Dios --source 17_BNE_MSS6040 --with-gloss

# 2. Reconstruir índice, exportaciones CLDF/TEI o paquetes de artículos
python literature/tools/corpus_search.py --build
python literature/tools/export_cldf_tei.py
python literature/tools/export_papers_submission.py

# 3. Ejecutar verificador de integridad y pruebas unitarias
python architect_gatekeeper.py
python -X utf8 -m unittest discover -s tests
```

Más documentación: [Uso](docs/USAGE.es.md) · [Esquema de datos](docs/DATA_SCHEMA.md) · [Metodología](docs/METHODOLOGY.md) · [Registro de cambios](CHANGELOG.md).

---

## 4. Principios, licencia y citación

- **Separación diplomática**: Los archivos JSONL sellados nunca se modifican; los parches locales residen en [`docs/qa_cross_audit/wave8_overlay_patches.jsonl`](docs/qa_cross_audit/wave8_overlay_patches.jsonl) (`315` exactos / `24` rechazados; véase [`OVERLAY_BINDING_AUDIT_20261231.md`](docs/qa_cross_audit/OVERLAY_BINDING_AUDIT_20261231.md)).
- **Lagunas explícitas**: La tinta ilegible se marca con `□` sin conjeturas (p. ej., las 7 lagunas visibles en el facsímil de 1951 de `B03` en `f.11v`/`f.30v` figuran en [`B03_VATICAN_SPOT_CHECK_LIST.md`](literature/workspace_ext_b03_doctrina1593/B03_VATICAN_SPOT_CHECK_LIST.md)).
- **Licencia y citación**: Transcripciones, código y documentación bajo **[CC BY-NC-SA 4.0](LICENSE)**; los facsímiles modernos pertenecen a sus titulares de derechos y no se redistribuyen aquí. Véanse [`CITATION.cff`](CITATION.cff), [`.zenodo.json`](.zenodo.json) y [`exports/cldf/sources.bib`](exports/cldf/sources.bib).
