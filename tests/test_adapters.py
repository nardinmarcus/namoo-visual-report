#!/usr/bin/env python3
from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import image_host
import quickshare


class AdapterTests(unittest.TestCase):
    def test_public_upload_requires_confirmation_before_network(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            image = Path(temp) / "pixel.svg"
            image.write_text("<svg xmlns=\"http://www.w3.org/2000/svg\"></svg>", encoding="utf-8")
            with patch("image_host.request_upload") as request:
                with self.assertRaisesRegex(image_host.UploadError, "explicit public-upload confirmation"):
                    image_host.upload(image, "catbox", confirm_public=False)
                request.assert_not_called()

    def test_namoo_missing_key_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temp, patch.dict(os.environ, {"XDG_CONFIG_HOME": temp}, clear=False):
            os.environ.pop("IMAGE_HOST_API_KEY", None)
            with self.assertRaisesRegex(image_host.UploadError, "requires IMAGE_HOST_API_KEY"):
                image_host.namoo_settings()

    def test_quickshare_requires_replayable_create(self) -> None:
        with patch("quickshare.api", return_value=(200, {"success": True, "capabilities": {"conditionalWrites": []}})):
            with self.assertRaisesRegex(quickshare.ShareError, "nothing was uploaded"):
                quickshare.require_create_support("https://quickshare.example", "secret")

    def test_quickshare_success_clears_pending_and_uses_idempotency_key(self) -> None:
        with tempfile.TemporaryDirectory() as temp, patch.dict(os.environ, {"XDG_CONFIG_HOME": temp}, clear=False):
            base = "https://quickshare.example"
            pending = {"requestId": "request-123", "payload": {"htmlContent": "<h1>ok</h1>", "codeType": "html"}}
            responses = [
                (200, {"success": True, "capabilities": {"conditionalWrites": [{"operation": "share.create", "idempotency": {"replaySupported": True}}]}}),
                (200, {"success": True, "url": "https://quickshare.example/view/abc"}),
            ]
            with patch("quickshare.api", side_effect=responses) as api:
                result = quickshare.publish(base, "secret", pending)
                self.assertTrue(result["url"].endswith("/abc"))
                self.assertEqual(api.call_args_list[1].args[2], "POST")
                self.assertEqual(api.call_args_list[1].args[4], pending["payload"])
                self.assertEqual(api.call_args_list[1].args[5], "request-123")
            self.assertFalse(quickshare.state_file(base).exists())


if __name__ == "__main__":
    unittest.main()
