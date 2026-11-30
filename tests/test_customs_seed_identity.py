"""Customs encounters must be deterministic per save seed, not alias seed 0 to 42."""

import unittest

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


if __name__ == "__main__":
    unittest.main()
