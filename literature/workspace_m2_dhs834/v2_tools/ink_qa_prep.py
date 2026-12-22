#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS v2 — 全量墨迹对账生产线 · 备料器 (ink_qa_prep.py)
======================================================
按 PDF 页区间把每页闽南语 M 栏切成竖向条带（zoom 7，每条约 165pt 高），
供视觉读者盲读转写；同时为每页生成教师金标准答案键 teacher_key_pNNNN.json。

产物布局（v2_corpus/ink_qa/）：
  strips/pNNNN_sN.png      墨迹条带（s1=页首 → sN=页尾）
  keys/teacher_key_pNNNN.json  教师行序列（folio/line/romanization/ipa/hsimple）
  manifest_batch_XXX.json  批次清单（页列表、条带数、SHA）

用法：
  python ink_qa_prep.py --from 41 --to 46      # PDF 页闭区间
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import fitz
import numpy as np

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

TOOLS_DIR = Path(__file__).resolve().parent
M2_DIR = TOOLS_DIR.parent
QA_DIR = M2_DIR / "v2_corpus" / "ink_qa"
PDF_PATH = M2_DIR.parent / "history_and_sources" / "01_丛刊一_西班牙-华语辞典_Dictionario_Hispánico_Sinicum.pdf"

X0, X1 = 240.0, 430.0     # M 栏窗口（含少量 H/R 边缘便于锚定）
ZOOM = 7.0
SEG_PT = 165.0            # 每条带高度（PDF pt）


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def folio_of_pdf(pdf_page: int) -> int:
    if pdf_page <= 395:
        return pdf_page - 29
    if pdf_page <= 768:
        return pdf_page - 34
    return pdf_page - 38


def page_top_pt(doc, pdf_page: int) -> float:
    """跳过页首题字区：返回正文起始 y（pt），按顶部 1/6 处暗像素行粗定位。"""
    page = doc[pdf_page - 1]
    zoom = 2.0
    pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=fitz.Rect(X0, 0, X1, page.rect.height / 4), alpha=False)
    w, h = pix.width, pix.height
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(h, w, pix.n)[:, :, :3].astype(int)
    dark = (img[:, :, 0] < 110) & (img[:, :, 1] < 110) & (img[:, :, 2] < 110)
    rowd = dark.sum(axis=1)
    body = np.where(rowd > max(6, int(rowd.max() * 0.15)))[0]
    if len(body) == 0:
        return page.rect.height * 0.12
    return max(0.0, body[0] / zoom - 4)


def prep_range(pdf_from: int, pdf_to: int) -> int:
    doc = fitz.open(str(PDF_PATH))
    strips_dir = QA_DIR / "strips"
    keys_dir = QA_DIR / "keys"
    strips_dir.mkdir(parents=True, exist_ok=True)
    keys_dir.mkdir(parents=True, exist_ok=True)

    # 教师答案键按 folio 分组
    t_by_folio: dict[int, list[dict]] = {}
    snap_path = M2_DIR / "v2_corpus" / "snapshots" / "teacher_snapshot.jsonl"
    for ln in snap_path.read_text("utf-8").splitlines():
        if ln.strip():
            r = json.loads(ln)
            t_by_folio.setdefault(int(r["effective_folio"]), []).append(r)
    # 排序：按 record_id 的 L 序号
    for f in t_by_folio:
        t_by_folio[f].sort(key=lambda r: int(r["record_id"].rsplit("_L", 1)[1]))

    total_strips = 0
    manifest_pages = []
    for pdf_page in range(pdf_from, pdf_to + 1):
        folio = folio_of_pdf(pdf_page)
        if folio < 12:
            continue
        page = doc[pdf_page - 1]
        top = page_top_pt(doc, pdf_page)
        y = top
        seg_idx = 0
        page_strips = []
        while y < page.rect.height - 20:
            y1 = min(y + SEG_PT, page.rect.height - 8)
            clip = fitz.Rect(X0, y, X1, y1)
            pix = page.get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM), clip=clip, alpha=False)
            name = f"p{pdf_page:04d}_s{seg_idx + 1}.png"
            out = strips_dir / name
            pix.save(str(out))
            page_strips.append({
                "file": name,
                "clip_pt": [X0, round(y, 1), X1, round(y1, 1)],
                "pixels": [pix.width, pix.height],
                "sha256": sha256_file(out),
            })
            total_strips += 1
            seg_idx += 1
            y = y1
        trows = t_by_folio.get(folio, [])
        key = {
            "pdf_page": pdf_page,
            "folio": folio,
            "rows": [
                {
                    "line": int(r["record_id"].rsplit("_L", 1)[1]),
                    "hanzi": r["hanzi_raw"],
                    "romanization": r["romanization_primary"],
                    "readings_all": "; ".join(x.get("romanization_raw", "") for x in (r.get("readings") or [])),
                    "ipa": "; ".join(x.get("ipa_raw", "") for x in (r.get("readings") or [])),
                    "record_id": r["record_id"],
                }
                for r in trows
            ],
        }
        keys_dir / f"teacher_key_p{pdf_page:04d}.json"
        (keys_dir / f"teacher_key_p{pdf_page:04d}.json").write_text(
            json.dumps(key, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
        )
        manifest_pages.append({
            "pdf_page": pdf_page,
            "folio": folio,
            "strips": page_strips,
            "teacher_rows": len(trows),
            "key_sha256": sha256_file(keys_dir / f"teacher_key_p{pdf_page:04d}.json"),
        })

    manifest = {
        "batch": f"pdf_{pdf_from:04d}-{pdf_to:04d}",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "zoom": ZOOM,
        "x_window_pt": [X0, X1],
        "segment_pt": SEG_PT,
        "total_strips": total_strips,
        "pages": manifest_pages,
    }
    mpath = QA_DIR / f"manifest_batch_{pdf_from:04d}_{pdf_to:04d}.json"
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    doc.close()
    print(f"[PREP] PDF {pdf_from}-{pdf_to}: {len(manifest_pages)} 页 / {total_strips} 条带 → {strips_dir}")
    return total_strips


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="pdf_from", type=int, required=True)
    ap.add_argument("--to", dest="pdf_to", type=int, required=True)
    args = ap.parse_args()
    prep_range(args.pdf_from, args.pdf_to)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
