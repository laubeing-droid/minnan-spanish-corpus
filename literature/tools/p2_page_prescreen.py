#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Phase 2 零 Token 页面预筛与短命工人分片器 (p2_page_prescreen.py)
=================================================================
治理依据：RSI-20261224-01（蜂群配额与成本熔断改造）。
特点：
  - 严格只读（绝不修改源 PDF 或切片目录）；
  - 仅依赖 PyMuPDF (fitz) 与 Pillow (PIL)，纯本地 0 视觉 token 运行；
  - 输出确定性分类与短命工人分片清单（单工人硬上限 25 页，默认 20 页）。

退出码契约：
  0 = 预筛成功
  1 = 校验失败（如未检出有效页面）
  2 = 契约错误（参数越界、路径缺失、输入非法）
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

HARD_MAX_PAGES_PER_WORKER = 25
DEFAULT_PAGES_PER_WORKER = 20

CLASS_HAB_LICENSE = "HAB_LICENSE"
CLASS_HAB_BINDING_COVER = "HAB_BINDING_COVER"
CLASS_BLANK = "BLANK_CANDIDATE"
CLASS_SHOWTHROUGH = "LOW_CONTRAST_SHOWTHROUGH_CANDIDATE"
CLASS_MEDIUM = "CONTENT_MEDIUM_RES"
CLASS_HIGH = "CONTENT_HIGH_RES"

SKIPPABLE_CLASSES = frozenset({CLASS_HAB_LICENSE, CLASS_HAB_BINDING_COVER, CLASS_BLANK})
CONTENT_CLASSES = frozenset({CLASS_MEDIUM, CLASS_HIGH})

PROFILE_THRESHOLDS: Dict[str, Dict[str, float]] = {
    "generic": {
        "blank_dark_max": 0.004,
        "blank_faint_max": 0.010,
        "blank_contrast_max": 45.0,
        "faint_dark_max": 0.015,
        "faint_ratio_min": 0.005,
        "faint_contrast_max": 85.0,
        "high_ink_min": 0.12,
        "wide_aspect_min": 1.25,
        "wide_ink_min": 0.04,
    },
    "hab": {
        "blank_dark_max": 0.004,
        "blank_faint_max": 0.010,
        "blank_contrast_max": 45.0,
        "faint_dark_max": 0.015,
        "faint_ratio_min": 0.005,
        "faint_contrast_max": 85.0,
        "high_ink_min": 0.12,
        "wide_aspect_min": 1.25,
        "wide_ink_min": 0.04,
    },
    "woodblock": {
        "blank_dark_max": 0.005,
        "blank_faint_max": 0.012,
        "blank_contrast_max": 45.0,
        "faint_dark_max": 0.020,
        "faint_ratio_min": 0.006,
        "faint_contrast_max": 85.0,
        "high_ink_min": 0.18,
        "wide_aspect_min": 1.35,
        "wide_ink_min": 0.08,
    },
    "bilingual_ms": {
        "blank_dark_max": 0.004,
        "blank_faint_max": 0.010,
        "blank_contrast_max": 45.0,
        "faint_dark_max": 0.015,
        "faint_ratio_min": 0.005,
        "faint_contrast_max": 85.0,
        "high_ink_min": 0.12,
        "wide_aspect_min": 1.25,
        "wide_ink_min": 0.04,
    },
}

_PAGE_NUM_RE = re.compile(r"(\d+)")


class ContractError(Exception):
    """契约或参数错误（退出码 2）。"""


@dataclass(frozen=True)
class PageRecord:
    page_no: int
    label: str
    width: int
    height: int
    bg_luminance: int
    p95_contrast: int
    dark_ink_ratio: float
    faint_ink_ratio: float
    classification: str
    recommended_resolution: str


def _quantile_from_hist(hist: Sequence[int], total: int, q: float) -> int:
    if total <= 0:
        return 0
    target = total * q
    acc = 0
    for val, count in enumerate(hist):
        acc += count
        if acc >= target:
            return val
    return 255


def _measure_grayscale_image(gray_img) -> Tuple[int, int, float, float]:
    """返回 (bg_luminance, p95_contrast, dark_ink_ratio, faint_ink_ratio)。"""
    hist = gray_img.histogram()
    total = sum(hist)
    if total <= 0:
        return (255, 0, 0.0, 0.0)

    p05 = _quantile_from_hist(hist, total, 0.05)
    p90 = _quantile_from_hist(hist, total, 0.90)
    p95 = _quantile_from_hist(hist, total, 0.95)
    bg_luminance = p90
    p95_contrast = max(0, p95 - p05)

    dark_thresh = max(0, bg_luminance - 55)
    mid_thresh = max(0, bg_luminance - 22)

    dark_count = sum(hist[:dark_thresh])
    faint_count = sum(hist[dark_thresh:mid_thresh]) if mid_thresh > dark_thresh else 0

    return (
        bg_luminance,
        p95_contrast,
        round(dark_count / total, 6),
        round(faint_count / total, 6),
    )


def _classify_page(
    page_no: int,
    total_pages: int,
    width: int,
    height: int,
    bg_luminance: int,
    p95_contrast: int,
    dark_ink_ratio: float,
    faint_ink_ratio: float,
    profile: str,
) -> Tuple[str, str]:
    th = PROFILE_THRESHOLDS[profile]
    if profile == "hab":
        if page_no in (1, 2):
            return (CLASS_HAB_LICENSE, "skip")
        if total_pages >= 6 and page_no > total_pages - 4:
            return (CLASS_HAB_BINDING_COVER, "skip")

    if (
        dark_ink_ratio < th["blank_dark_max"]
        and faint_ink_ratio < th["blank_faint_max"]
        and p95_contrast < th["blank_contrast_max"]
    ):
        return (CLASS_BLANK, "skip")

    if dark_ink_ratio < th["faint_dark_max"] and (
        faint_ink_ratio >= th["faint_ratio_min"] or p95_contrast < th["faint_contrast_max"]
    ):
        return (CLASS_SHOWTHROUGH, "low")

    aspect = (width / height) if height > 0 else 1.0
    is_wide_spread = aspect >= th["wide_aspect_min"]
    if dark_ink_ratio >= th["high_ink_min"] or (
        is_wide_spread and dark_ink_ratio >= th["wide_ink_min"]
    ):
        return (CLASS_HIGH, "high")

    return (CLASS_MEDIUM, "medium")


def _extract_page_no(path: Path, fallback_idx: int) -> int:
    matches = _PAGE_NUM_RE.findall(path.stem)
    if matches:
        return int(matches[-1])
    return fallback_idx


def _scan_pdf(pdf_path: Path, profile: str, dpi: int = 80, max_edge: int = 1200) -> List[PageRecord]:
    import fitz
    from PIL import Image

    if not pdf_path.is_file():
        raise ContractError(f"PDF file not found: {pdf_path}")
    try:
        doc = fitz.open(str(pdf_path))
    except Exception as exc:
        raise ContractError(f"Failed to open PDF {pdf_path}: {exc}") from exc

    records: List[PageRecord] = []
    try:
        total_pages = len(doc)
        if total_pages == 0:
            return records
        for idx in range(total_pages):
            page = doc[idx]
            rect = page.rect
            base_scale = dpi / 72.0
            longest = max(rect.width, rect.height, 1.0)
            scale = min(base_scale, max_edge / longest)
            scale = max(scale, 0.1)
            pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), colorspace=fitz.csGRAY, alpha=False)
            gray = Image.frombytes("L", (pix.width, pix.height), pix.samples)
            orig_w = int(round(rect.width))
            orig_h = int(round(rect.height))
            bg_lum, contrast, dark_ratio, faint_ratio = _measure_grayscale_image(gray)
            cls_name, rec_res = _classify_page(
                page_no=idx + 1,
                total_pages=total_pages,
                width=orig_w,
                height=orig_h,
                bg_luminance=bg_lum,
                p95_contrast=contrast,
                dark_ink_ratio=dark_ratio,
                faint_ink_ratio=faint_ratio,
                profile=profile,
            )
            records.append(
                PageRecord(
                    page_no=idx + 1,
                    label=f"pdf_page_{idx + 1:04d}",
                    width=orig_w,
                    height=orig_h,
                    bg_luminance=bg_lum,
                    p95_contrast=contrast,
                    dark_ink_ratio=dark_ratio,
                    faint_ink_ratio=faint_ratio,
                    classification=cls_name,
                    recommended_resolution=rec_res,
                )
            )
    finally:
        doc.close()
    return records


def _scan_tiles_dir(tiles_dir: Path, profile: str, max_edge: int = 1200) -> List[PageRecord]:
    from PIL import Image

    if not tiles_dir.is_dir():
        raise ContractError(f"Tiles directory not found: {tiles_dir}")
    pngs = sorted(p for p in tiles_dir.iterdir() if p.is_file() and p.suffix.lower() == ".png")
    total_pages = len(pngs)
    records: List[PageRecord] = []
    for idx, png in enumerate(pngs, 1):
        try:
            with Image.open(png) as img:
                orig_w, orig_h = img.size
                gray = img.convert("L")
                if max(orig_w, orig_h) > max_edge:
                    gray.thumbnail((max_edge, max_edge))
                bg_lum, contrast, dark_ratio, faint_ratio = _measure_grayscale_image(gray)
        except Exception as exc:
            raise ContractError(f"Failed to read PNG {png}: {exc}") from exc
        page_no = _extract_page_no(png, idx)
        cls_name, rec_res = _classify_page(
            page_no=page_no if profile != "hab" else idx,
            total_pages=total_pages,
            width=orig_w,
            height=orig_h,
            bg_luminance=bg_lum,
            p95_contrast=contrast,
            dark_ink_ratio=dark_ratio,
            faint_ink_ratio=faint_ratio,
            profile=profile,
        )
        records.append(
            PageRecord(
                page_no=page_no,
                label=png.name,
                width=orig_w,
                height=orig_h,
                bg_luminance=bg_lum,
                p95_contrast=contrast,
                dark_ink_ratio=dark_ratio,
                faint_ink_ratio=faint_ratio,
                classification=cls_name,
                recommended_resolution=rec_res,
            )
        )
    return records


def build_worker_slices(
    records: Sequence[PageRecord],
    max_pages_per_worker: int,
) -> List[Dict[str, object]]:
    content = [r for r in records if r.classification in CONTENT_CLASSES]
    slices: List[Dict[str, object]] = []
    for i in range(0, len(content), max_pages_per_worker):
        chunk = content[i : i + max_pages_per_worker]
        med_cnt = sum(1 for r in chunk if r.classification == CLASS_MEDIUM)
        high_cnt = sum(1 for r in chunk if r.classification == CLASS_HIGH)
        slices.append(
            {
                "slice_id": len(slices) + 1,
                "page_count": len(chunk),
                "page_start": chunk[0].page_no,
                "page_end": chunk[-1].page_no,
                "pages": [r.page_no for r in chunk],
                "medium_res_pages": med_cnt,
                "high_res_pages": high_cnt,
                "recommended_model": (
                    "gemini-4-neon-high" if high_cnt > med_cnt else "gemini-4-neon-medium"
                ),
            }
        )
    return slices


def estimate_token_reduction_pct(counts: Counter, total_pages: int) -> float:
    if total_pages <= 0:
        return 0.0
    baseline = float(total_pages)
    # 启发式视觉 token 相对权重：high=1.0, medium=0.4, low(showthrough)=0.2, skip=0.0
    weighted = (
        counts[CLASS_HIGH] * 1.0
        + counts[CLASS_MEDIUM] * 0.4
        + counts[CLASS_SHOWTHROUGH] * 0.2
    )
    reduction = (1.0 - weighted / baseline) * 100.0
    return round(max(0.0, min(100.0, reduction)), 2)


def run_prescreen(
    pdf_path: Optional[Path],
    tiles_dir: Optional[Path],
    profile: str,
    max_pages_per_worker: int,
    out_json: Optional[Path],
) -> int:
    if (pdf_path is None) == (tiles_dir is None):
        raise ContractError("Specify exactly one of --pdf or --tiles-dir.")
    if profile not in PROFILE_THRESHOLDS:
        raise ContractError(f"Unsupported profile: {profile}")
    if not (1 <= max_pages_per_worker <= HARD_MAX_PAGES_PER_WORKER):
        raise ContractError(
            f"--max-pages-per-worker must be between 1 and {HARD_MAX_PAGES_PER_WORKER}, "
            f"got {max_pages_per_worker}."
        )

    if pdf_path is not None:
        source_mode = "pdf"
        source_label = str(pdf_path)
        records = _scan_pdf(pdf_path, profile=profile)
    else:
        assert tiles_dir is not None
        source_mode = "tiles_dir"
        source_label = str(tiles_dir)
        records = _scan_tiles_dir(tiles_dir, profile=profile)

    if not records:
        print("[FAIL] No valid pages found to prescreen.", file=sys.stderr)
        return 1

    counts: Counter = Counter(r.classification for r in records)
    total_pages = len(records)
    skippable_pages = sum(counts[c] for c in SKIPPABLE_CLASSES)
    showthrough_pages = counts[CLASS_SHOWTHROUGH]
    medium_pages = counts[CLASS_MEDIUM]
    high_pages = counts[CLASS_HIGH]
    slices = build_worker_slices(records, max_pages_per_worker=max_pages_per_worker)
    est_reduction = estimate_token_reduction_pct(counts, total_pages)

    report = {
        "schema_version": "p2_page_prescreen_v1",
        "source_mode": source_mode,
        "source": source_label,
        "profile": profile,
        "max_pages_per_worker": max_pages_per_worker,
        "summary": {
            "total_pages": total_pages,
            "skippable_0token_pages": skippable_pages,
            "hab_license_pages": counts[CLASS_HAB_LICENSE],
            "hab_binding_cover_pages": counts[CLASS_HAB_BINDING_COVER],
            "blank_candidate_pages": counts[CLASS_BLANK],
            "showthrough_candidate_pages": showthrough_pages,
            "content_medium_res_pages": medium_pages,
            "content_high_res_pages": high_pages,
            "content_total_pages": medium_pages + high_pages,
            "worker_slice_count": len(slices),
            "estimated_visual_token_reduction_pct": est_reduction,
        },
        "worker_slices": slices,
        "pages": [asdict(r) for r in records],
    }

    if out_json is not None:
        out_json.parent.mkdir(parents=True, exist_ok=True)
        out_json.write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )

    print(f"[P2 PRESCREEN v1] source={source_label} profile={profile}")
    print(f"  total_pages            : {total_pages}")
    print(
        f"  skippable_0token       : {skippable_pages} "
        f"(HAB_LICENSE={counts[CLASS_HAB_LICENSE]}, "
        f"HAB_BINDING={counts[CLASS_HAB_BINDING_COVER]}, "
        f"BLANK={counts[CLASS_BLANK]})"
    )
    print(f"  showthrough_light      : {showthrough_pages}")
    print(f"  content_medium_res     : {medium_pages}")
    print(f"  content_high_res       : {high_pages}")
    print(
        f"  worker_slices (cap {max_pages_per_worker:2d}) : {len(slices)} "
        f"(content_pages={medium_pages + high_pages})"
    )
    for s in slices[:10]:
        print(
            f"    - slice {s['slice_id']:02d}: p{s['page_start']:04d}-p{s['page_end']:04d} "
            f"({s['page_count']}p: med={s['medium_res_pages']}, high={s['high_res_pages']}, "
            f"model={s['recommended_model']})"
        )
    if len(slices) > 10:
        print(f"    ... ({len(slices) - 10} more slices)")
    print(f"  est_visual_token_saved : {est_reduction:.2f}% (heuristic vs all-high baseline)")
    return 0


def parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        description="Phase 2 0-token page pre-screener & short-lived worker slicer"
    )
    ap.add_argument("--pdf", type=Path, default=None, help="Input PDF path (read-only)")
    ap.add_argument("--tiles-dir", type=Path, default=None, help="Input PNG tiles dir (read-only)")
    ap.add_argument(
        "--profile",
        choices=sorted(PROFILE_THRESHOLDS.keys()),
        default="generic",
        help="Classification profile",
    )
    ap.add_argument(
        "--max-pages-per-worker",
        type=int,
        default=DEFAULT_PAGES_PER_WORKER,
        help=f"Max content pages per short-lived worker (1..{HARD_MAX_PAGES_PER_WORKER})",
    )
    ap.add_argument(
        "--out-json",
        type=Path,
        default=None,
        help="Optional JSON report output path (LF-only UTF-8)",
    )
    return ap.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    try:
        args = parse_args(argv)
        return run_prescreen(
            pdf_path=args.pdf,
            tiles_dir=args.tiles_dir,
            profile=args.profile,
            max_pages_per_worker=args.max_pages_per_worker,
            out_json=args.out_json,
        )
    except ContractError as exc:
        print(f"[CONTRACT-ERROR] {exc}", file=sys.stderr)
        return 2
    except Exception as exc:
        print(f"[UNEXPECTED] {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
