"""Wave-four reviewer fixes: perks, telegraph, canvas badges, COMMS pill, resume."""

from __future__ import annotations

import unittest
from pathlib import Path

JS = (Path(__file__).resolve().parents[1] / "voidfarer" / "static" / "app.js").read_text(encoding="utf-8")


def _window(start: str, size: int = 700) -> str:
    index = JS.index(start)
    return JS[index:index + size]


class Wave4FixTest(unittest.TestCase):
    def test_mastery_shortcut_reveals_perks(self):
        window = _window("const openSkills = () =>")
        self.assertIn("perksDetails", window)
        self.assertIn("hidden = false", window)

    def test_telegraph_states_inbound_damage(self):
        window = _window("if (this.combatTelegraphBanner)", 800)
        self.assertIn("DMG INBOUND", window)
        self.assertIn("enemy_intent", window)

    def test_galaxy_badges_respect_the_twelve_pixel_floor(self):
        window = _window("badgeLabels.length", 400)
        self.assertIn("12", window)
        self.assertNotIn("Math.max(9, 10 * nodeScale)", JS)

    def test_comms_pill_has_one_shared_sync(self):
        self.assertTrue("syncCommsPill" in JS, "missing shared pill sync")
        self.assertTrue("syncCommsPill()" in _window("renderMessages() {", 6000))

    def test_continue_flight_restores_state(self):
        window = _window('btnMenuResume', 300)
        self.assertTrue("/api/load" in window or "gameStarted = true" in window)


if __name__ == "__main__":
    unittest.main()
