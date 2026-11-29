"""Wave-7 fixes: REPL promises, honest stance hint, VIA labels, research visibility."""

from __future__ import annotations

import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from voidfarer.cli import cmd_repl
from voidfarer.engine import SimulationEngine
from voidfarer.messaging import via_label
from voidfarer.storage import StorageManager

ROOT = Path(__file__).resolve().parents[1]
APP_JS = (ROOT / "voidfarer" / "static" / "app.js").read_text(encoding="utf-8")
DOC = (ROOT / "docs" / "COCKPIT.md").read_text(encoding="utf-8")


class ReplTest(unittest.TestCase):
    def test_documented_repl_commands_are_dispatched(self):
        with TemporaryDirectory() as tmp:
            engine = SimulationEngine(seed=42)
            with patch("builtins.input", side_effect=["odds", "chain", "exit"]):
                with redirect_stdout(io.StringIO()) as out:
                    cmd_repl(engine, StorageManager(tmp))
        self.assertNotIn("Unknown command", out.getvalue())
        self.assertIn("JACKPOT", out.getvalue())
        self.assertIn("PRECURSOR SIGNAL", out.getvalue())


class StanceTest(unittest.TestCase):
    def test_aggressive_no_longer_promises_an_evasion_penalty(self):
        self.assertNotIn("-30% evasion", APP_JS)
        self.assertNotIn("-30% evasion", DOC)
        self.assertIn("evasion unchanged", APP_JS)


class ViaTest(unittest.TestCase):
    def test_via_label_uses_provenance_only(self):
        self.assertEqual(via_label("negotiate"), "VIA NEGOTIATE")
        self.assertNotIn("outcome", via_label("negotiate").lower())


class ResearchVisibilityTest(unittest.TestCase):
    def test_snapshot_forwards_locked_and_next_research(self):
        snapshot = SimulationEngine(seed=42).get_status_snapshot()
        self.assertIn("locked", snapshot["research"])
        self.assertIn("next", snapshot["research"])


if __name__ == "__main__":
    unittest.main()
