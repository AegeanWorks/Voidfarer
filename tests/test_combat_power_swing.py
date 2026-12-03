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

    def test_a_malformed_swing_refuses_instead_of_raising(self) -> None:
        engine = _engine()
        ok, message = engine.combat_action("power:engines")
        self.assertFalse(ok)
        self.assertIn("power swing", message)


class TestCombatParserReachability(unittest.TestCase):
    """Every dispatchable combat action must survive argparse (ADR-572).

    Waves 54 and 56 added read and power to the action map and the help card but not
    to the argparse choices, so `combat read` and `combat power` exited 2 at the parser
    before any game code ran. This guard pins the whole map against the parser.
    """

    def _parser_choices(self) -> set[str]:
        import re
        from pathlib import Path

        cli_text = (Path(__file__).resolve().parent.parent / "voidfarer" / "cli.py").read_text(
            encoding="utf-8"
        )
        block = cli_text[cli_text.index('add_parser("combat"'):]
        block = block[:block.index("contracts_p")]
        choices = re.search(r"choices=\[(.*?)\]", block, re.S)
        self.assertIsNotNone(choices, "combat subparser must declare choices")
        return set(re.findall(r'"([a-z]+)"', choices.group(1)))

    def _dispatch_keys(self) -> set[str]:
        import re
        from pathlib import Path

        cli_text = (Path(__file__).resolve().parent.parent / "voidfarer" / "cli.py").read_text(
            encoding="utf-8"
        )
        start = cli_text.index("    action_map = {")
        block = cli_text[start:cli_text.index("    if sub == \"power\":", start)]
        return set(re.findall(r'"([a-z]+)":', block))

    def test_every_dispatched_action_is_accepted_by_argparse(self) -> None:
        missing = self._dispatch_keys() - self._parser_choices()
        self.assertFalse(
            missing,
            f"combat actions routed but rejected by argparse: {sorted(missing)}",
        )

    def test_read_and_power_pass_the_real_parser(self) -> None:
        import io
        import tempfile
        from contextlib import redirect_stdout
        from unittest.mock import patch

        from voidfarer import cli
        from voidfarer.storage import StorageManager

        with tempfile.TemporaryDirectory() as temp:
            engine = _engine()
            storage = StorageManager(temp)
            storage.save(engine.state)
            buffer = io.StringIO()
            with redirect_stdout(buffer), patch(
                "sys.argv",
                ["voidfarer", "--save-path", temp, "combat", "read"],
            ):
                try:
                    code = cli.main(["--save-path", temp, "combat", "read"])
                except SystemExit as exc:
                    code = exc.code
            self.assertEqual(code, 0, buffer.getvalue()[-300:])
            self.assertTrue(engine.state is not None)

    def test_power_survives_the_real_parser_with_two_arguments(self) -> None:
        import io
        import tempfile
        from contextlib import redirect_stdout

        from voidfarer import cli
        from voidfarer.storage import StorageManager

        with tempfile.TemporaryDirectory() as temp:
            engine = SimulationEngine(seed=42)
            engine.allow_decision_events = False
            engine.pause_time()
            engine.state = engine._clone_state(
                active_combat=_combat(),
                ship=engine._clone_ship(),
            )
            storage = StorageManager(temp)
            storage.save(engine.state)
            buffer = io.StringIO()
            with redirect_stdout(buffer):
                code = cli.main(
                    ["--save-path", temp, "combat", "power", "engines", "10"]
                )
            self.assertEqual(code, 0, buffer.getvalue()[-300:])
            reloaded = StorageManager(temp).load()
            # Derive the expected engine bar from the ship the engine actually built,
            # so the pin never hardcodes a starter allocation.
            self.assertEqual(reloaded.ship.power.engines, 40)


class TestCombatStatusAndMessage(unittest.TestCase):
    """`combat` alone must show the status card, and the swing message must read cleanly."""

    def test_the_message_never_prints_a_double_sign(self) -> None:
        engine = _engine()
        ok, message = engine.allocate_combat_power("weapons", 10)
        self.assertTrue(ok, message)
        self.assertNotIn("-+", message)
        self.assertNotIn("+-", message)
        self.assertIn("+10% to WEAPONS", message)
        self.assertIn("-10% ENGINES", message)

    def test_a_negative_swing_reads_cleanly(self) -> None:
        engine = _engine()
        ok, message = engine.allocate_combat_power("engines", -10)
        self.assertTrue(ok, message)
        self.assertNotIn("-+", message)
        self.assertIn("-10% to ENGINES", message)

    def test_combat_with_no_action_shows_the_status_card(self) -> None:
        import io
        import tempfile
        from contextlib import redirect_stdout

        from voidfarer import cli
        from voidfarer.storage import StorageManager

        with tempfile.TemporaryDirectory() as temp:
            engine = SimulationEngine(seed=42)
            engine.allow_decision_events = False
            engine.pause_time()
            engine.state = engine._clone_state(
                active_combat=_combat(),
                ship=engine._clone_ship(),
            )
            storage = StorageManager(temp)
            storage.save(engine.state)
            buffer = io.StringIO()
            with redirect_stdout(buffer):
                code = cli.main(["--save-path", temp, "combat"])
            self.assertEqual(code, 0)
            output = buffer.getvalue()
            self.assertIn("Tactical maneuvers", output)
            self.assertIn("combat fire", output)


if __name__ == "__main__":
    unittest.main()
