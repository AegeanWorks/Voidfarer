"""Clean escapes build a notoriety that raises the next toll (ADR-566).

The fun audit's fourth finding: pirates_evaded and smuggling_evaded are written but
never read, so fleeing has no consequence and the fight-or-flee choice collapses to
whichever is cheaper now. Notoriety is derived from those counters, raises pirate
tolls by ten credits a point (capped with the existing threat cap), and is surfaced
in the encounter report and the CLI card. No new save field and no new RNG.
"""

from __future__ import annotations

import contextlib
import io
import tempfile
import unittest

from voidfarer import cli
from voidfarer.engine import SimulationEngine
from voidfarer.encounters import encounter_report
from voidfarer.models import PirateEncounter
from voidfarer.pirates import (
    NOTORIETY_CAP,
    NOTORIETY_TOLL_PER_POINT,
    generate_pirate_encounter,
    pirate_notoriety,
)
from voidfarer.storage import StorageManager


def _engine(**stats) -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    base = dict(engine.state.stats)
    base.update(stats)
    engine.state = engine._clone_state(stats=base)
    return engine


def _pirate(toll: int = 100) -> PirateEncounter:
    return PirateEncounter(
        id="p1",
        band_name="Red Meridian Corsairs",
        ship_class="Corsair Raider",
        system_id="sol",
        system_name="Sol",
        toll_credits=toll,
        threat=2,
        description="A painted raider.",
    )


class TestNotorietyProjection(unittest.TestCase):
    def test_it_sums_both_escape_counters(self) -> None:
        report = pirate_notoriety({"pirates_evaded": 3, "smuggling_evaded": 2})
        self.assertEqual(report["level"], 5)
        self.assertEqual(report["toll_premium"], 5 * NOTORIETY_TOLL_PER_POINT)

    def test_it_caps_at_ten(self) -> None:
        report = pirate_notoriety({"pirates_evaded": 9, "smuggling_evaded": 9})
        self.assertEqual(report["level"], NOTORIETY_CAP)

    def test_missing_stats_mean_zero(self) -> None:
        report = pirate_notoriety({})
        self.assertEqual(report["level"], 0)
        self.assertEqual(report["toll_premium"], 0)
        self.assertFalse(report["wanted"])

    def test_bad_values_are_ignored(self) -> None:
        report = pirate_notoriety({"pirates_evaded": "no", "smuggling_evaded": None})
        self.assertEqual(report["level"], 0)

    def test_next_point_names_the_remaining_heat(self) -> None:
        report = pirate_notoriety({"pirates_evaded": 4})
        self.assertEqual(report["to_next"], 6)
        capped = pirate_notoriety({"pirates_evaded": 10})
        self.assertEqual(capped["to_next"], 0)


class TestTollPremium(unittest.TestCase):
    def _system(self):
        engine = SimulationEngine(seed=42)
        return next(s for s in engine.state.systems.values() if s.id == "sol")

    def test_zero_notoriety_keeps_the_exact_old_toll(self) -> None:
        system = self._system()
        baseline = generate_pirate_encounter(system, seed=1234, threat_level=2)
        explicit_zero = generate_pirate_encounter(
            system, seed=1234, threat_level=2, notoriety=0
        )
        self.assertEqual(explicit_zero.toll_credits, baseline.toll_credits)

    def test_each_point_adds_ten_credits(self) -> None:
        system = self._system()
        baseline = generate_pirate_encounter(system, seed=1234, threat_level=1)
        hotter = generate_pirate_encounter(
            system, seed=1234, threat_level=1, notoriety=3
        )
        self.assertEqual(
            hotter.toll_credits - baseline.toll_credits,
            3 * NOTORIETY_TOLL_PER_POINT,
        )

    def test_the_existing_threat_cap_still_binds(self) -> None:
        system = self._system()
        baseline = generate_pirate_encounter(system, seed=7, threat_level=5)
        hotter = generate_pirate_encounter(system, seed=7, threat_level=5, notoriety=10)
        self.assertLessEqual(hotter.toll_credits, 620)

    def test_the_encounter_report_publishes_notoriety(self) -> None:
        engine = _engine(pirates_evaded=4, smuggling_evaded=1)
        engine.state = engine._clone_state(active_pirate=_pirate(100))
        report = encounter_report(engine.state)
        self.assertEqual(report["notoriety"]["level"], 5)

    def test_the_cli_card_names_the_notoriety(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            engine = _engine(pirates_evaded=4)
            engine.state = engine._clone_state(active_pirate=_pirate(100))
            storage = StorageManager(temp)
            storage.save(engine.state)
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                code = cli.cmd_encounter(engine, storage, ["encounter"])
            self.assertEqual(code, 0)
            output = buffer.getvalue()
            self.assertIn("NOTORIETY", output)
            self.assertIn("4", output)


if __name__ == "__main__":
    unittest.main()
