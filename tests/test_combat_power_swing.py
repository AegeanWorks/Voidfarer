"""A combat power swing is a bounded pre-fight lever (ADR-564).

The fun audit's third finding: the enemy class and power gates are visible before the
first shot, but there is no way to shift the four reactor bars in response. Two free
swings per fight, capped by reactor mode, turn the read into a commitment without
touching any seeded path until a player asks for it.
"""

from __future__ import annotations

import unittest
from dataclasses import replace

from voidfarer.engine import SimulationEngine
from voidfarer.models import CombatEncounter, ShipPower


def _combat(**fields) -> CombatEncounter:
    row = {
        "id": "combat_swing",
        "enemy_name": "Void Raider",
        "enemy_class": "Raider",
        "enemy_hull": 200,
        "enemy_max_hull": 200,
        "enemy_damage": 20,
        "bounty_credits": 100,
    }
    row.update(fields)
    return CombatEncounter(**row)


def _engine(power: ShipPower | None = None, combat: CombatEncounter | None = None,
            mode: str = "balanced") -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    engine.state = engine._clone_state(
        active_combat=combat if combat is not None else _combat(),
        ship=engine._clone_ship(
            power=power if power is not None else ShipPower(25, 25, 25, 25),
            reactor=replace(engine.state.ship.reactor, mode=mode, heat=0.0),
        ),
    )
    return engine


class TestPowerSwing(unittest.TestCase):
    def test_a_swing_moves_power_and_keeps_the_total(self):
        engine = _engine()
        ok, message = engine.allocate_combat_power("engines", 10)
        self.assertTrue(ok, message)
        power = engine.state.ship.power
        self.assertEqual(power.engines, 35)
        self.assertEqual(
            power.engines + power.shields + power.sensors + power.weapons, 100
        )
        self.assertEqual(engine.state.active_combat.power_swings_used, 1)
        self.assertIn("ENGINES", message.upper())

    def test_the_swing_raises_the_evasive_burn_chance(self):
        engine = _engine()
        baseline = engine.evasive_burn_chance()
        self.assertTrue(engine.allocate_combat_power("engines", 10)[0])
        raised = engine.evasive_burn_chance()
        self.assertAlmostEqual(raised - baseline, 10 / 25.0 * 0.20, places=6)

    def test_two_swings_per_fight_then_refused(self):
        engine = _engine()
        self.assertTrue(engine.allocate_combat_power("engines", 10)[0])
        self.assertTrue(engine.allocate_combat_power("shields", 10)[0])
        ok, message = engine.allocate_combat_power("weapons", 10)
        self.assertFalse(ok)
        self.assertIn("swing", message.lower())
        self.assertEqual(engine.state.active_combat.power_swings_used, 2)

    def test_economy_mode_caps_the_swing_at_five(self):
        engine = _engine(mode="economy")
        ok, message = engine.allocate_combat_power("engines", 10)
        self.assertFalse(ok)
        self.assertIn("5", message)
        self.assertTrue(engine.allocate_combat_power("engines", 5)[0])
        self.assertEqual(engine.state.ship.power.engines, 30)

    def test_overdrive_adds_reactor_heat(self):
        engine = _engine(mode="overdrive")
        heat_before = engine.state.ship.reactor.heat
        self.assertTrue(engine.allocate_combat_power("weapons", 10)[0])
        self.assertGreater(engine.state.ship.reactor.heat, heat_before)

    def test_a_swing_refuses_without_combat(self):
        engine = _engine()
        engine.state = engine._clone_state(active_combat=None)
        ok, message = engine.allocate_combat_power("engines", 10)
        self.assertFalse(ok)
        self.assertIn("combat", message.lower())

    def test_unknown_system_and_zero_delta_are_refused(self):
        engine = _engine()
        self.assertFalse(engine.allocate_combat_power("hull", 10)[0])
        self.assertFalse(engine.allocate_combat_power("engines", 0)[0])
        self.assertEqual(engine.state.active_combat.power_swings_used, 0)

    def test_power_cannot_go_below_zero(self):
        engine = _engine(power=ShipPower(0, 40, 30, 30))
        ok, _ = engine.allocate_combat_power("engines", -10)
        self.assertFalse(ok)
        self.assertEqual(engine.state.ship.power.engines, 0)

    def test_an_old_save_defaults_the_swing_counter(self):
        data = _combat().to_dict()
        data.pop("power_swings_used", None)
        self.assertEqual(CombatEncounter.from_dict(data).power_swings_used, 0)

    def test_the_cli_help_and_map_cover_the_swing(self):
        from pathlib import Path

        cli_path = Path(__file__).resolve().parent.parent / "voidfarer" / "cli.py"
        cli = cli_path.read_text(encoding="utf-8")
        self.assertIn("combat power", cli)
        self.assertIn('"power": "combat_power"', cli)

    def test_the_cli_command_reaches_the_engine(self):
        import contextlib
        import io
        import tempfile

        from voidfarer import cli
        from voidfarer.storage import StorageManager

        with tempfile.TemporaryDirectory() as temp:
            engine = _engine()
            storage = StorageManager(temp)
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                code = cli.cmd_combat(engine, storage, ["combat", "power", "engines", "10"])
            self.assertEqual(code, 0)
            self.assertEqual(engine.state.ship.power.engines, 35)
            self.assertIn("Reactor swing", buffer.getvalue())


class TestPowerSwingCockpit(unittest.TestCase):
    """The cockpit exposes two clicks, not a hidden slash command (ADR-565)."""

    def _static(self, name: str) -> str:
        from pathlib import Path

        return (Path(__file__).resolve().parent.parent / "voidfarer" / "static" / name).read_text(
            encoding="utf-8"
        )

    def test_the_control_lives_in_the_secondary_tactics(self) -> None:
        html = self._static("index.html")
        for marker in (
            'id="combatPowerRow"',
            'id="combatPowerSystem"',
            'id="btnCombatPowerDown"',
            'id="btnCombatPowerUp"',
            'data-testid="combat-power-system"',
        ):
            self.assertIn(marker, html)
        grid = html.index("combat-tactics-secondary")
        self.assertGreater(html.index('id="combatPowerRow"'), grid)

    def test_the_control_quotes_swings_left_and_posts_the_action(self) -> None:
        js = self._static("app.js")
        self.assertIn("combatPowerSwings", js)
        self.assertIn("power_swings_used", js)
        self.assertIn("power:${", js)

    def test_the_engine_accepts_the_colon_action(self) -> None:
        engine = _engine()
        ok, message = engine.combat_action("power:engines:10")
        self.assertTrue(ok, message)
        self.assertEqual(engine.state.ship.power.engines, 35)
        self.assertEqual(engine.state.active_combat.power_swings_used, 1)


if __name__ == "__main__":
    unittest.main()
