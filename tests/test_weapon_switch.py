"""The second-swarm weapon-rack finding: owned weapons must be usable in combat."""

from __future__ import annotations

import unittest
from pathlib import Path

from voidfarer.engine import SimulationEngine
from voidfarer.models import CombatEncounter

STATIC = Path(__file__).resolve().parents[1] / "voidfarer" / "static"
CLI = Path(__file__).resolve().parents[1] / "voidfarer" / "cli.py"
SOURCE = CLI.read_text(encoding="utf-8")
HTML = (STATIC / "index.html").read_text(encoding="utf-8")
JS = (STATIC / "app.js").read_text(encoding="utf-8")


def _combat_engine(owned=("pulse_laser", "plasma_lance")):
    engine = SimulationEngine(seed=42)
    combat = CombatEncounter(
        id="weapon_test", enemy_name="Corsair", enemy_class="Frigate",
        enemy_hull=100, enemy_max_hull=100, enemy_damage=25,
        bounty_credits=300, salvage_commodity="titanium",
        enemy_shield=20, enemy_max_shield=50, enemy_intent="fire",
    )
    engine.state = engine._clone_state(
        ship=engine._clone_ship(primary_weapon="pulse_laser", weapons=owned),
        active_combat=combat,
    )
    return engine


class WeaponSwitchTest(unittest.TestCase):
    def test_switch_cycles_to_the_next_owned_weapon_without_resolving_a_turn(self):
        engine = _combat_engine()
        hull, shield = engine.state.ship.hull, engine.state.ship.shield
        ok, message = engine.combat_action("switch_weapon")
        self.assertTrue(ok, message)
        self.assertEqual(engine.state.ship.primary_weapon, "plasma_lance")
        self.assertEqual(engine.state.ship.hull, hull)
        self.assertEqual(engine.state.ship.shield, shield)
        self.assertIsNotNone(engine.state.active_combat)

    def test_switch_can_select_a_specific_owned_weapon(self):
        engine = _combat_engine()
        ok, message = engine.combat_action("switch_weapon:railgun")
        # A weapon that is not owned must be refused, not silently fitted.
        self.assertFalse(ok)
        engine.state = engine._clone_state(
            ship=engine._clone_ship(weapons=("pulse_laser", "railgun"))
        )
        ok, message = engine.combat_action("switch_weapon:railgun")
        self.assertTrue(ok, message)
        self.assertEqual(engine.state.ship.primary_weapon, "railgun")

    def test_single_weapon_ship_refuses_the_switch(self):
        engine = _combat_engine(owned=("pulse_laser",))
        ok, message = engine.combat_action("switch_weapon")
        self.assertFalse(ok)
        self.assertIn("one weapon", message.lower())

    def test_cockpit_exposes_the_switch_action(self):
        self.assertTrue('data-testid="combat-switch"' in HTML, "missing switch button")
        self.assertTrue("this.handleCombat(\"switch_weapon\")" in JS, "missing switch wiring")

    def test_cli_accepts_switch_and_names_the_action(self):
        start = SOURCE.index('"fire", "laser", "attack"')
        end = SOURCE.index("]", start)
        self.assertTrue('"switch"' in SOURCE[start:end], "parser must accept combat switch")
        self.assertTrue('"switch_weapon"' in SOURCE, "handler must map switch to switch_weapon")


if __name__ == "__main__":
    unittest.main()
