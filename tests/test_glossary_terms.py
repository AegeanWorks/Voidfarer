"""High-frequency terms carry focusable dotted-underline glosses (fun F7 / ADR-571)."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

STATIC = Path(__file__).resolve().parent.parent / "voidfarer" / "static"
JS = (STATIC / "app.js").read_text(encoding="utf-8")
HTML = (STATIC / "index.html").read_text(encoding="utf-8")
CSS = (STATIC / "style.css").read_text(encoding="utf-8").replace("\r\n", "\n")

TERMS = (
    "STREAK", "MASTERY", "RUNWAY", "HULL WEAR", "RESONANCE",
    "CUSTOMS RISK", "SALVAGE", "PATROL",
)


class TestGlossaryGlosses(unittest.TestCase):
    def test_every_high_frequency_term_has_a_one_sentence_definition(self) -> None:
        block = JS[JS.index("const GLOSSARY = {"):]
        block = block[:block.index("};") + 2]
        for term in TERMS:
            self.assertIn(f'"{term}":', block, term)
        for match in re.finditer(r'"[A-Z ]+": "([^"]+)"', block):
            definition = match.group(1)
            self.assertGreaterEqual(len(definition), 50, definition)

    def test_the_helper_builds_a_focusable_gloss(self) -> None:
        block = JS[JS.index("glossaryTerm(name) {"):]
        block = block[:block.index("\n    }\n") + 6]
        self.assertIn('class="glossary-term"', block)
        self.assertIn('tabindex="0"', block)
        self.assertIn("title=", block)

    def test_rendered_terms_use_the_helper(self) -> None:
        for term in ("RUNWAY", "RESONANCE", "CUSTOMS RISK", "PATROL"):
            self.assertIn(f'this.glossaryTerm("{term}")', JS, term)

    def test_the_static_chips_are_glossed(self) -> None:
        for term in ("STREAK", "MASTERY"):
            self.assertRegex(
                HTML,
                rf'<span class="glossary-term" tabindex="0" title="[^"]+">{term}</span>',
                term,
            )

    def test_the_gloss_style_is_dotted_and_focus_visible(self) -> None:
        block = CSS[CSS.index(".glossary-term {"):]
        block = block[:block.index("}")]
        self.assertIn("dotted", block)
        self.assertIn("cursor: help", block)
        focus = CSS[CSS.index(".glossary-term:focus-visible {"):]
        focus = focus[:focus.index("}")]
        self.assertIn("outline", focus)


if __name__ == "__main__":
    unittest.main()
