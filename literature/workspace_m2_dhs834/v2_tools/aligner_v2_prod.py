#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS 管线 v2 生产版 — Stage 2 全书 1,103 页零 token 机械预对账引擎 (aligner_v2_prod.py)
======================================================================================
严格遵守用户 2026-12-01 D1–D8 拍板与全部 RSI / 图字战役工程防线：
  - D1: v1 存量资产绝对只读冻结，产出隔离于 v2_corpus/（含 V2_MANIFEST.json 与 SHA 血缘链）。
  - D2: 继承存量 v1 L/R，按 3 条机检白名单定量标记高危 L/R 队列：
        (1) LR1: L/R 含 [疑:]/[残]/[空]/[未答] 或为空（含 p1014 列位偏移）；
        (2) LR2: 旧 ADK 判为「两皆误」的 R/source_R 栏（细分是否已有 ADK ink 裁定值）；
        (3) LR3: Stage 2 发生行数增删、结构失配或并页联合切分的条目。
  - D3: 双轨字段物理并存（diplomatic_manuscript + teacher_normalized），零静默改写。
  - D4（用户修订口径）:
        - 教师版已覆盖且对齐成功的 H/M/IPA → 直接采用教师版（ADOPTED_TEACHER_PER_D4），
          免逐条 zoom 8 开图，同时完整保留 v1 原值与逐码点差异分类以供审计；
        - 教师版未覆盖部分（开头 11 页补编、教师漏收条目、结构失配行、高危 L/R）→
          进入定向核图队列（zoom 8 + 对照卡片终裁 + 5% 随机抽检）。
  - D5: 加载旧 ADK 9,065 条已判记录作第三证人交叉比对；生成 V2_MIGRATION_RECEIPT.json
        正式豁免剩余 737 缺回执页（17,749 未判项）。
  - D6: 自动识别非规范 8 代码调标，原样隔离至 legacy_tone_marks_raw 并登记队列，零修改 v1。
  - D8: 严格消费已冻结权威映射表 folio_pdf_map_v2.json（支持 733/734 与 922/923 并页联合切分，
        并将误入 v1 清册的 Part 2 现代英文目录页 p0400 准确路由为 NON_LEX_V2_EXCLUDED）。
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

TOOLS_DIR = Path(__file__).resolve().parent
M2_DIR = TOOLS_DIR.parent
WORKSPACE_ROOT = M2_DIR.parent.parent
V2_CORPUS_DIR = M2_DIR / "v2_corpus"
LOCK_FILE_NAME = ".v2_corpus.lock"

MAX_RETRIES = 2

# 复用原型已验证的字符级/修饰符敏感比对器核心（不引入任何 soup() 过滤）
sys.path.insert(0, str(M2_DIR / "v2_prototype"))
from aligner_v2 import (  # noqa: E402
    ROUTE_BY_CLASS,
    SingleWriterLock,
    _anchor_score,
    _dp_monotonic_align,
    atomic_write_bytes,
    classify_entry,
    compare_hanzi,
    compare_romanization,
    load_verified_teacher_snapshot,
    strip_format_layer,
)

# 权威 8 代码白名单（与 architect_gatekeeper.py / 现行封存体例一致）
CANONICAL_TONE_CODES = {
    "T00 (無標號)",
    "T01 (升斜)",
    "T02 (降斜)",
    "T03 (尖頂帽)",
    "T04 (凹角)",
    "T05 (平橫)",
    "T06/T07 (交叉入聲號)",
    "T99 (污損難辨)",
}

UNCERTAIN_TOKENS = ("[疑:", "[残]", "[空]", "〔空〕", "〔残〕", "[未答]", "〔未答〕", "〔疑:")

# ── 官话栏结构性弃写断层（依据 v2_corpus/R_COLUMN_CUTOFF_EVIDENCE.json：吴洁论文 p027/p182 双证
#    + 手稿第 421/422 叶及 3 个溢笔样本页验证，用户 2026-12-01 确认）──
R_CUTOFF_FOLIO = 421            # 421 叶上半页仍填 R，下半页起弃写
# 纯占位符（v1 明确记录“空白/未答”）在断层后与真空同等对待（自动结案）；
# [残]/[疑:...] 类（v1 见到过墨迹但辨不清）在断层后按溢笔/污渍改挂审计。
R_PLACEHOLDER_VALS = {"[空]", "〔空〕", "[未答]", "〔未答〕"}


def atomic_write_json(path: Path, obj: Any) -> str:
    data = (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    return atomic_write_bytes(path, data)


def atomic_write_jsonl(path: Path, rows: List[Dict[str, Any]]) -> str:
    lines = [json.dumps(r, ensure_ascii=False) for r in rows]
    data = ("\n".join(lines) + ("\n" if lines else "")).encode("utf-8")
    return atomic_write_bytes(path, data)


def load_verified_folio_map(map_path: Path, expected_teacher_sha: str) -> Tuple[Dict[str, Any], str]:
    if not map_path.exists():
        raise ValueError(f"缺少权威叶码映射表: {map_path}")
    raw = map_path.read_bytes()
    map_sha = hashlib.sha256(raw).hexdigest()
    doc = json.loads(raw.decode("utf-8"))
    if not doc.get("immutable"):
        raise ValueError("folio_pdf_map_v2.json 未声明 immutable=true")
    if doc.get("total_pdf_pages") != 1140:
        raise ValueError(f"映射表页数异常: {doc.get('total_pdf_pages')}")
    if (doc.get("provenance") or {}).get("teacher_snapshot_sha256") != expected_teacher_sha:
        raise ValueError("folio_pdf_map_v2.json 绑定的教师快照 SHA-256 与当前快照不一致")
    return doc, map_sha


def load_adk_ledger(adk_path: Path) -> Tuple[Dict[str, Any], str, Dict[Tuple[int, int], List[Dict[str, Any]]]]:
    raw = adk_path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    doc = json.loads(raw.decode("utf-8"))
    by_page_pos: Dict[Tuple[int, int], List[Dict[str, Any]]] = defaultdict(list)
    for r in doc.get("rows") or []:
        p = int(r["page"])
        pos = int(r["position"])
        by_page_pos[(p, pos)].append(r)
    return doc, sha, dict(by_page_pos)


def inspect_tone_marks(v1_entry: Dict[str, Any]) -> Tuple[bool, Optional[Dict[str, Any]]]:
    """检查单条目的 tone_marks_M / tone_marks_R 是否严格合规；不合规则原样隔离留存。"""
    issues: List[Dict[str, Any]] = []
    for field in ("tone_marks_M", "tone_marks_R"):
        val = v1_entry.get(field)
        if val is None:
            continue
        if not isinstance(val, list):
            issues.append({"field": field, "issue": "NON_LIST_VALUE", "raw": val})
            continue
        for idx, item in enumerate(val):
            if not isinstance(item, str) or item not in CANONICAL_TONE_CODES:
                issues.append({"field": field, "index": idx, "issue": "NON_CANONICAL_CODE", "raw": item})
    if not issues:
        return False, None
    return True, {
        "tone_marks_M_raw": v1_entry.get("tone_marks_M"),
        "tone_marks_R_raw": v1_entry.get("tone_marks_R"),
        "issues": issues,
    }


def evaluate_adk_third_witness(
    adk_rows: List[Dict[str, Any]],
    teacher_rec: Optional[Dict[str, Any]],
) -> Dict[str, Any]:
    """将旧 ADK 已判记录作为第三证人与教师快照交叉比对（仅只读观察，不回写）。"""
    if not adk_rows:
        return {"has_adk": False, "m_records": [], "r_records": [], "m_cross_status": "NONE", "r_both_wrong": False, "r_both_wrong_has_ink": False}

    m_records = []
    r_records = []
    m_statuses = []
    r_both_wrong = False
    r_both_wrong_has_ink = False

    for r in adk_rows:
        field = r.get("field") or ""
        verdict = r.get("verdict") or ""
        ink = (r.get("ink") or "").strip()
        rec_summary = {
            "field": field,
            "kind": r.get("kind"),
            "verdict": verdict,
            "v1": r.get("v1"),
            "rr": r.get("rr"),
            "ink": ink,
            "note": r.get("note", ""),
        }
        if field in ("M", "source_M"):
            status = "NO_TEACHER_TARGET"
            if teacher_rec is not None:
                if verdict == "墨迹不明":
                    status = "ADK_BLURRY_FOLLOW_TEACHER"
                else:
                    # 取 ADK 判定的有效值（两皆误取 ink，重读对取 rr/ink，V1对取 v1/ink）
                    adk_val = ink or (r.get("rr") if verdict == "重读对" else r.get("v1")) or ""
                    cmp_res = compare_romanization(adk_val, teacher_rec.get("readings") or [], teacher_rec.get("markers"))
                    if cmp_res["status"] in ("EXACT", "FORMAT_NOISE_ONLY", "CONVENTION_DIFF"):
                        status = "DOUBLE_CORROBORATED_BY_LEGACY_ADK"
                    elif cmp_res["status"] == "MARKER_LOCKED_STAR_SQ":
                        status = "TEACHER_MARKER_LOCKED"
                    else:
                        status = "DIVERGE_LEGACY_ADK_CONFLICT"
            rec_summary["cross_status"] = status
            m_statuses.append(status)
            m_records.append(rec_summary)
        elif field in ("R", "source_R"):
            if verdict == "两皆误":
                r_both_wrong = True
                if ink and ink not in ("[空]", "[残]", "[未答]"):
                    r_both_wrong_has_ink = True
            r_records.append(rec_summary)

    if "DIVERGE_LEGACY_ADK_CONFLICT" in m_statuses:
        m_cross = "DIVERGE_LEGACY_ADK_CONFLICT"
    elif "DOUBLE_CORROBORATED_BY_LEGACY_ADK" in m_statuses:
        m_cross = "DOUBLE_CORROBORATED_BY_LEGACY_ADK"
    elif "ADK_BLURRY_FOLLOW_TEACHER" in m_statuses:
        m_cross = "ADK_BLURRY_FOLLOW_TEACHER"
    elif m_statuses:
        m_cross = m_statuses[0]
    else:
        m_cross = "R_ONLY_ADK"

    return {
        "has_adk": True,
        "m_records": m_records,
        "r_records": r_records,
        "m_cross_status": m_cross,
        "r_both_wrong": r_both_wrong,
        "r_both_wrong_has_ink": r_both_wrong_has_ink,
    }


def evaluate_lr_high_risk(
    v1_entry: Dict[str, Any],
    adk_eval: Dict[str, Any],
    structural_affected: bool,
    page_anomalies: List[str],
    is_4col_main: bool,
    folio: Optional[int] = None,
) -> Tuple[bool, List[str], Dict[str, Any]]:
    """
    严格按用户批准的 3 条机检白名单判定 L/R 高危项，并叠加官话栏结构断层规则
    （R_COLUMN_CUTOFF_FOLIO，证据见 v2_corpus/R_COLUMN_CUTOFF_EVIDENCE.json）：
      LR1: source_L 或 source_R 含 [疑:]/[残]/[空]/[未答] 或为空（含列位偏移页 p1014）
           —— 其中 folio > 421 的空 R 按弃写断层自动结案（BLANK_BY_DESIGN），不计高危；
              folio == 421 的空 R 入边界定界（BOUNDARY_VERIFY）；
      LR2: 旧 ADK 判为「两皆误」的 R/source_R 栏（仅断层前区域有效——断层后无官话可判）
      LR3: Stage 2 发生行数增删、并页联合切分或结构失配
    返回 (is_high_risk, reasons, r_overflow_info)；r_overflow_info 非空表示
    断层后 v1 填了 R 但按结构证据改挂为溢笔候选（值保留于照录层，active R 置空）。
    """
    if not is_4col_main:
        return False, [], None
    reasons: List[str] = []
    sl = (v1_entry.get("source_L") or "").strip()
    sr = (v1_entry.get("source_R") or "").strip()
    r_overflow_info: Optional[Dict[str, Any]] = None

    if "V1_COLUMN_SHIFT_L_H_M_R" in page_anomalies:
        reasons.append("LR1_V1_COLUMN_SHIFT")
    else:
        if not sl or any(tok in sl for tok in UNCERTAIN_TOKENS):
            reasons.append("LR1_L_UNCERTAIN_OR_EMPTY")
        sr_placeholder = sr in R_PLACEHOLDER_VALS
        sr_suspicious = (not sr) or sr_placeholder or any(tok in sr for tok in UNCERTAIN_TOKENS)
        if sr_suspicious and folio is not None:
            if folio > R_CUTOFF_FOLIO:
                # 弃写断层：真空/纯占位符自动结案；[残]/[疑:] 类按溢笔/污渍改挂审计
                if sr and not sr_placeholder:
                    r_overflow_info = {
                        "v1_R_original": sr,
                        "relabel": "R_RELABELED_OVERFLOW_CANDIDATE",
                        "evidence": "v2_corpus/R_COLUMN_CUTOFF_EVIDENCE.json",
                    }
            elif folio == R_CUTOFF_FOLIO:
                reasons.append("LR1_R_BOUNDARY_FOLIO421_VERIFY")
            else:
                reasons.append("LR1_R_UNCERTAIN_OR_EMPTY")
        elif sr_suspicious:
            reasons.append("LR1_R_UNCERTAIN_OR_EMPTY")
        elif sr and folio is not None and folio > R_CUTOFF_FOLIO:
            # 断层后 v1 填了 R：按结构证据改挂为溢笔候选（西语行内释义 / 闽南又读溢笔 / 污渍）
            r_overflow_info = {
                "v1_R_original": sr,
                "relabel": "R_RELABELED_OVERFLOW_CANDIDATE",
                "evidence": "v2_corpus/R_COLUMN_CUTOFF_EVIDENCE.json",
            }

    if adk_eval.get("r_both_wrong") and folio is not None and folio <= R_CUTOFF_FOLIO:
        if adk_eval.get("r_both_wrong_has_ink"):
            reasons.append("LR2_ADK_R_BOTH_WRONG_HAS_INK")
        else:
            reasons.append("LR2_ADK_R_BOTH_WRONG_NO_INK")

    if structural_affected:
        reasons.append("LR3_STRUCTURAL_ALIGNMENT_AFFECTED")

    return bool(reasons), reasons, r_overflow_info


def compute_merged_section_splits(
    m2_dir: Path,
    folio_map: Dict[str, Any],
    teacher_by_folio: Dict[int, List[Dict[str, Any]]],
) -> Dict[int, List[Dict[str, Any]]]:
    """
    对 UST.md 中 2 处漏印叶号并页（733/734 -> p0767+p0768；922/923 -> p0960+p0961），
    执行联合单调切分，避免两页重复抢占同一教师条目池。
    返回 {pdf_page: sliced_teacher_recs}。
    """
    merged_groups = [
        (733, [767, 768]),
        (922, [960, 961]),
    ]
    sliced: Dict[int, List[Dict[str, Any]]] = {}
    for parent_folio, pdf_pair in merged_groups:
        t_recs = teacher_by_folio.get(parent_folio) or []
        p_first, p_second = pdf_pair
        e1 = json.loads((m2_dir / f"blind_read_p{p_first:04d}.json").read_text("utf-8")).get("entries") or []
        e2 = json.loads((m2_dir / f"blind_read_p{p_second:04d}.json").read_text("utf-8")).get("entries") or []
        # 将两页 v1 条目拼成单调序列与合并教师池对齐，再按第一页覆盖到的最大教师下标切分
        combined = [(0, e) for e in e1] + [(1, e) for e in e2]
        dp_pairs = _dp_monotonic_align([e for _, e in combined], t_recs)
        max_t_for_first = -1
        for vi, ti in dp_pairs:
            if vi is not None and ti is not None and combined[vi][0] == 0:
                if ti > max_t_for_first:
                    max_t_for_first = ti
        split_idx = max_t_for_first + 1 if max_t_for_first >= 0 else min(len(e1), len(t_recs))
        sliced[p_first] = t_recs[:split_idx]
        sliced[p_second] = t_recs[split_idx:]
    return sliced


def make_teacher_normalized_obj(tr: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    if tr is None:
        return None
    ipa_parts = [r.get("ipa_raw", "") for r in (tr.get("readings") or []) if r.get("ipa_raw")]
    return {
        "record_id": tr["record_id"],
        "raw_section_folio": tr["raw_section_folio"],
        "effective_folio": tr["effective_folio"],
        "source_line_no": tr["source_line_no"],
        "raw_line": tr["raw_line"],
        "H": tr["hanzi_raw"],
        "romanization_primary": tr["romanization_primary"],
        "romanization_joined": tr["romanization_joined"],
        "ipa_joined": ", ".join(ipa_parts),
        "readings": tr["readings"],
        "trailing_raw": tr.get("trailing_raw", ""),
        "markers": tr["markers"],
    }


def align_single_page(
    pdf_page: int,
    map_entry: Dict[str, Any],
    m2_dir: Path,
    t_manifest: Dict[str, Any],
    teacher_by_folio: Dict[int, List[Dict[str, Any]]],
    merged_slices: Dict[int, List[Dict[str, Any]]],
    adk_by_page_pos: Dict[Tuple[int, int], List[Dict[str, Any]]],
    folio_map_sha: str,
) -> Tuple[Dict[str, Any], Dict[str, List[Dict[str, Any]]]]:
    pkey = f"{pdf_page:04d}"
    v1_path = m2_dir / f"blind_read_p{pkey}.json"
    v1_bytes = v1_path.read_bytes()
    v1_sha256 = hashlib.sha256(v1_bytes).hexdigest()
    v1_doc = json.loads(v1_bytes.decode("utf-8"))
    v1_entries = v1_doc.get("entries") or []

    # 位置类型与唯一性硬校验（防御 RSI 封存驱动器故障）
    if any(type(e.get("position")) is not int or e["position"] <= 0 for e in v1_entries):
        raise ValueError(f"p{pkey} 含非法非正整数 position")
    if len({e["position"] for e in v1_entries}) != len(v1_entries):
        raise ValueError(f"p{pkey} 含重复 position")

    page_class = map_entry["page_class"]
    folio = map_entry["resolved_folio"]
    teacher_lookup_folio = map_entry["teacher_lookup_folio"]
    page_anomalies = list(map_entry.get("anomalies") or [])
    is_merged = bool(map_entry.get("teacher_merged_section"))
    is_col_shift = "V1_COLUMN_SHIFT_L_H_M_R" in page_anomalies

    queues: Dict[str, List[Dict[str, Any]]] = {
        "structural": [],
        "lr_high_risk": [],
        "uncovered_pages": [],
        "uncovered_entries": [],
        "adk_conflicts": [],
        "deferred_convention": [],
        "dirty_tone_legacy": [],
        "r_overflow": [],
        "r_boundary_421": [],
    }

    now_utc = datetime.now(timezone.utc).isoformat()
    aligned_rows: List[Dict[str, Any]] = []
    attempts_used = 1
    alignment_method = "UNALIGNED"
    page_status = "UNKNOWN"
    teacher_recs: Optional[List[Dict[str, Any]]] = None

    # ── 分支 0：Part 2 现代英文目录页 p0400（误入 v1 清册，v2 显式排除）
    if page_class == "MODERN_TOC_IN_V1_MANIFEST":
        alignment_method = "MODERN_TOC_V2_EXCLUDED"
        page_status = "NON_LEX_V2_EXCLUDED"
        for e in v1_entries:
            is_dirty_tone, legacy_tone = inspect_tone_marks(e)
            aligned_rows.append({
                "v1_page": pdf_page,
                "v1_position": e["position"],
                "diplomatic_manuscript": {
                    "v1_L": e.get("source_L", ""),
                    "v1_H": e.get("source_H", ""),
                    "v1_M": e.get("source_M", ""),
                    "v1_R": e.get("source_R", ""),
                    "v1_tone_marks_M": e.get("tone_marks_M", []),
                    "v1_tone_marks_R": e.get("tone_marks_R", []),
                },
                "teacher_normalized": None,
                "active_v2_fields": None,
                "hm_resolution_status": "NON_LEX_EXCLUDED",
                "lr_provenance": "NON_LEX_EXCLUDED",
                "lr_high_risk": False,
                "lr_high_risk_reasons": [],
                "legacy_tone_marks_raw": legacy_tone,
                "legacy_adk_third_witness": {"has_adk": False, "m_cross_status": "NONE"},
                "alignment_method": alignment_method,
                "diff_classification": {
                    "primary_class": "TEACHER_UNCOVERED_PAGE",
                    "route_channel": "NON_LEX_V2_EXCLUDED",
                    "secondary_flags": ["MODERN_TOC_MISCLASSIFIED_IN_V1"],
                    "marker_locked_fields": [],
                    "hanzi_comparison": None,
                    "romanization_comparison": None,
                },
                "visual_verify_required": False,
            })

    # ── 分支 1：18 世纪无汉字双栏补编（folio 1–11, PDF 0030–0040）
    elif page_class == "SUPPLEMENT_2COL_NO_HANZI":
        alignment_method = "TEACHER_UNCOVERED_SUPPLEMENT_ROUTE"
        page_status = "TEACHER_UNCOVERED_FALLBACK"
        for e in v1_entries:
            pos = e["position"]
            adk_eval = evaluate_adk_third_witness(adk_by_page_pos.get((pdf_page, pos), []), None)
            is_dirty_tone, legacy_tone = inspect_tone_marks(e)
            if is_dirty_tone:
                queues["dirty_tone_legacy"].append({
                    "pdf_page": pdf_page, "folio": folio, "position": pos,
                    "legacy_tone_marks_raw": legacy_tone,
                })
            row = {
                "v1_page": pdf_page,
                "v1_position": pos,
                "diplomatic_manuscript": {
                    "v1_L": e.get("source_L", ""),
                    "v1_H": e.get("source_H", ""),
                    "v1_M": e.get("source_M", ""),
                    "v1_R": e.get("source_R", ""),
                    "v1_tone_marks_M": e.get("tone_marks_M", []),
                    "v1_tone_marks_R": e.get("tone_marks_R", []),
                },
                "teacher_normalized": None,
                "active_v2_fields": {
                    "L": e.get("source_L", ""),
                    "H": "",
                    "M": e.get("source_M", ""),
                    "R": "",
                    "adoption_policy": "FALLBACK_VISUAL_READ_PENDING",
                },
                "hm_resolution_status": "TEACHER_UNCOVERED_PENDING_VISUAL",
                "lr_provenance": "INHERITED_FROM_V1_BLIND_READ",
                "lr_high_risk": False,
                "lr_high_risk_reasons": [],
                "legacy_tone_marks_raw": legacy_tone,
                "legacy_adk_third_witness": adk_eval,
                "alignment_method": alignment_method,
                "diff_classification": {
                    "primary_class": "TEACHER_UNCOVERED_PAGE",
                    "route_channel": ROUTE_BY_CLASS["TEACHER_UNCOVERED_PAGE"],
                    "secondary_flags": [f"LAYOUT_{v1_doc.get('layout_mode', 'UNKNOWN')}"],
                    "marker_locked_fields": [],
                    "hanzi_comparison": None,
                    "romanization_comparison": None,
                },
                "visual_verify_required": True,
                "visual_verify_reasons": ["TEACHER_UNCOVERED_SUPPLEMENT_PAGE"],
            }
            aligned_rows.append(row)
            queues["uncovered_pages"].append({
                "pdf_page": pdf_page, "folio": folio, "position": pos,
                "v1_L": e.get("source_L", ""), "v1_M": e.get("source_M", ""),
                "has_legacy_adk": adk_eval["has_adk"],
            })

    # ── 分支 2：正编 1,091 页（folio 12–1102，全部受教师快照覆盖）
    else:
        if is_merged:
            teacher_recs = merged_slices[pdf_page]
        else:
            teacher_recs = teacher_by_folio.get(teacher_lookup_folio) or []

        pairs: List[Tuple[Optional[int], Optional[int]]] = []
        structural_page_flag = is_merged or is_col_shift

        # p1014 列位右移特殊保护：禁止按错位列做自动 1:1，标为结构待核（仍附上对应教师 21 条以便核图恢复 L/R）
        if is_col_shift:
            attempts_used = 2
            alignment_method = "V1_COLUMN_SHIFT_STRUCTURAL_HOLD"
            structural_page_flag = True
            # 若条目数相等，按位置保留教师对照供核图修复 L/R，同时整页标 STRUCTURAL_ALIGN_TODO
            if len(v1_entries) == len(teacher_recs):
                pairs = [(i, i) for i in range(len(v1_entries))]
            else:
                pairs = []
        else:
            # Attempt 1: 1:1 位置精确锚定
            attempts_used = 1
            if len(v1_entries) == len(teacher_recs) and len(v1_entries) > 0:
                avg_score = sum(_anchor_score(v, t) for v, t in zip(v1_entries, teacher_recs)) / len(v1_entries)
                if avg_score >= 1.5:
                    pairs = [(i, i) for i in range(len(v1_entries))]
                    alignment_method = (
                        f"ATTEMPT_1_MERGED_SPLIT_1TO1 (avg_anchor={avg_score:.2f})"
                        if is_merged
                        else f"ATTEMPT_1_EXACT_POS_1TO1 (avg_anchor={avg_score:.2f})"
                    )

            # Attempt 2 (MAX_RETRIES = 2 硬上限): 受限单调 DP 序列对齐
            if not pairs and attempts_used < MAX_RETRIES:
                attempts_used += 1
                dp_pairs = _dp_monotonic_align(v1_entries, teacher_recs)
                matched_cnt = sum(1 for vi, ti in dp_pairs if vi is not None and ti is not None)
                avg_matched = (
                    sum(_anchor_score(v1_entries[vi], teacher_recs[ti]) for vi, ti in dp_pairs if vi is not None and ti is not None) / matched_cnt
                    if matched_cnt > 0
                    else 0.0
                )
                if matched_cnt > 0 and avg_matched >= 1.0:
                    pairs = dp_pairs
                    alignment_method = f"ATTEMPT_2_MONOTONIC_DP (matched={matched_cnt}/{len(v1_entries)}v1,{len(teacher_recs)}t, avg={avg_matched:.2f})"
                    if any(vi is None or ti is None for vi, ti in dp_pairs):
                        structural_page_flag = True
                else:
                    pairs = []
                    alignment_method = f"RETRY_EXHAUSTED_MAX_{MAX_RETRIES} (matched={matched_cnt}, avg={avg_matched:.2f})"
                    structural_page_flag = True

        if not pairs:
            # 重试耗尽熔断，整页落盘 STRUCTURAL_ALIGN_TODO
            page_status = "STRUCTURAL_ALIGN_TODO"
            for e in v1_entries:
                pos = e["position"]
                adk_eval = evaluate_adk_third_witness(adk_by_page_pos.get((pdf_page, pos), []), None)
                is_dirty_tone, legacy_tone = inspect_tone_marks(e)
                if is_dirty_tone:
                    queues["dirty_tone_legacy"].append({
                        "pdf_page": pdf_page, "folio": folio, "position": pos,
                        "legacy_tone_marks_raw": legacy_tone,
                    })
                lr_hr, lr_reasons, r_ovf = evaluate_lr_high_risk(e, adk_eval, True, page_anomalies, True, folio)
                if r_ovf is not None:
                    queues["r_overflow"].append({
                        "pdf_page": pdf_page, "folio": folio, "position": pos,
                        "v1_R_original": r_ovf["v1_R_original"],
                        "teacher_H": None, "teacher_M": None,
                        "evidence": r_ovf["evidence"],
                    })
                row = {
                    "v1_page": pdf_page,
                    "v1_position": pos,
                    "diplomatic_manuscript": {
                        "v1_L": e.get("source_L", ""),
                        "v1_H": e.get("source_H", ""),
                        "v1_M": e.get("source_M", ""),
                        "v1_R": e.get("source_R", ""),
                        "v1_tone_marks_M": e.get("tone_marks_M", []),
                        "v1_tone_marks_R": e.get("tone_marks_R", []),
                    },
                    "teacher_normalized": None,
                    "active_v2_fields": None,
                    "hm_resolution_status": "STRUCTURAL_ALIGN_PENDING",
                    "lr_provenance": "INHERITED_FROM_V1_BLIND_READ",
                    "r_relabel": r_ovf,
                    "lr_high_risk": lr_hr,
                    "lr_high_risk_reasons": lr_reasons,
                    "legacy_tone_marks_raw": legacy_tone,
                    "legacy_adk_third_witness": adk_eval,
                    "alignment_method": alignment_method,
                    "diff_classification": {
                        "primary_class": "COUNT_OR_BOUNDARY_MISMATCH",
                        "route_channel": ROUTE_BY_CLASS["COUNT_OR_BOUNDARY_MISMATCH"],
                        "secondary_flags": ["MAX_RETRIES_EXHAUSTED"],
                        "marker_locked_fields": [],
                        "hanzi_comparison": None,
                        "romanization_comparison": None,
                    },
                    "visual_verify_required": True,
                    "visual_verify_reasons": ["STRUCTURAL_ALIGN_TODO"] + lr_reasons,
                }
                aligned_rows.append(row)
                queues["structural"].append({
                    "pdf_page": pdf_page, "folio": folio, "v1_position": pos,
                    "kind": "PAGE_RETRY_EXHAUSTED",
                    "v1_H": e.get("source_H", ""), "v1_M": e.get("source_M", ""),
                    "teacher_record_id": None, "teacher_raw_line": None,
                })
                if lr_hr:
                    queues["lr_high_risk"].append({
                        "pdf_page": pdf_page, "folio": folio, "position": pos,
                        "reasons": lr_reasons, "v1_L": e.get("source_L", ""), "v1_R": e.get("source_R", ""),
                    })
        else:
            has_structural_issue = is_col_shift
            for vi, ti in pairs:
                if vi is not None and ti is not None:
                    e = v1_entries[vi]
                    tr = teacher_recs[ti]
                    pos = e["position"]
                    h_cmp = compare_hanzi(e.get("source_H", ""), tr["hanzi_raw"], tr["markers"])
                    m_cmp = compare_romanization(e.get("source_M", ""), tr["readings"], tr["markers"])
                    cls = classify_entry(h_cmp, m_cmp, tr)
                    if is_col_shift:
                        cls["secondary_flags"] = sorted(set(cls["secondary_flags"] + ["V1_COLUMN_SHIFT_L_H_M_R"]))
                    adk_eval = evaluate_adk_third_witness(adk_by_page_pos.get((pdf_page, pos), []), tr)
                    is_dirty_tone, legacy_tone = inspect_tone_marks(e)
                    if is_dirty_tone:
                        queues["dirty_tone_legacy"].append({
                            "pdf_page": pdf_page, "folio": folio, "position": pos,
                            "legacy_tone_marks_raw": legacy_tone,
                        })

                    # LR3 判定：若本页发生增删行、并页或列位偏移，则条目受结构波动影响；
                    # LR1_R 叠加官话栏弃写断层规则（folio>421 空R自动结案 / ==421 边界定界 / 溢笔改挂）
                    lr_hr, lr_reasons, r_ovf = evaluate_lr_high_risk(e, adk_eval, structural_page_flag, page_anomalies, True, folio)
                    t_norm = make_teacher_normalized_obj(tr)

                    # 用户 D4 拍板口径：教师版已覆盖的 H/M/IPA 直接以教师版为准（保留 v1 原值）
                    vis_reasons: List[str] = []
                    if is_col_shift:
                        vis_reasons.append("V1_COLUMN_SHIFT_LR_RECOVERY")
                    if lr_hr:
                        vis_reasons.extend(lr_reasons)

                    active_R = e.get("source_R", "")
                    lr_prov = "INHERITED_FROM_V1_BLIND_READ"
                    if r_ovf is not None:
                        active_R = ""
                        lr_prov = "V1_R_RELABELED_OVERFLOW_CANDIDATE"
                        queues["r_overflow"].append({
                            "pdf_page": pdf_page, "folio": folio, "position": pos,
                            "v1_R_original": r_ovf["v1_R_original"],
                            "teacher_H": tr["hanzi_raw"], "teacher_M": tr["romanization_joined"],
                            "evidence": r_ovf["evidence"],
                        })
                    if any(r == "LR1_R_BOUNDARY_FOLIO421_VERIFY" for r in lr_reasons):
                        queues["r_boundary_421"].append({
                            "pdf_page": pdf_page, "folio": folio, "position": pos,
                            "v1_L": e.get("source_L", ""), "v1_R": e.get("source_R", ""),
                        })

                    row = {
                        "v1_page": pdf_page,
                        "v1_position": pos,
                        "diplomatic_manuscript": {
                            "v1_L": e.get("source_L", ""),
                            "v1_H": e.get("source_H", ""),
                            "v1_M": e.get("source_M", ""),
                            "v1_R": e.get("source_R", ""),
                            "v1_tone_marks_M": e.get("tone_marks_M", []),
                            "v1_tone_marks_R": e.get("tone_marks_R", []),
                        },
                        "teacher_normalized": t_norm,
                        "active_v2_fields": {
                            "L": e.get("source_L", ""),
                            "H": tr["hanzi_raw"],
                            "M": tr["romanization_joined"],
                            "IPA": t_norm["ipa_joined"],
                            "R": active_R,
                            "adoption_policy": "TEACHER_DIRECT_ADOPT_D4",
                        },
                        "hm_resolution_status": "ADOPTED_TEACHER_PER_D4",
                        "lr_provenance": lr_prov,
                        "r_relabel": r_ovf,
                        "lr_high_risk": lr_hr,
                        "lr_high_risk_reasons": lr_reasons,
                        "legacy_tone_marks_raw": legacy_tone,
                        "legacy_adk_third_witness": adk_eval,
                        "alignment_method": alignment_method,
                        "diff_classification": cls,
                        "visual_verify_required": bool(vis_reasons),
                        "visual_verify_reasons": sorted(set(vis_reasons)),
                    }
                    aligned_rows.append(row)

                    if cls["primary_class"] in ("CONVENTION_DIFF", "FORMAT_NOISE_ONLY"):
                        queues["deferred_convention"].append({
                            "pdf_page": pdf_page, "folio": folio, "position": pos,
                            "primary_class": cls["primary_class"],
                            "v1_H": e.get("source_H", ""), "teacher_H": tr["hanzi_raw"],
                            "v1_M": e.get("source_M", ""), "teacher_M": tr["romanization_joined"],
                            "convention_reasons": (m_cmp or {}).get("convention_reasons", []),
                        })
                    if adk_eval["m_cross_status"] == "DIVERGE_LEGACY_ADK_CONFLICT":
                        queues["adk_conflicts"].append({
                            "pdf_page": pdf_page, "folio": folio, "position": pos,
                            "teacher_record_id": tr["record_id"],
                            "teacher_M": tr["romanization_joined"],
                            "adk_m_records": adk_eval["m_records"],
                            "d4_disposition": "TEACHER_ADOPTED_PER_D4_LOGGED_FOR_AUDIT",
                        })
                    if lr_hr:
                        queues["lr_high_risk"].append({
                            "pdf_page": pdf_page, "folio": folio, "position": pos,
                            "reasons": lr_reasons,
                            "v1_L": e.get("source_L", ""), "v1_R": e.get("source_R", ""),
                            "teacher_H": tr["hanzi_raw"], "teacher_M": tr["romanization_joined"],
                            "adk_r_records": adk_eval.get("r_records", []),
                        })

                elif vi is not None and ti is None:
                    # v1 独有行（教师漏收或 v1 拆分多行）
                    has_structural_issue = True
                    e = v1_entries[vi]
                    pos = e["position"]
                    adk_eval = evaluate_adk_third_witness(adk_by_page_pos.get((pdf_page, pos), []), None)
                    is_dirty_tone, legacy_tone = inspect_tone_marks(e)
                    if is_dirty_tone:
                        queues["dirty_tone_legacy"].append({
                            "pdf_page": pdf_page, "folio": folio, "position": pos,
                            "legacy_tone_marks_raw": legacy_tone,
                        })
                    lr_hr, lr_reasons, r_ovf = evaluate_lr_high_risk(e, adk_eval, True, page_anomalies, True, folio)
                    if r_ovf is not None:
                        queues["r_overflow"].append({
                            "pdf_page": pdf_page, "folio": folio, "position": pos,
                            "v1_R_original": r_ovf["v1_R_original"],
                            "teacher_H": None, "teacher_M": None,
                            "evidence": r_ovf["evidence"],
                        })
                    row = {
                        "v1_page": pdf_page,
                        "v1_position": pos,
                        "diplomatic_manuscript": {
                            "v1_L": e.get("source_L", ""),
                            "v1_H": e.get("source_H", ""),
                            "v1_M": e.get("source_M", ""),
                            "v1_R": e.get("source_R", ""),
                            "v1_tone_marks_M": e.get("tone_marks_M", []),
                            "v1_tone_marks_R": e.get("tone_marks_R", []),
                        },
                        "teacher_normalized": None,
                        "active_v2_fields": None,
                        "hm_resolution_status": "TEACHER_UNCOVERED_ENTRY_PENDING_VISUAL",
                        "lr_provenance": "INHERITED_FROM_V1_BLIND_READ",
                        "r_relabel": r_ovf,
                        "lr_high_risk": lr_hr,
                        "lr_high_risk_reasons": lr_reasons,
                        "legacy_tone_marks_raw": legacy_tone,
                        "legacy_adk_third_witness": adk_eval,
                        "alignment_method": alignment_method,
                        "diff_classification": {
                            "primary_class": "TEACHER_UNCOVERED_ENTRY",
                            "route_channel": ROUTE_BY_CLASS["TEACHER_UNCOVERED_ENTRY"],
                            "secondary_flags": ["V1_ONLY_ROW_IN_COVERED_PAGE"],
                            "marker_locked_fields": [],
                            "hanzi_comparison": None,
                            "romanization_comparison": None,
                        },
                        "visual_verify_required": True,
                        "visual_verify_reasons": sorted(set(["TEACHER_UNCOVERED_ENTRY"] + lr_reasons)),
                    }
                    aligned_rows.append(row)
                    queues["uncovered_entries"].append({
                        "pdf_page": pdf_page, "folio": folio, "v1_position": pos,
                        "v1_L": e.get("source_L", ""), "v1_H": e.get("source_H", ""),
                        "v1_M": e.get("source_M", ""), "v1_R": e.get("source_R", ""),
                    })
                    queues["structural"].append({
                        "pdf_page": pdf_page, "folio": folio, "v1_position": pos,
                        "kind": "V1_ONLY_ROW",
                        "v1_H": e.get("source_H", ""), "v1_M": e.get("source_M", ""),
                        "teacher_record_id": None, "teacher_raw_line": None,
                    })
                    if lr_hr:
                        queues["lr_high_risk"].append({
                            "pdf_page": pdf_page, "folio": folio, "position": pos,
                            "reasons": lr_reasons, "v1_L": e.get("source_L", ""), "v1_R": e.get("source_R", ""),
                            "teacher_H": None, "teacher_M": None,
                            "adk_r_records": adk_eval.get("r_records", []),
                        })

                else:
                    # 教师独有行（v1 漏读或合并了行）
                    has_structural_issue = True
                    tr = teacher_recs[ti]
                    t_norm = make_teacher_normalized_obj(tr)
                    row = {
                        "v1_page": pdf_page,
                        "v1_position": None,
                        "diplomatic_manuscript": None,
                        "teacher_normalized": t_norm,
                        "active_v2_fields": {
                            "L": "",
                            "H": tr["hanzi_raw"],
                            "M": tr["romanization_joined"],
                            "IPA": t_norm["ipa_joined"],
                            "R": "",
                            "adoption_policy": "TEACHER_ONLY_ROW_NEEDS_LR_ANCHOR",
                        },
                        "hm_resolution_status": "ADOPTED_TEACHER_PER_D4_MISSING_V1_ROW",
                        "lr_provenance": "MISSING_IN_V1_NEEDS_VISUAL_READ",
                        "lr_high_risk": True,
                        "lr_high_risk_reasons": ["LR3_TEACHER_ONLY_ROW_MISSING_LR"],
                        "legacy_tone_marks_raw": None,
                        "legacy_adk_third_witness": {"has_adk": False, "m_cross_status": "NONE"},
                        "alignment_method": alignment_method,
                        "diff_classification": {
                            "primary_class": "COUNT_OR_BOUNDARY_MISMATCH",
                            "route_channel": ROUTE_BY_CLASS["COUNT_OR_BOUNDARY_MISMATCH"],
                            "secondary_flags": ["TEACHER_ONLY_ROW"],
                            "marker_locked_fields": [],
                            "hanzi_comparison": None,
                            "romanization_comparison": None,
                        },
                        "visual_verify_required": True,
                        "visual_verify_reasons": ["TEACHER_ONLY_ROW_MISSING_LR"],
                    }
                    aligned_rows.append(row)
                    queues["structural"].append({
                        "pdf_page": pdf_page, "folio": folio, "v1_position": None,
                        "kind": "TEACHER_ONLY_ROW",
                        "v1_H": None, "v1_M": None,
                        "teacher_record_id": tr["record_id"],
                        "teacher_source_line_no": tr["source_line_no"],
                        "teacher_raw_line": tr["raw_line"],
                    })
                    queues["lr_high_risk"].append({
                        "pdf_page": pdf_page, "folio": folio, "position": None,
                        "reasons": ["LR3_TEACHER_ONLY_ROW_MISSING_LR"],
                        "v1_L": "", "v1_R": "",
                        "teacher_record_id": tr["record_id"],
                        "teacher_H": tr["hanzi_raw"], "teacher_M": tr["romanization_joined"],
                    })

            if is_col_shift:
                page_status = "STRUCTURAL_ALIGN_TODO"
                queues["structural"].append({
                    "pdf_page": pdf_page, "folio": folio, "v1_position": None,
                    "kind": "V1_COLUMN_SHIFT_FULL_PAGE",
                    "v1_H": "COLUMN_SHIFTED", "v1_M": "COLUMN_SHIFTED",
                    "teacher_record_id": None, "teacher_raw_line": None,
                })
            elif has_structural_issue:
                page_status = "ALIGNED_WITH_STRUCTURAL_DIFF"
            elif any(r["lr_high_risk"] for r in aligned_rows):
                page_status = "ALIGNED_TEACHER_ADOPTED_PENDING_LR"
            else:
                page_status = "ALIGNED_TEACHER_ADOPTED_CLEAN"

    class_counts = Counter(r["diff_classification"]["primary_class"] for r in aligned_rows)
    v1_rows_covered = sum(1 for r in aligned_rows if r["v1_position"] is not None)
    if v1_rows_covered != len(v1_entries):
        raise AssertionError(f"p{pkey} v1 条目守恒破坏: covered={v1_rows_covered} != v1={len(v1_entries)}")
    if sum(class_counts.values()) != len(aligned_rows):
        raise AssertionError(f"p{pkey} 分类守恒破坏")

    page_obj = {
        "schema_version": "dhs_v2_overlay_page_v2.0",
        "generated_utc": now_utc,
        "pdf_page": pdf_page,
        "page_class": page_class,
        "resolved_folio": folio,
        "teacher_lookup_folio": teacher_lookup_folio,
        "teacher_merged_section": is_merged,
        "layout_mode": v1_doc.get("layout_mode", "UNKNOWN"),
        "page_status": page_status,
        "attempts_used": attempts_used,
        "max_retries_limit": MAX_RETRIES,
        "d4_policy": "TEACHER_DIRECT_ADOPT_FOR_COVERED_HM_IPA; VISUAL_VERIFY_FOR_UNCOVERED_AND_HIGH_RISK_LR",
        "provenance": {
            "supersedes_v1_file": f"literature/workspace_m2_dhs834/blind_read_p{pkey}.json",
            "supersedes_v1_sha256": v1_sha256,
            "teacher_snapshot_sha256": t_manifest["snapshot_jsonl_sha256"],
            "teacher_ust_source_sha256": t_manifest["source_sha256"],
            "folio_map_sha256": folio_map_sha,
        },
        "counts": {
            "v1_entries_count": len(v1_entries),
            "teacher_entries_count": len(teacher_recs) if teacher_recs is not None else 0,
            "aligned_rows_count": len(aligned_rows),
            "by_primary_class": dict(sorted(class_counts.items())),
            "lr_high_risk_count": sum(1 for r in aligned_rows if r["lr_high_risk"]),
            "visual_verify_required_count": sum(1 for r in aligned_rows if r["visual_verify_required"]),
            "dirty_tone_entries_count": sum(1 for r in aligned_rows if r["legacy_tone_marks_raw"] is not None),
        },
        "entries": aligned_rows,
    }
    return page_obj, queues


def render_markdown_report(summary: Dict[str, Any]) -> str:
    c = summary["totals"]
    cls = summary["by_primary_class"]
    lr = summary["lr_high_risk_breakdown"]
    adk = summary["legacy_adk_third_witness"]
    ps = summary["by_page_status"]
    rep = summary  # 断层统计直接取自本 summary
    lines = [
        "# DHS v2 全书 1,103 页零 Token 机械预对账报告（M2）",
        "",
        f"- 生成时间（UTC）：`{summary['generated_utc']}`",
        f"- 执行政策：D1–D3/D5–D8 方案 A + **D4 用户修订口径（教师版已有 H/M/IPA 直接采纳，未覆盖与高危 L/R 定向核图）**",
        f"- 耗时 / 费用：**0 token**（纯机械只读对账，v1 正式资产零改动）",
        "",
        "## 一、全书 1,140 页覆盖守恒",
        "",
        f"- 前置出版页（0001–0029）：**29 页**（排除）",
        f"- 已登记现代出版插页（0396–0399, 0769–0772）：**8 页**（排除）",
        f"- **新发现误入 v1 清册的 Part 2 现代英文目录页（`p0400`）**：**1 页**（含 11 条英文目录项，v2 已排除，不消耗核图）",
        f"- 18 世纪无汉字双栏补编（0030–0040，叶码 1–11）：**11 页**（{c['supplement_entries']} 条，走独立补读通道）",
        f"- 正编四栏辞典页（叶码 12–1102）：**1,091 页**（覆盖全部 1,091 个正编叶码，无遗漏、无重复）",
        f"- v1 清册覆盖总计：**{c['pages_processed']} / 1,103 页**，v1 原条目守恒：**{c['v1_entries_total']} / {c['v1_entries_total']} 条**",
        "",
        "## 二、页级状态分布（1,103 页）",
        "",
        "| 页级状态 | 页数 | 说明 |",
        "| --- | ---: | --- |",
    ]
    status_desc = {
        "ALIGNED_TEACHER_ADOPTED_CLEAN": "教师完整对齐且无高危 L/R，零核图直接过关",
        "ALIGNED_TEACHER_ADOPTED_PENDING_LR": "教师 H/M 完整对齐（直接采纳），仅个别条目含高危 L/R",
        "ALIGNED_WITH_STRUCTURAL_DIFF": "存在行数增删/教师独有行/v1 独有行，需核对边界与 L/R",
        "STRUCTURAL_ALIGN_TODO": "自动对齐重试达上限（2 次）或列位错移（含 p1014），需定界",
        "TEACHER_UNCOVERED_FALLBACK": "开头 11 页无汉字补编（folio 1–11），教师库未覆盖",
        "NON_LEX_V2_EXCLUDED": "Part 2 现代英文目录页 p0400，非辞典页",
    }
    for k, v in sorted(ps.items()):
        lines.append(f"| `{k}` | **{v}** | {status_desc.get(k, '')} |")

    lines += [
        "",
        "## 三、全书条目 10 类差异分布（只读审计记录）",
        "",
        "| 分类 | 条数 | 按 D4 拍板的处置 |",
        "| --- | ---: | --- |",
    ]
    for k, v in sorted(cls.items()):
        if k in ("TEACHER_UNCOVERED_PAGE", "TEACHER_UNCOVERED_ENTRY", "COUNT_OR_BOUNDARY_MISMATCH"):
            disp = "需要核图/定界（教师未覆盖或行号失配）"
        else:
            disp = "教师版已覆盖：H/M/IPA 直接采纳教师版（v1 原值留底，免开图）"
        lines.append(f"| `{k}` | **{v}** | {disp} |")

    lines += [
        "",
        "## 四、真正需要花钱看图的工作量精确账单",
        "",
        "> **官话栏结构性断层（M3 试点校正，证据 `v2_corpus/R_COLUMN_CUTOFF_EVIDENCE.json`）**：吴洁论文双证 + 手稿第 421/422 叶验证——抄手官话栏只写到第 421 叶上半页，此后全书右栏再无官话。因此断层后的“空官话”按弃写自动结案，断层后 v1 误填的“官话”实为西语行内释义 / 闽南又读溢笔 / 污渍，已显式改挂（v1 原值留底）。",
        "",
        f"1. **开头 11 页无汉字补编（`0030–0040`）**：**11 页 / {c['supplement_entries']} 条**",
        f"2. **结构/行数对不上的异常页**：**{c['structural_affected_pages']} 页**（其中 `STRUCTURAL_ALIGN_TODO` **{ps.get('STRUCTURAL_ALIGN_TODO', 0)} 页**；`v1 独有行` **{c['v1_only_rows']} 条**、`教师独有行` **{c['teacher_only_rows']} 条**）",
        f"3. **高危 L/R（西语/官话）经断层校正后**：共 **{lr['total_high_risk_entries']} 条**（分布于 {lr['pages_with_high_risk_lr']} 页）：",
        f"   - LR1（L 栏存疑/残缺/空白）：**{lr['by_reason'].get('LR1_L_UNCERTAIN_OR_EMPTY', 0)} 条**",
        f"   - LR1（R 栏存疑/残缺/空白——**仅第 421 叶之前的区域**，真需核图）：**{lr['by_reason'].get('LR1_R_UNCERTAIN_OR_EMPTY', 0)} 条**",
        f"   - LR1（第 421 叶边界页按行定界，另列专项队列）：**{rep['r_column_cutoff']['r_boundary_421_verify']} 条**",
        f"   - LR1（p1014 列位整体右移）：**{lr['by_reason'].get('LR1_V1_COLUMN_SHIFT', 0)} 条**",
        f"   - LR2（旧 ADK 判 R 栏「两皆误」— **已有 ADK 墨迹答案，直接复用零费用**）：**{lr['by_reason'].get('LR2_ADK_R_BOTH_WRONG_HAS_INK', 0)} 条**",
        f"   - LR2（旧 ADK 判 R 栏「两皆误」— 无墨迹答案需重看图）：**{lr['by_reason'].get('LR2_ADK_R_BOTH_WRONG_NO_INK', 0)} 条**",
        f"   - LR3（行数增删/并页切分波及条目）：**{lr['by_reason'].get('LR3_STRUCTURAL_ALIGNMENT_AFFECTED', 0)} 条**",
        f"   - LR3（教师独有行、v1 漏读导致缺 L/R）：**{lr['by_reason'].get('LR3_TEACHER_ONLY_ROW_MISSING_LR', 0)} 条**",
        f"   - **断层后自动结案的空官话（零费用）**：**{rep['r_column_cutoff']['post_boundary_empty_R_auto_closed']} 条**",
        f"   - **断层后 v1 误填官话改挂为溢笔候选（v1 原值留底，文本级批量复核，不逐条开图）**：**{rep['r_column_cutoff']['r_overflow_reabeled']} 条**",
        f"   - **扣除“旧 ADK 已有 R 墨迹答案且无其他高危原因”的条目后，实际新核图高危 L/R**：**{lr['net_new_visual_lr_entries']} 条**",
        "",
        "## 五、旧 ADK 9,065 条第三证人与 13 页脏声调隔离",
        "",
        f"- 旧 ADK 9,065 条已判记录全量接入，737 缺回执页（17,749 未判项）已在 `V2_MIGRATION_RECEIPT.json` 正式豁免归档。",
        f"- ADK 闽南语 M 栏与教师交叉比对：双证一致 **{adk['m_double_corroborated']}**、墨迹不明从教师 **{adk['m_blurry_follow_teacher']}**、与教师有出入（已留痕备查，按 D4 采教师） **{adk['m_conflict_logged']}**。",
        f"- 非规范声调页隔离（D6）：共检出 **{c['dirty_tone_pages']} 页 / {c['dirty_tone_entries']} 条**，旧字面已原样保全于 `legacy_tone_marks_raw`，零触碰 v1。",
        "",
    ]
    return "\n".join(lines)


def run_full_reconciliation(corpus_dir: Path) -> int:
    snapshot_dir = corpus_dir / "snapshots"
    folio_map_path = corpus_dir / "folio_pdf_map_v2.json"
    pages_dir = corpus_dir / "pages"
    queues_dir = corpus_dir / "queues"
    reports_dir = corpus_dir / "reports"
    adk_path = M2_DIR / "collision_mr" / "ADK_ADJUDICATION_LEDGER.json"

    with SingleWriterLock(corpus_dir / LOCK_FILE_NAME):
        t_manifest, teacher_by_folio = load_verified_teacher_snapshot(snapshot_dir, WORKSPACE_ROOT)
        folio_map, folio_map_sha = load_verified_folio_map(folio_map_path, t_manifest["snapshot_jsonl_sha256"])
        adk_doc, adk_sha, adk_by_page_pos = load_adk_ledger(adk_path)
        merged_slices = compute_merged_section_splits(M2_DIR, folio_map, teacher_by_folio)

        all_queues: Dict[str, List[Dict[str, Any]]] = {
            "structural": [],
            "lr_high_risk": [],
            "uncovered_pages": [],
            "uncovered_entries": [],
            "adk_conflicts": [],
            "deferred_convention": [],
            "dirty_tone_legacy": [],
            "r_overflow": [],
            "r_boundary_421": [],
        }

        manifest_pages: Dict[str, Any] = {}
        page_status_counter = Counter()
        primary_class_counter = Counter()
        lr_reason_counter = Counter()
        adk_m_counter = Counter()
        dirty_tone_pages = set()
        structural_pages = set()
        high_risk_lr_pages = set()
        structural_todo_pages = []
        v1_entries_total = 0
        aligned_rows_total = 0
        supplement_entries = 0
        net_new_visual_lr = 0
        r_blank_closed = 0

        v1_manifest = json.loads((M2_DIR / "BLIND_READ_MANIFEST.json").read_text("utf-8"))
        target_pages = sorted(int(k) for k in v1_manifest.get("pages", {}).keys())

        for p in target_pages:
            pkey = f"{p:04d}"
            map_entry = folio_map["pages"][pkey]
            page_obj, pq = align_single_page(
                p, map_entry, M2_DIR, t_manifest, teacher_by_folio, merged_slices, adk_by_page_pos, folio_map_sha
            )
            out_file = pages_dir / f"v2_page_p{pkey}.json"
            page_sha = atomic_write_json(out_file, page_obj)

            manifest_pages[pkey] = {
                "pdf_page": p,
                "page_class": page_obj["page_class"],
                "resolved_folio": page_obj["resolved_folio"],
                "page_status": page_obj["page_status"],
                "attempts_used": page_obj["attempts_used"],
                "v1_entries_count": page_obj["counts"]["v1_entries_count"],
                "aligned_rows_count": page_obj["counts"]["aligned_rows_count"],
                "lr_high_risk_count": page_obj["counts"]["lr_high_risk_count"],
                "visual_verify_required_count": page_obj["counts"]["visual_verify_required_count"],
                "supersedes_v1_sha256": page_obj["provenance"]["supersedes_v1_sha256"],
                "v2_page_file": f"pages/v2_page_p{pkey}.json",
                "v2_page_sha256": page_sha,
            }

            page_status_counter[page_obj["page_status"]] += 1
            v1_entries_total += page_obj["counts"]["v1_entries_count"]
            aligned_rows_total += page_obj["counts"]["aligned_rows_count"]
            if page_obj["page_class"] == "SUPPLEMENT_2COL_NO_HANZI":
                supplement_entries += page_obj["counts"]["v1_entries_count"]
            if page_obj["page_status"] in ("ALIGNED_WITH_STRUCTURAL_DIFF", "STRUCTURAL_ALIGN_TODO"):
                structural_pages.add(p)
            if page_obj["page_status"] == "STRUCTURAL_ALIGN_TODO":
                structural_todo_pages.append(p)
            if page_obj["counts"]["lr_high_risk_count"] > 0:
                high_risk_lr_pages.add(p)
            if page_obj["counts"]["dirty_tone_entries_count"] > 0:
                dirty_tone_pages.add(p)

            for r in page_obj["entries"]:
                primary_class_counter[r["diff_classification"]["primary_class"]] += 1
                reasons = r.get("lr_high_risk_reasons") or []
                for rr in reasons:
                    lr_reason_counter[rr] += 1
                if r.get("lr_high_risk"):
                    # 只有当原因不仅仅是「旧 ADK 已有 R 墨迹」时，才需新开图
                    if set(reasons) != {"LR2_ADK_R_BOTH_WRONG_HAS_INK"}:
                        net_new_visual_lr += 1
                # 官话栏弃写断层：自动结案空 R 计数（folio>421 且无溢笔改挂）
                _fol = page_obj["resolved_folio"]
                if _fol is not None and _fol > R_CUTOFF_FOLIO and r.get("r_relabel") is None:
                    _sr = ((r.get("diplomatic_manuscript") or {}).get("v1_R") or "").strip()
                    if (not _sr) or any(tok in _sr for tok in UNCERTAIN_TOKENS):
                        r_blank_closed += 1
                adk_st = (r.get("legacy_adk_third_witness") or {}).get("m_cross_status")
                if adk_st and adk_st not in ("NONE", "R_ONLY_ADK"):
                    adk_m_counter[adk_st] += 1

            for qk, qlist in pq.items():
                all_queues[qk].extend(qlist)

        # 写入全部队列 JSONL
        queue_shas = {
            "STRUCTURAL_ALIGN_QUEUE.jsonl": atomic_write_jsonl(queues_dir / "STRUCTURAL_ALIGN_QUEUE.jsonl", all_queues["structural"]),
            "LR_HIGH_RISK_QUEUE.jsonl": atomic_write_jsonl(queues_dir / "LR_HIGH_RISK_QUEUE.jsonl", all_queues["lr_high_risk"]),
            "UNCOVERED_PAGES_QUEUE.jsonl": atomic_write_jsonl(queues_dir / "UNCOVERED_PAGES_QUEUE.jsonl", all_queues["uncovered_pages"]),
            "UNCOVERED_ENTRIES_QUEUE.jsonl": atomic_write_jsonl(queues_dir / "UNCOVERED_ENTRIES_QUEUE.jsonl", all_queues["uncovered_entries"]),
            "ADK_CONFLICT_LOG.jsonl": atomic_write_jsonl(queues_dir / "ADK_CONFLICT_LOG.jsonl", all_queues["adk_conflicts"]),
            "DEFERRED_CONVENTION_LOG.jsonl": atomic_write_jsonl(queues_dir / "DEFERRED_CONVENTION_LOG.jsonl", all_queues["deferred_convention"]),
            "DIRTY_TONE_LEGACY_QUEUE.jsonl": atomic_write_jsonl(queues_dir / "DIRTY_TONE_LEGACY_QUEUE.jsonl", all_queues["dirty_tone_legacy"]),
            "R_OVERFLOW_AUDIT_QUEUE.jsonl": atomic_write_jsonl(queues_dir / "R_OVERFLOW_AUDIT_QUEUE.jsonl", all_queues["r_overflow"]),
            "R_BOUNDARY_FOLIO421_QUEUE.jsonl": atomic_write_jsonl(queues_dir / "R_BOUNDARY_FOLIO421_QUEUE.jsonl", all_queues["r_boundary_421"]),
        }

        now_utc = datetime.now(timezone.utc).isoformat()

        # 写入 V2_MANIFEST.json
        v2_manifest = {
            "schema_version": "dhs_v2_manifest_v2.0",
            "generated_utc": now_utc,
            "decisions_basis": "docs/pipeline_v2_decisions.md (D1-D8 signed 2026-12-01)",
            "total_v2_pages": len(manifest_pages),
            "v1_entries_total": v1_entries_total,
            "aligned_rows_total": aligned_rows_total,
            "provenance": {
                "teacher_snapshot_sha256": t_manifest["snapshot_jsonl_sha256"],
                "teacher_ust_source_sha256": t_manifest["source_sha256"],
                "folio_map_sha256": folio_map_sha,
                "legacy_adk_ledger_sha256": adk_sha,
                "v1_manifest_sha256": hashlib.sha256((M2_DIR / "BLIND_READ_MANIFEST.json").read_bytes()).hexdigest(),
            },
            "by_page_status": dict(sorted(page_status_counter.items())),
            "pages": manifest_pages,
        }
        v2_manifest_sha = atomic_write_json(corpus_dir / "V2_MANIFEST.json", v2_manifest)

        # 写入 V2_MIGRATION_RECEIPT.json（D5 正式豁免 737 缺回执页并归档旧 ADK）
        adk_judged_pages = sorted({int(r["page"]) for r in (adk_doc.get("rows") or [])})
        exempt_pages = sorted(set(target_pages) - set(adk_judged_pages))
        migration_receipt = {
            "schema_version": "dhs_v2_migration_receipt_v2.0",
            "generated_utc": now_utc,
            "decision_ref": "D5 (signed 2026-12-01)",
            "legacy_adk_ledger_path": "literature/workspace_m2_dhs834/collision_mr/ADK_ADJUDICATION_LEDGER.json",
            "legacy_adk_ledger_sha256": adk_sha,
            "legacy_adk_queue_pages": adk_doc.get("queuePages"),
            "legacy_adk_queue_items": adk_doc.get("queueItems"),
            "legacy_adk_judged_rows_reused": len(adk_doc.get("rows") or []),
            "legacy_adk_unjudged_items_exempted": int(adk_doc.get("queueItems") or 0) - len(adk_doc.get("rows") or []),
            "disposition_for_unjudged_pages": "SUPERSEDED_BY_V2_TEACHER_PIPELINE",
            "adk_judged_pages_count": len(adk_judged_pages),
            "exempted_pages_count": len(exempt_pages),
            "exempted_pages_range": [min(exempt_pages), max(exempt_pages)] if exempt_pages else [],
            "legacy_v1_files_modified": False,
        }
        migration_sha = atomic_write_json(corpus_dir / "V2_MIGRATION_RECEIPT.json", migration_receipt)

        # 汇总 M2 报告 JSON & MD
        summary = {
            "schema_version": "dhs_v2_m2_reconciliation_report_v2.0",
            "generated_utc": now_utc,
            "totals": {
                "pages_processed": len(manifest_pages),
                "v1_entries_total": v1_entries_total,
                "aligned_rows_total": aligned_rows_total,
                "supplement_entries": supplement_entries,
                "structural_affected_pages": len(structural_pages),
                "structural_todo_pages": structural_todo_pages,
                "v1_only_rows": len(all_queues["uncovered_entries"]),
                "teacher_only_rows": sum(1 for x in all_queues["structural"] if x["kind"] == "TEACHER_ONLY_ROW"),
                "dirty_tone_pages": len(dirty_tone_pages),
                "dirty_tone_pages_list": sorted(dirty_tone_pages),
                "dirty_tone_entries": len(all_queues["dirty_tone_legacy"]),
            },
            "by_page_status": dict(sorted(page_status_counter.items())),
            "by_primary_class": dict(sorted(primary_class_counter.items())),
            "lr_high_risk_breakdown": {
                "total_high_risk_entries": len(all_queues["lr_high_risk"]),
                "pages_with_high_risk_lr": len(high_risk_lr_pages),
                "net_new_visual_lr_entries": net_new_visual_lr,
                "by_reason": dict(sorted(lr_reason_counter.items())),
            },
            "r_column_cutoff": {
                "evidence_file": "v2_corpus/R_COLUMN_CUTOFF_EVIDENCE.json",
                "cutoff_folio": R_CUTOFF_FOLIO,
                "post_boundary_empty_R_auto_closed": r_blank_closed,
                "r_overflow_reabeled": len(all_queues["r_overflow"]),
                "r_boundary_421_verify": len(all_queues["r_boundary_421"]),
            },
            "legacy_adk_third_witness": {
                "total_loaded_rows": len(adk_doc.get("rows") or []),
                "m_double_corroborated": adk_m_counter.get("DOUBLE_CORROBORATED_BY_LEGACY_ADK", 0),
                "m_blurry_follow_teacher": adk_m_counter.get("ADK_BLURRY_FOLLOW_TEACHER", 0),
                "m_conflict_logged": adk_m_counter.get("DIVERGE_LEGACY_ADK_CONFLICT", 0),
                "m_all_statuses": dict(sorted(adk_m_counter.items())),
            },
            "queue_counts": {k: len(v) for k, v in all_queues.items()},
            "queue_sha256": queue_shas,
        }
        report_json_sha = atomic_write_json(reports_dir / "M2_FULL_RECONCILIATION_REPORT.json", summary)
        md_text = render_markdown_report(summary)
        report_md_sha = atomic_write_bytes(reports_dir / "M2_FULL_RECONCILIATION_REPORT.md", md_text.encode("utf-8"))

        # 写入 Stage 2 检查点
        checkpoint = {
            "schema_version": "dhs_v2_checkpoint_stage2_v2.0",
            "stage": "STAGE_2_FULL_MECHANICAL_RECONCILIATION",
            "completed_utc": now_utc,
            "inputs": {
                "teacher_snapshot_sha256": t_manifest["snapshot_jsonl_sha256"],
                "teacher_ust_source_sha256": t_manifest["source_sha256"],
                "folio_map_sha256": folio_map_sha,
                "legacy_adk_ledger_sha256": adk_sha,
            },
            "outputs": {
                "v2_manifest_sha256": v2_manifest_sha,
                "v2_migration_receipt_sha256": migration_sha,
                "report_json_sha256": report_json_sha,
                "report_md_sha256": report_md_sha,
                "queue_sha256": queue_shas,
            },
            "conservation": {
                "pages_processed": len(manifest_pages),
                "v1_entries_total": v1_entries_total,
                "aligned_rows_total": aligned_rows_total,
            },
        }
        atomic_write_json(corpus_dir / "checkpoint_stage2.json", checkpoint)

        print(f"[M2 PASS] 全书 {len(manifest_pages)} 页零 token 机械预对账完成！")
        print(f"  v1 条目守恒         : {v1_entries_total}")
        print(f"  页级状态分布        : {json.dumps(dict(sorted(page_status_counter.items())), ensure_ascii=False)}")
        print(f"  10 类差异分布       : {json.dumps(dict(sorted(primary_class_counter.items())), ensure_ascii=False)}")
        print(f"  结构受影响页数      : {len(structural_pages)} (其中 TODO={len(structural_todo_pages)}: {structural_todo_pages})")
        print(f"  高危 L/R 总条数     : {len(all_queues['lr_high_risk'])} (扣除已有 ADK 墨迹后净新核图={net_new_visual_lr})")
        print(f"  脏声调隔离          : {len(dirty_tone_pages)} 页 / {len(all_queues['dirty_tone_legacy'])} 条")
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="DHS v2 生产版全书 1,103 页零 token 机械预对账引擎")
    parser.add_argument("--corpus-dir", type=Path, default=V2_CORPUS_DIR)
    args = parser.parse_args()
    try:
        return run_full_reconciliation(args.corpus_dir)
    except ValueError as exc:
        print(f"[CONTRACT ERROR] {exc}", file=sys.stderr)
        return 2
    except Exception as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
