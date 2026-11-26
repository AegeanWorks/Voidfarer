"""The target card offers quick refuel and repair while docked (ADR-488)."""

from __future__ import annotations

import unittest
from pathlib import Path

STATIC = Path(__file__).resolve().parent.parent / "voidfarer" / "static"
HTML = (STATIC / "index.html").read_text(encoding="utf-8").replace("\r\n", "\n")
JS = (STATIC / "app.js").read_text(encoding="utf-8").replace("\r\n", "\n")
CSS = (STATIC / "style.css").read_text(encoding="utf-8").replace("\r\n", "\n")


class QuickDockServiceTest(unittest.TestCase):
    def test_the_target_card_offers_both_quick_services(self):
        self.assertIn('id="btnQuickRefuel"', HTML)
        self.assertIn('id="btnQuickRepair"', HTML)
        self.assertIn('data-testid="quick-refuel"', HTML)
        self.assertIn('data-testid="quick-repair"', HTML)
        self.assertIn("btn-action btn-amber target-quick-service", HTML)
        self.assertIn("btn-action btn-green target-quick-service", HTML)
        self.assertNotIn('id="dockQuickActions"', HTML,
                         "the chips belong to the target card the player docked with")

    def test_the_chips_start_hidden_and_reuse_the_existing_handlers(self):
        for element_id in ("btnQuickRefuel", "btnQuickRepair"):
            line = next(row for row in HTML.splitlines() if f'id="{element_id}"' in row)
            self.assertIn('style="display:none;"', line)
        self.assertIn('this.btnRefuelTanks.addEventListener("click", () => this.handleRefuel());', JS)
        self.assertIn('this.btnQuickRefuel?.addEventListener("click", () => this.handleRefuel());', JS)
        self.assertIn('this.btnDrydockRepair.addEventListener("click", () => this.handleRepair());', JS)
        self.assertIn('this.btnQuickRepair?.addEventListener("click", () => this.handleRepair());', JS)

    def test_the_chips_appear_only_where_they_would_help(self):
        self.assertIn("const docked = Boolean(drydock && drydock.docked);", JS)
        self.assertIn("const fuelNeeded = Boolean(drydock) && Number(drydock.fuel_units || 0) > 0;", JS)
        self.assertIn("const repairNeeded = Boolean(drydock) && Number(drydock.repair_hp || 0) > 0;", JS)
        self.assertIn(
            'this.btnQuickRefuel.style.display = docked && fuelNeeded ? "inline-flex" : "none";',
            JS,
        )
        self.assertIn(
            'this.btnQuickRepair.style.display = docked && repairNeeded ? "inline-flex" : "none";',
            JS,
        )
        self.assertIn("this.btnQuickRefuel.disabled = !docked || !fuelNeeded", JS)
        self.assertIn("this.btnQuickRepair.disabled = !docked || !repairNeeded", JS)

    def test_the_chips_keep_the_32px_click_target(self):
        self.assertRegex(CSS, r"\.btn-action[^{]*\{[^}]*min-height: 32px;")
        self.assertNotIn("#dockQuickActions", CSS)


if __name__ == "__main__":
    unittest.main()
