"""Closed Report IR block vocabulary rendered as safe semantic HTML."""
from __future__ import annotations

import html
import re
from typing import Any, Callable
from urllib.parse import urlparse

from render_svg import text_width, bar_html, donut_html, grouped_svg, line_svg, signed_html, sparkline_svg, sorted_items

SCRIPT_INTERFACE = "internal-module"

# Every string the renderer adds on its own; report text itself is never translated.
UI = {
    "zh": {
        "answer": "核心结论", "toc": "报告目录", "key_findings": "关键发现", "open_questions": "待确认问题",
        "notes": "报告说明", "sources": "来源", "limitations": "局限与说明", "none": "无。", "chart_data": "查看图表数据", "total": "合计",
        "item": "项目", "value": "数值", "change": "变化", "group": "分组", "unspecified": "未明确",
        "actions": ["行动项", "负责人", "截止时间", "状态"], "colon": "：", "sep": "；", "item_sep": "、",
        "status": {"accepted": "已确认", "done": "已完成", "proposed": "提案", "open": "待办", "rejected": "已否决", "blocked": "受阻"},
    },
    "en": {
        "answer": "Key takeaway", "toc": "Contents", "key_findings": "Key findings", "open_questions": "Open questions",
        "notes": "Report notes", "sources": "Sources", "limitations": "Limitations", "none": "None.", "chart_data": "View chart data", "total": "Total",
        "item": "Item", "value": "Value", "change": "Change", "group": "Group", "unspecified": "Not specified",
        "actions": ["Action", "Owner", "Due", "Status"], "colon": ": ", "sep": "; ", "item_sep": ", ",
        "status": {"accepted": "Accepted", "done": "Done", "proposed": "Proposed", "open": "Open", "rejected": "Rejected", "blocked": "Blocked"},
    },
}
STATUS_ALIASES = {
    "accepted": ("accepted", "approved", "已确认", "已通过", "已批准", "通过"),
    "done": ("done", "completed", "已完成", "完成"),
    "proposed": ("proposed", "pending", "提案", "待定", "待确认"),
    "open": ("open", "in progress", "in_progress", "待办", "进行中", "未完成"),
    "rejected": ("rejected", "已否决", "否决", "已拒绝"),
    "blocked": ("blocked", "受阻", "阻塞", "已阻塞"),
}
STATUS_KEYS = {alias: key for key, aliases in STATUS_ALIASES.items() for alias in aliases}
STATUS_TONES = {"accepted": "good", "done": "good", "proposed": "medium", "open": "medium", "rejected": "bad", "blocked": "bad"}
NO_VALUE = {"", "-", "–", "—", "−", "/", "N/A", "n/a"}
NUMERIC = re.compile(r"^[+\-−–]?[¥￥$]?\d[\d,]*(?:\.\d+)?\s*(?:%|％|‰|pp|bp|x|倍|万|亿|元|k|K|M|h)?$")
CJK_CHAR = re.compile(r"[\u4e00-\u9fff]")


def ui(lang: Any) -> dict[str, Any]:
    return UI["zh" if str(lang or "zh").lower().startswith("zh") else "en"]


def status_label(status: Any, lang: Any) -> tuple[str, str]:
    """Return (known status key or "", text to show). Aligns cross-language status aliases to the report language."""
    raw = str(status or "").strip()
    key = STATUS_KEYS.get(raw.lower(), "")
    if not key:
        return "", raw
    is_zh = str(lang or "zh").lower().startswith("zh")
    has_cjk = bool(CJK_CHAR.search(raw))
    if (is_zh and not has_cjk) or (not is_zh and has_cjk):
        return key, ui(lang)["status"].get(key, raw)
    return key, raw


def esc(value: Any) -> str:
    return html.escape("" if value is None else str(value), quote=True)


def href(value: Any) -> str:
    raw = str(value or "")
    parsed = urlparse(raw)
    if parsed.scheme not in {"http", "https"}:
        raise ValueError("source URLs must use http:// or https://")
    return esc(raw)


def normalized_tone(value: Any) -> str:
    raw = str(value or "").strip().lower()
    if raw and raw not in {"good", "medium", "bad"}:
        raise ValueError("tone must be good, medium, or bad")
    return raw


def render_pill(item: Any) -> str:
    if isinstance(item, dict):
        raw_pill = item.get("pill")
        if raw_pill is not None and not isinstance(raw_pill, bool):
            label = str(raw_pill)
        else:
            label = str(item.get("text", ""))
        tone = normalized_tone(item.get("tone"))
    else:
        label = "" if item is None else str(item)
        tone = ""
    if not label.strip():
        raise ValueError("pill requires non-empty text")
    tone_class = f" tone-{tone}" if tone else ""
    return f'<span class="pill{tone_class}">{esc(label)}</span>'


def pill_row(items: Any, extra_class: str = "") -> str:
    if not isinstance(items, list) or not items:
        raise ValueError("pills requires a non-empty items list")
    extra = f" {extra_class}" if extra_class else ""
    return f'<div class="pill-row{extra}">' + "".join(render_pill(item) for item in items) + "</div>"


def render_inline(value: Any) -> str:
    if isinstance(value, list):
        parts = []
        for part in value:
            if isinstance(part, dict):
                if "pill" in part and part.get("pill") is not False:
                    parts.append(render_pill(part))
                else:
                    text_part = esc(part.get("text", ""))
                    tone = normalized_tone(part.get("tone"))
                    accent = bool(part.get("accent"))
                    strong = bool(part.get("strong"))
                    classes = []
                    if tone:
                        classes.extend(["em-tone", f"tone-{tone}"])
                    elif accent:
                        classes.append("em-accent")
                    if strong:
                        cls = f' class="{" ".join(classes)}"' if classes else ""
                        parts.append(f"<strong{cls}>{text_part}</strong>")
                    elif classes:
                        parts.append(f'<span class="{" ".join(classes)}">{text_part}</span>')
                    else:
                        parts.append(text_part)
            else:
                parts.append(esc(part))
        return "".join(parts)
    if isinstance(value, dict) and "pill" in value and value.get("pill") is not False:
        return render_pill(value)
    return esc(value)


def paragraphs(value: Any) -> str:
    if isinstance(value, list):
        if any(isinstance(item, dict) for item in value):
            rendered = render_inline(value)
            return f"<p>{rendered}</p>" if rendered.strip() else ""
        out = []
        for item in value:
            if isinstance(item, list):
                rendered = render_inline(item)
                if rendered.strip():
                    out.append(f"<p>{rendered}</p>")
            elif str(item).strip():
                out.append(f"<p>{esc(item)}</p>")
        return "".join(out)
    items = str(value or "").split("\n\n")
    return "".join(f"<p>{esc(item)}</p>" for item in items if str(item).strip())


def items_list(items: Any) -> str:
    if not isinstance(items, list) or not items:
        raise ValueError("list block requires a non-empty items list")
    return "<ul>" + "".join(f"<li>{render_inline(item)}</li>" for item in items) + "</ul>"


def number_or(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def balanced_rows(items: list[str], widest: int, css_class: str) -> str:
    """Lay equal siblings out in rows of near-equal length, so the last row is never a lone orphan beside blank space."""
    rows = -(-len(items) // widest)
    size, extra = divmod(len(items), rows)
    out, start = [], 0
    for row in range(rows):
        count = size + (1 if row < extra else 0)
        out.append(f'<div class="grid-row">{"".join(items[start:start + count])}</div>')
        start += count
    return f'<div class="{css_class}">{"".join(out)}</div>'


def cell_text(value: Any) -> str | None:
    """Plain text of a cell for numeric detection; None when the cell carries no single value."""
    if not isinstance(value, dict):
        return str(value if value is not None else "")
    if value.get("sparkline") is not None or isinstance(value.get("runs"), list):
        return None
    pill = value.get("pill")
    return str(pill) if pill is not None and not isinstance(pill, bool) else str(value.get("text", ""))


def numeric_columns(rows: list[Any], width: int) -> set[int]:
    """Columns after the leading label column whose every filled cell is a number, so digits line up."""
    found = set()
    for index in range(1, width):
        texts = [cell_text(row[index]) for row in rows]
        # A dash or blank stands for "no value" in a numeric column; sparkline and run cells are skipped.
        filled = [item.strip() for item in texts if item is not None and item.strip() not in NO_VALUE]
        if filled and all(NUMERIC.match(item) for item in filled):
            found.add(index)
    return found


def table_cell(value: Any, numeric: bool = False, label: str = "") -> str:
    classes = []
    data_label = f' data-label="{esc(label)}"' if label else ""
    if isinstance(value, dict) and value.get("sparkline") is not None:
        spark_tone = normalized_tone(value.get("tone")) or "neutral"
        return f'<td class="cell-spark"{data_label}>{sparkline_svg(value["sparkline"], "spark", tone=spark_tone)}</td>'
    if isinstance(value, dict) and "pill" in value and value.get("pill") is not False:
        inner = render_pill(value)
    elif isinstance(value, dict):
        tone = normalized_tone(value.get("tone"))
        if tone:
            classes.append(f"tone-{tone}")
        elif value.get("strong"):
            classes.append("cell-strong")
        if isinstance(value.get("runs"), list):
            inner = render_inline(value["runs"])
        else:
            inner = esc(value.get("text", ""))
            if value.get("strong"):
                inner = f"<strong>{inner}</strong>"
    else:
        inner = esc(value)
    if numeric:
        classes.append("num")
    attr = f' class="{" ".join(classes)}"' if classes else ""
    return f"<td{attr}{data_label}>{inner}</td>"


def table_html(columns: list[Any], rows: list[Any], highlight: Any = None, stacked: bool = False, total_rows: Any = None) -> str:
    """`stacked` tables carry their column names on each cell so a phone can show one record per card.

    `total_rows` lists 1-based row numbers that are subtotals or totals.
    """
    if not columns or not isinstance(rows, list):
        raise ValueError("table requires columns and rows")
    if not isinstance(highlight, list):
        highlight = []
    bad_highlights = [name for name in highlight if name not in columns]
    if bad_highlights:
        raise ValueError(f"highlight columns not found: {bad_highlights}")
    for index, row in enumerate(rows, 1):
        if not isinstance(row, list) or len(row) != len(columns):
            raise ValueError(f"table row {index} must have {len(columns)} cells")
    totals = total_rows if isinstance(total_rows, list) else []
    if total_rows is not None and (not isinstance(total_rows, list) or any(isinstance(n, bool) or not isinstance(n, int) or not 1 <= n <= len(rows) for n in totals)):
        raise ValueError(f"total_rows must list row numbers between 1 and {len(rows)}")
    numeric = numeric_columns(rows, len(columns))
    head_cells = []
    for index, column in enumerate(columns):
        classes = (["col-key"] if column in highlight else []) + (["num"] if index in numeric else [])
        attr = f' class="{" ".join(classes)}"' if classes else ""
        head_cells.append(f'<th scope="col"{attr}>{esc(column)}</th>')
    body_rows = []
    for number, row in enumerate(rows, 1):
        cells = []
        for index, (column, cell) in enumerate(zip(columns, row)):
            if column in highlight and not isinstance(cell, dict):
                cell = {"text": cell, "strong": True}
            cells.append(table_cell(cell, index in numeric, str(column) if stacked and index else ""))
        body_rows.append(('<tr class="row-total">' if number in totals else "<tr>") + "".join(cells) + "</tr>")
    table = '<table class="stacked">' if stacked else "<table>"
    return f'<div class="table-wrap">{table}<thead><tr>{"".join(head_cells)}</tr></thead><tbody>{"".join(body_rows)}</tbody></table></div>'


def data_table(columns: list[Any], rows: list[Any], labels: dict[str, Any]) -> str:
    return f'<details class="data-details"><summary>{esc(labels["chart_data"])}</summary>{table_html(columns, rows)}</details>'


def render_block(block: dict[str, Any], block_id: str, image_resolver: Callable[[dict[str, Any]], str], lang: str = "zh-CN", level: int = 2) -> str:
    """`level` is the heading level of this block's own title; titles inside the block sit one below it."""
    labels = ui(lang)
    item = f"h{level + 1}"
    kind = str(block.get("type", "")).strip()
    title = str(block.get("title", "")).strip()
    caption = f'<figcaption class="caption">{esc(block["caption"])}</figcaption>' if block.get("caption") else ""

    if kind == "heading":
        if not title:
            raise ValueError("heading needs a title")
        return ""
    if kind == "prose":
        return paragraphs(block.get("text", ""))
    if kind == "key_findings":
        items = block.get("items")
        if not isinstance(items, list) or not items:
            raise ValueError("key_findings requires items")
        return f'<div class="findings"><div class="section-kicker">{esc(labels["key_findings"])}</div><ol>' + "".join(f"<li>{render_inline(item)}</li>" for item in items) + "</ol></div>"
    if kind == "pills":
        return pill_row(block.get("items"))
    if kind == "metrics":
        cards = []
        for item in block.get("items", []):
            tone = normalized_tone(item.get("tone"))
            tone_class = f" tone-{tone}" if tone else ""
            note = f'<span class="note">{esc(item["note"])}</span>' if item.get("note") else ""
            pill_html = f'<div class="metric-pill">{render_pill(item["pill"])}</div>' if item.get("pill") is not None else ""
            cards.append(f'<div class="metric{tone_class}"><span class="value">{esc(item.get("value"))}</span><span class="label">{esc(item.get("label"))}</span>{note}{pill_html}</div>')
        if not cards:
            raise ValueError("metrics requires items")
        return balanced_rows(cards, 5, "metrics")
    if kind == "callout":
        variant = str(block.get("kind", "note"))
        if variant not in {"note", "good", "warn", "bad"}:
            raise ValueError("callout kind must be note, good, warn, or bad")
        label = f'<div class="section-kicker">{esc(block["label"])}</div>' if block.get("label") else ""
        return f'<aside class="callout {variant}">{label}{paragraphs(block.get("text", ""))}</aside>'
    if kind == "list":
        return items_list(block.get("items"))
    if kind == "table":
        return table_html(block.get("columns", []), block.get("rows", []), block.get("highlight"), total_rows=block.get("total_rows")) + caption
    if kind == "comparison":
        return table_html(block.get("columns", []), block.get("rows", []), block.get("highlight"), total_rows=block.get("total_rows")) + caption
    if kind == "cards" or kind == "decisions":
        cards = []
        for entry in block.get("items", []):
            key, shown = status_label(entry.get("status"), lang)
            badge = f'<span class="{("status " + key).strip()}">{esc(shown)}</span>' if shown else ""
            tags = pill_row(entry["pills"]) if entry.get("pills") else ""
            cards.append(f'<article class="card">{badge}<{item} class="item-title">{esc(entry.get("title"))}</{item}>{paragraphs(entry.get("text", ""))}{tags}</article>')
        if not cards:
            raise ValueError(f"{kind} requires items")
        return balanced_rows(cards, 3, "grid")
    if kind == "actions":
        rows = []
        for item in block.get("items", []):
            key, shown = status_label(item.get("status") or "open", lang)
            status_cell = {"text": shown, "pill": True}
            if key:
                status_cell["tone"] = STATUS_TONES[key]
            rows.append([item.get("action", ""), item.get("owner") or labels["unspecified"], item.get("due") or labels["unspecified"], status_cell])
        if not rows:
            raise ValueError("actions requires items")
        return table_html(labels["actions"], rows, stacked=True)
    if kind == "open_questions":
        return f'<aside class="questions"><div class="section-kicker">{esc(labels["open_questions"])}</div>{items_list(block.get("items"))}</aside>'
    if kind == "timeline":
        entries = []
        for entry in block.get("items", []):
            entries.append(f'<li><span class="date">{esc(entry.get("date"))}</span><span class="dot" aria-hidden="true"></span><div><{item} class="item-title">{esc(entry.get("title"))}</{item}>{paragraphs(entry.get("text", ""))}</div></li>')
        if not entries:
            raise ValueError("timeline requires items")
        date_w = max(text_width(entry.get("date") or "") for entry in block["items"]) + 0.5
        return f'<ol class="timeline" style="--date-w:{date_w:.1f}em">{"".join(entries)}</ol>'
    if kind == "steps" or kind == "flow":
        entries = []
        for entry in block.get("items", []):
            entries.append(f'<li><{item} class="item-title">{esc(entry.get("title"))}</{item}>{paragraphs(entry.get("text", ""))}</li>')
        if not entries:
            raise ValueError(f"{kind} requires items")
        return f'<ol class="steps">{"".join(entries)}</ol>'
    if kind == "quote":
        attribution = f'<footer>{esc(block["attribution"])}</footer>' if block.get("attribution") else ""
        return f'<blockquote class="quote">{paragraphs(block.get("text", ""))}{attribution}</blockquote>'
    if kind == "image":
        src = image_resolver(block)
        alt = str(block.get("alt", "")).strip()
        if not alt:
            raise ValueError("image requires meaningful alt text")
        return f'<figure class="figure"><img src="{esc(src)}" alt="{esc(alt)}" loading="lazy">{caption}</figure>'
    if kind == "bar_chart":
        items = sorted_items(block.get("items", []), str(block.get("order", "value")))
        unit = str(block.get("unit", ""))
        chart = bar_html(items, unit, "input")
        rows = [[item.get("label", ""), item.get("value", "")] for item in items]
        return f'<figure class="figure chart">{chart}{caption}{data_table([labels["item"], labels["value"] + unit], rows, labels)}</figure>'
    if kind == "line_chart":
        chart_labels = block.get("labels", [])
        series = block.get("series", [])
        svg = line_svg(chart_labels, series, block_id, str(block.get("unit", "")))
        rows = [[label, *[serie.get("values", [])[index] for serie in series]] for index, label in enumerate(chart_labels)]
        return f'<figure class="figure chart">{svg}{caption}{data_table([labels["item"], *[serie.get("name", "") for serie in series]], rows, labels)}</figure>'
    if kind == "diverging_bars":
        items = block.get("items", [])
        good_when = str(block.get("good_when", "up"))
        if good_when not in {"up", "down"}:
            raise ValueError("diverging_bars good_when must be up or down")
        unit = str(block.get("unit", ""))
        chart = signed_html(items, unit, good_when)
        rows = [[item.get("label", ""), ("+" if number_or(item.get("value")) > 0 else "") + str(item.get("value", ""))] for item in items]
        return f'<figure class="figure chart">{chart}{caption}{data_table([labels["item"], labels["change"] + unit], rows, labels)}</figure>'
    if kind == "grouped_bars":
        groups = block.get("groups", [])
        series = block.get("series", [])
        svg = grouped_svg(groups, series, block_id, str(block.get("unit", "")))
        rows = [[group.get("label", ""), *[serie.get("values", [])[index] for serie in series]] for index, group in enumerate(groups)]
        return f'<figure class="figure chart">{svg}{caption}{data_table([labels["group"], *[serie.get("name", "") for serie in series]], rows, labels)}</figure>'
    if kind == "donut":
        items = block.get("items", [])
        unit = str(block.get("unit", ""))
        chart = donut_html(items, block_id, unit, labels["total"])
        rows = [[item.get("label", ""), item.get("value", "")] for item in items]
        return f'<figure class="figure chart donut">{chart}{caption}{data_table([labels["item"], labels["value"] + unit], rows, labels)}</figure>'
    raise ValueError(f"unsupported block type: {kind!r}")


def render_blocks(blocks: Any, image_resolver: Callable[[dict[str, Any]], str], lang: str = "zh-CN") -> tuple[str, list[tuple[str, str]]]:
    if not isinstance(blocks, list) or not blocks:
        raise ValueError("Report IR requires a non-empty blocks list")
    output = []
    toc = []
    heading_toc = []
    folded = False
    # With chapters present, block titles step down a level so the outline reads chapter > block > item.
    level = 3 if any(isinstance(block, dict) and block.get("type") == "heading" for block in blocks) else 2
    for index, block in enumerate(blocks, 1):
        if not isinstance(block, dict):
            raise ValueError(f"block {index} must be an object")
        block_id = f"block-{index}"
        title = str(block.get("title", "")).strip()
        content = render_block(block, block_id, image_resolver, lang, level)
        if block.get("type") == "heading":
            # A collapsed chapter owns every block up to the next heading; it is for reference material only.
            output.append("</details>" if folded else "")
            folded = bool(block.get("collapsed"))
            if folded:
                output.append(f'<details class="block chapter-fold" id="{block_id}"><summary><h2 class="chapter">{esc(title)}</h2></summary>')
            else:
                output.append(f'<section class="block chapter-head" id="{block_id}"><h2 class="chapter">{esc(title)}</h2></section>')
        else:
            heading = f'<h{level} class="block-title">{esc(title)}</h{level}>' if title and block.get("type") not in {"key_findings", "callout", "open_questions"} else ""
            output.append(f'<section class="block" id="{block_id}">{heading}{content}</section>')
        if title:
            toc.append((block_id, title))
            if block.get("type") == "heading":
                heading_toc.append((block_id, title))
    output.append("</details>" if folded else "")
    # Two or more chapter headings make a cleaner contents list than every titled table.
    return "".join(output), heading_toc if len(heading_toc) >= 2 else toc
