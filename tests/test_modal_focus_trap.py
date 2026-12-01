"""Tab must stay inside an open modal overlay (ADR-549)."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

STATIC = Path(__file__).resolve().parent.parent / "voidfarer" / "static"
JS = (STATIC / "app.js").read_text(encoding="utf-8")


class TestModalFocusTrap(unittest.TestCase):
    def test_the_overlay_ids_are_declared_once(self) -> None:
        match = re.search(r"MODAL_OVERLAY_IDS\s*=\s*\[(.*?)\]", JS, re.S)
        self.assertIsNotNone(match, "MODAL_OVERLAY_IDS must list every modal surface")
        ids = match.group(1)
        for overlay in (
            "mainMenuOverlay",
            "settingsOverlay",
            "characterCreationOverlay",
            "deathOverlay",
            "decisionOverlay",
            "combatCard",
            "anomalyCard",
        ):
            self.assertIn(f'"{overlay}"', ids, f"{overlay} must be trapped too")

    def test_the_trap_is_installed(self) -> None:
        self.assertIn("this.initModalFocusTrap();", JS)

    def test_tab_wraps_between_the_first_and_last_focusable(self) -> None:
        block = JS.split("// Tab must stay inside", 1)[1][:2600]
        self.assertIn('event.key !== "Tab"', block)
        self.assertIn("event.preventDefault()", block)
        self.assertIn("event.shiftKey", block)
        self.assertIn("last.focus()", block)
        self.assertIn("first.focus()", block)

    def test_the_trap_ignores_disabled_and_hidden_controls(self) -> None:
        block = JS.split("// Tab must stay inside", 1)[1][:2600]
        self.assertIn("getClientRects().length", block)
        self.assertIn(".disabled", block)

    def test_the_topmost_overlay_wins(self) -> None:
        block = JS.split("// Tab must stay inside", 1)[1][:2600]
        self.assertIn("modalFocusTarget()", block)
        self.assertIn("MODAL_OVERLAY_IDS", block)
        self.assertIn("Number.parseInt(style.zIndex, 10) || 0", block)
        self.assertIn("z >= topZ", block)


if __name__ == "__main__":
    unittest.main()
