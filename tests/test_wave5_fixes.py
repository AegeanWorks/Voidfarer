"""Wave-5 design fixes: catalog fields, secrecy, one pill sync, gauge, XP and streak."""

from __future__ import annotations

import unittest
from dataclasses import replace
from pathlib import Path

from voidfarer.agent_api import build_action_catalog
from voidfarer.engine import SimulationEngine
from voidfarer.messaging import tree_catalog
from voidfarer.models import MessageChoice, QuantumMessage
from voidfarer.retention import STREAK_TUNING, streak_multiplier
from voidfarer.server import VoidFarerHandler

ROOT = Path(__file__).resolve().parents[1]
JS = (ROOT / "voidfarer" / "static" / "app.js").read_text(encoding="utf-8")


class AgentCatalogTest(unittest.TestCase):
    def test_alias_action_routes_advertise_their_action_field(self):
        catalog = build_action_catalog(VoidFarerHandler)
        actions = [action for action in catalog["actions"] if action["path"].endswith("/action")]
        self.assertTrue(actions)
        for action in actions:
            with self.subTest(path=action["path"]):
                self.assertIn("action", action.get("fields", []))


class SecrecyTest(unittest.TestCase):
    def test_public_message_omits_choice_outcomes_but_preserves_the_save(self):
        message = QuantumMessage(
            id="m1", sender="Cipher", recipient="Astraea", subject="Offer", body="...",
            choices=(MessageChoice(
                id="accept", label="Accept", description="Take the deal",
                outcome={"credits": 900},
            ),),
        )
        public = message.public_message()
        self.assertNotIn("outcome", public["choices"][0])
        self.assertIn("outcome", message.to_dict()["choices"][0])

    def test_client_call_sites_use_the_public_projection(self):
        for path in ("voidfarer/engine.py", "voidfarer/server.py", "voidfarer/comms.py"):
            text = (ROOT / path).read_text(encoding="utf-8")
            self.assertTrue("public_message" in text, path)


    def test_tree_catalog_never_leaks_choice_outcomes(self):
        for tree in tree_catalog():
            for node in tree["nodes"]:
                for choice in node["choices"]:
                    self.assertNotIn("outcome", choice, (tree["id"], node["id"], choice["id"]))


class PillTest(unittest.TestCase):
    def test_exactly_one_pill_count_assignment(self):
        self.assertEqual(JS.count("commsPillCount.textContent ="), 1)


class SixSeedGuardTest(unittest.TestCase):
    def test_contract_claims_never_pay_commander_xp(self):
        # ADR-512: extra commander XP created skill points that changed the
        # 6,000-step decision path and cost seed 1 a codex entry. Guard the
        # exact method so the regression cannot be reintroduced silently.
        import inspect

        from voidfarer.engine import SimulationEngine

        source = inspect.getsource(SimulationEngine.claim_contract)
        self.assertNotIn("award_character_xp", source)
        self.assertNotIn("character=new_character", source)


class ContractXpPostconditionTest(unittest.TestCase):
    """ADR-512: claims pay Pilot XP only and leave the whole commander DTO alone.

    Behavioural guard: a helper, alias or renamed variable that awards
    commander XP is caught even when a source-literal scan sees none of the
    banned spellings (ADR-520).
    """

    @staticmethod
    def _completed_first_contract(engine):
        contract = engine.state.ship.active_contracts[0]
        updated = tuple(
            replace(contract, completed=True, current_count=contract.target_count)
            if candidate.id == contract.id else candidate
            for candidate in engine.state.ship.active_contracts
        )
        engine.state = engine._clone_state(ship=engine._clone_ship(active_contracts=updated))
        return contract

    def test_claim_leaves_commander_dto_unchanged_and_raises_pilot_xp(self):
        engine = SimulationEngine(seed=42)
        contract = self._completed_first_contract(engine)
        commander_before = engine.state.character
        pilot_before = engine.state.ship.mastery

        ok, _, info = engine.claim_contract(contract.id)

        self.assertTrue(ok)
        self.assertGreater(contract.reward_xp, 0)
        self.assertEqual(engine.state.character, commander_before)
        self.assertEqual(engine.state.ship.mastery.xp, pilot_before.xp + contract.reward_xp)


class GaugeTest(unittest.TestCase):
    def test_weapons_gauge_uses_absolute_damage(self):
        start = JS.index('if (wepFill && wepVal)')
        window = JS[start:start + 400]
        self.assertIn("enemy_damage", window)
        self.assertIn("DMG/TURN", window)
        self.assertNotIn("enemy_damage >= 25", window)


class PromiseTest(unittest.TestCase):
    def test_contract_xp_reaches_the_documented_pilot_track(self):
        # README and CLI promise contracts pay Pilot XP (Talent Points), not
        # commander levels. Double-paying the commander track also shifts the
        # pinned six-seed codex campaign, so the documented single track is
        # the one this test protects.
        engine = SimulationEngine(seed=42)
        pilot_before = engine.state.ship.mastery.xp
        commander_before = engine.state.character.xp
        contract = engine.state.ship.active_contracts[0]
        engine.state = engine._clone_state(
            ship=engine._clone_ship(active_contracts=tuple(
                c.__class__(**{**c.to_dict(), "completed": True})
                if i == 0 else c for i, c in enumerate(engine.state.ship.active_contracts)
            ))
        )
        ok, _, _ = engine.claim_contract(contract.id)
        self.assertTrue(ok)
        self.assertGreater(engine.state.ship.mastery.xp, pilot_before)
        self.assertEqual(engine.state.character.xp, commander_before)

    def test_the_advertised_streak_ceiling_is_reachable(self):
        self.assertEqual(STREAK_TUNING["cap"], 1.5)
        self.assertAlmostEqual(streak_multiplier(11), 2.5)


if __name__ == "__main__":
    unittest.main()
