"""Second-swarm fixes: real odds, fair scientific salvage, megastructure payoff."""

from __future__ import annotations

import io
import unittest
from contextlib import redirect_stdout

from voidfarer.cli import cmd_odds
from voidfarer.engine import SimulationEngine, static_catalogs
from voidfarer.megastructures import megastructure_progress
from voidfarer.models import StoryState
from voidfarer.retention import PAYOUT_MAGNITUDE_TABLE, payout_odds_table
from voidfarer.story import CAMPAIGN_CHAPTERS, ending_epilogue

HTML = (__import__("pathlib").Path(__file__).resolve().parents[1]
        / "voidfarer" / "static" / "index.html").read_text(encoding="utf-8")


class OddsExposureTest(unittest.TestCase):
    def test_payout_odds_are_a_static_catalog_and_a_cli_command(self):
        odds = payout_odds_table()
        self.assertIn("payout_odds", static_catalogs())
        self.assertEqual(
            [row["label"] for row in odds["table"]],
            [row[0] for row in PAYOUT_MAGNITUDE_TABLE],
        )
        with redirect_stdout(io.StringIO()) as out:
            code = cmd_odds()
        self.assertEqual(code, 0)
        self.assertIn("JACKPOT", out.getvalue())
        self.assertTrue('id="guideOdds"' in HTML, "GUIDE needs an odds row")


class SalvageFairnessTest(unittest.TestCase):
    def test_failed_scientific_salvage_returns_telemetry_and_counts_attempts(self):
        engine = SimulationEngine(seed=42)
        engine.state = engine._clone_state(
            ship=engine._clone_ship(
                power=engine.state.ship.power.__class__(engines=10, shields=10, sensors=5, weapons=10)
            )
        )
        # Place the ship in orbit of a body with a guaranteed derelict.
        from voidfarer.exploration import derive_derelict
        from voidfarer.models import AnomalyEncounter  # noqa: F401
        site = None
        for system in engine.state.systems.values():
            for body in system.bodies:
                candidate = derive_derelict(system.id, system.seed, body)
                if candidate is not None:
                    site = (system.id, body.id)
                    break
            if site:
                break
        self.assertIsNotNone(site)
        system_id, body_id = site
        engine.state = engine._clone_state(
            ship=engine._clone_ship(current_system_id=system_id, orbiting_body_id=body_id)
        )
        ok, message, report = engine.salvage_derelict("scientific")
        self.assertTrue(ok or message)
        self.assertGreaterEqual(engine.state.stats.get("salvage_attempts", 0), 1)
        if not report.get("success"):
            self.assertGreaterEqual(engine.state.research.points, 8)
            self.assertIn("telemetry", message + " " + str(report))


class MegastructurePayoffTest(unittest.TestCase):
    def test_progress_is_derived_and_zero_at_a_fresh_start(self):
        progress = megastructure_progress(SimulationEngine(seed=42).state)
        self.assertGreater(progress["available"], 0)
        self.assertEqual(progress["restored"], 0)
        self.assertFalse(progress["all_restored"])

    def test_all_restored_adds_only_a_cosmetic_epilogue_stanza(self):
        base = ending_epilogue("ending_sentinel", {}, all_restored=False)
        self.assertNotIn("engine", base.lower())
        with_stanza = ending_epilogue("ending_sentinel", {}, all_restored=True)
        self.assertIn("Megastructure", with_stanza)
        self.assertTrue(with_stanza.startswith(base))

    def test_status_epilogue_passes_the_derived_flag(self):
        engine = SimulationEngine(seed=42)
        story = StoryState(
            current_chapter_index=5, chapters=CAMPAIGN_CHAPTERS,
            completed=True, flags={"title_claimed": True},
        )
        engine.state = engine._clone_state(ship=engine._clone_ship(story=story))
        self.assertNotIn("Megastructure", engine.story_status()["ending"]["epilogue"])


if __name__ == "__main__":
    unittest.main()
