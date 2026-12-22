#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS 管线 v2 — M1 权威叶码映射构建与全量交叉验证脚本 (build_folio_map_v2.py)
=============================================================================
只读消费：
  - docs/《西班牙—华语辞典》(Dictionario Hispánico Sinicum, UST).md 产出的不可变教师快照
  - literature/workspace_m2_dhs834/non_lexicographic_pages.json
  - literature/workspace_m2_dhs834/BLIND_READ_MANIFEST.json
  - literature/workspace_m2_dhs834/blind_read_pNNNN.json (1,103 份只读)

输出：
  - literature/workspace_m2_dhs834/v2_corpus/folio_pdf_map_v2.json

原则：
  - 永不回写 UST.md 或任何 v1 文件；
  - 逐页同时用「扫描印刷页脚 + 教师汉字内容重合度」双证校验全书 1,140 页；
  - 显式记录 5 处教师并页（18/184, 472/473, 733/734, 922/923, 1089/1090）、
    p0723 页脚排印/录错（-690- 实为 689）、p1014 列位偏移（folio 976）、
    以及 p0400（Part 2 现代目录页误入 v1 清册）等全部特殊页。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

TOOLS_DIR = Path(__file__).resolve().parent
M2_DIR = TOOLS_DIR.parent
WORKSPACE_ROOT = M2_DIR.parent.parent
V2_CORPUS_DIR = M2_DIR / "v2_corpus"
FOOTER_INT_RE = re.compile(r"(\d+)")


def atomic_write_json(path: Path, obj: Any) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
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
        raise OSError(f"原子落盘校验失败: {path}")
    return hashlib.sha256(written).hexdigest()


def load_teacher_hanzi_by_folio(snapshot_dir: Path) -> Tuple[Dict[str, Any], Dict[int, set], Dict[int, int]]:
    manifest_path = snapshot_dir / "teacher_snapshot_manifest.json"
    manifest = json.loads(manifest_path.read_text("utf-8"))
    jsonl_path = snapshot_dir / manifest["snapshot_jsonl_file"]
    actual_sha = hashlib.sha256(jsonl_path.read_bytes()).hexdigest()
    if actual_sha != manifest["snapshot_jsonl_sha256"]:
        raise ValueError(f"教师快照 SHA-256 失配: {actual_sha}")

    hanzi_sets: Dict[int, set] = defaultdict(set)
    counts: Dict[int, int] = defaultdict(int)
    for ln in jsonl_path.read_text("utf-8").splitlines():
        if not ln.strip():
            continue
        r = json.loads(ln)
        f = int(r["effective_folio"])
        counts[f] += 1
        cleaned = re.sub(r"\s+|〔原图字[^〕]+〕|\*|□", "", r.get("hanzi_raw") or "")
        for ch in cleaned:
            hanzi_sets[f].add(ch)
    return manifest, dict(hanzi_sets), dict(counts)


def extract_v1_hanzi(entries: List[Dict[str, Any]], use_m_fallback: bool = False) -> set:
    chars = set()
    for e in entries:
        src = e.get("source_H") or ""
        if use_m_fallback:
            src = (src + " " + (e.get("source_M") or "")).strip()
        cleaned = re.sub(r"\s+|\[[^\]]*\]|〔[^〕]*〕", "", src)
        for ch in cleaned:
            if "\u3400" <= ch <= "\u9fff" or "\uf900" <= ch <= "\ufaff" or ord(ch) >= 0x20000:
                chars.add(ch)
    return chars


def hanzi_overlap_score(vchars: set, tchars: set) -> Tuple[float, int]:
    if not vchars or not tchars:
        return 0.0, 0
    inter = len(vchars & tchars)
    if inter == 0:
        return 0.0, 0
    score = inter / len(vchars) + inter / len(tchars)
    return round(score, 4), inter


def expected_folio_for_pdf(pdf_page: int) -> Tuple[str, Optional[int], Optional[int], str]:
    """
    依据全书 1,140 页三段结构与已知插页，给出每页的权威分类与预期叶码：
      - 0001..0029 (29 页): FRONT_MATTER_EXCLUDED
      - 0030..0040 (11 页): SUPPLEMENT_2COL_NO_HANZI -> folio 1..11 (offset +29)
      - 0041..0395 (355 页): MAIN_4COL_BODY -> folio 12..366 (offset +29)
      - 0396..0399 (4 页): NON_LEXICOGRAPHIC_MODERN_INSERT (Part 2 现代扉页/版权页)
      - 0400 (1 页): MODERN_TOC_IN_V1_MANIFEST (Part 2 现代英文目录页，v1 曾误作词典页盲读 11 条)
      - 0401..0768 (368 页): MAIN_4COL_BODY -> folio 367..734 (offset +34)
      - 0769..0772 (4 页): NON_LEXICOGRAPHIC_MODERN_INSERT (Part 3 现代扉页/目录页)
      - 0773..1140 (368 页): MAIN_4COL_BODY -> folio 735..1102 (offset +38)
    """
    if 1 <= pdf_page <= 29:
        return "FRONT_MATTER_EXCLUDED", None, None, "前置现代出版与目录页"
    if 30 <= pdf_page <= 40:
        return "SUPPLEMENT_2COL_NO_HANZI", pdf_page - 29, None, "18世纪无汉字双栏补编（教师库未覆盖）"
    if 41 <= pdf_page <= 395:
        f = pdf_page - 29
        return "MAIN_4COL_BODY", f, f, "正编第一段（偏移 +29）"
    if 396 <= pdf_page <= 399:
        return "NON_LEXICOGRAPHIC_MODERN_INSERT", None, None, "Part 2 现代出版插页（已在 non_lexicographic_pages.json 登记）"
    if pdf_page == 400:
        return "MODERN_TOC_IN_V1_MANIFEST", None, None, "Part 2 现代英文目录页（Contents/Foreword/Editorial Preface），v1 曾盲读 11 条；v2 不匹配教师叶码"
    if 401 <= pdf_page <= 768:
        f = pdf_page - 34
        tf = 733 if f == 734 else f
        return "MAIN_4COL_BODY", f, tf, "正编第二段（偏移 +34）"
    if 769 <= pdf_page <= 772:
        return "NON_LEXICOGRAPHIC_MODERN_INSERT", None, None, "Part 3 现代出版插页（已在 non_lexicographic_pages.json 登记）"
    if 773 <= pdf_page <= 1140:
        f = pdf_page - 38
        tf = 922 if f == 923 else f
        return "MAIN_4COL_BODY", f, tf, "正编第三段（偏移 +38）"
    raise ValueError(f"PDF 页码越界: {pdf_page}")


def build_map(snapshot_dir: Path, out_path: Path) -> Dict[str, Any]:
    t_manifest, t_hanzi, t_counts = load_teacher_hanzi_by_folio(snapshot_dir)
    v1_manifest = json.loads((M2_DIR / "BLIND_READ_MANIFEST.json").read_text("utf-8"))
    v1_pages_set = {int(k) for k in v1_manifest.get("pages", {})}
    nonlex_doc = json.loads((M2_DIR / "non_lexicographic_pages.json").read_text("utf-8"))
    nonlex_set = {int(k) for k in nonlex_doc.get("pages", {})}

    pages_out: Dict[str, Any] = {}
    class_counts: Dict[str, int] = defaultdict(int)
    special_pages: List[Dict[str, Any]] = []
    verification_failures: List[str] = []
    seen_folios: Dict[int, int] = {}

    for p in range(1, 1141):
        pkey = f"{p:04d}"
        pclass, folio, teacher_lookup_folio, segment_note = expected_folio_for_pdf(p)
        class_counts[pclass] += 1

        in_v1 = p in v1_pages_set
        in_nonlex = p in nonlex_set

        if pclass in ("FRONT_MATTER_EXCLUDED", "NON_LEXICOGRAPHIC_MODERN_INSERT"):
            if in_v1:
                verification_failures.append(f"p{pkey} 属于 {pclass} 却存在于 v1 清册")
            pages_out[pkey] = {
                "pdf_page": p,
                "page_class": pclass,
                "in_v1_manifest": False,
                "resolved_folio": None,
                "teacher_lookup_folio": None,
                "teacher_merged_section": False,
                "evidence_basis": "NON_LEX_REGISTRY" if in_nonlex else "FRONT_MATTER_RANGE_1_29",
                "notes": [segment_note],
            }
            continue

        if not in_v1:
            verification_failures.append(f"p{pkey} 预期在 v1 清册中但缺失")
            continue

        v1_path = M2_DIR / f"blind_read_p{pkey}.json"
        doc = json.loads(v1_path.read_text("utf-8"))
        entries = doc.get("entries") or []
        fp_raw = str(doc.get("page_footer_printed") or "").strip()
        m_fp = FOOTER_INT_RE.search(fp_raw)
        fp_int = int(m_fp.group(1)) if m_fp else None
        hf_raw = doc.get("historical_folio")
        layout_mode = doc.get("layout_mode") or ""

        notes: List[str] = [segment_note]
        anomalies: List[str] = []
        evidence_basis = "FOOTER_AND_CONTENT_CONFIRMED"
        content_score = None
        content_inter = None

        if folio is not None:
            if folio in seen_folios:
                verification_failures.append(f"重复叶码 folio={folio}: p{seen_folios[folio]:04d} 与 p{pkey}")
            seen_folios[folio] = p

        if pclass == "MODERN_TOC_IN_V1_MANIFEST":
            # 验证 p0400 确为现代英文目录页
            first_l = (entries[0].get("source_L") or "") if entries else ""
            if "Contents" not in first_l:
                verification_failures.append(f"p0400 预期首条为 Contents，实际为 {first_l!r}")
            evidence_basis = "CONTENT_INSPECTED_MODERN_TOC"
            anomalies.append("MODERN_TOC_MISCLASSIFIED_IN_V1")
            special_pages.append({
                "pdf_page": p,
                "resolved_folio": None,
                "type": "MODERN_TOC_IN_V1_MANIFEST",
                "detail": "Part 2 现代英文目录页（Contents/Foreword/Editorial Preface），11 条非辞典条目，v2 路由为 NON_LEX_V2_EXCLUDED",
            })
        elif pclass == "SUPPLEMENT_2COL_NO_HANZI":
            if fp_int is not None and fp_int != folio:
                verification_failures.append(f"p{pkey} 补编页脚 {fp_int} != 预期 {folio}")
            evidence_basis = "FOOTER_MATCH_SUPPLEMENT" if fp_int == folio else "SEQUENCE_SUPPLEMENT"
        else:
            # MAIN_4COL_BODY: 双证检验（印刷页脚 + 教师汉字内容重合度）
            use_m_fb = (p == 1014)
            vchars = extract_v1_hanzi(entries, use_m_fallback=use_m_fb)
            tchars = t_hanzi.get(teacher_lookup_folio, set())
            score, inter = hanzi_overlap_score(vchars, tchars)
            content_score = score
            content_inter = inter

            # 找出全库教师节中重合度最高者作独立复核
            best_f, best_s = None, -1.0
            for cand_f, cand_chars in t_hanzi.items():
                cs, _ = hanzi_overlap_score(vchars, cand_chars)
                if cs > best_s:
                    best_s = cs
                    best_f = cand_f

            if best_f != teacher_lookup_folio:
                verification_failures.append(
                    f"p{pkey} (expected folio={folio}, teacher_lookup={teacher_lookup_folio}) "
                    f"内容最优匹配为 folio={best_f} (score={best_s}) 而非 {teacher_lookup_folio} (score={score})"
                )

            if p == 1014:
                anomalies.append("V1_COLUMN_SHIFT_L_H_M_R")
                notes.append("v1 blind_read_p1014.json 存在列位整体右移（原汉字落入 source_M），以 source_M 汉字与页脚 -976- 双证锁定 folio 976")
                evidence_basis = "FOOTER_AND_SHIFTED_M_HANZI_CONFIRMED"
                special_pages.append({
                    "pdf_page": p,
                    "resolved_folio": folio,
                    "type": "V1_COLUMN_SHIFT",
                    "detail": "v1 source_H/M/R 列位偏移，但 page_footer_printed='- 976 -' 且 source_M 汉字匹配教师 folio 976",
                })
            elif fp_int is None:
                anomalies.append("V1_MISSING_FOOTER_PRINTED")
                evidence_basis = "CONTENT_AND_SEQUENCE_CONFIRMED"
            elif fp_int != folio:
                anomalies.append(f"V1_FOOTER_TYPO_{fp_int}_ACTUAL_{folio}")
                notes.append(f"v1 page_footer_printed={fp_raw!r} 与内容不符；内容重合度 {score} (交集 {inter} 字) 锁定真实叶码 {folio}")
                evidence_basis = "CONTENT_OVERRIDES_FOOTER_TYPO"
                special_pages.append({
                    "pdf_page": p,
                    "resolved_folio": folio,
                    "type": "V1_FOOTER_TYPO",
                    "detail": f"v1 页脚误录为 {fp_raw!r}，内容与顺序双证锁定 folio {folio} (score={score}, inter={inter})",
                })

            if folio in (184, 473, 1090):
                anomalies.append("TEACHER_REMAPPED_FOLIO")
                notes.append(f"教师快照已非破坏性重映射恢复该叶（原 UST.md 排印错漏并页）")
                special_pages.append({
                    "pdf_page": p,
                    "resolved_folio": folio,
                    "type": "TEACHER_REMAPPED_FOLIO",
                    "detail": f"教师快照通过显式审计规则恢复有效叶码 {folio}",
                })
            if folio in (733, 734, 922, 923):
                anomalies.append(f"TEACHER_MERGED_SECTION_{teacher_lookup_folio}")
                notes.append(f"UST.md 将 {teacher_lookup_folio}/{teacher_lookup_folio+1} 两叶合印于第 {teacher_lookup_folio} 节，需联合切分对齐")
                special_pages.append({
                    "pdf_page": p,
                    "resolved_folio": folio,
                    "type": "TEACHER_MERGED_SECTION",
                    "detail": f"映射至教师并页父节 {teacher_lookup_folio}（覆盖 {teacher_lookup_folio}+{teacher_lookup_folio+1}）",
                })

        pages_out[pkey] = {
            "pdf_page": p,
            "page_class": pclass,
            "in_v1_manifest": in_v1,
            "resolved_folio": folio,
            "teacher_lookup_folio": teacher_lookup_folio,
            "teacher_merged_section": folio in (733, 734, 922, 923),
            "v1_page_footer_printed": fp_raw,
            "v1_historical_folio": hf_raw,
            "v1_layout_mode": layout_mode,
            "v1_entries_count": len(entries),
            "teacher_section_entries_count": t_counts.get(teacher_lookup_folio) if teacher_lookup_folio is not None else None,
            "hanzi_content_overlap_score": content_score,
            "hanzi_content_overlap_chars": content_inter,
            "evidence_basis": evidence_basis,
            "anomalies": anomalies,
            "notes": notes,
        }

    # 全书覆盖不变量与叶码 1..1102 守恒断言
    if len(pages_out) != 1140:
        verification_failures.append(f"总页数不守恒: {len(pages_out)} != 1140")
    missing_folios = sorted(set(range(1, 1103)) - set(seen_folios.keys()))
    if missing_folios:
        verification_failures.append(f"叶码 1..1102 缺失: {missing_folios}")
    if verification_failures:
        print("[FAIL] 权威叶码映射验证失败:", file=sys.stderr)
        for msg in verification_failures[:30]:
            print(f"  - {msg}", file=sys.stderr)
        sys.exit(1)

    result = {
        "schema_version": "dhs_folio_pdf_map_v2.0",
        "immutable": True,
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "total_pdf_pages": 1140,
        "coverage_invariant": {
            "front_matter_excluded": class_counts["FRONT_MATTER_EXCLUDED"],
            "non_lexicographic_modern_insert": class_counts["NON_LEXICOGRAPHIC_MODERN_INSERT"],
            "modern_toc_in_v1_manifest": class_counts["MODERN_TOC_IN_V1_MANIFEST"],
            "supplement_2col_no_hanzi": class_counts["SUPPLEMENT_2COL_NO_HANZI"],
            "main_4col_body": class_counts["MAIN_4COL_BODY"],
            "sum_check": sum(class_counts.values()),
            "v1_manifest_pages_accounted": sum(1 for v in pages_out.values() if v["in_v1_manifest"]),
            "folios_covered_min": 1,
            "folios_covered_max": 1102,
            "folios_covered_count": len(seen_folios),
            "folios_missing": [],
        },
        "provenance": {
            "teacher_snapshot_sha256": t_manifest["snapshot_jsonl_sha256"],
            "teacher_ust_source_sha256": t_manifest["source_sha256"],
            "v1_manifest_sha256": hashlib.sha256((M2_DIR / "BLIND_READ_MANIFEST.json").read_bytes()).hexdigest(),
            "non_lexicographic_sha256": hashlib.sha256((M2_DIR / "non_lexicographic_pages.json").read_bytes()).hexdigest(),
        },
        "special_pages_summary": special_pages,
        "pages": pages_out,
    }
    sha = atomic_write_json(out_path, result)
    print(f"[OK] folio_pdf_map_v2.json 冻结完成: {out_path}")
    print(f"     SHA-256: {sha}")
    print(f"     覆盖守恒: {json.dumps(result['coverage_invariant'], ensure_ascii=False)}")
    print(f"     特殊页登记: {len(special_pages)} 项")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="构建并双证校验全书 1,140 页权威叶码映射表")
    parser.add_argument(
        "--snapshot-dir",
        type=Path,
        default=V2_CORPUS_DIR / "snapshots",
        help="不可变教师快照目录",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=V2_CORPUS_DIR / "folio_pdf_map_v2.json",
        help="输出映射表路径",
    )
    args = parser.parse_args()
    build_map(args.snapshot_dir, args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
