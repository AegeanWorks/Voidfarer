"""One shared medal catalog feeds the award path and both progress payloads (ADR-550)."""

from __future__ import annotations

import contextlib
import http.client
import io
import json
import tempfile
import threading
import unittest
from pathlib import Path

from voidfarer import cli
from voidfarer.crew import (
    COMBAT_VETERAN_MEDAL,
    CREW_MEDAL_MORALE,
    DEEP_EXPLORER_MEDAL,
    award_service_medals,
)
from voidfarer.engine import SimulationEngine
from voidfarer.medals import MEDAL_BY_ID, MEDAL_BY_NAME, MEDAL_CATALOG
from voidfarer.models import CrewMember
from voidfarer.progress import progress_report, progress_summary
from voidfarer.server import ThreadedHTTPServer, VoidFarerHandler
from voidfarer.storage import StorageManager

STATIC_DIR = Path(__file__).resolve().parent.parent / "voidfarer" / "static"


def _member(**fields) -> CrewMember:
    row = {"id": "crew_1", "name": "Sgt Vale", "role": "marine", "skill": 4}
    row.update(fields)
    return CrewMember(**row)


def _engine() -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    return engine


class TestMedalCatalog(unittest.TestCase):
    def test_catalog_is_shared_and_stable(self):
        self.assertEqual(len(MEDAL_CATALOG), 2)
        self.assertEqual({m.id for m in MEDAL_CATALOG}, {"combat_veteran", "deep_explorer"})
        self.assertEqual({m.metric for m in MEDAL_CATALOG}, {"battles", "away_missions"})
        self.assertEqual({m.threshold for m in MEDAL_CATALOG}, {3, 5})
        self.assertEqual(MEDAL_BY_ID["combat_veteran"].name, COMBAT_VETERAN_MEDAL)
        self.assertEqual(MEDAL_BY_ID["deep_explorer"].name, DEEP_EXPLORER_MEDAL)
        for medal in MEDAL_CATALOG:
            self.assertEqual(MEDAL_BY_NAME[medal.name], medal)
            self.assertTrue(medal.description)

    def test_award_reads_the_catalog_thresholds(self):
        member, earned = award_service_medals(
            _member(battles=3, away_missions=5, morale=50.0)
        )
        self.assertEqual(earned, (COMBAT_VETERAN_MEDAL, DEEP_EXPLORER_MEDAL))
        self.assertEqual(member.medals, (COMBAT_VETERAN_MEDAL, DEEP_EXPLORER_MEDAL))
        self.assertEqual(member.morale, 50.0 + CREW_MEDAL_MORALE * 2)

    def test_award_stays_below_the_thresholds(self):
        member, earned = award_service_medals(_member(battles=2, away_missions=4))
        self.assertEqual(earned, ())
        self.assertEqual(member.medals, ())

    def test_award_is_idempotent(self):
        once, _ = award_service_medals(_member(battles=3, away_missions=5))
        twice, earned_again = award_service_medals(once)
        self.assertEqual(earned_again, ())
        self.assertEqual(twice.medals, once.medals)
        self.assertEqual(twice.morale, once.morale)


class TestMedalProjection(unittest.TestCase):
    def test_summary_has_the_additive_medal_count(self):
        engine = _engine()
        crew = (
            _member(medals=(COMBAT_VETERAN_MEDAL,)),
            _member(id="crew_2", name="Pilot Ryn", role="pilot", medals=()),
        )
        engine.state = engine._clone_state(
            ship=engine._clone_ship(crew=crew),
        )
        summary = progress_summary(engine.state)
        self.assertEqual(summary["medals"], 1)
        for legacy in (
            "commander_level", "commander_xp", "commander_next_xp", "skill_points",
            "pilot_level", "pilot_xp", "pilot_next_xp", "talent_points", "relics",
            "codex_claimed", "streak",
        ):
            self.assertIn(legacy, summary)

    def test_report_has_the_shared_medal_catalog(self):
        engine = _engine()
        crew = (
            _member(medals=(DEEP_EXPLORER_MEDAL, COMBAT_VETERAN_MEDAL)),
            _member(id="crew_2", name="Pilot Ryn", role="pilot"),
        )
        engine.state = engine._clone_state(ship=engine._clone_ship(crew=crew))
        report = progress_report(engine)
        self.assertEqual(
            report["medals"]["catalog"],
            [medal.to_dict() for medal in MEDAL_CATALOG],
        )
        self.assertEqual(
            report["medals"]["earned"],
            sorted([COMBAT_VETERAN_MEDAL, DEEP_EXPLORER_MEDAL]),
        )
        self.assertEqual(report["medals"]["total"], 2)
        self.assertEqual(
            set(report["counts"]),
            {"skills", "abilities_unlocked", "relics", "codex_claimed"},
        )

    def test_awarding_medals_pays_no_commander_xp(self):
        engine = _engine()
        before = engine.state.character
        self.assertEqual(award_service_medals(_member(battles=3))[0].medals,
                         (COMBAT_VETERAN_MEDAL,))
        progress_summary(engine.state)
        self.assertEqual(engine.state.character, before)

    def test_legacy_save_defaults_to_no_medals(self):
        member = CrewMember.from_dict({
            "id": "crew_9", "name": "Old Timer", "role": "engineer", "skill": 3,
        })
        self.assertEqual(member.medals, ())
        self.assertEqual(member.battles, 0)
        self.assertEqual(member.away_missions, 0)

    def test_cli_medals_section(self):
        with tempfile.TemporaryDirectory() as temp:
            engine = _engine()
            StorageManager(temp).save(engine.state)
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                code = cli.main(["--save-path", temp, "progress", "medals"])
            self.assertEqual(code, 0)
            output = buffer.getvalue()
            self.assertIn("SERVICE MEDALS", output)
            self.assertIn(COMBAT_VETERAN_MEDAL, output)
            self.assertIn(DEEP_EXPLORER_MEDAL, output)
            self.assertIn("Earned:", output)


class TestMedalTransport(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.engine = _engine()
        VoidFarerHandler.engine = self.engine
        VoidFarerHandler.storage = StorageManager(self.tmp.name)
        VoidFarerHandler.static_dir = STATIC_DIR
        self.server = ThreadedHTTPServer(("127.0.0.1", 0), VoidFarerHandler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=5)

    def _status(self, path):
        conn = http.client.HTTPConnection(
            "127.0.0.1", self.server.server_address[1], timeout=10
        )
        conn.request("GET", path)
        response = conn.getresponse()
        payload = None
        body = response.read()
        if body:
            try:
                payload = json.loads(body.decode("utf-8"))
            except ValueError:
                payload = None
        conn.close()
        return response.status, payload

    def test_rest_and_state_carry_medals_without_a_new_route(self):
        status, report = self._status("/api/progress")
        self.assertEqual(status, 200)
        self.assertIn("medals", report)
        self.assertEqual(report["medals"]["total"], 0)

        status, payload = self._status("/api/state")
        self.assertEqual(status, 200)
        self.assertIn("medals", payload["data"]["progress"])

        status, _ = self._status("/api/medals")
        self.assertNotEqual(status, 200, "medals must not grow a dedicated route")


if __name__ == "__main__":
    unittest.main()
