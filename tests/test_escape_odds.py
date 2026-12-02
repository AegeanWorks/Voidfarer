"""Escape odds answer to the captain's build, and the card states the real roll (ADR-567).

The fun audit's second finding: the smuggler archetype invests piloting 10 and sensor
power 40, but pirate evasion and the customs flee were coin flips or engine-only checks,
and the sublight afterburners promised +15% pirate evasion the roll ignored. The odds
stay anchored at the starter loadout (60% clean pirate evade, 65% customs flee) so a
fresh save is byte-identical; investment and hardware move them from there.
"""

from __future__ import annotations

import unittest
from dataclasses import replace
from unittest.mock import patch

from voidfarer.encounters import active_encounter
from voidfarer.engine import SimulationEngine
from voidfarer.models import CustomsEncounter, PirateEncounter, ShipPower
from voidfarer.pirates import (
    PIRATE_EVADE_BASE_CLEAN,
    customs_flee_chance,
    pirate_evade_chances,
)


def _pirate() -> PirateEncounter:
    return PirateEncounter(
        id="p1",
        band_name="Red Meridian Corsairs",
        ship_class="Corsair Raider",
        system_id="sol",
        system_name="Sol",
        toll_credits=100,
        threat=2,
        description="A painted raider.",
    )


def _customs() -> CustomsEncounter:
    return CustomsEncounter(
        id="c1",
        patrol_vessel="SCN Vanguard",
        system_id="sol",
        system_name="Sol",
        faction="Sol Coalition",
        contraband_found={"spice": 2},
        fine_amount=400,
        bribe_amount=300,
        description="A cutter hails you.",
    )


def _engine(piloting: int = 1, power: ShipPower | None = None, evasion: float = 0.0) -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    skills = dict(engine.state.character.skills)
    skills["piloting"] = piloting
    character = replace(engine.state.character, skills=skills)
    engine.state = engine._clone_state(
        character=character,
        ship=engine._clone_ship(
            power=power if power is not None else ShipPower(30, 25, 25, 20),
            message_bonuses={"evasion": evasion} if evasion else {},
        ),
    )
    return engine


class TestChanceFormulas(unittest.TestCase):
    def test_the_starter_loadout_keeps_the_shipped_odds(self) -> None:
        clean, risk = pirate_evade_chances(1, 30, 0.0)
        self.assertAlmostEqual(clean, PIRATE_EVADE_BASE_CLEAN)
        self.assertAlmostEqual(risk, 1 - PIRATE_EVADE_BASE_CLEAN)

    def test_piloting_training_raises_the_clean_chance(self) -> None:
        clean, _ = pirate_evade_chances(10, 30, 0.0)
        self.assertAlmostEqual(clean, PIRATE_EVADE_BASE_CLEAN + 0.18)

    def test_extra_engine_power_raises_the_clean_chance(self) -> None:
        clean, _ = pirate_evade_chances(1, 50, 0.0)
        self.assertAlmostEqual(clean, PIRATE_EVADE_BASE_CLEAN + 0.03)

    def test_afterburner_evasion_raises_the_clean_chance(self) -> None:
        clean, _ = pirate_evade_chances(1, 30, 0.15)
        self.assertAlmostEqual(clean, PIRATE_EVADE_BASE_CLEAN + 0.15)

    def test_the_clean_chance_caps_at_ninety_five(self) -> None:
        clean, risk = pirate_evade_chances(10, 100, 0.30)
        self.assertAlmostEqual(clean, 0.95)
        self.assertAlmostEqual(risk, 0.05)

    def test_customs_flee_keeps_the_floor_and_reacts_to_the_build(self) -> None:
        self.assertAlmostEqual(customs_flee_chance(1, 25), 0.65)
        self.assertGreater(customs_flee_chance(10, 25), 0.65)
        self.assertGreater(customs_flee_chance(1, 45), 0.65)
        self.assertLessEqual(customs_flee_chance(10, 100), 0.95)


class TestEngineRolls(unittest.TestCase):
    def test_the_pirate_roll_uses_the_build_adjusted_risk(self) -> None:
        engine = _engine(piloting=10)
        engine.state = engine._clone_state(active_pirate=_pirate())
        # Derive the risk from the engine's own inputs: crew and modules already add
        # baseline evasion, and the roll must match exactly what the card quotes.
        _, risk = pirate_evade_chances(
            10,
            engine._effective_power("engines"),
            engine._combined_equipment()["evasion"],
        )
        self.assertLess(risk, 0.22)
        before = engine.state.ship.hull
        with patch.object(engine.rng, "random", return_value=risk - 0.001):
            ok, _ = engine.resolve_pirate_encounter("evade")
        self.assertTrue(ok)
        self.assertLess(engine.state.ship.hull, before)

        engine.state = engine._clone_state(active_pirate=_pirate())
        steady = engine.state.ship.hull
        with patch.object(engine.rng, "random", return_value=risk):
            ok, _ = engine.resolve_pirate_encounter("evade")
        self.assertTrue(ok)
        self.assertEqual(engine.state.ship.hull, steady)

    def test_customs_flee_uses_the_shared_chance(self) -> None:
        engine = _engine(piloting=10)
        power = ShipPower(25, 25, 40, 10)
        engine.state = engine._clone_state(
            ship=engine._clone_ship(power=power, fuel=60),
            active_customs=_customs(),
        )
        chance = engine.customs_flee_chance()
        self.assertAlmostEqual(chance, customs_flee_chance(10, 40))
        with patch.object(engine.rng, "random", return_value=chance - 0.001):
            ok, message = engine.resolve_customs("flee")
        self.assertTrue(ok, message)
        self.assertIn("EVADED CUSTOMS", message)

        engine.state = engine._clone_state(active_customs=_customs())
        with patch.object(engine.rng, "random", return_value=chance + 0.001):
            ok, message = engine.resolve_customs("flee")
        self.assertTrue(ok, message)
        self.assertIn("INTERCEPTED", message)


class TestSurfacedOdds(unittest.TestCase):
    def test_the_pirate_card_states_the_build_adjusted_split(self) -> None:
        engine = _engine(piloting=10)
        engine.state = engine._clone_state(active_pirate=_pirate())
        detail = active_encounter(engine.state, {"engines": 30})["detail"]
        self.assertIn("CLEAN EVADE 78%", detail)
        self.assertIn("HULL RISK 22%", detail)

    def test_the_customs_card_states_the_flee_odds(self) -> None:
        engine = _engine(piloting=10)
        engine.state = engine._clone_state(
            ship=engine._clone_ship(power=ShipPower(25, 25, 40, 10)),
            active_customs=_customs(),
        )
        detail = active_encounter(engine.state, {"sensors": 40})["detail"]
        expected = round(customs_flee_chance(10, 40) * 100)
        self.assertIn("FLEE", detail)
        self.assertIn(f"{expected}%", detail)


if __name__ == "__main__":
    unittest.main()
