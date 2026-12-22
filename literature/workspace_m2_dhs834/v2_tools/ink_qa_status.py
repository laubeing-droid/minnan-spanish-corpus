#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS v2 — 全量墨迹对账生产线 · 只读终态审计器 v1.0 (ink_qa_status.py)
====================================================================
解决 RC5（调度清单与交付对账混用）：严格只读、不写任何文件，以
`v2_corpus/folio_pdf_map_v2.json` 的 1,091 个 `MAIN_4COL_BODY` 正文页为唯一分母，
复用 `ink_qa_diff.py` v1.3 的 `row_verdict` 计算真实全盘覆盖率、逐项计数、
严宽合格率、达标/未达标页数与解析错误数。

用法：
  python -X utf8 ink_qa_status.py
  python -X utf8 ink_qa_status.py --json
  python -X utf8 ink_qa_status.py --range 701-729 --json

退出码契约：
  0 = 无解析错误
  2 = 存在解析错误（JSONDecodeError / 缺 line 字段 / 缺对应 teacher_key）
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

from ink_qa_diff import row_verdict  # noqa: E402

M2_DIR = TOOLS_DIR.parent
CORPUS_DIR = M2_DIR / "v2_corpus"
QA_DIR = CORPUS_DIR / "ink_qa"
FOLIO_MAP_PATH = CORPUS_DIR / "folio_pdf_map_v2.json"
MAIN_PAGE_CLASS = "MAIN_4COL_BODY"


def load_main_pages(map_path: Path | None = None) -> list[int]:
    """从 folio_pdf_map_v2.json 读取全部 MAIN_4COL_BODY 正文 PDF 页码（升序）。"""
    p = map_path or FOLIO_MAP_PATH
    data = json.loads(p.read_text("utf-8"))
    return sorted(
        int(k)
        for k, v in data["pages"].items()
        if v.get("page_class") == MAIN_PAGE_CLASS and v.get("resolved_folio") is not None
    )


def parse_range(spec: str) -> tuple[int, int]:
    """解析 'A-B' 或单页 'A' 闭区间。"""
    s = spec.strip()
    if "-" in s:
        parts = s.split("-", 1)
        lo, hi = int(parts[0].strip()), int(parts[1].strip())
    else:
        lo = hi = int(s)
    if lo > hi:
        raise ValueError(f"Invalid range (start > end): {spec}")
    return lo, hi


def compress_ranges(pages: list[int]) -> list[str]:
    """将升序页码压缩为紧凑区间列表，如 ['0730-0745', '0759']。"""
    if not pages:
        return []
    out: list[str] = []
    start = prev = pages[0]
    for p in pages[1:]:
        if p == prev + 1:
            prev = p
            continue
        out.append(f"{start:04d}" if start == prev else f"{start:04d}-{prev:04d}")
        start = prev = p
    out.append(f"{start:04d}" if start == prev else f"{start:04d}-{prev:04d}")
    return out


def compute_status(
    qa_dir: Path | None = None,
    folio_map_path: Path | None = None,
    page_range: tuple[int, int] | None = None,
    threshold: float = 90.0,
) -> dict:
    """严格只读地汇总墨迹对账覆盖率、判卷统计与解析错误。"""
    qdir = qa_dir or QA_DIR
    reads_dir = qdir / "reads"
    keys_dir = qdir / "keys"

    main_pages = load_main_pages(folio_map_path)
    if page_range is not None:
        lo, hi = page_range
        main_pages = [p for p in main_pages if lo <= p <= hi]

    read_pages: list[int] = []
    unread_pages: list[int] = []
    parse_errors: list[dict] = []

    total_rows = 0
    total_match = 0
    total_variant = 0
    total_new = 0
    total_unclear = 0
    total_no_teacher_rom = 0
    total_missing = 0
    pages_ge_threshold = 0
    pages_lt_threshold = 0
    below_threshold_pages: list[int] = []

    for pdf_page in main_pages:
        read_path = reads_dir / f"read_p{pdf_page:04d}.jsonl"
        if not read_path.exists():
            unread_pages.append(pdf_page)
            continue
        read_pages.append(pdf_page)

        key_path = keys_dir / f"teacher_key_p{pdf_page:04d}.json"
        if not key_path.exists():
            parse_errors.append({
                "pdf_page": pdf_page,
                "file": key_path.name,
                "error": f"missing teacher key: {key_path.name}",
            })
            pages_lt_threshold += 1
            below_threshold_pages.append(pdf_page)
            continue

        key = json.loads(key_path.read_text("utf-8"))
        rows_read: dict[int, dict] = {}
        page_parse_errs = 0
        for line_no, ln in enumerate(read_path.read_text("utf-8").splitlines(), 1):
            if not ln.strip():
                continue
            try:
                r = json.loads(ln)
            except Exception as exc:
                parse_errors.append({
                    "pdf_page": pdf_page,
                    "file": read_path.name,
                    "line_no": line_no,
                    "error": f"JSONDecodeError: {exc}",
                })
                page_parse_errs += 1
                continue
            if r.get("type") == "coverage":
                continue
            try:
                rows_read[int(r["line"])] = r
            except Exception as exc:
                parse_errors.append({
                    "pdf_page": pdf_page,
                    "file": read_path.name,
                    "line_no": line_no,
                    "error": f"Invalid line field: {exc}",
                })
                page_parse_errs += 1
                continue

        p_match = 0
        p_variant = 0
        p_new = 0
        p_unclear = 0
        p_no_teacher_rom = 0
        p_missing = 0
        key_rows = key.get("rows") or []
        for trow in key_rows:
            total_rows += 1
            line = int(trow["line"])
            rr = rows_read.get(line)
            if rr is None:
                p_missing += 1
                continue
            ink = (rr.get("ink") or "").strip()
            if (rr.get("verdict") or "").strip() == "unclear":
                p_unclear += 1
                continue
            target = trow.get("readings_all") or trow.get("romanization") or ""
            verdict, _ = row_verdict(ink, target)
            if verdict == "NO_TEACHER_ROM":
                p_no_teacher_rom += 1
            elif verdict == "MATCH":
                p_match += 1
            elif verdict == "VARIANT_KNOWN":
                p_variant += 1
            else:
                p_new += 1

        total_match += p_match
        total_variant += p_variant
        total_new += p_new
        total_unclear += p_unclear
        total_no_teacher_rom += p_no_teacher_rom
        total_missing += p_missing

        p_judged = p_match + p_variant + p_new
        if key_rows:
            p_rate = round((p_match + p_variant) / p_judged * 100.0, 2) if p_judged > 0 else -1.0
            if page_parse_errs == 0 and (p_judged > 0 and p_rate >= threshold):
                pages_ge_threshold += 1
            elif len(key_rows) > p_no_teacher_rom:
                pages_lt_threshold += 1
                below_threshold_pages.append(pdf_page)

    judged = total_match + total_variant + total_new
    strict_rate = round(total_match / judged * 100.0, 2) if judged > 0 else -1.0
    rate_with_variant = round((total_match + total_variant) / judged * 100.0, 2) if judged > 0 else -1.0
    coverage_pct = round(len(read_pages) / len(main_pages) * 100.0, 2) if main_pages else 0.0

    return {
        "schema_version": "ink_qa_status_v1.0",
        "range": [page_range[0], page_range[1]] if page_range else None,
        "threshold": threshold,
        "corpus_main_pages": len(main_pages),
        "read_pages": len(read_pages),
        "unread_pages": len(unread_pages),
        "coverage_pct": coverage_pct,
        "read_ranges": compress_ranges(read_pages),
        "unread_ranges": compress_ranges(unread_pages),
        "totals": {
            "rows": total_rows,
            "judged": judged,
            "MATCH": total_match,
            "VARIANT_KNOWN": total_variant,
            "NEW": total_new,
            "UNCLEAR": total_unclear,
            "NO_TEACHER_ROM": total_no_teacher_rom,
            "MISSING": total_missing,
        },
        "strict_rate": strict_rate,
        "rate_with_variant": rate_with_variant,
        "pages_ge_threshold": pages_ge_threshold,
        "pages_lt_threshold": pages_lt_threshold,
        "below_threshold_pages": below_threshold_pages,
        "parse_errors_count": len(parse_errors),
        "parse_errors": parse_errors[:50],
    }


def format_report(report: dict) -> str:
    t = report["totals"]
    rng = f"{report['range'][0]:04d}-{report['range'][1]:04d}" if report["range"] else "ALL"
    unread_str = ", ".join(report["unread_ranges"]) if report["unread_ranges"] else "(none)"
    read_str = ", ".join(report["read_ranges"]) if report["read_ranges"] else "(none)"
    thr = report["threshold"]
    lines = [
        f"[INK_QA STATUS v1.0] range={rng} threshold={thr}%",
        f"  coverage : {report['read_pages']} / {report['corpus_main_pages']} ({report['coverage_pct']}%)",
        f"  read     : {read_str}",
        f"  unread   : {report['unread_pages']} pages -> {unread_str}",
        (
            f"  rows     : total={t['rows']} judged={t['judged']} "
            f"MATCH={t['MATCH']} VARIANT_KNOWN={t['VARIANT_KNOWN']} "
            f"NEW={t['NEW']} UNCLEAR={t['UNCLEAR']} NO_TROM={t['NO_TEACHER_ROM']} MISSING={t['MISSING']}"
        ),
        f"  rates    : strict_rate={report['strict_rate']}%  rate_with_variant={report['rate_with_variant']}%",
        f"  pages    : >={thr}%: {report['pages_ge_threshold']}  <{thr}%: {report['pages_lt_threshold']}",
        f"  parse_err: {report['parse_errors_count']}",
    ]
    if report["parse_errors"]:
        for err in report["parse_errors"][:10]:
            lines.append(f"    [PARSE_ERROR] {err}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="DHS v2 ink_qa 只读终态进度与质量审计工具")
    ap.add_argument("--range", dest="page_range", type=str, default="", help="可选 PDF 页闭区间过滤，如 701-729")
    ap.add_argument("--threshold", type=float, default=90.0, help="单页合格率红线（默认 90.0）")
    ap.add_argument("--json", dest="as_json", action="store_true", help="以 JSON 格式输出")
    args = ap.parse_args(argv)

    prange = parse_range(args.page_range) if args.page_range else None
    report = compute_status(page_range=prange, threshold=args.threshold)
    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(format_report(report))
    return 2 if report["parse_errors_count"] > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
