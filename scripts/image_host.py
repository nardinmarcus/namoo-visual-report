#!/usr/bin/env python3
"""Optional image upload providers. Inline rendering never imports network code."""
from __future__ import annotations

import argparse
import json
import mimetypes
import os
import secrets
import stat
import sys
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlparse
from urllib.request import Request, urlopen


class UploadError(Exception):
    pass


LIMITS = {"namoo": 20 * 1024 * 1024, "catbox": 200 * 1024 * 1024, "0x0": 512 * 1024 * 1024, "custom": 512 * 1024 * 1024}
PUBLIC_PROVIDERS = {"catbox", "0x0"}


def secure_url(value: Any) -> str:
    url = str(value or "").strip()
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise UploadError("upload response did not contain a valid HTTP(S) URL")
    return url


def namoo_settings() -> tuple[str, str]:
    key = os.environ.get("IMAGE_HOST_API_KEY", "")
    base = os.environ.get("IMAGE_HOST_BASE_URL", "https://image.namooca.com")
    config = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "namoo-image-host" / "config.env"
    if config.exists():
        if os.name == "posix" and stat.S_IMODE(config.stat().st_mode) & 0o077:
            raise UploadError(f"image host config permissions must be 0600: {config}")
        for raw in config.read_text(encoding="utf-8").splitlines():
            if "=" not in raw or raw.lstrip().startswith("#"):
                continue
            name, value = raw.split("=", 1)
            value = value.strip().strip('"').strip("'")
            if name.strip() == "IMAGE_HOST_API_KEY" and not key:
                key = value
            elif name.strip() == "IMAGE_HOST_BASE_URL" and "IMAGE_HOST_BASE_URL" not in os.environ:
                base = value
    if not key.startswith("ih_"):
        raise UploadError("Namoo provider requires IMAGE_HOST_API_KEY (ih_...) or its secure config")
    return key, base.rstrip("/")


def preflight(path: Path, provider: str) -> tuple[Path, str, int]:
    resolved = path.expanduser().resolve(strict=False)
    if not resolved.is_file():
        raise UploadError(f"image is not a regular file: {path}")
    mime = mimetypes.guess_type(resolved.name, strict=False)[0] or "application/octet-stream"
    if not mime.startswith("image/"):
        raise UploadError(f"only image/* uploads are supported: {resolved.name}")
    size = resolved.stat().st_size
    if size > LIMITS[provider]:
        raise UploadError(f"image exceeds {provider} size limit: {resolved.name}")
    return resolved, mime, size


def multipart(path: Path, mime: str, file_field: str, fields: dict[str, str]) -> tuple[bytes, str]:
    boundary = "----visual-report-" + secrets.token_hex(16)
    filename = path.name.replace('"', "_").replace("\r", "_").replace("\n", "_")
    filename_star = quote(path.name, safe="")
    chunks = []
    for name, value in fields.items():
        chunks.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{value}\r\n'.encode("utf-8"))
    header = (
        f'--{boundary}\r\nContent-Disposition: form-data; name="{file_field}"; '
        f'filename="{filename}"; filename*=UTF-8\'\'{filename_star}\r\n'
        f'Content-Type: {mime}\r\n\r\n'
    ).encode("utf-8")
    chunks.extend([header, path.read_bytes(), f"\r\n--{boundary}--\r\n".encode("ascii")])
    return b"".join(chunks), boundary


def request_upload(path: Path, provider: str, timeout: float) -> str:
    resolved, mime, size = preflight(path, provider)
    fields: dict[str, str] = {}
    headers = {"Accept": "application/json, text/plain", "User-Agent": "namoo-visual-report/0.1"}
    file_field = "file"
    response_field = "url"
    if provider == "namoo":
        key, base = namoo_settings()
        endpoint = base if base.endswith("/api/v1/upload") else base + "/api/v1/upload"
        headers["Authorization"] = f"Bearer {key}"
    elif provider == "catbox":
        endpoint = "https://catbox.moe/user/api.php"
        file_field = "fileToUpload"
        fields["reqtype"] = "fileupload"
    elif provider == "0x0":
        endpoint = "https://0x0.st"
        headers["User-Agent"] = "namoo-visual-report/0.1 (anonymous image upload; explicit user selection)"
    elif provider == "custom":
        endpoint = os.environ.get("VISUAL_REPORT_UPLOAD_URL", "")
        secure_url(endpoint)
        file_field = os.environ.get("VISUAL_REPORT_UPLOAD_FIELD", "file")
        response_field = os.environ.get("VISUAL_REPORT_UPLOAD_RESPONSE_FIELD", "url")
        token = os.environ.get("VISUAL_REPORT_UPLOAD_TOKEN", "")
        if token:
            headers["Authorization"] = f"Bearer {token}"
    else:
        raise UploadError(f"unknown image provider: {provider}")
    body, boundary = multipart(resolved, mime, file_field, fields)
    headers["Content-Type"] = f"multipart/form-data; boundary={boundary}"
    request = Request(endpoint, data=body, method="POST", headers=headers)
    try:
        with urlopen(request, timeout=timeout) as response:
            payload = response.read()
    except HTTPError as error:
        detail = error.read(1024).decode("utf-8", "replace").strip()
        raise UploadError(f"{provider} upload failed with HTTP {error.code}: {detail[:300]}") from error
    except (URLError, TimeoutError, OSError) as error:
        reason = getattr(error, "reason", None) or str(error)
        raise UploadError(f"{provider} upload outcome is unconfirmed: {reason}; do not retry blindly") from error
    if provider in {"catbox", "0x0"}:
        return secure_url(payload.decode("utf-8", "replace").strip())
    try:
        data = json.loads(payload.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise UploadError(f"{provider} returned invalid JSON") from error
    if not isinstance(data, dict):
        raise UploadError(f"{provider} returned an invalid response")
    if provider == "namoo" and data.get("success") is not True:
        raise UploadError(str(data.get("message") or "Namoo upload was rejected"))
    return secure_url(data.get(response_field))


def upload(path: Path, provider: str, timeout: float = 120.0, confirm_public: bool = False) -> dict[str, Any]:
    if provider in PUBLIC_PROVIDERS and not confirm_public:
        raise UploadError(f"{provider} is a public third-party host; explicit public-upload confirmation is required")
    url = request_upload(path, provider, timeout)
    return {"input": str(path), "provider": provider, "url": url}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Upload images through an explicitly selected provider")
    parser.add_argument("files", nargs="+", help="Local image files")
    parser.add_argument("--provider", required=True, choices=sorted(LIMITS))
    parser.add_argument("--confirm-public", action="store_true", help="Confirm upload to an anonymous public third-party host")
    parser.add_argument("--timeout", type=float, default=120.0)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    results = []
    failed = False
    for raw in args.files:
        try:
            results.append(upload(Path(raw), args.provider, args.timeout, args.confirm_public))
        except UploadError as error:
            failed = True
            results.append({"input": raw, "provider": args.provider, "error": str(error)})
    if args.json:
        print(json.dumps({"results": results}, ensure_ascii=False, indent=2))
    else:
        for result in results:
            print(result.get("url") or f"{result['input']}: {result['error']}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
