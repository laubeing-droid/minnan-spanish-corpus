#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS 管线 v2 原型 — Stage 2：教师锚定对齐器与字符级修饰符敏感比对器 (aligner_v2.py)
================================================================================
硬约束（对应 RSI 教训与图字战役反面教材）：
  1. 单写者文件锁 (`v2_prototype/.v2_prototype.lock`)，杜绝并发写覆盖。
  2. 只读消费不可变教师快照：启动前强制校验 `teacher_snapshot.jsonl` 与只读 `UST.md` 的 SHA-256，
     任一失配立即以退出码 2 中止（防止真值自选/篡改）。
  3. 废除 `soup()` 字符过滤：比对器对 `ŋ`、`ᶜ`、`ⁿ`、`²`、`⁴`、`⁶`、`\u030d` 及所有组合变音符
     逐码点敏感；体例差独立归类 `CONVENTION_DIFF` 入 deferred，禁止静默合并。
  4. 教师样本中 `*`/`□`/`〔原图字 Gxxx〕` 锁定为已裁定信息（非待办），禁止顺手补字；
     且同行若 M 栏存在实质分歧，仍升级为 `SUBSTANTIVE_DIVERGE` 绝不掩盖。
  5. 防死循环：自动对齐重试硬上限 `MAX_RETRIES = 2`，失败即入 `STRUCTURAL_ALIGN_QUEUE`。
  6. 防工单行复制错位：所有锚文本逐字符取自源头（附 `source_line_no` 与 `v1_source_sha256`）。
  7. 严格隔离：仅读写 `v2_prototype/`，试点页数硬限制 ≤2 页，严禁触碰正式 sealed / manifest。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

PROTOTYPE_DIR = Path(__file__).resolve().parent
M2_DIR = PROTOTYPE_DIR.parent
LITERATURE_DIR = M2_DIR.parent
WORKSPACE_ROOT = LITERATURE_DIR.parent

DEFAULT_SNAPSHOT_DIR = PROTOTYPE_DIR / "snapshots"
DEFAULT_OUT_DIR = PROTOTYPE_DIR / "pilot_output"
LOCK_FILE_NAME = ".v2_prototype.lock"

MAX_RETRIES = 2
MAX_PILOT_PAGES = 2

# 10 类互斥分歧分类学与路由通道
ROUTE_BY_CLASS = {
    "EXACT_MATCH": "AUTO_ACCEPT",
    "TEACHER_ADJUDICATED_MARKER": "MARKER_LOCKED",
    "FORMAT_NOISE_ONLY": "DEFERRED_FORMAT",
    "CONVENTION_DIFF": "DEFERRED_CONVENTION",
    "V1_UNCERTAIN_RESOLVED_BY_TEACHER": "FAST_TRACK_ADOPT_TEACHER",
    "SUBSTANTIVE_DIVERGE": "DIVERGE_VISUAL_VERIFY",
    "MULTI_READING_ALIGNMENT": "MULTI_READING_VERIFY",
    "COUNT_OR_BOUNDARY_MISMATCH": "STRUCTURAL_ALIGN_QUEUE",
    "TEACHER_UNCOVERED_PAGE": "FALLBACK_VISUAL_READ",
    "TEACHER_UNCOVERED_ENTRY": "UNCOVERED_ENTRY_QUEUE",
}

# 显式登记的常见繁简/旧新字形对照对（仅用于区分 CONVENTION_DIFF vs 实质异字，绝不静默判 EXACT！）
REGISTERED_HANZI_VARIANT_PAIRS = {
    frozenset(("經", "経")),
    frozenset(("賤", "賎")),
    frozenset(("喪", "丧")),
    frozenset(("殘", "残")),
    frozenset(("滿", "满")),
    frozenset(("備", "俻")),
    frozenset(("備", "备")),
    frozenset(("盡", "尽")),
    frozenset(("斷", "断")),
    frozenset(("結", "结")),
    frozenset(("隨", "随")),
    frozenset(("實", "实")),
    frozenset(("開", "开")),
    frozenset(("無", "无")),
    frozenset(("雙", "双")),
    frozenset(("歸", "帰")),
    frozenset(("雞", "鷄")),
    frozenset(("鐵", "铁")),
    frozenset(("響", "响")),
    frozenset(("鈴", "铃")),
    frozenset(("單", "单")),
    frozenset(("齊", "齐")),
    frozenset(("處", "䖏")),
    frozenset(("解", "觧")),
    frozenset(("來", "来")),
    frozenset(("點", "点")),
    frozenset(("頭", "头")),
    frozenset(("車", "车")),
    frozenset(("體", "体")),
    frozenset(("為", "爲")),
    frozenset(("會", "会")),
    frozenset(("對", "对")),
    frozenset(("時", "时")),
    frozenset(("間", "间")),
    frozenset(("門", "门")),
    frozenset(("長", "长")),
    frozenset(("張", "张")),
    frozenset(("當", "当")),
    frozenset(("發", "发")),
    frozenset(("見", "见")),
    frozenset(("覺", "觉")),
    frozenset(("親", "亲")),
    frozenset(("說", "说")),
    frozenset(("話", "话")),
    frozenset(("過", "过")),
    frozenset(("進", "进")),
    frozenset(("遠", "远")),
    frozenset(("動", "动")),
    frozenset(("廣", "广")),
    frozenset(("學", "学")),
    frozenset(("國", "国")),
    frozenset(("書", "书")),
    frozenset(("買", "买")),
    frozenset(("賣", "卖")),
    frozenset(("錢", "钱")),
    frozenset(("錯", "错")),
    frozenset(("難", "难")),
    frozenset(("龍", "龙")),
    frozenset(("龜", "龟")),
    frozenset(("靈", "灵")),
    frozenset(("燈", "灯")),
    frozenset(("萬", "万")),
    frozenset(("與", "与")),
    frozenset(("擧", "舉")),
    frozenset(("舉", "举")),
    frozenset(("驗", "騐")),
    frozenset(("驗", "验")),
    frozenset(("騐", "验")),
    frozenset(("後", "后")),
    frozenset(("裏", "裡")),
    frozenset(("着", "著")),
    frozenset(("衆", "眾")),
}

# 行内西语注记模式（仅用于诊断层剥离判定 FORMAT_NOISE_ONLY，绝不改写原字段）
INLINE_PAREN_NOTE_RE = re.compile(r"\s*\([^)]*\)")
TRAILING_SPANISH_GLOSS_RE = re.compile(
    r"\s+(?:al\s+tiempo|en\s+un['’]?\s+momento\.?|idem\.?|ut\s+supra\.?|cum\s+loo)\s*$",
    re.IGNORECASE,
)
FOOTER_INT_RE = re.compile(r"(\d+)")


class SingleWriterLock:
    """进程级单写者锁（O_CREAT | O_EXCL 原子抢锁），杜绝并发写覆盖。"""

    def __init__(self, lock_path: Path):
        self.lock_path = lock_path
        self._acquired = False

    def __enter__(self) -> "SingleWriterLock":
        self.lock_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            fd = os.open(
                str(self.lock_path),
                os.O_CREAT | os.O_EXCL | os.O_WRONLY,
            )
        except FileExistsError as exc:
            raise RuntimeError(
                f"检测到单写者锁冲突，已有写者或残留脏锁: {self.lock_path}"
            ) from exc
        payload = json.dumps(
            {
                "pid": os.getpid(),
                "acquired_utc": datetime.now(timezone.utc).isoformat(),
            },
            ensure_ascii=False,
        ).encode("utf-8")
        with os.fdopen(fd, "wb") as f:
            f.write(payload)
            f.flush()
            os.fsync(f.fileno())
        self._acquired = True
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        if self._acquired and self.lock_path.exists():
            try:
                self.lock_path.unlink()
            finally:
                self._acquired = False


def atomic_write_bytes(path: Path, data: bytes) -> str:
    """原子落盘并校验写入后字节一致。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=path.name + ".tmp.")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_name, path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise
    written = path.read_bytes()
    if written != data:
        raise OSError(f"原子写盘字节不一致: {path}")
    return hashlib.sha256(written).hexdigest()


def load_verified_teacher_snapshot(
    snapshot_dir: Path,
    workspace_root: Path = WORKSPACE_ROOT,
) -> Tuple[Dict[str, Any], Dict[int, List[Dict[str, Any]]]]:
    """
    只读加载不可变教师快照，执行双重 SHA-256 校验：
      1) snapshot_jsonl_sha256 与磁盘 teacher_snapshot.jsonl 一致；
      2) source_sha256 与只读 UST.md 磁盘文件一致。
    任一失配抛出 ValueError（调用方以退出码 2 拒跑）。
    """
    manifest_path = snapshot_dir / "teacher_snapshot_manifest.json"
    if not manifest_path.exists():
        raise ValueError(f"缺少教师快照清单: {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not manifest.get("immutable"):
        raise ValueError("教师快照清单未声明 immutable=true，拒绝消费")

    jsonl_path = snapshot_dir / manifest["snapshot_jsonl_file"]
    if not jsonl_path.exists():
        raise ValueError(f"缺少教师快照 JSONL: {jsonl_path}")
    actual_jsonl_sha = hashlib.sha256(jsonl_path.read_bytes()).hexdigest()
    if actual_jsonl_sha != manifest.get("snapshot_jsonl_sha256"):
        raise ValueError(
            f"教师快照 JSONL SHA-256 失配：disk={actual_jsonl_sha} != manifest={manifest.get('snapshot_jsonl_sha256')}"
        )

    ust_path = Path(manifest["source_path"])
    if not ust_path.is_absolute():
        ust_path = workspace_root / ust_path
    if not ust_path.exists():
        raise ValueError(f"找不到只读真值源 UST.md: {ust_path}")
    actual_ust_sha = hashlib.sha256(ust_path.read_bytes()).hexdigest()
    if actual_ust_sha != manifest.get("source_sha256"):
        raise ValueError(
            f"只读教师源 UST.md SHA-256 失配：disk={actual_ust_sha} != manifest={manifest.get('source_sha256')}"
        )

    by_folio: Dict[int, List[Dict[str, Any]]] = defaultdict(list)
    total = 0
    for raw_ln in jsonl_path.read_text(encoding="utf-8").splitlines():
        if not raw_ln.strip():
            continue
        rec = json.loads(raw_ln)
        by_folio[int(rec["effective_folio"])].append(rec)
        total += 1
    if total != manifest.get("records_count"):
        raise ValueError(
            f"教师快照记录数不守恒：loaded={total} != manifest={manifest.get('records_count')}"
        )
    return manifest, dict(by_folio)


def _codepoint_diff_summary(a: str, b: str) -> Dict[str, Any]:
    """生成用于审计的精确 NFC/NFD 码点对比摘要。"""
    a_nfd = unicodedata.normalize("NFD", a)
    b_nfd = unicodedata.normalize("NFD", b)
    a_cps = [f"U+{ord(c):04X}({c})" for c in a_nfd]
    b_cps = [f"U+{ord(c):04X}({c})" for c in b_nfd]
    return {
        "v1_nfc": unicodedata.normalize("NFC", a),
        "teacher_nfc": unicodedata.normalize("NFC", b),
        "v1_only_nfd_chars": sorted(set(a_cps) - set(b_cps)),
        "teacher_only_nfd_chars": sorted(set(b_cps) - set(a_cps)),
    }


def compare_hanzi(
    v1_h: str,
    teacher_h: str,
    teacher_markers: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    字符级汉字比对器（彻底杜绝 soup() 清空汉字导致的假 PASS）：
      - 缺答 / 空串 / [未答] 明确判非 EXACT；
      - 教师 Gxxx / * / □ 标记优先锁定为已裁定状态；
      - 繁简/异体对归入 TRAD_SIMP_VARIANT（最终进 CONVENTION_DIFF，绝不静默判 EXACT）。
    """
    markers = teacher_markers or {}
    v1_raw = (v1_h or "").strip()
    t_raw = (teacher_h or "").strip()
    v1_c = re.sub(r"\s+", "", unicodedata.normalize("NFC", v1_raw))
    t_c = re.sub(r"\s+", "", unicodedata.normalize("NFC", t_raw))

    # 1. 教师含已裁定 G 编号
    if markers.get("g_ids"):
        if v1_c == t_c:
            return {
                "status": "EXACT",
                "marker_locked": True,
                "g_ids": list(markers["g_ids"]),
                "details": ["BOTH_CARRY_IDENTICAL_G_MARKER"],
            }
        return {
            "status": "MARKER_LOCKED_G",
            "marker_locked": True,
            "g_ids": list(markers["g_ids"]),
            "details": [
                f"TEACHER_ADJUDICATED_G_LOCKED: v1='{v1_raw}' vs teacher='{t_raw}' (禁止顺手补字)"
            ],
        }

    # 2. 教师汉字侧含 * 或 □（已裁定有音无字/辨认不清）
    if ("*" in t_raw) or (markers.get("square_role") in ("hanzi_no_char", "both")) or ("□" in t_raw):
        return {
            "status": "MARKER_LOCKED_STAR_SQ",
            "marker_locked": True,
            "g_ids": [],
            "details": [
                f"TEACHER_ADJUDICATED_STAR_OR_SQUARE: v1='{v1_raw}' vs teacher='{t_raw}'"
            ],
        }

    # 3. 缺答/空串严禁假 PASS
    if v1_c in ("", "[未答]", "〔未答〕"):
        if t_c == "":
            return {
                "status": "EXACT",
                "marker_locked": False,
                "g_ids": [],
                "details": ["BOTH_EMPTY_HANZI"],
            }
        return {
            "status": "SUBSTANTIVE_HANZI_DIFF",
            "marker_locked": False,
            "g_ids": [],
            "details": [f"V1_MISSING_OR_UNANSWERED: v1='{v1_raw}' vs teacher='{t_raw}'"],
        }

    # 4. v1 含不确定标注（[疑:...] / [残] / [空]），教师给出明确汉字
    if any(tok in v1_raw for tok in ("[疑:", "[残]", "[空]", "〔空〕", "〔残〕")):
        if t_c:
            return {
                "status": "V1_UNCERTAIN_RESOLVED",
                "marker_locked": False,
                "g_ids": [],
                "details": [f"V1_UNCERTAIN_RESOLVED_BY_TEACHER: v1='{v1_raw}' -> teacher='{t_raw}'"],
            }
        return {
            "status": "SUBSTANTIVE_HANZI_DIFF",
            "marker_locked": False,
            "g_ids": [],
            "details": [f"V1_UNCERTAIN_AND_TEACHER_EMPTY: v1='{v1_raw}'"],
        }

    # 5. 逐字符完全一致（允许 v1 字间空格与教师连写）
    if v1_c == t_c:
        details = [] if v1_raw == t_raw else ["INTER_HANZI_SPACE_ONLY"]
        return {
            "status": "EXACT",
            "marker_locked": False,
            "g_ids": [],
            "details": details,
        }

    # 6. 仅含已登记的繁简/旧新字形对照（绝不静默判 EXACT，记入 deferred convention）
    if len(v1_c) == len(t_c):
        variant_hits = []
        non_variant = False
        for ch_v, ch_t in zip(v1_c, t_c):
            if ch_v == ch_t:
                continue
            if frozenset((ch_v, ch_t)) in REGISTERED_HANZI_VARIANT_PAIRS:
                variant_hits.append(f"{ch_v}↔{ch_t}")
            else:
                non_variant = True
                break
        if variant_hits and not non_variant:
            return {
                "status": "TRAD_SIMP_VARIANT",
                "marker_locked": False,
                "g_ids": [],
                "details": [f"REGISTERED_VARIANT_PAIRS: {', '.join(variant_hits)}"],
            }

    # 7. 其余均为实质汉字差异
    return {
        "status": "SUBSTANTIVE_HANZI_DIFF",
        "marker_locked": False,
        "g_ids": [],
        "details": [f"HANZI_MISMATCH: v1='{v1_raw}' vs teacher='{t_raw}'"],
    }


def strip_format_layer(text: str) -> Tuple[str, List[str]]:
    """
    仅用于诊断分类的格式层剥离（绝不修改存储原值！）：
      - 保留全部 Unicode 字母、鼻尾 ŋ、上置修饰符 ᶜ/ⁿ/²/⁴/⁶、全部组合变音符（含 \u030d/\u0303 等）；
      - 仅提取并记录：括号内西语注、已知行尾西语注、行尾标点、大小写、多余空白。
    """
    notes: List[str] = []
    s = unicodedata.normalize("NFC", (text or "").strip())

    # 剥离括号内注记，如 (cum loo)
    if INLINE_PAREN_NOTE_RE.search(s):
        notes.append("INLINE_PAREN_NOTE")
        s = INLINE_PAREN_NOTE_RE.sub("", s).strip()

    # 剥离尾部已知西语短语注，如 al tiempo
    if TRAILING_SPANISH_GLOSS_RE.search(s):
        notes.append("TRAILING_SPANISH_NOTE")
        s = TRAILING_SPANISH_GLOSS_RE.sub("", s).strip()

    # 剥离尾部标点 . : ; ,
    s_no_punct = re.sub(r"[.:;,]+$", "", s).strip()
    if s_no_punct != s:
        notes.append("TRAILING_PUNCT")
        s = s_no_punct

    # 规范空白
    s_ws = re.sub(r"\s+", " ", s)
    if s_ws != s:
        notes.append("WHITESPACE")
        s = s_ws

    # 大小写（保留所有非 ASCII 字母与修饰符，如 ŋ / ᶜ / ⁿ / ² / ⁴ / ⁶）
    s_low = s.lower()
    if s_low != s:
        notes.append("CASE_ONLY")
        s = s_low

    return unicodedata.normalize("NFC", s), notes


def _check_syllable_convention_diff(v_syl: str, t_syl: str) -> Optional[List[str]]:
    """
    严格检验两个已过格式层的音节是否**仅**存在已登记的正字法体例差异。
    若存在任何声母/韵尾/鼻尾 ŋ/送气缺失/声调标号或调位差异，返回 None（必升级为 SUBSTANTIVE_M_DIFF）！
    """
    v_nfc = unicodedata.normalize("NFC", v_syl)
    t_nfc = unicodedata.normalize("NFC", t_syl)
    if v_nfc == t_nfc:
        return []

    v_nfd = unicodedata.normalize("NFD", v_nfc)
    t_nfd = unicodedata.normalize("NFD", t_nfc)
    reasons: List[str] = []

    # 规则 C1：上标送气符 ᶜ (U+1D9C) 仅位置不同（双方均须存在 ᶜ；缺失 ᶜ 绝不是体例差！）
    v_has_c = "\u1d9c" in v_nfd
    t_has_c = "\u1d9c" in t_nfd
    if v_has_c and t_has_c and v_nfd.find("\u1d9c") != t_nfd.find("\u1d9c"):
        v_nfd = v_nfd.replace("\u1d9c", "")
        t_nfd = t_nfd.replace("\u1d9c", "")
        reasons.append("ASPIRATION_C_PLACEMENT")
    elif v_has_c != t_has_c:
        # 一方缺 ᶜ → 实质送气分歧
        return None

    # 规则 C2：教师鼻化上标 ⁿ (U+207F) ↔ v1 组合波浪符 \u0303
    if ("\u207f" in t_nfd and "\u207f" not in v_nfd and "\u0303" in v_nfd and "\u0303" not in t_nfd):
        t_nfd = t_nfd.replace("\u207f", "")
        v_nfd = v_nfd.replace("\u0303", "")
        reasons.append("NASAL_SUPERSCRIPT_N_VS_TILDE")
    elif ("\u207f" in v_nfd and "\u207f" not in t_nfd and "\u0303" in t_nfd and "\u0303" not in v_nfd):
        v_nfd = v_nfd.replace("\u207f", "")
        t_nfd = t_nfd.replace("\u0303", "")
        reasons.append("NASAL_SUPERSCRIPT_N_VS_TILDE")

    # 规则 C3：教师阳入竖线 \u030d (U+030D) ↔ v1 无标或 \u0302（仅当二者去除后基字完全一致）
    if "\u030d" in t_nfd and "\u030d" not in v_nfd:
        cand_t = t_nfd.replace("\u030d", "")
        if unicodedata.normalize("NFC", cand_t) == unicodedata.normalize("NFC", v_nfd):
            t_nfd = cand_t
            reasons.append("YANG_RU_VERTICAL_BAR_VS_UNMARKED")
        elif "\u0302" in v_nfd and "\u0302" not in cand_t:
            cand_v = v_nfd.replace("\u0302", "")
            if unicodedata.normalize("NFC", cand_t) == unicodedata.normalize("NFC", cand_v):
                t_nfd = cand_t
                v_nfd = cand_v
                reasons.append("YANG_RU_VERTICAL_BAR_VS_CIRCUMFLEX")

    # 规则 C4：教师学者上标 ² (U+00B2 送气鼻化) / ⁴ (U+2074 成音节鼻音) / ⁶ (U+2076)
    for sup_ch, tag in (
        ("\u00b2", "UST_SUPERSCRIPT_2_ASPIRATED_NASAL"),
        ("\u2074", "UST_SUPERSCRIPT_4_SYLLABIC_NASAL"),
        ("\u2076", "UST_SUPERSCRIPT_6"),
    ):
        if sup_ch in t_nfd and sup_ch not in v_nfd:
            t_nfd = t_nfd.replace(sup_ch, "")
            reasons.append(tag)

    # 经过上述显式登记的体例剥离后，剩余的每一个基字母（含 ŋ）与每一个声调变音符必须 100% 逐码点一致！
    if reasons and unicodedata.normalize("NFC", v_nfd) == unicodedata.normalize("NFC", t_nfd):
        return reasons
    return None


def compare_romanization(
    v1_m: str,
    teacher_readings: List[Dict[str, Any]],
    teacher_markers: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    字符级 + 修饰符敏感的罗马字比对器：
      - 绝不删除 ŋ、ᶜ、ⁿ、²、⁴、⁶、\u030d 或任意组合变音符；
      - 任何差异均显式归类并保留双边码点对照，严禁静默合并。
    """
    markers = teacher_markers or {}
    v1_raw = (v1_m or "").strip()

    if markers.get("square_role") in ("missing_reading", "both") or not teacher_readings:
        return {
            "status": "MARKER_LOCKED_STAR_SQ",
            "marker_locked": True,
            "convention_reasons": [],
            "format_notes": [],
            "diff_summary": {"v1_raw": v1_raw, "teacher_raw": "□ (NO_READING)"},
        }

    t_parts = [r.get("romanization_raw", "").strip() for r in teacher_readings if r.get("romanization_raw", "").strip()]
    t_joined = ", ".join(t_parts)

    if "*" in t_joined or markers.get("has_star"):
        return {
            "status": "MARKER_LOCKED_STAR_SQ",
            "marker_locked": True,
            "convention_reasons": [],
            "format_notes": [],
            "diff_summary": {"v1_raw": v1_raw, "teacher_raw": t_joined},
        }

    if not v1_raw or v1_raw in ("[空]", "〔空〕", "[未答]", "〔未答〕"):
        return {
            "status": "SUBSTANTIVE_M_DIFF",
            "marker_locked": False,
            "convention_reasons": [],
            "format_notes": [],
            "diff_summary": {
                "reason": "V1_EMPTY_OR_UNANSWERED",
                "v1_raw": v1_raw,
                "teacher_raw": t_joined,
            },
        }

    # Level 1：NFC 逐字符完全一致
    if unicodedata.normalize("NFC", v1_raw) == unicodedata.normalize("NFC", t_joined):
        return {
            "status": "EXACT",
            "marker_locked": False,
            "convention_reasons": [],
            "format_notes": [],
            "diff_summary": {},
        }

    # Level 2：仅格式层差异（大小写、行尾标点、行内西语注），修饰符与基字 100% 逐码点一致
    v1_fmt, v1_fnotes = strip_format_layer(v1_raw)
    t_fmt, t_fnotes = strip_format_layer(t_joined)
    all_fnotes = sorted(set(v1_fnotes + t_fnotes))

    if v1_fmt == t_fmt:
        return {
            "status": "FORMAT_NOISE_ONLY",
            "marker_locked": False,
            "convention_reasons": [],
            "format_notes": all_fnotes,
            "diff_summary": _codepoint_diff_summary(v1_raw, t_joined),
        }

    # Level 3：逐音节检验是否严格仅属已登记的正字法体例差（CONVENTION_DIFF）
    # 注意：多读行在 v1 可能用 "/" 分隔而教师用 ","，单读行按空白拆音节
    v_syls = v1_fmt.split()
    t_syls = t_fmt.split()
    if len(v_syls) == len(t_syls) and len(v_syls) > 0:
        conv_reasons: List[str] = []
        all_conv = True
        for vs, ts in zip(v_syls, t_syls):
            res = _check_syllable_convention_diff(vs, ts)
            if res is None:
                all_conv = False
                break
            conv_reasons.extend(res)
        if all_conv and conv_reasons:
            return {
                "status": "CONVENTION_DIFF",
                "marker_locked": False,
                "convention_reasons": sorted(set(conv_reasons)),
                "format_notes": all_fnotes,
                "diff_summary": _codepoint_diff_summary(v1_fmt, t_fmt),
            }

    # Level 4：实质分歧（字母/鼻尾 ŋ/送气缺失/声调符号/调位/音节数/多读不一致）
    return {
        "status": "SUBSTANTIVE_M_DIFF",
        "marker_locked": False,
        "convention_reasons": [],
        "format_notes": all_fnotes,
        "diff_summary": _codepoint_diff_summary(v1_fmt, t_fmt),
    }


def classify_entry(
    h_cmp: Dict[str, Any],
    m_cmp: Dict[str, Any],
    teacher_rec: Dict[str, Any],
) -> Dict[str, Any]:
    """
    结合 H 栏与 M 栏诊断，映射到 10 类互斥分歧分类学。
    原则：实质分歧永不被体例差或已裁定标记掩盖！
    """
    h_st = h_cmp["status"]
    m_st = m_cmp["status"]
    multi_reading = len(teacher_rec.get("readings") or []) > 1

    secondary_flags: List[str] = []
    marker_locked_fields: List[str] = []
    if h_cmp.get("marker_locked"):
        marker_locked_fields.append("H")
        secondary_flags.append("TEACHER_ADJUDICATED_MARKER_H")
    if m_cmp.get("marker_locked"):
        marker_locked_fields.append("M")
        secondary_flags.append("TEACHER_ADJUDICATED_MARKER_M")
    if h_st == "V1_UNCERTAIN_RESOLVED":
        secondary_flags.append("V1_UNCERTAIN_RESOLVED_H")
    if h_st == "TRAD_SIMP_VARIANT":
        secondary_flags.append("TRAD_SIMP_VARIANT_H")
    if m_st == "CONVENTION_DIFF":
        secondary_flags.append("CONVENTION_DIFF_M")
    if m_st == "FORMAT_NOISE_ONLY":
        secondary_flags.append("FORMAT_NOISE_M")
    if multi_reading:
        secondary_flags.append("MULTI_READING_TEACHER")

    # 优先级 1：任一栏存在实质分歧 → SUBSTANTIVE_DIVERGE
    if m_st == "SUBSTANTIVE_M_DIFF" or h_st == "SUBSTANTIVE_HANZI_DIFF":
        primary_class = "SUBSTANTIVE_DIVERGE"
    # 优先级 2：教师多读行且未完全一致 → MULTI_READING_ALIGNMENT
    elif multi_reading and m_st != "EXACT":
        primary_class = "MULTI_READING_ALIGNMENT"
    # 优先级 3：存在已裁定标记锁（Gxxx / * / □）
    elif h_st in ("MARKER_LOCKED_G", "MARKER_LOCKED_STAR_SQ") or m_st == "MARKER_LOCKED_STAR_SQ":
        primary_class = "TEACHER_ADJUDICATED_MARKER"
    # 优先级 4：v1 不确定标注被教师消除
    elif h_st == "V1_UNCERTAIN_RESOLVED":
        primary_class = "V1_UNCERTAIN_RESOLVED_BY_TEACHER"
    # 优先级 5：仅正字法体例/繁简异体差异（一律 deferred，绝不静默合并）
    elif h_st == "TRAD_SIMP_VARIANT" or m_st == "CONVENTION_DIFF":
        primary_class = "CONVENTION_DIFF"
    # 优先级 6：仅格式/大小写/标点/行内注差异
    elif m_st == "FORMAT_NOISE_ONLY":
        primary_class = "FORMAT_NOISE_ONLY"
    # 优先级 7：H 与 M 均精确一致
    else:
        primary_class = "EXACT_MATCH"

    return {
        "primary_class": primary_class,
        "route_channel": ROUTE_BY_CLASS[primary_class],
        "secondary_flags": secondary_flags,
        "marker_locked_fields": marker_locked_fields,
        "hanzi_comparison": h_cmp,
        "romanization_comparison": m_cmp,
    }


def resolve_folio(v1_doc: Dict[str, Any]) -> Tuple[Optional[int], str]:
    """
    权威叶码解析（防 v1 216 页 historical_folio 脏值）：
      1) 优先从 page_footer_printed 提取印刷页脚数字（如 '- 16 -' -> 16）；
      2) 其次回退至整数型 historical_folio；
      3) 均缺失则返回 None。
    """
    fp = str(v1_doc.get("page_footer_printed") or "").strip()
    m = FOOTER_INT_RE.search(fp)
    if m:
        return int(m.group(1)), "PAGE_FOOTER_PRINTED"
    hf = v1_doc.get("historical_folio")
    if isinstance(hf, int):
        return hf, "V1_HISTORICAL_FOLIO_INT"
    return None, "UNRESOLVED"


def _anchor_score(v1_entry: Dict[str, Any], teacher_rec: Dict[str, Any]) -> float:
    """计算单对候选条目的字符级锚点相似度（仅用于 Attempt 2 单调 DP 对齐）。"""
    vh = re.sub(r"\s+", "", v1_entry.get("source_H") or "")
    th = re.sub(r"\s+", "", teacher_rec.get("hanzi_raw") or "")
    score = 0.0
    if vh and th:
        if vh == th:
            score += 3.0
        else:
            common = set(vh) & set(th)
            if common:
                score += 2.0 * len(common) / max(len(set(vh)), len(set(th)))
    vm, _ = strip_format_layer(v1_entry.get("source_M") or "")
    tm, _ = strip_format_layer(teacher_rec.get("romanization_joined") or "")
    if vm and tm:
        # 保留所有字母与修饰符的前缀/子集重叠
        v_set, t_set = set(vm.split()), set(tm.split())
        if v_set and t_set:
            score += 1.5 * len(v_set & t_set) / max(len(v_set), len(t_set))
    return score


def _dp_monotonic_align(
    v1_entries: List[Dict[str, Any]],
    teacher_recs: List[Dict[str, Any]],
) -> List[Tuple[Optional[int], Optional[int]]]:
    """受限单调动态规划对齐（Attempt 2 兜底算法）。"""
    n, m = len(v1_entries), len(teacher_recs)
    gap = -0.5
    dp = [[0.0] * (m + 1) for _ in range(n + 1)]
    bt = [[0] * (m + 1) for _ in range(n + 1)]  # 1=diag, 2=up(v1 only), 3=left(teacher only)
    for i in range(1, n + 1):
        dp[i][0] = i * gap
        bt[i][0] = 2
    for j in range(1, m + 1):
        dp[0][j] = j * gap
        bt[0][j] = 3
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            s = _anchor_score(v1_entries[i - 1], teacher_recs[j - 1])
            c_diag = dp[i - 1][j - 1] + (s if s > 0 else -0.8)
            c_up = dp[i - 1][j] + gap
            c_left = dp[i][j - 1] + gap
            best = max(c_diag, c_up, c_left)
            dp[i][j] = best
            if best == c_diag:
                bt[i][j] = 1
            elif best == c_up:
                bt[i][j] = 2
            else:
                bt[i][j] = 3
    pairs: List[Tuple[Optional[int], Optional[int]]] = []
    i, j = n, m
    while i > 0 or j > 0:
        move = bt[i][j]
        if move == 1:
            pairs.append((i - 1, j - 1))
            i -= 1
            j -= 1
        elif move == 2:
            pairs.append((i - 1, None))
            i -= 1
        else:
            pairs.append((None, j - 1))
            j -= 1
    pairs.reverse()
    return pairs


def align_page(
    pdf_page: int,
    m2_dir: Path,
    manifest: Dict[str, Any],
    teacher_by_folio: Dict[int, List[Dict[str, Any]]],
) -> Dict[str, Any]:
    """
    对单个 PDF 页执行只读教师锚定对齐：
      - 严格读取官方 `blind_read_pNNNN.json`（零修改），记录其 SHA-256；
      - 重试硬上限 MAX_RETRIES = 2；
      - 输出完整页级对齐对象及守恒统计。
    """
    pkey = f"{pdf_page:04d}"
    v1_path = m2_dir / f"blind_read_p{pkey}.json"
    if not v1_path.exists():
        raise FileNotFoundError(f"找不到 v1 页文件: {v1_path}")

    v1_bytes = v1_path.read_bytes()
    v1_sha256 = hashlib.sha256(v1_bytes).hexdigest()
    v1_doc = json.loads(v1_bytes.decode("utf-8"))
    v1_entries = v1_doc.get("entries") or []

    # 位置类型与唯一性前置校验（防御 RSI 封存驱动器对象型 position 故障）
    if any(type(e.get("position")) is not int or e["position"] <= 0 for e in v1_entries):
        raise ValueError(f"p{pkey} 含非法非正整数 position")
    if len({e["position"] for e in v1_entries}) != len(v1_entries):
        raise ValueError(f"p{pkey} 含重复 position")

    folio, folio_source = resolve_folio(v1_doc)
    merged_hint_map = manifest.get("merged_sections_hint") or {}

    # 判定教师覆盖情况（支持 734/923 并页查找提示）
    teacher_recs: Optional[List[Dict[str, Any]]] = None
    teacher_lookup_note = "DIRECT_EFFECTIVE_FOLIO"
    if folio is not None:
        if folio in teacher_by_folio:
            teacher_recs = teacher_by_folio[folio]
        else:
            for parent_str, pair in merged_hint_map.items():
                if folio in pair and int(parent_str) in teacher_by_folio:
                    teacher_recs = teacher_by_folio[int(parent_str)]
                    teacher_lookup_note = f"MERGED_SECTION_PARENT_{parent_str}"
                    break

    now_utc = datetime.now(timezone.utc).isoformat()
    aligned_rows: List[Dict[str, Any]] = []
    attempts_used = 0

    # 分支 A：教师未覆盖页（例如 p0030, folio 1, DHS_2COL_SUPPLEMENT_NO_HANZI）
    if teacher_recs is None:
        attempts_used = 1
        for e in v1_entries:
            aligned_rows.append({
                "v1_page": pdf_page,
                "v1_position": e["position"],
                "v1_L": e.get("source_L", ""),
                "v1_H": e.get("source_H", ""),
                "v1_M": e.get("source_M", ""),
                "v1_R": e.get("source_R", ""),
                "v1_tone_marks_M": e.get("tone_marks_M", []),
                "v1_tone_marks_R": e.get("tone_marks_R", []),
                "teacher_record_id": None,
                "teacher_source_line_no": None,
                "teacher_raw_line": None,
                "teacher_H": None,
                "teacher_readings": None,
                "teacher_markers": None,
                "alignment_method": "TEACHER_UNCOVERED_DIRECT_ROUTE",
                "diff_classification": {
                    "primary_class": "TEACHER_UNCOVERED_PAGE",
                    "route_channel": ROUTE_BY_CLASS["TEACHER_UNCOVERED_PAGE"],
                    "secondary_flags": [f"LAYOUT_{v1_doc.get('layout_mode', 'UNKNOWN')}"],
                    "marker_locked_fields": [],
                    "hanzi_comparison": None,
                    "romanization_comparison": None,
                },
                "visual_crop_spec": {
                    "required": True,
                    "reason": "TEACHER_UNCOVERED_PAGE_VISUAL_READ",
                    "pdf_page": pdf_page,
                    "position": e["position"],
                    "min_dpi": 300,
                    "zoom": 8,
                    "min_glyph_height_px": 160,
                },
            })
        page_status = "TEACHER_UNCOVERED_FALLBACK"
    else:
        # 分支 B：教师覆盖页 — 最多 MAX_RETRIES = 2 次对齐尝试
        alignment_method = "UNALIGNED"
        pairs: List[Tuple[Optional[int], Optional[int]]] = []

        # Attempt 1：条目数完全相等时的 1:1 位置序对齐 + 锚点均值检验
        attempts_used = 1
        if len(v1_entries) == len(teacher_recs) and teacher_lookup_note == "DIRECT_EFFECTIVE_FOLIO":
            avg_score = (
                sum(_anchor_score(v, t) for v, t in zip(v1_entries, teacher_recs)) / len(v1_entries)
                if v1_entries else 0.0
            )
            if avg_score >= 1.5:
                pairs = [(i, i) for i in range(len(v1_entries))]
                alignment_method = f"ATTEMPT_1_EXACT_POS_1TO1 (avg_anchor={avg_score:.2f})"

        # Attempt 2（仅当 Attempt 1 未达成且未超 MAX_RETRIES）：受限单调 DP 序列对齐
        if not pairs and attempts_used < MAX_RETRIES:
            attempts_used += 1
            dp_pairs = _dp_monotonic_align(v1_entries, teacher_recs)
            matched_cnt = sum(1 for vi, ti in dp_pairs if vi is not None and ti is not None)
            if matched_cnt > 0:
                pairs = dp_pairs
                alignment_method = f"ATTEMPT_2_MONOTONIC_DP (matched={matched_cnt})"

        # 若仍失败（达到重试上限 2 次），严禁循环，整页直接转结构待办
        if not pairs:
            alignment_method = f"RETRY_EXHAUSTED_MAX_{MAX_RETRIES}"
            for e in v1_entries:
                aligned_rows.append({
                    "v1_page": pdf_page,
                    "v1_position": e["position"],
                    "v1_L": e.get("source_L", ""),
                    "v1_H": e.get("source_H", ""),
                    "v1_M": e.get("source_M", ""),
                    "v1_R": e.get("source_R", ""),
                    "v1_tone_marks_M": e.get("tone_marks_M", []),
                    "v1_tone_marks_R": e.get("tone_marks_R", []),
                    "teacher_record_id": None,
                    "teacher_source_line_no": None,
                    "teacher_raw_line": None,
                    "teacher_H": None,
                    "teacher_readings": None,
                    "teacher_markers": None,
                    "alignment_method": alignment_method,
                    "diff_classification": {
                        "primary_class": "COUNT_OR_BOUNDARY_MISMATCH",
                        "route_channel": ROUTE_BY_CLASS["COUNT_OR_BOUNDARY_MISMATCH"],
                        "secondary_flags": ["MAX_RETRIES_EXHAUSTED"],
                        "marker_locked_fields": [],
                        "hanzi_comparison": None,
                        "romanization_comparison": None,
                    },
                    "visual_crop_spec": None,
                })
            page_status = "STRUCTURAL_ALIGN_TODO"
        else:
            for vi, ti in pairs:
                if vi is not None and ti is not None:
                    e = v1_entries[vi]
                    tr = teacher_recs[ti]
                    h_cmp = compare_hanzi(e.get("source_H", ""), tr["hanzi_raw"], tr["markers"])
                    m_cmp = compare_romanization(e.get("source_M", ""), tr["readings"], tr["markers"])
                    cls = classify_entry(h_cmp, m_cmp, tr)
                    needs_crop = cls["route_channel"] in ("DIVERGE_VISUAL_VERIFY", "MULTI_READING_VERIFY")
                    aligned_rows.append({
                        "v1_page": pdf_page,
                        "v1_position": e["position"],
                        "v1_L": e.get("source_L", ""),
                        "v1_H": e.get("source_H", ""),
                        "v1_M": e.get("source_M", ""),
                        "v1_R": e.get("source_R", ""),
                        "v1_tone_marks_M": e.get("tone_marks_M", []),
                        "v1_tone_marks_R": e.get("tone_marks_R", []),
                        "teacher_record_id": tr["record_id"],
                        "teacher_source_line_no": tr["source_line_no"],
                        "teacher_raw_line": tr["raw_line"],
                        "teacher_H": tr["hanzi_raw"],
                        "teacher_readings": tr["readings"],
                        "teacher_markers": tr["markers"],
                        "alignment_method": alignment_method,
                        "diff_classification": cls,
                        "visual_crop_spec": (
                            {
                                "required": True,
                                "reason": cls["primary_class"],
                                "pdf_page": pdf_page,
                                "position": e["position"],
                                "min_dpi": 300,
                                "zoom": 8,
                                "min_glyph_height_px": 160,
                                "conflict_rule": "MANUSCRIPT_CLEAR_WINS_LOG_BOTH_NEVER_WRITE_TEACHER",
                            }
                            if needs_crop
                            else None
                        ),
                    })
                elif vi is not None and ti is None:
                    e = v1_entries[vi]
                    aligned_rows.append({
                        "v1_page": pdf_page,
                        "v1_position": e["position"],
                        "v1_L": e.get("source_L", ""),
                        "v1_H": e.get("source_H", ""),
                        "v1_M": e.get("source_M", ""),
                        "v1_R": e.get("source_R", ""),
                        "v1_tone_marks_M": e.get("tone_marks_M", []),
                        "v1_tone_marks_R": e.get("tone_marks_R", []),
                        "teacher_record_id": None,
                        "teacher_source_line_no": None,
                        "teacher_raw_line": None,
                        "teacher_H": None,
                        "teacher_readings": None,
                        "teacher_markers": None,
                        "alignment_method": alignment_method,
                        "diff_classification": {
                            "primary_class": "TEACHER_UNCOVERED_ENTRY",
                            "route_channel": ROUTE_BY_CLASS["TEACHER_UNCOVERED_ENTRY"],
                            "secondary_flags": [],
                            "marker_locked_fields": [],
                            "hanzi_comparison": None,
                            "romanization_comparison": None,
                        },
                        "visual_crop_spec": {
                            "required": True,
                            "reason": "TEACHER_UNCOVERED_ENTRY",
                            "pdf_page": pdf_page,
                            "position": e["position"],
                            "min_dpi": 300,
                            "zoom": 8,
                            "min_glyph_height_px": 160,
                        },
                    })
                else:
                    assert ti is not None
                    tr = teacher_recs[ti]
                    aligned_rows.append({
                        "v1_page": pdf_page,
                        "v1_position": None,
                        "v1_L": None,
                        "v1_H": None,
                        "v1_M": None,
                        "v1_R": None,
                        "v1_tone_marks_M": None,
                        "v1_tone_marks_R": None,
                        "teacher_record_id": tr["record_id"],
                        "teacher_source_line_no": tr["source_line_no"],
                        "teacher_raw_line": tr["raw_line"],
                        "teacher_H": tr["hanzi_raw"],
                        "teacher_readings": tr["readings"],
                        "teacher_markers": tr["markers"],
                        "alignment_method": alignment_method,
                        "diff_classification": {
                            "primary_class": "COUNT_OR_BOUNDARY_MISMATCH",
                            "route_channel": ROUTE_BY_CLASS["COUNT_OR_BOUNDARY_MISMATCH"],
                            "secondary_flags": ["TEACHER_ONLY_ROW"],
                            "marker_locked_fields": [],
                            "hanzi_comparison": None,
                            "romanization_comparison": None,
                        },
                        "visual_crop_spec": None,
                    })
            page_status = "ALIGNED_PENDING_DIVERGE_REVIEW"

    # 严格守恒断言
    class_counts = Counter(r["diff_classification"]["primary_class"] for r in aligned_rows)
    route_counts = Counter(r["diff_classification"]["route_channel"] for r in aligned_rows)
    v1_rows_emitted = sum(1 for r in aligned_rows if r["v1_position"] is not None)
    if v1_rows_emitted != len(v1_entries):
        raise RuntimeError(
            f"p{pkey} v1 条目数不守恒：emitted={v1_rows_emitted} != v1_entries={len(v1_entries)}"
        )
    if sum(class_counts.values()) != len(aligned_rows):
        raise RuntimeError(f"p{pkey} 分类桶计数不守恒")
    if attempts_used > MAX_RETRIES:
        raise RuntimeError(f"p{pkey} 违反重试上限 MAX_RETRIES={MAX_RETRIES}")

    return {
        "schema_version": "dhs_v2_aligned_page_prototype_v0.1",
        "generated_utc": now_utc,
        "pdf_page": pdf_page,
        "resolved_folio": folio,
        "folio_source": folio_source,
        "teacher_lookup_note": teacher_lookup_note,
        "layout_mode": v1_doc.get("layout_mode", ""),
        "page_status": page_status,
        "attempts_used": attempts_used,
        "max_retries_limit": MAX_RETRIES,
        "provenance": {
            "v1_source_file": f"literature/workspace_m2_dhs834/blind_read_p{pkey}.json",
            "v1_source_sha256": v1_sha256,
            "teacher_snapshot_sha256": manifest["snapshot_jsonl_sha256"],
            "teacher_ust_source_sha256": manifest["source_sha256"],
            "lr_coverage_note": "UST.md 不含 L(西语) 与 R(官话)，本叠加层完整保留 v1 L/R 原值待定向核验。",
        },
        "counts": {
            "v1_entries_count": len(v1_entries),
            "teacher_entries_count": len(teacher_recs) if teacher_recs is not None else 0,
            "aligned_rows_count": len(aligned_rows),
            "by_primary_class": dict(sorted(class_counts.items())),
            "by_route_channel": dict(sorted(route_counts.items())),
        },
        "entries": aligned_rows,
    }


def run_pilot(
    pages: List[int],
    snapshot_dir: Path,
    out_dir: Path,
    m2_dir: Path = M2_DIR,
    workspace_root: Path = WORKSPACE_ROOT,
) -> Dict[str, Any]:
    if not pages or len(pages) > MAX_PILOT_PAGES:
        raise ValueError(f"试点页数必须在 1..{MAX_PILOT_PAGES} 之间，实得 {len(pages)}: {pages}")

    lock_path = out_dir.parent / LOCK_FILE_NAME
    with SingleWriterLock(lock_path):
        manifest, teacher_by_folio = load_verified_teacher_snapshot(
            snapshot_dir=snapshot_dir,
            workspace_root=workspace_root,
        )

        diverge_rows: List[Dict[str, Any]] = []
        deferred_rows: List[Dict[str, Any]] = []
        page_receipts: Dict[str, Any] = {}

        for pg in pages:
            pkey = f"{pg:04d}"
            page_result = align_page(pg, m2_dir, manifest, teacher_by_folio)
            out_path = out_dir / f"v2_aligned_p{pkey}.json"
            out_bytes = (json.dumps(page_result, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
            out_sha = atomic_write_bytes(out_path, out_bytes)

            page_receipts[pkey] = {
                "file": out_path.name,
                "sha256": out_sha,
                "bytes": len(out_bytes),
                "resolved_folio": page_result["resolved_folio"],
                "page_status": page_result["page_status"],
                "counts": page_result["counts"],
            }

            for row in page_result["entries"]:
                pcls = row["diff_classification"]["primary_class"]
                if pcls == "SUBSTANTIVE_DIVERGE":
                    diverge_rows.append({
                        "pdf_page": pg,
                        "folio": page_result["resolved_folio"],
                        "v1_position": row["v1_position"],
                        "teacher_record_id": row["teacher_record_id"],
                        "teacher_source_line_no": row["teacher_source_line_no"],
                        "teacher_raw_line": row["teacher_raw_line"],
                        "v1_H": row["v1_H"],
                        "teacher_H": row["teacher_H"],
                        "v1_M": row["v1_M"],
                        "teacher_M": ", ".join(
                            r["romanization_raw"] for r in (row["teacher_readings"] or []) if r["romanization_raw"]
                        ),
                        "secondary_flags": row["diff_classification"]["secondary_flags"],
                        "marker_locked_fields": row["diff_classification"]["marker_locked_fields"],
                        "hanzi_comparison": row["diff_classification"]["hanzi_comparison"],
                        "romanization_comparison": row["diff_classification"]["romanization_comparison"],
                        "visual_crop_spec": row["visual_crop_spec"],
                        "verdict_status": "OPEN",
                    })
                elif pcls in ("CONVENTION_DIFF", "FORMAT_NOISE_ONLY"):
                    deferred_rows.append({
                        "pdf_page": pg,
                        "folio": page_result["resolved_folio"],
                        "v1_position": row["v1_position"],
                        "primary_class": pcls,
                        "route_channel": row["diff_classification"]["route_channel"],
                        "teacher_record_id": row["teacher_record_id"],
                        "teacher_source_line_no": row["teacher_source_line_no"],
                        "teacher_raw_line": row["teacher_raw_line"],
                        "v1_H": row["v1_H"],
                        "teacher_H": row["teacher_H"],
                        "v1_M": row["v1_M"],
                        "teacher_M": ", ".join(
                            r["romanization_raw"] for r in (row["teacher_readings"] or []) if r["romanization_raw"]
                        ),
                        "hanzi_comparison": row["diff_classification"]["hanzi_comparison"],
                        "romanization_comparison": row["diff_classification"]["romanization_comparison"],
                    })

        diverge_path = out_dir / "diverge_ledger_pilot.jsonl"
        diverge_bytes = (
            ("\n".join(json.dumps(r, ensure_ascii=False) for r in diverge_rows) + "\n")
            if diverge_rows else ""
        ).encode("utf-8")
        diverge_sha = atomic_write_bytes(diverge_path, diverge_bytes)

        deferred_path = out_dir / "deferred_convention_pilot.jsonl"
        deferred_bytes = (
            ("\n".join(json.dumps(r, ensure_ascii=False) for r in deferred_rows) + "\n")
            if deferred_rows else ""
        ).encode("utf-8")
        deferred_sha = atomic_write_bytes(deferred_path, deferred_bytes)

        checkpoint = {
            "stage": "STAGE_2_PILOT_ALIGN",
            "status": "COMPLETED",
            "completed_utc": datetime.now(timezone.utc).isoformat(),
            "pilot_pages": pages,
            "teacher_snapshot_sha256": manifest["snapshot_jsonl_sha256"],
            "teacher_ust_source_sha256": manifest["source_sha256"],
            "pages": page_receipts,
            "ledgers": {
                "diverge_ledger_pilot.jsonl": {
                    "count": len(diverge_rows),
                    "sha256": diverge_sha,
                },
                "deferred_convention_pilot.jsonl": {
                    "count": len(deferred_rows),
                    "sha256": deferred_sha,
                },
            },
        }
        ckpt_path = out_dir / "checkpoint_stage2_pilot.json"
        atomic_write_bytes(
            ckpt_path,
            (json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
        )
        return checkpoint


def main() -> int:
    parser = argparse.ArgumentParser(description="DHS v2 教师锚定对齐器（≤2 页隔离试点）")
    parser.add_argument("--pages", default="45,30", help="逗号分隔 PDF 页码（硬上限 ≤2 页）")
    parser.add_argument("--snapshot-dir", type=Path, default=DEFAULT_SNAPSHOT_DIR, help="教师快照目录")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR, help="试点输出隔离目录")
    args = parser.parse_args()

    try:
        pages = [int(x.strip()) for x in args.pages.split(",") if x.strip()]
    except ValueError:
        print("[ALIGNER_V2 FAIL] --pages 必须为逗号分隔的整数", file=sys.stderr)
        return 2

    try:
        ckpt = run_pilot(
            pages=pages,
            snapshot_dir=args.snapshot_dir.resolve(),
            out_dir=args.out_dir.resolve(),
        )
    except ValueError as exc:
        print(f"[ALIGNER_V2 CONTRACT_ERROR] {exc}", file=sys.stderr)
        return 2
    except Exception as exc:
        print(f"[ALIGNER_V2 FAIL] {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1

    print("[ALIGNER_V2 PASS] 试点对齐完成（全部写入隔离目录）：")
    for pkey, info in ckpt["pages"].items():
        print(
            f"  p{pkey} (folio {info['resolved_folio']}): status={info['page_status']} | "
            f"classes={json.dumps(info['counts']['by_primary_class'], ensure_ascii=False)}"
        )
    print(f"  diverge_ledger_pilot.jsonl      : {ckpt['ledgers']['diverge_ledger_pilot.jsonl']['count']} 条")
    print(f"  deferred_convention_pilot.jsonl : {ckpt['ledgers']['deferred_convention_pilot.jsonl']['count']} 条")
    return 0


if __name__ == "__main__":
    sys.exit(main())
