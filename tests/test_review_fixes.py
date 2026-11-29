"""Fix batch from the four 2026-11-29 review subagents (graphics/UI/gameplay/fun)."""

from __future__ import annotations

import unittest
from pathlib import Path

from voidfarer.encounters import active_encounter
from voidfarer.engine import SimulationEngine
from voidfarer.models import CustomsEncounter, FleetShip, Outpost, PirateEncounter
from voidfarer.pirates import generate_pirate_encounter

STATIC = Path(__file__).resolve().parents[1] / "voidfarer" / "static"
HTML = (STATIC / "index.html").read_text(encoding="utf-8")
JS = (STATIC / "app.js").read_text(encoding="utf-8")
SURFACE = (STATIC / "surfacemap.js").read_text(encoding="utf-8")


class GraphicsFixTest(unittest.TestCase):
    def test_used_sites_keep_a_risk_hue_and_a_bright_completion_glyph(self):
        self.assertIn("const riskColor", SURFACE)
        self.assertIn('site.used ? "#ece4d4"', SURFACE)

    def test_selected_site_tooltip_flips_below_top_row_markers(self):
        self.assertIn("y + 12", SURFACE)
        self.assertIn("cssH - 36", SURFACE)

    def test_combat_lock_readout_comes_from_live_combat_state(self):
        self.assertNotIn('"LOCK: TGT-01 // 1.4M KM"', JS)
        self.assertIn("enemy_name", JS[JS.index("drawCombatVisual"):])


class UiFixTest(unittest.TestCase):
    def test_death_dialog_has_one_title_id_and_a_unique_visible_label(self):
        self.assertEqual(HTML.count('id="deathTitle"'), 1)
        self.assertTrue('id="deathTitleText"' in HTML, "visible death title needs a unique id")
        self.assertTrue("this.deathTitleText" in JS, "renderer must target the visible title")
        self.assertTrue("this.deathTitleText.textContent" in JS)

    def test_pointer_click_blurs_buttons_so_space_pause_keeps_working(self):
        self.assertTrue("pointerup" in JS)
        self.assertTrue("closest(\"button\")" in JS, "blur only pointer-activated buttons")
        self.assertTrue(".blur()" in JS)


class GameplayFixTest(unittest.TestCase):
    def test_away_report_excludes_outpost_and_escort_crew_like_launch(self):
        engine = SimulationEngine(seed=42)
        crew = engine.state.ship.crew
        self.assertGreaterEqual(len(crew), 2)
        stationed, captain = crew[0].id, crew[1].id
        outpost = Outpost(
            id="op1", name="Outpost", system_id="sol", body_id="sol_body_2",
            outpost_type="mining", assigned_crew=(stationed,),
        )
        escort = FleetShip(
            id="esc1", name="Escort", ship_class="corvette", role="escort",
            hull=10, max_hull=10, shield=0, max_shield=0, damage=1,
            assigned_system_id="sol", captain_id=captain,
        )
        engine.state = engine._clone_state(
            outposts=(outpost,),
            ship=engine._clone_ship(fleet_ships=(escort,)),
        )
        report = engine.get_away_report()
        team_ids = {
            member["id"] for mission in report["available"] for member in mission["team"]
        }
        self.assertNotIn(stationed, team_ids)
        self.assertNotIn(captain, team_ids)


class FunFixTest(unittest.TestCase):
    def test_pirate_and_customs_actions_state_their_real_escape_odds(self):
        engine = SimulationEngine(seed=42)
        system = engine.state.systems["sol"]
        pirate = generate_pirate_encounter(system, seed=7, threat_level=1)
        engine.state = engine._clone_state(active_pirate=pirate)
        pirate_card = active_encounter(engine.state)
        self.assertIn("40%", pirate_card["detail"] + " " + " ".join(
            action["detail"] for action in pirate_card["actions"]
        ))

        customs = CustomsEncounter(
            id="c1", faction="Coalition", system_id="sol", system_name="Sol",
            patrol_vessel="Patrol", description="Inspection",
            contraband_found={"medicines": 2}, fine_amount=200, bribe_amount=150,
        )
        engine.state = engine._clone_state(active_pirate=None, active_customs=customs)
        customs_card = active_encounter(engine.state)
        self.assertIn("35%", customs_card["detail"] + " " + " ".join(
            action["detail"] for action in customs_card["actions"]
        ))


if __name__ == "__main__":
    unittest.main()
