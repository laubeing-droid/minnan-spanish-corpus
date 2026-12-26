# Point-by-Point Response to Reviewers — Paper 1

- **Manuscript**: `docs/papers/PAPER_01_MANILA_TRILOGY_PHONETIC_LOANS.md`
- **Revised Title**: 《1593–1607 年马尼拉汉文木刻三部曲的西闽对音与早期闽南语音系构拟》（*Spanish-to-Hokkien Phonetic Transliterations and the Phonology of ~1600 Zhangzhou/Manila Hokkien in the 1593–1607 Manila Woodblock Trilogy*）
- **Review Package Addressed**: `docs/papers/reviews/REVIEW_P1_MANILA_TRILOGY.md` (Round 1 Major Revision; 5-Member Panel: EIC, R1, R2, R3, Devil's Advocate)
- **Revision Date**: 2026-12-26
- **Coverage**: All 10 Required Revisions (`R1–R10`), all Devil's Advocate findings (`DA-C1`, `DA-C2`, `DA-M1–M4`, `DA-m1–m2`), and all 7 Suggested Revisions (`S1–S7`), plus full Anti-AI prose telemetry.

---

## Executive Summary of Major Revisions

We thank the Editor-in-Chief, the three peer reviewers, and the Devil's Advocate for an extraordinarily thorough and constructive review. Every critical numerical, methodological, philological, theoretical, bibliographic, and stylistic issue raised in Round 1 has been resolved directly against the primary diplomatic corpus, the empirical correspondence database, and the two-round high-resolution visual verification log, without fabricating any unverified numbers or readings:

1. **Quantitative & Statistical Reconciliation (`R1`, `DA-C2`, `R5`)**: Reconciled the `314/553` representative-form subset (`4,712/6,009 = 78.4%` of tokens, covering `290/290` clusters) with a **100% full-corpus 553-variant census** (`1,081` tokens) for `/ʃ~ʒ/ → /x/` (Table 8: conservative `s-` `969` vs innovative `h-` `93` vs `Ø/other` `19`; outlier-excluded `s-` `182 [66.2%]` vs `h-` `93 [33.8%]`; two-tailed Fisher's exact tests by token $p = 1.78 \times 10^{-7}$, by cluster $p = 0.370$, by vowel frontness $p = 0.336$). Closed every row of Tables 6 and 7 to 100% with explicit residual (`其他`) counts and added log-likelihood $G^2$ tests to Table 9.
2. **Epistemic Restructuring & Historical Phonology (`R2`, `DA-C1`, `R8`)**: Broke bidirectional Spanish–Hokkien circularity via an explicit **asymmetric triangulation framework** (§4 intro), stratified authors by Iberian dialect provenance (Cobo/Toledo, Nieva/Old Castile, Mayor/Valencia), anchored Hokkien to contemporaneous Zhangzhou benchmarks (Klöter 2011 *Arte*, *Lijingji*, Douglas 1873, Ang Uijin, Lien Chinfa), reframed `b/m` as rime-conditioned complementary distribution (`90.9%` of `/m/ → b-` occur in `-n/-ng/-k` oral-vowel rimes), explained `/e/ → i` (`35.5%`) and `/o/ → u` (`25.0%`) vowel raising via Hokkien rime gaps, and framed `-s` vs `-sC-` repair within loanword phonology theory.
3. **Philological & Archival Precision (`R3`, `R4`, `R6`, `DA-M1–M4`, `S1–S4`)**: Corrected `嗃呣𠵸` → `嗃呣𠿢` (`U+20FE2 = ⿰口羨`, isolating `𠿢 = Juan`), replaced `*Gosén*` with 16th-century Vulgate *Gessen* (`1607 p.371, 388–389`), annotated `微尔誅奚黎氏` dittography and `延/厎` in Table 4, integrated `罗民勝訟挨氏` (`勝 = -na-`) into §3.2 alongside cursive paleographic derivation, supplied the exact folio for `牽手` (`1607 p.554`, `二百六十三r`), quoted all four 1606 *Bianlan* licensing dates (`p.13–16`), resolved the `DIOS` `1,759` vs `1,757` difference (`p.349→350` and `p.423→424` cross-page `僚|氏`), stratified the `290` clusters into `77` institutionalized loanwords vs `213` proper-name transliterations, tempered `南靖縣城隍` alongside `p.646–648` Mazu lore, and removed internal script QC (`COMP_03`) from Table 10 (now 9 refinements strictly targeting published prior scholarship).
4. **Literature, Structure, Register & Anti-AI Overhaul (`R7`, `R8`, `R9`, `R10`, `S5–S7`)**: Achieved 100% 1:1 reference-to-body integrity (`68/68` matched, `0` ghost references), added a dedicated **§6 Discussion & Limitations** (including Nagasaki Kirishitan and Mainland Jesuit comparisons and three-stage workshop agency) plus **§8 Data Availability & AI-Assisted Research Disclosure**, purged all `95` internal engineering-jargon leaks to `0`, eliminated all `28` em-dash spans (`5 —— + 23 —` → `0`), and reduced AI-report clichés from `29` to `0`.

---

## Part 1: Required Revisions (`R1–R10`) and Devil's Advocate Critical/Major Items

Format: **R** (Reviewer Comment) → **A** (Author Response) → **C** (Concrete Manuscript Change & Locator).

### R1 & DA-C2: `314/553` Sub-Sampling, `h-` `n = 29` vs `58+` Contradiction, Table 5–6 Row Sums, and Multi-Label Coding

- **R**: Reviewer 1 (W1, W2) and Devil's Advocate (`DA-C2`) identified a critical contradiction: Table 5 and §4.3 reported all 17 innovative `/x/ → h-` clusters as totaling `n = 29` tokens while listing `孚番氏/孚留氏` (`49×`) and `扶勝氏/孚膀氏` (`9×`) inside that group (`58 > 29`). Nearly every row of Tables 5 and 6 had silent uncounted residuals, and the 16 mutually exclusive alignment labels lacked precedence rules.
- **A**: Auditing the alignment database revealed the exact cause: the `314` aligned forms (`1,076` syllable pairs) cover `100%` of the `290` clusters (`1` primary form per cluster plus `24` secondary forms across `21` polymorphic clusters, representing `4,712 / 6,009 = 78.4%` of all tokens), but in `JUDIOS` (`49×`) and `JUDAS` (`13×`) the representative subset aligned only single low-frequency forms (`孚留氏` `1×` and `扶膀氏` `1×`), omitting `孚番氏` (`46×`), `扶勝氏` (`5×`), and `孚膀氏` (`4×`). To resolve this completely without misrepresenting the database, we now (1) transparently state the exact scope of the `314`-form subset (`4,712/6,009 = 78.4%`) in §4 intro, Table 2, and Table 6 note; (2) conduct a **100% full-corpus `553`-variant census** of all `48` `/ʃ~ʒ→x/` clusters (`1,081` total tokens) in a new Table 8 showing exact reconciliation (`s-`: `969`; `h-`: `93`, explicitly enumerating every member including `孚番氏/孚留氏` `49` and `扶勝氏/孚膀氏` `12`; `Ø/other`: `19`); (3) add explicit `其他` residual entries to every row of Tables 6 and 7 so every row sums to 100%; and (4) analyze onset, nucleus, coda, and graphic-shorthand features orthogonally (multi-label) while noting the `239` unaligned minor graphic variants honestly in §6.3 (Limitations).
- **C**:
  - **§4 intro**: Explicitly specifies `314` aligned forms (`290/290` clusters, `4,712/6,009 = 78.4%` of tokens, `323` unique hanzi) and orthogonal multi-label phonological analysis.
  - **Table 6 (formerly Table 5) & Table 7 (formerly Table 6)**: Split merged slashed rows (`k/kɾ`, `p/t`, `f/fɾ`, `s/ts~s̪`, `-p/-b`, `-d/-t`, `-k/-ɡ`, `-l/-ɾ`, `-s/-s̪~z`) and added explicit `其他` residual counts so every single row sums to 100%; added footnote on `-ks` (`1`) and `-f` (`1`).
  - **§4.3 & new Table 8**: Displays side-by-side `314`-form subset vs complete `553`-variant (`100%` token) counts for `/ʃ~ʒ→x/`, reconciling `n = 29` (subset) with `n = 93` (full corpus) to the single token.

---

### R2 & DA-C1: Breaking Spanish–Hokkien Circularity, Zhangzhou Diagnostics, `b/m` Allophony, and Vowel Raising

- **R**: Devil's Advocate (`DA-C1`) and Reviewer 2 (W3, W4) exposed bidirectional epistemic circularity in using unanchored 1593–1607 Spanish (collapsing Toledo, Old Castile, Valencia, and Ecclesiastical Latin) as a gauge for ~1600 Hokkien (via 1913 Amoy Campbell) while simultaneously using those Hokkien characters to date Spanish `/ʃ~ʒ→x/` and *yeísmo*; also flagged mischaracterization of `b/m` complementary distribution and unanalyzed `e→i` (`35.5%`) / `o→u` (`25.0%`) vowel raising.
- **A**: We completely redesigned §4 around an **asymmetric triangulation framework**:
  1. Only **independently fixed, stable** 16th-century Spanish segments (`/p, t, k, b~β, d, ɡ, m, n, l, ɾ, r, f, s/` and `/a, e, i, o, u/`, per Alonso 1955/1969, Lapesa 1981, Penny 2002) are used to reconstruct ~1600 Hokkien (§4.1–4.2).
  2. Conversely, unstable Spanish variables (`/ʃ~ʒ→x/`, `/ʎ→j/`) are never used to reconstruct Hokkien; instead, **independently anchored** Hokkien `s-` vs `h-` oppositions (verified via Middle Chinese 心/审 vs 晓/匣, 1566 *Lijingji*, and c.1620 *Arte* romanization in Klöter 2011) probe transitional Spanish inputs stratified by author provenance (**Cobo**: Toledo/La Mancha; **Nieva**: Old Castile; **Mayor**: Valencia) and Castilian vs Ecclesiastical Latin strata (§4.3).
  3. Replaced sole reliance on Campbell (1913) with direct Zhangzhou-vs-Quanzhou diagnostics (§4.1: Zhangzhou `-e` in `茶/迷/西/黎`, `-ian` in `延/羨`, and Middle Chinese 日母 `j-/l-` in `兒(兀)` and `儒`, compared with Klöter 2011 and Douglas 1873).
  4. Reframed `b/m` quantitatively (§4.1): `41/41` `/m/ → m-` types use nasalized-rime graphs (`媽/馬/麻/冒/綿/毛`), whereas `20/22` (`90.9%`) `/m/ → b-` types use oral-vowel `-n/-ng/-k` literary rimes (`民 bîn`, `冥/明 bîng`, `汶/文 bûn`), confirming rime-conditioned complementary distribution (`[m]` before nasalized rimes, `[b]` before oral vowels) rather than "`b-` penetration."
  5. Added explicit phonological analysis of `/e/ → i` (`35.5%`) and `/o/ → u` (`25.0%`) vowel raising (§4.2) driven by Hokkien rime-inventory gaps (absence of native `*-en/*-em/*-et` and `*-on/*-or`) and close-mid `[o]` approximation via literary `-u` (`厨 tû`, `呂 lū`, `儒 jû`).
- **C**: **§4 intro**, **§4.1** (paragraph 2 & new paragraph 3 on Zhangzhou diagnostics), **§4.2** (paragraph 1 on vowel raising), **§4.3 & Table 8** (author dialect stratification).

---

### R3 & DA-M3: Concrete Philological & Etymological Corrections (`嗃呣𠿢`, `*Gessen*`, `微尔誅奚黎氏`, `勝 = -na-`)

- **R**: Reviewer 2 (W1) and Devil's Advocate (`DA-M3`) caught four concrete philological defects: (1) `嗃呣𠵸` (*Cobo Juan*) misglossed as `(*Juan* siān)` (and raw `𠵸` misencoded vs second-round visual check `𠿢`); (2) `奚省` misattributed to modern `*Gosén*` instead of 16th-century *Gessen*; (3) Table 3 `微尔誅奚黎氏` (*Virtudes*) lacking dittography commentary and `延/厎` unexplained; (4) §3.2 over-claiming `膀/勝/𦛨 = 臘` as "无一例外" and exclusively `/la, ɾa, da, rra/` despite Table 3 `罗民勝訟挨氏` (`勝 = -na-`) and lacking cursive graphic derivation.
- **A**: Every single error was verified directly against the diplomatic JSONL corpus and visual overlay log and corrected cleanly:
  1. Incorporated second-round visual verification (`W8-219`, 1593 *Shilu* `p.16`): the woodblock carves **`嗃呣𠿢`** (`U+20FE2 = ⿰口羨`, not `𠵸`), and §4.3 explicitly glosses `嗃`=Ko, `呣`=bó, **`𠿢`=siān (*Juan*)**, isolating only the third graph as *Juan*.
  2. Verified `奚省` on `1607《格物》p.371, 388–389` (`6×`) and corrected `*Gosén*` to Vulgate/16th-century ***Gessen* (*Gesén*)**, explaining `<ge->` (`/xe-/`) → `奚` (`he`).
  3. Added explicit textual-critical notes in **Table 4 (formerly Table 3)** flagging `-奚黎氏` in `微尔誅奚黎氏` as scribal/carver dittography from lines 1–2 (`延奚黎氏`, `亞奚江奚黎氏`), noting `厎` (`1606 p.69`) as a likely carved corruption of `延/安`, annotating `勝 = -na-` in `罗民勝訟挨氏`, and explaining `儒 = -no-` in `陀罗儒士`.
  4. Removed "无一例外" and "专译" from **§3.2**, added the Ming Fujian cursive-to-woodblock reduction chain (`臈/臘` → `𦛨` → `膀/勝`, citing *Lijingji* and *kua-a-tsheh* parallels), and explicitly integrated `罗民勝訟挨氏` (`勝 = -na-`) as evidence of Hokkien `l/n` proximity.
- **C**: **§2.1** (`嗃呣𠿢`), **§2.4** (round-2 patch list), **§3.2 & Table 3**, **§3.3 Table 4** (`微尔誅奚黎氏`, `厎`, `勝`, `儒`), **§4.3** (`嗃呣𠿢` and *Gessen*).

---

### R4 & S1: Two-Round Visual Overlay Integration (`144` Patches), Baseline CER Transparency, `DIOS` `1,759` vs `1,757`, and Data Availability

- **R**: Reviewer 1 (W4) and EIC (W4) flagged unintegrated second-round (`89`) visual patches, absence of a random-page CER audit, lack of a Data Availability statement, and the unbridged `+2` difference in `DIOS` between Table 2 (`1,759`) and Table 7 (`1,757`).
- **A**:
  1. Audited all `89` second-round trilogy patches (`20` `CORRECTED`, `48` `VERIFIED_VARIANT`, `21` `VERIFIED_ILLEGIBLE`) and incorporated their key philological corrections directly into the text (`嗃呣𠿢`, `唚`, `山羨茅知实踏`, `呀膀舍`, `沙膠覽民厨`, `別孫耶`, `挨氏卑兀厨`, and 1593 `p.62` `和尚王` `+1`), while transparently stating that aggregate Table 2/6/7 lexicon counts rest on the complete first-round overlaid corpus (`209,900` chars).
  2. Investigated the `DIOS` `+2` discrepancy directly in the sealed 1607 *Gewu* JSONL and discovered its exact cause: Table 9 (formerly Table 7) counts per-page (`791` in 1607 *Gewu*, total `1,757`), whereas Table 2 counts the continuous full-book stream (`793` in 1607 *Gewu*, total `1,759`), capturing **two exact cross-page `僚|氏` occurrences** (`p.349` final char `僚` + `p.350` initial char `氏`, and `p.423` final char `僚` + `p.424` initial char `氏`). Both Table 2 and Table 9 now carry an explicit harmonization footnote.
  3. Rather than fabricating an unmeasured CER statistic, we state transparently in **§2.4** and **§6.3 (Limitations)** that the `144` high-resolution checks were targeted at high-risk transliterations, column anomalies, and unclear spans (with `12/12` blind checks per round), and that a stratified random-page full-character CER audit across the remaining `209,808` unpatched characters remains an explicit task for future corpus releases.
  4. Added a dedicated **§8 数据可用性与人工智能辅助研究声明 (Data Availability & AI-Assisted Research Disclosure)**.
- **C**: **§2.1 (Table 1)**, **§2.4**, **Table 2 footnote**, **Table 9 footnote**, **§6.3**, and **§8**.

---

### R5 & DA (Unexamined Premise, Ignored Alt #1–2): Inferential Statistics, Outlier Controls, and Genre/Scribe Decoupling

- **R**: Reviewer 1 (W3) and Devil's Advocate noted that `西士` (`714×`) + `唆習` (`73×`) dominate `s-` tokens, statistical tests were absent from §4.3 and Table 7, and 1606→1607 lexical shifts (`俺/咱`, `典汝`, `十粒`, `解罪`) were mistakenly framed as a 14-year diachronic evolution despite a 12-month gap between two distinct genres and scribes.
- **A**:
  1. Added full two-tailed **Fisher's exact tests** and **outlier-excluded counts** (`excl. 西士 714 & 唆習 73`: `s-` `182 [66.2%]` vs `h-` `93 [33.8%]`) to **§4.3 & Table 8**, demonstrating that while token counts differ significantly between 1606 and 1607 ($p = 1.78 \times 10^{-7}$), cluster-level counts do not ($p = 0.370$, nor by vowel frontness $p = 0.336$). Accordingly, reframed §4.3 around **lexicalized liturgical fossils vs newer biblical coinages + author dialect stratification**.
  2. Added **log-likelihood $G^2$ statistics** (`1606` vs `1607`, $N_1 = 67,066$, $N_2 = 118,438$) to every row of **Table 9 (formerly Table 7)**, reorganized Table 9 to explicitly separate syntax/function words from genre-bound topical terms (`解罪/抵还`, `十粒/一粒`, `蟳/蚶/虼蚤`), and rewrote **§4.4** to decouple **genre divergence** and **Sangley collaborator idiolect** from chronological language change.
- **C**: **§4.3 & Table 8**, **§4.4 & Table 9**.

---

### R6, DA-M1 & DA-M2: Two-Tier Stratification of `290` Clusters & Calibrating the `南靖縣城隍` Claim

- **R**: Devil's Advocate (`DA-M1`, `DA-M2`) and Reviewer 3 cautioned against conflating `213` proper-name transliterations (many Old Testament hapaxes) with spoken loanwords without stating cluster-splitting rules, and against leaping from one folklore anecdote (`南靖縣城隍`, `p.626`) to the collaborator's personal county of origin while ignoring Putian Mazu lore (`p.646–648`).
- **A**:
  1. Stratified **§3.1 & Table 2** explicitly into **Tier A: Institutionalized Religious & Cultural Loanwords** (`77` clusters `26.6%`, `202` variants, `4,775` tokens `79.5%`, mean `62.0` tokens/cluster, `28` hapaxes) vs **Tier B: Textual Proper-Name Transliterations** (`213` clusters `73.4%`, `351` variants, `1,234` tokens `20.5%`, mean `5.8` tokens/cluster, `87` hapaxes), grounded in Poplack & Sankoff (1984) and Haspelmath (2009), and stated explicit headword-splitting rules (e.g., `24/41` lexicalized `山+X` saint compounds; separate angelic choir ranks).
  2. Removed all "确凿地缘指纹 / 直证南靖籍贯" claims from the Abstract, **§4.4**, and **§7 Conclusion**. Section 4.4 now presents `p.626` (`南靖縣城隍`) and `p.646–648` (`娘媽` Putian/Meizhou Mazu) together, explicitly cautioning that neither anecdote proves an individual collaborator's native county and interpreting both as evidence of Zhangzhou-prefecture and coastal Minnan popular-belief circulation in Manila.
- **C**: **Abstract**, **§3.1 & Table 2**, **§4.4**, **§7 Conclusion**.

---

### R7: Closing Domain Literature Gaps & 100% 1:1 Reference–Body Integrity

- **R**: Reviewer 2 (W2) and EIC (W2) identified missing core scholarship in Minnan phonology, missionary Sinology, and Early Modern Spanish phonology, plus `7+` uncited ("ghost") references, missing baselines (Campbell 1913, Luis de Granada), and author-name inconsistency (`Liu, Li-Mei` vs `Liu Liu, Li-Mei`).
- **A**:
  1. Substantively integrated **Ang Uijin (1996, 2013)**, **Lien Chinfa (2001, 2015)**, **Ting Pang-hsin (1983)**, **Yang Hsiu-fang (1991)**, **Coblin (2000)**, **Douglas (1873)**, **Campbell (1913)**, **Klöter (2011)** (actively engaged on *sangley*, 日母 `j-/l-`, and `典`), **Boxer (1947)**, **Dudink & Standaert (2001)**, **Luis de Granada (1565, 1583)**, **Alonso (1955, 1969)**, **Boyd-Bowman (1976)**, **Lapesa (1981)**, **Penny (2002)**, and 9 foundational contact-linguistics/loanword-phonology works (**Silverman 1992; Paradis & LaCharité 1997; Peperkamp & Dupoux 2003; Kang 2003, 2011; Kenstowicz 2003; Miao 2005; Hsieh et al. 2009; Poplack & Sankoff 1984; Haspelmath 2009**).
  2. Substantively cited `BNE MSS/6040`, `Gil-Oslé & Zhang (2022)`, `Liu, Dun (2004)`, `Padrón (2020)`, `Zhang & Gil-Oslé (2023)`, `Lee et al. (2021, 2022, 2024)`, and `Xiao (2020/2021, 2022, 2025/2026)` in text; removed tangential uncited entries (`Li & Paniagua Pérez 2023`, `Peng 2025`); standardized `Liu, Li-Mei (劉莉美)` (2020, 2024). Automated 1:1 audit confirms **`68 / 68` references cited in body (`0` ghost references)**.
- **C**: **§1**, **§2.1**, **§3.1**, **§4**, **§6.1**, and **References**.

---

### R8: Loanword Phonology Theory, Comparative East Asian Missionary Context, & Three-Stage Workshop Agency

- **R**: Reviewer 3 (W1, W2, W3) requested theoretical engagement with loanword phonology (especially `-s` vs `-sC-` repair), comparison with the Nagasaki Kirishitan Press and Mainland Ming Jesuits (Ruggieri 1584, Ricci 1603), and an explicit `Friar → Sangley Scribe → Woodblock Carver` agency model (plus post-1603 context for `sangley → china Christiano`).
- **A**:
  1. Introduced the **three-stage Binondo workshop model** (`西班牙修士口授／释义 → 闽南双语协译与写样人择字 → 比农多坊刻工上版镌刻`) in **§2.1** (and linked Pedro de Vera's `sãgley Impresor` → `china Christiano` shift to post-1603 Sangley Massacre colonial politics) and applied it to graphic shorthand in **§3.2** and **§6.2**.
  2. Framed **§4 intro**, **§4.2**, and **§6.2** within perceptual vs phonological vs orthographic loanword adaptation models, highlighting the word-final `-s → 氏 sī` vs preconsonantal `-sC- → 实 si̍t` complementary repair as perceptual-cue-driven positional repair.
  3. Added **§6.1** comparing Binondo's hybrid Chinese-woodblock + European-movable-type books with the Nagasaki/Amakusa Kirishitan Press (and 1630 Manila *Vocabulario de Iapon*, Jurilla 2023) and situating 1606 `看弥撒` and 1607 `天主/無極` resurgence (`太極` → `0`) within the **Macao–Fujian–Manila–Nagasaki** network following Ruggieri (1584) and Ricci (1603).
- **C**: **§2.1**, **§3.2**, **§4 intro & §4.2**, and **§6.1–6.2**.

---

### R9 & DA-M4: Purging Internal Jargon, Removing `COMP_03` (`R10`) from Table 10, & Adding Discussion/Limitations

- **R**: EIC (W1, W3) and Devil's Advocate (`DA-M4`) objected to `85`+ internal pipeline identifiers (`AUDIT_01`, `DB_02`, `COMP_03`, `Wave 8A/8B`, `W8-xxx`, `JSONL`, `unclear_spans`, `Tier-1`, `per 10k`, internal file IDs), counting internal script bug-fixes (`COMP_03`, old `R10`) among refinements to published prior scholarship, and lacking a dedicated Discussion & Limitations section.
- **A**:
  1. Purged **100% of internal pipeline identifiers (`95 → 0`)** throughout the manuscript, replacing them with standard Sinological prose and archival shelfmarks (`BNE R/33396`, `ÖNB Sin. 282-A`, `ÖNB Sin. 267-A`).
  2. Removed old `R10` (`COMP_03` script self-fixes) from **Table 10 (formerly Table 8)**, leaving **nine (`1–9`) refinements exclusively addressing published prior scholarship**; automated pre-screen cleaning now resides strictly in **§3.4** as internal quality control.
  3. Added a full **§6 讨论与研究局限** (§6.1 East Asian comparative context; §6.2 theoretical & bibliographic generalizability; §6.3 four explicit methodological limitations) before a concise **§7 结论** and **§8 数据可用性与人工智能辅助研究声明**.
- **C**: Whole manuscript; **§3.4**, **§5 & Table 10**, **§6.1–6.3**, **§7**, **§8**.

---

### R10: Academic Register, Abstract Tightening, & Anti-AI Prose Refinement

- **R**: EIC (W3) flagged oversized abstracts (772 Chinese chars / ~450 English words), `42` promotional clichés and formulaic transitions, nested `——` em-dashes, `318` inline bold spans, and `850–1,027`-char data-dump paragraphs (`L127`, `L129`, `L178`).
- **A**: Executed a full line-by-line prose craft overhaul in restrained Chinese historical-linguistics register (*BIHP* / *T'oung Pao* tone): shortened the Chinese and English titles; condensed the English Abstract from ~450 to `237` words and tightened the Chinese Abstract sharply; broke `L127` and `L129` into concise analytical prose plus compact **Table 3**; replaced the `L178` snake_case wall of text with clean Chinese prose; stripped all promotional hyperbole and AI throat-clearing openers (`29 → 0`); eliminated all em-dashes (`28 → 0`); and slashed inline prose bolding (`160 → 13`, retaining only title/keyword/section lead-ins). See **Part 3** below for exact automated telemetry.
- **C**: Whole manuscript (especially Title, Abstracts, §§2–7).

---

## Part 2: Suggested Revisions (`S1–S7`) & Devil's Advocate Minor Items (`DA-m1–m2`)

| ID | Summary of Comment | Action Taken | Exact Locator in Revised Paper 1 |
| :---: | --- | --- | --- |
| **S1** | Reconcile `DIOS` `1,759` (Table 2) vs `1,757` (Table 7) | **Implemented**: Verified exact cause directly in sealed 1607 *Gewu* JSONL (`p.349→350` and `p.423→424` cross-page `僚\|氏`) and added harmonization footnotes to both tables. | Table 2 footnote; Table 9 footnote |
| **S2 / DA-m1** | Quote all four 1606 *Bianlan* licensing dates and temper Herrera `22 de Junio de 1606` misprint speculation | **Implemented**: Quoted all four exact licensing dates verbatim from `ÖNB Sin. 282-A p.13–16` (`26 mayo 1605`, `23 julio 1605`, `26 agosto 1605`, `22 junio 1606`) and presented pre-press approval vs typesetting slip objectively. | §2.1 paragraph 3; Table 10 Item 3 |
| **S3 / DA-m2** | Hedge `干施耶` (`n = 2`) *yeísmo* claim | **Implemented**: Tempered explicitly as a suggestive clue pending larger corpus confirmation, noting analogical `-ia` leveling (`啞/耶`) cannot be excluded on four tokens of one toponym. | §4.3 final sentence (removed from Abstract & Conclusion) |
| **S4** | Add exact folio/page for `牽手` (*Matrimonio*) and connect `典` to *Lijingji* / *DHS* | **Implemented**: Verified exact folio **`1607《格物》p.554`（`二百六十三r`，铅笔 `271`）** in Table 5 (`p.547–554`) and linked `典` to early Southern Min benefactive/dative syntax (*Lijingji* / *DHS*, Lien 2001; Klöter 2011). | §3.3 Table 5; §4.4 final paragraph |
| **S5** | Report cross-book cluster overlap counts and clarify `298` unclear spans vs `50` 1606 patches | **Implemented**: Reported exact cross-book overlap (`1593` only `5`, `1606` only `58`, `1607` only `169`, `1593∩1607` `2`, `1606∩1607` `53`, all three `3`: *Dios*, *San Agustín*, *Adán*) and clarified `298` unclear spans vs prioritized `50` 1606 visual checks. | Table 1 footnote; §3.1 paragraph 3 |
| **S6** | Add English translation for `B380–B381` (`葡萄多葩`), gloss *sangley* and *Shiba jiao*, and note global library generalizability of §2.3–2.4 | **Implemented**: Added full English glosses beneath both `B380–B381` block quotes, defined *sangley* (`生理/常来`) on first mention, glossed *Shiba jiao*, and added §6.2 on global Google-vs-institutional rare-book scan generalizability. | §1 paragraph 1; §2.3 block quotes; §4.4; §6.2 |
| **S7** | Split merged slashed rows in Table 5 and document supplementary appendices | **Implemented**: Split every merged row in Table 6 and Table 7 into clean single-feature rows with 100% row sums; documented archived companion matrices (16-claim van der Loon checklist, 144-entry patch log, 1,076-row alignment sheet) in §8. | Tables 6 & 7; §8 Data Availability |

---

## Part 3: Anti-AI Prose Telemetry & Quantitative Reconciliation Summary

### 3.1 Automated Before → After Prose Quality Telemetry (`PAPER_01`)

| Quality Metric | Before Revision (Round 1 Draft) | After Revision (Wave 16 Final) | Target / Gate | Status |
| --- | ---: | ---: | :---: | :---: |
| File Encoding / Line Endings | UTF-8 no-BOM, LF (`cr=0`) | UTF-8 no-BOM, LF (`cr=0`) | UTF-8 no-BOM, `cr=0` | PASS |
| Em-Dashes (`——` / single `—` / total spans) | `5` / `23` / `28` | **`0` / `0` / `0`** | `≤ 3` (target `0–1`) | PASS |
| Chinese AI Clichés & Promotional Hyperbole | `29` | **`0`** | `0` | PASS |
| English AI Clichés (`delve/crucial/robust/...`) | `0` | **`0`** | `0` | PASS |
| Binary Contrasts (`不是/并非……而是……`) | `2` | **`2`** | `≤ 2` | PASS |
| Internal Pipeline / Workspace Jargon Leaks | `95` | **`0`** | `0` | PASS |
| Inline Bold Spans in Prose (excl. headings/tables/refs) | `160` | **`13`** | Minimal lead-ins only | PASS |
| English Abstract Length (words) | ~`450` | **`237`** | `≤ 250` words | PASS |
| References 1:1 Body-Match Rate | `31/38` (`7+` ghost refs) | **`68/68` (`0` ghost refs)** | `100%` match | PASS |
| Personal Email / Restricted Internal-Note Leaks | `0` / `0` | **`0` / `0`** | `0` / `0` | PASS |

### 3.2 Key Quantitative Count Reconciliations (Old Draft → Revised Manuscript)

| Empirical Metric | Round 1 Draft Value | Revised Value (Verified) | Reason for Update / Reconciliation |
| --- | --- | --- | --- |
| `/ʃ~ʒ/ → /x/` conservative `s-` tokens | `875` (314-form subset only) | **`969`** (full 553-variant census; `875` retained as subset ref) | Full 100% census across all 553 variants (Table 8) |
| `/ʃ~ʒ/ → /x/` innovative `h-` tokens | `29` (contradicted `58+` in prose) | **`93`** (full 553-variant census; `29` explained as subset) | Included `孚番氏` (`46×`), `扶勝氏` (`5×`), `孚膀氏` (`4×`), etc. |
| `/ʃ~ʒ/ → /x/` outlier-excluded (`excl. 西士/唆習`) | Not reported | **`s-` 182 (`66.2%`) vs `h-` 93 (`33.8%`)** | Controls for `81.2%` token skew from 2 liturgical fossils |
| `DIOS` (`僚氏/寮氏/礼音氏`) Table 2 vs Table 9 | `1,759` vs `1,757` (unexplained) | **`1,759` (continuous) vs `1,757` (per-page)** | Verified exact `+2` cross-page `僚\|氏` (`1607 p.349→350`, `p.423→424`) |
| 1593 *Shilu* `和尚王` attestations | `1` (`p.16`, sealed base) | **`1` (sealed) / `2` (post-round-2 overlay, `p.62`)** | Incorporated second-round visual recovery on `p.62` |
| 1593 *Shilu* `p.16` author signature | `嗃呣𠵸` (glossed `*Juan*`) | **`嗃呣𠿢`** (`U+20FE2`, `𠿢 = Juan` only) | Incorporated second-round visual fix (`W8-219`) & fixed gloss |
| Refinements to published scholarship (Table 10) | `10` (included internal `COMP_03`) | **`9`** (published scholarship only) | Moved automated pre-screen QC strictly to §3.4 |
