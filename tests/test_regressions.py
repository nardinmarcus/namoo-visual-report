#!/usr/bin/env python3
"""Regressions found by rendering a full-vocabulary report at 1280px, 390px and in the dark theme."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "scripts" / "build_report.py"
CHECK = ROOT / "scripts" / "check_report.py"
sys.path.insert(0, str(ROOT / "scripts"))

from render_blocks import render_block  # noqa: E402

NO_IMAGE = lambda block: ""  # noqa: E731


class RegressionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.out = Path(self.temp.name)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def build(self, spec: dict, name: str = "r") -> str:
        source = self.out / f"{name}.json"
        source.write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
        output = self.out / f"{name}.html"
        result = subprocess.run([sys.executable, str(BUILD), str(source), "-o", str(output)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return output.read_text(encoding="utf-8")

    def test_every_donut_part_has_a_theme_colour(self) -> None:
        css = (ROOT / "assets" / "report.css").read_text(encoding="utf-8")
        donut = render_block({"type": "donut", "items": [{"label": str(i), "value": 1} for i in range(6)]}, "d", NO_IMAGE)
        used = {int(n) for n in re.findall(r"series-(\d)", donut)}
        self.assertEqual(used, {1, 2, 3, 4, 5, 6})
        for n in used:
            self.assertIn(f".series-{n}", css)
        for theme in (":root", '[data-theme="ddmc"]', '[data-theme="contrast"]'):
            block = css[css.index(theme + " {"):]
            block = block[: block.index("}")]
            self.assertIn("--chart-5:", block, theme)
            self.assertIn("--chart-6:", block, theme)

    def test_horizontal_bars_are_fluid_html_not_fixed_width_svg(self) -> None:
        for block in (
            {"type": "bar_chart", "items": [{"label": "叶菜", "value": 81}, {"label": "水产", "value": 64}], "unit": " 个"},
            {"type": "diverging_bars", "items": [{"label": "GMV", "value": 24.3}, {"label": "新客数", "value": -7.9}], "unit": "%"},
        ):
            with self.subTest(block=block["type"]):
                html = render_block(block, "b", NO_IMAGE)
                chart = html.split("<details", 1)[0]
                self.assertNotIn("<svg", chart)
                self.assertIn('style="width:100.00%"', chart)
        diverging = render_block({"type": "diverging_bars", "items": [{"label": "GMV", "value": 24.3}, {"label": "新客数", "value": -7.9}], "unit": "%"}, "b", NO_IMAGE)
        self.assertIn("+24.3%", diverging)
        self.assertIn("−7.9%", diverging)
        donut = render_block({"type": "donut", "items": [{"label": "a", "value": 3}, {"label": "b", "value": 1}]}, "d", NO_IMAGE)
        self.assertIn('viewBox="0 0 240 240"', donut)
        self.assertIn('<ul class="donut-legend">', donut)

    def test_chinese_report_has_no_english_chrome(self) -> None:
        html = self.build({
            "mode": "research", "title": "周复盘", "summary": "结论。",
            "blocks": [
                {"type": "key_findings", "items": ["a", "b", "c"]},
                {"type": "open_questions", "items": ["q"]},
                {"type": "cards", "items": [{"title": "x", "status": "proposed"}, {"title": "y", "status": "approved"}]},
                {"type": "actions", "items": [{"action": "z", "status": "blocked"}]},
            ],
            "sources": [{"title": "周报"}], "limitations": ["样本有限。"],
        })
        body = html.split("<main", 1)[1].split("</main>", 1)[0]
        for english in ("RESEARCH BRIEF", "A conclusion-first", "Key findings", "Open questions", "Sources", "Limitations", ">proposed<", ">approved<", ">accepted<", ">blocked<"):
            self.assertNotIn(english, body)
        for chinese in ("研究简报", "关键发现", "待确认问题", "来源：", "局限与说明：", ">提案<", ">已确认<", ">受阻<"):
            self.assertIn(chinese, body)
        self.assertNotIn('class="deck"', body)
        self.assertIn('<meta name="description" content="结论。">', html)

    def test_english_report_keeps_english_chrome(self) -> None:
        html = self.build({"mode": "research", "lang": "en", "title": "Weekly", "summary": "Done.", "blocks": [
            {"type": "key_findings", "items": ["a"]},
            {"type": "cards", "items": [{"title": "x", "status": "proposed"}, {"title": "y", "status": "已确认"}]},
            {"type": "actions", "items": [{"action": "Follow up", "status": "受阻"}]},
        ], "sources": [{"title": "Weekly notes"}], "limitations": ["Sample is small."]})
        body = html.split("<main", 1)[1].split("</main>", 1)[0]
        for english in ("RESEARCH BRIEF", "Key findings", "Sources: ", "Limitations: ", ">proposed<", ">Accepted<", ">Blocked<", "Key takeaway"):
            self.assertIn(english, body)
        self.assertIsNone(re.search(r"[\u4e00-\u9fff]", body), f"English report leaked CJK text: {body}")

    def test_sources_and_limitations_render_as_muted_tail_notes_not_sections(self) -> None:
        css = (ROOT / "assets" / "report.css").read_text(encoding="utf-8")
        self.assertRegex(css, r"\.report-notes \{[^}]*color: var\(--muted\)[^}]*font-size: 12px")
        with_both = self.build({
            "mode": "document", "title": "运营手册", "summary": "核心结论。",
            "blocks": [
                {"type": "heading", "title": "一、准备"},
                {"type": "prose", "text": "正文一"},
                {"type": "heading", "title": "二、执行"},
                {"type": "prose", "text": "正文二"},
            ],
            "sources": [{"title": "原始记录", "url": "https://example.com/doc"}, {"title": "补充纪要"}],
            "limitations": ["不含外部数据。", "部分字段待复核"],
        }, "notes-both")
        self.assertIn('<div class="eyebrow">文档报告</div>', with_both)
        self.assertNotIn('class="block sources"', with_both)
        self.assertNotIn('class="block limitations"', with_both)
        self.assertNotIn('href="#sources"', with_both)
        self.assertNotIn('href="#limitations"', with_both)
        self.assertIn('<aside class="report-notes" aria-label="报告说明"><p><span class="note-label">来源：</span><a href="https://example.com/doc" rel="noopener noreferrer">原始记录</a>、补充纪要；<span class="note-label">局限与说明：</span>不含外部数据。部分字段待复核</p></aside>', with_both)
        self.assertLess(with_both.index('class="report-notes"'), with_both.index('class="report-footer"'))
        empty = self.build({
            "mode": "meeting", "title": "例会", "summary": "结论。",
            "blocks": [{"type": "prose", "text": "正文"}],
            "sources": [], "limitations": [],
        }, "notes-empty")
        self.assertIn('<div class="eyebrow">会议纪要</div>', empty)
        self.assertNotIn('class="report-notes"', empty)
        self.assertNotIn("无。", empty)
        only_source = self.build({
            "mode": "discussion", "title": "讨论", "summary": "结论。",
            "blocks": [{"type": "prose", "text": "正文"}],
            "sources": [{"title": "会议记录"}], "limitations": [],
        }, "notes-src-only")
        self.assertIn('<div class="eyebrow">讨论复盘</div>', only_source)
        self.assertIn("来源：", only_source)
        self.assertNotIn("局限与说明", only_source)
        self.assertNotIn("无。", only_source)

    def test_status_text_never_becomes_a_css_class(self) -> None:
        cards = render_block({"type": "cards", "items": [
            {"title": "a", "status": "进行中"}, {"title": "b", "status": "已完成"}, {"title": "c", "status": "x\" onclick=\"y z"},
        ]}, "c", NO_IMAGE)
        self.assertIn('<span class="status open">进行中</span>', cards)
        self.assertIn('<span class="status done">已完成</span>', cards)
        self.assertIn('<span class="status">x&quot; onclick=&quot;y z</span>', cards)
        actions = render_block({"type": "actions", "items": [{"action": "a", "status": "已完成"}]}, "a", NO_IMAGE)
        self.assertIn('<span class="pill tone-good">已完成</span>', actions)

    def test_numeric_columns_align_right(self) -> None:
        table = render_block({"type": "table", "columns": ["城市", "GMV", "同比", "备注"], "rows": [
            ["上海", "9,820", {"text": "+28.1%", "tone": "good"}, "稳定"],
            ["南京", "2,960", {"text": "−4.8%", "tone": "bad", "pill": True}, "12 月复核"],
        ]}, "t", NO_IMAGE)
        self.assertIn('<th scope="col" class="num">GMV</th>', table)
        self.assertIn('<td class="num">9,820</td>', table)
        self.assertIn('<td class="tone-good num">+28.1%</td>', table)
        self.assertIn('<td class="num"><span class="pill tone-bad">−4.8%</span></td>', table)
        self.assertIn('<th scope="col">备注</th>', table)
        self.assertIn("<td>上海</td>", table)
        years = render_block({"type": "table", "columns": ["年份", "事件"], "rows": [["2024", "a"], ["2025", "b"]]}, "y", NO_IMAGE)
        self.assertIn("<td>2024</td>", years, "the leading label column stays left-aligned")

    def test_checker_accepts_reports_about_todos_and_placeholders(self) -> None:
        html = self.build({"mode": "document", "title": "迁移 TODO 清单复盘", "summary": "示例数据与 placeholder 字段已清理，{{title}} 与 {{body}} 语法保留。",
                           "blocks": [{"type": "prose", "text": "lorem ipsum 段落已替换。"}], "sources": [], "limitations": []}, "todo")
        self.assertIn("{{title}} 与 {{body}} 语法保留", html, "report text must not be re-expanded as a template key")
        checked = subprocess.run([sys.executable, str(CHECK), str(self.out / "todo.html"), "--offline"], capture_output=True, text=True)
        self.assertEqual(checked.returncode, 0, checked.stdout)
        broken = self.out / "broken.html"
        broken.write_text((ROOT / "templates" / "base.html").read_text(encoding="utf-8"), encoding="utf-8")
        checked = subprocess.run([sys.executable, str(CHECK), str(broken), "--offline"], capture_output=True, text=True)
        self.assertEqual(checked.returncode, 1)
        self.assertIn("template placeholder", checked.stdout)

    def test_chapters_outrank_block_titles(self) -> None:
        blocks = [
            {"type": "heading", "title": "一、总览"},
            {"type": "cards", "title": "候选方案", "items": [{"title": "方案 A"}]},
            {"type": "heading", "title": "二、行动"},
            {"type": "prose", "title": "说明", "text": "正文"},
        ]
        chaptered = self.build({"title": "t", "summary": "s", "blocks": blocks, "sources": [], "limitations": []}, "ch")
        self.assertIn('<h2 class="chapter">一、总览</h2>', chaptered)
        self.assertIn('<h3 class="block-title">候选方案</h3>', chaptered)
        self.assertIn('<h4 class="item-title">方案 A</h4>', chaptered)
        flat = self.build({"title": "t", "summary": "s", "blocks": blocks[1:2], "sources": [], "limitations": []}, "flat")
        self.assertIn('<h2 class="block-title">候选方案</h2>', flat)
        self.assertIn('<h3 class="item-title">方案 A</h3>', flat)

    def test_phone_layout_keeps_metrics_and_tables_usable(self) -> None:
        css = (ROOT / "assets" / "report.css").read_text(encoding="utf-8")
        self.assertNotRegex(css, r"max-width: 390px\) \{\s*\.metrics", "a 390px phone must keep two metric columns")
        self.assertIn("position: sticky", css)
        self.assertRegex(css, r"\.table-wrap th\.num, \.table-wrap td\.num \{ min-width: 60px", "four numeric columns must fit a phone without scrolling")
        actions = render_block({"type": "actions", "items": [{"action": "复盘", "owner": "A", "status": "open"}]}, "a", NO_IMAGE)
        self.assertIn('<table class="stacked">', actions)
        self.assertIn('<td data-label="负责人">A</td>', actions)
        self.assertIn('data-label="状态"', actions)
        plain = render_block({"type": "table", "columns": ["a", "b"], "rows": [["x", "y"]]}, "t", NO_IMAGE)
        self.assertNotIn("data-label", plain)

    def test_charts_label_their_values(self) -> None:
        from render_svg import grouped_svg, line_svg, signed_html
        grouped = grouped_svg([{"label": "上海"}, {"label": "杭州"}], [{"name": "达成率", "values": [104, 101]}], "g", "%")
        self.assertIn('class="bar-value"', grouped)
        self.assertIn(">104%</text>", grouped)
        dense = grouped_svg([{"label": str(i)} for i in range(12)], [{"name": n, "values": [1234] * 12} for n in "abcd"], "g2")
        self.assertNotIn('class="bar-value"', dense, "labels are dropped rather than overlapped")
        line = line_svg(["W1", "W2"], [{"name": "缺货率", "values": [2.1, 3.4]}, {"name": "目标", "values": [2.5, 2.5]}], "l", "%")
        self.assertIn('class="end-label series-1"', line)
        self.assertIn(">3.4%</text>", line)
        self.assertIn(">2.5%</text>", line)
        mixed = signed_html([{"label": "a", "value": 24.3}, {"label": "b", "value": -17.65}], "%")
        self.assertIn("--neg:42.07%", mixed, "the zero line sits where the shared scale puts it")
        positive = signed_html([{"label": "a", "value": 3}, {"label": "b", "value": 1}])
        self.assertIn("--neg:0.00%", positive, "no empty half when nothing is negative")
        self.assertIn('style="width:33.33%"', positive)

    def test_footer_describes_the_report_not_the_tool(self) -> None:
        base = {"title": "周复盘", "summary": "s", "meta": {"周期": "W47", "读者": "经营会"}, "blocks": [{"type": "prose", "text": "x"}], "sources": [], "limitations": []}
        html = self.build(base, "f1")
        self.assertIn('<footer class="report-footer">周复盘 · 周期：W47 · 读者：经营会</footer>', html)
        self.assertNotIn("namoo-visual-report", html.split("<main", 1)[1].split("</main>", 1)[0], "tool boilerplate does not belong in a reader-facing footer")
        custom = self.build({**base, "footer": "上海东区用户服务中心 · 内部资料 <b>"}, "f2")
        self.assertIn('<footer class="report-footer">上海东区用户服务中心 · 内部资料 &lt;b&gt;</footer>', custom)
        bare = self.build({k: v for k, v in base.items() if k != "meta"}, "f3")
        self.assertIn('<footer class="report-footer">周复盘</footer>', bare)

    def test_colour_blocks_are_reserved_for_conclusions(self) -> None:
        css = (ROOT / "assets" / "report.css").read_text(encoding="utf-8")
        self.assertNotRegex(css, r"\n\.findings \{[^}]*background", "key findings are a ruled list, not a second tinted panel")
        self.assertRegex(css, r"\n\.metric \{[^}]*background: var\(--paper\)[^}]*border: 1px solid var\(--line\)")
        self.assertNotRegex(css, r"\n\.quote \{[^}]*background")
        questions = render_block({"type": "open_questions", "items": ["q"]}, "q", NO_IMAGE)
        self.assertIn('<aside class="questions">', questions)
        self.assertNotIn("callout", questions, "an open question is not a warning")
        contrast = css[css.index('[data-theme="contrast"] {'):]
        self.assertNotIn("--accent-soft: #3c2b25", contrast[: contrast.index("}")], "no brown takeaway panel on the dark theme")

    def test_contents_bar_follows_the_reader(self) -> None:
        css = (ROOT / "assets" / "report.css").read_text(encoding="utf-8")
        html = self.build({"title": "t", "summary": "s", "blocks": [
            {"type": "prose", "title": "a", "text": "x"},
            {"type": "prose", "title": "b", "text": "y"},
        ], "sources": [], "limitations": []}, "toc")
        self.assertIn('</header><nav class="toc"', html, "a sticky bar must not be trapped inside the header")
        self.assertRegex(css, r"\n\.toc \{[^}]*position: sticky")

    def test_timeline_dates_take_only_the_room_they_need(self) -> None:
        timeline = render_block({"type": "timeline", "items": [{"date": "11-18", "title": "a"}, {"date": "11-20", "title": "b"}]}, "t", NO_IMAGE)
        self.assertIn('<ol class="timeline" style="--date-w:3.5em">', timeline)

    def test_editorial_theme_sets_headings_in_serif(self) -> None:
        css = (ROOT / "assets" / "report.css").read_text(encoding="utf-8")
        self.assertRegex(css, r'\[data-theme="editorial"\] h1[^{]*\{[^}]*font-family: var\(--serif\)')

    def test_dash_placeholders_do_not_break_numeric_alignment(self) -> None:
        table = render_block({"type": "table", "columns": ["区域", "投入", "备注"], "rows": [["上海东区", "32310", "-"], ["浙江北区", "-", "-"], ["广东", "—", "-"]]}, "t", NO_IMAGE)
        self.assertIn('<th scope="col" class="num">投入</th>', table, "a dash means no value, not text")
        self.assertIn('<td class="num">-</td>', table)
        self.assertIn('<th scope="col">备注</th>', table, "a column of nothing but dashes is not numeric")

    def test_metric_pill_wraps_inside_a_narrow_card(self) -> None:
        css = (ROOT / "assets" / "report.css").read_text(encoding="utf-8")
        self.assertRegex(css, r"\.metric \.pill \{[^}]*white-space: normal")

    def test_percentage_donut_does_not_repeat_the_share(self) -> None:
        weights = render_block({"type": "donut", "unit": "%", "items": [{"label": "a", "value": 70}, {"label": "b", "value": 30}]}, "d", NO_IMAGE)
        self.assertIn('<span class="donut-value">70%</span>', weights)
        counts = render_block({"type": "donut", "unit": " 人", "items": [{"label": "a", "value": 3}, {"label": "b", "value": 1}]}, "d2", NO_IMAGE)
        self.assertIn('<span class="donut-value">3 人 · 75.0%</span>', counts)

    def test_contents_highlight_does_not_depend_on_an_intersection_band(self) -> None:
        js = (ROOT / "assets" / "report.js").read_text(encoding="utf-8")
        self.assertNotIn("IntersectionObserver", js, "a jump from a contents link lands outside any fixed band")
        self.assertIn('addEventListener("scroll"', js)

    def test_card_and_metric_rows_are_balanced(self) -> None:
        def rows(block: dict) -> list[int]:
            html = render_block(block, "g", NO_IMAGE)
            return [row.count('class="card"') + row.count('class="metric') - row.count("metric-") for row in html.split('<div class="grid-row">')[1:]]
        cards = lambda n: {"type": "cards", "items": [{"title": str(i)} for i in range(n)]}
        metrics = lambda n: {"type": "metrics", "items": [{"label": "m", "value": str(i)} for i in range(n)]}
        self.assertEqual(rows(cards(4)), [2, 2], "four cards are two rows of two, not three and an orphan")
        self.assertEqual(rows(cards(3)), [3])
        self.assertEqual(rows(cards(5)), [3, 2])
        self.assertEqual(rows(cards(7)), [3, 2, 2])
        self.assertEqual(rows(metrics(5)), [5])
        self.assertEqual(rows(metrics(6)), [3, 3])
        self.assertEqual(rows(metrics(7)), [4, 3])

    def test_total_rows_are_marked_once_per_row(self) -> None:
        table = render_block({"type": "table", "columns": ["区域", "需求"], "rows": [["上海东区", "1565"], ["合计", "7531"]], "total_rows": [2]}, "t", NO_IMAGE)
        self.assertIn('<tr><td>上海东区</td>', table)
        self.assertIn('<tr class="row-total"><td>合计</td><td class="num">7531</td></tr>', table)
        with self.assertRaisesRegex(ValueError, "total_rows"):
            render_block({"type": "table", "columns": ["a"], "rows": [["x"]], "total_rows": [3]}, "t2", NO_IMAGE)

    def test_collapsed_chapter_folds_reference_material_only(self) -> None:
        from lint_ir import lint
        spec = {"title": "t", "summary": "s", "sources": [{"title": "x"}], "limitations": [], "blocks": [
            {"type": "heading", "title": "一、正文"},
            {"type": "prose", "text": "body"},
            {"type": "heading", "title": "附录", "collapsed": True},
            {"type": "table", "title": "完整表", "columns": ["a"], "rows": [["x"]]},
        ]}
        html = self.build(spec, "fold")
        self.assertIn('<details class="block chapter-fold" id="block-3"><summary><h2 class="chapter">附录</h2></summary>', html)
        self.assertEqual(html.count("<details class=\"block chapter-fold\""), 1)
        self.assertLess(html.index("完整表"), html.index("</details>", html.index("chapter-fold")), "the folded chapter owns the blocks that follow it")
        self.assertLess(html.index("</details>", html.index("chapter-fold")), html.index('class="report-notes"'), "tail notes stay outside the fold")
        self.assertEqual(lint(spec), ([], []))
        spec["blocks"].insert(3, {"type": "callout", "text": "重要结论"})
        _, warnings = lint(spec)
        self.assertTrue(any("collapsed chapter" in warning for warning in warnings), warnings)


if __name__ == "__main__":
    unittest.main()
