"""A boot-time recovery must tell the player, not silently start a new game (ADR-579).

`saves load` already prints RECOVERED/quarantined, but the automatic load every CLI
command performs printed nothing: a corrupt primary was quarantined and the run
continued on a fresh commander or a backup with no explanation.
"""

from __future__ import annotations

import io
import re
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path

from voidfarer import cli
from voidfarer.engine import SimulationEngine
from voidfarer.storage import StorageManager

ANSI = re.compile(r"\x1b\[[0-9;]*m")


def _run(save: str, *argv: str) -> tuple[int, str]:
    buffer, errors = io.StringIO(), io.StringIO()
    try:
        with redirect_stdout(buffer), redirect_stderr(errors):
            code = cli.main(["--save-path", save] + list(argv))
    except SystemExit as exc:
        code = exc.code
    return code, ANSI.sub("", buffer.getvalue() + errors.getvalue())


class TestBootRecoveryWarning(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)

    def _seed(self, slot_dir: Path) -> str:
        storage = StorageManager(slot_dir)
        storage.save(SimulationEngine(seed=42).state)
        return (slot_dir / "voidfarer_save.json").read_text(encoding="utf-8")

    def test_a_corrupt_primary_without_backup_warns_at_boot(self) -> None:
        folder = self.base / "corrupt"
        folder.mkdir()
        (folder / "voidfarer_save.json").write_text("{ INVALID", encoding="utf-8")
        code, out = _run(str(folder), "status")
        self.assertEqual(code, 0)
        self.assertIn("SAVE RECOVERY", out)
        self.assertIn("quarantined", out)
        self.assertIn("fresh commander", out)
        self.assertIn("Why:", out)
        self.assertIn("Fix:", out)

    def test_a_backup_recovery_warns_and_names_the_backup(self) -> None:
        folder = self.base / "backup"
        folder.mkdir()
        self._seed(folder)
        storage = StorageManager(folder)
        storage.save(storage.load())
        (folder / "voidfarer_save.json").write_text("{ INVALID", encoding="utf-8")
        code, out = _run(str(folder), "status")
        self.assertEqual(code, 0)
        self.assertIn("SAVE RECOVERY", out)
        self.assertIn("backup", out.lower())

    def test_a_missing_primary_recovery_is_not_called_corrupt(self) -> None:
        folder = self.base / "absent"
        folder.mkdir()
        self._seed(folder)
        storage = StorageManager(folder)
        storage.save(storage.load())
        (folder / "voidfarer_save.json").unlink()
        code, out = _run(str(folder), "saves", "load")
        self.assertEqual(code, 0)
        self.assertIn("RECOVERED", out)
        self.assertIn("primary save was missing", out)
        self.assertNotIn("corrupt", out)
        self.assertNotIn("quarantined as None", out)

    def test_a_healthy_save_prints_no_warning(self) -> None:
        folder = self.base / "healthy"
        folder.mkdir()
        self._seed(folder)
        code, out = _run(str(folder), "status")
        self.assertEqual(code, 0)
        self.assertNotIn("SAVE RECOVERY", out)

    def test_a_first_run_prints_no_warning(self) -> None:
        folder = self.base / "fresh"
        folder.mkdir()
        code, out = _run(str(folder), "status")
        self.assertEqual(code, 0)
        self.assertNotIn("SAVE RECOVERY", out)


if __name__ == "__main__":
    unittest.main()
