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
import ink_qa_prep as prep_mod  # noqa: E402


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

    # 9. ink_qa_prep: 仅放行 MAIN_4COL_BODY，拒绝/跳过非正文页（0769-0772, 0400, 0030-0040）
    def test_prep_rejects_non_main_pages(self):
        for non_main in (1, 29, 30, 40, 396, 400, 769, 770, 771, 772):
            self.assertIsNone(prep_mod.folio_of_pdf(non_main), f"expected None for pdf {non_main}")
            self.assertIsNone(prep_mod.resolve_main_page(non_main), f"expected None meta for pdf {non_main}")
        # 正常正文页应返回 folio_pdf_map_v2 中的 resolved_folio
        self.assertEqual(prep_mod.folio_of_pdf(41), 12)
        self.assertEqual(prep_mod.folio_of_pdf(767), 733)
        self.assertEqual(prep_mod.folio_of_pdf(768), 734)
        self.assertEqual(prep_mod.folio_of_pdf(960), 922)
        self.assertEqual(prep_mod.folio_of_pdf(961), 923)

        with tempfile.TemporaryDirectory() as tmp:
            qa = Path(tmp) / "ink_qa"
            orig_qa = prep_mod.QA_DIR
            try:
                prep_mod.QA_DIR = qa
                prep_mod.prep_range(769, 772, keys_only=True)
                prep_mod.prep_range(400, 400, keys_only=True)
                prep_mod.prep_range(30, 40, keys_only=True)
            finally:
                prep_mod.QA_DIR = orig_qa
            self.assertEqual(list((qa / "keys").glob("teacher_key_*.json")), [])
            self.assertFalse((qa / "strips").exists())

    # 10. ink_qa_prep: 并页 733/734 (p0767=19行, p0768=22行, 合计41行 L001..L041) + --keys-only 刷新清单不碰 strips
    def test_prep_merged_folio_733_734_and_keys_only_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            qa = Path(tmp) / "ink_qa"
            qa.mkdir(parents=True)
            dummy_strips_767 = [{"file": "p0767_s1.png", "clip_pt": [240.0, 0.0, 430.0, 165.0], "pixels": [1330, 1155], "sha256": "aaa"}]
            dummy_strips_768 = [{"file": "p0768_s1.png", "clip_pt": [240.0, 93.0, 430.0, 258.0], "pixels": [1330, 1155], "sha256": "bbb"}]
            mpath = qa / "manifest_batch_0765_0768.json"
            mpath.write_text(json.dumps({
                "batch": "pdf_0765-0768",
                "total_strips": 2,
                "pages": [
                    {"pdf_page": 767, "folio": 733, "strips": dummy_strips_767, "teacher_rows": 41, "key_sha256": "old767"},
                    {"pdf_page": 768, "folio": 734, "strips": dummy_strips_768, "teacher_rows": 0, "key_sha256": "old768"},
                ],
            }), encoding="utf-8")

            orig_qa = prep_mod.QA_DIR
            try:
                prep_mod.QA_DIR = qa
                strips_written = prep_mod.prep_range(767, 768, keys_only=True)
            finally:
                prep_mod.QA_DIR = orig_qa

            self.assertEqual(strips_written, 0)
            self.assertFalse((qa / "strips").exists())
            k767_path = qa / "keys" / "teacher_key_p0767.json"
            k768_path = qa / "keys" / "teacher_key_p0768.json"
            k767 = json.loads(k767_path.read_text("utf-8"))
            k768 = json.loads(k768_path.read_text("utf-8"))

            self.assertEqual(k767["folio"], 733)
            self.assertEqual(len(k767["rows"]), 19)
            self.assertEqual([r["line"] for r in k767["rows"]], list(range(1, 20)))
            self.assertEqual(k767["rows"][0]["record_id"], "UST_F0733_L001")
            self.assertEqual(k767["rows"][-1]["record_id"], "UST_F0733_L019")

            self.assertEqual(k768["folio"], 734)
            self.assertEqual(len(k768["rows"]), 22)
            self.assertEqual([r["line"] for r in k768["rows"]], list(range(1, 23)))
            self.assertEqual(k768["rows"][0]["record_id"], "UST_F0733_L020")
            self.assertEqual(k768["rows"][-1]["record_id"], "UST_F0733_L041")

            combined_ids = [r["record_id"] for r in k767["rows"] + k768["rows"]]
            self.assertEqual(len(combined_ids), 41)
            self.assertEqual(combined_ids, [f"UST_F0733_L{i:03d}" for i in range(1, 42)])

            # 清单应仅刷新 teacher_rows 与 key_sha256，strips 原样保留
            refreshed = json.loads(mpath.read_text("utf-8"))
            by_page = {p["pdf_page"]: p for p in refreshed["pages"]}
            self.assertEqual(by_page[767]["teacher_rows"], 19)
            self.assertEqual(by_page[767]["key_sha256"], prep_mod.sha256_file(k767_path))
            self.assertEqual(by_page[767]["strips"], dummy_strips_767)
            self.assertEqual(by_page[768]["teacher_rows"], 22)
            self.assertEqual(by_page[768]["key_sha256"], prep_mod.sha256_file(k768_path))
            self.assertEqual(by_page[768]["strips"], dummy_strips_768)

    # 11. ink_qa_prep: 并页 922/923 (p0960=18行, p0961=17行, 合计35行 L001..L035) 跨两清单刷新
    def test_prep_merged_folio_922_923_and_cross_manifest_refresh(self):
        with tempfile.TemporaryDirectory() as tmp:
            qa = Path(tmp) / "ink_qa"
            qa.mkdir(parents=True)
            dummy_strips_960 = [{"file": "p0960_s1.png", "sha256": "ccc"}]
            dummy_strips_961 = [{"file": "p0961_s1.png", "sha256": "ddd"}]
            m1 = qa / "manifest_batch_0957_0960.json"
            m2 = qa / "manifest_batch_0961_0964.json"
            m1.write_text(json.dumps({
                "batch": "pdf_0957-0960",
                "pages": [
                    {"pdf_page": 959, "folio": 921, "strips": [], "teacher_rows": 18, "key_sha256": "keep959"},
                    {"pdf_page": 960, "folio": 922, "strips": dummy_strips_960, "teacher_rows": 35, "key_sha256": "old960"},
                ],
            }), encoding="utf-8")
            m2.write_text(json.dumps({
                "batch": "pdf_0961-0964",
                "pages": [
                    {"pdf_page": 961, "folio": 923, "strips": dummy_strips_961, "teacher_rows": 0, "key_sha256": "old961"},
                    {"pdf_page": 962, "folio": 924, "strips": [], "teacher_rows": 22, "key_sha256": "keep962"},
                ],
            }), encoding="utf-8")

            orig_qa = prep_mod.QA_DIR
            try:
                prep_mod.QA_DIR = qa
                prep_mod.prep_range(960, 961, keys_only=True)
            finally:
                prep_mod.QA_DIR = orig_qa

            k960_path = qa / "keys" / "teacher_key_p0960.json"
            k961_path = qa / "keys" / "teacher_key_p0961.json"
            k960 = json.loads(k960_path.read_text("utf-8"))
            k961 = json.loads(k961_path.read_text("utf-8"))

            self.assertEqual(k960["folio"], 922)
            self.assertEqual(len(k960["rows"]), 18)
            self.assertEqual([r["line"] for r in k960["rows"]], list(range(1, 19)))
            self.assertEqual(k960["rows"][0]["record_id"], "UST_F0922_L001")
            self.assertEqual(k960["rows"][-1]["record_id"], "UST_F0922_L018")

            self.assertEqual(k961["folio"], 923)
            self.assertEqual(len(k961["rows"]), 17)
            self.assertEqual([r["line"] for r in k961["rows"]], list(range(1, 18)))
            self.assertEqual(k961["rows"][0]["record_id"], "UST_F0922_L019")
            self.assertEqual(k961["rows"][-1]["record_id"], "UST_F0922_L035")

            combined_ids = [r["record_id"] for r in k960["rows"] + k961["rows"]]
            self.assertEqual(len(combined_ids), 35)
            self.assertEqual(combined_ids, [f"UST_F0922_L{i:03d}" for i in range(1, 36)])

            r1 = {p["pdf_page"]: p for p in json.loads(m1.read_text("utf-8"))["pages"]}
            r2 = {p["pdf_page"]: p for p in json.loads(m2.read_text("utf-8"))["pages"]}
            self.assertEqual(r1[959]["key_sha256"], "keep959")
            self.assertEqual(r1[960]["teacher_rows"], 18)
            self.assertEqual(r1[960]["key_sha256"], prep_mod.sha256_file(k960_path))
            self.assertEqual(r1[960]["strips"], dummy_strips_960)
            self.assertEqual(r2[961]["teacher_rows"], 17)
            self.assertEqual(r2[961]["key_sha256"], prep_mod.sha256_file(k961_path))
            self.assertEqual(r2[961]["strips"], dummy_strips_961)
            self.assertEqual(r2[962]["key_sha256"], "keep962")

    # 12. ink_qa_diff v1.3: UST 双标 ² (= ᶜ+ⁿ) 与成音节鼻音标记 ⁴/⁶ 归一化
    def test_ust_superscript_2_and_syllabic_ng_4_6(self):
        # ² 展开为 (ᶜ=1, ⁿ=1) 并从 letters 剥离
        self.assertEqual(diff_mod.split_syl("tá²"), [("ta", 1, 1)])
        v1, _ = diff_mod.row_verdict("tá²", "tᶜaⁿ")
        self.assertEqual(v1, "MATCH")
        v2, _ = diff_mod.row_verdict("py̌²", "pᶜyⁿ")
        self.assertEqual(v2, "MATCH")
        pv2, _ = pagecheck_mod.row_cmp("py̌²", "pᶜyⁿ")
        self.assertEqual(pv2, "match")
        # 漏写上标时仍必须报 marks 差异（绝不静默放过）
        v_miss, diffs_miss = diff_mod.row_verdict("ta", "tá²")
        self.assertEqual(v_miss, "MISMATCH_NEW")
        self.assertTrue(any("marks" in d for d in diffs_miss))
        # 成音节 -ng 标记 ⁴/⁶ 剥离，不惩罚字母差异，且不掩盖 g↔qu 家族判定
        v3, d3 = diff_mod.row_verdict("guêng⁴", "quéng⁴")
        self.assertEqual(v3, "VARIANT_KNOWN")
        self.assertEqual(d3, ["family:gqu"])
        v4, d4 = diff_mod.row_verdict("guêng", "quéng⁴")
        self.assertEqual(v4, "VARIANT_KNOWN")
        self.assertEqual(d4, ["family:gqu"])
        v5, _ = diff_mod.row_verdict("sín nūng", "sín nūng⁴")
        self.assertEqual(v5, "MATCH")
        v6, _ = diff_mod.row_verdict("túng", "túng⁶")
        self.assertEqual(v6, "MATCH")
        v7, _ = diff_mod.row_verdict("quêng⁶", "quêng")
        self.assertEqual(v7, "MATCH")


if __name__ == "__main__":
    unittest.main()
