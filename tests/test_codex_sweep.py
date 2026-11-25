"""The codex sweep tool grades a run and fails when an entry stays open (ADR-476)."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools import codex_sweep


def _row(seed: int, completed: int = 62, errors: int = 0) -> dict:
    return {
        "seed": seed,
        "steps": 6000,
        "errors": errors,
        "refusals": 4,
        "completed": completed,
        "total": 62,
        "open": [] if completed == 62 else [
            {"id": "privateer", "metric": "ships_captured", "value": 0, "target": 1}
        ],
        "stats": {},
    }


class CodexSweepTest(unittest.TestCase):
    def _run(self, rows, argv):
        with mock.patch.object(codex_sweep, "play_seed", side_effect=rows):
            with mock.patch("builtins.print") as printer:
                code = codex_sweep.main(argv)
        return code, printer

    def test_a_complete_sweep_passes(self):
        code, _ = self._run([_row(1), _row(2)], ["--seeds", "1,2"])
        self.assertEqual(code, 0)

    def test_an_open_entry_fails_the_sweep(self):
        code, printer = self._run([_row(1), _row(8, completed=61)], ["--seeds", "1,8"])
        self.assertEqual(code, 1)
        text = " ".join(str(call.args[0]) for call in printer.call_args_list if call.args)
        self.assertIn("privateer", text)

    def test_an_engine_error_fails_the_sweep(self):
        code, _ = self._run([_row(1, errors=1)], ["--seeds", "1"])
        self.assertEqual(code, 1)

    def test_the_default_seed_list_is_the_benchmark_six(self):
        self.assertEqual(codex_sweep.DEFAULT_SEEDS, "1,2,6,8,11,42")

    def test_misuse_is_refused(self):
        with self.assertRaises(SystemExit):
            codex_sweep.main(["--steps", "0"])
        with self.assertRaises(SystemExit):
            codex_sweep.main(["--seeds", "one,two"])
        with self.assertRaises(SystemExit):
            codex_sweep.main(["--seeds", " , "])

    def test_json_mode_reports_the_same_verdict(self):
        calls = []

        def fake_print(*args, **kwargs):
            calls.append(" ".join(str(arg) for arg in args))

        with mock.patch.object(codex_sweep, "play_seed", side_effect=[_row(1)]):
            with mock.patch("builtins.print", side_effect=fake_print):
                code = codex_sweep.main(["--seeds", "1", "--json"])
        self.assertEqual(code, 0)
        payload = json.loads(calls[0])
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["results"][0]["seed"], 1)


if __name__ == "__main__":
    unittest.main()
