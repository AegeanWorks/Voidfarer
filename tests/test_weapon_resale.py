"""Weapons can be sold back at a dock for 60% of cost (ADR-556).

The Nov-29 mechanics report found the eight-weapon catalog was a trap: a purchase
charges full price, can only ever become the single primary weapon, and can never be
recovered, so every weapon after the first is dead inventory. Resale closes that gap
with the same 60% trade-in the hardware-module path already uses.
"""

from __future__ import annotations

import http.client
import json
import tempfile
import threading
import unittest
from pathlib import Path

from voidfarer.engine import SimulationEngine
from voidfarer.fitting import fitting_report, install, remove
from voidfarer.models import TravelState
from voidfarer.server import ThreadedHTTPServer, VoidFarerHandler
from voidfarer.storage import StorageManager
from voidfarer.weapons import get_weapon, get_weapon_sell_value

STATIC_DIR = Path(__file__).resolve().parent.parent / "voidfarer" / "static"


def _engine(credits: int = 50000) -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    engine.state = engine._clone_state(ship=engine._clone_ship(credits=credits))
    return engine


def _undocked(engine: SimulationEngine) -> SimulationEngine:
    tick = engine.state.time.tick
    engine.state = engine._clone_state(
        ship=engine._clone_ship(
            orbiting_body_id=None,
            landed_body_id=None,
            travel=TravelState(
                origin_body_id="sol_body_5",
                destination_body_id="sol_body_1",
                started_tick=tick,
                arrival_tick=tick + 5,
            ),
        )
    )
    return engine


class TestWeaponSellValue(unittest.TestCase):
    def test_resale_is_sixty_percent_of_cost(self):
        self.assertEqual(get_weapon_sell_value("railgun"), int(1800 * 0.60))
        self.assertEqual(get_weapon_sell_value("quantum_lance"), int(6800 * 0.60))

    def test_the_free_starter_weapon_is_worth_nothing(self):
        self.assertEqual(get_weapon_sell_value("pulse_laser"), 0)

    def test_an_unknown_weapon_is_worth_nothing(self):
        self.assertEqual(get_weapon_sell_value("not_a_weapon"), 0)


class TestSellWeapon(unittest.TestCase):
    def test_selling_refunds_the_trade_in_and_unfits_it(self):
        engine = _engine()
        ok, message = engine.install_weapon("railgun")
        self.assertTrue(ok, message)
        credits = engine.state.ship.credits
        ok, message = engine.sell_weapon("railgun")
        self.assertTrue(ok, message)
        self.assertNotIn("railgun", engine.state.ship.weapons)
        self.assertEqual(engine.state.ship.credits, credits + get_weapon_sell_value("railgun"))
        self.assertIn(get_weapon("railgun").name, message)

    def test_selling_the_primary_falls_back_to_the_remaining_weapon(self):
        engine = _engine()
        self.assertTrue(engine.install_weapon("railgun")[0])
        self.assertEqual(engine.state.ship.primary_weapon, "railgun")
        ok, message = engine.sell_weapon("railgun")
        self.assertTrue(ok, message)
        self.assertEqual(engine.state.ship.primary_weapon, "pulse_laser")

    def test_selling_the_last_weapon_is_refused(self):
        engine = _engine()
        ok, message = engine.sell_weapon("pulse_laser")
        self.assertFalse(ok)
        self.assertIn("last weapon", message)
        self.assertIn("pulse_laser", engine.state.ship.weapons)

    def test_selling_an_uninstalled_weapon_is_refused(self):
        engine = _engine()
        ok, message = engine.sell_weapon("missile_pod")
        self.assertFalse(ok)
        self.assertIn("not installed", message)

    def test_selling_an_unknown_weapon_is_refused(self):
        engine = _engine()
        ok, message = engine.sell_weapon("not_a_weapon")
        self.assertFalse(ok)
        self.assertIn("Unknown weapon", message)

    def test_selling_away_from_a_dock_is_refused(self):
        engine = _engine()
        self.assertTrue(engine.install_weapon("railgun")[0])
        engine = _undocked(engine)
        ok, message = engine.sell_weapon("railgun")
        self.assertFalse(ok)
        self.assertIn("Dock", message)
        self.assertIn("railgun", engine.state.ship.weapons)

    def test_the_log_records_the_sale(self):
        engine = _engine()
        self.assertTrue(engine.install_weapon("missile_pod")[0])
        self.assertTrue(engine.sell_weapon("missile_pod")[0])
        self.assertIn("Sold weapon", engine.state.ship.flight_log[-1])


class TestFittingSurface(unittest.TestCase):
    def test_the_report_prices_every_installed_weapon(self):
        engine = _engine()
        report = fitting_report(engine.state)
        installed = report["categories"]["weapons"]["installed"]
        self.assertEqual(len(installed), 1)
        row = installed[0]
        self.assertEqual(row["id"], "pulse_laser")
        self.assertIn("resale", row)
        self.assertEqual(row["resale"], 0)
        self.assertFalse(row["sellable"], "the last weapon cannot be sold")

    def test_remove_routes_weapons_to_resale(self):
        engine = _engine()
        self.assertTrue(install(engine, "weapons", "ion_disruptor")[0])
        ok, message = remove(engine, "weapons", "ion_disruptor")
        self.assertTrue(ok, message)
        self.assertNotIn("ion_disruptor", engine.state.ship.weapons)

    def test_chassis_still_refuses_removal(self):
        engine = _engine()
        ok, message = remove(engine, "chassis", "corvette")
        self.assertFalse(ok)
        self.assertIn("cannot be removed", message)


class TestWeaponResaleTransport(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.engine = _engine()
        VoidFarerHandler.engine = self.engine
        VoidFarerHandler.storage = StorageManager(self.tmp.name)
        VoidFarerHandler.static_dir = STATIC_DIR
        self.server = ThreadedHTTPServer(("127.0.0.1", 0), VoidFarerHandler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=5)

    def _post(self, path, payload):
        conn = http.client.HTTPConnection(
            "127.0.0.1", self.server.server_address[1], timeout=10
        )
        conn.request(
            "POST", path, json.dumps(payload),
            {"Content-Type": "application/json"},
        )
        response = conn.getresponse()
        body = json.loads(response.read().decode("utf-8"))
        conn.close()
        return response.status, body

    def test_the_remove_action_sells_an_installed_weapon(self):
        self.assertTrue(self.engine.install_weapon("drone_swarm")[0])
        status, payload = self._post(
            "/api/fitting/remove", {"category": "weapons", "target": "drone_swarm"}
        )
        self.assertEqual(status, 200)
        self.assertTrue(payload["ok"], payload["message"])
        self.assertNotIn("drone_swarm", self.engine.state.ship.weapons)

    def test_the_no_new_route_holds(self):
        conn = http.client.HTTPConnection(
            "127.0.0.1", self.server.server_address[1], timeout=10
        )
        conn.request("GET", "/api/weapons/sell")
        response = conn.getresponse()
        response.read()
        conn.close()
        self.assertNotEqual(response.status, 200, "resale must reuse the fitting surface")


if __name__ == "__main__":
    unittest.main()
