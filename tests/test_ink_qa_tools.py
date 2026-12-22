#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RSI-20261222-01 隔离回归测试：覆盖 ink_qa_diff.py v1.2 与 ink_qa_pagecheck.py v1.2 的全部修复点
（既有旧错误样本 + 防误伤正常样本 + 退出码契约）。
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
V2_TOOLS = ROOT / "literature" / "workspace_m2_dhs834" / "v2_tools"
if str(V2_TOOLS) not in sys.path:
    sys.path.insert(0, str(V2_TOOLS))

import ink_qa_diff as diff_mod  # noqa: E402
import ink_qa_pagecheck as pagecheck_mod  # noqa: E402


class TestInkQaToolsRSI(unittest.TestCase):
    # 1. 旧错样本 RC2：ᶜ 与 ⁿ 绝不能混淆
    def test_c_and_n_never_conflated(self):
        v, diffs = diff_mod.row_verdict("pᶜa", "paⁿ")
        self.assertEqual(v, "MISMATCH_NEW")
        self.assertTrue(any("marks" in d for d in diffs))
        pv, _ = pagecheck_mod.row_cmp("pᶜa", "paⁿ")
        self.assertEqual(pv, "marks")

    # 2. 防误伤正常样本：音节粘连/拆分与前后置 ᶜ/ⁿ 不误报
    def test_syllable_fusion_and_position_invariant(self):
        v1, _ = diff_mod.row_verdict("cuéᶜ", "cᶜué")
        self.assertEqual(v1, "MATCH")
        v2, _ = diff_mod.row_verdict("pᶜa cᶜa", "pᶜacᶜa")
        self.assertEqual(v2, "MATCH")
        v3, _ = diff_mod.row_verdict("táⁿ", "ta ⁿ")
        self.assertEqual(v3, "MATCH")

    # 3. 旧错样本 N3：带尾上标时的 r→t（chierᶜ == chᶜiet）
    def test_coda_r_to_t_with_trailing_superscript(self):
        v, _ = diff_mod.row_verdict("chierᶜ", "chᶜiet")
        self.assertEqual(v, "MATCH")

    # 4. 旧错样本 N4：独立拉丁 l. 分隔符忽略，但不误伤词中含 l 的音节
    def test_latin_vel_separator_ignored_without_harming_l_words(self):
        v1, _ = diff_mod.row_verdict("pōng siú : l. gūan siū", "pōng siú; gūan siū")
        self.assertEqual(v1, "MATCH")
        # 正常词 lâng / lí 绝对不能被误删
        v2, _ = diff_mod.row_verdict("lâng lí", "âng í")
        self.assertEqual(v2, "MISMATCH_NEW")

    # 5. 旧错样本：纯上标 token 并入前一音节而非首音节
    def test_standalone_superscript_attaches_to_previous_syllable(self):
        syls = diff_mod.split_syl("choan pa ᶜ")
        self.assertEqual(syls, [("choan", 0, 0), ("pa", 1, 0)])

    # 6. 旧错样本：VARIANT_KNOWN (gqu) 在 diff 与 pagecheck 中一致生效
    def test_gqu_variant_known_and_consistent(self):
        v, diffs = diff_mod.row_verdict("guêng⁴", "quéng⁴")
        self.assertEqual(v, "VARIANT_KNOWN")
        self.assertEqual(diffs, ["family:gqu"])
        pv, _ = pagecheck_mod.row_cmp("guêng⁴", "quéng⁴")
        self.assertEqual(pv, "gqu")
        # 若 ᶜ/ⁿ 不匹配，gqu 不得掩盖上标差异
        v_bad, _ = diff_mod.row_verdict("guêngᶜ", "quéng")
        self.assertEqual(v_bad, "MISMATCH_NEW")

    # 7. 退出码契约：JSONDecodeError 必须退出 2，不能静默吞行
    def test_malformed_jsonl_triggers_exit_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            qa = tpath / "ink_qa"
            (qa / "keys").mkdir(parents=True)
            (qa / "reads").mkdir(parents=True)
            (qa / "keys" / "teacher_key_p9999.json").write_text(
                json.dumps({"pdf_page": 9999, "folio": 999, "rows": [{"line": 1, "romanization": "pa", "readings_all": "pa"}]}),
                encoding="utf-8",
            )
            # 模拟未转义反斜杠 JSONDecodeError
            (qa / "reads" / "read_p9999.jsonl").write_text(
                '{"pdf_page":9999,"line":1,"ink":"pa","verdict":"ok","note":"\\降斜"}\n',
                encoding="utf-8",
            )
            manifest = qa / "manifest.json"
            manifest.write_text(json.dumps({"batch": "9999-9999", "pages": [{"pdf_page": 9999}]}), encoding="utf-8")

            # 临时替换 QA_DIR 跑主逻辑
            orig_qa = diff_mod.QA_DIR
            try:
                diff_mod.QA_DIR = qa
                orig_argv = sys.argv
                sys.argv = ["ink_qa_diff.py", "--batch-manifest", str(manifest), "--tag", "unit"]
                rc = diff_mod.main()
            finally:
                diff_mod.QA_DIR = orig_qa
                sys.argv = orig_argv
            self.assertEqual(rc, 2)

    # 8. 退出码契约 & --ignore-gqu 不扣分 & 100% unclear 判坏页
    def test_pagecheck_gqu_rate_and_all_unclear_bad(self):
        with tempfile.TemporaryDirectory() as tmp:
            qa = Path(tmp) / "ink_qa"
            (qa / "keys").mkdir(parents=True)
            (qa / "reads").mkdir(parents=True)
            # 页 9991: 1 条 gqu -> ignore_gqu=True 时 rate 应为 100.0 且 bad=False
            (qa / "keys" / "teacher_key_p9991.json").write_text(
                json.dumps({"pdf_page": 9991, "folio": 991, "rows": [{"line": 1, "readings_all": "queng"}]}),
                encoding="utf-8",
            )
            (qa / "reads" / "read_p9991.jsonl").write_text(
                json.dumps({"pdf_page": 9991, "line": 1, "ink": "gueng", "verdict": "variant"}) + "\n",
                encoding="utf-8",
            )
            # 页 9992: 100% unclear -> judged=0 但 rows=1，必须 bad=True
            (qa / "keys" / "teacher_key_p9992.json").write_text(
                json.dumps({"pdf_page": 9992, "folio": 992, "rows": [{"line": 1, "readings_all": "pa"}]}),
                encoding="utf-8",
            )
            (qa / "reads" / "read_p9992.jsonl").write_text(
                json.dumps({"pdf_page": 9992, "line": 1, "ink": "", "verdict": "unclear"}) + "\n",
                encoding="utf-8",
            )
            orig_qa = pagecheck_mod.QA_DIR
            orig_argv = sys.argv
            try:
                pagecheck_mod.QA_DIR = qa
                # 仅测 9991 应 PASS (exit 0)
                sys.argv = ["ink_qa_pagecheck.py", "--from", "9991", "--to", "9991", "--strict-exit"]
                rc1 = pagecheck_mod.main()
                # 仅测 9992 (100% unclear) 应 FAIL (exit 1)
                sys.argv = ["ink_qa_pagecheck.py", "--from", "9992", "--to", "9992", "--strict-exit"]
                rc2 = pagecheck_mod.main()
            finally:
                pagecheck_mod.QA_DIR = orig_qa
                sys.argv = orig_argv
            self.assertEqual(rc1, 0)
            self.assertEqual(rc2, 1)


if __name__ == "__main__":
    unittest.main()
