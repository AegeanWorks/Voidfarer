"""The Commerce quote reports what a sale actually pays (ADR-282, ADR-464)."""

from __future__ import annotations

import io
import re
import unittest
from contextlib import redirect_stdout
from dataclasses import replace

from voidfarer.cli import cmd_market

from voidfarer.economy import TRADE_SALE_MARGIN_CAP
from voidfarer.engine import SimulationEngine
from voidfarer.factions import get_corporation


def _docked_engine(cargo: dict) -> SimulationEngine:
    engine = SimulationEngine(seed=42)
    engine.orbit("sol_body_1")
    engine.state = engine._clone_state(ship=engine._clone_ship(credits=5000, cargo=dict(cargo), cargo_cost={}))
    return engine


def _maxed_specialty_engine():
    """A maxed Trade skill at the dominant corporation's specialty commodity."""
    engine = SimulationEngine(seed=42)
    engine.orbit("sol_body_1")
    corp = get_corporation(engine.current_system.dominant_corp)
    character = replace(
        engine.state.character,
        skills={**engine.state.character.skills, "trade": 10},
    )
    engine.state = engine._clone_state(
        character=character,
        ship=engine._clone_ship(
            credits=5000, cargo={corp.specialty_commodity: 1}, cargo_cost={}
        ),
    )
    return engine, corp.specialty_commodity


class SellPriceNetTests(unittest.TestCase):
    def test_net_price_matches_a_one_unit_sale_for_every_commodity(self) -> None:
        probe = _docked_engine({})
        quotes = probe.get_status_snapshot()["market_quotes"]
        self.assertGreater(len(quotes), 5)
        for quote in quotes:
            cid = quote["commodity_id"]
            self.assertIn("sell_price_net", quote)
            engine = _docked_engine({cid: 1})
            before = engine.state.ship.credits
            ok, msg = engine.trade(cid, 1, is_buy=False)
            self.assertTrue(ok, msg)
            self.assertEqual(engine.state.ship.credits - before, quote["sell_price_net"], cid)

    def test_cli_market_prints_the_net_price(self) -> None:
        engine = _docked_engine({})
        quotes = {q["name"]: q for q in engine.get_status_snapshot()["market_quotes"]}
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            self.assertEqual(cmd_market(engine), 0)
        text = re.sub("\x1b\\[[0-9;]*m", "", buffer.getvalue())
        checked = 0
        for name, quote in quotes.items():
            match = re.search(rf"^{re.escape(name)}\s+(\d+) cr\s+(\d+) cr", text, re.M)
            if match:
                self.assertEqual(int(match.group(2)), quote["sell_price_net"], name)
                checked += 1
        self.assertGreater(checked, 5)


class TradeMarginCapTests(unittest.TestCase):
    """A maxed margin and a corporate specialty cannot stack past the cap (ADR-464)."""

    def test_the_fixture_really_exceeds_the_cap(self) -> None:
        engine, cid = _maxed_specialty_engine()
        margin_mult, corp_mult = engine._sale_multipliers(cid)
        self.assertGreater(margin_mult * corp_mult, TRADE_SALE_MARGIN_CAP,
                           "the fixture must exercise the cap, not a normal sale")

    def test_the_snapshot_net_price_is_capped(self) -> None:
        engine, cid = _maxed_specialty_engine()
        quote = next(q for q in engine.get_status_snapshot()["market_quotes"]
                     if q["commodity_id"] == cid)
        self.assertEqual(
            quote["sell_price_net"],
            int(quote["sell_price"] * TRADE_SALE_MARGIN_CAP),
        )

    def test_a_capped_sale_pays_the_displayed_net(self) -> None:
        engine, cid = _maxed_specialty_engine()
        quote = next(q for q in engine.get_status_snapshot()["market_quotes"]
                     if q["commodity_id"] == cid)
        before = engine.state.ship.credits
        ok, msg = engine.trade(cid, 1, is_buy=False)
        self.assertTrue(ok, msg)
        self.assertEqual(engine.state.ship.credits - before, quote["sell_price_net"])

    def test_a_depot_sale_obeys_the_cap(self) -> None:
        engine, cid = _maxed_specialty_engine()
        engine.state = engine._clone_state(
            ship=engine._clone_ship(cargo={cid: 5}, cargo_cost={})
        )
        quote = next(q for q in engine.get_status_snapshot()["market_quotes"]
                     if q["commodity_id"] == cid)
        ok, msg = engine.deposit_cargo(cid, 3)
        self.assertTrue(ok, msg)
        before = engine.state.ship.credits
        ok, msg = engine.sell_from_depot(cid, 1)
        self.assertTrue(ok, msg)
        self.assertLessEqual(
            engine.state.ship.credits - before,
            int(quote["sell_price"] * TRADE_SALE_MARGIN_CAP),
        )


if __name__ == "__main__":
    unittest.main()
