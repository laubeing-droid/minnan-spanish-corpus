# Point-by-Point Response to Reviewers — Paper 5 (`PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md`)

**Target Manuscript**: `docs/papers/PAPER_05_MEGA_SWARM_HISTORICAL_CORPUS_METHODOLOGY.md`  
**Reviewed Round**: Round 1 (`REVIEW_P5_MEGA_SWARM_DH.md`, Decision: Major Revision)  
**Revised Title (ZH)**: 短命多轨并行代理、交叉互证审计与非破坏性覆层：16–19 世纪多语种历史文献的计算史学工程方法论  
**Revised Title (EN)**: Ephemeral Multi-Track Parallel Agents, Cross-Witness Auditing, and Non-Destructive Overlays: A Computational Historiography Engineering Methodology for 16th–19th-Century Multilingual Archival Corpora  
**Response Format**: Structured **R → A → C** (Reviewer Critique → Author Response → Concrete Manuscript Changes)

---

## 1. Executive Summary of Revisions & Before/After Telemetry

We thank the Editor-in-Chief (EIC), Reviewers 1–3 (R1–R3), and the Devil's Advocate (DA) for a rigorous, field-grounded Round 1 review. We treated every CRITICAL, MAJOR, and MINOR concern—especially the three DA-CRITICAL findings (`DA-C1`, `DA-C2`, `DA-C3`)—as structural obligations rather than cosmetic fixes. Without fabricating any unexecuted experiments or synthetic benchmark metrics, we performed a comprehensive academic restructuring of the manuscript:

1. **Epistemological & Statistical Honesty (`R1`, `R2`, `DA-C1`, `DA-C3`)**: We confronted the "AI grading AI's own homework" critique directly, explicitly separating *intra-family VLM consistency auditing* (`0–2%` spot-check discrepancy; `24/24` blind overlay agreement across `339` items, 95% Wilson CI **`86.2%–100.0%`**; per-specialist `3/3` 95% Wilson CI `43.9%–100.0%`) from *external human-paleographer gold-standard evaluation*. We defined explicit CER/diacritic-stripped CER/tone-F1 formulas, explained why `p0283` (`9.1%–13.6%`) is not directly comparable to Table 3 (`0–2%`), discussed the `asyncio` stateless batch-queue alternative candidly, and acknowledged the current absence of a head-to-head Transkribus/Kraken/eScriptorium/PaddleOCR benchmark as an explicit Limitation and v1.1.0 Future Work agenda.
2. **Transparent Budget Heuristic & Closed-Model Provenance (`R3`, `DA-C2`)**: We reframed the `~60%` (`60.29%` / `59.76%`) prescreener metric transparently as a **deterministic routing visual-budget reduction heuristic** governed by the `medium=0.4` cost weight rather than audited billing logs or accuracy gains, published all exact `PROFILE_THRESHOLDS` from `p2_page_prescreen.py`, and added a dedicated subsection (**§7.4**) disclosing model provenance (`gemini-4-neon-medium`/`high`), closed-API reproducibility limits, and AI-assisted research roles.
3. **Full Transparency on TEI P5, `01_DHS` Truncation, CLDF 1.2, Diplomatic vs. Machine Snapshot, and IIIF (`R4`, `R8`, `DA-M2`, `DA-M3`)**: We explicitly disclosed that `01_DHS_Hispanico_Sinicum.xml` (`1,103` pages, `839,336` B) is exported in `folio-indexed-representative` mode alongside `17` `full` per-book TEI XML files under the `≤15 MB` git budget (with deterministic local regeneration via `export_cldf_tei.py` and full Zenodo packaging queued for v1.1.0); acknowledged the v1.0.0 `<app>` semantic departure and missing `tei_all.rng` / `pycldf validate` checks with a concrete v1.1.0 migration to `<choice><sic><corr>`, `<choice><orig><reg>`, and `<gap>`/`<unclear>`; distinguished *Frozen Machine-Assisted Initial Transcription Snapshot* from *Ink-Audited Diplomatic Overlay* (`0.32%`) and estimated residual error boundaries (`~43,000–86,000` chars at `1–2%`); disclosed CLDF `162/339` (`47.8%`) overlay attachment; and outlined an IIIF/PURL external verification bridge for BNE, ÖNB, BnF, HAB, Leiden, and SBB.
4. **Genre Transformation, Double-Blind Anonymization, Related Work, Transferability & Ethics (`R5`, `R6`, `R7`, `R9`, `DA-M1`, `S1–S5`)**: We eliminated all sprint/engineering jargon (`Wave` `71 → 0`, `RSI-*` `8 → 0`, `Mega-Swarm/大蜂群` `13 → 0`, internal agent handles `10 → 0`), deleted the internal cross-repo sync block (§6.3) and replaced it with a formal Conclusion (§8), enforced strict double-blind anonymization (`Liu, Weibin` / `laubeing-droid` / repo handles `15 → 0`), added a dedicated Related Work section (§2) citing 20 canonical DH/HTR/DSE/FAIR/computational historiography works, added a 4-archive Cross-Archive Transferability Matrix (Table 7) and Ethics subsection (§7.3), reconciled N4 (`5,721` vs `5,719 → 5,733`), and purged AI writing tics (`——` in author prose `12 → 0`, single `—` `14 → 0`).

### Before/After Anti-AI, Jargon-Purge & Anonymization Telemetry

| Verification Metric | Before Revision (Round 1 Draft) | After Revision (Round 2 Submission) | Target / Gate Status |
| --- | ---: | ---: | --- |
| Chinese double em-dash `——` (total / author prose) | `13` (`12` prose + `1` verbatim ref title) | **`1`** (`0` prose + `1` verbatim Liu 2005 title) | **PASS** (`≤ 3` total; `0` prose) |
| Standalone single em-dash `—` (excl. `——`) | `14` (incl. 2 in EN abstract) | **`0`** (`0` in ZH & EN) | **PASS** (`≤ 3`) |
| `Wave` (case-insensitive, full file) | `71` (`59` capitalized + `12` lowercase) | **`0`** | **PASS** (`100%` purged) |
| Internal `RSI-YYYYMMDD-NN` record IDs | `8` | **`0`** | **PASS** (`100%` purged) |
| `Mega-Swarm` / `大蜂群` | `13` | **`0`** | **PASS** (`100%` purged) |
| Internal agent handles (`qa-w*`, `w11-fixer`, `w13-*`) | `10` | **`0`** | **PASS** (`100%` purged) |
| Internal lesson codes (`L3`–`L35`) & tags (`P-04`, `ledger_4`, `TAG-5`, `swarm kill`) | `20+` | **`0`** | **PASS** (`100%` purged) |
| Sprint/promotional slang (`合龙`/`护栏`/`验绿`/`硬刹车`/`第一性原理`/`烧穿`/`铁律`/`滚雪球`/`一举完成`/`严丝合缝`/`双赢`/`暴跌`/`从根源斩断`) | `43` | **`0`** | **PASS** (`100%` purged) |
| Flagged ZH/EN AI clichés (`值得注意的是`, `至关重要`, `delve`, `crucial`, `robust`, `comprehensive`, etc.) | Multiple | **`0`** | **PASS** |
| Robotic binary contrasts (`不是/并非/不仅...而是/而且`) | `3+` | **`1`** | **PASS** (`≤ 2`) |
| Double-blind author/repo leaks (`Liu, Weibin`, `laubeing-droid`, internal repo names) | `15` | **`0`** | **PASS** (anonymized + camera-ready note) |
| Personal emails & restricted third-party reference draft leaks | `0` | **`0`** | **PASS** |
| Encoding & line endings (`BOM`, `CR`) | `bom=False, cr=0` | **`bom=False, cr=0`** | **PASS** (UTF-8 LF-only) |
| International DH / HTR / DSE / FAIR peer-reviewed refs | `0` | **`20`** | **PASS** (`R7` fulfilled) |

---

## 2. Point-by-Point Response to Required Revisions (`R1`–`R9`)

### `R1` (Critical — R1-W1, R1-W2, `DA-C1`, `DA-C3`): Human Gold Standard & HTR/OCR/Async-Queue Benchmarks

- **R (Reviewer Critique)**: The draft asserts that conventional OCR fails and attributes corpus performance to the multi-agent architecture, yet provides neither a human-paleographer gold-standard test set (30–50 stratified pages) nor controlled benchmarks against Transkribus (PyLaia/TrOCR), Kraken/eScriptorium, fine-tuned PaddleOCR, or a deterministic stateless async batch queue.
- **A (Author Response)**: We fully accept this critique and explicitly refuse to fabricate unexecuted benchmark runs. Instead, we completely reframed all empirical claims so that the paper no longer claims unverified superiority over modern HTR frameworks (Transkribus, Kraken/eScriptorium) or stateless deterministic queues:
  1. We replaced the straw-man characterization of "conventional OCR" with an accurate literature review of modern historical HTR (Transkribus/PyLaia, Kraken/eScriptorium, OCR-D; §2.1).
  2. We directly addressed the software-engineering alternative raised by DA (stateless Python `asyncio` batch queue vs. ephemeral bounded-context agents) in §4.1, explaining clearly that a stateless deterministic queue or fine-tuned open-weight Kraken/PyLaia HTR pipeline is preferable for homogeneous print layouts, whereas ephemeral `≤25`-page agents were chosen as an engineering middle ground for highly irregular multi-script manuscripts requiring in-shard layout continuity and ad-hoc crop inspection.
  3. We explicitly stated the absence of a 30–50 page stratified human-paleographer gold standard and head-to-head Transkribus/Kraken/eScriptorium/PaddleOCR/async-queue benchmark as a primary **Explicit Limitation & Future Work** commitment in §7.4 and §8.
- **C (Concrete Manuscript Changes)**:
  - Added **§2.1** reviewing Muehlberger et al. (2019, Transkribus), Kiessling (2019, Kraken), Kiessling et al. (2019, eScriptorium), Neudecker et al. (2021, OCR-D), Ströbel et al. (2022), and Cordell (2017).
  - Added architectural trade-off discussion comparing stateless deterministic async queues vs. ephemeral bounded-context agents in **§4.1**.
  - Added explicit disclosure of the missing 30–50 page human gold standard and external HTR/OCR/async benchmark in **Abstract**, **§4.4**, **§7.4 (item 3)**, and **§8**.

---

### `R2` (Critical — R1-W2, R1-W4, R2-W2, `DA-C1`): Error Formulas, Wilson CIs, Intra-Family Self-Audit Disclosure & `p0283` Gap

- **R (Reviewer Critique)**: Table 3 reports `0–2%` discrepancy rates without defining CER/WER formulas, sampling design, or CIs; `24/24` blind agreement across `339` overlays has a 95% Wilson lower bound of only `86.2%` (`43.9%` per specialist `3/3`) and comes from intra-family VLM agents ("AI grading AI's own homework"); and `p0283` (`9.1%–13.6%`) vs. Table 3 (`0–2%`) lacks a controlled causal bridge.
- **A (Author Response)**: We addressed every element of `R2` and `DA-C1` head-on:
  1. Defined explicit evaluation formulas ($\text{CER} = \text{Levenshtein}(h, r)/|r|$, diacritic-stripped $\text{CER}_{\text{base}}$, and tone-diacritic F1) in §4.4, while explicitly relabeling Table 3's column as **“同族盲抽差异记录（非人类金标准）”** so readers never mistake intra-family VLM consistency for human gold-standard CER.
  2. Computed and reported exact two-sided 95% Wilson confidence intervals in Abstract, §5.2, Table 4, and §8: `12/12` per round (`75.8%–100.0%`), combined `24/24` out of `339` (`7.1%` sampled; **`86.2%–100.0%`**), and per-specialist `3/3` (`43.9%–100.0%`), explicitly noting that this sample cannot rule out up to `~13.8%` uncertainty or shared intra-family model blind spots and noting the absence of human Krippendorff's $\alpha$.
  3. Explicitly bridged the `p0283` (`9.1%–13.6%`) vs. Table 3 (`0–2%`) gap in §4.4, demonstrating why the two numbers are **not directly comparable** (four-way unanchored strict intersection on a single cursive 17th-century folio before schema standardization vs. two-agent intra-family spot-checks across a mixed corpus containing clear woodblock prints and 18th/19th-century letterpress), and rejecting any claim of a "40× error reduction" absent a controlled same-page ablation.
- **C (Concrete Manuscript Changes)**:
  - Rewrote **§4.4** and **Table 3** header/notes with explicit mathematical definitions, intra-family consistency framing, and `p0283` non-comparability analysis.
  - Rewrote **§5.2** and **Table 4** with exact 95% Wilson CIs (`86.2%–100.0%`, `75.8%–100.0%`, `43.9%–100.0%`) and explicit discussion of missing human Krippendorff's $\alpha$.

---

### `R3` (Critical — R1-W3, R3-W2, `DA-C2`): Commercial VLM Provenance, Closed-API Reproducibility & Reframing `~60%` Prescreening Heuristic

- **R (Reviewer Critique)**: The paper hides the underlying commercial VLM identifiers and parameters, harming long-term reproducibility, and frames the `~60%` (`60.29%` / `59.76%`) prescreening reduction as an empirical saving when it is actually a tautological consequence of the self-assigned `medium=0.4` weight applied to `99.5%` medium-routed pages.
- **A (Author Response)**: We completely adopted this critique:
  1. Reframed `60.29%` / `59.76%` everywhere (Abstract, §4.3, Table 2) explicitly as a **deterministic routing visual-budget reduction heuristic**, displaying the exact source formula `1 - (H×1.0 + M×0.4 + L×0.2)/N` and explicitly explaining the tautological caveat that because `99.5%` of pages route to `medium`, the `~60%` estimate is arithmetically governed by the assumed `0.4` weight rather than audited commercial API billing logs (`prompt_tokens`/`completion_tokens`/USD) or accuracy gains.
  2. Added a dedicated subsection **§7.4 (模型溯源、可复现性局限、缺失对照基线与人工智能辅助研究披露)** disclosing the commercial model routing tiers referenced in `p2_page_prescreen.py` (`gemini-4-neon-medium` / `gemini-4-neon-high`), candidly stating that closed-weight commercial APIs cannot guarantee bitwise replication of Stage II visual ingestion years later, cleanly separating the 100% deterministically reproducible offline Python layers from the frozen closed-API ingestion snapshot, and committing to open-weight frozen-checkpoint VLMs (Qwen2.5-VL / InternVL) in v1.1.0.
- **C (Concrete Manuscript Changes)**:
  - Rewrote **§4.3** and **Table 2** with full `PROFILE_THRESHOLDS`, explicit formula disclosure, tautology warning, and false-negative caveat.
  - Created **§7.4** dedicated to Model Provenance, Deterministic vs. Non-Deterministic Reproducibility Split, Missing Benchmarks, and AI-Assisted Research Disclosure.

---

### `R4` (Critical — R2-W1, `DA-M2`): TEI P5 Apparatus Semantics, Schema Validation & `01_DHS` Representative Truncation Disclosure

- **R (Reviewer Critique)**: The paper misuses multi-witness `<app><lem><rdg>` for single-witness transcription corrections/variants/damage, lacks `tei_all.rng`/ODD schema validation, and omits the critical fact from `exports/tei/README.md` that the flagship dictionary `01_DHS_Hispanico_Sinicum.xml` (`1,103` pages) is truncated to `folio-indexed-representative` mode (`839,336` B).
- **A (Author Response)**: We verified `exports/tei/README.md` directly against disk and corrected all coverage statements in full transparency:
  1. Explicitly disclosed in **Abstract**, **§6.4**, **Table 6**, and **§8** that of the 18 per-book TEI XML files (`11,893,635` B total under the `≤15 MB` git budget), **17 works are exported in `full` mode**, whereas **`01_DHS_Hispanico_Sinicum.xml` (`1,103` pages, `21,235` records) is exported in `folio-indexed-representative` mode (`839,336` B)** due to git repository footprint constraints; noted that complete records remain sealed in source JSON and are deterministically regenerable locally via `literature/tools/export_cldf_tei.py`, with un-truncated full XML earmarked for Zenodo v1.1.0.
  2. Candidly acknowledged in **§6.4** and **§8** that v1.0.0 encoded single-witness patches inside `<app><lem><rdg>` and only verified XML well-formedness via Python `xml.etree.ElementTree`, and specified the exact TEI P5 Ch. 11–12 v1.1.0 remediation plan: `<choice><sic><corr>` for single-witness errors, `<choice><orig><reg>` for verified historical variants, `<gap reason="illegible"/>`/`<unclear>`/`<del rend="redacted">` for physical damage/redaction, `<app><lem><rdg wit="...">` reserved strictly for multi-witness collations, and full `tei_all.rng` validation across all 19 files.
- **C (Concrete Manuscript Changes)**:
  - Rewrote **§6.4**, **Table 6**, **Abstract**, and **§8** with complete `01_DHS` mode disclosure, `export_cldf_tei.py` reproducibility note, and explicit v1.1.0 TEI P5 schema roadmap.

---

### `R5` (Critical — EIC-W1, R1–R3 Writing, `DA-M1`): Purge Internal Sprint Jargon & Remove §6.3 Cross-Repo Sync Block

- **R (Reviewer Critique)**: The draft reads like an internal engineering postmortem (`Wave`×59+, `RSI-*`×8, `Mega-Swarm/大蜂群`×13, `L3–L35`, agent handles `qa-w8`..`w13-web-workbench`, operational slang `合龙`/`护栏`/`验绿`/`硬刹车`/`烧穿`, and an embedded cross-repo sync memo in §6.3).
- **A (Author Response)**: We systematically translated every single engineering code and sprint idiom into standard Digital Humanities / Computational Philology terminology (e.g., "ephemeral bounded-context parallel agents", "six-loop cross-textual anomaly detection", "two-stage targeted high-resolution overlay refinement", "iterative engineering error-log", "executable philological constraints"), removed the internal sync block completely, and wrote a formal academic Conclusion (§8). Automated regex verification confirms `Wave = 0`, `RSI-* = 0`, `Mega-Swarm/大蜂群 = 0`, agent handles = `0`, lesson codes = `0`, and operational slang = `0`.
- **C (Concrete Manuscript Changes)**:
  - Retitled manuscript; replaced all sprint terminology across **Abstract, §§1–8, Tables 1–7**.
  - Deleted old **§6.3** cross-repo sync block and replaced it with a formal **§8 结论（Conclusion）**.

---

### `R6` (Critical — EIC-W2, `DA-M1`): Full Double-Blind Anonymization

- **R (Reviewer Critique)**: References Part III exposed `Liu, Weibin` and personal GitHub URLs (`laubeing-droid/minnan-spanish-corpus`, `minnan-historiography-book`), and the body repeatedly referenced internal unpublished repo names.
- **A (Author Response)**: We removed every occurrence of personal names, GitHub handles, and internal repository names (`15 → 0`), substituting `[Anonymized Author]`, `[Anonymized Repository]`, and `[Anonymized Companion Study]` throughout, with a brief separated camera-ready de-anonymization note in the front matter and Data & Code Availability section. We also made the theoretical discussion in §7.1 fully self-contained without depending on an unpublished companion monograph.
- **C (Concrete Manuscript Changes)**:
  - Added double-blind anonymization note in front matter and **Data and Code Availability**.
  - Replaced all 15 identity/repo leaks across body and References; verified `0` leaks and `0` personal emails via automated check.

---

### `R7` (Major — EIC-W3, R1-W1, R2 Detailed, R3-W3): Add Related Work & International DH/HTR/DSE Dialogue

- **R (Reviewer Critique)**: Secondary references contained only 11 Sinological/Hokkien works and zero peer-reviewed DH, HTR, DSE, TEI/CLDF, FAIR, or computational historiography scholarship.
- **A (Author Response)**: We created a dedicated **Section 2 (相关研究与学术定位 / Related Work)** structured into three subsections (§2.1 Historical HTR & VLM transcription, §2.2 Digital Scholarly Editing & TEI/CLDF/FAIR standards, §2.3 Computational Historiography epistemology) and integrated 20 verified international peer-reviewed publications and formal standards, anchoring §7.1 directly in Bode (2018), Drucker (2020), Putnam (2016), and Cordell (2017).
- **C (Concrete Manuscript Changes)**:
  - Added **§2 (2.1–2.3)** and **References Part I (20 entries)**; integrated Bode, Drucker, Putnam, Cordell, Sahle, Pierazzo, Driscoll, Gabler, Forkel, List, Wilkinson, Druskat, Muehlberger, Kiessling, Neudecker, and Ströbel across §§2, 3, 6, 7.

---

### `R8` (Major — R2-W2, R2-W3, R2-W4, R1 Detailed, `DA-M2`, `DA-M3`): Diplomatic Snapshot Distinction, Residual Error Ocean, CLDF `162/339` & IIIF Bridge

- **R (Reviewer Critique)**: The draft conflates byte-frozen raw VLM snapshots with traditional diplomatic editions, ignores residual errors across the un-overlaid `99.68%` body and unmeasured radar recall, omits CLDF's `162/339` overlay attenuation / missing `pycldf validate` / Concepticon / coarse Glottocode `minn1241`, and creates an unverifiable "no-image paradox" without IIIF/PURL anchors.
- **A (Author Response)**: We addressed all four components thoroughly:
  1. **Epistemological stratification (§3.2)**: Explicitly distinguished *Frozen Machine-Assisted Initial Transcription Snapshot* (computational provenance only) from *Ink-Audited Non-Destructive Overlay* (`342 / 106,756 = 0.32%`) and *Derived Layers*, citing Sahle (2013), Pierazzo (2015), and Gabler (2010).
  2. **Sparse-overlay residual & radar recall (§5.2)**: Explicitly calculated the rough residual-error floor (`~43,000–86,000` unverified character slips across `4,299,914` raw characters if `1–2%` holds) and stated candidly that Table 4 measures radar *precision* (`46.6%`) while whole-corpus *recall* remains unmeasured without an error-injection or random-page audit.
  3. **CLDF 1.2 transparency (§6.4)**: Explicitly disclosed `162/339` (`47.8%`: `121 CORRECTED`, `38 VERIFIED_VARIANT`, `3 VERIFIED_ILLEGIBLE`, `90,246 raw`) overlay attachment in `forms.csv` and the genre-filtering reason (`177` prose/non-wordlist patches excluded), coarse Glottocode `minn1241` across three Hokkien doculects, missing Concepticon linkage, and queued `pycldf validate` in v1.1.0.
  4. **IIIF/PURL verification bridge (§3.3 & §6.4)**: Explicitly formulated the copyright-vs-verifiability ("no-image") paradox and specified binding page coordinates to open institutional IIIF/PURL endpoints (BNE, ÖNB, BnF Gallica, HAB, Leiden, SBB) plus archival folio/shelfmark citations for AUST Manila in v1.1.0.
- **C (Concrete Manuscript Changes)**:
  - Rewrote **§3.2**, **§3.3**, **§5.2**, and **§6.4** + **Table 6**.

---

### `R9` (Major — R3-W1, R3-W2): Cross-Archive Transferability Matrix & Archival AI Ethics

- **R (Reviewer Critique)**: Calling the four lessons "axioms" overgeneralizes beyond parallel dictionaries/regular woodblock grids, omitting failure boundaries on Jawi, Ottoman *siyakat*, Qing Manchu–Chinese, and Mesoamerican colonial records; the draft also omits archival labor, paleographic deskilling, >1B-token energy/access inequity, and colonial missionary framing ethics.
- **A (Author Response)**:
  1. Renamed "四条公理" to **"四项核心设计原则（Four Core Design Principles）"** (§7.1) and analyzed the corpus's three structural dividends (paired witnesses, cognate trilogy, stable 9-column woodblock grids).
  2. Added **§7.2** and **Table 7 (Cross-Archive Transferability Matrix)** detailing domain-independent reusable modules, archive-dependent failure points, and concrete degradation/re-architecture paths for Jawi manuscripts, Ottoman *siyakat* tax registers, Qing Manchu–Chinese archives, and Mesoamerican *títulos primordiales*.
  3. Added **§7.3 (学术劳动、去技能化、算力生态与殖民档案伦理)** explicitly crediting archivists/conservators/imaging staff and predecessor philologists, proposing seminar-integrated overlay adjudication against deskilling, reflecting on early >1B-token carbon waste and Global South API access inequality, and flagging colonial missionary framing in modern-Mandarin glosses.
- **C (Concrete Manuscript Changes)**:
  - Rewrote **§7.1**, added **§7.2 + Table 7**, and added **§7.3**.

---

## 3. Point-by-Point Response to Devil's Advocate Stress-Test (`DA-C1`–`DA-C3`, `DA-M1`–`DA-M3`, `DA-m1`–`DA-m2`)

| DA ID | Severity | Core Challenge | Disposition & Exact Manuscript Location |
| --- | :---: | --- | --- |
| **`DA-C1`** | CRITICAL | Circular validation ("AI grading AI's own homework"); `24/339` Wilson lower bound `86.2%`; `p0283` vs. `0–2%` break | **Accepted & Resolved in Framing + Future Work**: Explicitly distinguished intra-family VLM consistency from human gold standards (**Abstract, §4.4, Table 3, §5.2, Table 4, §7.4**); reported exact 95% Wilson CIs (`86.2%–100.0%`, `75.8%–100.0%`, `43.9%–100.0%`); explained why `p0283` and Table 3 are non-comparable. |
| **`DA-C2`** | CRITICAL | Closed-API VLM non-reproducibility & `~60%` `medium=0.4` cost tautology | **Accepted & Resolved**: Reframed `~60%` transparently as a deterministic routing visual-budget heuristic governed by `medium=0.4` (**Abstract, §4.3, Table 2**); disclosed `gemini-4-neon-medium`/`high` provenance and closed-API limits while separating deterministic offline layers (**§7.4**). |
| **`DA-C3`** | CRITICAL | Missing Transkribus/Kraken/PaddleOCR & stateless `asyncio` queue baselines | **Accepted & Resolved in Scope + Future Work**: Reviewed modern HTR accurately (**§2.1**); explicitly analyzed stateless `asyncio` batch-queue trade-offs (**§4.1**); committed to 30–50 page stratified human gold standard & head-to-head HTR/open-VLM/async benchmark as explicit Future Work (**§7.4, §8**). |
| **`DA-M1`** | MAJOR | Sprint postmortem genre & double-blind breach | **Fully Resolved**: Purged `Wave` (`71→0`), `RSI-*` (`8→0`), `Mega-Swarm/大蜂群` (`13→0`), handles (`10→0`), slang (`43→0`), deleted §6.3 sync block, enforced `0` author/repo leaks (**Front Matter, §§1–8, Data & Code Availability**). |
| **`DA-M2`** | MAJOR | Selective omission of `01_DHS` TEI truncation & CLDF `162/339` attenuation | **Fully Resolved**: Explicitly disclosed `01_DHS` `folio-indexed-representative` (`839,336` B) vs. `17` `full` XML books and CLDF `162/339` (`47.8%`) overlay attachment (**Abstract, §6.4, Table 6, §8**). |
| **`DA-M3`** | MAJOR | `0.32%` sparse overlay paradox, `~43k–86k` residual error ocean, unmeasured radar recall | **Fully Resolved**: Explicitly quantified `342/106,756 = 0.32%` coverage, estimated `~43,000–86,000` possible residual slips at `1–2%`, and noted missing whole-corpus recall benchmark (**§3.2, §5.2**). |
| **`DA-m1`** | MINOR | N4 cross-paper discrepancy (`5,721` vs. `5,719 → 5,733`) | **Fully Resolved**: Explicitly reconciled initial unfiltered `5,721` vs. strict `COMP_02` single-Hanzi baseline `5,719` (`+14 → 5,733`) in **§5.1 (Loop 1)**. |
| **`DA-m2`** | MINOR | Uncontextualized $\chi^2$ statistics lacking $df$, $n$, $\phi$, clustering caveat | **Fully Resolved**: Verified exact disk JSON parameters and reported $df=1$, $n$, $\phi$, $p$ plus explicit token-clustering caveats in **§3.1** (`f`: $n=59{,}623, \phi=0.036$; `z`: $n=59{,}623, \phi=0.115$) and **§7.1** (`UB_Ms1027` sandhi: $n=343, \phi=0.341$). |

---

## 4. Point-by-Point Response to Suggested Revisions (`S1`–`S5`)

- **`S1` (Anti-AI prose & punctuation cleanup)**:
  - **R**: Clean up 12 prose `——` em-dashes, EN abstract em-dashes, promotional phrasing (`一举完成`/`严丝合缝`/`双赢`/`暴跌`/`从根源斩断`), and tighten Abstract.
  - **A & C**: Reduced `——` in author prose from `12 → 0` (total `1`, strictly inside Liu Li-mei 2005's verbatim published title), standalone `—` from `14 → 0`, purged all flagged ZH/EN AI clichés and slang (`0` hits), limited binary contrasts to `1` (`≤ 2`), and streamlined both Abstracts into restrained *DSH* / 《数字人文》 academic prose.
- **`S2` (N4 reconciliation & `339 → 342` overlay mapping note)**:
  - **R**: Reconcile `5,721` vs. `5,719 → 5,733` and explain why `339` patches correspond to `342` overlaid records.
  - **A & C**: Reconciled N4 explicitly in **§5.1 (Loop 1)** and added the exact `corpus_search.py` `old_text` page-level matching explanation for `339 → 342` in **Table 3 caption**.
- **`S3` (`p2_page_prescreen.py` thresholds, FN risk & Counter Gate FP caveat)**:
  - **R**: Disclose exact numeric thresholds for all four prescreen profiles, false-negative risk, and Counter Gate false-positive handling for legitimate repetitive formulae.
  - **A & C**: Published all exact `PROFILE_THRESHOLDS` parameters in **Table 2**, added explicit false-negative safety discussion in **§4.3**, and clarified Counter Gate's anomaly-alert + genre-allowlist/human-override role for legitimate high-frequency formulae (`Idem`, `天主`) in **§3.3**.
- **`S4` (Full $\chi^2$ parameters & live gloss examples)**:
  - **R**: Add $df$, $n$, effect sizes for cited $\chi^2$ values and add concrete positive/brittle examples from the derived plain-Chinese gloss layer.
  - **A & C**: Reported full disk-verified $df=1, n, \phi, p$ and token-clustering caveats in **§3.1** and **§7.1**; added two verbatim live-disk examples in **§6.1** contrasting crisp `hanzi_anchored` (`20_Angelica_Ms60` p.3 `Toston. Dinero.`) against brittle `token_gloss` (`17_BNE_MSS6040` p.2 `Biblioteca Clásica Dominicana` → `"图书馆"`).
- **`S5` (Figure captions, workbench prototype framing & References cleanup)**:
  - **R**: Add formal Figure 1 caption & data-model note, moderate "public readability" claim absent user testing, complete Wu Jie (2021) institution, split CLDF/TEI/CFF standards, and move local file paths to Data & Code Availability.
  - **A & C**: Added formal **图 1** caption and primary/foreign-key data-model summary in **§4.2**; reframed the offline workbench honestly as a **technical prototype pending usability testing** (**§6.3, Table 6, §8**); completed 吴洁 (2021) as `福州：福建师范大学博士学位论文`; split Forkel et al. (2018), TEI Consortium (2024), and Druskat et al. (2021) into formal bibliographic entries; and moved all repository paths into **Data and Code Availability**.
