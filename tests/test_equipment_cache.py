"""The combined-equipment projection is cached per state version (ADR-551)."""

from __future__ import annotations

import unittest
from dataclasses import replace
from unittest.mock import patch

from voidfarer import engine as engine_module
from voidfarer.engine import SimulationEngine


def _engine() -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    return engine


class TestEquipmentCache(unittest.TestCase):
    def test_repeat_calls_within_one_state_compute_once(self):
        engine = _engine()
        with patch.object(
            engine_module, "calculate_equipment_bonuses",
            wraps=engine_module.calculate_equipment_bonuses,
        ) as counter:
            first = engine._combined_equipment()
            second = engine._combined_equipment()
        self.assertEqual(counter.call_count, 1)
        self.assertEqual(first, second)

    def test_a_state_assignment_invalidates_the_cache(self):
        engine = _engine()
        baseline = engine._combined_equipment()
        engine.state = engine._clone_state(
            ship=engine._clone_ship(message_bonuses={"combat_damage": 0.5})
        )
        boosted = engine._combined_equipment()
        self.assertAlmostEqual(
            boosted["combat_damage"] - baseline["combat_damage"], 0.5, places=6
        )

    def test_an_explicit_ship_argument_bypasses_the_cache(self):
        engine = _engine()
        plain = engine._combined_equipment()
        altered_ship = engine._clone_ship(message_bonuses={"combat_damage": 0.25})
        altered = engine._combined_equipment(altered_ship)
        self.assertAlmostEqual(
            altered["combat_damage"] - plain["combat_damage"], 0.25, places=6
        )
        again = engine._combined_equipment()
        self.assertEqual(again, plain, "the cached player ship must not absorb the argument")

    def test_mutation_of_the_returned_mapping_cannot_poison_the_cache(self):
        engine = _engine()
        first = engine._combined_equipment()
        first["combat_damage"] = 999.0
        second = engine._combined_equipment()
        self.assertNotEqual(second["combat_damage"], 999.0)

    def test_results_match_an_uncached_recompute(self):
        engine = _engine()
        cached = engine._combined_equipment()
        with patch.object(engine, "_equipment_cache", (None, None), create=True):
            fresh = engine._combined_equipment()
        self.assertEqual(cached, fresh)


if __name__ == "__main__":
    unittest.main()
