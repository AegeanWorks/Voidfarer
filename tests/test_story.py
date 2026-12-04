"""Unit and integration tests for Cadet Flight Academy and The Precursor Cipher story campaign."""

import http.client
import io
import json
import os
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

from voidfarer.cli import cmd_status, cmd_story, cmd_tutorial, main
from voidfarer.engine import SimulationEngine
from voidfarer.models import (
    ShipState,
    StoryChapter,
    StoryChoice,
    StoryRequirements,
    StoryState,
    StoryTransmission,
    TutorialState,
)
from voidfarer.retention import calculate_passive_multipliers
from voidfarer.server import ThreadedHTTPServer, VoidFarerHandler
from voidfarer.storage import StorageManager
from voidfarer.story import (
    CAMPAIGN_CHAPTERS,
    ENDING_VARIANTS,
    INITIAL_TUTORIAL_STEPS,
    STORY_RELICS,
    create_initial_story_state,
    create_initial_tutorial_state,
    generate_initial_story,
    migrate_story_state,
    resolve_story_ending,
)


class TestStoryAndTutorial(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.storage = StorageManager(self.temp_dir.name)
        self.engine = SimulationEngine(seed=42)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_tutorial_initial_state(self):
        tut = self.engine.state.ship.tutorial
        self.assertFalse(tut.completed)
        self.assertFalse(tut.skipped)
        self.assertTrue(tut.is_active)
        self.assertEqual(tut.current_step_index, 0)
        self.assertEqual(tut.current_step.action_target, "orbit")
        self.assertEqual(len(tut.steps), 6)

    def test_tutorial_progressive_milestones(self):
        start_credits = self.engine.state.ship.credits
        start_xp = self.engine.state.ship.mastery.xp

        # Step 0: Orbit
        first_body = self.engine.current_system.bodies[1]  # planet
        ok, msg = self.engine.orbit(first_body.id)
        self.assertTrue(ok)
        tut = self.engine.state.ship.tutorial
        self.assertEqual(tut.current_step_index, 1)
        self.assertTrue(tut.steps[0].completed)
        self.assertGreater(self.engine.state.ship.credits, start_credits)
        self.assertGreater(self.engine.state.ship.mastery.xp, start_xp)

        # Step 1: Scan
        step1_credits = self.engine.state.ship.credits
        ok, msg, _ = self.engine.scan()
        self.assertTrue(ok)
        tut = self.engine.state.ship.tutorial
        self.assertEqual(tut.current_step_index, 2)
        self.assertTrue(tut.steps[1].completed)
        self.assertGreater(self.engine.state.ship.credits, step1_credits)

        # Step 2: Power Routing
        ok, msg = self.engine.route_power(30, 30, 20, 20)
        self.assertTrue(ok)
        tut = self.engine.state.ship.tutorial
        self.assertEqual(tut.current_step_index, 3)
        self.assertTrue(tut.steps[2].completed)

        # Step 3: Trade (must orbit station first)
        station = [b for b in self.engine.current_system.bodies if b.station_dockable][0]
        self.engine.orbit(station.id)
        from voidfarer.galaxy import GalaxyGenerator
        quotes = GalaxyGenerator.get_market_quotes(self.engine.current_system, station)
        ok, msg = self.engine.trade(quotes[0].commodity_id, 1, is_buy=True)
        self.assertTrue(ok)
        tut = self.engine.state.ship.tutorial
        self.assertEqual(tut.current_step_index, 4)
        self.assertTrue(tut.steps[3].completed)

        # Step 4: Fleet Drone
        with self.engine.lock:
            from voidfarer.models import GameState
            self.engine.state = GameState(
                version=self.engine.state.version,
                galaxy_seed=self.engine.state.galaxy_seed,
                ship=self.engine._clone_ship(credits=self.engine.state.ship.credits + 1000),
                systems=self.engine.state.systems,
                visited_systems=self.engine.state.visited_systems,
                active_anomaly=self.engine.state.active_anomaly,
                active_combat=self.engine.state.active_combat,
                stats=self.engine.state.stats,
            )
        ok, msg = self.engine.buy_drone("scout")
        self.assertTrue(ok)
        tut = self.engine.state.ship.tutorial
        self.assertEqual(tut.current_step_index, 5)
        self.assertTrue(tut.steps[4].completed)

        # Step 5: Jump & Graduation
        pre_grad_credits = self.engine.state.ship.credits
        target_sys = self.engine.current_system.connections[0]
        ok, msg = self.engine.jump(target_sys)
        self.assertTrue(ok)
        tut = self.engine.state.ship.tutorial
        self.assertTrue(tut.completed)
        self.assertFalse(tut.is_active)
        self.assertGreaterEqual(self.engine.state.ship.credits, pre_grad_credits + 1500)

        # Check Cadet Wings relic and max hull expansion
        relic_ids = [r.id for r in self.engine.state.ship.relics]
        self.assertIn("relic_cadet_wings", relic_ids)
        self.assertEqual(self.engine.state.ship.max_hull, 115)
        self.assertEqual(self.engine.state.ship.hull, 115)

    def test_transit_arrival_advances_orbit_milestone(self):
        """Timed transit is an orbit action and must advance the academy once."""
        start_credits = self.engine.state.ship.credits
        start_xp = self.engine.state.ship.mastery.xp
        target = self.engine.current_system.bodies[2]
        ok, msg = self.engine.start_travel(target.id, mode="sublight")
        self.assertTrue(ok, msg)
        travel = self.engine.state.ship.travel
        self.assertIsNotNone(travel)
        self.engine.tick(max(1, travel.arrival_tick - self.engine.state.time.tick))
        self.assertEqual(self.engine.state.ship.orbiting_body_id, target.id)
        tut = self.engine.state.ship.tutorial
        self.assertEqual(tut.current_step_index, 1)
        self.assertTrue(tut.steps[0].completed)
        self.assertGreater(self.engine.state.ship.credits, start_credits)
        self.assertGreater(self.engine.state.ship.mastery.xp, start_xp)
        self.engine.tick(1)
        self.assertEqual(self.engine.state.ship.tutorial.current_step_index, 1)
        self.assertEqual(
            sum("ACADEMY STEP COMPLETE" in line for line in self.engine.state.ship.flight_log),
            1,
        )

    def test_tutorial_hints_name_live_cockpit_controls(self):
        hints = " ".join(step.hint for step in self.engine.state.ship.tutorial.steps)
        self.assertIn("TRANSIT & ORBIT", hints)
        self.assertNotIn("ENTER ORBIT", hints)
        self.assertIn("'SCAN' in the radar map controls", hints)
        self.assertNotIn("SENSOR SCAN", hints)
        self.assertIn("ECONOMY or OVERDRIVE", hints)
        self.assertNotIn("reactor sliders", hints)

    def test_reactor_mode_preset_advances_power_milestone(self):
        first_body = self.engine.current_system.bodies[1]
        self.engine.orbit(first_body.id)
        self.engine.scan()
        self.assertEqual(self.engine.state.ship.tutorial.current_step_index, 2)
        start_credits = self.engine.state.ship.credits
        start_xp = self.engine.state.ship.mastery.xp
        before_logs = sum(
            "ACADEMY STEP COMPLETE" in line
            for line in self.engine.state.ship.flight_log
        )
        ok, msg = self.engine.set_reactor_mode("economy")
        self.assertTrue(ok, msg)
        tut = self.engine.state.ship.tutorial
        self.assertEqual(tut.current_step_index, 3)
        self.assertTrue(tut.steps[2].completed)
        self.assertEqual(self.engine.state.ship.credits, start_credits + 200)
        self.assertEqual(self.engine.state.ship.mastery.xp, start_xp + 80)
        self.assertEqual(
            sum("ACADEMY STEP COMPLETE" in line for line in self.engine.state.ship.flight_log),
            before_logs + 1,
        )
        # Another doctrine change must not pay the completed step again.
        paid_credits = self.engine.state.ship.credits
        ok, _ = self.engine.set_reactor_mode("overdrive")
        self.assertTrue(ok)
        self.assertEqual(self.engine.state.ship.credits, paid_credits)
        self.assertEqual(
            sum("ACADEMY STEP COMPLETE" in line for line in self.engine.state.ship.flight_log),
            before_logs + 1,
        )

    def test_tutorial_guide_autopilot_and_progression(self):
        """guide_tutorial() points to the active step and auto-docks at stations when needed."""
        from voidfarer.narrative import narrative_action

        # Step 0: step_orbit
        ok, msg, guidance = self.engine.guide_tutorial()
        self.assertTrue(ok, msg)
        self.assertEqual(guidance["step_id"], "step_orbit")
        self.assertEqual(guidance["ui_tab"], "radar")
        self.assertIsNotNone(guidance["target_body_id"])
        ok, msg = self.engine.orbit(guidance["target_body_id"])
        self.assertTrue(ok, msg)

        # Step 1: step_scan
        ok, msg, guidance = self.engine.guide_tutorial()
        self.assertTrue(ok, msg)
        self.assertEqual(guidance["step_id"], "step_scan")
        ok, msg, _ = self.engine.scan()
        self.assertTrue(ok, msg)

        # Step 2: step_power
        ok, msg, guidance = self.engine.guide_tutorial()
        self.assertTrue(ok, msg)
        self.assertEqual(guidance["step_id"], "step_power")
        self.assertEqual(guidance["ui_tab"], "reactor")
        ok, msg = self.engine.set_reactor_mode("economy")
        self.assertTrue(ok, msg)

        # Step 3: step_trade -> ship is currently at a non-station planet (sol_body_1);
        # guide_tutorial() auto-orbits the local dockable station so BUY succeeds immediately!
        self.assertFalse(self.engine.docked_body.station_dockable)
        ok, msg, guidance = self.engine.guide_tutorial()
        self.assertTrue(ok, msg)
        self.assertEqual(guidance["step_id"], "step_trade")
        self.assertTrue(guidance["auto_orbited"])
        self.assertTrue(self.engine.docked_body.station_dockable)
        ok, msg = self.engine.trade(guidance["commodity_id"], 1, is_buy=True)
        self.assertTrue(ok, msg)

        # Step 4: step_drone -> move away from station first, verify narrative_action("tutorial_guide") re-docks
        self.engine.orbit(self.engine.current_system.bodies[2].id)
        self.assertFalse(self.engine.docked_body.station_dockable)
        ok, msg = narrative_action(self.engine, "tutorial_guide")
        self.assertTrue(ok, msg)
        self.assertTrue(self.engine.docked_body.station_dockable)

        # Step 5: step_jump
        self.engine.skip_tutorial()
        ok, msg, guidance = self.engine.guide_tutorial()
        self.assertFalse(ok)
        self.assertEqual(guidance["status"], "skipped")

    def test_the_scan_guide_autopilots_to_the_nearest_unscanned_body(self):
        """step_scan autopilots to the nearest unscanned body, not the first row (ADR-293)."""
        from dataclasses import replace

        engine = SimulationEngine(seed=42)
        ok, msg, guidance = engine.guide_tutorial()
        self.assertTrue(ok, msg)
        ok, msg = engine.orbit(guidance["target_body_id"])
        self.assertTrue(ok, msg)
        ok, msg, guidance = engine.guide_tutorial()
        self.assertEqual(guidance["step_id"], "step_scan")

        sys_id = engine.state.ship.current_system_id
        system = engine.state.systems[sys_id]
        # The ship moves to a late body; unscanned bodies stay both inner (the row
        # the old first-row pick would take) and adjacent to the ship (the nearest).
        late = system.bodies[-2]
        ok, msg = engine.orbit(late.id)
        self.assertTrue(ok, msg)
        # The body under the ship is surveyed; unscanned bodies stay both inner (the
        # row the old first-row pick would take) and adjacent beyond the ship.
        unscanned = {system.bodies[3].id, system.bodies[-1].id}
        # Fresh bodies start unscanned; mark everything except `unscanned` as surveyed.
        new_bodies = tuple(
            replace(b, scan_completed=True)
            if b.id not in unscanned and b.body_type != "star" else b
            for b in system.bodies
        )
        engine.state = engine._clone_state(systems={
            **engine.state.systems, sys_id: replace(system, bodies=new_bodies)})

        ok, msg, guidance = engine.guide_tutorial()
        self.assertTrue(ok, msg)
        self.assertEqual(guidance["step_id"], "step_scan")
        self.assertEqual(
            guidance["target_body_id"], system.bodies[-1].id,
            "the nearest unscanned body is adjacent to the ship, not the innermost row")

    def test_tutorial_skip_and_reset(self):
        self.assertTrue(self.engine.state.ship.tutorial.is_active)

        ok, msg = self.engine.skip_tutorial()
        self.assertTrue(ok)
        self.assertTrue(self.engine.state.ship.tutorial.skipped)
        self.assertFalse(self.engine.state.ship.tutorial.is_active)

        # Reset tutorial
        ok, msg = self.engine.reset_tutorial()
        self.assertTrue(ok)
        tut = self.engine.state.ship.tutorial
        self.assertFalse(tut.skipped)
        self.assertFalse(tut.completed)
        self.assertEqual(tut.current_step_index, 0)
        self.assertTrue(tut.is_active)

    def test_story_initialization_and_first_chapter(self):
        story = self.engine.state.ship.story
        self.assertEqual(story.active_act, 1)
        self.assertEqual(story.current_chapter_id, "act1_ghost_signal")
        chap = story.current_chapter
        self.assertEqual(chap.target_system_id, "sol")
        self.assertFalse(chap.completed)
        self.assertGreater(len(story.transmission_log), 0)

    def test_story_arrival_transmissions(self):
        initial_log_len = len(self.engine.state.ship.story.transmission_log)
        self.assertEqual(initial_log_len, 1)

        # Resolve Act 1 first to unlock Act 2 (Sirius)
        ok, msg = self.engine.make_story_choice("choice_vance_telemetry")
        self.assertTrue(ok)
        self.assertGreater(len(self.engine.state.ship.story.transmission_log), initial_log_len)

        # Jump to sirius (Act 2 target)
        ok, msg = self.engine.jump("sirius")
        self.assertTrue(ok)
        new_story = self.engine.state.ship.story
        speakers = [tx.speaker for tx in new_story.transmission_log]
        self.assertTrue(any("Cipher" in s for s in speakers))

    def test_story_choices_and_factions(self):
        story = self.engine.state.ship.story
        ship = self.engine.state.ship

        # Invalid choice test
        ok, msg = self.engine.make_story_choice("invalid_choice_999")
        self.assertFalse(ok)

        # Valid choice: choice_cipher_leak
        ok, msg = self.engine.make_story_choice("choice_cipher_leak")
        self.assertTrue(ok)
        self.assertIn("Decryption Key", msg)

        # Faction reputation verified
        updated_ship = self.engine.state.ship
        self.assertGreater(updated_ship.story.faction_reputation["syndicate"], 0)
        self.assertEqual(updated_ship.story.active_act, 2)
        self.assertEqual(updated_ship.story.current_chapter_id, "act2_sirius_forge")

        # Check Relic award
        relic_ids = [r.id for r in updated_ship.relics]
        self.assertIn("relic_cipher_key", relic_ids)

    def test_story_serialization_roundtrip(self):
        ship = self.engine.state.ship
        data = ship.to_dict()
        restored_ship = ShipState.from_dict(data)

        self.assertEqual(restored_ship.tutorial.current_step_index, ship.tutorial.current_step_index)
        self.assertEqual(restored_ship.story.active_act, ship.story.active_act)
        self.assertEqual(len(restored_ship.story.transmission_log), len(ship.story.transmission_log))

    def test_story_target_system_enforcement_and_full_campaign(self):
        # Act I in Sol
        ok, msg = self.engine.make_story_choice("choice_vance_telemetry")
        self.assertTrue(ok)
        self.assertEqual(self.engine.state.ship.story.active_act, 2)

        # Act II target is Sirius; attempting choice in Sol must be rejected
        ok, msg = self.engine.make_story_choice("choice_salvage_core")
        self.assertFalse(ok)
        self.assertIn("Travel to Sirius Prime", msg)

        # Jump to Sirius
        ok, msg = self.engine.jump("sirius")
        self.assertTrue(ok)
        self.assertEqual(self.engine.state.ship.current_system_id, "sirius")

        # Now choice_salvage_core succeeds in Sirius
        ok, msg = self.engine.make_story_choice("choice_salvage_core")
        self.assertTrue(ok)
        self.assertEqual(self.engine.state.ship.story.active_act, 3)

        # Act III target is Vega; attempting choice in Sirius must be rejected
        ok, msg = self.engine.make_story_choice("choice_unleash_gateways")
        self.assertFalse(ok)
        self.assertIn("Travel to Vega Outpost", msg)

        # Ensure sufficient fuel for jump to Vega
        with self.engine.lock:
            self.engine.state = self.engine.state.__class__(
                version=self.engine.state.version,
                galaxy_seed=self.engine.state.galaxy_seed,
                ship=self.engine._clone_ship(fuel=50),
                systems=self.engine.state.systems,
                visited_systems=self.engine.state.visited_systems,
                active_anomaly=None,
                active_combat=None,
                stats=self.engine.state.stats,
            )

        # Jump to Vega
        ok, msg = self.engine.jump("vega")
        self.assertTrue(ok)
        self.assertEqual(self.engine.state.ship.current_system_id, "vega")

        # Resolve Act III choice: campaign extends into the new acts
        ok, msg = self.engine.make_story_choice("choice_unleash_gateways")
        self.assertTrue(ok)
        self.assertFalse(self.engine.state.ship.story.completed)
        self.assertEqual(self.engine.state.ship.story.active_act, 4)
        self.assertTrue(self.engine.state.ship.story.flags.get("gateways_open"))

        # Act IV requires orbiting the Cygnus event horizon
        ok, msg = self.engine.make_story_choice("choice_first_dive")
        self.assertFalse(ok)
        self.assertIn("Objectives unmet", msg)
        self.assertIn("orbit", msg.lower())

        from voidfarer.navigation import shortest_route

        def travel_to(destination: str) -> None:
            path = shortest_route(self.engine.state.systems, self.engine.state.ship.current_system_id, destination)
            for target in path[1:]:
                with self.engine.lock:
                    self.engine.state = self.engine.state.__class__(
                        version=self.engine.state.version,
                        galaxy_seed=self.engine.state.galaxy_seed,
                        ship=self.engine._clone_ship(fuel=60),
                        systems=self.engine.state.systems,
                        visited_systems=self.engine.state.visited_systems,
                        active_anomaly=None,
                        active_combat=None,
                        stats=self.engine.state.stats,
                    )
                ok, msg = self.engine.jump(target)
                self.assertTrue(ok, msg)

        travel_to("cygnus_x1")
        ok, msg = self.engine.orbit("cygnus_x1_black_hole")
        self.assertTrue(ok)
        ok, msg = self.engine.make_story_choice("choice_first_dive")
        self.assertTrue(ok)
        self.assertEqual(self.engine.state.ship.story.active_act, 5)
        self.assertTrue(self.engine.state.ship.story.flags.get("voidfarer_oath"))
        self.assertIn("relic_void_compass", [r.id for r in self.engine.state.ship.relics])

        # Act V finale: the claim-title choice stays unlocked for the oath path
        travel_to("rift_station")
        status = self.engine.story_status()
        self.assertTrue(status["ready"])
        by_id = {c["id"]: c for c in status["choices"]}
        self.assertFalse(by_id["choice_claim_title"]["locked"])
        self.assertTrue(by_id["choice_sell_echoes"]["locked"])

        ok, msg = self.engine.make_story_choice("choice_claim_title")
        self.assertTrue(ok)
        self.assertFalse(self.engine.state.ship.story.completed)
        self.assertEqual(self.engine.state.ship.story.active_act, 6)

        # Act VI epilogue: the free charter completes the campaign
        ok, msg = self.engine.make_story_choice("choice_free_charter")
        self.assertTrue(ok)
        self.assertIn("CAMPAIGN FINALE", msg)
        story = self.engine.state.ship.story
        self.assertTrue(story.completed)
        self.assertEqual(story.ending_id, "ending_first_voidfarer")
        self.assertTrue(any(t.callsign == "Campaign-Epilogue" for t in story.transmission_log))

        # Further choices after completion are cleanly rejected
        ok, msg = self.engine.make_story_choice("choice_archive_echoes")
        self.assertFalse(ok)
        self.assertIn("already complete", msg)

        # Verify CLI displays completed campaign epilogue gracefully
        res = cmd_story(self.engine, self.storage, ["story"])
        self.assertEqual(res, 0)
        res_status = cmd_status(self.engine)
        self.assertEqual(res_status, 0)

    def test_relic_passive_multipliers_integration(self):
        cadet_wings = STORY_RELICS["relic_cadet_wings"]
        cipher_key = STORY_RELICS["relic_cipher_key"]
        humanitarian = STORY_RELICS["relic_humanitarian_medal"]

        ship = self.engine._clone_ship(relics=(cadet_wings, cipher_key, humanitarian))
        passives = calculate_passive_multipliers(ship)

        self.assertGreaterEqual(passives["max_hull"], 15.0)
        self.assertGreater(passives["trade_margin"], 1.0)
        self.assertGreaterEqual(passives["shield_cap"], 35.0)

    def test_the_act_one_broadcast_greets_the_chosen_commander(self):
        # The campaign copy is a template until a commander exists (ADR-466).
        state = generate_initial_story("Nova")
        self.assertIn("Commander Nova.", state.transmission_log[0].message)
        self.assertNotIn("Astraea", state.transmission_log[0].message)
        self.assertIn("Commander {commander}.",
                      CAMPAIGN_CHAPTERS[0].transmission.message,
                      "the shared catalog keeps the placeholder, not one player's name")

    def test_a_created_commander_is_greeted_by_name_in_the_snapshot(self):
        ok, msg = self.engine.reset(42, profile={"name": "Nova"})
        self.assertTrue(ok, msg)
        self.assertEqual(self.engine.state.ship.commander_name, "Nova")
        log = self.engine.get_status_snapshot()["ship"]["story"]["transmission_log"]
        self.assertTrue(any("Commander Nova." in tx["message"] for tx in log))
        self.assertFalse(any("Astraea" in tx["message"] for tx in log))

    def test_graduation_uses_the_commander_name(self):
        ok, _ = self.engine.reset(42, profile={"name": "Nova"})
        self.assertTrue(ok)
        tut = self.engine.state.ship.tutorial
        last = len(tut.steps) - 1
        self.assertEqual(tut.steps[last].id, "step_jump")
        updated_steps = list(tut.steps)
        updated_steps[last] = replace(updated_steps[last], completed=False)
        tut = replace(tut, current_step_index=last, steps=tuple(updated_steps),
                      active=True, completed=False, skipped=False)
        self.engine.state = self.engine._clone_state(
            ship=self.engine._clone_ship(tutorial=tut)
        )
        _, _, _, _, logs = self.engine._progress_tutorial("jump")
        self.assertTrue(any("Commander Nova has graduated" in line for line in logs))

    def test_a_resolved_choice_is_summarised_as_a_recap(self):
        self.assertIsNone(self.engine.get_status_snapshot().get("story_recap"))
        ok, msg = self.engine.make_story_choice("choice_vance_telemetry")
        self.assertTrue(ok, msg)
        recap = self.engine.get_status_snapshot().get("story_recap")
        self.assertIsNotNone(recap)
        self.assertEqual(recap["chapter_title"], "Act I: The Ghost Transmission")
        self.assertEqual(recap["choice_id"], "choice_vance_telemetry")
        self.assertIn("Coalition factors will deal", recap["outcome_text"])
        self.assertEqual(recap["faction_alignment"], "coalition")
        self.assertEqual(recap["reward_credits"], 800)
        self.assertEqual(recap["relic_name"], "")
        self.assertEqual(recap["next_chapter_title"], "Act II: The Sirius Fabrication Reliquary")
        self.assertEqual(recap["next_target_system_id"], "sirius")
        self.assertFalse(recap["campaign_completed"])

    def test_the_cli_prints_the_last_decision_after_a_resolved_act(self):
        before = io.StringIO()
        with redirect_stdout(before):
            self.assertEqual(cmd_story(self.engine, self.storage, ["story"]), 0)
        self.assertNotIn("LAST DECISION", before.getvalue())
        ok, msg = self.engine.make_story_choice("choice_vance_telemetry")
        self.assertTrue(ok, msg)
        after = io.StringIO()
        with redirect_stdout(after):
            self.assertEqual(cmd_story(self.engine, self.storage, ["story"]), 0)
        printed = after.getvalue()
        self.assertIn("LAST DECISION", printed)
        self.assertIn("Transmit decoded telemetry", printed)
        self.assertIn("Coalition factors will deal", printed)

    def test_an_unresolved_choice_does_not_preview_its_outcome(self):
        # The dilemma stayed a menu because the static catalog published each
        # choice's outcome_text and follow-up transmission before the decision
        # (ADR-465). The result must arrive only after the choice is made.
        snapshot = self.engine.get_status_snapshot()
        chapter = snapshot["story_chapters_map"]["act1_ghost_signal"]
        self.assertTrue(chapter["choices"])
        for choice in chapter["choices"]:
            self.assertNotIn("outcome_text", choice)
            self.assertNotIn("consequence_summary", choice)
            self.assertNotIn("follow_up", choice)
        status = self.engine.story_status()
        self.assertTrue(all("locked" in c and "lock_reason" in c for c in status["choices"]),
                        "lock reasons stay a documented feature")

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            self.assertEqual(cmd_story(self.engine, self.storage, ["story"]), 0)
        self.assertNotIn("Coalition factors will deal", buffer.getvalue(),
                         "the CLI must not print the outcome before the decision")

        ok, msg = self.engine.make_story_choice("choice_vance_telemetry")
        self.assertTrue(ok, msg)
        self.assertIn("Coalition factors will deal", msg,
                      "the resolved outcome must still reach the player")

    def test_cli_tutorial_and_story_commands(self):
        # cmd_tutorial status
        res = cmd_tutorial(self.engine, self.storage, ["tutorial"])
        self.assertEqual(res, 0)

        # cmd_tutorial skip
        res = cmd_tutorial(self.engine, self.storage, ["tutorial", "skip"])
        self.assertEqual(res, 0)
        self.assertTrue(self.engine.state.ship.tutorial.skipped)

        # cmd_tutorial reset
        res = cmd_tutorial(self.engine, self.storage, ["tutorial", "reset"])
        self.assertEqual(res, 0)
        self.assertFalse(self.engine.state.ship.tutorial.skipped)

        # cmd_story status
        res = cmd_story(self.engine, self.storage, ["story"])
        self.assertEqual(res, 0)

        # Choose via CLI
        res = cmd_story(self.engine, self.storage, ["story", "choose", "choice_vance_telemetry"])
        self.assertEqual(res, 0)
        self.assertGreater(self.engine.state.ship.story.faction_reputation["coalition"], 0)

    def test_cli_main_entrypoint(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(
            os.environ,
            {"LOCALAPPDATA": tmp, "HOME": tmp, "USERPROFILE": tmp},
        ):
            res = main(["tutorial", "status"])
            self.assertEqual(res, 0)

            res = main(["story", "status"])
            self.assertEqual(res, 0)


class TestServerStoryAndTutorial(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp_dir = tempfile.TemporaryDirectory()
        cls.storage = StorageManager(cls.temp_dir.name)
        cls.engine = SimulationEngine(seed=42)

        VoidFarerHandler.engine = cls.engine
        VoidFarerHandler.storage = cls.storage
        VoidFarerHandler.static_dir = Path(__file__).parent.parent / "voidfarer" / "static"

        cls.server = ThreadedHTTPServer(("127.0.0.1", 0), VoidFarerHandler)
        cls.port = cls.server.server_port

        cls.server_thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.server_thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.temp_dir.cleanup()

    def _get(self, path: str):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        conn.request("GET", path)
        res = conn.getresponse()
        data = res.read()
        conn.close()
        return res.status, data

    def _post(self, path: str, body: dict):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        payload = json.dumps(body)
        conn.request("POST", path, body=payload, headers={"Content-Type": "application/json"})
        res = conn.getresponse()
        data = res.read()
        conn.close()
        return res.status, data

    def test_server_tutorial_endpoints(self):
        # GET /api/tutorial
        status, data = self._get("/api/tutorial")
        self.assertEqual(status, 200)
        json_data = json.loads(data.decode("utf-8"))
        self.assertTrue(json_data["ok"])
        self.assertEqual(json_data["tutorial"]["current_step_index"], 0)

        # POST /api/tutorial/skip
        status, data = self._post("/api/tutorial/skip", {})
        self.assertEqual(status, 200)
        json_data = json.loads(data.decode("utf-8"))
        self.assertTrue(json_data["ok"])

        # POST /api/tutorial/reset
        status, data = self._post("/api/tutorial/reset", {})
        self.assertEqual(status, 200)
        json_data = json.loads(data.decode("utf-8"))
        self.assertTrue(json_data["ok"])

    def test_server_story_endpoints(self):
        # GET /api/story
        status, data = self._get("/api/story")
        self.assertEqual(status, 200)
        json_data = json.loads(data.decode("utf-8"))
        self.assertTrue(json_data["ok"])
        self.assertEqual(json_data["story"]["active_act"], 1)

        # POST /api/story/choice (invalid)
        status, data = self._post("/api/story/choice", {"choice_id": "nonexistent"})
        self.assertEqual(status, 200)
        json_data = json.loads(data.decode("utf-8"))
        self.assertFalse(json_data["ok"])

        # POST /api/story/choice (valid)
        status, data = self._post("/api/story/choice", {"choice_id": "choice_vance_telemetry"})
        self.assertEqual(status, 200)
        json_data = json.loads(data.decode("utf-8"))
        self.assertTrue(json_data["ok"])


class TestStoryBranchingMechanics(unittest.TestCase):
    """Requirement-gated choices, persistent flags, endings, and legacy-save migration."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.storage = StorageManager(self.temp_dir.name)
        self.engine = SimulationEngine(seed=42)

    def tearDown(self):
        self.temp_dir.cleanup()

    def _travel_to(self, destination: str) -> None:
        from voidfarer.navigation import shortest_route

        path = shortest_route(self.engine.state.systems, self.engine.state.ship.current_system_id, destination)
        for target in path[1:]:
            with self.engine.lock:
                self.engine.state = self.engine.state.__class__(
                    version=self.engine.state.version,
                    galaxy_seed=self.engine.state.galaxy_seed,
                    ship=self.engine._clone_ship(fuel=60),
                    systems=self.engine.state.systems,
                    visited_systems=self.engine.state.visited_systems,
                    active_anomaly=None,
                    active_combat=None,
                    stats=self.engine.state.stats,
                )
            ok, msg = self.engine.jump(target)
            self.assertTrue(ok, msg)

    def test_story_status_reports_objectives_and_locks(self):
        status = self.engine.story_status()
        self.assertEqual(status["campaign_title"], "The Precursor Cipher")
        self.assertEqual(status["active_act"], 1)
        self.assertTrue(status["ready"])
        self.assertEqual(status["unmet_requirements"], [])
        self.assertTrue(any(c["id"] == "choice_vance_telemetry" for c in status["choices"]))
        self.assertTrue(all(not c["locked"] for c in status["choices"]))

    def test_story_status_route_publishes_the_whole_real_course(self):
        self.assertNotIn("route", self.engine.story_status_with_route())
        ok, msg = self.engine.make_story_choice("choice_vance_telemetry")
        self.assertTrue(ok, msg)
        status = self.engine.story_status_with_route()
        self.assertEqual(status["target_system_id"], "sirius")
        plan = self.engine.plan_route("sirius")
        self.assertEqual(status["route"]["path"], plan["path"])
        self.assertEqual(status["route"]["jumps"], plan["jumps"])
        self.assertEqual(status["route"]["fuel_estimate"], plan["fuel_estimate"])
        self.assertGreaterEqual(status["route"]["jumps"], 1)

    def test_act_iv_requires_black_hole_orbit(self):
        self.engine.make_story_choice("choice_vance_telemetry")
        self._travel_to("sirius")
        self.engine.make_story_choice("choice_colony_power")
        self._travel_to("vega")
        self.engine.make_story_choice("choice_safeguard_lock")
        self._travel_to("cygnus_x1")

        status = self.engine.story_status()
        self.assertFalse(status["ready"])
        self.assertTrue(any("orbit" in r.lower() for r in status["unmet_requirements"]))

        ok, msg = self.engine.make_story_choice("choice_first_dive")
        self.assertFalse(ok)
        self.assertIn("Objectives unmet", msg)

        ok, msg = self.engine.orbit("cygnus_x1_black_hole")
        self.assertTrue(ok)
        self.assertTrue(self.engine.story_status()["ready"])

    def test_locked_choices_report_branch_resolvable_reasons(self):
        # Coalition path: neither the oath flag nor the leaked-intel flag is set
        self.engine.make_story_choice("choice_vance_telemetry")
        self._travel_to("sirius")
        self.engine.make_story_choice("choice_colony_power")
        self._travel_to("vega")
        self.engine.make_story_choice("choice_safeguard_lock")
        self._travel_to("cygnus_x1")
        self.engine.orbit("cygnus_x1_black_hole")
        self.engine.make_story_choice("choice_horizon_witness")
        self._travel_to("rift_station")

        status = self.engine.story_status()
        by_id = {c["id"]: c for c in status["choices"]}
        self.assertTrue(by_id["choice_claim_title"]["locked"])
        self.assertIn("Voidfarer's Oath", by_id["choice_claim_title"]["lock_reason"])
        self.assertTrue(by_id["choice_sell_echoes"]["locked"])
        self.assertIn("Act I", by_id["choice_sell_echoes"]["lock_reason"])

        ok, msg = self.engine.make_story_choice("choice_claim_title")
        self.assertFalse(ok)
        self.assertIn("locked", msg)

    def test_persistent_flags_drive_distinct_endings(self):
        # Oath path ends as First VoidFarer
        self.engine.make_story_choice("choice_cipher_leak")
        self._travel_to("sirius")
        self.engine.make_story_choice("choice_salvage_core")
        self._travel_to("vega")
        self.engine.make_story_choice("choice_unleash_gateways")
        self._travel_to("cygnus_x1")
        self.engine.orbit("cygnus_x1_black_hole")
        self.engine.make_story_choice("choice_first_dive")
        self._travel_to("rift_station")

        ok, msg = self.engine.make_story_choice("choice_sell_echoes")
        self.assertTrue(ok, msg)
        self.assertFalse(self.engine.state.ship.story.completed)
        ok, msg = self.engine.make_story_choice("choice_free_charter")
        self.assertTrue(ok, msg)
        story = self.engine.state.ship.story
        self.assertTrue(story.completed)
        self.assertEqual(story.ending_id, "ending_shadow_broker")
        self.assertEqual(story.flags.get("echoes_sold"), True)

    def _charter_ending(self, choice_id):
        engine = self._engine_at_finale(reputation={"coalition": 25})
        story = replace(engine.state.ship.story, flags={"title_claimed": True})
        engine.state = engine._clone_state(ship=engine._clone_ship(story=story))
        ok, msg = engine.make_story_choice(choice_id)
        self.assertTrue(ok, msg)
        return engine

    def test_the_charter_choice_changes_the_finale_epilogue(self):
        # Act VI was inert: resolve_story_ending read only Act V flags and the
        # epilogue was static (ADR-467). The charter now adds its stanza.
        signed = self._charter_ending("choice_sign_charter")
        free = self._charter_ending("choice_free_charter")
        signed_ending = signed.story_status()["ending"]
        free_ending = free.story_status()["ending"]
        self.assertEqual(signed_ending["id"], free_ending["id"],
                         "the Act V title still names the ending")
        self.assertNotEqual(signed_ending["epilogue"], free_ending["epilogue"])
        self.assertIn("protectorate", signed_ending["epilogue"].lower())
        self.assertIn("free port", free_ending["epilogue"].lower())
        self.assertIn("Crown of Echoes", signed_ending["epilogue"],
                      "the base epilogue is kept; the charter adds a stanza")

    def test_the_cli_ending_label_matches_the_variant(self):
        engine = self._engine_at_finale()
        story = replace(engine.state.ship.story, flags={"echoes_sold": True})
        engine.state = engine._clone_state(ship=engine._clone_ship(story=story))
        ok, msg = engine.make_story_choice("choice_free_charter")
        self.assertTrue(ok, msg)
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            self.assertEqual(cmd_story(engine, self.storage, ["story"]), 0)
        text = buffer.getvalue()
        self.assertIn(ENDING_VARIANTS["ending_shadow_broker"]["tone"], text)
        self.assertNotIn("TRIUMPHANT VICTORY", text)

    def test_follow_up_transmissions_persist(self):
        self.engine.make_story_choice("choice_cipher_leak")
        story = self.engine.state.ship.story
        speakers = [(t.speaker, t.message) for t in story.transmission_log]
        self.assertTrue(any(speaker == "Cipher" and "profitable exchange" in message for speaker, message in speakers))

    def test_campaign_ends_in_charter_finale(self):
        self.assertEqual(len(CAMPAIGN_CHAPTERS), 6)
        finale = CAMPAIGN_CHAPTERS[5]
        self.assertEqual(finale.chapter_index, 5)
        self.assertEqual(finale.id, "act6_first_charter")
        self.assertIn("Charter", finale.title)
        self.assertEqual(
            {c.id for c in finale.choices},
            {"choice_sign_charter", "choice_free_charter"},
        )

    def _engine_at_finale(self, reputation=None):
        from dataclasses import replace
        story = StoryState(
            current_chapter_index=5,
            chapters=CAMPAIGN_CHAPTERS,
            transmission_log=(),
            reputation=reputation or {},
        )
        engine = SimulationEngine(seed=42)
        engine.state = engine._clone_state(
            ship=engine._clone_ship(story=story, credits=5000)
        )
        return engine

    def test_charter_finale_coalition_path_needs_standing(self):
        engine = self._engine_at_finale()
        ok, msg = engine.make_story_choice("choice_sign_charter")
        self.assertFalse(ok)
        self.assertIn("reputation", msg.lower())
        engine = self._engine_at_finale(reputation={"coalition": 25})
        ok, msg = engine.make_story_choice("choice_sign_charter")
        self.assertTrue(ok, msg)
        story = engine.state.ship.story
        self.assertTrue(story.completed)
        self.assertTrue(story.flags.get("charter_signed_coalition"))

    def test_charter_finale_free_path_stays_open(self):
        engine = self._engine_at_finale()
        ok, msg = engine.make_story_choice("choice_free_charter")
        self.assertTrue(ok, msg)
        story = engine.state.ship.story
        self.assertTrue(story.completed)
        self.assertTrue(story.flags.get("charter_free"))

    def test_completed_five_act_save_reopens_at_finale(self):
        legacy = StoryState(
            current_chapter_index=5,
            chapters=CAMPAIGN_CHAPTERS[:5],
            transmission_log=(),
            completed=True,
        )
        migrated = migrate_story_state(legacy)
        self.assertEqual(len(migrated.chapters), 6)
        self.assertFalse(migrated.completed)
        self.assertEqual(migrated.current_chapter_index, 5)
        self.assertEqual(migrated.current_chapter_id, "act6_first_charter")

    def test_resolve_story_ending_variants(self):
        def story_with_flags(flags):
            return StoryState(
                current_chapter_index=5,
                chapters=CAMPAIGN_CHAPTERS,
                transmission_log=(),
                completed=True,
                flags=flags,
            )

        self.assertEqual(resolve_story_ending(story_with_flags({"echoes_sold": True})), "ending_shadow_broker")
        self.assertEqual(resolve_story_ending(story_with_flags({"title_claimed": True})), "ending_first_voidfarer")
        self.assertEqual(resolve_story_ending(story_with_flags({"echoes_archived": True})), "ending_sentinel")
        self.assertEqual(resolve_story_ending(story_with_flags({})), "ending_sentinel")

    def test_chapter_flag_gating_skips_ineligible_chapters(self):
        def chapter(idx, title, requirements=None):
            return StoryChapter(
                chapter_index=idx,
                title=title,
                target_system_id=None,
                objective="",
                transmission=StoryTransmission("A", "a", "c", "m"),
                choices=(StoryChoice(id=f"c_{idx}", text="Proceed", faction_alignment="independent"),),
                requirements=requirements,
            )

        custom = StoryState(
            current_chapter_index=0,
            chapters=(
                chapter(0, "Gate"),
                chapter(1, "Sealed Branch", StoryRequirements(required_flags=("never_earned",))),
                chapter(2, "Open Branch"),
            ),
            transmission_log=(),
        )
        with self.engine.lock:
            self.engine.state = self.engine._clone_state(ship=self.engine._clone_ship(story=custom))

        ok, msg = self.engine.make_story_choice("c_0")
        self.assertTrue(ok)
        story = self.engine.state.ship.story
        self.assertTrue(story.chapters[1].skipped)
        self.assertEqual(story.current_chapter_index, 2)
        self.assertEqual(story.current_chapter_id, "act3_eternity_gate")

    def test_migrate_story_state_variants(self):
        # Completed legacy campaign reopens at the first new act
        legacy = StoryState(
            current_chapter_index=3,
            chapters=CAMPAIGN_CHAPTERS[:3],
            transmission_log=(CAMPAIGN_CHAPTERS[0].transmission,),
            reputation={"coalition": 25},
            completed=True,
        )
        migrated = migrate_story_state(legacy)
        self.assertEqual(len(migrated.chapters), 6)
        self.assertFalse(migrated.completed)
        self.assertEqual(migrated.current_chapter_index, 3)
        self.assertTrue(any("Cygnus gate" in t.message for t in migrated.transmission_log))
        self.assertEqual(migrated.reputation, {"coalition": 25})

        # Mid-campaign legacy save resumes where it was, without the awakening transmission
        mid = StoryState(
            current_chapter_index=1,
            chapters=CAMPAIGN_CHAPTERS[:3],
            transmission_log=(CAMPAIGN_CHAPTERS[0].transmission,),
        )
        migrated_mid = migrate_story_state(mid)
        self.assertEqual(len(migrated_mid.chapters), 6)
        self.assertEqual(migrated_mid.current_chapter_index, 1)
        self.assertFalse(migrated_mid.completed)
        self.assertEqual(len(migrated_mid.transmission_log), 1)

        # Already-current campaign passes through untouched
        current = StoryState(current_chapter_index=5, chapters=CAMPAIGN_CHAPTERS, completed=True)
        self.assertIs(migrate_story_state(current), current)

    def test_engine_load_state_migrates_legacy_campaign(self):
        legacy_story = StoryState(
            current_chapter_index=3,
            chapters=CAMPAIGN_CHAPTERS[:3],
            transmission_log=(CAMPAIGN_CHAPTERS[0].transmission,),
            completed=True,
        )
        with self.engine.lock:
            legacy_state = self.engine._clone_state(
                ship=self.engine._clone_ship(story=legacy_story)
            )
        ok, msg = self.engine.load_state(legacy_state)
        self.assertTrue(ok)
        story = self.engine.state.ship.story
        self.assertEqual(len(story.chapters), 6)
        self.assertFalse(story.completed)
        self.assertEqual(story.current_chapter_index, 3)
        self.assertEqual(story.current_chapter_id, "act4_hollow_between")

        # Story status exposes the reopened objective
        status = self.engine.story_status()
        self.assertEqual(status["chapter_id"], "act4_hollow_between")

    def test_serialization_roundtrip_preserves_flags_and_ending(self):
        self.engine.make_story_choice("choice_cipher_leak")
        story = self.engine.state.ship.story
        self.assertEqual(story.flags.get("intel_leaked_syndicate"), True)

        restored = ShipState.from_dict(self.engine.state.ship.to_dict())
        self.assertEqual(restored.story.flags, story.flags)
        self.assertIsNone(restored.story.ending_id)

        # Requirements and follow-ups survive the roundtrip
        act5 = [c for c in restored.story.chapters if c.id == "act5_first_voidfarers"][0]
        claim = [c for c in act5.choices if c.id == "choice_claim_title"][0]
        self.assertEqual(claim.requirements.required_flags, ("voidfarer_oath",))
        act1 = [c for c in restored.story.chapters if c.id == "act1_ghost_signal"][0]
        leak = [c for c in act1.choices if c.id == "choice_cipher_leak"][0]
        self.assertIsNotNone(leak.follow_up)
        self.assertIn("skipped", act5.to_dict())

    def test_migrate_empty_chapters_rebuilds_campaign(self):
        from voidfarer.models import StoryState
        from voidfarer.story import CAMPAIGN_CHAPTERS, migrate_story_state
        empty = StoryState(
            campaign_title="The Precursor Cipher",
            current_chapter_index=0,
            chapters=(),
            transmission_log=(),
            completed=False,
        )
        rebuilt = migrate_story_state(empty)
        self.assertEqual(len(rebuilt.chapters), len(CAMPAIGN_CHAPTERS))
        self.assertFalse(rebuilt.completed)


class CampaignDocumentationTest(unittest.TestCase):
    def test_readme_advertises_the_implemented_act_count(self):
        from pathlib import Path
        from voidfarer.story import CAMPAIGN_CHAPTERS

        readme = (Path(__file__).resolve().parent.parent / "README.md").read_text(encoding="utf-8")
        self.assertIn("six-act", readme, "README must not advertise the old five-act campaign")
        self.assertEqual(len(CAMPAIGN_CHAPTERS), 6)

    def test_the_cockpit_doc_matches_the_act_count_too(self):
        # Story F3 fixed the README but the same five-act claim survived here (ADR-475).
        from pathlib import Path

        cockpit = (Path(__file__).resolve().parent.parent / "docs" / "COCKPIT.md").read_text(
            encoding="utf-8")
        self.assertNotIn("five acts", cockpit,
                         "docs/COCKPIT.md must not advertise the old five-act campaign")
        self.assertIn("six acts", cockpit)


class CampaignPlaythroughEndingsTest(unittest.TestCase):
    """Every ending must be reachable through its real gates, not just by setting flags.

    resolve_story_ending is unit-tested elsewhere; this drives the engine exactly as a
    player would - sail to each act's target, orbit the required body, resolve anomalies
    and pick the gated choice, then asserts the ending that actually arrives (ADR-578).
    """

    _PREFS = {
        "ending_first_voidfarer": (
            "choice_vance_telemetry", "choice_salvage_core", "choice_unleash_gateways",
            "choice_first_dive", "choice_swear_oath", "choice_claim_title",
        ),
        "ending_shadow_broker": (
            "choice_cipher_leak", "choice_salvage_core", "choice_unleash_gateways",
            "choice_first_dive", "choice_swear_oath", "choice_sell_echoes",
        ),
        "ending_sentinel": (
            "choice_vance_telemetry", "choice_salvage_core", "choice_unleash_gateways",
            "choice_horizon_witness", "choice_archive_echoes", "choice_charter_delay",
        ),
    }

    @staticmethod
    def _route(engine, target):
        from collections import deque

        start = engine.state.ship.current_system_id
        if start == target:
            return None
        parent = {start: None}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in engine.state.systems[node].connections:
                if nxt in parent or nxt not in engine.state.systems:
                    continue
                parent[nxt] = node
                if nxt == target:
                    path, cur = [], target
                    while parent[cur] is not None:
                        path.append(cur)
                        cur = parent[cur]
                    return path[-1]
                queue.append(nxt)
        return None

    def _play(self, preferred):
        engine = SimulationEngine(seed=42)
        engine.allow_decision_events = False
        engine.pause_time()
        engine.state = engine._clone_state(
            ship=engine._clone_ship(credits=50000, fuel=999)
        )
        wanted = set(preferred)
        for _ in range(200):
            story = engine.state.ship.story
            if story.completed:
                break
            if engine.state.active_anomaly is not None:
                anomaly = engine.state.active_anomaly
                engine.resolve_anomaly(anomaly.choices[-1].choice_id)
                continue
            if engine.state.active_combat is not None:
                engine.combat_action("evasive_burn")
                continue
            chapter = story.chapters[story.current_chapter_index]
            if chapter.target_system_id and                     engine.state.ship.current_system_id != chapter.target_system_id:
                hop = self._route(engine, chapter.target_system_id)
                self.assertIsNotNone(hop, "every act target must be reachable")
                engine.jump(hop)
                continue
            body = getattr(chapter.requirements, "orbit_body_id", None)
            if body and engine.state.ship.orbiting_body_id != body:
                engine.orbit(body)
                continue
            pick = next(
                (choice for choice in chapter.choices if choice.id in wanted), None
            )
            if pick is not None:
                ok, message = engine.make_story_choice(pick.id)
                self.assertTrue(ok, message)
                continue
            for choice in chapter.choices:
                if engine.make_story_choice(choice.id)[0]:
                    break
            else:
                self.fail(f"no viable choice at act {story.current_chapter_index}")
        story = engine.state.ship.story
        self.assertTrue(story.completed, "the campaign must finish")
        return story.ending_id

    def test_the_title_path_reaches_the_first_voidfarer_ending(self):
        self.assertEqual(
            self._play(self._PREFS["ending_first_voidfarer"]),
            "ending_first_voidfarer",
        )

    def test_the_leak_and_sale_path_reaches_the_shadow_broker_ending(self):
        self.assertEqual(
            self._play(self._PREFS["ending_shadow_broker"]),
            "ending_shadow_broker",
        )

    def test_the_quiet_archive_path_reaches_the_sentinel_ending(self):
        self.assertEqual(
            self._play(self._PREFS["ending_sentinel"]),
            "ending_sentinel",
        )


if __name__ == "__main__":
    unittest.main()
