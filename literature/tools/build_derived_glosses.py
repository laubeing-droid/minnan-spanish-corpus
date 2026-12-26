#!/usr/bin/env python3
"""Zero-Visual-Token Derived Gloss Builder (17th-18th c. Spanish/Latin -> Plain Chinese).

Builds a physically isolated, reproducible modern plain-Chinese gloss layer under
`derived_layers/spanish_latin_zh_glosses/` for the 12 Western-language diplomatic
books in the corpus (1592-1730), without EVER modifying any raw sealed diplomatic
JSONL or frozen file.

Key guarantees:
  - Imports and extends `spanish_17c_expander.py` cleanly.
  - Preserves `raw_western` verbatim (byte-for-byte identical to raw diplomatic ink).
  - Keys every record by canonical `record_id` (`{source_id}:p{pdf_page:04d}:{entry_ref}`).
  - Assigns transparent `gloss_confidence` (`hanzi_anchored`, `lexicon_exact`,
    `token_gloss`, `structural`) and `gloss_provenance`.
  - Writes UTF-8 without BOM, LF-only (`cr=0`) JSONL files, manifest, and README.
"""

from __future__ import annotations

import argparse
import glob
import hashlib
import json
import re
import sys
import unicodedata
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

TOOLS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TOOLS_DIR.parent.parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import corpus_search  # noqa: E402
import spanish_17c_expander  # noqa: E402
import western_zh_lexicon as lex  # noqa: E402

# Re-export core lexicon symbols for downstream callers and unit tests
SPANISH_ZH_LEXICON = lex.SPANISH_ZH_LEXICON
LATIN_ZH_LEXICON = lex.LATIN_ZH_LEXICON
PHRASE_ZH_GLOSSARY = lex.PHRASE_ZH_GLOSSARY
TOTAL_LEXICON_LEMMAS = lex.lexicon_summary()["unique_single_lemmas"]

DEFAULT_OUTPUT_DIR = REPO_ROOT / "derived_layers" / "spanish_latin_zh_glosses"

LATIN_LETTER_RE = re.compile(r"[A-Za-zÀ-ÿſ]")
WORD_TOKEN_RE = re.compile(r"[A-Za-zÀ-ÿſ]+")
CJK_RE = corpus_search.CJK_RE
BRACKET_NOTE_RE = re.compile(r"\[([^\]]*)\]|〔([^〕]*)〕")
ROMAN_NUMERAL_RE = re.compile(r"^[IVXLCDMivxlcdm]+[\.\)]?$")
PURE_STRUCTURAL_RE = re.compile(
    r"^(?:[\d\s\.\-\—\–\/,:;\(\)\[\]IVXLCDMivxlcdm°ºª\+□\*]+|"
    r"(?:Tom|tom|Vol|vol|Lib|lib|Cap|cap|Fol|fol|Pag|pag|Col|col|Cod|cod|Ms|ms|MS|Nr|nr|Nro|nro|p|f|c|n)\.?[\s\dIVXLCDMivxlcdm\.\-\/,;:]+)+$"
)
TONE_DIACRITIC_RE = re.compile(r"[āáǎàēéěèīíǐìōóǒòūúǔùâêîôûǖǘǚǜⁿ]")
CEDILLA_SPANISH_E_I_RE = re.compile(r"ç([eéií])")
CEDILLA_SPANISH_A_O_U_RE = re.compile(r"ç([aáoóuú])")
CAP_CEDILLA_E_I_RE = re.compile(r"Ç([eéií])")
CAP_CEDILLA_A_O_U_RE = re.compile(r"Ç([aáoóuú])")

# Pre-compiled abbreviation rules for fast deterministic execution across 50k+ records
_COMPILED_ES_RULES: Tuple[Tuple[re.Pattern, str], ...] = tuple(
    (re.compile(pat), repl) for pat, _lbl, repl in lex.EXTENDED_SPANISH_ABBREV_RULES
)
_COMPILED_LA_RULES: Tuple[Tuple[re.Pattern, str], ...] = tuple(
    (re.compile(pat), repl) for pat, _lbl, repl in lex.LATIN_ABBREV_RULES
)
_WORD_ALPHA_RE = re.compile(r"[A-Za-zÀ-ÿ]+")
_GERMAN_CLIPPING_RE = re.compile(
    r"\b(?:die|der|das|und|über|daß|sich|nicht|chinesische|herr|meadows|universität|"
    r"gelehrte|anzeigen|bemerkungen|regierung|vorlesungen|engländer|wissen|wurde|einigen|"
    r"bayerische|staatsbibliothek)\b",
    re.IGNORECASE,
)


def _latin_uv_variants(tok: str) -> List[str]:
    """Generate safe 18th-c. Latin u/v spelling variants (e.g. ouis->ovis, vrbe->urbe, pluuia->pluvia)."""
    cands: List[str] = []
    # Initial v + consonant -> u + consonant (vrbe->urbe, vsus->usus, vncus->uncus, vnguis->unguis)
    if tok.startswith("v") and len(tok) >= 3 and tok[1] not in "aeiouy":
        cands.append("u" + tok[1:])
    # Internal v between consonants or final -vm/-vs -> u (mvsevm->museum, mensvris->mensuris)
    if "v" in tok:
        u_form = re.sub(r"(?<=[^aeiouy])v(?=[^aeiouy])", "u", tok)
        u_form = re.sub(r"v([ms])$", r"u\1", u_form)
        if u_form != tok and u_form not in cands:
            cands.append(u_form)
    # Intervocalic u -> v (ouis->ovis, clauis->clavis, pluuia->pluvia, paruus->parvus, breuis->brevis)
    if "u" in tok:
        v_form = re.sub(r"(?<=[aeiouy])u(?=[aeiouy])", "v", tok)
        v_form = re.sub(r"(?<=[rln])u(?=[aeiouy])", "v", v_form)
        if v_form != tok and v_form not in cands:
            cands.append(v_form)
    return cands
# Stopwords skipped in token-level content summary (still preserved when standalone or negated)
ES_STOPWORDS = {
    "a", "al", "de", "del", "el", "la", "las", "lo", "los", "un", "una", "unos", "unas",
    "y", "e", "o", "u", "en", "por", "para", "con", "que", "se", "le", "les", "su", "sus",
    "es", "son", "este", "esta", "estos", "estas", "ese", "esa", "al", "del",
}
LA_STOPWORDS = {
    "a", "ab", "ad", "de", "ex", "in", "et", "ac", "atque", "que", "ut", "se", "is", "ea",
    "id", "hic", "haec", "hoc", "qui", "quae", "quod", "est", "sunt", "cum", "per", "pro",
}
# Abbreviations whose expansion carries a concrete plain-Chinese gloss
ABBREV_GLOSS_ZH: Dict[str, str] = {
    "v[erbi] g[ratia]": "例如",
    "i[d] e[st]": "即",
    "et c[etera]": "等等",
    "scil[icet]": "即",
    "sc[ilicet]": "即",
    "Cap[ut]": "章",
    "cap[ut]": "章",
    "Cap[ítulo]": "章",
    "cap[ítulo]": "章",
    "Fol[ium]": "叶",
    "fol[ium]": "叶",
    "Fol[io]": "叶",
    "fol[io]": "叶",
    "f[olium]": "叶",
    "Ton[us]": "声调",
    "ton[us]": "声调",
    "Lit[tera]": "文字/字母",
    "lit[tera]": "文字/字母",
    "Chin[ensis]": "中国/汉语",
    "Sin[icus]": "中国/汉语",
    "Tom[us]": "卷",
    "tom[us]": "卷",
    "Lib[er]": "书/卷",
    "lib[er]": "书/卷",
    "Pag[ina]": "页",
    "pag[ina]": "页",
    "p[agina]": "页",
    "Col[umna]": "栏",
    "col[umna]": "栏",
    "Num[erus]": "编号",
    "num[erus]": "编号",
    "N[úme]ro": "编号",
    "núm[ero]": "编号",
    "vid[e]": "参见",
    "c[on]f[er]": "对照",
    "seq[uens]": "下文",
    "s[e]qq[uentes]": "以下诸页",
    "q[uod] v[ide]": "参见该条",
    "id[em]": "同上",
    "Id[em]": "同上",
    "It[em]": "又",
    "Mand[arina]": "官话",
    "q[ue] [significa]": "意为",
    "V[uestra] M[erced]": "阁下",
    "V[uestra] A[lteza]": "殿下",
    "N[uestro] S[eñor]": "我主",
    "[Crist]o": "基督",
    "[crist]iano": "基督徒",
}


@dataclass(frozen=True)
class TargetBookConfig:
    book_id: str
    lang_hint: str  # "es", "la", "es_la"
    short_label: str


TARGET_BOOKS: Tuple[TargetBookConfig, ...] = (
    TargetBookConfig("17_BNE_MSS6040", "es", "Mingxin (Juan Cobo, c. 1592)"),
    TargetBookConfig("20_Angelica_Ms60", "es", "Dictionarium Sino-Hispanicum (Angelica, 1604)"),
    TargetBookConfig("19_BnF_Chinois9276", "es", "Dictionarium Sino-Hispanicum (BnF Paris, 1604)"),
    TargetBookConfig("02_UB_Ms1027", "es", "Arte de la Lengua Chio Chiu (c. 1620)"),
    TargetBookConfig("22_AUST_Tomo211", "es_la", "AUST Tomo 211 Catechism & Grammar (c. 1716)"),
    TargetBookConfig("B05_AUST_Tomo214Bis", "es", "AUST Tomo 214 Bis Vocabulario Español-Chino"),
    TargetBookConfig("B06_AUST_Tomo216", "es", "AUST Tomo 216 Vocabulario Chino-Español"),
    TargetBookConfig("B10_Varo_1703", "es", "Arte de la Lengua Mandarina (Varo, 1703)"),
    TargetBookConfig("B09_Diaz_1643_Leiden", "es_la", "Vocabulario de Letra China (Díaz 1643, Leiden)"),
    TargetBookConfig("B09_Diaz_1643_SBB", "es_la", "Vocabulario de Letra China (Díaz 1643, SBB)"),
    TargetBookConfig("B08_Bayer_1730_v1", "la", "Museum Sinicum Vol. 1 (Bayer, 1730)"),
    TargetBookConfig("B08_Bayer_1730_v2", "la", "Museum Sinicum Vol. 2 (Bayer, 1730)"),
)

SPEC_BY_ID: Dict[str, corpus_search.BookSpec] = {
    s.book_id: s for s in corpus_search.CORPUS_REGISTRY
}


def fold_ascii(text: str) -> str:
    """Fold Unicode diacritics, long-s, and case to plain ASCII lowercase."""
    if not text:
        return ""
    text = text.replace("ſ", "s").replace("æ", "ae").replace("Æ", "Ae").replace("œ", "oe").replace("Œ", "Oe").replace("ß", "ss")
    decomposed = unicodedata.normalize("NFD", text)
    stripped = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    return stripped.lower()


def _apply_case(template: str, replacement: str) -> str:
    if not template or not replacement:
        return replacement
    if template.isupper():
        return replacement.upper()
    if template[0].isupper():
        return replacement[0].upper() + replacement[1:]
    return replacement


def _normalize_spanish_cedilla_word(word: str) -> str:
    """Normalize 17th-c. Spanish cedilla `ç` -> `c`/`z` without touching Chinese tone romanization."""
    if "ç" not in word and "Ç" not in word:
        return word
    # Do not alter short Chinese/Hokkien romanization syllables (e.g. çào, çù, Çā, çhú)
    if TONE_DIACRITIC_RE.search(word) or word.lower().startswith("çh") or len(word) <= 3:
        return word
    out = CEDILLA_SPANISH_E_I_RE.sub(r"c\1", word)
    out = CEDILLA_SPANISH_A_O_U_RE.sub(r"z\1", out)
    out = CAP_CEDILLA_E_I_RE.sub(r"C\1", out)
    out = CAP_CEDILLA_A_O_U_RE.sub(r"Z\1", out)
    return out


def expand_western_text(raw_text: str, lang_hint: str = "es") -> Dict[str, Any]:
    """Expand 17th-c. Spanish and 17th-18th c. Latin abbreviations & orthography cleanly.

    NEVER mutates `raw_text`. Uses `spanish_17c_expander.expand_spanish_entry()` as
    the base pass and extends it with nasal-tilde/superscript Spanish rules,
    long-s (`ſ`), cedilla (`ç`), 17th-c. `x`, and Latin grammatical/lexicographical
    abbreviations (`v.g.`, `i.e.`, `etc.`, `sc.`, `cap.`, `fol.`, `ton.`, `lit.`, `Chin.`).
    """
    if not raw_text:
        return {
            "raw_western": "",
            "expanded_western": "",
            "abbreviations_expanded": [],
            "loanwords_detected": [],
        }

    # 1. Base pass via spanish_17c_expander.py (handles core 17th-c. Dominican rules + Manila loanwords)
    base_res = spanish_17c_expander.expand_spanish_entry(raw_text)
    expanded = base_res["spanish_disambiguated"]
    abbrs_found: List[Dict[str, str]] = list(base_res["abbreviations_expanded"])
    loanwords_found: List[Dict[str, str]] = list(base_res["loanwords_detected"])

    # 2. Long-s and ligature normalization in expanded form (preserving raw ink untouched)
    if "ſ" in expanded:
        abbrs_found.append({"abbr": "ſ", "expansion": "s"})
        expanded = expanded.replace("ſ", "s")
        # Re-check Manila Sangley loanwords after long-s normalization (e.g. ſangley -> sangley)
        existing_terms = {lw["term"] for lw in loanwords_found}
        for w in re.findall(r"[a-záéíóúñ]+", expanded.lower()):
            if w in spanish_17c_expander.MANILA_SANGLEY_GLOSSARY and w not in existing_terms:
                info = spanish_17c_expander.MANILA_SANGLEY_GLOSSARY[w]
                loanwords_found.append({
                    "term": w,
                    "hanzi": info["hanzi"],
                    "tai_lo": info["tai_lo"],
                    "zh_note": info["zh_note"],
                    "en_note": info["en_note"],
                })
                existing_terms.add(w)
    if "æ" in expanded or "Æ" in expanded:
        expanded = expanded.replace("æ", "ae").replace("Æ", "Ae")
    if "œ" in expanded or "Œ" in expanded:
        expanded = expanded.replace("œ", "oe").replace("Œ", "Oe")
    if "ß" in expanded:
        expanded = expanded.replace("ß", "ss")

    # 3. Extended Spanish & Latin abbreviation rules (using pre-compiled patterns)
    compiled_rules = (
        _COMPILED_ES_RULES + _COMPILED_LA_RULES
        if lang_hint in ("es", "es_la")
        else _COMPILED_LA_RULES + _COMPILED_ES_RULES
    )

    for rx, repl in compiled_rules:
        matches = list(rx.finditer(expanded))
        if matches:
            for m in matches:
                matched_str = m.group(0)
                exp_str = rx.sub(repl, matched_str)
                entry = {"abbr": matched_str, "expansion": exp_str}
                if entry not in abbrs_found:
                    abbrs_found.append(entry)
            expanded = rx.sub(repl, expanded)

    # 4. Orthographic normalization of 17th-c. Spanish/Latin words (outside bracketed expansions)
    #    e.g., baxo->bajo, dexar->dejar, paxaros->pájaros, coraçon->corazón, vt->ut, vnum->unum
    ortho_map = lex.LATIN_17C_ORTHO_MAP if lang_hint == "la" else lex.SPANISH_17C_ORTHO_MAP
    secondary_ortho = lex.SPANISH_17C_ORTHO_MAP if lang_hint == "la" else lex.LATIN_17C_ORTHO_MAP

    def _replace_word(match: re.Match) -> str:
        tok = match.group(0)
        # Skip tokens immediately adjacent to bracketed expansion internals
        start, end = match.start(), match.end()
        if (start > 0 and expanded[start - 1] == "[") or (end < len(expanded) and expanded[end] == "]"):
            return tok
        low = tok.lower()
        if low in ortho_map:
            return _apply_case(tok, ortho_map[low])
        if lang_hint == "es_la" and low in secondary_ortho:
            return _apply_case(tok, secondary_ortho[low])
        if lang_hint in ("es", "es_la") and ("ç" in tok or "Ç" in tok):
            ced = _normalize_spanish_cedilla_word(tok)
            ced_low = fold_ascii(ced)
            if ced_low in ortho_map:
                return _apply_case(tok, ortho_map[ced_low])
            return ced
        return tok

    expanded = _WORD_ALPHA_RE.sub(_replace_word, expanded)

    return {
        "raw_western": raw_text,
        "expanded_western": expanded,
        "abbreviations_expanded": abbrs_found,
        "loanwords_detected": loanwords_found,
    }


def _strip_brackets_for_lookup(text: str) -> str:
    """Turn bracketed expansions like `q[ue]` into `que` for clean lemma lookup."""
    return text.replace("[", "").replace("]", "")


def _lookup_single_lemma(token_ascii: str, lang_hint: str) -> Optional[Tuple[str, str, str]]:
    """Return `(zh_gloss, lang_tag, matched_lemma)` for a folded ASCII token or None."""
    if not token_ascii or len(token_ascii) < 1:
        return None

    # Normalize orthographic alias first
    es_alias = fold_ascii(lex.SPANISH_17C_ORTHO_MAP.get(token_ascii, ""))
    la_alias = fold_ascii(lex.LATIN_17C_ORTHO_MAP.get(token_ascii, ""))

    # Manila Sangley colonial glossary (via spanish_17c_expander)
    if token_ascii in spanish_17c_expander.MANILA_SANGLEY_GLOSSARY:
        info = spanish_17c_expander.MANILA_SANGLEY_GLOSSARY[token_ascii]
        return (f"{info['hanzi']}（{info['zh_note']}）", "sangley", token_ascii)

    primary = (lex.LATIN_ZH_LEXICON, "la") if lang_hint == "la" else (lex.SPANISH_ZH_LEXICON, "es")
    secondary = (lex.SPANISH_ZH_LEXICON, "es") if lang_hint == "la" else (lex.LATIN_ZH_LEXICON, "la")

    # 1. Exact lookup (primary then secondary, plus orthographic alias)
    for d, tag in (primary, secondary):
        if token_ascii in d:
            return (d[token_ascii], tag, token_ascii)
        alias = la_alias if tag == "la" else es_alias
        if alias and alias in d:
            return (d[alias], tag, alias)

    if len(token_ascii) < 4:
        return None

    # 2. Deterministic morphological lemmatization (strictly gated on curated lexicon hit)
    #    Spanish morphology
    if lang_hint in ("es", "es_la"):
        es = lex.SPANISH_ZH_LEXICON
        # Adverb -mente
        if token_ascii.endswith("mente") and len(token_ascii) > 7:
            stem = token_ascii[:-5]
            for cand in (stem, stem[:-1] + "o" if stem.endswith("a") else ""):
                if cand and cand in es:
                    return (es[cand] + "地", "es", cand)
        # Reflexive/object enclitics (-se, -lo, -la, -los, -las, -le, -les, -me, -te, -nos)
        for clitic in ("selos", "selas", "selo", "sela", "nos", "los", "las", "les", "se", "lo", "la", "le", "me", "te"):
            if token_ascii.endswith(clitic) and len(token_ascii) - len(clitic) >= 4:
                base = token_ascii[: -len(clitic)]
                if base in es:
                    return (es[base], "es", base)
        # Plurals & gender
        if token_ascii.endswith("ces") and len(token_ascii) > 4:
            cand = token_ascii[:-3] + "z"
            if cand in es:
                return (es[cand], "es", cand)
        if token_ascii.endswith("es") and len(token_ascii) > 4:
            for cand in (token_ascii[:-2], token_ascii[:-1]):
                if cand in es:
                    return (es[cand], "es", cand)
        if token_ascii.endswith("s") and len(token_ascii) > 3:
            cand = token_ascii[:-1]
            if cand in es:
                return (es[cand], "es", cand)
            if cand.endswith("a") and (cand[:-1] + "o") in es:
                return (es[cand[:-1] + "o"], "es", cand[:-1] + "o")
        if token_ascii.endswith("a") and len(token_ascii) > 3:
            cand = token_ascii[:-1] + "o"
            if cand in es:
                return (es[cand], "es", cand)
        # Regular Spanish verb inflections -> infinitive
        verb_suffixes = (
            ("ando", ("ar",)),
            ("iendo", ("er", "ir")),
            ("ados", ("ar",)),
            ("adas", ("ar",)),
            ("ado", ("ar",)),
            ("ada", ("ar",)),
            ("idos", ("er", "ir")),
            ("idas", ("er", "ir")),
            ("ido", ("er", "ir")),
            ("ida", ("er", "ir")),
            ("aban", ("ar",)),
            ("aba", ("ar",)),
            ("aron", ("ar",)),
            ("ieron", ("er", "ir")),
            ("amos", ("ar",)),
            ("emos", ("er",)),
            ("imos", ("ir",)),
            ("an", ("ar",)),
            ("as", ("ar",)),
            ("en", ("er", "ir", "ar")),
            ("es", ("er", "ir", "ar")),
            ("a", ("ar",)),
            ("e", ("er", "ir", "ar")),
            ("o", ("ar", "er", "ir")),
        )
        for suf, infs in verb_suffixes:
            if token_ascii.endswith(suf) and len(token_ascii) - len(suf) >= 3:
                stem = token_ascii[: -len(suf)]
                for inf in infs:
                    cand = stem + inf
                    if cand in es:
                        return (es[cand], "es", cand)

    #    Latin morphology (including 18th-c. u/v orthographic variants)
    if lang_hint in ("la", "es_la"):
        la = lex.LATIN_ZH_LEXICON
        la_forms = [token_ascii] + _latin_uv_variants(token_ascii)
        for lf in la_forms[1:]:
            if lf in la:
                return (la[lf], "la", lf)
        la_suffixes = (
            ("orum", ("us", "um", "a", "")),
            ("arum", ("a", "us")),
            ("ibus", ("is", "es", "us", "s", "x", "")),
            ("ntur", ("re", "ri", "nt", "t")),
            ("tur", ("re", "ri", "t")),
            ("ant", ("are",)),
            ("ent", ("ere",)),
            ("unt", ("ere", "ire")),
            ("avit", ("are",)),
            ("evit", ("ere",)),
            ("ivit", ("ire",)),
            ("at", ("are",)),
            ("et", ("ere",)),
            ("it", ("ere", "ire")),
            ("am", ("a", "us")),
            ("ae", ("a", "us")),
            ("as", ("a", "us")),
            ("os", ("us", "um")),
            ("um", ("us", "a", "")),
            ("is", ("us", "a", "um", "es", "")),
            ("em", ("is", "es", "s", "x", "")),
            ("es", ("is", "s", "x", "")),
            ("i", ("us", "um", "a", "")),
            ("o", ("us", "um", "a", "")),
            ("a", ("us", "um", "")),
            ("e", ("is", "us", "a", "")),
        )
        for lf in la_forms:
            for suf, reps in la_suffixes:
                if lf.endswith(suf) and len(lf) - len(suf) >= 3:
                    stem = lf[: -len(suf)]
                    for rep in reps:
                        cand = stem + rep
                        if cand in la:
                            return (la[cand], "la", cand)

    return None


def _translate_editorial_brackets(raw_text: str) -> List[str]:
    """Extract and translate any diplomatic editorial brackets like `[Left margin]`."""
    notes: List[str] = []
    for m in BRACKET_NOTE_RE.finditer(raw_text):
        inner = (m.group(1) or m.group(2) or "").strip()
        if not inner:
            continue
        if CJK_RE.search(inner):
            notes.append(inner)
            continue
        low = fold_ascii(inner)
        matched = []
        for k, v in lex.EDITORIAL_TAG_ZH.items():
            if k in low and v not in matched:
                matched.append(v)
        if matched:
            notes.append("、".join(matched))
    return notes


def _gloss_structural_line(raw_text: str, expanded_text: str, entry_ref: str) -> Optional[Tuple[str, str]]:
    """Detect and gloss structural, bibliographic, archival, or pure-romanization lines."""
    clean = re.sub(r"\s+", " ", raw_text).strip()
    clean_no_br = re.sub(r"\[[^\]]*\]|〔[^〕]*〕", "", clean).strip()
    folded = fold_ascii(re.sub(r"[^\w\s]", " ", _strip_brackets_for_lookup(expanded_text)))
    folded = re.sub(r"\s+", " ", folded).strip()

    # 1. Pure romanization example without Western prose
    if entry_ref.startswith("rom_ex:"):
        toks = WORD_TOKEN_RE.findall(clean_no_br)
        # If there are no known Western content words >=4 chars, treat as pure romanization example
        known_west = 0
        for t in toks:
            tf = fold_ascii(t)
            if len(tf) >= 4 and (tf in lex.SPANISH_ZH_LEXICON or tf in lex.LATIN_ZH_LEXICON):
                known_west += 1
        if known_west == 0:
            return (f"【罗马字注音例】{clean}", "structural:romanization_example")

    # 2. Exact structural heading (e.g. "12 PRAEFATIO.", "116 LEXICON SINICVM", "LIBRO", "CHINO")
    folded_no_num = re.sub(r"\b\d+\b", "", folded).strip()
    if folded_no_num in lex.STRUCTURAL_HEADING_ZH:
        nums = re.findall(r"\b\d+\b", clean_no_br)
        num_suffix = f"（第{'/'.join(nums)}页）" if nums else ""
        return (f"【栏题/篇目】{lex.STRUCTURAL_HEADING_ZH[folded_no_num]}{num_suffix}", f"structural:heading({folded_no_num})")

    # 3. Pure volume/page/folio/roman numeral/call-number line (e.g., "III", "Tom. II. p. 7. 8.", "Cod. sin. 29")
    if clean_no_br and (ROMAN_NUMERAL_RE.match(clean_no_br) or PURE_STRUCTURAL_RE.match(clean_no_br)):
        parts: List[str] = []
        m_tom = re.search(r"\b(?:Tom|tom|Vol|vol)\.?\s*([IVXLCDM\d]+)", clean_no_br)
        if m_tom:
            parts.append(f"第{m_tom.group(1)}卷")
        m_cap = re.search(r"\b(?:Cap|cap)\.?\s*([IVXLCDM\d]+)", clean_no_br)
        if m_cap:
            parts.append(f"第{m_cap.group(1)}章")
        m_fol = re.search(r"\b(?:Fol|fol|f)\.?\s*([\d]+[rv]?)", clean_no_br)
        if m_fol:
            parts.append(f"第{m_fol.group(1)}叶")
        m_pag = re.search(r"\b(?:Pag|pag|p)\.?\s*([\d\.\s\-]+)", clean_no_br)
        if m_pag:
            pnums = "、".join(re.findall(r"\d+", m_pag.group(1)))
            if pnums:
                parts.append(f"第{pnums}页")
        m_cod = re.search(r"\b(?:Cod|ms|MS)\.?\s*(?:sin\.?)?\s*([\dA-Za-z\-]+)", clean_no_br)
        if m_cod and not parts:
            parts.append(f"馆藏写本编号 {clean_no_br}")
        if parts:
            return (f"【卷页标目】{' '.join(parts)}", "structural:bibliographic_ref")
        return (f"【编号/页码标目】{clean_no_br}", "structural:numeral_or_code")

    # 4. Pure archival stamp / cover label / library shelfmark / pasted German clipping
    if "bayerische staatsbibliothek" in folded:
        return ("【馆藏印章】巴伐利亚州立图书馆（慕尼黑）", "structural:archival_stamp")
    if re.search(r"\bcod\.?\s*sin\.?\s*\d+", clean_no_br, re.IGNORECASE):
        return (f"【馆藏写本编号】{clean_no_br}（中文写本 Codex Sinicus）", "structural:shelfmark")
    if "archivo de la universidad de santo tomas" in folded:
        return ("【档案题签】马尼拉圣托马斯大学档案馆", "structural:archival_label")
    if "biblioteca" in folded and "barcelona" in folded:
        return ("【馆藏印章】巴塞罗那大学省级图书馆", "structural:archival_stamp")
    if "seccion" in folded and "folletos" in folded:
        return (f"【档案题签】小册子部馆藏标牌（{clean_no_br}）", "structural:archival_label")
    if len(_GERMAN_CLIPPING_RE.findall(clean_no_br)) >= 2:
        return (f"【馆藏附贴1847年德文书评】{clean_no_br}", "structural:german_library_clipping")
    if folded in ("libro", "chino", "vocabu", "lario", "tomo", "manila", "voca", "de la"):
        single_map = {
            "libro": "【封面题字】书籍（Libro）",
            "chino": "【封面题字】中文／中国（Chino）",
            "vocabu": "【封面移行题字】辞典（Vocabu-，下半见次行）",
            "voca": "【封面移行题字】辞典（Voca-，残段）",
            "lario": "【封面移行题字】-lario（接上行，合为“辞典”）",
            "tomo": "【封面题字】卷册（Tomo）",
            "manila": "【馆藏地名】马尼拉（Manila）",
            "de la": "【扉页残行】关于……的（De la）",
        }
        return (single_map[folded], f"structural:cover_token({folded})")

    return None


def gloss_western_record(record: Dict[str, Any], book_lang: str) -> Dict[str, Any]:
    """Generate a single derived plain-Chinese gloss record without mutating raw ink."""
    raw_western = record.get("gloss") or ""
    hanzi_anchor = (record.get("hanzi") or "").strip()
    romanization = (record.get("romanization") or "").strip()
    entry_ref = record.get("entry_ref") or ""

    # Check if raw_western itself contains embedded CJK gloss (e.g. AUST Tomo 211 bilingual_pairs)
    embedded_cjk = "".join(CJK_RE.findall(raw_western))
    if not hanzi_anchor and embedded_cjk:
        hanzi_anchor = embedded_cjk

    exp_info = expand_western_text(raw_western, lang_hint=book_lang)
    expanded_western = exp_info["expanded_western"]
    abbrevs = exp_info["abbreviations_expanded"]
    loanwords = exp_info["loanwords_detected"]

    editorial_notes = _translate_editorial_brackets(raw_western)
    note_prefix = f"〔{'；'.join(editorial_notes)}〕" if editorial_notes else ""

    # Prepare lookup text with bracketed expansion characters fused (e.g. `q[ue]` -> `que`)
    lookup_raw = _strip_brackets_for_lookup(expanded_western)
    # Strip any trailing CJK section after `|` (e.g. AUST Tomo 211 `Todo el dia | 透日`)
    western_only = lookup_raw.split("|")[0].strip() if (embedded_cjk and "|" in lookup_raw) else lookup_raw
    folded_full = re.sub(r"[^a-z0-9\s]", " ", fold_ascii(western_only))
    folded_full = re.sub(r"\s+", " ", folded_full).strip()

    # --- Tier 0: Structural / Bibliographic / Romanization-only check (when no Hanzi anchor) ---
    if not hanzi_anchor:
        struct_res = _gloss_structural_line(raw_western, expanded_western, entry_ref)
        if struct_res is not None:
            zh_s, prov_s = struct_res
            return _pack_output(
                record, book_lang, hanzi_anchor, romanization, raw_western,
                expanded_western, abbrevs, note_prefix + zh_s, "structural", prov_s,
            )

    # --- Tier 1: Exact whole-phrase match in PHRASE_ZH_GLOSSARY ---
    core_zh = ""
    core_tier = ""
    core_prov = ""

    if folded_full in lex.PHRASE_ZH_GLOSSARY:
        core_zh = lex.PHRASE_ZH_GLOSSARY[folded_full]
        core_tier = "lexicon_exact"
        core_prov = f"phrase_exact({folded_full})"

    # --- Tier 2: Single-word or short headword (<=5 tokens) exact lexicon match ---
    if not core_zh:
        raw_tokens = WORD_TOKEN_RE.findall(western_only)
        folded_tokens = [fold_ascii(t) for t in raw_tokens if fold_ascii(t)]

        # Check multi-word phrase matches embedded in the text (longest first)
        phrase_hits: List[Tuple[str, str]] = []
        remaining_text = f" {folded_full} "
        # Fast pre-check: only scan phrases whose first word appears in folded_tokens
        token_set = set(folded_tokens)
        if len(folded_tokens) >= 2:
            for ph, ph_zh in _PHRASES_BY_LEN:
                first_w = ph.split(" ", 1)[0]
                if first_w in token_set and f" {ph} " in remaining_text:
                    phrase_hits.append((ph, ph_zh))
                    remaining_text = remaining_text.replace(f" {ph} ", " ")

        # Single-token exact headword
        if len(folded_tokens) == 1:
            hit = _lookup_single_lemma(folded_tokens[0], book_lang)
            if hit:
                zh_w, tag_w, lem_w = hit
                core_zh = zh_w
                core_tier = "lexicon_exact"
                core_prov = f"lexicon_exact:{tag_w}({lem_w})"

        # Short headword phrase (2..5 tokens) where ALL non-stopword tokens hit curated lexicon
        if not core_zh and 2 <= len(folded_tokens) <= 5:
            stop = LA_STOPWORDS if book_lang == "la" else ES_STOPWORDS
            matched_parts: List[str] = []
            matched_lemmas: List[str] = []
            content_total = 0
            content_hit = 0
            # Include phrase hits first
            for ph, ph_zh in phrase_hits:
                if ph_zh not in matched_parts:
                    matched_parts.append(ph_zh)
                    matched_lemmas.append(f"ph:{ph}")
            rem_tokens = [t for t in remaining_text.strip().split() if t]
            for tok in rem_tokens:
                if tok in stop:
                    continue
                content_total += 1
                hit = _lookup_single_lemma(tok, book_lang)
                if hit:
                    content_hit += 1
                    zh_w, tag_w, lem_w = hit
                    if zh_w not in matched_parts:
                        matched_parts.append(zh_w)
                    matched_lemmas.append(f"{tag_w}:{lem_w}")
            if matched_parts and (content_total == 0 or content_hit == content_total):
                core_zh = "；".join(matched_parts)
                core_tier = "lexicon_exact"
                core_prov = f"lexicon_exact_multi({','.join(matched_lemmas[:6])})"

        # --- Tier 3: Token-level bilingual gloss for prose / sentences / dictionary definitions ---
        if not core_zh:
            stop = LA_STOPWORDS if book_lang == "la" else ES_STOPWORDS
            gloss_pieces: List[str] = []
            prov_lemmas: List[str] = []

            # Add expanded abbreviation glosses (e.g. v.g. -> 例如, cap. -> 章)
            for ab in abbrevs:
                exp_form = ab["expansion"]
                if exp_form in ABBREV_GLOSS_ZH:
                    az = ABBREV_GLOSS_ZH[exp_form]
                    if az not in gloss_pieces:
                        gloss_pieces.append(az)
                        prov_lemmas.append(f"abbr:{ab['abbr']}")

            # Add embedded phrase hits
            for ph, ph_zh in phrase_hits:
                if ph_zh not in gloss_pieces:
                    gloss_pieces.append(ph_zh)
                    prov_lemmas.append(f"ph:{ph}")

            # Add Manila Sangley loanwords
            for lw in loanwords:
                lz = f"{lw['hanzi']}（{lw['term']}）"
                if lz not in gloss_pieces:
                    gloss_pieces.append(lz)
                    prov_lemmas.append(f"sangley:{lw['term']}")

            # Token-by-token gloss of remaining content words (preserving negations!)
            rem_tokens = [t for t in remaining_text.strip().split() if t]
            neg_words = {"no", "non", "sin", "sine", "ni", "nec", "neque", "nunca", "nada", "nihil", "nulla", "nullus"}
            for tok in rem_tokens:
                if tok in stop and tok not in neg_words:
                    continue
                hit = _lookup_single_lemma(tok, book_lang)
                if hit:
                    zh_w, tag_w, lem_w = hit
                    # Compact multi-sense glosses inside long sentence summaries to first sense
                    short_zh = zh_w.split("、")[0] if len(rem_tokens) > 8 else zh_w
                    if short_zh not in gloss_pieces:
                        gloss_pieces.append(short_zh)
                    if len(prov_lemmas) < 8:
                        prov_lemmas.append(f"{tag_w}:{lem_w}")

            # Fallback for concise dictionary glosses whose ONLY Western word is a copula/function word
            # (e.g., Bayer Lexicon Sinicum `çai, (20) est.` -> "是、存在")
            if not gloss_pieces and rem_tokens:
                for tok in rem_tokens:
                    if tok in stop and len(tok) >= 2:
                        hit = _lookup_single_lemma(tok, book_lang)
                        if hit:
                            zh_w, tag_w, lem_w = hit
                            if zh_w not in gloss_pieces:
                                gloss_pieces.append(zh_w)
                            if len(prov_lemmas) < 8:
                                prov_lemmas.append(f"{tag_w}:{lem_w}")

            if gloss_pieces:
                # Cap overly long diplomatic_text blocks cleanly while keeping high readability
                if len(gloss_pieces) > 24:
                    summary = "；".join(gloss_pieces[:24]) + f"……（共译出{len(gloss_pieces)}个核心词项）"
                else:
                    summary = "；".join(gloss_pieces)
                core_zh = summary
                core_tier = "token_gloss"
                core_prov = f"token_gloss({','.join(prov_lemmas[:6])})"

    # --- Combine with Hanzi anchor if present ---
    if hanzi_anchor:
        if core_zh:
            if len(hanzi_anchor) <= 4 and core_tier == "lexicon_exact":
                final_zh = f"{note_prefix}{core_zh}（原书对应汉字：{hanzi_anchor}）"
            else:
                final_zh = f"{note_prefix}【原书汉字：{hanzi_anchor}】{core_zh}"
            final_prov = f"hanzi_anchor+{core_prov}"
        else:
            # Hanzi anchor exists, Western side is mostly romanization / proper name / brief code
            final_zh = f"{note_prefix}【原书汉字：{hanzi_anchor}】西文/拉丁注记：{expanded_western}"
            final_prov = "hanzi_anchor_only"
        return _pack_output(
            record, book_lang, hanzi_anchor, romanization, raw_western,
            expanded_western, abbrevs, final_zh, "hanzi_anchored", final_prov,
        )

    # --- Non-Hanzi record with matched gloss ---
    if core_zh:
        return _pack_output(
            record, book_lang, "", romanization, raw_western,
            expanded_western, abbrevs, note_prefix + core_zh, core_tier, core_prov,
        )

    # --- Fallback: transparent structural / proper-name / unmapped marker ---
    fallback_zh = f"{note_prefix}【专名/书目/待考西文】{expanded_western or raw_western}"
    return _pack_output(
        record, book_lang, "", romanization, raw_western,
        expanded_western, abbrevs, fallback_zh, "structural", "structural:unmapped_or_proper_name",
    )


# Pre-sorted phrases longest-first for deterministic longest-match scanning
_PHRASES_BY_LEN: Tuple[Tuple[str, str], ...] = tuple(
    sorted(lex.PHRASE_ZH_GLOSSARY.items(), key=lambda kv: (-len(kv[0]), kv[0]))
)


def _pack_output(
    record: Dict[str, Any],
    book_lang: str,
    hanzi_anchor: str,
    romanization: str,
    raw_western: str,
    expanded_western: str,
    abbrevs: List[Dict[str, str]],
    zh_gloss_plain: str,
    gloss_confidence: str,
    gloss_provenance: str,
) -> Dict[str, Any]:
    return {
        "record_id": record["record_id"],
        "book_id": record["book_id"],
        "source_id": record["source_id"],
        "pdf_page": record["pdf_page"],
        "folio_label": record.get("folio_label", ""),
        "entry_ref": record.get("entry_ref", ""),
        "source_file": record.get("source_file", ""),
        "language_hint": book_lang,
        "hanzi_anchor": hanzi_anchor,
        "romanization": romanization,
        "raw_western": raw_western,
        "expanded_western": expanded_western,
        "abbreviations_expanded": abbrevs,
        "zh_gloss_plain": zh_gloss_plain,
        "gloss_confidence": gloss_confidence,
        "gloss_provenance": gloss_provenance,
    }


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_book_glosses(
    cfg: TargetBookConfig,
    output_dir: Path,
    repo_root: Path = REPO_ROOT,
) -> Dict[str, Any]:
    """Read a single book's sealed diplomatic JSONL(s) read-only and emit its derived gloss JSONL."""
    spec = SPEC_BY_ID[cfg.book_id]
    out_path = output_dir / f"gloss_{cfg.book_id}.jsonl"
    conf_counts: Counter = Counter()
    total_records = 0
    total_abbrevs = 0
    source_files_used: List[str] = []
    source_hashes: Dict[str, str] = {}

    lines_out: List[str] = []
    for pat in spec.glob_patterns:
        matched_files = sorted(glob.glob(str(repo_root / pat)))
        for fp_str in matched_files:
            fp = Path(fp_str)
            rel = fp.relative_to(repo_root).as_posix()
            source_files_used.append(rel)
            source_hashes[rel] = _sha256_file(fp)
            with fp.open("r", encoding="utf-8") as fh:
                for raw_line in fh:
                    raw_line = raw_line.strip()
                    if not raw_line:
                        continue
                    page = json.loads(raw_line)
                    recs = corpus_search.extract_page_records(spec, page, rel)
                    for rec in recs:
                        g = rec.get("gloss") or ""
                        if not g or not LATIN_LETTER_RE.search(g):
                            continue
                        derived = gloss_western_record(rec, cfg.lang_hint)
                        lines_out.append(json.dumps(derived, ensure_ascii=False))
                        total_records += 1
                        conf_counts[derived["gloss_confidence"]] += 1
                        total_abbrevs += len(derived["abbreviations_expanded"])

    output_dir.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="\n") as out_f:
        for ln in lines_out:
            out_f.write(ln + "\n")

    semantic_covered = (
        conf_counts["hanzi_anchored"]
        + conf_counts["lexicon_exact"]
        + conf_counts["token_gloss"]
    )
    semantic_pct = round((semantic_covered / total_records) * 100.0, 2) if total_records else 0.0
    total_pct = round(
        ((semantic_covered + conf_counts["structural"]) / total_records) * 100.0, 2
    ) if total_records else 0.0

    return {
        "book_id": cfg.book_id,
        "label": cfg.short_label,
        "language_hint": cfg.lang_hint,
        "output_file": out_path.relative_to(repo_root).as_posix(),
        "output_bytes": out_path.stat().st_size,
        "output_sha256": _sha256_file(out_path),
        "source_files": source_files_used,
        "source_sha256": source_hashes,
        "total_western_records": total_records,
        "abbreviations_expanded_total": total_abbrevs,
        "confidence_breakdown": {
            "hanzi_anchored": conf_counts["hanzi_anchored"],
            "lexicon_exact": conf_counts["lexicon_exact"],
            "token_gloss": conf_counts["token_gloss"],
            "structural": conf_counts["structural"],
        },
        "semantic_gloss_coverage_pct": semantic_pct,
        "total_plain_zh_coverage_pct": total_pct,
    }


def write_manifest_and_readme(
    book_stats: Sequence[Dict[str, Any]],
    output_dir: Path,
    repo_root: Path = REPO_ROOT,
) -> Tuple[Path, Path]:
    """Write `GLOSS_LAYER_MANIFEST.json` and `README.md` (UTF-8, LF-only)."""
    lex_stats = lex.lexicon_summary()
    total_recs = sum(b["total_western_records"] for b in book_stats)
    total_conf: Counter = Counter()
    for b in book_stats:
        for k, v in b["confidence_breakdown"].items():
            total_conf[k] += v
    sem_total = total_conf["hanzi_anchored"] + total_conf["lexicon_exact"] + total_conf["token_gloss"]
    sem_pct = round((sem_total / total_recs) * 100.0, 2) if total_recs else 0.0
    total_bytes = sum(b["output_bytes"] for b in book_stats)

    manifest = {
        "schema_version": "1.0.0",
        "layer_name": "spanish_latin_zh_glosses",
        "purpose": "Physically isolated 17th-18th c. Spanish/Latin -> modern plain-Chinese derived gloss layer for native Hokkien readers",
        "read_only_sealed_sources": True,
        "raw_ink_mutated": False,
        "zero_visual_tokens": True,
        "builder_script": "literature/tools/build_derived_glosses.py",
        "lexicon_module": "literature/tools/western_zh_lexicon.py",
        "expander_base": "literature/tools/spanish_17c_expander.py",
        "lexicon_stats": {
            **lex_stats,
            "manila_sangley_loanwords": len(spanish_17c_expander.MANILA_SANGLEY_GLOSSARY),
            "spanish_abbrev_rules": len(spanish_17c_expander.SPANISH_ABBREV_RULES) + len(lex.EXTENDED_SPANISH_ABBREV_RULES),
            "latin_abbrev_rules": len(lex.LATIN_ABBREV_RULES),
        },
        "corpus_totals": {
            "books_processed": len(book_stats),
            "total_western_records": total_recs,
            "total_jsonl_bytes": total_bytes,
            "confidence_breakdown": {
                "hanzi_anchored": total_conf["hanzi_anchored"],
                "lexicon_exact": total_conf["lexicon_exact"],
                "token_gloss": total_conf["token_gloss"],
                "structural": total_conf["structural"],
            },
            "semantic_gloss_coverage_pct": sem_pct,
            "total_plain_zh_coverage_pct": 100.0 if total_recs else 0.0,
        },
        "books": list(book_stats),
    }

    manifest_path = output_dir / "GLOSS_LAYER_MANIFEST.json"
    with manifest_path.open("w", encoding="utf-8", newline="\n") as mf:
        mf.write(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")

    # Build concise, plain-Chinese + English README.md
    rows: List[str] = []
    for b in book_stats:
        cb = b["confidence_breakdown"]
        rows.append(
            f"| `{b['book_id']}` | {b['language_hint']} | {b['total_western_records']:,} | "
            f"{cb['hanzi_anchored']:,} | {cb['lexicon_exact']:,} | {cb['token_gloss']:,} | "
            f"{cb['structural']:,} | {b['semantic_gloss_coverage_pct']:.2f}% | "
            f"{b['output_bytes']:,} B |"
        )

    readme_lines = [
        "# 17–18 世纪西班牙语 / 拉丁语 → 现代白话中文派生释义层",
        "",
        "本目录为**物理隔离的派生释义层（Derived Gloss Layer）**，面向**母语为闽南语、不识 17 世纪西班牙语或拉丁语的读者与研究者**，"
        "提供全语料库 12 册西文/拉丁文献（1592–1730）的缩写展开与现代白话中文释读。",
        "",
        "## 一、严格隔离原则（严禁污染原稿墨迹）",
        "",
        "- **零篡改原稿**：本层仅位于 `derived_layers/spanish_latin_zh_glosses/`，构建过程对 `literature/workspace_*` 下所有封存外交体 JSONL 保持**严格只读**。",
        "- **逐字保留原墨**：每条派生记录的 `raw_western` 字段与原书外交体记录保持逐字节一致；任何缩写展开、拼写规范化与中文译释均单独写入 `expanded_western` 与 `zh_gloss_plain`。",
        "- **完全可复现、零视觉 Token**：由 `literature/tools/build_derived_glosses.py` 基于确定性规则（复用 `spanish_17c_expander.py` + `western_zh_lexicon.py` 收录的 "
        f"{lex_stats['unique_single_lemmas']:,} 个核心西/拉词根及 {lex_stats['multiword_phrases']:,} 条高频固定短语）一键重算生成。",
        "",
        "## 二、如何阅读本释义层（字段与置信度分级）",
        "",
        "每行 JSONL 通过规范主键 `record_id`（`{source_id}:p{pdf_page:04d}:{entry_ref}`）与 `corpus_search.py` 语料索引 1:1 关联：",
        "",
        "| 字段名 | 说明 |",
        "| --- | --- |",
        "| `record_id` | 与全库检索索引完全一致的主键（`来源ID:p页码:条目号`） |",
        "| `raw_western` | 原书外交体西文/拉丁文原文（原封不动） |",
        "| `expanded_western` | 展开 17 世纪西文缩写（`ſ/ç/x/q̃/pã/tpõ/nr̃o/Xpõ/cª/q.f.`）与 17–18 世纪拉丁学术缩写（`v.g./i.e./etc./sc./cap./fol./ton./lit./Chin.`）后的规范可读文本 |",
        "| `zh_gloss_plain` | 现代白话中文释义（如原条目已有对应汉字，自动锚定显示） |",
        "| `gloss_confidence` | 四级可信度标尺（见下表） |",
        "| `gloss_provenance` | 确定性规则与命中的词库词根溯源记录 |",
        "",
        "### 四级 `gloss_confidence` 释读指南",
        "",
        "1. **`hanzi_anchored`（汉字锚定，最高可靠度）**：原书本条自带对应汉字（如《安杰利卡华西辞典》、迪亚兹《汉字西释辞典》、巴塞罗那《漳州话语法》及 AUST 211 教理对译），同时给出原书对应汉字与西/拉文释义的白话中文。",
        "2. **`lexicon_exact`（词库精确匹配）**：整条西文/拉丁词头或短语精确命中人工策展的 17–18 世纪双语领域词典（神学、语法、词典学、亲属、贸易、数词、人体、自然与日常动词名词）。",
        "3. **`token_gloss`（长句逐词白话释读）**：针对较长的语法论述、格言翻译或拉丁正文行，展开缩写并按词序给出核心实词、否定词与短语的白话中文，帮助快速把握句意。",
        "4. **`structural`（版式/书目/纯注音标目）**：页码、卷次（如 `Tom. II. p. 7. 8.`）、馆藏印章、纯罗马字注音例（如 `chü`、`tym`）或专名行，标注清晰的白话结构说明而不妄加臆译。",
        "",
        "## 三、全库 12 册覆盖统计",
        "",
        f"- **覆盖总条目**：**{total_recs:,}** 条西文/拉丁语记录（100% 具白话中文说明，其中语义实词/汉字锚定覆盖率 **{sem_pct:.2f}%**）",
        f"- **双语策展词库规模**：西班牙语 **{lex_stats['spanish_lemmas']:,}** 词根 + 拉丁语 **{lex_stats['latin_lemmas']:,}** 词根（去重合并 **{lex_stats['unique_single_lemmas']:,}** 单字词根 + **{lex_stats['multiword_phrases']:,}** 多词短语 + **{len(spanish_17c_expander.MANILA_SANGLEY_GLOSSARY)}** 马尼拉闽南借词）",
        "",
        "| Book ID | 语种 | 西/拉条目数 | `hanzi_anchored` | `lexicon_exact` | `token_gloss` | `structural` | 语义覆盖率 | 文件大小 |",
        "| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        *rows,
        "",
        "## 四、一键复现与验收命令",
        "",
        "```bash",
        "python literature/tools/build_derived_glosses.py",
        "python -m unittest -v tests/test_derived_glosses.py",
        "```",
        "",
    ]
    readme_path = output_dir / "README.md"
    with readme_path.open("w", encoding="utf-8", newline="\n") as rf:
        rf.write("\n".join(readme_lines))

    return manifest_path, readme_path


def build_all(
    output_dir: Path = DEFAULT_OUTPUT_DIR,
    book_filter: Optional[Sequence[str]] = None,
    repo_root: Path = REPO_ROOT,
) -> Dict[str, Any]:
    """Run full deterministic build across all 12 Western-language corpus books."""
    selected = [
        cfg for cfg in TARGET_BOOKS
        if not book_filter or cfg.book_id in book_filter
    ]
    book_stats: List[Dict[str, Any]] = []
    for cfg in selected:
        stats = build_book_glosses(cfg, output_dir=output_dir, repo_root=repo_root)
        book_stats.append(stats)

    manifest_path, readme_path = write_manifest_and_readme(
        book_stats, output_dir=output_dir, repo_root=repo_root
    )
    return {
        "output_dir": output_dir.relative_to(repo_root).as_posix(),
        "manifest": manifest_path.relative_to(repo_root).as_posix(),
        "readme": readme_path.relative_to(repo_root).as_posix(),
        "books": book_stats,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build physically isolated 17th-18th c. Spanish/Latin -> Plain-Chinese derived gloss layer."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Target directory for derived JSONL gloss files (default: derived_layers/spanish_latin_zh_glosses).",
    )
    parser.add_argument(
        "--books",
        nargs="*",
        help="Optional subset of book_ids to build.",
    )
    args = parser.parse_args(argv)
    result = build_all(output_dir=args.output_dir, book_filter=args.books)
    for b in result["books"]:
        cb = b["confidence_breakdown"]
        print(
            f"[GLOSS] {b['book_id']:<22} recs={b['total_western_records']:>6} "
            f"hz={cb['hanzi_anchored']:>5} ex={cb['lexicon_exact']:>5} "
            f"tok={cb['token_gloss']:>5} str={cb['structural']:>5} "
            f"sem={b['semantic_gloss_coverage_pct']:>6.2f}% size={b['output_bytes']:>9} B"
        )
    print(f"[GLOSS] Manifest -> {result['manifest']}")
    print(f"[GLOSS] README   -> {result['readme']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
