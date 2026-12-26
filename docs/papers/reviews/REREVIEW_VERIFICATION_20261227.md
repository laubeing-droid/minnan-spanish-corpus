# Wave 16 Independent Re-Review Verification Certificate (Papers 1–5 — Final Post-Patch Certification)

- **Audit Role**: `qa-w16-rereview` (`academic-paper-reviewer` Re-Review / Verification Review Mode, Read-Only Independent Auditor)
- **Audit Date**: 2026-12-27 (Round 2 Verification Pass after Surgical Sync & Gate-2 Closure)
- **Scope**: All 5 Revised Manuscripts (`PAPER_01..05.md`) and All 5 Point-by-Point Response Letters (`RESPONSE_P1..5.md`), audited independently against Round 1 Peer Review Packages (`REVIEW_P1..5.md`)
- **Automated Audit Script**: `scratch/verify_w16_rereview.py` (`36/36` table arithmetic assertions passed; Gate 1–4 full scan re-executed directly on disk)
- **Overall Suite Gate Verdict**: **`QA_W16_REREVIEW_PASS`** *(Gate 1 = **10/10 PASS**; Gate 2 = **5/5 PASS** with `0` prose em-dashes, `0` exclamation marks, `0` strict ZH/EN AI clichés, `0` internal pipeline jargon, and `0` uncited references across all 5 manuscripts; Gate 3 = **All 6 cross-paper conflicts resolved & verified on disk**, `36/36` table arithmetic closed, all substantive R&R and Devil's Advocate items verified directly inside the manuscripts without rubber-stamping.)*

---

## Executive Summary of Per-Paper Re-Review Decisions

| Paper | Manuscript File | Gate 1 (Hygiene/L12) | Gate 2 (Anti-AI & Jargon) | Gate 3 (R&R & Cross-Paper Verification) | Final Re-Review Decision | Notes & Scoped Future Work |
| :---: | --- | :---: | :---: | :---: | :---: | --- |
| **P1** | `PAPER_01_MANILA_TRILOGY_PHONETIC_LOANS.md` | **PASS** | **PASS** (`0` em-dash, `0` `!`, `0` clichés, `0` jargon) | **10/10 R, 8/8 DA Verified** (`68/68` refs) | **Accept** | Ready for flagship submission (*T'oung Pao* / *Asia Major* / *BIHP*); random-page CER honestly scoped in §6.3. |
| **P2** | `PAPER_02_DIAZ_1643_STEMMA_5733_HANZI.md` | **PASS** | **PASS** (`0` em-dash, `0` `!`, `0` clichés, `0` jargon) | **8/8 R, 9/9 DA Verified** (`28/28` refs; 100% arithmetic) | **Accept** | Ready for flagship submission (*Historiographia Linguistica* / *T'oung Pao*); uncollated witnesses & 148-item DHS ink check scoped in §7.1. |
| **P3** | `PAPER_03_ANGELICA_BNF_PARALLEL_ANCHORING.md` | **PASS** | **PASS** (`0` em-dash, `0` `!`, `0` clichés, `0` jargon) | **10/10 R, 10/10 DA Verified** (`35/35` refs; `NEW-3..5` fixed) | **Accept** | Ready for flagship submission (*Tsing Hua Journal* / *Language and Linguistics*); Table 4 UB sandhi, Bayer printed pages (`135–167`), and Wu Jie univ (`福建師範大學`) verified fixed. |
| **P4** | `PAPER_04_EARLY_HOKKIEN_TONES_ORTHOGRAPHY_1620_1838.md` | **PASS** | **PASS** (`0` prose em-dash, `0` `!`, `0` clichés, `0` jargon) | **9/9 R, 7/7 DA Verified** (`46/46` refs; exemplary sandhi retraction) | **Accept** | Ready for flagship submission (*Diachronica* / *JCL* / 《中国语文》); L235–236 `!` & enum cleared, L42 `1,761 (9.84%)` synced with P3, `0` uncited refs. |
| **P5** | `PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md` | **PASS** *(0 blind leaks)* | **PASS** (`0` prose em-dash, `0` `!`, `0` clichés, `0` jargon) | **R5–R7, R9 Full; R1–R4, R8 Transparently Reframed/Scoped to v1.1.0; `NEW-1..2` Fixed** (`44/44` refs) | **Accept with Minor Technical Polish** | Architecture & Computational Historiography track ready (*DSH* / *JDMDH* / 《数字人文》); all 17 IDs, 8 clichés & both cross-paper conflicts cleared; v1.1.0 empirical human/HTR benchmark & `tei_all.rng`/`pycldf` execution transparently scoped with `0` fabrication & `0` `COMMITMENT_GAP`. |

---

## Gate 1: File Hygiene, L12 Compliance & Double-Blind Audit (10/10 PASS)

Every revised manuscript (`PAPER_01..05.md`) and response letter (`RESPONSE_P1..5.md`) was scanned at byte level for UTF-8 validity, BOM, CR (`\r`), personal email addresses, restricted third-party teacher-layer references, local machine user/workspace paths, and double-blind anonymization on `PAPER_05` (`Liu, Weibin`, `Weibin Liu`, `刘伟彬`, `laubeing-droid`, `github.com`, internal repo handles).

| ID | Role | Filename | Bytes | Lines | UTF-8 No-BOM | LF-Only (`cr=0`) | Emails | Teacher Leaks | Local Paths | P5 Blind Leaks | Gate 1 |
| :---: | :---: | --- | ---: | ---: | :---: | :---: | ---: | ---: | ---: | :---: | :---: |
| P1 | PAPER | `PAPER_01_MANILA_TRILOGY_PHONETIC_LOANS.md` | 98,677 | 465 | `bom=False` | `0` | `0` | `0` | `0` | N/A | **PASS** |
| P1 | RESPONSE | `RESPONSE_P1.md` | 28,484 | 175 | `bom=False` | `0` | `0` | `0` | `0` | N/A | **PASS** |
| P2 | PAPER | `PAPER_02_DIAZ_1643_STEMMA_5733_HANZI.md` | 89,571 | 464 | `bom=False` | `0` | `0` | `0` | `0` | N/A | **PASS** |
| P2 | RESPONSE | `RESPONSE_P2.md` | 27,504 | 166 | `bom=False` | `0` | `0` | `0` | `0` | N/A | **PASS** |
| P3 | PAPER | `PAPER_03_ANGELICA_BNF_PARALLEL_ANCHORING.md` | 83,423 | 380 | `bom=False` | `0` | `0` | `0` | `0` | N/A | **PASS** |
| P3 | RESPONSE | `RESPONSE_P3.md` | 27,004 | 173 | `bom=False` | `0` | `0` | `0` | `0` | N/A | **PASS** |
| P4 | PAPER | `PAPER_04_EARLY_HOKKIEN_TONES_ORTHOGRAPHY_1620_1838.md` | 97,337 | 376 | `bom=False` | `0` | `0` | `0` | `0` | N/A | **PASS** |
| P4 | RESPONSE | `RESPONSE_P4.md` | 24,554 | 126 | `bom=False` | `0` | `0` | `0` | `0` | N/A | **PASS** |
| P5 | PAPER | `PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md` | 96,626 | 428 | `bom=False` | `0` | `0` | `0` | `0` | **`0`** | **PASS** |
| P5 | RESPONSE | `RESPONSE_P5.md` | 28,786 | 178 | `bom=False` | `0` | `0` | `0` | `0` | N/A | **PASS** |

---

## Gate 2: Anti-AI Writing Quality Check Enforcement (5/5 PASS — Zero Defects)

Following the initial Re-Review audit (`QA_W16_REREVIEW_FAIL`) and surgical remediation by `w16-sync-fixer`, independent re-execution of `verify_w16_rereview.py` confirms **100% PASS across all five manuscripts on every strict Gate 2 threshold**:

| Metric (Strict Limit) | `PAPER_01` | `PAPER_02` | `PAPER_03` | `PAPER_04` | `PAPER_05` | Gate Status |
| --- | ---: | ---: | ---: | ---: | ---: | :---: |
| Total Chars / CJK Chars | 58,004 / 16,523 | 52,916 / 15,207 | 46,704 / 14,776 | 55,127 / 16,772 | 53,037 / 19,136 | — |
| EN Abstract Word Count *(advisory)* | 237 | 411 | 418 | 256 | 407 | — |
| Numbered References (Uncited) (`uncited == 0`) | 68 (`0`) | 28 (`0`) | 35 (`0`) | 46 (`0`) | 44 (`0`) | **PASS** |
| Chinese `——` (Prose / Verbatim Ref Title) (`prose <= 3`) | **0** / 0 | **0** / 0 | **0** / 0 | **0** / 1 | **0** / 1 | **PASS** |
| Standalone `—` (Prose / Verbatim Ref Title) (`prose <= 3`) | **0** / 0 | **0** / 0 | **0** / 0 | **0** / 0 | **0** / 0 | **PASS** |
| Exclamation Marks (`！` / `!`) (`== 0`) | **0** | **0** | **0** | **0** | **0** | **PASS** |
| Strict ZH AI Clichés (`== 0`) | **0** | **0** | **0** | **0** | **0** | **PASS** |
| Strict EN AI Clichés (`== 0`) | **0** | **0** | **0** | **0** | **0** | **PASS** |
| Strict Internal Pipeline Jargon (`== 0`) | **0** | **0** | **0** | **0** | **0** | **PASS** |
| Robotic Binary Contrasts (`不是/并非...而是`) (`<= 2`) | **2** | **1** | **1** | **2** | **1** | **PASS** |
| **Gate 2 Verdict** | **PASS** | **PASS** | **PASS** | **PASS** | **PASS** | **5/5 PASS** |

*(Note: Verbatim reference titles retaining original published `——` are Ref #19 in `PAPER_04` [马重奇、吴洁 2021] and Ref II.8 in `PAPER_05` [劉莉美 2005]; author prose em-dashes are strictly `0` across all 5 manuscripts. In `PAPER_01`, `Lien (2001, 2015)` and `Yang (1991)` are cited in Simplified Chinese in text as `连金发, 2001, 2015` and `杨秀芳, 1991`, confirming 68/68 matched.)*

---

## Gate 3: Independent R&R Traceability Matrix Verification (No Rubber-Stamping)

Every `CRITICAL` and `MAJOR` Required Revision (`R`) and Devil's Advocate (`DA`) finding from `REVIEW_P1..5.md` was independently verified directly inside the revised `PAPER_01..05.md` manuscripts alongside **36/36 automated table-arithmetic assertions**.

### Paper 1: `PAPER_01_MANILA_TRILOGY_PHONETIC_LOANS.md` (`Accept`)

- **Round 1**: Major Revision (EIC 72.7, R1 66.75, R2 69.9, R3 72.9; DA: 2 CRITICAL, 4 MAJOR, 2 MINOR)
- **Table Arithmetic**: `9/9 PASS` (Table 2 Tier A+B `77+213=290`, `202+351=553`, `4775+1234=6009`, `28+87=115`, 8 categories `=290 / 6009`; Table 8 `969+93+19=1081`, outlier-excluded `969-714-73=182`, `h-` detail `=93`).

| ID | Original Comment & Severity | Author's Claim (`RESPONSE_P1`) | Verified Manuscript Locator | Verified? | Status & Quality Assessment |
| :---: | --- | --- | --- | :---: | --- |
| **R1 / DA-C2** | `314/553` sub-sampling contradiction (`h-` `n=29` vs `58+`); unclosed Table 5–6 sums (`CRITICAL`) | Disclosed `314/553` (`78.4%`) scope; added 100% 553-variant census in Table 8 (`s-` 969, `h-` 93, `Ø/other` 19); closed Tables 6–7 to 100% with `其他`; multi-label orthogonal analysis | §4 intro (L204), Tables 6–7 (L208–268), §4.3 & Table 8 (L276–294) | **Yes** | **FULLY_ADDRESSED** — `n=29` vs `93` reconciled to the exact token; every row sums to 100%. |
| **R2 / DA-C1** | Bidirectional Spanish↔Hokkien circularity; Zhangzhou diagnostics; `b/m` & vowel raising (`CRITICAL`) | Asymmetric triangulation framework; stratified Cobo/Nieva/Mayor; 3 Zhangzhou diagnostics (`-e`, `-ian`, 日母 `j-/l-`); `b/m` `90.9%` oral rimes; rime-gap vowel raising | §4 intro (L198–202), §4.1 (L235–237), §4.2 (L270), §4.3 & Table 8 | **Yes** | **FULLY_ADDRESSED** — Circularity cleanly broken with explicit independent anchors. |
| **R3 / DA-M3** | `嗃呣𠵸`, `*Gosén*`, `微尔誅奚黎氏` dittography, `勝=-na-` vs "无一例外" (`CRITICAL`) | Corrected `嗃呣𠿢` (`U+20FE2`, `𠿢=Juan`), *Gessen*, `微尔誅奚黎氏` dittography & `厎`, cursive derivation `臈/臘→𦛨→膀/勝` & `勝=-na-` | §2.1 (L63), §3.2 & Table 3 (L137–148), Table 4 (L156–164), §4.3 (L294) | **Yes** | **FULLY_ADDRESSED** |
| **R4 / S1** | Integrate Wave 8B (`89` patches), CER transparency, `DIOS` `1,759` vs `1,757`, Data Availability (`MAJOR`) | Integrated R2 patches (`嗃呣𠿢`, `唚`, `和尚王` p.62); solved `DIOS` `+2` cross-page `僚\|氏` (`p.349→350`, `p.423→424`); honest random-CER limitation; added §8 | Table 1, §2.4, Table 2 & 9 notes, §6.3, §8 (L381–385) | **Yes** | **FULLY_ADDRESSED** *(unmeasured random CER honestly scoped in §2.4 & §6.3; 0 `COMMITMENT_GAP`)* |
| **R5 / DA Alt** | Inferential stats, outlier controls (`西士`/`唆習`), genre/scribe decoupling (`MAJOR`) | Added Fisher exact tests & outlier-excluded `s-` 182 (66.2%) vs `h-` 93 (33.8%) (Table 8); added $G^2$ tests (Table 9); decoupled genre & scribe idiolect | §4.3 & Table 8, §4.4 & Table 9 (L280–330) | **Yes** | **FULLY_ADDRESSED** |
| **R6 / DA-M1–M2** | Stratify `290` clusters; temper `南靖縣城隍` (`MAJOR`) | Stratified Table 2 into Tier A (77 loans, 79.5%) vs Tier B (213 proper names, 20.5%); paired `南靖縣城隍` (p.626) with Putian Mazu (p.646–648) | Abstract, §3.1 & Table 2, §4.4 (L302), §7 | **Yes** | **FULLY_ADDRESSED** |
| **R7** | Domain literature gaps & 1:1 reference integrity (`MAJOR`) | Integrated Ang, Lien, Ting, Yang, Coblin, Douglas, Campbell, Klöter 2011, Boxer, Dudink & Standaert, Granada, Alonso, Boyd-Bowman, Lapesa, Penny, 9 loanword refs | §1, §4, §6.1, References (68/68 matched) | **Yes** | **FULLY_ADDRESSED** |
| **R8** | Loanword phonology theory, Kirishitan/Jesuit context, 3-stage agency (`MAJOR`) | Added 3-stage Friar→Scribe→Carver model & post-1603 `china Christiano`; perceptual-cue `-s` vs `-sC-` repair; §6.1 Macao–Fujian–Manila–Nagasaki comparison | §2.1 (L66), §4.2 (L274), §6.1–6.2 (L359–369) | **Yes** | **FULLY_ADDRESSED** |
| **R9 / DA-M4** | Purge `85` jargon leaks; remove `COMP_03` (`R10`) from Table 10; add Discussion/Limitations (`MAJOR`) | Purged all jargon (`0`); reduced Table 10 to 9 published refinements; added §6 Discussion & Limitations | §3.4, Table 10 (L338–351), §6 (L355–373) | **Yes** | **FULLY_ADDRESSED** |
| **R10** | Trim abstracts, purge AI clichés, em-dashes, bold clutter, data dumps (`MAJOR`) | EN abstract 237 words; `0` em-dashes, `0` `!`, `0` strict clichés (L235 `音系铁律`→`音系准则` verified) | Whole manuscript | **Yes** | **FULLY_ADDRESSED** |

### Paper 2: `PAPER_02_DIAZ_1643_STEMMA_5733_HANZI.md` (`Accept`)

- **Round 1**: Major Revision (EIC 66.3, R1 62.5, R2 65.8, R3 68.6; DA: 2 CRITICAL, 4 MAJOR, 3 MINOR)
- **Table Arithmetic**: `15/15 PASS` (`5733+23-1=5755`, union `7001`; Table 3 all 5 rows closed & `0<=2`; Table 4 `114+289-6=397` & both cols `=2387`; Table 5 diagonal `2219/2387=92.96%`; Table 9 `=39`; Table 10 `=2598`; Table 10 vs 12 `270-57+31=244`, `224-43+20=201`; Table 12 row/col sums `=2598`).

| ID | Original Comment & Severity | Author's Claim (`RESPONSE_P2`) | Verified Manuscript Locator | Verified? | Status & Quality Assessment |
| :---: | --- | --- | --- | :---: | --- |
| **R1 / DA-C2** | `5,733` vs `+23`; Table 4 `114+289=403≠397`; Table 3 subset `6>` superset `3`; Table 8 vs 10 gap (`CRITICAL`) | Reconciled `5,733+23-1=5,755` (`掣→制`); solved 6 `breve+caron` overlaps (`114+289-6=397`); unified coda parser (`0<=2`); closed Table 10 vs 12 (`270-57+31=244`) | Title, Abstract, §2.1, Tables 1, 3, 4, §6.3 | **Yes** | **FULLY_ADDRESSED** — 100% machine-verified arithmetic closure. |
| **R2 / DA-C1** | `DHS` R-col `14/39` `f-→h-`: 18 phantom `f-`, 9 missing items, M→R bleed-through (`CRITICAL`) | Audited 18+ `ſ/T→f` OCR confounds (§6.1); disclosed all 39 items in Table 9 (16 `f-`, 10 M→R bleed-through, 4 cleaner `h-`, 9 previously undisclosed); stratified Wilson CI & Fisher tests (`4/39 p=4.29e-3`, `2/39 p=0.068`); honest ink limitation | §6.1 & Table 8, §6.2 & Table 9 (L288–326), §7.1 (L411) | **Yes** | **FULLY_ADDRESSED** *(unexecuted 148-item image inspection transparently disclosed in §6.2 & §7.1)* |
| **R3 / DA-M2** | Scope sprawl ("two papers in one"); missing Methods & Limitations (`CRITICAL`) | Unified thesis; removed §5.4 grammar backflow & Dyer sprawl; added §2 Methods & §7.1–7.2 | §1, §2 (L35–68), §6.3, §7.1–7.2 | **Yes** | **FULLY_ADDRESSED** |
| **R4 / DA-M1** | Over-claimed two-witness `Ω` cladogram (`CRITICAL`) | Downgraded §3.3 to Provisional Two-Witness Relative Cladogram with dashed `α/β` nodes; listed Kraków/Oxford/Paris/Vatican witnesses | §3.3 (L126–149), §4.1, §7.1 | **Yes** | **FULLY_ADDRESSED** |
| **R5 / DA-M4** | Missing stats, polyphone rules, `A–E` truncation, unique-char FN rate (`MAJOR`) | Added Fisher exact, Wilson CIs, Table 5 5×5 matrix (`κ=0.9139`/`0.9383`); polyphone rules; verified `A–E` ±1.6%; `827/419` upper bounds | §2.2–2.3, §4.1–4.2 & Table 5, §6.2, §7.1 | **Yes** | **FULLY_ADDRESSED** |
| **R6 / DA-M3, m1** | Nanjing Guanhua diagnostics, `-m` history, Oiwamoto 2026, `北 Poéi kīm`, Table 7/11 slips (`MAJOR`) | Added 1583–1703 `-m` history; 5 Nanjing Guanhua diagnostics; reassessed `北 Poéi kīm` vs Leiden `poéy`; fixed `物/味/文`, `三 sān`, `中 Chūng/Chūm`, Bayer `日 ge` p.146 | §4.1, §4.3, §5, Table 8, Table 13 | **Yes** | **FULLY_ADDRESSED** |
| **R7 / DA-m3** | Leiden radical index & glosses, Berlin Latin notes, `BL Add. MS 25,317`, `DHS` 1,102 vs 1,103p (`MAJOR`) | Audited Leiden 276-radical index (189 Berlin-only hits) & 359 classical glosses; Berlin 2,551 Latin notes; fixed `BL Add. MS 25,317`; reconciled `DHS` p.1140 Khmer 46-entry appendix | §1, §3.2 (L116–124), §6.3, Ref #4, #6 | **Yes** | **FULLY_ADDRESSED** |
| **R8** | Purge jargon, clichés, em-dashes, ~20 ghost refs (`MAJOR`) | `0` jargon, `0` em-dashes, `0` `!`, `0` strict clichés (L124 `最惊人的`→`最显著的` verified), `28/28` refs matched | Whole manuscript, References | **Yes** | **FULLY_ADDRESSED** |

### Paper 3: `PAPER_03_ANGELICA_BNF_PARALLEL_ANCHORING.md` (`Accept`)

- **Round 1**: Major Revision (EIC 59, R1 55, R2 59, R3 60; DA: 3 CRITICAL, 4 MAJOR, 3 MINOR)
- **Table Arithmetic**: `4/4 PASS` (Table 1 `1023+9+3+1=1036`, diffs `13`; Table 5 `662+338=1000`, `661+337=998`).

| ID | Original Comment & Severity | Author's Claim (`RESPONSE_P3`) | Verified Manuscript Locator | Verified? | Status & Quality Assessment |
| :---: | --- | --- | --- | :---: | --- |
| **R1 / DA-C1** | `Qhít lu.` separative error refutes direct copying from Rome (`CRITICAL`) | Reframed stemma around `Qhú lu.` vs `Qhít lu.` *Trennfehler* + `Bo quig.` / `Sonbrerero.` → lost shared archetype `ω` + cladogram | Abstract, §3.1 (L130–162), §5.1 | **Yes** | **FULLY_ADDRESSED** |
| **R2 / DA-C2** | Sister-copy double-counting in `DB_01` (`CRITICAL`) | Collapsed Rome+Paris into 1 phylogenetic node (7 systems): `1,761/17,896` (9.84%), external overlap `662/1,000` (66.20%), 6-sys `2/2`, 5-sys `22/26` (84.62%), 4-sys `61/74` (82.43%) | Abstract, §4.1 & Table 5 (L221–244), §5.1 | **Yes** | **FULLY_ADDRESSED** |
| **R3 / DA-M1** | Alignment black box; Wave 8B (`24` patches) not synced into Table 1 (`CRITICAL`) | Formal $S(a,b)$, Needleman–Wunsch thresholds (`0.72/0.65`), unconstrained `0` inversions; synced Round 2 into Table 1 (`1,015→1,023`, diffs `21→13`, Paris unique `3→0`) | §2.1 & Table 1 (L56–89), §2.2–2.3, §5.2 | **Yes** | **FULLY_ADDRESSED** |
| **R4 / DA-C3** | `tz-/x-` type-token inflation, `ri/cong`, 50% `l-`, cross-order orthographies, missing c.1617 `BL Add. 25317` (`CRITICAL`) | Disaggregated `tz-` (31 rows, 15 types) & `x-` (11 rows, 4 types: 1 type `相` × 8 tokens); linked `16:16` `tz-:l-`; added c.1617 `BL Add. 25317` column in Table 4; synced Table 4 UB sandhi cell with P4 | Abstract, §3.3 & Table 4 (L180–218), Table 6, §5.1 | **Yes** | **FULLY_ADDRESSED** *(post-patch verified: Table 4 L216 accurately reflects P4's retraction)* |
| **R5 / DA-M4** | Missing `k/n` & hypothesis tests; unverified `-t→-r` (`MAJOR`) | Added exact `k/n`, McNemar & Fisher tests to Table 3; retracted `-t→-r` (`p=0.2399`/`0.2500`); period addition `p=4.31e-10` | §3.2 & Table 3 (L164–186), §5.1 | **Yes** | **FULLY_ADDRESSED** |
| **R6 / DA-M2** | Cebu vs Manila *Parian*/Tagalog tension; engage Klöter/Iaccarino/Döhla/Wu (`MAJOR`) | Analyzed Tagalog *Caca/Bonso* vs Cebuano *kinamanghuran* + *Parian* → Manila–Cebu layered compilation; engaged core scholarship | §1.1 (L27–33), §4.3 (L302–305) | **Yes** | **FULLY_ADDRESSED** |
| **R7 / DA-M3** | `1592–1838` = `238` yrs error (`MAJOR`) | Distinguished c. 1600–1838 lexical DB (238 yrs, 7 systems) from 1592–1838 14-text syntax corpus (246 yrs) | Abstract, §4 title & §4.1–4.2 | **Yes** | **FULLY_ADDRESSED** |
| **R8** | European book history, codicology, `* f. l. vestido.` marginalia (`MAJOR`) | Book-history drivers, Rome 39 blank-grid 2-stage production, watermark dating limit, 29 Paris marginalia cataloged | §1.2, §2.2, §3.4 (L209–214), §5.2 | **Yes** | **FULLY_ADDRESSED** |
| **R9** | Stand-off anchoring & drift flags against *contaminatio* (`MAJOR`) | Stand-off semantic anchoring + drift flags linked to TEI `<app>`/`<rdg>` (Scholger et al. 2025) | §1.2, §3.4, §5.1–5.2 | **Yes** | **FULLY_ADDRESSED** |
| **R10 / DA-m1, m3** | Purge jargon, `3,290` backticks, clichés, `!`, ghost refs; annotate mismatched Hanzi (`MAJOR`) | `0` jargon, `18` backticks, `0` em-dashes, `0` `!`, `0` strict clichés (L141 `鐵律`→`基本原則`), `35/35` refs matched; Ref #9 Bayer `pp. 135–167` & Ref #18 Wu Jie `福建師範大學` verified | Whole manuscript, §3.3, References (L351–364) | **Yes** | **FULLY_ADDRESSED** |

### Paper 4: `PAPER_04_EARLY_HOKKIEN_TONES_ORTHOGRAPHY_1620_1838.md` (`Accept`)

- **Round 1**: Major Revision (EIC 62.85, R1 61.50, R2 63.80, R3 63.50; DA: 2 CRITICAL, 3 MAJOR, 2 MINOR)
- **Table Arithmetic**: `4/4 PASS` (Table 1 phonology pages `=1,726`, syntax effective pages `=2,915`, clean Hanzi `=275,572`, clean syllables `=63,085`).

| ID | Original Comment & Severity | Author's Claim (`RESPONSE_P4`) | Verified Manuscript Locator | Verified? | Status & Quality Assessment |
| :---: | --- | --- | --- | :---: | --- |
| **R1 / DA-C1** | 1620 `UB Ms. 1027` `3→2` sandhi pseudoreplication, 47.50% baseline, missing Tone-7/T1/2/5 controls, Yates $\phi$ (`CRITICAL`) | Tone-7 negative control (`p=0.932`), T1/T2/T5 controls, fixed Pearson $\phi=0.349$, excluded `四` (`p=0.175`), lexeme-type dedup (`p=0.705`), 18-lexeme paired test (`0/18` switching); **formally retracted 1620 live sandhi claim** | Abstract, §2.4, §4.3 & Table 6 (L211–238), §6 Table 9 | **Yes** | **FULLY_ADDRESSED (Exemplary)** — Gold-standard scientific self-correction. |
| **R2 / DA-C2** | Confounding orthography, geography, genre; Dyer negative evidence; 10p fragment (`CRITICAL`) | 4D decoupling framework (§2.3, Table 9); retracted 1838 `khit` extinction citing Douglas (1873); `*` *terminus ante quem* limits on 10–20p fragments | Abstract, §1, §2.1, §2.3, Tables 1, 5, 8, 9, §5.3 | **Yes** | **FULLY_ADDRESSED** |
| **R3 / DA-M2** | Missing Methods & reproducibility (`CRITICAL`) | Added §2 (2.1–2.4) Methods & 4D Framework + Data Availability & AI Disclosure | §2 (L38–85), Data Availability (L310–316) | **Yes** | **FULLY_ADDRESSED** |
| **R4** | Over-reliance on Campbell (1913) (`CRITICAL`) | Downgraded Campbell to read-only auxiliary index (77.9% unambiguous); added *Guangyun*, *Huiyin Miaowu* (1800), *Shiwuyin* (1818), *Lijingji* (1566), Douglas (1873) | §2.2, §3.2 Table 3, §5.3 Table 8, Refs #12–13, #16, #21 | **Yes** | **FULLY_ADDRESSED** |
| **R5 / DA-M1** | `DHS v1/v2` noise gap; missing Table 2 2×2 counts (`MAJOR`) | Explained v1 vs v2 transparently (§2.2); reported both in Tables 2 & 4; full 2×2 counts, Pearson $\phi$, OR (95% CI) in Table 2 | §2.2, Table 2, Table 4 | **Yes** | **FULLY_ADDRESSED** |
| **R6 / DA-M3** | `l/n` `*l-` mixing; Dyer missing `ë`; `-ng→-n` scribal drop (`MAJOR`) | Bounded surface `l-` as including `*l-`; recalculated Dyer `{i, y, ë}` on 907 tokens (`p=0.0112`, $\phi=-0.087$) & fixed aspiration polarity (`c'h=/tsʰ/`, `tsh=/ts/`); retracted `-ng→-n` falsification | §3.1, §3.3, §3.4 (L171), Table 9 | **Yes** | **FULLY_ADDRESSED** |
| **R7** | Unify thesis & apply register control to §§2–3 (`MAJOR`) | Unified under 4D decoupling; genre control applied to UB 19.88% entering-tone spike (§3.3), AUST 211 `l%` (§3.1), and §4.3 | §1, §2.3, §3.1, §3.3, §4.3, Table 9 | **Yes** | **FULLY_ADDRESSED** |
| **R8** | 1566 *Lijingji* & 1873 Douglas; `ê/個` etymology; translationese (`MAJOR`) | Separated translationese (`316` vs `22` `咱`) in §5.2; integrated *Lijingji* & Douglas in §5.3/Table 8; open `ê/個` etymological debate | §5.2–5.3, Table 8, Refs #16, #21–22 | **Yes** | **FULLY_ADDRESSED** |
| **R9 / DA-m1–m2** | Purge internal IDs, balance Table 1, fix Ref #5 & Bayer pages, purge AI hype & `——` (`MAJOR`) | Table 1 balanced (`1,726 / 2,915 / 275,572`); Ref #5 `Sin. 267-A ALT SIN`; Bayer printed `pp. 135–167`; post-patch verified: `0` `!`, `0` jargon (L236 `语法正文与例句栏`), L42 `1,761 (9.84%)` synced, `46/46` refs cited | Whole manuscript, L42, L235–236, Refs #1–46 | **Yes** | **FULLY_ADDRESSED** |

### Paper 5: `PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md` (`Accept with Minor Technical Polish`)

- **Round 1**: Major Revision (EIC 59.60, R1 55.10, R2 59.00, R3 61.70; DA: 3 CRITICAL, 3 MAJOR, 2 MINOR)
- **Table Arithmetic**: `4/4 PASS` (Table 3 pages `=5,691`, records `=106,756`, overlays `=339`; Table 4 `158+126+55=339`).

| ID | Original Comment & Severity | Author's Claim (`RESPONSE_P5`) | Verified Manuscript Locator | Verified? | Status & Quality Assessment |
| :---: | --- | --- | --- | :---: | --- |
| **R1 / DA-C1, C3** | 30–50p human gold standard + Transkribus/Kraken/PaddleOCR & `asyncio` baselines (`CRITICAL`) | Refused to fabricate unexecuted experiments; reviewed modern HTR (§2.1); analyzed stateless `asyncio` trade-off (§4.1); deferred 30–50p human/HTR benchmark to v1.1.0 | Abstract, §2.1, §4.1 (L124), §7.4 (L354), §8 | **Yes (Reframing)** | **PARTIALLY_ADDRESSED (Explicit Rationale; 0 `COMMITMENT_GAP`)** — Honest non-fabrication & reframing verified; empirical benchmark transparently scoped as v1.1.0 Future Work. |
| **R2 / DA-C1** | Error formulas, Wilson CIs, intra-family self-audit disclosure, `p0283` bridge (`CRITICAL`) | Defined CER/$\text{CER}_{\text{base}}$/tone-F1; relabeled Table 3 as intra-family discrepancy; exact 95% Wilson CIs (`86.2%–100.0%`, `75.8%–100.0%`, `43.9%–100.0%`); `p0283` non-comparability | Abstract, §4.4 & Table 3, §5.2 & Table 4, §7.4 | **Yes (Reframing)** | **PARTIALLY_ADDRESSED (Explicit Rationale)** — Formulas, Wilson CIs & non-comparability verified; $n\ge60$ human audit deferred to v1.1.0. |
| **R3 / DA-C2** | Commercial VLM provenance; replace `0.4` heuristic with billed logs (`CRITICAL`) | Disclosed `gemini-4-neon-medium`/`high` & closed-API limits (§7.4); reframed `~60%` as deterministic routing visual-budget heuristic governed by `medium=0.4`; published `PROFILE_THRESHOLDS` (Table 2) | Abstract, §4.3 & Table 2, §7.4 (L352–354) | **Yes (Reframing)** | **PARTIALLY_ADDRESSED (Explicit Rationale)** — Tautology honestly disclosed; real API billing logs & open-weight VLMs deferred to v1.1.0. |
| **R4 / DA-M2** | TEI P5 `<choice>`/`<gap>`, `tei_all.rng`, disclose `01_DHS` truncation (`CRITICAL`) | Explicitly disclosed `01_DHS` `folio-indexed-representative` (`839,336` B) vs 17 `full` XMLs; v1.1.0 `<choice>`/`<gap>` + `tei_all.rng` roadmap | Abstract, §6.4 & Table 6 (L288–301), §8 | **Yes (Disclosure)** | **PARTIALLY_ADDRESSED (Explicit Rationale)** — Full disclosure verified; schema migration & `tei_all.rng` execution deferred to v1.1.0. |
| **R5 / DA-M1** | Purge sprint jargon & replace §6.3 sync block (`CRITICAL`) | Replaced §6.3 with formal §8 Conclusion; post-patch verified: `0` internal IDs (`W8-*`, `COMP_02`, `AUDIT_01..04`, `DB_01..04` all purged), `0` strict ZH/EN clichés (`闭环`/`精准`/`磁盘实测` all purged) | Title, §§1–8, Tables 1–7 (L217, L228, L256–262, L274–299, L355–361) | **Yes** | **FULLY_ADDRESSED** *(post-patch verified: `0` Gate 2 defects)* |
| **R6 / DA-M1** | Full double-blind anonymization (`CRITICAL`) | Anonymized all author/repo references (`0` leaks) | Front matter, §§1–8, Data Availability | **Yes** | **FULLY_ADDRESSED** |
| **R7** | Add Related Work & 15–20 international DH/HTR/DSE/FAIR refs (`MAJOR`) | Added §2 Related Work with 20 canonical DH/HTR/DSE/FAIR refs; post-patch verified `José 2022` cited in §1.1 (`44/44` matched) | §1.1, §2 (L53–73), §7.1, Refs Part I–II | **Yes** | **FULLY_ADDRESSED** |
| **R8 / DA-M2–M3** | Diplomatic vs machine snapshot, residual error & recall, CLDF `162/339`, IIIF bridge (`MAJOR`) | Distinguished Frozen Snapshot vs `0.32%` Ink-Audited Overlay; `~43k–86k` residual floor & missing recall; CLDF `162/339` (47.8%); IIIF/PURL bridge roadmap | §3.2–3.3, §5.2, §6.4 & Table 6 | **Yes (Disclosure)** | **PARTIALLY_ADDRESSED (Explicit Rationale)** — Complete epistemological & data-attenuation transparency verified. |
| **R9** | Cross-archive transferability matrix & archival AI ethics (`MAJOR`) | Renamed "公理"→"四项核心设计原则"; added §7.2 + Table 7 (4 archives) & §7.3 Ethics | §7.1–7.3 & Table 7 (L315–346) | **Yes** | **FULLY_ADDRESSED** |

---

## Cross-Paper Consistency Verification (`NEW-1..NEW-6` — All 6/6 Resolved & Verified)

| ID | Original Cross-Paper Finding (Pass 1) | Post-Patch Verification on Disk (Pass 2) | Status |
| :---: | --- | --- | :---: |
| **NEW-1** | `PAPER_05` §7.1 cited retracted 1620 UB sandhi with stale `φ=0.341` | Verified verbatim in `PAPER_05` §7.1 L311: now showcases how reproducible corpora + sensitivity controls (`φ=0.349` → type dedup `p=0.705`, excl. `四` `p=0.175`, `0/18` paired switching; DHS `φ=0.017`) prevented a Simpson's-paradox false discovery — 100% aligned with `PAPER_04` §4.3. | **RESOLVED** |
| **NEW-2** | `PAPER_05` §5.1 conflated Díaz Round 1 `5,733` with "两阶段" vs `PAPER_02`'s `5,755` | Verified verbatim in `PAPER_05` §5.1 L217: cleanly traces `5,719` → Stage 1 `+14 → 5,733` → Stage 2 `+23 - 1 (掣→制) → 5,755`, 100% aligned with `PAPER_02` §2.1 & Table 1. | **RESOLVED** |
| **NEW-3** | `PAPER_03` Table 4 still stated UB `含 3→2 連讀變調` | Verified verbatim in `PAPER_03` Table 4 L216: updated to `五調符×八差異（含語句標調，但詞元去重後以固定詞項標調為主，未見系統性陰去變調實證）`, 100% aligned with `PAPER_04`. | **RESOLVED** |
| **NEW-4** | `PAPER_03` Ref #9 cited Bayer PDF scan pages `pp. 341–373` | Verified verbatim in `PAPER_03` Ref #9 L351: corrected to original printed `pp. 135–167`, aligned with `PAPER_02` & `PAPER_04`. | **RESOLVED** |
| **NEW-5** | `PAPER_03` Ref #18 attributed Wu Jie (2021) to `閩南師範大學` | Verified verbatim in `PAPER_03` Ref #18 L361: corrected to `福州：福建師範大學博士學位論文`, aligned with `PAPER_04` & `PAPER_05`. | **RESOLVED** |
| **NEW-6** | `PAPER_04` L42 un-deduplicated `2,098 (11.72%)` + 5 uncited secondary refs (P4×4, P5×1) | Verified on disk: `PAPER_04` L42 reconciles raw `2,098 (11.72%)` vs 7-system deduplicated `1,761 (9.84%)`; `verify_w16_rereview.py` confirms `0` uncited references in P2, P3, P4, P5 (and `0` in P1 accounting for Simplified/Traditional author names). | **RESOLVED** |

---

## Gate 4: Final SHA-256 Inventory (All 15 Audited Files — Post-Patch)

| Paper | Role | File | Bytes | Lines | SHA-256 |
| :---: | :---: | --- | ---: | ---: | --- |
| P1 | PAPER | `docs/papers/PAPER_01_MANILA_TRILOGY_PHONETIC_LOANS.md` | 98,677 | 465 | `3d1b16aabaa88059e8f344a94b7b2832501ec6aeb056cab19228944cabbd6f0a` |
| P1 | REVIEW | `docs/papers/reviews/REVIEW_P1_MANILA_TRILOGY.md` | 106,172 | 625 | `18bf06f6ee211b7f8e5140b5a9751194f7b347f5b6ec2a167b3b1c27f321923b` |
| P1 | RESPONSE | `docs/papers/reviews/RESPONSE_P1.md` | 28,484 | 175 | `6f4d06a28e3a73834f1f02ec9cd1f5b1587c371df2f6ad4a763a8b613c66f56f` |
| P2 | PAPER | `docs/papers/PAPER_02_DIAZ_1643_STEMMA_5733_HANZI.md` | 89,571 | 464 | `2aed04a86810d65965cf1ef22e803b9305e41c241233a6efc43e690d01267db0` |
| P2 | REVIEW | `docs/papers/reviews/REVIEW_P2_DIAZ_1643.md` | 106,695 | 624 | `2b2268781376dd7addcc060f0faf707bff55b45e0d402b24e3e54ed8e96d54ca` |
| P2 | RESPONSE | `docs/papers/reviews/RESPONSE_P2.md` | 27,504 | 166 | `d431b8153694980cf0f688fbbeb291371991c83de1dc7228385b8cde60e4af42` |
| P3 | PAPER | `docs/papers/PAPER_03_ANGELICA_BNF_PARALLEL_ANCHORING.md` | 83,423 | 380 | `5a26d8e2e2335860b100bef27b119c2beb174249f048d0ebb9a4cdd2b9708210` |
| P3 | REVIEW | `docs/papers/reviews/REVIEW_P3_ANGELICA_BNF.md` | 98,447 | 571 | `8fbff408fa347c8570a48ef46a49827d29dcd13b7edb6bf943e43d9a5f784e3d` |
| P3 | RESPONSE | `docs/papers/reviews/RESPONSE_P3.md` | 27,004 | 173 | `d433aecb0c78133de6deaf21d1f0ea386221f39899c6d64ce635a7166d3d7904` |
| P4 | PAPER | `docs/papers/PAPER_04_EARLY_HOKKIEN_TONES_ORTHOGRAPHY_1620_1838.md` | 97,337 | 376 | `93a04a128992b3b3e8bd379b09320b8d0728c442df98bebbb05bc4061d738e4c` |
| P4 | REVIEW | `docs/papers/reviews/REVIEW_P4_HOKKIEN_DIACHRONIC.md` | 98,516 | 538 | `a77fdcf106b5d98ddfce5181346949a3b89835c4c938febfec427fa3dcf351c3` |
| P4 | RESPONSE | `docs/papers/reviews/RESPONSE_P4.md` | 24,554 | 126 | `4f743cd39d5fdcca44262ab15c1e0057cd06971058020a38b451979e08fb19fd` |
| P5 | PAPER | `docs/papers/PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md` | 96,626 | 428 | `48610cd78383016f97c4fa4362cbfcc96c236e190969d09bfab4524ed772d24c` |
| P5 | REVIEW | `docs/papers/reviews/REVIEW_P5_MEGA_SWARM_DH.md` | 113,182 | 652 | `00f58bfe2fe230d375c1ceda8208ae1198488d5d7e6c307fbeafbecbad03b6e8` |
| P5 | RESPONSE | `docs/papers/reviews/RESPONSE_P5.md` | 28,786 | 178 | `91d02050d4213408e7c9a90afb4106d89947e046e5ea171e62a391cbbbf99367` |

---

## Final Re-Review Certification

- **Read-Only Auditor Discipline Confirmed**: `qa-w16-rereview` made zero edits to any manuscript, review, or response file; all fixes were applied independently by `w16-sync-fixer` and re-verified on disk.
- **Final Suite Verdict**: **`QA_W16_REREVIEW_PASS`** — **Papers 1–4 = `Accept`**; **Paper 5 = `Accept with Minor Technical Polish`** *(Architecture/Computational Historiography track; v1.1.0 empirical benchmark & schema-validation roadmap transparently documented)*. All 5 manuscripts pass Gate 1 (`10/10`), Gate 2 (`5/5`: `0` prose em-dashes, `0` exclamation marks, `0` strict ZH/EN clichés, `0` internal pipeline jargon, `0` uncited refs), Gate 3 (`36/36` table arithmetic + `0` cross-paper conflicts), and Gate 4 (verified SHA-256 inventory).
