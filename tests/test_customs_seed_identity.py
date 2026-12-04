"""Customs encounters must be deterministic per save seed, not alias seed 0 to 42."""

import unittest
from unittest.mock import patch

from voidfarer.smuggling import generate_customs_encounter
from voidfarer.engine import SimulationEngine


class CustomsSeedIdentityTest(unittest.TestCase):
    @staticmethod
    def _fingerprint(seed: int) -> tuple:
        engine = SimulationEngine(seed=42)
        encounter = generate_customs_encounter(
            engine.current_system,
            {"fuel_cells": 2},
            engine.state.ship,
            seed=seed,
        )
        return (encounter.patrol_vessel, encounter.fine_amount, encounter.bribe_amount)

    def test_seed_zero_is_not_aliased_to_seed_42(self):
        self.assertNotEqual(self._fingerprint(0), self._fingerprint(42))

    def test_seed_zero_is_stable(self):
        self.assertEqual(self._fingerprint(0), self._fingerprint(0))


class JumpCustomsTriggerTest(unittest.TestCase):
    """A contraband run through a high-security jump can actually trigger the
    blocking customs encounter - the only play path that creates it (ADR-600)."""

    def test_jump_with_contraband_triggers_the_customs_encounter(self):
        engine = SimulationEngine(seed=42)
        engine.pause_time()
        engine.state = engine._clone_state(
            ship=engine._clone_ship(cargo={"xenoliths": 5}, fuel=60),
        )
        # Force the customs roll below any scan chance.
        patcher = patch.object(SimulationEngine, "_stable_unit", staticmethod(lambda *parts: 0.0))
        patcher.start()
        self.addCleanup(patcher.stop)
        ok, reason = engine.jump("alpha_centauri")  # security 0.9
        self.assertTrue(ok, reason)
        self.assertIsNotNone(engine.state.active_customs)


if __name__ == "__main__":
    unittest.main()
