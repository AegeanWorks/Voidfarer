"""The flight log can be filtered by thread (ADR-489)."""

from __future__ import annotations

import unittest
from pathlib import Path

STATIC = Path(__file__).resolve().parent.parent / "voidfarer" / "static"
HTML = (STATIC / "index.html").read_text(encoding="utf-8").replace("\r\n", "\n")
JS = (STATIC / "app.js").read_text(encoding="utf-8").replace("\r\n", "\n")
CSS = (STATIC / "style.css").read_text(encoding="utf-8").replace("\r\n", "\n")


class FlightLogFilterTest(unittest.TestCase):
    def test_the_log_has_all_five_filters(self):
        for value in ("all", "combat", "trade", "story", "system"):
            self.assertIn(f'data-filter="{value}"', HTML)
        self.assertIn('id="flightLogFilters"', HTML)
        self.assertIn("Filter flight log", HTML)

    def test_all_is_the_default_filter(self):
        line = next(row for row in HTML.splitlines() if 'data-filter="all"' in row)
        self.assertIn("log-filter-chip active", line)
        self.assertIn('aria-pressed="true"', line)
        self.assertIn('localStorage.getItem("vfLogFilter") || "all"', JS)

    def test_each_line_gets_a_category_from_its_tag(self):
        self.assertIn("logCategory(tag) {", JS)
        self.assertIn("line.dataset.category = this.logCategory(tag);", JS)
        self.assertIn('["COMBAT", "ALERT", "WARN", "HOSTILE", "DAMAGE", "PDC"]', JS)
        self.assertIn('return "combat";', JS)
        self.assertIn('return "system";', JS)

    def test_the_filter_hides_non_matching_lines_and_persists(self):
        self.assertIn("applyLogFilter() {", JS)
        self.assertIn('line.hidden = filter !== "all" && category !== filter;', JS)
        self.assertIn('localStorage.setItem("vfLogFilter", this.logFilter);', JS)
        self.assertIn('chip.addEventListener("click", () => this.setLogFilter(chip.dataset.filter));', JS)
        self.assertIn("chip.setAttribute(\"aria-pressed\", String(active));", JS)

    def test_the_chips_are_styled_with_a_focus_ring(self):
        self.assertIn(".log-filter-row {", CSS)
        self.assertIn(".log-filter-chip.active {", CSS)
        self.assertIn(".log-filter-chip:focus-visible {", CSS)

    def test_the_chips_clear_the_text_floor(self):
        # The audit flags anything under 12px; the first cut was 9.28px (ADR-493).
        block = CSS[CSS.index(".log-filter-chip {"):]
        block = block[:block.index("}")]
        self.assertIn("font-size: 0.78rem;", block)


class FlightLogEmptyStateTest(unittest.TestCase):
    """A filter with no matching lines explains itself instead of going blank (ADR-557)."""

    def test_the_empty_state_names_the_filter(self):
        self.assertIn("logEmpty", JS)
        self.assertIn("NO ${filter.toUpperCase()} YET", JS)
        self.assertIn('placeholder.setAttribute("role", "status")', JS)
        self.assertIn('"log-empty"', JS)

    def test_show_all_returns_to_the_full_log(self):
        block = JS[JS.index("_syncLogEmptyState() {"):]
        block = block[:block.index("\n    }\n", 0) + 6]
        self.assertIn('this.setLogFilter("all")', block)

    def test_the_placeholder_is_not_a_log_line(self):
        self.assertIn('placeholder.className = "log-empty"', JS)
        self.assertNotIn('log-empty log-line', JS)

    def test_the_filter_sync_runs_after_hiding_and_after_appends(self):
        self.assertIn("this._syncLogEmptyState();", JS)
        apply_block = JS[JS.index("applyLogFilter() {"):]
        self.assertLess(
            apply_block.index("line.hidden = filter"),
            apply_block.index("this._syncLogEmptyState();"),
        )
        append_block = JS[JS.index("appendLog(text"):]
        self.assertIn("this.applyLogFilter();", append_block[:1400])

    def test_the_placeholder_clears_the_text_floor(self):
        block = CSS[CSS.index(".log-empty {"):]
        block = block[:block.index("}")]
        self.assertIn("font-size: 0.78rem;", block)


if __name__ == "__main__":
    unittest.main()
