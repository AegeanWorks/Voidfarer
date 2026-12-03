"""The status dossier border must be straight for every commander and ship (ADR-578)."""

from __future__ import annotations

import io
import re
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from voidfarer import cli
from voidfarer.engine import SimulationEngine
from voidfarer.models import CrewMember
from voidfarer.storage import StorageManager

ANSI = re.compile(r"\x1b\[[0-9;]*m")
BOX_CHARS = ("╔", "╠", "╚")


def _render(engine: SimulationEngine) -> list[str]:
    with tempfile.TemporaryDirectory() as temp:
        save = str(Path(temp) / "save")
        StorageManager(Path(temp) / "save").save(engine.state)
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            cli.main(["--save-path", save, "status"])
        return ANSI.sub("", buffer.getvalue()).splitlines()


def _engine(**ship_fields) -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    engine.state = engine._clone_state(ship=engine._clone_ship(**ship_fields))
    return engine


def _geometry(lines: list[str]) -> tuple[set[int], list[tuple[int, int, str]]]:
    rules = {
        len(line.strip())
        for line in lines
        if line.strip().startswith(BOX_CHARS)
    }
    rows = [
        (number, len(line.rstrip()), line.rstrip())
        for number, line in enumerate(lines, 1)
        if line.rstrip().startswith("║")
    ]
    return rules, rows


class TestStatusCardAlignment(unittest.TestCase):
    def test_every_rule_shares_one_width(self) -> None:
        rules, _ = _geometry(_render(_engine()))
        self.assertEqual(len(rules), 1, f"rules disagree: {sorted(rules)}")

    def test_every_row_matches_the_rule_width(self) -> None:
        rules, rows = _geometry(_render(_engine()))
        width = rules.pop()
        broken = [(n, w, text[:90]) for n, w, text in rows if w != width]
        self.assertFalse(broken, f"misaligned rows: {broken}")

    def test_long_identity_still_fits(self) -> None:
        engine = _engine(
            commander_name="Alexandria-Cassandra Vex",
            callsign="VF-IMPECCABLE-CALLSIGN",
            ship_class="Heavy Battlecruiser",
        )
        rules, rows = _geometry(_render(engine))
        self.assertEqual(rules, {71})
        self.assertTrue(all(width == 71 for _n, width, _t in rows))

    def test_maximum_wear_does_not_break_the_box(self) -> None:
        engine = _engine(wear=100.0)
        rules, rows = _geometry(_render(engine))
        self.assertEqual(rules, {71})
        self.assertTrue(all(width == 71 for _n, width, _t in rows))

    def test_the_default_identity_is_not_truncated(self) -> None:
        # Fixed padding used to push "Corvette Scout" past the border and ellipsize it.
        lines = _render(_engine())
        identity = next(l for l in lines if "Commander:" in l)
        self.assertIn("Corvette Scout", identity)
        self.assertNotIn("…", identity)

    def test_the_row_helper_truncates_with_an_ellipsis(self) -> None:
        from voidfarer.cli import _box_row, _visible_len

        row = _box_row("X" * 200)
        self.assertEqual(_visible_len(row), len(row))
        self.assertEqual(len(row), 71)
        self.assertIn("…", row)

    def test_styled_rows_measure_by_visible_text(self) -> None:
        from voidfarer.cli import _box_row, _visible_len

        styled = f"\x1b[1mAB\x1b[0m"
        row = _box_row(styled)
        self.assertEqual(_visible_len(row), 71)


if __name__ == "__main__":
    unittest.main()
