#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DHS v2 — 全量墨迹对账生产线 · 备料器 v1.1 (ink_qa_prep.py)
==========================================================
按 PDF 页区间把每页闽南语 M 栏切成竖向条带（zoom 7，每条约 165pt 高），
供视觉读者盲读转写；同时为每页生成教师金标准答案键 teacher_key_pNNNN.json。

v1.1 修复：
  - 废除硬编码 folio_of_pdf() 算术映射，改读 v2_corpus/folio_pdf_map_v2.json，
    强制 page_class == "MAIN_4COL_BODY"（自动跳过 0001-0040、0396-0400、0769-0772 等非正文页）；
  - 支持 teacher_merged_section 并页切分（p0767/p0768 -> folio 733/734；p0960/p0961 -> folio 922/923），
    每页 line 从 1..K 重新编号并保留原始 record_id；
  - 新增 --keys-only 模式：仅重建教师答案键并就地刷新已有 manifest_batch_*.json 中的
    teacher_rows 与 key_sha256，不打开 PDF 也不触碰 strips/；常规模式亦不覆盖已有条带 PNG。

产物布局（v2_corpus/ink_qa/）：
  strips/pNNNN_sN.png      墨迹条带（s1=页首 → sN=页尾）
  keys/teacher_key_pNNNN.json  教师行序列（folio/line/romanization/ipa/hsimple）
  manifest_batch_XXX.json  批次清单（页列表、条带数、SHA）

用法：
  python ink_qa_prep.py --from 41 --to 46                # PDF 页闭区间（切条带 + 答案键）
  python ink_qa_prep.py --from 767 --to 768 --keys-only  # 仅重建答案键并刷新已有清单
"""

from __future__ import annotations

import argparse
import hashlib
import json
import struct
import sys
from datetime import datetime, timezone
from pathlib import Path

import fitz
import numpy as np

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

TOOLS_DIR = Path(__file__).resolve().parent
M2_DIR = TOOLS_DIR.parent
CORPUS_DIR = M2_DIR / "v2_corpus"
QA_DIR = CORPUS_DIR / "ink_qa"
FOLIO_MAP_PATH = CORPUS_DIR / "folio_pdf_map_v2.json"
TEACHER_SNAP_PATH = CORPUS_DIR / "snapshots" / "teacher_snapshot.jsonl"
V2_PAGES_DIR = CORPUS_DIR / "pages"
PDF_PATH = M2_DIR.parent / "history_and_sources" / "01_丛刊一_西班牙-华语辞典_Dictionario_Hispánico_Sinicum.pdf"

X0, X1 = 240.0, 430.0     # M 栏窗口（含少量 H/R 边缘便于锚定）
ZOOM = 7.0
SEG_PT = 165.0            # 每条带高度（PDF pt）
MAX_TOP_PT = 100.0        # 顶部起始 y 上限（防止 page_top_pt 误越过第 1 行正文）
MAIN_PAGE_CLASS = "MAIN_4COL_BODY"

# 经 v2_corpus/pages/v2_page_pNNNN.json 双证核定的并页切分边界（1-based 闭区间，按 record_id _L 序号）：
#   p0767 (folio 733): L001..L019 (19 行) + p0768 (folio 734): L020..L041 (22 行) = 41 行
#   p0960 (folio 922): L001..L018 (18 行) + p0961 (folio 923): L019..L035 (17 行) = 35 行
MERGED_FOLIO_SPLITS: dict[int, tuple[int, int]] = {
    767: (1, 19),
    768: (20, 41),
    960: (1, 18),
    961: (19, 35),
}

_FOLIO_MAP_CACHE: dict[Path, dict[int, dict]] = {}


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _png_dimensions(p: Path) -> list[int]:
    header = p.read_bytes()[:24]
    if len(header) >= 24 and header[:8] == b"\x89PNG\r\n\x1a\n" and header[12:16] == b"IHDR":
        w, h = struct.unpack(">II", header[16:24])
        return [w, h]
    raise ValueError(f"Invalid PNG header: {p}")


def load_folio_map(map_path: Path | None = None) -> dict[int, dict]:
    p = map_path or FOLIO_MAP_PATH
    if p not in _FOLIO_MAP_CACHE:
        data = json.loads(p.read_text("utf-8"))
        _FOLIO_MAP_CACHE[p] = {int(k): v for k, v in data["pages"].items()}
    return _FOLIO_MAP_CACHE[p]


def resolve_main_page(pdf_page: int, folio_map: dict[int, dict] | None = None) -> dict | None:
    """仅放行 page_class == MAIN_4COL_BODY 且 resolved_folio 非空的辞典正文页；非正文页返回 None。"""
    fmap = folio_map if folio_map is not None else load_folio_map()
    meta = fmap.get(int(pdf_page))
    if not meta:
        return None
    if meta.get("page_class") != MAIN_PAGE_CLASS:
        return None
    if meta.get("resolved_folio") is None:
        return None
    return meta


def folio_of_pdf(pdf_page: int, folio_map: dict[int, dict] | None = None) -> int | None:
    """查 folio_pdf_map_v2.json 返回 MAIN_4COL_BODY 页的 resolved_folio；非正文页返回 None。"""
    meta = resolve_main_page(pdf_page, folio_map)
    return int(meta["resolved_folio"]) if meta is not None else None


def load_teacher_by_folio(snap_path: Path | None = None) -> dict[int, list[dict]]:
    p = snap_path or TEACHER_SNAP_PATH
    t_by_folio: dict[int, list[dict]] = {}
    for ln in p.read_text("utf-8").splitlines():
        if ln.strip():
            r = json.loads(ln)
            t_by_folio.setdefault(int(r["effective_folio"]), []).append(r)
    for f in t_by_folio:
        t_by_folio[f].sort(key=lambda r: int(r["record_id"].rsplit("_L", 1)[1]))
    return t_by_folio


def _derive_merged_split_from_v2_pages(
    pdf_page: int,
    meta: dict,
    folio_map: dict[int, dict],
    v2_pages_dir: Path | None = None,
) -> tuple[int, int]:
    """回退推导：从同 teacher_lookup_folio 的 v2_page_pNNNN.json counts.teacher_entries_count 计算切分边界。"""
    lookup_folio = int(meta["teacher_lookup_folio"])
    siblings = sorted(
        int(p)
        for p, m in folio_map.items()
        if m.get("page_class") == MAIN_PAGE_CLASS
        and m.get("teacher_merged_section")
        and m.get("teacher_lookup_folio") == lookup_folio
    )
    pdir = v2_pages_dir or V2_PAGES_DIR
    offset = 1
    for sp in siblings:
        vp = pdir / f"v2_page_p{sp:04d}.json"
        if not vp.exists():
            raise ValueError(f"Missing v2_page file for merged folio split: {vp}")
        cnt = int(json.loads(vp.read_text("utf-8"))["counts"]["teacher_entries_count"])
        start_l, end_l = offset, offset + cnt - 1
        if sp == pdf_page:
            return start_l, end_l
        offset = end_l + 1
    raise ValueError(f"Unable to derive merged-folio split for pdf_page={pdf_page}")


def select_teacher_rows(
    pdf_page: int,
    meta: dict,
    t_by_folio: dict[int, list[dict]],
    folio_map: dict[int, dict] | None = None,
) -> list[dict]:
    """按 folio_pdf_map_v2 元数据取出单页教师行；并页按核定边界切片。"""
    lookup_folio = meta.get("teacher_lookup_folio")
    if lookup_folio is None:
        lookup_folio = meta["resolved_folio"]
    full_rows = t_by_folio.get(int(lookup_folio), [])
    if not meta.get("teacher_merged_section"):
        return list(full_rows)
    if pdf_page in MERGED_FOLIO_SPLITS:
        start_l, end_l = MERGED_FOLIO_SPLITS[pdf_page]
    else:
        fmap = folio_map if folio_map is not None else load_folio_map()
        start_l, end_l = _derive_merged_split_from_v2_pages(pdf_page, meta, fmap)
    selected = [
        r for r in full_rows
        if start_l <= int(r["record_id"].rsplit("_L", 1)[1]) <= end_l
    ]
    expected = end_l - start_l + 1
    if full_rows and len(selected) != expected:
        raise ValueError(
            f"Merged-folio split mismatch on p{pdf_page:04d}: "
            f"expected {expected} rows ({start_l}..{end_l}), got {len(selected)}"
        )
    return selected


def build_teacher_key(
    pdf_page: int,
    meta: dict,
    t_by_folio: dict[int, list[dict]],
    folio_map: dict[int, dict] | None = None,
) -> dict:
    """生成 teacher_key_pNNNN.json 结构：每页 line 从 1..K 顺序编号，保留原 record_id。"""
    folio = int(meta["resolved_folio"])
    trows = select_teacher_rows(pdf_page, meta, t_by_folio, folio_map)
    return {
        "pdf_page": pdf_page,
        "folio": folio,
        "rows": [
            {
                "line": idx,
                "hanzi": r["hanzi_raw"],
                "romanization": r["romanization_primary"],
                "readings_all": "; ".join(x.get("romanization_raw", "") for x in (r.get("readings") or [])),
                "ipa": "; ".join(x.get("ipa_raw", "") for x in (r.get("readings") or [])),
                "record_id": r["record_id"],
            }
            for idx, r in enumerate(trows, 1)
        ],
    }


def refresh_manifests_for_keys(updated_keys: dict[int, dict], qa_dir: Path | None = None) -> list[Path]:
    """在已有 manifest_batch_*.json 中仅刷新受影响页的 teacher_rows 与 key_sha256，保持 strips 不变。"""
    qdir = qa_dir or QA_DIR
    touched: list[Path] = []
    if not updated_keys:
        return touched
    for mpath in sorted(qdir.glob("manifest_batch_*.json")):
        manifest = json.loads(mpath.read_text("utf-8"))
        changed = False
        for page_entry in manifest.get("pages") or []:
            pdf_page = int(page_entry["pdf_page"])
            if pdf_page in updated_keys:
                info = updated_keys[pdf_page]
                page_entry["teacher_rows"] = info["teacher_rows"]
                page_entry["key_sha256"] = info["key_sha256"]
                changed = True
        if changed:
            mpath.write_text(
                json.dumps(manifest, ensure_ascii=False, indent=1) + "\n",
                encoding="utf-8",
            )
            touched.append(mpath)
    return touched


def page_top_pt(doc, pdf_page: int, x0: float | None = None) -> float:
    """跳过页首题字区：返回正文起始 y（pt），按顶部 1/4 处暗像素行定位并封顶于 MAX_TOP_PT，防止裁切 L01。"""
    left_x = X0 if x0 is None else float(x0)
    page = doc[pdf_page - 1]
    zoom = 2.0
    pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=fitz.Rect(left_x, 0, X1, page.rect.height / 4), alpha=False)
    w, h = pix.width, pix.height
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(h, w, pix.n)[:, :, :3].astype(int)
    dark = (img[:, :, 0] < 110) & (img[:, :, 1] < 110) & (img[:, :, 2] < 110)
    rowd = dark.sum(axis=1)
    body = np.where(rowd > 4)[0]
    if len(body) == 0:
        return min(page.rect.height * 0.12, MAX_TOP_PT)
    return min(max(0.0, body[0] / zoom - 4), MAX_TOP_PT)


def reslice_pages(pages: list[int], x0: float | None = None) -> list[Path]:
    """仅对指定 MAIN_4COL_BODY 页重切条带并刷新其所属 manifest 的 strips 与 total_strips，绝不触碰其他页。"""
    left_x = X0 if x0 is None else float(x0)
    folio_map = load_folio_map()
    strips_dir = QA_DIR / "strips"
    strips_dir.mkdir(parents=True, exist_ok=True)
    updated_strips: dict[int, list[dict]] = {}
    doc = fitz.open(str(PDF_PATH))
    try:
        for pdf_page in pages:
            meta = resolve_main_page(pdf_page, folio_map)
            if meta is None:
                continue
            page = doc[pdf_page - 1]
            top = page_top_pt(doc, pdf_page, x0=left_x)
            y = top
            seg_idx = 0
            page_strips = []
            while y < page.rect.height - 20:
                y1 = min(y + SEG_PT, page.rect.height - 8)
                clip = fitz.Rect(left_x, y, X1, y1)
                pix = page.get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM), clip=clip, alpha=False)
                name = f"p{pdf_page:04d}_s{seg_idx + 1}.png"
                out = strips_dir / name
                pix.save(str(out))
                page_strips.append({
                    "file": name,
                    "clip_pt": [left_x, round(y, 1), X1, round(y1, 1)],
                    "pixels": [pix.width, pix.height],
                    "sha256": sha256_file(out),
                })
                seg_idx += 1
                y = y1
            # 清理该页可能残留的多余旧编号条带
            for old in strips_dir.glob(f"p{pdf_page:04d}_s*.png"):
                idx_str = old.stem.rsplit("_s", 1)[1]
                if idx_str.isdigit() and int(idx_str) > seg_idx:
                    old.unlink()
            updated_strips[pdf_page] = page_strips
    finally:
        doc.close()

    touched: list[Path] = []
    for mpath in sorted(QA_DIR.glob("manifest_batch_*.json")):
        manifest = json.loads(mpath.read_text("utf-8"))
        changed = False
        for page_entry in manifest.get("pages") or []:
            pp = int(page_entry["pdf_page"])
            if pp in updated_strips:
                page_entry["strips"] = updated_strips[pp]
                changed = True
        if changed:
            manifest["total_strips"] = sum(len(p.get("strips") or []) for p in manifest.get("pages") or [])
            mpath.write_text(
                json.dumps(manifest, ensure_ascii=False, indent=1) + "\n",
                encoding="utf-8",
            )
            touched.append(mpath)
    print(f"[RESLICE] pages={sorted(updated_strips)} x0={left_x} refreshed_manifests={[p.name for p in touched]}")
    return touched


def prep_range(pdf_from: int, pdf_to: int, keys_only: bool = False) -> int:
    folio_map = load_folio_map()
    t_by_folio = load_teacher_by_folio()
    keys_dir = QA_DIR / "keys"
    keys_dir.mkdir(parents=True, exist_ok=True)

    if keys_only:
        updated_keys: dict[int, dict] = {}
        skipped = 0
        for pdf_page in range(pdf_from, pdf_to + 1):
            meta = resolve_main_page(pdf_page, folio_map)
            if meta is None:
                skipped += 1
                continue
            key = build_teacher_key(pdf_page, meta, t_by_folio, folio_map)
            key_path = keys_dir / f"teacher_key_p{pdf_page:04d}.json"
            key_path.write_text(
                json.dumps(key, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
            )
            updated_keys[pdf_page] = {
                "folio": key["folio"],
                "teacher_rows": len(key["rows"]),
                "key_sha256": sha256_file(key_path),
            }
        touched = refresh_manifests_for_keys(updated_keys, QA_DIR)
        print(
            f"[PREP keys-only] PDF {pdf_from}-{pdf_to}: {len(updated_keys)} keys "
            f"(skipped {skipped} non-main), refreshed {len(touched)} manifests → {keys_dir}"
        )
        return 0

    strips_dir = QA_DIR / "strips"
    strips_dir.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(str(PDF_PATH))
    total_strips = 0
    manifest_pages = []
    try:
        for pdf_page in range(pdf_from, pdf_to + 1):
            meta = resolve_main_page(pdf_page, folio_map)
            if meta is None:
                continue
            folio = int(meta["resolved_folio"])
            page = doc[pdf_page - 1]
            top = page_top_pt(doc, pdf_page)
            y = top
            seg_idx = 0
            page_strips = []
            while y < page.rect.height - 20:
                y1 = min(y + SEG_PT, page.rect.height - 8)
                name = f"p{pdf_page:04d}_s{seg_idx + 1}.png"
                out = strips_dir / name
                if out.exists():
                    pixels = _png_dimensions(out)
                else:
                    clip = fitz.Rect(X0, y, X1, y1)
                    pix = page.get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM), clip=clip, alpha=False)
                    pix.save(str(out))
                    pixels = [pix.width, pix.height]
                page_strips.append({
                    "file": name,
                    "clip_pt": [X0, round(y, 1), X1, round(y1, 1)],
                    "pixels": pixels,
                    "sha256": sha256_file(out),
                })
                total_strips += 1
                seg_idx += 1
                y = y1
            key = build_teacher_key(pdf_page, meta, t_by_folio, folio_map)
            key_path = keys_dir / f"teacher_key_p{pdf_page:04d}.json"
            key_path.write_text(
                json.dumps(key, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
            )
            manifest_pages.append({
                "pdf_page": pdf_page,
                "folio": folio,
                "strips": page_strips,
                "teacher_rows": len(key["rows"]),
                "key_sha256": sha256_file(key_path),
            })
    finally:
        doc.close()

    if manifest_pages:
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
    print(f"[PREP] PDF {pdf_from}-{pdf_to}: {len(manifest_pages)} 页 / {total_strips} 条带 → {strips_dir}")
    return total_strips


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="pdf_from", type=int, default=None)
    ap.add_argument("--to", dest="pdf_to", type=int, default=None)
    ap.add_argument(
        "--keys-only",
        action="store_true",
        help="仅重建教师答案键并就地刷新已有 manifest_batch_*.json，不触碰 strips/",
    )
    ap.add_argument(
        "--reslice-pages",
        type=str,
        default="",
        help="逗号分隔的指定 PDF 页列表（如 717,987,999），仅重切这些页的条带并刷新其所属清单",
    )
    ap.add_argument(
        "--x0",
        type=float,
        default=None,
        help="可选左边界 X0（pt，默认 240.0），用于倾斜扫描页的外科重切（如 --reslice-pages 753 --x0 195）",
    )
    args = ap.parse_args()
    if args.reslice_pages:
        pages = [int(x.strip()) for x in args.reslice_pages.split(",") if x.strip()]
        reslice_pages(pages, x0=args.x0)
        return 0
    if args.pdf_from is None or args.pdf_to is None:
        ap.error("--from and --to are required unless --reslice-pages is specified")
    prep_range(args.pdf_from, args.pdf_to, keys_only=args.keys_only)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
