"""The narrative facade reports the cadet guide payload without changing the pair contract (ADR-559)."""

from __future__ import annotations

import unittest

from voidfarer.engine import SimulationEngine
from voidfarer.narrative import narrative_action, narrative_action_report


def _engine() -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    return engine


def _advance_to_power(engine: SimulationEngine) -> SimulationEngine:
    ok, msg, guidance = engine.guide_tutorial()
    assert ok, msg
    assert engine.orbit(guidance["target_body_id"])[0]
    assert engine.scan()[0]
    return engine


class TestNarrativeReport(unittest.TestCase):
    def test_the_report_returns_the_engine_guidance(self):
        engine = _advance_to_power(_engine())
        ok, message, guidance = narrative_action_report(engine, "tutorial_guide")
        self.assertTrue(ok, message)
        self.assertIsNotNone(guidance)
        self.assertEqual(guidance["step_id"], "step_power")
        self.assertEqual(guidance["ui_tab"], "reactor")

    def test_the_two_tuple_contract_is_unchanged(self):
        engine = _engine()
        pair = narrative_action(engine, "tutorial_guide")
        self.assertEqual(len(pair), 2)
        self.assertTrue(pair[0], pair[1])

    def test_other_actions_carry_no_guidance(self):
        engine = _engine()
        ok, message, guidance = narrative_action_report(engine, "tutorial_reset")
        self.assertTrue(ok, message)
        self.assertIsNone(guidance)

    def test_an_unknown_action_is_refused(self):
        ok, message, guidance = narrative_action_report(_engine(), "not_an_action")
        self.assertFalse(ok)
        self.assertIn("Unknown narrative action", message)
        self.assertIsNone(guidance)


if __name__ == "__main__":
    unittest.main()
