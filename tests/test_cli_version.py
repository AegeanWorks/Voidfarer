"""`--version` must be a supported flag (ADR-580).

The version string was defined and printed in the banner, but no flag exposed it:
`voidfarer --version` fell through to argparse and exited 2 with "unrecognized
arguments", which reads as a broken install to anyone checking a release.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

from voidfarer import __version__

ANSI = re.compile("\x1b\\[[0-9;]*m")


class TestVersionFlag(unittest.TestCase):
    def test_main_returns_zero_for_the_version_flag(self) -> None:
        import contextlib
        import io

        from voidfarer import cli

        out = io.StringIO()
        # argparse's version action prints and raises SystemExit(0); main converts
        # that to a zero return so callers see success.
        with contextlib.redirect_stdout(out):
            try:
                code = cli.main(["--version"])
            except SystemExit as exc:
                code = exc.code
        self.assertEqual(code, 0)
        self.assertIn(__version__, ANSI.sub("", out.getvalue()))

    def test_the_version_is_semantic(self) -> None:
        self.assertRegex(__version__, r"^\d+\.\d+\.\d+$")

    def test_help_mentions_the_flag(self) -> None:
        import contextlib
        import io

        from voidfarer import cli

        out = io.StringIO()
        with contextlib.redirect_stdout(out), self.assertRaises(SystemExit):
            cli.main(["--help"])
        self.assertIn("--version", ANSI.sub("", out.getvalue()))


if __name__ == "__main__":
    unittest.main()
