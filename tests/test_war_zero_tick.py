"""Zero-tick war updates must be strict no-ops."""

import random
import unittest

from voidfarer.engine import SimulationEngine
from voidfarer.models import WarState
from voidfarer.faction_state import (
    apply_war_devastation,
    resolve_wars,
    simulate_faction_behaviors,
)


class WarZeroTickTest(unittest.TestCase):
    def setUp(self):
        self.engine = SimulationEngine(seed=42)

    def test_zero_tick_war_helpers_change_nothing(self):
        state = self.engine.state
        war = WarState(
            id="probe", attacker_id="sol_coalition", defender_id="vanguard_syndicate",
            started_tick=0,
        )
        systems, logs = apply_war_devastation(
            (war,), state.systems, random.Random(0), num_ticks=0
        )
        self.assertEqual(systems, state.systems)
        self.assertEqual(logs, [])

        wars, updated, eliminated, logs = resolve_wars(
            (war,), state.systems, random.Random(0), state.time.tick,
            tuple(state.eliminated_factions), num_ticks=0,
        )
        self.assertEqual(wars, (war,))
        self.assertEqual(updated, state.systems)
        self.assertEqual(logs, [])

        wars, updated, gone, logs = simulate_faction_behaviors(
            state.faction_leaders, (war,), state.systems, random.Random(0),
            state.time.tick, tuple(state.eliminated_factions), num_ticks=0,
        )
        self.assertEqual(wars, (war,))
        self.assertEqual(updated, state.systems)
        self.assertEqual(logs, [])


if __name__ == "__main__":
    unittest.main()
