"""Deterministic charts. No browser or third-party package required.

Horizontal bars are plain HTML rows so labels and values keep their font size
on a phone; charts that need a coordinate system stay inline SVG.
"""
from __future__ import annotations

import html
import math
from typing import Any

SCRIPT_INTERFACE = "internal-module"


def number(value: Any, label: str = "value") -> float:
    if isinstance(value, bool):
        raise ValueError(f"{label} must be a finite number")
    try:
        result = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{label} must be a finite number") from exc
    if not math.isfinite(result):
        raise ValueError(f"{label} must be a finite number")
    return result


def fmt(value: float) -> str:
    """Human tick/value labels: thousands separators, never scientific notation."""
    if abs(value) >= 1000:
        return f"{value:,.0f}"
    if value == 0:
        return "0"
    magnitude = abs(value)
    if magnitude >= 100:
        return f"{value:.1f}".rstrip("0").rstrip(".")
    if magnitude < 0.01:
        return f"{value:.2g}"
    return f"{value:.2f}".rstrip("0").rstrip(".")


def text(value: Any) -> str:
    return html.escape(str(value), quote=True)


def visible_label(value: Any, limit: int = 22) -> str:
    raw = str(value)
    return raw if len(raw) <= limit else raw[: limit - 1] + "…"


def sorted_items(items: list[dict[str, Any]], order: str = "value") -> list[dict[str, Any]]:
    """Bars read as a ranking by default; `order == "input"` keeps the author's sequence."""
    if order == "input":
        return list(items)
    return sorted(items, key=lambda item: number(item.get("value"), "bar_chart value"), reverse=True)


def text_width(value: Any) -> float:
    """Approximate rendered width in em: CJK and other wide glyphs count 1, the rest 0.6."""
    return sum(1.0 if ord(char) > 0x2E7F else 0.6 for char in str(value))


def _column_widths(labels: list[str], values: list[str]) -> str:
    label_w = min(max(text_width(label) for label in labels) + 0.5, 12)
    value_w = max(text_width(value) for value in values) + 0.5
    return f"--label-w:{label_w:.1f}em;--value-w:{value_w:.1f}em"


def bar_html(items: list[dict[str, Any]], unit: str = "", order: str = "value") -> str:
    if not items or len(items) > 24:
        raise ValueError("bar_chart requires 1-24 items")
    rows = []
    for index, item in enumerate(sorted_items(items, order), 1):
        label = str(item.get("label", "")).strip()
        if not label:
            raise ValueError(f"bar_chart item {index} needs a label")
        value = number(item.get("value"), f"bar_chart {label}")
        if value < 0:
            raise ValueError("bar_chart currently accepts non-negative values; use diverging_bars for signed values")
        rows.append((label, value, f"{fmt(value)}{unit}"))
    maximum = max(value for _, value, _ in rows) or 1.0
    out = [f'<ul class="bar-chart hbars" style="{_column_widths([r[0] for r in rows], [r[2] for r in rows])}">']
    for label, value, shown in rows:
        out.append(
            f'<li><span class="hbar-label">{text(label)}</span>'
            f'<span class="hbar-track"><span class="hbar-fill series-1" style="width:{100 * value / maximum:.2f}%"></span></span>'
            f'<span class="hbar-value">{text(shown)}</span></li>'
        )
    out.append("</ul>")
    return "".join(out)


def nice_step(raw: float) -> float:
    """Round a raw tick interval to 1, 2, 2.5 or 5 times a power of ten."""
    if raw <= 0 or not math.isfinite(raw):
        return 1.0
    magnitude = 10 ** math.floor(math.log10(raw))
    fraction = raw / magnitude
    for candidate in (1, 2, 2.5, 5, 10):
        if fraction <= candidate + 1e-9:
            return candidate * magnitude
    return 10 * magnitude


def nice_ticks(low: float, high: float, target: int = 5) -> list[float]:
    if high <= low:
        high = low + 1
    step = nice_step((high - low) / target)
    start = math.floor(low / step) * step
    end = math.ceil(high / step) * step
    count = int(round((end - start) / step))
    return [start + index * step for index in range(count + 1)]


def line_svg(labels: list[Any], series: list[dict[str, Any]], chart_id: str, unit: str = "") -> str:
    if not labels or not 1 <= len(series) <= 4:
        raise ValueError("line_chart needs labels and 1-4 series")
    if len(labels) > 60:
        raise ValueError("line_chart supports at most 60 points per series")
    parsed = []
    all_values = []
    for item in series:
        name = str(item.get("name", "")).strip()
        values = item.get("values")
        if not name or not isinstance(values, list) or len(values) != len(labels):
            raise ValueError("each line_chart series needs a name and one value per label")
        nums = [number(value, f"line_chart {name}") for value in values]
        parsed.append((name, nums))
        all_values.extend(nums)
    width, height, left, right, top, bottom = 760, 300, 62, 72, 44, 56
    plot_w, plot_h = width - left - right, height - top - bottom
    data_low, data_high = min(all_values), max(all_values)
    if data_low == data_high:
        data_low -= 1
        data_high += 1
    padding = (data_high - data_low) * 0.08
    ticks = nice_ticks(data_low - padding, data_high + padding)
    low, high = ticks[0], ticks[-1]

    def x(index: int) -> float:
        return left + (plot_w * index / max(1, len(labels) - 1))

    def y(value: float) -> float:
        return top + plot_h * (high - value) / (high - low)

    out = [
        f'<svg class="line-chart" viewBox="0 0 {width} {height}" role="img" aria-labelledby="{chart_id}-title {chart_id}-desc">',
        f'<title id="{chart_id}-title">Line chart</title>',
        f'<desc id="{chart_id}-desc">{text("Values over ordered labels. " + (f"Unit: {unit}." if unit else ""))}</desc>',
    ]
    for value in ticks:
        yy = y(value)
        out.append(f'<line class="gridline" x1="{left}" y1="{yy:.2f}" x2="{width - right}" y2="{yy:.2f}" />')
        out.append(f'<text class="axis-label" x="{left - 10}" y="{yy + 4:.2f}" text-anchor="end">{text(fmt(value))}</text>')
    label_step = max(1, math.ceil(len(labels) / 7))
    for index, label in enumerate(labels):
        if index % label_step and index != len(labels) - 1:
            continue
        out.append(f'<text class="axis-label" x="{x(index):.2f}" y="{height - 28}" text-anchor="middle"><title>{text(label)}</title>{text(visible_label(label, 12))}</text>')
    for series_index, (name, values) in enumerate(parsed, 1):
        points = " ".join(f"{x(index):.2f},{y(value):.2f}" for index, value in enumerate(values))
        out.append(f'<polyline class="line series-{series_index}" points="{points}"><title>{text(name)}</title></polyline>')
        for index, value in enumerate(values):
            out.append(f'<circle class="point series-{series_index}" cx="{x(index):.2f}" cy="{y(value):.2f}" r="3"><title>{text(name)} · {text(labels[index])}: {text(fmt(value))}{text(unit)}</title></circle>')
        legend_x = left + (series_index - 1) * 155
        out.append(f'<line class="line series-{series_index}" x1="{legend_x}" y1="14" x2="{legend_x + 24}" y2="14" />')
        out.append(f'<text class="axis-label" x="{legend_x + 32}" y="18">{text(name)}</text>')
    # Direct end labels: the latest value is what a trend chart is usually read for.
    ends = sorted(((y(values[-1]) + 4, index, values[-1]) for index, (_, values) in enumerate(parsed, 1)))
    placed = top - 14.0
    for label_y, series_index, value in ends:
        placed = max(label_y, placed + 14)
        out.append(f'<text class="end-label series-{series_index}" x="{width - right + 10}" y="{placed:.2f}">{text(fmt(value))}{text(unit)}</text>')
    out.append("</svg>")
    return "".join(out)


def _svg_open(width: int, height: int, chart_id: str, title: str, desc: str) -> list[str]:
    return [
        f'<svg class="svg-figure" viewBox="0 0 {width} {height}" role="img" aria-labelledby="{chart_id}-title {chart_id}-desc">',
        f'<title id="{chart_id}-title">{text(title)}</title>',
        f'<desc id="{chart_id}-desc">{text(desc)}</desc>',
    ]


def signed_html(items: list[dict[str, Any]], unit: str = "", good_when: str = "up") -> str:
    """Horizontal diverging bars for year-on-year or period deltas.

    Positive values grow to the right in the good colour, negative values to the
    left in the bad colour, so "improved" versus "worsened" is visible before
    any number is read. `good_when` ("up" or "down") flips the reading for
    metrics such as cost or VOC rate, where a decrease is the good outcome.
    Both sides share one scale; the zero line sits where that scale puts it,
    so a chart with no negative values has no empty left half.
    """
    if not items or len(items) > 24:
        raise ValueError("diverging_bars requires 1-24 items")
    rows = []
    for index, item in enumerate(items, 1):
        label = str(item.get("label", "")).strip()
        if not label:
            raise ValueError(f"diverging_bars item {index} needs a label")
        value = number(item.get("value"), f"diverging_bars {label}")
        improved = value > 0 if good_when == "up" else value < 0
        tone = "neutral" if value == 0 else "good" if improved else "bad"
        shown = ("+" if value > 0 else "") + fmt(value).replace("-", "−") + unit
        rows.append((label, value, tone, shown))
    negative_max = max((-value for _, value, _, _ in rows if value < 0), default=0.0)
    positive_max = max((value for _, value, _, _ in rows if value > 0), default=0.0)
    zero_at = 100 * negative_max / ((negative_max + positive_max) or 1.0)
    out = [f'<ul class="hbars diverging" style="{_column_widths([r[0] for r in rows], [r[3] for r in rows])};--neg:{zero_at:.2f}%">']
    for label, value, tone, shown in rows:
        side_max = negative_max if value < 0 else positive_max
        fill = f'<span class="hbar-fill tone-{tone}" style="width:{100 * abs(value) / (side_max or 1.0):.2f}%"></span>'
        negative, positive = (fill, "") if value < 0 else ("", fill)
        out.append(
            f'<li><span class="hbar-label">{text(label)}</span>'
            f'<span class="hbar-track"><span class="hbar-half negative">{negative}</span><span class="hbar-half">{positive}</span></span>'
            f'<span class="hbar-value tone-{tone}">{text(shown)}</span></li>'
        )
    out.append("</ul>")
    return "".join(out)


def grouped_svg(groups: list[dict[str, Any]], series: list[dict[str, Any]], chart_id: str, unit: str = "") -> str:
    """Grouped vertical bars: several regions compared on the same few metrics."""
    if not groups or len(groups) > 12 or not series or len(series) > 4:
        raise ValueError("grouped_bars requires 1-12 groups and 1-4 series")
    width, height, left, right, top, bottom = 820, 320, 64, 24, 48, 56
    plot_w, plot_h = width - left - right, height - top - bottom
    all_values = []
    parsed = []
    for item in series:
        name = str(item.get("name", "")).strip()
        values = item.get("values")
        if not name or not isinstance(values, list) or len(values) != len(groups):
            raise ValueError("each grouped_bars series needs a name and one value per group")
        nums = [number(value, f"grouped_bars {name}") for value in values]
        parsed.append((name, nums))
        all_values.extend(nums)
    if min(all_values) < 0:
        raise ValueError("grouped_bars currently accepts non-negative values; use diverging_bars for signed values")
    ticks = nice_ticks(0, max(all_values) or 1)
    high = ticks[-1]

    def y(value: float) -> float:
        return top + plot_h * (high - value) / high

    group_w = plot_w / len(groups)
    bar_w = group_w * 0.72 / len(parsed)
    shown = [[f"{fmt(value)}{unit}" for value in values] for _, values in parsed]
    label_bars = max(text_width(item) for row in shown for item in row) * 11 <= bar_w - 2
    out = _svg_open(width, height, chart_id, "Grouped bar chart", "Vertical bars compare every series within each group; bar height is proportional to value.")
    for tick in ticks:
        out.append(f'<line class="gridline" x1="{left}" y1="{y(tick):.2f}" x2="{width - right}" y2="{y(tick):.2f}" />')
        out.append(f'<text class="axis-label" x="{left - 10}" y="{y(tick) + 4:.2f}" text-anchor="end">{text(fmt(tick))}</text>')
    for g_index, group in enumerate(groups):
        label = str(group.get("label", "")).strip()
        base_x = left + g_index * group_w
        for s_index, (name, values) in enumerate(parsed):
            value = values[g_index]
            x = base_x + group_w * 0.14 + s_index * bar_w
            out.append(f'<rect class="series-{s_index + 1}" x="{x:.2f}" y="{y(value):.2f}" width="{bar_w - 4:.2f}" height="{max(y(0) - y(value), 0.5):.2f}" rx="3"><title>{text(label)} · {text(name)}: {text(fmt(value))}{text(unit)}</title></rect>')
            if label_bars:
                out.append(f'<text class="bar-value" x="{x + (bar_w - 4) / 2:.2f}" y="{y(value) - 6:.2f}" text-anchor="middle">{text(shown[s_index][g_index])}</text>')
        out.append(f'<text class="axis-label" x="{base_x + group_w / 2:.2f}" y="{height - 28}" text-anchor="middle"><title>{text(label)}</title>{text(visible_label(label, 10))}</text>')
    for s_index, (name, _) in enumerate(parsed):
        legend_x = left + s_index * 160
        out.append(f'<rect class="series-{s_index + 1}" x="{legend_x}" y="12" width="12" height="12" rx="2" />')
        out.append(f'<text class="axis-label" x="{legend_x + 18}" y="22">{text(name)}</text>')
    out.append(f'<line class="axis" x1="{left}" y1="{y(0):.2f}" x2="{width - right}" y2="{y(0):.2f}" />')
    out.append("</svg>")
    return "".join(out)


def sparkline_svg(values: list[Any], chart_id: str, width: int = 140, height: int = 32, tone: str = "neutral") -> str:
    """Word-sized trend line for a row of a dense table."""
    nums = [number(value, "sparkline") for value in values]
    if len(nums) < 2:
        raise ValueError("sparkline needs at least two values")
    low, high = min(nums), max(nums)
    span = (high - low) or 1.0
    step = (width - 8) / (len(nums) - 1)
    points = " ".join(f"{4 + i * step:.1f},{height - 4 - (v - low) / span * (height - 8):.1f}" for i, v in enumerate(nums))
    last = f"{4 + (len(nums) - 1) * step:.1f},{height - 4 - (nums[-1] - low) / span * (height - 8):.1f}"
    return (
        f'<svg class="sparkline tone-{tone}" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="Trend: {text(", ".join(fmt(v) for v in nums))}">'
        f'<polyline points="{points}" /><circle cx="{last.split(",")[0]}" cy="{last.split(",")[1]}" r="2.5" /></svg>'
    )


def _ring_segment(cx: float, cy: float, r_out: float, r_in: float, start_deg: float, end_deg: float) -> str:
    def point(radius: float, deg: float) -> tuple[float, float]:
        return cx + radius * math.cos(math.radians(deg)), cy + radius * math.sin(math.radians(deg))
    large = 1 if end_deg - start_deg > 180 else 0
    ox1, oy1 = point(r_out, start_deg)
    ox2, oy2 = point(r_out, end_deg)
    ix2, iy2 = point(r_in, end_deg)
    ix1, iy1 = point(r_in, start_deg)
    return (
        f"M{ox1:.2f},{oy1:.2f} A{r_out},{r_out} 0 {large},1 {ox2:.2f},{oy2:.2f} "
        f"L{ix2:.2f},{iy2:.2f} A{r_in},{r_in} 0 {large},0 {ix1:.2f},{iy1:.2f} Z"
    )


def donut_html(items: list[dict[str, Any]], chart_id: str, unit: str = "", total_label: str = "合计") -> str:
    """Share of a whole for a handful of parts; the centre carries the total.

    Segments are true ring paths (outer arc, inner arc), so gaps between parts
    stay even and a 50% part never depends on a fragile arc flag. The legend is
    HTML beside the ring so it wraps under it on a narrow screen.
    """
    items = sorted_items(items, "input")
    if not 2 <= len(items) <= 6:
        raise ValueError("donut requires 2-6 parts")
    values = [number(item.get("value"), "donut") for item in items]
    if min(values) < 0:
        raise ValueError("donut values must be non-negative")
    total = sum(values) or 1.0
    size, cx, cy, r_out, r_in = 240, 120, 120, 92, 56
    gap = 2.4
    out = ['<div class="donut-wrap">'] + _svg_open(size, size, chart_id, "Donut chart", "Ring segments show each part's share of the total; the centre shows the total.")
    legend = ['<ul class="donut-legend">']
    angle = -90.0
    for index, (item, value) in enumerate(zip(items, values), 1):
        sweep = 360 * value / total
        start = angle + gap / 2
        end = angle + sweep - gap / 2
        if end < start:
            start, end = angle, angle + sweep
        angle += sweep
        share = 100 * value / total
        label = text(item.get("label"))
        # Values that are already percentages of the whole would only repeat the share.
        shown = f"{fmt(value)}%" if unit == "%" and abs(total - 100) < 1e-9 else f"{fmt(value)}{unit} · {share:.1f}%"
        out.append(f'<path class="series-{index}" d="{_ring_segment(cx, cy, r_out, r_in, start, end)}"><title>{label}: {text(fmt(value))}{text(unit)} ({share:.1f}%)</title></path>')
        legend.append(f'<li><span class="swatch series-{index}"></span><span class="donut-label">{label}</span><span class="donut-value">{text(shown)}</span></li>')
    out.append(f'<text x="{cx}" y="{cy + 2}" text-anchor="middle" class="donut-total">{text(fmt(total))}{text(unit)}</text>')
    out.append(f'<text x="{cx}" y="{cy + 24}" text-anchor="middle" class="axis-label">{text(total_label)}</text>')
    out.append("</svg>")
    legend.append("</ul>")
    return "".join(out + legend) + "</div>"
