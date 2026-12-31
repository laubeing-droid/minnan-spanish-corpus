#!/usr/bin/env python3
"""End-to-end HTTP API, security, and hygiene unit tests for the Offline Web Workbench."""

from __future__ import annotations

import json
import re
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, Tuple


REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS_DIR = REPO_ROOT / "literature" / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import corpus_workbench_server as cws  # noqa: E402


# Minimal valid 1x1 PNG bytes for deterministic tile-streaming tests
_TINY_PNG = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
    b"\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00\x0cIDATx\x9cc\xf8\xcf\xc0"
    b"\x00\x00\x03\x01\x01\x00\x18\xdd\x8d\xb0\x00\x00\x00\x00IEND\xaeB`\x82"
)


def _http_get(base_url: str, path: str) -> Tuple[int, str, bytes]:
    url = base_url + path
    req = urllib.request.Request(url, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, resp.headers.get("Content-Type", ""), resp.read()
    except urllib.error.HTTPError as err:
        return err.code, err.headers.get("Content-Type", ""), err.read()


class CorpusWorkbenchServerTests(unittest.TestCase):
    """Spins up the real HTTP server on an ephemeral loopback port and tests every endpoint."""

    _tmp_cache: tempfile.TemporaryDirectory[str]
    _server: cws.WorkbenchHTTPServer
    _thread: threading.Thread
    _base_url: str

    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp_cache = tempfile.TemporaryDirectory(prefix="wb_test_cache_")
        cls._server = cws.create_server(
            host="127.0.0.1",
            port=0,
            repo_root=REPO_ROOT,
            cache_dir=Path(cls._tmp_cache.name),
            in_memory=False,
            verbose=False,
        )
        host, port = cls._server.server_address[:2]
        cls._base_url = f"http://{host}:{port}"
        cls._thread = threading.Thread(target=cls._server.serve_forever, daemon=True)
        cls._thread.start()

    @classmethod
    def tearDownClass(cls) -> None:
        cls._server.shutdown()
        cls._server.server_close()
        cls._server.backend.close()
        cls._thread.join(timeout=5)
        cls._tmp_cache.cleanup()

    def _get_json(self, path: str) -> Tuple[int, Dict[str, Any]]:
        status, ctype, raw = _http_get(self._base_url, path)
        self.assertIn("application/json", ctype)
        return status, json.loads(raw.decode("utf-8"))

    def test_security_guardrails_bind_and_cache_location(self) -> None:
        # Must refuse non-loopback binding
        with self.assertRaises(ValueError):
            cws.create_server(host="0.0.0.0", port=0, in_memory=True)
        # Must refuse SQLite cache inside the git repo
        with self.assertRaises(ValueError):
            cws.CorpusWorkbenchBackend(
                repo_root=REPO_ROOT,
                cache_dir=REPO_ROOT / "corpus_index" / ".cache",
                in_memory=False,
            )
        # Active DB cache path must be strictly outside repo root
        db_path = self._server.backend.db_path
        self.assertIsNotNone(db_path)
        assert db_path is not None
        self.assertFalse(db_path.resolve().is_relative_to(REPO_ROOT.resolve()))

    def test_root_serves_self_contained_html(self) -> None:
        status, ctype, raw = _http_get(self._base_url, "/")
        self.assertEqual(status, 200)
        self.assertIn("text/html", ctype)
        text = raw.decode("utf-8")
        self.assertIn("闽南历史文献全库研究工作台", text)
        self.assertIn("view-search", text)
        self.assertIn("view-overlays", text)
        self.assertIn("view-analytics", text)
        self.assertIn("view-hub", text)
        self.assertIn("tile-modal", text)

    def test_api_overview(self) -> None:
        status, data = self._get_json("/api/overview")
        self.assertEqual(status, 200)
        self.assertEqual(data["book_count"], 19)
        self.assertEqual(data["total_pages_indexed"], 5753)
        self.assertEqual(data["total_records_indexed"], 107308)
        self.assertEqual(data["overlay_patch_count"], 339)
        self.assertEqual(data["canonical_section_count"], 8)
        self.assertEqual(data["empirical_audits_count"], 4)
        self.assertEqual(data["thematic_databases_count"], 4)
        self.assertEqual(data["year_span"], "1592-1838")
        self.assertTrue(data["l12_copyright_compliant"])
        self.assertTrue(data["offline_zero_cdn"])

    def test_api_books(self) -> None:
        status, data = self._get_json("/api/books")
        self.assertEqual(status, 200)
        self.assertEqual(data["book_count"], 19)
        self.assertEqual(len(data["books"]), 19)
        self.assertEqual(len(data["timeline"]), 19)
        years = [b["year"] for b in data["timeline"]]
        self.assertEqual(years, sorted(years))
        self.assertEqual(sum(b["pages_indexed"] for b in data["books"]), 5753)
        self.assertEqual(sum(b["records_indexed"] for b in data["books"]), 107308)

    def test_api_search_hanzi_and_trad_simp_folding(self) -> None:
        # Simplified query "实录" must match Traditional "實錄"
        q_simp = urllib.parse.quote("实录")
        status, data = self._get_json(f"/api/search?q={q_simp}&mode=hanzi&limit=10")
        self.assertEqual(status, 200)
        self.assertGreater(data["total_matches"], 0)
        self.assertTrue(
            any("實錄" in r["hanzi"] or "实录" in r["hanzi"] for r in data["results"])
        )
        # Check citation and tile fields
        first = data["results"][0]
        self.assertIn("citation_chicago", first)
        self.assertIn("citation_bibtex", first)
        self.assertIsInstance(first["has_tile"], bool)

        # B03 (1593 Doctrina Christiana) smoke search
        q_b03 = urllib.parse.quote("美里矧")
        st_b03, d_b03 = self._get_json(f"/api/search?q={q_b03}&mode=hanzi&limit=10")
        self.assertEqual(st_b03, 200)
        self.assertGreater(d_b03["total_matches"], 0)
        self.assertTrue(
            any(r["book_id"] == "B03_BAV_RiservaV73_1593" for r in d_b03["results"])
        )

    def test_api_search_rom_western_gloss_overlay_and_dhs_tone(self) -> None:
        # Romanization search
        st_rom, d_rom = self._get_json("/api/search?q=lang&mode=rom&limit=10")
        self.assertEqual(st_rom, 200)
        self.assertGreater(d_rom["total_matches"], 10)

        # Western + derived plain-Chinese gloss on Angelica
        st_w, d_w = self._get_json("/api/search?q=Oro&mode=western&source=20_Angelica_Ms60&limit=10")
        self.assertEqual(st_w, 200)
        self.assertGreater(d_w["total_matches"], 0)
        hit = d_w["results"][0]
        self.assertTrue(hit["zh_gloss_plain"])
        self.assertTrue(hit["expanded_western"])

        # Modern Chinese query hits derived plain-Chinese gloss
        q_zh = urllib.parse.quote("黄金")
        st_zh, d_zh = self._get_json(f"/api/search?q={q_zh}&mode=western&source=20_Angelica_Ms60&limit=5")
        self.assertEqual(st_zh, 200)
        self.assertGreater(d_zh["total_matches"], 0)

        # Overlay-only filter preserves raw ink alongside overlay text
        st_ov, d_ov = self._get_json("/api/search?overlay_only=1&limit=15")
        self.assertEqual(st_ov, 200)
        self.assertGreaterEqual(d_ov["total_matches"], 300)
        for rec in d_ov["results"]:
            self.assertNotEqual(rec["overlay_status"], "raw")
            self.assertTrue(rec["diplomatic_line"])
            self.assertTrue(rec["overlay_text"])

        # DHS tone badge presence
        st_dhs, d_dhs = self._get_json(
            "/api/search?q=Dios&mode=western&source=01_DHS_Hispanico_Sinicum&section=BODY_LEXICON&limit=10"
        )
        self.assertEqual(st_dhs, 200)
        self.assertGreater(d_dhs["total_matches"], 0)
        self.assertTrue(any(r.get("tone_category") for r in d_dhs["results"]))

        # Pagination parity
        st_p1, d_p1 = self._get_json("/api/search?q=Dios&mode=western&limit=5&offset=0")
        st_p2, d_p2 = self._get_json("/api/search?q=Dios&mode=western&limit=5&offset=5")
        self.assertEqual(st_p1, 200)
        self.assertEqual(st_p2, 200)
        ids_1 = {r["record_id"] for r in d_p1["results"]}
        ids_2 = {r["record_id"] for r in d_p2["results"]}
        self.assertTrue(ids_1.isdisjoint(ids_2))

        # Invalid section filter returns 400
        st_bad, d_bad = self._get_json("/api/search?section=NOT_A_SECTION")
        self.assertEqual(st_bad, 400)
        self.assertEqual(d_bad["error"], "invalid_query")

    def test_api_overlays(self) -> None:
        status, data = self._get_json("/api/overlays")
        self.assertEqual(status, 200)
        self.assertEqual(data["total_overlays"], 339)
        self.assertEqual(data["returned"], 339)

        st_c, d_c = self._get_json("/api/overlays?verdict=CORRECTED")
        self.assertEqual(st_c, 200)
        self.assertEqual(d_c["filtered_matches"], 158)
        self.assertTrue(all(x["status"] == "CORRECTED" for x in d_c["overlays"]))

        st_v, d_v = self._get_json("/api/overlays?verdict=VERIFIED_VARIANT")
        self.assertEqual(st_v, 200)
        self.assertEqual(d_v["filtered_matches"], 126)

        st_i, d_i = self._get_json("/api/overlays?verdict=VERIFIED_ILLEGIBLE")
        self.assertEqual(st_i, 200)
        self.assertEqual(d_i["filtered_matches"], 55)

        st_l, d_l = self._get_json("/api/overlays?loop=LOOP1_PARALLEL_COPIES&source=20_Angelica_Ms60")
        self.assertEqual(st_l, 200)
        self.assertGreater(d_l["filtered_matches"], 0)
        self.assertTrue(all(x["source_id"] == "20_Angelica_Ms60" for x in d_l["overlays"]))

    def test_api_analytics(self) -> None:
        status, data = self._get_json("/api/analytics")
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(data["voiced_stops_nasals"]), 9)
        self.assertGreaterEqual(len(data["checked_and_nasal_codas"]), 9)
        self.assertGreaterEqual(len(data["syntax_timeline"]), 14)
        self.assertEqual(len(data["corpus_composition"]["books"]), 19)
        self.assertEqual(len(data["corpus_composition"]["canonical_sections"]), 8)
        self.assertEqual(len(data["empirical_audits"]), 4)
        self.assertEqual(len(data["thematic_databases"]), 4)

    def test_api_tile_valid_missing_and_path_traversal_guard(self) -> None:
        # 1. Path traversal & invalid source/page must return 400 JSON
        bad_queries = [
            "/api/tile?source=../corpus_index&page=1",
            "/api/tile?source=01_DHS/../../etc/passwd&page=1",
            "/api/tile?source=20_Angelica_Ms60%5C..&page=1",
            "/api/tile?source=UNKNOWN_BOOK_XYZ&page=1",
            "/api/tile?source=20_Angelica_Ms60&page=0",
            "/api/tile?source=20_Angelica_Ms60&page=-3",
            "/api/tile?source=20_Angelica_Ms60&page=abc",
            "/api/tile?source=20_Angelica_Ms60&page=1/../2",
            "/api/tile?source=&page=1",
        ]
        for q in bad_queries:
            st, body = self._get_json(q)
            self.assertEqual(st, 400, f"Expected 400 for {q}, got {st}: {body}")
            self.assertIn("error", body)

        # 2. Valid source with nonexistent page returns clean 404 JSON
        st_404, body_404 = self._get_json("/api/tile?source=20_Angelica_Ms60&page=9999")
        self.assertEqual(st_404, 404)
        self.assertEqual(body_404["error"], "tile_not_found")

        # 3. Real local tile streaming check (if local tiles exist on disk)
        if self._server.backend.has_tile("20_Angelica_Ms60", 1):
            st_ok, ctype, raw = _http_get(self._base_url, "/api/tile?source=20_Angelica_Ms60&page=1")
            self.assertEqual(st_ok, 200)
            self.assertEqual(ctype, "image/png")
            self.assertTrue(raw.startswith(b"\x89PNG\r\n\x1a\n"))
        if self._server.backend.has_tile("B03_BAV_RiservaV73_1593", 254):
            st_b03, ct_b03, raw_b03 = _http_get(
                self._base_url, "/api/tile?source=B03_BAV_RiservaV73_1593&page=254"
            )
            self.assertEqual(st_b03, 200)
            self.assertEqual(ct_b03, "image/png")
            self.assertTrue(raw_b03.startswith(b"\x89PNG\r\n\x1a\n"))

        # 4. Synthetic isolated tile directory test (always verifies 200 image/png + HAB vol13 3-digit + B03 page4)
        with tempfile.TemporaryDirectory(prefix="wb_tiles_") as tdir:
            troot = Path(tdir)
            (troot / "20_Angelica_Ms60").mkdir(parents=True)
            (troot / "20_Angelica_Ms60" / "pdf_0003.png").write_bytes(_TINY_PNG)
            (troot / "03_HAB_Extrav" / "vol13").mkdir(parents=True)
            (troot / "03_HAB_Extrav" / "vol13" / "p005.png").write_bytes(_TINY_PNG)
            (troot / "ext_B03_Doctrina1593").mkdir(parents=True)
            (troot / "ext_B03_Doctrina1593" / "page_0254.png").write_bytes(_TINY_PNG)

            orig_tiles_dir = self._server.backend.tiles_dir
            try:
                self._server.backend.tiles_dir = troot
                st1, ct1, raw1 = _http_get(self._base_url, "/api/tile?source=20_Angelica_Ms60&page=3")
                self.assertEqual(st1, 200)
                self.assertEqual(ct1, "image/png")
                self.assertEqual(raw1, _TINY_PNG)

                st2, ct2, raw2 = _http_get(self._base_url, "/api/tile?source=15_HAB_91.2_Extrav_13&page=5")
                self.assertEqual(st2, 200)
                self.assertEqual(ct2, "image/png")
                self.assertEqual(raw2, _TINY_PNG)

                st_b, ct_b, raw_b = _http_get(
                    self._base_url, "/api/tile?source=B03_BAV_RiservaV73_1593&page=254"
                )
                self.assertEqual(st_b, 200)
                self.assertEqual(ct_b, "image/png")
                self.assertEqual(raw_b, _TINY_PNG)

                st3, body3 = self._get_json("/api/tile?source=20_Angelica_Ms60&page=99")
                self.assertEqual(st3, 404)
                self.assertEqual(body3["error"], "tile_not_found")
            finally:
                self._server.backend.tiles_dir = orig_tiles_dir

        # 5. Unknown API route returns 404 JSON
        st_nf, body_nf = self._get_json("/api/does_not_exist")
        self.assertEqual(st_nf, 404)
        self.assertEqual(body_nf["error"], "not_found")

    def test_zero_external_cdn_lf_only_no_bom_and_no_personal_emails(self) -> None:
        html_path = TOOLS_DIR / "workbench_ui" / "index.html"
        html_text = html_path.read_text(encoding="utf-8")

        # Strict zero external CDN links: no http:// or https:// <script>/<link> or URLs at all
        self.assertNotRegex(
            html_text,
            re.compile(r"<(?:script|link)\b[^>]*\b(?:src|href)\s*=\s*['\"]?https?://", re.IGNORECASE),
        )
        self.assertNotRegex(html_text, re.compile(r"https?://", re.IGNORECASE))

        deliverables = [
            TOOLS_DIR / "corpus_workbench_server.py",
            TOOLS_DIR / "workbench_ui" / "index.html",
            TOOLS_DIR / "workbench_ui" / "README.md",
            REPO_ROOT / "tests" / "test_corpus_workbench.py",
        ]
        email_re = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")

        for path in deliverables:
            raw = path.read_bytes()
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), f"BOM found in {path}")
            self.assertNotIn(b"\r", raw, f"CR (CRLF) found in {path}")
            txt = raw.decode("utf-8")
            self.assertIsNone(email_re.search(txt), f"Personal email pattern found in {path}")


if __name__ == "__main__":
    unittest.main()
