"""Wave-6 fixes: numeric caps, message lineage, harbour waypoint, research visibility, quarantine."""

from __future__ import annotations

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from voidfarer.engine import SimulationEngine
from voidfarer.megastructures import OUTPUT_BONUS_CAP, apply_output_bonus
from voidfarer.messaging import follow_up_message
from voidfarer.models import QuantumMessage
from voidfarer.outposts import OUTPOST_YIELD_MULTIPLIER_CAP, outpost_yield_multiplier
from voidfarer.signal_chain import chain_report
from voidfarer.storage import StorageManager

ROOT = Path(__file__).resolve().parents[1]
CLI = (ROOT / "voidfarer" / "cli.py").read_text(encoding="utf-8")


class CapTest(unittest.TestCase):
    def test_outpost_yield_multiplier_is_capped(self):
        self.assertLessEqual(outpost_yield_multiplier(20.0, 10), OUTPOST_YIELD_MULTIPLIER_CAP)

    def test_megastructure_output_bonus_is_capped(self):
        boosted = apply_output_bonus({"credits": 100.0}, {"all": 5.0})
        self.assertLessEqual(boosted["credits"], 100.0 * OUTPUT_BONUS_CAP)


class LineageTest(unittest.TestCase):
    def test_follow_up_records_provenance_and_old_saves_default(self):
        message = follow_up_message("quantum_offer", "accepted", 7, "m1", choice_id="negotiate")
        self.assertIsNotNone(message)
        self.assertEqual(message.from_choice_id, "negotiate")
        legacy = QuantumMessage.from_dict({
            "id": "m2", "sender": "Cipher", "recipient": "Astraea",
            "subject": "s", "body": "b", "choices": [],
        })
        self.assertIsNone(legacy.from_choice_id)


class HarbourTest(unittest.TestCase):
    def test_chain_report_projects_a_derived_expedition(self):
        engine = SimulationEngine(seed=42)
        report = chain_report(engine.state)
        self.assertIn("expedition", report)
        self.assertIn(report["expedition"]["state"], {"locked", "open", "underway", "done"})


class ResearchTest(unittest.TestCase):
    def test_research_report_shows_locked_projects_and_next_hint(self):
        report = SimulationEngine(seed=42).get_research_report()
        self.assertIn("locked", report)
        self.assertIn("next", report)
        self.assertTrue(report["locked"])


class QuarantineTest(unittest.TestCase):
    def test_quarantine_preserves_the_source_on_move_failure(self):
        with TemporaryDirectory() as tmp:
            manager = StorageManager(tmp)
            source = Path(tmp) / "default.json"
            source.write_text("corrupt", encoding="utf-8")
            original = source.read_text(encoding="utf-8")
            # A directory at the exact quarantine target forces the rename to fail.
            blocked = Path(tmp) / "blocked_quarantine"
            blocked.mkdir()
            from unittest.mock import patch
            with patch.object(manager, "_unique_corrupt_path", return_value=blocked):
                manager._quarantine(source)
            self.assertTrue(source.exists())
            self.assertEqual(source.read_text(encoding="utf-8"), original)


if __name__ == "__main__":
    unittest.main()
