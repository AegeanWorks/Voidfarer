"""Every alias a CLI surface handler accepts must also pass its argparse choices (ADR-477)."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

CLI = Path(__file__).resolve().parents[1] / "voidfarer" / "cli.py"
SOURCE = CLI.read_text(encoding="utf-8")


def parser_choices(surface: str) -> set[str]:
    start = SOURCE.index(f'subparsers.add_parser("{surface}"')
    window = SOURCE[start:start + 900]
    match = re.search(r"choices=\[(.*?)\]", window, re.S)
    if not match:
        raise AssertionError(f"no choices block found for {surface}")
    return set(re.findall(r'"([a-z_-]+)"', match.group(1)))


def handler_aliases(function: str) -> set[str]:
    start = SOURCE.index(f"def {function}(")
    match = re.search(r"\ndef [a-z_]+\(", SOURCE[start + 10:])
    end = start + 10 + (match.start() if match else len(SOURCE) - start - 10)
    body = SOURCE[start:end]
    aliases: set[str] = set()
    for group in re.findall(r"sub (?:in|==) (\([^)]*\))", body):
        aliases.update(re.findall(r'"([a-z_-]+)"', group))
    aliases.update(re.findall(r'sub == "([a-z_-]+)"', body))
    return aliases


class CliAliasCoverageTest(unittest.TestCase):
    def test_fleet_aliases_are_accepted_by_argparse(self):
        rejected = handler_aliases("cmd_fleet") - parser_choices("fleet")
        self.assertEqual(rejected, set(), "fleet aliases argparse refuses; extend its choices")

    def test_crew_aliases_are_accepted_by_argparse(self):
        rejected = handler_aliases("cmd_crew") - parser_choices("crew")
        self.assertEqual(rejected, set(), "crew aliases argparse refuses; extend its choices")

    def test_the_documented_alias_examples_are_accepted(self):
        self.assertIn("roster", parser_choices("crew"))
        self.assertIn("report", parser_choices("crew"))
        self.assertIn("escorts", parser_choices("fleet"))
        self.assertIn("manager", parser_choices("fleet"))
        self.assertIn("report", parser_choices("fleet"))


if __name__ == "__main__":
    unittest.main()
