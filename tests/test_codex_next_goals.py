"""The codex projects the nearest goals instead of only listing 62 milestones."""

from __future__ import annotations

import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from voidfarer.cli import cmd_codex
from voidfarer.codex import build_codex_report
from voidfarer.engine import SimulationEngine

STATIC = Path(__file__).resolve().parents[1] / "voidfarer" / "static"
HTML = (STATIC / "index.html").read_text(encoding="utf-8")
JS = (STATIC / "app.js").read_text(encoding="utf-8")


class CodexNextGoalTest(unittest.TestCase):
    def test_report_projects_the_three_nearest_open_goals(self):
        report = build_codex_report(SimulationEngine(seed=42).state)
        goals = report["next_goals"]
        self.assertEqual(len(goals), 3)
        remaining = [goal["remaining"] for goal in goals]
        self.assertEqual(remaining, sorted(remaining))
        for goal in goals:
            self.assertFalse(goal["completed"])
            self.assertFalse(goal["claimed"])
            self.assertGreater(goal["remaining"], 0)
            self.assertTrue(goal["title"])

    def test_cli_shows_the_projection(self):
        with redirect_stdout(io.StringIO()) as out:
            cmd_codex(SimulationEngine(seed=42), None, [])
        self.assertIn("NEXT GOALS", out.getvalue())

    def test_cockpit_has_a_stable_projection_hook(self):
        self.assertTrue('id="codexNextGoals"' in HTML, "missing codexNextGoals hook")
        self.assertTrue('data-testid="codex-next-goals"' in HTML, "missing testid")
        self.assertTrue("next_goals" in JS, "renderCodex must consume next_goals")


if __name__ == "__main__":
    unittest.main()
