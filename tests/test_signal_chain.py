"""A persistent three-fragment Precursor signal chain rewards deep investigation.

Failing-first tests for the anomaly-chain content expansion.
"""

from __future__ import annotations

import http.client
import io
import json
import threading
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from voidfarer.cli import main
from voidfarer.engine import SimulationEngine
from voidfarer.galaxy import ANOMALIES_CATALOG
from voidfarer.models import AnomalyEncounter, GameState
from voidfarer.server import ThreadedHTTPServer, VoidFarerHandler
from voidfarer.signal_chain import (
    FRAGMENTS,
    SignalChainState,
    anomaly_detail,
    chain_report,
)
from voidfarer.storage import StorageManager

BY_ID = {entry["id"]: entry for entry in ANOMALIES_CATALOG}


def _activate(engine: SimulationEngine, anomaly_id: str) -> None:
    engine.state = engine._clone_state(
        active_anomaly=AnomalyEncounter.from_dict(BY_ID[anomaly_id])
    )


class SignalChainTest(unittest.TestCase):
    def setUp(self):
        self.engine = SimulationEngine(seed=42)

    def test_fresh_state_has_an_empty_three_slot_chain(self):
        report = chain_report(self.engine.state)
        self.assertEqual(report["total"], 3)
        self.assertEqual(report["count"], 0)
        self.assertFalse(report["completed"])
        self.assertEqual([row["id"] for row in report["fragments"]],
                         [f.id for f in FRAGMENTS])
        self.assertTrue(all(not row["found"] for row in report["fragments"]))

    def test_investigative_choice_collects_one_fragment_and_writes_its_transcript(self):
        self.engine.route_power(10, 10, 60, 20)
        _activate(self.engine, "derelict_cruiser")
        ok, _message = self.engine.resolve_anomaly("download_logs")
        self.assertTrue(ok)
        report = chain_report(self.engine.state)
        self.assertEqual(report["count"], 1)
        self.assertEqual(report["fragments"][0]["id"], FRAGMENTS[0].id)
        self.assertTrue(report["fragments"][0]["found"])
        self.assertIn(
            FRAGMENTS[0].transcript,
            " ".join(self.engine.state.ship.flight_log),
        )

    def test_a_repeat_resolution_does_not_collect_the_same_fragment_twice(self):
        self.engine.route_power(10, 10, 60, 20)
        for _ in range(2):
            _activate(self.engine, "derelict_cruiser")
            self.engine.resolve_anomaly("download_logs")
        self.assertEqual(chain_report(self.engine.state)["count"], 1)
        self.assertEqual(
            sum(1 for line in self.engine.state.ship.flight_log
                if "SIGNAL FRAGMENT" in line),
            1,
        )

    def test_completing_all_three_fragments_pays_once_and_marks_complete(self):
        self.engine.route_power(10, 10, 70, 10)
        for anomaly_id, choice_id in (
            ("derelict_cruiser", "download_logs"),
            ("precursor_library", "library_decrypt"),
            ("precursor_crypt_vault", "harmonic_decrypt"),
        ):
            _activate(self.engine, anomaly_id)
            ok, _message = self.engine.resolve_anomaly(choice_id)
            self.assertTrue(ok, choice_id)
        report = chain_report(self.engine.state)
        self.assertEqual(report["count"], 3)
        self.assertTrue(report["completed"])
        self.assertEqual(
            sum(1 for line in self.engine.state.ship.flight_log
                if "SIGNAL CHAIN COMPLETE" in line),
            1,
        )
        self.assertGreaterEqual(self.engine.state.ship.credits, 3500 + 1500)

    def test_safe_choice_and_failed_check_do_not_advance_the_chain(self):
        self.engine.route_power(10, 10, 70, 10)
        _activate(self.engine, "derelict_cruiser")
        self.engine.resolve_anomaly("derelict_withdraw")
        self.assertEqual(chain_report(self.engine.state)["count"], 0)

        self.engine.route_power(90, 5, 5, 0)
        _activate(self.engine, "derelict_cruiser")
        ok, _message = self.engine.resolve_anomaly("download_logs")
        self.assertFalse(ok)
        self.assertEqual(chain_report(self.engine.state)["count"], 0)

    def test_chain_survives_a_save_round_trip_and_a_legacy_save(self):
        self.engine.route_power(10, 10, 60, 20)
        _activate(self.engine, "derelict_cruiser")
        self.engine.resolve_anomaly("download_logs")
        restored = GameState.from_dict(self.engine.state.to_dict())
        self.assertEqual(restored.signal_chain, self.engine.state.signal_chain)

        legacy = self.engine.state.to_dict()
        legacy.pop("signal_chain")
        self.assertEqual(GameState.from_dict(legacy).signal_chain, SignalChainState())

    def test_unknown_fragment_ids_cannot_inflate_a_saved_chain(self):
        raw = self.engine.state.to_dict()
        raw["signal_chain"] = {
            "fragments": ["beacon_cipher", "not_a_fragment", "also_not_a_fragment"],
            "completed": True,
        }
        restored = GameState.from_dict(raw)
        self.assertEqual(restored.signal_chain.fragments, ("beacon_cipher",))
        self.assertFalse(restored.signal_chain.completed)

    def test_snapshot_and_encounter_card_expose_chain_progress(self):
        self.assertIn("signal_chain", self.engine.get_status_snapshot())
        _activate(self.engine, "derelict_cruiser")
        detail = anomaly_detail(self.engine.state, "derelict_cruiser")
        self.assertIn("PRECURSOR SIGNAL 0/3", detail)
        self.assertIn(FRAGMENTS[0].title, detail)

    def test_every_fragment_points_at_a_real_catalog_choice(self):
        for fragment in FRAGMENTS:
            with self.subTest(fragment=fragment.id):
                entry = BY_ID[fragment.anomaly_id]
                self.assertIn(
                    fragment.choice_id,
                    [choice["choice_id"] for choice in entry["choices"]],
                )

    def test_the_encounter_card_carries_the_chain_detail(self):
        from voidfarer.encounters import active_encounter

        _activate(self.engine, "derelict_cruiser")
        encounter = active_encounter(self.engine.state)
        self.assertEqual(encounter["kind"], "anomaly")
        self.assertIn("PRECURSOR SIGNAL 0/3", encounter["detail"])

    def test_cli_chain_reports_progress(self):
        with TemporaryDirectory() as tmp, patch.dict(
            "os.environ", {"LOCALAPPDATA": tmp, "HOME": tmp, "USERPROFILE": tmp}
        ), redirect_stdout(io.StringIO()) as out:
            code = main(["chain"])
        self.assertEqual(code, 0)
        self.assertIn("PRECURSOR SIGNAL 0/3", out.getvalue())


class ChainCockpitTest(unittest.TestCase):
    """The cockpit must render the report it already receives in every poll."""

    @classmethod
    def setUpClass(cls):
        static = Path(__file__).resolve().parents[1] / "voidfarer" / "static"
        cls.html = (static / "index.html").read_text(encoding="utf-8")
        cls.js = (static / "app.js").read_text(encoding="utf-8")
        cls.css = (static / "style.css").read_text(encoding="utf-8")

    def test_the_story_panel_has_a_stable_signal_chain_hook(self):
        self.assertIn('id="signalChainBox"', self.html)
        self.assertIn('data-testid="signal-chain"', self.html)
        self.assertIn('id="signalChainCount"', self.html)
        self.assertIn('id="signalChainList"', self.html)

    def test_render_story_consumes_the_snapshot_report(self):
        self.assertIn("this.state.signal_chain", self.js)
        self.assertIn("chain.next_hint", self.js)
        self.assertIn("filter(fragment => fragment.found)", self.js)
        self.assertIn(".signal-chain-box", self.css)


class ChainDocsTest(unittest.TestCase):
    def test_the_readme_promises_the_chain_the_engine_implements(self):
        readme = (Path(__file__).resolve().parents[1] / "README.md").read_text(
            encoding="utf-8")
        self.assertIn("PRECURSOR SIGNAL n/3", readme)
        for fragment in FRAGMENTS:
            with self.subTest(fragment=fragment.id):
                self.assertIn(fragment.choice_id, readme)


class ChainApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp_dir = TemporaryDirectory()
        VoidFarerHandler.static_dir = Path(__file__).parent.parent / "voidfarer" / "static"
        cls.server = ThreadedHTTPServer(("127.0.0.1", 0), VoidFarerHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.temp_dir.cleanup()

    def setUp(self):
        VoidFarerHandler.engine = SimulationEngine(seed=42)
        VoidFarerHandler.storage = StorageManager(self.temp_dir.name)

    def _get(self, path):
        conn = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=10)
        conn.request("GET", path)
        response = conn.getresponse()
        payload = json.loads(response.read())
        status = response.status
        conn.close()
        return status, payload

    def test_chain_endpoint_returns_the_report(self):
        status, payload = self._get("/api/chain")
        self.assertEqual(status, 200)
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["total"], 3)
        self.assertFalse(payload["completed"])


if __name__ == "__main__":
    unittest.main()
