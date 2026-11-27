#!/usr/bin/env python3
"""Build a self-contained visual report from Report IR using only Python stdlib."""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import mimetypes
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

from lint_ir import lint
from render_blocks import esc, pill_row, render_blocks, render_inline, ui

ROOT = Path(__file__).resolve().parent.parent
ASSET_MODES = {"offline", "share", "local"}
PROVIDERS = {"auto", "inline", "existing-url", "namoo", "catbox", "0x0", "custom"}


class BuildError(Exception):
    pass


def remote_url(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def inline_file(path: Path) -> tuple[str, int]:
    if not path.is_file():
        raise BuildError(f"image does not exist: {path}")
    mime = mimetypes.guess_type(path.name, strict=False)[0] or "application/octet-stream"
    if not mime.startswith("image/"):
        raise BuildError(f"not an image file: {path}")
    payload = path.read_bytes()
    return f"data:{mime};base64,{base64.b64encode(payload).decode('ascii')}", len(payload)


class ImageResolver:
    def __init__(self, spec_dir: Path, output: Path, mode: str, provider: str, confirm_public: bool, max_inline: int):
        self.spec_dir = spec_dir
        self.output = output
        self.mode = mode
        self.provider = provider
        self.confirm_public = confirm_public
        self.max_inline = max_inline
        self.inline_bytes = 0
        self.assets: list[dict[str, object]] = []

    def local_path(self, raw: str) -> Path:
        path = Path(raw).expanduser()
        if not path.is_absolute():
            path = self.spec_dir / path
        return path.resolve(strict=False)

    def inline(self, path: Path) -> str:
        src, size = inline_file(path)
        if self.max_inline and self.inline_bytes + size > self.max_inline:
            raise BuildError(
                f"inline image budget exceeded ({self.max_inline} bytes). Choose a configured image provider, "
                "explicitly select a public provider, or use --asset-mode local."
            )
        self.inline_bytes += size
        self.assets.append({"source": str(path), "strategy": "inline", "bytes": size})
        return src

    def copy_local(self, path: Path) -> str:
        if not path.is_file():
            raise BuildError(f"image does not exist: {path}")
        mime = mimetypes.guess_type(path.name, strict=False)[0] or "application/octet-stream"
        if not mime.startswith("image/"):
            raise BuildError(f"not an image file: {path}")
        assets_dir = self.output.parent / "assets"
        assets_dir.mkdir(parents=True, exist_ok=True)
        suffix = path.suffix.lower() or ".img"
        name = hashlib.sha256(path.read_bytes()).hexdigest()[:16] + suffix
        target = assets_dir / name
        if not target.exists():
            target.write_bytes(path.read_bytes())
        self.assets.append({"source": str(path), "strategy": "local", "path": str(target)})
        return f"assets/{name}"

    def upload(self, path: Path, provider: str) -> str:
        try:
            from image_host import upload
            result = upload(path, provider, confirm_public=self.confirm_public)
        except Exception as error:
            raise BuildError(str(error)) from error
        self.assets.append({"source": str(path), "strategy": provider, "url": result["url"]})
        return str(result["url"])

    def resolve(self, block: dict) -> str:
        raw = str(block.get("src", "")).strip()
        if not raw:
            raise BuildError("image block needs src")
        if raw.startswith("data:"):
            if self.mode == "local" or not raw.startswith("data:image/"):
                raise BuildError("data image is only valid for offline/share HTML output")
            self.assets.append({"source": "embedded", "strategy": "inline"})
            return raw
        if remote_url(raw):
            if self.mode == "offline":
                raise BuildError("offline mode cannot reference a remote image; download it locally first")
            if self.mode == "local":
                raise BuildError("local asset mode cannot reference a remote image; download it locally first")
            if self.provider == "inline":
                raise BuildError("inline provider cannot use a remote image; download it locally first")
            self.assets.append({"source": raw, "strategy": "existing-url"})
            return raw
        if raw.startswith(("http:", "https:")):
            raise BuildError("image URL must be a valid absolute HTTP(S) URL")
        path = self.local_path(raw)
        if self.mode == "local":
            return self.copy_local(path)
        provider = self.provider
        if provider == "auto":
            has_namoo = bool(os.environ.get("IMAGE_HOST_API_KEY")) or (
                Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "namoo-image-host" / "config.env"
            ).exists()
            provider = "namoo" if self.mode == "share" and has_namoo else "inline"
        if provider == "inline":
            return self.inline(path)
        if provider == "existing-url":
            raise BuildError("existing-url provider cannot publish a local image; choose inline or an upload provider")
        return self.upload(path, provider)


def load_spec(path: Path) -> dict:
    try:
        spec = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise BuildError(f"cannot read Report IR: {error}") from error
    if not isinstance(spec, dict):
        raise BuildError("Report IR must be a JSON object")
    return spec


def plain_text(value: object) -> str:
    """Flatten a string or inline-run list to text for the meta description."""
    if not isinstance(value, list):
        return str(value)
    parts = []
    for part in value:
        if isinstance(part, dict):
            pill = part.get("pill")
            part = pill if pill is not None and not isinstance(pill, bool) else part.get("text", "")
        parts.append(str(part))
    return "".join(parts)


def default_eyebrow(preset: dict, lang: str) -> str:
    raw = preset.get("eyebrow", "")
    if isinstance(raw, dict):
        return str(raw.get("zh" if lang.lower().startswith("zh") else "en") or raw.get("en") or "")
    return str(raw)


def join_notes(items: list[str], lang: str) -> str:
    if not items:
        return ""
    is_zh = lang.lower().startswith("zh")
    sep = "；" if is_zh else "; "
    parts = [items[0]]
    for prev, curr in zip(items, items[1:]):
        if prev and prev[-1] in "。！？.!?":
            parts.append(("" if is_zh else " ") + curr)
        else:
            parts.append(sep + curr)
    return "".join(parts)


def render(spec: dict, output: Path, asset_mode: str, provider: str, confirm_public: bool, max_inline: int) -> tuple[str, list[dict[str, object]], int]:
    mode = spec.get("mode", "document")
    preset = json.loads((ROOT / "templates" / f"{mode}.json").read_text(encoding="utf-8"))
    resolver = ImageResolver(Path(spec["__path__"]).parent, output, asset_mode, provider, confirm_public, max_inline)
    lang = str(spec.get("lang") or "zh-CN")
    labels = ui(lang)
    body_blocks, toc = render_blocks(spec.get("blocks"), resolver.resolve, lang)
    sources = spec.get("sources", [])
    limitations = [str(item).strip() for item in spec.get("limitations", []) if str(item).strip()]
    source_items = []
    for item in sources:
        if not isinstance(item, dict) or not item.get("title"):
            raise BuildError("each source needs a title and optional HTTP(S) url")
        label = esc(item["title"])
        if item.get("url"):
            url = str(item["url"])
            if not remote_url(url):
                raise BuildError("source URLs must use HTTP(S)")
            label = f'<a href="{esc(url)}" rel="noopener noreferrer">{label}</a>'
        source_items.append(label)
    note_parts = []
    if source_items:
        note_parts.append(f'<span class="note-label">{esc(labels["sources"])}{esc(labels["colon"])}</span>{labels["item_sep"].join(source_items)}')
    if limitations:
        note_parts.append(f'<span class="note-label">{esc(labels["limitations"])}{esc(labels["colon"])}</span>{esc(join_notes(limitations, lang))}')
    notes_html = f'<aside class="report-notes" aria-label="{esc(labels["notes"])}"><p>{labels["sep"].join(note_parts)}</p></aside>' if note_parts else ""
    toc_html = ""
    if len(toc) >= 2:
        toc_html = f'<nav class="toc" aria-label="{esc(labels["toc"])}">' + "".join(f'<a href="#{esc(block_id)}">{esc(label)}</a>' for block_id, label in toc) + "</nav>"
    meta = spec.get("meta", {})
    if not isinstance(meta, dict):
        raise BuildError("meta must be an object")
    meta_html = '<div class="meta">' + "".join(f"<span>{esc(key)}{esc(labels['colon'])}{esc(value)}</span>" for key, value in meta.items()) + "</div>" if meta else ""
    description = str(spec.get("description") or "").strip()
    deck = f'<p class="deck">{esc(description)}</p>' if description else ""
    eyebrow = str(spec.get("eyebrow") or "").strip() or default_eyebrow(preset, lang)
    header = (
        '<header class="report-header">'
        f'<div class="eyebrow">{esc(eyebrow)}</div>'
        f'<h1>{esc(spec["title"])}</h1>'
        f'{deck}{meta_html}</header>{toc_html}'
    )
    summary_pills = pill_row(spec["summary_pills"]) if spec.get("summary_pills") else ""
    answer = f'<section class="answer" aria-label="{esc(labels["answer"])}"><div class="label">{esc(labels["answer"])}</div><p>{render_inline(spec["summary"])}</p>{summary_pills}</section>'
    # The footer identifies the report for a reader who lands at the bottom or prints the last page.
    footer_text = str(spec.get("footer") or "").strip() or " · ".join([str(spec["title"]).strip(), *[f"{key}{labels['colon']}{value}" for key, value in meta.items()]])
    footer = f'<footer class="report-footer">{esc(footer_text)}</footer>'
    body = f'<main class="report">{header}{answer}{body_blocks}{notes_html}{footer}</main>'
    template = (ROOT / "templates" / "base.html").read_text(encoding="utf-8")
    replacements = {
        "lang": esc(lang),
        "theme": esc(spec.get("theme") or preset["theme"]),
        "description": esc(description or plain_text(spec["summary"])),
        "title": esc(spec["title"]),
        "css": (ROOT / "assets" / "report.css").read_text(encoding="utf-8"),
        "body": body,
        "js": (ROOT / "assets" / "report.js").read_text(encoding="utf-8"),
    }
    # One pass over the template only, so "{{title}}" inside report text is never expanded.
    html_text = re.sub(r"\{\{(\w+)\}\}", lambda match: replacements[match.group(1)], template)
    return html_text, resolver.assets, resolver.inline_bytes


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render Report IR JSON as a portable visual HTML report")
    parser.add_argument("input", help="Report IR JSON")
    parser.add_argument("-o", "--output", help="Output .html file")
    parser.add_argument("--validate", action="store_true", help="Lint the Report IR and exit; lists every error and warning, writes nothing")
    parser.add_argument("--asset-mode", choices=sorted(ASSET_MODES), default="offline")
    parser.add_argument("--image-provider", choices=sorted(PROVIDERS), default="auto")
    parser.add_argument("--confirm-public-upload", action="store_true", help="Allow anonymous public image-host upload")
    parser.add_argument("--max-inline-bytes", type=int, default=0, help="Optional total source-image inline budget; 0 is unlimited")
    args = parser.parse_args(argv)
    source = Path(args.input).expanduser().resolve(strict=False)
    if not args.validate and not args.output:
        parser.error("-o/--output is required unless --validate is given")
    output = Path(args.output or "report.html").expanduser().resolve(strict=False)
    if output.suffix.lower() not in {".html", ".htm"}:
        print("output must end in .html or .htm", file=sys.stderr)
        return 2
    try:
        spec = load_spec(source)
        errors, warnings = lint(spec)
        if args.validate or errors:
            result = {"ok": not errors, "errors": errors, "warnings": warnings}
            if errors:
                result["error"] = "; ".join(errors)
            print(json.dumps(result, ensure_ascii=False, indent=2), file=sys.stderr if errors else sys.stdout)
            return 1 if errors else 0
        spec["__path__"] = str(source)
        html_text, assets, inline_bytes = render(spec, output, args.asset_mode, args.image_provider, args.confirm_public_upload, args.max_inline_bytes)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(html_text, encoding="utf-8")
        receipt = {"ok": True, "output": str(output), "bytes": output.stat().st_size, "asset_mode": args.asset_mode, "image_provider": args.image_provider, "inline_image_bytes": inline_bytes, "assets": assets, "warnings": warnings}
        receipt_path = output.with_suffix(".assets.json")
        receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(receipt, ensure_ascii=False))
        return 0
    except (BuildError, ValueError) as error:
        print(json.dumps({"ok": False, "error": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
