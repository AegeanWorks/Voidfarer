"""The codex fingerprint canary pins seeds 1 and 42 identity (ADR-512 class)."""

from __future__ import annotations

import unittest

from tools import codex_fingerprint


class GoldenDisciplineTest(unittest.TestCase):
    def test_write_golden_refuses_a_run_with_engine_errors(self):
        dirty = {
            "results": {
                "1": {"errors": 3, "fingerprint": "a"},
                "42": {"errors": 0, "fingerprint": "b"},
            }
        }
        ok, reason = codex_fingerprint.can_write_golden(dirty, None)
        self.assertFalse(ok)
        self.assertIn("errors", reason)

    def test_write_golden_requires_review_of_an_existing_pin(self):
        clean = {
            "results": {
                "1": {"errors": 0, "fingerprint": "a"},
                "42": {"errors": 0, "fingerprint": "b"},
            }
        }
        ok, reason = codex_fingerprint.can_write_golden(clean, {"results": {}})
        self.assertFalse(ok)
        self.assertIn("review", reason.lower())


class CodexFingerprintTest(unittest.TestCase):
    def test_fast_pair_is_exactly_seeds_1_and_42(self):
        self.assertEqual(codex_fingerprint.FAST_PAIR, (1, 42))
        self.assertEqual(codex_fingerprint.STEPS, 600)

    def test_fingerprint_changes_when_a_codex_value_drifts(self):
        base = {
            "seed": 1,
            "errors": 0,
            "refusals": 4,
            "stats": {"crew_medals": 2, "jumps": 10},
            "codex": [{"id": "decorated_crew", "metric": "crew_medals", "value": 2,
                       "completed": True}],
        }
        drifted = {
            **base,
            "stats": {"crew_medals": 1, "jumps": 10},
            "codex": [{"id": "decorated_crew", "metric": "crew_medals", "value": 1,
                       "completed": False}],
        }
        self.assertNotEqual(
            codex_fingerprint.fingerprint(base), codex_fingerprint.fingerprint(drifted)
        )

    def test_fingerprint_is_canonical_regardless_of_key_order(self):
        first = {"seed": 1, "codex": [{"id": "a", "value": 1}],
                 "stats": {"x": 2, "y": 3}, "errors": 0, "refusals": 4}
        reordered = {"refusals": 4, "errors": 0, "stats": {"y": 3, "x": 2},
                     "codex": [{"value": 1, "id": "a"}], "seed": 1}
        self.assertEqual(
            codex_fingerprint.fingerprint(first),
            codex_fingerprint.fingerprint(reordered),
        )


if __name__ == "__main__":
    unittest.main()
