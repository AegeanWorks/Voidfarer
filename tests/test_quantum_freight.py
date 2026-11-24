"""The post-story captain runs automated quantum freight (ADR-429)."""

from __future__ import annotations

import unittest

from voidfarer.agent_play import AiCaptain, ApiClient
from voidfarer.codex import CODEX_ENTRIES


def _captain(orders=0, enabled=True, cargo=None, trade_orders=(), docked=True,
             completed=True, credits=50000, done=False, idle=0, last_orders=0,
             deliveries=0, free=60):
    captain = AiCaptain(ApiClient(port=1), seed=42)
    captain.quantum_done = done
    captain.quantum_idle = idle
    captain.quantum_last_orders = last_orders
    captain.state = {
        "story_status": {"completed": completed},
        "stats": {"deliveries": deliveries},
        "orbiting_body": {"id": "sol_body_1", "station_dockable": docked},
        "quantum_automation": {
            "enabled": enabled, "orders": orders, "min_net": 0,
            "last_order_tick": -10**9, "last_net": 0,
            "last_commodity": "", "last_destination": "",
        },
        "ship": {
            "credits": credits,
            "cargo": cargo if cargo is not None else {},
            "cargo_capacity": 60,
            "cargo_free_volume": free,
            "trade_orders": list(trade_orders),
        },
        "market_quotes": [
            {"commodity_id": "fuel_cells", "buy_price": 52, "max_buy": 9},
            {"commodity_id": "hydroponics", "buy_price": 60, "max_buy": 8},
            {"commodity_id": "titanium", "buy_price": 900, "max_buy": 2},
        ],
    }
    return captain


class QuantumFreightPolicyTest(unittest.TestCase):
    def test_a_dormant_broker_is_armed(self):
        captain = _captain(enabled=False)
        self.assertEqual(
            captain._quantum_freight_action(),
            ("/api/trade/quantum/automation",
             {"enabled": True, "min_net": 0}, "trade_quantum_automation"),
        )

    def test_an_empty_hold_buys_the_cheapest_lot(self):
        captain = _captain(cargo={})
        self.assertEqual(
            captain._quantum_freight_action(),
            ("/api/trade",
             {"commodity_id": "fuel_cells", "quantity": 4, "is_buy": True}, "trade"),
        )

    def test_a_loaded_hold_with_room_buys_a_fresh_lot(self):
        captain = _captain(cargo={"fuel_cells": 6})
        self.assertEqual(
            captain._quantum_freight_action(),
            ("/api/trade",
             {"commodity_id": "fuel_cells", "quantity": 4, "is_buy": True}, "trade"),
            "an unprofitable stack must not block a fresh freight lot",
        )

    def test_a_full_hold_advances_the_freight_clock(self):
        captain = _captain(cargo={"fuel_cells": 6}, free=0)
        self.assertEqual(captain._quantum_freight_action(),
                         ("/api/time/step", {"ticks": 6}, "time"))

    def test_a_jammed_hold_sells_cargo_to_fund_the_next_lot(self):
        # Seed 11 banked three orders and then sat at two free units for the rest
        # of the campaign, ending freight baron at seven deliveries: the relief
        # bags jammed the hold and a lot needs four units (ADR-461).
        captain = _captain(cargo={"microchips": 30}, free=2)
        captain.state["market_quotes"].append(
            {"commodity_id": "microchips", "buy_price": 40, "max_buy": 1}
        )
        self.assertEqual(
            captain._quantum_freight_action(),
            ("/api/trade",
             {"commodity_id": "microchips", "quantity": 1, "is_buy": False}, "trade"),
        )

    def test_the_relief_bag_is_not_sold_to_fund_a_lot(self):
        captain = _captain(cargo={"medicines": 4}, free=2)
        self.assertEqual(captain._quantum_freight_action(),
                         ("/api/time/step", {"ticks": 6}, "time"))

    def test_without_a_qualifying_lot_nothing_is_sold(self):
        captain = _captain(cargo={"microchips": 30}, free=2)
        captain.state["market_quotes"] = [
            {"commodity_id": "microchips", "buy_price": 40, "max_buy": 2},
        ]
        self.assertEqual(captain._quantum_freight_action(),
                         ("/api/time/step", {"ticks": 6}, "time"))

    def test_the_sell_budget_runs_out(self):
        captain = _captain(cargo={"microchips": 30}, free=2)
        captain.quantum_sells = AiCaptain.QUANTUM_SELL_LIMIT
        self.assertEqual(captain._quantum_freight_action(),
                         ("/api/time/step", {"ticks": 6}, "time"))

    def test_a_sold_out_dock_retires_only_that_port(self):
        # Seed 11's dock quoted max_buy 0 on every commodity, so no lot existed;
        # the lane latched itself off there and never tried another port (ADR-461).
        captain = _captain(cargo={"fuel_cells": 6}, free=2, idle=AiCaptain.QUANTUM_IDLE_LIMIT - 1)
        captain.state["current_system"] = {"id": "ashen"}
        captain.state["market_quotes"] = [
            {"commodity_id": "fuel_cells", "buy_price": 52, "max_buy": 0},
        ]
        self.assertIsNone(captain._quantum_freight_action())
        self.assertFalse(captain.quantum_done, "a dry dock must not end the milestone run")
        self.assertIn("ashen", captain.quantum_dry)
        self.assertEqual(captain.quantum_idle, 0)
        captain.state["current_system"] = {"id": "sol"}
        captain.state["market_quotes"] = [
            {"commodity_id": "microchips", "buy_price": 52, "max_buy": 9},
        ]
        captain.state["ship"]["cargo_free_volume"] = 10
        self.assertEqual(
            captain._quantum_freight_action(),
            ("/api/trade",
             {"commodity_id": "microchips", "quantity": 4, "is_buy": True}, "trade"),
            "another port must still be able to run the lane",
        )
        captain.state["current_system"] = {"id": "ashen"}
        self.assertIsNone(captain._quantum_freight_action(),
                          "the retired port stays retired on a revisit")

    def test_a_full_slot_queue_waits(self):
        captain = _captain(cargo={"fuel_cells": 6}, trade_orders=[
            {"id": "freight_1_1"}, {"id": "freight_2_1"},
            {"id": "freight_3_1"}, {"id": "freight_4_1"},
        ])
        self.assertEqual(captain._quantum_freight_action()[0], "/api/time/step")

    def test_the_target_is_met_disarms_and_the_policy_stops(self):
        captain = _captain(
            orders=AiCaptain.QUANTUM_ORDER_TARGET,
            deliveries=AiCaptain.FREIGHT_DELIVERY_TARGET,
        )
        self.assertEqual(
            captain._quantum_freight_action(),
            ("/api/trade/quantum/automation",
             {"enabled": False}, "trade_quantum_automation"),
        )
        self.assertTrue(captain.quantum_done)
        self.assertIsNone(captain._quantum_freight_action())

    def test_the_run_continues_past_the_broker_target_for_the_freight_milestone(self):
        captain = _captain(
            orders=AiCaptain.QUANTUM_ORDER_TARGET,
            deliveries=AiCaptain.QUANTUM_ORDER_TARGET - 1,
            cargo={},
        )
        self.assertEqual(
            captain._quantum_freight_action()[0], "/api/trade",
            "the lane must keep shipping until ten deliveries are banked",
        )

    def test_the_hard_order_cap_stops_a_stalled_lane(self):
        captain = _captain(
            orders=AiCaptain.QUANTUM_ORDER_LIMIT,
            deliveries=AiCaptain.QUANTUM_ORDER_TARGET,
        )
        self.assertEqual(
            captain._quantum_freight_action(),
            ("/api/trade/quantum/automation",
             {"enabled": False}, "trade_quantum_automation"),
        )
        self.assertTrue(captain.quantum_done)

    def test_a_legacy_save_completes_the_missing_broker_target(self):
        captain = _captain(
            orders=0,
            deliveries=AiCaptain.FREIGHT_DELIVERY_TARGET,
            enabled=False,
        )
        self.assertEqual(
            captain._quantum_freight_action(),
            ("/api/trade/quantum/automation",
             {"enabled": True, "min_net": 0}, "trade_quantum_automation"),
            "ten manual deliveries must not skip the five automated orders",
        )

    def test_nothing_runs_before_the_campaign(self):
        self.assertIsNone(_captain(completed=False)._quantum_freight_action())

    def test_a_landed_captain_does_not_run_freight(self):
        self.assertIsNone(_captain(docked=False)._quantum_freight_action())

    def test_an_unprofitable_hold_retires_the_port_not_the_lane(self):
        # ADR-434 latched the whole lane off here; seed 11 then never resumed at a
        # stocked port and ended freight baron at seven deliveries (ADR-461).
        captain = _captain(
            cargo={"fuel_cells": 6},
            idle=AiCaptain.QUANTUM_IDLE_LIMIT - 1,
            free=0,
        )
        captain.state["current_system"] = {"id": "sol"}
        self.assertIsNone(captain._quantum_freight_action())
        self.assertFalse(captain.quantum_done,
                         "a quiet dock must not end the milestone run")
        self.assertIn("sol", captain.quantum_dry)
        self.assertEqual(captain.quantum_idle, 0)

    def test_a_delivered_order_resets_the_idle_count(self):
        captain = _captain(
            cargo={"fuel_cells": 6}, orders=2, idle=5, last_orders=1, free=0,
        )
        self.assertEqual(captain._quantum_freight_action()[0], "/api/time/step")
        self.assertEqual(captain.quantum_idle, 1)

    def test_the_target_mirrors_the_codex_entry(self):
        entry = next(row for row in CODEX_ENTRIES if row.id == "quantum_broker")
        self.assertEqual(AiCaptain.QUANTUM_ORDER_TARGET, entry.target)

    def test_the_freight_target_mirrors_the_codex_entry(self):
        entry = next(row for row in CODEX_ENTRIES if row.id == "freight_baron")
        self.assertEqual(AiCaptain.FREIGHT_DELIVERY_TARGET, entry.target)


if __name__ == "__main__":
    unittest.main()
