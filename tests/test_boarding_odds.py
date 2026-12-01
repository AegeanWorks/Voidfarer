"""Boarding odds are published from the same formula the engine rolls (ADR-547)."""

from __future__ import annotations

import contextlib
import io
import tempfile
import unittest
from unittest.mock import patch

from voidfarer import cli
from voidfarer.engine import SimulationEngine
from voidfarer.enemies import boarding_chance
from voidfarer.models import CombatEncounter, CrewMember
from voidfarer.state_machines import inspect_state
from voidfarer.storage import StorageManager


def _combat(hull=40, max_hull=200, shield=0):
    return CombatEncounter(
        id="combat_1",
        enemy_name="Void Raider",
        enemy_class="Raider",
        enemy_hull=hull,
        enemy_max_hull=max_hull,
        enemy_damage=8,
        bounty_credits=100,
        enemy_shield=shield,
        enemy_max_shield=0,
    )


def _marine(skill=4, **fields):
    row = {"id": "marine_1", "name": "Sgt Vale", "role": "marine", "skill": skill}
    row.update(fields)
    return CrewMember(**row)


def _engine(combat=None, crew=None):
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    engine.state = engine._clone_state(
        active_combat=combat if combat is not None else _combat(),
        ship=engine._clone_ship(crew=crew if crew is not None else (_marine(),)),
    )
    return engine


class BoardingChanceFormulaTest(unittest.TestCase):
    def test_the_formula_matches_the_engine_constants(self):
        self.assertAlmostEqual(boarding_chance(40, 200, 4), 0.81)

    def test_the_chance_caps_at_ninety_two_percent(self):
        self.assertEqual(boarding_chance(0, 200, 10), 0.92)

    def test_a_tougher_hull_lowers_the_chance(self):
        self.assertLess(boarding_chance(80, 200, 4), boarding_chance(40, 200, 4))


class PublishedOddsTest(unittest.TestCase):
    def test_the_snapshot_publishes_the_same_chance(self):
        report = _engine().get_status_snapshot(include_static=False)["boarding"]
        self.assertTrue(report["available"])
        self.assertEqual(report["chance"], 0.81)
        self.assertEqual(report["marine"], "Sgt Vale")

    def test_the_state_machine_publishes_the_same_chance(self):
        states = inspect_state(_engine().state)
        combat = states["combat"]["detail"]
        self.assertEqual(combat["boarding_chance"], 0.81)
        self.assertEqual(combat["boarding_marine"], "Sgt Vale")
        boarding = states["boarding"]
        self.assertEqual(boarding["state"], "available")
        self.assertEqual(boarding["detail"]["chance"], 0.81)

    def test_no_marine_means_no_published_chance(self):
        report = _engine(crew=()).get_status_snapshot(include_static=False)["boarding"]
        self.assertFalse(report["available"])
        self.assertIsNone(report["chance"])
        self.assertIn("marine", report["reason"])

    def test_an_injured_marine_is_named_in_the_reason(self):
        engine = _engine(crew=(_marine(injury_ticks=3),))
        report = engine.get_status_snapshot(include_static=False)["boarding"]
        self.assertFalse(report["available"])
        self.assertIn("injured", report["reason"])

    def test_shields_up_blocks_boarding(self):
        report = _engine(combat=_combat(shield=20)).get_status_snapshot(
            include_static=False
        )["boarding"]
        self.assertFalse(report["available"])
        self.assertIn("shield", report["reason"])

    def test_the_cli_status_prints_the_published_odds(self):
        with tempfile.TemporaryDirectory() as temp:
            engine = _engine()
            storage = StorageManager(temp)
            storage.save(engine.state)
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                code = cli.cmd_combat(engine, storage, ["combat"])
            self.assertEqual(code, 0)
            self.assertIn("BOARDING ODDS: 81%", buffer.getvalue())


class EngineRollTest(unittest.TestCase):
    def test_the_engine_boards_when_the_shared_chance_succeeds(self):
        engine = _engine(combat=_combat(hull=20))
        with patch("voidfarer.engine.boarding_chance", return_value=1.0):
            ok, message = engine.combat_action("board_enemy")
        self.assertTrue(ok, message)
        self.assertEqual(engine.state.stats.get("ships_captured"), 1)

    def test_the_engine_is_repelled_when_the_shared_chance_fails(self):
        engine = _engine(combat=_combat(hull=20))
        with patch("voidfarer.engine.boarding_chance", return_value=0.0):
            ok, message = engine.combat_action("board_enemy")
        self.assertTrue(ok, message)
        marine = engine.state.ship.crew[0]
        self.assertGreater(marine.injury_ticks, 0)
        self.assertIsNotNone(engine.state.active_combat)


if __name__ == "__main__":
    unittest.main()
