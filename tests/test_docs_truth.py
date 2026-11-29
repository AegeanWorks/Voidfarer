"""The numbers the docs state match the code and the committed baseline (ADR-497)."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from voidfarer.codex import evaluate_codex
from voidfarer.engine import SimulationEngine
from voidfarer.factions import CANONICAL_FACTIONS

ROOT = Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8").replace("\r\n", "\n")
GUIDE = (ROOT / "voidfarer" / "static" / "index.html").read_text(
    encoding="utf-8").replace("\r\n", "\n")
BASELINE = json.loads((ROOT / "tools" / "mechanics_baseline.json").read_text(encoding="utf-8"))


class BaselineIdentityTruthTest(unittest.TestCase):
    def test_both_baseline_identities_are_pinned(self):
        lifecycle = json.loads(
            (ROOT / "tools" / "mechanics_lifecycle_baseline.json").read_text(encoding="utf-8")
        )
        self.assertEqual(
            (BASELINE["schema"], BASELINE["steps"], BASELINE["seed"],
             len(BASELINE["families"]), len(BASELINE["succeeded"]),
             BASELINE["attempted_count"], BASELINE["refusal_count"],
             BASELINE["refusal_allowance"], BASELINE["error_count"]),
            (1, 180, 42, 58, 59, 69, 10, 8, 0),
        )
        self.assertEqual(
            (lifecycle["schema"], lifecycle["steps"], lifecycle["seed"],
             len(lifecycle["families"]), len(lifecycle["succeeded"]),
             lifecycle["attempted_count"], lifecycle["refusal_count"],
             lifecycle["refusal_allowance"], lifecycle["error_count"]),
            (1, 2000, 42, 103, 99, 99, 22, 8, 0),
        )


class NarrativeTruthTest(unittest.TestCase):
    def test_story_and_chain_agree_on_gate_count_and_age(self):
        from voidfarer.messaging import TREES

        story = (ROOT / "voidfarer" / "story.py").read_text(encoding="utf-8")
        signal = (ROOT / "voidfarer" / "signal_chain.py").read_text(encoding="utf-8")
        corpus = story + signal + repr(TREES)
        self.assertNotIn("eleven thousand years", corpus)
        self.assertNotIn("Three gates are listed", corpus)
        self.assertIn("hundred thousand stellar cycles", corpus)
        self.assertIn("Nine gates are listed", corpus)


    def test_the_decision_count_matches_the_engine(self):
        from voidfarer.decisions import DECISION_DEFINITIONS

        self.assertIn(f"{len(DECISION_DEFINITIONS)} decisions block time", README)

    def test_click_map_note_is_not_stale(self):
        self.assertNotIn("184 controls, 39 visible", README)

    def test_shipyard_refit_parity_is_documented(self):
        guide = (ROOT / "docs" / "COCKPIT.md").read_text(encoding="utf-8")
        self.assertIn("shipyard outpost", guide)


class DocsTruthTest(unittest.TestCase):
    def test_the_baseline_literals_are_pinned(self):
        self.assertEqual(len(BASELINE["families"]), 58)
        self.assertEqual(len(BASELINE["succeeded"]), 59)
        self.assertEqual(BASELINE["attempted_count"], 69)
        self.assertEqual(BASELINE["refusal_count"], 10)

    def test_the_map_sizes_match_the_engine(self):
        state = SimulationEngine(seed=42).state
        self.assertIn(f"{len(state.systems)} systems", README)
        self.assertIn(f"{len(CANONICAL_FACTIONS)} factions", README)

    def test_the_mechanic_counts_match_the_committed_baseline(self):
        families = len(BASELINE["families"])
        successes = len(BASELINE["succeeded"])
        self.assertIn(f"{families}\nmechanic families", README)
        self.assertIn(f"succeeds on {successes} endpoints", README)
        self.assertIn(f"attempts {BASELINE['attempted_count']} and reports", README)

    def test_the_guide_milestone_count_matches_the_codex(self):
        total = len(evaluate_codex(SimulationEngine(seed=42).state))
        self.assertEqual(total, 62, "the GUIDE states 62 milestones")
        self.assertIn(f"{total} milestones", GUIDE)


if __name__ == "__main__":
    unittest.main()
