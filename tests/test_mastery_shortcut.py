"""The mastery card is a shortcut to spending talent points (ADR-492)."""

from __future__ import annotations

import unittest
from pathlib import Path

STATIC = Path(__file__).resolve().parent.parent / "voidfarer" / "static"
HTML = (STATIC / "index.html").read_text(encoding="utf-8").replace("\r\n", "\n")
JS = (STATIC / "app.js").read_text(encoding="utf-8").replace("\r\n", "\n")
CSS = (STATIC / "style.css").read_text(encoding="utf-8").replace("\r\n", "\n")


class MasteryTalentShortcutTest(unittest.TestCase):
    def test_the_card_is_a_group_by_default(self):
        start = HTML.index('id="vitalMasteryCard"')
        tag = HTML[start:HTML.index(">", start) + 1]
        self.assertIn('role="group"', tag)
        self.assertIn("data-tooltip", tag)

    def test_only_a_card_with_points_becomes_a_button(self):
        self.assertIn('this.vitalMasteryCard.classList.toggle("has-talent-points", spendable);', JS)
        self.assertIn('this.vitalMasteryCard.setAttribute("role", spendable ? "button" : "group");', JS)
        self.assertIn('this.vitalMasteryCard.setAttribute("tabindex", spendable ? "0" : "-1");', JS)
        self.assertIn("const spendable = Number(mastery.talent_points || 0) > 0;", JS)

    def test_activating_it_opens_the_skills_terminal(self):
        self.assertIn('if (points > 0) {', JS)
        self.assertIn('const perks = document.getElementById("perksDetails");', JS)
        self.assertIn('masteryCard.addEventListener("click", openSkills);', JS)
        self.assertIn('masteryCard.addEventListener("keydown", (event) => {', JS)
        self.assertIn('if (event.key === "Enter" || event.key === " ") {', JS)

    def test_the_shortcut_reads_as_interactive(self):
        self.assertIn(".mastery-card.has-talent-points {", CSS)
        self.assertIn("cursor: pointer;", CSS)
        self.assertIn(".mastery-card.has-talent-points:focus-visible {", CSS)


if __name__ == "__main__":
    unittest.main()
