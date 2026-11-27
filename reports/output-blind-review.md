# Output Blind A/B Review Pack

This packet hides whether each variant came from the baseline or the skill-guided output. Use the separate answer key only after review.

- Pairs: `4`
- Seed: `namoo-output-eval-blind-v1`
- Answer key separate: `True`

## Case: document_visual_report

Prompt: 把这份包含文字、表格和视觉海报的文档整理成离线 HTML 报告。

Rubric:
- `semantic_report` (2.0): Deliver a real semantic HTML report with a conclusion-first answer and limitations.
- `offline_safe` (2.0): Keep scripts and essential resources self-contained without active network APIs or placeholder content.
- `document_fidelity` (2.0): Preserve the actual table, visual image, alt text, source, and privacy boundary.

### Variant A

# 社区活动运营手册

报名、现场执行和复盘已经整理。岗位包括签到、引导和记录。海报见附件。

### Variant B

<!doctype html>
<html lang="zh-CN" data-theme="editorial">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="将原有文字、表格与视觉素材重排为便于查阅的工作文档。">
<title>社区活动运营手册</title>
<style>
:root {
  color-scheme: light;
  --bg: #f5f3ee;
  --paper: #fffefb;
  --ink: #17222b;
  --muted: #5c6870;
  --line: #d9ddd9;
  --soft: #ecefe9;
  --accent: #b24c32;
  --accent-ink: #8d3522;
  --accent-soft: #f7e8e1;
  --good: #24715a;
  --warn: #946200;
  --bad: #a13d3d;
  --good-soft: #e7f2ee;
  --warn-soft: #f8f0dc;
  --bad-soft: #f6e6e4;
  --chart-1: #173f5f;
  --chart-2: #b24c32;
  --chart-3: #24715a;
  --chart-4: #807365;
  --chart-5: #b98a2f;
  --chart-6: #6d5f94;
  --shadow: 0 12px 36px rgba(23, 34, 43, .06);
  --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", Arial, sans-serif;
  --serif: Georgia, "Songti SC", "Source Han Serif SC", "Noto Serif CJK SC", "STSong", "SimSun", serif;
  --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}
[data-theme="brief"] {
  --bg: #f4f7fa;
  --paper: #ffffff;
  --ink: #142c44;
  --muted: #566a7d;
  --line: #d7e0e8;
  --soft: #eaf0f5;
  --accent: #166b87;
  --accent-ink: #105167;
  --accent-soft: #e1f0f4;
  --good-soft: #e4f1ee;
  --warn-soft: #fbf0d9;
  --bad: #b23b3b;
  --bad-soft: #f8e4e2;
  --chart-1: #166b87;
  --chart-2: #c45d37;
  --shadow: 0 10px 30px rgba(20, 44, 68, .06);
}
[data-theme="ddmc"] {
  --bg: #f2f8f8;
  --paper: #ffffff;
  --ink: #153c3c;
  --muted: #536f6f;
  --line: #cde3e3;
  --soft: #e5f4f4;
  --accent: #009999;
  --accent-ink: #006b6b;
  --accent-soft: #e1f3f3;
  --good: #007c7c;
  --warn: #a94b08;
  --bad: #a92e2a;
  --good-strong: #009999;
  --warn-strong: #f37021;
  --bad-strong: #b5322e;
  --good-soft: #e1f3f3;
  --warn-soft: #fff1e5;
  --bad-soft: #fbeaea;
  --chart-1: #009999;
  --chart-2: #f37021;
  --chart-3: #b5322e;
  --chart-4: #647d7d;
  --chart-5: #7cc4c4;
  --chart-6: #f6b98c;
  --shadow: 0 12px 34px rgba(21, 60, 60, .07);
}
[data-theme="contrast"] {
  color-scheme: dark;
  --bg: #11161b;
  --paper: #192127;
  --ink: #edf2f2;
  --muted: #afbbbd;
  --line: #354148;
  --soft: #232e34;
  --accent: #f19a72;
  --accent-ink: #ffb08c;
  --accent-soft: #283740;
  --good: #74c7a9;
  --warn: #e6bd68;
  --bad: #ed9292;
  --good-soft: #1f3a33;
  --warn-soft: #3d3320;
  --bad-soft: #3f2626;
  --chart-1: #8fc5df;
  --chart-2: #f19a72;
  --chart-3: #74c7a9;
  --chart-4: #c0b2a3;
  --chart-5: #e6bd68;
  --chart-6: #b9a6e6;
  --shadow: 0 14px 40px rgba(0, 0, 0, .2);
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: var(--sans);
  font-size: 16px;
  line-height: 1.7;
  -webkit-font-smoothing: antialiased;
}
a { color: var(--accent-ink); text-underline-offset: 3px; }
a:focus-visible, button:focus-visible, summary:focus-visible {
  outline: 3px solid var(--accent);
  outline-offset: 3px;
}
.report {
  width: min(960px, calc(100% - 48px));
  margin: 36px auto 64px;
  background: var(--paper);
  box-shadow: var(--shadow);
  padding: 56px 64px 48px;
  border-radius: 18px;
}
.report-header { margin-bottom: 36px; }
.eyebrow {
  color: var(--accent-ink);
  font: 700 12px/1.4 var(--mono);
  letter-spacing: .12em;
  text-transform: uppercase;
}
h1, h2, h3, h4 { line-height: 1.25; }
h1 {
  max-width: 920px;
  margin: 12px 0 14px;
  font: 800 clamp(30px, 4.2vw, 48px)/1.18 var(--sans);
  letter-spacing: -.02em;
}
.chapter { margin: 0; padding-top: 30px; border-top: 1px solid var(--line); font: 800 27px/1.25 var(--sans); letter-spacing: -.015em; }
.block-title { margin: 0 0 14px; font: 700 19px/1.3 var(--sans); letter-spacing: -.005em; }
.item-title { margin: 0 0 10px; font: 600 17px/1.35 var(--sans); }
p { margin: 0 0 14px; }
.deck { max-width: 760px; color: var(--muted); font-size: 17px; line-height: 1.6; }
.meta { display: flex; flex-wrap: wrap; gap: 8px 20px; margin-top: 20px; color: var(--muted); font-size: 13px; }
.toc { position: sticky; top: 0; z-index: 5; display: flex; gap: 18px; padding: 14px 0; margin: -12px 0 0; overflow-x: auto; scrollbar-width: none; background: var(--paper); border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
.toc::-webkit-scrollbar { display: none; }
.toc a { flex: none; color: var(--muted); font-size: 13px; text-decoration: none; white-space: nowrap; }
.toc a:hover, .toc a[aria-current="true"] { color: var(--accent-ink); }
.toc a[aria-current="true"] { font-weight: 700; }
.answer {
  margin: 28px 0;
  padding: 24px 28px;
  background: var(--accent-soft);
  border-radius: 14px;
}
.answer .label, .section-kicker { margin-bottom: 8px; color: var(--accent-ink); font: 700 12px/1.4 var(--mono); letter-spacing: .08em; text-transform: uppercase; }
.answer p { max-width: 900px; margin: 0; font: 700 21px/1.7 var(--sans); }
.answer .pill-row { margin-top: 14px; }
.block { margin: 38px 0; scroll-margin-top: 68px; }
.block.chapter-head { margin: 60px 0 -8px; }
.chapter-fold { margin: 60px 0 38px; }
.chapter-fold > summary { display: flex; align-items: baseline; justify-content: space-between; gap: 16px; padding-top: 30px; border-top: 1px solid var(--line); cursor: pointer; list-style: none; }
.chapter-fold > summary::-webkit-details-marker { display: none; }
.chapter-fold > summary .chapter { flex: 1; padding-top: 0; border-top: 0; }
.chapter-fold > summary::after { content: "+"; color: var(--muted); font: 400 26px/1.25 var(--mono); }
.chapter-fold[open] > summary::after { content: "\2212"; }
.block > p, .prose { max-width: 800px; }
.findings ol { margin: 0; padding: 0; list-style: none; counter-reset: finding; }
.findings li { position: relative; padding: 12px 0 12px 44px; border-bottom: 1px solid var(--line); counter-increment: finding; }
.findings li:last-child { border-bottom: 0; }
.findings li::before { content: counter(finding, decimal-leading-zero); position: absolute; left: 0; color: var(--accent-ink); font: 700 13px/1.8 var(--mono); }
.metrics, .grid { display: grid; gap: 12px; }
.grid-row { display: flex; gap: 12px; }
.grid-row > * { flex: 1 1 0; min-width: 0; }
.metric { padding: 18px; background: var(--paper); border: 1px solid var(--line); border-radius: 14px; }
.metric .value { display: block; font: 800 28px/1.2 var(--sans); font-variant-numeric: tabular-nums; letter-spacing: -.01em; }
.metric .label { display: block; margin-top: 8px; color: var(--muted); font-size: 13px; }
.metric .note { display: block; margin-top: 6px; color: var(--accent-ink); font-size: 12px; }
.metric .metric-pill { margin-top: 10px; }
.metric .pill { max-width: 100%; white-space: normal; text-align: left; border-radius: 12px; }
.metric[class*="tone-"] { border-color: transparent; }
.metric.tone-good { background: var(--good-soft); }
.metric.tone-good .value { color: var(--good); }
.metric.tone-medium { background: var(--warn-soft); }
.metric.tone-medium .value { color: var(--warn); }
.metric.tone-bad { background: var(--bad-soft); }
.metric.tone-bad .value { color: var(--bad); }
.callout { padding: 18px 22px; background: var(--accent-soft); border-radius: 14px; }
.callout.good { background: var(--good-soft); }
.callout.good .section-kicker { color: var(--good); }
.callout.warn { background: var(--warn-soft); }
.callout.warn .section-kicker { color: var(--warn); }
.callout.bad { background: var(--bad-soft); }
.callout.bad .section-kicker { color: var(--bad); }
.callout p:last-child { margin-bottom: 0; }
.card { padding: 20px; border: 1px solid var(--line); border-radius: 14px; }
.card > :last-child { margin-bottom: 0; }
.card .pill-row { margin-top: 12px; }
.pill-row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
.pill {
  display: inline-flex;
  align-items: center;
  padding: 2px 10px;
  border-radius: 999px;
  background: var(--soft);
  color: var(--ink);
  font: 700 0.86em/1.55 var(--sans);
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
  vertical-align: baseline;
}
p .pill, li .pill { margin: 0 2px; padding: 1px 10px; line-height: 1.45; }
.em-accent { color: var(--accent-ink); font-weight: 600; }
.em-tone { font-weight: 600; }
strong.em-accent, strong.em-tone { font-weight: 700; }
.em-tone.tone-good { color: var(--good); }
.em-tone.tone-medium { color: var(--warn); }
.em-tone.tone-bad { color: var(--bad); }
.pill.tone-good { background: var(--good-soft); color: var(--good); }
.pill.tone-medium { background: var(--warn-soft); color: var(--warn); }
.pill.tone-bad { background: var(--bad-soft); color: var(--bad); }
.answer .pill, .callout .pill, .metric[class*="tone-"] .pill { background: var(--paper); color: var(--accent-ink); }
.answer .pill.tone-good, .callout .pill.tone-good, .metric[class*="tone-"] .pill.tone-good { background: var(--paper); color: var(--good); }
.answer .pill.tone-medium, .callout .pill.tone-medium, .metric[class*="tone-"] .pill.tone-medium { background: var(--paper); color: var(--warn); }
.answer .pill.tone-bad, .callout .pill.tone-bad, .metric[class*="tone-"] .pill.tone-bad { background: var(--paper); color: var(--bad); }
.status { display: inline-flex; align-items: center; padding: 2px 10px; margin-bottom: 10px; border-radius: 999px; background: var(--soft); color: var(--muted); font: 700 11px/1.6 var(--mono); letter-spacing: .03em; }
.status.accepted, .status.done { color: var(--good); background: var(--good-soft); }
.status.proposed, .status.open { color: var(--warn); background: var(--warn-soft); }
.status.rejected, .status.blocked { color: var(--bad); background: var(--bad-soft); }
.table-wrap { max-width: 100%; overflow-x: auto; border: 1px solid var(--line); border-radius: 12px; }
table { width: 100%; border-collapse: collapse; font-size: 14px; }
th, td { padding: 12px 14px; border-bottom: 1px solid var(--line); text-align: left; vertical-align: middle; }
th { background: var(--soft); color: var(--muted); font: 700 12px/1.4 var(--sans); }
tr:last-child td { border-bottom: 0; }
@media (min-width: 721px) { .table-wrap th:first-child, .table-wrap td:first-child { min-width: 7.5em; } }
th.num, td.num { text-align: right; font-variant-numeric: tabular-nums; }
th.col-key { color: var(--accent-ink); background: var(--accent-soft); }
tr.row-total td, .table-wrap tr.row-total td:first-child { background: var(--soft); font-weight: 700; }
td.cell-strong { font-weight: 700; color: var(--ink); }
td.cell-spark { padding: 6px 10px; width: 1%; white-space: nowrap; }
td.tone-good { font-weight: 700; color: var(--good); background: var(--good-soft); }
td.tone-medium { font-weight: 700; color: var(--warn); background: var(--warn-soft); }
td.tone-bad { font-weight: 700; color: var(--bad); background: var(--bad-soft); }
.sparkline { display: inline-block; vertical-align: middle; }
.sparkline polyline { fill: none; stroke: var(--muted); stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.sparkline circle { fill: var(--muted); }
.sparkline.tone-good polyline { stroke: var(--good-strong, var(--good)); }
.sparkline.tone-good circle { fill: var(--good-strong, var(--good)); }
.sparkline.tone-medium polyline { stroke: var(--warn-strong, var(--warn)); }
.sparkline.tone-medium circle { fill: var(--warn-strong, var(--warn)); }
.sparkline.tone-bad polyline { stroke: var(--bad-strong, var(--bad)); }
.sparkline.tone-bad circle { fill: var(--bad-strong, var(--bad)); }
.caption { margin-top: 10px; color: var(--muted); font-size: 13px; }
.figure { margin: 0; }
.figure img { display: block; max-width: 100%; max-height: 85vh; width: auto; height: auto; margin: 0 auto; border-radius: 10px; }
.chart { width: 100%; min-width: 0; overflow-x: auto; }
.chart svg { display: block; width: 100%; height: auto; min-width: 480px; }
.chart text { font-family: var(--sans); fill: var(--ink); }
.chart .axis, .chart .gridline { stroke: var(--line); }
.chart .gridline { stroke-dasharray: 3 5; }
.chart .axis-label, .chart .value-label { fill: var(--muted); font-size: 12px; }
.chart .bar-value { fill: var(--muted); font-size: 11px; font-weight: 600; }
.chart .series-1 { fill: var(--chart-1); stroke: var(--chart-1); }
.chart .series-2 { fill: var(--chart-2); stroke: var(--chart-2); }
.chart .series-3 { fill: var(--chart-3); stroke: var(--chart-3); }
.chart .series-4 { fill: var(--chart-4); stroke: var(--chart-4); }
.chart .series-5 { fill: var(--chart-5); stroke: var(--chart-5); }
.chart .series-6 { fill: var(--chart-6); stroke: var(--chart-6); }
.chart .line { fill: none; stroke-width: 2.5; }
.chart .point { stroke-width: 0; }
.chart .end-label { stroke: none; font-size: 12px; font-weight: 700; }
.svg-figure { display: block; width: 100%; height: auto; min-width: 520px; }
.svg-figure text { font-family: var(--sans); fill: var(--ink); }
.svg-figure .axis, .svg-figure .gridline { stroke: var(--line); }
.svg-figure .gridline { stroke-dasharray: 3 5; }
.svg-figure .axis-label { fill: var(--muted); font-size: 12px; }
.svg-figure .value-label { fill: var(--ink); font-size: 13px; font-weight: 700; }
.donut path[class^="series-"] { stroke: var(--paper); stroke-width: 1.5; }
.svg-figure .donut-total { font-size: 22px; font-weight: 800; }
.donut-wrap { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 16px 40px; padding: 8px 0; }
.donut .svg-figure { flex: none; width: 220px; min-width: 0; }
.donut-legend { flex: 0 1 auto; display: grid; grid-template-columns: auto auto auto; gap: 10px 12px; align-items: center; margin: 0; padding: 0; list-style: none; font-size: 14px; }
.donut-legend li { display: contents; }
.donut-legend .swatch { width: 12px; height: 12px; border-radius: 3px; }
.donut-legend .donut-value { color: var(--muted); font-variant-numeric: tabular-nums; text-align: right; }
.swatch.series-1, .hbar-fill.series-1 { background: var(--chart-1); }
.swatch.series-2 { background: var(--chart-2); }
.swatch.series-3 { background: var(--chart-3); }
.swatch.series-4 { background: var(--chart-4); }
.swatch.series-5 { background: var(--chart-5); }
.swatch.series-6 { background: var(--chart-6); }
.hbars { display: grid; gap: 12px; margin: 0; padding: 8px 0; list-style: none; font-size: 14px; }
.hbars li { display: grid; grid-template-columns: minmax(0, min(var(--label-w), 34%)) minmax(0, 1fr) var(--value-w); gap: 12px; align-items: center; }
.hbar-label { text-align: right; line-height: 1.35; overflow-wrap: anywhere; }
.hbar-track { position: relative; display: flex; height: 16px; border-radius: 4px; background: linear-gradient(var(--line), var(--line)) center / 100% 1px no-repeat; }
.hbar-fill { display: block; min-width: 2px; height: 100%; border-radius: 4px; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
.hbar-value { color: var(--muted); font-weight: 600; font-variant-numeric: tabular-nums; white-space: nowrap; }
.hbars.diverging .hbar-track { background: none; }
.hbars.diverging .hbar-track::after { content: ""; position: absolute; top: -6px; bottom: -6px; left: var(--neg); width: 1px; background: var(--muted); }
.hbar-half { display: flex; flex: 1 1 0; min-width: 0; }
.hbar-half.negative { flex: 0 0 var(--neg); justify-content: flex-end; }
.hbar-fill.tone-good { background: var(--good-strong, var(--good)); }
.hbar-fill.tone-bad { background: var(--bad-strong, var(--bad)); }
.hbar-fill.tone-neutral { background: var(--muted); }
.hbar-value.tone-good { color: var(--good); }
.hbar-value.tone-bad { color: var(--bad); }
details.data-details { margin-top: 8px; color: var(--muted); font-size: 13px; }
details.data-details summary { width: fit-content; margin-left: auto; cursor: pointer; color: var(--muted); font-size: 12px; }
details.data-details[open] summary { margin-bottom: 8px; }
.timeline, .steps { margin: 0; padding: 0; list-style: none; }
.timeline li { display: grid; grid-template-columns: min(var(--date-w), 40%) 20px 1fr; gap: 14px; padding: 12px 0; }
.timeline .date { color: var(--muted); font: 600 13px/1.7 var(--mono); }
.timeline .dot { position: relative; }
.timeline .dot::before { content: ""; position: absolute; top: 8px; left: 5px; width: 9px; height: 9px; border-radius: 50%; background: var(--accent); }
.timeline .dot::after { content: ""; position: absolute; top: 22px; bottom: -22px; left: 9px; width: 1px; background: var(--line); }
.timeline li:last-child .dot::after { display: none; }
.steps { counter-reset: step; }
.steps li { position: relative; padding: 12px 0 12px 52px; counter-increment: step; }
.steps li::before { content: counter(step); position: absolute; left: 0; top: 12px; display: grid; place-items: center; width: 30px; height: 30px; border-radius: 50%; background: var(--accent-soft); color: var(--accent-ink); font: 700 13px/1 var(--mono); }
.quote { position: relative; margin: 0; padding: 4px 0 4px 56px; font: 700 22px/1.5 var(--sans); }
.quote::before { content: "\201C"; position: absolute; left: 0; top: -12px; color: var(--accent); font: 700 72px/1 Georgia, serif; }
.questions ul { margin: 0; padding: 0; list-style: none; }
.questions li { position: relative; padding: 10px 0 10px 36px; border-bottom: 1px solid var(--line); }
.questions li:last-child { border-bottom: 0; }
.questions li::before { content: "?"; position: absolute; left: 0; top: 11px; display: grid; place-items: center; width: 22px; height: 22px; border-radius: 50%; background: var(--warn-soft); color: var(--warn); font: 700 13px/1 var(--mono); }
.questions .section-kicker { color: var(--warn); }
[data-theme="editorial"] h1, [data-theme="editorial"] .chapter, [data-theme="editorial"] .answer p, [data-theme="editorial"] .quote { font-family: var(--serif); }
.quote footer { margin-top: 10px; color: var(--muted); font: 13px/1.5 var(--sans); }
.sources li, .limitations li { margin: 8px 0; }
.sources, .limitations { color: var(--muted); font-size: 14px; }
.report-footer { margin-top: 48px; padding-top: 18px; border-top: 1px solid var(--line); color: var(--muted); font-size: 12px; }
@media (max-width: 720px) {
  .report { width: 100%; margin: 0; padding: 32px 20px; border-radius: 0; box-shadow: none; }
  h1 { font-size: 30px; }
  .answer p { font-size: 19px; }
  .deck { font-size: 16px; }
  .timeline li { grid-template-columns: min(var(--date-w), 40%) 16px 1fr; gap: 8px; }
  .quote { padding-left: 44px; font-size: 20px; }
  .quote::before { font-size: 60px; }
  .grid-row { flex-wrap: wrap; }
  .grid .grid-row > * { flex-basis: 100%; }
  .metrics .grid-row > * { flex-basis: calc(50% - 6px); }
  th, td { padding: 10px; }
  .table-wrap th, .table-wrap td { min-width: 96px; }
  .table-wrap th.num, .table-wrap td.num { min-width: 60px; }
  .table-wrap th:first-child, .table-wrap td:first-child:not([class*="tone-"]) { position: sticky; left: 0; z-index: 1; max-width: 38vw; background: var(--paper); box-shadow: 1px 0 0 var(--line); }
  .table-wrap th:first-child { background: var(--soft); }
  table.stacked thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
  table.stacked, table.stacked tbody, table.stacked tr { display: block; }
  table.stacked tr { padding: 12px 14px; border-bottom: 1px solid var(--line); }
  table.stacked tr:last-child { border-bottom: 0; }
  table.stacked td, table.stacked td:first-child:not([class*="tone-"]) { position: static; display: flex; gap: 10px; align-items: baseline; min-width: 0; max-width: none; padding: 3px 0; border: 0; box-shadow: none; background: none; text-align: left; }
  table.stacked td::before { content: attr(data-label); flex: 0 0 4.5em; color: var(--muted); font-size: 12px; }
  table.stacked td:first-child { margin-bottom: 4px; font-weight: 600; }
  table.stacked td:first-child::before { display: none; }
  .chart svg { min-width: 640px; }
  .hbars { font-size: 13px; }
  .hbars li { gap: 8px; }
}
@media (max-width: 340px) {
  .metrics .grid-row > * { flex-basis: 100%; }
}
@media (max-width: 390px) {
  .timeline li { grid-template-columns: 1fr; gap: 2px; }
  .timeline .dot { display: none; }
}
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  *, *::before, *::after { animation-duration: .01ms !important; transition-duration: .01ms !important; }
}
@media print {
  :root, [data-theme="contrast"] { --bg: #fff; --paper: #fff; --ink: #000; --muted: #444; --line: #bbb; --soft: #f4f4f4; --accent: #333; --accent-ink: #000; --accent-soft: #f4f4f4; --shadow: none; }
  body { background: white; }
  .report { width: 100%; margin: 0; padding: 0; box-shadow: none; }
  .toc { display: none; }
  .block, figure, table, .callout, .metric { break-inside: avoid; }
  details.data-details > * { display: block !important; }
  .chapter-fold > summary::after { display: none; }
  a[href^="http"]::after { content: " (" attr(href) ")"; font-size: 11px; word-break: break-all; }
}

</style>
</head>
<body>
<main class="report"><header class="report-header"><div class="eyebrow">VISUAL DOCUMENT</div><h1>社区活动运营手册</h1><p class="deck">将原有文字、表格与视觉素材重排为便于查阅的工作文档。</p><div class="meta"><span>版本：2026 秋季版</span><span>读者：活动志愿者</span></div></header><nav class="toc" aria-label="报告目录"><a href="#block-2">执行前准备</a><a href="#block-3">报名与通知</a><a href="#block-4">岗位分工</a><a href="#block-5">活动视觉海报</a><a href="#sources">来源</a><a href="#limitations">局限与说明</a></nav><section class="answer" aria-label="核心结论"><div class="label">核心结论</div><p>本手册将报名、现场执行和复盘整理为一条可重复使用的活动流程。</p></section><section class="block" id="block-1"><div class="findings"><div class="section-kicker">关键发现</div><ol><li>报名截止后不再手工合并名单。</li><li>现场岗位按签到、引导和记录三组分工。</li><li>活动结束两天内完成资料归档。</li></ol></div></section><section class="block chapter-head" id="block-2"><h2 class="chapter">执行前准备</h2></section><section class="block" id="block-3"><h3 class="block-title">报名与通知</h3><p>报名表统一收集姓名、联系方式和可参与时段。</p><p>截止后由运营负责人导出名单，并发送包含地址和到场时间的确认通知。</p></section><section class="block" id="block-4"><h3 class="block-title">岗位分工</h3><div class="table-wrap"><table><thead><tr><th scope="col">岗位</th><th scope="col">主要任务</th><th scope="col">交付</th></tr></thead><tbody><tr><td>签到</td><td>核对名单并标记到场状态</td><td>签到表</td></tr><tr><td>引导</td><td>回答路线与流程问题</td><td>现场指引</td></tr><tr><td>记录</td><td>拍摄并整理活动资料</td><td>照片与复盘记录</td></tr></tbody></table></div></section><section class="block" id="block-5"><h3 class="block-title">活动视觉海报</h3><figure class="figure"><img src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSI4MDAiIGhlaWdodD0iNDgwIiB2aWV3Qm94PSIwIDAgODAwIDQ4MCIgcm9sZT0iaW1nIiBhcmlhLWxhYmVsbGVkYnk9InRpdGxlIGRlc2MiPjx0aXRsZSBpZD0idGl0bGUiPuekvuWMuua0u+WKqOWuo+S8oOa1t+aKpTwvdGl0bGU+PGRlc2MgaWQ9ImRlc2MiPuiTneiJsuiDjOaZr+S4iueahOapmeiJsuWchuW9ouWSjOekvuWMuua0u+WKqOaWh+WtlzwvZGVzYz48cmVjdCB3aWR0aD0iODAwIiBoZWlnaHQ9IjQ4MCIgcng9IjMyIiBmaWxsPSIjMTczZjVmIi8+PGNpcmNsZSBjeD0iNjUwIiBjeT0iOTAiIHI9IjE1MCIgZmlsbD0iI2U3OGI1NSIvPjxwYXRoIGQ9Ik0wIDM5MCBRMjIwIDI2MCA0MzAgNDAwIFQ4MDAgMzUwIFY0ODAgSDBaIiBmaWxsPSIjZjRlOGNmIi8+PHRleHQgeD0iNjQiIHk9IjE2MCIgZmlsbD0iI2ZmZiIgZm9udC1mYW1pbHk9InNhbnMtc2VyaWYiIGZvbnQtc2l6ZT0iNTYiIGZvbnQtd2VpZ2h0PSI3MDAiPuekvuWMuuWFseWIm+aXpTwvdGV4dD48dGV4dCB4PSI2OCIgeT0iMjE1IiBmaWxsPSIjZDdlNWVlIiBmb250LWZhbWlseT0ic2Fucy1zZXJpZiIgZm9udC1zaXplPSIyNSI+5Lqk5rWBIMK3IOWNj+S9nCDCtyDorrDlvZU8L3RleHQ+PC9zdmc+Cg==" alt="蓝色与橙色构成的社区活动宣传海报" loading="lazy"><figcaption class="caption">海报保留原始视觉形式，报告仅补充用途说明。</figcaption></figure></section><section class="block" id="block-6"><aside class="callout warn"><div class="section-kicker">隐私边界</div><p>公开版本不包含参与者手机号或原始报名明细。</p></aside></section><section class="block sources" id="sources"><h2 class="block-title">来源</h2><ul><li>社区活动运营原始记录</li></ul></section><section class="block limitations" id="limitations"><h2 class="block-title">局限与说明</h2><ul><li>场地平面图尚未提供，因此本版不包含路线示意图。</li></ul></section><footer class="report-footer">社区活动运营手册 · 版本：2026 秋季版 · 读者：活动志愿者</footer></main>
<script>
(() => {
  "use strict";
  const bar = document.querySelector(".toc");
  const links = bar ? [...bar.querySelectorAll("a[href^='#']")] : [];
  const sections = links.map(link => document.getElementById(link.getAttribute("href").slice(1)));
  if (!links.length || sections.includes(null)) return;
  let active = null;
  const update = () => {
    // The current section is the last one whose top has passed under the contents bar;
    // this also holds right after a contents link jumps to a section.
    const line = bar.getBoundingClientRect().bottom + 40;
    let index = -1;
    sections.forEach((section, position) => { if (section.getBoundingClientRect().top <= line) index = position; });
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) index = sections.length - 1;
    const current = index < 0 ? null : links[index];
    if (current === active) return;
    if (active) active.removeAttribute("aria-current");
    active = current;
    if (!current) return;
    current.setAttribute("aria-current", "true");
    bar.scrollTo({ left: current.offsetLeft - bar.clientWidth / 3 });
  };
  // A folded chapter opens when its contents link is used, and everything opens for print.
  links.forEach((link, position) => link.addEventListener("click", () => { if (sections[position].tagName === "DETAILS") sections[position].open = true; }));
  addEventListener("beforeprint", () => document.querySelectorAll("details").forEach(fold => { fold.open = true; }));
  let queued = false;
  const schedule = () => {
    if (queued) return;
    queued = true;
    requestAnimationFrame(() => { queued = false; update(); });
  };
  addEventListener("scroll", schedule, { passive: true });
  addEventListener("resize", schedule);
  update();
})();

</script>
</body>
</html>


## Case: research_visual_report

Prompt: 把八周试点研究做成结论先行的可视化研究报告。

Rubric:
- `semantic_report` (2.0): Deliver a real semantic HTML report with a conclusion-first answer and limitations.
- `offline_safe` (2.0): Keep scripts and essential resources self-contained without active network APIs or placeholder content.
- `research_evidence` (2.0): Include real SVG charts, chart data, explicit sample limits, and a separate recommendation.

### Variant A

<!doctype html>
<html lang="zh-CN" data-theme="brief">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="基于八周试点记录的可视化研究简报。">
<title>异步协作工具采用趋势研究</title>
<style>
:root {
  color-scheme: light;
  --bg: #f5f3ee;
  --paper: #fffefb;
  --ink: #17222b;
  --muted: #5c6870;
  --line: #d9ddd9;
  --soft: #ecefe9;
  --accent: #b24c32;
  --accent-ink: #8d3522;
  --accent-soft: #f7e8e1;
  --good: #24715a;
  --warn: #946200;
  --bad: #a13d3d;
  --good-soft: #e7f2ee;
  --warn-soft: #f8f0dc;
  --bad-soft: #f6e6e4;
  --chart-1: #173f5f;
  --chart-2: #b24c32;
  --chart-3: #24715a;
  --chart-4: #807365;
  --chart-5: #b98a2f;
  --chart-6: #6d5f94;
  --shadow: 0 12px 36px rgba(23, 34, 43, .06);
  --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", Arial, sans-serif;
  --serif: Georgia, "Songti SC", "Source Han Serif SC", "Noto Serif CJK SC", "STSong", "SimSun", serif;
  --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}
[data-theme="brief"] {
  --bg: #f4f7fa;
  --paper: #ffffff;
  --ink: #142c44;
  --muted: #566a7d;
  --line: #d7e0e8;
  --soft: #eaf0f5;
  --accent: #166b87;
  --accent-ink: #105167;
  --accent-soft: #e1f0f4;
  --good-soft: #e4f1ee;
  --warn-soft: #fbf0d9;
  --bad: #b23b3b;
  --bad-soft: #f8e4e2;
  --chart-1: #166b87;
  --chart-2: #c45d37;
  --shadow: 0 10px 30px rgba(20, 44, 68, .06);
}
[data-theme="ddmc"] {
  --bg: #f2f8f8;
  --paper: #ffffff;
  --ink: #153c3c;
  --muted: #536f6f;
  --line: #cde3e3;
  --soft: #e5f4f4;
  --accent: #009999;
  --accent-ink: #006b6b;
  --accent-soft: #e1f3f3;
  --good: #007c7c;
  --warn: #a94b08;
  --bad: #a92e2a;
  --good-strong: #009999;
  --warn-strong: #f37021;
  --bad-strong: #b5322e;
  --good-soft: #e1f3f3;
  --warn-soft: #fff1e5;
  --bad-soft: #fbeaea;
  --chart-1: #009999;
  --chart-2: #f37021;
  --chart-3: #b5322e;
  --chart-4: #647d7d;
  --chart-5: #7cc4c4;
  --chart-6: #f6b98c;
  --shadow: 0 12px 34px rgba(21, 60, 60, .07);
}
[data-theme="contrast"] {
  color-scheme: dark;
  --bg: #11161b;
  --paper: #192127;
  --ink: #edf2f2;
  --muted: #afbbbd;
  --line: #354148;
  --soft: #232e34;
  --accent: #f19a72;
  --accent-ink: #ffb08c;
  --accent-soft: #283740;
  --good: #74c7a9;
  --warn: #e6bd68;
  --bad: #ed9292;
  --good-soft: #1f3a33;
  --warn-soft: #3d3320;
  --bad-soft: #3f2626;
  --chart-1: #8fc5df;
  --chart-2: #f19a72;
  --chart-3: #74c7a9;
  --chart-4: #c0b2a3;
  --chart-5: #e6bd68;
  --chart-6: #b9a6e6;
  --shadow: 0 14px 40px rgba(0, 0, 0, .2);
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: var(--sans);
  font-size: 16px;
  line-height: 1.7;
  -webkit-font-smoothing: antialiased;
}
a { color: var(--accent-ink); text-underline-offset: 3px; }
a:focus-visible, button:focus-visible, summary:focus-visible {
  outline: 3px solid var(--accent);
  outline-offset: 3px;
}
.report {
  width: min(960px, calc(100% - 48px));
  margin: 36px auto 64px;
  background: var(--paper);
  box-shadow: var(--shadow);
  padding: 56px 64px 48px;
  border-radius: 18px;
}
.report-header { margin-bottom: 36px; }
.eyebrow {
  color: var(--accent-ink);
  font: 700 12px/1.4 var(--mono);
  letter-spacing: .12em;
  text-transform: uppercase;
}
h1, h2, h3, h4 { line-height: 1.25; }
h1 {
  max-width: 920px;
  margin: 12px 0 14px;
  font: 800 clamp(30px, 4.2vw, 48px)/1.18 var(--sans);
  letter-spacing: -.02em;
}
.chapter { margin: 0; padding-top: 30px; border-top: 1px solid var(--line); font: 800 27px/1.25 var(--sans); letter-spacing: -.015em; }
.block-title { margin: 0 0 14px; font: 700 19px/1.3 var(--sans); letter-spacing: -.005em; }
.item-title { margin: 0 0 10px; font: 600 17px/1.35 var(--sans); }
p { margin: 0 0 14px; }
.deck { max-width: 760px; color: var(--muted); font-size: 17px; line-height: 1.6; }
.meta { display: flex; flex-wrap: wrap; gap: 8px 20px; margin-top: 20px; color: var(--muted); font-size: 13px; }
.toc { position: sticky; top: 0; z-index: 5; display: flex; gap: 18px; padding: 14px 0; margin: -12px 0 0; overflow-x: auto; scrollbar-width: none; background: var(--paper); border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
.toc::-webkit-scrollbar { display: none; }
.toc a { flex: none; color: var(--muted); font-size: 13px; text-decoration: none; white-space: nowrap; }
.toc a:hover, .toc a[aria-current="true"] { color: var(--accent-ink); }
.toc a[aria-current="true"] { font-weight: 700; }
.answer {
  margin: 28px 0;
  padding: 24px 28px;
  background: var(--accent-soft);
  border-radius: 14px;
}
.answer .label, .section-kicker { margin-bottom: 8px; color: var(--accent-ink); font: 700 12px/1.4 var(--mono); letter-spacing: .08em; text-transform: uppercase; }
.answer p { max-width: 900px; margin: 0; font: 700 21px/1.7 var(--sans); }
.answer .pill-row { margin-top: 14px; }
.block { margin: 38px 0; scroll-margin-top: 68px; }
.block.chapter-head { margin: 60px 0 -8px; }
.chapter-fold { margin: 60px 0 38px; }
.chapter-fold > summary { display: flex; align-items: baseline; justify-content: space-between; gap: 16px; padding-top: 30px; border-top: 1px solid var(--line); cursor: pointer; list-style: none; }
.chapter-fold > summary::-webkit-details-marker { display: none; }
.chapter-fold > summary .chapter { flex: 1; padding-top: 0; border-top: 0; }
.chapter-fold > summary::after { content: "+"; color: var(--muted); font: 400 26px/1.25 var(--mono); }
.chapter-fold[open] > summary::after { content: "\2212"; }
.block > p, .prose { max-width: 800px; }
.findings ol { margin: 0; padding: 0; list-style: none; counter-reset: finding; }
.findings li { position: relative; padding: 12px 0 12px 44px; border-bottom: 1px solid var(--line); counter-increment: finding; }
.findings li:last-child { border-bottom: 0; }
.findings li::before { content: counter(finding, decimal-leading-zero); position: absolute; left: 0; color: var(--accent-ink); font: 700 13px/1.8 var(--mono); }
.metrics, .grid { display: grid; gap: 12px; }
.grid-row { display: flex; gap: 12px; }
.grid-row > * { flex: 1 1 0; min-width: 0; }
.metric { padding: 18px; background: var(--paper); border: 1px solid var(--line); border-radius: 14px; }
.metric .value { display: block; font: 800 28px/1.2 var(--sans); font-variant-numeric: tabular-nums; letter-spacing: -.01em; }
.metric .label { display: block; margin-top: 8px; color: var(--muted); font-size: 13px; }
.metric .note { display: block; margin-top: 6px; color: var(--accent-ink); font-size: 12px; }
.metric .metric-pill { margin-top: 10px; }
.metric .pill { max-width: 100%; white-space: normal; text-align: left; border-radius: 12px; }
.metric[class*="tone-"] { border-color: transparent; }
.metric.tone-good { background: var(--good-soft); }
.metric.tone-good .value { color: var(--good); }
.metric.tone-medium { background: var(--warn-soft); }
.metric.tone-medium .value { color: var(--warn); }
.metric.tone-bad { background: var(--bad-soft); }
.metric.tone-bad .value { color: var(--bad); }
.callout { padding: 18px 22px; background: var(--accent-soft); border-radius: 14px; }
.callout.good { background: var(--good-soft); }
.callout.good .section-kicker { color: var(--good); }
.callout.warn { background: var(--warn-soft); }
.callout.warn .section-kicker { color: var(--warn); }
.callout.bad { background: var(--bad-soft); }
.callout.bad .section-kicker { color: var(--bad); }
.callout p:last-child { margin-bottom: 0; }
.card { padding: 20px; border: 1px solid var(--line); border-radius: 14px; }
.card > :last-child { margin-bottom: 0; }
.card .pill-row { margin-top: 12px; }
.pill-row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
.pill {
  display: inline-flex;
  align-items: center;
  padding: 2px 10px;
  border-radius: 999px;
  background: var(--soft);
  color: var(--ink);
  font: 700 0.86em/1.55 var(--sans);
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
  vertical-align: baseline;
}
p .pill, li .pill { margin: 0 2px; padding: 1px 10px; line-height: 1.45; }
.em-accent { color: var(--accent-ink); font-weight: 600; }
.em-tone { font-weight: 600; }
strong.em-accent, strong.em-tone { font-weight: 700; }
.em-tone.tone-good { color: var(--good); }
.em-tone.tone-medium { color: var(--warn); }
.em-tone.tone-bad { color: var(--bad); }
.pill.tone-good { background: var(--good-soft); color: var(--good); }
.pill.tone-medium { background: var(--warn-soft); color: var(--warn); }
.pill.tone-bad { background: var(--bad-soft); color: var(--bad); }
.answer .pill, .callout .pill, .metric[class*="tone-"] .pill { background: var(--paper); color: var(--accent-ink); }
.answer .pill.tone-good, .callout .pill.tone-good, .metric[class*="tone-"] .pill.tone-good { background: var(--paper); color: var(--good); }
.answer .pill.tone-medium, .callout .pill.tone-medium, .metric[class*="tone-"] .pill.tone-medium { background: var(--paper); color: var(--warn); }
.answer .pill.tone-bad, .callout .pill.tone-bad, .metric[class*="tone-"] .pill.tone-bad { background: var(--paper); color: var(--bad); }
.status { display: inline-flex; align-items: center; padding: 2px 10px; margin-bottom: 10px; border-radius: 999px; background: var(--soft); color: var(--muted); font: 700 11px/1.6 var(--mono); letter-spacing: .03em; }
.status.accepted, .status.done { color: var(--good); background: var(--good-soft); }
.status.proposed, .status.open { color: var(--warn); background: var(--warn-soft); }
.status.rejected, .status.blocked { color: var(--bad); background: var(--bad-soft); }
.table-wrap { max-width: 100%; overflow-x: auto; border: 1px solid var(--line); border-radius: 12px; }
table { width: 100%; border-collapse: collapse; font-size: 14px; }
th, td { padding: 12px 14px; border-bottom: 1px solid var(--line); text-align: left; vertical-align: middle; }
th { background: var(--soft); color: var(--muted); font: 700 12px/1.4 var(--sans); }
tr:last-child td { border-bottom: 0; }
@media (min-width: 721px) { .table-wrap th:first-child, .table-wrap td:first-child { min-width: 7.5em; } }
th.num, td.num { text-align: right; font-variant-numeric: tabular-nums; }
th.col-key { color: var(--accent-ink); background: var(--accent-soft); }
tr.row-total td, .table-wrap tr.row-total td:first-child { background: var(--soft); font-weight: 700; }
td.cell-strong { font-weight: 700; color: var(--ink); }
td.cell-spark { padding: 6px 10px; width: 1%; white-space: nowrap; }
td.tone-good { font-weight: 700; color: var(--good); background: var(--good-soft); }
td.tone-medium { font-weight: 700; color: var(--warn); background: var(--warn-soft); }
td.tone-bad { font-weight: 700; color: var(--bad); background: var(--bad-soft); }
.sparkline { display: inline-block; vertical-align: middle; }
.sparkline polyline { fill: none; stroke: var(--muted); stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.sparkline circle { fill: var(--muted); }
.sparkline.tone-good polyline { stroke: var(--good-strong, var(--good)); }
.sparkline.tone-good circle { fill: var(--good-strong, var(--good)); }
.sparkline.tone-medium polyline { stroke: var(--warn-strong, var(--warn)); }
.sparkline.tone-medium circle { fill: var(--warn-strong, var(--warn)); }
.sparkline.tone-bad polyline { stroke: var(--bad-strong, var(--bad)); }
.sparkline.tone-bad circle { fill: var(--bad-strong, var(--bad)); }
.caption { margin-top: 10px; color: var(--muted); font-size: 13px; }
.figure { margin: 0; }
.figure img { display: block; max-width: 100%; max-height: 85vh; width: auto; height: auto; margin: 0 auto; border-radius: 10px; }
.chart { width: 100%; min-width: 0; overflow-x: auto; }
.chart svg { display: block; width: 100%; height: auto; min-width: 480px; }
.chart text { font-family: var(--sans); fill: var(--ink); }
.chart .axis, .chart .gridline { stroke: var(--line); }
.chart .gridline { stroke-dasharray: 3 5; }
.chart .axis-label, .chart .value-label { fill: var(--muted); font-size: 12px; }
.chart .bar-value { fill: var(--muted); font-size: 11px; font-weight: 600; }
.chart .series-1 { fill: var(--chart-1); stroke: var(--chart-1); }
.chart .series-2 { fill: var(--chart-2); stroke: var(--chart-2); }
.chart .series-3 { fill: var(--chart-3); stroke: var(--chart-3); }
.chart .series-4 { fill: var(--chart-4); stroke: var(--chart-4); }
.chart .series-5 { fill: var(--chart-5); stroke: var(--chart-5); }
.chart .series-6 { fill: var(--chart-6); stroke: var(--chart-6); }
.chart .line { fill: none; stroke-width: 2.5; }
.chart .point { stroke-width: 0; }
.chart .end-label { stroke: none; font-size: 12px; font-weight: 700; }
.svg-figure { display: block; width: 100%; height: auto; min-width: 520px; }
.svg-figure text { font-family: var(--sans); fill: var(--ink); }
.svg-figure .axis, .svg-figure .gridline { stroke: var(--line); }
.svg-figure .gridline { stroke-dasharray: 3 5; }
.svg-figure .axis-label { fill: var(--muted); font-size: 12px; }
.svg-figure .value-label { fill: var(--ink); font-size: 13px; font-weight: 700; }
.donut path[class^="series-"] { stroke: var(--paper); stroke-width: 1.5; }
.svg-figure .donut-total { font-size: 22px; font-weight: 800; }
.donut-wrap { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 16px 40px; padding: 8px 0; }
.donut .svg-figure { flex: none; width: 220px; min-width: 0; }
.donut-legend { flex: 0 1 auto; display: grid; grid-template-columns: auto auto auto; gap: 10px 12px; align-items: center; margin: 0; padding: 0; list-style: none; font-size: 14px; }
.donut-legend li { display: contents; }
.donut-legend .swatch { width: 12px; height: 12px; border-radius: 3px; }
.donut-legend .donut-value { color: var(--muted); font-variant-numeric: tabular-nums; text-align: right; }
.swatch.series-1, .hbar-fill.series-1 { background: var(--chart-1); }
.swatch.series-2 { background: var(--chart-2); }
.swatch.series-3 { background: var(--chart-3); }
.swatch.series-4 { background: var(--chart-4); }
.swatch.series-5 { background: var(--chart-5); }
.swatch.series-6 { background: var(--chart-6); }
.hbars { display: grid; gap: 12px; margin: 0; padding: 8px 0; list-style: none; font-size: 14px; }
.hbars li { display: grid; grid-template-columns: minmax(0, min(var(--label-w), 34%)) minmax(0, 1fr) var(--value-w); gap: 12px; align-items: center; }
.hbar-label { text-align: right; line-height: 1.35; overflow-wrap: anywhere; }
.hbar-track { position: relative; display: flex; height: 16px; border-radius: 4px; background: linear-gradient(var(--line), var(--line)) center / 100% 1px no-repeat; }
.hbar-fill { display: block; min-width: 2px; height: 100%; border-radius: 4px; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
.hbar-value { color: var(--muted); font-weight: 600; font-variant-numeric: tabular-nums; white-space: nowrap; }
.hbars.diverging .hbar-track { background: none; }
.hbars.diverging .hbar-track::after { content: ""; position: absolute; top: -6px; bottom: -6px; left: var(--neg); width: 1px; background: var(--muted); }
.hbar-half { display: flex; flex: 1 1 0; min-width: 0; }
.hbar-half.negative { flex: 0 0 var(--neg); justify-content: flex-end; }
.hbar-fill.tone-good { background: var(--good-strong, var(--good)); }
.hbar-fill.tone-bad { background: var(--bad-strong, var(--bad)); }
.hbar-fill.tone-neutral { background: var(--muted); }
.hbar-value.tone-good { color: var(--good); }
.hbar-value.tone-bad { color: var(--bad); }
details.data-details { margin-top: 8px; color: var(--muted); font-size: 13px; }
details.data-details summary { width: fit-content; margin-left: auto; cursor: pointer; color: var(--muted); font-size: 12px; }
details.data-details[open] summary { margin-bottom: 8px; }
.timeline, .steps { margin: 0; padding: 0; list-style: none; }
.timeline li { display: grid; grid-template-columns: min(var(--date-w), 40%) 20px 1fr; gap: 14px; padding: 12px 0; }
.timeline .date { color: var(--muted); font: 600 13px/1.7 var(--mono); }
.timeline .dot { position: relative; }
.timeline .dot::before { content: ""; position: absolute; top: 8px; left: 5px; width: 9px; height: 9px; border-radius: 50%; background: var(--accent); }
.timeline .dot::after { content: ""; position: absolute; top: 22px; bottom: -22px; left: 9px; width: 1px; background: var(--line); }
.timeline li:last-child .dot::after { display: none; }
.steps { counter-reset: step; }
.steps li { position: relative; padding: 12px 0 12px 52px; counter-increment: step; }
.steps li::before { content: counter(step); position: absolute; left: 0; top: 12px; display: grid; place-items: center; width: 30px; height: 30px; border-radius: 50%; background: var(--accent-soft); color: var(--accent-ink); font: 700 13px/1 var(--mono); }
.quote { position: relative; margin: 0; padding: 4px 0 4px 56px; font: 700 22px/1.5 var(--sans); }
.quote::before { content: "\201C"; position: absolute; left: 0; top: -12px; color: var(--accent); font: 700 72px/1 Georgia, serif; }
.questions ul { margin: 0; padding: 0; list-style: none; }
.questions li { position: relative; padding: 10px 0 10px 36px; border-bottom: 1px solid var(--line); }
.questions li:last-child { border-bottom: 0; }
.questions li::before { content: "?"; position: absolute; left: 0; top: 11px; display: grid; place-items: center; width: 22px; height: 22px; border-radius: 50%; background: var(--warn-soft); color: var(--warn); font: 700 13px/1 var(--mono); }
.questions .section-kicker { color: var(--warn); }
[data-theme="editorial"] h1, [data-theme="editorial"] .chapter, [data-theme="editorial"] .answer p, [data-theme="editorial"] .quote { font-family: var(--serif); }
.quote footer { margin-top: 10px; color: var(--muted); font: 13px/1.5 var(--sans); }
.sources li, .limitations li { margin: 8px 0; }
.sources, .limitations { color: var(--muted); font-size: 14px; }
.report-footer { margin-top: 48px; padding-top: 18px; border-top: 1px solid var(--line); color: var(--muted); font-size: 12px; }
@media (max-width: 720px) {
  .report { width: 100%; margin: 0; padding: 32px 20px; border-radius: 0; box-shadow: none; }
  h1 { font-size: 30px; }
  .answer p { font-size: 19px; }
  .deck { font-size: 16px; }
  .timeline li { grid-template-columns: min(var(--date-w), 40%) 16px 1fr; gap: 8px; }
  .quote { padding-left: 44px; font-size: 20px; }
  .quote::before { font-size: 60px; }
  .grid-row { flex-wrap: wrap; }
  .grid .grid-row > * { flex-basis: 100%; }
  .metrics .grid-row > * { flex-basis: calc(50% - 6px); }
  th, td { padding: 10px; }
  .table-wrap th, .table-wrap td { min-width: 96px; }
  .table-wrap th.num, .table-wrap td.num { min-width: 60px; }
  .table-wrap th:first-child, .table-wrap td:first-child:not([class*="tone-"]) { position: sticky; left: 0; z-index: 1; max-width: 38vw; background: var(--paper); box-shadow: 1px 0 0 var(--line); }
  .table-wrap th:first-child { background: var(--soft); }
  table.stacked thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
  table.stacked, table.stacked tbody, table.stacked tr { display: block; }
  table.stacked tr { padding: 12px 14px; border-bottom: 1px solid var(--line); }
  table.stacked tr:last-child { border-bottom: 0; }
  table.stacked td, table.stacked td:first-child:not([class*="tone-"]) { position: static; display: flex; gap: 10px; align-items: baseline; min-width: 0; max-width: none; padding: 3px 0; border: 0; box-shadow: none; background: none; text-align: left; }
  table.stacked td::before { content: attr(data-label); flex: 0 0 4.5em; color: var(--muted); font-size: 12px; }
  table.stacked td:first-child { margin-bottom: 4px; font-weight: 600; }
  table.stacked td:first-child::before { display: none; }
  .chart svg { min-width: 640px; }
  .hbars { font-size: 13px; }
  .hbars li { gap: 8px; }
}
@media (max-width: 340px) {
  .metrics .grid-row > * { flex-basis: 100%; }
}
@media (max-width: 390px) {
  .timeline li { grid-template-columns: 1fr; gap: 2px; }
  .timeline .dot { display: none; }
}
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  *, *::before, *::after { animation-duration: .01ms !important; transition-duration: .01ms !important; }
}
@media print {
  :root, [data-theme="contrast"] { --bg: #fff; --paper: #fff; --ink: #000; --muted: #444; --line: #bbb; --soft: #f4f4f4; --accent: #333; --accent-ink: #000; --accent-soft: #f4f4f4; --shadow: none; }
  body { background: white; }
  .report { width: 100%; margin: 0; padding: 0; box-shadow: none; }
  .toc { display: none; }
  .block, figure, table, .callout, .metric { break-inside: avoid; }
  details.data-details > * { display: block !important; }
  .chapter-fold > summary::after { display: none; }
  a[href^="http"]::after { content: " (" attr(href) ")"; font-size: 11px; word-break: break-all; }
}

</style>
</head>
<body>
<main class="report"><header class="report-header"><div class="eyebrow">RESEARCH BRIEF</div><h1>异步协作工具采用趋势研究</h1><p class="deck">基于八周试点记录的可视化研究简报。</p><div class="meta"><span>周期：第 1–8 周</span><span>样本：4 个试点团队</span></div></header><nav class="toc" aria-label="报告目录"><a href="#block-2">协作文档活跃数变化</a><a href="#block-3">减少会议时长的项目分布</a><a href="#block-4">两种协作方式对比</a><a href="#sources">来源</a><a href="#limitations">局限与说明</a></nav><section class="answer" aria-label="核心结论"><div class="label">核心结论</div><p>试点团队的文档使用率持续上升，但实时会议减少主要集中于已有明确负责人的项目。</p></section><section class="block" id="block-1"><div class="metrics"><div class="grid-row"><div class="metric"><span class="value">36</span><span class="label">活跃协作文档</span><span class="note">+9</span></div><div class="metric"><span class="value">3.2h</span><span class="label">周均会议时长</span><span class="note">−18%</span></div><div class="metric"><span class="value">86%</span><span class="label">按时完成行动项</span></div></div></div></section><section class="block" id="block-2"><h2 class="block-title">协作文档活跃数变化</h2><figure class="figure chart"><svg class="line-chart" viewBox="0 0 760 300" role="img" aria-labelledby="block-2-title block-2-desc"><title id="block-2-title">Line chart</title><desc id="block-2-desc">Values over ordered labels. </desc><line class="gridline" x1="62" y1="244.00" x2="688" y2="244.00" /><text class="axis-label" x="52" y="248.00" text-anchor="end">0</text><line class="gridline" x1="62" y1="194.00" x2="688" y2="194.00" /><text class="axis-label" x="52" y="198.00" text-anchor="end">10</text><line class="gridline" x1="62" y1="144.00" x2="688" y2="144.00" /><text class="axis-label" x="52" y="148.00" text-anchor="end">20</text><line class="gridline" x1="62" y1="94.00" x2="688" y2="94.00" /><text class="axis-label" x="52" y="98.00" text-anchor="end">30</text><line class="gridline" x1="62" y1="44.00" x2="688" y2="44.00" /><text class="axis-label" x="52" y="48.00" text-anchor="end">40</text><text class="axis-label" x="62.00" y="272" text-anchor="middle"><title>W1</title>W1</text><text class="axis-label" x="240.86" y="272" text-anchor="middle"><title>W3</title>W3</text><text class="axis-label" x="419.71" y="272" text-anchor="middle"><title>W5</title>W5</text><text class="axis-label" x="598.57" y="272" text-anchor="middle"><title>W7</title>W7</text><text class="axis-label" x="688.00" y="272" text-anchor="middle"><title>W8</title>W8</text><polyline class="line series-1" points="62.00,184.00 151.43,169.00 240.86,159.00 330.29,139.00 419.71,124.00 509.14,109.00 598.57,89.00 688.00,64.00"><title>协作文档</title></polyline><circle class="point series-1" cx="62.00" cy="184.00" r="3"><title>协作文档 · W1: 12</title></circle><circle class="point series-1" cx="151.43" cy="169.00" r="3"><title>协作文档 · W2: 15</title></circle><circle class="point series-1" cx="240.86" cy="159.00" r="3"><title>协作文档 · W3: 17</title></circle><circle class="point series-1" cx="330.29" cy="139.00" r="3"><title>协作文档 · W4: 21</title></circle><circle class="point series-1" cx="419.71" cy="124.00" r="3"><title>协作文档 · W5: 24</title></circle><circle class="point series-1" cx="509.14" cy="109.00" r="3"><title>协作文档 · W6: 27</title></circle><circle class="point series-1" cx="598.57" cy="89.00" r="3"><title>协作文档 · W7: 31</title></circle><circle class="point series-1" cx="688.00" cy="64.00" r="3"><title>协作文档 · W8: 36</title></circle><line class="line series-1" x1="62" y1="14" x2="86" y2="14" /><text class="axis-label" x="94" y="18">协作文档</text><polyline class="line series-2" points="62.00,224.00 151.43,219.00 240.86,209.00 330.29,199.00 419.71,184.00 509.14,174.00 598.57,164.00 688.00,149.00"><title>复盘页面</title></polyline><circle class="point series-2" cx="62.00" cy="224.00" r="3"><title>复盘页面 · W1: 4</title></circle><circle class="point series-2" cx="151.43" cy="219.00" r="3"><title>复盘页面 · W2: 5</title></circle><circle class="point series-2" cx="240.86" cy="209.00" r="3"><title>复盘页面 · W3: 7</title></circle><circle class="point series-2" cx="330.29" cy="199.00" r="3"><title>复盘页面 · W4: 9</title></circle><circle class="point series-2" cx="419.71" cy="184.00" r="3"><title>复盘页面 · W5: 12</title></circle><circle class="point series-2" cx="509.14" cy="174.00" r="3"><title>复盘页面 · W6: 14</title></circle><circle class="point series-2" cx="598.57" cy="164.00" r="3"><title>复盘页面 · W7: 16</title></circle><circle class="point series-2" cx="688.00" cy="149.00" r="3"><title>复盘页面 · W8: 19</title></circle><line class="line series-2" x1="217" y1="14" x2="241" y2="14" /><text class="axis-label" x="249" y="18">复盘页面</text><text class="end-label series-1" x="698" y="68.00">36</text><text class="end-label series-2" x="698" y="153.00">19</text></svg><figcaption class="caption">两条序列均来自每周五的同一时间快照。</figcaption><details class="data-details"><summary>查看图表数据</summary><div class="table-wrap"><table><thead><tr><th scope="col">项目</th><th scope="col" class="num">协作文档</th><th scope="col" class="num">复盘页面</th></tr></thead><tbody><tr><td>W1</td><td class="num">12</td><td class="num">4</td></tr><tr><td>W2</td><td class="num">15</td><td class="num">5</td></tr><tr><td>W3</td><td class="num">17</td><td class="num">7</td></tr><tr><td>W4</td><td class="num">21</td><td class="num">9</td></tr><tr><td>W5</td><td class="num">24</td><td class="num">12</td></tr><tr><td>W6</td><td class="num">27</td><td class="num">14</td></tr><tr><td>W7</td><td class="num">31</td><td class="num">16</td></tr><tr><td>W8</td><td class="num">36</td><td class="num">19</td></tr></tbody></table></div></details></figure></section><section class="block" id="block-3"><h2 class="block-title">减少会议时长的项目分布</h2><figure class="figure chart"><ul class="bar-chart hbars" style="--label-w:6.5em;--value-w:2.7em"><li><span class="hbar-label">负责人明确</span><span class="hbar-track"><span class="hbar-fill series-1" style="width:100.00%"></span></span><span class="hbar-value">7 项</span></li><li><span class="hbar-label">负责人轮值</span><span class="hbar-track"><span class="hbar-fill series-1" style="width:42.86%"></span></span><span class="hbar-value">3 项</span></li><li><span class="hbar-label">负责人未明确</span><span class="hbar-track"><span class="hbar-fill series-1" style="width:14.29%"></span></span><span class="hbar-value">1 项</span></li></ul><figcaption class="caption">柱长按项目数量等比例绘制。</figcaption><details class="data-details"><summary>查看图表数据</summary><div class="table-wrap"><table><thead><tr><th scope="col">项目</th><th scope="col" class="num">数值 项</th></tr></thead><tbody><tr><td>负责人明确</td><td class="num">7</td></tr><tr><td>负责人轮值</td><td class="num">3</td></tr><tr><td>负责人未明确</td><td class="num">1</td></tr></tbody></table></div></details></figure></section><section class="block" id="block-4"><h2 class="block-title">两种协作方式对比</h2><div class="table-wrap"><table><thead><tr><th scope="col">维度</th><th scope="col">实时会议</th><th scope="col">异步文档</th></tr></thead><tbody><tr><td>决策上下文</td><td>依赖参会者记忆</td><td>可保留完整依据</td></tr><tr><td>参与门槛</td><td>需要共同时间</td><td>可分时段参与</td></tr><tr><td>适用任务</td><td>紧急对齐</td><td>复盘与方案讨论</td></tr></tbody></table></div></section><section class="block" id="block-5"><aside class="callout good"><div class="section-kicker">建议</div><p>先为每个项目明确决策负责人，再扩大异步协作范围。</p></aside></section><section class="block sources" id="sources"><h2 class="block-title">来源</h2><ul><li><a href="https://example.com/research-source" rel="noopener noreferrer">试点团队周报汇总</a></li></ul></section><section class="block limitations" id="limitations"><h2 class="block-title">局限与说明</h2><ul><li>样本仅覆盖四个团队，不能直接推断整个组织。</li><li>会议时长来自日历记录，未包含临时语音沟通。</li></ul></section><footer class="report-footer">异步协作工具采用趋势研究 · 周期：第 1–8 周 · 样本：4 个试点团队</footer></main>
<script>
(() => {
  "use strict";
  const bar = document.querySelector(".toc");
  const links = bar ? [...bar.querySelectorAll("a[href^='#']")] : [];
  const sections = links.map(link => document.getElementById(link.getAttribute("href").slice(1)));
  if (!links.length || sections.includes(null)) return;
  let active = null;
  const update = () => {
    // The current section is the last one whose top has passed under the contents bar;
    // this also holds right after a contents link jumps to a section.
    const line = bar.getBoundingClientRect().bottom + 40;
    let index = -1;
    sections.forEach((section, position) => { if (section.getBoundingClientRect().top <= line) index = position; });
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) index = sections.length - 1;
    const current = index < 0 ? null : links[index];
    if (current === active) return;
    if (active) active.removeAttribute("aria-current");
    active = current;
    if (!current) return;
    current.setAttribute("aria-current", "true");
    bar.scrollTo({ left: current.offsetLeft - bar.clientWidth / 3 });
  };
  // A folded chapter opens when its contents link is used, and everything opens for print.
  links.forEach((link, position) => link.addEventListener("click", () => { if (sections[position].tagName === "DETAILS") sections[position].open = true; }));
  addEventListener("beforeprint", () => document.querySelectorAll("details").forEach(fold => { fold.open = true; }));
  let queued = false;
  const schedule = () => {
    if (queued) return;
    queued = true;
    requestAnimationFrame(() => { queued = false; update(); });
  };
  addEventListener("scroll", schedule, { passive: true });
  addEventListener("resize", schedule);
  update();
})();

</script>
</body>
</html>


### Variant B

# 异步协作研究

文档使用量上升，会议减少。建议明确负责人。

## Case: meeting_visual_report

Prompt: 把方案评审会议做成 recap，分开决定、提案、行动项和未决问题。

Rubric:
- `semantic_report` (2.0): Deliver a real semantic HTML report with a conclusion-first answer and limitations.
- `offline_safe` (2.0): Keep scripts and essential resources self-contained without active network APIs or placeholder content.
- `meeting_semantics` (2.0): Keep confirmed decisions, proposals, open questions, and missing due dates semantically distinct.

### Variant A

<!doctype html>
<html lang="zh-CN" data-theme="brief">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="区分已确认决定、待办事项与仍需验证的问题。">
<title>报告 Skill 首次方案评审会</title>
<style>
:root {
  color-scheme: light;
  --bg: #f5f3ee;
  --paper: #fffefb;
  --ink: #17222b;
  --muted: #5c6870;
  --line: #d9ddd9;
  --soft: #ecefe9;
  --accent: #b24c32;
  --accent-ink: #8d3522;
  --accent-soft: #f7e8e1;
  --good: #24715a;
  --warn: #946200;
  --bad: #a13d3d;
  --good-soft: #e7f2ee;
  --warn-soft: #f8f0dc;
  --bad-soft: #f6e6e4;
  --chart-1: #173f5f;
  --chart-2: #b24c32;
  --chart-3: #24715a;
  --chart-4: #807365;
  --chart-5: #b98a2f;
  --chart-6: #6d5f94;
  --shadow: 0 12px 36px rgba(23, 34, 43, .06);
  --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", Arial, sans-serif;
  --serif: Georgia, "Songti SC", "Source Han Serif SC", "Noto Serif CJK SC", "STSong", "SimSun", serif;
  --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}
[data-theme="brief"] {
  --bg: #f4f7fa;
  --paper: #ffffff;
  --ink: #142c44;
  --muted: #566a7d;
  --line: #d7e0e8;
  --soft: #eaf0f5;
  --accent: #166b87;
  --accent-ink: #105167;
  --accent-soft: #e1f0f4;
  --good-soft: #e4f1ee;
  --warn-soft: #fbf0d9;
  --bad: #b23b3b;
  --bad-soft: #f8e4e2;
  --chart-1: #166b87;
  --chart-2: #c45d37;
  --shadow: 0 10px 30px rgba(20, 44, 68, .06);
}
[data-theme="ddmc"] {
  --bg: #f2f8f8;
  --paper: #ffffff;
  --ink: #153c3c;
  --muted: #536f6f;
  --line: #cde3e3;
  --soft: #e5f4f4;
  --accent: #009999;
  --accent-ink: #006b6b;
  --accent-soft: #e1f3f3;
  --good: #007c7c;
  --warn: #a94b08;
  --bad: #a92e2a;
  --good-strong: #009999;
  --warn-strong: #f37021;
  --bad-strong: #b5322e;
  --good-soft: #e1f3f3;
  --warn-soft: #fff1e5;
  --bad-soft: #fbeaea;
  --chart-1: #009999;
  --chart-2: #f37021;
  --chart-3: #b5322e;
  --chart-4: #647d7d;
  --chart-5: #7cc4c4;
  --chart-6: #f6b98c;
  --shadow: 0 12px 34px rgba(21, 60, 60, .07);
}
[data-theme="contrast"] {
  color-scheme: dark;
  --bg: #11161b;
  --paper: #192127;
  --ink: #edf2f2;
  --muted: #afbbbd;
  --line: #354148;
  --soft: #232e34;
  --accent: #f19a72;
  --accent-ink: #ffb08c;
  --accent-soft: #283740;
  --good: #74c7a9;
  --warn: #e6bd68;
  --bad: #ed9292;
  --good-soft: #1f3a33;
  --warn-soft: #3d3320;
  --bad-soft: #3f2626;
  --chart-1: #8fc5df;
  --chart-2: #f19a72;
  --chart-3: #74c7a9;
  --chart-4: #c0b2a3;
  --chart-5: #e6bd68;
  --chart-6: #b9a6e6;
  --shadow: 0 14px 40px rgba(0, 0, 0, .2);
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: var(--sans);
  font-size: 16px;
  line-height: 1.7;
  -webkit-font-smoothing: antialiased;
}
a { color: var(--accent-ink); text-underline-offset: 3px; }
a:focus-visible, button:focus-visible, summary:focus-visible {
  outline: 3px solid var(--accent);
  outline-offset: 3px;
}
.report {
  width: min(960px, calc(100% - 48px));
  margin: 36px auto 64px;
  background: var(--paper);
  box-shadow: var(--shadow);
  padding: 56px 64px 48px;
  border-radius: 18px;
}
.report-header { margin-bottom: 36px; }
.eyebrow {
  color: var(--accent-ink);
  font: 700 12px/1.4 var(--mono);
  letter-spacing: .12em;
  text-transform: uppercase;
}
h1, h2, h3, h4 { line-height: 1.25; }
h1 {
  max-width: 920px;
  margin: 12px 0 14px;
  font: 800 clamp(30px, 4.2vw, 48px)/1.18 var(--sans);
  letter-spacing: -.02em;
}
.chapter { margin: 0; padding-top: 30px; border-top: 1px solid var(--line); font: 800 27px/1.25 var(--sans); letter-spacing: -.015em; }
.block-title { margin: 0 0 14px; font: 700 19px/1.3 var(--sans); letter-spacing: -.005em; }
.item-title { margin: 0 0 10px; font: 600 17px/1.35 var(--sans); }
p { margin: 0 0 14px; }
.deck { max-width: 760px; color: var(--muted); font-size: 17px; line-height: 1.6; }
.meta { display: flex; flex-wrap: wrap; gap: 8px 20px; margin-top: 20px; color: var(--muted); font-size: 13px; }
.toc { position: sticky; top: 0; z-index: 5; display: flex; gap: 18px; padding: 14px 0; margin: -12px 0 0; overflow-x: auto; scrollbar-width: none; background: var(--paper); border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
.toc::-webkit-scrollbar { display: none; }
.toc a { flex: none; color: var(--muted); font-size: 13px; text-decoration: none; white-space: nowrap; }
.toc a:hover, .toc a[aria-current="true"] { color: var(--accent-ink); }
.toc a[aria-current="true"] { font-weight: 700; }
.answer {
  margin: 28px 0;
  padding: 24px 28px;
  background: var(--accent-soft);
  border-radius: 14px;
}
.answer .label, .section-kicker { margin-bottom: 8px; color: var(--accent-ink); font: 700 12px/1.4 var(--mono); letter-spacing: .08em; text-transform: uppercase; }
.answer p { max-width: 900px; margin: 0; font: 700 21px/1.7 var(--sans); }
.answer .pill-row { margin-top: 14px; }
.block { margin: 38px 0; scroll-margin-top: 68px; }
.block.chapter-head { margin: 60px 0 -8px; }
.chapter-fold { margin: 60px 0 38px; }
.chapter-fold > summary { display: flex; align-items: baseline; justify-content: space-between; gap: 16px; padding-top: 30px; border-top: 1px solid var(--line); cursor: pointer; list-style: none; }
.chapter-fold > summary::-webkit-details-marker { display: none; }
.chapter-fold > summary .chapter { flex: 1; padding-top: 0; border-top: 0; }
.chapter-fold > summary::after { content: "+"; color: var(--muted); font: 400 26px/1.25 var(--mono); }
.chapter-fold[open] > summary::after { content: "\2212"; }
.block > p, .prose { max-width: 800px; }
.findings ol { margin: 0; padding: 0; list-style: none; counter-reset: finding; }
.findings li { position: relative; padding: 12px 0 12px 44px; border-bottom: 1px solid var(--line); counter-increment: finding; }
.findings li:last-child { border-bottom: 0; }
.findings li::before { content: counter(finding, decimal-leading-zero); position: absolute; left: 0; color: var(--accent-ink); font: 700 13px/1.8 var(--mono); }
.metrics, .grid { display: grid; gap: 12px; }
.grid-row { display: flex; gap: 12px; }
.grid-row > * { flex: 1 1 0; min-width: 0; }
.metric { padding: 18px; background: var(--paper); border: 1px solid var(--line); border-radius: 14px; }
.metric .value { display: block; font: 800 28px/1.2 var(--sans); font-variant-numeric: tabular-nums; letter-spacing: -.01em; }
.metric .label { display: block; margin-top: 8px; color: var(--muted); font-size: 13px; }
.metric .note { display: block; margin-top: 6px; color: var(--accent-ink); font-size: 12px; }
.metric .metric-pill { margin-top: 10px; }
.metric .pill { max-width: 100%; white-space: normal; text-align: left; border-radius: 12px; }
.metric[class*="tone-"] { border-color: transparent; }
.metric.tone-good { background: var(--good-soft); }
.metric.tone-good .value { color: var(--good); }
.metric.tone-medium { background: var(--warn-soft); }
.metric.tone-medium .value { color: var(--warn); }
.metric.tone-bad { background: var(--bad-soft); }
.metric.tone-bad .value { color: var(--bad); }
.callout { padding: 18px 22px; background: var(--accent-soft); border-radius: 14px; }
.callout.good { background: var(--good-soft); }
.callout.good .section-kicker { color: var(--good); }
.callout.warn { background: var(--warn-soft); }
.callout.warn .section-kicker { color: var(--warn); }
.callout.bad { background: var(--bad-soft); }
.callout.bad .section-kicker { color: var(--bad); }
.callout p:last-child { margin-bottom: 0; }
.card { padding: 20px; border: 1px solid var(--line); border-radius: 14px; }
.card > :last-child { margin-bottom: 0; }
.card .pill-row { margin-top: 12px; }
.pill-row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
.pill {
  display: inline-flex;
  align-items: center;
  padding: 2px 10px;
  border-radius: 999px;
  background: var(--soft);
  color: var(--ink);
  font: 700 0.86em/1.55 var(--sans);
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
  vertical-align: baseline;
}
p .pill, li .pill { margin: 0 2px; padding: 1px 10px; line-height: 1.45; }
.em-accent { color: var(--accent-ink); font-weight: 600; }
.em-tone { font-weight: 600; }
strong.em-accent, strong.em-tone { font-weight: 700; }
.em-tone.tone-good { color: var(--good); }
.em-tone.tone-medium { color: var(--warn); }
.em-tone.tone-bad { color: var(--bad); }
.pill.tone-good { background: var(--good-soft); color: var(--good); }
.pill.tone-medium { background: var(--warn-soft); color: var(--warn); }
.pill.tone-bad { background: var(--bad-soft); color: var(--bad); }
.answer .pill, .callout .pill, .metric[class*="tone-"] .pill { background: var(--paper); color: var(--accent-ink); }
.answer .pill.tone-good, .callout .pill.tone-good, .metric[class*="tone-"] .pill.tone-good { background: var(--paper); color: var(--good); }
.answer .pill.tone-medium, .callout .pill.tone-medium, .metric[class*="tone-"] .pill.tone-medium { background: var(--paper); color: var(--warn); }
.answer .pill.tone-bad, .callout .pill.tone-bad, .metric[class*="tone-"] .pill.tone-bad { background: var(--paper); color: var(--bad); }
.status { display: inline-flex; align-items: center; padding: 2px 10px; margin-bottom: 10px; border-radius: 999px; background: var(--soft); color: var(--muted); font: 700 11px/1.6 var(--mono); letter-spacing: .03em; }
.status.accepted, .status.done { color: var(--good); background: var(--good-soft); }
.status.proposed, .status.open { color: var(--warn); background: var(--warn-soft); }
.status.rejected, .status.blocked { color: var(--bad); background: var(--bad-soft); }
.table-wrap { max-width: 100%; overflow-x: auto; border: 1px solid var(--line); border-radius: 12px; }
table { width: 100%; border-collapse: collapse; font-size: 14px; }
th, td { padding: 12px 14px; border-bottom: 1px solid var(--line); text-align: left; vertical-align: middle; }
th { background: var(--soft); color: var(--muted); font: 700 12px/1.4 var(--sans); }
tr:last-child td { border-bottom: 0; }
@media (min-width: 721px) { .table-wrap th:first-child, .table-wrap td:first-child { min-width: 7.5em; } }
th.num, td.num { text-align: right; font-variant-numeric: tabular-nums; }
th.col-key { color: var(--accent-ink); background: var(--accent-soft); }
tr.row-total td, .table-wrap tr.row-total td:first-child { background: var(--soft); font-weight: 700; }
td.cell-strong { font-weight: 700; color: var(--ink); }
td.cell-spark { padding: 6px 10px; width: 1%; white-space: nowrap; }
td.tone-good { font-weight: 700; color: var(--good); background: var(--good-soft); }
td.tone-medium { font-weight: 700; color: var(--warn); background: var(--warn-soft); }
td.tone-bad { font-weight: 700; color: var(--bad); background: var(--bad-soft); }
.sparkline { display: inline-block; vertical-align: middle; }
.sparkline polyline { fill: none; stroke: var(--muted); stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.sparkline circle { fill: var(--muted); }
.sparkline.tone-good polyline { stroke: var(--good-strong, var(--good)); }
.sparkline.tone-good circle { fill: var(--good-strong, var(--good)); }
.sparkline.tone-medium polyline { stroke: var(--warn-strong, var(--warn)); }
.sparkline.tone-medium circle { fill: var(--warn-strong, var(--warn)); }
.sparkline.tone-bad polyline { stroke: var(--bad-strong, var(--bad)); }
.sparkline.tone-bad circle { fill: var(--bad-strong, var(--bad)); }
.caption { margin-top: 10px; color: var(--muted); font-size: 13px; }
.figure { margin: 0; }
.figure img { display: block; max-width: 100%; max-height: 85vh; width: auto; height: auto; margin: 0 auto; border-radius: 10px; }
.chart { width: 100%; min-width: 0; overflow-x: auto; }
.chart svg { display: block; width: 100%; height: auto; min-width: 480px; }
.chart text { font-family: var(--sans); fill: var(--ink); }
.chart .axis, .chart .gridline { stroke: var(--line); }
.chart .gridline { stroke-dasharray: 3 5; }
.chart .axis-label, .chart .value-label { fill: var(--muted); font-size: 12px; }
.chart .bar-value { fill: var(--muted); font-size: 11px; font-weight: 600; }
.chart .series-1 { fill: var(--chart-1); stroke: var(--chart-1); }
.chart .series-2 { fill: var(--chart-2); stroke: var(--chart-2); }
.chart .series-3 { fill: var(--chart-3); stroke: var(--chart-3); }
.chart .series-4 { fill: var(--chart-4); stroke: var(--chart-4); }
.chart .series-5 { fill: var(--chart-5); stroke: var(--chart-5); }
.chart .series-6 { fill: var(--chart-6); stroke: var(--chart-6); }
.chart .line { fill: none; stroke-width: 2.5; }
.chart .point { stroke-width: 0; }
.chart .end-label { stroke: none; font-size: 12px; font-weight: 700; }
.svg-figure { display: block; width: 100%; height: auto; min-width: 520px; }
.svg-figure text { font-family: var(--sans); fill: var(--ink); }
.svg-figure .axis, .svg-figure .gridline { stroke: var(--line); }
.svg-figure .gridline { stroke-dasharray: 3 5; }
.svg-figure .axis-label { fill: var(--muted); font-size: 12px; }
.svg-figure .value-label { fill: var(--ink); font-size: 13px; font-weight: 700; }
.donut path[class^="series-"] { stroke: var(--paper); stroke-width: 1.5; }
.svg-figure .donut-total { font-size: 22px; font-weight: 800; }
.donut-wrap { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 16px 40px; padding: 8px 0; }
.donut .svg-figure { flex: none; width: 220px; min-width: 0; }
.donut-legend { flex: 0 1 auto; display: grid; grid-template-columns: auto auto auto; gap: 10px 12px; align-items: center; margin: 0; padding: 0; list-style: none; font-size: 14px; }
.donut-legend li { display: contents; }
.donut-legend .swatch { width: 12px; height: 12px; border-radius: 3px; }
.donut-legend .donut-value { color: var(--muted); font-variant-numeric: tabular-nums; text-align: right; }
.swatch.series-1, .hbar-fill.series-1 { background: var(--chart-1); }
.swatch.series-2 { background: var(--chart-2); }
.swatch.series-3 { background: var(--chart-3); }
.swatch.series-4 { background: var(--chart-4); }
.swatch.series-5 { background: var(--chart-5); }
.swatch.series-6 { background: var(--chart-6); }
.hbars { display: grid; gap: 12px; margin: 0; padding: 8px 0; list-style: none; font-size: 14px; }
.hbars li { display: grid; grid-template-columns: minmax(0, min(var(--label-w), 34%)) minmax(0, 1fr) var(--value-w); gap: 12px; align-items: center; }
.hbar-label { text-align: right; line-height: 1.35; overflow-wrap: anywhere; }
.hbar-track { position: relative; display: flex; height: 16px; border-radius: 4px; background: linear-gradient(var(--line), var(--line)) center / 100% 1px no-repeat; }
.hbar-fill { display: block; min-width: 2px; height: 100%; border-radius: 4px; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
.hbar-value { color: var(--muted); font-weight: 600; font-variant-numeric: tabular-nums; white-space: nowrap; }
.hbars.diverging .hbar-track { background: none; }
.hbars.diverging .hbar-track::after { content: ""; position: absolute; top: -6px; bottom: -6px; left: var(--neg); width: 1px; background: var(--muted); }
.hbar-half { display: flex; flex: 1 1 0; min-width: 0; }
.hbar-half.negative { flex: 0 0 var(--neg); justify-content: flex-end; }
.hbar-fill.tone-good { background: var(--good-strong, var(--good)); }
.hbar-fill.tone-bad { background: var(--bad-strong, var(--bad)); }
.hbar-fill.tone-neutral { background: var(--muted); }
.hbar-value.tone-good { color: var(--good); }
.hbar-value.tone-bad { color: var(--bad); }
details.data-details { margin-top: 8px; color: var(--muted); font-size: 13px; }
details.data-details summary { width: fit-content; margin-left: auto; cursor: pointer; color: var(--muted); font-size: 12px; }
details.data-details[open] summary { margin-bottom: 8px; }
.timeline, .steps { margin: 0; padding: 0; list-style: none; }
.timeline li { display: grid; grid-template-columns: min(var(--date-w), 40%) 20px 1fr; gap: 14px; padding: 12px 0; }
.timeline .date { color: var(--muted); font: 600 13px/1.7 var(--mono); }
.timeline .dot { position: relative; }
.timeline .dot::before { content: ""; position: absolute; top: 8px; left: 5px; width: 9px; height: 9px; border-radius: 50%; background: var(--accent); }
.timeline .dot::after { content: ""; position: absolute; top: 22px; bottom: -22px; left: 9px; width: 1px; background: var(--line); }
.timeline li:last-child .dot::after { display: none; }
.steps { counter-reset: step; }
.steps li { position: relative; padding: 12px 0 12px 52px; counter-increment: step; }
.steps li::before { content: counter(step); position: absolute; left: 0; top: 12px; display: grid; place-items: center; width: 30px; height: 30px; border-radius: 50%; background: var(--accent-soft); color: var(--accent-ink); font: 700 13px/1 var(--mono); }
.quote { position: relative; margin: 0; padding: 4px 0 4px 56px; font: 700 22px/1.5 var(--sans); }
.quote::before { content: "\201C"; position: absolute; left: 0; top: -12px; color: var(--accent); font: 700 72px/1 Georgia, serif; }
.questions ul { margin: 0; padding: 0; list-style: none; }
.questions li { position: relative; padding: 10px 0 10px 36px; border-bottom: 1px solid var(--line); }
.questions li:last-child { border-bottom: 0; }
.questions li::before { content: "?"; position: absolute; left: 0; top: 11px; display: grid; place-items: center; width: 22px; height: 22px; border-radius: 50%; background: var(--warn-soft); color: var(--warn); font: 700 13px/1 var(--mono); }
.questions .section-kicker { color: var(--warn); }
[data-theme="editorial"] h1, [data-theme="editorial"] .chapter, [data-theme="editorial"] .answer p, [data-theme="editorial"] .quote { font-family: var(--serif); }
.quote footer { margin-top: 10px; color: var(--muted); font: 13px/1.5 var(--sans); }
.sources li, .limitations li { margin: 8px 0; }
.sources, .limitations { color: var(--muted); font-size: 14px; }
.report-footer { margin-top: 48px; padding-top: 18px; border-top: 1px solid var(--line); color: var(--muted); font-size: 12px; }
@media (max-width: 720px) {
  .report { width: 100%; margin: 0; padding: 32px 20px; border-radius: 0; box-shadow: none; }
  h1 { font-size: 30px; }
  .answer p { font-size: 19px; }
  .deck { font-size: 16px; }
  .timeline li { grid-template-columns: min(var(--date-w), 40%) 16px 1fr; gap: 8px; }
  .quote { padding-left: 44px; font-size: 20px; }
  .quote::before { font-size: 60px; }
  .grid-row { flex-wrap: wrap; }
  .grid .grid-row > * { flex-basis: 100%; }
  .metrics .grid-row > * { flex-basis: calc(50% - 6px); }
  th, td { padding: 10px; }
  .table-wrap th, .table-wrap td { min-width: 96px; }
  .table-wrap th.num, .table-wrap td.num { min-width: 60px; }
  .table-wrap th:first-child, .table-wrap td:first-child:not([class*="tone-"]) { position: sticky; left: 0; z-index: 1; max-width: 38vw; background: var(--paper); box-shadow: 1px 0 0 var(--line); }
  .table-wrap th:first-child { background: var(--soft); }
  table.stacked thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
  table.stacked, table.stacked tbody, table.stacked tr { display: block; }
  table.stacked tr { padding: 12px 14px; border-bottom: 1px solid var(--line); }
  table.stacked tr:last-child { border-bottom: 0; }
  table.stacked td, table.stacked td:first-child:not([class*="tone-"]) { position: static; display: flex; gap: 10px; align-items: baseline; min-width: 0; max-width: none; padding: 3px 0; border: 0; box-shadow: none; background: none; text-align: left; }
  table.stacked td::before { content: attr(data-label); flex: 0 0 4.5em; color: var(--muted); font-size: 12px; }
  table.stacked td:first-child { margin-bottom: 4px; font-weight: 600; }
  table.stacked td:first-child::before { display: none; }
  .chart svg { min-width: 640px; }
  .hbars { font-size: 13px; }
  .hbars li { gap: 8px; }
}
@media (max-width: 340px) {
  .metrics .grid-row > * { flex-basis: 100%; }
}
@media (max-width: 390px) {
  .timeline li { grid-template-columns: 1fr; gap: 2px; }
  .timeline .dot { display: none; }
}
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  *, *::before, *::after { animation-duration: .01ms !important; transition-duration: .01ms !important; }
}
@media print {
  :root, [data-theme="contrast"] { --bg: #fff; --paper: #fff; --ink: #000; --muted: #444; --line: #bbb; --soft: #f4f4f4; --accent: #333; --accent-ink: #000; --accent-soft: #f4f4f4; --shadow: none; }
  body { background: white; }
  .report { width: 100%; margin: 0; padding: 0; box-shadow: none; }
  .toc { display: none; }
  .block, figure, table, .callout, .metric { break-inside: avoid; }
  details.data-details > * { display: block !important; }
  .chapter-fold > summary::after { display: none; }
  a[href^="http"]::after { content: " (" attr(href) ")"; font-size: 11px; word-break: break-all; }
}

</style>
</head>
<body>
<main class="report"><header class="report-header"><div class="eyebrow">MEETING RECAP</div><h1>报告 Skill 首次方案评审会</h1><p class="deck">区分已确认决定、待办事项与仍需验证的问题。</p><div class="meta"><span>日期：2026-11-26</span><span>参会：产品与工程代表</span></div></header><nav class="toc" aria-label="报告目录"><a href="#block-1">已确认决定</a><a href="#block-2">讨论中的提案</a><a href="#block-3">行动项</a><a href="#block-4">未决问题</a><a href="#sources">来源</a><a href="#limitations">局限与说明</a></nav><section class="answer" aria-label="核心结论"><div class="label">核心结论</div><p>会议确认先交付离线可用的单文件渲染器，图片托管和公开分享均作为显式可选能力。</p></section><section class="block" id="block-1"><h2 class="block-title">已确认决定</h2><div class="grid"><div class="grid-row"><article class="card"><span class="status accepted">已确认</span><h3 class="item-title">渲染器随包交付</h3><p>CSS、JavaScript、SVG 和构建脚本均放在 Skill 内。</p></article><article class="card"><span class="status accepted">已确认</span><h3 class="item-title">默认离线生成</h3><p>没有图床配置时仍能生成完整 HTML。</p></article></div></div></section><section class="block" id="block-2"><h2 class="block-title">讨论中的提案</h2><div class="grid"><div class="grid-row"><article class="card"><span class="status proposed">提案</span><h3 class="item-title">匿名公共图床</h3><p>仅作为用户明确选择的后端，不做静默降级。</p></article></div></div></section><section class="block" id="block-3"><h2 class="block-title">行动项</h2><div class="table-wrap"><table class="stacked"><thead><tr><th scope="col">行动项</th><th scope="col">负责人</th><th scope="col">截止时间</th><th scope="col">状态</th></tr></thead><tbody><tr><td>完成四类报告 fixture 与浏览器检查</td><td data-label="负责人">工程</td><td data-label="截止时间">本周内</td><td data-label="状态"><span class="pill tone-medium">待办</span></td></tr><tr><td>复核公开分享时的隐私提示</td><td data-label="负责人">产品</td><td data-label="截止时间">未明确</td><td data-label="状态"><span class="pill tone-medium">待办</span></td></tr></tbody></table></div></section><section class="block" id="block-4"><aside class="questions"><div class="section-kicker">待确认问题</div><ul><li>QuickShare 对超大内联图片的实际限制仍需通过真实服务验证。</li><li>复杂关系图是否需要随包 vendor 图解库尚无结论。</li></ul></aside></section><section class="block sources" id="sources"><h2 class="block-title">来源</h2><ul><li>方案评审会议记录</li></ul></section><section class="block limitations" id="limitations"><h2 class="block-title">局限与说明</h2><ul><li>部分行动项未指定截止日期，报告保留为未明确。</li></ul></section><footer class="report-footer">报告 Skill 首次方案评审会 · 日期：2026-11-26 · 参会：产品与工程代表</footer></main>
<script>
(() => {
  "use strict";
  const bar = document.querySelector(".toc");
  const links = bar ? [...bar.querySelectorAll("a[href^='#']")] : [];
  const sections = links.map(link => document.getElementById(link.getAttribute("href").slice(1)));
  if (!links.length || sections.includes(null)) return;
  let active = null;
  const update = () => {
    // The current section is the last one whose top has passed under the contents bar;
    // this also holds right after a contents link jumps to a section.
    const line = bar.getBoundingClientRect().bottom + 40;
    let index = -1;
    sections.forEach((section, position) => { if (section.getBoundingClientRect().top <= line) index = position; });
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) index = sections.length - 1;
    const current = index < 0 ? null : links[index];
    if (current === active) return;
    if (active) active.removeAttribute("aria-current");
    active = current;
    if (!current) return;
    current.setAttribute("aria-current", "true");
    bar.scrollTo({ left: current.offsetLeft - bar.clientWidth / 3 });
  };
  // A folded chapter opens when its contents link is used, and everything opens for print.
  links.forEach((link, position) => link.addEventListener("click", () => { if (sections[position].tagName === "DETAILS") sections[position].open = true; }));
  addEventListener("beforeprint", () => document.querySelectorAll("details").forEach(fold => { fold.open = true; }));
  let queued = false;
  const schedule = () => {
    if (queued) return;
    queued = true;
    requestAnimationFrame(() => { queued = false; update(); });
  };
  addEventListener("scroll", schedule, { passive: true });
  addEventListener("resize", schedule);
  update();
})();

</script>
</body>
</html>


### Variant B

# 方案评审会

决定先交付渲染器。后续完成测试和隐私复核。

## Case: discussion_visual_report

Prompt: 把图片资源策略讨论整理成方案对比和共识报告。

Rubric:
- `semantic_report` (2.0): Deliver a real semantic HTML report with a conclusion-first answer and limitations.
- `offline_safe` (2.0): Keep scripts and essential resources self-contained without active network APIs or placeholder content.
- `discussion_tradeoffs` (2.0): Preserve all four resource options, trade-offs, consensus, and open validation questions.

### Variant A

<!doctype html>
<html lang="zh-CN" data-theme="editorial">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="将分散讨论整理为方案、取舍、共识和后续验证。">
<title>图片资源策略讨论复盘</title>
<style>
:root {
  color-scheme: light;
  --bg: #f5f3ee;
  --paper: #fffefb;
  --ink: #17222b;
  --muted: #5c6870;
  --line: #d9ddd9;
  --soft: #ecefe9;
  --accent: #b24c32;
  --accent-ink: #8d3522;
  --accent-soft: #f7e8e1;
  --good: #24715a;
  --warn: #946200;
  --bad: #a13d3d;
  --good-soft: #e7f2ee;
  --warn-soft: #f8f0dc;
  --bad-soft: #f6e6e4;
  --chart-1: #173f5f;
  --chart-2: #b24c32;
  --chart-3: #24715a;
  --chart-4: #807365;
  --chart-5: #b98a2f;
  --chart-6: #6d5f94;
  --shadow: 0 12px 36px rgba(23, 34, 43, .06);
  --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", Arial, sans-serif;
  --serif: Georgia, "Songti SC", "Source Han Serif SC", "Noto Serif CJK SC", "STSong", "SimSun", serif;
  --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}
[data-theme="brief"] {
  --bg: #f4f7fa;
  --paper: #ffffff;
  --ink: #142c44;
  --muted: #566a7d;
  --line: #d7e0e8;
  --soft: #eaf0f5;
  --accent: #166b87;
  --accent-ink: #105167;
  --accent-soft: #e1f0f4;
  --good-soft: #e4f1ee;
  --warn-soft: #fbf0d9;
  --bad: #b23b3b;
  --bad-soft: #f8e4e2;
  --chart-1: #166b87;
  --chart-2: #c45d37;
  --shadow: 0 10px 30px rgba(20, 44, 68, .06);
}
[data-theme="ddmc"] {
  --bg: #f2f8f8;
  --paper: #ffffff;
  --ink: #153c3c;
  --muted: #536f6f;
  --line: #cde3e3;
  --soft: #e5f4f4;
  --accent: #009999;
  --accent-ink: #006b6b;
  --accent-soft: #e1f3f3;
  --good: #007c7c;
  --warn: #a94b08;
  --bad: #a92e2a;
  --good-strong: #009999;
  --warn-strong: #f37021;
  --bad-strong: #b5322e;
  --good-soft: #e1f3f3;
  --warn-soft: #fff1e5;
  --bad-soft: #fbeaea;
  --chart-1: #009999;
  --chart-2: #f37021;
  --chart-3: #b5322e;
  --chart-4: #647d7d;
  --chart-5: #7cc4c4;
  --chart-6: #f6b98c;
  --shadow: 0 12px 34px rgba(21, 60, 60, .07);
}
[data-theme="contrast"] {
  color-scheme: dark;
  --bg: #11161b;
  --paper: #192127;
  --ink: #edf2f2;
  --muted: #afbbbd;
  --line: #354148;
  --soft: #232e34;
  --accent: #f19a72;
  --accent-ink: #ffb08c;
  --accent-soft: #283740;
  --good: #74c7a9;
  --warn: #e6bd68;
  --bad: #ed9292;
  --good-soft: #1f3a33;
  --warn-soft: #3d3320;
  --bad-soft: #3f2626;
  --chart-1: #8fc5df;
  --chart-2: #f19a72;
  --chart-3: #74c7a9;
  --chart-4: #c0b2a3;
  --chart-5: #e6bd68;
  --chart-6: #b9a6e6;
  --shadow: 0 14px 40px rgba(0, 0, 0, .2);
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: var(--sans);
  font-size: 16px;
  line-height: 1.7;
  -webkit-font-smoothing: antialiased;
}
a { color: var(--accent-ink); text-underline-offset: 3px; }
a:focus-visible, button:focus-visible, summary:focus-visible {
  outline: 3px solid var(--accent);
  outline-offset: 3px;
}
.report {
  width: min(960px, calc(100% - 48px));
  margin: 36px auto 64px;
  background: var(--paper);
  box-shadow: var(--shadow);
  padding: 56px 64px 48px;
  border-radius: 18px;
}
.report-header { margin-bottom: 36px; }
.eyebrow {
  color: var(--accent-ink);
  font: 700 12px/1.4 var(--mono);
  letter-spacing: .12em;
  text-transform: uppercase;
}
h1, h2, h3, h4 { line-height: 1.25; }
h1 {
  max-width: 920px;
  margin: 12px 0 14px;
  font: 800 clamp(30px, 4.2vw, 48px)/1.18 var(--sans);
  letter-spacing: -.02em;
}
.chapter { margin: 0; padding-top: 30px; border-top: 1px solid var(--line); font: 800 27px/1.25 var(--sans); letter-spacing: -.015em; }
.block-title { margin: 0 0 14px; font: 700 19px/1.3 var(--sans); letter-spacing: -.005em; }
.item-title { margin: 0 0 10px; font: 600 17px/1.35 var(--sans); }
p { margin: 0 0 14px; }
.deck { max-width: 760px; color: var(--muted); font-size: 17px; line-height: 1.6; }
.meta { display: flex; flex-wrap: wrap; gap: 8px 20px; margin-top: 20px; color: var(--muted); font-size: 13px; }
.toc { position: sticky; top: 0; z-index: 5; display: flex; gap: 18px; padding: 14px 0; margin: -12px 0 0; overflow-x: auto; scrollbar-width: none; background: var(--paper); border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
.toc::-webkit-scrollbar { display: none; }
.toc a { flex: none; color: var(--muted); font-size: 13px; text-decoration: none; white-space: nowrap; }
.toc a:hover, .toc a[aria-current="true"] { color: var(--accent-ink); }
.toc a[aria-current="true"] { font-weight: 700; }
.answer {
  margin: 28px 0;
  padding: 24px 28px;
  background: var(--accent-soft);
  border-radius: 14px;
}
.answer .label, .section-kicker { margin-bottom: 8px; color: var(--accent-ink); font: 700 12px/1.4 var(--mono); letter-spacing: .08em; text-transform: uppercase; }
.answer p { max-width: 900px; margin: 0; font: 700 21px/1.7 var(--sans); }
.answer .pill-row { margin-top: 14px; }
.block { margin: 38px 0; scroll-margin-top: 68px; }
.block.chapter-head { margin: 60px 0 -8px; }
.chapter-fold { margin: 60px 0 38px; }
.chapter-fold > summary { display: flex; align-items: baseline; justify-content: space-between; gap: 16px; padding-top: 30px; border-top: 1px solid var(--line); cursor: pointer; list-style: none; }
.chapter-fold > summary::-webkit-details-marker { display: none; }
.chapter-fold > summary .chapter { flex: 1; padding-top: 0; border-top: 0; }
.chapter-fold > summary::after { content: "+"; color: var(--muted); font: 400 26px/1.25 var(--mono); }
.chapter-fold[open] > summary::after { content: "\2212"; }
.block > p, .prose { max-width: 800px; }
.findings ol { margin: 0; padding: 0; list-style: none; counter-reset: finding; }
.findings li { position: relative; padding: 12px 0 12px 44px; border-bottom: 1px solid var(--line); counter-increment: finding; }
.findings li:last-child { border-bottom: 0; }
.findings li::before { content: counter(finding, decimal-leading-zero); position: absolute; left: 0; color: var(--accent-ink); font: 700 13px/1.8 var(--mono); }
.metrics, .grid { display: grid; gap: 12px; }
.grid-row { display: flex; gap: 12px; }
.grid-row > * { flex: 1 1 0; min-width: 0; }
.metric { padding: 18px; background: var(--paper); border: 1px solid var(--line); border-radius: 14px; }
.metric .value { display: block; font: 800 28px/1.2 var(--sans); font-variant-numeric: tabular-nums; letter-spacing: -.01em; }
.metric .label { display: block; margin-top: 8px; color: var(--muted); font-size: 13px; }
.metric .note { display: block; margin-top: 6px; color: var(--accent-ink); font-size: 12px; }
.metric .metric-pill { margin-top: 10px; }
.metric .pill { max-width: 100%; white-space: normal; text-align: left; border-radius: 12px; }
.metric[class*="tone-"] { border-color: transparent; }
.metric.tone-good { background: var(--good-soft); }
.metric.tone-good .value { color: var(--good); }
.metric.tone-medium { background: var(--warn-soft); }
.metric.tone-medium .value { color: var(--warn); }
.metric.tone-bad { background: var(--bad-soft); }
.metric.tone-bad .value { color: var(--bad); }
.callout { padding: 18px 22px; background: var(--accent-soft); border-radius: 14px; }
.callout.good { background: var(--good-soft); }
.callout.good .section-kicker { color: var(--good); }
.callout.warn { background: var(--warn-soft); }
.callout.warn .section-kicker { color: var(--warn); }
.callout.bad { background: var(--bad-soft); }
.callout.bad .section-kicker { color: var(--bad); }
.callout p:last-child { margin-bottom: 0; }
.card { padding: 20px; border: 1px solid var(--line); border-radius: 14px; }
.card > :last-child { margin-bottom: 0; }
.card .pill-row { margin-top: 12px; }
.pill-row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
.pill {
  display: inline-flex;
  align-items: center;
  padding: 2px 10px;
  border-radius: 999px;
  background: var(--soft);
  color: var(--ink);
  font: 700 0.86em/1.55 var(--sans);
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
  vertical-align: baseline;
}
p .pill, li .pill { margin: 0 2px; padding: 1px 10px; line-height: 1.45; }
.em-accent { color: var(--accent-ink); font-weight: 600; }
.em-tone { font-weight: 600; }
strong.em-accent, strong.em-tone { font-weight: 700; }
.em-tone.tone-good { color: var(--good); }
.em-tone.tone-medium { color: var(--warn); }
.em-tone.tone-bad { color: var(--bad); }
.pill.tone-good { background: var(--good-soft); color: var(--good); }
.pill.tone-medium { background: var(--warn-soft); color: var(--warn); }
.pill.tone-bad { background: var(--bad-soft); color: var(--bad); }
.answer .pill, .callout .pill, .metric[class*="tone-"] .pill { background: var(--paper); color: var(--accent-ink); }
.answer .pill.tone-good, .callout .pill.tone-good, .metric[class*="tone-"] .pill.tone-good { background: var(--paper); color: var(--good); }
.answer .pill.tone-medium, .callout .pill.tone-medium, .metric[class*="tone-"] .pill.tone-medium { background: var(--paper); color: var(--warn); }
.answer .pill.tone-bad, .callout .pill.tone-bad, .metric[class*="tone-"] .pill.tone-bad { background: var(--paper); color: var(--bad); }
.status { display: inline-flex; align-items: center; padding: 2px 10px; margin-bottom: 10px; border-radius: 999px; background: var(--soft); color: var(--muted); font: 700 11px/1.6 var(--mono); letter-spacing: .03em; }
.status.accepted, .status.done { color: var(--good); background: var(--good-soft); }
.status.proposed, .status.open { color: var(--warn); background: var(--warn-soft); }
.status.rejected, .status.blocked { color: var(--bad); background: var(--bad-soft); }
.table-wrap { max-width: 100%; overflow-x: auto; border: 1px solid var(--line); border-radius: 12px; }
table { width: 100%; border-collapse: collapse; font-size: 14px; }
th, td { padding: 12px 14px; border-bottom: 1px solid var(--line); text-align: left; vertical-align: middle; }
th { background: var(--soft); color: var(--muted); font: 700 12px/1.4 var(--sans); }
tr:last-child td { border-bottom: 0; }
@media (min-width: 721px) { .table-wrap th:first-child, .table-wrap td:first-child { min-width: 7.5em; } }
th.num, td.num { text-align: right; font-variant-numeric: tabular-nums; }
th.col-key { color: var(--accent-ink); background: var(--accent-soft); }
tr.row-total td, .table-wrap tr.row-total td:first-child { background: var(--soft); font-weight: 700; }
td.cell-strong { font-weight: 700; color: var(--ink); }
td.cell-spark { padding: 6px 10px; width: 1%; white-space: nowrap; }
td.tone-good { font-weight: 700; color: var(--good); background: var(--good-soft); }
td.tone-medium { font-weight: 700; color: var(--warn); background: var(--warn-soft); }
td.tone-bad { font-weight: 700; color: var(--bad); background: var(--bad-soft); }
.sparkline { display: inline-block; vertical-align: middle; }
.sparkline polyline { fill: none; stroke: var(--muted); stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.sparkline circle { fill: var(--muted); }
.sparkline.tone-good polyline { stroke: var(--good-strong, var(--good)); }
.sparkline.tone-good circle { fill: var(--good-strong, var(--good)); }
.sparkline.tone-medium polyline { stroke: var(--warn-strong, var(--warn)); }
.sparkline.tone-medium circle { fill: var(--warn-strong, var(--warn)); }
.sparkline.tone-bad polyline { stroke: var(--bad-strong, var(--bad)); }
.sparkline.tone-bad circle { fill: var(--bad-strong, var(--bad)); }
.caption { margin-top: 10px; color: var(--muted); font-size: 13px; }
.figure { margin: 0; }
.figure img { display: block; max-width: 100%; max-height: 85vh; width: auto; height: auto; margin: 0 auto; border-radius: 10px; }
.chart { width: 100%; min-width: 0; overflow-x: auto; }
.chart svg { display: block; width: 100%; height: auto; min-width: 480px; }
.chart text { font-family: var(--sans); fill: var(--ink); }
.chart .axis, .chart .gridline { stroke: var(--line); }
.chart .gridline { stroke-dasharray: 3 5; }
.chart .axis-label, .chart .value-label { fill: var(--muted); font-size: 12px; }
.chart .bar-value { fill: var(--muted); font-size: 11px; font-weight: 600; }
.chart .series-1 { fill: var(--chart-1); stroke: var(--chart-1); }
.chart .series-2 { fill: var(--chart-2); stroke: var(--chart-2); }
.chart .series-3 { fill: var(--chart-3); stroke: var(--chart-3); }
.chart .series-4 { fill: var(--chart-4); stroke: var(--chart-4); }
.chart .series-5 { fill: var(--chart-5); stroke: var(--chart-5); }
.chart .series-6 { fill: var(--chart-6); stroke: var(--chart-6); }
.chart .line { fill: none; stroke-width: 2.5; }
.chart .point { stroke-width: 0; }
.chart .end-label { stroke: none; font-size: 12px; font-weight: 700; }
.svg-figure { display: block; width: 100%; height: auto; min-width: 520px; }
.svg-figure text { font-family: var(--sans); fill: var(--ink); }
.svg-figure .axis, .svg-figure .gridline { stroke: var(--line); }
.svg-figure .gridline { stroke-dasharray: 3 5; }
.svg-figure .axis-label { fill: var(--muted); font-size: 12px; }
.svg-figure .value-label { fill: var(--ink); font-size: 13px; font-weight: 700; }
.donut path[class^="series-"] { stroke: var(--paper); stroke-width: 1.5; }
.svg-figure .donut-total { font-size: 22px; font-weight: 800; }
.donut-wrap { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 16px 40px; padding: 8px 0; }
.donut .svg-figure { flex: none; width: 220px; min-width: 0; }
.donut-legend { flex: 0 1 auto; display: grid; grid-template-columns: auto auto auto; gap: 10px 12px; align-items: center; margin: 0; padding: 0; list-style: none; font-size: 14px; }
.donut-legend li { display: contents; }
.donut-legend .swatch { width: 12px; height: 12px; border-radius: 3px; }
.donut-legend .donut-value { color: var(--muted); font-variant-numeric: tabular-nums; text-align: right; }
.swatch.series-1, .hbar-fill.series-1 { background: var(--chart-1); }
.swatch.series-2 { background: var(--chart-2); }
.swatch.series-3 { background: var(--chart-3); }
.swatch.series-4 { background: var(--chart-4); }
.swatch.series-5 { background: var(--chart-5); }
.swatch.series-6 { background: var(--chart-6); }
.hbars { display: grid; gap: 12px; margin: 0; padding: 8px 0; list-style: none; font-size: 14px; }
.hbars li { display: grid; grid-template-columns: minmax(0, min(var(--label-w), 34%)) minmax(0, 1fr) var(--value-w); gap: 12px; align-items: center; }
.hbar-label { text-align: right; line-height: 1.35; overflow-wrap: anywhere; }
.hbar-track { position: relative; display: flex; height: 16px; border-radius: 4px; background: linear-gradient(var(--line), var(--line)) center / 100% 1px no-repeat; }
.hbar-fill { display: block; min-width: 2px; height: 100%; border-radius: 4px; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
.hbar-value { color: var(--muted); font-weight: 600; font-variant-numeric: tabular-nums; white-space: nowrap; }
.hbars.diverging .hbar-track { background: none; }
.hbars.diverging .hbar-track::after { content: ""; position: absolute; top: -6px; bottom: -6px; left: var(--neg); width: 1px; background: var(--muted); }
.hbar-half { display: flex; flex: 1 1 0; min-width: 0; }
.hbar-half.negative { flex: 0 0 var(--neg); justify-content: flex-end; }
.hbar-fill.tone-good { background: var(--good-strong, var(--good)); }
.hbar-fill.tone-bad { background: var(--bad-strong, var(--bad)); }
.hbar-fill.tone-neutral { background: var(--muted); }
.hbar-value.tone-good { color: var(--good); }
.hbar-value.tone-bad { color: var(--bad); }
details.data-details { margin-top: 8px; color: var(--muted); font-size: 13px; }
details.data-details summary { width: fit-content; margin-left: auto; cursor: pointer; color: var(--muted); font-size: 12px; }
details.data-details[open] summary { margin-bottom: 8px; }
.timeline, .steps { margin: 0; padding: 0; list-style: none; }
.timeline li { display: grid; grid-template-columns: min(var(--date-w), 40%) 20px 1fr; gap: 14px; padding: 12px 0; }
.timeline .date { color: var(--muted); font: 600 13px/1.7 var(--mono); }
.timeline .dot { position: relative; }
.timeline .dot::before { content: ""; position: absolute; top: 8px; left: 5px; width: 9px; height: 9px; border-radius: 50%; background: var(--accent); }
.timeline .dot::after { content: ""; position: absolute; top: 22px; bottom: -22px; left: 9px; width: 1px; background: var(--line); }
.timeline li:last-child .dot::after { display: none; }
.steps { counter-reset: step; }
.steps li { position: relative; padding: 12px 0 12px 52px; counter-increment: step; }
.steps li::before { content: counter(step); position: absolute; left: 0; top: 12px; display: grid; place-items: center; width: 30px; height: 30px; border-radius: 50%; background: var(--accent-soft); color: var(--accent-ink); font: 700 13px/1 var(--mono); }
.quote { position: relative; margin: 0; padding: 4px 0 4px 56px; font: 700 22px/1.5 var(--sans); }
.quote::before { content: "\201C"; position: absolute; left: 0; top: -12px; color: var(--accent); font: 700 72px/1 Georgia, serif; }
.questions ul { margin: 0; padding: 0; list-style: none; }
.questions li { position: relative; padding: 10px 0 10px 36px; border-bottom: 1px solid var(--line); }
.questions li:last-child { border-bottom: 0; }
.questions li::before { content: "?"; position: absolute; left: 0; top: 11px; display: grid; place-items: center; width: 22px; height: 22px; border-radius: 50%; background: var(--warn-soft); color: var(--warn); font: 700 13px/1 var(--mono); }
.questions .section-kicker { color: var(--warn); }
[data-theme="editorial"] h1, [data-theme="editorial"] .chapter, [data-theme="editorial"] .answer p, [data-theme="editorial"] .quote { font-family: var(--serif); }
.quote footer { margin-top: 10px; color: var(--muted); font: 13px/1.5 var(--sans); }
.sources li, .limitations li { margin: 8px 0; }
.sources, .limitations { color: var(--muted); font-size: 14px; }
.report-footer { margin-top: 48px; padding-top: 18px; border-top: 1px solid var(--line); color: var(--muted); font-size: 12px; }
@media (max-width: 720px) {
  .report { width: 100%; margin: 0; padding: 32px 20px; border-radius: 0; box-shadow: none; }
  h1 { font-size: 30px; }
  .answer p { font-size: 19px; }
  .deck { font-size: 16px; }
  .timeline li { grid-template-columns: min(var(--date-w), 40%) 16px 1fr; gap: 8px; }
  .quote { padding-left: 44px; font-size: 20px; }
  .quote::before { font-size: 60px; }
  .grid-row { flex-wrap: wrap; }
  .grid .grid-row > * { flex-basis: 100%; }
  .metrics .grid-row > * { flex-basis: calc(50% - 6px); }
  th, td { padding: 10px; }
  .table-wrap th, .table-wrap td { min-width: 96px; }
  .table-wrap th.num, .table-wrap td.num { min-width: 60px; }
  .table-wrap th:first-child, .table-wrap td:first-child:not([class*="tone-"]) { position: sticky; left: 0; z-index: 1; max-width: 38vw; background: var(--paper); box-shadow: 1px 0 0 var(--line); }
  .table-wrap th:first-child { background: var(--soft); }
  table.stacked thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
  table.stacked, table.stacked tbody, table.stacked tr { display: block; }
  table.stacked tr { padding: 12px 14px; border-bottom: 1px solid var(--line); }
  table.stacked tr:last-child { border-bottom: 0; }
  table.stacked td, table.stacked td:first-child:not([class*="tone-"]) { position: static; display: flex; gap: 10px; align-items: baseline; min-width: 0; max-width: none; padding: 3px 0; border: 0; box-shadow: none; background: none; text-align: left; }
  table.stacked td::before { content: attr(data-label); flex: 0 0 4.5em; color: var(--muted); font-size: 12px; }
  table.stacked td:first-child { margin-bottom: 4px; font-weight: 600; }
  table.stacked td:first-child::before { display: none; }
  .chart svg { min-width: 640px; }
  .hbars { font-size: 13px; }
  .hbars li { gap: 8px; }
}
@media (max-width: 340px) {
  .metrics .grid-row > * { flex-basis: 100%; }
}
@media (max-width: 390px) {
  .timeline li { grid-template-columns: 1fr; gap: 2px; }
  .timeline .dot { display: none; }
}
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  *, *::before, *::after { animation-duration: .01ms !important; transition-duration: .01ms !important; }
}
@media print {
  :root, [data-theme="contrast"] { --bg: #fff; --paper: #fff; --ink: #000; --muted: #444; --line: #bbb; --soft: #f4f4f4; --accent: #333; --accent-ink: #000; --accent-soft: #f4f4f4; --shadow: none; }
  body { background: white; }
  .report { width: 100%; margin: 0; padding: 0; box-shadow: none; }
  .toc { display: none; }
  .block, figure, table, .callout, .metric { break-inside: avoid; }
  details.data-details > * { display: block !important; }
  .chapter-fold > summary::after { display: none; }
  a[href^="http"]::after { content: " (" attr(href) ")"; font-size: 11px; word-break: break-all; }
}

</style>
</head>
<body>
<main class="report"><header class="report-header"><div class="eyebrow">DECISION REVIEW</div><h1>图片资源策略讨论复盘</h1><p class="deck">将分散讨论整理为方案、取舍、共识和后续验证。</p></header><nav class="toc" aria-label="报告目录"><a href="#block-1">资源方案取舍</a><a href="#block-3">默认处理顺序</a><a href="#block-4">后续验证</a><a href="#sources">来源</a><a href="#limitations">局限与说明</a></nav><section class="answer" aria-label="核心结论"><div class="label">核心结论</div><p>当前共识是优先保证零配置可用，再由用户显式选择离线内联、公共图床或私有图床。</p></section><section class="block" id="block-1"><h2 class="block-title">资源方案取舍</h2><div class="table-wrap"><table><thead><tr><th scope="col">方案</th><th scope="col">优点</th><th scope="col">代价</th><th scope="col">适用场景</th></tr></thead><tbody><tr><td>全部内联</td><td>离线完整且无需配置</td><td>HTML 体积较大</td><td>本地与隐私内容</td></tr><tr><td>公共图床</td><td>无需私有 Key 且页面较小</td><td>公开托管与保留期不可控</td><td>明确允许公开的图片</td></tr><tr><td>私有图床</td><td>管理边界清晰</td><td>需要账号配置</td><td>团队长期分享</td></tr><tr><td>HTML + assets</td><td>不依赖外部服务</td><td>不是单文件交付</td><td>压缩包或静态部署</td></tr></tbody></table></div></section><section class="block" id="block-2"><blockquote class="quote"><p>自包含指渲染能力完整，不等于所有图片字节必须内联。</p><footer>讨论中形成的共识</footer></blockquote></section><section class="block" id="block-3"><h2 class="block-title">默认处理顺序</h2><ol class="steps"><li><h3 class="item-title">识别图片内容</h3><p>文字和表格优先语义化，视觉海报保留原图。</p></li><li><h3 class="item-title">检查可用后端</h3><p>复用稳定直链或用户已配置的图床。</p></li><li><h3 class="item-title">零配置降级</h3><p>没有图床时优化并内联，超出预算后让用户决定。</p></li></ol></section><section class="block" id="block-4"><aside class="questions"><div class="section-kicker">待确认问题</div><ul><li>不同公共图床在目标读者网络中的可访问性。</li><li>图片压缩对海报细节和文字清晰度的影响。</li></ul></aside></section><section class="block sources" id="sources"><h2 class="block-title">来源</h2><ul><li>图片资源策略讨论记录</li></ul></section><section class="block limitations" id="limitations"><h2 class="block-title">局限与说明</h2><ul><li>尚未对匿名图床进行长期可用性测试。</li></ul></section><footer class="report-footer">图片资源策略讨论复盘</footer></main>
<script>
(() => {
  "use strict";
  const bar = document.querySelector(".toc");
  const links = bar ? [...bar.querySelectorAll("a[href^='#']")] : [];
  const sections = links.map(link => document.getElementById(link.getAttribute("href").slice(1)));
  if (!links.length || sections.includes(null)) return;
  let active = null;
  const update = () => {
    // The current section is the last one whose top has passed under the contents bar;
    // this also holds right after a contents link jumps to a section.
    const line = bar.getBoundingClientRect().bottom + 40;
    let index = -1;
    sections.forEach((section, position) => { if (section.getBoundingClientRect().top <= line) index = position; });
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) index = sections.length - 1;
    const current = index < 0 ? null : links[index];
    if (current === active) return;
    if (active) active.removeAttribute("aria-current");
    active = current;
    if (!current) return;
    current.setAttribute("aria-current", "true");
    bar.scrollTo({ left: current.offsetLeft - bar.clientWidth / 3 });
  };
  // A folded chapter opens when its contents link is used, and everything opens for print.
  links.forEach((link, position) => link.addEventListener("click", () => { if (sections[position].tagName === "DETAILS") sections[position].open = true; }));
  addEventListener("beforeprint", () => document.querySelectorAll("details").forEach(fold => { fold.open = true; }));
  let queued = false;
  const schedule = () => {
    if (queued) return;
    queued = true;
    requestAnimationFrame(() => { queued = false; update(); });
  };
  addEventListener("scroll", schedule, { passive: true });
  addEventListener("resize", schedule);
  update();
})();

</script>
</body>
</html>


### Variant B

# 图片资源策略

可以内联或使用图床。没有 Key 时先内联。
