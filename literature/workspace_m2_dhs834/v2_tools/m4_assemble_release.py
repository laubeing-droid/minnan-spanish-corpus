#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS v2 — M4 全轨道覆盖层确定性合龙装配器 v1.0 (m4_assemble_release.py)
======================================================================
严格只读读取：
  - M2 基线页件：v2_corpus/pages/v2_page_pNNNN.json 与 v2_corpus/V2_MANIFEST.json
  - M4 覆盖层全 10 轨道：v2_corpus/m4_resolutions/m4_*.jsonl
  - 全书墨迹盲读证言：v2_corpus/ink_qa/reads/read_pNNNN.jsonl（可选只读附注）
  - v2 队列真源：v2_corpus/queues/*.jsonl（用于精确计算 4,744 轨道守恒进度）

绝不修改任何 v1 (blind_read_p*.json)、UST.md、M2 (v2_corpus/pages/, V2_MANIFEST.json)
或既有门禁脚本。

产物布局：
  1. 本地私有（L12 已在 .gitignore 忽略）：
     - literature/workspace_m2_dhs834/v2_corpus/m4_assembled/v2_m4_pNNNN.json
       （100% 确定性幂等输出：保留完整 diplomatic_manuscript 与 teacher_normalized，
         新增 m4_overlay_resolutions、active_m4_fields、ink_qa_witness 与全链路 SHA-256）
     - literature/workspace_m2_dhs834/v2_corpus/m4_assembled/M4_ASSEMBLED_MANIFEST.json
  2. 可入仓、零 UST 逐字文本（严格 L12 净空）汇总凭据：
     - literature/workspace_m2_dhs834/v2_corpus/reports/M4_RELEASE_SUMMARY.json

用法：
  python -X utf8 literature/workspace_m2_dhs834/v2_tools/m4_assemble_release.py
  python -X utf8 literature/workspace_m2_dhs834/v2_tools/m4_assemble_release.py --require-complete
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import m4_gatekeeper as gk  # noqa: E402

VERSION = "1.1"
PAGE_SCHEMA_VERSION = "v2_m4_page_v1.1"
MANIFEST_SCHEMA_VERSION = "m4_assembled_manifest_v1.1"
SUMMARY_SCHEMA_VERSION = "m4_release_summary_v1.1"

M2_DIR = TOOLS_DIR.parent
CORPUS_DIR = M2_DIR / "v2_corpus"
DEFAULT_V2_PAGES_DIR = CORPUS_DIR / "pages"
DEFAULT_V2_MANIFEST = CORPUS_DIR / "V2_MANIFEST.json"
DEFAULT_RESOLUTIONS_DIR = CORPUS_DIR / "m4_resolutions"
DEFAULT_QUEUES_DIR = CORPUS_DIR / "queues"
DEFAULT_INK_READS_DIR = CORPUS_DIR / "ink_qa" / "reads"
DEFAULT_OUT_ASSEMBLED_DIR = CORPUS_DIR / "m4_assembled"
DEFAULT_OUT_SUMMARY = CORPUS_DIR / "reports" / "M4_RELEASE_SUMMARY.json"

# 确定性字段合并顺序（每个轨道同时完整留存于 entry["m4_overlay_resolutions"][track]）
TRACK_MERGE_ORDER: tuple[str, ...] = (
    "structural_todo_8p",
    "supplement_p0030_0035",
    "supplement_p0036_0040",
    "uncovered_entries",
    "lr3_teacher_only",
    "lr1_l_high_risk",
    "lr1_r_pre421",
    "r_boundary_p0455",
    "r_overflow_audit_1263",
    "dirty_tone_14p",
)

# 10 处经 M4 全量视觉与叶码复核实证的物理叶码分界偏移（仅作只读元数据注解，绝不修改 UST.md）
VERIFIED_FOLIO_BOUNDARY_SHIFTS: tuple[dict[str, Any], ...] = (
    {
        "shift_id": "SHIFT_F0128_F0129",
        "folios": "F128/F129",
        "teacher_pdf_page": 158,
        "physical_pdf_page": 157,
        "teacher_lines": "L002-L003",
        "physical_location": "bottom",
        "row_count": 2,
        "evidence": "m4_lr3_teacher_only.jsonl",
    },
    {
        "shift_id": "SHIFT_F0211_F0212",
        "folios": "F211/F212",
        "teacher_pdf_page": 241,
        "physical_pdf_page": 240,
        "teacher_lines": "L001",
        "physical_location": "bottom",
        "row_count": 1,
        "evidence": "m4_lr3_teacher_only.jsonl",
    },
    {
        "shift_id": "SHIFT_F0247_F0248",
        "folios": "F247/F248",
        "teacher_pdf_page": 277,
        "physical_pdf_page": 276,
        "teacher_lines": "L001-L003",
        "physical_location": "bottom",
        "row_count": 3,
        "evidence": "m4_lr3_teacher_only.jsonl",
    },
    {
        "shift_id": "SHIFT_F0460_F0461",
        "folios": "F460/F461",
        "teacher_pdf_page": 495,
        "physical_pdf_page": 494,
        "teacher_lines": "L001-L003",
        "physical_location": "bottom",
        "row_count": 3,
        "evidence": "m4_lr3_teacher_only.jsonl",
    },
    {
        "shift_id": "SHIFT_F0652_F0653",
        "folios": "F652/F653",
        "teacher_pdf_page": 686,
        "physical_pdf_page": 687,
        "teacher_lines": "L024",
        "physical_location": "top",
        "row_count": 1,
        "evidence": "m4_lr3_teacher_only.jsonl",
    },
    {
        "shift_id": "SHIFT_F0785_F0786",
        "folios": "F785/F786",
        "teacher_pdf_page": 823,
        "physical_pdf_page": 824,
        "teacher_lines": "L020-L027",
        "physical_location": "top_mid",
        "row_count": 8,
        "evidence": "m4_lr3_teacher_only.jsonl",
    },
    {
        "shift_id": "SHIFT_F0907_F0908",
        "folios": "F907/F908",
        "teacher_pdf_page": 946,
        "physical_pdf_page": 945,
        "teacher_lines": "L001",
        "physical_location": "bottom",
        "row_count": 1,
        "evidence": "m4_uncovered_entries_p0881_1140.jsonl",
    },
    {
        "shift_id": "SHIFT_F0969_F0970",
        "folios": "F969/F970",
        "teacher_pdf_page": 1008,
        "physical_pdf_page": 1007,
        "teacher_lines": "L001-L003",
        "physical_location": "bottom",
        "row_count": 3,
        "evidence": "m4_uncovered_entries_p0881_1140.jsonl",
    },
    {
        "shift_id": "SHIFT_F1040_F1041",
        "folios": "F1040/F1041",
        "teacher_pdf_page": 1078,
        "physical_pdf_page": 1079,
        "teacher_lines": "L022",
        "physical_location": "top",
        "row_count": 1,
        "evidence": "m4_uncovered_entries_p0881_1140.jsonl",
    },
    {
        "shift_id": "SHIFT_F1053_F1054",
        "folios": "F1053/F1054",
        "teacher_pdf_page": 1091,
        "physical_pdf_page": 1092,
        "teacher_lines": "L019-L020",
        "physical_location": "top",
        "row_count": 2,
        "evidence": "m4_uncovered_entries_p0881_1140.jsonl",
    },
)

SPECIAL_MANUSCRIPT_FEATURES: dict[int, list[str]] = {
    455: ["R_COLUMN_CUTOFF_LAST_MANDARIN_POS_11"],
    459: ["SPORADIC_POST421_MANDARIN_CONFIRMED"],
    485: ["REUSED_MARGIN_F_MINI_DICTIONARY_NO_MANDARIN"],
    572: ["SPORADIC_POST421_MANDARIN_CONFIRMED"],
    591: ["SPORADIC_POST421_MANDARIN_CONFIRMED"],
    621: ["SPORADIC_POST421_MANDARIN_CONFIRMED"],
    757: ["TEACHER_PHANTOM_ROW_UST_F0723_L006"],
    1140: ["KHMER_COUNTING_APPENDIX_CONTAR_NO_MANDARIN"],
}


def _shifts_for_page(pdf_page: int) -> list[dict[str, Any]]:
    hits: list[dict[str, Any]] = []
    for sh in VERIFIED_FOLIO_BOUNDARY_SHIFTS:
        if sh["teacher_pdf_page"] == pdf_page:
            hits.append({**sh, "page_role": "TEACHER_PAGE"})
        elif sh["physical_pdf_page"] == pdf_page:
            hits.append({**sh, "page_role": "PHYSICAL_PAGE"})
    return hits


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def write_lf_json(path: Path, data: Any) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(data, ensure_ascii=False, indent=1) + "\n"
    raw = text.replace("\r\n", "\n").encode("utf-8")
    path.write_bytes(raw)
    return sha256_bytes(raw)


def _to_int(val: Any) -> int | None:
    if isinstance(val, bool) or val is None:
        return None
    if isinstance(val, int):
        return val
    if isinstance(val, str) and val.strip().lstrip("-").isdigit():
        return int(val.strip())
    return None


def _load_jsonl_records(path: Path) -> tuple[str, list[tuple[int, dict[str, Any]]]]:
    raw = path.read_bytes()
    if b"\r" in raw:
        raise ValueError(f"Non-LF line endings in overlay file: {path}")
    file_sha = sha256_bytes(raw)
    rows: list[tuple[int, dict[str, Any]]] = []
    for line_no, ln in enumerate(raw.decode("utf-8").splitlines(), 1):
        if not ln.strip():
            continue
        obj = json.loads(ln)
        if not isinstance(obj, dict):
            raise ValueError(f"Overlay line is not a JSON object: {path.name}:{line_no}")
        bad = gk._find_forbidden_keys(obj)
        if bad:
            raise ValueError(f"L12 forbidden key(s) {bad} in {path.name}:{line_no}")
        rows.append((line_no, obj))
    return file_sha, rows


def _load_ink_read_page(
    reads_dir: Path | None, pdf_page: int
) -> tuple[str | None, str | None, dict[int, dict[str, Any]]]:
    if reads_dir is None or not reads_dir.is_dir():
        return None, None, {}
    rpath = reads_dir / f"read_p{pdf_page:04d}.jsonl"
    if not rpath.is_file():
        return None, None, {}
    raw = rpath.read_bytes()
    rsha = sha256_bytes(raw)
    rows: dict[int, dict[str, Any]] = {}
    for ln in raw.decode("utf-8").splitlines():
        if not ln.strip():
            continue
        obj = json.loads(ln)
        if obj.get("type") == "coverage":
            continue
        line_no = _to_int(obj.get("line"))
        if line_no is not None:
            rows[line_no] = obj
    return rpath.name, rsha, rows


def _init_active_m4_fields(entry: dict[str, Any]) -> dict[str, Any]:
    base = copy.deepcopy(entry.get("active_v2_fields") or {})
    dip = entry.get("diplomatic_manuscript") or {}
    base.setdefault("L", dip.get("v1_L", ""))
    base.setdefault("H", dip.get("v1_H", ""))
    base.setdefault("M", dip.get("v1_M", ""))
    base.setdefault("R", dip.get("v1_R", ""))
    base["tone_marks_M"] = list(dip.get("v1_tone_marks_M") or [])
    base["tone_marks_R"] = list(dip.get("v1_tone_marks_R") or [])
    base["m4_applied_tracks"] = []
    base["m4_provenance_files"] = []
    return base


def _apply_track_record(
    entry: dict[str, Any],
    track_name: str,
    rec: dict[str, Any],
    file_name: str,
    file_sha: str,
    line_no: int,
) -> None:
    overlays = entry.setdefault("m4_overlay_resolutions", {})
    overlays[track_name] = {
        "source_file": file_name,
        "source_sha256": file_sha,
        "source_line": line_no,
        "record": copy.deepcopy(rec),
    }

    af = entry["active_m4_fields"]
    if track_name not in af["m4_applied_tracks"]:
        af["m4_applied_tracks"].append(track_name)
    prov_item = {"track": track_name, "file": file_name, "sha256": file_sha}
    if prov_item not in af["m4_provenance_files"]:
        af["m4_provenance_files"].append(prov_item)

    if track_name == "structural_todo_8p":
        if "ink_L" in rec:
            af["L"] = rec["ink_L"]
        if "ink_H" in rec:
            af["H"] = rec["ink_H"]
        if "ink_M" in rec:
            af["M"] = rec["ink_M"]
        if "ink_R" in rec:
            af["R"] = rec["ink_R"]
        if rec.get("teacher_record_id"):
            af["teacher_record_id"] = rec["teacher_record_id"]
        if rec.get("verdict"):
            af["m4_structural_verdict"] = rec["verdict"]
    elif track_name in ("supplement_p0030_0035", "supplement_p0036_0040"):
        if "ink_L" in rec:
            af["L"] = rec["ink_L"]
        if "ink_M" in rec:
            af["M"] = rec["ink_M"]
        if isinstance(rec.get("tone_marks_M"), list):
            af["tone_marks_M"] = list(rec["tone_marks_M"])
        if rec.get("verdict"):
            af["m4_supplement_verdict"] = rec["verdict"]
    elif track_name == "uncovered_entries":
        for src_k, dst_k in (("ink_L", "L"), ("ink_H", "H"), ("ink_M", "M"), ("ink_R", "R")):
            if src_k in rec:
                af[dst_k] = rec[src_k]
        if rec.get("verdict"):
            af["m4_uncovered_verdict"] = rec["verdict"]
    elif track_name == "lr3_teacher_only":
        if "ink_L" in rec:
            af["L"] = rec["ink_L"]
        if "ink_R" in rec:
            af["R"] = rec["ink_R"]
        if isinstance(rec.get("tone_marks_R"), list):
            af["tone_marks_R"] = list(rec["tone_marks_R"])
        if rec.get("verdict"):
            af["m4_lr3_verdict"] = rec["verdict"]
    elif track_name == "lr1_l_high_risk":
        if rec.get("verdict") == "BLANK_CONFIRMED":
            af["L"] = ""
        elif "ink_L" in rec:
            af["L"] = rec["ink_L"]
        if rec.get("verdict"):
            af["m4_l_verdict"] = rec["verdict"]
    elif track_name == "lr1_r_pre421":
        if rec.get("verdict") == "BLANK_CONFIRMED":
            af["R"] = ""
        elif "ink_R" in rec:
            af["R"] = rec["ink_R"]
        if isinstance(rec.get("tone_marks_R"), list):
            af["tone_marks_R"] = list(rec["tone_marks_R"])
        if rec.get("verdict"):
            af["m4_r_verdict"] = rec["verdict"]
    elif track_name == "r_boundary_p0455":
        if "ink_R" in rec:
            af["R"] = rec["ink_R"]
        if isinstance(rec.get("tone_marks_R"), list):
            af["tone_marks_R"] = list(rec["tone_marks_R"])
        if rec.get("r_status"):
            af["m4_r_boundary_status"] = rec["r_status"]
    elif track_name == "r_overflow_audit_1263":
        cls = rec.get("classification") or rec.get("category") or rec.get("r_class") or rec.get("verdict")
        vis = rec.get("visual_verdict")
        af["m4_r_overflow_classification"] = cls
        if vis:
            af["m4_r_overflow_visual_verdict"] = vis
        # Post-421 仅保留实证确认为零星官话的行，其余溢栏/残空标记归零 active R
        if vis != "CONFIRMED_SPORADIC_POST421_MANDARIN":
            af["R"] = ""
            af["tone_marks_R"] = []
    elif track_name == "dirty_tone_14p":
        if isinstance(rec.get("resolved_tone_marks_M"), list):
            af["tone_marks_M"] = list(rec["resolved_tone_marks_M"])
        if isinstance(rec.get("resolved_tone_marks_R"), list):
            af["tone_marks_R"] = list(rec["resolved_tone_marks_R"])
        af["m4_dirty_tone_resolved"] = True


def _extract_verdict_label(track_name: str, rec: dict[str, Any]) -> str:
    if track_name == "r_boundary_p0455":
        return str(rec.get("r_status") or "UNSPECIFIED")
    if track_name == "r_overflow_audit_1263":
        cls = rec.get("classification") or rec.get("category") or rec.get("r_class") or rec.get("verdict")
        return str(cls or "UNSPECIFIED")
    if track_name == "dirty_tone_14p":
        return str(rec.get("verification_source") or "CANONICAL_TONE_RESOLVED")
    return str(rec.get("verdict") or "UNSPECIFIED")


def assemble_release(
    v2_pages_dir: Path = DEFAULT_V2_PAGES_DIR,
    v2_manifest_path: Path = DEFAULT_V2_MANIFEST,
    resolutions_dir: Path = DEFAULT_RESOLUTIONS_DIR,
    queues_dir: Path = DEFAULT_QUEUES_DIR,
    ink_reads_dir: Path | None = DEFAULT_INK_READS_DIR,
    out_assembled_dir: Path = DEFAULT_OUT_ASSEMBLED_DIR,
    out_summary_path: Path = DEFAULT_OUT_SUMMARY,
    require_complete: bool = False,
) -> dict[str, Any]:
    """
    确定性合龙装配：严格只读 M2/v1/queues/ink_qa，输出本地私有 v2_m4_pNNNN.json +
    M4_ASSEMBLED_MANIFEST.json 与可入仓零 UST 原文 M4_RELEASE_SUMMARY.json。
    """
    if not v2_pages_dir.is_dir():
        raise FileNotFoundError(f"v2_pages_dir not found: {v2_pages_dir}")
    if not queues_dir.is_dir():
        raise FileNotFoundError(f"queues_dir not found: {queues_dir}")
    if v2_pages_dir.resolve() == out_assembled_dir.resolve():
        raise ValueError("Refusing to write assembled pages into read-only v2_pages_dir!")

    # 1. Read M2 manifest if present (strictly read-only)
    v2_manifest_sha = sha256_file(v2_manifest_path) if v2_manifest_path.is_file() else None
    v2_manifest_data = json.loads(v2_manifest_path.read_text("utf-8")) if v2_manifest_path.is_file() else {}

    # 2. Load expected queue keys for all 10 M4 tracks + scan resolution files
    jsonl_files = sorted(resolutions_dir.glob("*.jsonl")) if resolutions_dir.is_dir() else []
    overlay_file_sha256s: dict[str, str] = {}
    canonical_tone_counts: Counter[str] = Counter({c: 0 for c in sorted(gk.CANONICAL_TONE_CODES)})
    non_canonical_tone_violations = 0

    # Per-page index of overlay records: track -> pdf_page -> list[(file_name, file_sha, line_no, rec)]
    records_by_track_page: dict[str, dict[int, list[tuple[str, str, int, dict[str, Any]]]]] = {
        spec.name: defaultdict(list) for spec in gk.TRACK_SPECS
    }
    track_meta: dict[str, dict[str, Any]] = {}

    for spec in gk.TRACK_SPECS:
        queues_exist = all((queues_dir / qf).is_file() for qf in spec.queue_files)
        expected_keys = spec.queue_loader(queues_dir) if queues_exist else set()
        matched_files = gk._match_track_files(jsonl_files, spec)

        files_info: list[dict[str, Any]] = []
        observed_keys: set[Any] = set()
        verdict_dist: Counter[str] = Counter()
        visual_verdict_dist: Counter[str] = Counter()
        total_records = 0

        for jf in matched_files:
            fsha, rows = _load_jsonl_records(jf)
            overlay_file_sha256s[jf.name] = fsha
            files_info.append({"file": jf.name, "sha256": fsha, "records": len(rows)})
            total_records += len(rows)

            for line_no, rec in rows:
                page = _to_int(rec.get("pdf_page"))
                if page is None:
                    raise ValueError(f"Missing pdf_page in {jf.name}:{line_no}")
                records_by_track_page[spec.name][page].append((jf.name, fsha, line_no, rec))

                k = spec.key_extractor(rec)
                if k is not None:
                    observed_keys.add(k)

                verdict_dist[_extract_verdict_label(spec.name, rec)] += 1
                if spec.name == "r_overflow_audit_1263" and rec.get("visual_verdict"):
                    visual_verdict_dist[str(rec["visual_verdict"])] += 1

                for tf in gk.TONE_LIST_FIELDS:
                    tval = rec.get(tf)
                    if isinstance(tval, list):
                        for code in tval:
                            if isinstance(code, str) and code in gk.CANONICAL_TONE_CODES:
                                canonical_tone_counts[code] += 1
                            else:
                                non_canonical_tone_violations += 1

        resolved_queue = len(observed_keys & expected_keys)
        added_or_split = max(0, total_records - resolved_queue)
        track_meta[spec.name] = {
            "wave": spec.wave,
            "files": files_info,
            "expected_queue_rows": len(expected_keys),
            "resolved_queue_rows": resolved_queue,
            "added_or_split_rows": added_or_split,
            "records_total": total_records,
            "records_applied": 0,
            "unmatched_records": 0,
            "complete": (len(expected_keys) > 0 and resolved_queue == len(expected_keys)),
            "verdict_distribution": dict(sorted(verdict_dist.items())),
            **({"visual_verdict_distribution": dict(sorted(visual_verdict_dist.items()))} if visual_verdict_dist else {}),
        }

    # 3. Iterate every M2 page file in deterministic sorted order and assemble v2_m4_pNNNN.json
    v2_page_files = sorted(v2_pages_dir.glob("v2_page_p*.json"))
    manifest_pages: list[dict[str, Any]] = []

    original_v2_entries_total = 0
    v1_entries_counted = 0
    teacher_only_entries_counted = 0
    m4_added_or_split_total = 0
    assembled_entries_total = 0
    entries_touched_by_m4 = 0
    ink_read_pages_attached = 0
    ink_entries_with_witness = 0
    pages_with_m4_overlays = 0

    for vp in v2_page_files:
        vp_sha = sha256_file(vp)
        page_doc = json.loads(vp.read_text("utf-8"))
        pdf_page = int(page_doc["pdf_page"])

        # Prepare assembled entries (strictly copying M2 entries without touching v2_pages_dir)
        orig_entries = page_doc.get("entries") or []
        original_v2_entries_total += len(orig_entries)

        assembled_entries: list[dict[str, Any]] = []
        by_v1_pos: dict[int, dict[str, Any]] = {}
        by_tid: dict[str, dict[str, Any]] = {}

        for raw_e in orig_entries:
            ae = copy.deepcopy(raw_e)
            ae["m4_row_origin"] = "M2_EXISTING"
            ae["m4_overlay_resolutions"] = {}
            ae["active_m4_fields"] = _init_active_m4_fields(ae)
            assembled_entries.append(ae)

            v1_pos = _to_int(ae.get("v1_position"))
            if v1_pos is not None:
                v1_entries_counted += 1
                if v1_pos not in by_v1_pos:
                    by_v1_pos[v1_pos] = ae
            else:
                teacher_only_entries_counted += 1

            tid = (ae.get("teacher_normalized") or {}).get("record_id")
            if isinstance(tid, str) and tid.strip() and tid.strip() not in by_tid:
                by_tid[tid.strip()] = ae

        page_overlay_files: dict[str, str] = {}
        page_applied_tracks: set[str] = set()
        page_added_entries: list[dict[str, Any]] = []
        structural_claimed_v1_pos: set[int] = set()

        # Apply tracks in deterministic order
        for track_name in TRACK_MERGE_ORDER:
            page_recs = records_by_track_page[track_name].get(pdf_page)
            if not page_recs:
                continue

            for fname, fsha, line_no, rec in page_recs:
                target_entry: dict[str, Any] | None = None

                if track_name == "lr3_teacher_only":
                    tid = rec.get("teacher_record_id")
                    if isinstance(tid, str) and tid.strip() in by_tid:
                        target_entry = by_tid[tid.strip()]
                elif track_name == "structural_todo_8p":
                    v1p = _to_int(rec.get("v1_position"))
                    pos = _to_int(rec.get("position"))
                    if v1p is not None and v1p in by_v1_pos and v1p not in structural_claimed_v1_pos:
                        target_entry = by_v1_pos[v1p]
                        structural_claimed_v1_pos.add(v1p)
                        target_entry["m4_position"] = pos
                    elif pos is not None and pos in by_v1_pos and pos not in structural_claimed_v1_pos and v1p is None:
                        target_entry = by_v1_pos[pos]
                        structural_claimed_v1_pos.add(pos)
                        target_entry["m4_position"] = pos
                    else:
                        # ROW_SPLIT / ROW_ADDED synthetic entry preserving source_v1_position
                        new_e: dict[str, Any] = {
                            "v1_page": pdf_page,
                            "v1_position": None,
                            "source_v1_position": v1p,
                            "m4_position": pos,
                            "m4_row_origin": "M4_STRUCTURAL_SPLIT",
                            "diplomatic_manuscript": copy.deepcopy(
                                by_v1_pos[v1p].get("diplomatic_manuscript")
                            ) if (v1p is not None and v1p in by_v1_pos) else {},
                            "teacher_normalized": None,
                            "active_v2_fields": {},
                            "m4_overlay_resolutions": {},
                            "active_m4_fields": {
                                "L": "",
                                "H": "",
                                "M": "",
                                "R": "",
                                "tone_marks_M": [],
                                "tone_marks_R": [],
                                "m4_applied_tracks": [],
                                "m4_provenance_files": [],
                            },
                        }
                        page_added_entries.append(new_e)
                        target_entry = new_e
                else:
                    pos = _to_int(rec.get("position"))
                    if pos is None:
                        pos = _to_int(rec.get("v1_position"))
                    if pos is not None and pos in by_v1_pos:
                        target_entry = by_v1_pos[pos]
                    elif rec.get("verdict") == "ROW_ADDED" and pos is not None:
                        new_e = {
                            "v1_page": pdf_page,
                            "v1_position": None,
                            "m4_position": pos,
                            "m4_row_origin": "M4_ROW_ADDED",
                            "diplomatic_manuscript": {},
                            "teacher_normalized": None,
                            "active_v2_fields": {},
                            "m4_overlay_resolutions": {},
                            "active_m4_fields": {
                                "L": "",
                                "H": "",
                                "M": "",
                                "R": "",
                                "tone_marks_M": [],
                                "tone_marks_R": [],
                                "m4_applied_tracks": [],
                                "m4_provenance_files": [],
                            },
                        }
                        page_added_entries.append(new_e)
                        target_entry = new_e

                if target_entry is None:
                    track_meta[track_name]["unmatched_records"] += 1
                    continue

                _apply_track_record(target_entry, track_name, rec, fname, fsha, line_no)
                track_meta[track_name]["records_applied"] += 1
                page_overlay_files[fname] = fsha
                page_applied_tracks.add(track_name)

        if page_added_entries:
            m4_added_or_split_total += len(page_added_entries)
            assembled_entries.extend(page_added_entries)

        # Attach optional read-only ink_qa witness
        ink_file, ink_sha, ink_map = _load_ink_read_page(ink_reads_dir, pdf_page)
        if ink_file is not None:
            ink_read_pages_attached += 1

        page_m4_touched = 0
        for ae in assembled_entries:
            if ae["m4_overlay_resolutions"]:
                page_m4_touched += 1
            line_key = _to_int(ae.get("m4_position"))
            if line_key is None:
                line_key = _to_int(ae.get("v1_position"))
            if ink_file is not None and line_key is not None and line_key in ink_map:
                rr = ink_map[line_key]
                ae["ink_qa_witness"] = {
                    "read_file": ink_file,
                    "read_sha256": ink_sha,
                    "line": line_key,
                    "ink": (rr.get("ink") or "").strip(),
                    "verdict": (rr.get("verdict") or "").strip(),
                }
                ink_entries_with_witness += 1
            else:
                ae["ink_qa_witness"] = None

        entries_touched_by_m4 += page_m4_touched
        assembled_entries_total += len(assembled_entries)
        if page_applied_tracks:
            pages_with_m4_overlays += 1

        out_page_doc = copy.deepcopy(page_doc)
        out_page_doc["schema_version"] = PAGE_SCHEMA_VERSION
        page_shifts = _shifts_for_page(pdf_page)
        page_features = list(SPECIAL_MANUSCRIPT_FEATURES.get(pdf_page, []))
        out_page_doc["m4_assembly"] = {
            "version": VERSION,
            "local_only_gitignored_l12": True,
            "source_v2_page_file": vp.name,
            "source_v2_page_sha256": vp_sha,
            "applied_tracks": sorted(page_applied_tracks),
            "source_overlay_sha256s": dict(sorted(page_overlay_files.items())),
            "ink_qa_read_file": ink_file,
            "ink_qa_read_sha256": ink_sha,
            "folio_boundary_shifts": page_shifts,
            "special_manuscript_features": page_features,
            "original_v2_entries": len(orig_entries),
            "m4_added_or_split_entries": len(page_added_entries),
            "assembled_entries": len(assembled_entries),
            "entries_with_m4_overlay": page_m4_touched,
        }
        out_page_doc["entries"] = assembled_entries

        out_page_name = f"v2_m4_p{pdf_page:04d}.json"
        out_page_sha = write_lf_json(out_assembled_dir / out_page_name, out_page_doc)
        manifest_pages.append({
            "pdf_page": pdf_page,
            "file": out_page_name,
            "sha256": out_page_sha,
            "source_v2_page_sha256": vp_sha,
            "applied_tracks": sorted(page_applied_tracks),
            "folio_boundary_shift_ids": [s["shift_id"] for s in page_shifts],
            "special_manuscript_features": page_features,
            "assembled_entries": len(assembled_entries),
            "entries_with_m4_overlay": page_m4_touched,
        })

    # Verify any overlay records whose pdf_page didn't exist in v2_pages_dir are counted as unmatched
    existing_pages = {p["pdf_page"] for p in manifest_pages}
    for track_name, page_map in records_by_track_page.items():
        for pg, recs in page_map.items():
            if pg not in existing_pages:
                track_meta[track_name]["unmatched_records"] += len(recs)

    expected_m4_total = sum(tm["expected_queue_rows"] for tm in track_meta.values())
    resolved_m4_total = sum(tm["resolved_queue_rows"] for tm in track_meta.values())
    applied_m4_total = sum(tm["records_applied"] for tm in track_meta.values())
    unmatched_m4_total = sum(tm["unmatched_records"] for tm in track_meta.values())
    all_tracks_complete = (
        len(track_meta) == len(gk.TRACK_SPECS)
        and all(tm["complete"] for tm in track_meta.values())
        and unmatched_m4_total == 0
        and non_canonical_tone_violations == 0
    )

    manifest_doc = {
        "schema_version": MANIFEST_SCHEMA_VERSION,
        "version": VERSION,
        "local_only_gitignored_l12": True,
        "source_v2_manifest_sha256": v2_manifest_sha,
        "overlay_file_sha256s": dict(sorted(overlay_file_sha256s.items())),
        "counts": {
            "assembled_pages": len(manifest_pages),
            "pages_with_m4_overlays": pages_with_m4_overlays,
            "v1_entries_total": v1_entries_counted,
            "teacher_only_entries_total": teacher_only_entries_counted,
            "original_v2_entries_total": original_v2_entries_total,
            "m4_added_or_split_entries": m4_added_or_split_total,
            "assembled_entries_total": assembled_entries_total,
            "entries_touched_by_m4": entries_touched_by_m4,
            "expected_m4_queue_rows": expected_m4_total,
            "resolved_m4_queue_rows": resolved_m4_total,
            "m4_records_applied": applied_m4_total,
            "m4_records_unmatched": unmatched_m4_total,
        },
        "pages": manifest_pages,
    }
    manifest_path = out_assembled_dir / "M4_ASSEMBLED_MANIFEST.json"
    manifest_sha = write_lf_json(manifest_path, manifest_doc)

    # Git-safe ZERO-UST-text audit receipt (strictly L12-clean)
    summary_doc = {
        "schema_version": SUMMARY_SCHEMA_VERSION,
        "version": VERSION,
        "l12_copyright_firewall": "ZERO_UST_TEXT_IN_SUMMARY; ASSEMBLED_PAGES_LOCAL_ONLY_GITIGNORED",
        "m2_baseline": {
            "v2_manifest_sha256": v2_manifest_sha,
            "manifest_total_v2_pages": v2_manifest_data.get("total_v2_pages", len(manifest_pages)),
            "manifest_v1_entries_total": v2_manifest_data.get("v1_entries_total", v1_entries_counted),
            "manifest_aligned_rows_total": v2_manifest_data.get("aligned_rows_total", original_v2_entries_total),
        },
        "conservation": {
            "assembled_pages": len(manifest_pages),
            "pages_with_m4_overlays": pages_with_m4_overlays,
            "v1_entries_total": v1_entries_counted,
            "teacher_only_entries_total": teacher_only_entries_counted,
            "original_v2_entries_total": original_v2_entries_total,
            "m4_added_or_split_entries": m4_added_or_split_total,
            "assembled_entries_total": assembled_entries_total,
            "entries_touched_by_m4": entries_touched_by_m4,
            "expected_m4_queue_rows": expected_m4_total,
            "resolved_m4_queue_rows": resolved_m4_total,
            "m4_coverage_pct": round(resolved_m4_total / expected_m4_total * 100.0, 2) if expected_m4_total else 0.0,
            "m4_records_applied": applied_m4_total,
            "m4_records_unmatched": unmatched_m4_total,
            "ink_qa_read_pages_attached": ink_read_pages_attached,
            "ink_qa_entries_with_witness": ink_entries_with_witness,
            "all_10_tracks_complete": all_tracks_complete,
        },
        "canonical_tone_counts": dict(sorted(canonical_tone_counts.items())),
        "non_canonical_tone_violations": non_canonical_tone_violations,
        "folio_boundary_shifts_annotated": len(VERIFIED_FOLIO_BOUNDARY_SHIFTS),
        "folio_boundary_shifts": [dict(sh) for sh in VERIFIED_FOLIO_BOUNDARY_SHIFTS],
        "special_manuscript_features_annotated": {
            f"p{k:04d}": v for k, v in sorted(SPECIAL_MANUSCRIPT_FEATURES.items())
        },
        "overlay_file_sha256s": dict(sorted(overlay_file_sha256s.items())),
        "per_track": track_meta,
        "output_manifest": {
            "manifest_file": manifest_path.name,
            "manifest_sha256": manifest_sha,
            "gitignored_per_l12": True,
        },
    }
    write_lf_json(out_summary_path, summary_doc)

    if require_complete and not all_tracks_complete:
        raise RuntimeError(
            f"Incomplete M4 assembly: resolved={resolved_m4_total}/{expected_m4_total}, "
            f"unmatched={unmatched_m4_total}, tone_violations={non_canonical_tone_violations}"
        )
    return summary_doc


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="DHS v2 M4 覆盖层确定性合龙装配器")
    ap.add_argument("--v2-pages-dir", type=Path, default=DEFAULT_V2_PAGES_DIR)
    ap.add_argument("--v2-manifest", type=Path, default=DEFAULT_V2_MANIFEST)
    ap.add_argument("--resolutions-dir", type=Path, default=DEFAULT_RESOLUTIONS_DIR)
    ap.add_argument("--queues-dir", type=Path, default=DEFAULT_QUEUES_DIR)
    ap.add_argument("--ink-reads-dir", type=Path, default=DEFAULT_INK_READS_DIR)
    ap.add_argument("--out-assembled-dir", type=Path, default=DEFAULT_OUT_ASSEMBLED_DIR)
    ap.add_argument("--out-summary", type=Path, default=DEFAULT_OUT_SUMMARY)
    ap.add_argument(
        "--require-complete",
        action="store_true",
        help="要求 10/10 轨道 100% 闭合且 0 unmatched，否则返回退出码 1",
    )
    args = ap.parse_args(argv)

    try:
        summary = assemble_release(
            v2_pages_dir=args.v2_pages_dir,
            v2_manifest_path=args.v2_manifest,
            resolutions_dir=args.resolutions_dir,
            queues_dir=args.queues_dir,
            ink_reads_dir=args.ink_reads_dir,
            out_assembled_dir=args.out_assembled_dir,
            out_summary_path=args.out_summary,
            require_complete=args.require_complete,
        )
    except Exception as exc:
        print(f"[M4 ASSEMBLE ERROR] {exc}", file=sys.stderr)
        return 1

    c = summary["conservation"]
    print(
        f"[M4 ASSEMBLE v{VERSION}] pages={c['assembled_pages']} "
        f"v1_entries={c['v1_entries_total']} orig_v2={c['original_v2_entries_total']} "
        f"added_or_split={c['m4_added_or_split_entries']} assembled={c['assembled_entries_total']} "
        f"m4_queue={c['resolved_m4_queue_rows']}/{c['expected_m4_queue_rows']} ({c['m4_coverage_pct']}%) "
        f"applied={c['m4_records_applied']} unmatched={c['m4_records_unmatched']} "
        f"ink_pages={c['ink_qa_read_pages_attached']} complete={c['all_10_tracks_complete']}"
    )
    return 0 if (c["m4_records_unmatched"] == 0 and summary["non_canonical_tone_violations"] == 0) else 1


if __name__ == "__main__":
    raise SystemExit(main())
