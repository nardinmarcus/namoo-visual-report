#!/usr/bin/env python3
"""Explicit QuickShare create/resume adapter with idempotent recovery."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import stat
import sys
import uuid
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class ShareError(Exception):
    pass


def settings() -> tuple[str, str]:
    base = os.environ.get("QUICKSHARE_URL", "").rstrip("/")
    key = os.environ.get("QUICKSHARE_API_KEY", "")
    if not base.startswith(("http://", "https://")) or not key:
        raise ShareError("set QUICKSHARE_URL and QUICKSHARE_API_KEY before publishing")
    return base, key


def state_file(base: str) -> Path:
    root = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "namoo-visual-report" / "quickshare"
    root.mkdir(parents=True, exist_ok=True, mode=0o700)
    if os.name == "posix":
        os.chmod(root, 0o700)
    return root / (hashlib.sha256(base.encode("utf-8")).hexdigest()[:20] + "-pending.json")


def save_pending(path: Path, payload: dict[str, Any]) -> None:
    staged = path.with_suffix(".tmp")
    staged.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    os.chmod(staged, 0o600)
    staged.replace(path)


def api(base: str, key: str, method: str, path: str, payload: dict[str, Any] | None = None, request_id: str | None = None) -> tuple[int, dict[str, Any]]:
    headers = {"X-API-Key": key, "Accept": "application/json"}
    data = None
    if payload is not None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json"
    if request_id:
        headers["Idempotency-Key"] = request_id
    request = Request(base + path, data=data, method=method, headers=headers)
    try:
        with urlopen(request, timeout=60) as response:
            raw = response.read()
            status = response.status
    except HTTPError as error:
        raw = error.read()
        status = error.code
    except (URLError, TimeoutError, OSError) as error:
        reason = getattr(error, "reason", None) or str(error)
        raise ShareError(f"network outcome is unconfirmed: {reason}") from error
    try:
        body = json.loads(raw.decode("utf-8")) if raw else {}
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise ShareError(f"QuickShare returned invalid JSON (HTTP {status})") from error
    return status, body if isinstance(body, dict) else {}


def require_create_support(base: str, key: str) -> None:
    status, body = api(base, key, "GET", "/api/v1/capabilities")
    writes = body.get("capabilities", {}).get("conditionalWrites", []) if body.get("success") is True else []
    supported = status // 100 == 2 and any(
        item.get("operation") == "share.create" and item.get("idempotency", {}).get("replaySupported") is True
        for item in writes if isinstance(item, dict)
    )
    if not supported:
        raise ShareError("QuickShare does not advertise replayable idempotent create; nothing was uploaded")


def publish(base: str, key: str, pending: dict[str, Any]) -> dict[str, Any]:
    require_create_support(base, key)
    path = state_file(base)
    save_pending(path, pending)
    try:
        status, body = api(base, key, "POST", "/api/v1/share", pending["payload"], pending["requestId"])
    except ShareError as error:
        raise ShareError(f"{error}; pending request retained for --resume") from error
    if status // 100 != 2:
        path.unlink(missing_ok=True)
        message = body.get("message") or body.get("error") or f"HTTP {status}"
        if status == 503:
            save_pending(path, pending)
            raise ShareError(f"{message}; pending request retained for --resume")
        raise ShareError(f"QuickShare rejected the upload: {message}")
    if body.get("success") is not True or not str(body.get("url", "")).startswith(("http://", "https://")):
        raise ShareError("QuickShare response is unconfirmed; pending request retained for --resume")
    path.unlink(missing_ok=True)
    return body


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Publish one HTML report to QuickShare only on explicit request")
    parser.add_argument("file", nargs="?", help="Existing .html report")
    parser.add_argument("--title")
    parser.add_argument("--protected", action="store_true", help="Request server-side password protection")
    parser.add_argument("--resume", action="store_true", help="Replay the private pending request with its original idempotency key")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        base, key = settings()
        if args.resume:
            pending_path = state_file(base)
            if not pending_path.is_file():
                raise ShareError("no pending QuickShare request")
            if os.name == "posix" and stat.S_IMODE(pending_path.stat().st_mode) & 0o077:
                raise ShareError("pending request permissions must be 0600")
            pending = json.loads(pending_path.read_text(encoding="utf-8"))
        else:
            if not args.file:
                raise ShareError("provide an HTML file or use --resume")
            source = Path(args.file).expanduser().resolve(strict=False)
            if not source.is_file() or source.suffix.lower() not in {".html", ".htm"}:
                raise ShareError("input must be an existing .html file")
            payload: dict[str, Any] = {"htmlContent": source.read_text(encoding="utf-8"), "codeType": "html"}
            if args.title:
                payload["title"] = args.title
            if args.protected:
                payload["isProtected"] = True
            pending = {"requestId": str(uuid.uuid4()), "payload": payload}
        result = publish(base, key, pending)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(result["url"])
            if result.get("password"):
                print(f"Password: {result['password']}")
        return 0
    except (ShareError, OSError, json.JSONDecodeError) as error:
        print(str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
