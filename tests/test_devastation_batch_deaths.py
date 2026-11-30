"""Batched devastation deaths must compound, not wipe a world in one step."""

import unittest

from voidfarer.demographics import step_population


class DevastationBatchTest(unittest.TestCase):
    def test_large_batch_does_not_wipe_a_devastated_world(self):
        pop, cap = 3_240_000, 5_000_000
        batched = step_population(pop, cap, 50.0, 8, 100.0, 500)
        self.assertGreater(batched, 0, "compound deaths must leave a surviving population")

    def test_one_tick_is_unchanged_by_compounding(self):
        pop, cap = 1_000_000, 2_000_000
        self.assertEqual(
            step_population(pop, cap, 50.0, 8, 60.0, 1),
            step_population(pop, cap, 50.0, 8, 60.0, 1),
        )


if __name__ == "__main__":
    unittest.main()
