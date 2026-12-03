"""Fleet composition pays off in combat through two named synergies (ADR-568).

The fun audit's fifth finding: escort roles exist and are displayed, but every local
escort contributes to one flat volley, so combining roles is never worth more than
stacking whichever hull is cheapest. Two deterministic formations fix that: strike and
support together form combined arms (+15% volley), and two screens form a recon picket
(+10 points of evasive-burn chance). Single-role fleets keep today's numbers.
"""

from __future__ import annotations

import unittest

from voidfarer.engine import SimulationEngine
from voidfarer.fleet import (
    COMBINED_ARMS_VOLLEY_MULT,
    RECON_PICKET_EVASION_BONUS,
    fleet_damage,
    fleet_synergy,
)
from voidfarer.fleet_command import fleet_report, fleet_summary
from voidfarer.models import CombatEncounter, FleetShip


def _escort(ship_id: str, role: str, damage: int = 10, hull: int = 40,
            status: str = "escorting") -> FleetShip:
    return FleetShip(
        id=ship_id,
        name=f"EV {ship_id}",
        ship_class="Corvette",
        role="escort",
        hull=hull,
        max_hull=40,
        shield=0,
        max_shield=0,
        damage=damage,
        evasion=0.05,
        assigned_system_id="sol",
        status=status,
        tactical_role=role,
    )


def _engine(combat: CombatEncounter | None = None, escorts=()) -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    engine.state = engine._clone_state(
        ship=engine._clone_ship(fleet_ships=tuple(escorts), current_system_id="sol"),
        active_combat=combat,
    )
    return engine


class TestSynergyProjection(unittest.TestCase):
    def test_strike_plus_support_is_combined_arms(self) -> None:
        synergy = fleet_synergy((_escort("a", "strike"), _escort("b", "support")))
        self.assertEqual(synergy["id"], "combined_arms")
        self.assertAlmostEqual(synergy["volley_mult"], COMBINED_ARMS_VOLLEY_MULT)
        self.assertAlmostEqual(synergy["evasion_bonus"], 0.0)
        self.assertTrue(synergy["description"])

    def test_two_screens_form_a_recon_picket(self) -> None:
        synergy = fleet_synergy((_escort("a", "screen"), _escort("b", "screen")))
        self.assertEqual(synergy["id"], "recon_picket")
        self.assertAlmostEqual(synergy["evasion_bonus"], RECON_PICKET_EVASION_BONUS)
        self.assertAlmostEqual(synergy["volley_mult"], 1.0)

    def test_a_single_escort_gets_no_synergy(self) -> None:
        synergy = fleet_synergy((_escort("a", "strike"),))
        self.assertEqual(synergy["id"], "none")
        self.assertAlmostEqual(synergy["volley_mult"], 1.0)
        self.assertAlmostEqual(synergy["evasion_bonus"], 0.0)

    def test_dead_and_reserve_ships_do_not_count(self) -> None:
        synergy = fleet_synergy((
            _escort("a", "strike"),
            _escort("b", "support", hull=0),
            _escort("c", "screen", status="reserve"),
        ))
        self.assertEqual(synergy["id"], "none")

    def test_combined_arms_outranks_the_picket(self) -> None:
        synergy = fleet_synergy((
            _escort("a", "strike"),
            _escort("b", "support"),
            _escort("c", "screen"),
            _escort("d", "screen"),
        ))
        self.assertEqual(synergy["id"], "combined_arms")


class TestCombatPayoff(unittest.TestCase):
    def test_combined_arms_scales_the_volley(self) -> None:
        # The multiplier applies to the same two hulls as the sum of their solo volleys.
        strike_only = fleet_damage((_escort("a", "strike", damage=10),))
        support_only = fleet_damage((_escort("b", "support", damage=10),))
        mixed = (_escort("a", "strike", damage=10), _escort("b", "support", damage=10))
        self.assertEqual(
            fleet_damage(mixed),
            int((strike_only + support_only) * COMBINED_ARMS_VOLLEY_MULT),
        )

    def test_a_single_strike_hull_keeps_the_flat_volley(self) -> None:
        self.assertEqual(
            fleet_damage((_escort("a", "strike", damage=10),)),
            fleet_damage((_escort("a", "strike", damage=10),), "balanced"),
        )

    def test_the_picket_raises_the_evasive_burn_chance(self) -> None:
        combat = CombatEncounter(
            id="c", enemy_name="Raider", enemy_class="Raider", enemy_hull=200,
            enemy_max_hull=200, enemy_damage=20, bounty_credits=100,
        )
        alone = _engine(combat)
        picket = _engine(combat, (_escort("a", "screen"), _escort("b", "screen")))
        self.assertAlmostEqual(
            picket.evasive_burn_chance() - alone.evasive_burn_chance(),
            RECON_PICKET_EVASION_BONUS,
            places=6,
        )

    def test_the_report_publishes_the_synergy_for_every_surface(self) -> None:
        engine = _engine(escorts=(_escort("a", "strike"), _escort("b", "support")))
        report = fleet_report(engine.state)
        self.assertEqual(report["synergy"]["id"], "combined_arms")
        summary = fleet_summary(engine.state)
        self.assertEqual(summary["synergy"]["id"], "combined_arms")


class TestSynergySnapshotAndCockpit(unittest.TestCase):
    """The formation must reach the cockpit through the state snapshot (ADR-576)."""

    def test_the_snapshot_fleet_block_publishes_the_synergy(self) -> None:
        engine = _engine(escorts=(_escort("a", "strike"), _escort("b", "support")))
        snapshot = engine.get_status_snapshot(include_static=False)
        synergy = snapshot["fleet_manager"]["synergy"]
        self.assertIsNotNone(synergy)
        self.assertEqual(synergy["id"], "combined_arms")

    def test_a_single_role_snapshot_reports_no_synergy(self) -> None:
        engine = _engine(escorts=(_escort("a", "strike"),))
        synergy = engine.get_status_snapshot(include_static=False)["fleet_manager"]["synergy"]
        self.assertEqual(synergy["id"], "none")

    def test_the_cockpit_quotes_the_snapshot_synergy(self) -> None:
        from pathlib import Path

        js = (Path(__file__).resolve().parent.parent / "voidfarer" / "static" / "app.js").read_text(
            encoding="utf-8"
        )
        self.assertIn("fleet.synergy", js)
        self.assertIn("COMBINED ARMS", js)
        self.assertIn("RECON PICKET", js)
        self.assertIn("volley_mult", js)


if __name__ == "__main__":
    unittest.main()
