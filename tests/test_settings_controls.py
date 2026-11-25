"""Settings overlay controls: real checkmarks and themed sliders instead of browser defaults."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

STATIC = Path(__file__).resolve().parent.parent / "voidfarer" / "static"
CSS = (STATIC / "style.css").read_text(encoding="utf-8").replace("\r\n", "\n")
HTML = (STATIC / "index.html").read_text(encoding="utf-8").replace("\r\n", "\n")


def _last_rule(selector: str) -> str:
    matches = re.findall(re.escape(selector) + r" \{([^}]*)\}", CSS)
    return matches[-1] if matches else ""


class TestSettingsControls(unittest.TestCase):
    def test_range_inputs_drop_native_appearance_so_the_theme_applies(self) -> None:
        self.assertIn("appearance: none", _last_rule('#settingsOverlay input[type="range"]'))
        thumb = _last_rule('#settingsOverlay input[type="range"]::-webkit-slider-thumb')
        self.assertIn("-webkit-appearance: none", thumb)
        self.assertIn("appearance: none", thumb)

    def test_checked_box_draws_a_checkmark_not_crossed_diagonals(self) -> None:
        checked = _last_rule('#settingsOverlay input[type="checkbox"]:checked')
        self.assertIn("data:image/svg+xml", checked)
        self.assertNotIn("42%", checked)

    def test_keyboard_focus_is_visible_on_both_controls(self) -> None:
        self.assertRegex(CSS, r'#settingsOverlay input\[type="checkbox"\]:focus-visible')
        self.assertRegex(CSS, r'#settingsOverlay input\[type="range"\]:focus-visible')


class TestSettingsGuide(unittest.TestCase):
    """A plain-language glossary for the terms the cockpit uses (ADR-474)."""

    def _guide(self) -> str:
        start = HTML.index('id="settingsGuide"')
        end = HTML.index('id="settingsSystem"')
        self.assertLess(start, end, "GUIDE must sit before SYSTEM")
        return HTML[start:end]

    def test_the_guide_is_reachable_from_the_settings_nav(self) -> None:
        self.assertIn('<a class="settings-nav-item" href="#settingsGuide">GUIDE</a>', HTML)
        self.assertIn('class="settings-group-title">GUIDE', HTML)

    def test_every_core_term_is_defined(self) -> None:
        block = self._guide()
        for term in (
            "Jump", "Transit", "Void lane", "Streak", "Fuel",
            "Hull / shield", "Shield overcharge", "Evasive burn", "Flee sector",
            "Boarding", "Subsystem targeting", "Net price", "Bonus cap", "Volume",
            "Specialty", "Pilot mastery", "Terminal gates", "Codex", "Choices",
            "Locks", "Charter",
        ):
            self.assertIn(f"<dt>{term}</dt>", block, f"missing guide term: {term}")

    def test_the_guide_states_the_engine_rules_it_describes(self) -> None:
        block = self._guide()
        self.assertIn("1.30x", block, "the sale cap must match TRADE_SALE_MARGIN_CAP")
        self.assertIn("35%", block, "the absorb mitigation must match the engine")
        self.assertIn("three other actions", block, "the absorb recharge must match ADR-463")
        self.assertIn("8 fuel", block, "the flee cost must match combat_action")
        self.assertIn("30%", block, "the boarding window must match the engine")
        self.assertIn("x2.50", block, "the streak ceiling must match the HUD multiplier")

    def test_the_guide_does_not_spoil_a_choice_outcome(self) -> None:
        block = self._guide()
        self.assertNotIn("Coalition patrol corvettes bolster", block)
        self.assertNotIn("outcome_text", block)


if __name__ == "__main__":
    unittest.main()
