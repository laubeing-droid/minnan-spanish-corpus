#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unit tests for literature/tools/p2_page_prescreen.py (RSI-20261224-01)."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

REPO_ROOT = Path(__file__).resolve().parent.parent
TOOL_PATH = REPO_ROOT / "literature" / "tools" / "p2_page_prescreen.py"


def _make_blank(path: Path, size: tuple[int, int] = (400, 560)) -> None:
    Image.new("L", size, 255).save(path)


def _make_showthrough(path: Path, size: tuple[int, int] = (400, 560)) -> None:
    img = Image.new("L", size, 245)
    draw = ImageDraw.Draw(img)
    for y in range(40, size[1] - 40, 28):
        draw.rectangle([40, y, size[0] - 40, y + 6], fill=208)
    img.save(path)


def _make_crisp_text(path: Path, size: tuple[int, int] = (400, 560)) -> None:
    img = Image.new("L", size, 250)
    draw = ImageDraw.Draw(img)
    for y in range(40, size[1] - 40, 40):
        draw.rectangle([30, y, size[0] - 30, y + 3], fill=20)
    img.save(path)


def _make_dense_wide(path: Path, size: tuple[int, int] = (800, 500)) -> None:
    img = Image.new("L", size, 245)
    draw = ImageDraw.Draw(img)
    for y in range(20, size[1] - 20, 14):
        draw.rectangle([20, y, size[0] - 20, y + 4], fill=15)
    img.save(path)


class TestP2PagePrescreen(unittest.TestCase):
    def _run_cli(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-X", "utf8", str(TOOL_PATH), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )

    def test_synthetic_classifications_and_read_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp) / "tiles"
            tdir.mkdir()
            _make_blank(tdir / "pdf_0001.png")
            _make_showthrough(tdir / "pdf_0002.png")
            _make_crisp_text(tdir / "pdf_0003.png")
            _make_dense_wide(tdir / "pdf_0004.png")
            before = sorted(p.name for p in tdir.iterdir())
            out_json = Path(tmp) / "report.json"

            proc = self._run_cli(
                "--tiles-dir",
                str(tdir),
                "--profile",
                "generic",
                "--out-json",
                str(out_json),
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stderr + proc.stdout)
            self.assertEqual(sorted(p.name for p in tdir.iterdir()), before)

            raw = out_json.read_bytes()
            self.assertNotIn(b"\r", raw)
            data = json.loads(raw.decode("utf-8"))
            by_page = {p["page_no"]: p["classification"] for p in data["pages"]}
            self.assertEqual(by_page[1], "BLANK_CANDIDATE")
            self.assertEqual(by_page[2], "LOW_CONTRAST_SHOWTHROUGH_CANDIDATE")
            self.assertEqual(by_page[3], "CONTENT_MEDIUM_RES")
            self.assertEqual(by_page[4], "CONTENT_HIGH_RES")
            self.assertEqual(data["summary"]["skippable_0token_pages"], 1)
            self.assertEqual(data["summary"]["content_total_pages"], 2)
            self.assertEqual(data["summary"]["worker_slice_count"], 1)
            self.assertEqual(data["worker_slices"][0]["pages"], [3, 4])

    def test_hab_profile_tags_license_and_binding(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp) / "hab_tiles"
            tdir.mkdir()
            for i in range(1, 9):
                _make_crisp_text(tdir / f"pdf_{i:04d}.png")
            out_json = Path(tmp) / "hab_report.json"

            proc = self._run_cli(
                "--tiles-dir",
                str(tdir),
                "--profile",
                "hab",
                "--max-pages-per-worker",
                "2",
                "--out-json",
                str(out_json),
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stderr + proc.stdout)
            data = json.loads(out_json.read_text(encoding="utf-8"))
            by_page = {p["page_no"]: p["classification"] for p in data["pages"]}
            self.assertEqual(by_page[1], "HAB_LICENSE")
            self.assertEqual(by_page[2], "HAB_LICENSE")
            self.assertEqual(by_page[3], "CONTENT_MEDIUM_RES")
            self.assertEqual(by_page[4], "CONTENT_MEDIUM_RES")
            for b in (5, 6, 7, 8):
                self.assertEqual(by_page[b], "HAB_BINDING_COVER")
            self.assertEqual(data["summary"]["skippable_0token_pages"], 6)
            self.assertEqual(data["worker_slices"][0]["pages"], [3, 4])

    def test_slicing_cap_and_contract_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp) / "slice_tiles"
            tdir.mkdir()
            for i in range(1, 24):
                _make_crisp_text(tdir / f"pdf_{i:04d}.png")
            out_json = Path(tmp) / "slice_report.json"

            proc = self._run_cli(
                "--tiles-dir",
                str(tdir),
                "--max-pages-per-worker",
                "10",
                "--out-json",
                str(out_json),
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stderr + proc.stdout)
            data = json.loads(out_json.read_text(encoding="utf-8"))
            self.assertEqual([s["page_count"] for s in data["worker_slices"]], [10, 10, 3])
            self.assertTrue(all(s["page_count"] <= 10 for s in data["worker_slices"]))

            bad_cap = self._run_cli("--tiles-dir", str(tdir), "--max-pages-per-worker", "26")
            self.assertEqual(bad_cap.returncode, 2)

            bad_zero = self._run_cli("--tiles-dir", str(tdir), "--max-pages-per-worker", "0")
            self.assertEqual(bad_zero.returncode, 2)

            missing = self._run_cli("--tiles-dir", str(Path(tmp) / "does_not_exist"))
            self.assertEqual(missing.returncode, 2)

            missing_pdf = self._run_cli("--pdf", str(Path(tmp) / "missing.pdf"))
            self.assertEqual(missing_pdf.returncode, 2)

            neither = self._run_cli()
            self.assertEqual(neither.returncode, 2)


if __name__ == "__main__":
    unittest.main()
