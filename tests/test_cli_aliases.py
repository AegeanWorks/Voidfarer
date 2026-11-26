"""Every alias a CLI surface handler accepts must also pass its argparse choices (ADR-477)."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

CLI = Path(__file__).resolve().parents[1] / "voidfarer" / "cli.py"
SOURCE = CLI.read_text(encoding="utf-8")

# surface -> handler function (the pairs whose parsers restrict the action with choices=)
SURFACES = {
    "fleet": "cmd_fleet",
    "crew": "cmd_crew",
    "surface": "cmd_surface",
    "void": "cmd_void",
    "saves": "cmd_saves",
    "ai": "cmd_ai",
}


def parser_choices(surface: str) -> set[str]:
    start = SOURCE.index(f'subparsers.add_parser("{surface}"')
    window = SOURCE[start:start + 1200]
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
    for group in re.findall(r"(?:sub|action) (?:in|==) (\([^)]*\))", body):
        aliases.update(re.findall(r'"([a-z_-]+)"', group))
    aliases.update(re.findall(r'(?:sub|action) == "([a-z_-]+)"', body))
    return aliases


class CliAliasCoverageTest(unittest.TestCase):
    def test_every_surface_accepts_the_aliases_its_handler_implements(self):
        for surface, function in SURFACES.items():
            with self.subTest(surface=surface):
                rejected = handler_aliases(function) - parser_choices(surface)
                self.assertEqual(rejected, set(),
                                 f"{surface} aliases argparse refuses; extend its choices")

    def test_the_documented_alias_examples_are_accepted(self):
        for surface, alias in (
            ("crew", "roster"), ("crew", "report"),
            ("fleet", "escorts"), ("fleet", "manager"), ("fleet", "report"),
            ("surface", "status"), ("surface", "ops"), ("surface", "run"),
            ("void", "map"), ("void", "chart"), ("void", "enter"),
            ("saves", "new"), ("saves", "newgame"),
            ("fleet", "drones"), ("fleet", "mercenaries"), ("fleet", "alliances"),
            ("ai", "diplomacy"), ("ai", "alliances"),
        ):
            with self.subTest(surface=surface, alias=alias):
                self.assertIn(alias, parser_choices(surface))


if __name__ == "__main__":
    unittest.main()
