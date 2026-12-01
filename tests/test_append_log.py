"""append_log is the one flight-log append adapter (ADR-553)."""

from __future__ import annotations

import unittest

from voidfarer.logbook import LOG_LIMIT, append_log


class TestAppendLog(unittest.TestCase):
    def test_appends_in_order(self):
        self.assertEqual(
            append_log(("a", "b"), "c"),
            ("a", "b", "c"),
        )

    def test_accepts_several_lines_at_once(self):
        self.assertEqual(
            append_log(("a",), "b", "c", "d"),
            ("a", "b", "c", "d"),
        )

    def test_keeps_the_newest_lines_at_the_limit(self):
        old = tuple(f"line {index}" for index in range(LOG_LIMIT + 5))
        result = append_log(old, "newest")
        self.assertEqual(len(result), LOG_LIMIT)
        self.assertEqual(result[-1], "newest")
        self.assertEqual(result[0], f"line {len(old) + 1 - LOG_LIMIT}")

    def test_matches_the_legacy_inline_idiom(self):
        for size in (0, 1, 18, 19, 20, 40):
            entries = tuple(f"e{index}" for index in range(size))
            legacy = tuple(list(entries[-19:]) + ["new"])[-LOG_LIMIT:]
            self.assertEqual(append_log(entries, "new"), legacy, size)

    def test_an_empty_log_starts_with_the_new_line(self):
        self.assertEqual(append_log((), "first"), ("first",))


if __name__ == "__main__":
    unittest.main()
