#!/usr/bin/env python3
"""Deterministic structural, safety, and offline checks for generated reports."""
from __future__ import annotations

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
NETWORK_TOKENS = re.compile(r"\b(?:fetch\s*\(|XMLHttpRequest\b|WebSocket\b|sendBeacon\b)", re.I)
# Only what an unrendered template leaves behind, anchored to its tags: report text is escaped and can never
# produce them, so a report that quotes "{{body}}" or mentions TODO still passes.
PLACEHOLDERS = re.compile(r"<title>\{\{title\}\}</title>|<style>\s*\{\{css\}\}|<body>\s*\{\{body\}\}|<script>\s*\{\{js\}\}|data-theme=\"\{\{theme\}\}\"")


class Inspector(HTMLParser):
    def __init__(self, source: str, offline: bool):
        super().__init__(convert_charrefs=True)
        self.source = source
        self.offline = offline
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.ids: set[str] = set()
        self.refs: list[str] = []
        self.stack: list[str] = []
        self.h1 = 0
        self.main = 0
        self.title = 0
        self.viewport = False
        self.remote_images = 0

    def error(self, message: str) -> None:
        self.errors.append(f"line {self.getpos()[0]}: {message}")

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_dict = {key: value or "" for key, value in attrs}
        if tag not in VOID:
            self.stack.append(tag)
        if tag == "h1":
            self.h1 += 1
        elif tag == "main":
            self.main += 1
        elif tag == "title" and "svg" not in self.stack:
            self.title += 1
        elif tag == "meta" and attrs_dict.get("name", "").lower() == "viewport":
            self.viewport = True
        element_id = attrs_dict.get("id")
        if element_id:
            if element_id in self.ids:
                self.error(f"duplicate id: {element_id}")
            self.ids.add(element_id)
        for attr in ("href", "src", "poster"):
            value = attrs_dict.get(attr, "")
            if value.startswith("#") and len(value) > 1:
                self.refs.append(value[1:])
            if value.lower().startswith("javascript:"):
                self.error(f"unsafe {attr}: javascript URL")
        for key, value in attrs:
            if key.lower().startswith("on"):
                self.error(f"inline event handler is not allowed: {key}")
        if tag == "script" and attrs_dict.get("src"):
            self.error("external scripts are not allowed")
        if tag == "link" and attrs_dict.get("href"):
            self.error("external linked resources are not allowed; inline essential CSS")
        if tag == "img":
            src = attrs_dict.get("src", "")
            if not attrs_dict.get("alt", "").strip():
                self.error("image is missing meaningful alt text")
            if not src:
                self.error("image has no src")
            elif src.startswith(("http://", "https://")):
                self.remote_images += 1
                if self.offline:
                    self.error(f"remote image in offline report: {src}")
            elif not src.startswith(("data:image/", "assets/")):
                self.error(f"unsupported image src: {src}")
        if tag == "iframe":
            self.error("iframe is not allowed")

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack and self.stack[-1] == tag:
            self.stack.pop()

    def handle_endtag(self, tag: str) -> None:
        if tag in VOID:
            return
        if not self.stack:
            self.error(f"unexpected closing tag: {tag}")
            return
        if self.stack[-1] == tag:
            self.stack.pop()
            return
        if tag in self.stack:
            self.error(f"misnested closing tag: {tag}; current open tag is {self.stack[-1]}")
            while self.stack and self.stack[-1] != tag:
                self.stack.pop()
            if self.stack:
                self.stack.pop()
        else:
            self.error(f"closing tag without opener: {tag}")

    def finish(self) -> None:
        for tag in reversed(self.stack):
            self.error(f"unclosed tag: {tag}")
        for ref in self.refs:
            if ref not in self.ids:
                self.error(f"broken local anchor: #{ref}")
        if self.h1 != 1:
            self.errors.append(f"expected exactly one h1, found {self.h1}")
        if self.main != 1:
            self.errors.append(f"expected exactly one main, found {self.main}")
        if self.title != 1:
            self.errors.append(f"expected exactly one title, found {self.title}")
        if not self.viewport:
            self.errors.append("missing viewport meta")
        if PLACEHOLDERS.search(self.source):
            self.errors.append("template placeholder remains; the report was not rendered")
        if NETWORK_TOKENS.search(self.source):
            self.errors.append("active network API found in report script")
        if re.search(r"url\(\s*['\"]?https?://", self.source, re.I):
            self.errors.append("remote CSS resource found")
        if self.remote_images:
            self.warnings.append(f"report loads {self.remote_images} remote image(s); offline viewing is not complete")


def check(path: Path, offline: bool) -> dict:
    source = path.read_text(encoding="utf-8")
    inspector = Inspector(source, offline)
    inspector.feed(source)
    inspector.close()
    inspector.finish()
    if not source.lstrip().lower().startswith("<!doctype html>"):
        inspector.errors.insert(0, "missing HTML5 doctype")
    size = path.stat().st_size
    if size > 5 * 1024 * 1024:
        inspector.warnings.append(f"HTML is {size} bytes; consider external image assets or local asset mode")
    for match in re.findall(r'<img\b[^>]*\bsrc=["\'](assets/[^"\']+)["\']', source, re.I):
        target = path.parent / match
        if not target.is_file():
            inspector.errors.append(f"missing local image: {match}")
    return {
        "ok": not inspector.errors,
        "file": str(path),
        "bytes": size,
        "mode": "offline" if offline else "share",
        "errors": inspector.errors,
        "warnings": inspector.warnings,
        "checks": {
            "single_h1": inspector.h1 == 1,
            "single_main": inspector.main == 1,
            "viewport": inspector.viewport,
            "remote_images": inspector.remote_images,
            "external_scripts": False,
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a generated visual report")
    parser.add_argument("file", help="Generated HTML file")
    parser.add_argument("--offline", action="store_true", help="Forbid all remote images as well as active network dependencies")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    path = Path(args.file).expanduser().resolve(strict=False)
    try:
        result = check(path, args.offline)
    except OSError as error:
        result = {"ok": False, "file": str(path), "errors": [str(error)], "warnings": []}
    print(json.dumps(result, ensure_ascii=False, indent=2 if args.json else None))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
