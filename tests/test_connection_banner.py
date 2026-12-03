"""A dead telemetry link must be announced in the cockpit (ADR-581).

Poll failures used to reach only the browser console, so a stopped server froze the
cockpit with no player-facing signal. The app now counts consecutive failures, shows
a LINK LOST banner from the second one, and clears it with a restore log line when
telemetry returns.
"""

from __future__ import annotations

import unittest
from pathlib import Path

STATIC = Path(__file__).resolve().parent.parent / "voidfarer" / "static"


def _read(name: str) -> str:
    return "\n".join((STATIC / name).read_text(encoding="utf-8").splitlines())


HTML = _read("index.html")
JS = _read("app.js")
CSS = _read("style.css")


class TestConnectionBanner(unittest.TestCase):
    def test_the_banner_exists_and_starts_hidden(self) -> None:
        self.assertIn('id="connectionBanner"', HTML)
        self.assertIn('data-testid="connection-banner"', HTML)
        self.assertIn('role="alert"', HTML)
        tail = HTML[HTML.index('id="connectionBanner"'):][:140]
        self.assertIn("hidden", tail, "the banner must ship hidden")

    def test_poll_failures_are_counted_and_announced(self) -> None:
        block = JS[JS.index("async refreshState("):]
        block = block[:block.index("\n    }\n") + 6]
        self.assertIn("this.pollFailures", block)
        self.assertIn(">= 2", block)
        self.assertIn("setConnectionState(false", block)

    def test_a_successful_poll_clears_the_banner_and_logs(self) -> None:
        block = JS[JS.index("async refreshState("):]
        block = block[:block.index("\n    }\n") + 6]
        self.assertIn("this.pollFailures = 0", block)
        self.assertIn("setConnectionState(true", block)
        self.assertIn("Telemetry link restored", block)

    def test_the_banner_names_the_failure_and_the_fix(self) -> None:
        block = JS[JS.index("setConnectionState(online"):]
        block = block[:block.index("\n    }\n") + 6]
        self.assertIn("LINK LOST", block)
        self.assertIn("Retrying automatically", block)
        self.assertIn("restart", block)

    def test_the_banner_clears_the_text_floor_and_hides_when_online(self) -> None:
        block = CSS[CSS.index(".connection-banner {"):]
        block = block[:block.index("}")]
        self.assertIn("font-size: 0.78rem;", block)
        hidden = CSS[CSS.index(".connection-banner[hidden] {"):]
        hidden = hidden[:hidden.index("}")]
        self.assertIn("display: none", hidden)

    def test_the_state_flags_start_clean(self) -> None:
        self.assertIn("this.pollFailures = 0;", JS)
        self.assertIn("this.serverOffline = false;", JS)


if __name__ == "__main__":
    unittest.main()
