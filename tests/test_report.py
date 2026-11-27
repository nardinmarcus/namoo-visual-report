#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "scripts" / "build_report.py"
CHECK = ROOT / "scripts" / "check_report.py"
FIXTURES = ROOT / "evals" / "fixtures"


class ReportBuildTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.out = Path(self.temp.name)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def run_build(self, fixture: str, name: str = "report.html", *args: str, expect: int = 0) -> subprocess.CompletedProcess:
        output = self.out / name
        result = subprocess.run(
            [sys.executable, str(BUILD), str(FIXTURES / fixture), "-o", str(output), *args],
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, expect, result.stderr or result.stdout)
        return result

    def test_all_modes_build_and_pass_offline_checks(self) -> None:
        for mode in ("document", "research", "meeting", "discussion"):
            with self.subTest(mode=mode):
                name = f"{mode}.html"
                self.run_build(f"{mode}.json", name, "--asset-mode", "offline")
                checked = subprocess.run(
                    [sys.executable, str(CHECK), str(self.out / name), "--offline", "--json"],
                    text=True,
                    capture_output=True,
                )
                self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)
                payload = json.loads(checked.stdout)
                self.assertTrue(payload["ok"])
                self.assertEqual(payload["checks"]["remote_images"], 0)

    def test_ddmc_theme_and_semantic_tones(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        from render_blocks import render_block
        css = (ROOT / "assets" / "report.css").read_text(encoding="utf-8")
        self.assertIn("#009999", css)
        self.assertIn("#f37021", css)
        self.assertNotIn("border-left:", css)
        self.assertNotIn("border-top: 3px", css)
        self.assertNotIn("inset 3px 0", css)
        self.assertNotIn(".sparkline.tone-good polyline, .sparkline.tone-good circle", css)
        table = render_block({"type": "table", "columns": ["大区", "同比", "环比"], "highlight": ["同比"], "rows": [
            ["上海北区", "+24.3%", {"text": "+2.1%", "tone": "good"}],
            ["广东", {"text": "-0.7%", "strong": True}, {"text": "-1.2%", "tone": "bad"}],
        ]}, "b1", lambda block: "")
        self.assertIn('<th scope="col" class="col-key num">同比</th>', table)
        self.assertIn("<strong>+24.3%</strong>", table)
        self.assertIn('<td class="tone-good num">+2.1%</td>', table)
        self.assertIn('<td class="tone-bad num">-1.2%</td>', table)
        self.assertIn("<strong>-0.7%</strong>", table)
        metric = render_block({"type": "metrics", "items": [{"label": "达成", "value": "101.9%", "tone": "good", "pill": {"text": "东区第一", "tone": "good"}}]}, "b2", lambda block: "")
        self.assertIn('<div class="metric tone-good">', metric)
        self.assertIn('<span class="pill tone-good">东区第一</span>', metric)
        actions = render_block({"type": "actions", "items": [{"action": "复盘", "owner": "A", "due": None, "status": "blocked"}]}, "b3", lambda block: "")
        self.assertIn('<td data-label="状态"><span class="pill tone-bad">受阻</span></td>', actions)
        spark = render_block({"type": "table", "columns": ["站", "趋势"], "rows": [["a", {"sparkline": [1, 2, 3], "tone": "good"}]]}, "b4", lambda block: "")
        self.assertIn('<td class="cell-spark"><svg class="sparkline tone-good"', spark)
        with self.assertRaisesRegex(ValueError, "tone must be good, medium, or bad"):
            render_block({"type": "table", "columns": ["a"], "rows": [[{"text": "x", "tone": "warn"}]]}, "b5", lambda block: "")
        with self.assertRaisesRegex(ValueError, "highlight columns not found"):
            render_block({"type": "table", "columns": ["a"], "highlight": ["zzz"], "rows": [["x"]]}, "b6", lambda block: "")

    def test_pills_and_inline_runs(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        from render_blocks import render_block
        pills_block = render_block({"type": "pills", "items": ["存量保卫", {"text": "+1.68pp", "tone": "good"}, {"text": "VOC +25%", "tone": "bad"}]}, "p1", lambda b: "")
        self.assertIn('<span class="pill">存量保卫</span>', pills_block)
        self.assertIn('<span class="pill tone-good">+1.68pp</span>', pills_block)
        self.assertIn('<span class="pill tone-bad">VOC +25%</span>', pills_block)
        table = render_block({"type": "table", "columns": ["项", "结果", "说明"], "rows": [
            ["同比", {"text": "+23.95%", "tone": "good", "pill": True}, {"runs": ["覆盖 ", {"pill": "98/101"}, " 仓"]}],
            ["分类", {"pill": "重点仓"}, "正常"],
        ]}, "p2", lambda b: "")
        self.assertIn('<td><span class="pill tone-good">+23.95%</span></td>', table)
        self.assertIn('<td>覆盖 <span class="pill">98/101</span> 仓</td>', table)
        self.assertIn('<td><span class="pill">重点仓</span></td>', table)
        prose = render_block({"type": "prose", "text": [
            {"text": "利润改善", "strong": True},
            "来自",
            {"text": "费用侧", "accent": True},
            "，净利率 ",
            {"pill": "+1.68pp", "tone": "good"},
            "，",
            {"text": "VOC 上升", "tone": "bad", "strong": True},
        ]}, "p3", lambda b: "")
        self.assertIn("<strong>利润改善</strong>", prose)
        self.assertIn('<span class="em-accent">费用侧</span>', prose)
        self.assertIn('<span class="pill tone-good">+1.68pp</span>', prose)
        self.assertIn('<strong class="em-tone tone-bad">VOC 上升</strong>', prose)
        with self.assertRaisesRegex(ValueError, "tone must be good, medium, or bad"):
            render_block({"type": "prose", "text": [{"text": "bad", "tone": "warn"}]}, "p3b", lambda b: "")
        cards = render_block({"type": "cards", "items": [{"title": "策略", "text": "说明", "pills": ["存量保卫", {"text": "81 家", "tone": "bad"}]}]}, "p4", lambda b: "")
        self.assertIn('<div class="pill-row"><span class="pill">存量保卫</span><span class="pill tone-bad">81 家</span></div>', cards)
        with self.assertRaisesRegex(ValueError, "pill requires non-empty text"):
            render_block({"type": "pills", "items": [""]}, "p5", lambda b: "")
        spec = {
            "mode": "research",
            "title": "胶囊验证",
            "summary": ["核心结论 ", {"pill": "<script>1</script>", "tone": "good"}],
            "summary_pills": ["关键词", {"text": "+12%", "tone": "good"}],
            "theme": "ddmc",
            "blocks": [{"type": "prose", "text": "正文"}],
            "sources": [],
            "limitations": [],
        }
        source = self.out / "pills.json"
        source.write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
        output = self.out / "pills.html"
        result = subprocess.run([sys.executable, str(BUILD), str(source), "-o", str(output)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        html = output.read_text(encoding="utf-8")
        self.assertIn("&lt;script&gt;1&lt;/script&gt;", html)
        self.assertNotIn("<script>1</script>", html)
        self.assertIn('<span class="pill tone-good">+12%</span>', html)

    def test_diverging_bars_follow_metric_direction(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        from render_blocks import render_block
        from render_svg import signed_html, grouped_svg, donut_html
        items = [{"label": "上海北区", "value": 24.3}, {"label": "广东", "value": -17.65}]
        bars = signed_html(items, "%")
        self.assertIn('<span class="hbar-value tone-good">+24.3%</span>', bars)
        self.assertIn('<span class="hbar-value tone-bad">−17.65%</span>', bars)
        self.assertIn("--neg:42.07%", bars, "both sides share one scale: 17.65 / (17.65 + 24.3)")
        cost = signed_html([{"label": "单均成本", "value": -4.69}, {"label": "VOC", "value": 25.27}], "%", "down")
        self.assertIn('<span class="hbar-value tone-good">−4.69%</span>', cost)
        self.assertIn('<span class="hbar-value tone-bad">+25.27%</span>', cost)
        grouped = grouped_svg([{"label": "东一"}, {"label": "东二"}], [{"name": "净利", "values": [1, 2]}], "g", "万")
        self.assertIn('class="series-1"', grouped)
        with self.assertRaisesRegex(ValueError, "non-negative"):
            grouped_svg([{"label": "a"}], [{"name": "s", "values": [-1]}], "g2")
        donut = donut_html([{"label": "a", "value": 3}, {"label": "b", "value": 1}], "d", "万")
        # each part is a closed ring path (outer arc + inner arc), not a stroked circle
        self.assertIn('viewBox="0 0 240 240"', donut)
        self.assertEqual(donut.count(' A92,92 0 '), 2)
        self.assertEqual(donut.count(' A56,56 0 '), 2)
        self.assertEqual(donut.count(" Z\""), 2)
        self.assertIn("75.0%", donut)
        self.assertIn(">4万</text>", donut)
        block = render_block({"type": "diverging_bars", "good_when": "down", "items": [{"label": "c", "value": -1}], "unit": "%"}, "b7", lambda b: "")
        self.assertIn('class="hbar-fill tone-good"', block)
        with self.assertRaisesRegex(ValueError, "good_when must be up or down"):
            render_block({"type": "diverging_bars", "good_when": "sideways", "items": [{"label": "c", "value": 1}]}, "b8", lambda b: "")

    def test_build_is_deterministic(self) -> None:
        self.run_build("research.json", "one.html")
        self.run_build("research.json", "two.html")
        self.assertEqual((self.out / "one.html").read_bytes(), (self.out / "two.html").read_bytes())

    def test_all_themes_build(self) -> None:
        base = json.loads((FIXTURES / "discussion.json").read_text(encoding="utf-8"))
        for theme in ("editorial", "brief", "contrast", "ddmc"):
            with self.subTest(theme=theme):
                spec = dict(base)
                spec["theme"] = theme
                source = self.out / f"{theme}.json"
                source.write_text(json.dumps(spec), encoding="utf-8")
                output = self.out / f"{theme}.html"
                result = subprocess.run([sys.executable, str(BUILD), str(source), "-o", str(output)], capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f'data-theme="{theme}"', output.read_text(encoding="utf-8"))

    def test_local_mode_copies_image(self) -> None:
        self.run_build("document.json", "local.html", "--asset-mode", "local")
        html = (self.out / "local.html").read_text(encoding="utf-8")
        self.assertIn('src="assets/', html)
        self.assertTrue(list((self.out / "assets").glob("*.svg")))
        checked = subprocess.run([sys.executable, str(CHECK), str(self.out / "local.html")], capture_output=True)
        self.assertEqual(checked.returncode, 0, checked.stdout)

    def test_inline_budget_fails_without_upload(self) -> None:
        result = self.run_build("document.json", "small.html", "--max-inline-bytes", "100", expect=1)
        self.assertIn("inline image budget exceeded", result.stderr)
        self.assertFalse((self.out / "small.html").exists())

    def test_public_provider_requires_explicit_confirmation(self) -> None:
        result = self.run_build("document.json", "public.html", "--asset-mode", "share", "--image-provider", "catbox", expect=1)
        self.assertIn("explicit public-upload confirmation is required", result.stderr)
        self.assertFalse((self.out / "public.html").exists())

    def test_remote_image_requires_share_existing_url(self) -> None:
        spec = json.loads((FIXTURES / "document.json").read_text(encoding="utf-8"))
        for block in spec["blocks"]:
            if block.get("type") == "image":
                block["src"] = "https://images.example.com/poster.png"
        source = self.out / "remote.json"
        source.write_text(json.dumps(spec), encoding="utf-8")
        output = self.out / "remote.html"
        for args in (
            ("--asset-mode", "offline"),
            ("--asset-mode", "offline", "--image-provider", "existing-url"),
            ("--asset-mode", "local"),
            ("--asset-mode", "share", "--image-provider", "inline"),
        ):
            with self.subTest(args=args):
                failed = subprocess.run([sys.executable, str(BUILD), str(source), "-o", str(output), *args], capture_output=True, text=True)
                self.assertEqual(failed.returncode, 1)
        passed = subprocess.run([sys.executable, str(BUILD), str(source), "-o", str(output), "--asset-mode", "share", "--image-provider", "existing-url"], capture_output=True, text=True)
        self.assertEqual(passed.returncode, 0, passed.stderr)
        self.assertIn("https://images.example.com/poster.png", output.read_text(encoding="utf-8"))

    def test_source_text_is_escaped_everywhere(self) -> None:
        spec = {
            "mode": "document",
            "title": "<script>alert(1)</script>",
            "summary": "Safe <b>summary</b>",
            "description": "Description \" onmouseover=\"alert(2)",
            "blocks": [{"type": "prose", "text": "<img src=x onerror=alert(3)>"}],
            "sources": [],
            "limitations": [],
        }
        source = self.out / "injection.json"
        source.write_text(json.dumps(spec), encoding="utf-8")
        output = self.out / "injection.html"
        result = subprocess.run([sys.executable, str(BUILD), str(source), "-o", str(output)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        html = output.read_text(encoding="utf-8")
        self.assertNotIn("<script>alert(1)</script>", html)
        self.assertNotIn("<img src=x onerror=alert(3)>", html)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", html)
        self.assertIn("Description &quot; onmouseover=&quot;alert(2)", html)

    def test_missing_alt_is_rejected(self) -> None:
        spec = json.loads((FIXTURES / "document.json").read_text(encoding="utf-8"))
        for block in spec["blocks"]:
            if block.get("type") == "image":
                block["alt"] = ""
                block["src"] = str(FIXTURES / "poster.svg")
        source = self.out / "missing-alt.json"
        source.write_text(json.dumps(spec), encoding="utf-8")
        result = subprocess.run([sys.executable, str(BUILD), str(source), "-o", str(self.out / "bad.html")], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("meaningful alt text", result.stderr)

    def test_bar_chart_sorts_by_value_unless_input_order(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        from render_svg import bar_html, line_svg, nice_ticks
        items = [{"label": "a", "value": 2}, {"label": "b", "value": 9}, {"label": "c", "value": 5}]
        svg = bar_html(items)
        self.assertLess(svg.index(">b<"), svg.index(">c<"))
        self.assertLess(svg.index(">c<"), svg.index(">a<"))
        self.assertEqual([item["label"] for item in items], ["a", "b", "c"], "input list must not be mutated")
        ticks = nice_ticks(22.0, 105.0)
        self.assertEqual(ticks, [20, 40, 60, 80, 100, 120])
        self.assertEqual(nice_ticks(1403.0, 4372.0), [1000, 2000, 3000, 4000, 5000])
        chart = line_svg(["1", "2"], [{"name": "s", "values": [1515, 4260]}], "y")
        self.assertNotIn("e+0", chart)
        self.assertIn(">4,000<", chart)

    def test_chart_data_shape_is_validated(self) -> None:
        spec = json.loads((FIXTURES / "research.json").read_text(encoding="utf-8"))
        spec["blocks"][1]["series"][0]["values"] = [1]
        source = self.out / "bad-chart.json"
        source.write_text(json.dumps(spec), encoding="utf-8")
        result = subprocess.run([sys.executable, str(BUILD), str(source), "-o", str(self.out / "bad-chart.html")], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("one value per label", result.stderr)


if __name__ == "__main__":
    unittest.main()
