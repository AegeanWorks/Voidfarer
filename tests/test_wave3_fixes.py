"""Wave-3 subagent findings: parity, keyboard, voice, endgame and guard pins."""

from __future__ import annotations

import unittest
from pathlib import Path

from voidfarer.crew import crew_catalog
from voidfarer.enemies import ENEMY_ARCHETYPES
from voidfarer.engine import SimulationEngine
from voidfarer.models import StoryState
from voidfarer.signal_chain import chain_report
from voidfarer.story import CAMPAIGN_CHAPTERS

ROOT = Path(__file__).resolve().parents[1]
CLI = (ROOT / "voidfarer" / "cli.py").read_text(encoding="utf-8")
JS = (ROOT / "voidfarer" / "static" / "app.js").read_text(encoding="utf-8")
HTML = (ROOT / "voidfarer" / "static" / "index.html").read_text(encoding="utf-8")
DOCS = (ROOT / "tests" / "test_docs_truth.py").read_text(encoding="utf-8")


class CliParityTest(unittest.TestCase):
    def test_outpost_and_fleet_accept_canonical_action_names(self):
        start = CLI.index('outpost_p.add_argument("action"')
        self.assertIn('"repair_all"', CLI[start:start + 300])
        start = CLI.index('fleet_p.add_argument("action"')
        window = CLI[start:start + 1400]
        self.assertIn('"buy_drone"', window)
        self.assertIn('"repair"', window)


class KeyboardTest(unittest.TestCase):
    def test_shift_enter_sets_max_trade(self):
        self.assertTrue("e.shiftKey" in JS[JS.index(".btn-trade"):] if ".btn-trade" in JS else False)
        self.assertTrue("SHIFT+ENTER" in HTML, "trade help must name the key")
        self.assertTrue("e.shiftKey" in JS[JS.index(".btn-trade"):], "keydown must read shiftKey")

    def test_tab_cycling_scrolls_the_active_button_into_view(self):
        start = JS.index("switchRightTab(tabName")
        window = JS[start:start + 4000]
        self.assertIn("scrollIntoView", window)


class VoiceTest(unittest.TestCase):
    def test_crew_roles_have_a_shipboard_quip(self):
        rows = crew_catalog()
        self.assertTrue(rows)
        self.assertTrue(all(row.get("quip") for row in rows))

    def test_enemy_archetypes_have_a_challenge_line(self):
        self.assertTrue(ENEMY_ARCHETYPES)
        self.assertTrue(all(arch.challenge for arch in ENEMY_ARCHETYPES.values()))


class EndgameTest(unittest.TestCase):
    def test_chain_report_exposes_the_harbour_projection(self):
        report = chain_report(SimulationEngine(seed=42).state)
        self.assertIn("harbour_ready", report)
        self.assertIn("harbour_system_id", report)

    def test_completed_story_reports_forward_goals(self):
        engine = SimulationEngine(seed=42)
        story = StoryState(
            current_chapter_index=5, chapters=CAMPAIGN_CHAPTERS,
            completed=True, flags={"title_claimed": True},
        )
        engine.state = engine._clone_state(ship=engine._clone_ship(story=story))
        status = engine.story_status()
        self.assertIn("post_campaign", status)
        self.assertEqual(len(status["post_campaign"]), 3)


class GuardTest(unittest.TestCase):
    def test_the_baseline_numbers_are_literally_pinned(self):
        for literal in ("58", "59", "69", "10"):
            self.assertTrue(literal in DOCS, literal + " not pinned")


if __name__ == "__main__":
    unittest.main()
