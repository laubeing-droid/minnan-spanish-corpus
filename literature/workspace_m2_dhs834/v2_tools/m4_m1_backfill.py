#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS v2 — M1 空壳 Core 回填生成器 v1.0 (m4_m1_backfill.py)
=========================================================
依据 D7 架构裁定，以 0 视觉 token 确定性方式将 v2_corpus/pages/v2_page_pNNNN.json
已对齐教师值回填至 M1 主卷空壳条目，输出全新本地私有（L12 已 gitignore）产物：
  - literature/workspace_m2_dhs834/DHS_p0835_1140_M1_V2_BACKFILLED.json
以及可入仓、零 UST 原文的汇总验收凭据：
  - literature/workspace_m2_dhs834/v2_corpus/reports/M1_V2_BACKFILL_RECEIPT.json

严格纪律：
  1. 绝不触碰或修改封存原件 literature/workspace_m1_dhs306/DHS_p0835_1140_M1_FULL_5762.json；
  2. 绝不改动 M1 中已消歧的非空壳条目（654 条原样深拷贝保留）；
  3. 每条空壳条目均在 legacy_m1_placeholder_raw 中完整保留原始占位值，并在
     backfill_provenance 中记录 v2_page_sha256、teacher_record_id 与可选盲读 ink_witness；
  4. 所有已回填行（backfilled_from_teacher）清零 sio¹ hue⁵ 与 sio-huê 占位符；
  5. 汇总凭据 M1_V2_BACKFILL_RECEIPT.json 严格遵守 L12 防火墙，不含任何 UST 逐字文本；
  6. 全部输出文件严格 LF-only (\n) UTF-8。

用法：
  python -X utf8 literature/workspace_m2_dhs834/v2_tools/m4_m1_backfill.py
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

VERSION = "1.0"
POLICY_TAG = "D7_M1_HOLLOW_BACKFILL_v1.0"

TOOLS_DIR = Path(__file__).resolve().parent
M2_DIR = TOOLS_DIR.parent
LITERATURE_DIR = M2_DIR.parent
REPO_ROOT = LITERATURE_DIR.parent

DEFAULT_M1_MASTER = LITERATURE_DIR / "workspace_m1_dhs306" / "DHS_p0835_1140_M1_FULL_5762.json"
DEFAULT_HOLLOW_QUEUE = M2_DIR / "M1_HOLLOW_BACKFILL_QUEUE.json"
DEFAULT_V2_PAGES_DIR = M2_DIR / "v2_corpus" / "pages"
DEFAULT_INK_READS_DIR = M2_DIR / "v2_corpus" / "ink_qa" / "reads"
DEFAULT_OUT_BACKFILLED = M2_DIR / "DHS_p0835_1140_M1_V2_BACKFILLED.json"
DEFAULT_OUT_RECEIPT = M2_DIR / "v2_corpus" / "reports" / "M1_V2_BACKFILL_RECEIPT.json"

PLACEHOLDER_IPA = "sio¹ hue⁵"
PLACEHOLDER_TAILO = "sio-huê"
PLACEHOLDER_TONES = ["T01 (升斜)", "T05 (平橫)"]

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


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_lf_json(path: Path, data: Any) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(data, ensure_ascii=False, indent=1) + "\n"
    raw = text.replace("\r\n", "\n").encode("utf-8")
    path.write_bytes(raw)
    return hashlib.sha256(raw).hexdigest()


def classify_hollow(entry: dict[str, Any]) -> tuple[bool, bool]:
    """与 literature/tools/m1_hollow_audit.py 完全一致的空壳判定函数。"""
    raw = entry.get("layer_1_diplomatic_raw") or {}
    ph = entry.get("layer_3_historical_phonology") or {}
    tl = entry.get("layer_4_modern_tai_lo") or {}
    hollow_cols = not any(
        (raw.get(k) or "").strip() for k in ("source_H", "source_M", "source_R")
    )
    placeholder = (
        (ph.get("reconstructed_17th_c_hokkien") or "").strip() == PLACEHOLDER_IPA
        or (tl.get("tai_lo_standard") or "").strip() == PLACEHOLDER_TAILO
    )
    return hollow_cols, placeholder


def _load_ink_read_page(reads_dir: Path | None, pdf_page: int) -> tuple[str | None, dict[int, dict[str, Any]]]:
    if reads_dir is None:
        return None, {}
    rpath = reads_dir / f"read_p{pdf_page:04d}.jsonl"
    if not rpath.is_file():
        return None, {}
    rows: dict[int, dict[str, Any]] = {}
    for ln in rpath.read_text("utf-8").splitlines():
        if not ln.strip():
            continue
        obj = json.loads(ln)
        if obj.get("type") == "coverage":
            continue
        line_no = obj.get("line")
        if isinstance(line_no, int):
            rows[line_no] = obj
    return rpath.name, rows


def _is_canonical_tone_list(val: Any) -> bool:
    return isinstance(val, list) and len(val) > 0 and all(
        isinstance(x, str) and x in CANONICAL_TONE_CODES for x in val
    )


def _check_architect_gatekeeper(repo_root: Path) -> bool:
    gk = repo_root / "architect_gatekeeper.py"
    if not gk.is_file():
        return False
    proc = subprocess.run(
        [sys.executable, "-X", "utf8", str(gk)],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return proc.returncode == 0


def run_backfill(
    m1_master_path: Path = DEFAULT_M1_MASTER,
    hollow_queue_path: Path = DEFAULT_HOLLOW_QUEUE,
    v2_pages_dir: Path = DEFAULT_V2_PAGES_DIR,
    ink_reads_dir: Path | None = DEFAULT_INK_READS_DIR,
    out_backfilled_path: Path = DEFAULT_OUT_BACKFILLED,
    out_receipt_path: Path = DEFAULT_OUT_RECEIPT,
    verify_architect_gatekeeper: bool = True,
) -> dict[str, Any]:
    if not m1_master_path.is_file():
        raise FileNotFoundError(f"Frozen M1 master not found: {m1_master_path}")
    if not hollow_queue_path.is_file():
        raise FileNotFoundError(f"Hollow queue not found: {hollow_queue_path}")
    if not v2_pages_dir.is_dir():
        raise FileNotFoundError(f"v2_pages_dir not found: {v2_pages_dir}")

    # 绝不允许覆盖冻结源件
    if m1_master_path.resolve() == out_backfilled_path.resolve():
        raise ValueError("Refusing to overwrite frozen M1 master file!")

    m1_sha_before = sha256_file(m1_master_path)
    queue_sha = sha256_file(hollow_queue_path)

    m1_data = json.loads(m1_master_path.read_text("utf-8"))
    queue_data = json.loads(hollow_queue_path.read_text("utf-8"))
    entries = m1_data.get("entries") or []

    v2_cache: dict[int, tuple[str, str, dict[int, dict[str, Any]]]] = {}
    ink_cache: dict[int, tuple[str | None, dict[int, dict[str, Any]]]] = {}

    def get_v2_page(pdf_page: int) -> tuple[str | None, str | None, dict[int, dict[str, Any]]]:
        if pdf_page not in v2_cache:
            vp = v2_pages_dir / f"v2_page_p{pdf_page:04d}.json"
            if not vp.is_file():
                return None, None, {}
            vsha = sha256_file(vp)
            vobj = json.loads(vp.read_text("utf-8"))
            by_pos: dict[int, dict[str, Any]] = {}
            for ve in vobj.get("entries") or []:
                pos = ve.get("v1_position")
                if isinstance(pos, int) and pos not in by_pos:
                    by_pos[pos] = ve
            v2_cache[pdf_page] = (vp.name, vsha, by_pos)
        return v2_cache[pdf_page]

    def get_ink_witness(pdf_page: int, pos: int | None) -> dict[str, Any] | None:
        if pos is None or ink_reads_dir is None:
            return None
        if pdf_page not in ink_cache:
            ink_cache[pdf_page] = _load_ink_read_page(ink_reads_dir, pdf_page)
        rname, rmap = ink_cache[pdf_page]
        if not rname or pos not in rmap:
            return None
        rr = rmap[pos]
        return {
            "read_file": rname,
            "line": pos,
            "ink": (rr.get("ink") or "").strip(),
            "verdict": (rr.get("verdict") or "").strip(),
        }

    out_entries: list[dict[str, Any]] = []
    seen_hollow_anchors: set[tuple[int, int]] = set()

    untouched_disambiguated = 0
    hollow_detected = 0
    backfilled_from_teacher = 0
    backfilled_with_ink_witness = 0
    backfilled_placeholder_cleared = 0
    unresolved_unaligned = 0
    unresolved_reasons: Counter[str] = Counter()
    remaining_placeholder_on_backfilled = 0

    for entry in entries:
        hollow_cols, placeholder = classify_hollow(entry)
        if not (hollow_cols or placeholder):
            untouched_disambiguated += 1
            out_entries.append(copy.deepcopy(entry))
            continue

        hollow_detected += 1
        new_entry = copy.deepcopy(entry)
        la = new_entry.get("layer_0_visual_anchor") or {}
        raw = new_entry.setdefault("layer_1_diplomatic_raw", {})
        ph = new_entry.setdefault("layer_3_historical_phonology", {})
        tl = new_entry.setdefault("layer_4_modern_tai_lo", {})

        pdf_page = int(la.get("page_pdf") or 0)
        pos = la.get("position_in_page")
        pos_int = int(pos) if isinstance(pos, int) else None

        new_entry["legacy_m1_placeholder_raw"] = {
            "source_H": raw.get("source_H", ""),
            "source_M": raw.get("source_M", ""),
            "source_R": raw.get("source_R", ""),
            "reconstructed_17th_c_hokkien": ph.get("reconstructed_17th_c_hokkien", ""),
            "tai_lo_standard": tl.get("tai_lo_standard", ""),
            "hanzi_standard": tl.get("hanzi_standard", ""),
            "dhs_tone_class": copy.deepcopy(ph.get("dhs_tone_class", [])),
            "hollow_cols": hollow_cols,
            "placeholder_phonology": placeholder,
        }

        vp_name, vp_sha, by_pos = get_v2_page(pdf_page)
        ink_w = get_ink_witness(pdf_page, pos_int)

        anchor = (pdf_page, pos_int) if pos_int is not None else None
        if anchor is not None and anchor in seen_hollow_anchors:
            unresolved_unaligned += 1
            reason = "DUPLICATE_M1_ANCHOR_COLLISION"
            unresolved_reasons[reason] += 1
            new_entry["backfill_provenance"] = {
                "status": "UNRESOLVED_UNALIGNED",
                "reason": reason,
                "policy": POLICY_TAG,
                "v2_page_file": vp_name,
                "v2_page_sha256": vp_sha,
                "teacher_record_id": None,
                "ink_witness": ink_w,
            }
            out_entries.append(new_entry)
            continue

        if anchor is not None:
            seen_hollow_anchors.add(anchor)

        v2_entry = by_pos.get(pos_int) if pos_int is not None else None
        if v2_entry is None:
            unresolved_unaligned += 1
            reason = "NO_V2_PAGE_FILE" if vp_name is None else "NO_V2_POSITION_MATCH"
            unresolved_reasons[reason] += 1
            new_entry["backfill_provenance"] = {
                "status": "UNRESOLVED_UNALIGNED",
                "reason": reason,
                "policy": POLICY_TAG,
                "v2_page_file": vp_name,
                "v2_page_sha256": vp_sha,
                "teacher_record_id": None,
                "ink_witness": ink_w,
            }
            out_entries.append(new_entry)
            continue

        tn = v2_entry.get("teacher_normalized")
        if not isinstance(tn, dict):
            unresolved_unaligned += 1
            reason = str(v2_entry.get("hm_resolution_status") or "NO_TEACHER_NORMALIZED")
            unresolved_reasons[reason] += 1
            new_entry["backfill_provenance"] = {
                "status": "UNRESOLVED_UNALIGNED",
                "reason": reason,
                "policy": POLICY_TAG,
                "v2_page_file": vp_name,
                "v2_page_sha256": vp_sha,
                "teacher_record_id": None,
                "v2_hm_resolution_status": v2_entry.get("hm_resolution_status"),
                "ink_witness": ink_w,
            }
            out_entries.append(new_entry)
            continue

        # ── Clean teacher backfill ──
        t_h = (tn.get("H") or "").strip()
        t_m = (tn.get("romanization_joined") or tn.get("romanization_primary") or "").strip()
        t_ipa = (tn.get("ipa_joined") or "").strip()
        t_rid = tn.get("record_id")

        if not (raw.get("source_H") or "").strip() and t_h:
            raw["source_H"] = t_h
        if not (raw.get("source_M") or "").strip() and t_m:
            raw["source_M"] = t_m

        if placeholder or not (ph.get("reconstructed_17th_c_hokkien") or "").strip():
            ph["reconstructed_17th_c_hokkien"] = t_ipa
            ph["phonological_basis"] = (
                "Backfilled from DHS v2 teacher alignment (D7); pending M4/human adjudication."
            )
            v1_tones = (v2_entry.get("diplomatic_manuscript") or {}).get("v1_tone_marks_M")
            if _is_canonical_tone_list(v1_tones):
                ph["dhs_tone_class"] = list(v1_tones)
            elif ph.get("dhs_tone_class") == PLACEHOLDER_TONES:
                ph["dhs_tone_class"] = []
            backfilled_placeholder_cleared += 1

        if (tl.get("tai_lo_standard") or "").strip() == PLACEHOLDER_TAILO:
            tl["tai_lo_standard"] = ""
        if not (tl.get("hanzi_standard") or "").strip() and t_h:
            tl["hanzi_standard"] = t_h

        # Safety invariant: zero placeholder strings may remain on backfilled rows
        if (
            (ph.get("reconstructed_17th_c_hokkien") or "").strip() == PLACEHOLDER_IPA
            or (tl.get("tai_lo_standard") or "").strip() == PLACEHOLDER_TAILO
        ):
            remaining_placeholder_on_backfilled += 1

        new_entry["backfill_provenance"] = {
            "status": "BACKFILLED_FROM_TEACHER",
            "policy": POLICY_TAG,
            "v2_page_file": vp_name,
            "v2_page_sha256": vp_sha,
            "teacher_record_id": t_rid,
            "v2_hm_resolution_status": v2_entry.get("hm_resolution_status"),
            "v2_alignment_method": v2_entry.get("alignment_method"),
            "ink_witness": ink_w,
        }

        backfilled_from_teacher += 1
        if ink_w is not None:
            backfilled_with_ink_witness += 1
        out_entries.append(new_entry)

    now_utc = datetime.now(timezone.utc).isoformat()
    out_doc = copy.deepcopy(m1_data)
    out_doc["entries"] = out_entries
    meta = out_doc.setdefault("metadata", {})
    meta["v2_backfill_metadata"] = {
        "policy": POLICY_TAG,
        "generated_utc": now_utc,
        "local_only_gitignored_l12": True,
        "source_master_file": m1_master_path.name,
        "source_master_sha256": m1_sha_before,
        "hollow_queue_file": hollow_queue_path.name,
        "hollow_queue_sha256": queue_sha,
        "counts": {
            "total": len(out_entries),
            "untouched_disambiguated": untouched_disambiguated,
            "hollow_detected": hollow_detected,
            "backfilled_from_teacher": backfilled_from_teacher,
            "unresolved_unaligned": unresolved_unaligned,
        },
    }

    backfilled_sha = write_lf_json(out_backfilled_path, out_doc)
    m1_sha_after = sha256_file(m1_master_path)
    if m1_sha_after != m1_sha_before:
        raise RuntimeError("CRITICAL: Frozen M1 master SHA-256 changed!")

    gk_ok = _check_architect_gatekeeper(REPO_ROOT) if verify_architect_gatekeeper else True

    # Git-safe, ZERO-UST-text receipt
    receipt = {
        "schema_version": "m1_v2_backfill_receipt_v1.0",
        "version": VERSION,
        "policy": POLICY_TAG,
        "generated_utc": now_utc,
        "l12_copyright_firewall": "ZERO_UST_TEXT_IN_RECEIPT; BACKFILLED_JSON_LOCAL_ONLY_GITIGNORED",
        "sources": {
            "m1_master_file": m1_master_path.name,
            "m1_master_sha256": m1_sha_before,
            "m1_master_sha256_unchanged": (m1_sha_before == m1_sha_after),
            "hollow_queue_file": hollow_queue_path.name,
            "hollow_queue_sha256": queue_sha,
            "v2_pages_loaded": len(v2_cache),
            "ink_read_pages_loaded": sum(1 for rn, _ in ink_cache.values() if rn is not None),
        },
        "output": {
            "backfilled_file": out_backfilled_path.name,
            "backfilled_sha256": backfilled_sha,
            "gitignored_per_l12": True,
        },
        "counts": {
            "total": len(out_entries),
            "untouched_disambiguated": untouched_disambiguated,
            "hollow_detected": hollow_detected,
            "queue_total_entries": int(queue_data.get("total_entries", 0)),
            "queue_matches_hollow_detected": (hollow_detected == int(queue_data.get("total_entries", -1))),
            "backfilled_from_teacher": backfilled_from_teacher,
            "backfilled_with_ink_witness": backfilled_with_ink_witness,
            "backfilled_placeholder_cleared": backfilled_placeholder_cleared,
            "unresolved_unaligned": unresolved_unaligned,
            "remaining_placeholder_on_backfilled": remaining_placeholder_on_backfilled,
        },
        "unresolved_breakdown": dict(sorted(unresolved_reasons.items())),
        "architect_gatekeeper_unaffected": gk_ok,
    }

    write_lf_json(out_receipt_path, receipt)
    return receipt


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="DHS v2 D7 M1 空壳 Core 确定性回填器 (0-token)")
    ap.add_argument("--m1-master", type=Path, default=DEFAULT_M1_MASTER)
    ap.add_argument("--hollow-queue", type=Path, default=DEFAULT_HOLLOW_QUEUE)
    ap.add_argument("--v2-pages-dir", type=Path, default=DEFAULT_V2_PAGES_DIR)
    ap.add_argument("--ink-reads-dir", type=Path, default=DEFAULT_INK_READS_DIR)
    ap.add_argument("--out-backfilled", type=Path, default=DEFAULT_OUT_BACKFILLED)
    ap.add_argument("--out-receipt", type=Path, default=DEFAULT_OUT_RECEIPT)
    ap.add_argument("--skip-gatekeeper", action="store_true")
    args = ap.parse_args(argv)

    receipt = run_backfill(
        m1_master_path=args.m1_master,
        hollow_queue_path=args.hollow_queue,
        v2_pages_dir=args.v2_pages_dir,
        ink_reads_dir=args.ink_reads_dir,
        out_backfilled_path=args.out_backfilled,
        out_receipt_path=args.out_receipt,
        verify_architect_gatekeeper=not args.skip_gatekeeper,
    )
    c = receipt["counts"]
    print(
        f"[M1 BACKFILL v{VERSION}] total={c['total']} untouched={c['untouched_disambiguated']} "
        f"backfilled={c['backfilled_from_teacher']} (ink_witness={c['backfilled_with_ink_witness']}) "
        f"unresolved={c['unresolved_unaligned']} remaining_placeholder_on_backfilled={c['remaining_placeholder_on_backfilled']} "
        f"architect_gatekeeper_unaffected={receipt['architect_gatekeeper_unaffected']}"
    )
    return 0 if (c["remaining_placeholder_on_backfilled"] == 0 and receipt["architect_gatekeeper_unaffected"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
