"""Tutorial hints must be executable wherever the player stands (ADR-575).

The step-6 hint named `jump alpha_centauri`, but the trade milestone is usually
completed at a Sol station and players naturally jump before the fleet milestone, so
by the time step 6 is current they are already in Alpha Centauri - and the engine
refuses a jump to the system you are already in. Every hint must therefore avoid
naming a fixed destination.
"""

from __future__ import annotations

import unittest

from voidfarer.engine import SimulationEngine
from voidfarer.story import INITIAL_TUTORIAL_STEPS, generate_initial_tutorial


def _engine() -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    return engine


class TestHintReachability(unittest.TestCase):
    def test_no_hint_names_a_fixed_system_id(self):
        import re

        system_ids = set(_engine().state.systems)
        for step in INITIAL_TUTORIAL_STEPS:
            for token in system_ids:
                # Word boundaries, so the system 'sol' does not flag 'sol_body_1'.
                self.assertIsNone(
                    re.search(rf"\b{re.escape(token)}\b", step.hint),
                    f"{step.id} names a fixed system in its hint",
                )

    def test_the_jump_hint_points_at_the_map_not_a_system(self):
        step = next(s for s in INITIAL_TUTORIAL_STEPS if s.id == "step_jump")
        self.assertIn("Galaxy Map", step.hint)
        self.assertNotIn("alpha_centauri", step.hint)

    def test_jumping_to_the_current_system_is_refused(self):
        engine = _engine()
        current = engine.state.ship.current_system_id
        ok, message = engine.jump(current)
        self.assertFalse(ok)
        self.assertIn("not linked", message)

    def test_a_jump_still_advances_the_step_when_it_is_current(self):
        from dataclasses import replace

        engine = _engine()
        engine.state = engine._clone_state(
            ship=engine._clone_ship(
                tutorial=replace(
                    generate_initial_tutorial(),
                    current_step_index=5,
                ),
            ),
        )
        target = next(
            system for system in engine.current_system.connections
            if system in engine.state.systems
        )
        ok, message = engine.jump(target)
        self.assertTrue(ok, message)
        tutorial = engine.state.ship.tutorial
        self.assertTrue(tutorial.completed, "a hyperlane jump should finish the academy")


if __name__ == "__main__":
    unittest.main()
