#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS v2 — 全量墨迹对账生产线 · 判卷引擎 v1.6 (ink_qa_diff.py)
==============================================================
v1.6 (2026-12-22 RSI 修复)：
  - SEP_RE 纳入 `/`（`[.,:;/]+`），避免读者用 `/` 分隔又读时（如 `bǐn lèng / bǐn chᶜîn..`）被误判为字母错配。
v1.5 (2026-12-22 RSI 修复)：
  - 扩展 family:vu：除 v-↔u- 外同时放行 vu-↔u-（如 vù↔ù、cán vǔ↔cán ǔ），前提 (total_c, total_n) 一致；
  - 增强 --align-dp：除正行号数不等外，等长页若刚性按行号合格率 < 70% 亦自动启用单调 DP 对齐
    （解决如 p0757 教师多出幽灵行且底行淡墨导致等长错位问题）。
v1.4 (2026-12-22 RSI 修复)：
  - 空教师目标豁免：教师目标罗马字剥离标点/空白后为空（如 p0726 L05 "; ; "）时计入
    no_teacher_rom（与 unclear 同理，不计入 judged 分母，不再误判为 NEW）；
  - 新增 17 世纪西式拼写首字母 v↔u 变体族（family:vu，如 vân↔uân、vy↔uy、vān↔uān），
    与 family:gqu 并列计入 VARIANT_KNOWN（前提：(total_c, total_n) 必须一致）；
  - 新增可选 --align-dp 单调 Needleman-Wunsch 动态规划对齐：当读者行数与教师键行数不等
    （如 UST 漏录原稿空汉字行）时自动消除假性级联错位，报告 aligned_by_dp 及未配对行号。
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
from difflib import SequenceMatcher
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

VEL_RE = re.compile(r"(?:^|[\s.,:;/])l\.(?=$|[\s.,:;/])")
SEP_RE = re.compile(r"[.,:;/]+")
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


def is_empty_target(teacher: str) -> bool:
    """教师目标罗马字在剥离标点/空白/上标后是否为空（如 '; ; '）。"""
    lt, (tc, tn) = norm_row(teacher)
    return lt == "" and tc == 0 and tn == 0


def gqu_equiv(a: str, b: str) -> bool:
    def variants(x: str) -> set[str]:
        out = {x}
        if x.startswith("gu"):
            out.add("qu" + x[2:])
        if x.startswith("g"):
            out.add("qu" + x[1:])
        return out
    return bool(variants(a) & variants(b))


def vu_equiv(a: str, b: str) -> bool:
    """17 世纪西式拼写首字母 v↔u 与 vu↔u 变体（[u] 声母常作 v/vu，如 vân↔uân、vy↔uy、vù↔ù）。"""
    if a == b:
        return False
    def variants(x: str) -> set[str]:
        out = {x}
        if x.startswith("vu") and len(x) > 1:
            out.add(x[1:])
        if x.startswith("v"):
            out.add("u" + x[1:])
        return out
    return bool(variants(a) & variants(b))


def row_verdict(ink: str, teacher: str) -> tuple[str, list[str]]:
    if is_empty_target(teacher):
        return "NO_TEACHER_ROM", []
    li, mi = norm_row(ink)
    lt, mt = norm_row(teacher)
    if li == lt and mi == mt:
        return "MATCH", []
    if mi == mt:
        si = split_syl(ink)
        st = split_syl(teacher)
        if len(si) == len(st) and len(si) > 0:
            fams: set[str] = set()
            ok = True
            for (a_l, _, _), (b_l, _, _) in zip(si, st):
                if a_l == b_l:
                    continue
                if gqu_equiv(a_l, b_l):
                    fams.add("gqu")
                elif vu_equiv(a_l, b_l):
                    fams.add("vu")
                else:
                    ok = False
                    break
            if ok and fams:
                return "VARIANT_KNOWN", [f"family:{f}" for f in sorted(fams)]
    diffs = []
    if li != lt:
        diffs.append(f"letters:{li[:28]}≠{lt[:28]}")
    if mi != mt:
        diffs.append(f"marks(c,n):{mi}≠{mt}")
    return "MISMATCH_NEW", diffs


DP_EQUAL_LEN_TRIGGER_RATE = 70.0


def should_align_dp(key_rows: list[dict], rows_read: dict[int, dict]) -> bool:
    """判断是否应触发单调 DP 对齐：正行号数量不等，或等长页刚性按行号合格率 < 70%。"""
    pos_read_count = sum(1 for k in rows_read if k > 0)
    if pos_read_count == 0 or not key_rows:
        return False
    if pos_read_count != len(key_rows):
        return True
    judged = 0
    ok = 0
    for trow in key_rows:
        rr = rows_read.get(int(trow["line"]))
        if rr is None or (rr.get("verdict") or "").strip() == "unclear":
            continue
        target = trow.get("readings_all") or trow.get("romanization") or ""
        v, _ = row_verdict((rr.get("ink") or "").strip(), target)
        if v == "NO_TEACHER_ROM":
            continue
        judged += 1
        if v in ("MATCH", "VARIANT_KNOWN"):
            ok += 1
    if judged == 0:
        return False
    return (ok / judged * 100.0) < DP_EQUAL_LEN_TRIGGER_RATE


def align_rows_dp(
    key_rows: list[dict],
    rows_read: dict[int, dict],
) -> tuple[dict[int, dict], list[int], list[int]]:
    """
    单调 Needleman-Wunsch 动态规划对齐：将正行号盲读序列对齐至教师键行序列。
    返回 (aligned_map[teacher_line -> read_row], unmatched_teacher_lines, unmatched_reader_lines)。
    """
    t_list = list(key_rows)
    r_lines = sorted(k for k in rows_read if k > 0)
    n, m = len(t_list), len(r_lines)
    if n == 0 or m == 0:
        return {}, [int(t["line"]) for t in t_list], list(r_lines)

    gap = -0.5

    def pair_score(trow: dict, rrow: dict) -> float:
        target = trow.get("readings_all") or trow.get("romanization") or ""
        if is_empty_target(target):
            return 0.5
        if (rrow.get("verdict") or "").strip() == "unclear":
            return 0.2
        ink = (rrow.get("ink") or "").strip()
        v, _ = row_verdict(ink, target)
        if v == "MATCH":
            return 10.0
        if v == "VARIANT_KNOWN":
            return 9.0
        li, _ = norm_row(ink)
        lt, _ = norm_row(target)
        sim = SequenceMatcher(None, li, lt).ratio() if (li or lt) else 0.0
        return sim * 4.0 - 1.5

    dp = [[0.0] * (m + 1) for _ in range(n + 1)]
    bt = [[0] * (m + 1) for _ in range(n + 1)]  # 0=diag, 1=up(skip teacher), 2=left(skip reader)
    for i in range(1, n + 1):
        dp[i][0] = i * gap
        bt[i][0] = 1
    for j in range(1, m + 1):
        dp[0][j] = j * gap
        bt[0][j] = 2

    for i in range(1, n + 1):
        trow = t_list[i - 1]
        for j in range(1, m + 1):
            rrow = rows_read[r_lines[j - 1]]
            s_diag = dp[i - 1][j - 1] + pair_score(trow, rrow)
            s_up = dp[i - 1][j] + gap
            s_left = dp[i][j - 1] + gap
            if s_diag >= s_up and s_diag >= s_left:
                dp[i][j] = s_diag
                bt[i][j] = 0
            elif s_up >= s_left:
                dp[i][j] = s_up
                bt[i][j] = 1
            else:
                dp[i][j] = s_left
                bt[i][j] = 2

    aligned: dict[int, dict] = {}
    unmatched_t: list[int] = []
    unmatched_r: list[int] = []
    i, j = n, m
    while i > 0 or j > 0:
        move = bt[i][j]
        if i > 0 and j > 0 and move == 0:
            aligned[int(t_list[i - 1]["line"])] = rows_read[r_lines[j - 1]]
            i -= 1
            j -= 1
        elif i > 0 and (j == 0 or move == 1):
            unmatched_t.append(int(t_list[i - 1]["line"]))
            i -= 1
        else:
            unmatched_r.append(r_lines[j - 1])
            j -= 1
    unmatched_t.reverse()
    unmatched_r.reverse()
    return aligned, unmatched_t, unmatched_r


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch-manifest", type=Path, required=True)
    ap.add_argument("--tag", type=str, default="", help="非空时写入分批文件目录 tagged/<tag>/")
    ap.add_argument("--threshold", type=float, default=90.0, help="批次合格率红线（默认 90%）")
    ap.add_argument("--report-only", action="store_true", help="仅统计诊断，低于红线或缺行仍退出 0（解析错仍退出 2）")
    ap.add_argument("--align-dp", action="store_true", help="行数不等时启用单调 DP 对齐，消除 UST 漏行导致的假性级联错位")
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
    tot = {"rows": 0, "match": 0, "variant": 0, "new": 0, "unclear": 0, "no_teacher_rom": 0, "pending": 0}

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

        key_rows = key.get("rows") or []
        aligned_by_dp = False
        unmatched_teacher: list[int] = []
        unmatched_reader: list[int] = []
        active_read_map = rows_read
        if args.align_dp and should_align_dp(key_rows, rows_read):
            active_read_map, unmatched_teacher, unmatched_reader = align_rows_dp(key_rows, rows_read)
            aligned_by_dp = True

        per = {"pdf_page": pdf_page, "folio": key.get("folio"),
               "rows": len(key_rows), "match": 0, "variant": 0,
               "new": 0, "unclear": 0, "no_teacher_rom": 0, "missing": 0,
               "parse_errors": len(page_parse_errors), "aligned_by_dp": aligned_by_dp,
               "mismatches": []}
        if aligned_by_dp:
            per["unmatched_teacher_lines"] = unmatched_teacher
            per["unmatched_reader_lines"] = unmatched_reader
        for trow in key_rows:
            line = int(trow["line"])
            rr = active_read_map.get(line)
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
            if v == "NO_TEACHER_ROM":
                per["no_teacher_rom"] += 1
                tot["no_teacher_rom"] += 1
                continue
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
        "schema_version": "ink_qa_diff_v1.6",
        "ts": now, "batch": batch_key, "tag": args.tag,
        "totals": {k: tot[k] for k in ("rows", "match", "variant", "new", "unclear", "no_teacher_rom", "pending")},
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
            f.write(json.dumps({"schema_version": "ink_qa_diff_v1.6", "ts": now, "batch": batch_key,
                                "totals": batch_summary["totals"], "parse_errors_count": len(parse_errors_total),
                                "match_rate": rate, "pages": page_results}, ensure_ascii=False) + "\n")
        with (QA_DIR / "new_cases_queue.jsonl").open("a", encoding="utf-8") as f:
            for r in all_new:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"[DIFF v1.6] batch {batch_key} tag={args.tag or '-'}: "
          f"rows={tot['rows']} MATCH={tot['match']} VARIANT_KNOWN={tot['variant']} "
          f"NEW={tot['new']} UNCLEAR={tot['unclear']} NO_TROM={tot['no_teacher_rom']} PENDING={tot['pending']} "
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
