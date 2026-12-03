"""The API type sweep fills every field and fails on a 5xx answer (ADR-480)."""

from __future__ import annotations

import unittest
from unittest import mock

from tools import api_type_sweep


class ApiTypeSweepTest(unittest.TestCase):
    def test_every_mode_fills_every_declared_field(self):
        payloads = api_type_sweep.adversarial_payloads(["quantity", "commodity_id"])
        self.assertEqual([name for name, _ in payloads], list(api_type_sweep.ADVERSARIAL_VALUES))
        for _name, body in payloads:
            self.assertEqual(set(body), {"quantity", "commodity_id"})

    def test_the_modes_include_types_guards_exist_for(self):
        values = api_type_sweep.ADVERSARIAL_VALUES
        self.assertIsInstance(values["bool"], bool)
        self.assertIsInstance(values["float"], float)
        self.assertGreaterEqual(values["huge"], 10 ** 18)
        self.assertLess(values["negative"], 0)
        self.assertIsNone(values["null"])

    def test_sweep_reports_500s(self):
        client = mock.Mock()
        client.get.return_value = (200, {"actions": [{"path": "/api/trade", "fields": ["quantity"]}]})
        client.post.return_value = (500, {"ok": False, "message": "boom"})
        with mock.patch.object(api_type_sweep, "ApiClient", return_value=client):
            report = api_type_sweep.sweep(1)
        self.assertFalse(report["ok"])
        self.assertEqual(report["requests"], len(api_type_sweep.ADVERSARIAL_VALUES))
        self.assertEqual(report["errors"][0]["status"], 500)

    def test_sweep_reports_dropped_connections(self):
        client = mock.Mock()
        client.get.return_value = (200, {"actions": [{"path": "/api/trade", "fields": ["quantity"]}]})
        client.post.return_value = (0, {"ok": False, "message": "transport failure"})
        with mock.patch.object(api_type_sweep, "ApiClient", return_value=client):
            report = api_type_sweep.sweep(1)
        self.assertFalse(report["ok"], "a dropped connection is an unhandled handler crash, not a pass")
        self.assertEqual(report["errors"][0]["status"], 0)

    def test_sweep_passes_when_every_route_refuses(self):
        client = mock.Mock()
        client.get.return_value = (200, {
            "actions": [
                {"path": "/api/trade", "fields": ["quantity"]},
                {"path": "/api/state", "fields": []},
            ]
        })
        client.post.return_value = (200, {"ok": False, "message": "refused"})
        with mock.patch.object(api_type_sweep, "ApiClient", return_value=client):
            report = api_type_sweep.sweep(1)
        self.assertTrue(report["ok"])
        self.assertEqual(report["routes"], 2)
        self.assertEqual(report["requests"], len(api_type_sweep.ADVERSARIAL_VALUES))

    def test_an_unreadable_catalog_fails_the_sweep(self):
        client = mock.Mock()
        client.get.return_value = (0, {"ok": False, "message": "transport failure"})
        with mock.patch.object(api_type_sweep, "ApiClient", return_value=client):
            report = api_type_sweep.sweep(1)
        self.assertFalse(report["ok"])
        self.assertIn("transport failure", report["message"])

    def test_json_mode_reports_the_verdict(self):
        report = {"ok": True, "routes": 3, "requests": 9, "errors": []}
        with mock.patch.object(api_type_sweep, "sweep", return_value=report):
            with mock.patch("builtins.print") as printer:
                code = api_type_sweep.main(["--json"])
        self.assertEqual(code, 0)
        self.assertIn('"ok": true', printer.call_args.args[0])


if __name__ == "__main__":
    unittest.main()
