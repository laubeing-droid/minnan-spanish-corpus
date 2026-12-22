#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS 管线 v2 生产版 — 独立只读门禁 (v2_gatekeeper.py)
=====================================================
治理依据：docs/GATE_AMENDMENT_PROTOCOL.md 五标准（S1 系统性缺陷门槛 / S2 只加严不放松 /
S3 渐进启用 / S4 版本化留痕 / S5 裁判与修复绝对分离——本脚本只读裁判，永不写数据、永不自动修复）。

退出码契约（不可绕过）：
  0 = 全部门禁通过
  1 = 数据校验 / 守恒 / 闭合失败
  2 = 契约错误（输入非法、真值 SHA 篡改、声明与实际不符）

七大门禁：
  G1 教师快照防篡改：双重 SHA-256 + 行数/节数/重映射守恒
  G2 全书覆盖守恒：1,140 页分类不变量 + V2_MANIFEST 每页 SHA 与磁盘一致 + v1 原件零改动
  G3 字符/修饰符反回归自测（RSI T1–T7），任一失败熔断
  G4 体例标记语义保护：凡教师含 */□/Gxxx 锁定的行，v2 active H/M 必须逐字节等于教师值（零私自补字）
  G5 分歧台账守恒与闭合：页级条目守恒 + 教师锚文本逐字节回验 UST.md + 队列守恒
  G6 零静默改写与声调同步：active_v2_fields 采纳值必须逐字节来自教师快照或 v1 原值；脏声调必须留 raw
  G7 单写者锁与检查点完整性：无残留脏锁、checkpoint 齐全、全部页 attempts_used <= 2
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

TOOLS_DIR = Path(__file__).resolve().parent
M2_DIR = TOOLS_DIR.parent
WORKSPACE_ROOT = M2_DIR.parent.parent

sys.path.insert(0, str(M2_DIR / "v2_prototype"))
from aligner_v2 import compare_hanzi, compare_romanization, load_verified_teacher_snapshot  # noqa: E402

FAILURES: List[str] = []


def fail(msg: str) -> None:
    FAILURES.append(msg)
    print(f"  [FAIL] {msg}")


def contract_error(msg: str) -> None:
    print(f"  [CONTRACT-ERROR] {msg}")
    print("[GATE RESULT] exit 2 (契约错误)")
    sys.exit(2)


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ─────────────────────────── G3 反回归自测 ───────────────────────────

def gate_g3_selftests() -> None:
    print("[G3] 字符/修饰符反回归自测 (RSI T1–T7)")
    # T1 鼻尾 ŋ 不得被吞
    r = compare_romanization("Pēŋ.", [{"reading_idx": 1, "sub_hanzi": "", "romanization_raw": "Pe", "ipa_raw": ""}], {})
    if r["status"] != "SUBSTANTIVE_M_DIFF":
        fail(f"T1 失败: Pēŋ. vs Pe 应判实质分歧，实际 {r['status']}")
    # T2 上置 ᶜ 位置不同仅属体例差
    r = compare_romanization("quêng cuéᶜ", [{"reading_idx": 1, "sub_hanzi": "", "romanization_raw": "quêng cᶜué", "ipa_raw": ""}], {})
    if r["status"] != "CONVENTION_DIFF":
        fail(f"T2 失败: cuéᶜ vs cᶜué 应判体例差，实际 {r['status']}")
    # T3 ᶜ 缺失必升格实质分歧
    r = compare_romanization("Pá", [{"reading_idx": 1, "sub_hanzi": "", "romanization_raw": "pᶜa", "ipa_raw": ""}], {})
    if r["status"] != "SUBSTANTIVE_M_DIFF":
        fail(f"T3 失败: Pá vs pᶜa 应判实质分歧，实际 {r['status']}")
    # T4 鼻化 ⁿ vs 组合波浪 ̃ 属体例差
    r = compare_romanization("choā\u0303", [{"reading_idx": 1, "sub_hanzi": "", "romanization_raw": "choā\u207f", "ipa_raw": ""}], {})
    if r["status"] != "CONVENTION_DIFF":
        fail(f"T4 失败: choā̃ vs choāⁿ 应判体例差，实际 {r['status']}")
    # T5 阳入竖线 \u030d 缺失属体例差（教师有、v1 无标）；另验 \u030d vs 尖顶 \u0302 分支
    r = compare_romanization("sit", [{"reading_idx": 1, "sub_hanzi": "", "romanization_raw": "si\u030dt", "ipa_raw": ""}], {})
    if r["status"] != "CONVENTION_DIFF":
        fail(f"T5 失败: sit vs si\u030dt 应判体例差，实际 {r['status']}")
    r = compare_romanization("sî t".replace(" ", ""), [{"reading_idx": 1, "sub_hanzi": "", "romanization_raw": "si\u030dt", "ipa_raw": ""}], {})
    if r["status"] != "CONVENTION_DIFF":
        fail(f"T5b 失败: sît vs si\u030dt 应判体例差，实际 {r['status']}")
    # T5c: si\u030dt（阳入竖线）与 si\u0301t（锐音符）非同串，锐音符差异必须判实质分歧（防体例误报扩面）
    r = compare_romanization("si\u030dt", [{"reading_idx": 1, "sub_hanzi": "", "romanization_raw": "si\u0301t", "ipa_raw": ""}], {})
    if r["status"] != "SUBSTANTIVE_M_DIFF":
        fail(f"T5c 失败: si\u030dt vs si\u0301t 应判实质分歧，实际 {r['status']}")
    # T6 汉字空串/[未答] 严禁匹配非空真值
    r = compare_hanzi("[未答]", "全", {})
    if r["status"] != "SUBSTANTIVE_HANZI_DIFF":
        fail(f"T6 失败: [未答] vs 全 应判实质分歧，实际 {r['status']}")
    r = compare_hanzi("", "全", {})
    if r["status"] != "SUBSTANTIVE_HANZI_DIFF":
        fail(f"T6b 失败: 空串 vs 全 应判实质分歧，实际 {r['status']}")
    # T7 G 标记锁不得掩盖 M 栏实质分歧（防掩盖规则）
    markers = {"has_star": False, "has_square": False, "square_role": "none", "g_ids": ["G001"], "adjudicated_non_todo": True}
    h = compare_hanzi("中〔原图字 G001〕", "中〔原图字 G001〕", markers)
    m = compare_romanization("chiet", [{"reading_idx": 1, "sub_hanzi": "", "romanization_raw": "chier", "ipa_raw": ""}], markers)
    if h["status"] != "EXACT" or not h.get("marker_locked"):
        fail(f"T7 失败: G001 相同应锁 H，实际 {h['status']}")
    if m["status"] != "SUBSTANTIVE_M_DIFF":
        fail(f"T7 失败: chiet vs chier 应判实质分歧，实际 {m['status']}")
    if not FAILURES:
        print("  [PASS] T1–T7 全绿")


# ─────────────────────────── 主流程 ───────────────────────────

def run_gatekeeper(corpus_dir: Path) -> int:
    print("=" * 72)
    print("DHS v2 独立只读门禁 v2_gatekeeper.py (G1–G7)")
    print("=" * 72)

    # 路径契约
    required = {
        "folio_map": corpus_dir / "folio_pdf_map_v2.json",
        "v2_manifest": corpus_dir / "V2_MANIFEST.json",
        "checkpoint2": corpus_dir / "checkpoint_stage2.json",
        "snapshot": corpus_dir / "snapshots" / "teacher_snapshot.jsonl",
        "snapshot_manifest": corpus_dir / "snapshots" / "teacher_snapshot_manifest.json",
        "migration_receipt": corpus_dir / "V2_MIGRATION_RECEIPT.json",
        "report": corpus_dir / "reports" / "M2_FULL_RECONCILIATION_REPORT.json",
    }
    for name, p in required.items():
        if not p.exists():
            contract_error(f"缺少必需产物 {name}: {p}")

    # G7 前置：残留脏锁
    lock = corpus_dir / ".v2_corpus.lock"
    if lock.exists():
        contract_error(f"检测到残留单写者锁: {lock}")

    # ── G1 教师快照防篡改 ──
    print("[G1] 教师快照防篡改门禁")
    try:
        t_manifest, teacher_by_folio = load_verified_teacher_snapshot(corpus_dir / "snapshots", WORKSPACE_ROOT)
    except ValueError as exc:
        contract_error(str(exc))
    if t_manifest.get("records_count") != 20371 or t_manifest.get("sections_count") != 1086:
        contract_error("教师快照行数/节数声明异常")
    remaps = t_manifest.get("remap_rules") or []
    if len(remaps) != 3:
        contract_error(f"重映射规则数异常: {len(remaps)}")
    merged = t_manifest.get("merged_sections_hint") or {}
    if set(merged.keys()) != {"733", "922"}:
        contract_error(f"并页提示异常: {sorted(merged.keys())}")
    print("  [PASS] 双重 SHA-256 + 20,371 行 / 1,086 节 / 3 重映射 / 2 并页提示 守恒")

    # ── G3 反回归自测 ──
    gate_g3_selftests()

    # ── G2 覆盖守恒 ──
    print("[G2] 全书 1,140 页覆盖守恒门禁")
    folio_map = json.loads(required["folio_map"].read_text("utf-8"))
    if folio_map.get("provenance", {}).get("teacher_snapshot_sha256") != t_manifest["snapshot_jsonl_sha256"]:
        contract_error("folio_map 与教师快照 SHA 血缘断裂")
    ci = folio_map.get("coverage_invariant", {})
    expected_ci = {"front_matter_excluded": 29, "non_lexicographic_modern_insert": 8,
                   "modern_toc_in_v1_manifest": 1, "supplement_2col_no_hanzi": 11, "main_4col_body": 1091}
    for k, v in expected_ci.items():
        if ci.get(k) != v:
            fail(f"G2 覆盖分类 {k}={ci.get(k)} != 预期 {v}")
    if ci.get("sum_check") != 1140:
        fail(f"G2 总页数不守恒: {ci.get('sum_check')}")
    if ci.get("folios_covered_count") != 1102 or ci.get("folios_missing"):
        fail(f"G2 叶码覆盖异常: {ci.get('folios_covered_count')} / missing={ci.get('folios_missing')}")
    if folio_map.get("special_pages_summary") is None or len(folio_map.get("special_pages_summary", [])) < 8:
        fail("G2 特殊页登记缺失")

    v2_manifest = json.loads(required["v2_manifest"].read_text("utf-8"))
    pages_meta = v2_manifest.get("pages", {})
    if len(pages_meta) != 1103:
        fail(f"G2 V2_MANIFEST 页数 {len(pages_meta)} != 1103")

    # v1 原件零改动 + v2 页件 SHA 与磁盘一致
    v1_tampered = 0
    v2_sha_mismatch = 0
    for pkey, meta in pages_meta.items():
        v1_path = M2_DIR / f"blind_read_p{pkey}.json"
        if sha256_file(v1_path) != meta["supersedes_v1_sha256"]:
            v1_tampered += 1
            if v1_tampered <= 3:
                fail(f"G2 v1 原件被改动: p{pkey}")
        v2_path = corpus_dir / meta["v2_page_file"]
        if sha256_file(v2_path) != meta["v2_page_sha256"]:
            v2_sha_mismatch += 1
            if v2_sha_mismatch <= 3:
                fail(f"G2 v2 页件 SHA 失配: p{pkey}")
    if v1_tampered == 0:
        print("  [PASS] 1,103 份 v1 原件 SHA-256 与封存时零差异（零改动）")
    if v2_sha_mismatch == 0:
        print("  [PASS] 1,103 份 v2 页件 SHA-256 与 V2_MANIFEST 全部一致")

    # ── G5/G6 逐页深检（教师锚文本回验 UST.md + 采纳值溯源 + 脏声调留痕）──
    print("[G5/G6] 台账守恒 + 零静默改写逐页深检")
    ust_path = WORKSPACE_ROOT / t_manifest["source_path"]
    if not ust_path.is_absolute():
        ust_path = WORKSPACE_ROOT / ust_path
    ust_lines: List[str] = ust_path.read_text("utf-8").splitlines()

    teacher_by_id: Dict[str, Dict[str, Any]] = {}
    for f, recs in teacher_by_folio.items():
        for r in recs:
            teacher_by_id[r["record_id"]] = r

    total_v1_rows = 0
    total_rows_with_v1pos = 0
    attempts_violations = 0
    g4_violations = 0
    g5_anchor_violations = 0
    g6_adopt_violations = 0
    g6_tone_violations = 0
    class_counter: Counter = Counter()
    status_counter: Counter = Counter()

    CANONICAL_TONES = {"T00 (無標號)", "T01 (升斜)", "T02 (降斜)", "T03 (尖頂帽)", "T04 (凹角)", "T05 (平橫)", "T06/T07 (交叉入聲號)", "T99 (污損難辨)"}

    for pkey, meta in sorted(pages_meta.items()):
        page = json.loads((corpus_dir / meta["v2_page_file"]).read_text("utf-8"))
        status_counter[page["page_status"]] += 1
        if page["provenance"]["supersedes_v1_sha256"] != meta["supersedes_v1_sha256"]:
            fail(f"G5 p{pkey} 页内 v1 SHA 与清单不一致")
        if page["attempts_used"] > 2:
            attempts_violations += 1
            if attempts_violations <= 3:
                fail(f"G7 p{pkey} attempts_used={page['attempts_used']} 超上限 2")

        v1_doc = json.loads((M2_DIR / f"blind_read_p{pkey}.json").read_text("utf-8"))
        v1_by_pos = {e["position"]: e for e in (v1_doc.get("entries") or [])}

        seen_v1_positions = []
        for row in page["entries"]:
            class_counter[row["diff_classification"]["primary_class"]] += 1
            pos = row.get("v1_position")
            if pos is not None:
                seen_v1_positions.append(pos)
                total_rows_with_v1pos += 1
                if pos not in v1_by_pos:
                    g5_anchor_violations += 1
                    if g5_anchor_violations <= 5:
                        fail(f"G5 p{pkey} pos={pos} 不在 v1 源文件")
                    continue
                e = v1_by_pos[pos]
                dip = row.get("diplomatic_manuscript") or {}
                # G6: 照录层必须逐字节等于 v1 原值
                pairs = [
                    ("v1_L", e.get("source_L", "")), ("v1_H", e.get("source_H", "")),
                    ("v1_M", e.get("source_M", "")), ("v1_R", e.get("source_R", "")),
                    ("v1_tone_marks_M", e.get("tone_marks_M", [])), ("v1_tone_marks_R", e.get("tone_marks_R", [])),
                ]
                for k, expect in pairs:
                    if dip.get(k) != expect:
                        g6_adopt_violations += 1
                        if g6_adopt_violations <= 5:
                            fail(f"G6 p{pkey} pos={pos} 照录字段 {k} 被改写")
                # G6: 脏声调必须原样留痕
                dirty_flag = False
                for field in ("tone_marks_M", "tone_marks_R"):
                    for v in (e.get(field) or []):
                        if not (isinstance(v, str) and v in CANONICAL_TONES):
                            dirty_flag = True
                legacy = row.get("legacy_tone_marks_raw")
                if dirty_flag and legacy is None:
                    g6_tone_violations += 1
                    if g6_tone_violations <= 5:
                        fail(f"G6 p{pkey} pos={pos} 脏声调未留 legacy raw")
                if (not dirty_flag) and legacy is not None:
                    g6_tone_violations += 1
                    if g6_tone_violations <= 5:
                        fail(f"G6 p{pkey} pos={pos} 合规声调被误标脏")

            tnorm = row.get("teacher_normalized")
            if tnorm is not None:
                tr = teacher_by_id.get(tnorm["record_id"])
                if tr is None:
                    g5_anchor_violations += 1
                    if g5_anchor_violations <= 5:
                        fail(f"G5 p{pkey} 教师记录 {tnorm['record_id']} 不在快照")
                    continue
                # G5: 锚文本逐字节回验 UST.md 原行
                if tnorm.get("source_line_no") is not None:
                    src_line = ust_lines[tnorm["source_line_no"] - 1]
                    if src_line != tnorm.get("raw_line"):
                        g5_anchor_violations += 1
                        if g5_anchor_violations <= 5:
                            fail(f"G5 p{pkey} 教师 raw_line 与 UST.md 行 {tnorm['source_line_no']} 失配")
                # G4: 标记锁行禁止补字
                if tr["markers"].get("g_ids") or tr["markers"].get("has_star") or tr["markers"].get("has_square"):
                    active = row.get("active_v2_fields") or {}
                    if active.get("H") != tr["hanzi_raw"]:
                        g4_violations += 1
                        if g4_violations <= 5:
                            fail(f"G4 p{pkey} pos={pos} 标记锁行 active_H 被私自改写: {active.get('H')!r} != {tr['hanzi_raw']!r}")
                # G6: 采纳值必须逐字节来自教师快照
                active = row.get("active_v2_fields") or {}
                if active and active.get("adoption_policy") == "TEACHER_DIRECT_ADOPT_D4":
                    if active.get("H") != tr["hanzi_raw"] or active.get("M") != tr["romanization_joined"]:
                        g6_adopt_violations += 1
                        if g6_adopt_violations <= 5:
                            fail(f"G6 p{pkey} pos={pos} 采纳值与教师快照不一致")

        # G5: v1 条目守恒（页内 v1 行集合与源文件完全一致）
        if sorted(seen_v1_positions) != sorted(v1_by_pos.keys()):
            g5_anchor_violations += 1
            fail(f"G5 p{pkey} v1 条目集合不守恒: rows={len(seen_v1_positions)} vs v1={len(v1_by_pos)}")
        total_v1_rows += len(v1_by_pos)

    if attempts_violations == 0:
        print("  [PASS] G7 全部 1,103 页 attempts_used <= 2")
    if g4_violations == 0:
        print("  [PASS] G4 标记锁行零私自补字/改写")
    if g5_anchor_violations == 0:
        print(f"  [PASS] G5 {total_v1_rows} 条 v1 条目守恒 + 教师锚文本逐字节回验 UST.md 零错位")
    if g6_adopt_violations == 0 and g6_tone_violations == 0:
        print("  [PASS] G6 照录层零静默改写 + 采纳值逐字节溯源 + 脏声调全量留痕")

    # G5 队列守恒
    report = json.loads(required["report"].read_text("utf-8"))
    if report["totals"]["v1_entries_total"] != total_v1_rows:
        fail(f"G5 报告条目总数 {report['totals']['v1_entries_total']} != 深检 {total_v1_rows}")
    if sum(status_counter.values()) != 1103:
        fail(f"G5 页级状态计数不守恒: {sum(status_counter.values())}")
    if dict(sorted(class_counter.items())) != report["by_primary_class"]:
        fail("G5 分类分布与报告不一致")

    # G7 检查点
    print("[G7] 单写者锁与检查点完整性门禁")
    ckpt = json.loads(required["checkpoint2"].read_text("utf-8"))
    ck = ckpt.get("inputs", {})
    if ck.get("teacher_snapshot_sha256") != t_manifest["snapshot_jsonl_sha256"]:
        fail("G7 检查点教师快照 SHA 链断裂")
    if ck.get("folio_map_sha256") != sha256_file(required["folio_map"]):
        fail("G7 检查点 folio_map SHA 链断裂")
    if ckpt.get("conservation", {}).get("pages_processed") != 1103:
        fail("G7 检查点页数守恒异常")
    print("  [PASS] 检查点 SHA 链条连续 + 无残留脏锁")

    # ── 汇总 ──
    print("=" * 72)
    if FAILURES:
        print(f"[GATE RESULT] exit 1 — {len(FAILURES)} 项数据校验失败")
        return 1
    print("[GATE RESULT] exit 0 — G1–G7 全部通过")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="DHS v2 独立只读门禁 (G1–G7)")
    parser.add_argument("--corpus-dir", type=Path, default=M2_DIR / "v2_corpus")
    args = parser.parse_args()
    try:
        return run_gatekeeper(args.corpus_dir)
    except SystemExit:
        raise
    except Exception as exc:
        print(f"[UNEXPECTED] {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
