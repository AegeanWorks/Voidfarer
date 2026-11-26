"""The galaxy map shows objective badges and a security lens (ADR-491)."""

from __future__ import annotations

import unittest
from pathlib import Path

STATIC = Path(__file__).resolve().parent.parent / "voidfarer" / "static"
HTML = (STATIC / "index.html").read_text(encoding="utf-8").replace("\r\n", "\n")
JS = (STATIC / "app.js").read_text(encoding="utf-8").replace("\r\n", "\n")


class GalaxyMapBadgeLensTest(unittest.TestCase):
    def test_the_map_has_a_security_lens_control(self):
        self.assertIn('id="btnSecurityLens"', HTML)
        self.assertIn('data-testid="security-lens"', HTML)
        self.assertIn("SECURITY", HTML)
        self.assertIn('document.getElementById("btnSecurityLens")?.addEventListener', JS)
        self.assertIn("this.securityLens = !this.securityLens;", JS)
        self.assertIn('event.currentTarget.setAttribute("aria-pressed", String(this.securityLens));', JS)

    def test_the_lens_colours_the_star_glyph_by_security(self):
        self.assertIn("securityShade(security) {", JS)
        self.assertIn('if (value >= 0.75) return "#8fbf9f";', JS)
        self.assertIn('if (value >= 0.45) return "#c9a35a";', JS)
        self.assertIn('return "#e07a66";', JS)
        self.assertIn("const glyphColor = this.securityLens", JS)
        self.assertIn("this.drawStarGlyph(ctx, sx, sy, radius, glyphColor, s.id, now);", JS)

    def test_badges_come_from_story_trade_and_contract_state(self):
        self.assertIn("galaxyBadges(systemId) {", JS)
        self.assertIn("if (storyStatus.target_system_id === systemId) badges.push(\"STORY\");", JS)
        self.assertIn("if (tip && tip.system_id === systemId) badges.push(\"BEST SELL\");", JS)
        self.assertIn('q.kind === "contract" && !q.completed && q.target_system_id === systemId', JS)
        self.assertIn('if (contracts.length) badges.push("CONTRACT");', JS)

    def test_a_badged_system_keeps_its_label_and_shows_the_badge(self):
        self.assertIn("const badgeLabels = this.galaxyBadges(s.id);", JS)
        self.assertIn("&& s.id !== hoveredId && !badgeLabels.length) return;", JS)
        self.assertIn("ctx.fillText(badgeLabels.join(", JS)


if __name__ == "__main__":
    unittest.main()
