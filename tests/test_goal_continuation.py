"""Continuation fixes: codex claim-all, academy flair, accessible vital labels."""

from __future__ import annotations

import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from voidfarer.cli import cmd_codex
from voidfarer.engine import SimulationEngine

STATIC = Path(__file__).resolve().parents[1] / "voidfarer" / "static"
HTML = (STATIC / "index.html").read_text(encoding="utf-8")
JS = (STATIC / "app.js").read_text(encoding="utf-8")


class CodexCascadeTest(unittest.TestCase):
    def test_cli_claim_all_reports_each_claimed_entry(self):
        engine = SimulationEngine(seed=42)
        stats = dict(engine.state.stats)
        stats["jumps"] = 5
        engine.state = engine._clone_state(stats=stats)
        with redirect_stdout(io.StringIO()) as out:
            code = cmd_codex(engine, None, ["codex", "claim-all"])
        self.assertEqual(code, 0)
        self.assertIn("CLAIM ALL", out.getvalue())
        self.assertTrue(engine.state.codex.claimed)

    def test_cockpit_has_a_claim_all_control(self):
        self.assertTrue('data-testid="codex-claim-all"' in HTML, "missing claim-all button")
        self.assertTrue("claimAllCodex" in JS, "missing claim-all handler")


class AcademyFlairTest(unittest.TestCase):
    def test_completing_a_step_emits_a_deterministic_flair_line(self):
        engine = SimulationEngine(seed=42)
        logs = engine._progress_tutorial("orbit")[4]
        self.assertTrue(any("CADET FLAIR" in line for line in logs), logs)


class VitalAccessibilityTest(unittest.TestCase):
    def test_actionable_vital_cards_get_accessible_names(self):
        self.assertTrue('card.setAttribute("aria-label", label)' in JS, "no accessible name wiring")
        for text in ("Patch hull", "Repair hull", "Burn a fuel cell", "Call for rescue"):
            self.assertTrue(text in JS, text + " label missing")


if __name__ == "__main__":
    unittest.main()
