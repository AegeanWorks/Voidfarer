import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from voidfarer.cli import cmd_fitting, cmd_intel
from voidfarer.engine import SimulationEngine
from voidfarer.storage import StorageManager


class SurfacePluralAliasTest(unittest.TestCase):
    def test_plural_category_words_work(self):
        with tempfile.TemporaryDirectory() as workdir:
            storage = StorageManager(Path(workdir) / "save")
            engine = SimulationEngine(seed=42)
            cases = (
                (cmd_intel, ["intel", "wars"], "WARS"),
                (cmd_fitting, ["fitting", "hulls"], "CHASSIS"),
            )
            for command, parts, expected in cases:
                buffer = io.StringIO()
                with redirect_stdout(buffer):
                    code = command(engine, storage, parts)
                self.assertEqual(code, 0, parts)
                self.assertIn(expected, buffer.getvalue().upper())

    def test_an_unknown_word_still_refuses(self):
        with tempfile.TemporaryDirectory() as workdir:
            storage = StorageManager(Path(workdir) / "save")
            engine = SimulationEngine(seed=42)
            buffer = io.StringIO()
            with redirect_stdout(buffer):
                code = cmd_intel(engine, storage, ["intel", "nonsense"])
            self.assertEqual(code, 1)
            self.assertIn("Use status", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
