"""Check a whole Report IR before building: every error at once, plus the restraint rules as warnings.

Errors stop the build. Warnings are the judgement rules from references/visual-language.md
that a renderer cannot enforce without guessing intent; the author decides.
"""
from __future__ import annotations

import re
from typing import Any

from render_blocks import STATUS_KEYS, render_block

SCRIPT_INTERFACE = "internal-module"
MODES = {"document", "research", "meeting", "discussion"}
THEMES = {"editorial", "brief", "contrast", "ddmc"}
TOP_FIELDS = {"mode", "title", "summary", "summary_pills", "description", "lang", "theme", "eyebrow", "meta", "footer", "blocks", "sources", "limitations"}
COMMON_FIELDS = {"type", "title", "caption"}
BLOCK_FIELDS = {
    "heading": {"collapsed"}, "prose": {"text"}, "key_findings": {"items"}, "pills": {"items"}, "metrics": {"items"},
    "callout": {"text", "kind", "label"}, "list": {"items"}, "table": {"columns", "rows", "highlight", "total_rows"},
    "comparison": {"columns", "rows", "highlight", "total_rows"}, "diverging_bars": {"items", "good_when", "unit"},
    "grouped_bars": {"groups", "series", "unit"}, "donut": {"items", "unit"}, "cards": {"items"}, "decisions": {"items"},
    "actions": {"items"}, "open_questions": {"items"}, "timeline": {"items"}, "steps": {"items"}, "flow": {"items"},
    "quote": {"text", "attribution"}, "image": {"src", "alt"}, "bar_chart": {"items", "unit", "order"},
    "line_chart": {"labels", "series", "unit"},
}
CONCLUSION_BLOCKS = {"key_findings", "metrics", "callout", "decisions", "actions", "open_questions"}
MAX_METRICS, MAX_EMPHASIS, MAX_TONED_CELLS, MAX_PILL_CHARS, MAX_CALLOUTS, MAX_FLAT_TITLES = 6, 3, 2, 14, 3, 8


def _runs(value: Any) -> list[list[Any]]:
    """Inline-run paragraphs inside a text field; plain strings carry no emphasis."""
    if not isinstance(value, list):
        return []
    if any(isinstance(part, dict) for part in value):
        return [value]
    return [part for part in value if isinstance(part, list)]


def _emphasis(run: list[Any]) -> int:
    return sum(1 for part in run if isinstance(part, dict) and any(part.get(key) for key in ("strong", "accent", "tone", "pill")))


def _pill_texts(items: Any) -> list[str]:
    texts = []
    for item in items if isinstance(items, list) else []:
        if isinstance(item, dict):
            pill = item.get("pill")
            item = pill if pill is not None and not isinstance(pill, bool) else item.get("text", "")
        texts.append(str(item))
    return texts


def _block_warnings(kind: str, block: dict[str, Any]) -> list[str]:
    found = []
    for field in sorted(set(block) - COMMON_FIELDS - BLOCK_FIELDS[kind]):
        found.append(f"unknown field '{field}' is ignored")
    items = block.get("items") if isinstance(block.get("items"), list) else []
    if kind == "metrics" and len(items) > MAX_METRICS:
        found.append(f"{len(items)} metrics; keep the {MAX_METRICS} that carry the conclusion and move the rest to a table")
    if kind == "key_findings" and not 3 <= len(items) <= 5:
        found.append(f"{len(items)} findings; 3-5 concrete findings read best")
    paragraphs = _runs(block.get("text"))
    pills = []
    for item in items:
        paragraphs += _runs(item) + (_runs(item.get("text")) if isinstance(item, dict) else [])
        if isinstance(item, dict) and kind in {"cards", "decisions"}:
            pills += _pill_texts(item.get("pills"))
        if isinstance(item, dict) and kind in {"cards", "decisions", "actions"}:
            status = str(item.get("status") or "").strip()
            if status and status.lower() not in STATUS_KEYS:
                found.append(f"status '{status}' has no semantic colour; see the status vocabulary in report-ir.md")
    if kind == "pills":
        pills += _pill_texts(items)
    for run in paragraphs:
        pills += _pill_texts([part for part in run if isinstance(part, dict) and "pill" in part])
        if _emphasis(run) > MAX_EMPHASIS:
            found.append(f"{_emphasis(run)} emphasised fragments in one paragraph; keep at most {MAX_EMPHASIS}")
    for text in pills:
        if len(text) > MAX_PILL_CHARS:
            found.append(f"pill text '{text[:MAX_PILL_CHARS]}…' is a sentence; pills hold a number or a short keyword")
    if kind in {"table", "comparison"}:
        for index, row in enumerate(block.get("rows") if isinstance(block.get("rows"), list) else [], 1):
            toned = sum(1 for cell in row if isinstance(cell, dict) and cell.get("tone") and cell.get("sparkline") is None) if isinstance(row, list) else 0
            if toned > MAX_TONED_CELLS:
                found.append(f"row {index} colours {toned} cells; colour only the 1-{MAX_TONED_CELLS} that carry the conclusion")
    return found


CJK_RE = re.compile(r"[\u4e00-\u9fff]")
LATIN_WORD_RE = re.compile(r"[A-Za-z]{2,}")


def _flatten_text(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        out: list[str] = []
        for item in value:
            out.extend(_flatten_text(item))
        return out
    if isinstance(value, dict):
        out = []
        for key in ("title", "text", "label", "action", "caption", "attribution", "pill"):
            if key in value and not isinstance(value[key], bool):
                out.extend(_flatten_text(value[key]))
        if "items" in value:
            out.extend(_flatten_text(value["items"]))
        return out
    return []


def _language_warnings(spec: dict[str, Any]) -> list[str]:
    found = []
    lang = str(spec.get("lang") or "zh-CN")
    is_zh = lang.lower().startswith("zh")
    sample_parts = _flatten_text(spec.get("title")) + _flatten_text(spec.get("description")) + _flatten_text(spec.get("summary"))
    for block in spec.get("blocks") if isinstance(spec.get("blocks"), list) else []:
        if isinstance(block, dict):
            sample_parts.extend(_flatten_text(block))
    sample = " ".join(sample_parts)
    cjk = len(CJK_RE.findall(sample))
    latin_words = len(LATIN_WORD_RE.findall(sample))
    if is_zh and cjk == 0 and latin_words >= 6:
        found.append(f"lang is '{lang}' but the report text is English; set lang to 'en' so built-in labels match")
    elif not is_zh and cjk >= 6 and cjk >= latin_words:
        found.append(f"lang is '{lang}' but the report text is Chinese; set lang to 'zh-CN' so built-in labels match")
    eyebrow = str(spec.get("eyebrow") or "").strip()
    if eyebrow:
        eyebrow_cjk = bool(CJK_RE.search(eyebrow))
        eyebrow_latin = bool(re.search(r"[A-Za-z]", eyebrow))
        if is_zh and not eyebrow_cjk and eyebrow_latin:
            found.append(f"eyebrow '{eyebrow}' is English in a Chinese report; use Chinese or omit it to use the default")
        elif not is_zh and eyebrow_cjk:
            found.append(f"eyebrow '{eyebrow}' contains Chinese in a non-Chinese report; match the report language")
    return found


def lint(spec: dict[str, Any]) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    mode = spec.get("mode", "document")
    if mode not in MODES:
        errors.append(f"mode must be one of {sorted(MODES)}")
    if not str(spec.get("title", "")).strip():
        errors.append("Report IR needs a non-empty title")
    summary = spec.get("summary")
    if not summary or (not isinstance(summary, list) and not str(summary).strip()):
        errors.append("Report IR needs a conclusion-first summary")
    if spec.get("theme") and spec["theme"] not in THEMES:
        errors.append(f"theme must be one of {sorted(THEMES)}")
    if not isinstance(spec.get("sources", []), list) or not isinstance(spec.get("limitations", []), list):
        errors.append("sources and limitations must be lists")
    elif not spec.get("sources"):
        warnings.append("sources is empty; name where the material came from")
    if not isinstance(spec.get("meta", {}), dict):
        errors.append("meta must be an object")
    for field in sorted(set(spec) - TOP_FIELDS - {"__path__"}):
        warnings.append(f"unknown top-level field '{field}' is ignored")
    for run in _runs(summary):
        if _emphasis(run) > MAX_EMPHASIS:
            warnings.append(f"summary has {_emphasis(run)} emphasised fragments; keep at most {MAX_EMPHASIS}")
    warnings += _language_warnings(spec)
    blocks = spec.get("blocks")
    if not isinstance(blocks, list) or not blocks:
        return errors + ["Report IR requires a non-empty blocks list"], warnings
    kinds = []
    folded = False
    for index, block in enumerate(blocks, 1):
        kind = str(block.get("type", "")).strip() if isinstance(block, dict) else ""
        where = f"block {index} ({kind or '?'})"
        if not isinstance(block, dict):
            errors.append(f"block {index} must be an object")
            continue
        kinds.append(kind)
        try:
            # The renderer is the single source of truth for what a block accepts; images are not resolved here.
            render_block(block, f"block-{index}", lambda image: str(image.get("src") or "missing"), str(spec.get("lang") or "zh-CN"))
            if kind == "image" and not str(block.get("src", "")).strip():
                raise ValueError("image block needs src")
        except ValueError as error:
            errors.append(f"{where}: {error}")
            continue
        except (AttributeError, KeyError, IndexError, TypeError) as error:
            errors.append(f"{where}: malformed fields ({type(error).__name__}: {error})")
            continue
        warnings += [f"{where}: {message}" for message in _block_warnings(kind, block)]
        if kind == "heading":
            folded = bool(block.get("collapsed"))
            if folded and "heading" not in kinds[:-1]:
                warnings.append(f"{where}: the first chapter is collapsed; readers would open the report to a closed page")
        elif folded and kind in CONCLUSION_BLOCKS:
            warnings.append(f"{where}: sits inside a collapsed chapter; conclusions, decisions and actions must be readable without a click")
    if kinds.count("callout") > MAX_CALLOUTS:
        warnings.append(f"{kinds.count('callout')} callouts; tinted panels are for the few points that must not be missed")
    titled = sum(1 for block in blocks if isinstance(block, dict) and str(block.get("title", "")).strip())
    if "heading" not in kinds and titled > MAX_FLAT_TITLES:
        warnings.append(f"{titled} titled blocks and no heading; group them into chapters so the contents bar stays scannable")
    return errors, warnings
