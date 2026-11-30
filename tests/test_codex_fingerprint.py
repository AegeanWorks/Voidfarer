"""The codex fingerprint canary pins seeds 1 and 42 identity (ADR-512 class)."""

from __future__ import annotations

import unittest

from tools import codex_fingerprint


class CodexIdentityTest(unittest.TestCase):
    def test_completed_entry_reward_is_part_of_the_identity(self):
        base = {
            "seed": 1, "errors": 0, "refusals": 4, "stats": {"jumps": 3}, "open": [],
            "codex": [{"id": "first_light", "metric": "jumps", "value": 2,
                       "completed": True, "claimed": True, "reward_xp": 100,
                       "reward_credits": 50}],
            "claimed_ids": ["first_light"],
            "commander_xp": 0,
        }
        drifted = {**base, "codex": [{**base["codex"][0], "reward_xp": 999}]}
        self.assertNotEqual(
            codex_fingerprint.fingerprint(base), codex_fingerprint.fingerprint(drifted)
        )

    def test_next_level_thresholds_are_part_of_the_canary_identity(self):
        base = {
            "seed": 1, "errors": 0, "refusals": 4, "stats": {}, "open": [], "codex": [],
            "claimed_ids": [], "commander_xp": 0, "pilot_xp": 498,
            "pilot_level": 4, "pilot_talent_points": 2,
            "pilot_specializations": [], "commander_next_xp": 500, "pilot_next_xp": 600,
        }
        for field, value in (("commander_next_xp", 501), ("pilot_next_xp", 601)):
            drifted = {**base, field: value}
            self.assertNotEqual(
                codex_fingerprint.fingerprint(base), codex_fingerprint.fingerprint(drifted),
                f"drift in {field} must change the digest",
            )

    def test_commander_trained_fields_are_part_of_the_canary_identity(self):
        base = {
            "seed": 1, "errors": 0, "refusals": 4, "steps": 600, "stats": {}, "open": [],
            "codex": [], "claimed_ids": [], "commander_xp": 0, "pilot_xp": 498,
            "pilot_level": 4, "pilot_talent_points": 2, "pilot_specializations": [],
            "commander_next_xp": 500, "pilot_next_xp": 600,
            "commander_level": 2, "commander_skill_points": 1,
            "commander_skills": {"piloting": 1}, "commander_abilities": ["aim"],
            "commander_age": 25,
        }
        for field, value in (
            ("commander_skills", {"piloting": 5}),
            ("commander_abilities", ["aim", "overcharge"]),
            ("commander_age", 26),
        ):
            drifted = {**base, field: value}
            self.assertNotEqual(
                codex_fingerprint.fingerprint(base), codex_fingerprint.fingerprint(drifted),
                f"drift in {field} must change the digest",
            )

    def test_golden_metadata_must_match(self):
        self.assertFalse(codex_fingerprint.can_use_golden({
            "fingerprint_algo": codex_fingerprint.ALGO, "steps": 1, "seeds": [1, 42],
        })[0])

    def test_commander_level_and_skill_points_are_part_of_the_canary_identity(self):
        base = {
            "seed": 1, "errors": 0, "refusals": 4, "steps": 600, "stats": {}, "open": [],
            "codex": [], "claimed_ids": [], "commander_xp": 0, "pilot_xp": 498,
            "pilot_level": 4, "pilot_talent_points": 2, "pilot_specializations": [],
            "commander_next_xp": 500, "pilot_next_xp": 600,
            "commander_level": 2, "commander_skill_points": 1,
        }
        for field, value in (("commander_level", 3), ("commander_skill_points", 2)):
            drifted = {**base, field: value}
            self.assertNotEqual(
                codex_fingerprint.fingerprint(base), codex_fingerprint.fingerprint(drifted),
                f"drift in {field} must change the digest",
            )

    def test_executed_step_count_is_part_of_the_canary_identity(self):
        base = {
            "seed": 1, "errors": 0, "refusals": 4, "steps": 600, "stats": {}, "open": [],
            "codex": [], "claimed_ids": [], "commander_xp": 0, "pilot_xp": 498,
            "pilot_level": 4, "pilot_talent_points": 2, "pilot_specializations": [],
            "commander_next_xp": 500, "pilot_next_xp": 600,
        }
        drifted = {**base, "steps": 599}
        self.assertNotEqual(
            codex_fingerprint.fingerprint(base), codex_fingerprint.fingerprint(drifted)
        )

    def test_codex_entry_order_is_part_of_the_canary_identity(self):
        base = {
            "seed": 1, "errors": 0, "refusals": 4, "stats": {}, "open": [],
            "codex": [{"id": "a", "value": 1}, {"id": "b", "value": 2}],
            "claimed_ids": [], "commander_xp": 0, "pilot_xp": 498,
            "pilot_level": 4, "pilot_talent_points": 2,
            "pilot_specializations": [], "commander_next_xp": 500, "pilot_next_xp": 600,
        }
        reordered = {**base, "codex": list(reversed(base["codex"]))}
        self.assertNotEqual(
            codex_fingerprint.fingerprint(base), codex_fingerprint.fingerprint(reordered)
        )

    def test_pilot_specialization_order_is_part_of_the_canary_identity(self):
        base = {
            "seed": 1, "errors": 0, "refusals": 4, "stats": {}, "open": [], "codex": [],
            "claimed_ids": [], "commander_xp": 0, "pilot_xp": 498,
            "pilot_level": 4, "pilot_talent_points": 2,
            "pilot_specializations": ["void_cartographer", "dreadnought_tactics"],
            "commander_next_xp": 500, "pilot_next_xp": 600,
        }
        reordered = {**base, "pilot_specializations": ["dreadnought_tactics", "void_cartographer"]}
        self.assertNotEqual(
            codex_fingerprint.fingerprint(base), codex_fingerprint.fingerprint(reordered)
        )

    def test_pilot_specializations_are_part_of_the_canary_identity(self):
        base = {
            "seed": 1, "errors": 0, "refusals": 4, "stats": {}, "open": [], "codex": [],
            "claimed_ids": [], "commander_xp": 0, "pilot_xp": 498,
            "pilot_level": 4, "pilot_talent_points": 2,
            "pilot_specializations": ["void_cartographer"],
        }
        drifted = {**base, "pilot_specializations": ["dreadnought_tactics"]}
        self.assertNotEqual(
            codex_fingerprint.fingerprint(base), codex_fingerprint.fingerprint(drifted)
        )

    def test_pilot_progression_is_part_of_the_canary_identity(self):
        base = {
            "seed": 1, "errors": 0, "refusals": 4, "stats": {}, "open": [], "codex": [],
            "claimed_ids": [], "commander_xp": 0, "pilot_xp": 498,
            "pilot_level": 4, "pilot_talent_points": 2,
        }
        for field, value in (("pilot_level", 5), ("pilot_talent_points", 3)):
            drifted = {**base, field: value}
            self.assertNotEqual(
                codex_fingerprint.fingerprint(base), codex_fingerprint.fingerprint(drifted),
                f"drift in {field} must change the digest",
            )

    def test_pilot_xp_is_part_of_the_canary_identity(self):
        base = {
            "seed": 1, "errors": 0, "refusals": 4, "stats": {}, "open": [], "codex": [],
            "claimed_ids": [], "commander_xp": 0, "pilot_xp": 498,
        }
        drifted = {**base, "pilot_xp": 0}
        self.assertNotEqual(
            codex_fingerprint.fingerprint(base), codex_fingerprint.fingerprint(drifted)
        )

    def test_claim_order_is_part_of_the_canary_identity(self):
        base = {
            "seed": 1, "errors": 0, "refusals": 4, "stats": {}, "open": [], "codex": [],
            "claimed_ids": ["a", "b"], "commander_xp": 0,
        }
        reordered = {**base, "claimed_ids": ["b", "a"]}
        self.assertNotEqual(
            codex_fingerprint.fingerprint(base), codex_fingerprint.fingerprint(reordered)
        )

    def test_play_seed_emits_claimed_date(self):
        import inspect

        from tools import codex_sweep

        source = inspect.getsource(codex_sweep.play_seed)
        self.assertIn('"claimed_date"', source)

    def test_claimed_date_is_part_of_the_canary_identity(self):
        from pathlib import Path
        from unittest import mock

        base = {
            "seed": 1, "steps": 600, "errors": 0, "refusals": 4,
            "completed": 62, "total": 62, "open": [], "stats": {},
            "codex": [{"id": "first_light", "reward_xp": 100,
                       "claimed": True, "claimed_date": 42}],
            "claimed_ids": ["first_light"], "commander_xp": 0,
        }
        with mock.patch.object(codex_fingerprint, "play_seed", return_value=base):
            measured = codex_fingerprint.measure(Path("."))
        self.assertEqual(measured["results"]["1"]["codex"][0]["claimed_date"], 42)
        drifted = {**base, "codex": [{**base["codex"][0], "claimed_date": 99}]}
        self.assertNotEqual(
            codex_fingerprint.fingerprint(base), codex_fingerprint.fingerprint(drifted)
        )

    def test_measure_pins_per_entry_codex_identity(self):
        from pathlib import Path
        from unittest import mock

        row = {
            "seed": 1, "steps": 600, "errors": 0, "refusals": 4,
            "completed": 62, "total": 62, "open": [], "stats": {"jumps": 3},
            "codex": [{"id": "first_light", "reward_xp": 100, "completed": True}],
            "claimed_ids": ["first_light"],
            "commander_xp": 0,
        }
        with mock.patch.object(codex_fingerprint, "play_seed", return_value=row):
            measured = codex_fingerprint.measure(Path("."))
        result = measured["results"]["1"]
        self.assertEqual(result["codex"], row["codex"])
        self.assertEqual(result["claimed_ids"], ["first_light"])
        self.assertEqual(result["commander_xp"], 0)

    def test_golden_with_a_stale_algorithm_is_refused(self):
        ok, reason = codex_fingerprint.can_use_golden(
            {"fingerprint_algo": "sha256|voidfarer-codex-canary-v1"}
        )
        self.assertFalse(ok)
        self.assertIn("algorithm", reason.lower())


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
