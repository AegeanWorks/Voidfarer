"""The guide payload crosses REST and the cockpit lands on the named surface (ADR-559)."""

from __future__ import annotations

import http.client
import json
import tempfile
import threading
import unittest
from pathlib import Path

from voidfarer.engine import SimulationEngine
from voidfarer.server import ThreadedHTTPServer, VoidFarerHandler
from voidfarer.storage import StorageManager

STATIC = Path(__file__).resolve().parent.parent / "voidfarer" / "static"
JS = (STATIC / "app.js").read_text(encoding="utf-8").replace("\r\n", "\n")
HTML = (STATIC / "index.html").read_text(encoding="utf-8").replace("\r\n", "\n")


def _engine() -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    return engine


def _advance_to_power(engine: SimulationEngine) -> SimulationEngine:
    ok, msg, guidance = engine.guide_tutorial()
    assert ok, msg
    assert engine.orbit(guidance["target_body_id"])[0]
    assert engine.scan()[0]
    return engine


class TestGuideTransport(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.engine = _advance_to_power(_engine())
        VoidFarerHandler.engine = self.engine
        VoidFarerHandler.storage = StorageManager(self.tmp.name)
        VoidFarerHandler.static_dir = STATIC
        self.server = ThreadedHTTPServer(("127.0.0.1", 0), VoidFarerHandler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=5)

    def _post(self, path, payload):
        conn = http.client.HTTPConnection(
            "127.0.0.1", self.server.server_address[1], timeout=10
        )
        conn.request(
            "POST", path, json.dumps(payload),
            {"Content-Type": "application/json"},
        )
        response = conn.getresponse()
        body = json.loads(response.read().decode("utf-8"))
        conn.close()
        return response.status, body

    def test_the_guide_response_carries_its_guidance(self):
        status, payload = self._post(
            "/api/narrative/action", {"action": "tutorial_guide"}
        )
        self.assertEqual(status, 200)
        self.assertTrue(payload["ok"], payload["message"])
        self.assertIn("guidance", payload)
        self.assertEqual(payload["guidance"]["ui_tab"], "reactor")
        self.assertEqual(payload["guidance"]["step_id"], "step_power")

    def test_other_narrative_actions_carry_no_guidance_key(self):
        status, payload = self._post(
            "/api/narrative/action", {"action": "tutorial_reset"}
        )
        self.assertEqual(status, 200)
        self.assertNotIn("guidance", payload)


class TestCockpitGuideWiring(unittest.TestCase):
    def test_the_handler_consumes_the_guidance_tab(self):
        block = JS[JS.index("async handleGuideCadet() {"):]
        block = block[:block.index("\n    }\n") + 6]
        self.assertIn("guidance", block)
        self.assertIn("ui_tab", block)
        self.assertIn('case "reactor"', block)
        self.assertIn('case "market"', block)
        self.assertIn('case "galaxy"', block)

    def test_reactor_guidance_expands_and_scrolls_the_strip(self):
        block = JS[JS.index("async handleGuideCadet() {"):]
        block = block[:block.index("\n    }\n") + 6]
        # The panel's real collapsed state is the reactor-collapsed class on panelReactor;
        # an earlier property guess silently no-opped, which the real-Edge probe caught.
        self.assertIn("this.panelReactor", block)
        self.assertIn("reactor-collapsed", block)
        self.assertIn("toggleReactorPanel()", block)
        self.assertIn("scrollIntoView", block)
        self.assertIn('querySelector(\'[data-mode="economy"]\')', block)

    def test_every_guide_press_logs_its_own_line(self):
        block = JS[JS.index("async handleGuideCadet() {"):]
        block = block[:block.index("\n    }\n") + 6]
        self.assertIn("[ACADEMY] Guidance:", block)

    def test_the_static_reward_matches_step_one(self):
        from voidfarer.story import INITIAL_TUTORIAL_STEPS

        first = INITIAL_TUTORIAL_STEPS[0]
        self.assertIn(
            f"+{first.reward_credits} CR / +{first.reward_xp} XP",
            HTML,
            "the pre-render reward preview must match the authored first step",
        )
        self.assertNotIn("+250 CR / +100 XP", HTML)


if __name__ == "__main__":
    unittest.main()
