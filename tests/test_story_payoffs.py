"""Story payoffs: a bridge voice after each decision and a named ending reply (ADR-561).

The Nov-29 story-gaps report found the shipped `follow_up` slot is exercised, but no crew
member ever reacts to a choice and the final transmission never addresses the created
commander. Both are presentation over already-persisted state: a deterministic first
crew member, the choice's outcome text, and the saved commander name.
"""

from __future__ import annotations

import unittest

from voidfarer.engine import SimulationEngine
from voidfarer.logbook import NOTABLE_PREFIXES, trim_log
from voidfarer.models import CrewMember, StoryState
from voidfarer.story import (
    CAMPAIGN_CHAPTERS,
    ENDING_REPLY_STANZAS,
    ENDING_VARIANTS,
    ending_transmission,
)


def _engine() -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    engine.state = engine._clone_state(ship=engine._clone_ship(credits=5000))
    return engine


def _crew(member_id: str, name: str, role: str, morale: float = 70.0) -> CrewMember:
    return CrewMember(id=member_id, name=name, role=role, skill=4, morale=morale)


class TestBridgeVoice(unittest.TestCase):
    def test_a_named_crew_member_reacts_to_the_decision(self):
        engine = _engine()
        engine.state = engine._clone_state(
            ship=engine._clone_ship(
                credits=5000,
                crew=(_crew("crew_b", "Pilot Ryn", "pilot"), _crew("crew_a", "Sgt Vale", "marine")),
            )
        )
        ok, msg = engine.make_story_choice("choice_cipher_leak")
        self.assertTrue(ok, msg)
        voices = [
            line for line in engine.state.ship.flight_log if line.startswith("BRIDGE:")
        ]
        self.assertEqual(len(voices), 1)
        # Deterministic: the lowest crew id speaks, never an RNG draw.
        self.assertIn("Sgt Vale", voices[0])
        self.assertIn("marine", voices[0])
        self.assertIn("Commander", voices[0])
        self.assertLessEqual(len(voices[0]), 200)

    def test_an_empty_crew_keeps_the_log_clean(self):
        engine = _engine()
        engine.state = engine._clone_state(ship=engine._clone_ship(credits=5000, crew=()))
        ok, msg = engine.make_story_choice("choice_cipher_leak")
        self.assertTrue(ok, msg)
        self.assertFalse(
            any(line.startswith("BRIDGE:") for line in engine.state.ship.flight_log)
        )

    def test_the_voice_uses_the_first_sentence_of_the_outcome(self):
        engine = _engine()
        engine.state = engine._clone_state(
            ship=engine._clone_ship(credits=5000, crew=(_crew("crew_a", "Sgt Vale", "marine"),))
        )
        engine.make_story_choice("choice_cipher_leak")
        voice = next(
            line for line in engine.state.ship.flight_log if line.startswith("BRIDGE:")
        )
        self.assertIn("Log it, Commander", voice)

    def test_story_decisions_survive_trade_spam(self):
        self.assertIn("STORY DECISION:", NOTABLE_PREFIXES)
        entries = tuple(
            ["STORY DECISION: [The Leak] resolved. +100 cr."]
            + [f"AI TRADE: Captain {i} moved 2x water to Sol." for i in range(60)]
        )
        trimmed = trim_log(entries)
        self.assertTrue(any(line.startswith("STORY DECISION:") for line in trimmed))

    def test_the_voice_is_deterministic_across_two_runs(self):
        def run() -> list[str]:
            engine = _engine()
            engine.state = engine._clone_state(
                ship=engine._clone_ship(
                    credits=5000,
                    crew=(
                        _crew("crew_z", "Engineer Okafor", "engineer"),
                        _crew("crew_a", "Sgt Vale", "marine"),
                    ),
                )
            )
            engine.make_story_choice("choice_cipher_leak")
            return [
                line for line in engine.state.ship.flight_log if line.startswith("BRIDGE:")
            ]

        self.assertEqual(run(), run())


class TestEndingReply(unittest.TestCase):
    def test_every_ending_has_a_reply_stanza(self):
        self.assertEqual(set(ENDING_REPLY_STANZAS), set(ENDING_VARIANTS))

    def test_the_reply_addresses_the_commander_by_name(self):
        for ending_id in ENDING_VARIANTS:
            transmission = ending_transmission(
                ending_id, commander_name="Junia Vance"
            )
            self.assertIn("Junia Vance", transmission.message)
            self.assertNotIn("{commander}", transmission.message)
            rendered = ENDING_REPLY_STANZAS[ending_id].replace(
                "{commander}", "Junia Vance"
            )
            self.assertIn(rendered, transmission.message)
            # The shipped variant message stays intact in front of the reply.
            self.assertIn(ENDING_VARIANTS[ending_id]["message"], transmission.message)

    def test_the_default_commander_keeps_the_reply_readable(self):
        transmission = ending_transmission("ending_sentinel")
        self.assertIn("Commander", transmission.message)
        self.assertNotIn("{commander}", transmission.message)

    def test_the_engine_passes_the_saved_name_into_the_finale(self):
        engine = SimulationEngine(seed=42)
        engine.allow_decision_events = False
        engine.pause_time()
        story = StoryState(
            current_chapter_index=5,
            chapters=CAMPAIGN_CHAPTERS,
            transmission_log=(),
            reputation={"coalition": 40},
        )
        engine.state = engine._clone_state(
            ship=engine._clone_ship(
                story=story,
                credits=5000,
                commander_name="Asha Quill",
            )
        )
        ok, msg = engine.make_story_choice("choice_sign_charter")
        self.assertTrue(ok, msg)
        self.assertTrue(engine.state.ship.story.completed)
        last = engine.state.ship.story.transmission_log[-1]
        self.assertEqual(last.callsign, "Campaign-Epilogue")
        self.assertIn("Asha Quill", last.message)


if __name__ == "__main__":
    unittest.main()
