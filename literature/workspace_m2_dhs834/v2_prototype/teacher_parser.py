#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS 管线 v2 原型 — Stage 1：只读教师样本不可变快照解析器 (teacher_parser.py)
===========================================================================
铁律：
  1. 对 `docs/《西班牙—华语辞典》(Dictionario Hispánico Sinicum, UST).md` 严格只读，永不回写。
  2. 产出不可变结构化快照 `teacher_snapshot.jsonl` + `teacher_snapshot_manifest.json`
     + 阶段检查点 `checkpoint_stage1_teacher.json`，全部落盘于隔离目录 `v2_prototype/snapshots/`。
  3. 完整保留原文行号 (`source_line_no`) 与原始行 (`raw_line`)，绝不做净化改写或顺手补字。
  4. 教师体例标记 `*` / `□` / `〔原图字 Gxxx〕` 标注为 `adjudicated_non_todo: true`（已裁定终态）。
  5. 非破坏性处理原论文 5 处叶码错漏：
     - 3 处显式错印重映射 effective_folio：18->184、472->473、1089->1090（保留 raw_section_folio）
     - 2 处漏印叶号并页打标提示：733 (含 734)、922 (含 923)
  6. 失败必非零退出，禁止假 PASS。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from collections import Counter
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

DEFAULT_UST_PATH = (
    WORKSPACE_ROOT
    / "docs"
    / "《西班牙—华语辞典》(Dictionario Hispánico Sinicum, UST).md"
)
DEFAULT_OUT_DIR = PROTOTYPE_DIR / "snapshots"

END_MARKER = "<!-- WU_TRANSCRIPTION_END -->"

# 显式登记的 3 处原论文叶号排印错漏（只映射 effective_folio，不修改只读 UST.md）
FOLIO_REMAP_TRIGGERS = {
    18: {
        "pattern": re.compile(r"^P18\s+掇屎"),
        "target_folio": 184,
        "note": "REMAP_P18_TO_P184_PRINT_TYPO",
        "evidence": "校对附记：原论文 p210 将 P184 漏印尾数 4 误作 P18，合并入第 18 节第 20 行起。",
    },
    472: {
        "pattern": re.compile(r"^⁴⁷³\s*"),
        "target_folio": 473,
        "note": "REMAP_SUP473_TO_P473_PRINT_TYPO",
        "evidence": "校对附记：原论文 p252 将 P473 漏印字母 P 且上标化作 ⁴⁷³，合并入第 472 节。",
    },
    1089: {
        "pattern": re.compile(r"^P1089\s+無量"),
        "target_folio": 1090,
        "note": "REMAP_DUP_P1089_TO_P1090_PRINT_TYPO",
        "evidence": "校对附记：原论文 p342 第二个 P1089（無量起）实为印刷页 P1090。",
    },
}

# 2 处原论文漏印手稿页号导致两叶连续并入同一节（不凭猜测硬切，打标提示对齐器联合检索）
MERGED_TWO_FOLIOS_HINTS = {
    733: [733, 734],
    922: [922, 923],
}

# 汉字区定义：基本区 + Ext A + 兼容区(含 﨑 U+FA11) + Ext B..I + 〇 + 部首/IDS
CJK_CHAR_CLASS = (
    r"\u3007\u2e80-\u2eff\u2f00-\u2fdf\u2ff0-\u2fff"
    r"\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
    r"\U00020000-\U0003ffff"
)

# 单个汉字侧单元：内嵌图字占位 | CJK 字符 | 方框 □ | 紧接于 □ 或首位的星号 *
HANZI_UNIT = rf"(?:〔原图字\s*G\d+〕|[{CJK_CHAR_CLASS}]|□)"
LEADING_HANZI_RE = re.compile(
    rf"^(?P<hanzi>(?:{HANZI_UNIT}(?:\s*\*)?)(?:\s*{HANZI_UNIT}(?:\s*\*)?)*)\s*(?P<rest>.*)$"
)
# 行首仅 *（无其他汉字且后接拉丁或空白）
LEADING_STAR_ONLY_RE = re.compile(r"^(?P<hanzi>\*)\s+(?P<rest>.+)$")

PAGE_PREFIX_RE = re.compile(r"^(?P<prefix>(?:[Pp]\d+|⁴⁷³)\s*)")
G_ID_RE = re.compile(r"〔原图字\s*(G\d+)〕")
# 匹配单个 [IPA] 或原排印双括号 [[IPA]
IPA_SPAN_RE = re.compile(r"(?P<open>\[+)(?P<ipa>[^\[\]]*)\]")


def atomic_write_bytes(path: Path, data: bytes) -> str:
    """原子落盘（临时文件 + os.replace），返回写入字节的 SHA-256。"""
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
        raise OSError(f"原子写盘字节校验失败: {path}")
    return hashlib.sha256(written).hexdigest()


def parse_g_index(tail_text: str) -> Dict[str, Dict[str, Any]]:
    """解析文末 `## 内嵌字形原图索引` Markdown 表格。"""
    g_index: Dict[str, Dict[str, Any]] = {}
    row_re = re.compile(
        r"^\|\s*(G\d+)\s*\|\s*(\d+)\s*\|\s*([0-9.,\s]+)\s*\|\s*(\d+)\s*\|$"
    )
    for raw_ln in tail_text.splitlines():
        m = row_re.match(raw_ln.strip())
        if not m:
            continue
        gid, pdf_pg, xy_str, count = m.group(1), int(m.group(2)), m.group(3).strip(), int(m.group(4))
        parts = [p.strip() for p in xy_str.split(",")]
        coords = [float(p) for p in parts] if len(parts) == 2 else xy_str
        g_index[gid] = {
            "first_thesis_pdf_page": pdf_pg,
            "top_left_pt": coords,
            "occurrences_in_index": count,
        }
    return g_index


def split_hanzi_and_rom(chunk: str, allow_star_only: bool = False) -> Tuple[str, str]:
    """从片段开头切出汉字部分（保留字间空格与 G/□/* 标记）与罗马字部分。"""
    s = chunk.strip()
    if not s:
        return "", ""
    m = LEADING_HANZI_RE.match(s)
    if m:
        return m.group("hanzi").strip(), m.group("rest").strip()
    if allow_star_only:
        m2 = LEADING_STAR_ONLY_RE.match(s)
        if m2:
            return m2.group("hanzi").strip(), m2.group("rest").strip()
    return "", s


def parse_entry_line(
    raw_line: str,
    raw_section_folio: int,
    effective_folio: int,
    source_line_no: int,
    line_idx_in_section: int,
    line_idx_in_folio: int,
    folio_remap_note: Optional[str],
    merged_folios_hint: Optional[List[int]],
) -> Dict[str, Any]:
    """解析单行教师词条，零字符丢弃、保留完整体例标记与解析告警。"""
    warnings: List[str] = []
    if folio_remap_note:
        warnings.append(folio_remap_note)
    if merged_folios_hint:
        warnings.append(f"MERGED_SECTION_{merged_folios_hint[0]}_{merged_folios_hint[1]}")

    stripped = raw_line.strip()
    page_prefix_raw = ""
    pm = PAGE_PREFIX_RE.match(stripped)
    if pm:
        page_prefix_raw = pm.group("prefix")
        body = stripped[pm.end():].strip()
        if line_idx_in_section > 1 and not folio_remap_note:
            warnings.append("REPEATED_SAME_FOLIO_PREFIX")
    else:
        body = stripped

    g_ids = G_ID_RE.findall(raw_line)
    has_star = "*" in raw_line
    has_square = "□" in raw_line

    ipa_matches = list(IPA_SPAN_RE.finditer(body))

    hanzi_raw = ""
    readings: List[Dict[str, Any]] = []
    trailing_raw = ""
    square_role = "none"

    if not ipa_matches:
        # 全书 68 行无 [IPA] 行，均为「汉字 □」形式（有汉字缺音）
        if "□" in body:
            idx_sq = body.rfind("□")
            hanzi_raw = body[:idx_sq].strip()
            trailing_raw = body[idx_sq:].strip()
            square_role = "missing_reading"
            if "□" in hanzi_raw:
                square_role = "both"
            warnings.append("NO_IPA_SQUARE_MARKER")
        else:
            hanzi_raw, rem = split_hanzi_and_rom(body)
            trailing_raw = rem
            warnings.append("NO_IPA_UNEXPECTED")
    else:
        cursor = 0
        for idx_m, m in enumerate(ipa_matches):
            if len(m.group("open")) > 1:
                warnings.append("DOUBLE_LEFT_BRACKET_ORIGINAL_TYPO")
            before = body[cursor:m.start()]
            ipa_val = m.group("ipa").strip()
            cursor = m.end()

            if idx_m == 0:
                hanzi_raw, rom_raw = split_hanzi_and_rom(before, allow_star_only=False)
                if not hanzi_raw:
                    warnings.append("NO_HANZI_PREFIX")
                readings.append({
                    "reading_idx": 1,
                    "sub_hanzi": "",
                    "romanization_raw": rom_raw,
                    "ipa_raw": ipa_val,
                })
            else:
                # 后续多读段：剥离前导逗号/分号/空白，检测是否含子汉字（如「梳 妝」）
                seg = re.sub(r"^[\s,;，；]+", "", before).strip()
                sub_h, rom_raw = split_hanzi_and_rom(seg, allow_star_only=False)
                readings.append({
                    "reading_idx": idx_m + 1,
                    "sub_hanzi": sub_h,
                    "romanization_raw": rom_raw,
                    "ipa_raw": ipa_val,
                })

        trailing_raw = body[cursor:].strip()
        if trailing_raw:
            warnings.append("TRAILING_TEXT_AFTER_LAST_IPA")

        # 判断 □ 的语义角色
        if has_square:
            in_h = "□" in hanzi_raw or any("□" in r["sub_hanzi"] for r in readings)
            in_r = any("□" in r["romanization_raw"] or "□" in r["ipa_raw"] for r in readings) or ("□" in trailing_raw)
            if in_h and in_r:
                square_role = "both"
            elif in_h:
                square_role = "hanzi_no_char"
            else:
                square_role = "missing_reading"

    if len(readings) > 1:
        warnings.append(f"MULTI_READING_{len(readings)}")
    if any(not r["romanization_raw"] for r in readings):
        warnings.append("READING_MISSING_ROMANIZATION")

    romanization_primary = readings[0]["romanization_raw"] if readings else ""
    romanization_joined = ", ".join(r["romanization_raw"] for r in readings if r["romanization_raw"])

    adjudicated_non_todo = bool(has_star or has_square or g_ids)

    return {
        "record_id": f"UST_F{effective_folio:04d}_L{line_idx_in_folio:03d}",
        "raw_section_folio": raw_section_folio,
        "effective_folio": effective_folio,
        "folio_remap_note": folio_remap_note,
        "merged_folios_hint": merged_folios_hint,
        "source_line_no": source_line_no,
        "line_idx_in_section": line_idx_in_section,
        "line_idx_in_folio": line_idx_in_folio,
        "page_prefix_raw": page_prefix_raw,
        "raw_line": raw_line,
        "hanzi_raw": hanzi_raw,
        "readings": readings,
        "romanization_primary": romanization_primary,
        "romanization_joined": romanization_joined,
        "trailing_raw": trailing_raw,
        "markers": {
            "has_star": has_star,
            "has_square": has_square,
            "square_role": square_role,
            "g_ids": g_ids,
            "adjudicated_non_todo": adjudicated_non_todo,
        },
        "parse_warnings": warnings,
    }


def build_teacher_snapshot(ust_path: Path, out_dir: Path) -> Dict[str, Any]:
    """只读解析 UST.md，原子写出不可变 JSONL 快照、清单与检查点。"""
    if not ust_path.exists():
        raise FileNotFoundError(f"找不到只读教师样本: {ust_path}")

    raw_bytes = ust_path.read_bytes()
    source_sha256 = hashlib.sha256(raw_bytes).hexdigest()
    source_bytes = len(raw_bytes)
    full_text = raw_bytes.decode("utf-8")

    if END_MARKER not in full_text:
        raise ValueError(f"教师样本缺少正文终止标记: {END_MARKER}")

    all_lines = full_text.splitlines()
    end_line_idx = next(
        i for i, ln in enumerate(all_lines) if END_MARKER in ln
    )
    body_lines = all_lines[:end_line_idx]
    tail_text = "\n".join(all_lines[end_line_idx + 1:])
    g_index = parse_g_index(tail_text)

    # 逐行状态机解析 `## 原书第 N 页` + ```text ... ```，精确锁定 1-based source_line_no
    section_hdr_re = re.compile(r"^## 原书第\s*(\d+)\s*页\s*$")
    sections_seen: List[int] = []
    records: List[Dict[str, Any]] = []
    folio_line_counter: Counter = Counter()

    state = "OUTSIDE"
    cur_section_folio: Optional[int] = None
    cur_effective_folio: Optional[int] = None
    cur_remap_note: Optional[str] = None
    cur_merged_hint: Optional[List[int]] = None
    idx_in_section = 0
    non_empty_in_fences = 0

    for zero_idx, ln in enumerate(body_lines):
        line_no = zero_idx + 1
        stripped = ln.strip()

        if state == "OUTSIDE":
            hm = section_hdr_re.match(stripped)
            if hm:
                cur_section_folio = int(hm.group(1))
                sections_seen.append(cur_section_folio)
                cur_effective_folio = cur_section_folio
                cur_remap_note = None
                cur_merged_hint = MERGED_TWO_FOLIOS_HINTS.get(cur_section_folio)
                idx_in_section = 0
                state = "EXPECT_FENCE"
        elif state == "EXPECT_FENCE":
            if stripped == "```text":
                state = "IN_FENCE"
            elif stripped == "":
                continue
            else:
                raise ValueError(f"第 {line_no} 行预期 ```text，实得: {ln!r}")
        elif state == "IN_FENCE":
            if stripped == "```":
                state = "OUTSIDE"
                cur_section_folio = None
                cur_effective_folio = None
                cur_remap_note = None
                cur_merged_hint = None
                continue
            if not stripped:
                continue

            assert cur_section_folio is not None and cur_effective_folio is not None
            non_empty_in_fences += 1
            idx_in_section += 1

            # 检查是否触发 3 处显式叶号错漏重映射
            trig = FOLIO_REMAP_TRIGGERS.get(cur_section_folio)
            if trig and trig["pattern"].match(stripped):
                cur_effective_folio = trig["target_folio"]
                cur_remap_note = trig["note"]

            folio_line_counter[cur_effective_folio] += 1
            rec = parse_entry_line(
                raw_line=ln,
                raw_section_folio=cur_section_folio,
                effective_folio=cur_effective_folio,
                source_line_no=line_no,
                line_idx_in_section=idx_in_section,
                line_idx_in_folio=folio_line_counter[cur_effective_folio],
                folio_remap_note=cur_remap_note,
                merged_folios_hint=cur_merged_hint,
            )
            records.append(rec)

    if state != "OUTSIDE":
        raise ValueError(f"教师样本解析结束时围栏未闭合，终态={state}")

    # 严格守恒断言
    if len(records) != non_empty_in_fences:
        raise RuntimeError(
            f"行数不守恒：parsed={len(records)} != non_empty_in_fences={non_empty_in_fences}"
        )
    if len(sections_seen) != 1086:
        raise RuntimeError(f"节数异常：预期 1086，实得 {len(sections_seen)}")
    if len(records) != 20371:
        raise RuntimeError(f"总词条行数异常：预期 20371，实得 {len(records)}")

    # 统计体例标记与告警分布
    warn_counts: Counter = Counter()
    square_roles: Counter = Counter()
    g_body_counter: Counter = Counter()
    star_lines = 0
    star_chars = 0
    sq_lines = 0
    sq_chars = 0
    adjudicated_lines = 0
    unexpected_no_ipa = 0

    for r in records:
        for w in r["parse_warnings"]:
            warn_counts[w] += 1
            if w == "NO_IPA_UNEXPECTED":
                unexpected_no_ipa += 1
        mk = r["markers"]
        if mk["has_star"]:
            star_lines += 1
            star_chars += r["raw_line"].count("*")
        if mk["has_square"]:
            sq_lines += 1
            sq_chars += r["raw_line"].count("□")
            square_roles[mk["square_role"]] += 1
        for gid in mk["g_ids"]:
            g_body_counter[gid] += 1
        if mk["adjudicated_non_todo"]:
            adjudicated_lines += 1

    if unexpected_no_ipa > 0:
        raise RuntimeError(f"发现 {unexpected_no_ipa} 条未预期的无 IPA 行，请人工排查语法边界")

    effective_folios = sorted(folio_line_counter.keys())
    raw_folios_missing = sorted(set(range(12, 1103)) - set(sections_seen))
    effective_folios_missing = sorted(set(range(12, 1103)) - set(effective_folios))

    # 序列化不可变 JSONL
    jsonl_text = "\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n"
    jsonl_bytes = jsonl_text.encode("utf-8")
    jsonl_path = out_dir / "teacher_snapshot.jsonl"
    jsonl_sha256 = atomic_write_bytes(jsonl_path, jsonl_bytes)

    now_utc = datetime.now(timezone.utc).isoformat()
    try:
        rel_ust = ust_path.relative_to(WORKSPACE_ROOT).as_posix()
    except ValueError:
        rel_ust = ust_path.as_posix()

    manifest = {
        "schema_version": "dhs_teacher_snapshot_v2.0",
        "immutable": True,
        "created_utc": now_utc,
        "authority_order": [
            "1. DHS_MANUSCRIPT_ORIGINAL",
            "2. TEACHER_SNAPSHOT_ADJUDICATED (UST.md)",
            "3. THESIS_PRINTED_GLYPH",
            "4. THESIS_TEXT_LAYER (FORBIDDEN_AS_TRUTH)",
        ],
        "coverage_notice": (
            "UST.md 仅提供 folio 12-1102 的 H(汉字) + M(闽南语罗马字) + [IPA] 与条目切分；"
            "不含 L 栏（西语词头）与 R 栏（官话对音），亦不覆盖 folio 1-11 双栏无汉字补编。"
        ),
        "source_path": rel_ust,
        "source_sha256": source_sha256,
        "source_bytes": source_bytes,
        "snapshot_jsonl_file": jsonl_path.name,
        "snapshot_jsonl_sha256": jsonl_sha256,
        "snapshot_jsonl_bytes": len(jsonl_bytes),
        "sections_count": len(sections_seen),
        "records_count": len(records),
        "raw_folio_min": min(sections_seen),
        "raw_folio_max": max(sections_seen),
        "raw_folios_missing_in_12_1102": raw_folios_missing,
        "effective_folios_count": len(effective_folios),
        "effective_folio_min": min(effective_folios),
        "effective_folio_max": max(effective_folios),
        "effective_folios_still_merged_in_12_1102": effective_folios_missing,
        "remap_rules": [
            {
                "raw_section_folio": k,
                "target_effective_folio": v["target_folio"],
                "note": v["note"],
                "evidence": v["evidence"],
                "remapped_count": warn_counts.get(v["note"], 0),
            }
            for k, v in FOLIO_REMAP_TRIGGERS.items()
        ],
        "merged_sections_hint": {
            str(k): v for k, v in MERGED_TWO_FOLIOS_HINTS.items()
        },
        "marker_stats": {
            "adjudicated_non_todo_lines": adjudicated_lines,
            "star_lines": star_lines,
            "star_chars": star_chars,
            "square_lines": sq_lines,
            "square_chars": sq_chars,
            "square_roles": dict(square_roles),
            "g_occurrences_in_body": sum(g_body_counter.values()),
            "g_unique_in_body": len(g_body_counter),
            "g_index_entries": len(g_index),
        },
        "warning_counts": dict(sorted(warn_counts.items())),
        "g_index": g_index,
    }

    manifest_path = out_dir / "teacher_snapshot_manifest.json"
    manifest_bytes = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    manifest_sha256 = atomic_write_bytes(manifest_path, manifest_bytes)

    # 阶段检查点
    checkpoint = {
        "stage": "STAGE_1_TEACHER_SNAPSHOT",
        "status": "COMPLETED",
        "completed_utc": now_utc,
        "source_path": rel_ust,
        "source_sha256": source_sha256,
        "outputs": {
            "teacher_snapshot.jsonl": {
                "sha256": jsonl_sha256,
                "bytes": len(jsonl_bytes),
                "records_count": len(records),
            },
            "teacher_snapshot_manifest.json": {
                "sha256": manifest_sha256,
                "bytes": len(manifest_bytes),
            },
        },
        "conservation_checks": {
            "sections_ok": len(sections_seen) == 1086,
            "records_ok": len(records) == 20371,
            "unexpected_no_ipa_zero": unexpected_no_ipa == 0,
            "remapped_folios_present": all(f in folio_line_counter for f in (184, 473, 1090)),
        },
    }
    ckpt_path = out_dir / "checkpoint_stage1_teacher.json"
    atomic_write_bytes(
        ckpt_path,
        (json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
    )
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="DHS v2 只读教师样本快照解析器")
    parser.add_argument("--ust", type=Path, default=DEFAULT_UST_PATH, help="只读 UST.md 路径")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR, help="快照输出隔离目录")
    args = parser.parse_args()

    try:
        manifest = build_teacher_snapshot(args.ust.resolve(), args.out_dir.resolve())
    except Exception as exc:
        print(f"[TEACHER_PARSER FAIL] {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1

    print("[TEACHER_PARSER PASS] 不可变教师快照已生成：")
    print(f"  source_sha256          : {manifest['source_sha256']}")
    print(f"  snapshot_jsonl_sha256  : {manifest['snapshot_jsonl_sha256']}")
    print(f"  sections_count         : {manifest['sections_count']}")
    print(f"  records_count          : {manifest['records_count']}")
    print(f"  effective_folios_count : {manifest['effective_folios_count']} (12..1102, still merged: {manifest['effective_folios_still_merged_in_12_1102']})")
    print(f"  marker_stats           : {json.dumps(manifest['marker_stats'], ensure_ascii=False)}")
    print(f"  warning_counts         : {json.dumps(manifest['warning_counts'], ensure_ascii=False)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
