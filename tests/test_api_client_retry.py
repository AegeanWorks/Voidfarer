"""The agent client survives one transport hiccup without failing the campaign (ADR-473)."""

from __future__ import annotations

import io
import json
import unittest
import urllib.error
from unittest import mock

from voidfarer.agent_play import ApiClient


class _Response(io.BytesIO):
    def __init__(self, payload: dict, status: int = 200):
        super().__init__(json.dumps(payload).encode("utf-8"))
        self.status = status

    def __enter__(self):
        return self

    def __exit__(self, *exc_info):
        self.close()
        return False


class ApiClientRetryTest(unittest.TestCase):
    """A loaded machine must not read as an engine error (ADR-473)."""

    def test_a_single_timeout_is_retried(self):
        client = ApiClient(port=1)
        ok = _Response({"ok": True})
        with mock.patch(
            "voidfarer.agent_play.urllib.request.urlopen",
            side_effect=[TimeoutError("slow"), ok],
        ) as opener:
            status, payload = client.get("/api/state")
        self.assertEqual(opener.call_count, 2)
        self.assertEqual(status, 200)
        self.assertTrue(payload["ok"])

    def test_two_failures_still_report_the_transport_error(self):
        client = ApiClient(port=1)
        with mock.patch(
            "voidfarer.agent_play.urllib.request.urlopen",
            side_effect=urllib.error.URLError("refused"),
        ) as opener:
            status, payload = client.post("/api/jump", {"target": "sol"})
        self.assertEqual(opener.call_count, 2)
        self.assertEqual(status, 0)
        self.assertIn("transport failure", payload["message"])

    def test_an_http_error_is_not_retried(self):
        client = ApiClient(port=1)
        error = urllib.error.HTTPError(
            "http://127.0.0.1:1/api/state", 500, "boom", {},
            io.BytesIO(b'{"ok": false, "message": "engine refused"}'),
        )
        with mock.patch(
            "voidfarer.agent_play.urllib.request.urlopen",
            side_effect=error,
        ) as opener:
            status, payload = client.get("/api/state")
        self.assertEqual(opener.call_count, 1, "a served HTTP status is not a transport failure")
        self.assertEqual(status, 500)
        self.assertIn("engine refused", payload["message"])


if __name__ == "__main__":
    unittest.main()
