"""Failing-first tests for the ten-agent swarm report's low-risk fixes."""

from __future__ import annotations

import io
import unittest
from contextlib import redirect_stdout

from voidfarer.cli import cmd_streak
from voidfarer.engine import SimulationEngine
from voidfarer.exploration import DERELICT_EXCLUDED_TYPES, derive_derelict
from voidfarer.fitting import fitting_report
from voidfarer.models import CelestialBody, FleetDrone

STATIC = __import__("pathlib").Path(__file__).resolve().parents[1] / "voidfarer" / "static"


def _drone_ship(engine, ship_mods=None):
    ship = engine._clone_ship(
        credits=100,
        ship_mods=dict(ship_mods or {}),
        fleet_drones=(FleetDrone(
            id="d1", name="Miner", drone_type="mining", assigned_system_id="sol",
            integrity=100, cargo_accumulated=0, credits_accumulated=100,
        ),),
    )
    engine.state = engine._clone_state(ship=ship)
    return engine


class DerelictReachTest(unittest.TestCase):
    def test_habitable_worlds_can_host_a_derelict(self):
        body = CelestialBody(
            id="sol_body_test", name="Terra", body_type="terrestrial",
            station_dockable=True, radius_km=8000, orbit_radius=1.0,
        )
        self.assertTrue(any(
            derive_derelict("sol", seed, body) is not None
            for seed in range(1, 200)
        ))

    def test_structures_still_cannot_host_a_derelict(self):
        body = CelestialBody(
            id="station", name="Dock", body_type="orbital_station",
            station_dockable=True, radius_km=200, orbit_radius=1.0,
        )
        self.assertIn("orbital_station", DERELICT_EXCLUDED_TYPES)
        self.assertIsNone(derive_derelict("sol", 42, body))


class DroneYieldModTest(unittest.TestCase):
    def test_fleet_control_nexus_pays_its_promised_twenty_percent(self):
        plain = _drone_ship(SimulationEngine(seed=42))
        modded = _drone_ship(SimulationEngine(seed=42), {"ops": "fleet_control_nexus"})
        _, _, plain_info = plain.collect_drone_yield()
        _, _, modded_info = modded.collect_drone_yield()
        self.assertEqual(plain_info["credits"], 100)
        self.assertEqual(modded_info["credits"], 120)


class FittingTruthTest(unittest.TestCase):
    def test_occupied_slots_are_not_advertised_as_installable(self):
        engine = SimulationEngine(seed=42)
        engine.state = engine._clone_state(
            ship=engine._clone_ship(credits=99999, equipped_upgrades={"engines": "warp_booster_mk1"})
        )
        report = fitting_report(engine.state)
        rows = [row for row in report["categories"]["upgrades"]["available"]
                if row.get("slot") == "engines"]
        self.assertTrue(rows)
        self.assertTrue(all(row.get("slot_occupied") for row in rows))
        self.assertTrue(all(not row.get("affordable") for row in rows))


class StreakTruthTest(unittest.TestCase):
    def test_streak_help_names_only_the_rewards_it_multiplies(self):
        with redirect_stdout(io.StringIO()) as out:
            cmd_streak(SimulationEngine(seed=42))
        text = out.getvalue()
        self.assertNotIn("contract rewards", text)
        self.assertNotIn("pilot XP scale", text)
        self.assertIn("scan", text.lower())
        self.assertIn("trade", text.lower())


if __name__ == "__main__":
    unittest.main()
