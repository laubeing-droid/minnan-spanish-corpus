# minnan-spanish-corpus · Early Minnan–Spanish Historical Corpus Workspace (1592–1838)

> The Chinese README ([README.md](README.md)) is canonical.

[简体中文](README.md) | [English](README.en.md) | [Español](README.es.md)

This repository organizes **19 archival/corpus units** (1592–1838) related to early Hokkien (Southern Min) and Late-Ming / Early-Qing Mandarin—dictionaries, grammars, catechisms, Chinese–Spanish translations, and Manila Sangley manuscripts—indexing **5,753 digital page positions / 107,308 unique-ID machine-readable records** (`0` ID collisions).

> **Corpus-Unit Scope Note (A21)**: The **19 archival/corpus units** are **not** 19 independent complete books. They include 3 partial public samples (`B05` 10 pp., `B06` 20 pp., `AUST Tomo 211` 10 pp.), Bayer's *Museum Sinicum* indexed as 2 volumes (`v1`/`v2`), Francisco Díaz's dictionary indexed as 2 manuscript copies (Leiden `Acad. 229` and Kraków/former-Berlin `Berol. Ms. sin. 13`, `SBB PPN3358707539`), the 14 HAB Wolfenbüttel manuscripts grouped as 1 unit, and `B03` (1593 *Doctrina Christiana*, transcribed from the 1951 UST photographic facsimile; authorship debated).

**Important Boundaries Before Use**:
- Diplomatic transcriptions are **AI vision-assisted working texts** paired with **339 localized visual-crop overlay patches** (`315` exact-unique-bound to `314` records; `24` ambiguous patches refused automatic attachment; all marked `ai_visual_crop_unverified_by_human_expert`). They **do not replace archival originals or human critical editions** (see [Scope & Limits](docs/SCOPE_AND_LIMITS.md)).
- The derived gloss layer (`derived_layers/spanish_latin_zh_glosses/`, `52,304` unique records) provides **machine-unverified lexical hints only** (`human_verified_count=0`), NOT human-verified translations.
- Open-format export boundaries (A19): **CLDF 1.2** (`exports/cldf/`, `90,408` forms) passes internal Python tests only and **has not yet been run through `pycldf validate`**; **TEI P5 XML** (`exports/tei/`, 20 files) is XML well-formed only and **has not yet been validated against Relax NG `tei_all.rng`**, with `01_DHS` exported as representative-folio indexed only and archival image versions not permanently bound.
- Original 16th–19th c. texts are in the public domain, but modern facsimiles and library scans are copyright-restricted and **are NOT distributed in this repository**.
- Working papers in `docs/papers/` and thematic datasets are **work-in-progress research drafts**, have **not** undergone external peer review, and are not published journal articles.

**Independent Audit & Remediation Governance (2026-12-31)**:
- [Independent Evidence Review (A01–A21, frozen original)](docs/papers/AUDIT_20261231_INDEPENDENT_EVIDENCE_REVIEW.md)
- [A01–A21 Remediation Matrix](docs/papers/REMEDIATION_MATRIX_A01_A21_20261231.md)
- [Human Expert Verification Queue](docs/papers/EXPERT_VERIFICATION_QUEUE_20261231.md)
- [External Reference & Shelfmark Verification Ledger (158 entries)](docs/papers/REFERENCE_VERIFICATION_LEDGER_20261231.md)

---

## 1. Repository Layout

Browse readable texts in **`reading_editions/`**; query sealed machine-readable JSONLs in **`literature/workspace_*/`** or via **`literature/tools/corpus_search.py`**.

```text
minnan-spanish-corpus/
├── reading_editions/            # Human-readable Markdown editions for all 19 corpus units
├── literature/
│   ├── workspace_m1_dhs306/     # Sealed DHS pp. 835–1140 diplomatic base
│   ├── workspace_m2_dhs834/     # Sealed DHS pp. 0030–0834 blind-read base & supplementary layer
│   ├── workspace_p2_*/          # Core 8 units (Mingxin, Shilu, Bianlan, Angelica/BnF, UB 1027, HAB 14 vols, Tomo 211)
│   ├── workspace_ext_*/         # Extended 10 units (B03 Doctrina, B02 Gewu, B05–B12) diplomatic JSONLs
│   └── tools/                   # CLI search, local offline workbench, CLDF/TEI & paper export tools
├── derived_layers/              # Isolated derived layer: 52,304 machine-unverified lexical hints (raw ink untouched)
├── docs/
│   ├── qa_cross_audit/          # Wave 8 overlay patches (315 exact-bound / 24 refused) & binding audit
│   ├── comparative_editions/    # Parallel collations (COMP_01 Angelica×BnF, COMP_02 Díaz, COMP_03 Manila Trilogy)
│   ├── empirical_audits/        # Quantitative audit working drafts (AUDIT_01–04)
│   ├── thematic_databases/      # Derived thematic datasets (DB_01–04)
│   ├── papers/                  # Five working papers, audit ledgers, claim_audits/, submission_packages/
│   └── bibliography_indices/    # Reference indices & missing-book acquisition logs
├── exports/                     # CLDF 1.2 (not pycldf-validated) & TEI P5 XML (not tei_all.rng-validated)
├── corpus_index/                # Master index (corpus_manifest.json) & record_id migration map
├── tests/                       # Automated regression tests (including A01–A21 checks)
├── archive/                     # Historical handoffs and process archives
└── architect_gatekeeper.py      # Immutable DHS structural integrity gatekeeper
```

---

## 2. 19 Archival / Corpus Units (`reading_editions/` × Sealed JSONLs)

| # | Date | Corpus Unit | Holding Shelfmark & Scope Note | Pages | Reading Edition | Sealed Diplomatic Base |
| :---: | :---: | --- | --- | ---: | --- | --- |
| 01 | c. 1592 | *Beng Sim Po Cam* (*Mingxin Baojian*) | BNE MSS/6040 | 315 | [01_明心宝鉴.md](reading_editions/01_1592_明心宝鉴_Mingxin_Baojian.md) | [diplomatic_17_BNE_MSS6040.jsonl](literature/workspace_p2_cobo_mingxin/diplomatic_17_BNE_MSS6040.jsonl) |
| 02 | 1593 | *Doctrina Christiana* (`B03`, 1951 UST facsimile) | BAV Riserva V.73 (authorship debated) | 62 | [02_B03_基督教教义.md](reading_editions/02_1593_B03_基督教教义_Doctrina_Christiana.md) | [B03_Doctrina_1593_full.jsonl](literature/workspace_ext_b03_doctrina1593/B03_Doctrina_1593_full.jsonl) |
| 03 | 1593 | *Shilu* (*Apología de la verdadera religión*) | BNE R/33396 | 164 | [03_真传实录.md](reading_editions/03_1593_无极天主正教真传实录_Shilu.md) | [diplomatic_18_BNE_R33396.jsonl](literature/workspace_p2_cobo_shilu/diplomatic_18_BNE_R33396.jsonl) |
| 04 | 1604 | *Dictionarium Sino-Hispanicum* (Rome copy) | Biblioteca Angelica, Ang. lat. 60 | 169 | [04_罗马安杰利卡辞典.md](reading_editions/04_1604_罗马安杰利卡辞典_Angelica_Ms60.md) | [workspace_p2_angelica60/](literature/workspace_p2_angelica60/) |
| 05 | 1604 | *Dictionarium Sino-Hispanicum* (Paris copy) | BnF Chinois 9276 | 178 | [05_巴黎国家图书馆辞典.md](reading_editions/05_1604_巴黎国家图书馆辞典_BnF_Chinois9276.md) | [workspace_p2_bnf9276/](literature/workspace_p2_bnf9276/) |
| 06 | 1606 | *Memorial de la vida christiana* (*Bianlan*) | ÖNB Sin 282-A (incl. 2 calibration pp.) | 559 | [06_正教便览.md](reading_editions/06_1606_新刊僚氏正教便览_Bianlan.md) | [diplomatic_21_ONB_Sin282A_131DA152.jsonl](literature/workspace_p2_onb_bianlan/diplomatic_21_ONB_Sin282A_131DA152.jsonl) |
| 07 | 1607 | *Símbolo de la fe* (*Gewu Qiongli Bianlan*, `B02`) | ÖNB Sin 267-A (`101F7281`) | 677 | [07_B02_格物穷理便览.md](reading_editions/07_1607_B02_新刊格物穷理便览_Gewu.md) | [diplomatic_B02_ONB_101F7281_677p.jsonl](literature/workspace_ext_b02_gewu/diplomatic_B02_ONB_101F7281_677p.jsonl) |
| 08 | c. 1620 | *Arte de la lengua chio chiu* (Barcelona MS) | UB CRAI Ms. 1027 | 122 | [08_巴塞罗那闽南语语法.md](reading_editions/08_1620_巴塞罗那闽南语语法_UB_Ms1027.md) | [workspace_p2_ub1027/](literature/workspace_p2_ub1027/) |
| 09 | c. 1626–1646 | *Dictionario Hispánico Sinicum* (DHS) | AUST Libros Tomo 215 (older lit.: 1626–1642) | 1,103 | [09_西班牙华语辞典_DHS.md](reading_editions/09_1626_西班牙华语辞典_DHS.md) | [workspace_m2_dhs834/](literature/workspace_m2_dhs834/) |
| 10 | c. 1600s | *Manila Chinese Manuscripts*, vols. 1–14 | HAB 91.2 Extrav 01–14 (14 vols = 1 unit) | 461 | [10_HAB唐人手稿14册.md](reading_editions/10_1600s_沃尔芬比特尔唐人手稿14册_HAB_14vols.md) | [workspace_p2_hab/](literature/workspace_p2_hab/) |
| 11 | comp. 1643 | *Vocabulario de letra china* (Díaz, Leiden `B09`) | Leiden Acad. 229 (1 of 2 copies) | 251 | [11_B09_迪亚斯莱顿本.md](reading_editions/11_1643_B09_迪亚斯官话辞典_莱顿本_Diaz_Leiden.md) | [diplomatic_B09_Diaz_1643_Leiden_251p.jsonl](literature/workspace_ext_b09_diaz_leiden/diplomatic_B09_Diaz_1643_Leiden_251p.jsonl) |
| 12 | late 17c copy | *Vocabulario de letra china* (Díaz, Kraków/Berlin `B09`) | Berol. Ms. sin. 13 (`SBB PPN3358707539`) | 612 | [12_B09_迪亚斯柏林本.md](reading_editions/12_1643_B09_迪亚斯官话辞典_柏林本_Diaz_SBB.md) | [diplomatic_B09_Diaz_1643_SBB_612p.jsonl](literature/workspace_ext_b09_diaz_sbb/diplomatic_B09_Diaz_1643_SBB_612p.jsonl) |
| 13 | 1703 | *Arte de la lengua Mandarina* (Varo `B10`) | BSB `bsb00074389` (Canton 1703) | 147 | [13_B10_万济国官话语法.md](reading_editions/13_1703_B10_万济国官话语法_Varo_1703.md) | [diplomatic_B10_Varo_1703_147p.jsonl](literature/workspace_ext_b10_varo1703/diplomatic_B10_Varo_1703_147p.jsonl) |
| 14 | c. 1716 | *Cathecismo / Arte Sangley* fragments | AUST Tomo 211 (10-page public sample) | 10 | [14_马尼拉闽南语语法残本.md](reading_editions/14_1716_马尼拉闽南语语法残本_AUST_Tomo211.md) | [workspace_p2_aust211/](literature/workspace_p2_aust211/) |
| 15 | 17–19c | *Vocabulario Español–Chino* sample (`B05`, ES→NAN) | AUST Tomo 214 Bis (10-page sample; see A21) | 10 | [15_B05_厦门话西汉辞典样页.md](reading_editions/15_1700s_B05_厦门话西汉辞典样页_AUST_Tomo214Bis.md) | [diplomatic_B05_AUST_Tomo214Bis_10p.jsonl](literature/workspace_ext_b05_aust214bis/diplomatic_B05_AUST_Tomo214Bis_10p.jsonl) |
| 16 | 17–19c | *Vocabulario Español–Chino N.º 1.º* (`B06`, ES→NAN) | AUST Tomo 216 (20-page sample; `Libros 216 [214 bis]` pending) | 20 | [16_B06_闽粤汉西辞典样页.md](reading_editions/16_1700s_B06_闽粤汉西辞典样页_AUST_Tomo216.md) | [diplomatic_B06_AUST_Tomo216_20p.jsonl](literature/workspace_ext_b06_aust216/diplomatic_B06_AUST_Tomo216_20p.jsonl) |
| 17 | 1730 | *Museum Sinicum*, Vol. 1 (Bayer `B08`) | St. Petersburg 1730 v1 (1 of 2 vols) | 402 | [17_B08_拜尔博物志卷一.md](reading_editions/17_1730_B08_拜尔中国博物志_卷一_Bayer_v1.md) | [diplomatic_B08_Bayer_1730_v1_402p.jsonl](literature/workspace_ext_b08_bayer1730/diplomatic_B08_Bayer_1730_v1_402p.jsonl) |
| 18 | 1730 | *Museum Sinicum*, Vol. 2 (Bayer `B08`) | St. Petersburg 1730 v2 (2 of 2 vols) | 410 | [18_B08_拜尔博物志卷二.md](reading_editions/18_1730_B08_拜尔中国博物志_卷二_Bayer_v2.md) | [diplomatic_B08_Bayer_1730_v2_410p.jsonl](literature/workspace_ext_b08_bayer1730/diplomatic_B08_Bayer_1730_v2_410p.jsonl) |
| 19 | 1838 | *Vocabulary of the Hok-këen Dialect* (Dyer `B12`) | Malacca 1838 Print | 81 | [19_B12_戴尔漳州话词汇.md](reading_editions/19_1838_B12_戴尔漳州话词汇_Dyer_1838.md) | [diplomatic_B12_Dyer_1838_81p.jsonl](literature/workspace_ext_b12_dyer1838/diplomatic_B12_Dyer_1838_81p.jsonl) |

---

## 3. Common Commands

```bash
# 1. CLI search (Hanzi variant-aware, Tâi-lô lookup, optional unverified gloss hints)
python literature/tools/corpus_search.py --hanzi 妈祖 --hanzi-fuzzy
python literature/tools/corpus_search.py --tailo khit --year-range 1592-1650
python literature/tools/corpus_search.py --gloss Dios --source 17_BNE_MSS6040 --with-gloss

# 2. Rebuild index, CLDF/TEI exports, or paper submission packages
python literature/tools/corpus_search.py --build
python literature/tools/export_cldf_tei.py
python literature/tools/export_papers_submission.py

# 3. Run integrity gatekeeper & unit tests
python architect_gatekeeper.py
python -X utf8 -m unittest discover -s tests
```

More docs: [Usage](docs/USAGE.en.md) · [Data Schema](docs/DATA_SCHEMA.md) · [Methodology](docs/METHODOLOGY.md) · [Changelog](CHANGELOG.md).

---

## 4. Principles, License & Citation

- **Diplomatic separation**: Sealed raw-ink JSONLs are never mutated; localized patches reside in [`docs/qa_cross_audit/wave8_overlay_patches.jsonl`](docs/qa_cross_audit/wave8_overlay_patches.jsonl) (`315` exact-bound / `24` refused; see [`OVERLAY_BINDING_AUDIT_20261231.md`](docs/qa_cross_audit/OVERLAY_BINDING_AUDIT_20261231.md)).
- **Explicit lacunae**: Illegible ink is marked `□` without speculative filling (e.g., `B03`'s 7 facsimile-visible lacunae on `f.11v`/`f.30v` are queued in [`B03_VATICAN_SPOT_CHECK_LIST.md`](literature/workspace_ext_b03_doctrina1593/B03_VATICAN_SPOT_CHECK_LIST.md)).
- **License & Citation**: Original transcriptions, code, and docs are licensed under **[CC BY-NC-SA 4.0](LICENSE)**; modern facsimiles remain with their rights holders and are not redistributed here. See [`CITATION.cff`](CITATION.cff), [`.zenodo.json`](.zenodo.json), and [`exports/cldf/sources.bib`](exports/cldf/sources.bib).
