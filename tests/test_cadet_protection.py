"""Cadet grace: secure systems stay calm through the academy and the first jumps (ADR-468)."""

import unittest
from unittest import mock

from voidfarer.engine import SimulationEngine
from voidfarer.factions import get_faction_id_from_name
from voidfarer.pirates import PirateRisk


def _jump(skip_academy: bool, jumps: int = 0):
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = True
    if skip_academy:
        engine.skip_tutorial()
    engine.state = engine._clone_state(
        ship=engine._clone_ship(fuel=200),
        stats={**engine.state.stats, "jumps": jumps},
    )
    target = engine.current_system.connections[0]
    with mock.patch("voidfarer.engine.pirate_risk", return_value=PirateRisk(1.0, "test")):
        ok, msg = engine.jump(target)
    assert ok, msg
    return engine


def _hostile_jump(skip_academy: bool, jumps: int = 0):
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = True
    if skip_academy:
        engine.skip_tutorial()
    target = engine.current_system.connections[0]
    target_sys = engine.state.systems[target]
    faction = get_faction_id_from_name(target_sys.faction)
    standings = dict(engine.state.ship.faction_standings)
    standings[faction] = -100
    engine.state = engine._clone_state(
        ship=engine._clone_ship(fuel=200, faction_standings=standings),
        stats={**engine.state.stats, "jumps": jumps},
    )
    engine.rng.random = lambda: 0.0
    ok, msg = engine.jump(target)
    assert ok, msg
    return engine


class CadetProtectionTest(unittest.TestCase):
    def test_secure_system_raises_no_pirates_while_the_academy_runs(self):
        engine = _jump(skip_academy=False)
        self.assertIsNone(engine.state.active_pirate)

    def test_the_first_three_post_academy_jumps_stay_calm(self):
        # The academy used to be the only grace window, so skipping it exposed a
        # brand-new captain immediately (ADR-468).
        engine = _jump(skip_academy=True, jumps=0)
        self.assertIsNone(engine.state.active_pirate)

    def test_the_grace_ends_after_three_jumps(self):
        engine = _jump(skip_academy=True, jumps=3)
        self.assertIsNotNone(engine.state.active_pirate)

    def test_the_academy_calms_a_hostile_faction_interception(self):
        engine = _hostile_jump(skip_academy=False)
        self.assertIsNone(engine.state.active_combat,
                          "a secure system must stay calm while the academy or grace runs")

    def test_a_hostile_faction_interception_returns_after_the_grace(self):
        engine = _hostile_jump(skip_academy=True, jumps=3)
        self.assertIsNotNone(engine.state.active_combat)


if __name__ == "__main__":
    unittest.main()
