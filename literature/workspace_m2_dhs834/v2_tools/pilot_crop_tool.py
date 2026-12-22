#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS v2 M3 试点 — zoom 裁图提取器 (pilot_crop_tool.py)
======================================================
只读消费手稿 PDF（禁用文字层，仅按几何渲染位图）：
  - overview 模式：整页缩略渲染（zoom 可调，默认 2.0），供版面结构与 R 栏空白判读；
  - crop 模式：按 PDF 点坐标 (x0,y0,x1,y1) + zoom（默认 8.0 => 576dpi）渲染局部裁图；
  - 全部产物落盘 v2_corpus/pilot_m3/crops/ 并记录 SHA-256 于 index.jsonl。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import fitz

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

TOOLS_DIR = Path(__file__).resolve().parent
M2_DIR = TOOLS_DIR.parent
DEFAULT_PDF = M2_DIR.parent / "history_and_sources" / "01_丛刊一_西班牙-华语辞典_Dictionario_Hispánico_Sinicum.pdf"
DEFAULT_OUT = M2_DIR / "v2_corpus" / "pilot_m3" / "crops"


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def render_crop(pdf_path: Path, page_no: int, out_dir: Path, zoom: float,
                x0: float = None, y0: float = None, x1: float = None, y1: float = None,
                tag: str = None) -> dict:
    doc = fitz.open(str(pdf_path))
    page = doc[page_no - 1]  # 1-based
    rect = page.rect
    if x0 is None:
        clip = None
        name = f"p{page_no:04d}_overview_z{zoom:g}.png"
    else:
        clip = fitz.Rect(x0, y0, x1, y1)
        name = f"p{page_no:04d}_{tag}_z{zoom:g}_y{y0:.0f}-{y1:.0f}.png" if tag else \
               f"p{page_no:04d}_crop_z{zoom:g}_x{x0:.0f}-{x1:.0f}_y{y0:.0f}-{y1:.0f}.png"
    mat = fitz.Matrix(zoom, zoom)
    pix = page.get_pixmap(matrix=mat, clip=clip, alpha=False)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / name
    pix.save(str(out_path))
    rec = {
        "file": str(out_path.relative_to(M2_DIR)),
        "pdf_page": page_no,
        "zoom": zoom,
        "clip_pt": None if clip is None else [x0, y0, x1, y1],
        "pixels": [pix.width, pix.height],
        "sha256": sha256_file(out_path),
        "bytes": out_path.stat().st_size,
        "generated_utc": datetime.now(timezone.utc).isoformat(),
    }
    doc.close()
    return rec


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", type=Path, default=DEFAULT_PDF)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--page", type=int, required=True)
    ap.add_argument("--zoom", type=float, default=None)
    ap.add_argument("--x0", type=float, default=None)
    ap.add_argument("--y0", type=float, default=None)
    ap.add_argument("--x1", type=float, default=None)
    ap.add_argument("--y1", type=float, default=None)
    ap.add_argument("--tag", type=str, default=None)
    args = ap.parse_args()

    zoom = args.zoom if args.zoom is not None else (2.0 if args.x0 is None else 8.0)
    rec = render_crop(args.pdf, args.page, args.out, zoom,
                      args.x0, args.y0, args.x1, args.y1, args.tag)
    idx = args.out / "index.jsonl"
    with idx.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(json.dumps(rec, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
