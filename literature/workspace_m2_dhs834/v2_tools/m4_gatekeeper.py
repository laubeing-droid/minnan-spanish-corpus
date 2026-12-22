#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS v2 — M4 覆盖层独立只读门禁 v1.0 (m4_gatekeeper.py)
======================================================
治理依据：docs/GATE_AMENDMENT_PROTOCOL.md 五标准：
  - S1 系统性缺陷门槛（LF/JSON、L12 版权防火墙、8 调码白名单、队列守恒与覆盖）
  - S2 只加严不放松
  - S3 渐进启用（默认审计模式在空 m4_resolutions/ 下平滑通过；--require-track 强制闭合）
  - S4 版本化留痕
  - S5 裁判与修复绝对分离（严格只读，永不写盘、永不创建目录、永不自动修复）

Version history:
  - v1.0 (2026-12-22): 初始版本，落地 M4-G1 (格式与 LF)、M4-G2 (L12 版权防火墙)、
    M4-G3 (8 调码规范白名单)、M4-G4 (全轨道队列守恒、去重与枚举校验) 及进度表输出。

退出码契约（不可绕过）：
  0 = 全部已落盘轨道（及所有 --require-track 必选轨道）门禁通过
  1 = 数据校验 / L12 防火墙 / 调码白名单 / 队列守恒 / 必选轨道缺失失败
  2 = 契约错误（queues 目录或对应队列文件缺失/损坏、未知 --require-track 轨道名）

用法：
  python -X utf8 m4_gatekeeper.py
  python -X utf8 m4_gatekeeper.py --require-track supplement_p0030_0035 --require-track r_boundary_p0455
  python -X utf8 m4_gatekeeper.py --json
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

VERSION = "1.0"
SCHEMA_VERSION = "m4_gatekeeper_v1.0"

TOOLS_DIR = Path(__file__).resolve().parent
M2_DIR = TOOLS_DIR.parent
CORPUS_DIR = M2_DIR / "v2_corpus"
DEFAULT_RESOLUTIONS_DIR = CORPUS_DIR / "m4_resolutions"
DEFAULT_QUEUES_DIR = CORPUS_DIR / "queues"

# M4-G2: L12 版权防火墙 —— 严禁在 M4 覆盖层嵌入教师逐字原文；仅允许指针字段 teacher_record_id
FORBIDDEN_TEACHER_KEYS = frozenset({
    "teacher_H",
    "teacher_M",
    "teacher_raw_line",
    "teacher_text",
    "ipa_raw",
})
ALLOWED_POINTER_KEYS = frozenset({"teacher_record_id"})

# M4-G3: 规范 8 调码唯一白名单
CANONICAL_TONE_CODES = frozenset({
    "T00 (無標號)",
    "T01 (升斜)",
    "T02 (降斜)",
    "T03 (尖頂帽)",
    "T04 (凹角)",
    "T05 (平橫)",
    "T06/T07 (交叉入聲號)",
    "T99 (污損難辨)",
})
TONE_LIST_FIELDS = (
    "tone_marks_M",
    "tone_marks_R",
    "resolved_tone_marks_M",
    "resolved_tone_marks_R",
)

# M4-G4: 轨道枚举与范围常量
TODO_8_PAGES = frozenset({901, 905, 940, 961, 962, 974, 1014, 1026})

VERDICTS_SUPPLEMENT = frozenset({
    "V1_CONFIRMED",
    "INK_CORRECTED",
    "UNCLEAR",
    "ROW_ADDED",
    "ROW_MERGED",
})
R_STATUS_BOUNDARY = frozenset({
    "MANDARIN_PRESENT",
    "CUTOFF_BLANK",
    "PARTIAL_STROKE_UNFINISHED",
    "UNCLEAR",
})
R_OVERFLOW_CLASSES = frozenset({
    "DAMAGE_OR_EMPTY_MARKER",
    "SPANISH_GLOSS_OVERFLOW",
    "HOKKIEN_ALT_READING_OVERFLOW",
    "HANZI_OR_PUNCT_NOISE",
    "NEEDS_VISUAL_SPOTCHECK",
})
VERDICTS_STRUCTURAL = frozenset({
    "V1_CONFIRMED",
    "INK_CORRECTED",
    "UNCLEAR",
    "ROW_ADDED",
    "ROW_MERGED",
    "ROW_SPLIT",
    "ALIGNED",
    "COLUMN_SHIFT_RESTORED",
    "TEACHER_ONLY_MAPPED",
    "V1_ONLY_CONFIRMED",
    "BOUNDARY_SHIFT",
})
VERDICTS_GENERIC_M4 = frozenset({
    "V1_CONFIRMED",
    "INK_CORRECTED",
    "UNCLEAR",
    "ROW_ADDED",
    "ROW_MERGED",
    "ROW_SPLIT",
    "BLANK_CONFIRMED",
    "TEACHER_ONLY_MAPPED",
    "V1_ONLY_CONFIRMED",
})


class ContractError(Exception):
    """契约错误（对应退出码 2）。"""


def _load_queue_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        raise ContractError(f"Missing queue file: {path}")
    try:
        raw = path.read_bytes()
        text = raw.decode("utf-8")
    except Exception as exc:
        raise ContractError(f"Failed to decode queue file {path}: {exc}") from exc
    rows: list[dict[str, Any]] = []
    for idx, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except Exception as exc:
            raise ContractError(f"Corrupt queue JSONL {path.name}:{idx}: {exc}") from exc
        if not isinstance(obj, dict):
            raise ContractError(f"Queue row is not a JSON object {path.name}:{idx}")
        rows.append(obj)
    return rows


def _to_int(val: Any) -> int | None:
    if isinstance(val, bool) or val is None:
        return None
    if isinstance(val, int):
        return val
    if isinstance(val, str) and val.strip().lstrip("-").isdigit():
        return int(val.strip())
    return None


def _key_page_pos(rec: dict[str, Any]) -> tuple[int, int] | None:
    p = _to_int(rec.get("pdf_page"))
    pos = _to_int(rec.get("position"))
    if pos is None:
        pos = _to_int(rec.get("v1_position"))
    if p is None or pos is None:
        return None
    return (p, pos)


def _key_page_tid(rec: dict[str, Any]) -> tuple[int, str] | None:
    p = _to_int(rec.get("pdf_page"))
    tid = rec.get("teacher_record_id")
    if p is None or not isinstance(tid, str) or not tid.strip():
        return None
    return (p, tid.strip())


def _q_uncovered_pages(qdir: Path, pages: set[int]) -> set[tuple[int, int]]:
    rows = _load_queue_jsonl(qdir / "UNCOVERED_PAGES_QUEUE.jsonl")
    out: set[tuple[int, int]] = set()
    for r in rows:
        p = _to_int(r.get("pdf_page"))
        pos = _to_int(r.get("position"))
        if p in pages and pos is not None:
            out.add((p, pos))
    return out


def _q_r_boundary(qdir: Path) -> set[tuple[int, int]]:
    rows = _load_queue_jsonl(qdir / "R_BOUNDARY_FOLIO421_QUEUE.jsonl")
    out: set[tuple[int, int]] = set()
    for r in rows:
        k = _key_page_pos(r)
        if k is not None:
            out.add(k)
    return out


def _q_dirty_tone(qdir: Path) -> set[tuple[int, int]]:
    rows = _load_queue_jsonl(qdir / "DIRTY_TONE_LEGACY_QUEUE.jsonl")
    out: set[tuple[int, int]] = set()
    for r in rows:
        k = _key_page_pos(r)
        if k is not None:
            out.add(k)
    return out


def _q_r_overflow(qdir: Path) -> set[tuple[int, int]]:
    rows = _load_queue_jsonl(qdir / "R_OVERFLOW_AUDIT_QUEUE.jsonl")
    out: set[tuple[int, int]] = set()
    for r in rows:
        k = _key_page_pos(r)
        if k is not None:
            out.add(k)
    return out


def _q_structural_todo_8p(qdir: Path) -> set[tuple[int, int]]:
    sa_rows = _load_queue_jsonl(qdir / "STRUCTURAL_ALIGN_QUEUE.jsonl")
    lr_rows = _load_queue_jsonl(qdir / "LR_HIGH_RISK_QUEUE.jsonl")
    out: set[tuple[int, int]] = set()
    for r in sa_rows:
        p = _to_int(r.get("pdf_page"))
        pos = _to_int(r.get("v1_position"))
        if p in TODO_8_PAGES and pos is not None:
            out.add((p, pos))
    for r in lr_rows:
        p = _to_int(r.get("pdf_page"))
        pos = _to_int(r.get("position"))
        reasons = r.get("reasons") or []
        if p == 1014 and pos is not None and "LR1_V1_COLUMN_SHIFT" in reasons:
            out.add((p, pos))
    return out


def _q_lr1_r_pre421(qdir: Path) -> set[tuple[int, int]]:
    rows = _load_queue_jsonl(qdir / "LR_HIGH_RISK_QUEUE.jsonl")
    out: set[tuple[int, int]] = set()
    for r in rows:
        reasons = r.get("reasons") or []
        folio = _to_int(r.get("folio"))
        k = _key_page_pos(r)
        if "LR1_R_UNCERTAIN_OR_EMPTY" in reasons and folio is not None and folio <= 421 and k is not None:
            out.add(k)
    return out


def _q_lr3_teacher_only(qdir: Path) -> set[tuple[int, str]]:
    rows = _load_queue_jsonl(qdir / "LR_HIGH_RISK_QUEUE.jsonl")
    out: set[tuple[int, str]] = set()
    for r in rows:
        reasons = r.get("reasons") or []
        k = _key_page_tid(r)
        if "LR3_TEACHER_ONLY_ROW_MISSING_LR" in reasons and k is not None:
            out.add(k)
    return out


def _q_uncovered_entries(qdir: Path) -> set[tuple[int, int]]:
    rows = _load_queue_jsonl(qdir / "UNCOVERED_ENTRIES_QUEUE.jsonl")
    out: set[tuple[int, int]] = set()
    for r in rows:
        k = _key_page_pos(r)
        if k is not None:
            out.add(k)
    return out


def _q_lr1_l_high_risk(qdir: Path) -> set[tuple[int, int]]:
    rows = _load_queue_jsonl(qdir / "LR_HIGH_RISK_QUEUE.jsonl")
    out: set[tuple[int, int]] = set()
    for r in rows:
        reasons = r.get("reasons") or []
        k = _key_page_pos(r)
        if "LR1_L_UNCERTAIN_OR_EMPTY" in reasons and k is not None:
            out.add(k)
    return out


@dataclass(frozen=True)
class TrackSpec:
    name: str
    wave: str
    file_prefix: str
    queue_files: tuple[str, ...]
    queue_loader: Callable[[Path], set[Any]]
    key_extractor: Callable[[dict[str, Any]], Any]
    enum_field: str | None = None
    enum_alt_fields: tuple[str, ...] = ()
    enum_allowed: frozenset[str] = field(default_factory=frozenset)
    enum_required: bool = False
    required_fields: tuple[str, ...] = ()
    allow_extra_verdicts: frozenset[str] = frozenset({"ROW_ADDED"})
    allowed_pages: frozenset[int] | None = None
    allow_sharded: bool = False


TRACK_SPECS: tuple[TrackSpec, ...] = (
    TrackSpec(
        name="supplement_p0030_0035",
        wave="Wave1",
        file_prefix="m4_supplement_p0030_0035",
        queue_files=("UNCOVERED_PAGES_QUEUE.jsonl",),
        queue_loader=lambda qd: _q_uncovered_pages(qd, set(range(30, 36))),
        key_extractor=_key_page_pos,
        enum_field="verdict",
        enum_allowed=VERDICTS_SUPPLEMENT,
        enum_required=True,
        allow_extra_verdicts=frozenset({"ROW_ADDED"}),
        allowed_pages=frozenset(range(30, 36)),
    ),
    TrackSpec(
        name="supplement_p0036_0040",
        wave="Wave1",
        file_prefix="m4_supplement_p0036_0040",
        queue_files=("UNCOVERED_PAGES_QUEUE.jsonl",),
        queue_loader=lambda qd: _q_uncovered_pages(qd, set(range(36, 41))),
        key_extractor=_key_page_pos,
        enum_field="verdict",
        enum_allowed=VERDICTS_SUPPLEMENT,
        enum_required=True,
        allow_extra_verdicts=frozenset({"ROW_ADDED"}),
        allowed_pages=frozenset(range(36, 41)),
    ),
    TrackSpec(
        name="r_boundary_p0455",
        wave="Wave1",
        file_prefix="m4_r_boundary_p0455",
        queue_files=("R_BOUNDARY_FOLIO421_QUEUE.jsonl",),
        queue_loader=_q_r_boundary,
        key_extractor=_key_page_pos,
        enum_field="r_status",
        enum_allowed=R_STATUS_BOUNDARY,
        enum_required=True,
        allow_extra_verdicts=frozenset({"ROW_ADDED"}),
        allowed_pages=frozenset({455}),
    ),
    TrackSpec(
        name="dirty_tone_14p",
        wave="Wave1",
        file_prefix="m4_dirty_tone_14p",
        queue_files=("DIRTY_TONE_LEGACY_QUEUE.jsonl",),
        queue_loader=_q_dirty_tone,
        key_extractor=_key_page_pos,
        required_fields=("resolved_tone_marks_M", "resolved_tone_marks_R"),
        allow_extra_verdicts=frozenset({"ROW_ADDED"}),
    ),
    TrackSpec(
        name="r_overflow_audit_1263",
        wave="Wave1",
        file_prefix="m4_r_overflow_audit_1263",
        queue_files=("R_OVERFLOW_AUDIT_QUEUE.jsonl",),
        queue_loader=_q_r_overflow,
        key_extractor=_key_page_pos,
        enum_field="classification",
        enum_alt_fields=("category", "r_class", "verdict"),
        enum_allowed=R_OVERFLOW_CLASSES,
        enum_required=True,
        allow_extra_verdicts=frozenset({"ROW_ADDED"}),
    ),
    TrackSpec(
        name="structural_todo_8p",
        wave="Wave1",
        file_prefix="m4_structural_todo_8p",
        queue_files=("STRUCTURAL_ALIGN_QUEUE.jsonl", "LR_HIGH_RISK_QUEUE.jsonl"),
        queue_loader=_q_structural_todo_8p,
        key_extractor=_key_page_pos,
        enum_field="verdict",
        enum_allowed=VERDICTS_STRUCTURAL,
        enum_required=False,
        allow_extra_verdicts=frozenset({"ROW_ADDED", "ROW_SPLIT", "TEACHER_ONLY_MAPPED"}),
        allowed_pages=TODO_8_PAGES,
    ),
    TrackSpec(
        name="lr1_r_pre421",
        wave="Future",
        file_prefix="m4_lr1_r_pre421",
        queue_files=("LR_HIGH_RISK_QUEUE.jsonl",),
        queue_loader=_q_lr1_r_pre421,
        key_extractor=_key_page_pos,
        enum_field="verdict",
        enum_allowed=VERDICTS_GENERIC_M4,
        enum_required=False,
        allow_extra_verdicts=frozenset({"ROW_ADDED"}),
        allow_sharded=True,
    ),
    TrackSpec(
        name="lr3_teacher_only",
        wave="Future",
        file_prefix="m4_lr3_teacher_only",
        queue_files=("LR_HIGH_RISK_QUEUE.jsonl",),
        queue_loader=_q_lr3_teacher_only,
        key_extractor=_key_page_tid,
        enum_field="verdict",
        enum_allowed=VERDICTS_GENERIC_M4,
        enum_required=False,
        allow_extra_verdicts=frozenset({"ROW_ADDED"}),
        allow_sharded=True,
    ),
    TrackSpec(
        name="uncovered_entries",
        wave="Future",
        file_prefix="m4_uncovered_entries",
        queue_files=("UNCOVERED_ENTRIES_QUEUE.jsonl",),
        queue_loader=_q_uncovered_entries,
        key_extractor=_key_page_pos,
        enum_field="verdict",
        enum_allowed=VERDICTS_GENERIC_M4,
        enum_required=False,
        allow_extra_verdicts=frozenset({"ROW_ADDED"}),
        allow_sharded=True,
    ),
    TrackSpec(
        name="lr1_l_high_risk",
        wave="Future",
        file_prefix="m4_lr1_l_high_risk",
        queue_files=("LR_HIGH_RISK_QUEUE.jsonl",),
        queue_loader=_q_lr1_l_high_risk,
        key_extractor=_key_page_pos,
        enum_field="verdict",
        enum_allowed=VERDICTS_GENERIC_M4,
        enum_required=False,
        allow_extra_verdicts=frozenset({"ROW_ADDED"}),
        allow_sharded=True,
    ),
)

TRACK_BY_NAME: dict[str, TrackSpec] = {t.name: t for t in TRACK_SPECS}


def _match_track_files(jsonl_files: list[Path], spec: TrackSpec) -> list[Path]:
    exact = f"{spec.file_prefix}.jsonl"
    shard_prefix = f"{spec.file_prefix}_"
    matched: list[Path] = []
    for p in jsonl_files:
        if p.name == exact:
            matched.append(p)
        elif spec.allow_sharded and p.name.startswith(shard_prefix) and p.name.endswith(".jsonl"):
            matched.append(p)
    return matched


def _find_forbidden_keys(obj: Any, path: str = "") -> list[str]:
    hits: list[str] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            full = f"{path}.{k}" if path else str(k)
            if k in FORBIDDEN_TEACHER_KEYS:
                hits.append(full)
            hits.extend(_find_forbidden_keys(v, full))
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            hits.extend(_find_forbidden_keys(item, f"{path}[{i}]"))
    return hits


def run_m4_gatekeeper(
    resolutions_dir: Path | None = None,
    queues_dir: Path | None = None,
    require_tracks: list[str] | None = None,
) -> tuple[int, dict[str, Any]]:
    """
    严格只读执行 M4-G1..M4-G4 门禁审计。
    返回 (exit_code, report_dict)，永不写盘或修改任何文件。
    """
    rdir = resolutions_dir or DEFAULT_RESOLUTIONS_DIR
    qdir = queues_dir or DEFAULT_QUEUES_DIR
    req_list = list(require_tracks or [])

    if not qdir.is_dir():
        raise ContractError(f"Queues directory not found: {qdir}")

    unknown_req = [t for t in req_list if t not in TRACK_BY_NAME]
    if unknown_req:
        raise ContractError(
            f"Unknown --require-track name(s): {unknown_req}. "
            f"Valid tracks: {sorted(TRACK_BY_NAME.keys())}"
        )

    req_set = set(req_list)
    jsonl_files = sorted(rdir.glob("*.jsonl")) if rdir.is_dir() else []

    g1_failures: list[str] = []
    g2_failures: list[str] = []
    g3_failures: list[str] = []
    g4_failures: list[str] = []

    parsed_by_file: dict[Path, list[tuple[int, dict[str, Any]]]] = {}

    # ── M4-G1: Format & LF-only + UTF-8 JSONL parse ──
    for jf in jsonl_files:
        raw = jf.read_bytes()
        crlf_count = raw.count(b"\r\n")
        cr_only = raw.count(b"\r") - crlf_count
        if crlf_count > 0 or cr_only > 0:
            g1_failures.append(
                f"{jf.name}: non-LF line endings detected (crlf={crlf_count}, cr={cr_only})"
            )
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            g1_failures.append(f"{jf.name}: invalid UTF-8 ({exc})")
            parsed_by_file[jf] = []
            continue

        file_rows: list[tuple[int, dict[str, Any]]] = []
        for line_no, line in enumerate(text.splitlines(), 1):
            if not line.strip():
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as exc:
                g1_failures.append(f"{jf.name}:{line_no}: JSONDecodeError ({exc})")
                continue
            if not isinstance(obj, dict):
                g1_failures.append(f"{jf.name}:{line_no}: JSON line must be an object, got {type(obj).__name__}")
                continue
            file_rows.append((line_no, obj))
        parsed_by_file[jf] = file_rows

    # ── M4-G2 (L12 Firewall) & M4-G3 (Canonical 8 Tone Codes) across EVERY *.jsonl ──
    for jf, file_rows in parsed_by_file.items():
        for line_no, obj in file_rows:
            # M4-G2
            bad_keys = _find_forbidden_keys(obj)
            if bad_keys:
                g2_failures.append(
                    f"{jf.name}:{line_no}: L12 forbidden teacher key(s) {bad_keys}"
                )
            # M4-G3
            for tf in TONE_LIST_FIELDS:
                if tf not in obj:
                    continue
                val = obj[tf]
                if not isinstance(val, list):
                    g3_failures.append(
                        f"{jf.name}:{line_no}: field '{tf}' must be a list of canonical tone codes, got {type(val).__name__}"
                    )
                    continue
                for idx, code in enumerate(val):
                    if not isinstance(code, str) or code not in CANONICAL_TONE_CODES:
                        g3_failures.append(
                            f"{jf.name}:{line_no}: field '{tf}[{idx}]' non-canonical tone code {code!r}"
                        )

    # ── M4-G4: Queue Conservation, Duplicate Check, Enum Validation & Track Coverage ──
    matched_files_all: set[Path] = set()
    track_reports: list[dict[str, Any]] = []

    for spec in TRACK_SPECS:
        tfiles = _match_track_files(jsonl_files, spec)
        matched_files_all.update(tfiles)
        is_present = len(tfiles) > 0
        is_required = spec.name in req_set

        # 决定是否加载队列：轨道已落盘、必选轨道、或磁盘上存在全部所需队列文件
        queues_exist = all((qdir / qf).is_file() for qf in spec.queue_files)
        expected_keys: set[Any] | None = None
        if is_present or is_required or queues_exist:
            expected_keys = spec.queue_loader(qdir)

        total_expected = len(expected_keys) if expected_keys is not None else 0

        if not is_present:
            status = "MISSING_REQUIRED" if is_required else "PENDING"
            if is_required:
                g4_failures.append(
                    f"track '{spec.name}': required track has no resolution file in {rdir}"
                )
            track_reports.append({
                "track": spec.name,
                "wave": spec.wave,
                "status": status,
                "required": is_required,
                "files": [],
                "expected": total_expected,
                "resolved": 0,
                "added": 0,
                "missing": total_expected if is_required else 0,
                "duplicates": 0,
                "violations": 1 if is_required else 0,
            })
            continue

        assert expected_keys is not None
        seen_keys: dict[Any, str] = {}
        dup_count = 0
        added_keys: list[Any] = []
        track_viols: list[str] = []

        for jf in tfiles:
            for line_no, obj in parsed_by_file.get(jf, []):
                loc = f"{jf.name}:{line_no}"
                key = spec.key_extractor(obj)
                if key is None:
                    track_viols.append(f"{loc}: missing/invalid primary key for track '{spec.name}'")
                    continue
                if key in seen_keys:
                    dup_count += 1
                    track_viols.append(
                        f"{loc}: duplicate key {key} (first seen at {seen_keys[key]})"
                    )
                else:
                    seen_keys[key] = loc

                # Required fields check
                for rf in spec.required_fields:
                    if rf not in obj:
                        track_viols.append(f"{loc}: missing required field '{rf}'")

                # Enum check
                if spec.enum_field is not None:
                    candidate_fields = (spec.enum_field,) + spec.enum_alt_fields
                    found_field = next((cf for cf in candidate_fields if cf in obj), None)
                    if found_field is None:
                        if spec.enum_required:
                            track_viols.append(
                                f"{loc}: missing required enum field '{spec.enum_field}'"
                            )
                    else:
                        ev = obj[found_field]
                        if not isinstance(ev, str) or ev not in spec.enum_allowed:
                            track_viols.append(
                                f"{loc}: invalid {found_field}={ev!r} (allowed: {sorted(spec.enum_allowed)})"
                            )

                # Extra key check
                if key not in expected_keys:
                    verdict = obj.get("verdict")
                    page_num = _to_int(obj.get("pdf_page"))
                    page_ok = spec.allowed_pages is None or (page_num in spec.allowed_pages)
                    if isinstance(verdict, str) and verdict in spec.allow_extra_verdicts and page_ok:
                        added_keys.append(key)
                    else:
                        track_viols.append(
                            f"{loc}: unexpected key {key} not in queue "
                            f"(verdict={verdict!r}, allowed_extra={sorted(spec.allow_extra_verdicts)})"
                        )

        covered_keys = set(seen_keys.keys()) & expected_keys
        missing_keys = sorted(expected_keys - set(seen_keys.keys()), key=str)
        if missing_keys:
            sample = missing_keys[:8]
            track_viols.append(
                f"track '{spec.name}': missing {len(missing_keys)}/{total_expected} queued key(s), sample={sample}"
            )

        g4_failures.extend(track_viols)
        track_status = "PASS" if not track_viols else "FAIL"
        track_reports.append({
            "track": spec.name,
            "wave": spec.wave,
            "status": track_status,
            "required": is_required,
            "files": [p.name for p in tfiles],
            "expected": total_expected,
            "resolved": len(covered_keys),
            "added": len(added_keys),
            "missing": len(missing_keys),
            "duplicates": dup_count,
            "violations": len(track_viols),
        })

    unmapped_files = [p.name for p in jsonl_files if p not in matched_files_all]

    all_ok = not (g1_failures or g2_failures or g3_failures or g4_failures)
    exit_code = 0 if all_ok else 1

    report = {
        "schema_version": SCHEMA_VERSION,
        "version": VERSION,
        "resolutions_dir": str(rdir),
        "queues_dir": str(qdir),
        "require_tracks": req_list,
        "jsonl_files_scanned": len(jsonl_files),
        "unmapped_jsonl_files": unmapped_files,
        "gates": {
            "M4-G1_format_lf": {"passed": len(g1_failures) == 0, "failures": g1_failures},
            "M4-G2_l12_firewall": {"passed": len(g2_failures) == 0, "failures": g2_failures},
            "M4-G3_tone_whitelist": {"passed": len(g3_failures) == 0, "failures": g3_failures},
            "M4-G4_queue_conservation": {"passed": len(g4_failures) == 0, "failures": g4_failures},
        },
        "tracks": track_reports,
        "passed": all_ok,
        "exit_code": exit_code,
    }
    return exit_code, report


def format_report(report: dict[str, Any]) -> str:
    lines: list[str] = [
        "=" * 78,
        f"DHS v2 M4 覆盖层独立只读门禁 m4_gatekeeper.py v{report['version']} (M4-G1..M4-G4)",
        "=" * 78,
        f"  resolutions_dir : {report['resolutions_dir']}",
        f"  queues_dir      : {report['queues_dir']}",
        f"  files scanned   : {report['jsonl_files_scanned']} (*.jsonl)",
    ]
    if report["require_tracks"]:
        lines.append(f"  require_tracks  : {', '.join(report['require_tracks'])}")
    if report["unmapped_jsonl_files"]:
        lines.append(f"  unmapped_jsonl  : {', '.join(report['unmapped_jsonl_files'])}")

    lines.append("")
    for gname, gdata in report["gates"].items():
        tag = "PASS" if gdata["passed"] else "FAIL"
        lines.append(f"[{gname}] {tag} ({len(gdata['failures'])} issue(s))")
        for msg in gdata["failures"][:20]:
            lines.append(f"  - {msg}")
        if len(gdata["failures"]) > 20:
            lines.append(f"  ... ({len(gdata['failures']) - 20} more)")

    lines.append("")
    lines.append("Track Progress Table:")
    lines.append(f"  {'Track':<26} {'Wave':<6} {'Status':<16} {'Resolved/Total':>15} {'Added':>6} {'Files'}")
    lines.append("  " + "-" * 74)
    total_res = 0
    total_exp = 0
    for tr in report["tracks"]:
        total_res += tr["resolved"]
        total_exp += tr["expected"]
        ratio = f"{tr['resolved']}/{tr['expected']}"
        fstr = ", ".join(tr["files"]) if tr["files"] else "-"
        lines.append(
            f"  {tr['track']:<26} {tr['wave']:<6} {tr['status']:<16} {ratio:>15} {tr['added']:>6} {fstr}"
        )
    lines.append("  " + "-" * 74)
    pct = (total_res / total_exp * 100.0) if total_exp > 0 else 0.0
    lines.append(f"  {'TOTAL':<26} {'ALL':<6} {'':<16} {f'{total_res}/{total_exp}':>15} ({pct:.1f}%)")
    lines.append("")
    verdict_str = "PASS (exit 0)" if report["passed"] else "FAIL (exit 1)"
    lines.append(f"[M4 GATE RESULT] {verdict_str}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="DHS v2 M4 覆盖层独立只读门禁 (M4-G1..M4-G4，严格只读)"
    )
    ap.add_argument(
        "--resolutions-dir",
        type=Path,
        default=DEFAULT_RESOLUTIONS_DIR,
        help="M4 覆盖层 JSONL 目录（默认 v2_corpus/m4_resolutions）",
    )
    ap.add_argument(
        "--queues-dir",
        type=Path,
        default=DEFAULT_QUEUES_DIR,
        help="v2 队列目录（默认 v2_corpus/queues）",
    )
    ap.add_argument(
        "--require-track",
        action="append",
        default=[],
        help="必选闭合轨道名（可多次传参或逗号分隔），缺失即判 FAIL (exit 1)",
    )
    ap.add_argument(
        "--json",
        dest="as_json",
        action="store_true",
        help="以 JSON 格式输出审计报告",
    )
    args = ap.parse_args(argv)

    req_tracks: list[str] = []
    for item in args.require_track:
        for part in item.split(","):
            p = part.strip()
            if p:
                req_tracks.append(p)

    try:
        code, report = run_m4_gatekeeper(
            resolutions_dir=args.resolutions_dir,
            queues_dir=args.queues_dir,
            require_tracks=req_tracks,
        )
    except ContractError as exc:
        if args.as_json:
            print(json.dumps({"error": str(exc), "exit_code": 2}, ensure_ascii=False, indent=2))
        else:
            print(f"[CONTRACT-ERROR] {exc}")
            print("[M4 GATE RESULT] exit 2 (契约错误)")
        return 2

    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(format_report(report))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
