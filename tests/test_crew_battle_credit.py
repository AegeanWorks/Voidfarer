"""Victories credit every active crew member, so the Combat Veteran medal is reachable.

Wave forty-two surfaced service medals in the progress payloads, but the only writer of
`CrewMember.battles` was the escort-captain path, so a player's own marine could fight
three battles and stay at zero. ADR-574 credits every active crew member aboard a
victory, excluding local escort captains who are already counted once.
"""

from __future__ import annotations

import unittest

from voidfarer.crew import COMBAT_VETERAN_MEDAL
from voidfarer.engine import SimulationEngine
from voidfarer.models import CombatEncounter, CrewMember
from voidfarer.progress import progress_report


def _member(member_id: str, role: str = "marine", **fields) -> CrewMember:
    row = {"id": member_id, "name": f"Crew {member_id.upper()}", "role": role, "skill": 4}
    row.update(fields)
    return CrewMember(**row)


def _engine(crew: tuple[CrewMember, ...]) -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    engine.state = engine._clone_state(
        ship=engine._clone_ship(crew=crew, hull=200, shield=100)
    )
    return engine


def _fight(engine: SimulationEngine, index: int = 0) -> None:
    engine.state = engine._clone_state(
        ship=engine._clone_ship(
            crew=engine.state.ship.crew,
            hull=max(1, engine.state.ship.hull),
            shield=engine.state.ship.shield,
        ),
        active_combat=CombatEncounter(
            id=f"cb{index}",
            enemy_name="Void Raider",
            enemy_class="Raider",
            enemy_hull=1,
            enemy_max_hull=200,
            enemy_damage=5,
            bounty_credits=100,
            enemy_intent="fire",
        ),
    )
    ok, message = engine.combat_action("fire_lasers")
    assert ok, message
    assert engine.state.active_combat is None, "the fight should end in victory"


class TestBattleCredit(unittest.TestCase):
    def test_every_active_crew_member_gets_a_battle_credit(self) -> None:
        engine = _engine((_member("a"), _member("b", "engineer")))
        _fight(engine)
        for member in engine.state.ship.crew:
            self.assertEqual(member.battles, 1, member.name)

    def test_three_victories_earn_the_combat_veteran_medal(self) -> None:
        engine = _engine((_member("a"),))
        for index in range(3):
            _fight(engine, index)
        marine = engine.state.ship.crew[0]
        self.assertEqual(marine.battles, 3)
        self.assertIn(COMBAT_VETERAN_MEDAL, marine.medals)
        self.assertIn(
            COMBAT_VETERAN_MEDAL, progress_report(engine)["medals"]["earned"]
        )

    def test_injured_crew_do_not_get_a_credit(self) -> None:
        engine = _engine((_member("a"), _member("b", injury_ticks=3)))
        _fight(engine)
        by_id = {member.id: member for member in engine.state.ship.crew}
        self.assertEqual(by_id["a"].battles, 1)
        self.assertEqual(by_id["b"].battles, 0)

    def test_medals_are_announced_in_the_victory_line(self) -> None:
        engine = _engine((_member("a", battles=2, medals=()),))
        _fight(engine)
        log = " ".join(engine.state.ship.flight_log)
        self.assertIn("SERVICE MEDAL:", log)
        self.assertIn(COMBAT_VETERAN_MEDAL, log)

    def test_no_credit_without_a_victory(self) -> None:
        engine = _engine((_member("a"),))
        engine.state = engine._clone_state(
            active_combat=CombatEncounter(
                id="cb", enemy_name="Void Raider", enemy_class="Raider",
                enemy_hull=200, enemy_max_hull=200, enemy_damage=5,
                bounty_credits=100, enemy_intent="fire",
            )
        )
        ok, _ = engine.combat_action("fire_lasers")
        self.assertTrue(ok)
        self.assertEqual(engine.state.ship.crew[0].battles, 0)


if __name__ == "__main__":
    unittest.main()
