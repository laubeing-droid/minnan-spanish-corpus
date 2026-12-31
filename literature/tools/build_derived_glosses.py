#!/usr/bin/env python3
"""Zero-Visual-Token Derived Gloss Builder (17th-18th c. Spanish/Latin -> Plain Chinese).

Builds a physically isolated, reproducible modern plain-Chinese derived aid layer under
`derived_layers/spanish_latin_zh_glosses/` for the 12 Western-language diplomatic
books in the corpus (1592-1730), without EVER modifying any raw sealed diplomatic
JSONL or frozen file.

Key guarantees (Schema v2.0.0 — Honest Layered Schema):
  - Imports `corpus_search.extract_page_records()` so every `record_id` matches the
    globally unique canonical ID 1:1 with ZERO collisions (verified at build time).
  - Preserves `raw_western` verbatim (byte-for-byte identical to raw diplomatic ink).
  - Separates `raw_western`, `expanded_western`, `lexical_hints_unreviewed`,
    `candidate_translation`, and `human_verified_translation` (honestly `null` until
    human expert review).
  - Assigns transparent `translation_tier` (`candidate_phrase_unverified`,
    `lexical_hint_only`, `hanzi_parallel_unverified`, `hanzi_spanish_mismatch_flagged`,
    `structural_only`, `unknown`) and `verification_status` (`"machine_unverified"`).
  - Never conflates machine hint coverage with human-verified translation accuracy.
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
# Valid honest translation tiers (Schema v2.0.0)
TRANSLATION_TIERS: Tuple[str, ...] = (
    "candidate_phrase_unverified",
    "lexical_hint_only",
    "hanzi_parallel_unverified",
    "hanzi_spanish_mismatch_flagged",
    "structural_only",
    "unknown",
)

# Supplemental 17th-c. Spanish lemmas needed for A03 accuracy (kept here so lexicon stays clean)
SUPPLEMENTAL_ES_LEMMAS: Dict[str, str] = {
    "nipa": "水椰叶/尼帕棕榈叶",
    "licito": "合法的、被允许的",
    "ilicito": "不合法的、不被允许的",
    "quiero": "想要、愿意",
    "quieres": "想要、愿意",
    "quiere": "想要、愿意",
    "queremos": "想要、愿意",
    "quieren": "想要、愿意",
    "creere": "相信（将来时）",
    "creera": "相信（将来时）",
    "creo": "相信、信仰",
    "sombrerero": "帽匠、制帽人",
    "sonbrerero": "帽匠、制帽人",
}

# Verified deterministic Spanish negation, dative/prepositional, and material phrase patterns.
# These emit `candidate_translation` (still marked `machine_unverified` until human review).
VERIFIED_PHRASE_PATTERNS: Dict[str, str] = {
    # Prepositional datives & pronouns
    "para ti": "给你／对你",
    "para mi": "给我／对我",
    "para si": "给自己／对自己",
    "para el": "给他／对他",
    "para ella": "给她／对她",
    "para nosotros": "给我们／对我们",
    "para vosotros": "给你们／对你们",
    "para ellos": "给他们／对他们",
    "a ti": "对你／向你",
    "a mi": "对我／向我",
    "por ti": "为了你／因你",
    "por mi": "为了我／因我",
    "de ti": "关于你／你的",
    "de mi": "关于我／我的",
    "contigo": "与你一起",
    "conmigo": "与我一起",
    # Negated clauses (never collapse to bare "不、没有")
    "no quiero": "我不要／不愿意",
    "no quiere": "他/她不要／不愿意",
    "no quieren": "他们不要／不愿意",
    "no queremos": "我们不要／不愿意",
    "no es licito": "不合法／不被允许",
    "no es bueno": "不好／不善",
    "no es malo": "不坏／不恶",
    "no es verdad": "不是真的／不真实",
    "no es justo": "不公正／不合理",
    "no es posible": "不可能",
    "no es necesario": "不必要",
    "no tener": "没有／不拥有",
    "no tiene": "没有／不拥有",
    "no tengo": "我没有／不拥有",
    "no le creere": "我不相信他",
    "no te creere": "我不相信你",
    "no creo": "我不相信",
    "no se": "我不知道",
    "no sabe": "不知道",
    "no saber": "不知道／不懂",
    "no puede": "不能／无法",
    "no puedo": "我不能／无法",
    "no poder": "不能／无力",
    "no hay": "没有／不存在",
    "no hacer": "不做／不为",
    "no decir": "不说",
    "no ver": "不看／看不见",
    "no oir": "不听／听不见",
    "no comer": "不吃",
    "no beber": "不喝",
    "no hablar": "不说话",
    "no venir": "不来",
    "no ir": "不去",
    "no dar": "不给",
    # Material / ethnographic phrases
    "como sombrero de nipa": "如同水椰叶编织的斗笠／草帽",
    "sombrero de nipa": "水椰叶编织的斗笠／草帽",
}

# Known Hanzi-vs-Spanish semantic mismatches audited in primary sources (e.g. A03 / P3)
# Keyed by (book_id, pdf_page, hanzi_anchor, folded_western_exact) -> honest mismatch explanation
HANZI_SPANISH_MISMATCH_TABLE: Dict[Tuple[str, int, str, str], str] = {
    (
        "20_Angelica_Ms60",
        60,
        "帽匠",
        "sombrero",
    ): "西文为「帽子」，原书对应汉字作「帽匠」（巴黎平行本 Chinois 9276 对应作 Sonbrerero.），汉西义项不合，待专业核定",
}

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

    # Supplemental 17th-c. Spanish lemmas (A03 additions: nipa, licito, quiero, creere, etc.)
    if lang_hint in ("es", "es_la") and token_ascii in SUPPLEMENTAL_ES_LEMMAS:
        return (SUPPLEMENTAL_ES_LEMMAS[token_ascii], "es", token_ascii)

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


def _match_deterministic_candidate_phrase(
    folded_full: str,
    folded_tokens: Sequence[str],
    book_lang: str,
) -> Optional[Tuple[str, str]]:
    """Match ONLY genuine phrase/clause rules or verified negation/preposition patterns.

    Returns `(candidate_translation, provenance)` or `None`.
    NEVER emits bare `"不、没有"` for a negated clause.
    """
    if not folded_full:
        return None

    # 1. Explicit verified Spanish negation / dative / ethnographic patterns
    if folded_full in VERIFIED_PHRASE_PATTERNS:
        return (VERIFIED_PHRASE_PATTERNS[folded_full], f"verified_pattern({folded_full})")

    # 2. Exact whole-phrase match in curated PHRASE_ZH_GLOSSARY (multi-word only)
    if " " in folded_full and folded_full in lex.PHRASE_ZH_GLOSSARY:
        return (lex.PHRASE_ZH_GLOSSARY[folded_full], f"phrase_glossary({folded_full})")

    # 3. Deterministic 2-3 token Spanish negation rules: `no + verb` or `no es + adj`
    if book_lang in ("es", "es_la") and len(folded_tokens) == 2 and folded_tokens[0] == "no":
        pred = folded_tokens[1]
        hit = _lookup_single_lemma(pred, book_lang)
        if hit:
            zh_pred, tag_p, lem_p = hit
            first_sense = zh_pred.split("、")[0]
            if lem_p.endswith(("ar", "er", "ir")) or pred in SUPPLEMENTAL_ES_LEMMAS:
                return (f"不{first_sense}", f"negation_rule(no+{tag_p}:{lem_p})")
    if (
        book_lang in ("es", "es_la")
        and len(folded_tokens) == 3
        and folded_tokens[0] == "no"
        and folded_tokens[1] in ("es", "esta")
    ):
        adj = folded_tokens[2]
        hit = _lookup_single_lemma(adj, book_lang)
        if hit:
            zh_adj, tag_a, lem_a = hit
            first_sense = zh_adj.split("、")[0].rstrip("的")
            return (f"不{first_sense}", f"negation_copula_rule(no+{folded_tokens[1]}+{tag_a}:{lem_a})")

    return None


def gloss_western_record(record: Dict[str, Any], book_lang: str) -> Dict[str, Any]:
    """Generate a single honest, layered derived gloss record without mutating raw ink."""
    raw_western = record.get("gloss") or ""
    hanzi_anchor = (record.get("hanzi") or "").strip()
    romanization = (record.get("romanization") or "").strip()
    entry_ref = record.get("entry_ref") or ""
    book_id = record.get("book_id") or ""
    pdf_page = int(record.get("pdf_page") or 0)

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
    raw_tokens = WORD_TOKEN_RE.findall(western_only)
    folded_tokens = [fold_ascii(t) for t in raw_tokens if fold_ascii(t)]

    # --- Tier 0: Structural / Bibliographic / Romanization-only check (when no Hanzi anchor) ---
    if not hanzi_anchor:
        struct_res = _gloss_structural_line(raw_western, expanded_western, entry_ref)
        if struct_res is not None:
            zh_s, prov_s = struct_res
            zh_plain = f"[版式/书目/注音·非译文] {note_prefix}{zh_s}"
            return _pack_output(
                record, book_lang, hanzi_anchor, romanization, raw_western,
                expanded_western, abbrevs,
                lexical_hints_unreviewed=None,
                candidate_translation=None,
                translation_tier="structural_only",
                zh_gloss_plain=zh_plain,
                gloss_provenance=prov_s,
            )

    # --- Step 1: Check genuine phrase/clause candidate translation rules ---
    candidate_translation: Optional[str] = None
    cand_prov = ""
    cand_res = _match_deterministic_candidate_phrase(folded_full, folded_tokens, book_lang)
    if cand_res is not None:
        candidate_translation, cand_prov = cand_res

    # --- Step 2: Collect unreviewed dictionary lexical hints ---
    stop = LA_STOPWORDS if book_lang == "la" else ES_STOPWORDS
    neg_words = {"no", "non", "sin", "sine", "ni", "nec", "neque", "nunca", "nada", "nihil", "nulla", "nullus"}

    phrase_hits: List[Tuple[str, str]] = []
    remaining_text = f" {folded_full} "
    token_set = set(folded_tokens)
    if len(folded_tokens) >= 2:
        for ph, ph_zh in _PHRASES_BY_LEN:
            first_w = ph.split(" ", 1)[0]
            if first_w in token_set and f" {ph} " in remaining_text:
                phrase_hits.append((ph, ph_zh))
                remaining_text = remaining_text.replace(f" {ph} ", " ")

    hint_pieces: List[str] = []
    prov_lemmas: List[str] = []
    non_neg_hint_count = 0

    for ab in abbrevs:
        exp_form = ab["expansion"]
        if exp_form in ABBREV_GLOSS_ZH:
            az = ABBREV_GLOSS_ZH[exp_form]
            if az not in hint_pieces:
                hint_pieces.append(az)
                prov_lemmas.append(f"abbr:{ab['abbr']}")
                non_neg_hint_count += 1

    for ph, ph_zh in phrase_hits:
        if ph_zh not in hint_pieces:
            hint_pieces.append(ph_zh)
            prov_lemmas.append(f"ph:{ph}")
            non_neg_hint_count += 1

    for lw in loanwords:
        lz = f"{lw['hanzi']}（{lw['term']}）"
        if lz not in hint_pieces:
            hint_pieces.append(lz)
            prov_lemmas.append(f"sangley:{lw['term']}")
            non_neg_hint_count += 1

    rem_tokens = [t for t in remaining_text.strip().split() if t]
    for tok in rem_tokens:
        if tok in stop and tok not in neg_words:
            # Keep prepositions/pronouns in lexical hints when part of a verified pattern
            if candidate_translation is None:
                continue
        hit = _lookup_single_lemma(tok, book_lang)
        if hit:
            zh_w, tag_w, lem_w = hit
            short_zh = zh_w.split("、")[0] if len(rem_tokens) > 8 else zh_w
            if short_zh not in hint_pieces:
                hint_pieces.append(short_zh)
            if len(prov_lemmas) < 8:
                prov_lemmas.append(f"{tag_w}:{lem_w}")
            if tok not in neg_words:
                non_neg_hint_count += 1

    # Fallback for concise 1-token glosses whose only Western word is a copula/function word
    if not hint_pieces and len(rem_tokens) == 1:
        hit = _lookup_single_lemma(rem_tokens[0], book_lang)
        if hit:
            zh_w, tag_w, lem_w = hit
            hint_pieces.append(zh_w)
            prov_lemmas.append(f"{tag_w}:{lem_w}")
            if rem_tokens[0] not in neg_words:
                non_neg_hint_count += 1

    # CRITICAL A03 GUARD: NEVER emit bare "不、没有" as a lexical hint for a multi-word negated clause
    # when none of the negated predicate words matched the lexicon.
    has_neg_prefix = bool(folded_tokens) and folded_tokens[0] in neg_words
    if has_neg_prefix and len(folded_tokens) >= 2 and candidate_translation is None and non_neg_hint_count == 0:
        hint_pieces = []
        prov_lemmas = []

    lexical_hints: Optional[str] = None
    if hint_pieces:
        if len(hint_pieces) > 24:
            lexical_hints = "；".join(hint_pieces[:24]) + f"……（共命中{len(hint_pieces)}个词级提示）"
        else:
            lexical_hints = "；".join(hint_pieces)

    # --- Step 3: Check known Hanzi-vs-Spanish semantic mismatches (A03) ---
    if hanzi_anchor:
        mismatch_key = (book_id, pdf_page, hanzi_anchor, folded_full)
        mismatch_note = HANZI_SPANISH_MISMATCH_TABLE.get(mismatch_key)
        if mismatch_note:
            zh_plain = f"[汉西义项不合·待专业核定] {note_prefix}{mismatch_note}"
            return _pack_output(
                record, book_lang, hanzi_anchor, romanization, raw_western,
                expanded_western, abbrevs,
                lexical_hints_unreviewed=lexical_hints,
                candidate_translation=None,
                translation_tier="hanzi_spanish_mismatch_flagged",
                zh_gloss_plain=zh_plain,
                gloss_provenance=f"mismatch_flagged({book_id}:p{pdf_page}:{hanzi_anchor}!={folded_full})",
            )

        # Standard Hanzi-parallel record (honestly unverified!)
        if candidate_translation:
            zh_plain = f"[汉字对照·未审] {note_prefix}原书汉字「{hanzi_anchor}」；西文候选译文：{candidate_translation}"
            prov = f"hanzi_parallel+{cand_prov}"
        elif lexical_hints:
            zh_plain = f"[汉字对照·未审] {note_prefix}原书汉字「{hanzi_anchor}」；西文词级提示：{lexical_hints}"
            prov = f"hanzi_parallel+lexical_hint({','.join(prov_lemmas[:6])})"
        else:
            zh_plain = f"[汉字对照·未审] {note_prefix}原书汉字「{hanzi_anchor}」；西文/拉丁原文：{expanded_western}"
            prov = "hanzi_parallel_only"
        return _pack_output(
            record, book_lang, hanzi_anchor, romanization, raw_western,
            expanded_western, abbrevs,
            lexical_hints_unreviewed=lexical_hints,
            candidate_translation=candidate_translation,
            translation_tier="hanzi_parallel_unverified",
            zh_gloss_plain=zh_plain,
            gloss_provenance=prov,
        )

    # --- Step 4: Non-Hanzi record with genuine candidate phrase/clause translation ---
    if candidate_translation:
        zh_plain = f"[候选译文·未审] {note_prefix}{candidate_translation}"
        return _pack_output(
            record, book_lang, "", romanization, raw_western,
            expanded_western, abbrevs,
            lexical_hints_unreviewed=lexical_hints,
            candidate_translation=candidate_translation,
            translation_tier="candidate_phrase_unverified",
            zh_gloss_plain=zh_plain,
            gloss_provenance=cand_prov,
        )

    # --- Step 5: Non-Hanzi record with dictionary lexical hints only ---
    if lexical_hints:
        zh_plain = f"[词级提示·未审] {note_prefix}{lexical_hints}"
        return _pack_output(
            record, book_lang, "", romanization, raw_western,
            expanded_western, abbrevs,
            lexical_hints_unreviewed=lexical_hints,
            candidate_translation=None,
            translation_tier="lexical_hint_only",
            zh_gloss_plain=zh_plain,
            gloss_provenance=f"lexical_hint({','.join(prov_lemmas[:6])})",
        )

    # --- Step 6: Unknown / unmapped / negated clause with unknown predicate ---
    unknown_detail = (
        f"含否定词短句待核定：{expanded_western or raw_western}"
        if (has_neg_prefix and len(folded_tokens) >= 2)
        else (expanded_western or raw_western)
    )
    zh_plain = f"[未知/待专业核定] {note_prefix}{unknown_detail}"
    return _pack_output(
        record, book_lang, "", romanization, raw_western,
        expanded_western, abbrevs,
        lexical_hints_unreviewed=None,
        candidate_translation=None,
        translation_tier="unknown",
        zh_gloss_plain=zh_plain,
        gloss_provenance="unknown:unmapped_or_unparsed_clause",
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
    lexical_hints_unreviewed: Optional[str],
    candidate_translation: Optional[str],
    translation_tier: str,
    zh_gloss_plain: str,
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
        "lexical_hints_unreviewed": lexical_hints_unreviewed,
        "candidate_translation": candidate_translation,
        "human_verified_translation": None,
        "translation_tier": translation_tier,
        "verification_status": "machine_unverified",
        "zh_gloss_plain": zh_gloss_plain,
        "gloss_confidence": translation_tier,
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
    tier_counts: Counter = Counter()
    total_records = 0
    total_abbrevs = 0
    candidate_translation_count = 0
    lexical_hint_count = 0
    seen_record_ids: set[str] = set()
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
                        rid = rec["record_id"]
                        if rid in seen_record_ids:
                            raise ValueError(
                                f"Duplicate record_id detected while building {cfg.book_id}: {rid}"
                            )
                        seen_record_ids.add(rid)
                        derived = gloss_western_record(rec, cfg.lang_hint)
                        lines_out.append(json.dumps(derived, ensure_ascii=False))
                        total_records += 1
                        tier_counts[derived["translation_tier"]] += 1
                        total_abbrevs += len(derived["abbreviations_expanded"])
                        if derived["candidate_translation"] is not None:
                            candidate_translation_count += 1
                        if derived["lexical_hints_unreviewed"] is not None:
                            lexical_hint_count += 1

    output_dir.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="\n") as out_f:
        for ln in lines_out:
            out_f.write(ln + "\n")

    tier_breakdown = {t: tier_counts[t] for t in TRANSLATION_TIERS}
    hint_covered = (
        tier_counts["candidate_phrase_unverified"]
        + tier_counts["lexical_hint_only"]
        + tier_counts["hanzi_parallel_unverified"]
        + tier_counts["hanzi_spanish_mismatch_flagged"]
    )
    hint_coverage_pct = round((hint_covered / total_records) * 100.0, 2) if total_records else 0.0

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
        "unique_record_ids": len(seen_record_ids),
        "duplicate_record_ids": total_records - len(seen_record_ids),
        "abbreviations_expanded_total": total_abbrevs,
        "candidate_translation_count": candidate_translation_count,
        "lexical_hint_count": lexical_hint_count,
        "human_verified_count": 0,
        "verification_status": "machine_unverified",
        "tier_breakdown": tier_breakdown,
        "hint_coverage_pct_not_accuracy": hint_coverage_pct,
    }


def write_manifest_and_readme(
    book_stats: Sequence[Dict[str, Any]],
    output_dir: Path,
    repo_root: Path = REPO_ROOT,
) -> Tuple[Path, Path]:
    """Write `GLOSS_LAYER_MANIFEST.json` and `README.md` (UTF-8, LF-only)."""
    lex_stats = lex.lexicon_summary()
    total_recs = sum(b["total_western_records"] for b in book_stats)
    total_unique = sum(b["unique_record_ids"] for b in book_stats)
    total_dups = sum(b["duplicate_record_ids"] for b in book_stats)
    total_cand = sum(b["candidate_translation_count"] for b in book_stats)
    total_hint = sum(b["lexical_hint_count"] for b in book_stats)
    total_tiers: Counter = Counter()
    for b in book_stats:
        for k, v in b["tier_breakdown"].items():
            total_tiers[k] += v
    hint_covered_total = (
        total_tiers["candidate_phrase_unverified"]
        + total_tiers["lexical_hint_only"]
        + total_tiers["hanzi_parallel_unverified"]
        + total_tiers["hanzi_spanish_mismatch_flagged"]
    )
    hint_pct = round((hint_covered_total / total_recs) * 100.0, 2) if total_recs else 0.0
    total_bytes = sum(b["output_bytes"] for b in book_stats)

    manifest = {
        "schema_version": "2.0.0",
        "layer_name": "spanish_latin_zh_glosses",
        "purpose": "Physically isolated 17th-18th c. Spanish/Latin -> modern plain-Chinese derived reading aid (honest layered schema; machine-unverified hints/candidates, NOT human-verified translations)",
        "read_only_sealed_sources": True,
        "raw_ink_mutated": False,
        "zero_visual_tokens": True,
        "verification_status": "machine_unverified",
        "human_verified_count": 0,
        "coverage_disclaimer": "hint_coverage_pct_not_accuracy measures dictionary/parallel hint presence only, NOT translation accuracy or expert verification.",
        "builder_script": "literature/tools/build_derived_glosses.py",
        "lexicon_module": "literature/tools/western_zh_lexicon.py",
        "expander_base": "literature/tools/spanish_17c_expander.py",
        "lexicon_stats": {
            **lex_stats,
            "supplemental_es_lemmas": len(SUPPLEMENTAL_ES_LEMMAS),
            "verified_phrase_patterns": len(VERIFIED_PHRASE_PATTERNS),
            "manila_sangley_loanwords": len(spanish_17c_expander.MANILA_SANGLEY_GLOSSARY),
            "spanish_abbrev_rules": len(spanish_17c_expander.SPANISH_ABBREV_RULES) + len(lex.EXTENDED_SPANISH_ABBREV_RULES),
            "latin_abbrev_rules": len(lex.LATIN_ABBREV_RULES),
        },
        "corpus_totals": {
            "books_processed": len(book_stats),
            "total_western_records": total_recs,
            "unique_record_ids": total_unique,
            "duplicate_record_ids": total_dups,
            "total_jsonl_bytes": total_bytes,
            "candidate_translation_count": total_cand,
            "lexical_hint_count": total_hint,
            "human_verified_count": 0,
            "tier_breakdown": {t: total_tiers[t] for t in TRANSLATION_TIERS},
            "hint_coverage_pct_not_accuracy": hint_pct,
        },
        "books": list(book_stats),
    }

    manifest_path = output_dir / "GLOSS_LAYER_MANIFEST.json"
    with manifest_path.open("w", encoding="utf-8", newline="\n") as mf:
        mf.write(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")

    # Build honest, transparent README.md
    rows: List[str] = []
    for b in book_stats:
        tb = b["tier_breakdown"]
        rows.append(
            f"| `{b['book_id']}` | {b['language_hint']} | {b['total_western_records']:,} | "
            f"{b['unique_record_ids']:,} | {tb['candidate_phrase_unverified']:,} | "
            f"{tb['lexical_hint_only']:,} | {tb['hanzi_parallel_unverified']:,} | "
            f"{tb['hanzi_spanish_mismatch_flagged']:,} | {tb['structural_only']:,} | "
            f"{tb['unknown']:,} | {b['hint_coverage_pct_not_accuracy']:.2f}% |"
        )

    readme_lines = [
        "# 17–18 世纪西班牙语 / 拉丁语 → 现代白话中文派生辅助释读层（Schema v2.0.0）",
        "",
        "> **诚实声明（Verification & Coverage Disclaimer）**：本目录全部记录均为**确定性规则生成的未审辅助提示（`verification_status: \"machine_unverified\"`）**，`human_verified_translation` 字段全部为 `null`。表中“提示覆盖率（`hint_coverage_pct_not_accuracy`）”仅统计词库词级提示、候选短语规则或原书汉字对照的**命中覆盖率**，**绝不等于**完整句法翻译率或专家核定准确率。",
        "",
        "## 一、严格隔离与唯一主键保障（A01 + A03 修复）",
        "",
        "- **零篡改原稿**：本层仅位于 `derived_layers/spanish_latin_zh_glosses/`，构建过程对 `literature/workspace_*` 下所有封存外交体 JSONL 保持**严格只读**。",
        "- **全局唯一 `record_id`（0 重复）**：直接复用 `corpus_search.extract_page_records()` 生成的新一代全局唯一主键（如 `B09_Diaz_1643_SBB:p0026:c1:r1:e1` 区分同页不同栏/行条目），构建时强制执行 `0 duplicate_record_ids` 校验。",
        "- **逐字保留原墨**：每条派生记录的 `raw_western` 字段与原书外交体记录逐字节一致；缩写展开、词级提示、候选短语译文与待人工审定槽位严格分层隔离。",
        "- **完全可复现、零视觉 Token**：由 `literature/tools/build_derived_glosses.py` 基于确定性规则一键重算生成。",
        "",
        "## 二、分层诚实模式（Schema v2.0.0 字段说明）",
        "",
        "| 字段名 | 说明 |",
        "| --- | --- |",
        "| `record_id` | 与 `corpus_search.py` 全库检索索引 1:1 对应的全局唯一主键（0 碰撞） |",
        "| `raw_western` | 原书外交体西文/拉丁文原文（原封不动） |",
        "| `expanded_western` | 展开 17 世纪西文缩写与 17–18 世纪拉丁学术缩写后的规范可读文本 |",
        "| `lexical_hints_unreviewed` | 未审词典级关键词提示（word-level aid，非整句译文；无命中或版式项为 `null`） |",
        "| `candidate_translation` | **仅当**命中明确短语/否定/介词与格规则时填写的未审候选译文，其余一律为 `null`（绝不把 `\"No quiero.\"` 等否定句简译为裸“不、没有”） |",
        "| `human_verified_translation` | 专家人工核定译文槽位（目前全库诚实置为 `null`，待专业历史西语/闽南语学者逐项审定） |",
        "| `translation_tier` | 六级透明分类（见下表） |",
        "| `verification_status` | 固定为 `\"machine_unverified\"` |",
        "| `zh_gloss_plain` | 向后兼容的诚实白话展示串，强制携带分层前缀（如 `[候选译文·未审]`、`[词级提示·未审]`、`[汉西义项不合·待专业核定]`、`[未知/待专业核定]`） |",
        "| `gloss_confidence` | 与 `translation_tier` 同值（已废弃误导性的 `lexicon_exact` / `hanzi_anchored` 标签） |",
        "| `gloss_provenance` | 确定性规则与词库词根溯源 |",
        "",
        "### 六级 `translation_tier` 分类说明",
        "",
        "1. **`candidate_phrase_unverified`**：无汉字对照、但命中明确短语/否定句/与格介词规则（如 `Para ti.` → 给你／对你，`No quiero.` → 我不要／不愿意，`No es licito.` → 不合法／不被允许，`No le creere.` → 我不相信他）；仍属未审机器候选。",
        "2. **`lexical_hint_only`**：无汉字对照且无整句规则，仅提供词典词级关键词提示（如长句仅列实词提示，绝不冒充完整句法译文）。",
        "3. **`hanzi_parallel_unverified`**：原书本条自带对应汉字，列出原书汉字与西文词级提示/候选短语，但未经专家逐条校核汉西义项是否完全一致。",
        "4. **`hanzi_spanish_mismatch_flagged`**：已检出原书汉字与西文义项明显不合的条目（如 `20_Angelica_Ms60` p.60 `Sombrero.` = 帽子 vs 原书汉字「帽匠」），显式标红待专业核定。",
        "5. **`structural_only`**：页码、卷次、馆藏印章、纯罗马字注音例等非译文版式/书目行。",
        "6. **`unknown`**：未命中词库或含未入库谓词的否定短句，诚实标注 `[未知/待专业核定]` 而不妄译。",
        "",
        "## 三、全库 12 册统计（提示覆盖率 ≠ 翻译准确率）",
        "",
        f"- **总记录数**：**{total_recs:,}** 条（唯一 `record_id`：**{total_unique:,}**，重复：**{total_dups}**）",
        f"- **人工核定数（`human_verified_count`）**：**0**（全部为 `machine_unverified`）",
        f"- **提示/对照覆盖率（`hint_coverage_pct_not_accuracy`）**：**{hint_pct:.2f}%**（仅表词级提示/候选短语/汉字对照覆盖比例，**非翻译准确率**）",
        "",
        "| Book ID | 语种 | 记录数 | 唯一ID数 | `candidate_phrase_unverified` | `lexical_hint_only` | `hanzi_parallel_unverified` | `hanzi_spanish_mismatch_flagged` | `structural_only` | `unknown` | 提示覆盖率(非准确率) |",
        "| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        *rows,
        "",
        "## 四、一键复现与验收命令",
        "",
        "```bash",
        "python -X utf8 literature/tools/build_derived_glosses.py",
        "python -X utf8 -m unittest -v tests/test_derived_glosses.py",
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
        description="Build physically isolated 17th-18th c. Spanish/Latin -> Plain-Chinese derived gloss layer (Schema v2.0.0)."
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
        tb = b["tier_breakdown"]
        print(
            f"[GLOSS] {b['book_id']:<22} recs={b['total_western_records']:>6} "
            f"uniq={b['unique_record_ids']:>6} dup={b['duplicate_record_ids']} "
            f"cand={tb['candidate_phrase_unverified']:>4} hint={tb['lexical_hint_only']:>5} "
            f"hz={tb['hanzi_parallel_unverified']:>5} mis={tb['hanzi_spanish_mismatch_flagged']:>2} "
            f"str={tb['structural_only']:>5} unk={tb['unknown']:>5} "
            f"hint_cov={b['hint_coverage_pct_not_accuracy']:>6.2f}%"
        )
    print(f"[GLOSS] Manifest -> {result['manifest']}")
    print(f"[GLOSS] README   -> {result['readme']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
