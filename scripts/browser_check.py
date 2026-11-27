#!/usr/bin/env python3
"""Real-browser QA at phone and desktop widths. No usable browser is BLOCKED, never PASS.

Playwright is used when installed. Otherwise an installed Chromium-family browser is
driven through its own headless command line: the report is loaded in an iframe of the
exact viewport width inside a temporary harness page, and a probe reads the layout back.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

VIEWPORTS = (("mobile", 390, 844), ("desktop", 1440, 1000))
BROWSER_PATHS = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "C:/Program Files/Google/Chrome/Application/chrome.exe",
    "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
    "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
)
BROWSER_NAMES = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge", "microsoft-edge", "brave-browser")
# Headless Chromium will not lay a window out narrower than this, hence the iframe harness.
MIN_WINDOW = 500
CLI_LIMITS = [
    "probe runs in a temporary harness copy, not the delivered file",
    "network requests are read from resource timing, not intercepted",
    f"screenshots narrower than {MIN_WINDOW}px carry a grey margin on the right",
]
ERROR_PROBE = (
    "<script>window.__vr=[];addEventListener('error',e=>__vr.push(String(e.message||(e.target&&(e.target.src||e.target.href))||'error')),true);"
    "addEventListener('unhandledrejection',e=>__vr.push(String(e.reason)));"
    "(c=>{console.error=(...a)=>{__vr.push(a.join(' '));c.apply(console,a)}})(console.error);</script>"
)
READ_PROBE = """
const frame = document.getElementById('f');
frame.addEventListener('load', async () => {
  const w = frame.contentWindow, d = w.document, images = [...d.images];
  images.forEach(image => { image.loading = 'eager'; });
  await Promise.all(images.map(image => image.decode().catch(() => {})));
  await new Promise(done => setTimeout(done, 300));
  const out = document.createElement('pre');
  out.id = 'vr-probe';
  out.textContent = JSON.stringify({
    viewport: w.innerWidth,
    scrollWidth: d.documentElement.scrollWidth,
    scrollHeight: d.documentElement.scrollHeight,
    brokenImages: images.filter(image => !image.complete || image.naturalWidth === 0).map(image => image.src.slice(0, 200)),
    h1: d.querySelectorAll('h1').length,
    textLength: d.body.innerText.length,
    errors: w.__vr || [],
    remote: w.performance.getEntriesByType('resource').map(entry => entry.name).filter(name => /^https?:/.test(name)),
  });
  document.body.appendChild(out);
});
"""


def find_browser() -> str | None:
    """`VISUAL_REPORT_BROWSER` is authoritative when set, so a wrong path is BLOCKED rather than silently replaced."""
    override = os.environ.get("VISUAL_REPORT_BROWSER")
    if override:
        return override if Path(override).is_file() else None
    for candidate in BROWSER_PATHS:
        if Path(candidate).is_file():
            return candidate
    for name in BROWSER_NAMES:
        found = shutil.which(name)
        if found:
            return found
    return None


def harness(report: Path, width: int, height: int, probe: bool) -> str:
    source = report.read_text(encoding="utf-8")
    head = f'<base href="{html.escape(report.parent.as_uri() + "/", quote=True)}">' + (ERROR_PROBE if probe else "")
    source = re.sub(r"<head[^>]*>", lambda match: match.group(0) + head, source, count=1)
    script = f"<script>{READ_PROBE}</script>" if probe else ""
    return (
        '<!doctype html><meta charset="utf-8"><style>html,body{margin:0;background:#8a8f94}'
        f"iframe{{display:block;border:0;width:{width}px;height:{height}px}}</style>"
        f'<iframe id="f" srcdoc="{html.escape(source, quote=True)}"></iframe>{script}'
    )


def run_browser(browser: str, profile: Path, page: Path, width: int, height: int, offline: bool, *action: str) -> str:
    command = [
        browser, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check", "--hide-scrollbars",
        "--allow-file-access-from-files", f"--user-data-dir={profile}", f"--window-size={max(width, MIN_WINDOW)},{height}",
        "--virtual-time-budget=8000", *(["--host-resolver-rules=MAP * ~NOTFOUND"] if offline else []), *action, page.as_uri(),
    ]
    return subprocess.run(command, capture_output=True, text=True, timeout=90).stdout


def check_with_cli(browser: str, target: Path, offline: bool, shots: Path | None) -> list[dict]:
    results = []
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        for name, width, height in VIEWPORTS:
            page = work / f"{name}.html"
            page.write_text(harness(target, width, height, probe=True), encoding="utf-8")
            dom = run_browser(browser, work / "profile", page, width, height, offline, "--dump-dom")
            found = re.search(r'<pre id="vr-probe">(.*?)</pre>', dom, re.S)
            if not found:
                results.append({"viewport": name, "metrics": {}, "screenshot": None, "remote_requests": [], "errors": ["browser returned no layout probe"]})
                continue
            metrics = json.loads(html.unescape(found.group(1)))
            remote = metrics.pop("remote")
            errors = list(metrics.pop("errors"))
            if metrics["viewport"] != width:
                errors.append(f"browser laid the page out at {metrics['viewport']}px instead of {width}px")
            screenshot = None
            if shots:
                full = work / f"{name}-full.html"
                full.write_text(harness(target, width, metrics["scrollHeight"], probe=False), encoding="utf-8")
                screenshot = str(shots / f"{name}.png")
                run_browser(browser, work / "profile", full, width, metrics["scrollHeight"], offline, f"--screenshot={screenshot}")
                if not Path(screenshot).is_file():
                    errors.append("screenshot was not written")
                    screenshot = None
            results.append({"viewport": name, "metrics": metrics, "screenshot": screenshot, "remote_requests": remote, "errors": errors})
    return results


def check_with_playwright(sync_playwright, target: Path, offline: bool, shots: Path | None) -> list[dict]:
    results = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        for name, width, height in VIEWPORTS:
            context = browser.new_context(viewport={"width": width, "height": height}, offline=offline, reduced_motion="reduce")
            page = context.new_page()
            console_errors, page_errors, failed_requests, remote_requests = [], [], [], []
            page.on("console", lambda message, bucket=console_errors: bucket.append(message.text) if message.type == "error" else None)
            page.on("pageerror", lambda error, bucket=page_errors: bucket.append(str(error)))
            page.on("requestfailed", lambda request, bucket=failed_requests: bucket.append(request.url))
            page.on("request", lambda request, bucket=remote_requests: bucket.append(request.url) if request.url.startswith(("http://", "https://")) else None)
            page.goto(target.as_uri(), wait_until="load")
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            page.wait_for_timeout(250)
            page.evaluate("window.scrollTo(0, 0)")
            page.wait_for_timeout(100)
            metrics = page.evaluate("""() => ({
              viewport: window.innerWidth,
              scrollWidth: document.documentElement.scrollWidth,
              scrollHeight: document.documentElement.scrollHeight,
              brokenImages: [...document.images].filter(img => !img.complete || img.naturalWidth === 0).map(img => img.src),
              h1: document.querySelectorAll('h1').length,
              textLength: document.body.innerText.length
            })""")
            errors = list(console_errors) + list(page_errors) + [f"failed request: {url}" for url in failed_requests]
            screenshot = None
            if shots:
                screenshot = str(shots / f"{name}.png")
                page.screenshot(path=screenshot, full_page=True)
            results.append({"viewport": name, "metrics": metrics, "screenshot": screenshot, "remote_requests": remote_requests, "errors": errors})
            context.close()
        browser.close()
    return results


def judge(results: list[dict], offline: bool) -> None:
    """Layout rules shared by both engines, so a fallback run fails for the same reasons."""
    for result in results:
        metrics, errors = result["metrics"], result["errors"]
        if not metrics:
            continue
        if metrics["scrollWidth"] > metrics["viewport"] + 1:
            errors.append(f"page horizontal overflow: {metrics['scrollWidth']} > {metrics['viewport']}")
        if metrics["brokenImages"]:
            errors.append("broken images: " + ", ".join(metrics["brokenImages"]))
        if offline and result["remote_requests"]:
            errors.append("unexpected network requests: " + ", ".join(result["remote_requests"]))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render the final HTML at desktop and mobile widths")
    parser.add_argument("file")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--shots", help="Optional screenshot directory")
    parser.add_argument("--engine", choices=("auto", "playwright", "chromium-cli"), default="auto", help="auto prefers Playwright, then an installed Chromium-family browser")
    args = parser.parse_args(argv)
    target = Path(args.file).expanduser().resolve(strict=False)
    sync_playwright = None
    if args.engine in {"auto", "playwright"}:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            sync_playwright = None
    browser = None if sync_playwright or args.engine == "playwright" else find_browser()
    if not sync_playwright and not browser:
        reason = "Playwright is not installed" if args.engine == "playwright" else "Playwright is not installed and no Chromium-family browser was found (set VISUAL_REPORT_BROWSER)"
        print(json.dumps({"ok": False, "status": "BLOCKED", "reason": reason}, ensure_ascii=False))
        return 2
    if not target.is_file():
        print(json.dumps({"ok": False, "status": "FAIL", "errors": ["HTML file not found"]}, ensure_ascii=False))
        return 1
    shots = Path(args.shots).expanduser().resolve(strict=False) if args.shots else None
    if shots:
        shots.mkdir(parents=True, exist_ok=True)
    report = {"file": str(target), "offline": args.offline}
    try:
        if sync_playwright:
            results = check_with_playwright(sync_playwright, target, args.offline, shots)
            report["engine"] = "playwright"
        else:
            results = check_with_cli(browser, target, args.offline, shots)
            report.update({"engine": "chromium-cli", "browser": browser, "limits": CLI_LIMITS})
    except (OSError, subprocess.SubprocessError) as error:
        print(json.dumps({"ok": False, "status": "BLOCKED", "reason": f"browser could not be driven: {error}"}, ensure_ascii=False))
        return 2
    judge(results, args.offline)
    ok = all(not result["errors"] for result in results)
    print(json.dumps({"ok": ok, "status": "PASS" if ok else "FAIL", **report, "results": results}, ensure_ascii=False, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
