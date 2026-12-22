#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS v2 — 全量墨迹对账生产线 · 判卷引擎 v1.3 (ink_qa_diff.py)
==============================================================
v1.3 (2026-12-22 RSI 修复)：
  - 展开 UST 双符上标 ² (\u00b2 = ᶜ+ⁿ)：计入 ca += 1, cn += 1 并从纯字母串剥离；
  - 剥离成音节鼻音上标 ⁴ (\u2074) 与 ⁶ (\u2076，UST IPA 标送气成音节 -ng，盲读与键表常省略或原样保留)，
    避免两侧书写差异触发字母误报。
v1.2 (2026-12-22 RSI-20261222-01 修复)：
  - 修复 RC2 严重缺陷：ᶜ 与 ⁿ 不再混入同一扁平列表，改为行级独立计数 (total_c, total_n)，
    绝不混淆送气与鼻化，且对音节粘连/拆分真正不变；
  - 修复 N3/N4 顺序与遗漏：先剥 ᶜ/ⁿ 再做音节尾 r→t（chierᶜ→chiet+ᶜ），显式忽略独立 `l.`；
  - 修复纯上标 token 归属：与文档一致，优先并入前一音节；
  - 启用 VARIANT_KNOWN 通道：仅首字母 g↔qu 家族差异且 (total_c, total_n) 一致者计入 VARIANT_KNOWN；
  - 修复 RC1 静默吞错：JSONDecodeError / 缺 line 字段显式记入 parse_errors 并在退出码返回 2；
  - 严格退出码契约：0=通过，1=低于红线/有缺行（--report-only 时不阻断），2=解析错误或契约异常。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

TOOLS_DIR = Path(__file__).resolve().parent
QA_DIR = TOOLS_DIR.parent / "v2_corpus" / "ink_qa"

VEL_RE = re.compile(r"(?:^|[\s.,:;])l\.(?=$|[\s.,:;])")
SEP_RE = re.compile(r"[.,:;]+")
WS_RE = re.compile(r"\s+")


def split_syl(s: str) -> list[tuple[str, int, int]]:
    """返回 [(纯字母串, ᶜ数, ⁿ数)]；N1 剥音符；展开 ²=ᶜ+ⁿ；剥 ⁴/⁶ 成音节鼻音标记；N3 剥上标后音节尾 r→t；N4 忽略标点与独立 l.；纯上标并入前音节。"""
    s = s.lower()
    s = s.replace("\u1d9c", "{A}").replace("\u207f", "{N}")
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.replace("{A}", "\u1d9c").replace("{N}", "\u207f")
    s = VEL_RE.sub(" ", s)
    s = SEP_RE.sub(" ", s)
    raw = []
    for tok in WS_RE.split(s):
        if not tok:
            continue
        # ² (\u00b2) 为 UST 送气+鼻化双标 (= ᶜ+ⁿ)；⁴ (\u2074) / ⁶ (\u2076) 为成音节 -ng 标记（⁶ 兼表送气成音节 -ng）
        c2 = tok.count("\u00b2")
        ca = tok.count("\u1d9c") + c2
        cn = tok.count("\u207f") + c2
        letters = "".join(
            ch for ch in tok
            if ch not in ("\u1d9c", "\u207f", "\u00b2", "\u2074", "\u2076")
        )
        if letters.endswith("r") and len(letters) > 1:
            letters = letters[:-1] + "t"
        raw.append([letters, ca, cn])
    merged: list[list] = []
    pend_a = 0
    pend_n = 0
    for letters, ca, cn in raw:
        if letters == "":
            if merged:
                merged[-1][1] += ca
                merged[-1][2] += cn
            else:
                pend_a += ca
                pend_n += cn
            continue
        if pend_a or pend_n:
            ca += pend_a
            cn += pend_n
            pend_a = 0
            pend_n = 0
        merged.append([letters, ca, cn])
    return [(x[0], x[1], x[2]) for x in merged]


def norm_row(s: str) -> tuple[str, tuple[int, int]]:
    """返回 (连写纯字母串, (行总 ᶜ 数, 行总 ⁿ 数))。"""
    syls = split_syl(s)
    letters_all = "".join(x[0] for x in syls)
    total_c = sum(x[1] for x in syls)
    total_n = sum(x[2] for x in syls)
    return letters_all, (total_c, total_n)


def gqu_equiv(a: str, b: str) -> bool:
    def variants(x: str) -> set[str]:
        out = {x}
        if x.startswith("gu"):
            out.add("qu" + x[2:])
        if x.startswith("g"):
            out.add("qu" + x[1:])
        return out
    return bool(variants(a) & variants(b))


def row_verdict(ink: str, teacher: str) -> tuple[str, list[str]]:
    li, mi = norm_row(ink)
    lt, mt = norm_row(teacher)
    if li == lt and mi == mt:
        return "MATCH", []
    if mi == mt:
        si = split_syl(ink)
        st = split_syl(teacher)
        if len(si) == len(st) and len(si) > 0:
            if all(gqu_equiv(a[0], b[0]) for a, b in zip(si, st)):
                return "VARIANT_KNOWN", ["family:gqu"]
    diffs = []
    if li != lt:
        diffs.append(f"letters:{li[:28]}≠{lt[:28]}")
    if mi != mt:
        diffs.append(f"marks(c,n):{mi}≠{mt}")
    return "MISMATCH_NEW", diffs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch-manifest", type=Path, required=True)
    ap.add_argument("--tag", type=str, default="", help="非空时写入分批文件目录 tagged/<tag>/")
    ap.add_argument("--threshold", type=float, default=90.0, help="批次合格率红线（默认 90%）")
    ap.add_argument("--report-only", action="store_true", help="仅统计诊断，低于红线或缺行仍退出 0（解析错仍退出 2）")
    args = ap.parse_args()
    manifest = json.loads(args.batch_manifest.read_text("utf-8"))
    batch_key = str(manifest.get("batch", "unknown"))
    if batch_key.startswith("pdf_"):
        batch_key = batch_key[4:]

    reads_dir = QA_DIR / "reads"
    reads_dir.mkdir(exist_ok=True)

    if args.tag:
        dash_dir = QA_DIR / "dashboard_tagged" / args.tag
        new_dir = QA_DIR / "newcases_tagged" / args.tag
    else:
        dash_dir = QA_DIR / "dashboard_batches"
        new_dir = QA_DIR / "newcases_batches"
    dash_dir.mkdir(parents=True, exist_ok=True)
    new_dir.mkdir(parents=True, exist_ok=True)

    now = datetime.now(timezone.utc).isoformat()
    page_results = []
    parse_errors_total: list[dict] = []
    tot = {"rows": 0, "match": 0, "variant": 0, "new": 0, "unclear": 0, "pending": 0}

    for page in manifest["pages"]:
        pdf_page = page["pdf_page"]
        key_path = QA_DIR / "keys" / f"teacher_key_p{pdf_page:04d}.json"
        if not key_path.exists():
            parse_errors_total.append({"pdf_page": pdf_page, "error": f"missing teacher key: {key_path.name}"})
            continue
        key = json.loads(key_path.read_text("utf-8"))
        read_path = reads_dir / f"read_p{pdf_page:04d}.jsonl"
        rows_read: dict[int, dict] = {}
        page_parse_errors: list[dict] = []
        if read_path.exists():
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
                    rows_read[int(r["line"])] = r
                except Exception as exc:
                    err = {"pdf_page": pdf_page, "file": read_path.name, "line_no": line_no, "error": f"Invalid line field: {exc}"}
                    page_parse_errors.append(err)
                    parse_errors_total.append(err)
                    continue

        per = {"pdf_page": pdf_page, "folio": key.get("folio"),
               "rows": len(key.get("rows") or []), "match": 0, "variant": 0,
               "new": 0, "unclear": 0, "missing": 0,
               "parse_errors": len(page_parse_errors), "mismatches": []}
        for trow in key.get("rows") or []:
            line = int(trow["line"])
            rr = rows_read.get(line)
            if rr is None:
                per["missing"] += 1
                tot["pending"] += 1
                continue
            ink = (rr.get("ink") or "").strip()
            if (rr.get("verdict") or "").strip() == "unclear":
                per["unclear"] += 1
                tot["unclear"] += 1
                continue
            target = trow.get("readings_all") or trow.get("romanization") or ""
            v, diffs = row_verdict(ink, target)
            if v == "MATCH":
                per["match"] += 1
                tot["match"] += 1
            elif v == "VARIANT_KNOWN":
                per["variant"] += 1
                tot["variant"] += 1
            else:
                per["new"] += 1
                per["mismatches"].append({"line": line, "ink": ink, "teacher": target,
                                          "diffs": diffs, "hanzi": trow.get("hanzi", "")})
                tot["new"] += 1
            tot["rows"] += 1
        page_results.append(per)

    judged = tot["match"] + tot["variant"] + tot["new"]
    rate = round((tot["match"] + tot["variant"]) / judged * 100, 1) if judged > 0 else -1.0
    batch_summary = {
        "schema_version": "ink_qa_diff_v1.3",
        "ts": now, "batch": batch_key, "tag": args.tag,
        "totals": {k: tot[k] for k in ("rows", "match", "variant", "new", "unclear", "pending")},
        "parse_errors_count": len(parse_errors_total),
        "parse_errors": parse_errors_total[:20],
        "match_rate": rate,
        "pages": page_results,
    }
    tag_part = f".{args.tag}" if args.tag else ""
    dash_file = dash_dir / f"batch_{batch_key}{tag_part}.json"
    dash_file.write_text(json.dumps(batch_summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    all_new = []
    for p in page_results:
        for mcase in p["mismatches"]:
            all_new.append({"ts": now, "batch": batch_key, "tag": args.tag, "pdf_page": p["pdf_page"],
                            "folio": p["folio"], **mcase})
    new_file = new_dir / f"batch_{batch_key}{tag_part}.jsonl"
    new_file.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in all_new), encoding="utf-8")

    if not args.tag:
        with (QA_DIR / "dashboard.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps({"schema_version": "ink_qa_diff_v1.3", "ts": now, "batch": batch_key,
                                "totals": batch_summary["totals"], "parse_errors_count": len(parse_errors_total),
                                "match_rate": rate, "pages": page_results}, ensure_ascii=False) + "\n")
        with (QA_DIR / "new_cases_queue.jsonl").open("a", encoding="utf-8") as f:
            for r in all_new:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"[DIFF v1.3] batch {batch_key} tag={args.tag or '-'}: "
          f"rows={tot['rows']} MATCH={tot['match']} VARIANT_KNOWN={tot['variant']} "
          f"NEW={tot['new']} UNCLEAR={tot['unclear']} PENDING={tot['pending']} "
          f"PARSE_ERR={len(parse_errors_total)} RATE={rate}%")
    if parse_errors_total:
        for err in parse_errors_total[:10]:
            print(f"  [PARSE_ERROR] {err}", file=sys.stderr)
        return 2
    if not args.report_only:
        if tot["pending"] > 0 or (judged > 0 and rate < args.threshold):
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
