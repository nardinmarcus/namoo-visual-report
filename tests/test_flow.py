#!/usr/bin/env python3
"""Workflow guards: lint the Report IR before building, and check the result without Playwright."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "scripts" / "build_report.py"
FIXTURES = ROOT / "evals" / "fixtures"
sys.path.insert(0, str(ROOT / "scripts"))


class LintTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.out = Path(self.temp.name)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def run_build(self, spec: dict, *args: str) -> tuple[int, dict]:
        source = self.out / "r.json"
        source.write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
        result = subprocess.run([sys.executable, str(BUILD), str(source), *args], capture_output=True, text=True)
        return result.returncode, json.loads(result.stdout or result.stderr)

    def test_validate_reports_every_broken_block_at_once(self) -> None:
        code, payload = self.run_build({"title": "t", "summary": "s", "theme": "neon", "blocks": [
            {"type": "prose", "text": "fine"},
            {"type": "table", "columns": ["a", "b"], "rows": [["only one"]]},
            {"type": "sparkles"},
            {"type": "line_chart", "labels": ["a", "b"], "series": [{"name": "s", "values": [1]}]},
        ]}, "--validate")
        self.assertEqual(code, 1)
        self.assertFalse(payload["ok"])
        errors = "\n".join(payload["errors"])
        self.assertIn("theme must be one of", errors)
        self.assertIn("block 2 (table): table row 1 must have 2 cells", errors)
        self.assertIn("block 3 (sparkles): unsupported block type", errors)
        self.assertIn("block 4 (line_chart)", errors)
        self.assertEqual(len(payload["errors"]), 4)
        self.assertEqual(list(self.out.glob("*.html")), [], "--validate never writes a report")

    def test_restraint_rules_are_warnings_not_prose(self) -> None:
        spec = {"title": "t", "summary": "s", "sources": [{"title": "x"}], "limitations": [], "blocks": [
            {"type": "metrics", "items": [{"label": "m", "value": str(i)} for i in range(9)]},
            {"type": "key_findings", "items": [str(i) for i in range(9)]},
            {"type": "prose", "text": "x", "bogus": 1},
            {"type": "cards", "items": [{"title": "a", "status": "maybe later"}]},
            {"type": "prose", "text": [{"text": "a", "strong": True}, {"text": "b", "strong": True}, {"pill": "c"}, {"text": "d", "accent": True}]},
            {"type": "table", "columns": ["k", "a", "b", "c"], "rows": [["x", {"text": "1", "tone": "good"}, {"text": "2", "tone": "bad"}, {"text": "3", "tone": "good"}]]},
            {"type": "pills", "items": ["这是一整句话而不是一个关键词所以不应该放进胶囊里面"]},
        ]}
        code, payload = self.run_build(spec, "--validate")
        self.assertEqual(code, 0, payload)
        self.assertTrue(payload["ok"])
        warnings = "\n".join(payload["warnings"])
        for expected in (
            "block 1 (metrics): 9 metrics",
            "block 2 (key_findings): 9 findings",
            "block 3 (prose): unknown field 'bogus'",
            "block 4 (cards): status 'maybe later'",
            "block 5 (prose): 4 emphasised",
            "block 6 (table): row 1 colours 3 cells",
            "block 7 (pills): pill text",
        ):
            self.assertIn(expected, warnings)
        code, receipt = self.run_build(spec, "-o", str(self.out / "r.html"))
        self.assertEqual(code, 0)
        self.assertEqual(receipt["warnings"], payload["warnings"], "a normal build carries the same warnings in its receipt")

    def test_bundled_fixtures_are_lint_clean(self) -> None:
        from lint_ir import lint
        for mode in ("document", "research", "meeting", "discussion"):
            with self.subTest(mode=mode):
                errors, warnings = lint(json.loads((FIXTURES / f"{mode}.json").read_text(encoding="utf-8")))
                self.assertEqual(errors, [])
                self.assertEqual(warnings, [])

    def test_language_consistency_warnings(self) -> None:
        from lint_ir import lint
        # English report missing lang="en"
        _, en_missing_lang = lint({
            "mode": "research",
            "title": "Quarterly Retention Review",
            "summary": "Retention improved across all enterprise cohorts during the third quarter.",
            "blocks": [{"type": "prose", "text": "Monthly churn declined after onboarding changes were deployed."}],
            "sources": [{"title": "Q3 Analytics Export"}],
        })
        self.assertTrue(any("lang" in w and "English" in w for w in en_missing_lang), en_missing_lang)
        # Chinese report misconfigured with lang="en"
        _, zh_wrong_lang = lint({
            "mode": "research",
            "lang": "en",
            "title": "季度留存复盘报告",
            "summary": "第三季度各核心客群留存率普遍提升。",
            "blocks": [{"type": "prose", "text": "完成新手引导改版后，月度流失率明显下降。"}],
            "sources": [{"title": "季度数据汇总"}],
        })
        self.assertTrue(any("lang" in w and "Chinese" in w for w in zh_wrong_lang), zh_wrong_lang)
        # Chinese report with explicit English eyebrow
        _, zh_en_eyebrow = lint({
            "mode": "research",
            "eyebrow": "WEEKLY BRIEF",
            "title": "周度经营复盘",
            "summary": "本周毛利率小幅改善。",
            "blocks": [{"type": "prose", "text": "华东区域履约成本下降。"}],
            "sources": [{"title": "经营周报"}],
        })
        self.assertTrue(any("eyebrow" in w for w in zh_en_eyebrow), zh_en_eyebrow)
        # Chinese report containing English metrics/acronyms must NOT false-trigger
        errors, zh_acronyms = lint({
            "mode": "research",
            "title": "Q3 GMV 与 VOC 复盘",
            "summary": "API 延迟与履约效率同步改善。",
            "blocks": [{"type": "prose", "text": "GMV 同比增长 12%，VOC 下降 8%。"}],
            "sources": [{"title": "内部 BI 导出"}],
        })
        self.assertEqual(errors, [])
        self.assertEqual(zh_acronyms, [])
        # English report with lang="en" and English eyebrow must be clean
        errors, en_clean = lint({
            "mode": "research",
            "lang": "en",
            "eyebrow": "QUARTERLY BRIEF",
            "title": "Quarterly Retention Review",
            "summary": "Retention improved across all enterprise cohorts during the third quarter.",
            "blocks": [{"type": "prose", "text": "Monthly churn declined after onboarding changes were deployed."}],
            "sources": [{"title": "Q3 Analytics Export"}],
        })
        self.assertEqual(errors, [])
        self.assertEqual(en_clean, [])


class BrowserFallbackTests(unittest.TestCase):
    """Without Playwright the check must still measure a real Chromium layout, or say BLOCKED."""

    CHECK = ROOT / "scripts" / "browser_check.py"

    def setUp(self) -> None:
        from browser_check import find_browser
        self.temp = tempfile.TemporaryDirectory()
        self.out = Path(self.temp.name)
        self.browser = find_browser()
        self.report = self.out / "report.html"
        built = subprocess.run([sys.executable, str(BUILD), str(FIXTURES / "research.json"), "-o", str(self.report)], capture_output=True, text=True)
        self.assertEqual(built.returncode, 0, built.stderr)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def check(self, target: Path, *args: str, env: dict | None = None) -> tuple[int, dict]:
        import os
        result = subprocess.run([sys.executable, str(self.CHECK), str(target), "--offline", "--engine", "chromium-cli", *args], capture_output=True, text=True, env={**os.environ, **(env or {})})
        return result.returncode, json.loads(result.stdout)

    def test_no_browser_is_blocked_not_pass(self) -> None:
        code, payload = self.check(self.report, env={"VISUAL_REPORT_BROWSER": str(self.out / "no-such-browser")})
        self.assertEqual(code, 2)
        self.assertEqual(payload["status"], "BLOCKED")
        self.assertFalse(payload["ok"])

    def test_chromium_cli_measures_both_viewports(self) -> None:
        if not self.browser:
            self.skipTest("no Chromium-family browser installed")
        code, payload = self.check(self.report, "--shots", str(self.out / "shots"))
        self.assertEqual(code, 0, payload)
        self.assertEqual(payload["status"], "PASS")
        self.assertEqual(payload["engine"], "chromium-cli")
        self.assertEqual([r["metrics"]["viewport"] for r in payload["results"]], [390, 1440])
        for result in payload["results"]:
            self.assertLessEqual(result["metrics"]["scrollWidth"], result["metrics"]["viewport"])
            self.assertTrue(Path(result["screenshot"]).is_file())

    def test_chromium_cli_fails_on_phone_overflow(self) -> None:
        if not self.browser:
            self.skipTest("no Chromium-family browser installed")
        wide = self.out / "wide.html"
        wide.write_text(self.report.read_text(encoding="utf-8").replace("</main>", '<div style="width:900px">x</div></main>'), encoding="utf-8")
        code, payload = self.check(wide)
        self.assertEqual(code, 1)
        self.assertEqual(payload["status"], "FAIL")
        mobile = payload["results"][0]
        self.assertTrue(any("horizontal overflow" in error for error in mobile["errors"]), mobile["errors"])


if __name__ == "__main__":
    unittest.main()
