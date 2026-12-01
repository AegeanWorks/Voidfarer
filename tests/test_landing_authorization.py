"""Landing authorization is published from the gates the engine actually enforces (ADR-552)."""

from __future__ import annotations

import contextlib
import io
import tempfile
import unittest

from voidfarer import cli
from voidfarer.engine import SimulationEngine
from voidfarer.models import TravelState
from voidfarer.storage import StorageManager
from voidfarer.surface_ops import landing_authorization, survey_reward


def _base(orbiting: str = "sol_body_5") -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    engine.state = engine._clone_state(
        ship=engine._clone_ship(orbiting_body_id=orbiting, travel=None, credits=50000)
    )
    return engine


def _body(engine: SimulationEngine, body_id: str = "sol_body_5"):
    return next(body for body in engine.current_system.bodies if body.id == body_id)


class LandingProjectionTest(unittest.TestCase):
    def test_an_orbiting_ship_is_authorized_with_the_first_survey_reward(self):
        engine = _base()
        body = _body(engine)
        report = landing_authorization(engine.state, "sol_body_5")
        self.assertTrue(report["authorized"])
        self.assertEqual(report["reason"], "ready")
        self.assertTrue(report["first_survey"])
        self.assertEqual(report["survey_reward"], survey_reward(body))
        self.assertEqual(report["body_name"], body.name)

    def test_the_projection_reward_matches_what_landing_pays(self):
        engine = _base()
        expected = landing_authorization(engine.state, "sol_body_5")["survey_reward"]
        before = engine.state.ship.credits
        ok, message = engine.land_on_body("sol_body_5")
        self.assertTrue(ok, message)
        self.assertEqual(engine.state.ship.credits - before, expected)

    def test_landing_again_is_refused_with_the_engine_reason(self):
        engine = _base()
        self.assertTrue(engine.land_on_body("sol_body_5")[0])
        report = engine.landing_report()
        self.assertFalse(report["authorized"])
        self.assertIn("Already landed", report["reason"])
        self.assertFalse(report["first_survey"])

    def test_a_body_without_orbit_is_refused(self):
        engine = _base(orbiting="sol_body_1")
        report = landing_authorization(engine.state, "sol_body_5")
        self.assertFalse(report["authorized"])
        self.assertIn("Establish orbit", report["reason"])

    def test_an_unknown_body_is_refused(self):
        engine = _base()
        report = landing_authorization(engine.state, "not_a_body")
        self.assertFalse(report["authorized"])
        self.assertIn("Unknown body", report["reason"])
        self.assertIsNone(report["body_name"])

    def test_in_transit_refuses_landing_before_orbit_checks(self):
        engine = _base()
        engine.state = engine._clone_state(
            ship=engine._clone_ship(
                travel=TravelState(
                    origin_body_id="sol_body_5",
                    destination_body_id="sol_body_1",
                    started_tick=0,
                    arrival_tick=10,
                )
            )
        )
        report = engine.landing_report()
        self.assertFalse(report["authorized"])
        self.assertIn("In transit", report["reason"])

    def test_the_snapshot_publishes_the_authorization(self):
        engine = _base()
        snapshot = engine.get_status_snapshot(include_static=False)
        self.assertIn("landing", snapshot)
        self.assertTrue(snapshot["landing"]["authorized"])
        self.assertEqual(snapshot["landing"]["body_id"], "sol_body_5")
        self.assertGreater(snapshot["landing"]["survey_reward"], 0)

    def test_the_cli_surface_list_prints_the_authorization(self):
        with tempfile.TemporaryDirectory() as temp:
            engine = _base()
            storage = StorageManager(temp)
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                code = cli.cmd_surface(engine, storage, ["surface"])
            self.assertEqual(code, 0)
            output = buffer.getvalue()
            self.assertIn("Landing: READY", output)
            self.assertIn("cr survey", output)


if __name__ == "__main__":
    unittest.main()
