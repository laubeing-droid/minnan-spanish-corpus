#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
全量墨迹对账 · 逐页质检 v1.5 (ink_qa_pagecheck.py)
===================================================
v1.5 (2026-12-22 RSI 修复)：
  - 同步 ink_qa_diff.py v1.5：支持 vu-↔u- 变体（family:vu）；--align-dp 在等长页刚性合格率 < 70% 时亦自动对齐。
v1.4 (2026-12-22 RSI 修复)：
  - 与 ink_qa_diff.py v1.4 同步：空教师目标罗马字计入 no_teacher_rom（不计入 judged 分母）；
  - 支持 17 世纪首字母 v↔u 变体（family:vu），与 gqu 统一计入 variant_known（同时保留 strict_rate 与 rate）；
  - 新增 --align-dp 单调 DP 对齐开关，并在输出中报告 aligned_by_dp 与未配对行号。
v1.2 (2026-12-22 RSI-20261222-01 修复)：
  - 与 ink_qa_diff.py v1.2 复用同一 norm_row / split_syl / gqu_equiv，彻底消除两工具分歧；
  - 修复 --ignore-gqu 仍扣分 bug：启用时 rate = (good + gqu_only) / judged，同时输出 strict_rate；
  - 修复 100% unclear/missing 漏判 bad=False bug：有教师行但 judged==0 时显式标 bad=True；
  - 修复静默吞错：JSONDecodeError 显式输出 parse_errors 并退出 2；
  - 增加 --strict-exit：存在坏页时返回 1（解析错误始终返回 2）。
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from ink_qa_diff import (  # noqa: E402
    align_rows_dp,
    gqu_equiv,
    is_empty_target,
    norm_row,
    should_align_dp,
    split_syl,
    vu_equiv,
)

QA_DIR = TOOLS_DIR.parent / "v2_corpus" / "ink_qa"


def row_cmp(ink: str, teacher: str) -> tuple[str, list[dict]]:
    """→ (判定, 逐行分歧明细)。判定：no_teacher_rom / match / letters / marks / gqu / vu / variant_known。"""
    if is_empty_target(teacher):
        return "no_teacher_rom", []
    li, mi = norm_row(ink)
    lt, mt = norm_row(teacher)
    if li == lt and mi == mt:
        return "match", []
    if li == lt:
        return "marks", [{"ink_marks": list(mi), "teacher_marks": list(mt)}]
    si = split_syl(ink)
    st = split_syl(teacher)
    if mi == mt and len(si) == len(st) and len(si) > 0:
        ok_pairs = True
        fams: set[str] = set()
        detail = []
        for (a_l, _, _), (b_l, _, _) in zip(si, st):
            if a_l == b_l:
                continue
            if gqu_equiv(a_l, b_l):
                fams.add("gqu")
                detail.append({"family": "gqu", "ink_syl": a_l, "teacher_syl": b_l})
                continue
            if vu_equiv(a_l, b_l):
                fams.add("vu")
                detail.append({"family": "vu", "ink_syl": a_l, "teacher_syl": b_l})
                continue
            ok_pairs = False
            detail.append({"ink_syl": a_l, "teacher_syl": b_l})
        if ok_pairs and fams:
            if fams == {"gqu"}:
                return "gqu", detail
            if fams == {"vu"}:
                return "vu", detail
            return "variant_known", detail
        return "letters", detail
    return "letters", []


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="pdf_from", type=int, required=True)
    ap.add_argument("--to", dest="pdf_to", type=int, required=True)
    ap.add_argument("--threshold", type=float, default=90.0)
    ap.add_argument("--max-detail", type=int, default=8)
    ap.add_argument("--no-ignore-gqu", dest="ignore_gqu", action="store_false", default=True)
    ap.add_argument("--align-dp", action="store_true", help="行数不等时启用单调 DP 对齐")
    ap.add_argument("--strict-exit", action="store_true", help="有坏页或缺失读档时返回退出码 1")
    args = ap.parse_args()

    pages_out = []
    parse_errors_total = []
    for pdf_page in range(args.pdf_from, args.pdf_to + 1):
        key_path = QA_DIR / "keys" / f"teacher_key_p{pdf_page:04d}.json"
        read_path = QA_DIR / "reads" / f"read_p{pdf_page:04d}.jsonl"
        if not key_path.exists() or not read_path.exists():
            continue
        key = json.loads(key_path.read_text("utf-8"))
        rows: dict[int, dict] = {}
        page_parse_errors = []
        for line_no, ln in enumerate(read_path.read_text("utf-8").splitlines(), 1):
            if not ln.strip():
                continue
            try:
                r = json.loads(ln)
            except Exception as exc:
                err = {"pdf_page": pdf_page, "file": read_path.name, "line_no": line_no, "error": f"JSONDecodeError: {exc}"}
                page_parse_errors.append(err)
                parse_errors_total.append(err)
                continue
            if r.get("type") == "coverage":
                continue
            try:
                rows[int(r["line"])] = r
            except Exception as exc:
                err = {"pdf_page": pdf_page, "file": read_path.name, "line_no": line_no, "error": f"Invalid line field: {exc}"}
                page_parse_errors.append(err)
                parse_errors_total.append(err)
                continue

        judged = 0
        good = 0
        unclear = 0
        no_teacher_rom = 0
        missing = 0
        gqu_only = 0
        vu_only = 0
        variant_known = 0
        bad_lines = []
        key_rows = key.get("rows") or []
        total_trows = len(key_rows)

        aligned_by_dp = False
        unmatched_teacher: list[int] = []
        unmatched_reader: list[int] = []
        active_rows = rows
        if args.align_dp and should_align_dp(key_rows, rows):
            active_rows, unmatched_teacher, unmatched_reader = align_rows_dp(key_rows, rows)
            aligned_by_dp = True

        for trow in key_rows:
            line = int(trow["line"])
            rr = active_rows.get(line)
            if rr is None:
                missing += 1
                continue
            ink = (rr.get("ink") or "").strip()
            if (rr.get("verdict") or "").strip() == "unclear":
                unclear += 1
                continue
            target = trow.get("readings_all") or trow.get("romanization") or ""
            verdict, detail = row_cmp(ink, target)
            if verdict == "no_teacher_rom":
                no_teacher_rom += 1
                continue
            judged += 1
            if verdict == "match":
                good += 1
            elif verdict == "gqu" and args.ignore_gqu:
                gqu_only += 1
                variant_known += 1
            elif verdict == "vu":
                vu_only += 1
                variant_known += 1
            elif verdict == "variant_known" and args.ignore_gqu:
                variant_known += 1
            elif len(bad_lines) < args.max_detail:
                bad_lines.append({"line": line, "hanzi": trow.get("hanzi", ""), "ink": ink,
                                  "teacher": target, "verdict": verdict, "detail": detail[:6]})

        strict_rate = round((good / judged) * 100, 1) if judged > 0 else -1.0
        eff_good = good + variant_known
        rate = round((eff_good / judged) * 100, 1) if judged > 0 else -1.0
        is_bad = (
            len(page_parse_errors) > 0
            or (total_trows > no_teacher_rom and judged == 0)
            or (judged > 0 and rate < args.threshold)
        )
        entry = {"pdf_page": pdf_page, "folio": key.get("folio"),
                 "rows": total_trows, "judged": judged, "good": good,
                 "unclear": unclear, "no_teacher_rom": no_teacher_rom,
                 "missing": missing, "gqu_only": gqu_only, "vu_only": vu_only,
                 "variant_known": variant_known,
                 "parse_errors": len(page_parse_errors),
                 "aligned_by_dp": aligned_by_dp,
                 "strict_rate": strict_rate, "rate": rate, "bad": is_bad}
        if aligned_by_dp:
            entry["unmatched_teacher_lines"] = unmatched_teacher
            entry["unmatched_reader_lines"] = unmatched_reader
        if entry["bad"]:
            entry["bad_lines"] = bad_lines
        pages_out.append(entry)

    bad_pages = [p["pdf_page"] for p in pages_out if p.get("bad")]
    print(json.dumps({"schema_version": "ink_qa_pagecheck_v1.5",
                      "range": [args.pdf_from, args.pdf_to], "threshold": args.threshold,
                      "parse_errors_count": len(parse_errors_total),
                      "parse_errors": parse_errors_total[:20],
                      "pages": pages_out, "bad_pages": bad_pages}, ensure_ascii=False))
    if parse_errors_total:
        return 2
    if args.strict_exit and bad_pages:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
