"""The mechanics gate runs both proofs and enforces a success baseline (ADR-422, ADR-462)."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools import mechanics_gate


class BaselineTruthTest(unittest.TestCase):
    def test_both_baselines_pin_zero_engine_errors(self):
        root = Path(__file__).resolve().parents[1]
        for name in ("mechanics_baseline.json", "mechanics_lifecycle_baseline.json"):
            data = json.loads((root / "tools" / name).read_text(encoding="utf-8"))
            self.assertEqual(data.get("error_count"), 0, name)

    def test_compare_baseline_rejects_engine_errors(self):
        baseline = {
            "families": {},
            "succeeded": [],
            "attempted_count": 0,
            "refusal_count": 0,
            "refusal_allowance": 0,
            "error_count": 0,
        }
        problems = mechanics_gate.compare_baseline({"error_count": 3}, baseline)
        self.assertTrue(any("error" in problem.lower() for problem in problems))


class _Completed:
    def __init__(self, returncode=0, stdout="", stderr=""):
        self.returncode = returncode
        self.stdout = stdout
        self.stderr = stderr


def _report(**overrides):
    report = {
        "ok": True,
        "steps": 180,
        "families": {"combat": 5, "trade": 3},
        "family_count": 2,
        "attempted": ["/api/combat", "/api/trade"],
        "attempted_count": 2,
        "succeeded": ["/api/combat", "/api/trade"],
        "succeeded_count": 2,
        "coverage_gaps": [],
        "refusals": [],
        "refusal_count": 2,
        "errors": [],
        "error_count": 0,
    }
    report.update(overrides)
    return report


def _baseline(**overrides):
    baseline = {
        "schema": 1,
        "steps": 180,
        "seed": 42,
        "families": {"combat": 5, "trade": 3},
        "succeeded": ["/api/combat", "/api/trade"],
        "attempted_count": 2,
        "refusal_count": 2,
        "refusal_allowance": 1,
    }
    baseline.update(overrides)
    return baseline


class MechanicsGateTest(unittest.TestCase):
    def test_both_proofs_run_and_pass(self):
        calls = []

        def fake_run(command, **kwargs):
            calls.append(command)
            if "ai_play" in command[1]:
                return _Completed(stdout=json.dumps(_report()))
            return _Completed(stdout="Chaos fuzz: ok")

        with tempfile.TemporaryDirectory() as temp_dir:
            baseline = Path(temp_dir) / "baseline.json"
            baseline.write_text(json.dumps(_baseline()), encoding="utf-8")
            with mock.patch.object(mechanics_gate.subprocess, "run", side_effect=fake_run):
                code = mechanics_gate.main(["--baseline", str(baseline)])

        self.assertEqual(code, 0)
        self.assertEqual(len(calls), 2)
        self.assertIn("tools/ai_play.py", calls[0])
        self.assertIn("tools/chaos_fuzz.py", calls[1])
        self.assertIn("--save-every", calls[1])

    def test_a_failing_campaign_fails_the_gate(self):
        def fake_run(command, **kwargs):
            if "ai_play" in command[1]:
                return _Completed(returncode=1, stdout="campaign broke")
            return _Completed(stdout="Chaos fuzz: ok")

        with mock.patch.object(mechanics_gate.subprocess, "run", side_effect=fake_run):
            self.assertEqual(mechanics_gate.main([]), 1)

    def test_a_failing_fuzz_fails_the_gate(self):
        def fake_run(command, **kwargs):
            if "chaos_fuzz" in command[1]:
                return _Completed(returncode=1, stdout="fuzz broke")
            return _Completed(stdout=json.dumps(_report()))

        with tempfile.TemporaryDirectory() as temp_dir:
            baseline = Path(temp_dir) / "baseline.json"
            baseline.write_text(json.dumps(_baseline()), encoding="utf-8")
            with mock.patch.object(mechanics_gate.subprocess, "run", side_effect=fake_run):
                self.assertEqual(mechanics_gate.main(["--baseline", str(baseline)]), 1)

    def test_a_timeout_is_a_failure_with_a_reason(self):
        def fake_run(command, **kwargs):
            raise mechanics_gate.subprocess.TimeoutExpired(command, 300)

        with mock.patch.object(mechanics_gate.subprocess, "run", side_effect=fake_run):
            self.assertEqual(mechanics_gate.main([]), 1)

    def test_the_fuzz_seed_and_action_count_are_forwarded(self):
        calls = []

        def fake_run(command, **kwargs):
            calls.append(command)
            if "ai_play" in command[1]:
                return _Completed(stdout=json.dumps(_report(steps=42)))
            return _Completed(stdout="ok")

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "baseline.json"
            path.write_text(json.dumps(_baseline()), encoding="utf-8")
            with mock.patch.object(mechanics_gate.subprocess, "run", side_effect=fake_run):
                mechanics_gate.main(["--fuzz-actions", "77", "--fuzz-seed", "9",
                                     "--steps", "42", "--baseline", str(path)])

        self.assertIn("42", calls[0])
        self.assertIn("77", calls[1])
        self.assertIn("9", calls[1])

    def test_the_default_fuzz_stays_shallow(self):
        calls = []

        def fake_run(command, **kwargs):
            calls.append(command)
            if "ai_play" in command[1]:
                return _Completed(stdout=json.dumps(_report()))
            return _Completed(stdout="ok")

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "baseline.json"
            path.write_text(json.dumps(_baseline()), encoding="utf-8")
            with mock.patch.object(mechanics_gate.subprocess, "run", side_effect=fake_run):
                mechanics_gate.main(["--baseline", str(path)])

        fuzz = calls[1]
        self.assertEqual(fuzz[fuzz.index("--actions") + 1], "400")
        self.assertEqual(fuzz[fuzz.index("--seed") + 1], "3")
        self.assertNotIn("11", fuzz, "the default gate keeps its single fuzz seed")

    def test_full_deepens_the_fuzz_by_default(self):
        calls = []

        def fake_run(command, **kwargs):
            calls.append(command)
            if "ai_play" in command[1]:
                steps = command[command.index("--steps") + 1]
                if steps == "2000":
                    return _Completed(stdout=json.dumps(_report(
                        steps=2000, families={"combat": 12}, family_count=1,
                        attempted=["/api/combat"], attempted_count=1,
                        succeeded=["/api/combat"], succeeded_count=1,
                        refusal_count=40)))
                return _Completed(stdout=json.dumps(_report()))
            return _Completed(stdout="ok")

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "baseline.json"
            path.write_text(json.dumps(_baseline()), encoding="utf-8")
            lifecycle = Path(temp_dir) / "lifecycle.json"
            lifecycle.write_text(json.dumps(_baseline(
                steps=2000, families={"combat": 12}, succeeded=["/api/combat"],
                attempted_count=1, refusal_count=40)), encoding="utf-8")
            with mock.patch.object(mechanics_gate.subprocess, "run", side_effect=fake_run):
                mechanics_gate.main(["--baseline", str(path), "--full",
                                     "--lifecycle-baseline", str(lifecycle)])

        fuzz = calls[2]
        self.assertEqual(fuzz[fuzz.index("--actions") + 1], "1000")
        seeds = [fuzz[i + 1] for i, part in enumerate(fuzz) if part == "--seed"]
        self.assertEqual(seeds, ["3", "11"])
        self.assertEqual(len(calls), 4, "full mode adds the API type sweep as a fourth stage")
        self.assertIn("tools/api_type_sweep.py", calls[3][1])

    def test_a_failing_api_sweep_fails_the_full_gate(self):
        def fake_run(command, **kwargs):
            if "ai_play" in command[1]:
                steps = command[command.index("--steps") + 1]
                if steps == "2000":
                    return _Completed(stdout=json.dumps(_report(
                        steps=2000, families={"combat": 12}, family_count=1,
                        attempted=["/api/combat"], attempted_count=1,
                        succeeded=["/api/combat"], succeeded_count=1,
                        refusal_count=40)))
                return _Completed(stdout=json.dumps(_report()))
            if "api_type_sweep" in command[1]:
                return _Completed(returncode=1, stdout="5xx on /api/trade")
            return _Completed(stdout="ok")

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "baseline.json"
            path.write_text(json.dumps(_baseline()), encoding="utf-8")
            lifecycle = Path(temp_dir) / "lifecycle.json"
            lifecycle.write_text(json.dumps(_baseline(
                steps=2000, families={"combat": 12}, succeeded=["/api/combat"],
                attempted_count=1, refusal_count=40)), encoding="utf-8")
            with mock.patch.object(mechanics_gate.subprocess, "run", side_effect=fake_run):
                self.assertEqual(mechanics_gate.main(
                    ["--baseline", str(path), "--full",
                     "--lifecycle-baseline", str(lifecycle)]), 1)

    def test_explicit_fuzz_flags_still_win_in_full_mode(self):
        calls = []

        def fake_run(command, **kwargs):
            calls.append(command)
            if "ai_play" in command[1]:
                return _Completed(stdout=json.dumps(_report(steps=42)))
            return _Completed(stdout="ok")

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "baseline.json"
            path.write_text(json.dumps(_baseline()), encoding="utf-8")
            with mock.patch.object(mechanics_gate.subprocess, "run", side_effect=fake_run):
                mechanics_gate.main(["--baseline", str(path), "--fuzz-actions", "55",
                                     "--fuzz-seed", "7", "--steps", "42"])

        fuzz = calls[-1]
        self.assertEqual(fuzz[fuzz.index("--actions") + 1], "55")
        self.assertEqual(fuzz[fuzz.index("--seed") + 1], "7")

    def test_misuse_is_refused(self):
        with self.assertRaises(SystemExit):
            mechanics_gate.main(["--steps", "0"])


class MechanicsGateBaselineTest(unittest.TestCase):
    """A mechanic that stops working must fail the gate even though it was attempted."""

    def _run(self, report, baseline, extra=()):
        def fake_run(command, **kwargs):
            if "ai_play" in command[1]:
                return _Completed(stdout=json.dumps(report))
            return _Completed(stdout="fuzz ok")

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "baseline.json"
            path.write_text(json.dumps(baseline), encoding="utf-8")
            with mock.patch.object(mechanics_gate.subprocess, "run", side_effect=fake_run):
                return mechanics_gate.main(["--baseline", str(path), *extra])

    def test_a_matching_report_passes(self):
        self.assertEqual(self._run(_report(), _baseline()), 0)

    def test_a_lost_family_fails_the_gate(self):
        report = _report(families={"combat": 5}, family_count=1)
        self.assertEqual(self._run(report, _baseline()), 1)

    def test_a_thinner_family_fails_the_gate(self):
        report = _report(families={"combat": 5, "trade": 1}, family_count=2)
        self.assertEqual(self._run(report, _baseline()), 1)

    def test_a_lost_successful_endpoint_fails_the_gate(self):
        report = _report(
            succeeded=["/api/combat"],
            succeeded_count=1,
            refusals=["trade: refused"],
            refusal_count=3,
        )
        self.assertEqual(self._run(report, _baseline()), 1)

    def test_a_refusal_spike_fails_the_gate(self):
        report = _report(refusal_count=8, refusals=["x"] * 8)
        self.assertEqual(self._run(report, _baseline()), 1)

    def test_an_attempted_refusal_is_not_a_success(self):
        # The report may still list the route in attempted; only succeeded counts.
        report = _report(
            attempted=["/api/combat", "/api/trade", "/api/other"],
            attempted_count=3,
            succeeded=["/api/combat"],
            succeeded_count=1,
        )
        self.assertEqual(self._run(report, _baseline()), 1)

    def test_a_nonstandard_run_skips_the_comparison(self):
        def fake_run(command, **kwargs):
            if "ai_play" in command[1]:
                return _Completed(stdout=json.dumps(_report(steps=42, families={}, succeeded=[],
                                                           succeeded_count=0)))
            return _Completed(stdout="fuzz ok")

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "baseline.json"
            path.write_text(json.dumps(_baseline()), encoding="utf-8")
            with mock.patch.object(mechanics_gate.subprocess, "run", side_effect=fake_run):
                self.assertEqual(mechanics_gate.main(
                    ["--baseline", str(path), "--steps", "42"]), 0,
                    "a deliberately shorter run must not be compared to the pinned campaign")

    def test_a_missing_baseline_fails_with_a_fix(self):
        def fake_run(command, **kwargs):
            if "ai_play" in command[1]:
                return _Completed(stdout=json.dumps(_report()))
            return _Completed(stdout="fuzz ok")

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "missing.json"
            with mock.patch.object(mechanics_gate.subprocess, "run", side_effect=fake_run):
                self.assertEqual(mechanics_gate.main(["--baseline", str(path)]), 1)

    def test_write_baseline_captures_the_report(self):
        def fake_run(command, **kwargs):
            if "ai_play" in command[1]:
                return _Completed(stdout=json.dumps(_report()))
            return _Completed(stdout="fuzz ok")

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "baseline.json"
            with mock.patch.object(mechanics_gate.subprocess, "run", side_effect=fake_run):
                self.assertEqual(mechanics_gate.main(
                    ["--baseline", str(path), "--write-baseline"]), 0)
            written = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(written["schema"], mechanics_gate.BASELINE_SCHEMA)
        self.assertEqual(written["steps"], 180)
        self.assertEqual(written["families"], {"combat": 5, "trade": 3})
        self.assertEqual(written["succeeded"], ["/api/combat", "/api/trade"])
        self.assertEqual(written["refusal_count"], 2)
        self.assertEqual(written["refusal_allowance"], mechanics_gate.REFUSAL_ALLOWANCE)
        # The captured baseline must pass its own comparison.
        self.assertEqual(mechanics_gate.compare_baseline(_report(), written), [])


class MechanicsGateLifecycleTest(unittest.TestCase):
    """--full adds the 2,000-step lifecycle campaign with its own baseline (ADR-472)."""

    def _lifecycle_report(self):
        return _report(
            steps=2000,
            families={"combat": 12, "trade": 9},
            family_count=2,
            attempted=["/api/combat", "/api/trade", "/api/story"],
            attempted_count=3,
            succeeded=["/api/combat", "/api/trade", "/api/story"],
            succeeded_count=3,
            refusal_count=40,
        )

    def _lifecycle_baseline(self):
        return _baseline(
            steps=2000,
            families={"combat": 12, "trade": 9},
            succeeded=["/api/combat", "/api/trade", "/api/story"],
            attempted_count=3,
            refusal_count=40,
        )

    def _dispatch(self, calls):
        def fake_run(command, **kwargs):
            calls.append(command)
            if "ai_play" in command[1]:
                steps = command[command.index("--steps") + 1]
                if steps == "2000":
                    return _Completed(stdout=json.dumps(self._lifecycle_report()))
                return _Completed(stdout=json.dumps(_report()))
            return _Completed(stdout="fuzz ok")

        return fake_run

    def test_the_default_run_does_not_start_the_lifecycle_campaign(self):
        calls = []
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "baseline.json"
            path.write_text(json.dumps(_baseline()), encoding="utf-8")
            with mock.patch.object(mechanics_gate.subprocess, "run",
                                   side_effect=self._dispatch(calls)):
                self.assertEqual(mechanics_gate.main(["--baseline", str(path)]), 0)
        self.assertEqual(len(calls), 2, "default gate stays campaign + fuzz")

    def test_full_runs_the_lifecycle_campaign_against_its_own_baseline(self):
        calls = []
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "baseline.json"
            path.write_text(json.dumps(_baseline()), encoding="utf-8")
            lifecycle = Path(temp_dir) / "lifecycle.json"
            lifecycle.write_text(json.dumps(self._lifecycle_baseline()), encoding="utf-8")
            with mock.patch.object(mechanics_gate.subprocess, "run",
                                   side_effect=self._dispatch(calls)):
                self.assertEqual(mechanics_gate.main(
                    ["--baseline", str(path), "--full",
                     "--lifecycle-baseline", str(lifecycle)]), 0)
        self.assertEqual(len(calls), 4)
        steps = [call[call.index("--steps") + 1] for call in calls if "ai_play" in call[1]]
        self.assertEqual(steps, ["180", "2000"])
        self.assertIn("tools/api_type_sweep.py", calls[3][1])

    def test_a_lost_lifecycle_family_fails_the_full_gate(self):
        calls = []

        def fake_run(command, **kwargs):
            calls.append(command)
            if "ai_play" in command[1]:
                steps = command[command.index("--steps") + 1]
                if steps == "2000":
                    return _Completed(stdout=json.dumps(_report(
                        steps=2000, families={"combat": 1}, family_count=1,
                        attempted=["/api/combat"], attempted_count=1,
                        succeeded=["/api/combat"], succeeded_count=1,
                        refusal_count=40)))
                return _Completed(stdout=json.dumps(_report()))
            return _Completed(stdout="fuzz ok")

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "baseline.json"
            path.write_text(json.dumps(_baseline()), encoding="utf-8")
            lifecycle = Path(temp_dir) / "lifecycle.json"
            lifecycle.write_text(json.dumps(self._lifecycle_baseline()), encoding="utf-8")
            with mock.patch.object(mechanics_gate.subprocess, "run", side_effect=fake_run):
                self.assertEqual(mechanics_gate.main(
                    ["--baseline", str(path), "--full",
                     "--lifecycle-baseline", str(lifecycle)]), 1)

    def test_a_missing_lifecycle_baseline_fails_with_a_fix(self):
        calls = []
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "baseline.json"
            path.write_text(json.dumps(_baseline()), encoding="utf-8")
            missing = Path(temp_dir) / "absent.json"
            with mock.patch.object(mechanics_gate.subprocess, "run",
                                   side_effect=self._dispatch(calls)):
                self.assertEqual(mechanics_gate.main(
                    ["--baseline", str(path), "--full",
                     "--lifecycle-baseline", str(missing)]), 1)

    def test_write_baseline_full_captures_both_baselines(self):
        calls = []
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "baseline.json"
            lifecycle = Path(temp_dir) / "lifecycle.json"
            with mock.patch.object(mechanics_gate.subprocess, "run",
                                   side_effect=self._dispatch(calls)):
                self.assertEqual(mechanics_gate.main(
                    ["--baseline", str(path), "--lifecycle-baseline", str(lifecycle),
                     "--write-baseline", "--full"]), 0)
            self.assertTrue(path.exists())
            self.assertTrue(lifecycle.exists())
            captured = json.loads(lifecycle.read_text(encoding="utf-8"))
        self.assertEqual(captured["steps"], 2000)
        self.assertEqual(captured["schema"], mechanics_gate.BASELINE_SCHEMA)


if __name__ == "__main__":
    unittest.main()
