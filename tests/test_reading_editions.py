#!/usr/bin/env python3
"""Unit tests for the 19-book human-readable Markdown reading editions (`reading_editions/`)."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
READING_DIR = REPO_ROOT / "reading_editions"

EXPECTED_BOOK_FILES = (
    "01_1592_明心宝鉴_Mingxin_Baojian.md",
    "02_1593_B03_基督教教义_Doctrina_Christiana.md",
    "03_1593_无极天主正教真传实录_Shilu.md",
    "04_1604_罗马安杰利卡辞典_Angelica_Ms60.md",
    "05_1604_巴黎国家图书馆辞典_BnF_Chinois9276.md",
    "06_1606_新刊僚氏正教便览_Bianlan.md",
    "07_1607_B02_新刊格物穷理便览_Gewu.md",
    "08_1620_巴塞罗那闽南语语法_UB_Ms1027.md",
    "09_1626_西班牙华语辞典_DHS.md",
    "10_1600s_沃尔芬比特尔唐人手稿14册_HAB_14vols.md",
    "11_1643_B09_迪亚斯官话辞典_莱顿本_Diaz_Leiden.md",
    "12_1643_B09_迪亚斯官话辞典_柏林本_Diaz_SBB.md",
    "13_1703_B10_万济国官话语法_Varo_1703.md",
    "14_1716_马尼拉闽南语语法残本_AUST_Tomo211.md",
    "15_1700s_B05_厦门话西汉辞典样页_AUST_Tomo214Bis.md",
    "16_1700s_B06_闽粤汉西辞典样页_AUST_Tomo216.md",
    "17_1730_B08_拜尔中国博物志_卷一_Bayer_v1.md",
    "18_1730_B08_拜尔中国博物志_卷二_Bayer_v2.md",
    "19_1838_B12_戴尔漳州话词汇_Dyer_1838.md",
)

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
FORBIDDEN_UST_MARKERS = (
    "teacher_short_ref",
    "teacher_record_id",
    "m4_assembled",
    "m4_lr3_teacher_only",
)


class TestReadingEditions(unittest.TestCase):
    def test_01_all_20_files_exist_and_nonempty(self) -> None:
        self.assertTrue(READING_DIR.is_dir(), f"Missing directory: {READING_DIR}")
        readme = READING_DIR / "README.md"
        self.assertTrue(readme.is_file(), "Missing reading_editions/README.md")
        self.assertGreater(readme.stat().st_size, 1000)
        for fname in EXPECTED_BOOK_FILES:
            fpath = READING_DIR / fname
            self.assertTrue(fpath.is_file(), f"Missing reading edition: {fname}")
            self.assertGreater(fpath.stat().st_size, 5000, f"File too small: {fname}")

    def test_02_utf8_no_bom_lf_only(self) -> None:
        for fname in ("README.md",) + EXPECTED_BOOK_FILES:
            raw = (READING_DIR / fname).read_bytes()
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), f"BOM found in {fname}")
            self.assertNotIn(b"\r", raw, f"CR (CRLF) found in {fname}")
            # Must decode strictly as UTF-8
            raw.decode("utf-8")

    def test_03_zero_personal_emails_and_zero_ust_teacher_leaks(self) -> None:
        for fname in ("README.md",) + EXPECTED_BOOK_FILES:
            text = (READING_DIR / fname).read_text(encoding="utf-8")
            self.assertEqual(EMAIL_RE.findall(text), [], f"Email leaked in {fname}")
            for marker in FORBIDDEN_UST_MARKERS:
                self.assertNotIn(marker, text, f"Forbidden UST marker '{marker}' in {fname}")
            if fname != "README.md":
                self.assertNotIn("UST.md", text, f"UST.md reference leaked in {fname}")

    def test_04_readme_links_all_19_editions(self) -> None:
        readme_text = (READING_DIR / "README.md").read_text(encoding="utf-8")
        self.assertIn("19 部", readme_text)
        for fname in EXPECTED_BOOK_FILES:
            self.assertIn(f"({fname})", readme_text, f"README missing link to {fname}")

    def test_05_spotcheck_b03_doctrina_1593(self) -> None:
        text = (READING_DIR / "02_1593_B03_基督教教义_Doctrina_Christiana.md").read_text(encoding="utf-8")
        self.assertIn("DOCTRINA CHRISTIANA", text)
        self.assertIn("Keng yong", text)
        self.assertIn("山熈媽厘啞", text)
        self.assertIn("僚氏", text)

    def test_06_spotcheck_shilu_bianlan_gewu_mingxin(self) -> None:
        mingxin = (READING_DIR / "01_1592_明心宝鉴_Mingxin_Baojian.md").read_text(encoding="utf-8")
        self.assertIn("明心", mingxin)
        self.assertIn("Beng", mingxin)
        self.assertIn("Dios", mingxin)

        shilu = (READING_DIR / "03_1593_无极天主正教真传实录_Shilu.md").read_text(encoding="utf-8")
        self.assertIn("實錄", shilu)
        self.assertIn("無極", shilu)
        self.assertIn("天主", shilu)

        bianlan = (READING_DIR / "06_1606_新刊僚氏正教便览_Bianlan.md").read_text(encoding="utf-8")
        self.assertIn("僚氏", bianlan)
        self.assertIn("便覽", bianlan)
        self.assertIn("[精校补丁 W8-", bianlan)

        gewu = (READING_DIR / "07_1607_B02_新刊格物穷理便览_Gewu.md").read_text(encoding="utf-8")
        self.assertIn("格物", gewu)
        self.assertIn("窮理", gewu)
        self.assertIn("[精校补丁 W8-", gewu)

    def test_07_spotcheck_dhs_hab_dyer(self) -> None:
        dhs = (READING_DIR / "09_1626_西班牙华语辞典_DHS.md").read_text(encoding="utf-8")
        self.assertIn("Abil para engañar", dhs)
        self.assertIn("阴平(TL1)", dhs)
        self.assertIn("[精校补丁 W8-", dhs)

        hab = (READING_DIR / "10_1600s_沃尔芬比特尔唐人手稿14册_HAB_14vols.md").read_text(encoding="utf-8")
        self.assertIn("03_HAB_91.2_Extrav_01", hab)
        self.assertIn("16_HAB_91.2_Extrav_14", hab)

        dyer = (READING_DIR / "19_1838_B12_戴尔漳州话词汇_Dyer_1838.md").read_text(encoding="utf-8")
        self.assertIn("Hok-këèn", dyer)
        self.assertIn("Tones", dyer)

    def test_08_root_readme_hygiene_and_navigation(self) -> None:
        root_readme = REPO_ROOT / "README.md"
        raw = root_readme.read_bytes()
        self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), "BOM in root README.md")
        self.assertNotIn(b"\r", raw, "CR in root README.md")
        text = raw.decode("utf-8")
        self.assertIn("reading_editions/", text)
        self.assertIn("02_1593_B03_基督教教义_Doctrina_Christiana.md", text)
        self.assertIn("B03_Doctrina_1593_full.jsonl", text)


if __name__ == "__main__":
    unittest.main()
