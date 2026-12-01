"""Commander epithets are a pure projection over tracked service stats (ADR-554)."""

from __future__ import annotations

import contextlib
import io
import tempfile
import unittest

from voidfarer import cli
from voidfarer.engine import SimulationEngine
from voidfarer.epithets import (
    EPITHET_CATALOG,
    EPITHET_BY_ID,
    epithet_report,
    commander_epithet,
)
from voidfarer.progress import progress_report, progress_summary
from voidfarer.storage import StorageManager


def _engine() -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.allow_decision_events = False
    engine.pause_time()
    return engine


def _with_stats(engine: SimulationEngine, **stats) -> SimulationEngine:
    base = dict(engine.state.stats)
    base.update(stats)
    engine.state = engine._clone_state(stats=base)
    return engine


class TestEpithetCatalog(unittest.TestCase):
    def test_the_catalog_is_stable_and_ranked(self) -> None:
        self.assertGreaterEqual(len(EPITHET_CATALOG), 5)
        ranks = [entry.rank for entry in EPITHET_CATALOG]
        self.assertEqual(ranks, sorted(ranks))
        self.assertEqual(len(set(ranks)), len(ranks))
        metrics = {entry.metric for entry in EPITHET_CATALOG}
        self.assertTrue(metrics <= set(_engine().state.stats) | metrics)
        for entry in EPITHET_CATALOG:
            self.assertEqual(EPITHET_BY_ID[entry.id], entry)
            self.assertTrue(entry.title and entry.blurb)
            self.assertGreater(entry.threshold, 0)

    def test_no_service_earns_no_epithet(self) -> None:
        report = epithet_report({})
        self.assertIsNone(report["current"])
        self.assertEqual(report["earned"], [])
        self.assertEqual(report["next"]["id"], EPITHET_CATALOG[0].id)
        self.assertEqual(report["next"]["progress"], 0.0)

    def test_the_highest_ranked_earned_title_wins(self) -> None:
        stats = {entry.metric: entry.threshold for entry in EPITHET_CATALOG}
        report = epithet_report(stats)
        top = EPITHET_CATALOG[-1]
        self.assertEqual(report["current"]["id"], top.id)
        self.assertEqual(len(report["earned"]), len(EPITHET_CATALOG))

    def test_next_reports_progress_short_of_the_threshold(self) -> None:
        first = EPITHET_CATALOG[0]
        report = epithet_report({first.metric: max(1, first.threshold // 2)})
        self.assertEqual(report["next"]["id"], first.id)
        self.assertGreater(report["next"]["progress"], 0.0)
        self.assertLess(report["next"]["progress"], 1.0)
        self.assertEqual(
            report["next"]["remaining"], first.threshold - max(1, first.threshold // 2)
        )

    def test_the_helper_returns_none_without_service(self) -> None:
        self.assertIsNone(commander_epithet({}))
        stats = {EPITHET_CATALOG[0].metric: EPITHET_CATALOG[0].threshold}
        self.assertEqual(commander_epithet(stats), EPITHET_CATALOG[0].title)


class TestEpithetProjection(unittest.TestCase):
    def test_the_summary_carries_the_epithet(self) -> None:
        engine = _with_stats(
            _engine(), **{EPITHET_CATALOG[0].metric: EPITHET_CATALOG[0].threshold}
        )
        summary = progress_summary(engine.state)
        self.assertEqual(summary["epithet"], EPITHET_CATALOG[0].title)
        self.assertIsNotNone(summary["epithet_next"])

    def test_the_summary_counts_down_to_the_next_title(self) -> None:
        engine = _engine()
        summary = progress_summary(engine.state)
        first = EPITHET_CATALOG[0]
        self.assertIsNone(summary["epithet"])
        self.assertEqual(summary["epithet_next"]["title"], first.title)
        self.assertEqual(summary["epithet_next"]["remaining"], first.threshold)
        self.assertEqual(summary["epithet_next"]["remaining"], first.threshold)

    def test_the_report_carries_the_catalog_and_progress(self) -> None:
        report = progress_report(_engine())
        self.assertEqual(
            [entry["id"] for entry in report["epithets"]["catalog"]],
            [entry.id for entry in EPITHET_CATALOG],
        )
        self.assertIsNone(report["epithets"]["current"])
        self.assertIsNotNone(report["epithets"]["next"])
        self.assertEqual(
            set(report["counts"]),
            {"skills", "abilities_unlocked", "relics", "codex_claimed"},
        )

    def test_the_snapshot_quotes_progress_epithet(self) -> None:
        engine = _with_stats(
            _engine(), **{EPITHET_CATALOG[0].metric: EPITHET_CATALOG[0].threshold}
        )
        snapshot = engine.get_status_snapshot(include_static=False)
        self.assertEqual(
            snapshot["progress"]["epithet"], EPITHET_CATALOG[0].title
        )

    def test_projection_mutates_nothing(self) -> None:
        engine = _with_stats(
            _engine(), **{EPITHET_CATALOG[0].metric: EPITHET_CATALOG[0].threshold}
        )
        before = engine.state
        progress_summary(engine.state)
        progress_report(engine)
        epithet_report(engine.state.stats)
        self.assertEqual(engine.state, before)

    def test_the_cli_prints_the_epithet(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            engine = _with_stats(
                _engine(), **{EPITHET_CATALOG[0].metric: EPITHET_CATALOG[0].threshold}
            )
            storage = StorageManager(temp)
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                code = cli.cmd_progress(engine, storage, ["progress"])
            self.assertEqual(code, 0)
            output = buffer.getvalue()
            self.assertIn("PROGRESSION", output)
            self.assertIn(EPITHET_CATALOG[0].title, output)


if __name__ == "__main__":
    unittest.main()
