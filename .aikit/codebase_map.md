# Codebase Map & Symbol Catalog 🗺️

> **AUTO-GENERATED & VERIFIED BY `aikit update-kb`**
> This document catalogues source modules, types, and exported functions. See Map Coverage for any stack it does not index.

---

## 📊 Codebase Metrics
- **Total Python Modules**: `340`
- **Total Classes**: `818`
- **Total Top-Level Functions**: `713`
- **Total Class Methods**: `4149`
- **Total Source Lines**: `86860`

## 🧭 Map Coverage
- **Indexed**: python (`340` module(s))
- **Not indexed by this map**: javascript (`4` file(s))

> Only Python symbols are catalogued. A language above is reported as not indexed, never as verified by this map.

---

## 📦 Modules & Exported Symbols

### [`tests/__init__.py`](tests/__init__.py)
> *VoidFarer test suite package.*

**Size**: `1` lines

---

### [`tests/test_active_slot.py`](tests/test_active_slot.py)
> *Unslotted saves follow the active slot instead of clobbering default (ADR-413).*

**Size**: `94` lines

**Classes:**
- `class ActiveSlotTest`
  - Method `.test_an_autosave_after_loading_a_slot_keeps_that_slot_current()`
  - Method `.test_an_autosave_after_loading_the_default_slot_updates_default()`
  - Method `.test_an_explicit_save_switches_the_active_slot()`
  - Method `.test_a_plain_load_uses_the_active_slot()`
  - Method `.test_deleting_the_active_slot_falls_back_to_default()`
  - Method `.test_a_checkpoint_save_does_not_steal_the_active_slot()`

**Functions:**
- `def _engine(seed, credits)`

---

### [`tests/test_adaptive_ui_salvage.py`](tests/test_adaptive_ui_salvage.py)
> *Regression tests for the Windows high-DPI cockpit, derelict salvage,*

**Size**: `213` lines

**Classes:**
- `class TestAdaptiveCockpitAssets`
  - Method `.setUpClass()`
  - Method `.test_css_declares_windows_desktop_profiles()`
  - Method `.test_settings_expose_density_and_scale()`
  - Method `.test_radar_is_dpi_aware_and_mouse_ready()`
  - Method `.test_polling_and_hotkeys_are_guarded()`
- `class TestSalvageModelsAndCatalog`
  - Method `.test_legacy_body_payload_defaults_salvage_flag()`
  - Method `.test_derelict_generation_is_deterministic()`
  - Method `.test_stations_never_generate_derelicts()`
  - Method `.test_sol_has_at_least_one_salvage_site()`
- `class TestExplorationMechanics`
  - Method `.setUp()`
  - Method `._derelict_body()`
  - Method `.test_salvage_rewards_cargo_and_claims_site()`
  - Method `.test_salvage_requires_a_derelict()`
  - Method `.test_unknown_salvage_strategy_is_rejected()`
  - Method `.test_fuel_scoop_refuels_and_heats_reactor()`
  - Method `.test_fuel_scoop_requires_a_scoopable_body()`
  - Method `.test_scoop_yield_scales_with_science_skill()`
  - Method `.test_snapshot_exposes_salvage_and_scoop_hints()`
  - Method `.test_crew_drill_raises_skill_and_spends_credits()`
  - Method `.test_crew_drill_caps_skill()`
- `class TestNewMechanicWiring`
  - Method `.setUpClass()`
  - Method `.test_api_and_cli_expose_the_new_mechanics()`
  - Method `.test_cockpit_exposes_new_action_buttons()`

---

### [`tests/test_agent_play.py`](tests/test_agent_play.py)
> *The headless AI captain must be able to reach and exercise the game without a human.*

**Size**: `3661` lines

**Classes:**
- `class AgentApiCatalogTest`
  - Method `.setUpClass()`
  - Method `.test_catalog_describes_every_post_route()`
  - Method `.test_catalog_fields_match_the_endpoint_contract()`
  - Method `.test_save_family_catalog_includes_slot()`
  - Method `.test_step_is_documented_as_orbit_only()`
  - Method `.test_the_exemption_list_matches_its_pinned_digest()`
  - Method `.test_observations_include_state()`
- `class AgentPlayTest`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.test_catalog_is_served_over_rest()`
  - Method `.test_ai_captain_plays_without_a_human()`
  - Method `.test_every_catalog_action_is_attempted_or_documented()`
  - Method `.test_coverage_gap_detection()`
  - Method `.test_the_engine_state_stays_loadable_after_play()`
- `class AiCaptainTourCoverageTest` - *The fleet and crew alias sub-actions stay reachable from the AI captain.*
  - Method `._captain(state)`
  - Method `.test_station_map_and_wear_mark_match_the_engine()`
  - Method `.test_autostaff_tour_fires_only_when_the_seating_is_not_optimal()`
  - Method `.test_refit_tour_needs_a_dock_a_worn_drone_and_credits()`
  - Method `.test_two_alias_subactions_can_fire_in_one_run()`
- `class _StubClient` - *Minimal API stand-in so play() can be exercised without a server.*
  - Method `.__init__(state)`
  - Method `.get(path)`
  - Method `.post(path, body, headers)`
- `class _RefusingClient`
  - Method `.post(path, body, headers)`
- `class _FailingClient`
  - Method `.post(path, body, headers)`
- `class PlayStepCapTest` - *The CLI honours --steps and says when the runaway guard clamps it (ADR-341).*
  - Method `.test_a_request_beyond_the_guard_is_clamped_and_reported()`
  - Method `.test_a_request_inside_the_guard_runs_in_full_and_is_not_flagged()`
  - Method `.test_the_guard_clears_the_campaign_length_the_last_entries_need()`
  - Method `.test_refusal_count_is_not_truncated_by_the_sample()`
  - Method `.test_total_steps_accumulate_across_play_calls()`
  - Method `.test_error_count_is_not_truncated_by_the_sample()`
- `class TradeVolumeChoiceTest` - *Cargo capacity is volume, so the captain must not buy into a full hold (ADR-343).*
  - Method `._captain(ship, quotes)`
  - Method `.test_a_volume_full_hold_sells_one_unit()`
  - Method `.test_a_volume_full_empty_hold_does_not_attempt_a_buy()`
  - Method `.test_free_volume_buys_on_even_steps_only()`
  - Method `.test_missing_free_volume_falls_back_without_buying_into_a_full_hold()`
  - Method `.test_unquoted_cargo_is_not_offered_to_the_market()`
- `class ContractClaimTourTest` - *Finished contracts are banked, and each contract is claimed at most once (ADR-344).*
  - Method `._captain(contracts)`
  - Method `.test_a_completed_contract_is_offered_for_claim()`
  - Method `.test_no_completed_contract_means_no_claim()`
  - Method `.test_each_completed_contract_is_claimable_once()`
  - Method `.test_the_claim_signature_keys_on_the_contract_id()`
- `class RefusalRetryTest` - *Affordability refusals are retried after a cooldown; hard refusals are not (ADR-345).*
  - Method `._captain(state)`
  - Method `.test_a_credit_gate_may_pass_later()`
  - Method `.test_a_hard_refusal_is_not_retried()`
  - Method `.test_a_retry_stays_suppressed_until_the_cooldown_passes()`
  - Method `.test_fallback_trades_are_capped()`
  - Method `.test_a_gate_that_opens_late_is_retried_on_a_slow_horizon()`
  - Method `.test_a_never_opening_gate_is_still_bounded()`
  - Method `.test_a_hard_refusal_never_schedules_a_retry()`
  - Method `.test_a_success_clears_the_retry_budget()`
  - Method `.test_an_interrupted_story_course_waits_the_cooldown()`
- `class EscortTierTourTest` - *Once an escort is purchased, its role, training, captain and repair are tour steps.*
  - Method `._captain(*, docked, **state)`
  - Method `._ship(**fields)`
  - Method `.test_role_flips_between_screen_and_strike()`
  - Method `.test_a_destroyed_escort_blocks_every_escort_step()`
  - Method `.test_training_needs_a_dock_credits_and_room_to_grow()`
  - Method `.test_a_captain_is_assigned_only_to_an_unstaffed_living_escort()`
  - Method `.test_repair_needs_a_dock_and_real_damage()`
- `class OutpostTierTourTest` - *A founded outpost exposes upgrade, module, crew, repair and specialize steps (ADR-346).*
  - Method `._captain(*, credits, outposts, crew, ships)`
  - Method `._outpost(**fields)`
  - Method `.test_upgrade_cost_matches_the_engine_scale()`
  - Method `.test_build_is_attempted_at_a_buildable_site_even_when_broke()`
  - Method `.test_upgrade_gates_on_level_and_credits()`
  - Method `.test_each_upgrade_level_is_its_own_action()`
  - Method `.test_module_picks_the_cheapest_stack_below_three()`
  - Method `.test_crew_needs_an_active_free_specialist_and_capacity()`
  - Method `.test_repair_needs_damage_and_credits()`
  - Method `.test_specialize_needs_level_three_and_credits()`
- `class CampaignPhaseTest` - *play() resumes the campaign clock and never jumps on an empty tank (ADR-347).*
  - Method `._captain(fuel)`
  - Method `.test_batched_play_calls_continue_the_global_phase()`
  - Method `.test_a_jump_is_attempted_with_fuel()`
  - Method `.test_an_empty_tank_does_not_attempt_a_jump()`
  - Method `.test_the_published_hop_cost_decides_the_attempt()`
- `class OutpostTierEndToEndTest` - *A seeded outpost really is upgraded, fitted, crewed and specialized via the API (ADR-347).*
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.test_the_captain_manages_the_seeded_outpost()`
- `class RepeatableUpkeepTest` - *Refuelling is upkeep, not a once-per-run achievement (ADR-349).*
  - Method `.test_refuel_repeats_only_after_its_cooldown()`
  - Method `.test_it_still_needs_a_first_attempt()`
  - Method `.test_ordinary_routes_keep_one_shot_behaviour()`
- `class PausedClockTest` - *A paused campaign clock is resumed before anything else (ADR-349).*
  - Method `._captain(paused)`
  - Method `.test_a_paused_clock_is_resumed()`
  - Method `.test_a_running_clock_is_left_alone()`
- `class DestroyedHullTest` - *A destroyed hull stops the clock, so the captain claims insurance first (ADR-349).*
  - Method `.test_insurance_is_claimed_before_anything_else()`
  - Method `.test_a_living_hull_does_not_claim_insurance()`
- `class DroneCollectTourTest` - *Drone haul is banked when it exists, and selling to unjam the hold is never capped (ADR-350).*
  - Method `._captain(drones, credits, cargo, free)`
  - Method `._drone(cargo, credits)`
  - Method `.test_yield_is_collected()`
  - Method `.test_no_yield_means_no_collect()`
  - Method `.test_a_full_hold_blocks_indivisible_cargo_but_not_credits()`
  - Method `.test_the_volume_constant_matches_the_catalog()`
  - Method `.test_a_destroyed_hull_collects_nothing()`
  - Method `.test_selling_out_of_a_full_hold_ignores_the_buy_cap()`
- `class ShipModInstallTourTest` - *The captain fits a structural mod, not just removes one (ADR-352).*
  - Method `._captain(*, docked, credits, installed, used)`
  - Method `.test_a_free_slot_is_fitted_with_the_cheapest_affordable_mod()`
  - Method `.test_it_needs_a_dock_and_credits()`
  - Method `.test_a_mod_that_would_overflow_cargo_is_skipped()`
  - Method `.test_an_occupied_slot_is_left_alone()`
  - Method `.test_a_capacity_shedding_mod_is_not_chosen_for_a_full_hold()`
  - Method `.test_each_mod_id_gets_its_own_attempt_slot()`
- `class ReachableMechanicsTourTest` - *Depot, research, fabrication and crew stations stay on the guided tour (ADR-353).*
  - Method `._captain(**state)`
  - Method `.test_deposit_stock_allows_withdraw_and_sell()`
  - Method `.test_withdraw_needs_room_and_stock()`
  - Method `.test_deposit_moves_three_when_stock_allows()`
  - Method `.test_research_queue_skips_active_queued_and_completed()`
  - Method `.test_research_cancel_needs_a_queued_project()`
  - Method `.test_fabrication_targets_hull_then_fuel()`
  - Method `.test_crew_station_maps_the_role_and_skips_committed_specialists()`
  - Method `.test_overhaul_needs_wear_a_dock_and_credits()`
- `class NarrativeAndCrewTourTest` - *Story choices, messaging, shore leave and away recall are reachable (ADR-354).*
  - Method `._captain(**state)`
  - Method `.test_a_ready_chapter_choice_is_taken()`
  - Method `.test_a_completed_or_unready_story_is_left_alone()`
  - Method `.test_a_message_is_sent_to_the_first_correspondent()`
  - Method `.test_shore_leave_waits_for_morale_to_drop()`
  - Method `.test_away_recall_needs_an_active_mission()`
  - Method `.test_surface_operation_follows_landing_directly()`
  - Method `.test_a_used_surface_operation_is_not_repeated()`
- `class CombatPolicyTest` - *Combat is chosen by state, so survival actions and the tactical surface are used (ADR-362).*
  - Method `._captain(**state)`
  - Method `._action(**state)`
  - Method `.test_a_plain_fight_fires_lasers()`
  - Method `.test_a_critical_hull_flees_when_the_tank_allows()`
  - Method `.test_a_damaged_hull_burns_once()`
  - Method `.test_a_hot_reactor_vents_once()`
  - Method `.test_low_shields_absorb_the_barrage()`
  - Method `.test_enemy_engines_are_targeted_when_it_tries_to_evade()`
  - Method `.test_high_enemy_damage_targets_weapons_once()`
  - Method `.test_high_enemy_shields_are_ion_pulsed_once()`
  - Method `.test_a_crippled_enemy_is_boarded_with_a_healthy_marine()`
  - Method `.test_a_tactical_drone_strikes()`
  - Method `.test_a_fuel_less_fight_uses_a_held_decoy()`
  - Method `.test_the_decoy_finishes_an_escape_after_the_burn_is_spent()`
  - Method `.test_the_decoy_waits_while_fuel_can_still_escape()`
  - Method `.test_the_decoy_waits_in_the_mid_band_while_the_burn_is_unspent()`
  - Method `.test_a_hot_but_safe_reactor_uses_point_defense()`
  - Method `.test_a_threatened_hull_attempts_a_bridge_strike()`
- `class CombatGambitPolicyTest` - *The captain recalls an armed escort and spends its once-per-battle gambit (ADR-397).*
  - Method `._captain(**state)`
  - Method `.test_an_armed_local_escort_spends_a_ready_gambit()`
  - Method `.test_a_remote_armed_escort_is_recalled_first()`
  - Method `.test_a_failed_recall_is_not_retried()`
  - Method `.test_a_spent_battle_gambit_is_not_repeated()`
  - Method `.test_the_campaign_spends_the_gambit_once()`
  - Method `.test_an_unarmed_escort_has_no_gambit()`
  - Method `.test_an_engineer_waits_for_hull_damage()`
  - Method `.test_a_pilot_gambit_is_ready_at_the_start_of_a_flight()`
  - Method `.test_a_scientist_needs_enemy_shields()`
  - Method `.test_the_choice_uses_the_gambit_before_routine_fire()`
- `class ReactorDoctrineTest` - *The post-campaign core switches doctrine once instead of reposting its mode (ADR-398).*
  - Method `._captain(modes, current, completed)`
  - Method `.test_a_balanced_core_is_moved_to_economy()`
  - Method `.test_an_economy_core_moves_to_balanced()`
  - Method `.test_a_legacy_list_catalog_still_switches()`
  - Method `.test_a_single_mode_catalog_stays_quiet()`
  - Method `.test_a_missing_catalog_stays_quiet()`
  - Method `.test_the_short_gate_keeps_its_balanced_core()`
  - Method `.test_the_doctrine_changes_once()`
- `class ReactorHeatChainTest` - *A post-story heat spike is vented and the purge damage repaired (ADR-404).*
  - Method `._captain(heat, integrity, tick, last_vent, docked, credits, completed)`
  - Method `.test_a_hot_core_is_vented_after_the_campaign()`
  - Method `.test_a_cool_core_is_never_vented()`
  - Method `.test_a_recharging_coolant_waits()`
  - Method `.test_the_short_gate_never_vents()`
  - Method `.test_purge_damage_is_repaired_at_a_dock()`
  - Method `.test_a_hot_core_is_serviced_at_a_dock()`
  - Method `.test_an_intact_cool_core_is_not_serviced()`
  - Method `.test_the_service_needs_a_dock_and_credits()`
  - Method `.test_the_vent_fires_before_the_tour()`
  - Method `.test_the_repair_fires_after_the_purge()`
- `class PrizeSalePolicyTest` - *A captured prize is sold at a drydock, never the bought escort (ADR-399).*
  - Method `._captain(ships, docked, completed, **state)`
  - Method `.test_a_docked_prize_is_sold()`
  - Method `.test_an_undocked_captain_reaches_a_station_first()`
  - Method `.test_the_bought_escort_is_never_sold()`
  - Method `.test_every_prize_is_sold()`
  - Method `.test_prizes_are_sold_before_the_squadron_is_decommissioned()`
  - Method `.test_a_banked_squadron_is_decommissioned_for_scrap()`
  - Method `.test_a_short_corps_keeps_its_hulls()`
  - Method `.test_nothing_sells_before_the_campaign()`
- `class SmuggleCordonPolicyTest` - *The post-story captain runs one real contraband cordon (ADR-400).*
  - Method `._captain(cargo, docked, completed, **state)`
  - Method `.test_the_cheapest_contraband_lot_is_bought_at_a_dock()`
  - Method `.test_an_undocked_captain_does_not_buy()`
  - Method `.test_nothing_is_bought_before_the_campaign()`
  - Method `.test_a_held_lot_jumps_at_the_quoted_cordon()`
  - Method `.test_a_short_tank_refuels_before_the_cordon_run()`
  - Method `.test_a_cordon_with_no_adjacent_quotes_repositions_out()`
  - Method `.test_the_run_is_capped()`
  - Method `.test_an_empty_tank_does_not_burn_the_cap_on_an_unquoted_lane()`
  - Method `.test_a_resolved_interdiction_ends_the_run()`
  - Method `.test_a_lost_lot_ends_the_run()`
  - Method `.test_the_lookout_picks_the_risk_cordon_before_a_generic_jump()`
- `class FallbackJumpRotationTest` - *The off-objective jump rotates across lanes instead of ping-ponging (ADR-401).*
  - Method `._captain(connections, costs, fuel, completed)`
  - Method `.test_three_cadence_jumps_use_three_lanes()`
  - Method `.test_the_first_jump_keeps_its_historic_slot()`
  - Method `.test_the_short_gate_keeps_the_frozen_slot()`
  - Method `.test_unaffordable_lanes_are_skipped()`
  - Method `.test_off_cadence_steps_do_not_jump()`
- `class WreckDismissalPolicyTest` - *A destroyed escort is decommissioned so its officer is released (ADR-402).*
  - Method `._captain(ships, completed)`
  - Method `.test_a_destroyed_escort_is_decommissioned()`
  - Method `.test_a_live_escort_is_kept()`
  - Method `.test_a_destroyed_prize_is_left_to_the_sale()`
  - Method `.test_the_decommission_happens_once()`
  - Method `.test_nothing_is_dismissed_before_the_campaign()`
- `class StoryTravelTourTest` - *Story-directed travel and orbit survive the stay-until-resolved hold (ADR-360).*
  - Method `._captain(**state)`
  - Method `.test_a_ready_chapter_is_resolved_before_a_dock_trip()`
  - Method `.test_an_orbit_chapter_re_orbits_a_body_it_left()`
  - Method `.test_story_travel_needs_the_whole_route_plus_a_reserve()`
  - Method `.test_story_travel_waits_for_combat_transit_and_anomalies()`
  - Method `.test_story_navigation_retries_but_generic_navigation_stays_one_shot()`
  - Method `.test_shared_routes_key_de_duplication_on_the_sub_action()`
- `class VoidTraversalTourTest` - *The Act IV void beat dives, emerges and still resolves the chapter (ADR-366).*
  - Method `._captain(**state)`
  - Method `.test_the_oath_beat_dives_to_the_cheapest_lane_once()`
  - Method `.test_no_dive_off_the_required_horizon()`
  - Method `.test_no_dive_with_thin_shields_hull_or_tank()`
  - Method `.test_a_traversal_time_steps_then_emerges()`
  - Method `.test_the_chapter_resolves_after_emergence()`
- `class SupplyTourTest` - *The captain buys a station consumable and uses it when hurt (ADR-367).*
  - Method `._captain(**state)`
  - Method `.test_a_docked_captain_buys_one_repair_paste()`
  - Method `.test_the_purchase_uses_the_published_catalog_price()`
  - Method `.test_the_decoy_is_bought_at_a_late_dock_after_the_tour()`
  - Method `.test_a_refused_refill_waits_for_its_cooldown()`
  - Method `.test_a_consumable_is_never_traded_as_a_commodity()`
  - Method `.test_the_second_purchase_is_a_decoy()`
  - Method `.test_each_supply_item_has_its_own_purchase_signature()`
  - Method `.test_an_unaffordable_decoy_is_skipped()`
  - Method `.test_no_purchase_without_a_dock_credits_or_hold_space()`
  - Method `.test_a_hurt_captain_uses_the_held_paste()`
  - Method `.test_no_use_when_healthy_empty_or_in_combat()`
- `class MarineCrewTest` - *The captain hires a marine so boarding is reachable (ADR-375).*
  - Method `._captain(**state)`
  - Method `.test_one_builder_hires_the_pilot_then_the_marine()`
  - Method `.test_no_crew_hire_when_both_are_aboard_undocked_or_poor()`
  - Method `.test_the_recruit_route_is_keyed_by_role()`
- `class MessageTreePolicyTest` - *The captain resolves a live message-tree branch instead of only reading it (ADR-378).*
  - Method `._captain(messages)`
  - Method `.test_the_first_pending_branch_is_chosen()`
  - Method `.test_a_read_but_unresolved_branch_is_still_chosen()`
  - Method `.test_plain_mail_is_read_by_state_without_starving_the_branch()`
  - Method `.test_a_plain_message_is_still_marked_read()`
  - Method `.test_the_mail_followup_reads_before_it_sends()`
  - Method `.test_a_resolved_branch_is_not_chosen_again()`
  - Method `.test_each_tree_node_is_keyed_by_its_message_id()`
- `class ShipyardChassisTourTest` - *The captain commissions a fitting hull once the treasury can afford one (ADR-379).*
  - Method `._captain(**state)`
  - Method `.test_a_fitting_affordable_hull_is_commissioned()`
  - Method `.test_the_cheapest_fitting_hull_wins()`
  - Method `.test_a_cheap_hull_that_cannot_fit_the_hold_is_skipped()`
  - Method `.test_it_waits_for_the_campaign_to_complete()`
  - Method `.test_it_needs_a_dock_credits_reserve_and_hold_space()`
  - Method `.test_the_current_class_is_not_rebought()`
  - Method `.test_the_commission_is_one_shot()`
- `class TradeAutomationPolicyTest` - *The captain arms the docked broker, lets it trade, then stands it down (ADR-380).*
  - Method `._captain(**state)`
  - Method `.test_the_cheapest_quote_is_armed_at_a_post_story_dock()`
  - Method `.test_no_arming_before_act_vi_without_a_dock_quote_or_credits()`
  - Method `.test_a_traded_broker_is_stood_down()`
  - Method `.test_an_armed_broker_gets_one_tick_and_then_stands_down()`
  - Method `.test_a_full_hold_waits_for_the_sell_fallback()`
  - Method `.test_both_switch_directions_are_separate_signatures()`
- `class QuantumFreightTourTest` - *The captain ships cargo down the quantum lane and arms auto-freight (ADR-381).*
  - Method `._captain(report, **state)`
  - Method `._report(routes)`
  - Method `.test_the_best_positive_route_is_placed()`
  - Method `.test_no_lane_without_a_dock_story_or_positive_route()`
  - Method `.test_a_refused_or_unaffordable_fee_is_skipped()`
  - Method `.test_the_automation_is_armed_after_the_manual_order()`
  - Method `.test_the_automation_is_stood_down_after_an_order_or_its_window()`
  - Method `.test_both_quantum_routes_are_keyed()`
- `class FleetPatrolTourTest` - *The captain patrols an escort on a connected lane and recalls it (ADR-382).*
  - Method `._captain(**state)`
  - Method `.test_a_local_escort_patrols_the_first_connection()`
  - Method `.test_a_detached_escort_is_recalled_first()`
  - Method `.test_a_destroyed_or_absent_escort_is_ignored()`
  - Method `.test_no_patrol_before_act_vi()`
  - Method `.test_patrol_and_recall_are_separate_signatures()`
- `class AwayRecallPolicyTest` - *An active expedition is recalled before a transit tick can resolve it (ADR-384).*
  - Method `._captain(**state)`
  - Method `.test_the_first_expedition_is_protected_so_it_can_finish()`
  - Method `.test_a_later_expedition_is_recalled_before_transit()`
  - Method `.test_no_recall_without_an_active_mission()`
  - Method `.test_recall_is_one_shot_per_mission()`
  - Method `.test_each_mission_is_keyed_by_its_id()`
- `class AllyFormationPolicyTest` - *The captain hails a captain to trust 50 and forms the alliance (ADR-385).*
  - Method `._captain(**state)`
  - Method `.test_the_most_trusted_non_ally_is_hailed_until_fifty()`
  - Method `.test_trust_fifty_forms_the_alliance()`
  - Method `.test_an_already_allied_captain_is_skipped()`
  - Method `.test_no_hailing_before_act_vi()`
  - Method `.test_each_captain_is_keyed_by_its_id()`
- `class MessagesSendPolicyTest` - *The captain sends one quantum report after the campaign (ADR-386).*
  - Method `._captain(**state)`
  - Method `.test_the_first_correspondent_receives_a_report()`
  - Method `.test_a_captain_name_is_the_fallback_recipient()`
  - Method `.test_no_recipient_or_pre_story_run_sends_nothing()`
  - Method `.test_the_report_is_sent_once()`
- `class ShipyardSellPolicyTest` - *The captain trades in a safe equipped upgrade after the campaign (ADR-387).*
  - Method `._captain(**state)`
  - Method `.test_a_safe_equipped_upgrade_is_traded_in()`
  - Method `.test_cargo_and_fuel_capacity_upgrades_are_kept()`
  - Method `.test_a_low_tank_waits_for_the_refuel()`
  - Method `.test_it_needs_a_dock_and_the_campaign_to_be_finished()`
  - Method `.test_the_trade_in_is_one_shot_per_slot()`
  - Method `.test_each_slot_is_keyed_by_its_name()`
- `class CrewDismissPolicyTest` - *The captain trims redundant unassigned crew after the campaign (ADR-388).*
  - Method `._captain(crew, **state)`
  - Method `._member(crew_id, skill, station, role, specialty)`
  - Method `.test_the_weakest_duplicate_is_dismissed_first()`
  - Method `.test_two_of_each_role_are_kept()`
  - Method `.test_stationed_and_assigned_crew_are_never_dismissed()`
  - Method `.test_it_needs_the_campaign_finished()`
  - Method `.test_each_crew_member_is_keyed_by_id()`
- `class OutpostSupplyLinkPolicyTest` - *The captain founds a second outpost and links its supply (ADR-390).*
  - Method `._captain(**state)`
  - Method `.test_the_current_eligible_body_is_built_first()`
  - Method `.test_an_ineligible_body_is_orbited_next()`
  - Method `.test_the_second_body_is_orbited_after_the_first_build()`
  - Method `.test_an_orbited_candidate_is_not_orbited_again()`
  - Method `.test_an_orbited_candidate_can_still_be_built_on()`
  - Method `.test_two_unlinked_outposts_are_linked()`
  - Method `.test_the_link_is_one_shot()`
  - Method `.test_it_needs_the_campaign_credits_and_mastery()`
  - Method `.test_another_systems_outpost_does_not_count()`
- `class MegastructureRestorePolicyTest` - *The captain restores an ancient structure after the campaign (ADR-391).*
  - Method `._captain(**state)`
  - Method `.test_a_restorable_orbited_structure_is_restored()`
  - Method `.test_a_completed_structure_is_skipped_for_the_next_candidate()`
  - Method `.test_a_plain_body_orbits_the_first_restorable_type()`
  - Method `.test_a_probed_body_is_not_orbited_twice()`
  - Method `.test_the_probe_budget_bounds_an_exhausted_system()`
  - Method `.test_an_unaffordable_restore_waits()`
  - Method `.test_it_needs_the_campaign_and_a_candidate()`
  - Method `.test_the_restore_is_one_shot()`
- `class RelicFusionPolicyTest` - *The captain fuses the lowest complete relic set after the campaign (ADR-392).*
  - Method `._captain(relics, **state)`
  - Method `._relics(rarity, count)`
  - Method `.test_three_commons_are_fused()`
  - Method `.test_the_lowest_complete_rarity_wins()`
  - Method `.test_legendary_relics_never_fuse()`
  - Method `.test_no_fusion_before_the_campaign_or_without_a_set()`
  - Method `.test_the_fusion_is_one_shot()`
- `class OverhaulServicePolicyTest` - *The captain scrubs frame wear at a drydock after the campaign (ADR-393).*
  - Method `._captain(**state)`
  - Method `.test_a_worn_docked_frame_is_overhauled()`
  - Method `.test_a_pristine_frame_needs_no_service()`
  - Method `.test_it_needs_a_dock_and_the_service_fee()`
  - Method `.test_it_waits_for_the_campaign_to_complete()`
  - Method `.test_the_overhaul_is_one_shot()`
- `class FabricateFieldRepairPolicyTest` - *The captain fabricates field repairs from titanium after the campaign (ADR-394).*
  - Method `._captain(**state)`
  - Method `.test_a_hurt_hull_gets_a_patch_kit()`
  - Method `.test_a_low_tank_gets_a_fuel_cell_when_the_hull_is_whole()`
  - Method `.test_a_full_ship_or_empty_hold_fabricates_nothing()`
  - Method `.test_it_waits_for_the_campaign()`
  - Method `.test_one_success_per_campaign_is_enough()`
- `class ReconstructWarRecoveryTest` - *The captain rebuilds a devastated inhabited world in the current system (ADR-395).*
  - Method `._captain(**state)`
  - Method `.test_the_worst_devastated_world_is_orbited()`
  - Method `.test_an_orbited_world_is_rebuilt_with_credits()`
  - Method `.test_a_landed_world_is_rebuilt_in_place()`
  - Method `.test_uninhabited_or_whole_worlds_are_ignored()`
  - Method `.test_it_needs_the_reconstruction_fee()`
  - Method `.test_the_rebuild_is_one_shot()`
- `class SalvageScoopProspectingTest` - *The captain prospects a derelict and scoops fuel after the campaign (ADR-396).*
  - Method `._captain(**state)`
  - Method `.test_the_mirrored_body_type_sets_match_the_engine()`
  - Method `.test_a_derelict_candidate_is_probed_after_the_campaign()`
  - Method `.test_excluded_and_dockable_bodies_are_never_probed()`
  - Method `.test_a_probed_derelict_moves_to_the_next_candidate()`
  - Method `.test_the_probe_is_capped()`
  - Method `.test_a_claimed_derelict_is_not_probed_again()`
  - Method `.test_a_detected_site_is_claimed_even_after_a_salvage()`
  - Method `.test_a_detected_site_is_claimed_cautiously()`
  - Method `.test_a_detected_site_is_left_alone_once_the_milestone_is_banked()`
  - Method `.test_a_low_tank_orbits_a_scoopable_body()`
  - Method `.test_a_healthy_tank_does_not_scoop()`
  - Method `.test_an_available_scoop_here_is_claimed_directly()`
  - Method `.test_a_derelict_under_the_ship_is_claimed()`
  - Method `.test_the_last_probe_is_still_claimed_at_the_limit()`
  - Method `.test_the_scoop_is_one_shot_once_it_succeeds()`
  - Method `.test_nothing_prospects_before_the_campaign()`
- `class AnomalyPolicyTest` - *The captain picks an anomaly check that passes (ADR-372).*
  - Method `._captain(choices, encounter_actions)`
  - Method `.test_a_ready_check_beats_the_first_failing_choice()`
  - Method `.test_without_a_ready_check_the_lowest_threshold_wins()`
  - Method `.test_without_the_payload_the_lowest_threshold_is_used()`
  - Method `.test_no_choices_does_not_post_an_anomaly()`
- `class WarSupportStateTest` - *A live war is supported from state, not from a tour slot that can miss (ADR-371).*
  - Method `._captain(wars, attempted)`
  - Method `.test_an_active_war_is_supported_immediately()`
  - Method `.test_a_supported_war_is_not_supported_twice()`
  - Method `.test_a_finished_war_is_ignored()`
- `class MedalStopCountsWholeRosterTest` - *The decorated-crew stop counts medals the roster holds, not only deployable rows (ADR-447).*
  - Method `._captain(crew, outposts)`
  - Method `.test_a_stationed_medal_holder_counts_toward_the_stop()`
- `class AiPlayToolArgsTest`
  - Method `.test_rejects_non_positive_steps()`
- `class HuntFuelRefuelBoundTest` - *The hunt's live scoop tap honours the refuel bound its docstring promises (ADR-452).*
  - Method `._captain(refuels)`
  - Method `.test_a_live_tap_below_the_limit_scoops()`
  - Method `.test_a_live_tap_stops_at_the_refuel_limit()`
- `class QuantumJamSaleQuoteShapeTest` - *The jam sale reads quotes in both snapshot shapes, like _trade_choice (ADR-455).*
  - Method `._captain(quotes)`
  - Method `._list_quotes()`
  - Method `.test_a_jammed_hold_sells_from_a_list_snapshot()`
  - Method `.test_a_jammed_hold_sells_from_a_map_snapshot()`
- `class ReconstructStoryGateTest` - *The rebuild policy waits for the finished story like every sibling (ADR-395).*
  - Method `._captain(completed, orbited)`
  - Method `.test_a_devastated_world_is_rebuilt_after_the_campaign()`
  - Method `.test_nothing_is_rebuilt_inside_the_gate()`
- `class DroneCollectMixedHaulTest` - *Credits bank from a mixed haul even when the hold cannot take the cargo (ADR-350).*
  - Method `._captain(drones, free)`
  - Method `._drone(cargo, credits)`
  - Method `.test_a_mixed_haul_banks_credits_from_a_full_hold()`
  - Method `.test_a_cargo_haul_with_no_credits_still_waits_for_volume()`
- `class RoomyHoldTakesCheapestModTest` - *The capacity-safe shipmod preference applies only to a tight hold (ADR-352).*
  - Method `._captain(used, capacity)`
  - Method `.test_a_roomy_hold_takes_the_cheapest_affordable_mod()`
  - Method `.test_a_tight_hold_still_prefers_the_capacity_safe_mod()`

---

### [`tests/test_ai_and_calendar.py`](tests/test_ai_and_calendar.py)
> *Regression tests for adaptive enemy AI, expanded systems, and calendar dates.*

**Size**: `214` lines

**Classes:**
- `class TestAdaptiveEnemyAI`
  - Method `.test_defensive_profile_braces_against_player_combo()`
  - Method `.test_opportunist_executes_wounded_player()`
  - Method `.test_adaptive_profile_disrupts_high_combo()`
  - Method `.test_warlord_regenerates_when_wounded()`
  - Method `.test_warlord_skips_nanite_when_shields_are_down()`
  - Method `.test_generated_enemies_carry_ai_profile_and_intent()`
  - Method `.test_ai_fields_round_trip_through_save_data()`
  - Method `._combat_engine(intent, profile, player_combo)`
  - Method `.test_brace_reduces_player_strike_damage()`
  - Method `.test_execute_increases_counter_battery_damage()`
  - Method `.test_evade_can_make_player_strike_miss()`
  - Method `.test_ai_chooses_next_intent_from_player_combo()`
- `class TestExpandedGalaxy`
  - Method `.test_every_system_has_at_least_five_planets_and_a_station()`
  - Method `.test_sol_station_id_remains_stable()`
- `class TestCalendarDate`
  - Method `.test_initial_calendar_date()`
  - Method `.test_calendar_date_advances_and_rolls_over_months()`
  - Method `.test_time_payload_exposes_date()`
  - Method `.test_engine_tick_updates_calendar_date()`

---

### [`tests/test_ai_burn_cells.py`](tests/test_ai_burn_cells.py)
> *The headless AI captain exercises the fuel-cell burn, so the mechanics gate covers it.*

**Size**: `45` lines

**Classes:**
- `class TestAiBurnCells`
  - Method `.test_a_played_game_burns_a_cell_through_the_engineering_action()`

---

### [`tests/test_alliances.py`](tests/test_alliances.py)
> *Faction alliances: formation rules, allied patrols and the command-card wiring.*

**Size**: `40` lines

**Classes:**
- `class FactionAllianceTest`
  - Method `.setUp()`
  - Method `.test_alliance_requires_standing_and_forms_once()`
  - Method `.test_allied_territory_reduces_pirate_risk()`

---

### [`tests/test_api_client_retry.py`](tests/test_api_client_retry.py)
> *The agent client survives one transport hiccup without failing the campaign (ADR-473).*

**Size**: `70` lines

**Classes:**
- `class _Response`
  - Method `.__init__(payload, status)`
  - Method `.__enter__()`
  - Method `.__exit__(*exc_info)`
- `class ApiClientRetryTest` - *A loaded machine must not read as an engine error (ADR-473).*
  - Method `.test_a_single_timeout_is_retried()`
  - Method `.test_two_failures_still_report_the_transport_error()`
  - Method `.test_an_http_error_is_not_retried()`

---

### [`tests/test_api_type_sweep.py`](tests/test_api_type_sweep.py)
> *The API type sweep fills every field and fails on a 5xx answer (ADR-480).*

**Size**: `78` lines

**Classes:**
- `class ApiTypeSweepTest`
  - Method `.test_every_mode_fills_every_declared_field()`
  - Method `.test_the_modes_include_types_guards_exist_for()`
  - Method `.test_sweep_reports_500s()`
  - Method `.test_sweep_reports_dropped_connections()`
  - Method `.test_sweep_passes_when_every_route_refuses()`
  - Method `.test_an_unreadable_catalog_fails_the_sweep()`
  - Method `.test_json_mode_reports_the_verdict()`

---

### [`tests/test_append_log.py`](tests/test_append_log.py)
> *append_log is the one flight-log append adapter (ADR-553).*

**Size**: `41` lines

**Classes:**
- `class TestAppendLog`
  - Method `.test_appends_in_order()`
  - Method `.test_accepts_several_lines_at_once()`
  - Method `.test_keeps_the_newest_lines_at_the_limit()`
  - Method `.test_matches_the_legacy_inline_idiom()`
  - Method `.test_an_empty_log_starts_with_the_new_line()`

---

### [`tests/test_archetypes.py`](tests/test_archetypes.py)
> *Quick-start archetypes: one choice gives a coherent skill spread and starting loadout.*

**Size**: `76` lines

**Classes:**
- `class ArchetypeCatalogTest`
  - Method `.test_every_archetype_spends_exactly_the_creation_budget()`
  - Method `.test_the_snapshot_lists_the_archetypes_for_the_creation_screen()`
- `class ArchetypeLoadoutTest`
  - Method `.test_vanguard_keeps_the_academy_and_the_default_ship()`
  - Method `.test_merchant_gets_a_bigger_hold_a_trade_pact_and_skips_the_academy()`
  - Method `.test_smuggler_runs_silent_with_sensor_heavy_power_and_one_contraband_unit()`
  - Method `.test_an_unknown_archetype_is_refused()`
  - Method `.test_no_archetype_is_unchanged_default_start()`

**Functions:**
- `def _start(archetype)`

---

### [`tests/test_arrive_now.py`](tests/test_arrive_now.py)
> *ARRIVE NOW steps a sublight transit to its arrival tick and stops at the first interruption.*

**Size**: `56` lines

**Classes:**
- `class ArriveNowTest`
  - Method `.test_steps_to_arrival_and_enters_orbit()`
  - Method `.test_stops_after_one_tick_when_an_encounter_locks_flight()`
  - Method `.test_refused_when_not_in_transit()`
  - Method `.test_it_is_reachable_as_a_flight_action()`

**Functions:**
- `def _in_transit()`

---

### [`tests/test_atomic_backup.py`](tests/test_atomic_backup.py)
> *The shadow backup is an atomic rename, not a second file copy (ADR-419).*

**Size**: `90` lines

**Classes:**
- `class AtomicBackupTest`
  - Method `.test_save_does_not_copy_the_previous_file()`
  - Method `.test_the_backup_holds_the_previous_save()`
  - Method `.test_a_first_save_writes_no_backup()`
  - Method `.test_a_failed_install_leaves_the_previous_state_recoverable()`
  - Method `.test_the_save_round_trips_named_slots()`

**Functions:**
- `def _engine(seed, credits)`

---

### [`tests/test_auto_staff.py`](tests/test_auto_staff.py)
> *AUTO-STAFF seats the best matching officer at every bridge station in one action.*

**Size**: `94` lines

**Classes:**
- `class AutoStaffTest`
  - Method `.test_each_role_takes_its_station()`
  - Method `.test_the_most_skilled_matching_officer_wins_and_the_injured_are_skipped()`
  - Method `.test_a_worse_manual_assignment_is_replaced_and_a_quartermaster_has_no_station()`
  - Method `.test_already_optimal_changes_nothing_and_says_so()`
  - Method `.test_it_is_reachable_as_a_crew_action()`
- `class AutoStaffCliTest`
  - Method `.test_crew_autostaff_seats_officers_and_persists()`

**Functions:**
- `def _crew(role, index, skill, status, station)`
- `def _engine(*crew)`
- `def _stations(engine)`

---

### [`tests/test_away_missions.py`](tests/test_away_missions.py)
> *Away-team expeditions: catalog, deterministic outcomes, injuries, XP, parity and saves.*

**Size**: `307` lines

**Classes:**
- `class AwayCatalogTest`
  - Method `.test_catalog_has_multiple_distinct_missions()`
  - Method `.test_auto_team_prefers_matching_specialty_and_excludes_assigned()`
  - Method `.test_risk_falls_with_specialist_skill_and_rises_with_hazards()`
  - Method `.test_resolution_is_deterministic_and_reports_outcome()`
  - Method `._body()`
- `class AwayEngineTest`
  - Method `.setUp()`
  - Method `._launch_any()`
  - Method `.test_report_lists_body_missions_and_crew()`
  - Method `.test_launch_assigns_an_uninjured_team_and_persists()`
  - Method `.test_launch_rejects_injured_team_and_combat()`
  - Method `.test_tick_resolves_success_and_awards_cargo_or_credits()`
  - Method `.test_tick_failure_injures_crew_and_blocks_their_bonus()`
  - Method `.test_recall_returns_crew_without_reward()`
  - Method `.test_injuries_recover_and_medic_speeds_it()`
  - Method `.test_crew_xp_promotes_skill_and_keeps_remainder()`
  - Method `.test_old_saves_default_new_fields()`
  - Method `.test_mission_round_trip()`
- `class AwayParityTest`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, payload)`
  - Method `.test_rest_report_and_launch()`
  - Method `.test_cli_lists_away_teams()`

**Functions:**
- `def _crew(member_id, role, skill, specialty, injury)`

---

### [`tests/test_away_rotation.py`](tests/test_away_rotation.py)
> *The post-story captain keeps away teams deployed (ADR-433).*

**Size**: `123` lines

**Classes:**
- `class AwayRotationPolicyTest`
  - Method `.test_an_available_mission_is_launched_after_the_campaign()`
  - Method `.test_the_first_available_mission_wins()`
  - Method `.test_nothing_launches_before_the_campaign()`
  - Method `.test_an_active_mission_is_waited_on()`
  - Method `.test_the_target_stops_the_rotation()`
  - Method `.test_a_worked_or_unstaffable_mission_is_skipped()`
  - Method `.test_a_refused_pair_is_not_retried()`
  - Method `.test_the_target_matches_the_codex_milestone()`
- `class AwayRecallGuardTest`
  - Method `.test_the_rotation_protects_its_single_mission_from_recall()`
  - Method `.test_a_second_mission_is_still_recalled()`

**Functions:**
- `def _captain(available, missions, stat, story, done, body)`
- `def _mission(mission_id, **fields)`

---

### [`tests/test_background_aliases.py`](tests/test_background_aliases.py)
> *Every origin name the creation screen has ever offered grants its origin training.*

**Size**: `39` lines

**Classes:**
- `class TestBackgroundAliases`
  - Method `.test_legacy_dropdown_names_resolve_to_their_catalog_origins()`
  - Method `.test_aliases_grant_the_same_training_as_the_catalog_name()`
  - Method `.test_every_catalog_origin_still_resolves_by_id_and_by_display_name()`
  - Method `.test_a_genuinely_custom_origin_still_grants_nothing()`

---

### [`tests/test_balance_tuning_stage3.py`](tests/test_balance_tuning_stage3.py)
> *Stage 3 balance tuning proofs (M3-M6): DATA tables the game reads.*

**Size**: `63` lines

**Classes:**
- `class BalanceTuningStage3Test`
  - Method `.test_execute_multiplier_tuned()`
  - Method `.test_tachyon_damage_tuned()`
  - Method `.test_jump_encounter_rates_tuned()`
  - Method `.test_pirate_haven_bonus_tuned()`
  - Method `.test_threat_one_toll_capped()`
  - Method `.test_research_base_gain_tuned()`

---

### [`tests/test_batch_launchers.py`](tests/test_batch_launchers.py)
> *Regression tests for the Windows batch launchers (``play.bat``, ``voidfarer.bat``).*

**Size**: `90` lines

**Classes:**
- `class TestReadmeColdStartAccuracy` - *Hand-maintained README counts must match the repository layout.*
  - Method `.test_tree_suite_count_matches_tests_dir()`
  - Method `.test_readme_teaches_the_real_aikit_binary()`
  - Method `.test_readme_world_counts_match_the_generated_galaxy()`
- `class TestLauncherLineEndings` - *cmd.exe parses CRLF batches reliably; lone LF endings can abort a script mid-file.*
  - Method `._assert_crlf(path)`
  - Method `.test_play_bat_uses_crlf_line_endings()`
  - Method `.test_voidfarer_bat_uses_crlf_line_endings()`
- `class TestLauncherMenu` - *The interactive mission menu must survive its ASCII banner and exit cleanly.*
  - Method `.test_menu_choice_zero_renders_and_exits_cleanly()`

---

### [`tests/test_boarding_odds.py`](tests/test_boarding_odds.py)
> *Boarding odds are published from the same formula the engine rolls (ADR-547).*

**Size**: `127` lines

**Classes:**
- `class BoardingChanceFormulaTest`
  - Method `.test_the_formula_matches_the_engine_constants()`
  - Method `.test_the_chance_caps_at_ninety_two_percent()`
  - Method `.test_a_tougher_hull_lowers_the_chance()`
- `class PublishedOddsTest`
  - Method `.test_the_snapshot_publishes_the_same_chance()`
  - Method `.test_the_state_machine_publishes_the_same_chance()`
  - Method `.test_no_marine_means_no_published_chance()`
  - Method `.test_an_injured_marine_is_named_in_the_reason()`
  - Method `.test_shields_up_blocks_boarding()`
  - Method `.test_the_cli_status_prints_the_published_odds()`
- `class EngineRollTest`
  - Method `.test_the_engine_boards_when_the_shared_chance_succeeds()`
  - Method `.test_the_engine_is_repelled_when_the_shared_chance_fails()`

**Functions:**
- `def _combat(hull, max_hull, shield)`
- `def _marine(skill, **fields)`
- `def _engine(combat, crew)`

---

### [`tests/test_body_target_hotkeys.py`](tests/test_body_target_hotkeys.py)
> *Keyboard targeting: comma and period cycle the selected radar body, and the reference lists them.*

**Size**: `34` lines

**Classes:**
- `class TestBodyTargetHotkeys`
  - Method `.test_hotkeys_call_the_cycler_with_a_direction()`
  - Method `.test_cycler_orders_bodies_by_orbit_and_wraps()`
  - Method `.test_only_the_orbit_view_is_affected()`
  - Method `.test_the_controls_reference_documents_the_keys()`

---

### [`tests/test_cadet_guide_facade.py`](tests/test_cadet_guide_facade.py)
> *The narrative facade reports the cadet guide payload without changing the pair contract (ADR-559).*

**Size**: `55` lines

**Classes:**
- `class TestNarrativeReport`
  - Method `.test_the_report_returns_the_engine_guidance()`
  - Method `.test_the_two_tuple_contract_is_unchanged()`
  - Method `.test_other_actions_carry_no_guidance()`
  - Method `.test_an_unknown_action_is_refused()`

**Functions:**
- `def _engine()`
- `def _advance_to_power(engine)`

---

### [`tests/test_cadet_guide_surface.py`](tests/test_cadet_guide_surface.py)
> *The guide payload crosses REST and the cockpit lands on the named surface (ADR-559).*

**Size**: `123` lines

**Classes:**
- `class TestGuideTransport`
  - Method `.setUp()`
  - Method `.tearDown()`
  - Method `._post(path, payload)`
  - Method `.test_the_guide_response_carries_its_guidance()`
  - Method `.test_other_narrative_actions_carry_no_guidance_key()`
- `class TestCockpitGuideWiring`
  - Method `.test_the_handler_consumes_the_guidance_tab()`
  - Method `.test_reactor_guidance_expands_and_scrolls_the_strip()`
  - Method `.test_every_guide_press_logs_its_own_line()`
  - Method `.test_the_static_reward_matches_step_one()`

**Functions:**
- `def _engine()`
- `def _advance_to_power(engine)`

---

### [`tests/test_cadet_protection.py`](tests/test_cadet_protection.py)
> *Cadet grace: secure systems stay calm through the academy and the first jumps (ADR-468).*

**Size**: `73` lines

**Classes:**
- `class CadetProtectionTest`
  - Method `.test_secure_system_raises_no_pirates_while_the_academy_runs()`
  - Method `.test_the_first_three_post_academy_jumps_stay_calm()`
  - Method `.test_the_grace_ends_after_three_jumps()`
  - Method `.test_the_academy_calms_a_hostile_faction_interception()`
  - Method `.test_a_hostile_faction_interception_returns_after_the_grace()`

**Functions:**
- `def _jump(skip_academy, jumps)`
- `def _hostile_jump(skip_academy, jumps)`

---

### [`tests/test_canvas_font_floor.py`](tests/test_canvas_font_floor.py)
> *Canvas text meets the same 12px readability floor the DOM audit enforces.*

**Size**: `34` lines

**Classes:**
- `class TestCanvasFontFloor`
  - Method `.test_no_canvas_font_in_the_cockpit_script_is_below_12px()`
  - Method `.test_no_canvas_font_in_the_surface_map_is_below_12px()`
  - Method `.test_the_surface_callout_box_is_tall_enough_for_two_12px_lines()`

**Functions:**
- `def _sizes(name)`

---

### [`tests/test_captain_gambit.py`](tests/test_captain_gambit.py)
> *Captain's Gambit: once-per-battle role actions scaled by captain skill.*

**Size**: `165` lines

**Classes:**
- `class CaptainGambitTest`
  - Method `._engine(role, skill)`
  - Method `.test_gambit_effects_scale_with_captain_skill()`
  - Method `.test_engineer_repairs_the_flagship_hull()`
  - Method `.test_medic_repairs_the_local_escort_wing()`
  - Method `.test_quartermaster_restores_escort_shields()`
  - Method `.test_pilot_adds_evasion_for_the_battle()`
  - Method `.test_scientist_drains_enemy_shields()`
  - Method `.test_marine_cuts_enemy_firepower()`
  - Method `.test_gambit_is_once_per_battle()`
  - Method `.test_gambit_state_survives_combat_action()`
  - Method `.test_gambit_requires_a_local_captain()`
  - Method `.test_gambit_fields_round_trip_and_legacy_defaults()`
  - Method `.test_medic_gambit_does_not_revive_a_destroyed_escort()`

---

### [`tests/test_captain_progression.py`](tests/test_captain_progression.py)
> *Escort captain progression: stored skill, scaling bonuses and battle XP.*

**Size**: `120` lines

**Classes:**
- `class CaptainSkillMathTest`
  - Method `.test_skill_zero_is_legacy_neutral_and_ten_is_capped()`
  - Method `.test_skill_scales_damage_evasion_and_upkeep_discount()`
  - Method `.test_legacy_ship_defaults_to_zero_captain_skill()`
- `class CaptainProgressionEngineTest`
  - Method `.setUp()`
  - Method `._assign()`
  - Method `.test_assignment_records_skill_in_state_and_report()`
  - Method `.test_training_a_captain_updates_the_ship_bonus()`
  - Method `.test_rewarded_victory_awards_captain_xp_and_syncs_promotion()`

---

### [`tests/test_captains_log_codex.py`](tests/test_captains_log_codex.py)
> *Regression tests for the captain's log, discovery codex, statistics, and rewards.*

**Size**: `253` lines

**Classes:**
- `class TestWarBondCodex`
  - Method `.test_bondholder_milestone_tracks_payouts()`
  - Method `.test_bondholder_completes_only_on_real_payouts()`
- `class TestCodexCatalog`
  - Method `.test_entry_ids_are_unique_and_resolvable()`
  - Method `.test_entries_have_positive_targets_and_valid_categories()`
  - Method `.test_report_covers_every_entry_and_starts_unclaimed()`
  - Method `.test_fresh_engine_has_no_completed_milestones()`
  - Method `.test_unknown_metric_is_rejected()`
- `class TestCodexState`
  - Method `.test_round_trip_preserves_claims_and_dates()`
  - Method `.test_legacy_game_payload_defaults_codex()`
- `class TestCodexEngine`
  - Method `.setUp()`
  - Method `._entry(entry_id)`
  - Method `.test_jump_progresses_jump_and_system_metrics()`
  - Method `.test_claim_grants_credits_xp_and_persists_once()`
  - Method `.test_locked_and_unknown_claims_are_rejected_without_side_effects()`
  - Method `.test_scoop_increments_the_statistic()`
  - Method `.test_status_snapshot_exposes_the_codex()`
  - Method `.test_claims_survive_save_and_load()`
- `class TestCodexCli`
  - Method `.setUp()`
  - Method `._run(argv)`
  - Method `.test_log_and_codex_commands_render()`
  - Method `.test_codex_claim_after_jump()`
- `class TestCodexCockpitAssets`
  - Method `.test_index_declares_the_captains_log_tab()`
  - Method `.test_javascript_renders_and_claims_codex_entries()`
  - Method `.test_styles_cover_codex_cards()`

---

### [`tests/test_capture_window.py`](tests/test_capture_window.py)
> *A healthy marine holds fire to open a boarding window (ADR-450).*

**Size**: `145` lines

**Classes:**
- `class CaptureWindowTest`
  - Method `.test_a_marine_chips_instead_of_risking_a_kill_shot()`
  - Method `.test_the_chip_is_repeatable_after_the_weapon_cut()`
  - Method `.test_a_full_health_enemy_is_chipped_too()`
  - Method `.test_no_marine_means_no_holding_fire()`
  - Method `.test_an_injured_marine_means_no_holding_fire()`
  - Method `.test_live_shields_still_get_the_ion_pulse()`
  - Method `.test_the_chip_chain_ends_at_the_boarding_window()`
  - Method `.test_a_large_hull_keeps_chipping_past_the_old_six_strike_budget()`
  - Method `.test_the_chip_chain_reaches_the_window_within_the_hard_cap()`
  - Method `.test_a_hull_too_large_for_the_cap_falls_back_to_lasers()`
  - Method `.test_a_banked_privateer_stops_holding_fire()`
  - Method `.test_a_crippled_enemy_is_boarded_not_chipped()`
  - Method `.test_survival_outranks_capture()`
  - Method `.test_the_capture_milestones_are_unchanged()`

**Functions:**
- `def _marine(**fields)`
- `def _captain(enemy_hull, enemy_max_hull, enemy_shield, crew, enemy_damage, enemy_intent, hull)`

---

### [`tests/test_catalog_cache.py`](tests/test_catalog_cache.py)
> *The captain caches static catalogs and asks for slim action payloads (ADR-420).*

**Size**: `84` lines

**Classes:**
- `class _RecordingClient` - *Stand-in for ApiClient that records headers and returns canned payloads.*
  - Method `.__init__()`
  - Method `.get(path, headers)`
  - Method `.post(path, payload, headers)`
- `class CatalogCacheTest`
  - Method `.test_the_first_snapshot_seeds_the_cache()`
  - Method `.test_every_action_post_requests_the_slim_payload()`
  - Method `.test_the_initial_snapshot_is_fetched_in_full()`
  - Method `.test_a_slim_response_is_rehydrated_from_the_cache()`
  - Method `.test_a_fresh_catalog_value_wins_over_the_cache()`
  - Method `.test_an_empty_snapshot_is_ignored()`

---

### [`tests/test_chaos_fuzz.py`](tests/test_chaos_fuzz.py)
> *The chaos fuzz tool must catch every rule class it claims to check (ADR-414).*

**Size**: `185` lines

**Classes:**
- `class FuzzActionCatalogTest`
  - Method `.test_every_fuzz_combat_action_is_a_real_engine_verb()`
- `class OverCapacityInvariantTest`
  - Method `.test_gradual_decay_is_not_reported_as_a_violation()`
- `class ChaosInvariantTest`
  - Method `.test_the_checker_catches_every_rule_class()`
  - Method `.test_the_checker_catches_negative_heat()`
  - Method `.test_a_clean_engine_reports_nothing()`
  - Method `.test_the_same_breach_is_recorded_once()`
- `class ChaosRunTest`
  - Method `.test_a_blocking_combat_is_always_answered_first()`
  - Method `.test_a_short_seeded_run_is_clean_and_repeatable()`
  - Method `.test_save_interleaving_round_trips_without_drift()`
  - Method `.test_round_trip_returns_an_engine_at_the_same_tick()`

**Functions:**
- `def _bad_engine()`

---

### [`tests/test_checkpoint_resume.py`](tests/test_checkpoint_resume.py)
> *A pre-jump checkpoint replays the same risky jump (ADR-410).*

**Size**: `70` lines

**Classes:**
- `class CheckpointResumeTest`
  - Method `.test_the_checkpoint_slot_replays_the_same_risky_jump()`
  - Method `.test_a_secure_jump_writes_no_checkpoint()`

**Functions:**
- `def _strip_clock(value, key)`
- `def _lower_security(engine, target_id)`

---

### [`tests/test_cli.py`](tests/test_cli.py)
> *Unit tests for command-line arguments and subcommands.*

**Size**: `896` lines

**Classes:**
- `class _IsolatedCliTestCase` - *Base for CLI tests: redirect default storage away from the player's live save.*
  - Method `.setUp()`
- `class TestCLI`
  - Method `.test_cli_help()`
  - Method `.test_cli_status()`
  - Method `.test_cli_status_shows_cargo_volume_not_units()`
  - Method `.test_cli_chart()`
  - Method `.test_cli_power()`
  - Method `.test_cli_quantum_autotrade_status_parses()`
  - Method `.test_cli_autotrade_status_parses()`
  - Method `.test_cli_research_queue_parses()`
  - Method `.test_cli_outpost_repair_parses()`
  - Method `.test_cli_outpost_specialize_parses()`
  - Method `.test_cli_outpost_crew_parses()`
  - Method `.test_cli_outpost_module_parses()`
  - Method `.test_cli_outpost_link_parses()`
  - Method `.test_cli_megastructure_status_parses()`
  - Method `.test_cli_megastructure_restore_reports_unknown_body()`
  - Method `.test_cli_fleet_sell_escort_parses()`
  - Method `.test_cli_non_aggression_pact_reports_the_standing_gate()`
  - Method `.test_cli_research_pact_parses_and_reports_the_standing_gate()`
  - Method `.test_cli_trade_pact_parses_and_reports_the_standing_gate()`
  - Method `.test_cli_fleet_captain_parses()`
  - Method `.test_cli_fleet_role_parses()`
  - Method `.test_cli_fleet_train_parses()`
  - Method `.test_cli_reconstruct_parses_and_refuses_an_intact_world()`
  - Method `.test_cli_combat_accepts_documented_actions()`
  - Method `.test_cli_combat_gambit_reports_outside_combat()`
  - Method `.test_cli_combat_stance_is_reachable()`
  - Method `.test_cli_shipyard_subcommands_parse()`
  - Method `.test_cli_corporations_alias()`
  - Method `.test_cli_repair_and_refuel_accept_positional_amounts()`
  - Method `.test_cli_fleet_list()`
  - Method `.test_cli_fleet_ships_shows_upkeep()`
  - Method `.test_cli_upgrades_list()`
  - Method `.test_cli_contracts_list()`
  - Method `.test_cli_mastery_status()`
  - Method `.test_cli_relics()`
  - Method `.test_cli_streak()`
- `class TestCLIStabilization` - *Regression tests for numeric guards and the station consumable terminal.*
  - Method `.setUp()`
  - Method `.test_inventory_jettison_non_numeric_quantity_is_handled()`
  - Method `.test_inventory_shop_lists_consumables_with_prices()`
  - Method `.test_inventory_shop_names_the_dock_gate_when_undocked()`
  - Method `.test_inventory_buy_usage_without_item_id()`
  - Method `.test_inventory_buy_consumable_at_station()`
  - Method `.test_repl_repair_and_refuel_reject_non_numeric_amounts()`
- `class TestCLIRelicsWithRecoveredRelics` - *A save that already has relics must render the vault and modifiers (regression).*
  - Method `.test_relics_command_with_recovered_relics()`
  - Method `.test_relics_fuse_persists_the_fused_relic()`
  - Method `.test_cli_runs_as_module_and_reaches_the_fuse_handler()`
  - Method `.test_cli_frontier_commands()`
- `class TestCLIMaxTrades` - *`buy <id> max` and `sell <id> all` match the REST max flag and the REPL.*
  - Method `.test_sell_all_and_buy_max()`
  - Method `.test_non_numeric_quantity_is_rejected()`
- `class TestCLINewMechanicsParity` - *Smuggling, overhaul, fabrication and salvage strategies need CLI parity with REST.*
  - Method `._saved(engine)`
  - Method `.test_customs_status_and_jettison()`
  - Method `.test_overhaul_command_scrubs_wear_and_persists()`
  - Method `.test_fabricate_command_consumes_titanium()`
  - Method `.test_salvage_strategy_is_forwarded_to_the_engine()`
- `class TestCLICombatAndCrewParity` - *New combat subsystems and bridge stations must be reachable from the terminal.*
  - Method `._combat_action_for(argv)`
  - Method `.test_new_combat_maneuvers_map_to_engine_actions()`
  - Method `.test_crew_station_assignment_persists()`
- `class TestCLIDiplomacyHelpParity`
  - Method `.test_diplomacy_help_matches_parser_choices()`
  - Method `.test_diplomacy_without_faction_shows_usage()`
- `class TestCLIQuantityGuards`
  - Method `.test_depot_non_integer_quantity_rejected()`
  - Method `.test_fleet_repair_non_integer_amount_rejected()`
- `class TestCLIAiHailParity`
  - Method `.test_ai_hail_forwards_no_spurious_commodity()`
- `class TestCLIRefitModuleParity`
  - Method `.test_module_needs_action_and_id()`
  - Method `.test_module_rejects_bad_action_and_unknown_id()`
  - Method `.test_module_install_remove_round_trip()`
- `class TestCLIBlockGuards`
  - Method `._saved(engine)`
  - Method `._customs_engine()`
  - Method `._pending_engine()`
  - Method `.test_customs_blocks_trade_but_allows_status_and_customs()`
  - Method `.test_saves_and_settings_allowed_during_pending()`
  - Method `.test_repl_customs_status_and_jettison()`
- `class TestCLISavesLifecycle`
  - Method `._slot_state(slot)`
  - Method `.test_new_game_resets_and_saves_named_slot()`
  - Method `.test_new_game_rejects_bad_seed()`
  - Method `.test_reset_starts_fresh_campaign()`
- `class TestCLIReplRelicsFuse`
  - Method `.test_repl_relics_fuse()`
  - Method `.test_repl_relics_fuse_does_not_exit()`
- `class TestCLIReplCommandMatrix` - *Every command the REPL's help advertises must actually run, and real surfaces must be listed.*
  - Method `._repl(lines)`
  - Method `.test_the_commands_the_help_lists_all_run()`
  - Method `.test_comms_is_the_comms_surface_not_the_story()`
  - Method `.test_the_help_lists_every_player_surface()`
- `class TestCLIReplGuardHatches` - *Every command the blocking-encounter guard lets through must actually run (ADR-364).*
  - Method `._pending_repl(lines)`
  - Method `.test_the_blocked_guard_hatches_all_run()`
- `class TestCLIReportFormatting` - *Report sections must format their fields, not dump raw dict reprs (ADR-597).*
  - Method `._repl(lines)`
  - Method `.test_logistics_automation_formats_the_broker_state()`
  - Method `.test_progress_commander_formats_the_character()`
  - Method `.test_progress_pilot_formats_the_mastery()`
  - Method `.test_empire_megastructure_formats_the_restoration_state()`
  - Method `.test_empire_megastructure_formats_a_restorable_body()`

---

### [`tests/test_cli_aliases.py`](tests/test_cli_aliases.py)
> *Every alias a CLI surface handler accepts must also pass its argparse choices (ADR-477).*

**Size**: `67` lines

**Classes:**
- `class CliAliasCoverageTest`
  - Method `.test_every_surface_accepts_the_aliases_its_handler_implements()`
  - Method `.test_the_documented_alias_examples_are_accepted()`

**Functions:**
- `def parser_choices(surface)`
- `def handler_aliases(function)`

---

### [`tests/test_cli_version.py`](tests/test_cli_version.py)
> *`--version` must be a supported flag (ADR-580).*

**Size**: `53` lines

**Classes:**
- `class TestVersionFlag`
  - Method `.test_main_returns_zero_for_the_version_flag()`
  - Method `.test_the_version_is_semantic()`
  - Method `.test_help_mentions_the_flag()`

---

### [`tests/test_clipped_text_titles.py`](tests/test_clipped_text_titles.py)
> *Text that a clamp or ellipsis can shorten (at 120% HUD scale) is always reachable through a title.*

**Size**: `22` lines

**Classes:**
- `class TestClippedTextTitles`
  - Method `.test_message_choice_buttons_carry_their_full_text()`
  - Method `.test_faction_names_carry_a_title()`

---

### [`tests/test_cockpit_layout.py`](tests/test_cockpit_layout.py)
> *Layout regression tests for the holographic web cockpit (index.html / style.css / app.js).*

**Size**: `3746` lines

**Classes:**
- `class _DomNode` - *Minimal element tree node built from html.parser events.*
  - Method `.__init__(tag, attrs)`
  - Method `.find_by_id(element_id)`
  - Method `.ancestors()`
  - Method `.has_class(name)`
- `class _TreeBuilder`
  - Method `.__init__()`
  - Method `._append(tag, attrs, closing)`
  - Method `.handle_starttag(tag, attrs)`
  - Method `.handle_startendtag(tag, attrs)`
  - Method `.handle_endtag(tag)`
- `class TestCockpitLayout`
  - Method `.setUpClass()`
  - Method `._rule_body(selector)`
  - Method `._ancestor_ids(node)`
  - Method `._document_order()`
  - Method `.test_telemetry_log_sits_in_the_right_of_the_bottom_command_strip()`
  - Method `.test_command_strip_holds_combined_power_panel_and_right_column()`
  - Method `.test_source_order_keeps_the_strip_after_the_cockpit()`
  - Method `.test_radar_settings_sit_above_the_flight_log_but_are_separate()`
  - Method `.test_radar_zoom_controls_are_vertical_with_center_in_middle()`
  - Method `.test_telemetry_log_carries_a_hide_button()`
  - Method `.test_log_collapse_style_and_toggle_wiring_exist()`
  - Method `.test_chrono_deck_is_the_last_block_of_the_top_bar()`
  - Method `.test_chrono_deck_is_pushed_to_the_right_edge()`
  - Method `.test_terminal_lives_in_the_left_deck()`
  - Method `.test_terminal_uses_a_vertical_rail_beside_the_content()`
  - Method `.test_center_column_keeps_radar_and_reactor_moves_to_bottom_strip()`
  - Method `.test_context_alerts_live_in_the_center_column()`
- `class TestCadetTabLock` - *While the Cadet Academy runs only the five core terminal tabs show (ADR-297).*
  - Method `.setUpClass()`
  - Method `.test_lock_hides_advanced_tabs_and_the_more_systems_button()`
  - Method `.test_lock_follows_the_tutorial_state_and_guards_tab_switching()`
- `class TestDockedHullRepairChip` - *A hurt hull offers a one-click drydock repair while docked (ADR-298).*
  - Method `.setUpClass()`
  - Method `.test_docked_repair_wins_below_sixty_percent_out_of_combat()`
  - Method `.test_the_chip_never_crowds_out_the_hull_value()`
- `class TestDeathInsuranceButton` - *The death screen offers the Coalition insurance rebuild (ADR-300).*
  - Method `.setUpClass()`
  - Method `.test_button_is_first_in_the_death_options_and_hidden_by_default()`
  - Method `.test_button_follows_the_quote_and_claims_through_the_engineering_action()`
- `class TestSellAllProfitableButton` - *COMMERCE offers SELL ALL PROFITABLE beside the filters toggle (ADR-303).*
  - Method `.setUpClass()`
  - Method `.test_button_shares_one_row_with_the_filters_toggle()`
  - Method `.test_button_posts_the_sell_all_logistics_action_and_follows_the_hold()`
- `class TestCustomsRiskBanner` - *COMMERCE warns about customs risk while contraband is held (ADR-305).*
  - Method `.setUpClass()`
  - Method `.test_banner_is_hidden_by_default_above_the_trade_toolbar()`
  - Method `.test_banner_follows_the_customs_risk_quote()`
- `class TestTradeTipLine` - *COMMERCE shows the best-trade tip and plots its destination (ADR-307).*
  - Method `.setUpClass()`
  - Method `.test_tip_is_a_hidden_button_above_the_trade_toolbar()`
  - Method `.test_tip_leads_with_the_margin_and_click_selects_the_destination()`
  - Method `.test_advice_blocks_live_in_their_own_method_not_the_table_renderer()`
- `class TestCadetEarlyTabUnlock` - *SKILLS and CREW open at the first Pilot Mastery level-up during the academy (ADR-308).*
  - Method `.setUpClass()`
  - Method `.test_threshold_is_the_first_level_up_and_marks_skills_and_crew()`
  - Method `.test_unlocked_tabs_pass_the_switch_cycle_and_active_tab_guards()`
  - Method `.test_css_keeps_the_rest_locked_and_shows_the_unlocked_pair()`
- `class TestArriveNowButton` - *The radar target card offers ARRIVE NOW while a transit is underway (ADR-310).*
  - Method `.setUpClass()`
  - Method `.test_button_is_hidden_by_default_next_to_the_transit_button()`
  - Method `.test_button_follows_the_active_travel_for_any_target_type()`
  - Method `.test_click_posts_the_arrive_flight_action_and_applies_state_even_when_interrupted()`
- `class TestMultiHopRouteButton` - *A distant star offers PLOT ROUTE & JUMP through the existing route and navigate endpoints (ADR-311).*
  - Method `.setUpClass()`
  - Method `.test_non_adjacent_star_shows_hops_and_fuel_and_blocks_when_short()`
  - Method `.test_route_is_fetched_from_the_route_endpoint_and_cached_briefly()`
  - Method `.test_click_navigates_only_when_the_star_is_not_adjacent()`
- `class TestCleanViewHotkey` - *V toggles a clean radar view and the rail advertises it (ADR-312).*
  - Method `.setUpClass()`
  - Method `.test_hotkey_calls_the_toggle()`
  - Method `.test_toggle_covers_the_four_panels_and_restores_only_what_was_open()`
  - Method `.test_rail_hint_lists_the_key()`
- `class TestLockedTabRedirect` - *A control that asks for a locked terminal shows PLAYER and says why (ADR-313).*
  - Method `.setUpClass()`
  - Method `.test_switch_hands_locked_tabs_to_the_redirect_helper()`
  - Method `.test_helper_explains_then_shows_player_without_looping()`
- `class TestStagedTabUnlocks` - *After the academy, EMPIRE, CAPTAINS and DEPOT wait for Pilot Mastery 3 (ADR-336).*
  - Method `.setUpClass()`
  - Method `.test_three_late_tabs_are_hidden_by_a_css_mastery_lock()`
  - Method `.test_the_count_and_cycle_follow_the_available_tabs()`
  - Method `.test_a_locked_tab_request_explains_the_mastery_rule()`
  - Method `.test_the_veteran_setting_persists_and_reapplies()`
  - Method `.test_constructor_defaults_cannot_clobber_the_loaded_setting()`
- `class TestRailUnlockNotices` - *The growing rail explains itself once per real transition (ADR-337).*
  - Method `.setUpClass()`
  - Method `.test_graduation_explains_more_systems_once()`
  - Method `.test_late_unlock_is_announced_only_on_the_transition()`
- `class TestGalaxySeedControls` - *The galaxy seed is shown with a COPY button and can be chosen on a new game (ADR-315).*
  - Method `.setUpClass()`
  - Method `.test_player_tab_shows_the_seed_with_a_copy_button()`
  - Method `.test_creation_step_one_offers_an_optional_seed_and_random()`
  - Method `.test_a_valid_seed_is_sent_and_blank_keeps_the_standard_galaxy()`
- `class TestHotkeyWhisper` - *A one-time log tip teaches the tab shortcuts after three tab clicks (ADR-316).*
  - Method `.setUpClass()`
  - Method `.test_clicks_on_the_tab_header_are_counted()`
  - Method `.test_the_tip_fires_on_the_third_click_once_per_profile_and_names_the_keys()`
- `class TestQuickStartArchetypes` - *Character creation opens with three one-click archetypes (ADR-318).*
  - Method `.setUpClass()`
  - Method `.test_quick_start_sits_above_basic_info_and_is_hidden_until_populated()`
  - Method `.test_buttons_come_from_the_engine_archetype_list()`
  - Method `.test_a_click_fills_origin_and_skills_then_launches_with_the_archetype_tag()`
- `class TestMissionPins` - *CONTRACTS opens with one pinned card answering what the captain is working toward (ADR-319).*
  - Method `.setUpClass()`
  - Method `.test_card_is_hidden_by_default_above_the_refresh_button()`
  - Method `.test_card_prefers_the_academy_then_the_campaign_and_adds_the_next_payout()`
  - Method `.test_contracts_render_draws_the_card_and_plotting_selects_the_system()`
  - Method `.test_the_helpers_stay_outside_the_fleet_renderer_window()`
- `class TestMoreSystemsButtonFits` - *The MORE SYSTEMS rail button keeps its count visible at laptop width (ADR-320, ADR-333).*
  - Method `.test_button_uses_tight_padding_and_no_letter_spacing()`
  - Method `.test_a_later_override_tightens_the_rail_budget_for_the_measured_shortfall()`
- `class TestRepairAllOutpostsButton` - *EMPIRE offers one button for several raid-damaged outposts (ADR-322).*
  - Method `.setUpClass()`
  - Method `.test_button_is_hidden_by_default_above_the_outpost_list()`
  - Method `.test_it_appears_only_for_two_or_more_damaged_outposts_and_posts_the_empire_action()`
- `class TestOutpostRowsFit` - *Outpost rows wrap inside the drawer instead of clipping their buttons (ADR-323).*
  - Method `.test_list_column_can_shrink_and_rows_and_actions_wrap()`
- `class TestRailTabTargetSize` - *Compact-height rail tabs still meet the 24px minimum click target (ADR-324).*
  - Method `.test_short_viewport_rule_keeps_tabs_at_24px_and_drops_the_group_gap()`
- `class TestTerminalClickTargets` - *Trade, tip and harvest buttons keep the 24px minimum click target (ADR-325).*
  - Method `.setUpClass()`
  - Method `.test_final_rule_sets_the_minimum_for_the_flagged_controls()`
  - Method `.test_compact_market_rule_no_longer_shrinks_trade_buttons_below_it()`
- `class TestRemainingClickTargets` - *Every compact-height 22px interactive control is lifted to the 24px minimum (ADR-326).*
  - Method `.test_final_rule_lists_the_target_surface_fleet_and_skill_controls()`
- `class TestAutoStaffButton` - *CREW offers one button that seats the best officer at every station (ADR-328).*
  - Method `.setUpClass()`
  - Method `.test_button_sits_between_the_crew_summary_and_the_roster_toggle()`
  - Method `.test_click_posts_the_autostaff_crew_action_and_redraws_the_roster()`
- `class TestRefitDamagedButton` - *FLEET offers one button that refits every worn drone (ADR-331).*
  - Method `.setUpClass()`
  - Method `.test_button_is_hidden_by_default_above_the_drone_roster()`
  - Method `.test_it_appears_only_for_two_or_more_worn_drones_and_posts_the_fleet_action()`
  - Method `.test_the_refit_price_comes_from_the_snapshot()`
  - Method `.test_it_gets_the_same_full_width_treatment_and_stays_hidden_when_flagged()`
  - Method `.test_the_trade_guide_focuses_the_guided_commodity()`
- `class TestTargetCardTooltip` - *The distance line's tooltip must follow the selected target (ADR-598).*
  - Method `.setUpClass()`
  - Method `.test_every_target_distance_branch_owns_its_tooltip()`
- `class TestCockpitRuntimeContracts` - *Static regression checks for runtime wiring that the DOM structure cannot exercise.*
  - Method `.setUpClass()`
  - Method `.test_pointer_coordinates_are_scaled_to_canvas_space()`
  - Method `.test_drag_suppresses_the_following_click()`
  - Method `.test_preload_renderers_guard_against_missing_state()`
  - Method `.test_power_sliders_sync_from_authoritative_state()`
  - Method `.test_cargo_meter_uses_manifest_volume()`
  - Method `.test_scan_sound_reads_discovery_contract()`
  - Method `.test_canvas_uses_literal_colors_not_css_variables()`
  - Method `.test_chrono_displays_calendar_date()`
- `class TestFrontierCockpitUI`
  - Method `.setUpClass()`
  - Method `.test_main_menu_and_windows_exist()`
  - Method `.test_frontier_tabs_and_radar_overlay_exist()`
  - Method `.test_frontier_renderers_are_wired()`
  - Method `.test_esc_key_toggles_main_menu()`
  - Method `.test_menu_resume_closes_without_reload()`
  - Method `.test_multiple_save_slots_ui_exists()`
  - Method `.test_nav_radar_orbital_map_is_full_viewport_background()`
  - Method `.test_radar_background_is_black()`
- `class TestCockpitEscaping`
  - Method `.setUpClass()`
  - Method `.test_dynamic_server_data_is_escaped()`
  - Method `.test_faction_colors_are_whitelisted()`
- `class TestSleekHUDDeclutter`
  - Method `.setUpClass()`
  - Method `.test_nav_radar_header_is_transparent_on_map_label()`
  - Method `.test_grid_and_label_buttons_are_bound_exactly_once()`
  - Method `.test_quick_scan_is_bound_exactly_once()`
  - Method `.test_left_terminal_is_collapsible_drawer()`
  - Method `.test_bottom_strip_log_is_compact_and_keeps_its_controls()`
  - Method `.test_ability_strip_has_icons_hotkeys_and_use_wiring()`
  - Method `.test_reactor_mode_and_vent_buttons_are_wired()`
  - Method `.test_cockpit_uses_themed_cursor_assets()`
  - Method `.test_command_strip_hotkeys_are_wired()`
- `class TestExpandableReactorAndVitalsAlignment`
  - Method `.setUpClass()`
  - Method `.test_reactor_panel_has_toggle_button_and_collapse_wiring()`
  - Method `.test_topbar_actions_line_appears_before_vitals_row()`
  - Method `.test_vital_stat_cards_have_equal_size_styling()`
- `class TestSingleLineVitalsAndDistanceParity`
  - Method `.setUpClass()`
  - Method `.test_topbar_and_vitals_wrap_on_narrow_viewports()`
  - Method `.test_vital_cards_match_chrono_box_height()`
  - Method `.test_orbit_button_uses_timed_transit()`
  - Method `.test_radar_backdrop_is_cached()`
  - Method `.test_idle_radar_frames_are_throttled()`
  - Method `.test_orbits_fit_the_visible_radar()`
  - Method `.test_radar_labels_are_collision_placed_inside_the_map()`
  - Method `.test_canvas_labels_use_a_loaded_console_font()`
  - Method `.test_diplomacy_war_lookup_compares_ids_instead_of_using_in()`
- `class TestArsenalParityAndBulkDepotUI`
  - Method `.setUpClass()`
  - Method `.test_arsenal_contains_shipyard_and_weapons_containers()`
  - Method `.test_app_wires_chassis_and_weapon_commissioning()`
  - Method `.test_depots_support_bulk_actions()`
  - Method `.test_glassmorphic_styles_for_showroom_and_weapons()`
- `class TestStoryAndVoidCockpit` - *Story branching UI and the Hollow Between void traversal panel.*
  - Method `.setUpClass()`
  - Method `.test_story_tab_holds_objectives_choices_and_void_panel()`
  - Method `.test_story_section_source_order()`
  - Method `.test_app_wires_void_endpoints_and_renders()`
  - Method `.test_locked_story_choices_render_disabled_with_reasons()`
  - Method `.test_unresolved_choices_do_not_preview_their_outcome()`
  - Method `.test_the_cockpit_reads_the_commander_name_from_state()`
  - Method `.test_the_first_engagement_hint_is_one_time()`
  - Method `.test_an_unreadable_save_slot_is_visible_and_not_loadable()`
  - Method `.test_the_act_recap_card_is_local_and_dismissible()`
  - Method `.test_the_current_transmission_is_named_without_opening_the_archive()`
  - Method `.test_the_hud_keeps_the_mission_pins_live()`
  - Method `.test_void_and_locked_choice_styles_exist()`
- `class TestCrewSimulationCockpit` - *Living crew telemetry: morale bars, shore leave, and cash-flow readouts.*
  - Method `.setUpClass()`
  - Method `.test_crew_tab_holds_cashflow_shore_and_roster()`
  - Method `.test_crew_section_source_order()`
  - Method `.test_app_wires_shore_leave_and_morale_bars()`
  - Method `.test_crew_simulation_styles_exist()`
- `class TestLeftTerminalLedger` - *Left terminal: one visible tab on load, keyboard tab cycling, and two-line ledger records.*
  - Method `.setUpClass()`
  - Method `._tab_contents(node)`
  - Method `.test_only_the_player_tab_is_visible_before_scripts_run()`
  - Method `.test_bracket_keys_cycle_terminal_tabs()`
  - Method `.test_ledger_records_use_three_column_two_line_grid()`
  - Method `.test_outliner_label_stays_on_one_line()`
- `class TestMarketBulkTrading` - *Commerce tab: lot selector, max orders and cost-basis feedback.*
  - Method `.setUpClass()`
  - Method `.test_lot_selector_sits_in_the_market_tab()`
  - Method `.test_max_orders_and_cost_basis_reach_the_api()`
- `class TestSettingsConsoleQoL` - *Settings console: volume, gameplay automation, interface memory, controls and reset.*
  - Method `.setUpClass()`
  - Method `.test_new_settings_live_in_the_settings_overlay_and_are_wired()`
  - Method `.test_every_sound_goes_through_the_master_gain()`
- `class TestCockpitPolling` - *Client polling contract: cached catalogs, lite payloads, adaptive cadence, guarded rebuilds.*
  - Method `.setUpClass()`
  - Method `.test_every_api_call_goes_through_the_catalog_aware_wrapper()`
  - Method `.test_poll_cadence_follows_the_chrono()`
  - Method `.test_open_tab_is_not_rebuilt_under_a_pressed_pointer()`
- `class TestCommandStripFit` - *G-005/G-013 at every width, and power routing that works without a hidden APPLY button.*
  - Method `.setUpClass()`
  - Method `._last(selector, prop)`
  - Method `.test_strip_stays_beside_a_full_height_terminal()`
  - Method `.test_strip_panels_are_not_capped_at_210px()`
  - Method `.test_power_sliders_and_presets_commit_without_the_apply_button()`
- `class TestStrategicGalaxyMap` - *Galaxy map: faction territory, war fronts and legend, fitted to the visible map area.*
  - Method `.setUpClass()`
  - Method `.test_map_views_share_one_visible_area_centre()`
  - Method `.test_territory_is_cached_and_drawn_from_politics()`
  - Method `.test_galaxy_has_a_nebula_layer_and_seeded_star_rays()`
- `class TestCelestialModels` - *Procedural celestial models: their own module, loaded before the cockpit, sprites cached.*
  - Method `.setUpClass()`
  - Method `.test_renderer_loads_before_the_cockpit()`
  - Method `.test_every_generated_body_type_has_a_model()`
  - Method `.test_surface_sprites_are_cached()`
  - Method `.test_body_limb_follows_the_star()`
  - Method `.test_ship_models_cover_hull_classes()`
  - Method `.test_cloud_bands_drift_over_time()`
  - Method `.test_rocky_worlds_turn_slowly()`
- `class TestGraphicsAssets` - *Browser identity and galaxy texture assets.*
  - Method `.setUpClass()`
  - Method `.test_favicon_is_linked_and_present()`
  - Method `.test_territory_has_a_cached_hatch_pattern()`
  - Method `.test_no_color_emoji_remain_in_the_cockpit()`
  - Method `.test_territory_raster_uses_finer_cells()`
  - Method `.test_badge_dot_colors_are_all_styled()`
  - Method `.test_hud_text_meets_the_twelve_pixel_readability_floor()`
  - Method `.test_ability_pip_contrast_meets_wcag_aa()`
  - Method `.test_ship_labels_and_portrait_initials_use_12px()`
  - Method `.test_fleet_stance_buttons_meet_the_minimum_target_size()`
  - Method `.test_legacy_theme_tokens_alias_the_console_palette()`
  - Method `.test_core_palette_is_declared_once()`
- `class TestDrydockServiceQuotes` - *The service deck must quote the engine's live prices, not a client estimate.*
  - Method `.setUpClass()`
  - Method `.test_service_labels_read_the_engine_quote()`
- `class TestRelicFusionCockpit` - *Relic fusion needs a cockpit path beside the CLI and REST endpoint.*
  - Method `.setUpClass()`
  - Method `.test_relic_panel_offers_fusion_controls()`
- `class TestParticleFX` - *Visual-only particle layer: pooled, frame-updated and wired to world actions.*
  - Method `.setUpClass()`
  - Method `.test_particle_system_loads_before_the_cockpit()`
  - Method `.test_particle_pool_is_capped()`
  - Method `.test_frame_updates_and_draws_the_layer()`
  - Method `.test_ship_transit_scan_and_combat_emit_particles()`
- `class TestCombatVisual` - *Tactical combat viewport: two hulls, a firing beam and impact particles.*
  - Method `.setUpClass()`
  - Method `.test_combat_card_has_a_tactical_canvas()`
  - Method `.test_combat_visual_draws_two_ships_and_fx()`
  - Method `.test_combat_action_arms_a_beam_or_burst()`
  - Method `.test_ship_and_enemy_variants_are_resolved_on_the_map()`
  - Method `.test_combat_stance_and_ability_hint_are_not_tiny()`
  - Method `.test_combat_reports_shield_deflection_and_hull_damage_audio()`
- `class TestSurfaceTileMap` - *Seeded surface tiles: biome coverage, canvas wiring and site selection.*
  - Method `.setUpClass()`
  - Method `.test_surface_renderer_loads_before_the_cockpit()`
  - Method `.test_biome_palettes_cover_landable_types()`
  - Method `.test_surface_card_embeds_the_map_canvas()`
  - Method `.test_clicking_a_site_selects_the_operation()`
  - Method `.test_map_is_seeded_by_body_and_operations()`
- `class TestStrategyPanels` - *Strategy actions in the cockpit: war pledges, outpost founding and the monthly treasury.*
  - Method `.setUpClass()`
  - Method `.test_wars_panel_sits_in_the_factions_tab_and_pledges()`
  - Method `.test_only_your_own_wars_offer_a_ceasefire_petition()`
  - Method `.test_open_space_anchor_draws_the_flagship_and_prices_from_the_anchor()`
  - Method `.test_third_party_wars_never_expose_a_player_peace_button()`
  - Method `.test_outposts_are_founded_from_the_empire_tab()`
  - Method `.test_treasury_is_reported_per_month()`
- `class TestPostPushPolishLayout` - *Contract header readability, compact reactor strip and deterministic surface scenario.*
  - Method `.setUpClass()`
  - Method `.test_decision_overlay_sits_above_the_main_menu()`
  - Method `.test_target_card_scrolls_instead_of_spilling_at_short_viewports()`
  - Method `.test_target_card_reports_population_capacity_and_world_tech()`
  - Method `.test_contract_header_stacks_short_badge_above_unclamped_title_at_narrow_widths()`
  - Method `.test_compact_reactor_strip_uses_four_proportional_tracks()`
  - Method `.test_surface_ops_scrolls_target_card_and_browser_driver_prepares_surface()`
  - Method `.test_waypoint_review_prepares_an_open_space_anchor()`
  - Method `.test_factions_review_prepares_a_coalition_war_for_the_petition_control()`
  - Method `.test_every_click_has_a_stable_handle_for_automation()`
  - Method `.test_aikit_link_and_decision_cadence_are_visible()`
  - Method `.test_repeated_row_controls_get_unique_testids()`
  - Method `.test_galaxy_traffic_is_selectable_and_target_card_state_is_reset()`
  - Method `.test_browser_review_proves_every_click_has_a_unique_handle()`
  - Method `.test_every_static_button_can_be_identified_by_a_headless_driver()`
  - Method `.test_event_toasts_clear_the_left_terminal_at_720p()`
  - Method `.test_scroll_cue_text_meets_the_twelve_pixel_floor()`
  - Method `.test_compact_command_strip_controls_meet_the_24px_target()`
- `class TestTerminalDeckScrolling` - *Long terminal tabs must scroll inside the deck instead of running off-screen.*
  - Method `.setUpClass()`
  - Method `.test_active_tab_content_scrolls_within_the_left_deck()`
  - Method `.test_left_deck_stretches_its_rows_so_the_scroll_area_has_a_height()`
  - Method `.test_faction_list_fills_the_deck_instead_of_a_pixel_cap()`
  - Method `.test_dyson_shell_replaces_the_star_corona()`
  - Method `.test_more_below_cue_is_a_real_element_not_the_decorative_frame()`
  - Method `.test_cue_also_watches_inner_tab_scrollers()`
  - Method `.test_outliner_panel_ends_with_its_sections()`
- `class TestShipDisclosures` - *The dense SHIP tab defaults to collapsed rooms and module catalog.*
  - Method `.setUpClass()`
  - Method `.test_rooms_and_catalog_use_named_disclosures()`
- `class TestHudLabelPolish` - *The radar scale label and the Battle Focus chip must not clip.*
  - Method `.setUpClass()`
  - Method `.test_range_scale_label_stays_right_of_the_drawer()`
  - Method `.test_battle_focus_chip_uses_the_short_focus_label()`
- `class TestReactorFineTune` - *The reactor doctrine presets stay visible; manual sliders are optional.*
  - Method `.setUpClass()`
  - Method `.test_manual_sliders_default_to_hidden()`
  - Method `.test_power_hint_names_the_visible_presets()`
- `class TestQuestsCondensation` - *QUESTS keeps heads-up counts and claimable rewards before the logs.*
  - Method `.setUpClass()`
  - Method `.test_claimables_and_counts_precede_hidden_logs()`
  - Method `.test_summary_and_claim_cards_are_rendered()`
- `class TestAICaptainsCondensation` - *AI CAPTAINS keeps the count strip and headline rows before full dossiers.*
  - Method `.setUpClass()`
  - Method `.test_headlines_and_counts_precede_hidden_dossiers()`
  - Method `.test_count_and_headline_rows_are_rendered()`
- `class TestMessagesCondensation` - *MESSAGES keeps the inbox counts and headline rows before the archive.*
  - Method `.setUpClass()`
  - Method `.test_headlines_and_counts_precede_hidden_archive()`
  - Method `.test_count_and_headline_rows_are_rendered()`
- `class TestHeaderBadgeLegibility` - *Terminal header badges meet the 12px readability floor.*
  - Method `.setUpClass()`
  - Method `.test_header_badges_use_twelve_pixel_text()`
- `class TestFleetDockedLegibility` - *FLEET keeps docked drone and escort text readable at 1280px.*
  - Method `.setUpClass()`
  - Method `.test_drone_card_stacks_its_identity_and_stats()`
  - Method `.test_escort_shop_and_procurement_wrap_at_docked_width()`
- `class TestShipInteriorStatusLegibility` - *The SHIP interior status wraps instead of truncating at a 12em cap.*
  - Method `.setUpClass()`
  - Method `.test_status_wraps_without_a_hard_cap()`
- `class TestCrewCondensation` - *CREW keeps cash flow and officer headlines before full rosters.*
  - Method `.setUpClass()`
  - Method `.test_roster_and_recruitment_default_to_disclosures()`
  - Method `.test_headline_rows_and_counts_are_rendered()`
  - Method `.test_detailed_crew_and_role_rows_stack()`
- `class TestSkillsCondensation` - *SKILLS keeps six training rows and discloses perks and relics.*
  - Method `.setUpClass()`
  - Method `.test_training_rows_stay_visible_and_catalogs_are_disclosed()`
  - Method `.test_current_skill_rows_are_compact_and_trainable()`
  - Method `.test_headlines_show_perk_and_relic_counts()`
  - Method `.test_narrow_perk_nodes_stack_instead_of_squeezing()`
- `class TestEmpireCondensation` - *EMPIRE keeps research, outpost and faction headlines before catalogs.*
  - Method `.setUpClass()`
  - Method `.test_catalogs_default_to_hidden_disclosures()`
  - Method `.test_headlines_carry_counts_and_summaries()`
  - Method `.test_diplomacy_rows_stack_instead_of_squeezing()`
- `class TestSurfaceOperationsCondensation` - *Surface work leads with a site strip and one selected operation.*
  - Method `.setUpClass()`
  - Method `.test_default_view_is_a_site_strip_and_selected_operation()`
  - Method `.test_map_and_full_catalog_default_to_hidden()`
  - Method `.test_disclosure_css_and_description_clamp()`
- `class TestTargetDossierCondensation` - *The radar dossier leads with identity, key stats and primary actions.*
  - Method `.setUpClass()`
  - Method `.test_full_stat_grid_and_panels_sit_behind_details()`
  - Method `.test_primary_actions_precede_details_and_secondary_actions_wait()`
  - Method `.test_summary_and_disclosure_logic_is_wired()`
- `class TestLockedAbilityDisclosure` - *The strip shows unlocked powers first and hides locked chips by default.*
  - Method `.setUpClass()`
  - Method `.test_locked_chips_default_to_hidden()`
  - Method `.test_render_splits_unlocked_and_locked_abilities()`
- `class TestCombatTacticsDisclosure` - *Only four core combat actions stay visible; the rest are disclosed.*
  - Method `.setUpClass()`
  - Method `.test_core_actions_stay_visible_and_secondary_actions_are_hidden()`
  - Method `.test_disclosure_css_and_binding_exist()`
- `class TestAdvancedLeftCondensation` - *The three largest advanced tabs start with summary-first disclosures.*
  - Method `.setUpClass()`
  - Method `.test_large_catalogs_default_to_hidden_details()`
  - Method `.test_disclosure_buttons_and_counts_exist()`
  - Method `.test_small_card_lists_share_a_rhythm()`
  - Method `.test_codex_filters_live_inside_the_milestone_disclosure()`
- `class TestLeftPanelUniformity` - *Every left tab shares one header height and one section rhythm.*
  - Method `.setUpClass()`
  - Method `.test_every_tab_header_is_one_compact_block()`
  - Method `.test_section_headings_share_one_style()`
  - Method `.test_narrow_lists_stack_instead_of_squeezing()`
  - Method `.test_story_title_drops_the_duplicated_act_prefix()`
  - Method `.test_factions_title_and_intros_are_compacted()`
- `class TestFleetDisclosures` - *The dense FLEET tab defaults to collapsed contracts and procurement.*
  - Method `.setUpClass()`
  - Method `.test_contracts_and_commission_use_named_disclosures()`
  - Method `.test_mercenary_contracts_render_without_owned_drones()`
- `class TestCommerceDisclosures` - *The dense COMMERCE tab defaults to collapsed broker and freight sections.*
  - Method `.setUpClass()`
  - Method `.test_auto_trade_and_freight_use_named_disclosures()`
  - Method `.test_market_table_stays_above_the_optional_broker_panels()`
- `class TestStoryDisclosureTargets` - *STORY's disclosure toggles keep the 24px target floor at laptop widths (ADR-335).*
  - Method `.setUpClass()`
  - Method `.test_void_and_comms_toggles_share_the_sized_disclosure_rule()`
- `class TestPlayerAbilityDedup` - *The PLAYER card points at the command strip instead of duplicating its controls.*
  - Method `.setUpClass()`
  - Method `.test_player_card_has_no_second_ability_use_set()`
- `class TestFocusRail` - *The default terminal rail shows the five core systems plus one disclosure.*
  - Method `.setUpClass()`
  - Method `.test_advanced_systems_are_disclosed_by_one_control()`
- `class TestProgressionTrackLabels` - *The PLAYER card must name Commander and Pilot Mastery as separate tracks.*
  - Method `.setUpClass()`
  - Method `.test_player_card_labels_both_tracks()`
- `class TestAudioLevelUpCue` - *A Pilot Mastery promotion must invoke the synthesized level-up cue once.*
  - Method `.setUpClass()`
  - Method `.test_promotion_calls_the_level_up_cue()`
- `class TestAudioMuteControl` - *The top-bar mute must persist and silence the master gain immediately.*
  - Method `.setUpClass()`
  - Method `.test_toggle_persists_and_mutes_the_master_gain()`
- `class TestRadarTrafficLabels` - *NPC names must share the body-label collision map, not paint over it.*
  - Method `.setUpClass()`
  - Method `.test_traffic_labels_join_the_collision_map()`
- `class TestCombatGaugeHonesty` - *The DRIVES gauge must reflect the persisted engines-disable state, not a brace posture.*
  - Method `.setUpClass()`
  - Method `.test_engines_gauge_reads_persistent_disable()`
- `class TestCadetRibbonAtMinimumViewport` - *The onboarding ribbon must keep its content height at 1280x720.*
  - Method `.setUpClass()`
  - Method `.test_cadet_banner_opts_out_of_flex_shrink()`
- `class TestFactionEconomyCard` - *The faction card must show where money comes from and where it goes.*
  - Method `.setUpClass()`
  - Method `.test_card_lists_tax_trade_industry_and_upkeep()`
  - Method `.test_breakdown_wraps_between_figures_not_mid_value()`
  - Method `.test_card_shows_positive_net_in_green()`
  - Method `.test_card_shows_trade_partners_and_tech_progress()`
- `class TestVectorTravelCockpit` - *Open-space vectors need a visible reticle and the same transit animation as bodies.*
  - Method `.setUpClass()`
  - Method `.test_selected_vector_draws_a_reticle_and_course()`
  - Method `.test_point_travel_starts_the_transit_animation()`
  - Method `.test_transit_animation_marks_the_destination_vector()`
  - Method `.test_browser_review_can_select_a_vector()`
- `class TestWorldReliefCockpit` - *The target card must expose post-war rebuilding and relief controls.*
  - Method `.setUpClass()`
  - Method `.test_target_card_holds_rebuild_and_relief_actions()`
  - Method `.test_reconstruction_controls_have_stable_testids()`
  - Method `.test_browser_review_prepares_a_devastated_world()`
- `class TestBoardingCockpit` - *The combat card must expose a gated boarding action.*
  - Method `.setUpClass()`
  - Method `.test_combat_card_holds_a_board_button()`
  - Method `.test_board_button_is_gated_by_shields_hull_and_marine()`
  - Method `.test_board_button_quotes_the_published_odds()`
  - Method `.test_browser_review_prepares_a_boarding_action()`
- `class TestCombatReadTelegraph` - *The read button lives beside the other secondary tactics (ADR-563).*
  - Method `.setUpClass()`
  - Method `.test_the_button_is_in_the_secondary_grid()`
  - Method `.test_the_label_names_the_intent_exploit()`
  - Method `.test_the_button_disarms_while_armed()`
- `class TestNoMarketRoute` - *The no-exchange panel routes to the nearest dockable station (fun F4, ADR-570).*
  - Method `.setUpClass()`
  - Method `.test_the_empty_state_holds_a_route_button()`
  - Method `.test_the_button_routes_to_the_nearest_station()`
  - Method `.test_the_button_names_the_station_and_hides_while_in_transit()`
- `class TestRefitGoalPin` - *A pinned refit goal keeps its credit progress visible (fun F3, ADR-569).*
  - Method `.setUpClass()`
  - Method `.test_the_refit_panel_holds_a_goal_strip()`
  - Method `.test_upgrade_cards_offer_a_pin_control()`
  - Method `.test_the_goal_persists_browser_locally()`
  - Method `.test_the_goalline_names_progress_and_affordable_state()`
  - Method `.test_the_goal_line_clears_the_text_floor()`
- `class TestDossierEpithet` - *The pilot dossier quotes the commander's earned service title (ADR-554).*
  - Method `.setUpClass()`
  - Method `.test_the_dossier_holds_an_epithet_line()`
  - Method `.test_the_line_reads_the_snapshot_projection()`
  - Method `.test_the_next_title_is_shown_before_the_first_award()`
- `class TestFleetPrizeCockpit` - *Captured prizes must be sellable from the fleet manager.*
  - Method `.setUpClass()`
  - Method `.test_fleet_manager_has_a_sell_control()`
- `class TestFleetVeterancyCockpit` - *Escort cards must show rank progress and a drydock training control.*
  - Method `.setUpClass()`
  - Method `.test_fleet_cards_show_rank_progress_and_training()`
  - Method `.test_fleet_cards_show_patrol_cadence()`
  - Method `.test_fleet_cards_offer_captain_assignment()`
  - Method `.test_fleet_cards_offer_squadron_roles()`
  - Method `.test_fleet_cards_show_service_records()`
  - Method `.test_fleet_manager_shows_monthly_upkeep()`
- `class TestFleetStanceCockpit` - *Battle stance must be controllable and visible in the cockpit.*
  - Method `.setUpClass()`
  - Method `.test_cockpit_offers_three_stance_buttons()`
  - Method `.test_stance_controls_post_to_the_existing_endpoint()`
  - Method `.test_stance_layout_and_active_state_are_styled()`
- `class TestCaptainGambitCockpit` - *The combat card must offer the once-per-battle captain action.*
  - Method `.setUpClass()`
  - Method `.test_combat_card_has_a_captain_gambit_button()`
- `class TestCrewMedalsCockpit` - *Crew cards must show earned service medals.*
  - Method `.setUpClass()`
  - Method `.test_crew_rows_render_medals()`
  - Method `.test_medal_badges_are_styled()`
- `class TestMegastructureCockpit` - *The target card must expose megastructure restoration.*
  - Method `.setUpClass()`
  - Method `.test_target_card_has_a_restore_button()`
- `class TestOutpostSupplyCockpit` - *Outpost cards must expose supply hub linking and status.*
  - Method `.setUpClass()`
  - Method `.test_outpost_cards_offer_link_and_unlink()`
  - Method `.test_supply_bar_is_styled()`
- `class TestResearchQueueCockpit` - *The Empire research list must expose queue and cancel controls.*
  - Method `.setUpClass()`
  - Method `.test_research_rows_offer_queue_and_cancel()`
- `class TestOutpostModuleCockpit` - *The Empire tab must expose outpost module installation.*
  - Method `.setUpClass()`
  - Method `.test_outpost_rows_offer_a_module_installer()`
  - Method `.test_outpost_rows_offer_crew_assignment()`
  - Method `.test_outpost_rows_offer_integrity_repair()`
  - Method `.test_outpost_rows_offer_specialization()`
  - Method `.test_local_shipyard_shows_services_online()`
- `class TestQuantumAutomationCockpit` - *The quantum freight panel must expose the auto-freight policy.*
  - Method `.setUpClass()`
  - Method `.test_quantum_panel_offers_automation_controls()`
- `class TestTradeAutomationCockpit` - *The Commerce tab must expose the docked auto-trade broker.*
  - Method `.setUpClass()`
  - Method `.test_market_tab_holds_the_broker_controls()`
- `class TestDiplomacyActionsCockpit` - *Faction rows must expose improve, gift, alliance and ceasefire actions.*
  - Method `.setUpClass()`
  - Method `.test_diplomacy_rows_offer_the_full_action_set()`
- `class TestWarBondsCockpit` - *War cards must explain the bond payout terms.*
  - Method `.setUpClass()`
  - Method `.test_war_cards_show_bond_terms()`
- `class TestCockpitReadabilityAndContrastPolish` - *Audio icon state, display name resolvers, Codex claimed %, card line-clamp reset, and WCAG AA faction color.*
  - Method `.setUpClass()`
  - Method `.test_audio_toggle_uses_single_sync_helper()`
  - Method `.test_system_and_commodity_display_names_are_resolved()`
  - Method `.test_codex_badge_reports_claimed_percentage()`
  - Method `.test_procurement_small_resets_line_clamp_when_overflow_visible()`
  - Method `.test_character_profile_and_message_choice_prevent_clipping()`
  - Method `.test_safe_color_lifts_precursor_watch_violet_to_wcag_aa()`
- `class TestModalFocusRadarAndGalaxyLayout` - *Modal initial input focus, keyboard-only focusin tooltips, z-index 60 combat/anomaly overlays, and radar/galaxy label obstacles.*
  - Method `.setUpClass()`
  - Method `.test_dialog_focus_prefers_form_controls_before_close_buttons()`
  - Method `.test_focusin_tooltips_only_open_after_keyboard_navigation()`
  - Method `.test_combat_and_anomaly_cards_sit_in_modal_overlay_layer()`
  - Method `.test_target_card_obstacle_includes_event_combat_and_anomaly_cards()`
  - Method `.test_galaxy_view_routes_star_labels_around_obstacles_and_neighbors()`
  - Method `.test_event_popups_hide_during_combat_or_anomaly_and_cap_on_short_viewports()`
- `class TestBeginnerCockpitCompaction` - *Cadet Academy GUIDE ME control and default disclosures for Market filters, Escort Wing, Field Fabrication, and Story panels.*
  - Method `.setUpClass()`
  - Method `.test_cadet_banner_has_guide_me_button_and_handler()`
  - Method `.test_market_fleet_ship_and_story_use_default_disclosures()`
- `class TestJettisonOreControl` - *The cockpit offers the jettison the hold-full message recommends (ADR-356).*
  - Method `.setUpClass()`
  - Method `.test_the_control_sits_with_field_fabrication()`
  - Method `.test_the_handler_posts_the_documented_jettison_route()`
  - Method `.test_the_destructive_action_reads_as_a_warning()`
- `class TestDroneYieldBadgeHonesty` - *A full hold shows ore as waiting rather than ready (ADR-357).*
  - Method `.setUpClass()`
  - Method `.test_ore_waiting_is_derived_from_free_volume()`
  - Method `.test_both_states_are_written_and_explained()`
  - Method `.test_the_waiting_badge_is_styled_distinctly()`
- `class TestSupplyLockerControl` - *The SHIP tab's supply locker buys and uses station consumables (ADR-368/369).*
  - Method `.setUpClass()`
  - Method `.test_the_locker_sits_in_the_ship_tab_after_fabrication()`
  - Method `.test_the_disclosure_is_wired()`
  - Method `.test_render_ship_renders_the_locker()`
  - Method `.test_the_locker_is_built_from_the_catalog_and_manifest()`
  - Method `.test_each_use_effect_has_an_honest_gate()`
  - Method `.test_the_buttons_post_the_inventory_routes()`
  - Method `.test_the_rows_are_styled()`
- `class TestCombatDecoyControl` - *A held ECM decoy is usable from the combat card, not just the Ship tab (ADR-370).*
  - Method `.setUpClass()`
  - Method `.test_the_decoy_sits_with_the_secondary_combat_tactics()`
  - Method `.test_the_control_is_wired_to_the_inventory_route()`
  - Method `.test_the_button_state_reads_the_hold_and_explains_the_gate()`
  - Method `.test_the_low_fuel_flee_names_the_decoy_alternative()`

---

### [`tests/test_codex_claim_tour.py`](tests/test_codex_claim_tour.py)
> *Every ready codex entry stays claimable, not just the first (ADR-426).*

**Size**: `64` lines

**Classes:**
- `class CodexClaimTourTest`
  - Method `.test_the_first_ready_entry_is_claimed()`
  - Method `.test_a_second_ready_entry_is_claimable_after_the_first()`
  - Method `.test_the_same_entry_is_not_claimed_twice()`
  - Method `.test_nothing_ready_claims_nothing()`
  - Method `.test_the_signature_is_keyed_on_the_entry()`

**Functions:**
- `def _captain(entries)`

---

### [`tests/test_codex_escort_credit.py`](tests/test_codex_escort_credit.py)
> *Escort achievements credit the commission, not the current roster (ADR-424).*

**Size**: `110` lines

**Classes:**
- `class EscortLifetimeCreditTest`
  - Method `.test_commissioning_an_escort_credits_the_achievement()`
  - Method `.test_selling_the_only_escort_keeps_the_achievement()`
  - Method `.test_dismissing_the_only_escort_keeps_the_achievement()`
  - Method `.test_giving_a_captain_keeps_the_credit_after_a_recall()`
  - Method `.test_three_commissions_count_even_one_at_a_time()`
  - Method `.test_a_legacy_save_still_counts_the_current_roster()`
  - Method `.test_the_higher_of_roster_and_commissions_wins()`

**Functions:**
- `def _engine()`
- `def _member_id(engine)`
- `def _dock(engine)`

---

### [`tests/test_codex_fingerprint.py`](tests/test_codex_fingerprint.py)
> *The codex fingerprint canary pins seeds 1 and 42 identity (ADR-512 class).*

**Size**: `276` lines

**Classes:**
- `class CodexIdentityTest`
  - Method `.test_completed_entry_reward_is_part_of_the_identity()`
  - Method `.test_next_level_thresholds_are_part_of_the_canary_identity()`
  - Method `.test_commander_trained_fields_are_part_of_the_canary_identity()`
  - Method `.test_golden_metadata_must_match()`
  - Method `.test_commander_level_and_skill_points_are_part_of_the_canary_identity()`
  - Method `.test_executed_step_count_is_part_of_the_canary_identity()`
  - Method `.test_codex_entry_order_is_part_of_the_canary_identity()`
  - Method `.test_pilot_specialization_order_is_part_of_the_canary_identity()`
  - Method `.test_pilot_specializations_are_part_of_the_canary_identity()`
  - Method `.test_pilot_progression_is_part_of_the_canary_identity()`
  - Method `.test_pilot_xp_is_part_of_the_canary_identity()`
  - Method `.test_claim_order_is_part_of_the_canary_identity()`
  - Method `.test_play_seed_emits_claimed_date()`
  - Method `.test_claimed_date_is_part_of_the_canary_identity()`
  - Method `.test_measure_pins_per_entry_codex_identity()`
  - Method `.test_golden_with_a_stale_algorithm_is_refused()`
- `class GoldenDisciplineTest`
  - Method `.test_write_golden_refuses_a_run_with_engine_errors()`
  - Method `.test_write_golden_requires_review_of_an_existing_pin()`
- `class CodexFingerprintTest`
  - Method `.test_fast_pair_is_exactly_seeds_1_and_42()`
  - Method `.test_fingerprint_changes_when_a_codex_value_drifts()`
  - Method `.test_fingerprint_is_canonical_regardless_of_key_order()`

---

### [`tests/test_codex_next_goals.py`](tests/test_codex_next_goals.py)
> *The codex projects the nearest goals instead of only listing 62 milestones.*

**Size**: `44` lines

**Classes:**
- `class CodexNextGoalTest`
  - Method `.test_report_projects_the_three_nearest_open_goals()`
  - Method `.test_cli_shows_the_projection()`
  - Method `.test_cockpit_has_a_stable_projection_hook()`

---

### [`tests/test_codex_progression.py`](tests/test_codex_progression.py)
> *Codex milestones for pacts, captains, outposts and auto-freight.*

**Size**: `94` lines

**Classes:**
- `class CodexProgressionTest`
  - Method `._state()`
  - Method `.test_new_metrics_read_state()`
  - Method `.test_new_milestones_complete_and_are_listed()`
  - Method `.test_repair_outpost_increments_the_codex_stat()`
  - Method `.test_codex_stats_cover_all_labeled_metrics()`

---

### [`tests/test_codex_sweep.py`](tests/test_codex_sweep.py)
> *The codex sweep tool grades a run and fails when an entry stays open (ADR-476).*

**Size**: `77` lines

**Classes:**
- `class CodexSweepTest`
  - Method `._run(rows, argv)`
  - Method `.test_a_complete_sweep_passes()`
  - Method `.test_an_open_entry_fails_the_sweep()`
  - Method `.test_an_engine_error_fails_the_sweep()`
  - Method `.test_the_default_seed_list_is_the_benchmark_six()`
  - Method `.test_misuse_is_refused()`
  - Method `.test_json_mode_reports_the_same_verdict()`

**Functions:**
- `def _row(seed, completed, errors)`

---

### [`tests/test_combat_focus.py`](tests/test_combat_focus.py)
> *The combat card is an alert dialog that takes keyboard focus on a new fight and returns it afterwards.*

**Size**: `36` lines

**Classes:**
- `class TestCombatFocus`
  - Method `.test_the_card_is_declared_an_alert_dialog()`
  - Method `.test_a_new_fight_focuses_the_first_enabled_action_once()`
  - Method `.test_the_end_of_combat_restores_the_previous_focus()`

---

### [`tests/test_combat_power_swing.py`](tests/test_combat_power_swing.py)
> *A combat power swing is a bounded pre-fight lever (ADR-564).*

**Size**: `325` lines

**Classes:**
- `class TestPowerSwing`
  - Method `.test_a_swing_moves_power_and_keeps_the_total()`
  - Method `.test_the_swing_raises_the_evasive_burn_chance()`
  - Method `.test_two_swings_per_fight_then_refused()`
  - Method `.test_economy_mode_caps_the_swing_at_five()`
  - Method `.test_overdrive_adds_reactor_heat()`
  - Method `.test_a_swing_refuses_without_combat()`
  - Method `.test_unknown_system_and_zero_delta_are_refused()`
  - Method `.test_power_cannot_go_below_zero()`
  - Method `.test_an_old_save_defaults_the_swing_counter()`
  - Method `.test_the_cli_help_and_map_cover_the_swing()`
  - Method `.test_the_cli_command_reaches_the_engine()`
- `class TestPowerSwingCockpit` - *The cockpit exposes two clicks, not a hidden slash command (ADR-565).*
  - Method `._static(name)`
  - Method `.test_the_control_lives_in_the_secondary_tactics()`
  - Method `.test_the_control_quotes_swings_left_and_posts_the_action()`
  - Method `.test_the_engine_accepts_the_colon_action()`
  - Method `.test_a_malformed_swing_refuses_instead_of_raising()`
- `class TestCombatParserReachability` - *Every dispatchable combat action must survive argparse (ADR-572).*
  - Method `._parser_choices()`
  - Method `._dispatch_keys()`
  - Method `.test_every_dispatched_action_is_accepted_by_argparse()`
  - Method `.test_read_and_power_pass_the_real_parser()`
  - Method `.test_power_survives_the_real_parser_with_two_arguments()`
- `class TestCombatStatusAndMessage` - *`combat` alone must show the status card, and the swing message must read cleanly.*
  - Method `.test_the_message_never_prints_a_double_sign()`
  - Method `.test_a_negative_swing_reads_cleanly()`
  - Method `.test_combat_with_no_action_shows_the_status_card()`

**Functions:**
- `def _combat(**fields)`
- `def _engine(power, combat, mode)`

---

### [`tests/test_combat_save_parity.py`](tests/test_combat_save_parity.py)
> *A fight saved mid-battle resumes the exact same exchange (ADR-411).*

**Size**: `84` lines

**Classes:**
- `class CombatSaveParityTest`
  - Method `.test_a_saved_fight_resumes_the_exact_exchange()`
  - Method `.test_two_rounds_stay_in_step_after_a_reload()`
  - Method `.test_the_spent_gambit_and_evasion_bonus_survive_the_save()`

**Functions:**
- `def _strip_clock(value, key)`
- `def _combat_engine(seed)`

---

### [`tests/test_combat_tactics.py`](tests/test_combat_tactics.py)
> *Comprehensive unit tests for Tactical Subsystem Targeting, Combat Heat, and Field Munition Fabrication.*

**Size**: `350` lines

**Classes:**
- `class WeatherTestEngine`
  - Method `._stable_unit(*args, **kwargs)`
- `class CombatTacticsAndMunitionsTest`
  - Method `._engine(wep_power, reactor_mode)`
  - Method `.test_target_engines_cripples_drive_manifolds()`
  - Method `.test_engines_strike_collapses_evasion_for_the_rest_of_the_fight()`
  - Method `.test_legacy_combat_payload_defaults_engines_enabled()`
  - Method `.test_target_bridge_requires_sufficient_weapon_power()`
  - Method `.test_target_bridge_critical_strike_and_command_panic()`
  - Method `.test_point_defense_reports_the_intercepted_counter_battery()`
  - Method `.test_combat_reactor_thermal_curve()`
  - Method `.test_combat_heat_uses_live_reactor_modes()`
  - Method `.test_fabricate_patch_kit_success_and_guards()`
  - Method `.test_fabricate_fuel_cell_success_and_guards()`
  - Method `.test_solar_weather_telemetry_and_hazard()`
  - Method `.test_solar_weather_jump_deflection_and_surge()`
- `class ShieldAbsorbRechargeTest` - *Absorb is a burst save, not an indefinite tank (ADR-463).*
  - Method `._engine(enemy_damage)`
  - Method `.test_absorb_opens_a_recharge_and_refuses_until_it_expires()`
  - Method `.test_absorb_cannot_sustain_the_fight_forever()`
  - Method `.test_legacy_combat_payload_defaults_absorb_ready()`

---

### [`tests/test_combat_telegraph_counter.py`](tests/test_combat_telegraph_counter.py)
> *Reading the enemy telegraph arms one deterministic exploit (ADR-562).*

**Size**: `204` lines

**Classes:**
- `class TestTelegraphCatalog`
  - Method `.test_every_intent_has_a_profile()`
  - Method `.test_profiles_are_deterministic_data()`
- `class TestReadTelegraph`
  - Method `.test_reading_arms_the_exploit_without_spending_the_turn()`
  - Method `.test_a_second_read_is_refused()`
  - Method `.test_reading_outside_combat_is_refused()`
- `class TestBraceExploit`
  - Method `._hit(exploit)`
  - Method `.test_the_read_ignores_the_brace_guard_and_adds_damage()`
  - Method `.test_the_exploit_is_consumed_by_the_action()`
- `class TestEvadeExploit`
  - Method `.test_the_read_ignores_the_jink()`
- `class TestExecuteExploit`
  - Method `.test_the_read_halves_the_execute_counter_battery()`
- `class TestExploitPersistence`
  - Method `.test_an_old_save_without_the_field_arms_nothing()`
  - Method `.test_the_armed_flag_round_trips()`
- `class TestCockpitSurface` - *The cockpit answers the telegraph with one button (ADR-563).*
  - Method `.test_the_button_lives_in_the_secondary_tactics_grid()`
  - Method `.test_the_button_quotes_the_intent_and_the_armed_state()`
- `class TestCliSurface`
  - Method `.test_the_help_lists_the_read_maneuver()`

**Functions:**
- `def _combat(intent, **fields)`
- `def _engine(intent, **fields)`

---

### [`tests/test_combat_void_depth.py`](tests/test_combat_void_depth.py)
> *Regression tests for progression-scaled combat and Hollow resonance risk/reward.*

**Size**: `393` lines

**Classes:**
- `class TestProgressionThreatScaling`
  - Method `.test_threat_multiplier_starts_flat_and_grows()`
  - Method `.test_generated_enemy_scales_with_threat_level()`
  - Method `.test_dreadnought_boss_is_gated_behind_mastery()`
- `class TestEarlyCombatRisk`
  - Method `.test_a_marauder_costs_hull_to_a_fresh_corvette()`
  - Method `.test_defensive_actions_also_end_in_defeat()`
  - Method `.test_a_destroyed_ship_cannot_tick_back_to_life()`
  - Method `.test_zero_hull_ends_combat_as_a_defeat_without_bounty()`
- `class TestBoardingAndPrizeCapture`
  - Method `._engine_with_combat(*, shield, hull, marine)`
  - Method `.test_a_crippled_enemy_can_be_captured_as_a_prize()`
  - Method `.test_a_failed_boarding_action_injures_the_marine_party()`
  - Method `.test_boarding_rejects_an_injured_marine_party()`
  - Method `.test_boarding_prefers_a_fit_marine_over_an_injured_veteran()`
  - Method `.test_boarding_requires_down_shields_low_hull_and_a_marine()`
- `class TestEvasiveBurnDiscipline`
  - Method `._engine(fuel, streak, combo)`
  - Method `.test_successful_evasive_burn_costs_fuel_and_resets_streak()`
  - Method `.test_failed_evasive_burn_still_burns_fuel_and_keeps_combat()`
  - Method `.test_evasive_burn_requires_fuel()`
- `class TestVoidResonance`
  - Method `.setUp()`
  - Method `.tearDown()`
  - Method `._traversal(started, arrival, resonance, stability)`
  - Method `._set_void_ship(traversal, credits, visited)`
  - Method `.test_resonance_defaults_and_roundtrips()`
  - Method `.test_storm_accumulates_resonance_with_low_stability_premium()`
  - Method `.test_status_projects_resonance_payout()`
  - Method `.test_arrival_pays_resonance_credits_and_xp()`
  - Method `.test_emergency_emerge_pays_only_prorated_resonance()`
  - Method `.test_cli_and_cockpit_expose_resonance()`

---

### [`tests/test_commerce_net_price_ui.py`](tests/test_commerce_net_price_ui.py)
> *The Commerce table shows, and judges profit by, the net sell price (ADR-282).*

**Size**: `25` lines

**Classes:**
- `class CommerceNetPriceUiTests`
  - Method `.test_table_and_winners_use_the_net_price()`

---

### [`tests/test_comms.py`](tests/test_comms.py)
> *Unified comms report/action, REST and CLI tests.*

**Size**: `168` lines

**Classes:**
- `class TestCommsReport`
  - Method `.test_report_has_every_section()`
  - Method `.test_captains_and_inbox_are_populated()`
  - Method `.test_summary_and_snapshot()`
- `class TestCommsActions`
  - Method `.test_hail_captain()`
  - Method `.test_send_and_read_message()`
  - Method `.test_choose_message_branch()`
  - Method `.test_invalid_action_is_rejected()`
- `class TestCommsSurfaces`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, payload)`
  - Method `.test_get_endpoint_returns_report()`
  - Method `.test_action_endpoint_hails()`
  - Method `.test_cli_sections()`

**Functions:**
- `def _base()`

---

### [`tests/test_connection_banner.py`](tests/test_connection_banner.py)
> *A dead telemetry link must be announced in the cockpit (ADR-581).*

**Size**: `69` lines

**Classes:**
- `class TestConnectionBanner`
  - Method `.test_the_banner_exists_and_starts_hidden()`
  - Method `.test_poll_failures_are_counted_and_announced()`
  - Method `.test_a_successful_poll_clears_the_banner_and_logs()`
  - Method `.test_the_banner_names_the_failure_and_the_fix()`
  - Method `.test_the_banner_clears_the_text_floor_and_hides_when_online()`
  - Method `.test_the_state_flags_start_clean()`

**Functions:**
- `def _read(name)`

---

### [`tests/test_contract_cards_keep_size.py`](tests/test_contract_cards_keep_size.py)
> *Contract cards keep their content height inside the scrolling list (ADR-280).*

**Size**: `26` lines

**Classes:**
- `class ContractCardsKeepSizeTests`
  - Method `.test_cards_do_not_shrink_in_the_fixed_height_list()`

---

### [`tests/test_corsair_policy.py`](tests/test_corsair_policy.py)
> *The post-story captain fights pirates up to the corsair milestone (ADR-441).*

**Size**: `69` lines

**Classes:**
- `class CorsairPolicyTest`
  - Method `.test_a_strong_post_story_ship_fights()`
  - Method `.test_a_damaged_ship_still_evades()`
  - Method `.test_the_short_gate_always_evades()`
  - Method `.test_the_milestone_ends_the_fights()`
  - Method `.test_the_next_pirate_is_fought_below_the_target()`
  - Method `.test_the_threshold_is_half_the_hull()`
  - Method `.test_no_pirate_resolves_nothing()`
  - Method `.test_the_target_mirrors_the_codex_entry()`

**Functions:**
- `def _captain(hull, max_hull, completed, fought)`

---

### [`tests/test_creation_first_launch.py`](tests/test_creation_first_launch.py)
> *Character creation works on a first launch, before any game state has loaded (ADR-286).*

**Size**: `24` lines

**Classes:**
- `class CreationFirstLaunchTests`
  - Method `.test_origin_catalog_falls_back_to_the_cached_catalogs()`

---

### [`tests/test_creation_origins_ui.py`](tests/test_creation_origins_ui.py)
> *The Character Creation origin dropdown offers exactly the engine's origins and shows what each grants.*

**Size**: `44` lines

**Classes:**
- `class TestCreationOrigins`
  - Method `.test_the_dropdown_offers_exactly_the_catalog_origins()`
  - Method `.test_every_option_label_states_its_skill_bonuses()`
  - Method `.test_every_option_value_grants_training_in_the_engine()`
  - Method `.test_a_description_line_follows_the_selection()`

**Functions:**
- `def _options()`

---

### [`tests/test_crew_battle_credit.py`](tests/test_crew_battle_credit.py)
> *Victories credit every active crew member, so the Combat Veteran medal is reachable.*

**Size**: `105` lines

**Classes:**
- `class TestBattleCredit`
  - Method `.test_every_active_crew_member_gets_a_battle_credit()`
  - Method `.test_three_victories_earn_the_combat_veteran_medal()`
  - Method `.test_injured_crew_do_not_get_a_credit()`
  - Method `.test_medals_are_announced_in_the_victory_line()`
  - Method `.test_no_credit_without_a_victory()`

**Functions:**
- `def _member(member_id, role, **fields)`
- `def _engine(crew)`
- `def _fight(engine, index)`

---

### [`tests/test_crew_command.py`](tests/test_crew_command.py)
> *Unified crew/away report and action tests.*

**Size**: `176` lines

**Classes:**
- `class TestCrewReport`
  - Method `.test_report_has_roster_and_away()`
  - Method `.test_summary_and_snapshot()`
- `class TestCrewActions`
  - Method `.test_recruit_train_and_dismiss()`
  - Method `.test_station_assign_and_clear()`
  - Method `.test_shore_leave_reports_something()`
  - Method `.test_away_launch_and_recall()`
  - Method `.test_invalid_action_is_rejected()`
- `class TestCrewSurfaces`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, payload)`
  - Method `.test_get_endpoint_returns_report()`
  - Method `.test_action_endpoint_assigns_station()`
  - Method `.test_cli_overview_and_away_sections()`

**Functions:**
- `def _base()`

---

### [`tests/test_crew_ids.py`](tests/test_crew_ids.py)
> *Crew ids stay unique when the roster shrinks and refills (ADR-403).*

**Size**: `44` lines

**Classes:**
- `class UniqueCrewIdTest`
  - Method `.test_the_helper_skips_a_reused_suffix()`
  - Method `.test_the_helper_keeps_the_natural_index_when_it_is_free()`
  - Method `.test_the_helper_reports_a_missing_role()`
- `class RecruitAfterDismissTest`
  - Method `.setUp()`
  - Method `.test_a_recruit_after_a_dismissal_never_reuses_an_id()`

---

### [`tests/test_crew_medals.py`](tests/test_crew_medals.py)
> *Crew service medals: thresholds, morale, battle credit and persistence.*

**Size**: `143` lines

**Classes:**
- `class CrewMedalThresholdTest`
  - Method `.test_battle_medal_is_awarded_once_and_lifts_morale()`
  - Method `.test_away_medal_is_awarded_at_five_missions()`
  - Method `.test_legacy_crew_defaults_to_no_medals()`
- `class CrewMedalEngineTest`
  - Method `._engine()`
  - Method `._victory(engine)`
  - Method `.test_three_victories_award_the_combat_medal()`
  - Method `.test_away_mission_awards_the_explorer_medal()`
  - Method `.test_codex_counts_all_crew_medals()`

---

### [`tests/test_customs_risk_status.py`](tests/test_customs_risk_status.py)
> *The status snapshot warns about customs risk while contraband is in the hold.*

**Size**: `42` lines

**Classes:**
- `class CustomsRiskStatusTest`
  - Method `.test_clean_hold_has_no_warning()`
  - Method `.test_contraband_quotes_the_worst_adjacent_high_security_cordon()`
  - Method `.test_routing_power_to_the_sensors_lowers_the_quote()`

**Functions:**
- `def _engine(cargo)`

---

### [`tests/test_customs_seed_identity.py`](tests/test_customs_seed_identity.py)
> *Customs encounters must be deterministic per save seed, not alias seed 0 to 42.*

**Size**: `49` lines

**Classes:**
- `class CustomsSeedIdentityTest`
  - Method `._fingerprint(seed)`
  - Method `.test_seed_zero_is_not_aliased_to_seed_42()`
  - Method `.test_seed_zero_is_stable()`
- `class JumpCustomsTriggerTest` - *A contraband run through a high-security jump can actually trigger the*
  - Method `.test_jump_with_contraband_triggers_the_customs_encounter()`

---

### [`tests/test_decision_cadence.py`](tests/test_decision_cadence.py)
> *The captain runs decisions at the frequent cadence for the decision milestone (ADR-445).*

**Size**: `53` lines

**Classes:**
- `class DecisionCadenceTest`
  - Method `.test_the_first_step_sets_the_frequent_cadence()`
  - Method `.test_a_pending_decision_resolves_with_the_first_choice()`
  - Method `.test_the_frequent_cadence_widens_the_decision_windows()`
  - Method `.test_the_target_mirrors_the_codex_entry()`

**Functions:**
- `def _captain()`

---

### [`tests/test_decision_focus.py`](tests/test_decision_focus.py)
> *The decision popup takes keyboard focus on a new decision, keeps it across rebuilds and returns it.*

**Size**: `36` lines

**Classes:**
- `class TestDecisionFocus`
  - Method `.test_a_new_decision_remembers_the_opener_and_focuses_a_choice_once()`
  - Method `.test_a_rebuild_keeps_focus_on_the_same_choice()`
  - Method `.test_resolving_returns_focus_to_the_opener()`

**Functions:**
- `def _block()`

---

### [`tests/test_devastation_batch_deaths.py`](tests/test_devastation_batch_deaths.py)
> *Batched devastation deaths must compound, not wipe a world in one step.*

**Size**: `23` lines

**Classes:**
- `class DevastationBatchTest`
  - Method `.test_large_batch_does_not_wipe_a_devastated_world()`
  - Method `.test_one_tick_is_unchanged_by_compounding()`

---

### [`tests/test_dialog_semantics.py`](tests/test_dialog_semantics.py)
> *Overlays are real dialogs: labelled, modal, and they take and return keyboard focus.*

**Size**: `44` lines

**Classes:**
- `class TestDialogSemantics`
  - Method `.test_each_overlay_is_a_labelled_modal_dialog()`
  - Method `.test_one_observer_manages_focus_for_every_open_and_close_path()`
  - Method `.test_focus_moves_in_on_open_and_is_restored_on_close()`

---

### [`tests/test_disabled_buttons_dim.py`](tests/test_disabled_buttons_dim.py)
> *Disabled HUD buttons look disabled (ADR-279).*

**Size**: `30` lines

**Classes:**
- `class DisabledButtonsDimTests`
  - Method `.test_btn_hud_disabled_is_dimmed_and_blocked()`

---

### [`tests/test_disabled_reasons.py`](tests/test_disabled_reasons.py)
> *Disabled perk and upgrade buttons explain themselves instead of failing silently.*

**Size**: `37` lines

**Classes:**
- `class TestDisabledReasons`
  - Method `.test_perk_button_names_the_missing_point_or_prerequisite()`
  - Method `.test_upgrade_button_states_the_credit_shortfall_or_installed_state()`
  - Method `.test_a_reason_is_only_set_when_the_button_is_disabled()`
  - Method `.test_training_weapons_modules_and_chassis_explain_a_disabled_state()`

---

### [`tests/test_dismiss_hotkey.py`](tests/test_dismiss_hotkey.py)
> *X dismisses the visible event notifications through their own DISMISS buttons.*

**Size**: `32` lines

**Classes:**
- `class TestDismissHotkey`
  - Method `.test_x_calls_the_dismisser()`
  - Method `.test_the_dismisser_clicks_each_real_button_so_server_state_updates()`
  - Method `.test_it_does_nothing_without_notifications()`
  - Method `.test_the_controls_reference_lists_the_key()`

---

### [`tests/test_distress_call.py`](tests/test_distress_call.py)
> *Distress call: a truly stranded ship can summon a rescue tender, at a price, through every surface.*

**Size**: `171` lines

**Classes:**
- `class TestDistressCall`
  - Method `.test_rescue_delivers_fuel_charges_the_fee_and_costs_time()`
  - Method `.test_fee_never_exceeds_what_the_captain_holds()`
  - Method `.test_a_broke_captain_is_still_rescued()`
  - Method `.test_guards_refuse_without_changing_state()`
  - Method `.test_it_is_refused_while_an_encounter_freezes_flight()`
- `class TestSurfaces`
  - Method `.test_engineering_action_and_report()`
  - Method `.test_cli_engineering_distress_saves()`
  - Method `.test_rest_engineering_action()`
- `class TestSnapshotVerdict`
  - Method `.test_snapshot_carries_the_engines_verdict_only_when_fuel_is_low()`
  - Method `.test_a_low_tank_that_can_still_jump_is_not_offered_a_rescue()`
  - Method `.test_the_gate_matches_the_gauges_rounded_low_state()`
- `class TestScoopFirst`
  - Method `.test_a_stranded_ship_orbiting_a_scoopable_body_is_told_to_scoop()`
  - Method `.test_scooping_is_not_assumed_when_nothing_scoopable_is_in_orbit()`

**Functions:**
- `def _stranded(credits, fuel, cargo)`

---

### [`tests/test_distress_cockpit.py`](tests/test_distress_cockpit.py)
> *Cockpit: the low-fuel gauge offers the rescue when no cell or titanium remains.*

**Size**: `26` lines

**Classes:**
- `class TestCockpit`
  - Method `.test_low_fuel_gauge_offers_the_rescue_when_nothing_else_remains()`
  - Method `.test_the_offer_follows_the_engines_verdict_not_a_client_guess()`
  - Method `.test_the_chip_text_returns_to_burn_cell_when_cells_exist()`

---

### [`tests/test_docs_truth.py`](tests/test_docs_truth.py)
> *The numbers the docs state match the code and the committed baseline (ADR-497).*

**Size**: `93` lines

**Classes:**
- `class BaselineIdentityTruthTest`
  - Method `.test_both_baseline_identities_are_pinned()`
- `class NarrativeTruthTest`
  - Method `.test_story_and_chain_agree_on_gate_count_and_age()`
  - Method `.test_the_decision_count_matches_the_engine()`
  - Method `.test_click_map_note_is_not_stale()`
  - Method `.test_shipyard_refit_parity_is_documented()`
- `class DocsTruthTest`
  - Method `.test_the_baseline_literals_are_pinned()`
  - Method `.test_the_map_sizes_match_the_engine()`
  - Method `.test_the_mechanic_counts_match_the_committed_baseline()`
  - Method `.test_the_guide_milestone_count_matches_the_codex()`

---

### [`tests/test_drone_partial_collection.py`](tests/test_drone_partial_collection.py)
> *Drone haul collection fills the hold in part instead of refusing an oversized harvest.*

**Size**: `81` lines

**Classes:**
- `class PartialDroneCollectionTest`
  - Method `.test_an_oversized_haul_fills_the_free_volume_and_keeps_the_rest()`
  - Method `.test_xp_scales_with_the_units_actually_hauled()`
  - Method `.test_a_haul_that_fits_is_collected_whole()`
  - Method `.test_a_full_hold_still_banks_credits()`
  - Method `.test_no_room_and_no_credits_is_refused()`
  - Method `.test_singular_amounts_read_naturally()`

**Functions:**
- `def _engine(cargo, capacity, accumulated, credits_accumulated, efficiency)`

---

### [`tests/test_economy.py`](tests/test_economy.py)
> *Unit tests for the dynamic galactic economy, stockpiles, events, and trade routes.*

**Size**: `324` lines

**Classes:**
- `class TestInitialEconomy` - *Verify baseline economy generation across the galaxy.*
  - Method `.setUp()`
  - Method `.test_every_system_has_a_market()`
  - Method `.test_stockpiles_are_positive()`
  - Method `.test_initial_event_is_seeded()`
- `class TestTickGlobalEconomy` - *Verify production, consumption, event decay, and last-updated tracking.*
  - Method `.setUp()`
  - Method `.test_production_and_consumption_rates_apply()`
  - Method `.test_last_updated_tick_advances()`
  - Method `.test_events_decay_and_expire()`
- `class TestDynamicMarketQuotes` - *Verify localized quote computation and profitable route discovery.*
  - Method `.setUp()`
  - Method `.test_quote_has_positive_spread()`
  - Method `.test_events_shift_local_prices()`
  - Method `.test_trade_routes_are_sorted_and_cross_system()`
  - Method `.test_faction_standing_influences_quote()`
  - Method `.test_same_station_trade_cannot_arbitrage()`
  - Method `.test_same_station_reorbit_keeps_the_arbitrage_guard()`
  - Method `.test_new_game_clears_and_load_preserves_the_arbitrage_guard()`
  - Method `.test_load_does_not_reopen_same_station_arbitrage()`
  - Method `.test_friendly_standing_is_applied_once_on_purchase()`
  - Method `.test_friendly_standing_cannot_arbitrage_locally()`
  - Method `.test_sell_from_depot_uses_dynamic_quote_and_updates_stockpiles()`
- `class TestTickNonPositiveIsNoop`
  - Method `.test_tick_negative_and_zero_ticks_rejected()`
- `class CargoVolumeSnapshotTest` - *The state snapshot carries real cargo volume so clients stop guessing (ADR-343).*
  - Method `.test_snapshot_ship_reports_used_and_free_volume()`
  - Method `.test_snapshot_free_volume_never_goes_negative()`
- `class EconomyTickCoercionTest`
  - Method `.test_string_tick_count_matches_integer_tick_count()`
  - Method `.test_infinite_float_tick_count_falls_back_to_one_tick()`
- `class TestGalacticRouteTruth`
  - Method `.test_cli_and_snapshot_expose_a_net_column()`
  - Method `.test_routes_quote_the_net_price_a_sale_pays()`

---

### [`tests/test_economy_rebalance.py`](tests/test_economy_rebalance.py)
> *Unit tests for economic volatility events, faction trade margins, and drydock wear overhaul.*

**Size**: `113` lines

**Classes:**
- `class TestEconomyRebalance`
  - Method `.setUp()`
  - Method `.test_new_dynamic_event_templates_registered()`
  - Method `.test_spread_widens_in_crisis_and_narrows_in_boom()`
  - Method `.test_allied_faction_margin_bonus()`
  - Method `.test_overhaul_ship_drydock_wear()`

---

### [`tests/test_empire.py`](tests/test_empire.py)
> *Unified empire report/action, REST and CLI tests.*

**Size**: `191` lines

**Classes:**
- `class TestEmpireReport`
  - Method `.test_report_has_every_empire_section()`
  - Method `.test_summary_and_snapshot()`
- `class TestEmpireActions`
  - Method `.test_research_start_queue_and_cancel()`
  - Method `.test_build_and_upgrade_outpost()`
  - Method `.test_restore_megastructure()`
  - Method `.test_diplomacy_gift()`
  - Method `.test_invalid_action_is_rejected()`
- `class TestEmpireSurfaces`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, payload)`
  - Method `.test_get_endpoint_returns_the_report()`
  - Method `.test_action_endpoint_starts_research()`
  - Method `.test_cli_status_and_sections()`

**Functions:**
- `def _base()`

---

### [`tests/test_empire_character_fleet.py`](tests/test_empire_character_fleet.py)
> *Regression tests for character, research, outposts, factions, fleet, and travel additions.*

**Size**: `543` lines

**Classes:**
- `class CharacterResearchOutpostTest`
  - Method `.setUp()`
  - Method `.test_character_state_round_trip_and_age()`
  - Method `.test_train_skill_requires_points_and_valid_skill()`
  - Method `.test_emergency_repair_ability_heals_and_sets_cooldown()`
  - Method `.test_high_skill_unlocks_the_late_abilities()`
  - Method `.test_overclock_is_a_timed_reactor_surge()`
  - Method `.test_research_project_completes_on_tick()`
  - Method `.test_unknown_research_project_rejected()`
  - Method `._promote_to_commander()`
  - Method `.test_outpost_charter_requires_mastery_level_2()`
  - Method `.test_level_2_promotion_announces_the_charter_unlock()`
  - Method `.test_charter_announcement_fires_once_on_the_crossing()`
  - Method `.test_small_xp_awards_stay_silent_about_charters()`
  - Method `.test_academy_run_promotes_to_commander_and_charters_a_colony()`
  - Method `.test_colonial_contracts_generate_from_template()`
  - Method `.test_founding_an_outpost_progresses_colonial_contracts()`
  - Method `.test_outpost_charter_unlocks_at_mastery_level_2()`
  - Method `.test_outpost_builds_and_produces_on_tick()`
  - Method `.test_outpost_requires_orbit()`
  - Method `.test_outposts_pay_back_over_multiple_months()`
  - Method `.test_outpost_upgrade_costs_less_than_building_and_adds_quarter_output()`
  - Method `.test_old_outposts_use_the_current_catalog_yields()`
  - Method `.test_commander_creation_reconciles_rank_seven_unlocks()`
  - Method `.test_constructor_reconciles_rank_seven_unlocks()`
  - Method `.test_overclock_surge_decays_once_per_combat_turn()`
  - Method `.test_loading_an_old_save_reconciles_rank_seven_unlocks()`
  - Method `.test_failed_ability_checks_do_not_burn_the_cooldown()`
  - Method `.test_snapshot_exposes_ability_cooldown_totals()`
  - Method `.test_old_reactor_saves_default_the_surge_fields()`
- `class FactionDiplomacyWarTest`
  - Method `.setUp()`
  - Method `.test_leaders_generated_deterministically()`
  - Method `.test_diplomacy_improve_and_no_captain_declared_war()`
  - Method `.test_resolve_wars_captures_and_eliminates_faction()`
- `class FleetAndNavigationTest`
  - Method `.setUp()`
  - Method `.test_escort_purchase_requires_credits_and_dock()`
  - Method `.test_fleet_damage_and_casualties()`
  - Method `.test_battle_stance_and_solar_panel_upgrade()`
  - Method `.test_route_planning()`
  - Method `.test_black_holes_and_ring_worlds_exist()`
- `class NewSystemsSerializationAndCLITest`
  - Method `.test_snapshot_outpost_options_match_what_the_server_accepts()`
  - Method `.test_game_state_round_trip_preserves_new_fields()`
  - Method `.test_new_cli_commands_run()`
  - Method `.test_cockpit_fleet_character_empire_and_void_fade_wiring()`
- `class TestCommanderBackgrounds`
  - Method `.test_navigator_background_grants_origin_training()`
  - Method `.test_background_matching_is_case_insensitive()`
  - Method `.test_unknown_background_passes_through_without_bonus()`
  - Method `.test_background_bonuses_apply_after_budget_validation()`

---

### [`tests/test_encounter_focus.py`](tests/test_encounter_focus.py)
> *A blocking encounter card is an alert dialog that takes keyboard focus when it appears and returns it when it resolves.*

**Size**: `44` lines

**Classes:**
- `class TestEncounterFocus`
  - Method `.test_the_card_is_declared_an_alert_dialog()`
  - Method `.test_a_new_encounter_moves_focus_to_its_first_enabled_action()`
  - Method `.test_resolving_the_encounter_restores_the_previous_focus()`
  - Method `.test_a_rebuild_keeps_focus_on_the_same_action()`
  - Method `.test_focus_is_only_stolen_once_per_encounter()`

---

### [`tests/test_encounter_readability.py`](tests/test_encounter_readability.py)
> *Encounter cards: action descriptions meet the cockpit's 12px readability floor.*

**Size**: `24` lines

**Classes:**
- `class TestEncounterReadability`
  - Method `.test_choice_check_is_at_least_12px()`

---

### [`tests/test_encounters.py`](tests/test_encounters.py)
> *Unified blocking-encounter payload, resolver, REST and CLI tests.*

**Size**: `398` lines

**Classes:**
- `class TestAnomalyCheckReadiness` - *Anomaly actions say whether their power check passes with the ship's real output.*
  - Method `._report(power)`
  - Method `.test_actions_report_ready_and_failing_checks()`
  - Method `.test_engine_effective_power_is_used_not_the_allocation()`
  - Method `.test_without_power_the_old_detail_remains()`
- `class TestEncounterPayload`
  - Method `.test_no_active_encounter()`
  - Method `.test_decision_has_priority()`
  - Method `.test_pirate_payload_reports_costs_and_disabled_actions()`
  - Method `.test_customs_payload_reports_fine_bribe_and_fuel()`
  - Method `.test_anomaly_and_decision_expose_their_choices()`
- `class TestPirateEvadeOdds` - *The encounter card states the same clean/damage split the engine rolls (ADR-545).*
  - Method `.test_card_states_the_real_clean_and_damage_odds()`
  - Method `.test_engine_roll_matches_the_stated_split()`
- `class TestEncounterResolver`
  - Method `.test_pirate_pay_matches_the_legacy_resolver()`
  - Method `.test_customs_bribe_matches_the_legacy_resolver()`
  - Method `.test_anomaly_and_decision_clear_through_the_facade()`
  - Method `.test_kind_mismatch_and_empty_action_are_rejected()`
  - Method `.test_snapshot_carries_the_encounter()`
- `class TestEncounterSurfaces`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, payload)`
  - Method `.test_get_endpoint_reports_the_active_encounter()`
  - Method `.test_resolve_endpoint_works_while_blocked()`
  - Method `.test_decision_allowlist_accepts_the_unified_route()`
  - Method `.test_cli_inspects_and_resolves_while_blocked()`

**Functions:**
- `def _engine()`
- `def _pirate()`
- `def _customs()`
- `def _anomaly()`
- `def _decision()`

---

### [`tests/test_endurance_check.py`](tests/test_endurance_check.py)
> *The endurance checker's comparison helpers must catch every drift shape (ADR-418).*

**Size**: `48` lines

**Classes:**
- `class EnduranceDiffTest`
  - Method `.test_identical_states_have_no_diff()`
  - Method `.test_a_changed_leaf_is_reported_with_its_path()`
  - Method `.test_a_missing_key_is_reported()`
  - Method `.test_list_length_changes_are_reported()`
  - Method `.test_a_type_change_is_reported()`
  - Method `.test_wall_clock_fields_are_ignored_at_any_depth()`
  - Method `.test_strip_clock_keeps_play_clock_fields()`

---

### [`tests/test_engagement_odds.py`](tests/test_engagement_odds.py)
> *Stage 3 engagement odds: one tunable table, stated == coded.*

**Size**: `249` lines

**Classes:**
- `class TestStreakMultiplier`
  - Method `.test_values_match_legacy_formula()`
  - Method `.test_tuning_table_is_the_single_source()`
- `class TestPayoutMagnitude`
  - Method `.test_stated_table_weights_sum_to_one()`
  - Method `.test_deterministic_per_event_without_touching_live_rng()`
  - Method `.test_distribution_matches_stated_70_20_10()`
  - Method `.test_odds_table_matches_coded_table()`
  - Method `.test_relic_windows_are_honest_constants()`
- `class TestCombatNearMiss`
  - Method `._engine_with_target(hull, max_hull, seed)`
  - Method `.test_flag_defaults_false_and_round_trips()`
  - Method `.test_first_near_miss_grants_capped_surge_then_flavor()`
  - Method `.test_whiffed_shot_breaks_combo()`
- `class TestContractSwap`
  - Method `._engine_with_completed_contract(seed)`
  - Method `.test_claim_draws_free_offers_and_swap_is_unpunished()`
  - Method `.test_swap_rejects_unknown_ids()`
- `class TestVoidProjector`
  - Method `.test_gamble_block_states_every_term()`
- `class TestSalvageReport`
  - Method `.test_report_carries_stated_odds()`

---

### [`tests/test_engine.py`](tests/test_engine.py)
> *Unit tests for simulation engine state transitions, flight, upgrades, fleet, and combat.*

**Size**: `532` lines

**Classes:**
- `class DestroyedRepairTest`
  - Method `.test_destroyed_hull_cannot_be_repaired_at_a_dock()`
- `class TestEngine`
  - Method `.setUp()`
  - Method `.test_initial_state()`
  - Method `.test_jump_valid_and_invalid()`
  - Method `.test_orbit_and_scan()`
  - Method `.test_power_routing()`
  - Method `.test_trade_buy_and_sell()`
  - Method `.test_upgrades_purchase_and_bonus()`
  - Method `.test_fleet_drone_operations()`
  - Method `.test_combat_resolution_victory_and_flee()`
  - Method `.test_contracts_progression_and_claiming()`
  - Method `.test_pilot_mastery_and_talents()`
  - Method `.test_expedition_streak_and_combos()`
  - Method `.test_tick_decays_combat_ability_cooldown()`
  - Method `.test_trade_respects_cargo_volume_not_just_units()`
  - Method `.test_available_chassis_excludes_current_ship()`
  - Method `.test_the_ship_snapshot_publishes_the_drone_refit_cost()`
  - Method `.test_starter_chassis_cannot_be_repurchased()`
  - Method `.test_sell_upgrade_removes_module_name_from_manifest()`
  - Method `.test_buy_item_requires_station_and_consumable()`
  - Method `.test_buy_ship_chassis_rejects_if_cargo_exceeds_new_capacity()`
  - Method `.test_sell_upgrade_rejects_if_cargo_exceeds_reduced_capacity()`
  - Method `.test_remove_ship_mod_rejects_if_cargo_exceeds_reduced_capacity()`
  - Method `.test_quantum_travel_fuel_cost_applies_fuel_efficiency_bonuses()`
  - Method `.test_drydock_quote_matches_every_service_charge()`
- `class TestCloneShipPreservation` - *_clone_ship must preserve every ShipState field it is not asked to change.*
  - Method `.setUp()`
  - Method `.test_clone_ship_preserves_custom_rooms()`
  - Method `.test_jump_preserves_wear_and_reactor_when_economy_logs()`

---

### [`tests/test_engine_hardening.py`](tests/test_engine_hardening.py)
> *Regression tests for audit-driven engine hardening.*

**Size**: `182` lines

**Classes:**
- `class EngineHardeningTest`
  - Method `.setUp()`
  - Method `._set_ship(**kwargs)`
  - Method `._orbit_station()`
  - Method `.test_repair_rejects_zero_and_negative_amounts()`
  - Method `.test_refuel_rejects_zero_and_negative_amounts()`
  - Method `.test_upgrade_recompute_preserves_relic_max_hull()`
  - Method `.test_chassis_purchase_preserves_relic_max_shield()`
  - Method `.test_scan_awards_random_max_hull_relic_immediately()`
  - Method `.test_scan_and_step_preserve_dominant_corp()`
  - Method `.test_replacing_an_occupied_upgrade_slot_is_rejected()`
  - Method `.test_drone_harvest_banks_credits_but_not_cargo_when_hold_is_full()`
  - Method `.test_repeat_scan_of_surveyed_body_awards_no_bounty()`
  - Method `.test_story_choice_updates_faction_standing()`
  - Method `.test_buy_drone_rejects_unknown_system()`
  - Method `.test_cargo_grant_clamps_to_free_volume()`
  - Method `.test_combat_salvage_respects_full_cargo_hold()`

---

### [`tests/test_engineering.py`](tests/test_engineering.py)
> *Unified engineering report/action, REST and CLI tests.*

**Size**: `186` lines

**Classes:**
- `class TestEngineeringReport`
  - Method `.test_report_has_every_section()`
  - Method `.test_counts_track_hull_and_power()`
  - Method `.test_summary_and_snapshot()`
- `class EngineeringBlueprintDefaultTest`
  - Method `.test_rest_fabricate_without_blueprint_uses_default()`
- `class TestEngineeringActions`
  - Method `.test_power_routing()`
  - Method `.test_reactor_mode()`
  - Method `.test_repair_and_refuel()`
  - Method `.test_fabricate_patch_kit()`
  - Method `.test_invalid_action_is_rejected()`
- `class TestEngineeringSurfaces`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, payload)`
  - Method `.test_get_endpoint_returns_report()`
  - Method `.test_action_endpoint_routes_power()`
  - Method `.test_cli_sections()`

**Functions:**
- `def _base()`
- `def _damaged()`

---

### [`tests/test_epithets.py`](tests/test_epithets.py)
> *Commander epithets are a pure projection over tracked service stats (ADR-554).*

**Size**: `145` lines

**Classes:**
- `class TestEpithetCatalog`
  - Method `.test_the_catalog_is_stable_and_ranked()`
  - Method `.test_no_service_earns_no_epithet()`
  - Method `.test_the_highest_ranked_earned_title_wins()`
  - Method `.test_next_reports_progress_short_of_the_threshold()`
  - Method `.test_the_helper_returns_none_without_service()`
- `class TestEpithetProjection`
  - Method `.test_the_summary_carries_the_epithet()`
  - Method `.test_the_summary_counts_down_to_the_next_title()`
  - Method `.test_the_report_carries_the_catalog_and_progress()`
  - Method `.test_the_snapshot_quotes_progress_epithet()`
  - Method `.test_projection_mutates_nothing()`
  - Method `.test_the_cli_prints_the_epithet()`

**Functions:**
- `def _engine()`
- `def _with_stats(engine, **stats)`

---

### [`tests/test_equipment_bonuses.py`](tests/test_equipment_bonuses.py)
> *Regression tests for hardware module stat bonuses and chassis specialty perks.*

**Size**: `179` lines

**Classes:**
- `class TestEquipmentBonusAggregation` - *Verify the pure aggregation rules without touching engine state.*
  - Method `.setUp()`
  - Method `._bonuses(**ship_kwargs)`
  - Method `.test_bare_starter_ship_has_neutral_bonuses()`
  - Method `.test_engine_module_reduces_fuel_multiplier()`
  - Method `.test_sensor_modules_add_scan_and_relic_bonuses()`
  - Method `.test_utility_modules_expose_shield_and_ecm_bonuses()`
  - Method `.test_chassis_specialty_perks_are_mapped()`
- `class TestEngineEquipmentIntegration` - *Verify the engine actually consumes the aggregated bonuses.*
  - Method `._jump_fuel_used(equipped)`
  - Method `.test_warp_booster_reduces_jump_fuel_burn()`
  - Method `._scan_bounty(equipped)`
  - Method `.test_deep_core_scanner_increases_scan_bounty()`
  - Method `._sell_revenue(ship_class)`
  - Method `.test_freighter_chassis_boosts_trade_margin()`
  - Method `._enemy_hull_after_shot(equipped, ship_class)`
  - Method `.test_weapon_module_and_gunship_chassis_add_combat_damage()`
  - Method `._shield_recharged(equipped)`
  - Method `.test_reactive_shield_regenerator_adds_tick_recharge()`
  - Method `._combat_after_jump(equipped)`
  - Method `.test_ecm_scrambler_reduces_pirate_encounter_chance()`

---

### [`tests/test_equipment_cache.py`](tests/test_equipment_cache.py)
> *The combined-equipment projection is cached per state version (ADR-551).*

**Size**: `70` lines

**Classes:**
- `class TestEquipmentCache`
  - Method `.test_repeat_calls_within_one_state_compute_once()`
  - Method `.test_a_state_assignment_invalidates_the_cache()`
  - Method `.test_an_explicit_ship_argument_bypasses_the_cache()`
  - Method `.test_mutation_of_the_returned_mapping_cannot_poison_the_cache()`
  - Method `.test_results_match_an_uncached_recompute()`

**Functions:**
- `def _engine()`

---

### [`tests/test_escape_character_creation.py`](tests/test_escape_character_creation.py)
> *Escape closes Character Creation instead of stacking the main menu on top of it.*

**Size**: `24` lines

**Classes:**
- `class TestEscapeCharacterCreation`
  - Method `.test_escape_handler_closes_character_creation_before_toggling_the_menu()`
  - Method `.test_the_check_reads_the_overlay_visibility()`

---

### [`tests/test_escape_odds.py`](tests/test_escape_odds.py)
> *Escape odds answer to the captain's build, and the card states the real roll (ADR-567).*

**Size**: `167` lines

**Classes:**
- `class TestChanceFormulas`
  - Method `.test_the_starter_loadout_keeps_the_shipped_odds()`
  - Method `.test_piloting_training_raises_the_clean_chance()`
  - Method `.test_extra_engine_power_raises_the_clean_chance()`
  - Method `.test_afterburner_evasion_raises_the_clean_chance()`
  - Method `.test_the_clean_chance_caps_at_ninety_five()`
  - Method `.test_customs_flee_keeps_the_floor_and_reacts_to_the_build()`
- `class TestEngineRolls`
  - Method `.test_the_pirate_roll_uses_the_build_adjusted_risk()`
  - Method `.test_customs_flee_uses_the_shared_chance()`
- `class TestSurfacedOdds`
  - Method `.test_the_pirate_card_states_the_build_adjusted_split()`
  - Method `.test_the_customs_card_states_the_flee_odds()`

**Functions:**
- `def _pirate()`
- `def _customs()`
- `def _engine(piloting, power, evasion)`

---

### [`tests/test_exploration_depth.py`](tests/test_exploration_depth.py)
> *Regression tests for exploration depth: survey completion, scan discipline, salvage contracts, and scoop reserves.*

**Size**: `207` lines

**Classes:**
- `class TestScanDiscipline`
  - Method `.setUp()`
  - Method `.test_zero_sensor_power_does_not_consume_a_scan()`
  - Method `.test_full_system_survey_awards_bonus_and_codex_progress()`
- `class TestSalvageContractSynergy`
  - Method `.setUp()`
  - Method `.test_titanium_salvage_advances_mining_contract()`
- `class TestVolatileReserve`
  - Method `.setUp()`
  - Method `.tearDown()`
  - Method `._star()`
  - Method `.test_reserve_is_deterministic_and_type_limited()`
  - Method `.test_legacy_body_defaults_to_untapped()`
  - Method `.test_negative_volatile_counters_are_clamped_on_load()`
  - Method `.test_far_future_recharge_tick_is_capped_to_one_interval()`
  - Method `.test_recharge_schedule_is_exact_and_not_boundary_aligned()`
  - Method `.test_large_tick_jump_recharges_multiple_pending_taps()`
  - Method `.test_scoop_depletes_reservoir_then_recharges()`
  - Method `.test_snapshot_exposes_reserve_and_depletion()`

---

### [`tests/test_faction_trade_tech.py`](tests/test_faction_trade_tech.py)
> *Faction trade links and technology drift across the simulation.*

**Size**: `169` lines

**Classes:**
- `class TestTradeLinks`
  - Method `.setUpClass()`
  - Method `.test_peaceful_neighbours_trade()`
  - Method `.test_every_link_crosses_a_hyperlane_between_the_two_owners()`
  - Method `.test_war_severs_the_route()`
  - Method `.test_each_faction_keeps_at_most_three_partners()`
  - Method `.test_route_pays_half_its_volume_to_each_endpoint()`
  - Method `.test_partner_names_are_canonical_names()`
  - Method `.test_trade_links_round_trip_in_a_save()`
- `class TestTechnologyDrift`
  - Method `.setUpClass()`
  - Method `.test_research_accumulates_into_a_new_tech_level()`
  - Method `.test_tech_never_exceeds_the_cap()`
  - Method `.test_economy_carries_trade_partners_and_income()`
  - Method `.test_worlds_drift_up_and_capacity_follows()`
  - Method `.test_faction_tech_levels_advance_over_time()`

**Functions:**
- `def _pair(link)`

---

### [`tests/test_faction_zero_tick_research.py`](tests/test_faction_zero_tick_research.py)
> *A zero-tick faction economy update must not mint research progress.*

**Size**: `25` lines

**Classes:**
- `class FactionZeroTickResearchTest`
  - Method `.test_zero_ticks_leaves_tech_progress_unchanged()`

---

### [`tests/test_factions_and_enemies.py`](tests/test_factions_and_enemies.py)
> *Unit tests for Factions, Corporations, and Enhanced Combat Enemies.*

**Size**: `271` lines

**Classes:**
- `class TestFactionsAndCorporations` - *Test faction registries, corporations, standing calculations, and market modifiers.*
  - Method `.test_canonical_factions_exist()`
  - Method `.test_canonical_corporations_exist()`
  - Method `.test_faction_standing_tiers()`
  - Method `.test_market_modifiers()`
  - Method `.test_allied_service_perks_are_monotonic()`
- `class TestEnemiesAndCombatModels` - *Test enemy archetypes, generation, and extended CombatEncounter model.*
  - Method `.test_enemy_archetypes()`
  - Method `.test_generate_system_enemy()`
  - Method `.test_combat_encounter_backward_compatibility()`
  - Method `.test_ship_state_faction_standings_migration()`
  - Method `.test_tactical_combat_shield_and_actions()`
  - Method `.test_combat_victory_faction_standing_shift()`

---

### [`tests/test_fitting.py`](tests/test_fitting.py)
> *Unified ship-fitting report, install/remove, REST and CLI tests.*

**Size**: `223` lines

**Classes:**
- `class TestFittingReport`
  - Method `.test_report_covers_all_four_categories()`
  - Method `.test_occupied_slot_modules_are_not_advertised_as_buyable()`
  - Method `.test_summary_is_compact_and_counts_are_named()`
  - Method `.test_snapshot_carries_fitting_counts()`
- `class TestFittingOperations`
  - Method `.test_install_and_remove_upgrade()`
  - Method `.test_install_and_remove_structural_module()`
  - Method `.test_install_weapon_sets_primary()`
  - Method `.test_buy_chassis_changes_ship_class()`
  - Method `.test_invalid_requests_are_rejected()`
- `class TestFittingSurfaces`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, payload)`
  - Method `.test_get_endpoint_returns_the_report()`
  - Method `.test_install_endpoint_uses_the_facade()`
  - Method `.test_cli_status_category_and_install()`

**Functions:**
- `def _engine()`

---

### [`tests/test_flee_needs_fuel_ui.py`](tests/test_flee_needs_fuel_ui.py)
> *The Flee button says when there is too little fuel to use it (ADR-283).*

**Size**: `27` lines

**Classes:**
- `class FleeNeedsFuelUiTests`
  - Method `.test_button_disables_below_the_engine_fuel_cost()`

---

### [`tests/test_fleet_captains.py`](tests/test_fleet_captains.py)
> *Escort captains: assignment rules, role bonuses and persistence.*

**Size**: `108` lines

**Classes:**
- `class FleetCaptainMathTest`
  - Method `.test_captain_roles_add_damage_evasion_or_upkeep_discount()`
  - Method `.test_legacy_ship_defaults_to_no_captain()`
- `class FleetCaptainEngineTest`
  - Method `.setUp()`
  - Method `.test_assign_and_recall_a_captain()`
  - Method `.test_duplicate_and_destroyed_captains_are_refused()`
  - Method `.test_outpost_and_away_crew_cannot_command()`
  - Method `.test_captain_is_excluded_from_ship_bonuses()`
  - Method `.test_captain_state_round_trips()`

---

### [`tests/test_fleet_command.py`](tests/test_fleet_command.py)
> *Unified fleet report/action, REST and CLI tests.*

**Size**: `218` lines

**Classes:**
- `class TestFleetReport`
  - Method `.test_report_normalizes_every_asset_kind()`
  - Method `.test_summary_is_compact()`
  - Method `.test_snapshot_carries_fleet_counts()`
- `class FleetRepairAmountGuardTest`
  - Method `.test_malformed_and_boolean_amounts_get_clean_rejection()`
- `class TestFleetActions`
  - Method `.test_buy_deploy_collect_refit_and_dismiss_drone()`
  - Method `.test_buy_assign_role_train_and_sell_escort()`
  - Method `.test_hire_and_dismiss_mercenary()`
  - Method `.test_form_alliance()`
  - Method `.test_invalid_action_is_rejected()`
- `class TestFleetSurfaces`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, payload)`
  - Method `.test_get_endpoint_returns_the_report()`
  - Method `.test_action_endpoint_buys_a_drone()`
  - Method `.test_cli_overview_and_mercenary_hire()`

**Functions:**
- `def _engine()`

---

### [`tests/test_fleet_patrol.py`](tests/test_fleet_patrol.py)
> *Fleet assignment: only local escorts fight, while remote patrols cut piracy.*

**Size**: `205` lines

**Classes:**
- `class FleetAssignmentTest`
  - Method `.test_only_local_escorts_are_selected_for_battle()`
  - Method `.test_remote_escort_takes_no_damage_and_adds_no_local_damage()`
  - Method `.test_remote_escort_contributes_no_damage()`
  - Method `.test_assigned_patrols_reduce_pirate_risk()`
  - Method `.test_fleet_report_separates_local_and_total_damage()`
- `class PatrolSweepTest`
  - Method `.test_patrol_sweep_is_deterministic_and_trains_quiet_tours()`
  - Method `.test_patrol_contact_pays_a_bounty_and_marks_the_log()`
  - Method `.test_remote_patrol_gains_experience_on_the_sweep_tick()`
- `class NearMissVolleyTest` - *The near-miss surge must not suppress the escort wing's volley (ADR-599).*
  - Method `._engine_in_near_miss_window()`
  - Method `.test_escort_volley_fires_while_the_enemy_hangs_by_a_thread()`

**Functions:**
- `def _escort(ship_id, system_id, hull, shield)`

---

### [`tests/test_fleet_prize.py`](tests/test_fleet_prize.py)
> *Prize-ship sale, fleet value reporting and the shipbreaker milestone.*

**Size**: `59` lines

**Classes:**
- `class FleetPrizeSaleTest`
  - Method `.setUp()`
  - Method `.test_a_prize_can_be_sold_at_a_station()`
  - Method `.test_sale_requires_a_docked_station()`
  - Method `.test_sale_rejects_an_unknown_escort()`
  - Method `.test_fleet_report_exposes_sale_values()`

---

### [`tests/test_fleet_roles.py`](tests/test_fleet_roles.py)
> *Fleet squadron roles: screen/strike/support combat tradeoffs.*

**Size**: `104` lines

**Classes:**
- `class FleetRoleMathTest`
  - Method `.test_default_roles_follow_hull_class()`
  - Method `.test_roles_trade_damage_against_evasion()`
  - Method `.test_support_repair_scales_and_ignores_wrecks()`
- `class FleetRoleEngineTest`
  - Method `.setUp()`
  - Method `.test_set_role_and_report()`
  - Method `.test_role_rejects_unknown_and_destroyed()`
  - Method `.test_role_change_is_blocked_in_combat()`
  - Method `.test_legacy_ship_defaults_to_screen()`

---

### [`tests/test_fleet_service_record.py`](tests/test_fleet_service_record.py)
> *Fleet service records: battles, kills, patrol bounties and training counts.*

**Size**: `115` lines

**Classes:**
- `class FleetServiceRecordTest`
  - Method `.test_legacy_ship_defaults_to_zero_service()`
  - Method `.test_training_increments_the_session_count()`
  - Method `.test_patrol_contact_records_bounty_and_battle()`
  - Method `.test_combat_victory_counts_battle_and_kill_for_local_survivor()`
  - Method `.test_save_round_trip_keeps_service()`

---

### [`tests/test_fleet_synergy.py`](tests/test_fleet_synergy.py)
> *Fleet composition pays off in combat through two named synergies (ADR-568).*

**Size**: `159` lines

**Classes:**
- `class TestSynergyProjection`
  - Method `.test_strike_plus_support_is_combined_arms()`
  - Method `.test_two_screens_form_a_recon_picket()`
  - Method `.test_a_single_escort_gets_no_synergy()`
  - Method `.test_dead_and_reserve_ships_do_not_count()`
  - Method `.test_combined_arms_outranks_the_picket()`
- `class TestCombatPayoff`
  - Method `.test_combined_arms_scales_the_volley()`
  - Method `.test_a_single_strike_hull_keeps_the_flat_volley()`
  - Method `.test_the_picket_raises_the_evasive_burn_chance()`
  - Method `.test_the_report_publishes_the_synergy_for_every_surface()`
- `class TestSynergySnapshotAndCockpit` - *The formation must reach the cockpit through the state snapshot (ADR-576).*
  - Method `.test_the_snapshot_fleet_block_publishes_the_synergy()`
  - Method `.test_a_single_role_snapshot_reports_no_synergy()`
  - Method `.test_the_cockpit_quotes_the_snapshot_synergy()`

**Functions:**
- `def _escort(ship_id, role, damage, hull, status)`
- `def _engine(combat, escorts)`

---

### [`tests/test_fleet_upkeep.py`](tests/test_fleet_upkeep.py)
> *Fleet upkeep: monthly escort payroll, cash flow and shortfall readiness.*

**Size**: `80` lines

**Classes:**
- `class FleetUpkeepMathTest`
  - Method `.test_upkeep_scales_with_living_roles()`
  - Method `.test_prize_upkeep_scales_with_captured_firepower()`
- `class FleetUpkeepEngineTest`
  - Method `.setUp()`
  - Method `.test_cash_flow_separates_crew_and_fleet_upkeep()`
  - Method `.test_month_rollover_charges_fleet_upkeep()`
  - Method `.test_shortfall_marks_living_escorts_damaged()`
  - Method `.test_report_exposes_upkeep()`

---

### [`tests/test_fleet_veterancy.py`](tests/test_fleet_veterancy.py)
> *Fleet veterancy: rank thresholds, combat scaling and drydock training.*

**Size**: `132` lines

**Classes:**
- `class FleetRankTest`
  - Method `.test_rank_thresholds_and_progress()`
  - Method `.test_ranks_raise_damage_and_screen_evasion()`
  - Method `.test_training_cost_and_victory_experience_scale()`
- `class FleetTrainingTest`
  - Method `.setUp()`
  - Method `.test_training_buys_xp_and_promotes()`
  - Method `.test_training_requires_a_dock_and_a_live_ship()`
  - Method `.test_training_refuses_a_destroyed_or_maxed_escort()`
  - Method `.test_training_refuses_when_credits_are_short()`
  - Method `.test_report_exposes_rank_fields()`

---

### [`tests/test_flight.py`](tests/test_flight.py)
> *Unified flight report/action, REST and CLI tests.*

**Size**: `164` lines

**Classes:**
- `class TestFlightReport`
  - Method `.test_report_has_every_section()`
  - Method `.test_system_bodies_and_routes()`
  - Method `.test_summary_and_snapshot()`
- `class TestFlightActions`
  - Method `.test_plot_route()`
  - Method `.test_plot_unknown_target()`
  - Method `.test_orbit_and_travel()`
  - Method `.test_jump()`
  - Method `.test_invalid_action_is_rejected()`
- `class TestFlightSurfaces`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, payload)`
  - Method `.test_get_endpoint_returns_report()`
  - Method `.test_action_endpoint_orbits()`
  - Method `.test_cli_sections()`

**Functions:**
- `def _base()`

---

### [`tests/test_forced_colors.py`](tests/test_forced_colors.py)
> *Windows High Contrast (forced colors): meter fills must stay visible, not vanish with their backgrounds.*

**Size**: `40` lines

**Classes:**
- `class TestForcedColors`
  - Method `.test_a_forced_colors_block_exists()`
  - Method `.test_every_meter_fill_class_is_opted_out_and_painted_with_a_system_color()`
  - Method `.test_actionable_vital_cards_keep_a_visible_boundary()`

**Functions:**
- `def _block()`

---

### [`tests/test_freight_profit.py`](tests/test_freight_profit.py)
> *Quantum freight routes report real profit against what the cargo cost (ADR-290).*

**Size**: `40` lines

**Classes:**
- `class FreightProfitTests`
  - Method `.test_routes_carry_the_cost_basis_and_profit()`
  - Method `.test_cargo_without_a_recorded_cost_has_profit_equal_to_net()`

**Functions:**
- `def _docked_with_cargo()`

---

### [`tests/test_freight_profit_ui.py`](tests/test_freight_profit_ui.py)
> *The freight row shows and colours by real profit (ADR-290).*

**Size**: `24` lines

**Classes:**
- `class FreightProfitUiTests`
  - Method `.test_row_is_coloured_and_labelled_by_profit()`

---

### [`tests/test_freight_row_narrow.py`](tests/test_freight_row_narrow.py)
> *At laptop widths the freight row gives the net line its own full-width row (ADR-290).*

**Size**: `23` lines

**Classes:**
- `class FreightRowNarrowTests`
  - Method `.test_net_line_does_not_share_the_button_column()`

---

### [`tests/test_frontier_depth.py`](tests/test_frontier_depth.py)
> *Frontier depth: pirates, decisions, quantum freight, surface ops, populations, and UI affordances.*

**Size**: `673` lines

**Classes:**
- `class FrontierContentTest`
  - Method `.test_galaxy_has_more_systems_factions_and_anomalies()`
  - Method `.test_every_system_has_a_deeper_planet_roster()`
  - Method `.test_populations_are_realistic_and_devastation_kills_growth()`
  - Method `.test_war_capture_devastates_and_displaces_population()`
  - Method `.test_every_anomaly_has_a_power_free_escape()`
  - Method `.test_new_state_fields_survive_save_round_trip()`
  - Method `.test_initial_standings_include_frontier_powers()`
  - Method `.test_contract_board_has_new_categories()`
- `class PirateEncounterTest`
  - Method `.test_risk_rises_in_havens()`
  - Method `.test_pay_fight_and_evade_paths()`
- `class DecisionEventTest`
  - Method `.test_at_least_twenty_five_conditional_events()`
  - Method `.test_pending_decision_blocks_time_until_resolved()`
  - Method `.test_colonial_offer_triggers_at_mastery_2_without_outposts()`
  - Method `.test_colonial_offer_hidden_below_mastery_2()`
  - Method `.test_colonial_offer_hidden_once_founded()`
  - Method `.test_accepting_colonial_offer_grants_a_colonial_contract()`
  - Method `.test_declining_colonial_offer_grants_nothing()`
  - Method `.test_colonial_offer_opens_through_the_live_tick_path()`
  - Method `.test_decisions_are_rate_limited_by_the_cadence_window()`
  - Method `.test_first_decision_waits_for_the_initial_relaxed_window()`
  - Method `.test_a_failed_roll_still_consumes_the_cadence_window()`
  - Method `.test_cadence_choices_and_snapshot()`
  - Method `.test_cadence_is_persisted_with_the_save()`
  - Method `.test_low_hull_event_is_eligible()`
- `class QuantumFreightTest`
  - Method `.test_freight_costs_fee_arrives_later_and_progresses_delivery_contract()`
  - Method `.test_quantum_report_lists_lanes()`
- `class SurfaceOperationTest`
  - Method `.test_landing_opens_choices_and_marks_site_branch_worked()`
  - Method `.test_surface_catalog_is_deeper_and_body_specific()`
  - Method `.test_every_surface_operation_is_reachable_on_a_generated_world()`
  - Method `.test_ringed_giant_landing_offers_cloud_scoop_without_rover_ops()`
  - Method `.test_lava_world_surface_offers_magma_tap()`
  - Method `.test_landing_survey_reward_is_paid_once_per_body()`
  - Method `.test_legacy_gas_world_becomes_landable_without_changing_owner()`
  - Method `.test_uninhabited_gas_world_keeps_no_government_after_load_migration()`
  - Method `.test_an_operation_for_another_environment_is_refused()`
- `class FrontierUiContractTest`
  - Method `.test_cockpit_has_new_mechanics_surfaces()`
  - Method `.test_source_files_have_no_mojibake()`
- `class FrontierApiTest`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._request(method, path, payload)`
  - Method `.test_get_quantum_and_surface_report()`
  - Method `.test_refresh_contracts_endpoint()`
  - Method `.test_pending_decision_blocks_and_resolves_over_rest()`
  - Method `.test_pirate_resolve_endpoint()`
- `class PirateLockTest`
  - Method `.test_active_pirate_blocks_tick_flight_and_trade_until_resolved()`
  - Method `.test_surface_cargo_reports_display_names()`

---

### [`tests/test_frontier_shipyard.py`](tests/test_frontier_shipyard.py)
> *Frontier shipyards service hulls, escorts and weapons without a station dock.*

**Size**: `131` lines

**Classes:**
- `class FrontierShipyardTest`
  - Method `.setUp()`
  - Method `._shipyard(system_id)`
  - Method `.test_escort_repair_rejects_non_positive_amounts()`
  - Method `.test_local_shipyard_services_hull_fuel_and_escorts()`
  - Method `.test_without_a_shipyard_undocked_services_are_refused()`
  - Method `.test_remote_shipyard_does_not_service_the_current_system()`
  - Method `.test_report_marks_the_local_shipyard()`
  - Method `.test_recommissioned_escort_ids_stay_unique()`
  - Method `.test_sold_out_escort_type_never_reuses_ids()`

---

### [`tests/test_frontier_systems.py`](tests/test_frontier_systems.py)
> *Coverage for frontier systems: AI captains, depots, messages, landing, and fleets.*

**Size**: `301` lines

**Classes:**
- `class CaptainHailVoicesTest`
  - Method `.test_every_archetype_voices_a_hail()`
  - Method `.test_hail_is_stable_per_captain_and_varies_across_cast()`
  - Method `.test_hailing_a_captain_carries_their_voice()`
- `class FrontierBootstrapTest`
  - Method `.setUp()`
  - Method `.test_initial_state_has_captains_depots_and_messages()`
  - Method `.test_save_round_trip_preserves_frontier_state()`
  - Method `.test_quest_panel_contains_story_and_contracts()`
- `class AICaptainTest`
  - Method `.setUp()`
  - Method `.test_ai_trade_moves_captains_and_changes_stockpiles()`
  - Method `.test_hail_increases_trust()`
  - Method `.test_alliance_requires_trust_then_adds_ally()`
  - Method `.test_ai_trade_with_captain_changes_both_cargo_holds()`
- `class DepotTest`
  - Method `.setUp()`
  - Method `.test_deposit_withdraw_and_sell_from_depot()`
  - Method `.test_snapshot_reports_depot_used_volume()`
- `class QuantumMessageTest`
  - Method `.setUp()`
  - Method `.test_send_and_read_message()`
- `class LandingAndFleetTest`
  - Method `.setUp()`
  - Method `.test_landing_on_habitable_body()`
  - Method `.test_landing_rejected_on_uninhabitable_body()`
  - Method `.test_hire_refit_and_dismiss_mercenary()`
  - Method `.test_drone_stats_survive_ticks_and_deploy()`
- `class TalentBranchTest`
  - Method `.setUp()`
  - Method `.test_tier_two_requires_branch_root()`
  - Method `.test_every_talent_declares_branch_and_tier()`
- `class ProceduralGalaxyTest`
  - Method `.test_new_star_types_moons_and_planet_types()`
  - Method `.test_moon_model_round_trip()`
  - Method `.test_depot_model_round_trip()`
  - Method `.test_quantum_message_model_round_trip()`

---

### [`tests/test_fuel_cell_burn.py`](tests/test_fuel_cell_burn.py)
> *Emergency fuel-cell burn: hold fuel cells refill the tank through every surface.*

**Size**: `130` lines

**Classes:**
- `class TestBurnFuelCells`
  - Method `.test_one_cell_yields_four_fuel_and_leaves_the_rest()`
  - Method `.test_burn_is_capped_by_free_tank_space_and_never_wastes_cells()`
  - Method `.test_last_cell_removes_the_cargo_entry()`
  - Method `.test_guards_refuse_without_changing_state()`
  - Method `.test_burn_works_mid_encounter_like_field_fabrication()`
- `class TestEngineeringSurface`
  - Method `.test_action_is_listed_and_routes_quantity()`
  - Method `.test_report_exposes_cells_and_burnability()`
- `class TestCliAndRest`
  - Method `.test_cli_engineering_burn_cells_saves()`
  - Method `.test_rest_engineering_action_burns_cells()`

**Functions:**
- `def _engine(fuel, cells)`

---

### [`tests/test_fuel_cell_burn_cockpit.py`](tests/test_fuel_cell_burn_cockpit.py)
> *Cockpit SHIP tab: the fuel-cell burn button sits beside field fabrication.*

**Size**: `21` lines

**Classes:**
- `class TestCockpitButton`
  - Method `.test_ship_tab_offers_the_burn_beside_fabrication()`

---

### [`tests/test_galactic_politics.py`](tests/test_galactic_politics.py)
> *Galactic politics: power-driven wars over hyperlane fronts, peace treaties and player war support.*

**Size**: `503` lines

**Classes:**
- `class FixedRng` - *Noise-free rng: uniform returns a fixed value, choice takes the first item.*
  - Method `.__init__(value)`
  - Method `.uniform(low, high)`
  - Method `.choice(seq)`
- `class TestWarFronts`
  - Method `.setUp()`
  - Method `._war(**kwargs)`
  - Method `.test_frontier_is_loser_territory_adjacent_to_the_winner()`
  - Method `.test_capture_takes_a_front_system_and_spends_the_score()`
  - Method `.test_no_front_means_no_capture()`
  - Method `._assign(owners)`
  - Method `.test_more_core_territory_means_more_war_effort()`
  - Method `.test_overextension_caps_war_effort()`
  - Method `.test_a_hegemon_faces_containment()`
  - Method `.test_last_stand_bonus_does_not_empower_the_besieged_attacker()`
  - Method `.test_capital_needs_double_score()`
  - Method `.test_the_capital_holds_while_the_defender_still_owns_other_worlds()`
  - Method `.test_a_defending_faction_is_not_dogpiled()`
  - Method `.test_exhaustion_ends_the_war_with_a_treaty()`
  - Method `.test_old_war_records_load_with_defaults()`
- `class TestLeaderVoices`
  - Method `.test_every_behavior_voices_every_occasion()`
  - Method `.test_voice_is_stable_per_leader_and_varies_across_leaders()`
  - Method `.test_defiance_covers_every_behavior()`
  - Method `.test_declaration_carries_defender_defiance()`
  - Method `.test_nap_carries_the_leader_voice()`
  - Method `.test_diplomacy_replies_carry_the_leader_voice()`
- `class TestFactionLorePanel`
  - Method `.test_leader_snapshot_carries_faction_creed()`
  - Method `.test_cockpit_diplomacy_row_surfaces_the_creed()`
- `class TestWarSupport`
  - Method `.test_support_spends_credits_shifts_score_and_standing()`
  - Method `.test_commander_bond_subscriptions_are_capped_per_war()`
  - Method `.test_dust_pledges_earn_no_standing()`
  - Method `.test_meaningful_pledges_still_earn_standing()`
  - Method `.test_support_is_refused_when_it_cannot_apply()`
  - Method `.test_snapshot_exposes_territory_and_fronts()`
- `class TestCaptainDiplomacyLimits` - *A privateer captain petitions; they never command sovereign war and peace.*
  - Method `.test_a_captain_cannot_declare_war()`
  - Method `.test_cannot_petition_a_war_you_are_not_in()`
  - Method `.test_petition_needs_the_envoy_fee()`
  - Method `.test_petition_acceptance_ends_the_war_and_charges_the_envoy()`
  - Method `.test_petition_refusal_is_reported_and_costs_nothing()`
  - Method `.test_petition_odds_rise_with_standing_and_diplomacy()`
  - Method `.test_a_losing_side_is_more_willing_to_talk_than_a_winning_one()`
- `class TestWarSupportParity`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.test_rest_support()`
  - Method `.test_cli_war_list_and_support()`
  - Method `.test_rest_ceasefire_is_a_petition()`
  - Method `.test_cli_diplomacy_cannot_declare_war()`
  - Method `.test_cli_war_list_marks_your_own_wars()`

**Functions:**
- `def _owner_ids(systems, name)`
- `def _engine_at_war(credits)`
- `def _engine_third_party_war(credits, war_score, active)`

---

### [`tests/test_galaxy.py`](tests/test_galaxy.py)
> *Unit tests for procedural galaxy generation, hyperlane mesh, and market quotes.*

**Size**: `123` lines

**Classes:**
- `class TestZeroTickPopulationNoop`
  - Method `.test_zero_tick_dynamics_keeps_a_populated_world()`
- `class TestGalaxy`
  - Method `.test_galaxy_generation_determinism()`
  - Method `.test_hyperlane_connectivity()`
  - Method `.test_market_quotes_calculation()`
  - Method `.test_random_anomaly_generation()`
  - Method `.test_population_mechanics_and_colony_tiers()`
  - Method `.test_orbit_and_sublight_distance_parity()`
- `class TestStellarTemperature` - *A star's stored temperature is Celsius like every other body's (ADR-605).*
  - Method `.test_stored_stellar_temperature_is_celsius_not_kelvin()`

---

### [`tests/test_galaxy_seed_snapshot.py`](tests/test_galaxy_seed_snapshot.py)
> *The status snapshot exposes the galaxy seed so a galaxy can be replayed or shared.*

**Size**: `29` lines

**Classes:**
- `class GalaxySeedSnapshotTest`
  - Method `.test_snapshot_reports_the_seed_the_game_was_built_from()`
  - Method `.test_a_reset_with_a_new_seed_changes_the_reported_seed_and_the_galaxy()`

---

### [`tests/test_glossary_terms.py`](tests/test_glossary_terms.py)
> *High-frequency terms carry focusable dotted-underline glosses (fun F7 / ADR-571).*

**Size**: `60` lines

**Classes:**
- `class TestGlossaryGlosses`
  - Method `.test_every_high_frequency_term_has_a_one_sentence_definition()`
  - Method `.test_the_helper_builds_a_focusable_gloss()`
  - Method `.test_rendered_terms_use_the_helper()`
  - Method `.test_the_static_chips_are_glossed()`
  - Method `.test_the_gloss_style_is_dotted_and_focus_visible()`

---

### [`tests/test_goal_continuation.py`](tests/test_goal_continuation.py)
> *Continuation fixes: codex claim-all, academy flair, accessible vital labels.*

**Size**: `50` lines

**Classes:**
- `class CodexCascadeTest`
  - Method `.test_cli_claim_all_reports_each_claimed_entry()`
  - Method `.test_cockpit_has_a_claim_all_control()`
- `class AcademyFlairTest`
  - Method `.test_completing_a_step_emits_a_deterministic_flair_line()`
- `class VitalAccessibilityTest`
  - Method `.test_actionable_vital_cards_get_accessible_names()`

---

### [`tests/test_half_sim_tick.py`](tests/test_half_sim_tick.py)
> *Half-simulation tick proofs: economy, factions, and crew drift with zero player input.*

**Size**: `124` lines

**Classes:**
- `class TestHalfSimEconomyDrift`
  - Method `.test_stockpiles_drift_with_no_player_input()`
  - Method `.test_economy_tick_is_deterministic_for_seed()`
  - Method `.test_pure_economy_tick_is_deterministic_for_seed()`
- `class TestHalfSimFactionDrift`
  - Method `.test_faction_treasuries_move_with_no_player_input()`
  - Method `.test_faction_tick_is_deterministic_for_seed()`
- `class TestHalfSimCrewNeeds`
  - Method `.test_unpaid_crew_morale_falls_without_player_input()`
  - Method `.test_paid_crew_morale_recovers_without_player_input()`
  - Method `.test_crew_tick_is_deterministic_for_seed()`
  - Method `.test_engine_tick_moves_crew_state_with_no_player_input()`

**Functions:**
- `def _member(member_id, morale, wage)`
- `def _world_snapshot(engine)` - *Comparable snapshot of the ticking world state.*

---

### [`tests/test_helium_sweep.py`](tests/test_helium_sweep.py)
> *The post-story captain sweeps fuel to the helium-harvester milestone (ADR-444).*

**Size**: `171` lines

**Classes:**
- `class HeliumTapTest`
  - Method `.test_an_available_tap_is_scooped()`
  - Method `.test_a_low_tank_orbits_the_next_scoopable_body()`
  - Method `.test_a_dedicated_burn_jump_lets_the_tap_orbit_above_half()`
  - Method `.test_above_half_without_a_burn_jump_the_tap_stays_quiet()`
  - Method `.test_a_star_beats_an_ice_world()`
  - Method `.test_a_full_tank_taps_nothing()`
  - Method `.test_the_target_ends_the_taps()`
  - Method `.test_nothing_runs_before_the_campaign()`
  - Method `.test_a_system_without_volatiles_taps_nothing()`
- `class HeliumBurnTest`
  - Method `.test_a_full_tank_burns_fuel_on_a_jump()`
  - Method `.test_an_untried_connection_is_preferred()`
  - Method `.test_a_spent_map_falls_back_to_a_known_lane()`
  - Method `.test_a_tank_with_room_needs_no_jump()`
  - Method `.test_the_jump_budget_ends_the_sweep()`
  - Method `.test_the_target_ends_the_sweep()`
  - Method `.test_nothing_runs_before_the_campaign()`
  - Method `.test_an_isolated_full_tank_stays_quiet()`
  - Method `.test_the_target_mirrors_the_codex_entry()`

**Functions:**
- `def _captain(fuel, max_fuel, scoops, completed, done, orbiting, scoop, bodies, connections, tried, jumps)`

---

### [`tests/test_hunt_refuel.py`](tests/test_hunt_refuel.py)
> *The hunt refuels its own tank once the helium track is spent (ADR-452).*

**Size**: `112` lines

**Classes:**
- `class HuntRefuelTest`
  - Method `.test_a_live_tap_is_scooped_during_the_hunt()`
  - Method `.test_a_dry_hunt_orbits_the_next_volatile_body()`
  - Method `.test_an_affordable_hop_needs_no_refuel()`
  - Method `.test_the_refuel_stops_once_warlord_is_banked()`
  - Method `.test_the_refuel_waits_for_the_corsair_milestone()`
  - Method `.test_a_damaged_hull_does_not_refuel()`
  - Method `.test_nothing_refuels_before_the_campaign()`
  - Method `.test_a_system_without_volatiles_cannot_refuel()`
  - Method `.test_the_refuel_budget_bounds_a_refused_orbit()`
  - Method `.test_a_spent_hunt_budget_stops_refuelling()`

**Functions:**
- `def _captain(fuel, max_fuel, victories, pirates, hull, max_hull, scoop, orbiting, bodies, completed, refuels)`

---

### [`tests/test_input_names.py`](tests/test_input_names.py)
> *Every form input has an accessible name, not just a nearby visual label.*

**Size**: `47` lines

**Classes:**
- `class TestInputNames`
  - Method `.test_each_listed_input_carries_its_aria_label()`
  - Method `.test_no_text_range_or_number_input_is_left_unnamed()`

---

### [`tests/test_insurance_rebuild.py`](tests/test_insurance_rebuild.py)
> *Coalition insurance: a destroyed hull can be rebuilt at a safe station for a deductible.*

**Size**: `60` lines

**Classes:**
- `class InsuranceRebuildTest`
  - Method `.test_rebuild_keeps_story_and_relics_and_loses_cargo_and_a_deductible()`
  - Method `.test_a_living_hull_is_refused_and_nothing_changes()`
  - Method `.test_the_snapshot_quotes_the_policy_only_for_a_destroyed_hull()`
  - Method `.test_it_is_reachable_as_an_engineering_action()`

**Functions:**
- `def _destroyed(credits)`

---

### [`tests/test_intel.py`](tests/test_intel.py)
> *Unified intel report/action, REST and CLI tests.*

**Size**: `169` lines

**Classes:**
- `class TestIntelReport`
  - Method `.test_report_has_every_section()`
  - Method `.test_chart_points_at_the_current_system()`
  - Method `.test_factions_and_corporations_are_rated()`
  - Method `.test_summary_and_snapshot()`
  - Method `.test_scan_records_the_body()`
- `class TestIntelActions`
  - Method `.test_war_support_routes_to_engine()`
  - Method `.test_invalid_action_is_rejected()`
- `class TestIntelSurfaces`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, payload)`
  - Method `.test_get_endpoint_returns_report()`
  - Method `.test_action_endpoint_scans()`
  - Method `.test_cli_sections()`

**Functions:**
- `def _base()`

---

### [`tests/test_inventory.py`](tests/test_inventory.py)
> *Unit tests for the item catalog, cargo manifest, and consumable usage.*

**Size**: `109` lines

**Classes:**
- `class TestItemCatalog` - *Verify catalog integrity, consumable metadata, and fallbacks.*
  - Method `.test_catalog_keys_match_item_ids()`
  - Method `.test_consumables_are_usable_with_effects()`
  - Method `.test_commodities_are_not_usable()`
  - Method `.test_unknown_item_falls_back_to_generic_commodity()`
  - Method `.test_manifest_skips_empty_stacks_and_computes_volume()`
  - Method `.test_cargo_volume_sums_item_footprints()`
- `class TestUseItem` - *Verify consumable effects, clamping, and cargo bookkeeping.*
  - Method `.setUp()`
  - Method `._with_cargo(cargo, **ship_kwargs)`
  - Method `.test_repair_paste_restores_hull_and_consumes_one()`
  - Method `.test_last_repair_paste_leaves_cargo()`
  - Method `.test_repair_paste_clamps_to_max_hull()`
  - Method `.test_use_missing_item_fails()`
  - Method `.test_commodity_cannot_be_consumed()`
  - Method `.test_decoy_requires_active_combat()`

---

### [`tests/test_jump_cost_estimate.py`](tests/test_jump_cost_estimate.py)
> *The route planner's fuel estimate equals what a jump really spends, so cockpit, CLI and rescue logic can trust it.*

**Size**: `64` lines

**Classes:**
- `class TestJumpCostEstimate`
  - Method `.test_single_hop_estimate_equals_the_fuel_a_jump_spends()`
  - Method `.test_public_cost_helper_matches_the_estimate_for_a_direct_lane()`
  - Method `.test_multi_hop_estimate_is_the_sum_of_its_hops()`
  - Method `.test_rescue_verdict_uses_the_true_cost()`

**Functions:**
- `def _engine(seed, power, fuel)`

---

### [`tests/test_jump_fuel_cost.py`](tests/test_jump_fuel_cost.py)
> *System target card: the jump button states its fuel cost and refuses a jump the tank cannot cover.*

**Size**: `32` lines

**Classes:**
- `class TestJumpFuelCost`
  - Method `.test_lane_fuel_comes_from_the_flight_report_and_is_cached()`
  - Method `.test_button_shows_the_cost_and_blocks_an_unaffordable_jump()`
  - Method `.test_an_unknown_cost_keeps_the_original_label()`
  - Method `.test_out_of_range_and_current_location_labels_are_unchanged()`

---

### [`tests/test_landing_authorization.py`](tests/test_landing_authorization.py)
> *Landing authorization is published from the gates the engine actually enforces (ADR-552).*

**Size**: `109` lines

**Classes:**
- `class LandingProjectionTest`
  - Method `.test_an_orbiting_ship_is_authorized_with_the_first_survey_reward()`
  - Method `.test_the_projection_reward_matches_what_landing_pays()`
  - Method `.test_landing_again_is_refused_with_the_engine_reason()`
  - Method `.test_a_body_without_orbit_is_refused()`
  - Method `.test_an_unknown_body_is_refused()`
  - Method `.test_in_transit_refuses_landing_before_orbit_checks()`
  - Method `.test_the_snapshot_publishes_the_authorization()`
  - Method `.test_the_cli_surface_list_prints_the_authorization()`

**Functions:**
- `def _base(orbiting)`
- `def _body(engine, body_id)`

---

### [`tests/test_load_preserves_live_state.py`](tests/test_load_preserves_live_state.py)
> *Loading a save must not rewrite live universe state (ADR-406).*

**Size**: `187` lines

**Classes:**
- `class LegacyWorldMigrationTest` - *Only a genuinely pre-demographics world is backfilled on load (ADR-407).*
  - Method `._system_with(body_kwargs, faction)`
  - Method `.test_a_conquered_gas_giant_keeps_its_unclaimed_flag_on_load()`
  - Method `.test_a_real_legacy_world_is_still_seeded()`
- `class EmptyCollectionsStayEmptyTest` - *A modern save keeps a deliberately empty crew, weapons or inbox (ADR-415).*
  - Method `._save_and_reload(engine)`
  - Method `.test_an_empty_crew_stays_empty()`
  - Method `.test_an_empty_weapon_loadout_stays_empty()`
  - Method `.test_an_empty_inbox_stays_empty()`
  - Method `.test_a_legacy_save_still_receives_the_starter_crew()`
  - Method `.test_a_legacy_save_with_messages_still_gets_a_tree_root()`
  - Method `.test_a_legacy_save_with_an_empty_inbox_gets_welcome_and_tree_root()`
- `class LoadPreservesLiveStateTest`
  - Method `.test_loading_keeps_the_live_trade_link_volumes()`
  - Method `.test_a_legacy_save_without_trade_links_still_gets_them()`
  - Method `.test_a_rebuilt_engine_matches_the_saved_state()`
  - Method `.test_the_computed_links_still_replace_an_empty_route_table()`
- `class LegacyOutpostCapacityMigrationTest` - *A legacy save's outpost housing must scale with its level (ADR-600).*
  - Method `.test_a_legacy_multi_level_outpost_backfills_the_level_scaled_ceiling()`

**Functions:**
- `def _drive(engine, actions)` - *A deterministic hop-and-scan tour that lets the tick advance trade links.*

---

### [`tests/test_log_filters.py`](tests/test_log_filters.py)
> *The flight log can be filtered by thread (ADR-489).*

**Size**: `88` lines

**Classes:**
- `class FlightLogFilterTest`
  - Method `.test_the_log_has_all_five_filters()`
  - Method `.test_all_is_the_default_filter()`
  - Method `.test_each_line_gets_a_category_from_its_tag()`
  - Method `.test_the_filter_hides_non_matching_lines_and_persists()`
  - Method `.test_the_chips_are_styled_with_a_focus_ring()`
  - Method `.test_the_chips_clear_the_text_floor()`
- `class FlightLogEmptyStateTest` - *A filter with no matching lines explains itself instead of going blank (ADR-557).*
  - Method `.test_the_empty_state_names_the_filter()`
  - Method `.test_show_all_returns_to_the_full_log()`
  - Method `.test_the_placeholder_is_not_a_log_line()`
  - Method `.test_the_filter_sync_runs_after_hiding_and_after_appends()`
  - Method `.test_the_placeholder_clears_the_text_floor()`

---

### [`tests/test_logbook.py`](tests/test_logbook.py)
> *Flight-log windowing: galactic news must outlive routine AI-trade chatter.*

**Size**: `209` lines

**Classes:**
- `class CollapseDuplicatesTest` - *Adjacent identical lines are noise, never information (ADR-573).*
  - Method `.test_adjacent_identical_lines_collapse_to_one()`
  - Method `.test_non_adjacent_repeats_survive()`
  - Method `.test_trim_log_drops_the_duplicate_streak()`
  - Method `.test_notable_lines_are_never_collapsed_away()`
  - Method `.test_a_sixty_tick_style_log_keeps_variety()`
- `class SummarizeTradesTest`
  - Method `.test_two_captain_lines_become_one_summary()`
  - Method `.test_summary_keeps_the_position_of_the_first_trade_line()`
  - Method `.test_lines_that_are_not_trades_pass_through()`
- `class WarNewsPrefixTest`
  - Method `.test_war_attrition_and_war_ended_are_notable()`
- `class WarNewsTrimTest`
  - Method `.test_war_attrition_and_war_ended_survive_a_busy_tick()`
- `class NotableNewsTest`
  - Method `.test_war_news_is_notable()`
  - Method `.test_routine_chatter_is_not_notable()`
  - Method `.test_trade_spam_cannot_evict_a_capture()`
  - Method `.test_the_newest_half_of_the_log_always_survives()`
  - Method `.test_older_news_is_not_promoted_past_newer_news()`
  - Method `.test_trim_keeps_the_newest_lines_when_nothing_is_notable()`
  - Method `.test_short_logs_are_untouched()`
- `class WarNewsEventsTest`
  - Method `.test_capture_becomes_one_notification()`
  - Method `.test_declarations_stay_in_the_log_only()`
  - Method `.test_at_most_one_event_per_tick()`
  - Method `.test_headlines_keep_a_cooldown_between_them()`
  - Method `.test_an_undismissed_duplicate_is_not_repeated()`
  - Method `.test_a_dismissed_event_may_be_announced_again()`
- `class WarReachesThePlayerTest`
  - Method `.test_a_simulated_campaign_shows_a_war_headline_to_the_player()`
  - Method `.test_trade_chatter_is_summarized_once_per_tick()`
  - Method `.test_log_never_exceeds_its_limit()`

---

### [`tests/test_logistics.py`](tests/test_logistics.py)
> *Unified logistics report/action, REST and CLI tests.*

**Size**: `210` lines

**Classes:**
- `class TestLogisticsReport`
  - Method `.test_report_has_market_cargo_depot_and_automation()`
  - Method `.test_summary_is_compact()`
  - Method `.test_snapshot_carries_logistics_summary()`
- `class TestLogisticsActions`
  - Method `.test_buy_sell_deposit_and_withdraw()`
  - Method `.test_trade_and_quantum_automation_toggle()`
  - Method `.test_quantum_freight_order()`
  - Method `.test_invalid_action_is_rejected()`
- `class TestLogisticsSurfaces`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, payload)`
  - Method `.test_get_endpoint_returns_the_report()`
  - Method `.test_action_endpoint_buys_cargo()`
  - Method `.test_cli_status_and_buy()`
  - Method `.test_hidden_trade_verbs_still_trade()`

**Functions:**
- `def _engine()`

---

### [`tests/test_low_fuel_gauge.py`](tests/test_low_fuel_gauge.py)
> *Top-bar fuel gauge: a low-fuel state that offers the hold fuel-cell burn where the problem shows.*

**Size**: `40` lines

**Classes:**
- `class TestLowFuelGauge`
  - Method `.test_card_carries_a_hidden_burn_chip()`
  - Method `.test_low_threshold_and_burnable_state_are_computed()`
  - Method `.test_only_a_burnable_card_triggers_the_burn()`
  - Method `.test_styles_exist_for_both_states()`

---

### [`tests/test_low_hull_gauge.py`](tests/test_low_hull_gauge.py)
> *Top-bar hull gauge: a critical-hull state that offers the titanium patch kit where the problem shows.*

**Size**: `40` lines

**Classes:**
- `class TestLowHullGauge`
  - Method `.test_card_carries_a_hidden_patch_chip()`
  - Method `.test_critical_threshold_and_patchable_state_are_computed()`
  - Method `.test_only_a_patchable_card_fabricates()`
  - Method `.test_styles_exist_for_both_states()`

---

### [`tests/test_map_objectives.py`](tests/test_map_objectives.py)
> *The galaxy map shows objective badges and a security lens (ADR-491).*

**Size**: `44` lines

**Classes:**
- `class GalaxyMapBadgeLensTest`
  - Method `.test_the_map_has_a_security_lens_control()`
  - Method `.test_the_lens_colours_the_star_glyph_by_security()`
  - Method `.test_badges_come_from_story_trade_and_contract_state()`
  - Method `.test_a_badged_system_keeps_its_label_and_shows_the_badge()`

---

### [`tests/test_market_empty_state.py`](tests/test_market_empty_state.py)
> *With no exchange the Commerce tab hides its dead controls, shows the explanation up top and names the stations.*

**Size**: `50` lines

**Classes:**
- `class TestMarketEmptyState`
  - Method `.test_the_tab_gets_a_no_exchange_state_that_the_station_branch_clears()`
  - Method `.test_the_dead_controls_are_hidden_while_there_is_no_exchange()`
  - Method `.test_the_message_names_up_to_three_stations_in_orbit_order()`
  - Method `.test_an_empty_category_filter_is_told_apart_from_having_no_exchange()`
  - Method `.test_the_new_text_styles_meet_the_12px_floor()`

---

### [`tests/test_market_price_gaps.py`](tests/test_market_price_gaps.py)
> *Neighbouring markets never pay absurd arbitrage, and trading still pays (ADR-289).*

**Size**: `43` lines

**Classes:**
- `class MarketPriceGapTests`
  - Method `.test_the_best_lane_is_bounded_and_trading_still_pays()`

**Functions:**
- `def _lane_ratios(seed)`

---

### [`tests/test_mastery_shortcut.py`](tests/test_mastery_shortcut.py)
> *The mastery card is a shortcut to spending talent points (ADR-492).*

**Size**: `41` lines

**Classes:**
- `class MasteryTalentShortcutTest`
  - Method `.test_the_card_is_a_group_by_default()`
  - Method `.test_only_a_card_with_points_becomes_a_button()`
  - Method `.test_activating_it_opens_the_skills_terminal()`
  - Method `.test_the_shortcut_reads_as_interactive()`

---

### [`tests/test_mechanics_gate.py`](tests/test_mechanics_gate.py)
> *The mechanics gate runs both proofs and enforces a success baseline (ADR-422, ADR-462).*

**Size**: `468` lines

**Classes:**
- `class BaselineTruthTest`
  - Method `.test_both_baselines_pin_zero_engine_errors()`
  - Method `.test_compare_baseline_rejects_engine_errors()`
- `class _Completed`
  - Method `.__init__(returncode, stdout, stderr)`
- `class MechanicsGateTest`
  - Method `.test_both_proofs_run_and_pass()`
  - Method `.test_a_failing_campaign_fails_the_gate()`
  - Method `.test_a_failing_fuzz_fails_the_gate()`
  - Method `.test_a_timeout_is_a_failure_with_a_reason()`
  - Method `.test_the_fuzz_seed_and_action_count_are_forwarded()`
  - Method `.test_the_default_fuzz_stays_shallow()`
  - Method `.test_full_deepens_the_fuzz_by_default()`
  - Method `.test_a_failing_api_sweep_fails_the_full_gate()`
  - Method `.test_explicit_fuzz_flags_still_win_in_full_mode()`
  - Method `.test_misuse_is_refused()`
- `class MechanicsGateBaselineTest` - *A mechanic that stops working must fail the gate even though it was attempted.*
  - Method `._run(report, baseline, extra)`
  - Method `.test_a_matching_report_passes()`
  - Method `.test_a_lost_family_fails_the_gate()`
  - Method `.test_a_thinner_family_fails_the_gate()`
  - Method `.test_a_lost_successful_endpoint_fails_the_gate()`
  - Method `.test_a_refusal_spike_fails_the_gate()`
  - Method `.test_an_attempted_refusal_is_not_a_success()`
  - Method `.test_a_nonstandard_run_skips_the_comparison()`
  - Method `.test_a_missing_baseline_fails_with_a_fix()`
  - Method `.test_write_baseline_captures_the_report()`
- `class MechanicsGateLifecycleTest` - *--full adds the 2,000-step lifecycle campaign with its own baseline (ADR-472).*
  - Method `._lifecycle_report()`
  - Method `._lifecycle_baseline()`
  - Method `._dispatch(calls)`
  - Method `.test_the_default_run_does_not_start_the_lifecycle_campaign()`
  - Method `.test_full_runs_the_lifecycle_campaign_against_its_own_baseline()`
  - Method `.test_a_lost_lifecycle_family_fails_the_full_gate()`
  - Method `.test_a_missing_lifecycle_baseline_fails_with_a_fix()`
  - Method `.test_write_baseline_full_captures_both_baselines()`

**Functions:**
- `def _report(**overrides)`
- `def _baseline(**overrides)`

---

### [`tests/test_medal_catalog.py`](tests/test_medal_catalog.py)
> *One shared medal catalog feeds the award path and both progress payloads (ADR-550).*

**Size**: `197` lines

**Classes:**
- `class TestMedalCatalog`
  - Method `.test_catalog_is_shared_and_stable()`
  - Method `.test_award_reads_the_catalog_thresholds()`
  - Method `.test_award_stays_below_the_thresholds()`
  - Method `.test_award_is_idempotent()`
- `class TestMedalProjection`
  - Method `.test_summary_has_the_additive_medal_count()`
  - Method `.test_report_has_the_shared_medal_catalog()`
  - Method `.test_awarding_medals_pays_no_commander_xp()`
  - Method `.test_legacy_save_defaults_to_no_medals()`
  - Method `.test_cli_medals_section()`
- `class TestMedalTransport`
  - Method `.setUp()`
  - Method `.tearDown()`
  - Method `._status(path)`
  - Method `.test_rest_and_state_carry_medals_without_a_new_route()`

**Functions:**
- `def _member(**fields)`
- `def _engine()`

---

### [`tests/test_medal_rotation.py`](tests/test_medal_rotation.py)
> *The away rotation pins a medal candidate so two medals bank (ADR-447).*

**Size**: `210` lines

**Classes:**
- `class MedalCandidateTest`
  - Method `.test_a_mission_candidate_with_a_medal_is_passed()`
  - Method `.test_the_most_experienced_unmedalled_member_leads()`
  - Method `.test_a_member_who_already_has_the_explorer_medal_steps_back()`
  - Method `.test_an_escort_commander_is_not_deployed()`
  - Method `.test_an_injured_or_deployed_member_is_skipped()`
  - Method `.test_a_bridge_station_does_not_block_deployment()`
  - Method `.test_an_outpost_crew_member_is_not_deployed()`
  - Method `.test_a_member_on_an_active_mission_is_not_deployed()`
  - Method `.test_a_mission_that_needs_more_crew_than_are_free_is_skipped()`
  - Method `.test_the_track_stops_at_two_medals()`
  - Method `.test_the_track_stops_at_the_mission_budget()`
  - Method `.test_a_medal_mission_after_the_field_target_is_counted()`
  - Method `.test_the_field_target_still_drives_the_first_missions()`
  - Method `.test_the_target_mirrors_the_codex_entry()`

**Functions:**
- `def _member(member_id, medals, missions, battles, **fields)`
- `def _mission(mission_id, team_size, **fields)`
- `def _captain(crew, available, ships, medals, stat, completed, medal_missions, tried)`

---

### [`tests/test_megastructure_restoration.py`](tests/test_megastructure_restoration.py)
> *Megastructure restoration: orbit/cost gates, bonuses and persistence.*

**Size**: `125` lines

**Classes:**
- `class MegastructureRestorationTest`
  - Method `.setUp()`
  - Method `._orbit_with(credits)`
  - Method `.test_dyson_restoration_charges_once_and_sets_the_flag()`
  - Method `.test_restoration_requires_orbit_and_credits()`
  - Method `.test_bonus_math_and_outpost_application()`
  - Method `.test_restoration_round_trips_and_legacy_defaults()`
  - Method `.test_codex_metric_counts_restored_structures()`

---

### [`tests/test_menu_backdrop.py`](tests/test_menu_backdrop.py)
> *Main menu backdrop: orbital rings fill the empty side only where there is room.*

**Size**: `29` lines

**Classes:**
- `class TestMenuBackdrop`
  - Method `.test_motif_is_gated_to_roomy_windows()`
  - Method `.test_motif_never_blocks_the_menu()`
  - Method `.test_only_the_planet_animates_and_reduced_motion_stops_it()`

---

### [`tests/test_menu_status_error.py`](tests/test_menu_status_error.py)
> *A failed menu action does not read as a success (ADR-285).*

**Size**: `27` lines

**Classes:**
- `class MenuStatusErrorTests`
  - Method `.test_error_state_is_styled_announced_and_set()`

---

### [`tests/test_messaging_crew_quantum.py`](tests/test_messaging_crew_quantum.py)
> *Regression tests for message trees, crew, portraits, weapons, quantum tech, and megastructures.*

**Size**: `360` lines

**Classes:**
- `class QuantumCompactNegotiationTest`
  - Method `.test_negotiating_pays_more_research_than_accepting()`
- `class MessageTreeTest`
  - Method `.setUp()`
  - Method `.test_quantum_key_reward_is_recorded_not_discarded()`
  - Method `.test_quantum_key_branches_persist_their_advertised_counts()`
  - Method `.test_tree_root_is_seeded_and_has_branches()`
  - Method `.test_decode_branch_grants_research_and_follow_up()`
  - Method `.test_sell_branch_grants_credits()`
  - Method `.test_choice_cannot_be_replayed()`
  - Method `.test_message_model_round_trip_with_choices()`
  - Method `.test_tree_catalog_has_multiple_trees()`
- `class CrewWeaponTest`
  - Method `.setUp()`
  - Method `.test_starting_crew_and_bonuses()`
  - Method `.test_recruit_and_dismiss_crew()`
  - Method `.test_crew_round_trip_and_catalog()`
  - Method `.test_weapon_variety_and_install()`
  - Method `.test_weapon_requires_credits()`
  - Method `.test_combat_misfire_telemetry_preserves_weapon_misfire_description()`
  - Method `.test_non_weapon_strike_reports_enemy_evasion()`
- `class QuantumAndObjectsTest`
  - Method `.test_quantum_research_projects_exist()`
  - Method `.test_dyson_sphere_relay_wormhole_and_collector_exist()`
  - Method `.test_character_portrait_and_era()`
  - Method `.test_cli_new_systems_commands()`
  - Method `.test_cockpit_message_choices_crew_portrait_wiring()`
- `class TestRefugeeDelivery`
  - Method `._war(war_id, active)`
  - Method `.test_new_war_queues_refugee_plea()`
  - Method `.test_no_new_war_means_no_plea()`
  - Method `.test_unresolved_plea_blocks_duplicates()`
  - Method `.test_resolved_plea_does_not_block_later_wars()`
  - Method `.test_declaration_tick_delivers_the_plea()`
- `class TestQuantumOfferDelivery`
  - Method `.test_offer_fires_at_threshold_only()`
  - Method `.test_prior_copy_suppresses_redelivery()`
  - Method `.test_tick_delivers_offer_on_crossing()`

---

### [`tests/test_modal_focus_trap.py`](tests/test_modal_focus_trap.py)
> *Tab must stay inside an open modal overlay (ADR-549).*

**Size**: `54` lines

**Classes:**
- `class TestModalFocusTrap`
  - Method `.test_the_overlay_ids_are_declared_once()`
  - Method `.test_the_trap_is_installed()`
  - Method `.test_tab_wraps_between_the_first_and_last_focusable()`
  - Method `.test_the_trap_ignores_disabled_and_hidden_controls()`
  - Method `.test_the_topmost_overlay_wins()`

---

### [`tests/test_models.py`](tests/test_models.py)
> *Unit tests for domain state models and frozen DTO serialization.*

**Size**: `358` lines

**Classes:**
- `class TestModels`
  - Method `.test_ship_room_layout_is_deterministic_and_serializable()`
  - Method `.test_ship_state_adds_rooms_to_legacy_save()`
  - Method `.test_ship_power_validation()`
  - Method `.test_celestial_body_serialization()`
  - Method `.test_star_system_serialization()`
  - Method `.test_fleet_drone_serialization()`
  - Method `.test_ship_upgrade_serialization()`
  - Method `.test_combat_encounter_serialization()`
  - Method `.test_bounty_contract_serialization()`
  - Method `.test_precursor_relic_serialization()`
  - Method `.test_pilot_mastery_serialization()`
  - Method `.test_game_state_roundtrip()`
  - Method `.test_tutorial_and_story_models_serialization()`

---

### [`tests/test_monthly_economy.py`](tests/test_monthly_economy.py)
> *Monthly economy: crew wages are a monthly rate accrued on the calendar, not a per-tick charge.*

**Size**: `43` lines

**Classes:**
- `class TestMonthlyWages`
  - Method `.test_tick_crew_charges_exactly_the_wage_due()`
  - Method `.test_a_new_commander_pays_one_month_of_wages_per_month()`
  - Method `.test_cash_flow_reports_monthly_rates()`
  - Method `.test_month_end_report_is_logged_once_per_month()`

---

### [`tests/test_narrative.py`](tests/test_narrative.py)
> *Unified narrative report/action, REST and CLI tests.*

**Size**: `174` lines

**Classes:**
- `class TestNarrativeReport`
  - Method `.test_report_has_every_section()`
  - Method `.test_story_and_tutorial_rows()`
  - Method `.test_summary_and_snapshot()`
- `class TestNarrativeActions`
  - Method `.test_story_choice()`
  - Method `.test_tutorial_skip_and_reset()`
  - Method `.test_contract_refresh()`
  - Method `.test_event_dismiss()`
  - Method `.test_invalid_action_is_rejected()`
- `class TestNarrativeSurfaces`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, payload)`
  - Method `.test_get_endpoint_returns_report()`
  - Method `.test_action_endpoint_skips_tutorial()`
  - Method `.test_cli_sections()`

**Functions:**
- `def _base()`

---

### [`tests/test_narrow_clipping.py`](tests/test_narrow_clipping.py)
> *At 1280px the REFIT module descriptions and war pledge buttons wrap instead of being cut off.*

**Size**: `38` lines

**Classes:**
- `class TestNarrowClipping`
  - Method `.test_module_descriptions_wrap_in_full_because_they_state_the_trade_off()`
  - Method `.test_war_pledge_buttons_wrap_instead_of_ellipsizing()`
  - Method `.test_exchange_title_wraps_for_long_station_names()`
  - Method `.test_narrow_service_cards_stack_icon_over_text()`

**Functions:**
- `def _last(selector)`

---

### [`tests/test_navigation_contract.py`](tests/test_navigation_contract.py)
> *navigate_to must not claim success when an encounter cuts the route short (ADR-359).*

**Size**: `53` lines

**Classes:**
- `class NavigateContractTest`
  - Method `.setUp()`
  - Method `._patch_jump(encounter_after_first)`
  - Method `.test_a_completed_route_reports_success_and_reaches_the_target()`
  - Method `.test_an_interrupted_route_reports_failure()`
  - Method `.test_an_unreachable_target_still_reports_failure()`

---

### [`tests/test_navigation_traffic.py`](tests/test_navigation_traffic.py)
> *Open-space transit vectors and the NPC traffic that shares the map.*

**Size**: `132` lines

**Classes:**
- `class EmptySpaceTransitTest`
  - Method `.test_waypoint_transit_does_not_promise_an_orbit()`
  - Method `.test_arrival_holds_station_in_open_space()`
  - Method `.test_leaving_open_space_prices_the_transit_from_the_anchor()`
  - Method `.test_orbiting_a_body_clears_the_open_space_anchor()`
  - Method `.test_waypoint_is_refused_outside_the_transit_envelope()`
  - Method `.test_non_finite_waypoint_reports_finite_not_envelope()`
  - Method `.test_a_second_vector_cannot_be_plotted_mid_flight()`
  - Method `.test_survey_and_orbit_actions_need_a_body()`
  - Method `.test_waypoint_survives_a_save_round_trip()`
- `class NpcTrafficTest`
  - Method `.test_every_captain_has_a_place_on_the_map()`

---

### [`tests/test_non_aggression_pacts.py`](tests/test_non_aggression_pacts.py)
> *Non-aggression pacts: standing gate, expiry and war exclusion.*

**Size**: `156` lines

**Classes:**
- `class NonAggressionPactTest`
  - Method `.setUp()`
  - Method `.test_pact_requires_standing_30_and_forms_once()`
  - Method `.test_own_faction_and_war_are_rejected()`
  - Method `.test_expiry_removes_protection()`
  - Method `.test_active_pact_pair_reaches_the_war_simulator()`
  - Method `.test_pacts_round_trip_and_legacy_default()`
- `class NonAggressionWarTest`
  - Method `._systems_and_leaders()`
  - Method `.test_active_pact_blocks_a_new_sol_coalition_war()`

---

### [`tests/test_notoriety.py`](tests/test_notoriety.py)
> *Clean escapes build a notoriety that raises the next toll (ADR-566).*

**Size**: `132` lines

**Classes:**
- `class TestNotorietyProjection`
  - Method `.test_it_sums_both_escape_counters()`
  - Method `.test_it_caps_at_ten()`
  - Method `.test_missing_stats_mean_zero()`
  - Method `.test_bad_values_are_ignored()`
  - Method `.test_next_point_names_the_remaining_heat()`
- `class TestTollPremium`
  - Method `._system()`
  - Method `.test_zero_notoriety_keeps_the_exact_old_toll()`
  - Method `.test_each_point_adds_ten_credits()`
  - Method `.test_the_existing_threat_cap_still_binds()`
  - Method `.test_the_encounter_report_publishes_notoriety()`
  - Method `.test_the_cli_card_names_the_notoriety()`

**Functions:**
- `def _engine(**stats)`
- `def _pirate(toll)`

---

### [`tests/test_objective_handoff.py`](tests/test_objective_handoff.py)
> *The post-graduation objective hand-off stays on the HUD, not in a hidden tab.*

**Size**: `50` lines

**Classes:**
- `class ObjectiveHandoffContractTest`
  - Method `.setUpClass()`
  - Method `.test_objective_strip_is_outside_the_contracts_tab()`
  - Method `.test_comms_pill_lives_in_top_actions()`
  - Method `.test_render_mission_pins_populates_the_strip()`
  - Method `.test_comms_pill_tracks_unread_messages()`
  - Method `.test_strip_has_a_compact_css_contract()`

---

### [`tests/test_origin_tag_cap.py`](tests/test_origin_tag_cap.py)
> *The creation origin tag shows the gain the rank-10 cap leaves (ADR-288).*

**Size**: `30` lines

**Classes:**
- `class OriginTagCapTests`
  - Method `.test_engine_caps_origin_training_at_rank_ten()`
  - Method `.test_tag_uses_the_capped_gain()`

---

### [`tests/test_outpost_card_text.py`](tests/test_outpost_card_text.py)
> *Outpost build cards use readable names, say where goods are delivered, and explain a credit shortfall.*

**Size**: `31` lines

**Classes:**
- `class TestOutpostCardText`
  - Method `.test_commodity_names_are_readable_not_raw_ids()`
  - Method `.test_goods_are_labelled_as_delivered_to_the_depot()`
  - Method `.test_a_disabled_build_button_states_the_shortfall()`

**Functions:**
- `def _block()`

---

### [`tests/test_outpost_crew.py`](tests/test_outpost_crew.py)
> *Outpost crew: specialist bonuses, assignment rules and persistence.*

**Size**: `134` lines

**Classes:**
- `class OutpostCrewMathTest`
  - Method `.test_preferred_specialists_lift_output_and_cap()`
  - Method `.test_non_preferred_and_inactive_crew_are_weaker_or_ignored()`
  - Method `.test_production_uses_the_crew_multiplier()`
- `class OutpostCrewEngineTest`
  - Method `.setUp()`
  - Method `.test_assign_and_recall_a_specialist()`
  - Method `.test_duplicate_capacity_and_dismissal_rules()`
  - Method `.test_save_round_trip_keeps_assigned_crew()`

**Functions:**
- `def _crew(crew_id, role, skill, status)`

---

### [`tests/test_outpost_defense.py`](tests/test_outpost_defense.py)
> *Outpost integrity: defense, capture damage, production loss and repair.*

**Size**: `104` lines

**Classes:**
- `class OutpostDefenseMathTest`
  - Method `.test_defense_scales_with_sentry_grids_and_marines()`
  - Method `.test_production_scales_with_integrity()`
  - Method `.test_sentry_grid_does_not_inflate_production()`
  - Method `.test_repair_cost_rises_with_damage()`
- `class OutpostDefenseEngineTest`
  - Method `.setUp()`
  - Method `.test_repair_restores_integrity_and_charges_credits()`
  - Method `.test_capture_damage_uses_defense_and_ignores_friendly_capture()`
  - Method `.test_sentry_grid_can_be_installed()`

**Functions:**
- `def _outpost(integrity, modules, assigned)`

---

### [`tests/test_outpost_modules.py`](tests/test_outpost_modules.py)
> *Outpost modules: spend credits to stack production modules on an installation.*

**Size**: `67` lines

**Classes:**
- `class OutpostModuleTest`
  - Method `.setUp()`
  - Method `.test_installing_a_module_adds_it_and_raises_production()`
  - Method `.test_module_stacks_are_capped()`
  - Method `.test_module_requires_credits_and_a_known_module()`
  - Method `.test_report_exposes_module_catalog()`

---

### [`tests/test_outpost_specialization.py`](tests/test_outpost_specialization.py)
> *Outpost specialization: level-3 production focus and logistics crew slot.*

**Size**: `104` lines

**Classes:**
- `class OutpostSpecializationMathTest`
  - Method `.test_industry_and_research_trade_outputs()`
  - Method `.test_logistics_adds_a_crew_slot()`
  - Method `.test_catalog_has_four_specializations()`
- `class OutpostSpecializationEngineTest`
  - Method `.setUp()`
  - Method `.test_specialization_requires_level_three()`
  - Method `.test_specialization_charges_and_persists()`
  - Method `.test_specialization_rejects_unknown_and_duplicate()`
  - Method `.test_save_round_trip_keeps_specialization()`

**Functions:**
- `def _outpost(level, specialization, outpost_type)`

---

### [`tests/test_outpost_supply_links.py`](tests/test_outpost_supply_links.py)
> *Outpost supply links: same-system hubs, rules, bonuses and persistence.*

**Size**: `123` lines

**Classes:**
- `class OutpostSupplyTest`
  - Method `.setUp()`
  - Method `.test_valid_link_sets_the_hub_and_bonuses()`
  - Method `.test_link_rejects_self_remote_and_existing_links()`
  - Method `.test_hub_capacity_and_no_upward_chain()`
  - Method `.test_unlink_clears_the_hub()`
  - Method `.test_supply_multiplier_math_and_tick_production()`
  - Method `.test_persistence_and_legacy_default()`

**Functions:**
- `def _outpost(outpost_id, system_id, **kwargs)`

---

### [`tests/test_pact_policy.py`](tests/test_pact_policy.py)
> *The post-story captain signs a trade and a research pact (ADR-428).*

**Size**: `96` lines

**Classes:**
- `class PactPolicyTest`
  - Method `.test_a_trade_pact_goes_to_the_highest_standing_friend()`
  - Method `.test_a_faction_at_war_with_the_player_is_skipped()`
  - Method `.test_a_war_between_other_factions_does_not_block()`
  - Method `.test_a_research_pact_follows_the_trade_pact()`
  - Method `.test_low_standing_signs_nothing()`
  - Method `.test_research_still_signs_when_trade_is_held_elsewhere()`
  - Method `.test_nothing_signs_before_the_campaign()`
  - Method `.test_a_refused_pact_is_not_retried()`
  - Method `.test_both_pacts_held_signs_nothing()`

**Functions:**
- `def _captain(standings, trade, research, wars, completed)`
- `def _war(attacker, defender)`

---

### [`tests/test_payroll_runway.py`](tests/test_payroll_runway.py)
> *CREW cash-flow strip: a payroll runway warns before wages go unpaid.*

**Size**: `34` lines

**Classes:**
- `class TestPayrollRunway`
  - Method `.setUpClass()`
  - Method `.test_strip_renders_the_runway_after_net()`
  - Method `.test_runway_levels_are_defined_for_danger_warn_and_ok()`
  - Method `.test_tooltip_states_the_consequence()`

---

### [`tests/test_perks_relics_rep.py`](tests/test_perks_relics_rep.py)
> *Regression tests for faction perks, enemy reputation rewards, and multi-stat relics.*

**Size**: `249` lines

**Classes:**
- `class RelicSetBonusTest`
  - Method `._relic(rid, rarity)`
  - Method `.test_no_set_bonus_below_threshold()`
  - Method `.test_common_set_grants_scan_bonus()`
  - Method `.test_rare_set_grants_scan_and_trade()`
  - Method `.test_epic_set_grants_combat_and_shield()`
  - Method `.test_legendary_set_grants_all()`
  - Method `.test_set_bonus_applied_in_passive_multipliers()`
  - Method `.test_completed_sets_follow_the_shared_thresholds()`
- `class FactionPerkTest`
  - Method `.setUp()`
  - Method `._set_standing(faction_id, standing)`
  - Method `.test_friendly_faction_grants_repair_discount()`
  - Method `.test_allied_faction_grants_free_refuel()`
  - Method `.test_syndicate_standing_adds_trade_margin()`
  - Method `.test_faction_specific_tier_perks()`
- `class EnemyRepRewardTest`
  - Method `._victory(archetype_id)`
  - Method `.test_warlord_rep_rewards_are_applied()`
  - Method `.test_corporate_rep_rewards_update_corp_standings()`
  - Method `.test_precursor_kill_reduces_precursor_standing()`
  - Method `.test_legacy_precursor_payload_uses_the_same_sign_as_the_archetype()`
- `class Tier2TalentTest`
  - Method `._mults(specs)`
  - Method `.test_tier2_talents_apply_to_passives()`
- `class MultiStatRelicTest`
  - Method `.test_relic_bonuses_round_trip()`
  - Method `.test_eye_of_void_boosts_laser_and_scan()`
  - Method `.test_core_matrix_boosts_fuel_and_laser()`
  - Method `.test_sentinel_matrix_applies_hull_and_shield()`
- `class BackgroundServerTest`
  - Method `.test_background_server_starts_and_stops()`

---

### [`tests/test_pirate_fight.py`](tests/test_pirate_fight.py)
> *The captain fights pirates while the hull is healthy, up to the milestone (ADR-441).*

**Size**: `68` lines

**Classes:**
- `class PirateFightPolicyTest`
  - Method `.test_a_strong_post_story_ship_fights()`
  - Method `.test_a_damaged_ship_still_evades()`
  - Method `.test_the_short_gate_always_evades()`
  - Method `.test_the_milestone_ends_the_fights()`
  - Method `.test_the_threshold_is_half_the_hull()`
  - Method `.test_no_pirate_resolves_nothing()`
- `class PirateActionHintTest` - *The unknown-action hint must list every valid action, including flee (ADR-599).*
  - Method `.test_the_unknown_action_hint_names_flee()`

**Functions:**
- `def _captain(hull, max_hull, completed, fought)`

---

### [`tests/test_population_economy.py`](tests/test_population_economy.py)
> *Population capacity, technology limits, wartime devastation and faction treasuries.*

**Size**: `397` lines

**Classes:**
- `class FixedZeroRng` - *Random source that always fires the attrition roll and returns zero noise.*
  - Method `.random()`
  - Method `.uniform(low, high)`
  - Method `.choice(seq)`
- `class TestOverCapacityDecay`
  - Method `.test_over_capacity_world_decays_gradually_not_in_one_tick()`
- `class TestPopulationCapacity`
  - Method `.test_generated_worlds_are_normalized_to_their_capacity()`
  - Method `.test_technology_and_habitability_raise_capacity()`
  - Method `.test_batched_ticks_never_overshoot_capacity()`
  - Method `.test_growth_stops_at_capacity_and_devastation_reverses_it()`
  - Method `.test_civil_order_changes_population_growth()`
  - Method `.test_devastation_recovery_scales_with_tech_and_order()`
  - Method `.test_dyson_swarm_is_a_small_maintenance_population_not_a_planet()`
  - Method `.test_swarm_physics_describe_habitats_not_a_planet_surface()`
- `class TestWarDevastation`
  - Method `.test_front_worlds_lose_people_and_gain_devastation()`
- `class TestFactionEconomy`
  - Method `.test_capture_retunes_worlds_to_the_new_owner_technology()`
  - Method `.test_broke_faction_cannot_open_a_new_front()`
  - Method `.test_outposts_grow_to_their_housing_ceiling_and_stop()`
  - Method `.test_cockpit_capacity_constant_matches_python()`
  - Method `.test_batched_resolution_advances_wars_across_the_batch()`
  - Method `.test_bankrupt_faction_sues_for_peace()`
  - Method `.test_solvent_factions_keep_fighting()`
  - Method `.test_every_surviving_faction_has_a_treasury_and_cash_flow()`
  - Method `.test_war_adds_upkeep_and_reduces_net_income()`
  - Method `.test_tick_pays_income_into_the_treasury()`
  - Method `.test_faction_economies_survive_a_game_state_round_trip()`
  - Method `.test_legacy_save_without_capacity_migrates_once()`
  - Method `.test_batched_tick_still_declares_wars_and_scars_worlds()`
  - Method `.test_reload_does_not_repopulate_a_war_killed_world()`
  - Method `.test_war_tick_lowers_front_population()`
- `class TestZeroTickPopulationNoop`
  - Method `.test_zero_tick_population_is_noop()`

---

### [`tests/test_prejump_checkpoint.py`](tests/test_prejump_checkpoint.py)
> *A rolling 'checkpoint' save slot is written before a risky jump or a void dive.*

**Size**: `59` lines

**Classes:**
- `class PreJumpCheckpointTest`
  - Method `.test_a_low_security_jump_writes_the_pre_jump_state()`
  - Method `.test_a_secure_jump_writes_no_checkpoint()`
  - Method `.test_the_hook_defaults_to_none_so_a_bare_engine_never_writes()`
- `class CheckpointWiringTest`
  - Method `.test_the_cli_and_the_server_install_the_checkpoint_hook()`

**Functions:**
- `def _engine_with_neighbour_security(security)`

---

### [`tests/test_progress.py`](tests/test_progress.py)
> *Unified progression report/action, REST and CLI tests.*

**Size**: `157` lines

**Classes:**
- `class TestProgressReport`
  - Method `.test_report_covers_every_track()`
  - Method `.test_summary_is_compact()`
  - Method `.test_snapshot_carries_progress_summary()`
- `class TestProgressActions`
  - Method `.test_train_skill_spends_a_point()`
  - Method `.test_use_ability_overclocks_the_reactor()`
  - Method `.test_invalid_action_is_rejected()`
- `class TestProgressSurfaces`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, payload)`
  - Method `.test_get_endpoint_returns_the_report()`
  - Method `.test_action_endpoint_uses_the_skill_trainer()`
  - Method `.test_cli_status_and_sections()`

**Functions:**
- `def _engine()`

---

### [`tests/test_quantity_guards_residual.py`](tests/test_quantity_guards_residual.py)
> *Strict positive-integer guards on the residual economy entry points (ADR-162 residual).*

**Size**: `59` lines

**Classes:**
- `class StrictQuantityResidualTest`
  - Method `.setUp()`
  - Method `.assert_refused(call, message_part)`
  - Method `.test_deposit_rejects_bool_float_string_zero_and_negative()`
  - Method `.test_withdraw_rejects_bool_float_string_zero_and_negative()`
  - Method `.test_sell_from_depot_rejects_bool_float_string_zero_and_negative()`
  - Method `.test_quantum_order_rejects_bool_float_string_zero_and_negative()`
  - Method `.test_ai_trade_rejects_bool_float_string_zero_and_negative()`
  - Method `.test_positive_ints_still_work()`

---

### [`tests/test_quantum_automation.py`](tests/test_quantum_automation.py)
> *Quantum auto-freight: policy, route selection, cooldown and persistence.*

**Size**: `94` lines

**Classes:**
- `class QuantumAutomationTest`
  - Method `.setUp()`
  - Method `.test_policy_requires_a_dock_and_valid_minimum()`
  - Method `.test_auto_freight_places_the_best_route()`
  - Method `.test_cooldown_and_minimum_block_orders()`
  - Method `.test_policy_round_trips()`
  - Method `.test_legacy_payload_defaults_to_off()`

---

### [`tests/test_quantum_freight.py`](tests/test_quantum_freight.py)
> *The post-story captain runs automated quantum freight (ADR-429).*

**Size**: `228` lines

**Classes:**
- `class QuantumFreightPolicyTest`
  - Method `.test_a_dormant_broker_is_armed()`
  - Method `.test_an_empty_hold_buys_the_cheapest_lot()`
  - Method `.test_a_loaded_hold_with_room_buys_a_fresh_lot()`
  - Method `.test_a_full_hold_advances_the_freight_clock()`
  - Method `.test_a_jammed_hold_sells_cargo_to_fund_the_next_lot()`
  - Method `.test_the_relief_bag_is_not_sold_to_fund_a_lot()`
  - Method `.test_without_a_qualifying_lot_nothing_is_sold()`
  - Method `.test_the_sell_budget_runs_out()`
  - Method `.test_a_sold_out_dock_retires_only_that_port()`
  - Method `.test_a_full_slot_queue_waits()`
  - Method `.test_the_target_is_met_disarms_and_the_policy_stops()`
  - Method `.test_the_run_continues_past_the_broker_target_for_the_freight_milestone()`
  - Method `.test_the_hard_order_cap_stops_a_stalled_lane()`
  - Method `.test_a_legacy_save_completes_the_missing_broker_target()`
  - Method `.test_nothing_runs_before_the_campaign()`
  - Method `.test_a_landed_captain_does_not_run_freight()`
  - Method `.test_an_unprofitable_hold_retires_the_port_not_the_lane()`
  - Method `.test_a_delivered_order_resets_the_idle_count()`
  - Method `.test_the_target_mirrors_the_codex_entry()`
  - Method `.test_the_freight_target_mirrors_the_codex_entry()`

**Functions:**
- `def _captain(orders, enabled, cargo, trade_orders, docked, completed, credits, done, idle, last_orders, deliveries, free)`

---

### [`tests/test_radar_hover.py`](tests/test_radar_hover.py)
> *System radar: the hovered body gets a ring and a forced name, even with labels switched off.*

**Size**: `26` lines

**Classes:**
- `class TestRadarHover`
  - Method `.test_hovered_body_is_detected_by_id()`
  - Method `.test_a_ring_is_drawn_around_the_hovered_body()`
  - Method `.test_the_label_is_forced_on_and_prioritised_while_hovered()`

---

### [`tests/test_radar_label_contrast.py`](tests/test_radar_label_contrast.py)
> *Radar reference labels (AU ticks, compass, range scale) use a tint that clears 3:1 on the nebula backdrop.*

**Size**: `48` lines

**Classes:**
- `class TestRadarLabelContrast`
  - Method `.test_au_ticks_use_a_light_tint_at_0_6_or_more()`
  - Method `.test_compass_labels_use_a_light_tint_at_0_6_or_more()`
  - Method `.test_the_range_scale_label_is_the_brightest_of_the_three()`
  - Method `.test_tick_labels_step_around_the_east_compass_label()`

**Functions:**
- `def _fill_before(anchor)` - *The fillStyle assigned immediately before the line containing `anchor`.*
- `def _alpha(rgba)`

---

### [`tests/test_radar_label_fallback.py`](tests/test_radar_label_fallback.py)
> *Crowded radar: a body keeps a name by trying a shorter wording and more positions.*

**Size**: `30` lines

**Classes:**
- `class TestRadarLabelFallback`
  - Method `.test_variants_drop_only_a_trailing_parenthetical()`
  - Method `.test_full_text_is_tried_before_the_short_form()`
  - Method `.test_extra_rows_exist_beyond_the_four_original_positions()`
  - Method `.test_priority_labels_still_force_the_full_text()`

---

### [`tests/test_radar_labels_avoid_target_card.py`](tests/test_radar_labels_avoid_target_card.py)
> *Orbit-view labels route around the open target card (ADR-281).*

**Size**: `27` lines

**Classes:**
- `class RadarLabelsAvoidTargetCardTests`
  - Method `.test_label_collision_list_starts_with_the_card_rect()`

---

### [`tests/test_radar_quick_service.py`](tests/test_radar_quick_service.py)
> *The target card offers quick refuel and repair while docked (ADR-488).*

**Size**: `55` lines

**Classes:**
- `class QuickDockServiceTest`
  - Method `.test_the_target_card_offers_both_quick_services()`
  - Method `.test_the_chips_start_hidden_and_reuse_the_existing_handlers()`
  - Method `.test_the_chips_appear_only_where_they_would_help()`
  - Method `.test_the_chips_keep_the_32px_click_target()`

---

### [`tests/test_rail_labels_fit.py`](tests/test_rail_labels_fit.py)
> *Every sidebar tab label must fit beside its notification badge (ADR-276).*

**Size**: `24` lines

**Classes:**
- `class RailLabelsFitTests`
  - Method `.test_labels_fit_beside_badges()`

---

### [`tests/test_reactor_capacity_save.py`](tests/test_reactor_capacity_save.py)
> *Reactor heat follows the live capacity, not a stale base cap (ADR-417).*

**Size**: `81` lines

**Classes:**
- `class ThermalCapacityTest`
  - Method `.test_a_thermal_mod_raises_the_capacity()`
  - Method `.test_heat_above_the_base_cap_survives_a_save()`
  - Method `.test_removing_a_thermal_mod_clamps_the_core()`
  - Method `.test_negative_heat_is_still_repaired_on_load()`
  - Method `.test_integrity_is_still_clamped_to_its_own_max()`

**Functions:**
- `def _engine()`
- `def _heat(engine)`
- `def _capacity(engine)`

---

### [`tests/test_reactor_map_shipmods.py`](tests/test_reactor_map_shipmods.py)
> *Regression tests for reactor simulation, sector map modifiers, and ship modifications.*

**Size**: `330` lines

**Classes:**
- `class ReactorSimulationTest`
  - Method `.setUp()`
  - Method `.test_reactor_state_round_trip()`
  - Method `.test_ship_state_round_trip_preserves_reactor_and_mods()`
  - Method `.test_overdrive_heats_core_and_economy_recovers()`
  - Method `.test_vent_purges_heat_and_enforces_cooldown()`
  - Method `.test_heat_derates_effective_subsystem_power()`
  - Method `.test_reactor_repair_requires_dock()`
  - Method `.test_reactor_report_exposes_modes_and_cooling()`
- `class MapModifierTest`
  - Method `.test_map_modifier_round_trip()`
  - Method `.test_star_system_round_trip_preserves_modifiers()`
  - Method `.engine_body()`
  - Method `.test_generation_is_deterministic_and_non_empty()`
  - Method `.test_aggregate_combines_multiplicative_and_additive_effects()`
  - Method `.test_map_modifier_generation_uses_seed()`
- `class ShipModificationTest`
  - Method `.setUp()`
  - Method `.test_catalog_declares_valid_slots_and_effects()`
  - Method `.test_install_and_remove_mod_recomputes_capacities()`
  - Method `.test_remove_rejects_module_id_that_is_not_installed()`
  - Method `.test_slot_conflict_rejected()`
  - Method `.test_overcharged_core_raises_reactor_output()`
  - Method `.test_ship_mods_require_dock()`
  - Method `.test_ship_mod_report_lists_catalog_and_bonuses()`
  - Method `.test_upgrade_recompute_preserves_ship_mod_capacities()`
  - Method `.test_snapshot_exposes_reactor_map_and_ship_mods()`
- `class NewCLIAndCockpitWiringTest`
  - Method `.test_cli_runs_new_simulation_commands()`
  - Method `.test_cockpit_contains_ship_mod_and_reactor_controls()`
- `class ShipDossierLegibilityTest` - *The 48px silhouette cases and the narrow catalog rows must stay readable.*
  - Method `.setUpClass()`
  - Method `.test_every_slot_has_a_code_that_fits_the_case()`
  - Method `.test_report_ships_slot_codes_to_the_cockpit()`
  - Method `.test_status_snapshot_also_carries_the_slot_codes()`
  - Method `.test_silhouette_cases_show_the_code_and_a_real_wrench_glyph()`
  - Method `.test_catalog_names_wrap_instead_of_losing_words()`
  - Method `.test_research_rows_align_their_cost_and_start_button()`

---

### [`tests/test_rebuild_relief_run.py`](tests/test_rebuild_relief_run.py)
> *The rebuild sweep stocks relief to bank the Relief Runner milestone (ADR-438).*

**Size**: `155` lines

**Classes:**
- `class ReliefRunTest`
  - Method `.test_a_docked_empty_hold_buys_the_first_missing_bag()`
  - Method `.test_the_next_missing_bag_is_bought_in_turn()`
  - Method `.test_a_fully_stocked_hold_delivers_relief()`
  - Method `.test_no_stocking_once_the_relief_target_is_banked()`
  - Method `.test_an_exhausted_stock_budget_falls_back_to_credits()`
  - Method `.test_an_unbuyable_bag_does_not_burn_the_budget()`
  - Method `.test_after_five_rebuilds_only_relief_continues()`
  - Method `.test_both_targets_stop_the_sweep()`
  - Method `.test_the_stock_budget_is_bounded()`
  - Method `.test_the_stock_budget_covers_three_full_bags()`
  - Method `.test_the_relief_target_mirrors_the_codex_entry()`

**Functions:**
- `def _captain(cargo, orbiting, docked, credits, rebuilt, relief, succeeded, completed, attempts, stock_attempts, quotes, bodies)`

---

### [`tests/test_rebuild_sweep.py`](tests/test_rebuild_sweep.py)
> *The post-story captain keeps rebuilding devastated worlds (ADR-437).*

**Size**: `105` lines

**Classes:**
- `class RebuildSweepTest`
  - Method `.test_the_worst_world_is_rebuilt_with_credits()`
  - Method `.test_a_stocked_hold_still_prefers_relief()`
  - Method `.test_a_distant_world_is_orbited_first()`
  - Method `.test_the_target_counts_both_modes()`
  - Method `.test_nothing_runs_before_the_campaign()`
  - Method `.test_nothing_continues_before_the_first_rebuild_succeeded()`
  - Method `.test_the_attempt_bound_stops_a_refused_route()`
  - Method `.test_a_broke_captain_without_supplies_stays_quiet()`
  - Method `.test_an_intact_system_has_no_target()`
  - Method `.test_the_target_mirrors_the_codex_milestone()`

**Functions:**
- `def _captain(bodies, orbiting, credits, cargo, rebuilt, relief, succeeded, completed, attempts)`

---

### [`tests/test_reduced_motion.py`](tests/test_reduced_motion.py)
> *Particle FX honor the OS reduce-motion preference: continuous decoration stops, event feedback stays.*

**Size**: `33` lines

**Classes:**
- `class TestReducedMotion`
  - Method `.test_preference_is_read_and_tracked_live()`
  - Method `.test_continuous_emitters_return_early_when_reduced()`
  - Method `.test_event_feedback_is_not_suppressed()`

**Functions:**
- `def _method(name)`

---

### [`tests/test_refit_damaged_drones.py`](tests/test_refit_damaged_drones.py)
> *REFIT DAMAGED refits every worn drone, worst first, as far as credits stretch.*

**Size**: `81` lines

**Classes:**
- `class RefitDamagedDronesTest`
  - Method `.test_refits_only_worn_drones_and_charges_each()`
  - Method `.test_worst_first_when_credits_run_short()`
  - Method `.test_nothing_worn_or_nothing_affordable_changes_nothing()`
  - Method `.test_it_is_reachable_as_a_fleet_action()`
- `class RefitDamagedCliTest`
  - Method `.test_fleet_refit_damaged_refits_and_persists()`

**Functions:**
- `def _drone(i, integrity)`
- `def _engine(credits, *integrities)`

---

### [`tests/test_refit_filters.py`](tests/test_refit_filters.py)
> *REFIT upgrade list: slot filter chips keep the long catalogue navigable.*

**Size**: `42` lines

**Classes:**
- `class TestRefitSlotFilters`
  - Method `.setUpClass()`
  - Method `.test_filter_bar_lives_inside_the_upgrade_disclosure()`
  - Method `.test_chips_cover_all_affordable_and_every_slot()`
  - Method `.test_filtering_never_drops_the_equipped_state()`
  - Method `.test_chips_wrap_instead_of_clipping()`

---

### [`tests/test_refit_replaces.py`](tests/test_refit_replaces.py)
> *REFIT upgrade cards say which installed upgrade a purchase would replace.*

**Size**: `27` lines

**Classes:**
- `class TestRefitReplaces`
  - Method `.test_installed_name_is_looked_up_per_slot()`
  - Method `.test_card_renders_a_replaces_line()`
  - Method `.test_line_is_styled_and_meets_the_12px_floor()`

---

### [`tests/test_relief_fuel.py`](tests/test_relief_fuel.py)
> *A relief bag short of fuel cells harvests them from a surface site (ADR-455).*

**Size**: `154` lines

**Classes:**
- `class ReliefFuelTest`
  - Method `.test_a_landed_site_runs_the_fuel_operation_not_the_first_one()`
  - Method `.test_a_used_fuel_operation_is_skipped()`
  - Method `.test_an_unavailable_fuel_operation_is_skipped()`
  - Method `.test_a_held_fuel_cell_stops_the_harvest()`
  - Method `.test_nothing_harvests_before_the_campaign()`
  - Method `.test_a_banked_relief_target_stops_the_harvest()`
  - Method `.test_the_attempt_budget_stops_the_harvest()`
  - Method `.test_a_worked_operation_increments_the_attempt_budget()`
  - Method `.test_an_orbiting_ship_keeps_its_route()`
  - Method `.test_a_ship_away_from_a_site_keeps_its_route()`
  - Method `.test_a_ship_in_transit_does_not_land()`
- `class FullHoldSaleTest`
  - Method `._captain(cargo, quotes, relief, completed, free_volume)`
  - Method `.test_a_full_hold_sells_ore_not_the_relief_bag()`
  - Method `.test_the_sale_also_works_for_map_shaped_quotes()`
  - Method `.test_relief_ingredients_are_sellable_once_the_milestone_is_banked()`
  - Method `.test_a_hold_with_space_does_not_dump_cargo()`

**Functions:**
- `def _operations(fuel_used, fuel_available)`
- `def _captain(cargo, landed, relief, completed, attempts, operations, orbiting, orbiting_id, travel)`

---

### [`tests/test_relief_reconstruction.py`](tests/test_relief_reconstruction.py)
> *Rebuilds prefer relief supplies, then fall back to credits (ADR-425).*

**Size**: `104` lines

**Classes:**
- `class ReliefReconstructionTest`
  - Method `._captain(cargo, credits, docked, orbiting, attempted, stock_attempts, quotes)`
  - Method `.test_a_supplied_hold_rebuilds_with_relief()`
  - Method `.test_a_missing_bag_is_bought_at_a_dock_first()`
  - Method `.test_the_next_missing_bag_is_bought_in_turn()`
  - Method `.test_an_undocked_captain_takes_the_credit_rebuild()`
  - Method `.test_exhausted_stocking_falls_back_to_credits()`
  - Method `.test_no_stock_and_no_credits_stays_quiet()`
  - Method `.test_an_already_attempted_rebuild_stays_quiet()`
  - Method `.test_an_intact_system_has_no_target()`
  - Method `.test_the_stocking_limit_mirrors_the_engine_recipe()`

---

### [`tests/test_relief_travel.py`](tests/test_relief_travel.py)
> *The relief sweep travels to a devastated world instead of loitering (ADR-454).*

**Size**: `269` lines

**Classes:**
- `class ReliefStockTest`
  - Method `._captain(relief, docked, cargo, quotes, stock_attempts, completed)`
  - Method `.test_a_dock_restocks_the_first_missing_bag()`
  - Method `.test_stocking_runs_before_the_one_shot_rebuild_succeeds()`
  - Method `.test_a_partial_dock_sells_what_it_has()`
  - Method `.test_an_out_of_stock_dock_buys_nothing()`
  - Method `.test_a_stocked_hold_does_not_buy()`
  - Method `.test_an_undocked_ship_does_not_buy()`
  - Method `.test_the_banked_target_stops_the_stocking()`
  - Method `.test_the_purchase_budget_bounds_the_stocking()`
  - Method `.test_nothing_stocks_before_the_campaign()`
- `class ReliefTravelTest`
  - Method `.test_a_stocked_hold_jumps_toward_a_devastated_world()`
  - Method `.test_a_multi_hop_destination_takes_the_first_hop()`
  - Method `.test_the_nearest_destination_wins()`
  - Method `.test_an_empty_hold_still_travels_toward_a_devastated_world()`
  - Method `.test_the_travel_budget_bounds_the_search()`
  - Method `.test_a_banked_relief_target_stops_the_travel()`
  - Method `.test_a_docked_sold_out_market_waits_for_refresh()`
  - Method `.test_no_destination_means_no_travel()`
- `class NoThrashTest`
  - Method `.test_an_unstocked_hold_does_not_orbit_a_target_it_cannot_rebuild()`
  - Method `.test_a_needed_credit_rebuild_still_orbits()`
  - Method `.test_the_one_shot_gate_still_applies()`
  - Method `.test_a_dock_restocks_for_a_local_target_it_cannot_rebuild()`

**Functions:**
- `def _body(body_id, population, devastation, **extra)`
- `def _system(system_id, bodies, connections, **extra)`
- `def _captain(galaxy, current, orbiting, cargo, credits, rebuilt, relief, completed, attempts, jumps)`

---

### [`tests/test_repair_all_outposts.py`](tests/test_repair_all_outposts.py)
> *REPAIR ALL OUTPOSTS restores every damaged outpost, worst first, as far as credits stretch.*

**Size**: `63` lines

**Classes:**
- `class RepairAllOutpostsTest`
  - Method `.test_repairs_every_damaged_outpost_and_charges_the_sum()`
  - Method `.test_worst_damage_is_repaired_first_when_credits_run_short()`
  - Method `.test_nothing_damaged_or_nothing_affordable_changes_nothing()`
  - Method `.test_it_is_reachable_as_an_empire_action()`

**Functions:**
- `def _outpost(oid, integrity)`
- `def _engine(credits, *integrities)`

---

### [`tests/test_report_fixes.py`](tests/test_report_fixes.py)
> *Failing-first tests for fixes named in the 2026-11-29 subagent reports.*

**Size**: `148` lines

**Classes:**
- `class StoryFlagPreservationTest`
  - Method `.test_arrival_keeps_flags_and_ending_when_transmission_is_missing()`
- `class StoryAftermathTest`
  - Method `.test_acts_two_three_five_and_six_have_aftermath_transmissions()`
  - Method `.test_aftermath_names_the_commander_they_created()`
- `class HarbourEpilogueTest`
  - Method `.test_completed_chain_adds_the_first_harbour_stanza()`
  - Method `.test_status_epilogue_reads_the_persisted_chain()`
- `class ResearchTruthTest`
  - Method `.test_entangled_lattice_does_not_promise_shielding_it_cannot_deliver()`
- `class SilentRunningTest`
  - Method `.test_pirate_risk_accepts_the_reactor_encounter_multiplier()`
  - Method `.test_jump_passes_silent_running_to_pirate_risk()`
- `class ObjectiveHandoffTest`
  - Method `.test_objective_strip_offers_the_comms_choice_entry()`

---

### [`tests/test_research_pacts.py`](tests/test_research_pacts.py)
> *Research pacts: standing gate, war suspension and passive research bonus.*

**Size**: `86` lines

**Classes:**
- `class ResearchPactTest`
  - Method `.setUp()`
  - Method `._set_standing(faction_id, standing)`
  - Method `.test_pact_requires_standing_60_and_forms_once()`
  - Method `.test_war_blocks_and_suspends_the_pact()`
  - Method `.test_multiplier_scales_with_active_pacts()`
  - Method `.test_report_and_snapshot_expose_pacts()`
  - Method `.test_save_round_trip_keeps_pacts()`
  - Method `.test_legacy_payload_defaults_to_no_pacts()`

---

### [`tests/test_research_policy.py`](tests/test_research_policy.py)
> *The post-story captain keeps the research bench busy (ADR-432).*

**Size**: `93` lines

**Classes:**
- `class ResearchPolicyTest`
  - Method `.test_the_next_available_project_starts()`
  - Method `.test_the_first_available_project_wins()`
  - Method `.test_a_running_project_is_left_alone()`
  - Method `.test_a_queued_project_is_left_alone()`
  - Method `.test_nothing_starts_before_the_campaign()`
  - Method `.test_the_target_stops_the_policy()`
  - Method `.test_a_refused_project_is_not_retried()`
  - Method `.test_an_empty_catalog_starts_nothing()`
  - Method `.test_the_target_matches_the_codex_milestone()`

**Functions:**
- `def _captain(completed, active, queue, available, story, done)`

---

### [`tests/test_research_queue.py`](tests/test_research_queue.py)
> *Research queue: validation, ordering, auto-start and persistence.*

**Size**: `110` lines

**Classes:**
- `class ResearchQueueEngineTest`
  - Method `.setUp()`
  - Method `.test_queue_validates_and_orders_projects()`
  - Method `.test_cancel_removes_only_the_named_project()`
  - Method `.test_starting_a_queued_project_removes_it_from_the_queue()`
  - Method `.test_completion_starts_the_next_queued_project()`
  - Method `.test_blocked_queued_projects_are_kept_until_their_prerequisite_finishes()`
  - Method `.test_queue_persists_across_saves()`
  - Method `.test_legacy_research_defaults_to_empty_queue()`

---

### [`tests/test_review_fixes.py`](tests/test_review_fixes.py)
> *Fix batch from the four 2026-11-29 review subagents (graphics/UI/gameplay/fun).*

**Size**: `97` lines

**Classes:**
- `class GraphicsFixTest`
  - Method `.test_used_sites_keep_a_risk_hue_and_a_bright_completion_glyph()`
  - Method `.test_selected_site_tooltip_flips_below_top_row_markers()`
  - Method `.test_combat_lock_readout_comes_from_live_combat_state()`
- `class UiFixTest`
  - Method `.test_death_dialog_has_one_title_id_and_a_unique_visible_label()`
  - Method `.test_pointer_click_blurs_buttons_so_space_pause_keeps_working()`
- `class GameplayFixTest`
  - Method `.test_away_report_excludes_outpost_and_escort_crew_like_launch()`
- `class FunFixTest`
  - Method `.test_pirate_and_customs_actions_state_their_real_escape_odds()`

---

### [`tests/test_rng_checkpoint.py`](tests/test_rng_checkpoint.py)
> *A save resumes the same random stream instead of replaying earlier rolls (ADR-405).*

**Size**: `115` lines

**Classes:**
- `class RngLoadValidationTest`
  - Method `.test_malformed_rng_state_degrades_to_none()`
- `class RngCheckpointTest`
  - Method `.test_a_mutation_captures_the_live_rng_stream()`
  - Method `.test_the_save_round_trips_the_stream()`
  - Method `.test_a_loaded_engine_resumes_the_stream()`
  - Method `.test_a_legacy_save_without_the_field_seeds_a_fresh_stream()`
  - Method `.test_a_malformed_stream_falls_back_to_the_seed()`
  - Method `.test_a_saved_campaign_continues_like_the_uninterrupted_one()`

**Functions:**
- `def _strip_clock(value, key)`
- `def _drive(engine, actions)` - *A deterministic hop-and-scan tour that draws from the RNG.*

---

### [`tests/test_ruler_ticks_reserve_space.py`](tests/test_ruler_ticks_reserve_space.py)
> *Orbit-view names route around the AU ruler marks (ADR-287).*

**Size**: `23` lines

**Classes:**
- `class RulerTicksReserveSpaceTests`
  - Method `.test_each_tick_label_registers_its_box_before_names_are_placed()`

---

### [`tests/test_save_boot_warning.py`](tests/test_save_boot_warning.py)
> *A boot-time recovery must tell the player, not silently start a new game (ADR-579).*

**Size**: `100` lines

**Classes:**
- `class TestBootRecoveryWarning`
  - Method `.setUp()`
  - Method `._seed(slot_dir)`
  - Method `.test_a_corrupt_primary_without_backup_warns_at_boot()`
  - Method `.test_a_backup_recovery_warns_and_names_the_backup()`
  - Method `.test_a_missing_primary_recovery_is_not_called_corrupt()`
  - Method `.test_a_healthy_save_prints_no_warning()`
  - Method `.test_a_first_run_prints_no_warning()`

**Functions:**
- `def _run(save, *argv)`

---

### [`tests/test_save_slots_determinism.py`](tests/test_save_slots_determinism.py)
> *Independent save slots each keep their own deterministic stream (ADR-409).*

**Size**: `80` lines

**Classes:**
- `class SaveSlotDeterminismTest`
  - Method `.test_each_slot_resumes_its_own_stream_and_state()`
  - Method `.test_each_slot_listing_reports_its_own_save()`
  - Method `.test_loading_a_slot_does_not_touch_the_other_file()`

**Functions:**
- `def _drive(engine, actions, offset)` - *A deterministic hop-and-scan tour that advances ticks and draws randomness.*

---

### [`tests/test_scoop_auto_open.py`](tests/test_scoop_auto_open.py)
> *With a low tank and a scoop available, the target card opens its more-actions panel once so the scoop is visible.*

**Size**: `35` lines

**Classes:**
- `class TestScoopAutoOpen`
  - Method `.test_it_requires_a_low_tank_and_an_enabled_scoop()`
  - Method `.test_it_opens_once_per_target_through_the_normal_disclosure()`
  - Method `.test_the_marker_resets_when_the_need_ends_so_it_can_open_again()`
  - Method `.test_it_never_forces_the_panel_open_after_the_player_closed_it()`

**Functions:**
- `def _block()`

---

### [`tests/test_scoop_button.py`](tests/test_scoop_button.py)
> *The scoop button states its remaining taps, expected yield and reactor heat.*

**Size**: `27` lines

**Classes:**
- `class TestScoopButton`
  - Method `.test_label_shows_taps_left_out_of_the_reservoir()`
  - Method `.test_tooltip_states_yield_and_heat_and_the_recharge_wait()`
  - Method `.test_unavailable_states_keep_their_original_labels()`

---

### [`tests/test_sector_sweep.py`](tests/test_sector_sweep.py)
> *The post-story captain sweeps three systems for the sector milestone (ADR-436).*

**Size**: `131` lines

**Classes:**
- `class SectorSweepTest`
  - Method `.test_a_fully_scanned_system_jumps_to_the_next_connection()`
  - Method `.test_a_tried_connection_is_skipped()`
  - Method `.test_the_jump_marks_the_target_as_tried()`
  - Method `.test_the_completed_system_is_marked_tried()`
  - Method `.test_an_exhausted_system_is_abandoned_for_the_next_one()`
  - Method `.test_no_untried_connection_ends_the_sweep()`
  - Method `.test_an_isolated_system_ends_the_sweep()`
  - Method `.test_the_target_stops_the_sweep()`
  - Method `.test_the_jump_budget_bounds_a_refused_course()`
  - Method `.test_the_target_matches_the_codex_milestone()`

**Functions:**
- `def _captain(bodies, connections, orbiting, surveyed, completed, done, scans, tried, jumps)`

---

### [`tests/test_sell_all_profitable.py`](tests/test_sell_all_profitable.py)
> *SELL ALL PROFITABLE sells every held commodity that beats its cost basis and keeps the rest.*

**Size**: `52` lines

**Classes:**
- `class SellAllProfitableTest`
  - Method `.test_sells_the_profitable_row_and_keeps_the_one_that_would_lose()`
  - Method `.test_nothing_profitable_changes_nothing()`
  - Method `.test_undocked_ship_is_refused()`
  - Method `.test_it_is_reachable_as_a_logistics_action()`

**Functions:**
- `def _engine(cost_basis)`

---

### [`tests/test_sell_price_net.py`](tests/test_sell_price_net.py)
> *The Commerce quote reports what a sale actually pays (ADR-282, ADR-464).*

**Size**: `119` lines

**Classes:**
- `class SellPriceNetTests`
  - Method `.test_net_price_matches_a_one_unit_sale_for_every_commodity()`
  - Method `.test_cli_market_prints_the_net_price()`
- `class TradeMarginCapTests` - *A maxed margin and a corporate specialty cannot stack past the cap (ADR-464).*
  - Method `.test_the_fixture_really_exceeds_the_cap()`
  - Method `.test_the_snapshot_net_price_is_capped()`
  - Method `.test_a_capped_sale_pays_the_displayed_net()`
  - Method `.test_a_depot_sale_obeys_the_cap()`

**Functions:**
- `def _docked_engine(cargo)`
- `def _maxed_specialty_engine()` - *A maxed Trade skill at the dominant corporation's specialty commodity.*

---

### [`tests/test_server.py`](tests/test_server.py)
> *Unit and integration tests for embedded HTTP server REST endpoints.*

**Size**: `1123` lines

**Classes:**
- `class TestServer`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, body)`
  - Method `._post_raw(path, payload, content_type)`
  - Method `.test_get_static_index()`
  - Method `.test_get_api_state()`
  - Method `.test_get_api_galaxy()`
  - Method `.test_reactor_map_and_shipmod_endpoints()`
  - Method `.test_new_game_applies_commander_profile()`
  - Method `.test_new_game_rejects_over_budget_commander_profile()`
  - Method `.test_load_is_allowed_while_a_decision_is_pending()`
  - Method `.test_loading_a_double_corrupt_slot_says_corrupt()`
  - Method `.test_invalid_save_slot_returns_400()`
  - Method `.test_character_research_fleet_diplomacy_endpoints()`
  - Method `.test_crew_weapon_and_message_tree_endpoints()`
  - Method `.test_post_power()`
  - Method `.test_post_travel_preview()`
  - Method `.test_post_orbit_and_scan()`
  - Method `.test_post_drone_and_upgrade_endpoints()`
  - Method `.test_contracts_and_relics_endpoints()`
  - Method `.test_malformed_json_is_rejected()`
  - Method `.test_non_object_json_is_rejected()`
  - Method `.test_wrong_field_type_is_rejected()`
  - Method `.test_negative_repair_and_refuel_are_rejected()`
  - Method `.test_trade_rejects_non_boolean_is_buy()`
  - Method `.test_step_rejects_negative_and_non_finite_delta()`
  - Method `.test_travel_point_rejects_non_finite_with_400()`
  - Method `.test_block_gates_have_no_dead_time_literal()`
  - Method `.test_scan_response_exposes_relic_and_near_miss()`
  - Method `.test_reset_is_deterministic_for_a_seed()`
  - Method `.test_a_save_load_cycle_restores_the_live_state_and_rng()`
  - Method `.test_an_autosave_follows_the_loaded_slot()`
  - Method `._post_with_headers(path, body, headers)`
  - Method `.test_a_tick_request_beyond_the_cap_is_refused_without_advancing()`
  - Method `.test_a_normal_tick_request_still_advances()`
  - Method `.test_a_cached_catalog_request_omits_the_static_keys()`
  - Method `.test_concurrent_requests_never_return_server_errors()`
  - Method `.test_get_api_shipyard_excludes_current_chassis()`
  - Method `.test_post_inventory_buy_rejects_non_numeric_quantity()`
  - Method `.test_frontier_endpoints()`
  - Method `.test_landing_and_depot_endpoints()`
  - Method `.test_reconstruct_endpoint_restores_a_devastated_world()`
  - Method `.test_fleet_sell_endpoint_converts_a_prize_to_credits()`
  - Method `.test_research_pact_endpoint_forms_a_pact()`
  - Method `.test_non_aggression_pact_endpoint_forms_a_timed_pact()`
  - Method `.test_trade_pact_endpoint_forms_a_pact()`
  - Method `.test_fleet_captain_endpoint_assigns_and_recalls()`
  - Method `.test_fleet_role_endpoint_sets_squadron_role()`
  - Method `.test_fleet_train_endpoint_buys_experience()`
  - Method `.test_combat_stance_endpoint_updates_the_fleet_report()`
  - Method `.test_captain_gambit_endpoint_spends_a_local_captain()`
  - Method `.test_outpost_supply_link_endpoint_links_and_unlinks()`
  - Method `.test_megastructure_restore_endpoint_restores_the_body()`
  - Method `.test_quantum_automation_endpoints_configure_and_report()`
  - Method `.test_trade_automation_endpoints_configure_and_report()`
  - Method `.test_research_queue_endpoints_queue_and_cancel()`
  - Method `.test_outpost_repair_endpoint_restores_integrity()`
  - Method `.test_outpost_specialize_endpoint_sets_a_focus()`
  - Method `.test_outpost_crew_endpoint_assigns_and_recalls()`
  - Method `.test_outpost_module_endpoint_installs_a_stack()`
  - Method `.test_save_load_delete_endpoints()`
  - Method `.test_multiple_save_slots_endpoints_and_listing()`
  - Method `.test_codex_claim_endpoint()`
  - Method `.test_codex_claim_all_flag_batches_ready_milestones()`
  - Method `.test_customs_resolve_endpoint()`
  - Method `.test_overhaul_endpoint()`
  - Method `.test_relic_fuse_endpoint()`

---

### [`tests/test_server_bind_retry.py`](tests/test_server_bind_retry.py)
> *An ephemeral bind survives a transient Windows socket refusal (ADR-487).*

**Size**: `66` lines

**Classes:**
- `class _FlakyBindSocket` - *A listening socket whose bind refuses the first ``failures`` attempts.*
  - Method `.bind(address)`
- `class BindRetryTest`
  - Method `._server(address)`
  - Method `.setUp()`
  - Method `.test_an_ephemeral_bind_retries_a_socket_refusal()`
  - Method `.test_a_fixed_port_is_not_retried()`
  - Method `.test_a_persistent_refusal_still_raises()`

---

### [`tests/test_settings_above_menu.py`](tests/test_settings_above_menu.py)
> *Settings opens above the main menu that launches it (ADR-284).*

**Size**: `34` lines

**Classes:**
- `class SettingsAboveMenuTests`
  - Method `.test_settings_overlay_outranks_the_main_menu()`

**Functions:**
- `def _last_z(css, selector)`

---

### [`tests/test_settings_controls.py`](tests/test_settings_controls.py)
> *Settings overlay controls: real checkmarks and themed sliders instead of browser defaults.*

**Size**: `114` lines

**Classes:**
- `class TestSettingsControls`
  - Method `.test_range_inputs_drop_native_appearance_so_the_theme_applies()`
  - Method `.test_checked_box_draws_a_checkmark_not_crossed_diagonals()`
  - Method `.test_keyboard_focus_is_visible_on_both_controls()`
- `class TestSettingsCadetRecovery` - *The academy can be replayed from Settings, where the lock cannot hide it (ADR-558).*
  - Method `._gameplay()`
  - Method `.test_the_recovery_button_sits_in_the_gameplay_group()`
  - Method `.test_the_button_is_wired_to_the_existing_reset_handler()`
  - Method `.test_the_story_row_is_kept()`
- `class TestSettingsGuide` - *A plain-language glossary for the terms the cockpit uses (ADR-474).*
  - Method `._guide()`
  - Method `.test_the_guide_is_reachable_from_the_settings_nav()`
  - Method `.test_every_core_term_is_defined()`
  - Method `.test_one_orbit_label_is_used_across_the_cockpit()`
  - Method `.test_the_guide_explains_the_orbit_button_and_reward_timing()`
  - Method `.test_the_guide_states_the_engine_rules_it_describes()`
  - Method `.test_the_guide_does_not_spoil_a_choice_outcome()`

**Functions:**
- `def _last_rule(selector)`

---

### [`tests/test_ship_schematic_clear.py`](tests/test_ship_schematic_clear.py)
> *The ship schematic's caption stays clear of the module chips (ADR-278).*

**Size**: `28` lines

**Classes:**
- `class ShipSchematicClearTests`
  - Method `.test_caption_is_a_short_corner_tag()`

---

### [`tests/test_ship_wear.py`](tests/test_ship_wear.py)
> *Tests for ship wear and drydock repair mechanics.*

**Size**: `67` lines

**Classes:**
- `class TestShipWear`
  - Method `.setUp()`
  - Method `.test_wear_starts_at_zero()`
  - Method `.test_jump_increases_wear()`
  - Method `.test_wear_caps_at_100()`
  - Method `.test_wear_reduces_passive_efficiency()`
  - Method `.test_repair_reduces_wear_at_station()`
  - Method `.test_wear_persists_roundtrip()`

---

### [`tests/test_signal_chain.py`](tests/test_signal_chain.py)
> *A persistent three-fragment Precursor signal chain rewards deep investigation.*

**Size**: `235` lines

**Classes:**
- `class SignalChainTest`
  - Method `.setUp()`
  - Method `.test_fresh_state_has_an_empty_three_slot_chain()`
  - Method `.test_investigative_choice_collects_one_fragment_and_writes_its_transcript()`
  - Method `.test_a_repeat_resolution_does_not_collect_the_same_fragment_twice()`
  - Method `.test_completing_all_three_fragments_pays_once_and_marks_complete()`
  - Method `.test_safe_choice_and_failed_check_do_not_advance_the_chain()`
  - Method `.test_chain_survives_a_save_round_trip_and_a_legacy_save()`
  - Method `.test_unknown_fragment_ids_cannot_inflate_a_saved_chain()`
  - Method `.test_snapshot_and_encounter_card_expose_chain_progress()`
  - Method `.test_every_fragment_points_at_a_real_catalog_choice()`
  - Method `.test_the_encounter_card_carries_the_chain_detail()`
  - Method `.test_cli_chain_reports_progress()`
- `class ChainCockpitTest` - *The cockpit must render the report it already receives in every poll.*
  - Method `.setUpClass()`
  - Method `.test_the_story_panel_has_a_stable_signal_chain_hook()`
  - Method `.test_render_story_consumes_the_snapshot_report()`
- `class ChainDocsTest`
  - Method `.test_the_readme_promises_the_chain_the_engine_implements()`
- `class ChainApiTest`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `.test_chain_endpoint_returns_the_report()`

**Functions:**
- `def _activate(engine, anomaly_id)`

---

### [`tests/test_sim_mechanics.py`](tests/test_sim_mechanics.py)
> *Unit and integration tests for the living crew, volume-aware market, and cash-flow mechanics.*

**Size**: `402` lines

**Classes:**
- `class TestCrewMoraleCore`
  - Method `.test_morale_event_clamps_and_logs()`
  - Method `.test_inactive_members_do_not_drift()`
  - Method `.test_unpaid_crew_can_resign_deterministically()`
  - Method `.test_paid_crew_never_resigns()`
  - Method `.test_critical_morale_warning_is_logged()`
  - Method `.test_shore_leave_restore_math()`
- `class TestEngineMoraleEvents`
  - Method `.setUp()`
  - Method `.tearDown()`
  - Method `._crew_morale()`
  - Method `.test_story_choice_celebration_raises_morale()`
  - Method `.test_hostile_arrival_lowers_morale()`
  - Method `.test_void_storm_lowers_morale()`
- `class TestShoreLeave`
  - Method `.setUp()`
  - Method `.tearDown()`
  - Method `.test_shore_leave_requires_docking()`
  - Method `.test_shore_leave_restores_morale_for_credits()`
  - Method `.test_shore_leave_rejects_peak_morale()`
  - Method `.test_shore_leave_rejects_insufficient_credits()`
  - Method `.test_cli_crew_shore_command()`
  - Method `.test_cli_main_crew_shore()`
- `class TestVolumeAwareMarket`
  - Method `.setUp()`
  - Method `.tearDown()`
  - Method `._stock(commodity_id)`
  - Method `.test_single_unit_keeps_flat_price()`
  - Method `.test_bulk_buy_pays_market_impact()`
  - Method `.test_bulk_sell_earns_diminishing_returns()`
  - Method `.test_buy_rejected_when_impact_exceeds_credits()`
  - Method `.test_arbitrage_guard_still_blocks_same_station_round_trip()`
- `class TestCashFlowTelemetry`
  - Method `.setUp()`
  - Method `.tearDown()`
  - Method `.test_cash_flow_fields_and_math()`
  - Method `.test_scout_drone_counts_as_passive_income()`
  - Method `.test_snapshot_and_crew_report_expose_cash_flow()`
  - Method `.test_cli_status_prints_cash_flow()`
- `class TestServerCrewShoreEndpoint`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `._post(path, body)`
  - Method `.test_post_crew_shore()`

**Functions:**
- `def _member(member_id, morale, status, wage)`

---

### [`tests/test_skill_allocation_ui.py`](tests/test_skill_allocation_ui.py)
> *Character Creation step 2: the +/- buttons are wired, re-enable every row, are named, and show the origin bonus.*

**Size**: `55` lines

**Classes:**
- `class TestSkillAllocationUi`
  - Method `.test_a_single_delegated_listener_drives_every_plus_and_minus_button()`
  - Method `.test_buttons_carry_their_skill_and_direction_and_an_accessible_name()`
  - Method `.test_a_change_re_renders_every_row_so_freed_points_re_enable_all_plus_buttons()`
  - Method `.test_the_selected_origin_bonus_is_shown_on_the_skills_it_boosts()`
  - Method `.test_unspent_points_are_called_out_as_lost()`
  - Method `.test_changing_the_origin_refreshes_the_bonus_tags()`

**Functions:**
- `def _setup()`
- `def _render()`

---

### [`tests/test_smuggling_security.py`](tests/test_smuggling_security.py)
> *Unit tests for contraband smuggling, security scans, and customs interdiction.*

**Size**: `185` lines

**Classes:**
- `class TestSmugglingSecurity`
  - Method `.setUp()`
  - Method `.test_contraband_classification()`
  - Method `.test_get_contraband_in_cargo()`
  - Method `.test_customs_scan_risk_clean_or_low_security()`
  - Method `.test_customs_scan_risk_with_contraband_and_evasion()`
  - Method `.test_stealth_upgrade_values_not_keys()`
  - Method `.test_generate_customs_encounter()`
  - Method `.test_resolve_customs_bribe()`
  - Method `.test_resolve_customs_jettison()`
  - Method `.test_resolve_customs_confiscate()`
  - Method `.test_resolve_customs_flee()`

---

### [`tests/test_snapshot_catalogs.py`](tests/test_snapshot_catalogs.py)
> *Static catalogs: built once, served by /api/catalogs, and left out of polls that cache them.*

**Size**: `105` lines

**Classes:**
- `class TestStaticCatalogs`
  - Method `.test_catalogs_cover_exactly_the_static_keys()`
  - Method `.test_catalogs_are_built_once()`
  - Method `.test_full_snapshot_still_carries_every_catalog()`
  - Method `.test_item_catalog_exposes_the_consumable_shop()`
  - Method `.test_lite_snapshot_omits_catalogs_and_keeps_live_state()`
  - Method `.test_snapshot_mutation_does_not_poison_cache()`
- `class TestCatalogEndpoints`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._request(method, path, body, cached)`
  - Method `.test_catalog_endpoint_serves_every_static_key()`
  - Method `.test_catalog_endpoint_ignores_the_cache_header()`
  - Method `.test_state_poll_is_full_by_default_and_lite_when_cached()`
  - Method `.test_action_responses_honour_the_cache_header()`

---

### [`tests/test_squadron_policy.py`](tests/test_squadron_policy.py)
> *The post-story captain builds and staffs a squadron (ADR-435).*

**Size**: `213` lines

**Classes:**
- `class SquadronPolicyTest`
  - Method `.test_an_unstaffed_escort_gets_a_captain_first()`
  - Method `.test_a_second_escort_is_commissioned_once_every_hull_is_staffed()`
  - Method `.test_nothing_runs_before_the_campaign()`
  - Method `.test_nothing_is_bought_away_from_a_dock()`
  - Method `.test_the_credit_reserve_blocks_a_purchase()`
  - Method `.test_both_targets_stop_the_policy()`
  - Method `.test_a_refused_pair_falls_through_to_the_next_crew()`
  - Method `.test_a_stationed_or_injured_member_is_not_a_captain()`
  - Method `.test_a_destroyed_hull_is_not_staffed()`
  - Method `.test_the_last_commission_proceeds_without_free_crew_once_the_corps_is_banked()`
  - Method `.test_a_dead_hull_releases_its_officer_when_no_crew_is_free()`
  - Method `.test_a_released_hull_is_not_dismissed_twice()`
  - Method `.test_an_officer_is_recruited_when_no_crew_is_free()`
  - Method `.test_an_unaffordable_recruit_stays_quiet()`
  - Method `.test_the_targets_match_the_codex_milestones()`

**Functions:**
- `def _captain(commissions, assigned, ships, crew, credits, docked, story, done, roles)`
- `def _ship(ship_id, hull, captain_id)`
- `def _crew(member_id, role, station)`

---

### [`tests/test_state_machines.py`](tests/test_state_machines.py)
> *Canonical state-machine registry, inspector, gate and surface tests.*

**Size**: `486` lines

**Classes:**
- `class TestVocabularyMembership`
  - Method `.test_inspected_states_are_declared_in_the_registry()`
- `class TestDeployVectorTransition`
  - Method `.test_vector_deployment_has_its_own_event()`
- `class TestZeroTickEngineSurface`
  - Method `.test_step_time_zero_keeps_world_population()`
- `class TestRegistryContract`
  - Method `.test_machines_are_unique_and_well_formed()`
  - Method `.test_surface_gates_match_the_wired_layers()`
  - Method `.test_catalog_serializes_every_machine()`
- `class TestInspector`
  - Method `.test_default_state_is_onboarding()`
  - Method `.test_combat_blocks_flight_and_exposes_boarding()`
  - Method `.test_anomaly_blocks_flight_and_has_priority()`
  - Method `.test_decision_blocks_time_and_outranks_combat()`
  - Method `.test_pirate_blocks_time_and_flight()`
  - Method `.test_travel_and_void_states()`
  - Method `.test_reactor_thresholds()`
  - Method `.test_research_states()`
  - Method `.test_secondary_lifecycles_are_inspected()`
  - Method `.test_snapshot_carries_the_situation()`
- `class TestActionGate` - *The engine's flight gate covers every blocking machine.*
  - Method `._assert_locked(result, needle)`
  - Method `.test_combat_blocks_orbit_travel_point_and_landing()`
  - Method `.test_anomaly_blocks_orbit_travel_and_landing()`
  - Method `.test_customs_still_blocks_flight()`
  - Method `.test_void_dive_respects_the_remaining_blockers()`
  - Method `.test_combat_actions_stay_available()`
- `class TestResearchTransitionMessage`
  - Method `.test_switching_reports_discarded_points()`
- `class TestStateMachineSurfaces`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `._get(path)`
  - Method `.test_rest_endpoint_lists_registry_and_current_state()`
  - Method `.test_state_snapshot_carries_the_compact_situation()`
  - Method `.test_cli_prints_json_and_stays_available_when_blocked()`

**Functions:**
- `def _engine()`
- `def _combat(hull, shield)`
- `def _anomaly()`
- `def _pirate()`
- `def _customs()`
- `def _decision()`

---

### [`tests/test_status_card.py`](tests/test_status_card.py)
> *The status dossier border must be straight for every commander and ship (ADR-578).*

**Size**: `104` lines

**Classes:**
- `class TestStatusCardAlignment`
  - Method `.test_every_rule_shares_one_width()`
  - Method `.test_every_row_matches_the_rule_width()`
  - Method `.test_long_identity_still_fits()`
  - Method `.test_maximum_wear_does_not_break_the_box()`
  - Method `.test_the_default_identity_is_not_truncated()`
  - Method `.test_the_row_helper_truncates_with_an_ellipsis()`
  - Method `.test_styled_rows_measure_by_visible_text()`

**Functions:**
- `def _render(engine)`
- `def _engine(**ship_fields)`
- `def _geometry(lines)`

---

### [`tests/test_stellar_depth_ui.py`](tests/test_stellar_depth_ui.py)
> *Unit tests for Stellar Depth, Officer Station Assignments, and Distress Beacons.*

**Size**: `253` lines

**Classes:**
- `class StellarDepthAndOfficerTest`
  - Method `.setUp()`
  - Method `.test_crew_member_station_property_and_serialization()`
  - Method `.test_assign_crew_station_lifecycle()`
  - Method `.test_station_department_synergy_multipliers()`
  - Method `.test_distress_beacon_and_precursor_crypt_in_catalog()`
  - Method `.test_celestial_and_particle_js_enhancements()`
  - Method `.test_point_defense_cannon_countermeasure()`
  - Method `.test_combat_reactor_vent_heat()`
  - Method `.test_cockpit_advanced_telemetry_and_oscilloscope()`
  - Method `.test_radar_hit_test_scale_alignment()`
  - Method `.test_open_space_travel_parity_and_ticker_resilience()`

---

### [`tests/test_storage.py`](tests/test_storage.py)
> *Unit tests for atomic persistence, crash safety, and shadow backup recovery.*

**Size**: `270` lines

**Classes:**
- `class TestSlotHardening`
  - Method `.test_reserved_checkpoint_slot_is_case_insensitive()`
  - Method `.test_list_saves_survives_malformed_numeric_fields()`
- `class TestStorage`
  - Method `.setUp()`
  - Method `.test_save_and_load()`
  - Method `.test_dock_purchase_cost_basis_round_trips()`
  - Method `.test_corrupt_file_quarantine_and_backup_recovery()`
  - Method `.test_a_clean_load_reports_the_primary_source()`
  - Method `.test_a_backup_recovery_is_reported_and_quarantined()`
  - Method `.test_a_recovered_load_is_reported_in_the_cli()`
  - Method `.test_an_unreadable_slot_stays_listed_as_corrupt()`
  - Method `.test_a_backup_served_slot_is_marked_backup()`
  - Method `.test_a_healthy_slot_is_marked_ok()`
  - Method `.test_the_cli_marks_an_unreadable_slot()`
  - Method `.test_a_load_of_a_double_corrupt_slot_says_corrupt_not_missing()`
  - Method `.test_failed_atomic_replace_raises_and_preserves_previous_save()`
  - Method `.test_schema_invalid_primary_falls_back_to_backup()`
  - Method `.test_invalid_utf8_does_not_crash_loading()`
  - Method `.test_multiple_save_slots_persist_list_and_delete_independently()`
  - Method `.test_invalid_save_slot_name_raises_value_error()`
  - Method `.test_orphan_bak_slot_is_listed()`

---

### [`tests/test_story.py`](tests/test_story.py)
> *Unit and integration tests for Cadet Flight Academy and The Precursor Cipher story campaign.*

**Size**: `1183` lines

**Classes:**
- `class TestStoryAndTutorial`
  - Method `.setUp()`
  - Method `.tearDown()`
  - Method `.test_tutorial_initial_state()`
  - Method `.test_tutorial_progressive_milestones()`
  - Method `.test_transit_arrival_advances_orbit_milestone()` - *Timed transit is an orbit action and must advance the academy once.*
  - Method `.test_tutorial_hints_name_live_cockpit_controls()`
  - Method `.test_reactor_mode_preset_advances_power_milestone()`
  - Method `.test_tutorial_guide_autopilot_and_progression()` - *guide_tutorial() points to the active step and auto-docks at stations when needed.*
  - Method `.test_the_scan_guide_autopilots_to_the_nearest_unscanned_body()` - *step_scan autopilots to the nearest unscanned body, not the first row (ADR-293).*
  - Method `.test_tutorial_skip_and_reset()`
  - Method `.test_story_initialization_and_first_chapter()`
  - Method `.test_story_arrival_transmissions()`
  - Method `.test_story_choices_and_factions()`
  - Method `.test_story_serialization_roundtrip()`
  - Method `.test_story_target_system_enforcement_and_full_campaign()`
  - Method `.test_relic_passive_multipliers_integration()`
  - Method `.test_the_act_one_broadcast_greets_the_chosen_commander()`
  - Method `.test_a_created_commander_is_greeted_by_name_in_the_snapshot()`
  - Method `.test_graduation_uses_the_commander_name()`
  - Method `.test_a_resolved_choice_is_summarised_as_a_recap()`
  - Method `.test_the_cli_prints_the_last_decision_after_a_resolved_act()`
  - Method `.test_an_unresolved_choice_does_not_preview_its_outcome()`
  - Method `.test_cli_tutorial_and_story_commands()`
  - Method `.test_cli_main_entrypoint()`
- `class TestServerStoryAndTutorial`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `._get(path)`
  - Method `._post(path, body)`
  - Method `.test_server_tutorial_endpoints()`
  - Method `.test_server_story_endpoints()`
- `class TestStoryBranchingMechanics` - *Requirement-gated choices, persistent flags, endings, and legacy-save migration.*
  - Method `.setUp()`
  - Method `.tearDown()`
  - Method `._travel_to(destination)`
  - Method `.test_story_status_reports_objectives_and_locks()`
  - Method `.test_story_status_route_publishes_the_whole_real_course()`
  - Method `.test_act_iv_requires_black_hole_orbit()`
  - Method `.test_locked_choices_report_branch_resolvable_reasons()`
  - Method `.test_persistent_flags_drive_distinct_endings()`
  - Method `._charter_ending(choice_id)`
  - Method `.test_the_charter_choice_changes_the_finale_epilogue()`
  - Method `.test_the_cli_ending_label_matches_the_variant()`
  - Method `.test_follow_up_transmissions_persist()`
  - Method `.test_campaign_ends_in_charter_finale()`
  - Method `._engine_at_finale(reputation)`
  - Method `.test_charter_finale_coalition_path_needs_standing()`
  - Method `.test_charter_finale_free_path_stays_open()`
  - Method `.test_completed_five_act_save_reopens_at_finale()`
  - Method `.test_resolve_story_ending_variants()`
  - Method `.test_chapter_flag_gating_skips_ineligible_chapters()`
  - Method `.test_migrate_story_state_variants()`
  - Method `.test_engine_load_state_migrates_legacy_campaign()`
  - Method `.test_serialization_roundtrip_preserves_flags_and_ending()`
  - Method `.test_migrate_empty_chapters_rebuilds_campaign()`
- `class CampaignDocumentationTest`
  - Method `.test_readme_advertises_the_implemented_act_count()`
  - Method `.test_the_cockpit_doc_matches_the_act_count_too()`
- `class CampaignPlaythroughEndingsTest` - *Every ending must be reachable through its real gates, not just by setting flags.*
  - Method `._route(engine, target)`
  - Method `._play(preferred)`
  - Method `.test_the_title_path_reaches_the_first_voidfarer_ending()`
  - Method `.test_the_leak_and_sale_path_reaches_the_shadow_broker_ending()`
  - Method `.test_the_quiet_archive_path_reaches_the_sentinel_ending()`

---

### [`tests/test_story_objective_names.py`](tests/test_story_objective_names.py)
> *Story objectives name systems the way the galaxy map does (ADR-277).*

**Size**: `23` lines

**Classes:**
- `class StoryObjectiveNamesTests`
  - Method `.test_travel_objective_uses_display_names()`

---

### [`tests/test_story_payoffs.py`](tests/test_story_payoffs.py)
> *Story payoffs: a bridge voice after each decision and a named ending reply (ADR-561).*

**Size**: `155` lines

**Classes:**
- `class TestBridgeVoice`
  - Method `.test_a_named_crew_member_reacts_to_the_decision()`
  - Method `.test_an_empty_crew_keeps_the_log_clean()`
  - Method `.test_the_voice_uses_the_first_sentence_of_the_outcome()`
  - Method `.test_story_decisions_survive_trade_spam()`
  - Method `.test_the_voice_is_deterministic_across_two_runs()`
- `class TestEndingReply`
  - Method `.test_every_ending_has_a_reply_stanza()`
  - Method `.test_the_reply_addresses_the_commander_by_name()`
  - Method `.test_the_default_commander_keeps_the_reply_readable()`
  - Method `.test_the_engine_passes_the_saved_name_into_the_finale()`

**Functions:**
- `def _engine()`
- `def _crew(member_id, name, role, morale)`

---

### [`tests/test_surface_ops.py`](tests/test_surface_ops.py)
> *Unified surface report/action, REST and CLI tests.*

**Size**: `177` lines

**Classes:**
- `class TestSurfaceReport`
  - Method `.test_report_has_every_section()`
  - Method `.test_body_and_operations()`
  - Method `.test_summary_and_snapshot()`
- `class TestSurfaceActions`
  - Method `.test_land_and_run_operation()`
  - Method `.test_reconstruct_devastated_world()`
  - Method `.test_invalid_action_is_rejected()`
- `class TestSurfaceSurfaces`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `._get(path)`
  - Method `._post(path, payload)`
  - Method `.test_get_endpoint_returns_report()`
  - Method `.test_action_endpoint_lands()`
  - Method `.test_cli_sections()`

**Functions:**
- `def _base(orbiting)`

---

### [`tests/test_surface_plurals.py`](tests/test_surface_plurals.py)
**Size**: `40` lines

**Classes:**
- `class SurfacePluralAliasTest`
  - Method `.test_plural_category_words_work()`
  - Method `.test_an_unknown_word_still_refuses()`

---

### [`tests/test_survey_revisit.py`](tests/test_survey_revisit.py)
> *A survey sweep revisits unfinished neighbours instead of quitting (ADR-456).*

**Size**: `118` lines

**Classes:**
- `class SurveyRevisitTest`
  - Method `._captains(**kwargs)`
  - Method `.test_a_fresh_lane_is_still_preferred()`
  - Method `.test_an_exhausted_lane_revisits_the_most_unscanned_neighbour()`
  - Method `.test_a_revisit_increments_the_bounded_counter()`
  - Method `.test_the_revisit_budget_stops_the_sweep()`
  - Method `.test_a_fully_scanned_neighbour_is_not_revisited()`
  - Method `.test_the_jump_budget_still_bounds_the_sweep()`
  - Method `.test_the_survey_target_still_stops_the_sweep()`
  - Method `.test_a_landed_ship_does_not_burn_the_scan_budget()`
  - Method `.test_a_ship_in_transit_does_not_burn_the_scan_budget()`
  - Method `.test_a_stale_revisit_is_replaced_by_fresh_scan_state()`

**Functions:**
- `def _system(system_id, bodies, connections)`
- `def _captain(current, galaxy, tried, jumps, revisits, surveyed)`

---

### [`tests/test_survey_sweep.py`](tests/test_survey_sweep.py)
> *The post-story captain finishes one full system survey (ADR-427).*

**Size**: `69` lines

**Classes:**
- `class SurveySweepTest`
  - Method `.test_an_unscanned_body_is_orbited_first()`
  - Method `.test_an_orbited_unscanned_body_is_scanned()`
  - Method `.test_a_fully_scanned_system_marks_the_survey_done()`
  - Method `.test_the_sweep_runs_once()`
  - Method `.test_the_sweep_is_capped()`
  - Method `.test_nothing_surveys_before_the_campaign()`
  - Method `.test_the_sweep_counts_each_step()`

**Functions:**
- `def _captain(bodies, orbiting, completed, done, scans)`

---

### [`tests/test_swarm2_fixes.py`](tests/test_swarm2_fixes.py)
> *Second-swarm fixes: real odds, fair scientific salvage, megastructure payoff.*

**Size**: `93` lines

**Classes:**
- `class OddsExposureTest`
  - Method `.test_payout_odds_are_a_static_catalog_and_a_cli_command()`
- `class SalvageFairnessTest`
  - Method `.test_failed_scientific_salvage_returns_telemetry_and_counts_attempts()`
- `class MegastructurePayoffTest`
  - Method `.test_progress_is_derived_and_zero_at_a_fresh_start()`
  - Method `.test_all_restored_adds_only_a_cosmetic_epilogue_stanza()`
  - Method `.test_status_epilogue_passes_the_derived_flag()`

---

### [`tests/test_swarm_fixes.py`](tests/test_swarm_fixes.py)
> *Failing-first tests for the ten-agent swarm report's low-risk fixes.*

**Size**: `66` lines

**Classes:**
- `class DroneYieldModTest`
  - Method `.test_fleet_control_nexus_pays_its_promised_twenty_percent()`
- `class FittingTruthTest`
  - Method `.test_occupied_slots_are_not_advertised_as_installable()`
- `class StreakTruthTest`
  - Method `.test_streak_help_names_only_the_rewards_it_multiplies()`

**Functions:**
- `def _drone_ship(engine, ship_mods)`

---

### [`tests/test_system_target_hotkeys.py`](tests/test_system_target_hotkeys.py)
> *On the galaxy map, comma and period cycle the star systems linked to the current one.*

**Size**: `32` lines

**Classes:**
- `class TestSystemTargetHotkeys`
  - Method `.test_the_cycler_hands_the_galaxy_view_to_a_system_cycler()`
  - Method `.test_only_linked_systems_are_cycled_nearest_first_and_wrap()`
  - Method `.test_the_controls_reference_documents_the_galaxy_behaviour()`

---

### [`tests/test_tab_rail_state.py`](tests/test_tab_rail_state.py)
> *The terminal tab rail exposes its active tab to assistive technology, not only through a CSS class.*

**Size**: `24` lines

**Classes:**
- `class TestTabRailState`
  - Method `.test_switching_tabs_sets_aria_current_on_the_active_button()`
  - Method `.test_collapsing_the_drawer_clears_the_current_marker()`

---

### [`tests/test_target_action_hotkeys.py`](tests/test_target_action_hotkeys.py)
> *J and O press the target card's own jump and transit buttons, so every guard still applies.*

**Size**: `36` lines

**Classes:**
- `class TestTargetActionHotkeys`
  - Method `.test_hotkeys_route_through_one_helper()`
  - Method `.test_the_helper_never_bypasses_a_disabled_or_hidden_button()`
  - Method `.test_refusals_are_explained_not_silent()`
  - Method `.test_the_controls_reference_lists_both_keys()`

---

### [`tests/test_tick_limits.py`](tests/test_tick_limits.py)
> *Uncontrolled tick counts cannot crash the clock (ADR-421).*

**Size**: `65` lines

**Classes:**
- `class DateClampTest`
  - Method `.test_a_huge_elapsed_day_count_renders_a_valid_date()`
  - Method `.test_an_infinite_elapsed_day_count_renders_the_ceiling()`
  - Method `.test_a_nan_elapsed_day_count_renders_the_start()`
  - Method `.test_a_negative_elapsed_day_count_renders_the_start()`
  - Method `.test_an_ordinary_day_count_is_unchanged()`
- `class TickCapTest`
  - Method `.test_a_step_beyond_the_cap_is_refused()`
  - Method `.test_a_step_at_the_cap_is_allowed()`
  - Method `.test_a_billion_ticks_no_longer_raises()`
  - Method `.test_a_normal_step_still_advances()`

---

### [`tests/test_time_and_ticks.py`](tests/test_time_and_ticks.py)
> *Comprehensive automated test suite for Time, Ticks, and Temporal Controls in VoidFarer.*

**Size**: `325` lines

**Classes:**
- `class TestTimeStateModel` - *Verify TimeState dataclass serialization, defaults, and legacy migration.*
  - Method `.test_default_values()`
  - Method `.test_to_dict_and_from_dict()`
  - Method `.test_tick_interval_scales_with_chrono_speed()`
  - Method `.test_gamestate_backward_compatibility()`
- `class TestSimulationEngineTimeAndTicks` - *Verify time progression, orbital dynamics, shield regen, and drone harvests.*
  - Method `.setUp()`
  - Method `.test_single_tick()`
  - Method `.test_multi_tick()`
  - Method `.test_orbital_angle_progression()`
  - Method `.test_passive_shield_recharge()`
  - Method `.test_fleet_drone_harvest_accumulation()`
  - Method `.test_time_control_pause_resume()`
  - Method `.test_time_speed_settings()`
  - Method `.test_step_time()`
  - Method `.test_status_snapshot_contains_time()`
  - Method `.test_pause_resume_speed_memory()` - *Verify speed rate (e.g. 5x) is retained across pause and resume cycles.*
  - Method `.test_jump_advances_transit_time()` - *Verify interstellar hyperspace jumps advance cosmic time and orbits by 2 ticks (12 hours).*
  - Method `.test_state_preservation_across_operations()` - *Verify operations like orbit, scan, and power routing never wipe temporal clock state.*
- `class TestServerTimeEndpoints` - *Verify REST API time endpoints: /api/time, /api/time/step, /api/time/speed, etc.*
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `._get(path)`
  - Method `._post(path, body)`
  - Method `.test_get_api_time()`
  - Method `.test_post_api_time_step()`
  - Method `.test_post_api_time_speed()`
  - Method `.test_post_api_time_pause_and_resume()`

---

### [`tests/test_trade_automation.py`](tests/test_trade_automation.py)
> *Docked trade automation: configure thresholds, buy low, sell high, persist.*

**Size**: `119` lines

**Classes:**
- `class TradeAutomationTest`
  - Method `.setUp()`
  - Method `.test_configuration_requires_a_dock_and_valid_thresholds()`
  - Method `.test_docked_reflects_a_dockable_station_not_any_orbit()`
  - Method `.test_buy_low_executes_on_tick_and_respects_cooldown()`
  - Method `.test_sell_high_executes_and_records_realized_credits()`
  - Method `.test_disabled_automation_does_not_trade()`
- `class TradeAutomationPersistenceTest`
  - Method `.test_round_trip_preserves_the_policy()`
  - Method `.test_legacy_payload_defaults_to_off()`

---

### [`tests/test_trade_ledger.py`](tests/test_trade_ledger.py)
> *Trade ledger: per-commodity cost basis, realised profit and max-quantity orders.*

**Size**: `160` lines

**Classes:**
- `class TestTradeCostBasis`
  - Method `.test_buy_records_what_was_paid()`
  - Method `.test_sell_reports_profit_and_releases_cost_proportionally()`
  - Method `.test_stale_cost_is_reset_when_the_hold_was_emptied_elsewhere()`
  - Method `.test_jettison_releases_the_cost_basis_proportionally()`
  - Method `.test_old_saves_load_with_an_empty_cost_basis()`
  - Method `.test_cost_basis_round_trips()`
- `class TestMaxOrders`
  - Method `.test_max_buy_is_bounded_by_hold_volume()`
  - Method `.test_max_buy_is_bounded_by_credits()`
  - Method `.test_max_sell_sells_everything_held()`
  - Method `.test_max_with_nothing_possible_explains_why()`
  - Method `.test_max_buy_names_the_hold_when_a_unit_does_not_fit()`
  - Method `.test_snapshot_exposes_max_buy_and_average_cost()`
- `class TestMaxOrderParity`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `.setUp()`
  - Method `.test_rest_trade_accepts_max_flag()`
  - Method `.test_repl_sell_all()`

**Functions:**
- `def _docked_engine(credits, cargo)`

---

### [`tests/test_trade_pacts.py`](tests/test_trade_pacts.py)
> *Faction trade pacts: standing gate, war suspension and market benefit.*

**Size**: `104` lines

**Classes:**
- `class TradePactTest`
  - Method `.setUp()`
  - Method `._set_standing(standing)`
  - Method `.test_pact_requires_standing_and_forms_once()`
  - Method `.test_pact_is_refused_during_war_and_suspended_if_signed()`
  - Method `.test_pact_improves_both_sides_of_the_quote()`
  - Method `.test_trade_uses_the_pact_and_reports_it()`
  - Method `.test_snapshot_and_save_round_trip_keep_pacts()`
- `class TradePactLegacyTest`
  - Method `.test_legacy_payload_defaults_to_no_pacts()`

---

### [`tests/test_trade_quantity_guards.py`](tests/test_trade_quantity_guards.py)
> *Regression: trade/buy/jettison reject non-int quantities like repair_hull does.*

**Size**: `47` lines

**Classes:**
- `class TradeQuantityGuardsTest`
  - Method `.setUp()`
  - Method `._snapshot()`
  - Method `.test_trade_rejects_bool_float_and_str()`
  - Method `.test_buy_item_rejects_bool_float_and_str()`
  - Method `.test_jettison_rejects_bool_float_and_str()`

---

### [`tests/test_trade_tip.py`](tests/test_trade_tip.py)
> *The status snapshot names the best buy-here, sell-next-door tip while docked.*

**Size**: `47` lines

**Classes:**
- `class TradeTipTest`
  - Method `.test_docked_tip_names_a_profitable_adjacent_route()`
  - Method `.test_the_tip_is_the_best_margin_among_legal_goods()`
  - Method `.test_tip_quotes_the_net_price_a_sale_actually_pays()`
  - Method `.test_no_tip_away_from_a_station()`

---

### [`tests/test_transit_civ_events.py`](tests/test_transit_civ_events.py)
> *Tests for in-system transit (TravelState), planetary civilization metadata, and cockpit GameEvents.*

**Size**: `369` lines

**Classes:**
- `class TestTransitCivEvents` - *Verify TravelState, planetary faction/population/government, and GameEvent lifecycles.*
  - Method `.setUp()`
  - Method `.test_gamestate_roundtrip_preserves_events_travel_and_civ_metadata()`
  - Method `.test_galaxy_generates_planetary_civilization_metadata()`
  - Method `.test_sublight_transit_progresses_and_completes_on_tick()`
  - Method `.test_quantum_in_system_transit_consumes_fuel_and_arrives_next_tick()`
  - Method `.test_start_travel_validation_guards()`
  - Method `.test_travel_preview_reports_eta_fuel_and_risk()`
  - Method `.test_transit_hazard_applies_damage_delay_and_event()`
  - Method `.test_start_travel_rejects_same_body_and_active_transit()`
  - Method `.test_event_emission_and_dismissal()`
  - Method `.test_cli_and_cockpit_surface_for_travel_and_events()`
  - Method `.test_scientifically_accurate_planetary_physics_and_habitability()`
  - Method `.test_legacy_save_backfills_scientific_physics_and_habitability()`
  - Method `.test_sublight_transit_calculates_2d_euclidean_distance_and_appropriate_ticks()`
  - Method `.test_cockpit_persistent_transit_animation_and_habitability_display()`

---

### [`tests/test_tutorial_arrival_relic.py`](tests/test_tutorial_arrival_relic.py)
> *A relic won by the orbit step on a transit arrival is kept and applied.*

**Size**: `36` lines

**Classes:**
- `class TutorialArrivalRelicTest`
  - Method `.test_transit_arrival_keeps_the_tutorial_relic_and_its_hull_bonus()`

---

### [`tests/test_tutorial_hints.py`](tests/test_tutorial_hints.py)
> *Tutorial hints must be executable wherever the player stands (ADR-575).*

**Size**: `73` lines

**Classes:**
- `class TestHintReachability`
  - Method `.test_no_hint_names_a_fixed_system_id()`
  - Method `.test_the_jump_hint_points_at_the_map_not_a_system()`
  - Method `.test_jumping_to_the_current_system_is_refused()`
  - Method `.test_a_jump_still_advances_the_step_when_it_is_current()`

**Functions:**
- `def _engine()`

---

### [`tests/test_tutorial_trade_hint.py`](tests/test_tutorial_trade_hint.py)
> *The trade milestone tells the player they need a station, so a player parked at a wilderness body is not stranded.*

**Size**: `31` lines

**Classes:**
- `class TestTutorialTradeHint`
  - Method `._step(step_id)`
  - Method `.test_the_trade_hint_says_a_station_is_required_and_names_the_start_station()`
  - Method `.test_the_trade_hint_still_names_the_live_controls()`
  - Method `.test_the_other_milestone_hints_are_unchanged()`

---

### [`tests/test_ui_audit.py`](tests/test_ui_audit.py)
> *The headless cockpit audit has deterministic viewport, parsing and wrapper helpers.*

**Size**: `140` lines

**Classes:**
- `class _RecordingEngine`
  - Method `.__init__(mastery_level, xp)`
  - Method `.skip_tutorial()`
  - Method `._clone_ship(**kwargs)`
  - Method `._clone_state(**kwargs)`
- `class AuditStateTest`
  - Method `.test_a_fresh_save_keeps_the_cadet_academy()`
  - Method `.test_post_tutorial_uses_the_engine_skip_action()`
  - Method `.test_mastery_seed_raises_the_level_and_keeps_progress()`
  - Method `.test_mastery_seed_is_a_no_op_at_the_same_level()`
- `class AuditMasteryArgTest`
  - Method `.test_a_mastery_below_one_is_refused_before_any_capture()`
  - Method `.test_a_negative_mastery_is_refused_the_same_way()`
- `class AuditHelpersTest`
  - Method `.test_wide_viewports_get_only_window_chrome()`
  - Method `.test_laptop_keeps_an_exact_iframe()`
  - Method `.test_parse_audit_reads_an_escaped_payload()`
  - Method `.test_parse_audit_refuses_a_missing_payload()`
  - Method `.test_prepare_static_injects_the_collector_and_wrapper()`
  - Method `.test_severe_findings_name_the_blocking_categories()`
  - Method `.test_modal_layers_are_not_reported_as_hud_collisions()`
  - Method `.test_browser_command_emulates_windows_scaling()`
  - Method `.test_a_blurry_radar_backing_store_is_a_severe_finding()`
  - Method `.test_summary_line_reports_the_radar_state()`
  - Method `.test_dpr_timeout_scaling_matches_documented_capture_cost()`

---

### [`tests/test_ui_browser_customs.py`](tests/test_ui_browser_customs.py)
> *The browser review tool drives customs through the engine, not a stale client-side key.*

**Size**: `30` lines

**Classes:**
- `class TestCustomsScenario`
  - Method `.test_prepared_customs_surfaces_in_the_unified_encounter_report()`
  - Method `.test_scenario_no_longer_injects_the_retired_client_key()`

---

### [`tests/test_ui_inventory.py`](tests/test_ui_inventory.py)
> *The cockpit inventory proof covers controls, handlers, routes, hotkeys and theme tokens.*

**Size**: `35` lines

**Classes:**
- `class InventoryTest`
  - Method `.test_the_inventory_names_the_core_controls_and_handlers()`
  - Method `.test_the_inventory_names_the_ui_routes_and_theme_surface()`
  - Method `.test_the_inventory_is_sorted_and_deduplicated()`

---

### [`tests/test_ui_promises_match_engine.py`](tests/test_ui_promises_match_engine.py)
> *The numbers the cockpit advertises equal what the engine does: preview, quote, threshold, price and yield.*

**Size**: `131` lines

**Classes:**
- `class TestTransitPreviewIsExact`
  - Method `.test_preview_duration_and_fuel_equal_a_real_transit()`
- `class TestDrydockQuotesAreExact`
  - Method `.test_repair_refuel_and_overhaul_charge_exactly_the_quote()`
- `class TestDiplomacyThresholdsMatchTheTooltips`
  - Method `._accepts(action, standing)`
  - Method `.test_each_action_is_refused_one_point_below_and_accepted_at_the_stated_standing()`
  - Method `.test_non_aggression_lasts_the_advertised_90_ticks_and_a_gift_costs_300()`
- `class TestOutpostPromises`
  - Method `._chartered()`
  - Method `.test_price_is_charged_and_credit_yield_matches_the_card()`
  - Method `.test_goods_are_delivered_to_the_local_depot_at_the_card_rate()`

**Functions:**
- `def _engine(seed, **ship)`

---

### [`tests/test_vector_target_header.py`](tests/test_vector_target_header.py)
> *Open-space target card: the header carries the transit distance only (bearing lives in the stat chips).*

**Size**: `22` lines

**Classes:**
- `class TestVectorTargetHeader`
  - Method `.test_header_distance_does_not_repeat_the_bearing()`
  - Method `.test_bearing_is_still_shown_as_a_stat_chip()`

---

### [`tests/test_vent_cooldown.py`](tests/test_vent_cooldown.py)
> *The vent policy must honour the coolant recharge it can read (ADR-425).*

**Size**: `57` lines

**Classes:**
- `class VentCooldownTest`
  - Method `.test_the_snapshot_exposes_the_vent_tick()`
  - Method `.test_a_hot_core_with_a_fresh_vent_is_not_posted()`
  - Method `.test_a_hot_core_with_a_recharged_loop_is_posted()`
  - Method `.test_a_core_never_vented_is_posted_once()`
  - Method `.test_the_engine_reports_the_cooldown_after_a_real_vent()`

**Functions:**
- `def _captain(heat, last_vent, tick)`

---

### [`tests/test_veteran_crew.py`](tests/test_veteran_crew.py)
> *The post-story captain trains one specialist to rank five (ADR-448).*

**Size**: `86` lines

**Classes:**
- `class VeteranCrewTest`
  - Method `.test_the_best_specialist_is_trained()`
  - Method `.test_a_rank_five_specialist_ends_the_training()`
  - Method `.test_higher_ranks_beyond_the_milestone_are_left_alone()`
  - Method `.test_nothing_trains_before_the_campaign()`
  - Method `.test_a_dock_is_required()`
  - Method `.test_the_attempt_budget_bounds_a_refused_drill()`
  - Method `.test_a_broke_captain_skips_the_drill()`
  - Method `.test_an_injured_specialist_still_trains()`
  - Method `.test_no_crew_means_no_drill()`
  - Method `.test_the_target_mirrors_the_codex_entry()`

**Functions:**
- `def _member(member_id, skill, **fields)`
- `def _captain(crew, docked, credits, completed, done, attempts)`

---

### [`tests/test_vital_card_keyboard.py`](tests/test_vital_card_keyboard.py)
> *Actionable vital cards (burn cell, patch hull) are real keyboard controls, not mouse-only divs.*

**Size**: `34` lines

**Classes:**
- `class TestVitalCardKeyboard`
  - Method `.test_a_shared_helper_makes_a_card_a_button_only_when_actionable()`
  - Method `.test_enter_and_space_activate_the_card()`
  - Method `.test_both_gauges_use_the_helper()`
  - Method `.test_old_click_only_bindings_are_gone()`

---

### [`tests/test_void_traversal.py`](tests/test_void_traversal.py)
> *Unit and integration tests for the Hollow Between void traversal mechanics.*

**Size**: `495` lines

**Classes:**
- `class TestVoidLanes`
  - Method `.setUp()`
  - Method `.test_anchors_are_black_hole_systems()`
  - Method `.test_lane_determinism_per_seed()`
  - Method `.test_four_or_more_anchors_are_fully_meshed()`
  - Method `.test_anchor_mesh_connectivity()`
  - Method `.test_void_route_plan_metrics()`
  - Method `.test_void_shortest_route_symmetry()`
- `class TestVoidTraversalState`
  - Method `.test_roundtrip_and_progress()`
  - Method `.test_ship_state_serialization()`
- `class TestVoidDiveAndTraversal`
  - Method `.setUp()`
  - Method `.tearDown()`
  - Method `._goto_cygnus_horizon()`
  - Method `.test_dive_requires_black_hole_orbit()`
  - Method `.test_dive_validation_errors()`
  - Method `.test_status_matches_the_shield_gate()`
  - Method `.test_dive_initializes_traversal()`
  - Method `.test_relic_grants_starting_stability()`
  - Method `.test_emergency_emergence_restores_horizon_orbit()`
  - Method `.test_tick_advances_to_arrival()`
  - Method `.test_first_visit_cartography_bounty()`
  - Method `.test_storms_damage_and_are_recorded()`
  - Method `.test_stability_collapse_forces_emergence()`
  - Method `.test_gateways_open_calms_storms()`
  - Method `.test_void_status_parity_fields()`
  - Method `.test_void_status_reports_destination_name_in_transit()`
  - Method `.test_snapshot_includes_void_and_story_status()`
  - Method `.test_cli_void_commands()`
  - Method `.test_legacy_save_backfills_black_hole_horizons()`
  - Method `.test_cli_main_entrypoint()`
- `class TestServerVoidEndpoints`
  - Method `.setUpClass()`
  - Method `.tearDownClass()`
  - Method `._get(path)`
  - Method `._post(path, body)`
  - Method `.test_get_api_void()`
  - Method `.test_post_api_void_dive_rejected_without_horizon()`
  - Method `.test_post_api_void_emerge_rejected_when_not_traversing()`
  - Method `.test_story_endpoint_includes_status()`

---

### [`tests/test_war_bond.py`](tests/test_war_bond.py)
> *The post-story captain pledges a decisive war bond for Bondholder (ADR-449).*

**Size**: `124` lines

**Classes:**
- `class WarBondTest`
  - Method `.test_a_leading_attacker_gets_the_pledge()`
  - Method `.test_a_leading_defender_gets_the_pledge()`
  - Method `.test_a_tied_front_pledges_the_defender()`
  - Method `.test_the_pledge_covers_a_stalemate_payout()`
  - Method `.test_the_pledge_respects_the_per_war_cap()`
  - Method `.test_a_fully_pledged_side_is_skipped()`
  - Method `.test_a_pledged_war_is_not_pledged_again()`
  - Method `.test_the_next_war_is_pledged_after_one_is_spent()`
  - Method `.test_the_milestone_ends_the_pledging()`
  - Method `.test_a_thin_treasury_keeps_the_repair_reserve()`
  - Method `.test_nothing_is_pledged_before_the_campaign()`
  - Method `.test_a_concluded_war_is_ignored()`
  - Method `.test_an_early_payout_asks_for_a_smaller_pledge()`
  - Method `.test_the_target_mirrors_the_codex_entry()`

**Functions:**
- `def _war(war_id, score, support, active, **fields)`
- `def _captain(wars, payouts, credits, completed, done, pledged, reserve)`

---

### [`tests/test_war_bonds.py`](tests/test_war_bonds.py)
> *War bonds: pledges pay out on victory, partially on stalemate, never twice.*

**Size**: `108` lines

**Classes:**
- `class WarBondResolutionTest`
  - Method `.setUp()`
  - Method `.test_active_war_does_not_pay()`
  - Method `.test_winner_pays_one_and_a_half()`
  - Method `.test_defender_win_pays_the_defender()`
  - Method `.test_stalemate_returns_eighty_percent_to_both()`
  - Method `.test_already_resolved_war_never_pays_twice()`
  - Method `.test_no_support_still_marks_the_war_resolved()`
- `class WarBondPledgeTest`
  - Method `.test_support_war_records_a_pledge_and_mentions_terms()`
  - Method `.test_bond_state_round_trips()`
  - Method `.test_tick_with_resolving_war_bonds_updates_stats_without_error()`

**Functions:**
- `def _war(score, active, support, resolved)`

---

### [`tests/test_war_news_persistence.py`](tests/test_war_news_persistence.py)
> *War news must survive a real save/load cycle, like every other game state.*

**Size**: `58` lines

**Classes:**
- `class WarNewsPersistenceTest`
  - Method `.test_war_notifications_and_trimmed_log_survive_a_disk_round_trip()`
  - Method `.test_a_reloaded_campaign_keeps_announcing_new_wars()`

---

### [`tests/test_war_zero_tick.py`](tests/test_war_zero_tick.py)
> *Zero-tick war updates must be strict no-ops.*

**Size**: `49` lines

**Classes:**
- `class WarZeroTickTest`
  - Method `.setUp()`
  - Method `.test_zero_tick_war_helpers_change_nothing()`

---

### [`tests/test_warlord_hunt.py`](tests/test_warlord_hunt.py)
> *The post-story captain hunts pirates in the riskiest lane for Warlord (ADR-451).*

**Size**: `137` lines

**Classes:**
- `class WarlordHuntTest`
  - Method `.test_the_riskiest_neighbour_is_chosen()`
  - Method `.test_a_pirate_haven_outranks_a_calm_system()`
  - Method `.test_the_jump_marks_progress()`
  - Method `.test_the_target_ends_the_hunt()`
  - Method `.test_the_corsair_milestone_is_banked_first()`
  - Method `.test_nothing_hunts_before_the_campaign()`
  - Method `.test_a_damaged_hull_stops_the_hunt()`
  - Method `.test_a_dry_tank_stops_the_hunt()`
  - Method `.test_the_jump_budget_bounds_the_hunt()`
  - Method `.test_an_isolated_system_has_no_lane()`
  - Method `.test_a_lane_without_a_published_cost_is_not_taken()`
  - Method `.test_an_unreachable_galaxy_map_hunts_nothing()`
  - Method `.test_the_target_mirrors_the_codex_entry()`

**Functions:**
- `def _system(system_id, security, faction, connections, **extra)`
- `def _captain(victories, pirates, current, connections, galaxy, fuel, hull, completed, jumps, budget)`

---

### [`tests/test_wave3_fixes.py`](tests/test_wave3_fixes.py)
> *Wave-3 subagent findings: parity, keyboard, voice, endgame and guard pins.*

**Size**: `80` lines

**Classes:**
- `class CliParityTest`
  - Method `.test_outpost_and_fleet_accept_canonical_action_names()`
- `class KeyboardTest`
  - Method `.test_shift_enter_sets_max_trade()`
  - Method `.test_tab_cycling_scrolls_the_active_button_into_view()`
- `class VoiceTest`
  - Method `.test_crew_roles_have_a_shipboard_quip()`
  - Method `.test_enemy_archetypes_have_a_challenge_line()`
- `class EndgameTest`
  - Method `.test_chain_report_exposes_the_harbour_projection()`
  - Method `.test_completed_story_reports_forward_goals()`
- `class GuardTest`
  - Method `.test_the_baseline_numbers_are_literally_pinned()`

---

### [`tests/test_wave4_fixes.py`](tests/test_wave4_fixes.py)
> *Wave-four reviewer fixes: perks, telegraph, canvas badges, COMMS pill, resume.*

**Size**: `42` lines

**Classes:**
- `class Wave4FixTest`
  - Method `.test_mastery_shortcut_reveals_perks()`
  - Method `.test_telegraph_states_inbound_damage()`
  - Method `.test_galaxy_badges_respect_the_twelve_pixel_floor()`
  - Method `.test_comms_pill_has_one_shared_sync()`
  - Method `.test_continue_flight_restores_state()`

**Functions:**
- `def _window(start, size)`

---

### [`tests/test_wave5_fixes.py`](tests/test_wave5_fixes.py)
> *Wave-5 design fixes: catalog fields, secrecy, one pill sync, gauge, XP and streak.*

**Size**: `144` lines

**Classes:**
- `class AgentCatalogTest`
  - Method `.test_alias_action_routes_advertise_their_action_field()`
- `class SecrecyTest`
  - Method `.test_public_message_omits_choice_outcomes_but_preserves_the_save()`
  - Method `.test_client_call_sites_use_the_public_projection()`
  - Method `.test_tree_catalog_never_leaks_choice_outcomes()`
- `class PillTest`
  - Method `.test_exactly_one_pill_count_assignment()`
- `class SixSeedGuardTest`
  - Method `.test_contract_claims_never_pay_commander_xp()`
- `class ContractXpPostconditionTest` - *ADR-512: claims pay Pilot XP only and leave the whole commander DTO alone.*
  - Method `._completed_first_contract(engine)`
  - Method `.test_claim_leaves_commander_dto_unchanged_and_raises_pilot_xp()`
- `class GaugeTest`
  - Method `.test_weapons_gauge_uses_absolute_damage()`
- `class PromiseTest`
  - Method `.test_contract_xp_reaches_the_documented_pilot_track()`
  - Method `.test_the_advertised_streak_ceiling_is_reachable()`

---

### [`tests/test_wave6_fixes.py`](tests/test_wave6_fixes.py)
> *Wave-6 fixes: numeric caps, message lineage, harbour waypoint, research visibility, quarantine.*

**Size**: `76` lines

**Classes:**
- `class CapTest`
  - Method `.test_outpost_yield_multiplier_is_capped()`
  - Method `.test_megastructure_output_bonus_is_capped()`
- `class LineageTest`
  - Method `.test_follow_up_records_provenance_and_old_saves_default()`
- `class HarbourTest`
  - Method `.test_chain_report_projects_a_derived_expedition()`
- `class ResearchTest`
  - Method `.test_research_report_shows_locked_projects_and_next_hint()`
- `class QuarantineTest`
  - Method `.test_quarantine_preserves_the_source_on_move_failure()`

---

### [`tests/test_wave7_fixes.py`](tests/test_wave7_fixes.py)
> *Wave-7 fixes: REPL promises, honest stance hint, VIA labels, research visibility.*

**Size**: `55` lines

**Classes:**
- `class ReplTest`
  - Method `.test_documented_repl_commands_are_dispatched()`
- `class StanceTest`
  - Method `.test_aggressive_no_longer_promises_an_evasion_penalty()`
- `class ViaTest`
  - Method `.test_via_label_uses_provenance_only()`
- `class ResearchVisibilityTest`
  - Method `.test_snapshot_forwards_locked_and_next_research()`

---

### [`tests/test_wave8_fixbatch.py`](tests/test_wave8_fixbatch.py)
> *Wave 8 fix-batch: failing-first regressions for swarm-verified defects.*

**Size**: `106` lines

**Classes:**
- `class _IsolatedCli`
  - Method `.setUp()`
- `class TestPirateFleeShellParses`
  - Method `.test_pirate_flee_reaches_engine_not_argparse()`
- `class TestResetRejectsNegativeSeed`
  - Method `.test_reset_negative_seed_rejected()`
- `class TestDroneIdsNeverReused`
  - Method `.test_drone_ids_unique_after_dismiss()`
- `class TestEvasionCapped`
  - Method `.test_stacked_evasion_still_misses_sometimes()`

---

### [`tests/test_weapon_resale.py`](tests/test_weapon_resale.py)
> *Weapons can be sold back at a dock for 60% of cost (ADR-556).*

**Size**: `197` lines

**Classes:**
- `class TestWeaponSellValue`
  - Method `.test_resale_is_sixty_percent_of_cost()`
  - Method `.test_the_free_starter_weapon_is_worth_nothing()`
  - Method `.test_an_unknown_weapon_is_worth_nothing()`
- `class TestSellWeapon`
  - Method `.test_selling_refunds_the_trade_in_and_unfits_it()`
  - Method `.test_selling_the_primary_falls_back_to_the_remaining_weapon()`
  - Method `.test_selling_the_last_weapon_is_refused()`
  - Method `.test_selling_an_uninstalled_weapon_is_refused()`
  - Method `.test_selling_an_unknown_weapon_is_refused()`
  - Method `.test_selling_away_from_a_dock_is_refused()`
  - Method `.test_the_log_records_the_sale()`
- `class TestFittingSurface`
  - Method `.test_the_report_prices_every_installed_weapon()`
  - Method `.test_remove_routes_weapons_to_resale()`
  - Method `.test_chassis_still_refuses_removal()`
- `class TestWeaponResaleTransport`
  - Method `.setUp()`
  - Method `.tearDown()`
  - Method `._post(path, payload)`
  - Method `.test_the_remove_action_sells_an_installed_weapon()`
  - Method `.test_the_no_new_route_holds()`

**Functions:**
- `def _engine(credits)`
- `def _undocked(engine)`

---

### [`tests/test_weapon_switch.py`](tests/test_weapon_switch.py)
> *The second-swarm weapon-rack finding: owned weapons must be usable in combat.*

**Size**: `74` lines

**Classes:**
- `class WeaponSwitchTest`
  - Method `.test_switch_cycles_to_the_next_owned_weapon_without_resolving_a_turn()`
  - Method `.test_switch_can_select_a_specific_owned_weapon()`
  - Method `.test_single_weapon_ship_refuses_the_switch()`
  - Method `.test_cockpit_exposes_the_switch_action()`
  - Method `.test_cli_accepts_switch_and_names_the_action()`

**Functions:**
- `def _combat_engine(owned)`

---

### [`tests/test_world_relief.py`](tests/test_world_relief.py)
> *Post-war reconstruction, relief cargo and the market premium for bombed worlds.*

**Size**: `156` lines

**Classes:**
- `class WorldReliefEngineTest`
  - Method `.setUp()`
  - Method `._body()`
  - Method `.test_credits_rebuild_reduces_devastation_and_earns_standing()`
  - Method `.test_relief_cargo_reduces_more_devastation_and_lifts_morale()`
  - Method `.test_reconstruction_requires_orbit_and_damage()`
  - Method `.test_relief_refuses_when_cargo_is_missing()`
  - Method `.test_unknown_mode_is_rejected()`
- `class DevastationMarketTest`
  - Method `.test_bombed_world_pays_a_relief_premium()`
- `class OrphanedWarCleanupTest`
  - Method `.test_a_war_against_a_territory_less_faction_is_closed()`

---

### [`tests/test_wreck_sweep.py`](tests/test_wreck_sweep.py)
> *The post-story captain boards every derelict it can find (ADR-439).*

**Size**: `94` lines

**Classes:**
- `class WreckSweepTest`
  - Method `.test_a_detected_hulk_is_claimed_cautiously()`
  - Method `.test_the_next_body_is_probed_when_no_hulk_is_detected()`
  - Method `.test_an_already_probed_or_claimed_body_is_skipped()`
  - Method `.test_the_target_stops_the_sweep()`
  - Method `.test_nothing_runs_before_the_campaign()`
  - Method `.test_the_probe_budget_bounds_the_sweep()`
  - Method `.test_a_probe_spends_one_budget_step()`
  - Method `.test_an_exhausted_system_stays_quiet_for_the_next_one()`
  - Method `.test_the_target_mirrors_the_codex_entry()`

**Functions:**
- `def _captain(bodies, orbiting, site, salvage, completed, probes, probed)`

---

### [`tools/__init__.py`](tools/__init__.py)
> *Developer proofs for VoidFarer.*

**Size**: `1` lines

---

### [`tools/ai_play.py`](tools/ai_play.py)
> *Play VoidFarer headlessly through the public API and report mechanic coverage.*

**Size**: `83` lines

**Functions:**
- `def main(argv)`

---

### [`tools/api_type_sweep.py`](tools/api_type_sweep.py)
> *Adversarial type sweep: every POST action must refuse bad types without a 5xx.*

**Size**: `120` lines

**Functions:**
- `def adversarial_payloads(fields)` - *One payload per adversarial mode, filling every declared field.*
- `def sweep(port)` - *Send every adversarial payload to every advertised route; collect 5xx answers.*
- `def main(argv)`

---

### [`tools/chaos_fuzz.py`](tools/chaos_fuzz.py)
> *Chaos-fuzz the engine with random valid actions and check state invariants.*

**Size**: `400` lines

**Classes:**
- `class Findings` - *Collect crashes and invariant breaches once per distinct signature.*
  - Method `.__init__()`
  - Method `.violation(kind, detail, action)`
  - Method `.crash(action, seed, step, exc)`

**Functions:**
- `def _strip_clock(value, key)`
- `def check_invariants(engine, findings, action)` - *Every campaign state must stay inside its declared bounds.*
- `def dock_somewhere(engine)`
- `def choose_action(engine, rng)` - *Pick one random action that is legal in the current blocking state.*
- `def choose_structural(engine, rng)` - *Pick one structural action (fleet, outposts, mods, research) (ADR-416).*
- `def round_trip(engine, temp_dir, findings, action)` - *Save, reload and verify the universe is unchanged; return the resumed engine.*
- `def run_seed(seed, actions, findings, save_every)`
- `def main(argv)`

---

### [`tools/codex_fingerprint.py`](tools/codex_fingerprint.py)
> *"Fast codex identity canary for seeds 1 and 42 (ADR-512 class).*

**Size**: `165` lines

**Functions:**
- `def fingerprint(row)` - *Canonical digest of one deterministic run; key order must not matter.*
- `def measure(static_dir)`
- `def can_use_golden(golden)` - *A golden from an older algorithm must be deliberately re-reviewed.*
- `def can_write_golden(measured, existing, force)` - *A golden may only be recorded from a clean run, and never silently over an old pin.*
- `def main(argv)`

---

### [`tools/codex_sweep.py`](tools/codex_sweep.py)
> *Prove the codex claim across galaxy seeds: play each seed headlessly and grade it.*

**Size**: `142` lines

**Functions:**
- `def play_seed(seed, steps, static_dir)` - *Play one seed against an in-process server and grade its codex.*
- `def main(argv)`

---

### [`tools/endurance_check.py`](tools/endurance_check.py)
> *Long-run endurance check: play many segments, reload between each, verify no drift.*

**Size**: `155` lines

**Functions:**
- `def strip_clock(value, key)` - *Drop real-time timestamps so two runs can be compared meaningfully.*
- `def diff(a, b, path)` - *Return every differing leaf between two serialized states.*
- `def serve(engine, data_dir)`
- `def stop(server, thread)`
- `def run(seed, segment, segments)` - *Play ``segments`` chunks of ``segment`` steps, reloading a save between each.*
- `def main(argv)`

---

### [`tools/fast_tests.py`](tools/fast_tests.py)
> *Run the project's unit suite in parallel when the Rust shard runner is built.*

**Size**: `39` lines

**Functions:**
- `def main()`

---

### [`tools/mechanics_gate.py`](tools/mechanics_gate.py)
> *The project's Phase 4 mechanics proof: campaign coverage plus invariant fuzz.*

**Size**: `259` lines

**Functions:**
- `def run_capture(label, command, timeout)` - *Run one proof command; return passed, a one-line summary and raw stdout.*
- `def load_baseline(path)` - *Read a committed baseline, or None when it is absent or unreadable.*
- `def compare_baseline(report, baseline)` - *Return every way the campaign report falls short of the pinned baseline.*
- `def build_baseline(report)` - *Normalise a campaign report into the committed baseline shape.*
- `def run_campaign(steps, timeout)` - *Run the AI captain for ``steps`` steps; return passed, summary and report.*
- `def evaluate_campaign(label, steps, baseline_path, write)` - *Run one campaign and either pin or compare it; return one result row.*
- `def main(argv)`

---

### [`tools/ui_audit.py`](tools/ui_audit.py)
> *Capture VoidFarer cockpit screenshots and a measurable UI audit with headless Edge or Chrome.*

**Size**: `962` lines

**Functions:**
- `def find_browser()` - *Locate an installed Edge or Chrome executable without a third-party dependency.*
- `def outer_window(viewport)` - *Outer window size that yields the requested inner viewport for Windows desktop sizes.*
- `def prepare_static(source, workdir)` - *Copy the cockpit and add a same-origin viewport wrapper plus an error collector.*
- `def parse_audit(dom)` - *Read the JSON audit payload out of a dumped wrapper DOM.*
- `def browser_command(browser, viewport, profile, screenshot, url, dpr)` - *Headless Edge/Chrome argument list for one capture at a device scale factor.*
- `def run_browser(browser, url, viewport, profile, screenshot, timeout, dpr)` - *Run one headless capture at a viewport and return stdout, stderr and the exit code.*
- `def seed_audit_state(engine, post_tutorial, mastery)` - *Skip the Cadet Academy and optionally raise Pilot Mastery for the audit.*
- `def audit_viewport(browser, port, name, viewport, workdir, out, timeout, scenario, tab, dpr, label_prefix)` - *Capture one viewport and return its parsed audit report.*
- `def summary_line(report)` - *One ASCII-safe console line for a viewport report.*
- `def severe_findings(report)` - *Names of findings that should fail an explicit audit check.*
- `def write_report(reports, out, browser)` - *Write the combined JSON and Markdown evidence packet.*
- `def audit_timeout(base_timeout, dpr)` - *Scale the per-viewport capture budget by rendered pixel count (dpr squared).*
- `def main(argv)` - *Run the audit, write screenshots plus JSON/Markdown, and print a concise summary.*

---

### [`tools/ui_browser.py`](tools/ui_browser.py)
> *Drive the real VoidFarer cockpit in Edge through Playwright.*

**Size**: `628` lines

**Functions:**
- `def _open_cockpit(page, scenario, tab, timeout, weapon)` - *Wait for the cockpit and move it into the requested review state.*
- `def _metrics(page)` - *Return viewport, scroll, element and tiny-text counts from the live page.*
- `def _click_probe(page)` - *Enumerate every cockpit control through the shipped click map and prove handles are unique.*
- `def _run_viewport(browser, url, name, viewport, scenario, tab, out, timeout, scroll, click_map, weapon)` - *Open one real browser viewport, drive it and capture a true screenshot.*
- `def _prepare_boarding(engine)` - *Put a marine aboard and a crippled hostile in front of the flagship.*
- `def _prepare_chain(engine)` - *Install one recovered fragment and the next Precursor anomaly for review.*
- `def _prepare_customs(engine)` - *Install a real customs interdiction so the unified encounter card can be reviewed.*
- `def _prepare_relief(engine)` - *Devastate an inhabited Sol world and put the flagship in orbit for the target card.*
- `def _prepare_surface(engine)` - *Put the live engine on a landed body so the surface-ops panel has real data.*
- `def _prepare_waypoint(engine)` - *Fly the flagship to an open-space vector so the void anchor is on screen.*
- `def _prepare_factions(engine)` - *Advance a fresh campaign until the Coalition is at war, so the petition control renders.*
- `def main(argv)` - *Run the browser review driver and write screenshots plus a small JSON report.*

---

### [`tools/ui_inventory.py`](tools/ui_inventory.py)
> *Print VoidFarer's cockpit inventory, one entry per line.*

**Size**: `184` lines

**Classes:**
- `class SurfaceParser` - *Collects identified elements, roles, live regions and hotkey chips of one page.*
  - Method `.__init__()`
  - Method `._start(tag, attrs, self_closing)`
  - Method `.handle_starttag(tag, attrs)`
  - Method `.handle_startendtag(tag, attrs)`
  - Method `.handle_data(data)`
  - Method `.handle_endtag(tag)`

**Functions:**
- `def html_entries(path)` - *Identified elements, actions, roles, live regions and hotkey labels of a page.*
- `def script_entries(path)` - *Handlers, DOM bindings, API calls and hotkeys declared by the cockpit script.*
- `def route_entries(path)` - *The exact `/api/` routes the cockpit server dispatches.*
- `def token_entries(path)` - *Theme custom properties the stylesheet declares.*
- `def inventory(static)` - *Every inventory entry of a cockpit directory, sorted and deduplicated.*
- `def main(argv)` - *Write the inventory to stdout; exit 1 when the surface has no entries at all.*

---

### [`voidfarer/__init__.py`](voidfarer/__init__.py)
> *VoidFarer: Autonomous deep-space fleet, procedural galaxy, and holographic cockpit simulation engine.*

**Size**: `4` lines

---

### [`voidfarer/agent_api.py`](voidfarer/agent_api.py)
> *Discoverable action catalog so an AI can play every mechanic through the public API.*

**Size**: `87` lines

**Functions:**
- `def _sections(source)` - *Split the handler source into the GET and POST halves.*
- `def _route_blocks(section)`
- `def _fields(block)`
- `def build_action_catalog(handler_cls)` - *Read the handler's own route table and describe every callable endpoint.*

---

### [`voidfarer/agent_play.py`](voidfarer/agent_play.py)
> *Headless AI captain: plays the game through the same HTTP API the cockpit uses.*

**Size**: `4565` lines

**Classes:**
- `class ApiClient` - *Minimal JSON HTTP client for the cockpit server.*
  - Method `.__init__(host, port, timeout)`
  - Method `.get(path, headers)`
  - Method `.post(path, payload, headers)`
  - Method `._open(request)`
- `class AiCaptain` - *A deterministic policy that exercises every mechanic family it can reach.*
  - Method `.__init__(client, seed)`
  - Method `._adopt_state(snapshot)` - *Adopt a response snapshot, restoring catalogs the server omitted (ADR-420).*
  - Method `.play(steps)`
  - Method `._choose(step)`
  - Method `._fallback_jump(step)` - *Rotate the post-story fallback jump across the affordable lanes (ADR-401).*
  - Method `._anomaly_action()` - *Take an anomaly choice whose power check passes, not always the first one.*
  - Method `._anomaly_threshold(choice)`
  - Method `._combat_choice()` - *Pick a combat action from the live state: survival first, then the tactical surface.*
  - Method `._smuggle_action()` - *Buy one contraband lot and run it at the quoted high-security cordon (ADR-400).*
  - Method `._pirate_resolution()` - *Fight post-story pirates while the hull is healthy, up to the milestone (ADR-441).*
  - Method `._gambit_action()` - *Recall an armed escort and spend its captain's once-per-battle gambit (ADR-397).*
  - Method `._note_refusal(signature, message)` - *Schedule a fast retry, then a slow one, then drop a gate that never opens.*
  - Method `._refusal_may_pass(message)` - *True when the refusal is a resource gate that later play can satisfy.*
  - Method `._trade_choice(step)` - *Sell one unit when the hold is volume-full, otherwise buy one on even steps.*
  - Method `._next_tour_action()`
  - Method `._tour_signature(path, body)`
  - Method `._tour_action_attempted(path, body)`
  - Method `._tour_swap()` - *Exercise the free contract-offer swap once offers exist.*
  - Method `._tour_power()`
  - Method `._tour_reactor()`
  - Method `._reactor_mode_action()` - *Switch the post-campaign core to economy so the doctrine change is proven (ADR-398).*
  - Method `._reactor_vent_action()` - *Vent a live heat spike after the campaign while it is still hot (ADR-404).*
  - Method `._reactor_repair_action()` - *Service the core at a post-story dock once it is hurt or overheated (ADR-404).*
  - Method `._tour_route()`
  - Method `._tour_messages()` - *Resolve one live branch, then fall back to plain mail (ADR-378).*
  - Method `._unread_message_action()` - *Read plain inbox mail so a live branch cannot hide the read route.*
  - Method `._tour_contracts()`
  - Method `._tour_story_choice()` - *Resolve the active chapter's first unlocked choice; the tour never touched the arc.*
  - Method `._void_dive_action()` - *Take the story's own void beat once: dive at the required horizon.*
  - Method `._supply_action()` - *Use a held repair paste when the hull is hurt outside a blocking encounter (ADR-367).*
  - Method `._chassis_action()` - *Commission the cheapest fitting hull once, after Act VI at a service dock (ADR-379).*
  - Method `._automation_action()` - *Arm the docked broker on the cheapest quote, then stand it down (ADR-380).*
  - Method `._quote_price(quotes, commodity_id, field)` - *Read one price from the quote list or its id-keyed form.*
  - Method `._quantum_report()` - *Read the docked quantum-freight report so routes come from the engine.*
  - Method `._quantum_manual_action()` - *Place one quantum order, then arm and stand down auto-freight (ADR-381).*
  - Method `._fabricate_action()` - *Field-fabricate one patch kit or fuel cell after the campaign (ADR-394).*
  - Method `._overhaul_action()` - *Scrub hyperlane frame wear once after the campaign at a drydock (ADR-393).*
  - Method `._relic_fuse_action()` - *Fuse the lowest complete relic set once after the campaign (ADR-392).*
  - Method `._megastructure_action()` - *Restore the first affordable restorable structure after the campaign (ADR-391).*
  - Method `._reconstruct_action()` - *Orbit and rebuild the worst devastated inhabited world in this system (ADR-395).*
  - Method `._relief_destination()` - *The nearest system with a devastated inhabited world, as a first hop (ADR-454).*
  - Method `._relief_travel_action()` - *Jump one hop toward the nearest devastated world, bounded (ADR-454).*
  - Method `._relief_stock_action()` - *Buy the next missing relief bag at whatever dock the ship reaches (ADR-454).*
  - Method `._relief_reserved(item_id)` - *Keep an unfinished relief bag out of the generic full-hold sale (ADR-455).*
  - Method `._relief_fuel_action()` - *Work a fuel-yielding surface site when a relief bag is short cells (ADR-455).*
  - Method `._rebuild_sweep_action()` - *Keep rebuilding devastated worlds to both relief milestones (ADR-437, ADR-438).*
  - Method `._note_pact_attempt(action, faction_id)` - *Remember a signature attempt so a refusal is not retried forever (ADR-428).*
  - Method `._pact_action()` - *Sign a trade pact, then a research pact, with a friendly faction (ADR-428).*
  - Method `._quantum_freight_action()` - *Run the automated quantum freight lane until both broker milestones (ADR-434).*
  - Method `._research_action()` - *Start the next available research project after the campaign (ADR-432).*
  - Method `._veteran_crew_action()` - *Drill the best specialist to rank five (ADR-448).*
  - Method `._medal_candidates()` - *Crew who can deploy, ordered so the next medal lands soonest (ADR-447).*
  - Method `._away_rotation_action()` - *Keep away teams deployed after the campaign (ADR-433, ADR-447).*
  - Method `._squadron_action()` - *Commission and staff escorts up to the squadron milestones (ADR-435).*
  - Method `._survey_action()` - *Finish a three-system survey sweep after the campaign (ADR-436).*
  - Method `._survey_next_system(system)` - *Leave a swept or stalled system along a fresh hyperlane (ADR-436).*
  - Method `._scoop_action()` - *Orbit a scoopable body when the post-story tank is running low (ADR-396).*
  - Method `._salvage_action()` - *Probe a plausible derelict body after the campaign (ADR-396).*
  - Method `._wreck_sweep_action()` - *Board every derelict the captain can find (ADR-439).*
  - Method `._scoopable_body()` - *The richest volatile body in the current system, or None (ADR-444).*
  - Method `._helium_tap_action()` - *Take a volatile tap while the tank has room (ADR-444).*
  - Method `._helium_sweep_action()` - *Burn tank room so the next volatile tap can land (ADR-444).*
  - Method `._outpost_link_action()` - *Build two same-system outposts, then link their supply (ADR-390).*
  - Method `._outpost_link_pair(local)` - *Route the newest unlinked outpost through the oldest unlinked hub.*
  - Method `._crew_dismiss_action()` - *Trim redundant unassigned crew after the campaign, weakest first (ADR-388).*
  - Method `._shipyard_sell_action()` - *Trade in one safe equipped upgrade at a dock after the campaign (ADR-387).*
  - Method `._fleet_sale_action()` - *Sell prizes, then decommission a banked squadron for scrap (ADR-446).*
  - Method `._wreck_dismiss_action()` - *Decommission a destroyed escort so its officer is released (ADR-402).*
  - Method `._send_action()` - *Send one quantum report to a real correspondent after the campaign (ADR-386).*
  - Method `._ally_action()` - *Hail the most trusted non-ally to 50 trust, then ally (ADR-385).*
  - Method `._patrol_action()` - *Recall a detached escort, then patrol one onto a connected lane (ADR-382).*
  - Method `._tour_supply()` - *Buy the station repair paste so the item terminal is exercised (ADR-367).*
  - Method `._tour_supply_decoy()` - *Buy the last-resort ECM decoy once, separately so the paste cannot starve it (ADR-371).*
  - Method `._supply_purchase(item_id, fallback_price)`
  - Method `._story_hold_action()` - *Resolve the local chapter instead of letting a dock trip or body travel leave it.*
  - Method `._tour_story_travel()` - *Fly to the chapter target when the tank can cover the whole route plus a reserve.*
  - Method `._tour_story_orbit()` - *Orbit the body a chapter explicitly demands (Act IV's black hole, ADR-360).*
  - Method `._tour_message_send()` - *Read pending inbox mail first, then send to the first correspondent (ADR-354, ADR-378).*
  - Method `._tour_shore_leave()`
  - Method `._away_recall_action()` - *Let the first team finish, then abort a later expedition (ADR-384).*
  - Method `._tour_contract_claim()` - *Bank a finished contract instead of leaving its rewards stranded (ADR-344).*
  - Method `._tour_refuel()`
  - Method `._tour_burn_cells()` - *Burn one hold Quantum Fuel Cell when the tank has room (the fuel-cell emergency refuel).*
  - Method `._tour_overhaul()` - *Scrub hyperlane frame wear at a drydock; the wear only appears after many jumps.*
  - Method `._tour_repair()`
  - Method `._tour_crew()` - *Hire the pilot, then the marine, from one builder (ADR-375, ADR-376).*
  - Method `._tour_upgrade()`
  - Method `._tour_weapon()`
  - Method `._tour_shipmod()`
  - Method `._tour_outpost()`
  - Method `._outpost_rows()`
  - Method `._outpost_credits()`
  - Method `._tour_outpost_upgrade()`
  - Method `._tour_outpost_module()`
  - Method `._tour_outpost_crew()`
  - Method `._tour_outpost_repair()`
  - Method `._tour_outpost_specialize()`
  - Method `._tour_land()` - *Reach a landable body so the surface-operation tour has real work to do.*
  - Method `._tour_surface()`
  - Method `._tour_away()`
  - Method `._tour_ai()`
  - Method `._tour_codex()` - *Claim any completed milestone that has not been banked yet (ADR-426).*
  - Method `._tour_mastery()`
  - Method `._tour_training()`
  - Method `._tour_depot()`
  - Method `._depot_stock()` - *The current system's depot and its first item with stock.*
  - Method `._tour_depot_withdraw()`
  - Method `._tour_depot_sell()`
  - Method `._tour_research_queue()`
  - Method `._tour_research_cancel()`
  - Method `._tour_trade()` - *Take one market trade on the tour so the route survives station errands (ADR-371).*
  - Method `._tour_fabricate()`
  - Method `._tour_crew_station()`
  - Method `._tour_preview()`
  - Method `._tour_stance()`
  - Method `._tour_weapon_set()`
  - Method `._tour_events()`
  - Method `._tour_crew_train()`
  - Method `._tour_ability()`
  - Method `._tour_drone_buy()`
  - Method `._tour_drone_deploy()`
  - Method `._tour_fleet_refit_damaged()` - *Refit the whole worn drone line at once when a dock and credits allow it.*
  - Method `._tour_crew_autostaff()` - *Seat the best officer at every bridge station when the current mix is not optimal.*
  - Method `._tour_drone_collect()` - *Bank drone haul: collecting pays credits and advances mining contracts.*
  - Method `._tour_orbit()`
  - Method `._tour_salvage()`
  - Method `._tour_scoop()`
  - Method `._tour_mercenary()`
  - Method `._tour_escort()`
  - Method `._escort_rows()`
  - Method `._tour_escort_role()`
  - Method `._tour_escort_train()`
  - Method `._tour_escort_captain()`
  - Method `._tour_escort_repair()`
  - Method `._tour_time_speed()`
  - Method `._tour_navigate()`
  - Method `._galaxy_systems()` - *The galaxy catalogue the risk formula needs, fetched once (ADR-451).*
  - Method `._system_risk(system_id)` - *Pirate risk for one system, using the engine's own formula (ADR-451).*
  - Method `._hunt_fuel_action()` - *Refuel only when the hunt cannot afford another hop (ADR-452).*
  - Method `._warlord_hunt_action()` - *Hunt the riskiest adjacent lane while Warlord needs victories (ADR-451).*
  - Method `._war_bond_action()` - *Stake one decisive war bond for the Bondholder milestone (ADR-449).*
  - Method `._tour_war()`
  - Method `._tour_dock()`
  - Method `._tour_point()`
  - Method `._tour_weapon_install()`
  - Method `._tour_reactor_vent()`
  - Method `._tour_reactor_repair()`
  - Method `._tour_time_pause()`
  - Method `._tour_time_resume()`
  - Method `._tour_shipmods()` - *Fit a structural mod at a drydock; the tour only ever removed them before (ADR-352).*
  - Method `._tour_shipmod_remove()`
  - Method `._is_docked()`
  - Method `._dockable_body()`
  - Method `._current_faction_id()`
  - Method `._pick_body(prefer_unvisited)`
  - Method `._cheapest_quote(quotes)`
  - Method `._first_research_project()`
  - Method `.report()`

**Functions:**
- `def coverage_gaps(catalog_paths, covered)` - *Catalog endpoints with neither an AI attempt nor a documented reason.*

---

### [`voidfarer/archetypes.py`](voidfarer/archetypes.py)
> *Quick-start commander archetypes: a skill spread, an origin and a small starting loadout.*

**Size**: `44` lines

**Functions:**
- `def archetype_catalog()` - *The archetypes as a list for the creation screen, in display order.*

---

### [`voidfarer/away.py`](voidfarer/away.py)
> *Away-team expeditions: body missions, deterministic outcomes, and crew risk.*

**Size**: `306` lines

**Classes:**
- `class AwayMissionType` - *One expedition profile that can be launched from orbit.*
  - Method `.to_dict()`
  - Method `.available_on(body)`

**Functions:**
- `def get_away_mission_type(mission_type)`
- `def site_key(mission_type, body_id)` - *Stable key for a worked site, so a body cannot be farmed by the same expedition.*
- `def available_missions(body)` - *Every expedition profile that can be launched from orbit around this body.*
- `def _fit(member, required_skill)`
- `def crew_fit(member, required_skill)` - *Effective aptitude of one crew member for a mission's required discipline.*
- `def auto_team(mission_type, crew, assigned_ids)` - *Pick the best available specialists for a mission, deterministically.*
- `def mission_risk(mission_type, body, team)` - *Risk percentage after body hazards, gravity and specialist aptitude.*
- `def _mission_rng(mission, galaxy_seed)`
- `def resolve_away_mission(mission, mission_type, body, team, galaxy_seed)` - *Resolve one due expedition deterministically. Returns an outcome packet.*

---

### [`voidfarer/character.py`](voidfarer/character.py)
> *Commander character progression, skills, and activatable abilities.*

**Size**: `216` lines

**Functions:**
- `def match_background(background)` - *Canonical background id for an id, display name or legacy alias (case-insensitive); None for custom strings.*
- `def apply_background_bonus(skills, background_id)` - *Layer origin training onto creation skills, capped at rank 10.*
- `def skill_level(character, skill)`
- `def skill_bonus(character, skill)` - *Percent bonus per skill level above baseline.*
- `def reconcile_abilities(character)` - *Append every ability whose skill requirement this character already meets.*
- `def train_skill(character, skill)`
- `def award_character_xp(character, amount)`
- `def advance_age(character, elapsed_days_before, elapsed_days_after)`
- `def ability_ready(character, ability_id)`
- `def start_ability_cooldown(character, ability_id)`
- `def tick_ability_cooldowns(character, num_ticks)`

---

### [`voidfarer/cli.py`](voidfarer/cli.py)
> *Command-line interface and interactive terminal REPL for VoidFarer.*

**Size**: `5299` lines

**Functions:**
- `def _get_engine(storage_dir)` - *Initialize or restore simulation engine from disk.*
- `def _save_recovery_notice(storage)` - *A plain-language line when the boot load quarantined or fell back (ADR-579).*
- `def _visible_len(text)` - *Display width of a styled string, ignoring ANSI escapes.*
- `def _box_row(content, width)` - *One dossier row padded to a fixed visible width, with a truncation ellipsis.*
- `def _bar(current, maximum, length, color)` - *Generate ANSI filled progress bar.*
- `def cmd_status(engine)` - *Display current flagship telemetry, fleet roster, and star system status.*
- `def cmd_state_machines(engine, as_json)` - *Print the canonical state-machine registry and the current state of each.*
- `def cmd_chain(engine, as_json)` - *Print the recovered Precursor signal fragments and how far the chain has gone.*
- `def cmd_odds()` - *Print the payout table the engine actually rolls, with its real odds.*
- `def cmd_time(engine, storage, argv)` - *Manage simulation cosmic time, ticks, and speed controls.*
- `def cmd_chart(engine)` - *Print galaxy starmap and celestial bodies within current system.*
- `def cmd_autotrade(engine, storage, parts)` - *Inspect or configure the docked buy-low/sell-high broker.*
- `def cmd_market(engine)` - *Display commodity prices and supply/demand at the current orbital body.*
- `def cmd_economy(engine)` - *Display galactic macroeconomic conditions, active events, and lucrative trade routes.*
- `def cmd_inventory(engine, storage, parts)` - *Display and manage ship cargo manifest, usable consumables, and hold capacity.*
- `def cmd_fitting(engine, storage, parts)` - *One ship-fitting surface: upgrades, structural modules, weapons and hulls.*
- `def cmd_logistics(engine, storage, parts)` - *One logistics surface: market, cargo, depot, freight, automation and actions.*
- `def cmd_progress(engine, storage, parts)` - *One progression surface: commander, pilot, skills, abilities, relics, codex, streak.*
- `def cmd_empire(engine, storage, parts)` - *One empire surface: research, outposts, megastructures and diplomacy.*
- `def cmd_intel(engine, storage, parts)` - *One intel surface: chart, economy, factions, wars and corporations.*
- `def cmd_flight(engine, storage, parts)` - *One flight surface: route plot, auto-route, jump, orbit and local travel.*
- `def cmd_comms(engine, storage, parts)` - *One comms surface: AI captains, quantum inbox and message trees.*
- `def cmd_narrative(engine, storage, parts)` - *One narrative surface: story, tutorial, quests, contracts and events.*
- `def cmd_engineering(engine, storage, parts)` - *One engineering surface: power, reactor, repair, refuel, fabrication, salvage.*
- `def cmd_shipyard(engine, storage, parts)` - *Orbital shipyard: inspect ship chassis upgrades, purchase vessels, and sell modules.*
- `def cmd_fleet(engine, storage, parts)` - *Manage autonomous fleet drones, mining escorts, and harvest yields.*
- `def cmd_quests(engine)`
- `def cmd_ai(engine, storage, parts)`
- `def cmd_messages(engine, storage, parts)`
- `def cmd_depot(engine, storage, parts)`
- `def cmd_land(engine, storage, body_id)`
- `def cmd_reconstruct(engine, storage, body_id, mode)`
- `def cmd_saves(engine, storage, parts)` - *List, save, load, or delete named save slots.*
- `def cmd_mercs(engine, storage, parts)`
- `def cmd_allies(engine, storage, parts)`
- `def cmd_upgrades(engine, storage, parts)` - *Inspect and purchase hardware modules from station arsenal.*
- `def cmd_combat(engine, storage, parts)` - *Execute tactical combat maneuvers during hostile intercepts.*
- `def cmd_war(engine, storage, action, args)` - *List active wars and their fronts, or pledge credits to one side.*
- `def cmd_settings(engine, storage, action, args)` - *Show or change simulation options, chiefly how often quick-time decisions interrupt.*
- `def cmd_factions(engine, storage, parts)` - *Inspect galactic sovereign factions, standings, active territory, and diplomatic perks.*
- `def cmd_corporations(engine, storage, parts)` - *Inspect interstellar megacorporations, commercial specialties, and corporate standing.*
- `def cmd_contracts(engine, storage, parts)` - *Inspect dynamic sector bounties, claim completed contracts, and trigger fresh assignments.*
- `def cmd_mastery(engine, storage, parts)` - *Display pilot progression rank, talent tree specializations, and allocate perks.*
- `def cmd_relics(engine)` - *Display recovered ancient Precursor relics and passive fleet bonuses.*
- `def cmd_log(engine)` - *Display the captain's log: career statistics, milestones, and flight record.*
- `def cmd_codex(engine, storage, parts)` - *Inspect the discovery codex and claim completed milestone rewards.*
- `def cmd_streak(engine)` - *Display current expedition jump streak and active loss aversion multiplier.*
- `def cmd_tutorial(engine, storage, parts)` - *Cadet Flight Academy progressive tutorial system.*
- `def cmd_story(engine, storage, parts)` - *The Precursor Cipher: Branching episodic space opera campaign.*
- `def cmd_void(engine, storage, parts)` - *The Hollow Between: void lane traversal between black-hole anchors.*
- `def cmd_reactor(engine, storage, parts)` - *Inspect reactor telemetry and manage thermal doctrine.*
- `def cmd_mapmods(engine)` - *Display active sector map modifiers and their simulation effects.*
- `def _describe_ship_mod_effects(effects)`
- `def cmd_refit(engine, storage, parts)` - *Ship modification section: inspect, install, or remove structural refits.*
- `def cmd_character(engine, storage, parts)`
- `def cmd_research(engine, storage, parts)`
- `def cmd_outpost(engine, storage, parts)`
- `def cmd_megastructure(engine, storage, parts)` - *Inspect or restore the current system's ancient megastructure.*
- `def cmd_diplomacy(engine, storage, parts)`
- `def cmd_route(engine, target)`
- `def cmd_crew(engine, storage, parts)`
- `def cmd_away(engine, storage, parts)`
- `def cmd_pirate(engine, storage, parts)`
- `def cmd_customs(engine, storage, parts)`
- `def cmd_overhaul(engine, storage)`
- `def cmd_fabricate(engine, storage, blueprint)`
- `def cmd_decision(engine, storage, parts)`
- `def cmd_encounter(engine, storage, parts)` - *Inspect or resolve the single blocking encounter (decision/pirate/customs/anomaly).*
- `def cmd_quantum(engine, storage, parts)`
- `def cmd_surface(engine, storage, parts)` - *One surface command: landing, surface operations and world reconstruction.*
- `def cmd_weapons(engine, storage, parts)`
- `def cmd_repl(engine, storage)` - *Launch interactive terminal command session.*
- `def cmd_events(engine, storage, parts)` - *List or dismiss cockpit popup events.*
- `def _trade_quantity(value)` - *argparse type for trade orders: a positive count, or `max`/`all` for the largest possible order.*
- `def _run_trade(engine, commodity_id, quantity, is_buy)`
- `def cmd_relics_fuse(engine, source_rarity)`
- `def main(argv)` - *Main CLI entrypoint.*

---

### [`voidfarer/codex.py`](voidfarer/codex.py)
> *Captain's log and discovery codex: milestones, statistics, and rewards.*

**Size**: `803` lines

**Classes:**
- `class CodexCategory` - *A thematic grouping of codex milestones.*
  - Method `.to_dict()`
- `class CodexEntry` - *One discovery milestone and its reward.*
  - Method `.to_dict()`

**Functions:**
- `def get_codex_entry(entry_id)` - *Resolve one codex milestone by identifier.*
- `def _seen_bodies(state)`
- `def metric_value(state, metric)` - *Compute one codex metric from the saved game state.*
- `def evaluate_codex(state)` - *Return every milestone with current progress, completion, and claim state.*
- `def build_codex_report(state)` - *Build the JSON-safe captain's log and discovery codex report.*

---

### [`voidfarer/comms.py`](voidfarer/comms.py)
> *One report and action surface for AI captains, quantum messages and trees.*

**Size**: `92` lines

**Functions:**
- `def comms_summary(state)` - *Compact payload for /api/state.*
- `def comms_report(engine)` - *Return captains, inbox, trees and unresolved choices in one payload.*
- `def _text(value)`
- `def _int(value, default)`
- `def comms_action(engine, action, **kwargs)` - *Route one comms command to its existing engine method.*

---

### [`voidfarer/crew.py`](voidfarer/crew.py)
> *Crew roles, recruiting, portraits, and crew-derived ship bonuses.*

**Size**: `334` lines

**Classes:**
- `class CrewRole`
  - Method `.to_dict()`

**Functions:**
- `def award_service_medals(member)` - *Award persistent medals once the service counters cross their catalog thresholds.*
- `def get_crew_role(role_id)`
- `def recruit_crew_member(role_id, seed, current_count)`
- `def recruit_unique_crew_member(role_id, seed, crew)` - *Recruit with an id no existing member already holds (ADR-403).*
- `def calculate_crew_bonuses(crew)`
- `def crew_upkeep(crew)` - *Monthly wage bill of the active crew.*
- `def wages_due(crew, days_before, days_after)` - *Whole credits of monthly wages accrued between two calendar points (cumulative, so*
- `def tick_crew(crew, num_ticks, credits_available, rng, wage_due)` - *Advance wages and morale; unpaid crews sink toward desertion.*
- `def apply_morale_event(crew, delta, reason)` - *Shift every active member's morale by an event delta, clamped to 0..100.*
- `def crew_xp_to_next(member)` - *Experience required for the next rank: veterans take longer to train.*
- `def award_crew_xp(member, amount)` - *Add expedition experience and promote a specialist when a rank threshold is crossed.*
- `def recover_crew_injuries(crew, num_ticks, medic_aboard)` - *Heal away-team injuries over time; an active medic doubles the recovery rate.*
- `def shore_leave_restore(crew)` - *Compute a fleet-wide shore leave outcome: restored crew and morale points.*
- `def crew_catalog()`

---

### [`voidfarer/crew_command.py`](voidfarer/crew_command.py)
> *One report and action surface for crew, stations, shore leave and away teams.*

**Size**: `89` lines

**Functions:**
- `def crew_summary(state)` - *Compact payload for /api/state.*
- `def crew_report(engine)` - *Return the roster, roles, bonuses and expedition state in one payload.*
- `def _text(value)`
- `def crew_action(engine, action, **kwargs)` - *Route one crew command to its existing engine method.*

---

### [`voidfarer/decisions.py`](voidfarer/decisions.py)
> *Conditional real-time decision events that pause the simulation until resolved.*

**Size**: `379` lines

**Classes:**
- `class DecisionDefinition`

**Functions:**
- `def _system(state)`
- `def _body(state)`
- `def _credits(state)`
- `def _avg_morale(state)`
- `def _has_contraband(state)`
- `def _any_injury(state)`
- `def _war_active(state)`
- `def _at_inhabited(state)`
- `def _at_station(state)`
- `def _low_hull(state)`
- `def _low_fuel(state)`
- `def _high_heat(state)`
- `def _bad_area(state)`
- `def _choice(choice_id, label, description, effects)`
- `def eligible_decisions(state, trigger)` - *Definitions whose trigger and state condition are satisfied and not yet seen.*
- `def make_decision_event(definition, tick, trigger)`

---

### [`voidfarer/demographics.py`](voidfarer/demographics.py)
> *Population capacity, technology limits, and logistic growth for VoidFarer worlds.*

**Size**: `249` lines

**Functions:**
- `def clamp_tech_level(tech_level)` - *Return a whole tech level in the supported 1..10 band.*
- `def tech_capacity_multiplier(tech_level)` - *Life-support and density multiplier: roughly 0.7x at TL1, 4.5x at TL8.*
- `def effective_capacity(population_capacity, devastation)` - *Capacity left after war damage; devastation removes up to 65% of the ceiling.*
- `def compute_population_capacity(body_type, radius_km, habitability, tech_level)` - *Maximum sustainable population from surface area, habitability and technology.*
- `def world_tech_level(faction, body_type, market_archetype, faction_tech)` - *Technology available on a world from its owner and local industrial base.*
- `def initial_population(body_type, radius_km, habitability, tech_level, faction, market_archetype, station_dockable)` - *Settle a generated world at a faction-appropriate share of its capacity.*
- `def devastation_recovery(tech_level, stability)` - *Points of devastation a world repairs per tick from its tech and civil order.*
- `def step_population(population, population_capacity, habitability, tech_level, devastation, num_ticks, stability)` - *Advance one world's population with logistic growth, tech limits and war deaths.*

---

### [`voidfarer/economy.py`](voidfarer/economy.py)
> *Dynamic Global Economy, supply/demand simulation, economic events, and galactic trade network.*

**Size**: `522` lines

**Functions:**
- `def generate_initial_economy(systems, rng)` - *Construct baseline economy state with localized stockpiles and initial macroeconomic conditions.*
- `def _swing(multiplier)` - *An archetype price multiplier scaled toward 1.0 by ARCHETYPE_SWING.*
- `def tick_global_economy(state, num_ticks, systems, rng)` - *Advance economic simulation: update stockpiles, decrement event clocks, spawn emergent news.*
- `def faction_standing_price_factor(faction_standing)` - *Return the single diplomatic price multiplier for a faction standing value.*
- `def calculate_dynamic_market_quote(system, body, commodity, economy, faction_standing, trade_pact)` - *Compute precision localized pricing reflecting global stockpile supply/demand and macroeconomic events.*
- `def get_galactic_trade_routes(systems, economy, net_seller)` - *Compute the most profitable interstellar trade routes across all explored star systems.*

---

### [`voidfarer/empire.py`](voidfarer/empire.py)
> *One report and action surface for research, outposts, megastructures and diplomacy.*

**Size**: `164` lines

**Functions:**
- `def _leader_rows(state)`
- `def empire_summary(state)` - *Compact payload for /api/state.*
- `def empire_report(engine)` - *Return research, outposts, megastructure, diplomacy and corporations.*
- `def _text(value)`
- `def _int(value, default)`
- `def empire_action(engine, action, **kwargs)` - *Route one empire command to its existing engine method.*

---

### [`voidfarer/encounters.py`](voidfarer/encounters.py)
> *Unified view and resolver for VoidFarer's blocking encounters.*

**Size**: `262` lines

**Functions:**
- `def _action(action_id, label, detail, *, cost, disabled, reason)`
- `def _decision(state)`
- `def _pirate(state, power, equipment_evasion)`
- `def _customs(state, power)`
- `def _anomaly(state, power)`
- `def active_encounter(state, power, equipment_evasion)` - *Return the highest-priority blocking encounter, or None.*
- `def encounter_report(state, power, equipment_evasion)` - *Compact payload for /api/state, the cockpit and agents.*
- `def resolve(engine, kind, action)` - *Resolve the active encounter through its existing engine resolver.*

---

### [`voidfarer/enemies.py`](voidfarer/enemies.py)
> *Hostile Enemy Archetypes, Tactical Combat AI, and Procedural Intercept Generation.*

**Size**: `361` lines

**Classes:**
- `class EnemyArchetype` - *Blueprint for procedural hostile intercepts across galactic territories.*

**Functions:**
- `def boarding_chance(enemy_hull, enemy_max_hull, marine_skill)` - *Chance a marine party captures a crippled hull; lower hull and better marines win.*
- `def boarding_odds(combat, crew)` - *Public boarding projection from one formula, shared by engine, CLI and cockpit.*
- `def threat_multiplier(threat_level)` - *Scale generated intercept strength with the pilot's command experience.*
- `def choose_enemy_intent(profile, special_ability, ability_ready, enemy_hull, enemy_max_hull, enemy_shield, enemy_max_shield, player_hull, player_max_hull, player_shield, player_max_shield, player_combo, engines_disabled)` - *Pick the next hostile maneuver from hull, shield, combo, and AI profile state.*
- `def generate_system_enemy(system_id, security, faction, seed, threat_level)` - *Generate a procedurally balanced CombatEncounter matching star system characteristics.*

---

### [`voidfarer/engine.py`](voidfarer/engine.py)
> *Deterministic state machine and simulation engine for VoidFarer.*

**Size**: `12018` lines

**Classes:**
- `class SimulationEngine` - *Coordinates space flight, star navigation, fleet drones, upgrades, and tactical combat.*
  - Method `._stable_unit(*parts)` - *Deterministic [0,1) roll that does not disturb the live RNG stream.*
  - Method `.war_news_events(lines, tick, existing)` - *Turn this tick's captures, treaties and eliminations into one headline at most.*
  - Method `.__init__(seed, state)`
  - Method `._bootstrap_frontier()` - *Backfill frontier systems for legacy saves without changing the save schema.*
  - Method `._clone_ship(**kwargs)` - *Create a new ShipState preserving all unspecified telemetry and inventory attributes.*
  - Method `._merge_fleet_ships(updated_local)` - *Apply local battle updates without dropping escorts on patrol elsewhere.*
  - Method `._clone_state(**kwargs)` - *Create a new GameState preserving time, stats, economy, and all unspecified universe fields.*
  - Method `._rng_checkpoint()` - *Snapshot the live RNG stream for the save that follows this mutation (ADR-405).*
  - Property `.state`
  - Method `.state(new_state)`
  - Method `._research_bonuses()`
  - Method `._skill(skill)`
  - Method `._combined_equipment(ship)` - *Effective equipment, research and crew bonuses for the flagship.*
  - Method `._clamp_reactor_heat(ship)` - *Keep core heat inside the capacity the current fit provides (ADR-417).*
  - Method `._crew_bonuses(ship)`
  - Method `._faction_stability()` - *System owner name -> its faction's civil stability (default 50 for unclaimed).*
  - Method `._faction_technology()` - *System owner name -> its faction's current technology level.*
  - Method `._drift_world_technology(systems, faction_tech, previous_tick, new_tick)` - *Upgrade settled worlds toward their owner's tech at most once per drift window.*
  - Method `._map_effects(system)` - *Aggregate the active map modifiers of a system (defaults to the current one).*
  - Method `._effective_power(subsystem, ship)` - *Allocated subsystem power after reactor mode, heat, and integrity derating.*
  - Method `.signal_chain_report()` - *Progress of the optional Precursor signal chain (ADR-498).*
  - Method `.encounter_report()` - *Encounter payload with each anomaly check judged against real output.*
  - Method `.boarding_report()` - *The exact boarding chance the engine will roll, or None outside combat (ADR-547).*
  - Method `._recompute_caps(ship, equipped, ship_mods)` - *Recompute maximum hull, shield, cargo, and fuel from chassis, modules, and mods.*
  - Method `._grant_cargo(cargo, commodity_id, quantity)` - *Add as many units as the hold allows, returning (granted, overflow).*
  - Method `._replace_system_body(body_id, **changes)` - *Return a systems map with one body of the current system replaced.*
  - Method `._apply_relic_stat_bonuses(hull, max_hull, shield, max_shield, relics)` - *Raise current and maximum hull/shield for newly acquired permanent relics.*
  - Method `._progress_tutorial(action_type)` - *Advance the Cadet Flight Academy if current step requirement is satisfied.*
  - Method `._award_pilot_xp(amount, current_mastery)` - *Award experience points and compute level promotions and talent points.*
  - Method `._progress_contracts(category, amount, contracts)` - *Advance matching active contracts toward completion objectives.*
  - Method `.reset(seed, profile)` - *Reset the simulation to a fresh galaxy with an isolated deterministic RNG stream.*
  - Method `._validate_commander_profile(profile)` - *Reject commander profiles whose starting skills exceed the creation budget.*
  - Method `._apply_commander_profile(profile)` - *Apply the commander name, age, background and starting skills chosen at creation.*
  - Method `._apply_archetype_loadout(archetype)` - *Give a quick-start archetype its starting loadout; the vanguard keeps the default ship.*
  - Method `.load_state(state)` - *Replace the live universe with a loaded save and resume its RNG stream.*
  - Method `._create_initial_state(seed)` - *Construct a fresh universe state rooted at Sol System.*
  - Property `.current_system`
  - Property `.orbiting_body`
  - Property `.docked_body` - *The body whose station services are available; none in transit or the void.*
  - Method `._body_by_id(body_id)` - *Look up a celestial body anywhere in the known galaxy.*
  - Method `._void_storm_chance()` - *Current void storm probability, calmed by open gateways.*
  - Method `._void_resonance_payout(resonance, share)` - *Convert weathered-storm resonance into credits and pilot XP.*
  - Method `._write_checkpoint()` - *Roll the checkpoint slot with the current state; a disk failure never blocks the move.*
  - Method `.void_dive(target_system_id)` - *Slip through a black-hole event horizon into the Hollow Between.*
  - Method `.void_emerge()` - *Emergency surfacing from an active void traversal, back through the entry horizon.*
  - Method `.void_status()` - *Void traversal readiness, lanes, and active traversal state (CLI/REST/cockpit parity).*
  - Method `._process_drone_cycle(ship)` - *Advance autonomous drone harvest cycle across star systems.*
  - Method `.jump(target_system_id)` - *Execute a hyperspace jump to an adjacent star system.*
  - Method `._ship_position()` - *Current in-system position: the orbited body, or the open-space anchor.*
  - Method `.compute_body_distance_au(target_body, origin_body)` - *Compute 2D polar Euclidean distance in AU from the current position to a body.*
  - Method `.orbit(body_id)` - *Establish orbital trajectory around a celestial body in the current system.*
  - Method `._transit_risk(system, mode, effects)` - *Sector hazard risk for one in-system transit, reduced by piloting and quantum drive.*
  - Method `._travel_plan(body_id, mode)` - *Compute a transit plan without mutating state; shared by preview and execution.*
  - Method `.preview_travel(body_id, mode)` - *Return ETA, fuel, risk and hazard names for a potential transit.*
  - Method `._point_travel_plan(waypoint_au, waypoint_angle, mode)` - *Plan a transit to an empty-space vector, measured from the system's star.*
  - Method `.start_travel_to_point(waypoint_au, waypoint_angle, mode)` - *Fly to an empty-space vector instead of a body: no orbit is established on arrival.*
  - Method `.start_travel(body_id, mode)` - *Initiate sublight or quantum in-system transit toward a celestial body.*
  - Method `.scan()` - *Perform sensor sweep of current body or local space.*
  - Method `.route_power(engines, shields, sensors, weapons)` - *Adjust reactor power distribution across ship subsystems.*
  - Method `.set_reactor_mode(mode)` - *Select the reactor operating doctrine (balanced, economy, overdrive, silent).*
  - Method `.vent_reactor_coolant()` - *Purge reactor heat immediately, with a coolant recharge cooldown.*
  - Method `.repair_reactor()` - *Repair reactor core integrity at an orbital drydock.*
  - Method `.get_reactor_report()` - *Detailed reactor telemetry derived from current ship and sector conditions.*
  - Method `.install_ship_mod(mod_id)` - *Install a structural ship modification at an orbital drydock.*
  - Method `.remove_ship_mod(slot, expected_mod_id)` - *Remove a structural modification and recover part of its cost.*
  - Method `.get_ship_mod_report()` - *Serializable structural modification catalog and installed layout.*
  - Method `.get_simulation_report()` - *Unified simulation telemetry: reactor, environment, and structural refits.*
  - Method `.get_codex_report()` - *Captain's log and discovery codex derived from the saved game state.*
  - Method `.claim_codex_reward(entry_id)` - *Claim one completed codex milestone and persist its reward.*
  - Method `.claim_all_ready_codex()` - *Claim every ready milestone through the existing single-claim path.*
  - Method `.train_character_skill(skill)`
  - Method `.use_character_ability(ability_id, target_faction_id)`
  - Method `.choose_research(project_id)`
  - Method `.queue_research(project_id)` - *Append a project to the automatic research queue.*
  - Method `.cancel_queued_research(project_id)` - *Remove a project from the research queue without touching the active project.*
  - Method `.build_outpost(body_id, outpost_type_id)`
  - Method `.upgrade_outpost(outpost_id)`
  - Method `.install_outpost_module(outpost_id, module_id)` - *Install a production module on an outpost; stacks are capped at three.*
  - Method `.specialize_outpost(outpost_id, specialization)` - *Choose or switch an outpost's level-3 production focus.*
  - Method `._outpost_links(outpost_id)` - *Outposts currently routing their surplus through one hub.*
  - Method `._outpost_supply_multiplier(outpost)`
  - Method `.link_outpost_supply(outpost_id, hub_id)` - *Route one outpost's surplus through a same-system hub.*
  - Method `.unlink_outpost_supply(outpost_id)` - *Sever one outpost's supply link.*
  - Method `._megastructure_bonuses()`
  - Method `._outpost_production(outpost, yield_mult, supply_mult)`
  - Method `.get_megastructure_report()`
  - Method `.restore_megastructure(body_id)` - *Restore one ancient structure while orbiting it.*
  - Method `._outpost_capture_damage(outpost, old_system, new_system, crew_by_id)` - *Damage a player outpost when its system falls to a non-player power.*
  - Method `.repair_outpost(outpost_id)` - *Restore an outpost to full integrity with a remote repair contract.*
  - Method `.repair_all_outposts()` - *Repair every damaged outpost, most damaged first, for as long as credits last.*
  - Method `._crew_ship_id(crew_id)`
  - Method `.assign_fleet_captain(ship_id, crew_id)` - *Assign one active specialist as an escort captain.*
  - Method `.recall_fleet_captain(ship_id)` - *Return an escort captain to the flagship roster.*
  - Method `._crew_outpost_id(crew_id)`
  - Method `._outpost_crew_multiplier(outpost)`
  - Method `._outpost_payload(outpost, yield_mult)`
  - Method `.assign_outpost_crew(outpost_id, crew_id)` - *Station one active specialist at an outpost; three can work one site.*
  - Method `.recall_outpost_crew(outpost_id, crew_id)` - *Return a stationed specialist to the flagship roster.*
  - Method `.get_character_report()`
  - Method `.get_research_report()`
  - Method `.get_outpost_report()`
  - Method `._faction_at_war_with_player(faction_id)` - *True when the faction is a belligerent in a war involving the player's polity.*
  - Method `.trade_pact_active(faction_id)` - *A pact pays only while the signatory is not at war with the player.*
  - Method `.research_pact_active(faction_id)` - *A research accord pays only while the signatory is at peace with the player.*
  - Method `.research_pact_multiplier()` - *Passive research multiplier: +5% for each active research pact.*
  - Method `.non_aggression_active(faction_id)` - *A non-aggression pact protects against new wars until its expiry tick.*
  - Method `.non_aggression_remaining(faction_id)`
  - Method `._active_non_aggression_pairs(tick)` - *Pairs involving the player's polity that active pacts keep out of war.*
  - Method `._leader_voice_line(faction_id, occasion)` - *Voiced leader reply for a diplomacy exchange, empty when leaderless.*
  - Method `._leader_payload(leader)` - *Snapshot payload joining leader identity with faction creed and lore.*
  - Method `.faction_diplomacy(faction_id, action, amount)`
  - Method `._next_escort_index(escort_type)` - *Return a commission counter that never reuses an id freed by sale or loss.*
  - Method `.buy_escort(escort_type, system_id)`
  - Method `.assign_escort(ship_id, system_id)`
  - Method `.set_fleet_role(ship_id, role)` - *Change an escort's squadron role outside combat.*
  - Method `.repair_escorts(amount)`
  - Method `.train_fleet_ship(ship_id)` - *Buy a block of drydock instruction for one escort, capped at Ace.*
  - Method `._fleet_ship_payload(ship)` - *One escort row with the rank fields the cockpit and CLI both consume.*
  - Method `.dismiss_escort(ship_id)`
  - Method `.sell_escort(ship_id)` - *Sell an escort or captured prize at a docked station.*
  - Method `.get_fleet_manager_report()`
  - Method `._hop_fuel_cost(cur_sys, target_sys)` - *Quantum fuel one hyperspace hop spends right now: power routing, upgrades, relics, talents,*
  - Method `.jump_fuel_cost(target_system_id)` - *Fuel a direct jump from the current system to a linked system would spend now.*
  - Method `.plan_route(target_system_id)`
  - Method `.navigate_to(target_system_id)`
  - Method `.recruit_crew(role_id)`
  - Method `.dismiss_crew(crew_id)`
  - Method `.assign_crew_station(crew_id, station)` - *Assign an active crew specialist to a flagship bridge/departmental station.*
  - Method `.auto_staff_stations()` - *Seat the most skilled active officer of the matching role at every bridge station.*
  - Method `.get_crew_report()`
  - Method `._away_assigned_ids(ship)`
  - Method `._unavailable_crew_ids(ship)` - *Every crew member a launch must refuse, shared by report and launch.*
  - Method `._away_reward_preview(mission_type)`
  - Method `.get_away_report()` - *Body expeditions available from orbit, active teams, and crew readiness.*
  - Method `.launch_away_mission(mission_type, crew_ids)` - *Deploy an away team from orbit. Spent crew stop contributing ship bonuses.*
  - Method `.recall_away_mission(mission_id)` - *Abort one expedition and return its team to the ship with no reward.*
  - Method `.cash_flow()` - *Monthly credit flow: crew payroll against passive income (drones, outposts).*
  - Method `.install_weapon(weapon_id)`
  - Method `.sell_weapon(weapon_id)` - *Sell one fitted weapon back at a service dock for 60% of its cost (ADR-556).*
  - Method `.set_primary_weapon(weapon_id)`
  - Method `.get_weapon_report()`
  - Method `.resolve_message_choice(message_id, choice_id)`
  - Method `.get_message_tree_report()`
  - Method `._bulk_buy_cost(body, comm, quantity, standing, unit_price, trade_pact)` - *Price a buy order by walking the local stockpile, so bulk orders move the price they pay.*
  - Method `.max_trade_quantity(commodity_id, is_buy)` - *Largest order that would succeed now: affordable and in-hold for buys, all held units for sells.*
  - Method `.trade_max(commodity_id, is_buy)` - *Buy as many units as credits and hold allow, or sell every unit held.*
  - Method `.sell_all_profitable()` - *Sell every held commodity whose real local proceeds beat its recorded cost basis.*
  - Method `.set_trade_automation(commodity_id, buy_below, sell_above, quantity, enabled)` - *Configure the docked broker that buys low and sells high on a cooldown.*
  - Method `.get_trade_automation_report()`
  - Method `._run_trade_automation()` - *Execute at most one automated trade per cooldown while docked.*
  - Method `.set_quantum_automation(enabled, min_net)` - *Configure automatic quantum freight while docked.*
  - Method `.get_quantum_automation_report()`
  - Method `._run_quantum_automation()` - *Ship surplus cargo along the best qualifying route on a cooldown.*
  - Method `._sale_multipliers(commodity_id)` - *The trade-margin and corporate-specialty multipliers a sale of this commodity here earns.*
  - Method `.net_sell_price(commodity_id, quoted)` - *What one unit of a normal sale pays after the capped margin and specialty factor.*
  - Method `._sale_factor(commodity_id)` - *The combined sale factor shared by both sale paths and the display (ADR-464).*
  - Method `.trade(commodity_id, quantity, is_buy)` - *Execute buy or sell commodity order at orbiting market.*
  - Method `._destination_market_body(system)`
  - Method `._quantum_fee(commodity, quantity, jumps)`
  - Method `.get_quantum_trade_report()` - *Arbitrage routes for cargo already in the hold, with fees and transit times.*
  - Method `.place_quantum_order(commodity_id, quantity, destination_system_id)` - *Ship owned cargo through the quantum lane; cargo leaves now and pays on arrival.*
  - Method `._resolve_quantum_orders(orders, tick, systems, economy)`
  - Method `.buy_upgrade(upgrade_id)` - *Purchase and install a hardware upgrade module at an orbital station.*
  - Method `.sell_upgrade(slot)` - *Uninstall and sell an equipped hardware module back to shipyard for credits.*
  - Method `.buy_ship_chassis(chassis_id)` - *Purchase and commission a new spacecraft hull chassis at an orbital shipyard.*
  - Method `.use_item(item_id)` - *Consume a usable item from cargo (nanite repair paste, shield battery, fuel canister, decoy).*
  - Method `.buy_item(item_id, quantity)` - *Purchase consumable items from an orbital station terminal.*
  - Method `.jettison_cargo(item_id, quantity)` - *Jettison cargo into the cosmic vacuum to free hold space.*
  - Method `.buy_drone(drone_type, assigned_system_id)` - *Purchase and commission an autonomous fleet drone.*
  - Method `.deploy_drone(drone_id, target_system_id)` - *Redeploy an autonomous fleet asset to a different star system.*
  - Method `.collect_drone_yield(drone_id)` - *Collect accumulated cargo and research credits from fleet drones.*
  - Method `.set_battle_stance(stance)` - *Set fleet battle doctrine: balanced, aggressive, or defensive.*
  - Method `.captain_gambit()` - *Spend one captain's once-per-battle specialty action.*
  - Method `.fuse_relics(source_rarity)` - *Fuse three relics of one rarity into a single relic of the next rarity.*
  - Method `._combat_defeat(combat, note, fleet_ships, crew, streak, fuel)` - *End a fight at 0 hull, pausing time so a destroyed ship cannot recover by ticking.*
  - Method `.customs_flee_chance()` - *Chance the next customs flee roll succeeds, from the build flown (ADR-567).*
  - Method `.evasive_burn_chance(equipment)` - *Success chance the engine will roll for an evasive burn (ADR-564).*
  - Method `.allocate_combat_power(system, delta)` - *Shift one reactor bar inside a fight: two swings, capped by reactor mode.*
  - Method `.combat_action(action)` - *Execute a tactical combat maneuver against an active hostile intercept.*
  - Method `.resolve_anomaly(choice_id)` - *Resolve current deep-space anomaly encounter with power-check validation.*
  - Method `.resolve_pirate_encounter(action)` - *Resolve a pirate toll: pay, fight, or burn clear. Flight resumes afterward.*
  - Method `.resolve_customs(action)` - *Resolve a customs interdiction: bribe, jettison, confiscate, or flee.*
  - Method `.overhaul_ship()` - *Overhaul structural frame and hyperlane wear at orbital drydock.*
  - Method `.drydock_quote()` - *Live drydock service prices for the cockpit service deck.*
  - Method `.repair_hull(amount)` - *Repair ship hull integrity at orbital station.*
  - Method `.refuel(amount)` - *Refuel quantum drive at orbital station.*
  - Method `.fabricate_munitions(munitions_type)` - *Field-fabricate emergency hull patch kits or fuel packs from raw titanium alloy.*
  - Method `._scoop_available_here()` - *True when the orbited body can be scooped and its volatile reservoir still has a tap.*
  - Method `.rescue_status()` - *Whether a distress call would be accepted now, and why not.*
  - Method `.distress_call()` - *Summon a rescue tender: fuel for a fee and some lost time, only when truly stranded.*
  - Method `._insurance_destination()` - *The nearest secure system (by hyperlane hops) with a dockable station.*
  - Method `.trade_tip()` - *The best legal buy-here, sell-next-door margin while docked; none away from a station.*
  - Method `.customs_risk_status()` - *Customs scan risk for the worst adjacent high-security cordon, only while contraband is held.*
  - Method `.insurance_status()` - *The Coalition rebuild policy, quoted only while the hull is destroyed.*
  - Method `.insurance_rebuild()` - *Rebuild a destroyed hull at the nearest secure station: cargo and a credit deductible are lost.*
  - Method `.burn_fuel_cells(quantity)` - *Burn hold Quantum Fuel Cells in the drive injectors: the emergency refuel away from a station.*
  - Method `.check_solar_weather(system)` - *Telemetry check for space weather and coronal radiation risk in the specified or current system.*
  - Method `.step_orbits(delta_time)` - *Advance celestial bodies along orbital mechanics paths and cycle fleet drones.*
  - Method `.refresh_contracts()` - *Reroll the mission board across every category for a broker fee.*
  - Method `.claim_contract(contract_id)` - *Claim rewards for a fulfilled contract and immediately draw a new assignment.*
  - Method `.swap_contract_offer(offer_id, drop_id)` - *Swap a pending contract offer into the active board, free and unpunished.*
  - Method `.unlock_talent(talent_id)` - *Unlock a Pilot Specialization Perk using available talent points.*
  - Method `._system_display_name(system_id)` - *The galaxy-map name of a system, or a readable form of its id.*
  - Method `._story_unmet_requirements(requirements, *, chapter)` - *List human-readable unmet gating conditions for a chapter or choice.*
  - Method `.story_status()` - *Objective snapshot of the narrative campaign for CLI, REST, and cockpit parity.*
  - Method `.story_recap()` - *Summarise the last resolved chapter for the end-of-act recap (report F8).*
  - Method `.story_status_with_route()` - *Story status plus the real course and fuel estimate to its target system.*
  - Method `._bridge_voice(crew, outcome_text)` - *One deterministic bridge reaction to a story decision (ADR-561).*
  - Method `.make_story_choice(choice_id)` - *Resolve a branching story dilemma in the active campaign chapter.*
  - Method `.skip_tutorial()` - *Skip Cadet Flight Academy and unlock unrestricted operational status.*
  - Method `.reset_tutorial()` - *Reset Cadet Flight Academy to step 1 for revision or retraining.*
  - Method `.guide_tutorial()` - *Position the ship for the active Cadet Flight Academy milestone and return actionable UI/CLI guidance.*
  - Property `.current_chassis_id` - *Id of the chassis matching the ship's commissioned class (falls back to the class name).*
  - Method `.get_status_snapshot(include_static)` - *Produce a JSON serializable telemetry snapshot for the HUD.*
  - Method `._resolve_war_bonds(wars)` - *Settle pledged war bonds once a war ends; no double payouts.*
  - Method `.support_war(war_id, faction_id, credits)` - *Pledge credits to one side of an active war: shifts its score and your standings.*
  - Method `._ceasefire_chance(faction_id, war)` - *Odds a petition is accepted: standing, diplomacy skill and how the war is going.*
  - Method `.galactic_politics()` - *Territory, borders and war fronts for the strategic map and the factions panel.*
  - Method `.get_quests()` - *Return a unified quest panel view of the story chapter and active contracts.*
  - Method `._find_ai_captain(captain_id)`
  - Method `._replace_ai_captain(captain)`
  - Method `.interact_ai(captain_id, action, commodity_id, quantity)` - *Hail, trade with, hire, or ally with an autonomous captain.*
  - Method `.send_quantum_message(recipient, subject, body)` - *Send an intergalactic quantum-encrypted message.*
  - Method `.mark_message_read(message_id)`
  - Method `._depot_for_current_system()`
  - Method `._shipyard_outpost()` - *A player shipyard in the current system can service ships without a station dock.*
  - Method `._require_service_dock()`
  - Method `._require_docked()`
  - Method `.deposit_cargo(item_id, quantity)`
  - Method `.withdraw_cargo(item_id, quantity)`
  - Method `.sell_from_depot(item_id, quantity)`
  - Method `.landing_report(body_id)` - *The exact landing authorization the engine enforces, or None without a body (ADR-552).*
  - Method `.land_on_body(body_id)` - *Land on a habitable body and collect surface discovery rewards.*
  - Method `.reconstruct_world(body_id, mode)` - *Rebuild a devastated inhabited world with credits or relief cargo.*
  - Method `.get_surface_report()` - *Landing-party operations available on the currently landed body.*
  - Method `.perform_surface_operation(operation_id)` - *Run one surface operation, then mark the site branch as worked.*
  - Method `.salvage_derelict(strategy)` - *Board the current body's derelict hulk for cargo, credits, and hazard risk.*
  - Method `.scoop_fuel()` - *Recover fuel from a star, gas giant, or ice body currently in orbit.*
  - Method `.train_crew_member(crew_id)` - *Run a paid training drill that raises one crew member's skill rank.*
  - Method `.shore_leave()` - *Grant fleet-wide shore leave at a docked station, restoring crew morale for credits.*
  - Method `.hire_mercenary(merc_id)`
  - Method `.dismiss_fleet_unit(drone_id)`
  - Method `.refit_fleet_unit(drone_id)`
  - Method `.refit_damaged_drones()` - *Refit every worn drone (integrity at or below 40), worst first, for as long as credits last.*
  - Method `.form_alliance(captain_id)`
  - Method `._decision_lock_reason()`
  - Method `._action_lock_reason()` - *Reason flight or exploration actions are frozen.*
  - Method `._transit_lock_reason()` - *Body actions need a real orbit; mid-flight the ship has left the old body.*
  - Method `._cadence_from_state(state)` - *Read the saved cadence, falling back to the default for unknown values.*
  - Method `._decision_cooldown()`
  - Method `._decision_chance_multiplier()`
  - Method `.set_decision_cadence(cadence)` - *Choose how often blocking quick-time decisions may interrupt the flight.*
  - Method `._last_decision_eval_tick()` - *Last tick that consumed a decision window, prompt or failed roll.*
  - Method `.decisions_ready_in()` - *Ticks left before another blocking decision may be evaluated.*
  - Method `.maybe_trigger_decision(trigger, elapsed_ticks)` - *Evaluate conditional events and open at most one blocking decision.*
  - Method `.resolve_decision(choice_id)` - *Apply a decision choice; time and flight remain locked until this succeeds.*
  - Method `.arrive_now()` - *Step an active sublight transit to its arrival tick, one tick at a time.*
  - Method `.tick(num_ticks)` - *Advance the simulation universe by num_ticks.*
  - Method `.emit_event(kind, title, message)` - *Create and append a cockpit popup GameEvent.*
  - Method `.dismiss_event(event_id)` - *Mark a cockpit popup GameEvent as dismissed.*
  - Method `.pause_time()` - *Pause simulation temporal clock while preserving current playback rate.*
  - Method `.resume_time()` - *Resume simulation temporal clock restoring previous speed multiplier.*
  - Method `.set_time_speed(speed)` - *Set simulation speed multiplier (0.0x to 10.0x).*
  - Method `.step_time(num_ticks)` - *Advance simulation by a discrete number of ticks, bounded per request.*

**Functions:**
- `def static_catalogs()` - *Build the code-constant catalogs once per process; callers must treat them as read-only.*
- `def _public_story_chapter(chapter)` - *A chapter as an undecided client may see it (ADR-465).*
- `def _positive_quantity(value)` - *Accept only a positive int; bool is not a count and floats/strings never truncate.*
- `def _cargo_cost_after(previous_cargo, previous_cost, cargo)` - *Carry the paid basis of held cargo through any mutation outside a market trade.*

---

### [`voidfarer/engineering.py`](voidfarer/engineering.py)
> *One report and action surface for power, reactor, repair, salvage and fabrication.*

**Size**: `135` lines

**Functions:**
- `def engineering_summary(state)` - *Compact payload for /api/state.*
- `def engineering_report(engine)` - *Return reactor, power, hull/fuel, salvage, scoop and fabrication in one payload.*
- `def _text(value)`
- `def _int(value, default)`
- `def engineering_action(engine, action, **kwargs)` - *Route one engineering command to its existing engine method.*

---

### [`voidfarer/epithets.py`](voidfarer/epithets.py)
> *Commander epithets: earned service titles derived from counters already in the save.*

**Size**: `99` lines

**Classes:**
- `class EpithetDef` - *One service title: the tracked counter it reads and the threshold that grants it.*
  - Method `.to_dict()`

**Functions:**
- `def _value(stats, metric)`
- `def epithets_earned(stats)` - *Every title whose tracked counter has reached its threshold, in rank order.*
- `def commander_epithet(stats)` - *The commander's current title, or None before the first service threshold.*
- `def epithet_report(stats)` - *Current title, the full earned list and the next title with its progress.*

---

### [`voidfarer/exploration.py`](voidfarer/exploration.py)
> *Derelict salvage sites, fuel scooping profiles, and crew training drills.*

**Size**: `167` lines

**Classes:**
- `class DerelictSite` - *A deterministic, once-per-body salvage site with a risk/reward profile.*
  - Method `.to_dict()`

**Functions:**
- `def scoop_reserve(body)` - *Deterministic number of scoop passes a body's volatiles support.*
- `def recharge_volatile_reserve(tapped, recharge_tick, current_tick)` - *Apply elapsed recharge intervals to one body's queued volatile taps.*
- `def _stable_crc(*parts)`
- `def derive_derelict(system_id, system_seed, body)` - *Return the body's deterministic salvage site, or None when it has none.*
- `def scoop_profile(body)` - *Return the fuel-scooping profile for a body, or None when it cannot be scooped.*
- `def scoop_yield(body, effective_sensor_power, science_skill)` - *Compute fuel recovered by a single scoop pass.*
- `def crew_training_cost(member)` - *Credits required for the next skill rank of a crew specialist.*

---

### [`voidfarer/faction_economy.py`](voidfarer/faction_economy.py)
> *Basic per-faction economy: tax base, industry, upkeep, treasury and war burden.*

**Size**: `206` lines

**Functions:**
- `def _owned_systems(faction_name, systems)`
- `def _faction_identity(faction_id)`
- `def compute_faction_economy(faction_id, systems, wars, treasury, stability, trade_links, tech_level, tech_progress, num_ticks)` - *Derive one faction's population, output, wartime burden and per-tick cash flow.*
- `def initialize_faction_economies(systems, wars, eliminated, trade_links)` - *Create opening treasuries for every surviving canonical faction.*
- `def tick_faction_economies(economies, systems, wars, eliminated, num_ticks, trade_links)` - *Advance faction treasuries, research and trade; report a war drain or a breakthrough.*

---

### [`voidfarer/faction_state.py`](voidfarer/faction_state.py)
> *Dynamic faction leaders, behaviors, war resolution, and elimination.*

**Size**: `633` lines

**Functions:**
- `def leader_voice(leader, occasion)` - *Deterministic voiced line for a leader and occasion; stable per save seed.*
- `def generate_faction_leaders(seed)` - *Create one deterministic leader per canonical sovereign faction.*
- `def _faction_systems(faction_id, systems)`
- `def faction_strength(faction_id, systems)`
- `def _faction_name(faction_id)`
- `def war_effort(faction_id, systems)` - *Strength a faction can actually project at the front.*
- `def war_momentum(attacker_id, defender_id, systems)` - *Per-step score drift before noise: effort ratio, defender edge and hegemon containment.*
- `def _capture_target(front, loser_id, loser_name, score, systems, rng)` - *Front worlds fall first; a capital only falls to double the capture score.*
- `def _devastate_system(system, rng, severity)` - *A captured front loses civilians and gains persistent devastation.*
- `def frontier_systems(winner_name, loser_name, systems)` - *Loser-held systems with a hyperlane into winner territory, sorted for determinism.*
- `def apply_war_devastation(wars, systems, rng, num_ticks)` - *Bombard both sides of every active front: civilians die and devastation accumulates.*
- `def _end_war(war, score, current_tick, logs)`
- `def force_peace_for_broke_factions(wars, economies, current_tick)` - *A faction that cannot pay its upkeep sues for peace instead of fighting on.*
- `def _apply_owner_technology(system, owner_name)` - *A conquered world adopts its new owner's flag, government, tech and capacity.*
- `def resolve_wars(wars, systems, rng, current_tick, eliminated, num_ticks)` - *Advance wars toward resolution: strength drives momentum, captures follow fronts.*
- `def simulate_faction_behaviors(leaders, wars, systems, rng, current_tick, eliminated, num_ticks, broke_factions, non_aggression_pairs)` - *Apply leader archetypes: declare wars, then resolve active fronts.*
- `def leader_for(leaders, faction_id)`

---

### [`voidfarer/faction_trade.py`](voidfarer/faction_trade.py)
> *Faction-to-faction trade: hyperlane-adjacent, peaceful pairs exchange goods.*

**Size**: `148` lines

**Functions:**
- `def _faction_name(faction_id)`
- `def _systems_owned(systems, faction_name)`
- `def _cross_lanes(systems, left_name, right_name)` - *Hyperlanes with one endpoint owned by each faction.*
- `def warring_pairs(wars)` - *Canonical faction pairs currently fighting; their trade is blockaded.*
- `def compute_trade_links(systems, wars, economies, eliminated)` - *Derive the strongest peaceful hyperlane routes, capped per faction.*
- `def trade_income_for(faction_id, links)` - *Each route pays half its volume to each endpoint.*
- `def trade_partners_for(faction_id, links)`
- `def trade_partner_names(faction_id, links)`

---

### [`voidfarer/factions.py`](voidfarer/factions.py)
> *Galactic Factions, Megacorporations, Standings, and Geopolitical Mechanics.*

**Size**: `333` lines

**Classes:**
- `class Faction` - *Sovereign faction or interstellar coalition.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class Corporation` - *Interstellar megacorporation shaping sector commerce and industrial technology.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`

**Functions:**
- `def get_faction(faction_id)` - *Retrieve canonical faction by ID.*
- `def government_for(faction_name, body_type)` - *Government installed by a faction, preserving science outposts as directorates.*
- `def get_corporation(corp_id)` - *Retrieve canonical corporation by ID.*
- `def get_faction_standing_tier(standing)` - *Calculate standing tier label and active perk description.*
- `def calculate_faction_market_modifier(faction_id, standing)` - *Calculate purchase price multiplier based on faction standing.*
- `def get_faction_id_from_name(name)` - *Resolve faction name to normalized faction ID.*
- `def get_faction_service_perks(faction_id, standing)` - *Return concrete service modifiers for the current standing tier and faction.*

---

### [`voidfarer/fitting.py`](voidfarer/fitting.py)
> *One fitting surface for every ship hardware catalog.*

**Size**: `251` lines

**Functions:**
- `def _service_dock(state)`
- `def _upgrades(state)`
- `def _modules(state)`
- `def _weapons(state)`
- `def _chassis(state)`
- `def fitting_report(state)` - *Return every fitting catalog with installed/available/affordability state.*
- `def fitting_summary(state)` - *Compact payload for /api/state: counts plus the fitted ship identity.*
- `def install(engine, category, item_id)` - *Install or purchase one item through its existing engine method.*
- `def remove(engine, category, target)` - *Remove/sell one fitted item where the engine supports it.*

---

### [`voidfarer/fleet.py`](voidfarer/fleet.py)
> *Escort warship catalog and fleet-manager behavior.*

**Size**: `410` lines

**Functions:**
- `def captain_skill_multiplier(skill)` - *Role bonuses grow 5% per skill rank above 1; skill 0 is legacy-neutral.*
- `def _captain_multiplier(ship)`
- `def fleet_synergy(ships, formation)` - *The active formation bonus from the living escorts' role mix.*
- `def normalize_fleet_role(role)`
- `def get_escort_template(escort_type)`
- `def fleet_rank(experience)` - *Resolve veterancy rank, badge progress and cumulative combat bonuses.*
- `def fleet_training_cost(experience)` - *Drydock instruction gets dearer as a crew approaches the next rank.*
- `def fleet_upkeep(ships)` - *Monthly payroll for living escorts; a quartermaster captain trims 10%.*
- `def fleet_support_repair(ships)` - *Integrity restored by living support-role escorts after an exchange.*
- `def fleet_victory_experience(enemy_max_hull)` - *A tougher kill teaches more than farming a lone corsair.*
- `def resolve_patrol_sweep(ship, system, tick, galaxy_seed, faction_standing)` - *Resolve one remote patrol cycle; even a quiet tour trains the crew.*
- `def build_fleet_ship(escort_type, system_id, count)`
- `def fleet_ships_in_system(ships, system_id)` - *Escorts physically stationed in one system; remote patrols do not join a fight.*
- `def escort_sale_value(ship)` - *Drydock resale value of an escort or prize, discounted for battle damage.*
- `def fleet_damage(ships, formation)`
- `def fleet_evasion_bonus(ships, formation)`
- `def apply_fleet_casualties(ships, damage)` - *Distribute incoming damage across escorts, returning survivors and absorbed damage.*
- `def repair_fleet_ships(ships, amount)`

---

### [`voidfarer/fleet_command.py`](voidfarer/fleet_command.py)
> *One report and action surface for every fleet asset.*

**Size**: `187` lines

**Functions:**
- `def _drone_rows(state)`
- `def _escort_rows(state)`
- `def _mercenary_rows(state, mercenary_units)`
- `def _alliance_rows(state)`
- `def fleet_report(state)` - *Return the whole fleet roster, catalogs, upkeep and alliance state.*
- `def fleet_summary(state)` - *Compact payload for /api/state.*
- `def _text(value)`
- `def fleet_action(engine, action, **kwargs)` - *Route one fleet command to its existing engine method.*

---

### [`voidfarer/flight.py`](voidfarer/flight.py)
> *One report and action surface for route plotting, navigation and local flight.*

**Size**: `123` lines

**Functions:**
- `def flight_summary(state)` - *Compact payload for /api/state.*
- `def flight_report(engine)` - *Return the current system, bodies, travel state and route options.*
- `def _text(value)`
- `def flight_action(engine, action, **kwargs)` - *Route one flight command to its existing engine method.*

---

### [`voidfarer/frontier.py`](voidfarer/frontier.py)
> *Frontier systems: autonomous captains, depots, mercenaries, and quantum messages.*

**Size**: `230` lines

**Functions:**
- `def captain_hail(captain)` - *Deterministic hail greeting for a captain; stable per captain id.*
- `def generate_ai_captains(systems, seed)` - *Create a deterministic roster of autonomous captains distributed across the galaxy.*
- `def generate_depots(systems)` - *Create one system-local depot per star system.*
- `def generate_welcome_messages(tick)` - *Seed the inbox with onboarding quantum messages.*
- `def _adjust_stock(market, commodity_id, delta)`
- `def simulate_ai_trade(captains, economy, systems, rng)` - *Move AI traders between systems and mutate local stockpiles through buys and sells.*

---

### [`voidfarer/galaxy.py`](voidfarer/galaxy.py)
> *Procedural galaxy generator, celestial orbital mechanics, and market economy.*

**Size**: `1393` lines

**Classes:**
- `class GalaxyGenerator` - *Generates deterministic star systems, celestial bodies, and hyperlane corridors.*
  - Method `.__init__(seed)`
  - Method `.generate_galaxy()` - *Generate connected star systems across the sector.*
  - Method `._generate_bodies(sys_id, sys_name, spectral, faction)` - *Generate central star and orbiting planetary bodies.*
  - Method `._build_hyperlanes(systems)` - *Calculate hyperlane network ensuring a fully connected graph.*
  - Method `.get_market_quotes(system, body)` - *Compute localized commodity market pricing based on archetype and security.*
  - Method `.get_random_anomaly(seed)` - *Select and instantiate a deep-space anomaly event.*

**Functions:**
- `def black_hole_body(sys_id, sys_name)` - *Construct the black-hole event horizon body for a void gate system.*
- `def compute_habitability_index(body_type, gravity, temperature_c, atmosphere, hazards)` - *Compute a scientific Earth Similarity / Habitability Index in [0.0, 100.0].*
- `def compute_scientific_planet_properties(body_type, spectral_type, orbit_radius_au, rad_sample, grav_sample, temp_jitter, hazards)` - *Derive physically consistent radius_km, gravity, atmosphere, temperature_c, and habitability.*
- `def get_colony_tier(population)` - *Classify world or habitat population into sociological colony tiers.*
- `def step_population_dynamics(body, num_ticks, stability)` - *Advance population with capacity, technology, devastation and civil-order limits.*
- `def world_tech_level(faction, body_type, market_archetype, faction_tech)` - *Re-exported from demographics: tech level of a world from owner and industry.*

---

### [`voidfarer/intel.py`](voidfarer/intel.py)
> *One report and action surface for chart, economy, factions, wars and corps.*

**Size**: `180` lines

**Functions:**
- `def intel_summary(state)` - *Compact payload for /api/state.*
- `def _system_rows(engine)`
- `def _body_rows(engine)`
- `def _faction_rows(state)`
- `def _corporation_rows(state)`
- `def intel_report(engine)` - *Return chart, economy, factions, wars and corporations in one payload.*
- `def _text(value)`
- `def _int(value, default)`
- `def intel_action(engine, action, **kwargs)` - *Route one intel action to its existing engine method.*

---

### [`voidfarer/inventory.py`](voidfarer/inventory.py)
> *Inventory items, consumables, and cargo management.*

**Size**: `180` lines

**Classes:**
- `class InventoryItem` - *Itemized inventory item manifest (trade commodity or usable space consumable).*
  - Method `.to_dict()`

**Functions:**
- `def get_item_info(item_id)` - *Retrieve item metadata, falling back to a default commodity if unlisted.*
- `def calculate_cargo_volume(cargo)` - *Total hold volume currently occupied by inventory cargo.*
- `def get_inventory_manifest(cargo)` - *Compute detailed inventory manifest itemizing quantities, volume footprint, and usability.*

---

### [`voidfarer/logbook.py`](voidfarer/logbook.py)
> *Flight-log windowing: notable galactic news must outlive routine chatter.*

**Size**: `128` lines

**Functions:**
- `def append_log(entries, *lines, limit)` - *Append flight-log lines and keep the newest ``limit`` entries.*
- `def is_notable(line)` - *True when a log line carries galactic news rather than ambient chatter.*
- `def summarize_trades(lines)` - *Collapse one trade line per captain into a single per-tick summary.*
- `def collapse_duplicates(lines)` - *Drop a line that is byte-identical to the line immediately before it.*
- `def trim_log(lines, limit)` - *Keep the newest half of the log plus the most recent galactic news.*

---

### [`voidfarer/logistics.py`](voidfarer/logistics.py)
> *One report and action surface for trade, freight, depots and inventory.*

**Size**: `150` lines

**Functions:**
- `def _depot_row(state)`
- `def logistics_summary(state)` - *Compact payload for /api/state.*
- `def logistics_report(engine)` - *Return market quotes, cargo, depot, automation and freight in one payload.*
- `def _int(value, default)`
- `def _text(value)`
- `def logistics_action(engine, action, **kwargs)` - *Route one logistics command to its existing engine method.*

---

### [`voidfarer/mapmods.py`](voidfarer/mapmods.py)
> *Sector map modifiers: persistent environmental conditions that reshape simulation.*

**Size**: `208` lines

**Functions:**
- `def get_map_modifier(modifier_id)`
- `def generate_map_modifiers(seed, system_id, security, system_index)` - *Generate deterministic per-system modifiers without touching the galaxy RNG stream.*
- `def aggregate_map_modifiers(system)` - *Fold every active map modifier into one effect dictionary.*
- `def describe_modifier_effects(effects)` - *Human readable effect labels for CLI and cockpit rendering.*
- `def system_modifier_summary(system)` - *Serializable modifier summaries for telemetry consumers.*
- `def filter_catalog(category)`

---

### [`voidfarer/medals.py`](voidfarer/medals.py)
> *One shared service-medal catalog for awards, progress payloads and the cockpit.*

**Size**: `45` lines

**Classes:**
- `class MedalDef` - *One service medal: the crew counter it reads and the threshold that awards it.*
  - Method `.to_dict()`

---

### [`voidfarer/megastructures.py`](voidfarer/megastructures.py)
> *Ancient megastructure restoration catalog and production bonuses.*

**Size**: `103` lines

**Functions:**
- `def megastructure_progress(state)` - *Derived restoration counts across the whole galaxy; no save field.*
- `def get_restoration(body_type)`
- `def restoration_bonuses(bodies)` - *Additive economy and jump bonuses from every restored megastructure.*
- `def apply_output_bonus(production, bonuses)` - *Apply the shared restoration table to one outpost's per-tick yield.*

---

### [`voidfarer/messaging.py`](voidfarer/messaging.py)
> *Branching quantum message trees and their consequences.*

**Size**: `341` lines

**Classes:**
- `class MessageNode`
- `class MessageTree`
  - Method `.node(node_id)`

**Functions:**
- `def tree_root_message(tree_id, tick, message_id)`
- `def follow_up_message(tree_id, node_id, tick, parent_id, choice_id)`
- `def via_label(choice_id)` - *Provenance-only label for a follow-up; never exposes an outcome.*
- `def choice_by_id(message, choice_id)`
- `def quantum_offer_for_standing(standings, existing_messages, tick)` - *Offer the Collective compact once standing first reaches the threshold.*
- `def refugee_messages_for_new_wars(old_war_ids, new_wars, existing_messages, tick)` - *Queue one refugee-fleet plea when fresh wars break out.*
- `def tree_catalog()`

---

### [`voidfarer/models.py`](voidfarer/models.py)
> *Domain state models and frozen data transfer objects for VoidFarer.*

**Size**: `2616` lines

**Classes:**
- `class Moon` - *Natural satellite orbiting a planet.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class CelestialBody` - *Represents a planetary, stellar, or orbital body in a star system.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class MapModifier` - *Persistent environmental condition that reshapes local sector simulation.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class StarSystem` - *Represents a star system with celestial bodies and hyperlane links.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class Commodity` - *Trade goods and planetary resources.*
- `class MarketQuote` - *Current price quotation for a commodity at a local market.*
- `class ShipPower` - *Reactor power distribution across primary subsystems (sum <= 100).*
  - Method `.__post_init__()`
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class AnomalyChoice` - *Player decision branch for resolving a deep-space anomaly encounter.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class AnomalyEncounter` - *Procedurally triggered deep-space anomaly event.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class FleetDrone` - *Autonomous fleet asset deployed to star systems for mining, scouting, or escort.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class AICaptain` - *Persistent autonomous captain that trades, hails, allies, or fights.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class Depot` - *System-local cargo depot that can hold and sell commodities.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class MessageChoice` - *One branch of an interactive message-tree node.*
  - Method `.to_dict()`
  - Method `.public_choice()` - *Wire projection: the branch label is visible, its reward is not.*
  - Method `.from_dict(data)`
- `class QuantumMessage` - *Intergalactic quantum-encrypted message stored in the ship inbox.*
  - Method `.to_dict()`
  - Method `.public_message()` - *Wire projection: choice outcomes stay in saves, never on the client.*
  - Method `.from_dict(data)`
- `class ShipUpgrade` - *Modular hardware upgrade installed on flagship.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class CombatEncounter` - *Hostile deep-space pirate or automated intercept encounter.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class BountyContract` - *Dynamic mission contract leveraging Zeigarnik task completion tension.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class CompletedQuest` - *A finished contract kept in the Captain's Log quest ledger.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class PrecursorRelic` - *Ancient artifact dropped via variable ratio schedule with passive multipliers.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class PilotMastery` - *Self-Determination Theory competence framework: XP, levels, and talent specs.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class TutorialStep` - *A progressive instructional milestone in the Cadet Flight Academy.*
  - Method `.__post_init__()`
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class TutorialState` - *State of the Cadet Flight Academy onboarding progression.*
  - Property `.is_active`
  - Property `.current_step`
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class StoryRequirements` - *Gating conditions that must hold before a story choice or chapter unlocks.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class StoryChoice` - *Branching story decision impacting faction alignment, rewards, and narrative path.*
  - Property `.label`
  - Property `.consequence_summary`
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class StoryTransmission` - *Character audio dispatch received across the subspace radio array.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class StoryChapter` - *An episodic narrative chapter in the Precursor Cipher campaign.*
  - Property `.id`
  - Property `.synopsis`
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class StoryState` - *Master progression tracker for narrative campaign and faction standings.*
  - Property `.active_act`
  - Property `.current_chapter_id`
  - Property `.current_chapter`
  - Property `.faction_reputation`
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class TravelState` - *In-system transit to a celestial body or to an empty-space vector.*
  - Method `.progress(current_tick)`
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class VoidTraversalState` - *Transit through the Hollow Between along a void lane between black-hole anchors.*
  - Method `.progress(current_tick)`
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class DecisionChoice` - *One selectable response to a pending decision event.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class DecisionEvent` - *A blocking decision that must be resolved before time or flight advances.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class PirateEncounter` - *A pirate toll encounter that must be resolved before flight continues.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class CustomsEncounter` - *A customs security inspection for contraband in high-security systems.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class GameEvent` - *Realtime popup event delivered to the cockpit.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class ReactorState` - *Thermal and structural state of the fusion reactor core.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class PlayerCharacter` - *Persistent commander profile with aging, skills, and activatable abilities.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class ResearchState` - *Research progress and completed technology unlocks.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class Outpost` - *Player-owned planetary or orbital installation that produces value each tick.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class FleetShip` - *Player-owned escort warship attached to the fleet manager.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class FactionLeader` - *Individual leader whose behavior drives a faction's simulation policy.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class WarState` - *Active or concluded war between two sovereign factions.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class FactionEconomy` - *Per-faction treasury and the derived flows that feed it every tick.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class TradeLink` - *A live commercial route between two peaceful factions.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class CrewMember` - *Recruitable crew specialist with a role, morale, wage, and portrait.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class TradeOrder` - *A quantum freight order: cargo leaves now and is sold at the destination on arrival.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class TradeAutomation` - *Docked broker policy: buy one commodity below a price and sell it above another.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class QuantumAutomation` - *Docked policy: ship surplus cargo along the best net freight route.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class AwayMission` - *An away-team expedition assigned to a celestial body for a finite duration.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class ShipRoom` - *Persistent room manifest entry used by the cockpit interior schematic.*
  - Method `.__post_init__()`
  - Method `.to_dict()`
  - Method `.from_dict(data)`
  - Method `.default_layout(ship_class)` - *Return a deterministic manifest for old saves without room data.*
- `class ShipState` - *Complete telemetry, resource inventory, and status of the player's flagship.*
  - Method `.__post_init__()`
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class TimeState` - *Universal cosmic stardate, simulation ticks, and time control state.*
  - Property `.era`
  - Property `.current_date` - *In-game calendar date (DD.MM.YYYY), starting 01.01.3042 at tick zero.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class EconomicEvent` - *Cosmic economic shock, boom, crisis, or embargo shifting commodity supply and prices.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class SystemMarketState` - *Localized commodity supply stockpiles, demand pressures, and local production.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class GlobalEconomyState` - *Galactic economy simulation tracking localized market states and macro-economic events.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class CodexState` - *Persistent captain's log progress: claimed milestones and their dates.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class SignalChainState` - *Recovered fragments of the optional Precursor signal chain.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`
- `class GameState` - *Master simulation universe state container.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`

**Functions:**
- `def outpost_population_capacity(outpost_type, level)` - *Housing ceiling for an installation: colony domes hold far more than a mining rig.*
- `def _parse_rng_state(raw)` - *Rebuild a ``random.Random.getstate()`` tuple from stored JSON (ADR-405).*

---

### [`voidfarer/narrative.py`](voidfarer/narrative.py)
> *One report and action surface for story, tutorial, quests, contracts and events.*

**Size**: `140` lines

**Functions:**
- `def _rows(items)`
- `def narrative_summary(state)` - *Compact payload for /api/state.*
- `def narrative_report(engine)` - *Return story, tutorial, quests, contracts and events in one payload.*
- `def _text(value)`
- `def narrative_action_report(engine, action, **kwargs)` - *Route one narrative command and carry its payload: the cadet guide returns the*
- `def narrative_action(engine, action, **kwargs)` - *Route one narrative command to its existing engine method (two-value contract).*
- `def _dispatch_narrative(engine, action, **kwargs)` - *The existing per-action dispatch, minus the guide branch that reports a payload.*

---

### [`voidfarer/navigation.py`](voidfarer/navigation.py)
> *Navigation routing, jump planning, and black-hole hazard helpers.*

**Size**: `188` lines

**Functions:**
- `def shortest_route(systems, start_id, target_id)`
- `def route_plan(systems, start_id, target_id, base_jump_fuel)`
- `def system_has_black_hole(system)`
- `def void_anchor_systems(systems)` - *Ids of systems holding a black-hole event horizon, sorted for determinism.*
- `def system_distance_ly(a, b)`
- `def generate_void_lanes(systems, galaxy_seed)` - *Deterministically derive the void-lane graph of the Hollow Between.*
- `def void_shortest_route(lanes, start_id, target_id)`
- `def void_lane_metrics(systems, first, second)` - *Fuel cost and duration for one void lane crossing.*
- `def void_route_plan(systems, galaxy_seed, start_id, target_id)` - *Plan a multi-lane traversal through the Hollow Between.*

---

### [`voidfarer/outposts.py`](voidfarer/outposts.py)
> *Outpost construction and production catalogs.*

**Size**: `323` lines

**Classes:**
- `class OutpostType`
  - Method `.to_dict()`

**Functions:**
- `def outpost_yield_multiplier(research_bonus, trade_skill)` - *Research and trade stack, but never past the advertised cap.*
- `def outpost_supply_multiplier(outpost, outposts)` - *Linked outposts gain 5%; a hub gains 8% per attached outpost (max 2).*
- `def get_outpost_type(outpost_type)`
- `def can_build_on(body, outpost_type)`
- `def outpost_capacity_for(outpost)` - *Stored housing ceiling, falling back to the catalog for older saves.*
- `def grow_outpost_population(outpost, num_ticks)` - *Logistic settlement growth toward the housing ceiling, never past it.*
- `def build_outpost(outpost_type, system_id, body, current_tick, existing_count)`
- `def outpost_defense(outpost, crew_by_id)` - *Base hardening plus Sentry Grids and stationed marines.*
- `def outpost_repair_cost(outpost)` - *Immediate repairs get dearer with the damage taken.*
- `def outpost_crew_capacity(outpost)` - *Logistics specialization adds one specialist slot.*
- `def outpost_crew_multiplier(outpost, crew_by_id)` - *Stationed specialists add a base lift plus a bonus in their preferred role.*
- `def outpost_tick_production(outpost, yield_multiplier, crew_multiplier, supply_multiplier)` - *Effective per-tick yield: catalog base, level growth, modules, crew and map multipliers.*
- `def upgrade_outpost(outpost, cost_scale)`

---

### [`voidfarer/pirates.py`](voidfarer/pirates.py)
> *Pirate bands, toll encounters, and deterministic raid generation.*

**Size**: `198` lines

**Classes:**
- `class PirateRisk`

**Functions:**
- `def pirate_evade_chances(piloting_level, engine_power, equipment_evasion)` - *Clean-evade and hull-risk odds for a pirate burn, from the build actually flown.*
- `def customs_flee_chance(piloting_level, sensor_power)` - *Chance a customs cordon burn succeeds, from piloting and sensor allocation.*
- `def pirate_notoriety(stats)` - *Derived piracy heat: escapes plus smuggling runs, capped, with its toll price.*
- `def pirate_risk(system, faction_standing, has_escort, evasion, patrol_escorts, allied, encounter_mult)` - *Risk of a pirate toll encounter in a system, before the engine RNG roll.*
- `def generate_pirate_encounter(system, seed, threat_level, standing, notoriety)` - *Build a deterministic pirate toll encounter for one jump or orbit.*

---

### [`voidfarer/progress.py`](voidfarer/progress.py)
> *One report and action surface for commander, pilot and collection progress.*

**Size**: `120` lines

**Functions:**
- `def progress_summary(state)` - *Compact payload for /api/state.*
- `def _epithet_next(state)` - *The lowest-ranked unearned title, compact enough for every poll.*
- `def progress_report(engine)` - *Return commander, pilot, abilities, relics, codex and streak in one payload.*
- `def _text(value)`
- `def progress_action(engine, action, **kwargs)` - *Route one progression command to its existing engine method.*

---

### [`voidfarer/reactor.py`](voidfarer/reactor.py)
> *Reactor core simulation: operating modes, thermal load, cooling, and derating.*

**Size**: `175` lines

**Functions:**
- `def get_reactor_mode(mode)`
- `def reactor_derating(reactor)` - *Efficiency multiplier from core integrity and thermal saturation.*
- `def reactor_output_efficiency(reactor, output_bonus)` - *Effective output multiplier applied to every powered subsystem.*
- `def reactor_cooling_rate(reactor, equipment_bonuses, map_cooling_bonus)`
- `def reactor_heat_capacity(reactor, equipment_bonuses)`
- `def simulate_reactor_tick(reactor, total_allocation, num_ticks, equipment_bonuses, map_effects, hull_hazard, output_bonus)` - *Advance reactor heat and integrity for the given number of ticks.*
- `def can_vent_now(reactor, current_tick, cooldown_ticks)` - *Whether an emergency coolant purge would be accepted right now (ADR-425).*
- `def vent_reactor(reactor, current_tick, cooldown_ticks)` - *Emergency coolant purge: dump heat anywhere, at a small integrity cost.*

---

### [`voidfarer/research.py`](voidfarer/research.py)
> *Research projects and technology bonuses.*

**Size**: `182` lines

**Classes:**
- `class ResearchProject`
  - Method `.to_dict()`

**Functions:**
- `def get_research_project(project_id)`
- `def calculate_research_bonuses(completed)`
- `def available_projects(completed, active_project_id)`

---

### [`voidfarer/retention.py`](voidfarer/retention.py)
> *Psychological retention mechanics, Precursor relics, dynamic contracts, and pilot mastery.*

**Size**: `583` lines

**Functions:**
- `def streak_multiplier(streak)` - *Expedition streak yield multiplier (loss-aversion loop, Kahneman/Tversky).*
- `def payout_magnitude_for(seed, *parts)` - *Deterministic (multiplier, label) from the payout table for one event.*
- `def payout_odds_table()` - *Player-facing statement of the payout table (stated == coded).*
- `def generate_contract(rng, category)` - *Procedurally instantiate a fresh BountyContract following Zeigarnik task loops.*
- `def generate_initial_contracts(rng)` - *Generate the starter trio of active contracts across distinct categories.*
- `def roll_relic_drop(rng, bonus_prob, forced_tier, current_system)` - *Execute a Variable Ratio drop roll for Precursor Relics.*
- `def calculate_passive_multipliers(ship)` - *Calculate aggregate multipliers across streak, installed relics, and pilot talents.*
- `def relic_count_by_rarity(relics)`
- `def relic_completed_sets(relics)` - *How many rarity sets are complete at their threshold.*
- `def relic_set_bonuses(relics)` - *Compute set bonuses from collecting relics of the same rarity.*

---

### [`voidfarer/server.py`](voidfarer/server.py)
> *Zero-dependency embedded HTTP server and REST API for the VoidFarer Web Cockpit.*

**Size**: `1854` lines

**Classes:**
- `class ThreadedHTTPServer` - *Multi-threaded HTTP server handling concurrent HUD telemetry requests.*
  - Method `.__init__(server_address, RequestHandlerClass, bind_and_activate)`
- `class VoidFarerHandler` - *Handles REST API actions and serves static cockpit assets.*
  - Method `.log_message(format, *args)` - *Suppress standard access logs for clean terminal output.*
  - Method `._send_json(data, status)`
  - Method `._without_catalogs(data)` - *Drop static catalogs from the snapshot a response carries under `state` or `data`.*
  - Method `._send_error_json(message, status, include_state)`
  - Method `._resolve_slot(body)` - *Validate a save slot and answer a bad one with a 400 instead of raising.*
  - Method `._read_body_json()`
  - Method `.do_OPTIONS()`
  - Method `.do_GET()`
  - Method `.do_POST()`
  - Method `._do_post()`
- `class BackgroundServer` - *Handle for a concurrent server + simulation ticker launched from the REPL.*
  - Method `.__init__(server, server_thread, ticker, stop_event, engine, storage)`
  - Property `.port`
  - Method `.stop()`

**Functions:**
- `def _int_field(body, key, default, minimum, maximum)`
- `def _float_field(body, key, default, minimum)`
- `def _bool_field(body, key, default)`
- `def tick_interval(speed)` - *Wall-clock seconds between simulation ticks for a chrono speed multiplier.*
- `def start_background_server(engine, storage, port, host)` - *Launch the cockpit server and simulation ticker without blocking the REPL.*
- `def run_server(engine, storage, port, host, open_browser, enable_ticker)` - *Start local cockpit HTTP server daemon with background temporal ticker.*

---

### [`voidfarer/shipmods.py`](voidfarer/shipmods.py)
> *Structural ship modifications: permanent refits with explicit trade-offs.*

**Size**: `208` lines

**Classes:**
- `class ShipMod` - *A permanent structural refit available at orbital drydocks.*
  - Method `.to_dict()`

**Functions:**
- `def get_ship_mod(mod_id)`
- `def get_available_ship_mods(installed)`
- `def get_ship_mod_sell_value(mod_id)`
- `def calculate_ship_mod_bonuses(ship_mods)` - *Aggregate structural modification effects into the common bonus keyspace.*
- `def slot_label(slot)`
- `def slot_code(slot)` - *Short, always-fitting code for the 48px silhouette case.*

---

### [`voidfarer/signal_chain.py`](voidfarer/signal_chain.py)
> *The Precursor signal chain: an opt-in investigation thread across anomalies.*

**Size**: `216` lines

**Classes:**
- `class SignalFragment` - *One recoverable fragment and the anomaly choice that yields it.*
- `class ChainUpdate` - *The additive result of one successful investigative resolution.*

**Functions:**
- `def fragment_for(anomaly_id, choice_id)` - *Return the fragment this anomaly choice would recover, if any.*
- `def fragment_for_anomaly(anomaly_id)`
- `def chain_report(state)` - *Public, JSON-safe progress report for the CLI, REST and cockpit.*
- `def anomaly_detail(state, anomaly_id)` - *A one-line progress hint for the existing encounter card detail slot.*
- `def apply_chain_choice(chain, anomaly_id, choice_id)` - *Advance the chain after a successful anomaly resolution.*

---

### [`voidfarer/smuggling.py`](voidfarer/smuggling.py)
> *Contraband smuggling mechanics, customs scanner risks, and security interdiction.*

**Size**: `156` lines

**Functions:**
- `def is_contraband(commodity_id)` - *Return True if the commodity is classed as illicit contraband.*
- `def get_contraband_in_cargo(cargo)` - *Extract all contraband goods and counts currently in the ship hold.*
- `def calculate_customs_scan_risk(system, cargo, ship, power, equipment)` - *Compute detection probability and explanatory tactical factors.*
- `def generate_customs_encounter(system, cargo, ship, seed)` - *Generate a deterministic customs inspection encounter.*

---

### [`voidfarer/state_machines.py`](voidfarer/state_machines.py)
> *Canonical contract for VoidFarer's implicit state machines.*

**Size**: `1126` lines

**Classes:**
- `class Transition` - *One named edge in a state machine.*
  - Method `.to_dict()`
- `class Machine` - *A named implicit state machine and the surfaces that enforce it.*
  - Method `.to_dict()`

**Functions:**
- `def catalog()` - *Return the full machine registry and the surface gates it documents.*
- `def _entry(machine_id, state, **detail)`
- `def _tutorial_state(state)`
- `def _campaign_state(state)`
- `def _travel_state(state)`
- `def _void_state(state)`
- `def _combat_state(state)`
- `def _encounter_state(machine_id, encounter, label_fields)`
- `def _research_state(state)`
- `def _contract_state(state)`
- `def _away_state(state)`
- `def _outpost_state(state)`
- `def _reactor_state(state)`
- `def _message_state(state)`
- `def _fleet_state(state)`
- `def _crew_state(state)`
- `def _automation_state(state)`
- `def _diplomacy_state(state)`
- `def _codex_state(state)`
- `def _quantum_freight_state(state)`
- `def _ai_captain_state(state)`
- `def _megastructure_state(state)`
- `def _event_state(state)`
- `def _save_state(state)`
- `def inspect_state(state)` - *Return the current state of every machine that can be derived from GameState.*
- `def _active(states, flag)`
- `def situation(state)` - *Return one compact, priority-ordered summary for clients and agents.*

---

### [`voidfarer/storage.py`](voidfarer/storage.py)
> *Crash-resilient storage engine and atomic persistence for VoidFarer.*

**Size**: `304` lines

**Classes:**
- `class StorageManager` - *Manages power-loss safe atomic persistence and shadow backups.*
  - Method `.__init__(data_dir)`
  - Method `._write_atomic(target_path, data)` - *Write JSON payload atomically using a unique temporary file, fsync, and shadow backup.*
  - Method `._read_json_file(target_path)`
  - Method `._unique_corrupt_path(target_path)` - *A collision-proof quarantine name; two loads in one second must not merge.*
  - Method `._quarantine(target_path)`
  - Method `._slot_path(slot)`
  - Method `.save(state, slot, *, activate)` - *Atomically persist state into the requested or active save slot.*
  - Method `.checkpoint_writer()` - *A hook that rolls the 'checkpoint' slot, for an engine to call before a risky move.*
  - Method `.load(slot)` - *Load the requested or active slot, quarantining corrupt data and recording a report.*
  - Method `.clear(slot)` - *Remove save file and shadow backup for the given or active slot.*
  - Method `.delete_save(slot)` - *Delete a save slot and its shadow backup.*
  - Method `.list_saves()` - *List all available save slots with summary metadata.*

**Functions:**
- `def resolve_slot_name(slot)` - *Validate and normalize a save slot identifier.*
- `def _safe_int(value, default)` - *Coerce a save field to int without letting one malformed slot hide every slot.*
- `def _extract_save_summary(slot_name, path, data, health)` - *Build a compact metadata dictionary for a save slot.*

---

### [`voidfarer/story.py`](voidfarer/story.py)
> *Interactive Cadet Flight Academy tutorial and branching narrative campaign systems.*

**Size**: `701` lines

**Functions:**
- `def generate_initial_tutorial()` - *Construct a fresh Cadet Flight Academy tutorial state.*
- `def _personalize_chapter(chapter, commander_name)` - *Resolve the {commander} template in a chapter's transmissions (ADR-466).*
- `def generate_initial_story(commander_name)` - *Construct fresh narrative campaign state addressed to the chosen commander.*
- `def ending_epilogue(ending_id, flags, harbour_open, all_restored)` - *Base epilogue, the charter stanza, and optional earned payoffs.*
- `def resolve_story_ending(story)` - *Deterministically resolve which ending variant the campaign resolves to.*
- `def ending_transmission(ending_id, timestamp_system, commander_name)` - *Build the final campaign transmission for a resolved ending.*
- `def migrate_story_state(story, commander_name)` - *Extend a legacy campaign save into the current chapter list, preserving all resolved state.*

---

### [`voidfarer/surface.py`](voidfarer/surface.py)
> *Surface operations: choose what your landing party does after touchdown.*

**Size**: `265` lines

**Classes:**
- `class SurfaceOperation`
  - Method `.available_on(body)` - *An empty body_types tuple means the operation works anywhere.*
  - Method `.to_dict()`

**Functions:**
- `def _stable_unit(*parts)`
- `def surface_risk(operation, body)`
- `def surface_report(ship, body)`
- `def resolve_surface_operation(operation, body, ship, galaxy_seed, tick)`

---

### [`voidfarer/surface_ops.py`](voidfarer/surface_ops.py)
> *One report and action surface for landing, surface operations and reconstruction.*

**Size**: `154` lines

**Functions:**
- `def survey_reward(body)` - *Credits paid the first time a landable body is surveyed (ADR-552).*
- `def landing_authorization(state, body_id, action_lock, transit_lock)` - *Whether the engine would authorize a landing, with its reason and the payout.*
- `def _current_body(state)`
- `def surface_summary(state)` - *Compact payload for /api/state.*
- `def surface_report(engine)` - *Return the landing party, surface operations and reconstruction state.*
- `def _text(value)`
- `def surface_action(engine, action, **kwargs)` - *Route one surface command to its existing engine method.*

---

### [`voidfarer/upgrades.py`](voidfarer/upgrades.py)
> *Hardware upgrade catalog, fleet drone definitions, shipyard chassis, and equipment registry.*

**Size**: `433` lines

**Classes:**
- `class ShipChassis` - *Pre-configured spacecraft hull chassis available for purchase at orbital shipyards.*
  - Method `.to_dict()`
  - Method `.from_dict(data)`

**Functions:**
- `def get_upgrade(upgrade_id)`
- `def get_available_upgrades(installed)` - *Return upgrades that have not yet been installed.*
- `def get_chassis(chassis_id)`
- `def get_chassis_for_ship_class(ship_class)` - *Resolve the commissioned chassis from the ship class recorded in the save.*
- `def calculate_equipment_bonuses(ship)` - *Aggregate equipped module and chassis stat bonuses into effective multipliers.*
- `def get_available_chassis(current_chassis_id)` - *Return ship chassis available for purchase (excluding current ship).*
- `def get_sell_value(upgrade_id)` - *Calculate credit trade-in value when selling or uninstalling a hardware module (60% of base cost).*

---

### [`voidfarer/weapons.py`](voidfarer/weapons.py)
> *Weapon catalog and combat modifiers.*

**Size**: `68` lines

**Classes:**
- `class WeaponSpec`
  - Method `.to_dict()`

**Functions:**
- `def get_weapon(weapon_id)`
- `def get_weapon_sell_value(weapon_id)` - *Credit trade-in when a fitted weapon is sold back at a service dock (60% of cost).*
- `def weapon_catalog()`

---
