"""Reading the enemy telegraph arms one deterministic exploit (ADR-562).

The fun audit's highest finding: the enemy intent is already announced in the CLI and
cockpit, but the only action that answers it is generic PDC. `read_telegraph` is a free
action that arms one exploit against the current intent; the next damaging action
consumes it. All tuning lives in enemies.TELEGRAPH_EXPLOITS, the flag defaults to
False on old saves, and no existing seeded path changes because the exploit only
activates after the new action.
"""

from __future__ import annotations

import unittest
from unittest.mock import patch

from voidfarer.engine import SimulationEngine
from voidfarer.enemies import TELEGRAPH_EXPLOITS
from voidfarer.models import CombatEncounter


def _combat(intent: str, **fields) -> CombatEncounter:
    row = {
        "id": "combat_1",
        "enemy_name": "Void Raider",
        "enemy_class": "Raider",
        "enemy_hull": 200,
        "enemy_max_hull": 200,
        "enemy_damage": 20,
        "bounty_credits": 100,
        "enemy_shield": 0,
        "enemy_max_shield": 0,
        "enemy_intent": intent,
    }
    row.update(fields)
    return CombatEncounter(**row)


def _engine(intent: str, **fields) -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    engine.state = engine._clone_state(
        active_combat=_combat(intent, **fields),
        ship=engine._clone_ship(tactical_combo=0),
    )
    return engine


class TestTelegraphCatalog(unittest.TestCase):
    def test_every_intent_has_a_profile(self) -> None:
        self.assertEqual(
            set(TELEGRAPH_EXPLOITS), {"fire", "brace", "evade", "execute", "ability"}
        )

    def test_profiles_are_deterministic_data(self) -> None:
        for intent, profile in TELEGRAPH_EXPLOITS.items():
            self.assertGreaterEqual(float(profile["damage_mult"]), 1.0, intent)
            self.assertIsInstance(bool(profile["ignore_guard"]), bool)
            self.assertIsInstance(bool(profile["ignore_jink"]), bool)
            self.assertGreaterEqual(float(profile["mitigate_inbound"]), 0.0)


class TestReadTelegraph(unittest.TestCase):
    def test_reading_arms_the_exploit_without_spending_the_turn(self) -> None:
        engine = _engine("brace")
        hull_before = engine.state.active_combat.enemy_hull
        with patch.object(engine.rng, "random", return_value=0.99) as draw:
            ok, message = engine.combat_action("read_telegraph")
        self.assertTrue(ok, message)
        self.assertEqual(draw.call_count, 0, "reading must not consume an RNG draw")
        self.assertTrue(engine.state.active_combat.exploit_next)
        self.assertEqual(engine.state.active_combat.enemy_intent, "brace")
        self.assertEqual(engine.state.active_combat.enemy_hull, hull_before)
        self.assertIn("BRACE", message)

    def test_a_second_read_is_refused(self) -> None:
        engine = _engine("brace")
        self.assertTrue(engine.combat_action("read_telegraph")[0])
        ok, message = engine.combat_action("read_telegraph")
        self.assertFalse(ok)
        self.assertIn("already", message.lower())
        self.assertTrue(engine.state.active_combat.exploit_next)

    def test_reading_outside_combat_is_refused(self) -> None:
        engine = _engine("brace")
        engine.state = engine._clone_state(active_combat=None)
        ok, _ = engine.combat_action("read_telegraph")
        self.assertFalse(ok)


class TestBraceExploit(unittest.TestCase):
    def _hit(self, exploit: bool) -> int:
        engine = _engine("brace")
        if exploit:
            self.assertTrue(engine.combat_action("read_telegraph")[0])
        with patch.object(engine.rng, "random", return_value=0.0):
            ok, message = engine.combat_action("fire_lasers")
        self.assertTrue(ok, message)
        return 200 - engine.state.active_combat.enemy_hull

    def test_the_read_ignores_the_brace_guard_and_adds_damage(self) -> None:
        baseline = self._hit(exploit=False)
        exploited = self._hit(exploit=True)
        self.assertGreater(exploited, baseline)
        expected = int(baseline / 0.55 * 1.15)
        self.assertGreaterEqual(exploited, int(expected * 0.95))

    def test_the_exploit_is_consumed_by_the_action(self) -> None:
        engine = _engine("brace")
        self.assertTrue(engine.combat_action("read_telegraph")[0])
        with patch.object(engine.rng, "random", return_value=0.0):
            self.assertTrue(engine.combat_action("fire_lasers")[0])
        self.assertFalse(engine.state.active_combat.exploit_next)


class TestEvadeExploit(unittest.TestCase):
    def test_the_read_ignores_the_jink(self) -> None:
        engine = _engine("evade")
        with patch.object(engine.rng, "random", return_value=0.0):
            self.assertTrue(engine.combat_action("fire_lasers")[0])
        baseline = 200 - engine.state.active_combat.enemy_hull
        self.assertEqual(baseline, 0, "the unread jink should dodge the shot")

        engine = _engine("evade")
        self.assertTrue(engine.combat_action("read_telegraph")[0])
        with patch.object(engine.rng, "random", return_value=0.0):
            self.assertTrue(engine.combat_action("fire_lasers")[0])
        exploited = 200 - engine.state.active_combat.enemy_hull
        self.assertGreater(exploited, 0, "the read shot must land through the jink")


class TestExecuteExploit(unittest.TestCase):
    def test_the_read_halves_the_execute_counter_battery(self) -> None:
        def inbound(exploit: bool) -> int:
            engine = _engine("execute")
            hull_before = engine.state.ship.hull
            shield_before = engine.state.ship.shield
            if exploit:
                self.assertTrue(engine.combat_action("read_telegraph")[0])
            # 0.99 fails both the weapon solution and the evasion save, so the full
            # counter-battery lands and the comparison measures inbound damage only.
            with patch.object(engine.rng, "random", return_value=0.99):
                self.assertTrue(engine.combat_action("fire_lasers")[0])
            lost = (hull_before + shield_before) - (
                engine.state.ship.hull + engine.state.ship.shield
            )
            return lost

        baseline = inbound(False)
        exploited = inbound(True)
        self.assertGreater(baseline, 0)
        self.assertLessEqual(exploited, baseline // 2 + 1)


class TestExploitPersistence(unittest.TestCase):
    def test_an_old_save_without_the_field_arms_nothing(self) -> None:
        data = _combat("brace").to_dict()
        data.pop("exploit_next", None)
        self.assertFalse(CombatEncounter.from_dict(data).exploit_next)

    def test_the_armed_flag_round_trips(self) -> None:
        combat = _combat("brace", exploit_next=True)
        self.assertTrue(CombatEncounter.from_dict(combat.to_dict()).exploit_next)


class TestCockpitSurface(unittest.TestCase):
    """The cockpit answers the telegraph with one button (ADR-563)."""

    def test_the_button_lives_in_the_secondary_tactics_grid(self) -> None:
        from pathlib import Path

        html = (Path(__file__).resolve().parent.parent / "voidfarer" / "static" / "index.html").read_text(
            encoding="utf-8"
        )
        self.assertIn('id="btnCombatRead"', html)
        self.assertIn('data-testid="combat-read"', html)
        grid_start = html.index("combat-tactics-secondary")
        self.assertGreater(html.index('id="btnCombatRead"'), grid_start)

    def test_the_button_quotes_the_intent_and_the_armed_state(self) -> None:
        from pathlib import Path

        js = (Path(__file__).resolve().parent.parent / "voidfarer" / "static" / "app.js").read_text(
            encoding="utf-8"
        )
        self.assertIn("btnCombatRead", js)
        self.assertIn("read_telegraph", js)
        self.assertIn("exploit_next", js)
        self.assertIn("TELEGRAPH READY", js)


class TestCliSurface(unittest.TestCase):
    def test_the_help_lists_the_read_maneuver(self) -> None:
        from pathlib import Path

        cli = (Path(__file__).resolve().parent.parent / "voidfarer" / "cli.py").read_text(
            encoding="utf-8"
        )
        self.assertIn("combat read", cli)
        self.assertIn('"read": "read_telegraph"', cli)


if __name__ == "__main__":
    unittest.main()
