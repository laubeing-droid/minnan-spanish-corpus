#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS 管线 v2 原型 — 独立只读验收门禁 (verify_v2_prototype.py)
===========================================================
原则：
  - 严格只读（除在系统 tempfile.TemporaryDirectory() 内执行故障注入负例测试外，不写仓库内任何文件）。
  - 绝不假 PASS：任一断言、守恒检查、RSI 反回归测试或负例退出码测试失败，均打印明确 [FAIL] 并返回非零退出码 (1)。
"""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

PROTOTYPE_DIR = Path(__file__).resolve().parent
M2_DIR = PROTOTYPE_DIR.parent
LITERATURE_DIR = M2_DIR.parent
WORKSPACE_ROOT = LITERATURE_DIR.parent

SNAPSHOT_DIR = PROTOTYPE_DIR / "snapshots"
PILOT_DIR = PROTOTYPE_DIR / "pilot_output"

sys.path.insert(0, str(PROTOTYPE_DIR))
import aligner_v2  # noqa: E402

# 运行前固化的 5 个只读正式文件基线 SHA-256（证明零污染）
READONLY_BASELINES = {
    "docs/《西班牙—华语辞典》(Dictionario Hispánico Sinicum, UST).md": (
        978754,
        "b675b8d45831516e08e46073fb8cb15e240ea6fff04a8a43c68e7f2df1987ce9",
    ),
    "architect_gatekeeper.py": (
        12415,
        "470339fa4d58dd85e2eaa0c6dd2665419742393b2eddd27d515e085774396e93",
    ),
    "literature/workspace_m2_dhs834/BLIND_READ_MANIFEST.json": (
        290004,
        "493a65c58f849f4531873c27869381bcd15b76392ad95290abb907a6680ffd05",
    ),
    "literature/workspace_m2_dhs834/blind_read_p0045.json": (
        6795,
        "cbacf9dd93a8943033b340a3da1ce397f4fbf1368454e14984ac856629b9ad64",
    ),
    "literature/workspace_m2_dhs834/blind_read_p0030.json": (
        32113,
        "bf176b8bceda2e368f72e0943917cc7cc0e1f16d664a3f38cd2be6a7724904de",
    ),
}


class Verifier:
    def __init__(self) -> None:
        self.results: List[Tuple[str, bool, str]] = []

    def check(self, name: str, cond: bool, detail: str = "") -> None:
        self.results.append((name, bool(cond), detail))
        tag = "PASS" if cond else "FAIL"
        msg = f"[{tag}] {name}"
        if detail:
            msg += f" — {detail}"
        print(msg)

    def all_passed(self) -> bool:
        return all(ok for _, ok, _ in self.results)


def check_readonly_zero_contamination(v: Verifier) -> None:
    print("\n=== 1. 只读正式资产零污染与 v1 门禁回归 ===")
    for rel, (exp_bytes, exp_sha) in READONLY_BASELINES.items():
        p = WORKSPACE_ROOT / rel
        if not p.exists():
            v.check(f"RO:{rel}", False, "文件不存在")
            continue
        data = p.read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        v.check(
            f"RO:{Path(rel).name}",
            len(data) == exp_bytes and sha == exp_sha,
            f"bytes={len(data)} sha={sha[:12]}...",
        )

    r = subprocess.run(
        [sys.executable, "-X", "utf8", str(WORKSPACE_ROOT / "architect_gatekeeper.py")],
        cwd=str(WORKSPACE_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    v.check(
        "v1 architect_gatekeeper.py 全库回归",
        r.returncode == 0 and "[PASS]" in r.stdout and "[ARCHITECT GATE FAILED]" not in r.stdout,
        f"exit={r.returncode}",
    )


def check_teacher_snapshot(v: Verifier) -> Tuple[Dict[str, Any], List[str]]:
    print("\n=== 2. 不可变教师快照完整性与守恒校验 ===")
    manifest_path = SNAPSHOT_DIR / "teacher_snapshot_manifest.json"
    jsonl_path = SNAPSHOT_DIR / "teacher_snapshot.jsonl"
    ckpt_path = SNAPSHOT_DIR / "checkpoint_stage1_teacher.json"

    v.check("快照三件套存在", manifest_path.exists() and jsonl_path.exists() and ckpt_path.exists())
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    ckpt = json.loads(ckpt_path.read_text(encoding="utf-8"))

    ust_path = WORKSPACE_ROOT / manifest["source_path"]
    ust_bytes = ust_path.read_bytes()
    ust_lines = ust_bytes.decode("utf-8").splitlines()
    ust_sha = hashlib.sha256(ust_bytes).hexdigest()
    jsonl_sha = hashlib.sha256(jsonl_path.read_bytes()).hexdigest()

    v.check("UST.md SHA-256 锁定一致", ust_sha == manifest["source_sha256"], ust_sha[:16])
    v.check("teacher_snapshot.jsonl SHA-256 锁定一致", jsonl_sha == manifest["snapshot_jsonl_sha256"], jsonl_sha[:16])
    v.check("Stage 1 检查点 SHA-256 一致", ckpt["outputs"]["teacher_snapshot.jsonl"]["sha256"] == jsonl_sha)
    v.check("节数守恒 == 1086", manifest["sections_count"] == 1086, f"got={manifest['sections_count']}")
    v.check("总行数守恒 == 20371", manifest["records_count"] == 20371, f"got={manifest['records_count']}")

    recs = [json.loads(ln) for ln in jsonl_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    v.check("JSONL 实际解析条数 == 20371", len(recs) == 20371, f"got={len(recs)}")

    eff_folios = {r["effective_folio"] for r in recs}
    v.check(
        "3 处排印错漏叶码重映射就位 (184, 473, 1090)",
        all(f in eff_folios for f in (184, 473, 1090)),
        f"effective_folios={len(eff_folios)}",
    )
    v.check(
        "2 处漏印叶号并页打标就位 (733/734, 922/923)",
        manifest["merged_sections_hint"] == {"733": [733, 734], "922": [922, 923]},
    )

    # 逐行锚文本与 source_line_no 100% 抽核（全量 20,371 行逐字符比对 UST.md 原行！）
    anchor_mismatches = 0
    for r in recs:
        ln_no = r["source_line_no"]
        if ln_no < 1 or ln_no > len(ust_lines) or ust_lines[ln_no - 1] != r["raw_line"]:
            anchor_mismatches += 1
    v.check(
        "全库 20,371 行 source_line_no 与 raw_line 逐字节对齐 UST.md",
        anchor_mismatches == 0,
        f"mismatches={anchor_mismatches}",
    )

    mk = manifest["marker_stats"]
    v.check(
        "体例标记守恒 (*=7行/11字, □=121行/122字, G=161次/104号)",
        mk["star_lines"] == 7 and mk["star_chars"] == 11 and mk["square_lines"] == 121
        and mk["square_chars"] == 122 and mk["g_occurrences_in_body"] == 161 and mk["g_unique_in_body"] == 104,
        json.dumps(mk, ensure_ascii=False),
    )
    return manifest, ust_lines


def check_rsi_regression_assertions(v: Verifier) -> None:
    print("\n=== 3. RSI 反回归硬断言自测 (T1-T7) ===")
    # T1: 鼻尾 ŋ 不得被吞
    r1 = aligner_v2.compare_romanization("Pēŋ.", [{"romanization_raw": "Pe", "ipa_raw": "pe¹"}])
    v.check("T1 鼻尾 ŋ 保真 (Pēŋ. != Pe)", r1["status"] == "SUBSTANTIVE_M_DIFF", f"status={r1['status']}")

    # T2: 上置字符 ᶜ 位置敏感（不可静默判 EXACT）
    r2 = aligner_v2.compare_romanization("quêng cuéᶜ", [{"romanization_raw": "quêng cᶜué", "ipa_raw": "kiŋ⁵-kʻue¹"}])
    v.check(
        "T2 上置字符 ᶜ 位置敏感 (入 CONVENTION_DIFF 非 EXACT)",
        r2["status"] == "CONVENTION_DIFF" and "ASPIRATION_C_PLACEMENT" in r2["convention_reasons"],
        f"status={r2['status']} reasons={r2['convention_reasons']}",
    )

    # T3: 送气符 ᶜ 缺失必升级为实质分歧
    r3 = aligner_v2.compare_romanization("Pá chuỳ", [{"romanization_raw": "pᶜa chùy", "ipa_raw": "pʻaʔ⁷-tsui³"}])
    v.check("T3 送气符 ᶜ 缺失判 SUBSTANTIVE_M_DIFF", r3["status"] == "SUBSTANTIVE_M_DIFF", f"status={r3['status']}")

    # T4: 鼻化上标 ⁿ vs 组合波浪符 ̃（不得判 EXACT）
    r4a = aligner_v2.compare_romanization("choā̃", [{"romanization_raw": "choāⁿ", "ipa_raw": "tsuã²"}])
    r4b = aligner_v2.compare_romanization("Cuý̃", [{"romanization_raw": "cúyⁿ", "ipa_raw": "kuĩ¹"}])
    v.check(
        "T4 鼻化 ⁿ/̃ 差异不得静默判 EXACT",
        r4a["status"] == "CONVENTION_DIFF" and r4b["status"] == "SUBSTANTIVE_M_DIFF",
        f"choā̃={r4a['status']}, Cuý̃={r4b['status']}",
    )

    # T5: 阳入竖线 U+030D 敏感
    r5 = aligner_v2.compare_romanization("sit", [{"romanization_raw": "si̍t", "ipa_raw": "sit⁸"}])
    v.check("T5 阳入竖线 U+030D 敏感 (si̍t != sit)", r5["status"] == "CONVENTION_DIFF", f"status={r5['status']}")

    # T6: 汉字缺答 / 空串严禁假 PASS
    r6a = aligner_v2.compare_hanzi("", "全")
    r6b = aligner_v2.compare_hanzi("[未答]", "全")
    v.check(
        "T6 汉字空串/[未答] 严禁假 PASS",
        r6a["status"] == "SUBSTANTIVE_HANZI_DIFF" and r6b["status"] == "SUBSTANTIVE_HANZI_DIFF",
        f"empty={r6a['status']}, unanswered={r6b['status']}",
    )

    # T7: G 标记锁定绝不掩盖同行 M 实质分歧
    h7 = aligner_v2.compare_hanzi("中 節", "中〔原图字 G001〕", {"g_ids": ["G001"], "adjudicated_non_todo": True})
    m7 = aligner_v2.compare_romanization("tiǒng chiet", [{"romanization_raw": "tiǒng chier", "ipa_raw": "tiɔŋ⁶-tsiat⁷"}])
    c7 = aligner_v2.classify_entry(h7, m7, {"readings": [{"romanization_raw": "tiǒng chier"}]})
    v.check(
        "T7 G001 标记锁不掩盖 chiet/chier 实质分歧",
        c7["primary_class"] == "SUBSTANTIVE_DIVERGE"
        and "TEACHER_ADJUDICATED_MARKER_H" in c7["secondary_flags"]
        and c7["hanzi_comparison"]["g_ids"] == ["G001"],
        f"primary={c7['primary_class']} flags={c7['secondary_flags']}",
    )


def check_pilot_outputs(v: Verifier, ust_lines: List[str]) -> None:
    print("\n=== 4. 2 页隔离试点结果、守恒与锚点保真校验 ===")
    ckpt_path = PILOT_DIR / "checkpoint_stage2_pilot.json"
    p45_path = PILOT_DIR / "v2_aligned_p0045.json"
    p30_path = PILOT_DIR / "v2_aligned_p0030.json"
    div_path = PILOT_DIR / "diverge_ledger_pilot.jsonl"
    def_path = PILOT_DIR / "deferred_convention_pilot.jsonl"

    v.check(
        "试点产物与检查点齐全",
        all(p.exists() for p in (ckpt_path, p45_path, p30_path, div_path, def_path)),
    )
    v.check("单写者锁已干净释放", not (PROTOTYPE_DIR / aligner_v2.LOCK_FILE_NAME).exists())

    ckpt = json.loads(ckpt_path.read_text(encoding="utf-8"))
    v.check("试点页数 ≤ 2", len(ckpt["pilot_pages"]) <= 2, f"pages={ckpt['pilot_pages']}")

    # 校验 p0045 (folio 16, SEALED_PASS)
    p45 = json.loads(p45_path.read_text(encoding="utf-8"))
    v1_45 = json.loads((M2_DIR / "blind_read_p0045.json").read_text(encoding="utf-8"))
    v1_45_by_pos = {e["position"]: e for e in v1_45["entries"]}
    v.check(
        "p0045 条目守恒 (18/18) 且重试 ≤ 2",
        p45["resolved_folio"] == 16
        and p45["counts"]["v1_entries_count"] == 18
        and p45["counts"]["teacher_entries_count"] == 18
        and len(p45["entries"]) == 18
        and sum(p45["counts"]["by_primary_class"].values()) == 18
        and p45["attempts_used"] <= 2,
        json.dumps(p45["counts"]["by_primary_class"], ensure_ascii=False),
    )

    p45_anchor_err = 0
    for row in p45["entries"]:
        src = v1_45_by_pos[row["v1_position"]]
        if (row["v1_H"] != src["source_H"] or row["v1_M"] != src["source_M"]
                or row["v1_R"] != src["source_R"] or row["v1_L"] != src["source_L"]):
            p45_anchor_err += 1
        if ust_lines[row["teacher_source_line_no"] - 1] != row["teacher_raw_line"]:
            p45_anchor_err += 1
    v.check("p0045 全部 18 条 v1/教师锚文本逐字节取自源头", p45_anchor_err == 0, f"errors={p45_anchor_err}")

    row2 = next(r for r in p45["entries"] if r["v1_position"] == 2)
    v.check(
        "p0045 #2 原样锁定 G001 且未掩盖 chiet/chier 分歧",
        row2["teacher_H"] == "中〔原图字 G001〕"
        and row2["diff_classification"]["primary_class"] == "SUBSTANTIVE_DIVERGE"
        and "H" in row2["diff_classification"]["marker_locked_fields"],
    )

    # 校验 p0030 (folio 1, 教师未覆盖页)
    p30 = json.loads(p30_path.read_text(encoding="utf-8"))
    v1_30 = json.loads((M2_DIR / "blind_read_p0030.json").read_text(encoding="utf-8"))
    v.check(
        "p0030 (教师未覆盖页) 48/48 路由 FALLBACK_VISUAL_READ、零伪匹配",
        p30["resolved_folio"] == 1
        and p30["page_status"] == "TEACHER_UNCOVERED_FALLBACK"
        and len(p30["entries"]) == 48
        and p30["counts"]["by_primary_class"] == {"TEACHER_UNCOVERED_PAGE": 48}
        and all(r["teacher_record_id"] is None for r in p30["entries"])
        and len(v1_30["entries"]) == 48,
    )

    # 台账计数与检查点 SHA 守恒
    div_lines = [json.loads(l) for l in div_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    def_lines = [json.loads(l) for l in def_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    exp_div = p45["counts"]["by_primary_class"].get("SUBSTANTIVE_DIVERGE", 0)
    exp_def = (
        p45["counts"]["by_primary_class"].get("CONVENTION_DIFF", 0)
        + p45["counts"]["by_primary_class"].get("FORMAT_NOISE_ONLY", 0)
    )
    v.check(
        "分歧/延迟台账条数严格守恒",
        len(div_lines) == exp_div and len(def_lines) == exp_def,
        f"diverge={len(div_lines)}/{exp_div}, deferred={len(def_lines)}/{exp_def}",
    )
    v.check(
        "Stage 2 检查点全部 SHA-256 吻合",
        ckpt["pages"]["0045"]["sha256"] == hashlib.sha256(p45_path.read_bytes()).hexdigest()
        and ckpt["pages"]["0030"]["sha256"] == hashlib.sha256(p30_path.read_bytes()).hexdigest()
        and ckpt["ledgers"]["diverge_ledger_pilot.jsonl"]["sha256"] == hashlib.sha256(div_path.read_bytes()).hexdigest()
        and ckpt["ledgers"]["deferred_convention_pilot.jsonl"]["sha256"] == hashlib.sha256(def_path.read_bytes()).hexdigest(),
    )


def check_fault_injection_nonzero(v: Verifier) -> None:
    print("\n=== 5. 故障注入负例测试（失败必须返回非零退出码） ===")
    with tempfile.TemporaryDirectory(prefix="dhs_v2_fault_") as td:
        tmp = Path(td)

        # 负例 A：篡改教师快照清单 SHA-256 → aligner_v2 必须以非零退出码拒绝执行
        bad_snap = tmp / "bad_snapshots"
        bad_snap.mkdir()
        shutil.copy2(SNAPSHOT_DIR / "teacher_snapshot.jsonl", bad_snap / "teacher_snapshot.jsonl")
        bad_man = json.loads((SNAPSHOT_DIR / "teacher_snapshot_manifest.json").read_text(encoding="utf-8"))
        bad_man["snapshot_jsonl_sha256"] = "0" * 64
        (bad_snap / "teacher_snapshot_manifest.json").write_text(
            json.dumps(bad_man, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        ra = subprocess.run(
            [
                sys.executable, "-X", "utf8", str(PROTOTYPE_DIR / "aligner_v2.py"),
                "--pages", "45",
                "--snapshot-dir", str(bad_snap),
                "--out-dir", str(tmp / "out_a"),
            ],
            cwd=str(WORKSPACE_ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        v.check(
            "负例 A：篡改教师快照 SHA-256 拒绝运行（非零退出）",
            ra.returncode == 2 and "SHA-256 失配" in ra.stderr,
            f"exit={ra.returncode}",
        )

        # 负例 B：超试点页数上限（3 页 > 2 页）→ 必须非零退出
        rb = subprocess.run(
            [
                sys.executable, "-X", "utf8", str(PROTOTYPE_DIR / "aligner_v2.py"),
                "--pages", "45,30,41",
                "--snapshot-dir", str(SNAPSHOT_DIR),
                "--out-dir", str(tmp / "out_b"),
            ],
            cwd=str(WORKSPACE_ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        v.check(
            "负例 B：超过试点 ≤2 页硬限制被拦截（非零退出）",
            rb.returncode == 2,
            f"exit={rb.returncode}",
        )

        # 负例 C：单写者锁冲突 → 必须非零退出
        lock_parent = tmp / "lock_test"
        lock_parent.mkdir()
        (lock_parent / aligner_v2.LOCK_FILE_NAME).write_text('{"pid": 999999}', encoding="utf-8")
        rc = subprocess.run(
            [
                sys.executable, "-X", "utf8", str(PROTOTYPE_DIR / "aligner_v2.py"),
                "--pages", "45",
                "--snapshot-dir", str(SNAPSHOT_DIR),
                "--out-dir", str(lock_parent / "pilot_output"),
            ],
            cwd=str(WORKSPACE_ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        v.check(
            "负例 C：单写者锁冲突拦截并发写（非零退出）",
            rc.returncode == 1 and "单写者锁冲突" in rc.stderr,
            f"exit={rc.returncode}",
        )


def main() -> int:
    v = Verifier()
    check_readonly_zero_contamination(v)
    _, ust_lines = check_teacher_snapshot(v)
    check_rsi_regression_assertions(v)
    check_pilot_outputs(v, ust_lines)
    check_fault_injection_nonzero(v)

    passed = sum(1 for _, ok, _ in v.results if ok)
    total = len(v.results)
    print(f"\n=== SUMMARY: {passed}/{total} checks passed ===")
    if not v.all_passed():
        print("[V2 PROTOTYPE VERIFY FAILED] 存在失败项，按非零退出。", file=sys.stderr)
        return 1
    print("[V2 PROTOTYPE VERIFY PASS] 全部只读验收项通过。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
