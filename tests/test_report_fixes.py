"""Failing-first tests for fixes named in the 2026-11-29 subagent reports."""

from __future__ import annotations

import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

from voidfarer.engine import SimulationEngine
from voidfarer.models import StoryState, TutorialState
from voidfarer.pirates import pirate_risk
from voidfarer.research import RESEARCH_PROJECTS
from voidfarer.story import (
    CAMPAIGN_CHAPTERS, ending_epilogue, generate_initial_story,
)

STATIC = Path(__file__).resolve().parents[1] / "voidfarer" / "static"
HTML = (STATIC / "index.html").read_text(encoding="utf-8")
JS = (STATIC / "app.js").read_text(encoding="utf-8")


class StoryFlagPreservationTest(unittest.TestCase):
    def test_arrival_keeps_flags_and_ending_when_transmission_is_missing(self):
        engine = SimulationEngine(seed=42)
        story = StoryState(
            current_chapter_index=1,
            chapters=CAMPAIGN_CHAPTERS,
            transmission_log=(),
            flags={"intel_leaked_syndicate": True},
            ending_id="ending_shadow_broker",
        )
        engine.state = engine._clone_state(
            ship=engine._clone_ship(story=story, fuel=60)
        )
        engine.jump("sirius")
        after = engine.state.ship.story
        self.assertTrue(after.flags.get("intel_leaked_syndicate"))
        self.assertEqual(after.ending_id, "ending_shadow_broker")


class StoryAftermathTest(unittest.TestCase):
    def test_acts_two_three_five_and_six_have_aftermath_transmissions(self):
        for chapter in CAMPAIGN_CHAPTERS:
            if chapter.chapter_index in (0, 3):
                continue
            with self.subTest(chapter=chapter.title):
                for choice in chapter.choices:
                    self.assertIsNotNone(
                        choice.follow_up,
                        choice.id + " has no aftermath transmission",
                    )

    def test_aftermath_names_the_commander_they_created(self):
        engine = SimulationEngine(seed=42)
        story = replace(generate_initial_story("Nyx"), current_chapter_index=1)
        engine.state = engine._clone_state(
            ship=engine._clone_ship(
                story=story, commander_name="Nyx", current_system_id="sirius"
            )
        )
        ok, _ = engine.make_story_choice("choice_salvage_core")
        self.assertTrue(ok)
        messages = [t.message for t in engine.state.ship.story.transmission_log]
        self.assertTrue(any("Nyx" in message for message in messages))


class HarbourEpilogueTest(unittest.TestCase):
    def test_completed_chain_adds_the_first_harbour_stanza(self):
        base = ending_epilogue("ending_sentinel", {"charter_signed_coalition": True})
        self.assertNotIn("First Harbour", base)
        with_harbour = ending_epilogue(
            "ending_sentinel", {"charter_signed_coalition": True}, harbour_open=True
        )
        self.assertIn("First Harbour", with_harbour)
        self.assertIn("Coalition seal", with_harbour)

    def test_status_epilogue_reads_the_persisted_chain(self):
        engine = SimulationEngine(seed=42)
        story = StoryState(
            current_chapter_index=5,
            chapters=CAMPAIGN_CHAPTERS,
            completed=True,
            flags={"title_claimed": True},
        )
        engine.state = engine._clone_state(ship=engine._clone_ship(story=story))
        self.assertNotIn(
            "First Harbour",
            engine.story_status()["ending"]["epilogue"],
        )
        chain = engine.state.signal_chain.__class__(
            fragments=("beacon_cipher", "lattice_index", "vault_key"),
            completed=True,
        )
        engine.state = engine._clone_state(signal_chain=chain)
        self.assertIn(
            "First Harbour",
            engine.story_status()["ending"]["epilogue"],
        )


class ResearchTruthTest(unittest.TestCase):
    def test_entangled_lattice_does_not_promise_shielding_it_cannot_deliver(self):
        project = next(p for p in RESEARCH_PROJECTS if p.id == "quantum_shielding")
        self.assertNotIn("Deflector", project.name)
        self.assertNotIn("shield", project.description.lower())
        self.assertIn("damage", project.description.lower())


class SilentRunningTest(unittest.TestCase):
    def test_pirate_risk_accepts_the_reactor_encounter_multiplier(self):
        system = SimulationEngine(seed=42).state.systems["sol"]
        base = pirate_risk(system, 0).chance
        quiet = pirate_risk(system, 0, encounter_mult=0.8).chance
        self.assertLess(quiet, base)
        self.assertAlmostEqual(quiet, base * 0.8, places=6)

    def test_jump_passes_silent_running_to_pirate_risk(self):
        engine = SimulationEngine(seed=42)
        engine.allow_decision_events = True
        stats = dict(engine.state.stats)
        stats["jumps"] = 5
        engine.state = engine._clone_state(
            ship=engine._clone_ship(
                reactor=replace(engine.state.ship.reactor, mode="silent"),
                tutorial=TutorialState(active=False, completed=True),
                fuel=60,
            ),
            stats=stats,
        )
        with patch("voidfarer.engine.pirate_risk", wraps=pirate_risk) as risk:
            engine.jump("alpha_centauri")
        self.assertTrue(any(
            call.kwargs.get("encounter_mult") == 0.80 for call in risk.call_args_list
        ))


class ObjectiveHandoffTest(unittest.TestCase):
    def test_objective_strip_offers_the_comms_choice_entry(self):
        self.assertIn('id="btnObjectiveChoose"', HTML)
        self.assertIn('data-testid="objective-choose"', HTML)
        start = JS.index("renderMissionPins()")
        end = JS.index("plotSystemOnMap(", start)
        self.assertIn('switchRightTab("story")', JS[start:end])


if __name__ == "__main__":
    unittest.main()
