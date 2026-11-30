"""A zero-tick faction economy update must not mint research progress."""

import unittest

from voidfarer.engine import SimulationEngine
from voidfarer.faction_economy import tick_faction_economies


class FactionZeroTickResearchTest(unittest.TestCase):
    def test_zero_ticks_leaves_tech_progress_unchanged(self):
        engine = SimulationEngine(seed=42)
        before = list(engine.state.faction_economies)
        after = tick_faction_economies(
            before,
            engine.state.systems,
            engine.state.wars,
            engine.state.eliminated_factions,
            num_ticks=0,
        )
        for old, updated in zip(before, after[0]):
            self.assertEqual(updated.tech_progress, old.tech_progress)


if __name__ == "__main__":
    unittest.main()
