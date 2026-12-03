"""Flight-log windowing: galactic news must outlive routine AI-trade chatter."""

import unittest

from voidfarer.engine import SimulationEngine
from voidfarer.logbook import (
    LOG_LIMIT,
    collapse_duplicates,
    is_notable,
    summarize_trades,
    trim_log,
)
from voidfarer.models import GameEvent


TRADE = "AI TRADE: Captain Vega moved 4x fuel_cells to pulsar_psr."
WAR = "WAR: Sol Coalition captured Lyra from Void Corsairs; 1,200 civilians displaced."
PEACE = "PEACE: Sol Coalition and Void Corsairs sign a treaty; status quo restored."
DECLARED = "WAR DECLARED: Sol Coalition (Halden) moves against Void Corsairs."
ELIMINATED = "FACTION ELIMINATED: Iron Meridian has no remaining territory."


class CollapseDuplicatesTest(unittest.TestCase):
    """Adjacent identical lines are noise, never information (ADR-573)."""

    def test_adjacent_identical_lines_collapse_to_one(self):
        lines = [TRADE, TRADE, TRADE, "MONTH END: payroll cleared."]
        self.assertEqual(
            collapse_duplicates(lines),
            [TRADE, "MONTH END: payroll cleared."],
        )

    def test_non_adjacent_repeats_survive(self):
        lines = [TRADE, "MARKET: shock at lyra.", TRADE]
        self.assertEqual(collapse_duplicates(lines), lines)

    def test_trim_log_drops_the_duplicate_streak(self):
        lines = [TRADE] * 12 + [TRADE and "MARKET STABILIZED: prices normalized."]
        trimmed = trim_log(lines)
        self.assertEqual(trimmed.count(TRADE), 1)

    def test_notable_lines_are_never_collapsed_away(self):
        lines = [WAR] * 3
        self.assertEqual(collapse_duplicates(lines), [WAR])

    def test_a_sixty_tick_style_log_keeps_variety(self):
        # The observed flood was a run of identical summaries; each run collapses to
        # one, and the kept log never shows the same line twice in a row.
        ticks = []
        for index in range(10):
            ticks.extend([TRADE] * 3)
            ticks.append(f"MARKET STABILIZED: cycle {index} normalized.")
        trimmed = trim_log(ticks)
        self.assertEqual(trimmed.count(TRADE), 10)
        for left, right in zip(trimmed, trimmed[1:]):
            self.assertNotEqual(left, right)
        self.assertTrue(any(line.startswith("MARKET STABILIZED") for line in trimmed))


class SummarizeTradesTest(unittest.TestCase):
    def test_two_captain_lines_become_one_summary(self):
        lines = [
            "AI TRADE: Captain Vega moved 4x fuel_cells to pulsar_psr.",
            "AI TRADE: Nyx the Broker moved 2x titanium to lyra.",
        ]
        self.assertEqual(
            summarize_trades(lines),
            ["AI TRADE: 2 runs moved 6 crates (Captain Vega, Nyx the Broker)."],
        )

    def test_summary_keeps_the_position_of_the_first_trade_line(self):
        lines = ["MARKET: shock", TRADE, "MONTH END: payroll"]
        out = summarize_trades(lines)
        self.assertEqual(len(out), 3)
        self.assertEqual(out[0], "MARKET: shock")
        self.assertTrue(out[1].startswith("AI TRADE: 1 run moved 4 crate"))
        self.assertEqual(out[2], "MONTH END: payroll")

    def test_lines_that_are_not_trades_pass_through(self):
        self.assertEqual(summarize_trades([WAR]), [WAR])


class WarNewsPrefixTest(unittest.TestCase):
    def test_war_attrition_and_war_ended_are_notable(self):
        self.assertTrue(is_notable("WAR ATTRITION: the frontier burns"))
        self.assertTrue(is_notable("WAR ENDED: a treaty is signed"))


class WarNewsTrimTest(unittest.TestCase):
    def test_war_attrition_and_war_ended_survive_a_busy_tick(self):
        news = ["WAR ATTRITION: the frontier burns", "WAR ENDED: a treaty is signed"]
        lines = [TRADE] * 40 + news
        kept = trim_log(lines)
        for line in news:
            self.assertIn(line, kept)


class NotableNewsTest(unittest.TestCase):
    def test_war_news_is_notable(self):
        for line in (WAR, PEACE, DECLARED, ELIMINATED):
            self.assertTrue(is_notable(line), line)

    def test_routine_chatter_is_not_notable(self):
        for line in (TRADE, "MONTH END: crew payroll runs 65 cr/month.",
                     "AI TRADE: 2 runs moved 6 crates (Vega, Nyx)."):
            self.assertFalse(is_notable(line), line)

    def test_trade_spam_cannot_evict_a_capture(self):
        spam = [f"AI TRADE: Captain Vega moved 4x fuel_cells to lyra_{i}." for i in range(40)]
        lines = [WAR] + spam
        kept = trim_log(lines)
        self.assertEqual(len(kept), LOG_LIMIT)
        self.assertIn(WAR, kept)

    def test_the_newest_half_of_the_log_always_survives(self):
        lines = [f"WAR: front {index} collapsed." for index in range(30)] + [
            f"local {index}" for index in range(10)
        ]
        kept = trim_log(lines)
        self.assertEqual(len(kept), LOG_LIMIT)
        self.assertEqual(kept[-5:], lines[-5:])

    def test_older_news_is_not_promoted_past_newer_news(self):
        older_news = [f"WAR: front {index} collapsed." for index in range(15)]
        lines = older_news + [
            f"AI TRADE: Captain Vega moved 4x fuel_cells to lyra_{index}."
            for index in range(30)
        ]
        kept = trim_log(lines)
        self.assertEqual(len(kept), LOG_LIMIT)
        self.assertIn(older_news[-1], kept)
        self.assertNotIn(older_news[0], kept, "the oldest headline should yield to newer ones")

    def test_trim_keeps_the_newest_lines_when_nothing_is_notable(self):
        lines = [f"line {index}" for index in range(30)]
        kept = trim_log(lines)
        self.assertEqual(kept, lines[-LOG_LIMIT:])

    def test_short_logs_are_untouched(self):
        pristine = [WAR, TRADE]
        self.assertEqual(trim_log(pristine), pristine)


class WarNewsEventsTest(unittest.TestCase):
    def test_capture_becomes_one_notification(self):
        events = SimulationEngine.war_news_events([WAR, PEACE], 120, [])
        self.assertEqual([event.kind for event in events], ["war"])
        self.assertEqual([event.title for event in events], ["System Captured"])
        self.assertEqual(events[0].message, WAR)
        self.assertFalse(events[0].dismissed)

    def test_declarations_stay_in_the_log_only(self):
        self.assertEqual(SimulationEngine.war_news_events([DECLARED], 7, []), [])

    def test_at_most_one_event_per_tick(self):
        lines = [WAR, PEACE, ELIMINATED]
        self.assertEqual(len(SimulationEngine.war_news_events(lines, 9, [])), 1)

    def test_headlines_keep_a_cooldown_between_them(self):
        recent = [GameEvent(id="evt_10_1", kind="war", title="System Captured",
                            message="WAR: old news", tick=10, dismissed=False)]
        self.assertEqual(SimulationEngine.war_news_events([WAR], 20, recent), [],
                         "a second headline inside the cooldown is log-only")
        self.assertEqual(len(SimulationEngine.war_news_events([WAR], 22, recent)), 1,
                         "the next window may headline again")

    def test_an_undismissed_duplicate_is_not_repeated(self):
        existing = [GameEvent(id="evt_1_1", kind="war", title="System Captured",
                              message=WAR, tick=1, dismissed=False)]
        self.assertEqual(SimulationEngine.war_news_events([WAR], 2, existing), [])

    def test_a_dismissed_event_may_be_announced_again(self):
        existing = [GameEvent(id="evt_1_1", kind="war", title="System Captured",
                              message=WAR, tick=1, dismissed=True)]
        self.assertEqual(len(SimulationEngine.war_news_events([WAR], 2, existing)), 1)


class WarReachesThePlayerTest(unittest.TestCase):
    def test_a_simulated_campaign_shows_a_war_headline_to_the_player(self):
        engine = SimulationEngine(seed=42)
        war_events = []
        for _ in range(1200):
            engine.tick(1)
            war_events = [event for event in engine.state.events if event.kind == "war"]
            if war_events:
                break
        self.assertTrue(war_events, "no capture, treaty or elimination reached the cockpit")
        self.assertTrue(any(event.title in ("System Captured", "Peace Treaty Signed",
                                            "Faction Eliminated") for event in war_events))

    def test_trade_chatter_is_summarized_once_per_tick(self):
        engine = SimulationEngine(seed=42)
        engine.tick(1)
        log = list(engine.state.ship.flight_log)
        trade_lines = [line for line in log if line.startswith("AI TRADE:")]
        for line in trade_lines:
            self.assertIn("run", line)
            # The raw per-captain form is "moved 4x fuel_cells to ...".
            self.assertNotRegex(line, r"moved \d+x ")

    def test_log_never_exceeds_its_limit(self):
        engine = SimulationEngine(seed=42)
        for _ in range(40):
            engine.tick(1)
            self.assertLessEqual(len(engine.state.ship.flight_log), LOG_LIMIT)


if __name__ == "__main__":
    unittest.main()
